"""Cresce a sibipiruna: colonização do espaço (o galho vai atrás da luz), grossura pela soma das pontas, casca com volume perto do chão, folha presa em espiral nas pontas.
Blender: Z cima. Cor de vértice: R quanto o tronco verga, G fase do galho, B quanto a folha treme, A sombra de dentro da copa."""
import numpy as np,math,json,os,sys; from scipy.spatial import cKDTree
AQ=os.path.dirname(os.path.abspath(__file__)); SAI=os.environ.get('ARV_SAIDA','/tmp/arv/'); CASA=json.load(open(SAI+'casas.json')); HC=np.load(SAI+'casca_h.npy')
norm=lambda a:np.asarray(a,float)/np.maximum(np.linalg.norm(np.asarray(a,float),axis=-1,keepdims=True),1e-9); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
PORTE=dict(adulta=dict(H=10.5,R=5.2,fuste=2.5,r0=.215,n=6800,pontas=1.,sem=3),larga=dict(H=8.4,R=5.0,fuste=2.2,r0=.185,n=5600,pontas=1.,sem=12),nova=dict(H=5.2,R=2.1,fuste=2.0,r0=.062,n=1500,pontas=1.,sem=21))
def esqueleto(H,R,fuste,n,sem,inercia=.55,sobe=.05,abre=.62,mata=.30,**_):
    g=np.random.default_rng(sem); D=.20; zc=fuste+(H-fuste)*.46; A=[]
    while len(A)<n:                                         # copa redonda, um pouco achatada, mais cheia na casca
        p=g.normal(size=3); p/=np.linalg.norm(p); r=g.random()**.40; q=p*r*[R,R,(H-zc)]; q[2]*=1. if q[2]>0 else .62; az=math.atan2(p[1],p[0]); lob=.95+.11*math.sin(3*az+sem)+.07*math.sin(5*az+2*sem+3*p[2])+.06*math.sin(4.2*p[2]+2*az+sem); A.append(q*[lob,lob,1]+[0,0,zc])
    A=np.array(A); a0=g.uniform(0,6.28); P=[]; z=0; 
    while z<fuste: P.append([.10*math.sin(z*1.3+a0)*ss(0,1.5,z),.09*math.sin(z*1.0+a0*2)*ss(0,1.5,z),z]); z+=D
    P=[np.array(p) for p in P]; pai=[-1]+list(range(len(P)-1)); top=len(P)-1; m=4
    for k in range(m):                                      # três ou quatro pernas saem perto umas das outras
        a=a0+k*2*math.pi/m+g.uniform(-.3,.3); d=np.array([math.cos(a)*abre,math.sin(a)*abre,1.]); d/=np.linalg.norm(d); j=max(top-k%3,1); p=P[j]
        for i in range(4): p=p+(d+[0,0,.05*i])*D; P.append(p); pai.append(j); j=len(P)-1
    viva=np.ones(len(A),bool); ini=top
    for it in range(260):
        T=cKDTree(np.array(P[ini:])); d,i=T.query(A[viva]); ok=d<2.6
        if ok.sum()==0: break
        i=i+ini; V=norm(A[viva]-np.array(P)[i]); ac={}; 
        for k,v in zip(i[ok],V[ok]): ac.setdefault(k,[]).append(v)
        nv=0
        for k,v in ac.items():
            b=P[k]-P[pai[k]] if pai[k]>=0 else np.array([0,0,1.]); v=norm(np.mean(v,0)+norm(b)*inercia+g.normal(0,.12,3)+[0,0,sobe]); q=P[k]+v*D
            if min((np.linalg.norm(q-P[c]) for c in [k]),default=1)<.05: continue
            P.append(q); pai.append(k); nv+=1
        d,_=cKDTree(np.array(P[ini:])).query(A); viva&=d>mata
        if nv==0 or viva.sum()<4: break
    return np.array(P),np.array(pai),g,zc
PONTA=.0052
def cadeias(P,pai,r0):
    n=len(P); fl=[[] for _ in range(n)]; [fl[p].append(i) for i,p in enumerate(pai) if p>=0]; ordem=list(range(n))[::-1]; nt=np.zeros(n)
    for i in ordem: nt[i]=1 if not fl[i] else sum(nt[c] for c in fl[i])
    e=math.log(nt[0])/math.log(r0/PONTA); r=PONTA*nt**(1/e); C=[]; pil=[(0,None)]
    while pil:
        i,de=pil.pop(); c=[i] if de is None else [de,i]
        while fl[c[-1]]: f=sorted(fl[c[-1]],key=lambda k:-nt[k]); [pil.append((k,c[-1])) for k in f[1:]]; c.append(f[0])
        C.append(c)
    return C,r,nt
