import bpy,sys,math,random,json,base64,numpy as np
from mathutils import Euler,Vector
B='/home/claude/azndgaf.github.io/campo/interiores/provador/caio/'
def cai(peca,semente,alvo,quadros=230):
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(semente)
    bpy.ops.import_scene.gltf(filepath=B+peca+'.glb'); sc=bpy.context.scene; sc.gravity=(0,0,-9.81)
    ms=[o for o in sc.objects if o.type=='MESH']; o=max(ms,key=lambda m:len(m.data.vertices))
    me=o.data.copy(); 
    for m in list(o.modifiers): o.modifiers.remove(m)
    W=o.matrix_world.copy()
    for q in list(sc.objects):
        bpy.data.objects.remove(q)
    o=bpy.data.objects.new(peca,me); sc.collection.objects.link(o); me.transform(W); bpy.context.view_layer.objects.active=o; o.select_set(True)
    if me.shape_keys: o.shape_key_clear()
    # solda costura e afina a malha
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=.008); b.to_mesh(me); b.free()
    n=len(me.polygons)
    if False:
        d=o.modifiers.new('d','DECIMATE'); d.ratio=9000/n; bpy.ops.object.modifier_apply(modifier='d')
    c=sum((v.co for v in me.vertices),Vector())/len(me.vertices)
    for v in me.vertices: v.co-=c
    print('tam',[round(max(v.co[i] for v in me.vertices)-min(v.co[i] for v in me.vertices),2) for i in range(3)],len(me.vertices),flush=True)
    r=Euler(((random.choice([-1,1])*math.pi*.42 if peca in('jeans','bermuda') else random.choice([0,math.pi]))+random.uniform(-.9,.9),random.uniform(-.9,.9),random.uniform(0,6.28))).to_matrix().to_4x4(); me.transform(r)
    # amassa um pouco antes de soltar: quem tira a roupa solta ela embolada
    z=min(v.co.z for v in me.vertices)
    for v in me.vertices: v.co.z+=.03-z
    bpy.ops.mesh.primitive_plane_add(size=6); ch=bpy.context.object; ch.modifiers.new('c','COLLISION'); ch.collision.thickness_outer=.004; ch.collision.cloth_friction=18
    bpy.context.view_layer.objects.active=o
    cl=o.modifiers.new('p','CLOTH'); s=cl.settings; s.quality=10; s.mass=.25 if peca!='jeans' else .5; s.tension_stiffness=s.compression_stiffness=14 if peca!='jeans' else 18; s.shear_stiffness=6; s.bending_stiffness=.12 if peca=='camiseta' else .2; s.air_damping=1.2
    if peca=='jeans': quadros=300; s.bending_stiffness=.03; s.tension_stiffness=12; s.compression_stiffness=4; s.shear_stiffness=3; s.air_damping=.4
    s.use_internal_springs=False
    q=cl.collision_settings; q.use_self_collision=True; q.self_distance_min=.004; q.distance_min=.004; q.collision_quality=3
    cl.point_cache.frame_end=quadros
    for f in range(1,quadros+1): sc.frame_set(f)
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); ev=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=ev; me=ev
    d=o.modifiers.new('d','DECIMATE'); d.ratio=min(1,alvo/len(me.polygons)); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='d')
    t=o.modifiers.new('t','TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t'); me=o.data
    for p in me.polygons: p.use_smooth=True
    P=np.array([v.co[:] for v in me.vertices]); N=np.array([v.normal[:] for v in me.vertices]); I=np.array([p.vertices[:] for p in me.polygons]); uv=me.uv_layers.active
    U=np.zeros((len(P),2))
    if uv:
        for l in me.loops: U[l.vertex_index]=uv.data[l.index].uv[:]
    P=P[:,[0,2,1]]*[1,1,-1]; N=N[:,[0,2,1]]*[1,1,-1]; P[:,[0,2]]-=(P[:,[0,2]].max(0)+P[:,[0,2]].min(0))/2; P[:,1]-=P[:,1].min()
    print(peca,semente,len(P),len(I),'caixa',P.min(0).round(2),P.max(0).round(2),flush=True); return P,N,U,I
if __name__=='__main__':
    n,k=sys.argv[1],int(sys.argv[2]); P,N,U,I=cai(n,k,int(sys.argv[3])); np.savez(f'/tmp/aj/largada-{n}-{k}.npz',P=P,N=N,U=U,I=I)
