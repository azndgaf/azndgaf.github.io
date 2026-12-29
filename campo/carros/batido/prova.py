import bpy,sys,numpy as np,math,bmesh
from mathutils import Vector
CASO=sys.argv[sys.argv.index('--')+1]; ANG=sys.argv[sys.argv.index('--')+2]; SAI=sys.argv[sys.argv.index('--')+3]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/tmp/amassa/tor-quintal-batido.glb')
obs=[o for o in bpy.data.objects if o.type=='MESH']
# mundo Blender: x=x, y=-Zgltf, z=Ygltf ; frente = -y

for o in obs:
    sk=o.data.shape_keys
    if sk:
        for k in sk.key_blocks:
            if k.name in CASO.split('+'): k.value=1
    if len(o.data.uv_layers)>1:
        me=o.data; u=np.empty(len(me.loops)*2,'f4'); me.uv_layers[-1].data.foreach_get('uv',u); u=u.reshape(-1,2); vi=np.empty(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',vi); y=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',y); y=y.reshape(-1,3)[:,1]+o.matrix_world.translation.y
        d=np.zeros(len(me.vertices),'f4'); d[vi]=(1-u[:,1]) if 'lado' in CASO else u[:,0]
        if 'frente' in CASO: d*=(y<0)*(.45 if 'leve' in CASO else 1)
        if 'tras' in CASO: d*=y>0
        if 'quina' in CASO:
            x=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',x); x=x.reshape(-1,3)[:,0]+o.matrix_world.translation.x; d*=np.clip(.3+x*1.2,0,1)
        at=me.attributes.new('dano','FLOAT','POINT'); at.data.foreach_set('value',d)
def mat(nm,**k):
    m=bpy.data.materials.get(nm); 
    if not m: return
    b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    for a,v in k.items():
        i=b.inputs[a.replace('_',' ')]
        for l in list(i.links): m.node_tree.links.remove(l)
        i.default_value=v
