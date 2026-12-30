# depois do pano: alisa a serrilha da costura e poe cada camada por dentro da de fora
import numpy as np,pickle,ver
from scipy.spatial import cKDTree
def carrega(n):
    d=pickle.load(open(n+'.pkl','rb'));X,inv=weld(d);d['X']=X;d['inv']=inv;d['F']=inv[d['f']];return d
def weld(d):
    n=len(d['x']);r=np.arange(n)
    def a(i):
        while r[i]!=i:r[i]=r[r[i]];i=r[i]
        return i
    for i,j in d['cs']:
        p,q=a(i),a(j)
        if p!=q:r[max(p,q)]=min(p,q)
    r=np.array([a(i) for i in range(n)]);u,inv=np.unique(r,return_inverse=True);k=np.bincount(inv);return np.c_[[np.bincount(inv,d['x'][:,i])/k for i in range(3)]].T,inv
def normais(X,F):
    q=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]);N=np.zeros_like(X)
    for k in range(3):np.add.at(N,F[:,k],q)
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-15)
def bordas(F):
    e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1);u,c=np.unique(e,axis=0,return_counts=True);return u[c==1],u
def alisa(X,F,it,peso):
    b,e=bordas(F);n=len(X);fix=np.zeros(n,bool);fix[b.ravel()]=1;I=np.r_[e[:,0],e[:,1]];J=np.r_[e[:,1],e[:,0]];m=~(fix[I]&~fix[J]);I,J=I[m],J[m];d=np.maximum(np.bincount(I,minlength=n),1)[:,None]
    lap=lambda X:np.c_[[np.bincount(I,X[J,k],n) for k in range(3)]].T/d-X
    for _ in range(it):X=X+.5*peso[:,None]*lap(X);X=X-.52*peso[:,None]*lap(X)*(peso[:,None]<.9)
    return X
def dentro(ix,fx,ff,folga,alc=.018,it=6):
    """empurra ix para dentro da peca de fora (fx,ff)"""
    N=normais(fx,ff);b,_=bordas(ff);C=fx[ff].mean(1);NC=np.cross(fx[ff[:,1]]-fx[ff[:,0]],fx[ff[:,2]]-fx[ff[:,0]]);NC/=np.linalg.norm(NC,axis=1)[:,None]+1e-15
    P=np.r_[fx,C];Q=np.r_[N,NC];bd=np.zeros(len(P),bool);bd[np.unique(b)]=1;t=cKDTree(P);X=ix.copy();tot=0
    for _ in range(it):
        d,i=t.query(X,k=4);s=((X[:,None]-P[i])*Q[i]).sum(2);lat=np.sqrt(np.maximum(d**2-s**2,0));ok=(d<alc)&(lat<.007)&~(bd[i]&(lat>.0035));s=np.where(ok,s,-9);j=s.argmax(1);r=np.arange(len(X));m=s[r,j]>-folga
        X[m]-=Q[i[r,j]][m]*(s[r,j][m]+folga+1e-4)[:,None];tot=max(tot,m.sum())
    return X,tot
