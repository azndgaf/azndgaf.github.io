# Noite de chuva só com arquivo exportado: o trecho, os vizinhos recortados, a obra velha e o lado de Interiores 1. T=1 python3 foto.py LARG ALT AMOSTRAS cam,cam
import bpy,sys,os,json,math,random,glob,numpy as np; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); from base import *; from entregas import ENT; from mathutils import Vector as V
TN=int(os.environ.get('T','1')); E=ENT[TN]; W,H,am=map(int,sys.argv[1:4]); quais=sys.argv[4].split(','); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; P=lambda p:(lambda q:V((q[0],-q[2],q[1])))(mundo(np.array(p,float)))
def imp(f,fora=()): 
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); n=[o for o in bpy.data.objects if o not in a]; [bpy.data.objects.remove(o) for o in n if o.name.split('.')[0] in fora]; return
PR=UN+'prontos/'; LA=[k for k in ENT if k<=TN and os.path.exists(PR+ENT[k]['pasta']+'/rua.json')]
for k in LA: [imp(f) for f in sorted(glob.glob(PR+ENT[k]['pasta']+'/*.gltf'))]
[imp(f) for f in sorted(glob.glob(PR+'rua-la/*.gltf'))]; some={k:set(sum((ENT[t]['some'].get(k,[]) for t in ENT),[])) for k in('40_predios.gltf','40_chao.gltf','40_rua.gltf')}
imp(EX+'40_predios.gltf',some['40_predios.gltf']); imp(EX+'40_chao.gltf',{'chao_039'}); imp(EX+'40_rua.gltf',{'recortes_000','peca_024','peca_026','peca_028'}|some['40_rua.gltf'])
HT=[]
for t in('rua','rua-hotel'):
    for a in('chao','parede','pecas','letreiro','porta'): f=PR+f'{t}/{a}.gltf'; os.path.exists(f) and imp(f)
    HT+=json.load(open(PR+t+'/rua.json'))['luzes']
nos=lambda m:m.node_tree and next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
def molha(m,k,ro,es):
    b=nos(m); T=m.node_tree; N,L=T.nodes,T.links; g=N.new('ShaderNodeNewGeometry'); se=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],se.inputs[0]); mr=N.new('ShaderNodeMapRange'); L.new(se.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=-.1; mr.inputs[2].default_value=.8; mr.inputs[3].default_value=.25*k; mr.inputs[4].default_value=k
    for ent,f in(('Roughness',ro),('Base Color',es)):
        e=b.inputs[ent]; c=ent=='Base Color'
        if not e.links: continue
        x=N.new('ShaderNodeMix'); x.data_type='RGBA' if c else 'FLOAT'; L.new(mr.outputs[0],x.inputs[0])
        if c: x.blend_type='MULTIPLY'; L.new(e.links[0].from_socket,x.inputs[6]); x.inputs[7].default_value=(f,f,f*1.04,1); L.new(x.outputs[2],e)
        else: L.new(e.links[0].from_socket,x.inputs[2]); x.inputs[3].default_value=f; L.new(x.outputs[0],e)
for m in list(bpy.data.materials):
    b=nos(m); n=m.name.split('.')[0]
    if not b: continue
    if n in('M_pista','M_calcada','M_granito'): molha(m,1,.16,.5)
    if n.startswith('M_sala') or n.startswith('M_luz') or n.startswith('M_luminoso'): b.inputs['Emission Strength'].default_value*=.55
    if n.startswith('M_pf_vidro_loja') or n.startswith('M_pf_vidro_fosco'):   # vidro fino: reflete a rua e deixa a luz passar
        T=m.node_tree; o=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); tr=T.nodes.new('ShaderNodeBsdfTransparent'); gl=T.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.015; fr=T.nodes.new('ShaderNodeFresnel'); ge=T.nodes.new('ShaderNodeNewGeometry'); io=T.nodes.new('ShaderNodeMapRange'); io.inputs[3].default_value=1.5; io.inputs[4].default_value=1/1.5; T.links.new(ge.outputs['Backfacing'],io.inputs[0]); T.links.new(io.outputs[0],fr.inputs[0]); mx=T.nodes.new('ShaderNodeMixShader'); lp=T.nodes.new('ShaderNodeLightPath'); mu=T.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; su=T.nodes.new('ShaderNodeMath'); su.operation='SUBTRACT'; su.inputs[0].default_value=1; T.links.new(lp.outputs['Is Shadow Ray'],su.inputs[1]); T.links.new(fr.outputs[0],mu.inputs[0]); T.links.new(su.outputs[0],mu.inputs[1]); tr.inputs[0].default_value=(.95,.975,.965,1); T.links.new(mu.outputs[0],mx.inputs[0]); T.links.new(tr.outputs[0],mx.inputs[1]); T.links.new(gl.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o.inputs[0])
    if n=='M_pf_folha': b.inputs['Roughness'].default_value=.35
