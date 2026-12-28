"""Tira o busto da base (nível 3 da multires) para numpy, em cm, origem no meio dos olhos, x lado (esquerda dela +), y alto, z frente.
python3 extrai.py female|male"""
import bpy,numpy as np,sys,os
sx=sys.argv[1] if len(sys.argv)>1 else 'female';A=os.path.dirname(os.path.abspath(__file__));bpy.ops.wm.open_mainfile(filepath=A+'/../base/base-realista.blend')
o=bpy.data.objects[f'GEO-body_{sx}_realistic'];m=o.modifiers[0];m.levels=m.render_levels=3;W=np.array(o.matrix_world)
dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg).data;n=len(e.vertices)
X=np.empty(n*3,'f4');e.vertices.foreach_get('co',X);X=X.reshape(-1,3).astype(float)@W[:3,:3].T+W[:3,3];L=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',L);F=L.reshape(-1,4)
u=np.empty(len(e.loops)*2,'f4');e.uv_layers[0].data.foreach_get('uv',u);u=u.reshape(-1,4,2)
E=[]
for s in 'LR':
    q=bpy.data.objects[f'GEO-body_{sx}_realistic.eye.{s}'];w=np.array(q.matrix_world);v=np.array([p.co for p in q.data.vertices])@w[:3,:3].T+w[:3,3];E.append((v,np.array([list(p.vertices) for p in q.data.polygons if len(p.vertices)==4])))
c=(E[0][0].mean(0)+E[1][0].mean(0))/2;vira=lambda v:(lambda q:np.stack([q[:,0],q[:,2],-q[:,1]],1)*100)(v-c)
X=vira(X);k=X[F][:,:,1].min(1)>-30;F0=np.nonzero(k)[0];F=F[k];us=np.unique(F);nv=np.full(n,-1);nv[us]=np.arange(len(us))
np.savez(f'/home/claude/tmp/base_{sx}.npz',X=X[us],F=nv[F],uv=u[F0],id=us,eL=vira(E[0][0]),eR=vira(E[1][0]),eF=E[0][1],c=c)
print(sx,'busto',len(us),'faces',len(F),'olho',vira(E[0][0]).mean(0),'raio',np.ptp(vira(E[0][0]),0)/2)
