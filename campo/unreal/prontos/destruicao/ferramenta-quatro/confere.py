# Lata dentro do pneu, com a roda onde a batida a deixou: conta ponto e centro de triangulo que entram mais de 4 mm.  python3 confere.py arquivo.glb
import os,sys; arq=os.path.abspath(sys.argv[1]); os.environ['CARRO']=os.path.basename(arq).replace('-destruicao.glb','')
from comum import *
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=arq); O=[o for o in malhas() if o.data.shape_keys]
def pts(o,n):
    k=o.data.shape_keys.key_blocks.get(n) or o.data.shape_keys.key_blocks[0]; a=np.empty(len(k.data)*3); k.data.foreach_get('co',a); R=np.array(o.matrix_world); return a.reshape(-1,3)@R[:3,:3].T+R[:3,3]
def tri(o): o.data.calc_loop_triangles(); f=np.empty(len(o.data.loop_triangles)*3,'i4'); o.data.loop_triangles.foreach_get('vertices',f); return f.reshape(-1,3)
F={o.name:tri(o) for o in O}; tot=0; chao=0
for n in sorted({k.name for o in O for k in o.data.shape_keys.key_blocks[1:]}):
    W_={}
    for o in O:
        if o.name in RODAS:
            X,Y=pts(o,'Basis'),pts(o,n); a,b=X.mean(0),Y.mean(0); U,_,V=np.linalg.svd((X-a).T@(Y-b)); R=V.T@np.diag([1,1,np.sign(np.linalg.det(V.T@U.T))])@U.T; W_[o.name]=(R,a,b); chao=min(chao,Y[:,2].min())
    for o in O:
        if o.name in RODAS or not o.data.shape_keys.key_blocks.get(n): continue
        m=lambda X:np.concatenate([X,X[F[o.name]].mean(1)]); X,Y=m(pts(o,'Basis')),m(pts(o,n))
        for w,(R,a,b) in W_.items():
            c,r,l=RODAS[w]; d=lambda q:np.minimum(r-np.hypot(q[:,1],q[:,2]),l/2-np.abs(q[:,0])); A,B=d(X-c),d((Y-b)@R+a-c); g=(B>.004)&(A<.002)
            if g.any(): tot+=int(g.sum()); g.sum()>8 and print('  ',n,o.name,w,int(g.sum()),'pontos,',round(B[g].max()*1e3),'mm')
print(os.environ['CARRO'],'pontos de lata dentro de pneu:',tot,'| pneu abaixo do chao:',round(-chao*1e3),'mm')
