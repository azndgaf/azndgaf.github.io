# Fotos só com arquivo entregue. python3 foto.py meiodia|tarde|noite|chuva LARG ALT AMOSTRAS cam,cam   (sol e céu de campo/unreal/LUZ-24H.md, aproximados)
import sys,os,json,math,glob; AF=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AF,AF+'/..']; import bpy,numpy as np; from mathutils import Vector as V; from sala import poe_sala
P_=os.environ.get('PRONTOS',os.path.abspath(AF+'/../../../unreal/prontos')+'/'); O=P_+'palmeiral-fileira/'; modo=sys.argv[1]; W,H,am=map(int,sys.argv[2:5]); quais=sys.argv[5].split(','); noite=modo in('noite','chuva'); molhado=modo=='chuva'
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; perto=quais[0].endswith('20'); F=P_+'palmeiral-frente/'; PS=[p for p in sorted(glob.glob(P_+(os.environ.get('PASTA','palmeiral-fileira*'))+'/')) if os.path.exists(p+'encaixe.json') and not(perto and not os.environ.get('PASTA') and p!=(O if quais[0]<'q' else P_+'palmeiral-fileira-2/'))]; EN=[json.load(open(p+'encaixe.json')) for p in PS]; some={}; so=os.environ.get('SO')
if so: PS=[p for p in PS if p.endswith(so+'/')]; EN=[json.load(open(p+'encaixe.json')) for p in PS]
for e in EN: [some.setdefault(k,set()).update(v) for k,v in dict(e.get('some',{}),**({'palmeiral-frente':e['some_da_frente']} if 'some_da_frente' in e else {})).items()]
for p in PS+([] if perto or os.environ.get('SEMFRENTE') else [F]):
    sai=some.get(os.path.basename(p[:-1]),set())
    for g in sorted(glob.glob(p+'*.gltf')):
        a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g,import_pack_images=False); [bpy.data.objects.remove(o) for o in set(bpy.data.objects)-a if o.name.split('.')[0] in sai]
if perto: [setattr(o,'hide_render',True) for o in bpy.data.objects if o.type=='MESH' and o.name in('chao_14','chao_15','muro_15_16') and quais[0]<'q']
elif not os.environ.get('SEMFRENTE'):
    poe_sala(F,noite); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('sala_quarto_')]; 0
def enxuga(lim):   # uma textura, uma vez só na memória; de longe, cópia menor (só na foto)
    import cv2; os.makedirs('/tmp/pf/mini',exist_ok=True); vis={}
    for i in list(bpy.data.images):
        if not i.filepath: continue
        arq=os.path.realpath(bpy.path.abspath(i.filepath)); ch=(arq,i.colorspace_settings.name)
        if ch in vis: i.user_remap(vis[ch]); bpy.data.images.remove(i); continue
        vis[ch]=i; st=os.stat(arq); m=f'/tmp/pf/mini/{lim}_{int(st.st_mtime)}_{abs(hash(arq))%10**8 if 0 else __import__("zlib").crc32(arq.encode())}'+os.path.splitext(arq)[1]
        if not os.path.exists(m):
            q=cv2.imread(arq,cv2.IMREAD_UNCHANGED)
            if q is None or max(q.shape[:2])<=lim: continue
            k=lim/max(q.shape[:2]); cv2.imwrite(m,cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
        i.filepath=m
enxuga(4096 if perto or 'roupa14' in quais else 1536)
for i in list(bpy.data.images):
    if not i.users: bpy.data.images.remove(i)
bpy.ops.outliner.orphans_purge(do_recursive=True)
nos=lambda m:m.node_tree and next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
def mistura(m,f,cor):
    T=m.node_tree; b=nos(m); o=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); tr=T.nodes.new('ShaderNodeBsdfTranslucent'); mx=T.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=f; e=b.inputs['Base Color']; mu=T.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mu.inputs[7].default_value=(*cor,1); e.links and T.links.new(e.links[0].from_socket,mu.inputs[6]); T.links.new(mu.outputs[2],tr.inputs[0]); T.links.new(b.outputs[0],mx.inputs[1]); T.links.new(tr.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o.inputs[0])
def molha(m,k=.7,r_=.24,esc=.55):   # o molhado do material: só o que olha para cima
    b=nos(m); T=m.node_tree; N,L=T.nodes,T.links; g=N.new('ShaderNodeNewGeometry'); se=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],se.inputs[0]); mr=N.new('ShaderNodeMapRange'); L.new(se.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=-.1; mr.inputs[2].default_value=.8; mr.inputs[3].default_value=.25*k; mr.inputs[4].default_value=k
    for ent,f in(('Roughness',r_),('Base Color',esc)):
        e=b.inputs[ent]; c=ent=='Base Color'; x=N.new('ShaderNodeMix'); x.data_type='RGBA' if c else 'FLOAT'; L.new(mr.outputs[0],x.inputs[0])
        if not e.links: continue
        if c: x.blend_type='MULTIPLY'; L.new(e.links[0].from_socket,x.inputs[6]); x.inputs[7].default_value=(f,f,f*1.02,1); L.new(x.outputs[2],e)
        else: L.new(e.links[0].from_socket,x.inputs[2]); x.inputs[3].default_value=f; L.new(x.outputs[0],e)
for m in list(bpy.data.materials):
    n=m.name.split('.')[0]
    if n.startswith('M_pf_vidro'): T=m.node_tree; b=nos(m); o_=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); lp=T.nodes.new('ShaderNodeLightPath'); tr=T.nodes.new('ShaderNodeBsdfTransparent'); mx=T.nodes.new('ShaderNodeMixShader'); T.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); T.links.new(b.outputs[0],mx.inputs[1]); T.links.new(tr.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o_.inputs[0])
    elif molhado and nos(m) and not n.startswith(('M_pf_f_','M_pf_aceso','M_pf_felpa','M_pf_azul','M_pf_cromo')): molha(m,1. if n.startswith('M_pf_chao') else .8,.10 if n.startswith('M_pf_chao') else .26)
    if n.startswith(('M_pf_felpa','M_pf_rede','M_pf_avental')) or n in('M_pf_camiseta','M_pf_calca','M_pf_meia'):   # o vermelho do vértice é "quanto está preso", não é cor: liga a textura direto
        T=m.node_tree; b=nos(m); i=next(x for x in T.nodes if x.type=='TEX_IMAGE' and '_cor' in x.image.name); T.links.new(i.outputs[0],b.inputs['Base Color'])
    if n in('M_pf_camiseta','M_pf_calca','M_pf_meia') or n.startswith(('M_pf_felpa','M_pf_rede')): mistura(m,.30,(1.2,1.1,.95))
    if n.startswith('M_pf_folha'): mistura(m,.38,(1.3,1.45,.6))
    if n=='M_pf_capa': mistura(m,.18,(1.2,1.2,1.1))
    if n=='M_pf_aceso_b': nos(m).inputs['Emission Strength'].default_value=70 if noite else 0.