RZ=[]; CAIADA=True; ALT_CAL=1.25
def tubos(P,C,r,g,H,partes=1.,leve=False):
    """pele dos galhos; o tronco abre em raiz e leva a casca em volume até 3 m"""
    V,N,U,F,K,M=[],[],[],[],[],[]; pont=[]; b=0; RZ[:]=[]; Pn=P.copy()
    for ci,c in enumerate(C):
        p=P[c]+(Pn[c[0]]-P[c[0]]); q=r[c].copy(); 
        if ci: q[0]=min(q[0],q[1]*1.25)
        for _ in range(3 if q[0]>.03 else 14): p[1:-1]=.25*p[:-2]+.5*p[1:-1]+.25*p[2:]
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; fino=np.clip(1-q/.03,0,1); p[:,2]-=.10*fino*(L/max(L[-1],.3))**2*min(L[-1],1.2); 
        Pn[c[1:]]=p[1:]                                     # o filho nasce de onde o pai ficou depois de alisado
        if L[-1]<.05 or (leve and q[0]<.0095): continue
        ps=(.05 if ci==0 else max(.14,min(q[0]*2.2,.22)))*(3.2 if leve else 1); t=np.linspace(0,L[-1],max(3,int(L[-1]/ps)+1)); X=np.stack([np.interp(t,L,p[:,k]) for k in range(3)],-1); 
        if len(X)>4: X[1:-1]=.25*X[:-2]+.5*X[1:-1]+.25*X[2:]
        q=np.interp(t,L,q); ns=(52 if ci==0 else int(np.clip(3.6+q[0]*150,4,18))) if not leve else (14 if ci==0 else int(np.clip(3+q[0]*60,3,9))); q=q*(1+.05*np.interp(t,np.arange(0,t[-1]+.6,.35),g.normal(size=len(np.arange(0,t[-1]+.6,.35)))))*np.where(t>t[-1]-.02,.55,1); T=norm(np.gradient(X,axis=0)); u=norm(np.cross(T[0],[.3,1,.1])); W=[]
        for k in T: u=norm(u-k*(u@k)); W.append(u)
        W=np.array(W); B=np.cross(T,W); a=np.arange(ns+1)/ns*2*math.pi; R=np.repeat(q[:,None],ns+1,1); rep=max(1,round(2*math.pi*q[0]/.8)); vv=t/.8+ci*.37; uu=a/(2*math.pi)*rep
        if ci==0:                                           # sapopema: cinco raízes que descem, e a casca
            fa=np.array([.4,1.55,2.8,4.15,5.3])+g.uniform(-.2,.2,5); fo=g.uniform(.7,1.25,5); z=X[:,2:3]; fl=np.exp(-z/.20)*.62+np.exp(-z/.75)*.16; ang=np.arctan2(np.sin(a),np.cos(a)); co=sum(f*np.exp(-((np.angle(np.exp(1j*(a-k))))/.30)**2) for k,f in zip(fa,fo)); R=R*(1+fl*(.20+1.15*co)[None])*(1+.035*np.sin(3*a+z*1.4)+.025*np.sin(5*a-z*2.1)); hh=HC[((1-vv[:,None]%1)*512).astype(int)%512,((uu[None]%1)*512).astype(int)%512]; hh[:,-1]=hh[:,0]; R=R+(hh-.6)*.016*ss(3.2,2.2,z)
        S=X[:,None]+R[...,None]*(W[:,None]*np.cos(a)[None,:,None]+B[:,None]*np.sin(a)[None,:,None]); du=np.roll(S[:,:-1],-1,1)-np.roll(S[:,:-1],1,1); dv=np.gradient(S,axis=0)[:,:-1]; nn=norm(np.cross(du,dv)); nn*=np.sign((nn*(S[:,:-1]-X[:,None])).sum()); nn=np.concatenate([nn,nn[:,:1]],1); n_,k=S.shape[:2]; i=np.arange(n_-1)[:,None]*k+np.arange(k-1)[None]+b; f=np.vstack([np.stack([i,i+1,i+k+1],-1).reshape(-1,3),np.stack([i,i+k+1,i+k],-1).reshape(-1,3)]); fase=(ci*.6180339)%1; zz=S[...,2]/H; V.append(S.reshape(-1,3)); N.append(nn.reshape(-1,3)); U.append(np.stack(np.broadcast_arrays(uu[None],vv[:,None]),-1).reshape(-1,2)); F.append(f); K.append(np.stack([np.clip(zz,0,1)**1.6,np.full(zz.shape,fase),np.broadcast_to((np.clip(1-q/.02,0,1)*.25)[:,None],zz.shape),np.ones(zz.shape)],-1).reshape(-1,4)); M.append(np.zeros(len(f),int)); RZ.extend([(W[0]*math.cos(x)+B[0]*math.sin(x),y) for x,y in zip(fa,fo)] if ci==0 else []); b+=n_*k; pont.append((X,T,q,fase))
        if ci==0 and CAIADA:                                # a cal tem estampa própria: dá uma volta só no tronco e vai do chão a 1,25 m
            kc=int(np.searchsorted(t,ALT_CAL))+1; ff=F[-1]; cima=(ff.min(1)-(b-n_*k))//k>=kc-1; o0=b-n_*k; baixo=ff[~cima]-o0; F[-1]=ff[cima]; M[-1]=np.zeros(cima.sum(),int); V.append(S[:kc].reshape(-1,3)); N.append(nn[:kc].reshape(-1,3)); U.append(np.stack(np.broadcast_arrays(np.linspace(.001,.999,k)[None],np.minimum(t[:kc]/ALT_CAL,.999)[:,None]),-1).reshape(-1,2)); K.append(K[-1][:kc*k]); F.append(baixo+b); M.append(np.ones(len(baixo),int)); b+=kc*k
    V,N,U,F,K,M=map(np.concatenate,(V,N,U,F,K,M)); return V,N,U,F,K,M,pont
