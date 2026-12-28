"""Encaixa a cabeça do MakeHuman na do ICT: cada vértice do ICT ganha um ponto (triângulo + baricêntrica) na malha do MakeHuman.
Com isso todo controle de forma do MakeHuman (CC0) passa a valer na cabeça do ICT (MIT)."""
from lab import *
import scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.spatial import cKDTree
V,VT,F,FT,G=obj(ICT+'generic_neutral_mesh.obj'); T=tris([f for f in F if max(f)<11248])
M,MT,MF,MFT,MG=obj(MH+'3dobjs/base.obj'); N0=len(M); TM=tris([f for f,g in zip(MF,MG) if g=='body'])
R=M.copy()
for s in 'male','female':
    for e in 'african','asian','caucasian': R+=alvo(f'macrodetails/{e}-{s}-young',N0)/6
    R+=alvo(f'macrodetails/universal-{s}-young-averagemuscle-averageweight',N0)/2
def pega(P,T,vista,pts):
    im,q,z,I=foto(P,T,ids=True,W=1000,H=1000,**vista); o=[]
    for x,y in pts:
        best=None
        for r in range(0,12):
            ys,xs=np.mgrid[max(0,y-r):min(1000,y+r+1),max(0,x-r):min(1000,x+r+1)]; ok=I[ys,xs]>=0
            if ok.any(): d=(ys-y)**2+(xs-x)**2; d=np.where(ok,d,9e9); k=np.unravel_index(d.argmin(),d.shape); best=I[ys[k],xs[k]]; px=(xs[k],ys[k]); break
        t=T[best]; a,b,c=q[t][:,:2]; A=np.array([[b[0]-a[0],c[0]-a[0]],[b[1]-a[1],c[1]-a[1]]]); uv=np.linalg.solve(A,np.array(px)-a); o.append((t,np.array([1-uv.sum(),*uv])))
    return o
fr=[((270,322),(270,380)),((411,334),(410,383)),((335,300),(335,346)),((300,307),(300,356)),((372,309),(372,355)),((335,349),(335,402)),((300,343),(300,397)),((372,345),(372,397)),((335,276),(335,330)),
 ((413,530),(409,570)),((424,552),(424,592)),((500,579),(500,603)),((450,540),(450,566)),((365,680),(372,727)),((452,632),(455,680)),((500,640),(500,684)),((405,652),(410,698)),((500,672),(500,715)),((430,672),(430,715)),((500,682),(500,722)),((430,682),(430,726)),((500,743),(500,772)),((430,733),(430,768)),((500,590),(500,620))]
la=[((58,455),(134,440)),((48,350),(130,372)),((62,832),(118,832)),((98,908),(160,887)),((335,925),(312,922)),((460,443),(540,461)),((430,648),(480,670)),((519,515),(599,530)),((410,470),(490,480)),((408,640),(466,662)),((62,800),(122,793)),
 ((700,700),(760,745)),((800,330),(860,370)),((250,300),(330,330)),((300,650),(350,650)),((220,870),(270,870)),((600,150),(680,150))]
vm=dict(az=0,centro=(0,6.95,1),escala=520),dict(az=90,centro=(0,7.2,.4),escala=400); vi=dict(az=0,centro=(0,1,6),escala=50),dict(az=90,centro=(0,2.5,1),escala=38)
pm=pega(M,TM,vm[0],[a for a,b in fr])+pega(M,TM,vm[1],[a for a,b in la]); pi=pega(V,T,vi[0],[b for a,b in fr])+pega(V,T,vi[1],[b for a,b in la])
ev=lambda P,L:np.array([w@P[t] for t,w in L])
def esp(p,q): s=np.array([-1,1,1.]); return np.concatenate([p,p*s]),np.concatenate([q,q*s])
sr,dv=esp(ev(R,pm),ev(V,pi))
# ponta do nariz: ponto mais à frente
hm=np.unique(TM); hm=hm[R[hm,1]>5.2]; nz=hm[R[hm,2].argmax()]; ni=np.arange(9409)[V[:9409,2].argmax()]
sr=np.concatenate([sr,[R[nz]*[0,1,1]]]); dv=np.concatenate([dv,[V[ni]*[0,1,1]]])
# junta repetidos (linha do meio)
_,u=np.unique(sr.round(3),axis=0,return_index=True); sr,dv=sr[u],dv[u]
# semelhança (escala, giro em x, posição)
a,b=sr-sr.mean(0),dv-dv.mean(0); U,S,Vt=np.linalg.svd(b.T@a); Ro=U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt; es=np.trace(Ro@a.T@b)/np.trace(a.T@a); print('escala',es,'giro x',np.degrees(np.arctan2(Ro[2,1],Ro[1,1])))
print('erro semelhança cm',np.linalg.norm((sr-sr.mean(0))@Ro.T*es+dv.mean(0)-dv,axis=1).round(2))
W0=(R-sr.mean(0))@Ro.T*es+dv.mean(0); s0=(sr-sr.mean(0))@Ro.T*es+dv.mean(0)
K=np.linalg.norm(s0[:,None]-s0[None],axis=2); n=len(s0); Pp=np.c_[np.ones(n),s0]; A=np.block([[K+np.eye(n)*.05,Pp],[Pp.T,np.zeros((4,4))]]); C=np.linalg.solve(A,np.r_[dv-s0,np.zeros((4,3))])
h=np.unique(TM); h=h[R[h,1]>4.4]; ih=-np.ones(N0,int); ih[h]=np.arange(len(h)); Th=np.array([ih[t] for t in TM if (ih[t]>=0).all()])
X=W0[h]+np.linalg.norm(W0[h][:,None]-s0[None],axis=2)@C[:n]+np.c_[np.ones(len(h)),W0[h]]@C[n:]
# encosta sem amassar: distância ao ICT + suavidade do deslocamento
e=np.unique(np.sort(np.concatenate([Th[:,[0,1]],Th[:,[1,2]],Th[:,[2,0]]]),1),axis=0); m=len(h); Ad=sp.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(m,m)).tocsr(); Lp=sp.diags(np.asarray(Ad.sum(1)).ravel())-Ad
def perto(P,Q,TQ,nP=None,nQ=None,k=10):
    """ponto mais próximo em triângulos, com normal combinando"""
    ce=Q[TQ].mean(1); kt=cKDTree(ce); d,ix=kt.query(P,k=k); fn=np.cross(Q[TQ[:,1]]-Q[TQ[:,0]],Q[TQ[:,2]]-Q[TQ[:,0]]); fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12
    best=np.full(len(P),1e9); bt=np.zeros(len(P),int); bw=np.zeros((len(P),3))
    for j in range(k):
        t=TQ[ix[:,j]]; a,b,c=Q[t[:,0]],Q[t[:,1]],Q[t[:,2]]; v0,v1,v2=b-a,c-a,P-a; d00=(v0*v0).sum(1);d01=(v0*v1).sum(1);d11=(v1*v1).sum(1);d20=(v2*v0).sum(1);d21=(v2*v1).sum(1);dn=d00*d11-d01*d01+1e-12
        v=(d11*d20-d01*d21)/dn;w=(d00*d21-d01*d20)/dn;B=np.stack([1-v-w,v,w],1).clip(0,1);B/=B.sum(1,keepdims=True); q=(B[:,:,None]*Q[t]).sum(1); D=np.linalg.norm(P-q,axis=1)
        if nP is not None: D=D+3.*np.clip(.35-(nP*fn[ix[:,j]]).sum(1),0,2)
        g=D<best; best[g]=D[g];bt[g]=ix[g,j];bw[g]=B[g]
    return best,bt,bw
