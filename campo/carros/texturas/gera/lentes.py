"""Lentes: farol amarelado (névoa de sol), ranhura interna de farol antigo, gomo (relevo de almofada) e prisma refletivo de lanterna."""
from comum import *
n=1024
def farol():   # policarbonato queimado: amarelo leitoso, mais forte em cima, microtrinca e risco de lixa
    from mascaras import riscos
    m=(.25,.25); a=ruido(n,n,.10,m,1,2.2); b=ruido(n,n,.012,m,2,1.8); c=ruido(n,n,.0016,m,3,1.4); d1,d2,_=celulas(n,n,5200,4,m); w=[ruido(n,n,.006,m,s,2.2)*5 for s in (5,6)]; t=desloca(np.exp(-(d2-d1)/.00011),*w)*suave(0,1.4,b+.6*a); R=cv2.resize(riscos(2600,2*n,14,170,7,(.4,1.),curva=.35,forca=(.08,.6)),(n,n),interpolation=cv2.INTER_AREA)
    am=np.clip(.62+.16*a+.08*b,0,1); cor=mistura(np.array([.93,.90,.80]),np.array([.80,.62,.30]),am*.75)*(1+.05*c-.18*t+.10*R)[...,None]; H=c*.0000016-t*.000010-R*.000005; salva('lente/farol',m,cor=np.clip(cor,0,1),H=H.astype(np.float32),rug=np.clip(.40+.10*b*.5+.20*am+.25*R+.2*t,0,1),ao=np.ones((n,n)))
def ranhura(): # colunas cilíndricas com degraus
    m=(.12,.12); x=(np.arange(n)+.5)/n; X,Y=np.meshgrid(x,x); k=16; p=X*k%1; lg=.12/k; H=np.sqrt(np.maximum(1-((p-.5)*1.5)**2,0))*lg*.30; bl=(Y*4%1); H=H*(.72+.28*np.sin(np.floor(X*8)*2.1+np.floor(Y*4)*1.7)); H-=np.exp(-(np.minimum(bl,1-bl)*.03/.0005)**2)*.0004+np.exp(-(np.minimum(p,1-p)*lg/.00035)**2)*.0003; H=np.roll(borra(H,1.2),(100,32),(0,1))    # a borda da imagem cai no meio do gomo
    salva('lente/ranhura',m,H=H.astype(np.float32),rug=np.full((n,n),.06),ao=np.ones((n,n)),forca=.8,qn=96)
def gomo():    # almofadinhas de 5 mm, como o verso da lanterna
    m=(.08,.08); x=(np.arange(n)+.5)/n; X,Y=np.meshgrid(x,x); k=16; p,q=X*k%1-.5,Y*k%1-.5; lg=.08/k; H=(.25-p*p)*lg*.55+(.25-q*q)*lg*.55-np.exp(-(np.minimum(.5-abs(p),.5-abs(q))*lg/.00022)**2)*.00022; H=np.roll(borra(H,1.),(32,32),(0,1)); e=np.exp(-(np.minimum(.5-abs(p),.5-abs(q))*lg/.00035)**2); e=np.roll(e,(32,32),(0,1)); q=np.roll(q,32,0); cor=np.ones((n,n,3))*(1-.30*e+.08*(q+.5))[...,None]
    salva('lente/gomo',m,cor=np.clip(cor*.95,0,1),H=H.astype(np.float32),rug=np.clip(.07+.08*e,0,1),ao=np.ones((n,n)),forca=.75)
def prisma():  # canto de cubo: hexágonos de 2,4 mm com três faces
    nx,ny=20,12; pa=.048/nx; m=(.048,pa*np.sqrt(3)*ny); S=2; N_=n*S; X=(np.arange(N_)+.5)/N_*m[0]; Y=(np.arange(N_)+.5)/N_*m[1]; X,Y=np.meshgrid(X,Y); h=pa*np.sqrt(3)
    f=lambda ox,oy:((X-ox+pa/2)%pa-pa/2,(Y-oy+h/2)%h-h/2); a,b=f(0,0),f(pa/2,h/2); u=np.hypot(*a)<np.hypot(*b); x=np.where(u,a[0],b[0]); y=np.where(u,a[1],b[1]); an=np.degrees(np.arctan2(y,x)); s=((an-30)//120*120+90); nxv=np.cos(np.radians(s))*.62; nyv=np.sin(np.radians(s))*.62; d=np.maximum.reduce([np.abs(x),np.abs(x*.5+y*.866),np.abs(x*.5-y*.866)]); borda=suave(pa/2-.00012,pa/2-.00002,d); ar=np.minimum.reduce([np.abs(x*np.sin(np.radians(t))-y*np.cos(np.radians(t)))+(9*((x*np.cos(np.radians(t))+y*np.sin(np.radians(t)))<0)) for t in (30,150,270)]); lin_=np.maximum(suave(.00009,.00002,ar),borda)
    r=lambda a:cv2.resize(a.astype(np.float32),(n,n),interpolation=cv2.INTER_AREA); N=np.stack([r(nxv*(1-lin_)),r(-nyv*(1-lin_)),np.full((n,n),.785)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); t=r(.78+.22*np.cos(np.radians(s-70))); l=r(lin_); cor=np.repeat((t*(1-.35*l))[...,None],3,-1); salva('lente/prisma',m,cor=cor,N=N,rug=np.clip(.05+.12*l,0,1),ao=np.ones((n,n)))
if __name__=='__main__': farol(); ranhura(); gomo(); prisma()
