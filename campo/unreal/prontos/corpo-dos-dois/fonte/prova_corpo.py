import numpy as np,pickle,sys,osso as o,pele as pl
from scipy.spatial import cKDTree
def faixa(X,F,N,n):
    """regata e bermuda neutras de prova"""
    j=lambda b:o.junta(n,b);y=X[:,1];ax=abs(X[:,0]);W=o.usa(n)[2];I=o.IX;br=W[:,[I[f'{q}_{s}'] for q in('upperarm','lowerarm','hand') for s in 'lr']].sum(1)
    a=(y<j('neck_01')[1]-3.6)&(y>j('spine_02')[1]-.6)&(br<.45);b=(y<j('spine_02')[1]+.6)&(y>j('calf_l')[1]+9)&(br<.3);out=[];SO=np.zeros(len(X),bool)
    for m,f_,c in((a,.35,(.30,.30,.31)),(b,.55,(.075,.08,.095))):
        ff=F[m[F].all(1)];q=X.copy();e=np.unique(np.sort(np.concatenate([ff[:,[0,1]],ff[:,[1,2]],ff[:,[2,3]],ff[:,[3,0]]]),1),axis=0);cnt=np.bincount(e.ravel(),minlength=len(X))
        be=np.unique(np.sort(np.concatenate([ff[:,[0,1]],ff[:,[1,2]],ff[:,[2,3]],ff[:,[3,0]]]),1),axis=0,return_counts=True);bv=np.zeros(len(X),bool);bv[be[0][be[1]==1].ravel()]=True;q=X+N*(f_+.35);k=cnt>0;kv=np.nonzero(k)[0];K=cKDTree(X);import scipy.sparse as sp;A=sp.csr_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(len(X),)*2)[kv][:,kv];A=sp.diags(1/np.asarray(A.sum(1)).ravel())@A;Q=q[kv];fx=(~bv[kv])[:,None]*1.
        for _ in range(320): Q=Q+(A@Q-Q)*.6*fx
        q[kv]=Q;u=np.unique(ff);r=np.full(len(X),-1);r[u]=np.arange(len(u));out.append((q[u],r[ff],W[u],c));it=m.copy();it[be[0][be[1]==1].ravel()]=False
        for _ in range(2): z=np.ones(len(X),bool);z[F[~it[F].all(1)].ravel()]=False;it=it&z
        SO|=it
    return out,SO
def cena(n,poses,**k):
    X,F,W=o.usa(n);X=X.copy();N=pl.normais(X,F);c,_=pl.cor(n,X,N,W);fa=np.nonzero((X[:,2]>-7)&(X[:,1]<7)&(X[:,1]>-12.5)&(abs(X[:,0])<8))[0];kd=cKDTree(X[fa]);A=X[fa].copy();w_=o.sm(-6.5,-3.5,A[:,2])*o.sm(6.5,4.5,A[:,1])*o.sm(-12.3,-10.3,A[:,1])*o.sm(7.4,6,abs(A[:,0]))
    for _ in range(2): d,j=kd.query(X[fa],k=500,workers=-1);q=np.exp(-(d/1.5)**2);A=(A[j]*q[...,None]).sum(1)/q.sum(1)[:,None]
    R,SO=faixa(X,F,N,n);Fv=F[~SO[F].any(1)];X[fa]=X[fa]*(1-w_)[:,None]+A*w_[:,None];out=[]
    for nm,M,gi in poses: out.append(dict(m=[dict(V=o.aplica(X,W,M),F=Fv,cor=(.4,.3,.2),vc=c,rug=.52)]+[dict(V=o.aplica(q,w,M),F=f,cor=cc,rug=.9) for q,f,w,cc in R],nome=n+' '+nm,giro=gi,**k))
    return out
def solto(n):
    b=lambda s,d,c:o.braco(n,s,d,0,c);return o.monta(n,{**b('l',(.17,-1,-.03),(.08,-1,.14)),**b('r',(.17,-1,-.03),(.08,-1,.14))})
