# Malha do asfalto e o mapa de longe (cor e rugosidade assadas, 12,7 mm por ponto): serve além de 25 m e no celular do editor. python3 longe.py
from cena import *; from sai import *
GU={}; n=4096; G=[]; MT_={}
for L_,nm in enumerate(NOMES):
    r=lambda k:cv2.resize(cv2.imread(f'{S}/M_cruz_{nm}_{k}.png').astype(f4)/255,(n,n),interpolation=cv2.INTER_CUBIC)[...,::-1]; ti,da,tr=r('tinta'),r('dano'),r('trato'); M=Mapa(n,QX[L_]); a,b,d=nuvem(M.X,M.Z,9.,1),nuvem(M.X,M.Z,.45,2),nuvem(M.X,M.Z,.05,3,2)
    n=4096; c=np.full((n,n,3),1,f4)*A3(.072,.070,.066)*(.30+1.04*tr[...,2])[...,None]*(.8+.36*a)[...,None]*(1-.12*tr[...,0])[...,None]*(.8+.4*d)[...,None]; q=ss(-.004,.004,(da[...,2]-.5)*.16); c=mx(c,A3(.046,.0445,.043)*(.34+1.21*tr[...,2])[...,None],q); g=.84-.17*tr[...,0]; pi=ss(.004,-.004,(1-da[...,1])*.10-.026); c=mx(c,A3(.0125,.012,.0128),pi*.9); ga=.17+.62*tr[...,0]+.75*(b-.5)
    for i,ex,cc in((2,.30,A3(.235,.066,.046)),(1,.04,A3(.56,.33,.03)),(0,0.,A3(.60,.59,.55))): m=ss(-.007,.007,(ti[...,i]-.5)*.16)*np.clip(.95-ga-ex+.25,0,1); c=mx(c,cc*(1-.33*tr[...,0])[...,None],m); g=g*(1-m)+.58*m
    ol=ss(.18,.75,tr[...,1]); c=mx(c,c*.16+.0055,ol*.86); fr=1-ss(.003,.012,(1-da[...,0])*.06); c=mx(c,A3(.0045,.004,.0035),fr*.8); GU[nm]=(c,g)
    V,F,uv=malha_pista(L_); P=np.stack([V[:,0],V[:,2],-V[:,1]],1); UV=np.stack([uv[:,0],1-uv[:,1]],1); G.append(dict(nome='asfalto_'+nm,mat=nm+'_longe',P=P,UV=UV,F=F)); MT_[nm+'_longe']=dict(normal=0)
gltf('chao',G,MT_)
for L_,nm in enumerate(NOMES):      # calçada e ciclovia, mesma conta do material, sem a miudeza
    r=lambda k:cv2.resize(cv2.imread(f'{S}/M_cruz_{nm}_piso_{k}.png').astype(f4)/255,(n,n),interpolation=cv2.INTER_CUBIC)[...,::-1]; A,B,C=r('a'),r('b'),r('c'); pe=r('d')[...,0]; M=Mapa(n,QX[L_]); X,Z=[q.copy() for q in np.broadcast_arrays(M.X,M.Z)]; can=np.abs(d_(X,Z))<3; a,v3,v5,fi=nuvem(X,Z,17.,41),nuvem(X,Z,.9,42),nuvem(X,Z,2.7,43),nuvem(X,Z,.05,44,2); v4=nuvem(X,Z,.37,45); sd=lambda q:(q-.5)*.16
    c=np.ones((n,n,3),f4)*A3(.221,.211,.192)*((.62+.72*A[...,2])*(.82+.32*a)*(.9+.2*fi))[...,None]; su=ss(.42,.80,.6*v5+.4*v4)*(.9-.55*pe); c=mx(c,c*A3(.70,.685,.66),su); g=.78-.12*pe
    ga=.13+.70*pe+.85*(v3-.5)+.75*(v5-.5)
    for d,cc,ex in((None,mx(A3(.205,.062,.045),A3(.305,.160,.125),ss(.15,.95,v5)*.85),-.06),(sd(C[...,1]),A3(.52,.315,.045)*np.ones_like(c),.02),(sd(C[...,0]),A3(.58,.57,.53)*np.ones_like(c),.02)): m=(can*1. if d is None else ss(-.007,.007,d))*ss(-.2,.2,1.05*(1-ga-ex)-.42); c=mx(c,cc*(1-.35*np.clip(.4*pe+.6*v4,0,1))[...,None],m); g=g*(1-m)+.6*m
    dJ=np.abs(sd(A[...,0])); c=c*(1-.5*(1-ss(.002,.045,dJ))*(.45+.55*v3))[...,None]; c=mx(c,A3(.045,.037,.028),(1-ss(.004,.012,dJ))*.75); c=mx(c,A3(.014,.0135,.0135),(1-ss(.006,.015,np.abs(sd(C[...,2]))))*.9); c=mx(c,A3(.012,.010,.009),(1-ss(.001,.010,(1-B[...,2])*.06))*.55); mm=ss(.22,.70,B[...,1]); c=mx(c,c*A3(.34,.31,.27),mm*.85)
    c0,g0=GU[nm]; q=np.maximum(sd_pista(X,Z),np.where(can,1.9-np.abs(d_(X,Z)),-9)*np.any([(X>u-.1)&(X<v+.1) for u,v in((-48.,-39.24),(-33.76,-9.24),(14.24,45.16),(50.64,58.))],0))>.02; c=np.where(q[...,None],c,c0); g=np.where(q,g,g0); jpg(f'T_cruz_{nm}_longe_cor',u8(np.clip(c,0,1)**(1/2.2)),78); g2=cv2.resize(g.astype(f4),(2048,2048),interpolation=cv2.INTER_AREA); jpg(f'T_cruz_{nm}_longe_orm',u8(np.stack([np.ones_like(g2),g2,np.zeros_like(g2)],-1)),86)

