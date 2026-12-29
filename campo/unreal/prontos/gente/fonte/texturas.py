"""Texturas que se repetem (2K em 10 cm): jeans, veludo cotelê, malha (cor, normal OpenGL, ORM) e poro (1K em 4 cm)."""
import numpy as np,cv2,sys
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree
S=sys.argv[1];W=2048;rn=np.random.default_rng(3);v,u=np.mgrid[0:W,0:W]/W;tp=2*np.pi;n01=lambda a:(a-a.mean())/a.std()
ru=lambda sy,sx:n01(gf(rn.normal(size=(W,W)),(sy,sx),mode='wrap'));cl=lambda a:np.clip(a,0,1);sr=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
def sai(nome,cor,h,cm,rug,ao,W=W):
    px=cm/W;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px);gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px);N=np.stack([-gx,gy,np.ones_like(h)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);w=lambda s,a:cv2.imwrite(f'{S}/{nome}_{s}.jpg',(cl(a[...,::-1])*255+.5).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,80])
    w('normal',N*.5+.5)
    if cor is not None: w('cor',sr(cor));w('orm',np.stack([ao,rug,0*ao],-1))
mix=lambda a,b,t:np.array(a)*(1-t[...,None])+np.array(b)*t[...,None]
tw=.5+.5*np.sin(tp*(99*u+60*v));al=tw*(.775+.225*np.sin(tp*239*v));fi=ru(60,1.6);mx=cl(.30*al+cl(.16+.12*fi)+.05*ru(40,40));sai('jeans',mix((.012,.021,.052),(.20,.25,.33),mx),.010*al+.004*fi,10,.86-.06*al,.72+.28*al)
w=np.abs(np.sin(tp*15*u))**.55;f2=ru(6,1.2);sai('cotele',mix((.012,.011,.006),(.105,.082,.040),cl(w*(.78+.12*f2))),.055*w+.004*f2,9.9,.93-.05*w,.45+.55*w)
a=.5+.5*np.sin(tp*115*u+.9*np.sin(tp*140*v));f3=ru(1.2,1.2);m=cl(.55*a+.2+.08*f3)
for q,c0,c1 in(('malha_ela',(.34,.32,.28),(.62,.59,.53)),('malha_ele',(.020,.045,.052),(.055,.105,.118))): sai(q,mix(c0,c1,m),.009*a+.001*f3,10,.90-.04*a,.75+.25*a)
W=1024;cm=4.;v,u=np.mgrid[0:W,0:W]/W*cm;p=rn.random((int((cm/.085)**2),2))*cm;d,_=cKDTree(p,boxsize=cm).query(np.stack([v.ravel(),u.ravel()],1).clip(0,cm-1e-6),k=1);d=d.reshape(W,W);p2=rn.random((int((cm/.052)**2),2))*cm;e,_=cKDTree(p2,boxsize=cm).query(np.stack([v.ravel(),u.ravel()],1).clip(0,cm-1e-6),k=2);e=(e[:,1]-e[:,0]).reshape(W,W);h=.0034*np.minimum(d/.030,1)+.0014*np.minimum(e/.008,1)+.0016*n01(gf(rn.normal(size=(W,W)),18,mode='wrap'));sai('poro',None,gf(h,.8,mode='wrap'),cm,None,None,W)
