# Fotos feitas SÓ com os arquivos exportados. Uso: foto.py noite|dia largura altura amostras cameras
import bpy,sys,os,json,math,random,numpy as np,glob; from mathutils import Vector as V
AQ=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AQ+'/../../unreal/prontos/palmeiral-fora')+'/'; modo=sys.argv[1]; W,H,am=map(int,sys.argv[2:5]); quais=sys.argv[5]; noite=modo=='noite'
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; de={}
for g in sorted(glob.glob(O+'*.gltf')):
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g); [de.__setitem__(o.name,os.path.basename(g)[:-5]) for o in set(bpy.data.objects)-a]
# a sala dele: os arquivos do Interiores 2, no lugar que o encaixe diz
sys.path.insert(0,AQ); from sala import poe_sala; poe_sala(O,noite)
FORA={'casas','patio','plantas','mexe','soltos','fundo'}
def dois(m): pass
feito={}
def molha(m,forca):   # estado molhado: escurece e alisa o que olha para cima, e menos o que está em pé
    n=m.name+'_m'
    if n in bpy.data.materials: return bpy.data.materials[n]
    q=m.copy(); q.name=n; t=q.node_tree; N,L=t.nodes,t.links; p=next((x for x in N if x.type=='BSDF_PRINCIPLED'),None)
    if not p or m.name.startswith('M_pf_poca') or p.inputs['Transmission Weight'].default_value>0 or p.inputs['Emission Strength'].default_value>1: return q
    if m.name.startswith('M_pf_cimento') and noite: [setattr(x.inputs['Strength'],'default_value',2.4) for x in N if x.type=='NORMAL_MAP']
    g=N.new('ShaderNodeNewGeometry'); se=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],se.inputs[0]); r=N.new('ShaderNodeMapRange'); L.new(se.outputs[2],r.inputs[0]); r.inputs[1].default_value=-.2; r.inputs[2].default_value=.75; r.inputs[3].default_value=.22*forca; r.inputs[4].default_value=1.*forca
    for ent,f in(('Roughness',.13),('Base Color',.52)):
        e=p.inputs[ent]; c=ent=='Base Color'; x=N.new('ShaderNodeMix'); x.data_type='RGBA' if c else 'FLOAT'; L.new(r.outputs[0],x.inputs[0])
        if c: x.blend_type='MULTIPLY'; (L.new(e.links[0].from_socket,x.inputs[6]) if e.links else setattr(x.inputs[6],'default_value',e.default_value)); x.inputs[7].default_value=(f,f*1.0,f*1.02,1); L.new(x.outputs[2],e)
        else: (L.new(e.links[0].from_socket,x.inputs[2]) if e.links else setattr(x.inputs[2],'default_value',e.default_value)); x.inputs[3].default_value=f; L.new(x.outputs[0],e)
    return q
for o in bpy.data.objects:
    if o.type=='MESH' and de.get(o.name) in FORA:
        for l in o.material_slots:
            if l.material: l.material=molha(l.material,1. if noite else .55)
for m in bpy.data.materials:   # vidro fino: não engole luz
    b=m.node_tree and next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if b and m.name.startswith(('M_pf_vidro','M_pf_fibra')): b.inputs['IOR'].default_value=1.12 if 'fibra' in m.name else 1.45; m.use_nodes=True
    if b and m.name.startswith('M_pf_aceso') and not noite: b.inputs['Emission Strength'].default_value*=.35
if not noite:   # de dia, lâmpada de fora apagada
    ap=bpy.data.materials.new('apagada'); ap.use_nodes=True; ap.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.8,.79,.75,1); ap.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.2
    for o in bpy.data.objects:
        if o.name.startswith(('aceso_lampada_b','aceso_globo_a','aceso_refletor','aceso_muro')): [setattr(l,'material',ap) for l in o.material_slots]
