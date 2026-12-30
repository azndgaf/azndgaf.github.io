# Malha do asfalto e o mapa de longe (cor e rugosidade assadas, 12,7 mm por ponto): serve além de 25 m e no celular do editor. python3 longe.py
from cena import *; from sai import *
n=4096; G=[]; MT_={}
for L_,nm in enumerate(NOMES):
    r=lambda k:cv2.resize(cv2.imread(f'{S}/M_cruz_{nm}_{k}.png').astype(f4)/255,(n,n),interpolation=cv2.INTER_CUBIC)[...,::-1]; ti,da,tr=r('tinta'),r('dano'),r('trato'); M=Mapa(n,QX[L_]); a,b,d=nuvem(M.X,M.Z,9.,1),nuvem(M.X,M.Z,.45,2),nuvem(M.X,M.Z,.05,3,2)
    n=4096; c=np.full((n,n,3),1,f4)*A3(.072,.070,.066)*(.30+1.04*tr[...,2])[...,None]*(.8+.36*a)[...,None]*(1-.12*tr[...,0])[...,None]*(.8+.4*d)[...,None]; q=ss(-.004,.004,(da[...,2]-.5)*.16); c=mx(c,A3(.046,.0445,.043)*(.34+1.21*tr[...,2])[...,None],q); g=.84-.17*tr[...,0]; pi=ss(.004,-.004,(1-da[...,1])*.10-.026); c=mx(c,A3(.0125,.012,.0128),pi*.9); ga=.17+.62*tr[...,0]+.75*(b-.5)
    for i,ex,cc in((2,.30,A3(.235,.066,.046)),(1,.04,A3(.56,.33,.03)),(0,0.,A3(.60,.59,.55))): m=ss(-.007,.007,(ti[...,i]-.5)*.16)*np.clip(.95-ga-ex+.25,0,1); c=mx(c,cc*(1-.33*tr[...,0])[...,None],m); g=g*(1-m)+.58*m
    ol=ss(.18,.75,tr[...,1]); c=mx(c,c*.16+.0055,ol*.86); fr=1-ss(.003,.012,(1-da[...,0])*.06); c=mx(c,A3(.0045,.004,.0035),fr*.8); jpg(f'T_cruz_{nm}_longe_cor',u8(np.clip(c,0,1)**(1/2.2)),88); g2=cv2.resize(g,(2048,2048),interpolation=cv2.INTER_AREA); jpg(f'T_cruz_{nm}_longe_orm',u8(np.stack([np.ones_like(g2),g2,np.zeros_like(g2)],-1)),88)
    V,F,uv=malha_pista(L_); P=np.stack([V[:,0],V[:,2],-V[:,1]],1); UV=np.stack([uv[:,0],1-uv[:,1]],1); G.append(dict(nome='asfalto_'+nm,mat=nm+'_longe',P=P,UV=UV,F=F)); MT_[nm+'_longe']=dict(normal=0)
gltf('chao',G,MT_)
