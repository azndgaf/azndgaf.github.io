import bpy,numpy as np
A='/home/claude/jogo/campo/personagem/base/base-realista.blend';bpy.ops.wm.open_mainfile(filepath=A)
for n,sx in(('ela','female'),('ele','male')):
    o=bpy.data.objects[f'GEO-body_{sx}_realistic'];m=o.modifiers[0];m.levels=2;W=np.array(o.matrix_world);c=np.load(f'/home/claude/tmp/base_{sx}.npz')['c'];e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;V=np.empty(len(e.vertices)*3,'f4');e.vertices.foreach_get('co',V);X=V.reshape(-1,3)@W[:3,:3].T+W[:3,3];q=X-c;X=np.stack([q[:,0],q[:,2],-q[:,1]],1)*100;L=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',L);F=L.reshape(-1,4);k=X[F][:,:,1].min(1)>-75;F=F[k];u=np.unique(F);nv=np.full(len(X),-1);nv[u]=np.arange(len(u));np.savez(f'/home/claude/tmp/ret/corpo2_{n}.npz',X=X[u],F=nv[F]);X=X[u]
    print(n,len(u)); 
    for f0 in(-24,-28,-32,-40,-50,-60): 
        k=(np.abs(X[:,1]-f0)<.6);xs=np.sort(X[k][:,0]);g=np.nonzero(np.diff(xs)>1.2)[0];print(f0,'vaos em x',xs[g].round(1),xs[g+1].round(1),'z',X[k][:,2].min().round(1),X[k][:,2].max().round(1))
