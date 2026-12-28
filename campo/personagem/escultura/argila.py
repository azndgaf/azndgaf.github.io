"""Barro no Cycles: python3 argila.py ela saida.png [vista...]"""
import bpy,numpy as np,sys,math,os
from mathutils import Vector
nome,saida=sys.argv[1:3];VI=sys.argv[3:] or ['frente','tres','perfil'];d=np.load(f'/home/claude/tmp/{nome}.npz');bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
vira=lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],1).astype('f4')
def malha(n,V,F,mat):
    m=bpy.data.meshes.new(n);m.vertices.add(len(V));m.vertices.foreach_set('co',vira(V).ravel());m.loops.add(len(F)*4);m.loops.foreach_set('vertex_index',F.astype('i4').ravel());m.polygons.add(len(F));m.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype='i4'));m.update();m.shade_smooth();m.materials.append(mat);o=bpy.data.objects.new(n,m);S.collection.objects.link(o);return o
def barro(n,c,r): m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Subsurface Weight'].default_value=.25;b.inputs['Subsurface Radius'].default_value=(1,.5,.35);b.inputs['Subsurface Scale'].default_value=.10;return m
M=barro('pele',(.52,.33,.265),.46);malha('pele',d['V'],d['F'],M);MO=barro('olho',(.60,.42,.35),.22)
for k in('eL','eR'):
    o=malha(k,d[k],d['eF'],MO);m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=3;e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;n=len(e.vertices);V=np.empty(n*3,'f4');e.vertices.foreach_get('co',V);V=V.reshape(-1,3);L=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',L);c=V.mean(0);q=V-c;R=np.linalg.norm(q,axis=1).mean();q/=np.linalg.norm(q,axis=1,keepdims=True)
    al=np.array([0,-1,.0]);al/=np.linalg.norm(al);an=np.arccos(np.clip(q@al,-1,1))*R;s=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    h=.035*s(.66,.30,an)-.05*s(.58,.30,an)-.15*s(.25,.17,an)
    bpy.data.objects.remove(o);F=L.reshape(-1,4);V=c+q*(R+h)[:,None];malha(k,np.stack([V[:,0],V[:,2],-V[:,1]],1),F,MO)
for c_ in d['car']:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=1,location=tuple(vira(c_[None])[0]));o=bpy.context.object;o.scale=(.30,.17,.12);o.data.shade_smooth();o.data.materials.append(M)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.030,.033,.040,1)
def luz(p,f,t,c):
    l=bpy.data.lights.new('l','AREA');l.energy=f;l.size=t;l.color=c;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector((0,2,-2))-Vector(p)).to_track_quat('-Z','Y').to_euler()
luz((-38,-48,34),34000,26,(1,.95,.88));luz((46,-40,2),12000,46,(.86,.92,1));luz((44,24,30),8000,30,(1,.97,.94));luz((-44,40,16),6000,22,(.85,.92,1))
S.render.engine='CYCLES';S.cycles.samples=int(os.environ.get('AM','48'));S.cycles.use_denoising=os.environ.get('LIMPA','1')=='1';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EXP','0'));S.render.use_persistent_data=True;S.render.image_settings.file_format='PNG';S.render.film_transparent=False
VS=dict(frente=((0,-70,-1.5),(0,4,-2.6),17.5),tres=((-46,-55,0),(-.6,4,-2.6),17.5),perfil=((-72,3,-1.5),(0,3.5,-2.6),17.5),olho=((-6,-26,1),(3.2,-1,.2),16),boca=((-9,-26,-6),(0,-3,-5.9),17),orelha=((40,-8,-1),(7,8,-3),16),nariz=((-14,-24,-6),(0,-3,-3),17),atras=((40,58,2),(0,6,-3),22))
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;W=int(os.environ.get('LADO','620'));a=saida.rsplit('.',1)[0]
for v in VI:
    p,t,g=VS[v];co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.angle=math.radians(g);S.render.resolution_x=W;S.render.resolution_y=int(W*(1.22 if v in('frente','tres','perfil','atras') else .8));S.render.filepath=f'{a}-{v}.png';bpy.ops.render.render(write_still=True)
