import bpy,struct,time,numpy as np; bpy.ops.wm.read_factory_settings(use_empty=True)
from pessoa import *
S=bpy.context.scene; ATE=18.4; raiz,arm,corpo,cab=monta(ate=ATE); N=int(q(ATE)); t=time.time(); D={'corpo':[],'cab':[]}; malha={}
cab.modifiers['sub'].levels=0
for f in range(-14,N+1):
    S.frame_set(f)
    if f<1: continue
    dg=bpy.context.evaluated_depsgraph_get()
    for n,o in(('corpo',corpo),('cab',cab)):
        e=o.evaluated_get(dg); m=e.to_mesh(); a=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',a); a=a.reshape(-1,3); M=np.array(e.matrix_world); a=a@M[:3,:3].T+M[:3,3]; D[n].append(a.astype(np.float32))
        if f==1: x=bpy.data.meshes.new_from_object(e); malha[n]=x
        e.to_mesh_clear()
    if f%12==0: print(f,round(time.time()-t),D['corpo'][-1].min(0).round(2),D['corpo'][-1].max(0).round(2),flush=True)
for n in D:
    A=np.stack(D[n]); open(n+'.pc2','wb').write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,A.shape[1],1.0,1.0,A.shape[0])+A.tobytes()); print(n,A.shape)
# só a malha limpa vai para a cena final
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
for n,m in malha.items():
    o=bpy.data.objects.new(n,m); S.collection.objects.link(o); m.vertices.foreach_set('co',D[n][0].ravel()); m.materials.clear()
bpy.data.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath='/home/claude/filme/pessoa.blend',compress=True)
