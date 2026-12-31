# Doze portões lado a lado no sol, em duas fileiras de seis. python3 foto_doze.py saida largura amostras fileira [antes]
import sys,os; AK=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AK); import bpy,math; from mathutils import Vector as V; import portoes as K,cores as CR,perto
out,W,am,f=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); antes=len(sys.argv)>5
IDX=[3,1,7,4,18,23, 14,8,0,10,17,13][f*6:f*6+6]; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
def liso(n,c,r): m=bpy.data.materials.new(n); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; return m
def cx(a,b,m): bpy.ops.mesh.primitive_cube_add(size=1,location=[(p+q)/2 for p,q in zip(a,b)]); o=bpy.context.object; o.scale=[q-p for p,q in zip(a,b)]; o.data.materials.append(m); return o
reb=liso('reboco',(.46,.42,.36),.92); x=0
for i in IDX:
    r=CR.RECEITA[i]; d=r['desenho']; k=dict(K.MED[d]); obs,D=K.monta(d,i,**k); L,H=k['L'],k['H']
    for o in obs:
        q=o['mat']; a={z:r[z] for z in('cor','velha','idade','metal','limo','lustro','camada')} if q=='ferro' else dict(K.FIXO[q]); n=f'{i}_{o.name}'; o.data.materials.clear(); o.data.materials.append(K.material(n,**a) if antes else perto.material(n,peca=o.name,desenho=d,L=L,H=H,acab=None if q=='ferro' else q,**a))
    for o in obs: o.location.x+=x; o.name=f'g{i}'
    cx((x+L,-.1,-.05),(x+L+.35,.14,2.55),reb); x+=L+.35
cx((-.35,-.1,-.05),(0,.14,2.55),reb); cx((-6,.14,2.40),(x+6,.4,3.3),reb); cx((-6,-9,-.3),(x+6,3,-.01),liso('calcada',(.33,.31,.28),.9)); cx((-6,1.5,-.1),(x+6,1.7,4),liso('fundo',(.35,.32,.27),.95)); cx((-6,-13,0),(x+6,-12.6,4.5),liso('frente',(.44,.30,.19),.9))
ca=bpy.data.cameras.new('c'); c=bpy.data.objects.new('c',ca); s.collection.objects.link(c); s.camera=c; ca.type='ORTHO'; ca.ortho_scale=x+.7; c.location=(x/2-2.2,-11,2.6); di=V((x/2,0,1.33))-c.location; c.rotation_euler=di.to_track_quat('-Z','Y').to_euler()
l=bpy.data.lights.new('s','SUN'); l.energy=4.6; l.angle=.0093; l.color=(1,.94,.85); q=bpy.data.objects.new('s',l); q.rotation_euler=(-V((-.55,-.62,.72))).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(q)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(.42,.58,.85,1); bg.inputs[1].default_value=.75
s.render.engine='CYCLES'; y=s.cycles; y.samples=am; y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.denoiser='OPENIMAGEDENOISE'; y.max_bounces=4; s.render.resolution_x=W; s.render.resolution_y=int(W*.165); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=-.3; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=93; s.render.filepath=out; bpy.ops.render.render(write_still=True)