s.render.engine='CYCLES'; c=s.cycles; c.samples=am; c.use_denoising=True; c.max_bounces=7; c.transmission_bounces=6; c.transparent_max_bounces=12; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.resolution_x=W; s.render.resolution_y=H; s.render.image_settings.file_format='PNG'
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; N,L=wd.node_tree.nodes,wd.node_tree.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); nz=N.new('ShaderNodeTexNoise'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,4.5); L.new(tc.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],nz.inputs[0]); nz.inputs['Detail'].default_value=6; cr=N.new('ShaderNodeValToRGB'); L.new(nz.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],bg.inputs[0]); e=cr.color_ramp.elements
if noite: e[0].position=.32; e[0].color=(.044,.046,.052,1); e[1].position=.72; e[1].color=(.098,.100,.106,1); bg.inputs[1].default_value=.20; s.view_settings.exposure=1.9
else: e[0].position=.30; e[0].color=(.50,.55,.62,1); e[1].position=.70; e[1].color=(.92,.94,.96,1); bg.inputs[1].default_value=1.05; s.view_settings.exposure=.62
CAMP=None
if noite:   # pingo que anela a poça (na Unreal é o pacote prontos/chuva)
    for m in bpy.data.materials:
        if m.name.startswith('M_pf_poca'):
            t=m.node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); tc_=t.nodes.new('ShaderNodeTexCoord'); vo=t.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=7; t.links.new(tc_.outputs['Object'],vo.inputs['Vector']); w_=t.nodes.new('ShaderNodeMath'); w_.operation='MULTIPLY'; w_.inputs[1].default_value=46; t.links.new(vo.outputs['Distance'],w_.inputs[0]); si=t.nodes.new('ShaderNodeMath'); si.operation='SINE'; t.links.new(w_.outputs[0],si.inputs[0]); fa=t.nodes.new('ShaderNodeMapRange'); t.links.new(vo.outputs['Distance'],fa.inputs[0]); fa.inputs[1].default_value=0; fa.inputs[2].default_value=.45; fa.inputs[3].default_value=1; fa.inputs[4].default_value=0; mu_=t.nodes.new('ShaderNodeMath'); mu_.operation='MULTIPLY'; t.links.new(si.outputs[0],mu_.inputs[0]); t.links.new(fa.outputs[0],mu_.inputs[1]); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.0022; t.links.new(mu_.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
def luz(p,w,cor,t=.03,al=None,tipo='POINT',ang=None):
    d=bpy.data.lights.new('l',tipo); d.energy=w; d.color=cor
    if tipo=='AREA': d.size=t
    else: d.shadow_soft_size=t
    if tipo=='SPOT': d.spot_size=ang; d.spot_blend=.5
    o=bpy.data.objects.new('l',d); o.location=p; s.collection.objects.link(o)
    if al is not None: o.rotation_euler=(V(al)-V(p)).to_track_quat('-Z','Y').to_euler()
J=json.load(open(O+'luzes.json'))
for l in J['luzes']:
    if noite or l['dia']: x,y,z=l['pos']; p=(x,-z,y); a=l.get('alvo'); luz(p,l['watts_blender']*(1 if noite else .5),l['cor'],l['raio'],(a[0],-a[2],a[1]) if a else None,l.get('tipo','POINT'),l.get('angulo'))
if noite:   # chuva: risca só onde há lâmpada; pingo que bate; fio d'água do beiral
    R=random.Random(4); vs=[];f=[]
    CP=[(14.6,-5.6),(1.0,-4.9)]
    def ris(x,y,z,l,w,dx=.02):
        if min(math.hypot(x-a,y-b) for a,b in CP)<2.2: return
        b=len(vs); vs.extend([(x-w,y,z),(x+w,y,z),(x+w+dx,y+.004,z+l),(x-w+dx,y+.004,z+l)]); f.append((b,b+1,b+2,b+3))
    for _ in range(9000): ris(R.uniform(-6,18.4),R.uniform(-7.4,-1.1),R.uniform(.1,5.0),R.uniform(.05,.15),.0008)
    for k in range(230): x=R.uniform(-.05,10.9); ris(x,-.60+R.gauss(0,.006),R.uniform(.05,2.45),R.uniform(.015,.05),.0009,0)
    for k in range(120): x=R.uniform(11.,15.8); ris(x,-.63,R.uniform(.05,2.6),R.uniform(.015,.05),.0009,0)
    me=bpy.data.meshes.new('chuva'); me.from_pydata(vs,[],f); o=bpy.data.objects.new('chuva',me); s.collection.objects.link(o); m=bpy.data.materials.new('chuva'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.05; b.inputs['IOR'].default_value=1.33; b.inputs['Alpha'].default_value=.55; me.materials.append(m)
CAM={'0':((14.6,-5.6,1.62),(6.5,-.2,1.45),35),'1':((1.0,-4.9,1.62),(8.6,-.1,1.42),35),'2':((7.35,-6.6,1.60),(7.25,0,1.62),35),'3':((11.8,-3.1,1.55),(14.4,-.3,1.35),35),'4':((3.9,-3.3,1.55),(1.9,0,1.35),35),'5':((6.9,-2.7,1.5),(5.75,0,1.35),35)}
if os.path.exists(AQ+'/cam.json'): CAM.update(json.load(open(AQ+'/cam.json')))
k=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(k); s.camera=k; k.data.clip_start=.02
for q in quais.split(','): P,A,l=CAM[q]; k.location=P; k.rotation_euler=(V(A)-V(P)).to_track_quat('-Z','Y').to_euler(); k.data.lens=l; s.render.filepath=f'/tmp/pf/{modo}_{q}.png'; bpy.ops.render.render(write_still=True); print('FOTO',modo,q,flush=True)
