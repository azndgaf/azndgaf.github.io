import bpy,pickle,numpy as np,sys; from mathutils import Vector as V_
v,f,O=pickle.load(open('dor.pkl','rb')); import json; J={k:np.array(x) for k,x in json.load(open('saida/corpo.json'))['juntas'].items()}
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; B=lambda p:(p[0],-p[2],p[1])
def mt(n,c,r=.5): m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; return m
ps=mt('p',(.30,.32,.35)); br=mt('b',(.62,.40,.28)); ou=mt('o',(.62,.40,.28)); ve=mt('v',(.7,.02,.02),.2)
me=bpy.data.meshes.new('t'); me.from_pydata([B(x) for x in v],[],f.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.materials.append(ps); X=[]
def cap(a,b,r1,r2,m):
    a,b=np.array(B(a)),np.array(B(b)); cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=6; cu.use_fill_caps=True; s=cu.splines.new('POLY'); s.points.add(1); s.points[0].co=(*a,1); s.points[1].co=(*b,1); s.points[0].radius=r1; s.points[1].radius=r2; cu.materials.append(m); o=bpy.data.objects.new('c',cu); sc.collection.objects.link(o)
    for p,r in((a,r1),(b,r2)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=24,ring_count=12); q=bpy.context.object; q.data.materials.append(m); bpy.ops.object.shade_smooth()
    return o
L=[o for o in O if '_p' in o]
for i,o in enumerate(L):
    dx=(i%5)*.72; dy=-(i//5)*.98; T=np.array([dx,dy,0]); t=bpy.data.objects.new('t',me); t.location=B(T); sc.collection.objects.link(t); S,E,W,P,Fp=[np.array(x)+T for x in o['_p']]; cap(S,E,.052,.040,br); cap(E,W,.040,.028,br); cap(W,P,.030,.036,br); cap(P,Fp,.034,.014,br); u='_l' if o['mao']=='direita' else '_r'; a,b,c=[J[k+u]+T for k in('upperarm','lowerarm','hand')]; cap(a,b,.050,.038,ou); cap(b,c,.038,.028,ou); cap(c,c+(c-b)*.6,.030,.016,ou)
ca=bpy.data.cameras.new('c'); ca.type='ORTHO'; ca.ortho_scale=3.70; c=bpy.data.objects.new('c',ca); sc.collection.objects.link(c); sc.camera=c; c.location=(1.44+1.1,-4,.86+.9); c.rotation_euler=(V_((1.44,0,.86))-c.location).to_track_quat('-Z','Y').to_euler()
for p,e,s in(((3,-5,4),500,2),((-3,-4,2),160,3)): l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; q=bpy.data.objects.new('l',l); q.location=p; q.rotation_euler=(V_((1.4,0,.8))-q.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.12,.13,.14,1); sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=True; sc.render.resolution_x=1700; sc.render.resolution_y=1000; sc.view_settings.view_transform='AgX'; sc.render.image_settings.file_format='JPEG'; sc.render.filepath='/home/claude/anat/saida/foto-mao-na-ferida.jpg'; bpy.ops.render.render(write_still=True)
