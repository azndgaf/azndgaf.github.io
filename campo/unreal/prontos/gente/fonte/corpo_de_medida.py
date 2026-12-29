"""Corpo sem cabeça em que a roupa foi costurada: python3 corpo_de_medida.py ela|ele saida.glb"""
import bpy,numpy as np,sys,os,math,cv2
from mathutils import Vector
from scipy.spatial import cKDTree
n,saida=sys.argv[1:3];vistas='';T='/home/claude/tmp/ret/';sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;V3=lambda P:np.stack([P[...,0],-P[...,2],P[...,1]],-1)/100
b=np.load(T+f'corpo3_{n}.npz');bq=np.load(T+f'base_{n}.npz');X=b['X'].astype(float);e,i=cKDTree(bq['X']).query(X);X=np.where((e<.3)[:,None],X+(bq['Q'][i]-bq['X'][i])*sm(.3,0,e)[:,None],X)
XO=X.copy();KO=cKDTree(XO);fa=np.nonzero((X[:,2]>-7)&(X[:,1]<7)&(X[:,1]>-12.5)&(np.abs(X[:,0])<8))[0];k=cKDTree(X[fa]);A=X[fa].copy();w_=sm(-6.5,-3.5,A[:,2])*sm(6.5,4.5,A[:,1])*sm(-12.3,-10.3,A[:,1])*sm(7.4,6,np.abs(A[:,0]))
for _ in range(2):
    d,j=k.query(X[fa],k=700,workers=-1);q=np.exp(-(d/1.5)**2);A=(A[j]*q[...,None]).sum(1)/q.sum(1)[:,None]
X[fa]=X[fa]*(1-w_)[:,None]+(A+[0,0,.0])*w_[:,None]      # sem olho, nariz nem boca: é manequim
def mat(nm,cor,rug,ss=0.): M=bpy.data.materials.new(nm);M.use_nodes=True;p=M.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*cor,1);p.inputs['Roughness'].default_value=rug;return M
def malha(nm,P,F,M): m=bpy.data.meshes.new(nm);m.from_pydata(V3(P).tolist(),[],F.tolist());m.update();m.shade_smooth();m.materials.append(M);o=bpy.data.objects.new(nm,m);S.collection.objects.link(o);return o
F=b['F'];Sx=np.interp(X[:,1],[-70,-60,-50,-40,-33],[25,20.8,16.5,15.5,99]);tr_=(np.abs(X[:,0])<Sx)&(X[:,1]<-95);F=F[~tr_[F].any(1)]
if n=='ela':      # busto de ateliê, sem detalhe
    a_=np.nonzero((X[:,1]<-26)&(X[:,1]>-62)&(X[:,2]>-10)&(np.abs(X[:,0])<14.5))[0];k=cKDTree(X[a_]);d,j=k.query(X[a_],k=160,workers=-1);q=np.exp(-(d/1.1)**2);Y=(X[a_][j]*q[...,None]).sum(1)/q.sum(1)[:,None];w_=(sm(-26,-31,X[a_,1])*sm(-62,-56,X[a_,1])*sm(-10,-7.5,X[a_,2])*sm(14.5,12,np.abs(X[a_,0])))[:,None];X[a_]=X[a_]*(1-w_)+(Y-[0,0,.1])*w_
fn=np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]]);Nn=np.zeros_like(X)
for a_ in range(3):
    for c_ in range(4): Nn[:,a_]+=np.bincount(F[:,c_],fn[:,a_],len(X))
X=X-Nn/(np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9)*.34*sm(-14,-16.5,X[:,1])[:,None]
tr_=X[:,1]>-13.5;F=F[~tr_[F].any(1)];o=malha(n+'_corpo_de_medida',X,F,mat('m',(.5,.5,.5),.8));bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.delete_loose();bpy.ops.object.mode_set(mode='OBJECT');m=o.modifiers.new('d','DECIMATE');m.ratio=.25;bpy.ops.export_scene.gltf(filepath=saida,export_apply=True,export_texcoords=False);print('ok',len(F))