def folha_malha(n=3,m=2,queda=.35,dobra=.22):
    """uma folha: quadro de 1 x 1 m com o pé em (0,0); arqueia para baixo e dobra em V no meio"""
    x=np.linspace(-.5,.5,m+1); y=np.linspace(0,1,n+1); X,Y=np.meshgrid(x,y); Z=np.abs(X)*dobra*2*.5-queda*Y**2*.5; yy=Y-.10*queda*Y**2; k=m+1; i=np.arange(n)[:,None]*k+np.arange(m)[None]; return np.stack([X,yy,Z],-1).reshape(-1,3),np.stack([X+.5,Y],-1).reshape(-1,2),np.vstack([np.stack([i,i+1,i+k+1],-1).reshape(-1,3),np.stack([i,i+k+1,i+k],-1).reshape(-1,3)])
def folhas(pont,g,H,zc,R,dens=1.):
    """espiral de folhas nos últimos 45 cm de cada ramo fino; perto do chão a folha é feita de pinas soltas"""
    O=[]
    for X,T,q,fase in pont:
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; u=norm(np.cross(T[-1],[.2,.3,1])); v=np.cross(T[-1],u); a=g.uniform(0,6.28); s=L[-1]; k=0
        while s>max(L[-1]-.95,0) and np.interp(s,L,q)<.020:
            if g.random()<dens: 
                p=np.array([np.interp(s,L,X[:,j]) for j in range(3)]); t=norm(np.array([np.interp(s,L,T[:,j]) for j in range(3)])); ab=.55+.75*ss(0,.4,L[-1]-s); d=norm(t*math.cos(ab)+(u*math.cos(a)+v*math.sin(a))*math.sin(ab)+[0,0,.16]); O.append((p,d,fase,g.uniform(.80,1.12)*(.78 if k==0 else 1),k))
            s-=.031*g.uniform(.8,1.3); a+=2.4; k+=1
    return O