s.render.engine='CYCLES'; c=s.cycles; c.samples=am; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=6; c.diffuse_bounces=3; c.transparent_max_bounces=12; c.transmission_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.resolution_x=W; s.render.resolution_y=H
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; N,L=wd.node_tree.nodes,wd.node_tree.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0])
def M(op,a,b=0):
    n=N.new('ShaderNodeMath'); n.operation=op
    for i,x in enumerate((a,b)): (L.new(x,n.inputs[i]) if hasattr(x,'links') else setattr(n.inputs[i],'default_value',x))
    return n.outputs[0]
z=M('MAXIMUM',sp.outputs[2],.03); cb=N.new('ShaderNodeCombineXYZ'); [L.new(M('DIVIDE',sp.outputs[i],M('ADD',z,.12)),cb.inputs[i]) for i in(0,1)]; nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.15; nz.inputs['Detail'].default_value=9; nz.inputs['Roughness'].default_value=.56; nz.inputs['Distortion'].default_value=.35; L.new(cb.outputs[0],nz.inputs[0])
nu=N.new('ShaderNodeMapRange'); nu.interpolation_type='SMOOTHSTEP'; L.new(nz.outputs[0],nu.inputs[0]); al=N.new('ShaderNodeValToRGB'); L.new(z,al.inputs[0]); e=al.color_ramp.elements; nc=N.new('ShaderNodeValToRGB'); L.new(nz.outputs[0],nc.inputs[0]); f=nc.color_ramp.elements; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(nu.outputs[0],mx.inputs[0]); L.new(al.outputs[0],mx.inputs[6]); L.new(nc.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],bg.inputs[0])
CEU=dict(meiodia=(.50,.68,(.62,.70,.78),(.13,.27,.52),(.92,.92,.92),(.42,.46,.52),1.0,.10),tarde=(.40,.62,(.80,.66,.50),(.16,.27,.46),(.86,.78,.70),(.25,.28,.34),.86,.52),noite=(.50,.75,(.050,.044,.044),(.010,.013,.021),(.040,.038,.040),(.016,.018,.024),.42,2.05),chuva=(.30,.55,(.075,.064,.056),(.026,.027,.031),(.066,.060,.057),(.028,.028,.031),.42,2.05))[modo]
nu.inputs[1].default_value,nu.inputs[2].default_value=CEU[:2]; e[0].position=.03; e[1].position=.55; f[0].position=.42; f[1].position=.72; [setattr(q,'color',(*k,1)) for q,k in zip((e[0],e[1],f[0],f[1]),CEU[2:6])]; bg.inputs[1].default_value=CEU[6]; s.view_settings.exposure=CEU[7]
def luz(p,w,cor,t=.03,tipo='POINT',alvo=None):
    d=bpy.data.lights.new('l',tipo); d.energy=w; d.color=cor; o=bpy.data.objects.new('l',d); o.location=p; s.collection.objects.link(o)
    if tipo=='SUN': d.angle=t
    else: d.shadow_soft_size=t
    if alvo is not None: o.rotation_euler=(V(alvo)-V(p)).to_track_quat('-Z','Y').to_euler()
sol=lambda az,el,w,cor,t:luz(V((math.sin(math.radians(az))*math.cos(math.radians(el)),-math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))))*30,w,cor,t,'SUN',(0,0,0))
if noite:
    for q in [l for e in EN for l in e['luzes']]: p=q['pos']; luz((p[0],-p[2],p[1]),q['lumens']*.075,q['cor'],q['raio_m'])
    os.environ.get('SEMFRENTE') or luz((.775,-.13,2.345),62,(1,.88,.73),.032); luz((15.6,-6.6,6.6),330,(.90,.95,1.),.12); luz((-5.4,-7.6,6.6),230,(.90,.95,1.),.12)
elif modo=='tarde': sol(-52,21,6.2,(1,.78,.54),.010)
else: sol(24,66,5.6,(1,.955,.88),.0093)
CAM=json.load(open(AF+'/cam.json')); k=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(k); s.camera=k; k.data.clip_start=.02
for q in quais: P,A_,l=CAM[q]; k.location=P; k.rotation_euler=(V(A_)-V(P)).to_track_quat('-Z','Y').to_euler(); k.data.lens=l; s.render.filepath=f'/tmp/pf/fi/f_{modo}_{q}.png'; bpy.ops.render.render(write_still=True); print('FOTO',modo,q,flush=True)
