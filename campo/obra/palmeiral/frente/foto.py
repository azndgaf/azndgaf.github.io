# Fotos só com os arquivos da entrega, a sala do Interiores 2 e nada mais. python3 foto.py sol|noite LARG ALT AMOSTRAS cam,cam
import sys,os,json,math,random,glob; AF=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AF,AF+'/..']; import bpy,numpy as np; from mathutils import Vector as V; from sala import poe_sala
O=os.path.abspath(AF+'/../../../unreal/prontos/palmeiral-frente')+'/'; modo=sys.argv[1]; W,H,am=map(int,sys.argv[2:5]); quais=sys.argv[5].split(','); noite=modo=='noite'
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; [bpy.ops.import_scene.gltf(filepath=g) for g in sorted(glob.glob(O+'*.gltf'))]; poe_sala(O,noite); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('sala_quarto_')]
def nos(m): return m.node_tree and next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
def mistura(m,f,cor):   # pano e folha: a luz atravessa
    T=m.node_tree; b=nos(m); o=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); tr=T.nodes.new('ShaderNodeBsdfTranslucent'); mx=T.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=f; e=b.inputs['Base Color']; mu=T.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mu.inputs[7].default_value=(*cor,1); e.links and T.links.new(e.links[0].from_socket,mu.inputs[6]); T.links.new(mu.outputs[2],tr.inputs[0]); T.links.new(b.outputs[0],mx.inputs[1]); T.links.new(tr.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o.inputs[0])
def molha(m,k=.7,r_=.24):   # peça que não traz o molhado na textura: só o que olha para cima
    b=nos(m); T=m.node_tree; N,L=T.nodes,T.links; g=N.new('ShaderNodeNewGeometry'); se=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],se.inputs[0]); mr=N.new('ShaderNodeMapRange'); L.new(se.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=-.1; mr.inputs[2].default_value=.8; mr.inputs[3].default_value=.15*k; mr.inputs[4].default_value=k
    for ent,f in(('Roughness',r_),('Base Color',.55)):
        e=b.inputs[ent]; c=ent=='Base Color'; x=N.new('ShaderNodeMix'); x.data_type='RGBA' if c else 'FLOAT'; L.new(mr.outputs[0],x.inputs[0])
        if not e.links: continue
        if c: x.blend_type='MULTIPLY'; L.new(e.links[0].from_socket,x.inputs[6]); x.inputs[7].default_value=(f,f,f*1.02,1); L.new(x.outputs[2],e)
        else: L.new(e.links[0].from_socket,x.inputs[2]); x.inputs[3].default_value=f; L.new(x.outputs[0],e)
for m in list(bpy.data.materials):
    n=m.name.split('.')[0]
    if n in('M_pf_cimento','M_pf_barro','M_pf_madeira','M_pf_ferro','M_pf_casca','M_pf_zinco','M_pf_tijolo'): molha(m,.75 if n!='M_pf_casca' else .4)
    if n.startswith('M_pf_vidro'):   # vidro fino deixa a luz passar
        T=m.node_tree; b=nos(m); o_=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); lp=T.nodes.new('ShaderNodeLightPath'); tr=T.nodes.new('ShaderNodeBsdfTransparent'); mx=T.nodes.new('ShaderNodeMixShader'); T.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); T.links.new(b.outputs[0],mx.inputs[1]); T.links.new(tr.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o_.inputs[0])
    if n=='M_pf_roupa': mistura(m,.42,(1.25,1.12,.95))
    if n=='M_pf_folha': molha(m,.5,.30); mistura(m,.38,(1.3,1.45,.6))
    if n=='M_pf_aceso_b': nos(m).inputs['Emission Strength'].default_value=70 if noite else 0.
s.render.engine='CYCLES'; c=s.cycles; c.samples=am; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=7; c.diffuse_bounces=4; c.transparent_max_bounces=12; c.transmission_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.resolution_x=W; s.render.resolution_y=H
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; N,L=wd.node_tree.nodes,wd.node_tree.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0])
# céu: nuvem rasgada em perspectiva, fundo que muda com a altura
def M(op,a,b=0,c_=None):
    n=N.new('ShaderNodeMath'); n.operation=op
    for i,x in enumerate((a,b)+((c_,) if c_ is not None else ())): (L.new(x,n.inputs[i]) if hasattr(x,'links') else setattr(n.inputs[i],'default_value',x))
    return n.outputs[0]
