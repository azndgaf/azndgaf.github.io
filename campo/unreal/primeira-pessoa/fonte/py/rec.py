import bpy,numpy as np,sys; from mathutils import Vector
z=np.load('/tmp/pv/corpo.npz'); X=z['X'].astype(float); F=z['F']; uv=z['uv']; cx=(X[:,0].min()+X[:,0].max())/2
k=X[:,0]>cx+.17; f=k[F].all(1); Fk=F[f]; us=np.unique(Fk); nv=-np.ones(len(X),int); nv[us]=np.arange(len(us)); Y=X[us]; Fk=nv[Fk]; uvk=uv[f]
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
e=np.r_[Fk[:,[0,1]],Fk[:,[1,2]],Fk[:,[2,3]]]; n,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(Y),)*2)); t=Y[:,0].argmax()
g=l==l[t]; print(n,g.sum()); fg=g[Fk].all(1); Fk=Fk[fg]; uvk=uvk[fg]; us=np.nonzero(g)[0]; nv=-np.ones(len(Y),int); nv[us]=np.arange(len(us)); Y=Y[us]; Fk=nv[Fk]
np.savez('/tmp/pv/braco0.npz',X=Y,F=Fk,uv=uvk); print(Y.min(0),Y.max(0),len(Y),'uv',uvk.reshape(-1,2).min(0),uvk.reshape(-1,2).max(0))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=bpy.data
me=D.meshes.new('b'); me.from_pydata(Y.tolist(),[],Fk.tolist()); me.shade_smooth(); o=D.objects.new('b',me); sc.collection.objects.link(o)
