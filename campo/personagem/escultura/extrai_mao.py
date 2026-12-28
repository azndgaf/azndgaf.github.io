"""Tira o antebraço e a mão esquerda dos dois corpos da base (nível 3), em cm. python3 extrai_mao.py"""
__import__('os').makedirs('/home/claude/tmp/mao',exist_ok=True)
import bpy,numpy as np,sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
bpy.ops.wm.open_mainfile(filepath=''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../base/base-realista.blend')
for sx in('female','male'):
    o=bpy.data.objects[f'GEO-body_{sx}_realistic'];m=o.modifiers[0];m.levels=m.render_levels=3;W=np.array(o.matrix_world);e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;n=len(e.vertices)
    X=np.empty(n*3,'f4');e.vertices.foreach_get('co',X);X=X.reshape(-1,3).astype(float)@W[:3,:3].T;X=np.stack([X[:,0],X[:,2],-X[:,1]],1)*100
    L=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',L);F=L.reshape(-1,4);u=np.empty(len(e.loops)*2,'f4');e.uv_layers[0].data.foreach_get('uv',u);u=u.reshape(-1,4,2)
    s=1 if X[:,0].max()>25 else -1
    # braço esquerdo dela: x>0. ponta da mão = ponto mais longe do ombro
    k=X[:,0]>X[:,0].mean()+18;tip=X[X[:,0].argmax()];print(sx,'altura',np.ptp(X[:,1]),'x',X[:,0].min(),X[:,0].max())
    lo=(np.linalg.norm(X-tip,axis=1)<30)&(X[:,0]>X[:,0].mean()+14);f=lo[F].all(1);Fk=F[f];us=np.unique(Fk);nv=np.full(n,-1);nv[us]=np.arange(len(us));Y=X[us];Fk=nv[Fk]
    np.savez(f'/home/claude/tmp/mao/{sx}.npz',X=Y,F=Fk,uv=u[f]);print(Y.shape,Y.min(0),Y.max(0),np.unique(np.floor(u[f].mean(1)),axis=0,return_counts=True))