z=M('MAXIMUM',sp.outputs[2],.03); cb=N.new('ShaderNodeCombineXYZ'); L.new(M('DIVIDE',sp.outputs[0],M('ADD',z,.12)),cb.inputs[0]); L.new(M('DIVIDE',sp.outputs[1],M('ADD',z,.12)),cb.inputs[1]); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.15; nz.inputs['Detail'].default_value=9; nz.inputs['Roughness'].default_value=.56; nz.inputs['Distortion'].default_value=.35; L.new(cb.outputs[0],nz.inputs[0])
nu=N.new('ShaderNodeMapRange'); nu.interpolation_type='SMOOTHSTEP'; L.new(nz.outputs[0],nu.inputs[0]); nu.inputs[1].default_value=.40; nu.inputs[2].default_value=.62; al=N.new('ShaderNodeValToRGB'); L.new(z,al.inputs[0]); e=al.color_ramp.elements; nc=N.new('ShaderNodeValToRGB'); L.new(nz.outputs[0],nc.inputs[0]); f=nc.color_ramp.elements; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(nu.outputs[0],mx.inputs[0]); L.new(al.outputs[0],mx.inputs[6]); L.new(nc.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],bg.inputs[0])
if noite: e[0].position=.03; e[0].color=(.060,.050,.044,1); e[1].position=.5; e[1].color=(.012,.014,.019,1); f[0].position=.45; f[0].color=(.050,.047,.046,1); f[1].position=.75; f[1].color=(.018,.019,.023,1); bg.inputs[1].default_value=.42; s.view_settings.exposure=2.05
else: e[0].position=.03; e[0].color=(.80,.66,.50,1); e[1].position=.55; e[1].color=(.16,.27,.46,1); f[0].position=.42; f[0].color=(.86,.78,.70,1); f[1].position=.70; f[1].color=(.25,.28,.34,1); bg.inputs[1].default_value=.86; s.view_settings.exposure=.52
def luz(p,w,cor,t=.03,tipo='POINT',alvo=None,ang=1.2):
    d=bpy.data.lights.new('l',tipo); d.energy=w; d.color=cor; o=bpy.data.objects.new('l',d); o.location=p; s.collection.objects.link(o)
    if tipo=='AREA': d.size=t
    elif tipo=='SUN': d.angle=t
    else: d.shadow_soft_size=t
    if tipo=='SPOT': d.spot_size=ang; d.spot_blend=.8
    if alvo is not None: o.rotation_euler=(V(alvo)-V(p)).to_track_quat('-Z','Y').to_euler()
if noite: luz((.775,-.13,2.345),62,(1,.88,.73),.032); luz((9.5,-9.,6.2),210,(.90,.95,1.),.12); luz((1.9,2.0,5.0),7,(1,.74,.46),.05)
else: A=math.radians(56); E=math.radians(19.5); d=V((math.sin(A)*math.cos(E),-math.cos(A)*math.cos(E),math.sin(E))); luz(d*30,6.2,(1,.80,.58),.010,'SUN',(0,0,0))
CAM={'1':((2.10,-5.75,1.60),(2.16,0,1.10),29),'2':((3.85,-3.95,1.50),(1.05,-.2,1.28),30),'3':((2.02,-4.18,1.55),(2.13,0,1.40),28),'p1':((1.95,-1.15,1.45),(1.72,0,1.42),45),'p2':((3.2,-1.7,1.0),(3.65,0,.45),38),'p3':((2.45,-2.2,1.62),(3.85,-.9,1.72),42),'p4':((1.5,-1.25,.85),(2.6,-.15,.33),40)}
if os.path.exists(AF+'/cam.json'): CAM.update(json.load(open(AF+'/cam.json')))
k=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(k); s.camera=k; k.data.clip_start=.02
for q in quais: P,A_,l=CAM[q]; k.location=P; k.rotation_euler=(V(A_)-V(P)).to_track_quat('-Z','Y').to_euler(); k.data.lens=l; s.render.filepath=f'/tmp/pf/f_{modo}_{q}.png'; bpy.ops.render.render(write_still=True); print('FOTO',modo,q,flush=True)
