"""Esqueleto do braço do Designer: juntas pela anatomia, pesos por calor (Blender), copiados para a malha fina. cm, z para cima, mão ESQUERDA."""
import numpy as np,bpy,json,struct; from mathutils import Vector; from scipy.spatial import cKDTree
z=np.load('/tmp/pv/braco0.npz'); X=z['X']*100; F=z['F']; l=np.load('/tmp/pv/linhas.npz'); v=np.load('/tmp/pv/v_mao.npz'); Q=v['Q']; nor=lambda a:a/np.linalg.norm(a)
K=['polegar','indicador','medio','anelar','minimo']; JT=[(3.0,),(2.75,5.05),(3.0,6.2),(2.95,5.95),(2.3,4.05)]
def pol(P,s):
    a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    if s>a[-1]: return P[-1]+nor(P[-1]-P[-5])*(s-a[-1])
    return np.array([np.interp(s,a,P[:,j]) for j in range(3)])
DM=nor(np.array([.95,-.25,.1])); MC=[Q[y,x] for x,y in((228,512),(382,655),(470,652),(560,655),(640,690))]
def sec(z0,mx=None): m=abs(X[:,2]-z0)<.5; return X[m].mean(0)
J={}
for i,k in enumerate(K[1:],1):
    P=l[k]; s=JT[i]; J[k]=[MC[i]-DM*(1.05 if i<4 else .9)+np.array([0,0,.0]),pol(P,s[1]),pol(P,s[0]),pol(P,.25)]
pul=sec(89.2); cot=sec(114.6); omb=sec(134.); P=l['polegar']; mcp=pol(P,5.75)
for z0 in(86,88,89.2,91,100,110,114.6,120): m=abs(X[:,2]-z0)<.5; print(z0,sec(z0).round(1),np.ptp(X[m],axis=0).round(1))
cmc=pul+np.array([.2,-1.75,-2.1]); J['polegar']=[cmc,mcp,pol(P,3.0),pol(P,.25)]
for k in K: a=J[k]; print(k,[x.round(1).tolist() for x in a],'falanges cm',[round(float(np.linalg.norm(a[i+1]-a[i])),1) for i in range(3)])
print('punho',pul.round(1),'cotovelo',cot.round(1),'antebraço',np.linalg.norm(cot-pul).round(1))
# ossos
B=[('braco',omb,cot,None),('ante',cot,cot*.5+pul*.5,'braco'),('ante2',cot*.5+pul*.5,pul,'ante'),('mao',pul,J['medio'][0],'ante2')]
for k in K:
    for i,n in enumerate('abc'): B.append((k+'_'+n,J[k][i],J[k][i+1],'mao' if i==0 else k+'_'+'ab'[i-1]))
bpy.ops.wm.read_factory_settings(use_empty=True); D=bpy.data; C=bpy.context
# malha mais leve para o calor
me=D.meshes.new('b'); me.from_pydata((X/10).tolist(),[],F.tolist()); o=D.objects.new('b',me); C.scene.collection.objects.link(o)
ar=D.armatures.new('a'); ao=D.objects.new('a',ar); C.scene.collection.objects.link(ao); C.view_layer.objects.active=ao; bpy.ops.object.mode_set(mode='EDIT')
for n,h,t,p in B: e=ar.edit_bones.new(n); e.head=Vector(h/10); e.tail=Vector(t/10); e.parent=ar.edit_bones[p] if p else None
# metacarpos ajudam a palma a ficar da mão, não dos dedos
for k in K[1:]: e=ar.edit_bones.new('mc_'+k); e.head=Vector((pul*.75+J[k][0]*.25)/10); e.tail=Vector((J[k][0]*.93+pul*.07)/10); e.parent=ar.edit_bones['mao']
bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(True); ao.select_set(True); C.view_layer.objects.active=ao; print(bpy.ops.object.parent_set(type='ARMATURE_AUTO'))
N=[b[0] for b in B]; W=np.zeros((len(X),len(N))); gi={g.index:g.name for g in o.vertex_groups}
for i,vv in enumerate(me.vertices):
    for g in vv.groups: n=gi[g.group]; W[i,N.index('mao' if n.startswith('mc_') else n)]+=g.weight
s=W.sum(1); print('sem peso',(s<.01).sum()); bad=s<.01; W[~bad]/=s[~bad,None]
if bad.any(): W[bad]=W[~bad][cKDTree(X[~bad]).query(X[bad])[1]]
# alisa um pouco
e=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]; from scipy.sparse import coo_matrix
A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(len(X),)*2).tocsr(); A=A.multiply(1/np.asarray(A.sum(1))).tocsr()
for _ in range(10): W=.5*W+.5*(A@W)
np.savez('/home/claude/pov/osso.npz',X=X,F=F,W=W,N=np.array(N),H=np.array([b[1] for b in B]),T=np.array([b[2] for b in B]),P=np.array([N.index(b[3]) if b[3] else -1 for b in B]),DM=DM)
