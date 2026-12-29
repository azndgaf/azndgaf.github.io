# Concreto do poste, por fora e por dentro, em código: T_concreto_poste (1 m, 2048) e T_concreto_quebrado (0,5 m, 1536). Repetem sem emenda. cor, normal (OpenGL), orm. Uso: python3 texturas.py tex
import numpy as np,cv2,sys,os
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree
R=np.random.default_rng(4); S=sys.argv[1]
def ru(n,s,semente=0):   # ruído liso que repete
    x=gf(R.standard_normal((n,n)).astype('f4'),s,mode='wrap'); return x/x.std()
def normal(h,px):   # h em metros, px = metros por pixel
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px); gy=(np.roll(h,1,0)-np.roll(h,-1,0))/(2*px); n=np.dstack([-gx,-gy,np.ones_like(h)]); return ((n/np.linalg.norm(n,axis=2,keepdims=True)*.5+.5)*255+.5).astype('u1')
def poe(nome,cor,h,ru_,ao,px,q=90):
    s=np.clip(cor,0,1); s=np.where(s<=.0031308,s*12.92,1.055*s**(1/2.4)-.055); w=lambda k,a:cv2.imwrite(f'{S}/{nome}_{k}.jpg',a[...,::-1],[1,q]); w('cor',(s*255+.5).astype('u1')); w('normal',normal(h,px)); w('orm',(np.clip(np.dstack([ao,ru_,np.zeros_like(ao)]),0,1)*255).astype('u1'))
def pontos(n,m,L):   # m pontos num ladrilho L que repete -> distancia e indice
    p=R.random((m,2))*L; P=np.concatenate([p+np.array([i,j])*L for i in(-1,0,1) for j in(-1,0,1)]); g=(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1)+.5)*L/n; return P,m,g
# ---- por fora: nata de cimento, areia que aparece, bolha, escorrido de forma
n=2048; px=1/n; g1,g2,g3,g4=ru(n,120),ru(n,26),ru(n,5),ru(n,1.0); esc=gf(R.standard_normal((n,n)).astype('f4'),(160,5),mode='wrap'); esc/=esc.std()
P,m,g=pontos(n,900,1.); T=cKDTree(P); d,i=T.query(g.reshape(-1,2),workers=-1); d=d.reshape(n,n); i=(i%m).reshape(n,n); rb=(R.random(m)**3*.0042+.0007)[i]; bol=np.clip((rb-d)/(.35*rb),0,1); gasto=np.clip(.5+.5*g2+.35*g1,0,1)   # onde a nata foi embora aparece areia
P2,m2,_=pontos(n,70000,1.); d2,i2=cKDTree(P2).query(g.reshape(-1,2),workers=-1); i2=(i2%m2).reshape(n,n); d2=d2.reshape(n,n); areia=np.clip(1-d2/.0021,0,1); tom=R.normal(0,1,m2)[i2]
h=.00016*g3+.00005*g4+.00035*g2*.4+gasto*areia*.00042-bol*.0021
fis=np.zeros((n,n),'f4'); a=np.abs(gf(ru(n,34),2,mode='wrap')); fis=np.clip(1-a/.018,0,1)*np.clip(g1-.75,0,1); h-=fis*.0005
b=.245*(1+.10*g1+.07*g2+.05*esc+.045*g3+.05*g4); cor=np.dstack([b*1.03,b*.99,b*.915]); cor*=(1+gasto*areia*.16*tom)[...,None]; cor*=(1-.62*bol-.55*fis)[...,None]
poe('T_concreto_poste',cor,h,.86+.05*g3*.5-.05*gasto,1-.6*bol-.3*fis,px)
# ---- por dentro: argamassa clara, areia, pedra de granito cinza-azulada quebrada ou solta, furo
n=1536; L=.5; px=L/n; g1,g2,g3,g4=ru(n,90),ru(n,20),ru(n,4),ru(n,.9); P,m,g=pontos(n,950,L); dd,ii=cKDTree(P).query(g.reshape(-1,2)+np.dstack([g2,np.roll(g2,300,0)]).reshape(-1,2)*.0009,k=2,workers=-1); e=((dd[:,1]-dd[:,0])).reshape(n,n); ii=(ii[:,0]%m).reshape(n,n); d=dd[:,0].reshape(n,n); tam=(R.random(m)**1.4*.0065+.0022)[ii]; ang=R.random((m,2))*2-1; pe=np.clip((tam-d+.0006*g3)/.0007,0,1)*np.clip(e/.0012,0,1)
rel=(g-0).copy(); q=P[:m][ii]; dl=(g-q+L/2)%L-L/2; fac=(dl*ang[ii]).sum(-1)*.55; tipo=R.random(m)[ii]; alt=np.where(tipo<.62,.0022,-.0020)
P2,m2,_=pontos(n,42000,L); d2,i2=cKDTree(P2).query(g.reshape(-1,2),workers=-1); i2=(i2%m2).reshape(n,n); areia=np.clip(1-d2.reshape(n,n)/.0017,0,1); tom=R.normal(0,1,m2)[i2]
h=(1-pe)*(.0007*g2*.6+.00035*g3+areia*.0006+.00008*g4)+pe*(alt+fac+.00012*g3+.00010*g4)
solta=pe*(tipo>=.62); pt=R.random(m)[ii]; cr=R.normal(0,1,(n,n)); sal=gf(cr,1.1,mode='wrap'); sal/=sal.std()
arg=.36*(1+.07*g1+.07*g2+.05*g3+.06*g4)*(1+areia*.13*tom); arg=np.dstack([arg*1.02,arg*.985,arg*.90]); pc=(.085+.17*pt)*(1+.30*np.clip(sal,-1.3,2)); ped=np.dstack([pc*(1+.10*(tipo<.12)),pc*1.0,pc*(1.06-.16*(tipo<.12))]); w=(pe*(tipo<.62))[...,None]; cor=arg*(1-w)+ped*w; cor*=(1-.30*solta)[...,None]; bd=np.exp(-((tam-d)/.0006)**2); cor*=(1-.35*bd*(e>.001))[...,None]
poe('T_concreto_quebrado',cor,h,.93-.18*w[...,0],1-.45*bd-.35*solta,px)