def visto(P,T,c,esc,k=70):
    v=np.zeros(len(P)); g=np.random.default_rng(2)
    for i in range(k):
        az,el=(i*137.5)%360,np.degrees(np.arcsin(2*(i+.5)/k-1)); im,q,z,I=foto(P,T,az,el,W=900,H=900,centro=c,escala=esc,ids=True)
        t=np.unique(I[I>=0]); w=np.zeros(len(P)); w[np.unique(T[t])]=1; v+=w
    return v/k
vX=visto(R,TM,(0,7.1,.6),330)[h]; mole=(vX>.10)
print('vértices internos ignorados',(~mole&(R[h,1]>5.6)).sum())
bord=np.zeros(m,bool); lm=np.concatenate([[ih[t[0]]] for t,w in pm])
LM=[(t,w,q) for (t,w),q in zip(pm,ev(V,pi)) if (ih[t]>=0).all()]
def esp_(t,s=np.array([-1,1,1.])): # vértice espelhado
    d,i=cKDTree(M[h]).query(M[t]*s); return i
rr,cc_,vv,al=[],[],[],[]
for t,w,q in LM:
    for tt,qq in ((ih[t],q),(esp_(t),q*[-1,1,1])):
        k=len(al); rr+=[k]*3; cc_+=list(tt); vv+=list(w); al.append(qq)
BL=sp.csr_matrix((vv,(rr,cc_)),(len(al),m)); alvoL=np.array(al)
for it,lam in enumerate([60,40,25,15,8,5,3,2,1.2,.8,.5,.4]):
    nX=normais(X,Th); nV=normais(V,T); d,t,w=perto(X,V,T,nX,nV); c=(w[:,:,None]*V[T[t]]).sum(1)
    pe=np.where(d<(2.5 if it<4 else 1.2),1.,0.)*(R[h,1]>5.0)*mole; LL=lam*(Lp.T@Lp)+sp.diags(pe+1e-6)+30*(BL.T@BL)
    X=X+np.stack([sl.spsolve(LL.tocsc(),pe*(c-X)[:,j]+30*(BL.T@(alvoL-BL@X)[:,j])) for j in range(3)],1)
    print(it,'dist média',d[pe>0].mean().round(4),end=' | ')
print('\nerro nos pontos',np.linalg.norm(BL@X-alvoL,axis=1)[::2].round(2))
nV=normais(V,T); d,t,w=perto(V[:11248],X,Th[mole[Th].any(1)],nV[:11248],None,k=16); Th_=Th[mole[Th].any(1)]
np.savez('/home/claude/tmp/reg.npz',tri=h[Th_[t]],vI=visto(V,np.concatenate([T,tris([f for f in F if 21451<=min(f)<24591])]),(0,0,2),40),bar=w,d=d,Ro=Ro,es=es,sm=sr.mean(0),dm=dv.mean(0),X=X,h=h,Th=Th,R=R)
print('ICT->MH dist: média %.3f p95 %.3f máx %.3f cm'%(d.mean(),np.quantile(d,.95),d.max()))
cor=np.stack([(d/.4).clip(0,1),1-(d/.4).clip(0,1),0*d+.3],1); cc=np.full((len(V),3),.5);cc[:11248]=cor
lado(foto(X,Th,0,centro=(0,1,2),escala=50),foto(X,Th,45,centro=(0,1,2),escala=50),foto(V,T,0,centro=(0,-1,2),escala=26,cor=cc),foto(V,T,60,centro=(0,-1,2),escala=26,cor=cc)).save('/home/claude/tmp/reg.png')