def monta_folhas(O,g,H,zc,R,mix,leve=0):
    """mix: [(estampa, peso)]"""
    q0,u0,f0=folha_malha(1,1,.1,0) if leve else folha_malha(); nm=[m[0] for m in mix]; pe=np.array([m[1] for m in mix],float); pe/=pe.sum(); P=np.array([o[0] for o in O]); D=np.array([o[1] for o in O]); fase=np.array([o[2] for o in O]); es=np.array([o[3] for o in O])*.265*(leve or 1); k=np.array([o[4] for o in O]); n=len(P); r=g.normal(0,.35,n); lado=norm(np.cross(D,[0,0,1.])+1e-6); cima=np.cross(lado,D); lado,cima=lado*np.cos(r)[:,None]+cima*np.sin(r)[:,None],cima*np.cos(r)[:,None]-lado*np.sin(r)[:,None]
    e=g.choice(len(nm),n,p=pe); 
    if 'f_nova' in nm: e=np.where((k==0)&(g.random(n)<.55),nm.index('f_nova'),e)
    uv=np.array([CASA[x] for x in nm])[e]; q=q0[None]*es[:,None,None]*np.stack([np.ones(n),np.ones(n),g.uniform(.6,1.8,n)],-1)[:,None]; V=P[:,None]+lado[:,None]*q[...,:1]+D[:,None]*q[...,1:2]+cima[:,None]*q[...,2:]; U=np.stack([uv[:,None,0]+(uv[:,None,2]-uv[:,None,0])*u0[None,:,0],uv[:,None,1]+(uv[:,None,3]-uv[:,None,1])*u0[None,:,1]],-1); c=np.array([0,0,zc-.6]); esf=norm((V-c)/[R,R,(H-zc)]); nl=np.repeat(cima[:,None],V.shape[1],1); nl=nl*np.where((nl*esf).sum(-1,keepdims=True)<0,-1,1) if 0 else nl; N=norm(nl*.70+esf*.45)
    T=cKDTree(P); viz=T.query_ball_point(P,.55,return_length=True); rr=np.linalg.norm((P-c)/[R,R,(H-zc)],axis=1); ao=np.clip(.30+.70*ss(.35,1.02,rr)*(1-.25*ss(np.median(viz),viz.max(),viz)),0,1); K=np.stack([np.clip(V[...,2]/H,0,1)**1.6,np.repeat(fase[:,None],V.shape[1],1),.25+.75*np.repeat(u0[None,:,1],n,0),np.repeat(ao[:,None],V.shape[1],1)],-1); F=(f0[None]+np.arange(n)[:,None,None]*V.shape[1]).reshape(-1,3); return V.reshape(-1,3),N.reshape(-1,3),U.reshape(-1,2),F,K.reshape(-1,4)
def cachos(O,pont,g,H,zc,R,qtd=.33,estampa='cacho'):
    """cachos de pé nas pontas de cima: duas folhas cruzadas"""
    V,N,U,F,K=[],[],[],[],[]; b=0; u0,v0,u1,v1=CASA[estampa]
    for X,T,q,fase in pont:
        p=X[-1]; s=((p[2]-zc)/(H-zc)); rr=np.linalg.norm((p-[0,0,zc])/[R,R,H-zc])
        if rr<.58 or g.random()>qtd*(1.0 if s>0 else .35): continue
        for w in range(g.integers(2,5) if estampa=='cacho' else 1):
            d=norm(np.array([g.normal(0,.22),g.normal(0,.22),1.])+T[-1]*.35) if estampa=='cacho' else norm([g.normal(0,.2),g.normal(0,.2),-1]); h=g.uniform(.26,.36) if estampa=='cacho' else g.uniform(.085,.12); lg=.33 if estampa=='cacho' else .25; a=g.uniform(0,3.14); 
            for k in (0,1): 
                l=norm(np.cross(d,[math.cos(a+k*1.57),math.sin(a+k*1.57),0.])); q4=np.array([p-l*h*lg,p+l*h*lg,p+l*h*lg+d*h,p-l*h*lg+d*h])-d*.02; V.append(q4); ra=norm(np.array([p[0],p[1],p[2]-zc+1])); gn=np.cross(l,d); lado_=1 if gn@ra>=0 else -1; N.append(np.tile(norm(gn*lado_*.8+ra*.6),(4,1))); U.append([[u0,v0],[u1,v0],[u1,v1],[u0,v1]]); F.append(np.array([[0,1,2],[0,2,3]])[:,::lado_]+b); K.append([[min(p[2]/H,1)**1.6,fase,.2+.5*(j>1),1.] for j in range(4)]); b+=4
    return [np.concatenate([np.asarray(x,float) for x in L]) if i!=3 else np.concatenate(L) for i,L in enumerate((V,N,U,F,K))]
def faz(porte):
    c=PORTE[porte]; P,pai,g,zc=esqueleto(**c); C,r,nt=cadeias(P,pai,c['r0']); V,N,U,F,K,M,pont=tubos(P,C,r,g,c['H']); O=folhas(pont,g,c['H'],zc,c['R']); print(porte,'nós',len(P),'galhos',len(C),'pontas',int(nt[0]),'madeira',len(F),'folhas',len(O),'topo %.1f largura %.1f'%(P[:,2].max(),np.ptp(P[:,0]))); return dict(c=c,zc=zc,g=g,pele=(V,N,U,F,K,M),pont=pont,O=O,arv=(P,C,r),raizes=list(RZ))
if __name__=='__main__': [faz(p) for p in PORTE]