K=.034
def lampada(p,w,cor,tipo='POINT',raio=.05,alvo=None,ang=1.2,tam=None):
    d=bpy.data.lights.new('l',tipo); d.energy=w; d.color=cor; o=bpy.data.objects.new('l',d); o.location=p; s.collection.objects.link(o)
    if tipo=='AREA': d.shape='RECTANGLE'; d.size,d.size_y=tam
    else: d.shadow_soft_size=raio
    if tipo=='SPOT': d.spot_size=ang; d.spot_blend=.7
    if alvo is not None: o.rotation_euler=(V(alvo)-V(p)).to_track_quat('-Z','Y').to_euler()
    return o
CEN=[json.load(open(f'/tmp/pf/au/t{k}/cena.json')) for k in LA if os.path.exists(f'/tmp/pf/au/t{k}/cena.json')]
for c in CEN:
    for l in c['luzes']: lampada(P(l['p']),l['lm']*K*(2/(1-math.cos(l['ang']/2))*.55 if l['tipo']=='SpotLight' else 1.),l['cor'],{'PointLight':'POINT','SpotLight':'SPOT','RectLight':'AREA'}[l['tipo']],l['raio'],P(l['alvo']) if l['alvo'] else None,l['ang'] or 1.2,[t/100 for t in l['tam']] if l['tam'] else None)
G2=lambda p:V((p[0],-p[2],p[1]))
for i,p in enumerate(json.load(open(EX+'luzes.json'))['postes']):
    q=local(np.array(p[:3],float)); 
    if -25<q[0]<45: sg=-1 if q[1]>-7 else 1; lampada(G2(p),1150,(.94,1,1.01),'SPOT',.12,P((q[0],q[1]+sg*2.2,q[2]-8)),2.6)
for l in HT:
    if l['lumens']>200: lampada(G2(l['pos']),l['lumens']*K,(1,.86,.66) if l['kelvin'] else (1,.12,.06),'AREA',.1,G2(np.array(l['pos'])+np.array(l['aponta'])),tam=[t/100 for t in (l['unreal']['tamanho_cm']+[60])[:2]])
R=random.Random(4+TN); vs=[];fs=[]; cx=(E['x'][0]+E['x'][1])/2      # chuva: risco curto, só onde a luz pega
zr=lambda x:-3.95+.056*x
CMS=[E['cam'][q][0] for q in quais]
def ris(x,y,z,l,w,dx=.02):
    if min(math.dist(c_,(x,y,z)) for c_ in CMS)<2.6: return
    b=len(vs); vs.extend([tuple(P(q)) for q in((x-w,y,z),(x+w,y,z),(x+w+dx,y+.004,z+l),(x-w+dx,y+.004,z+l))]); fs.append((b,b+1,b+2,b+3))
for _ in range(5200): x=R.uniform(cx-7,cx+8); ris(x,R.uniform(-8.2,-.12),zr(x)+R.uniform(.05,5.5),R.uniform(.05,.13),.00045)
for _ in range(900): x,y=R.uniform(cx-6,cx+7),R.uniform(-8.5,-.3); ris(x,y,zr(x)-.05+(.15 if y>-2.1 else 0),R.uniform(.012,.04),.0016,R.uniform(-.02,.02))
me=bpy.data.meshes.new('chuva'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('chuva',me); s.collection.objects.link(o); o.visible_shadow=False; m=bpy.data.materials.new('chuva'); b=nos(m); b.inputs['Base Color'].default_value=(.8,.85,.9,1); b.inputs['Alpha'].default_value=.45; b.inputs['Roughness'].default_value=.2; me.materials.append(m)
w=bpy.data.worlds.new('w'); s.world=w; n=w.node_tree.nodes['Background']; n.inputs[0].default_value=(.92,1.,1.12,1); n.inputs[1].default_value=.036
s.render.engine='CYCLES'; c=s.cycles; c.samples=am; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=7; c.transparent_max_bounces=16; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=3; c.use_adaptive_sampling=True; c.adaptive_threshold=.015; c.texture_limit_render='4096'; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=float(os.environ.get('EV','1.55')); s.render.resolution_x=W; s.render.resolution_y=H
k=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(k); s.camera=k; k.data.clip_start=.03
for q in quais: a,b,l=E['cam'][q]; k.location=P(a); k.rotation_euler=(P(b)-P(a)).to_track_quat('-Z','Y').to_euler(); k.data.lens=l; s.render.filepath=f'/tmp/pf/au/f{TN}_{q}.png'; bpy.ops.render.render(write_still=True); print('FOTO',q,flush=True)