mat('pintura',Base_Color=(.42,.012,.016,1),Roughness=.32,Metallic=.0,Coat_Weight=1.,Coat_Roughness=.05)
def risca():
    m=bpy.data.materials['pintura']; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); N=nt.nodes.new; L=nt.links.new
    at=N('ShaderNodeAttribute'); at.attribute_name='dano'; tc=N('ShaderNodeTexCoord')
    mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3,38,30); L(tc.outputs['Object'],mp.inputs[0]); r=N('ShaderNodeTexNoise'); r.inputs['Scale'].default_value=1.6; r.inputs['Detail'].default_value=9; r.inputs['Roughness'].default_value=.72; L(mp.outputs[0],r.inputs['Vector'])
    r2=N('ShaderNodeTexNoise'); r2.inputs['Scale'].default_value=9; r2.inputs['Detail'].default_value=8; L(tc.outputs['Object'],r2.inputs['Vector'])
    def op(o,a,b):
        n=N('ShaderNodeMath'); n.operation=o
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: L(v,n.inputs[i])
        return n.outputs[0]
    f=op('ADD',op('MULTIPLY',at.outputs['Fac'],.27),op('ADD',op('MULTIPLY',r.outputs[0],.5),op('MULTIPLY',r2.outputs[0],.5)))
    def rampa(x,a,c): n=N('ShaderNodeMapRange'); n.inputs[1].default_value=a; n.inputs[2].default_value=c; L(x,n.inputs[0]); return n.outputs[0]
    prim=rampa(f,.835,.845); aco=rampa(f,.865,.875)
    m1=N('ShaderNodeMix'); m1.data_type='RGBA'; m1.inputs[6].default_value=(.42,.012,.016,1); m1.inputs[7].default_value=(.20,.20,.19,1); L(prim,m1.inputs[0]); m2=N('ShaderNodeMix'); m2.data_type='RGBA'; m2.inputs[7].default_value=(.34,.33,.32,1); L(m1.outputs[2],m2.inputs[6]); L(aco,m2.inputs[0]); L(m2.outputs[2],b.inputs['Base Color'])
    L(aco,b.inputs['Metallic']); co=op('SUBTRACT',1.0,prim); L(co,b.inputs['Coat Weight']); ro=N('ShaderNodeMapRange'); ro.inputs[3].default_value=.32; ro.inputs[4].default_value=.62; L(prim,ro.inputs[0]); L(ro.outputs[0],b.inputs['Roughness'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.0006; bp.invert=True; L(prim,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
risca()
def quebra(nm,lim):
    o=bpy.data.objects[nm]; ix={i for i,m in enumerate(o.data.materials) if m and m.name=='lente'}; bm=bmesh.new(); bm.from_mesh(o.data); r=np.random.default_rng(2); C=[f for f in bm.faces if f.material_index in ix]
    if C:
        P=np.array([f.calc_center_median() for f in C]); S=P[r.integers(0,len(P),26)]; k=np.argmin(((P[:,None]-S[None])**2).sum(2),1); fora=r.random(26)<lim
        bmesh.ops.delete(bm,geom=[f for f,j in zip(C,k) if fora[j]],context='FACES'); bm.to_mesh(o.data)
    bm.free()
mat('vidro',Base_Color=(.9,.95,.93,1),Roughness=.02,Transmission_Weight=1.)
mat('lente',Transmission_Weight=1.,Roughness=.03)
sc=bpy.context.scene; W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; bg=W.node_tree.nodes['Background']; bg.inputs[0].default_value=(.55,.62,.72,1); bg.inputs[1].default_value=.35
def area(l,r,s,e,c=(1,1,1)):
    d=bpy.data.lights.new('a','AREA'); d.size=s; d.size_y=s*.35; d.shape='RECTANGLE'; d.energy=e; d.color=c; o=bpy.data.objects.new('a',d); o.location=l; o.rotation_euler=(Vector(r)-Vector(l)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
area((-3.5,-6,4.2),(0,-1.2,.5),4,520); area((4.5,-3,2.6),(0,-1,.6),3,260,(1,.86,.7)); area((0,2,5),(0,0,.8),5,300,(.8,.9,1))
bpy.ops.mesh.primitive_plane_add(size=40); g=bpy.context.object; m=bpy.data.materials.new('chao'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.035,.036,.04,1); b.inputs['Roughness'].default_value=.38
nz=m.node_tree.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=140; bp=m.node_tree.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.006; m.node_tree.links.new(nz.outputs[0],bp.inputs['Height']); m.node_tree.links.new(bp.outputs[0],b.inputs['Normal']); g.data.materials.append(m)
if False:
    bpy.ops.mesh.primitive_cylinder_add(radius=.13,depth=6,location=(.12,-2.06+.52-.14,3),vertices=64); c=bpy.context.object; bpy.ops.object.shade_smooth(); mm=bpy.data.materials.new('conc'); mm.use_nodes=True; mm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.3,.29,.27,1); mm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.9; c.data.materials.append(mm)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
P={'tras':((2.9,4.1,1.6),(.1,1.0,.65),42),'lado':((4.6,-1.6,1.5),(.3,0,.62),40),'34':((3.0,-4.3,1.55),(.15,-1.15,.62),42),'34e':((-2.9,-4.2,1.6),(0,-1.1,.62),42),'perto':((1.7,-3.2,1.25),(.25,-1.45,.72),48)}[ANG]
co.location=P[0]; co.rotation_euler=(Vector(P[1])-Vector(P[0])).to_track_quat('-Z','Y').to_euler(); cam.lens=P[2]
sc.render.engine='CYCLES'; sc.cycles.samples=32; sc.cycles.use_denoising=True; sc.render.resolution_x=760; sc.render.resolution_y=480; sc.view_settings.view_transform='AgX'; sc.render.filepath=SAI; sc.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
