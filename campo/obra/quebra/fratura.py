# Quebra um anel de concreto em cacos que encaixam sem fresta: volume com um número por caco, malha tirada de uma vez só, cada superfície de quebra é a MESMA dos dois lados. Pedra e argamassa por vértice.
import numpy as np
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree
def liso(R,sh,s): x=gf(R.standard_normal(sh).astype('f4'),s); return x/x.std()
def quebra(z0,z1,h,fora,dentro,rotula,ferros,semente,pedra=.0165,raio_f=.0056,larg=.19):
    # fora(a,z), dentro(a,z): raios; rotula(x,y,z,ruidos)->número do caco (>0); ferros: lista de (x(z),y(z)) funções; devolve {caco:{tipo:(v,f,pedra)}}
    R=np.random.default_rng(semente); n=int(2*larg/h)+2; nz=int(round((z1-z0)/h))+1; X=np.linspace(-larg,larg,n).astype('f4'); hx=X[1]-X[0]; Z=np.linspace(z0,z1,nz).astype('f4'); hz=Z[1]-Z[0]; x,y,z=np.meshgrid(X,X,Z,indexing='ij'); r=np.hypot(x,y); a=np.arctan2(y,x); s=.05/h
    N=[liso(R,x.shape,k/h) for k in(.034,.034,.034,.010,.0042)]; L=rotula(x,y,z,N).astype('i2'); fo=fora(a,z); L[r>fo]=0; L[r<dentro(a,z)]=-1
    for fx,fy in ferros: L[((x-fx(z))**2+(y-fy(z))**2<raio_f**2)&(z>z0+.03)&(z<z1-.03)]=-2
    # vértice em todo cubo com mais de um número
    C=[L[i:n-1+i,j:n-1+j,k:nz-1+k] for i in(0,1) for j in(0,1) for k in(0,1)]; mi=np.minimum.reduce(C); ma=np.maximum.reduce(C); tem=(mi!=ma)&(ma>0); id_=-np.ones(tem.shape,'i4'); I=np.argwhere(tem); id_[tem]=np.arange(len(I)); viz0=np.zeros(len(I),bool); viz_1=viz0.copy()
    for c in C: q=c[tem]; viz0|=q==0; viz_1|=q==-1
    P=np.c_[X[I[:,0]]+hx/2,X[I[:,1]]+hx/2,Z[I[:,2]]+hz/2].astype('f8'); P0=P.copy(); QF=[];QA=[];QB=[]
    for e in range(3):   # aresta da grade que troca de número -> quadrado
        s0=[slice(None)]*3; s1=[slice(None)]*3; s0[e]=slice(0,-1); s1[e]=slice(1,None); A,B=L[tuple(s0)],L[tuple(s1)]; m=(A!=B)&((A>0)|(B>0)); u,v=(e+1)%3,(e+2)%3; sh=tem.shape
        J=np.argwhere(m); J=J[(J[:,u]>0)&(J[:,v]>0)&(J[:,u]<sh[u])&(J[:,v]<sh[v])]
        def cu(du,dv): K=J.copy(); K[:,u]+=du; K[:,v]+=dv; return id_[K[:,0],K[:,1],K[:,2]]
        QF.append(np.c_[cu(-1,-1),cu(0,-1),cu(0,0),cu(-1,0)]); QA.append(A[J[:,0],J[:,1],J[:,2]]); QB.append(B[J[:,0],J[:,1],J[:,2]])
    Q=np.concatenate(QF); A=np.concatenate(QA); B=np.concatenate(QB); assert Q.min()>=0; E=np.concatenate([Q[:,[i,(i+1)%4]] for i in range(4)]); E=np.concatenate([E,E[:,::-1]]); g=np.bincount(E[:,0],minlength=len(P)); borda=(I[:,2]==0)|(I[:,2]==nz-2)
    def assenta():
        ang=np.arctan2(P[:,1],P[:,0]); f=viz0; rr=fora(ang[f],P[f,2]); P[f,0]=np.cos(ang[f])*rr; P[f,1]=np.sin(ang[f])*rr; f=viz_1&~viz0; rr=dentro(ang[f],P[f,2]); P[f,0]=np.cos(ang[f])*rr; P[f,1]=np.sin(ang[f])*rr; P[borda,2]=P0[borda,2]
    for _ in range(4):
        M=np.stack([np.bincount(E[:,0],P[E[:,1],k],len(P)) for k in range(3)],1)/np.maximum(g,1)[:,None]; P[:]=P+.6*(M-P); P[:]=np.clip(P,P0-h*.95,P0+h*.95); assenta()
    # pedra: onde a quebra passa numa brita, ela contorna a pedra. Um lado fica com a pedra, o outro com a cova; um terço parte ao meio
    qb=(A>0)&(B>0); fn=np.cross(P[Q[:,2]]-P[Q[:,0]],P[Q[:,3]]-P[Q[:,1]]); VN=np.zeros_like(P); lo=np.where(A<B,1.,-1.)
    for c in range(4): np.add.at(VN,Q[qb,c],(fn*lo[:,None])[qb])
    q=np.linalg.norm(VN,axis=1); nb=q>0; VN[nb]/=q[nb,None]; la=np.zeros(len(P),'i4'); lb=la.copy(); 
    for c in range(4): la[Q[qb,c]]=np.minimum(A,B)[qb]; lb[Q[qb,c]]=np.maximum(A,B)[qb]
    vol=(2*larg)**2*(z1-z0); K=int(vol/pedra**3*1.05); c=np.c_[R.uniform(-larg,larg,(K,2)),R.uniform(z0,z1,K)]; T=cKDTree(c); d,i=T.query(P+np.random.default_rng(1).normal(0,.0003,P.shape)); rp=.0052+.0070*R.random(K)**1.3; tipo=R.random(K); t=((P-c[i])*VN).sum(1); dp=np.sqrt(np.maximum(d*d-t*t,0)); dentro_=nb&(dp<rp[i])&(d<rp[i]*1.6)
    sg=np.where(tipo[i]<.36,1.,np.where(tipo[i]<.72,-1.,0)); alvo=sg*np.sqrt(np.maximum(rp[i]**2-dp**2,0))*.80-t; mov=np.where(dentro_&(sg!=0),np.clip(alvo,-.0085,.0085),0)*np.where(viz0|viz_1,0,1); P+=VN*mov[:,None]
    for _ in range(2):   # tira a quina de papel-alumínio sem tirar a pedra
        M=np.stack([np.bincount(E[:,0],P[E[:,1],k],len(P)) for k in range(3)],1)/np.maximum(g,1)[:,None]; w=(nb&~viz0&~viz_1)[:,None]*.45; P+=w*(M-P)
    aspe=.0002*R.standard_normal(len(P))*(nb&~viz0&~viz_1); P+=VN*aspe[:,None]
    dono=np.where(dentro_,np.where(sg>0,la,np.where(sg<0,lb,-9)),0); covas=dentro_&(sg!=0); tom=R.random(K)[i]
    saida={}
    for p in np.unique(np.r_[A,B]):
        if p<=0: continue
        D={}
        for lado,(M_,O,inv) in enumerate(((A==p,B,False),(B==p,A,True))):
            for tipo_,cond in(('pele',O==0),('oco',O==-1),('canal',O==-2),('quebra',O>0)):
                s_=M_&cond
                if s_.any(): D.setdefault(tipo_,[]).append(Q[s_][:,::-1] if inv else Q[s_])
        o={}
        for k,f in D.items():
            f=np.concatenate(f); u,inv=np.unique(f,return_inverse=True); eh=(dono[u]==p)|(dono[u]==-9); cor=np.where(eh,1,np.where(covas[u],2,0)); o[k]=(P[u],inv.reshape(-1,4),cor,tom[u],I[u,2])
        saida[int(p)]=o
    return saida
