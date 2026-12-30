"""Relevo de detalhe que se repete a cada 10 cm (usa a segunda UV): plástico granulado e couro. 1024, OpenGL. python3 detalhe.py pasta"""
import numpy as np,sys; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter as gf; from PIL import Image
N=1024; g=np.random.default_rng(5); Y,X=np.mgrid[0:N,0:N]/N
def celula(n,jit=.42):                                       # voronoi que fecha nas bordas: distância à fresta entre células
    m=int(n); a=np.stack(np.meshgrid(np.arange(m),np.arange(m)),-1).reshape(-1,2)+.5; a[:,0]+=(a[:,1]//1%2)*.5; a=((a+g.uniform(-jit,jit,a.shape))/m)%1; T=np.vstack([a+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); w=gf(g.normal(size=(2,N,N)),(0,14,14),mode='wrap'); w=w/w.std()*.10/m; d,i=cKDTree(T).query(np.stack([X+w[0],Y+w[1]],-1).reshape(-1,2),k=2); return ((d[:,1]-d[:,0])*m).reshape(N,N),g.random(len(a))[i[:,0]%len(a)].reshape(N,N)
s=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); fino=lambda k:(lambda a:a/a.std())(gf(g.normal(size=(N,N)),k,mode='wrap'))
def grava(h,mm,nome): h=h*mm/1000/(.1/N); dx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; dy=(np.roll(h,1,0)-np.roll(h,-1,0))/2; n=np.stack([-dx,-dy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); Image.fromarray(((n*.5+.5)*255+.5).astype(np.uint8)).save(f'{sys.argv[1]}/{nome}',quality=93)
c,a=celula(84); grava(gf(s(c,.02,.42)*(.75+.25*a),.7,mode='wrap')+.05*fino(1.2),.085,'T_det_plastico_normal.jpg')
c,a=celula(66); d,b=celula(19,.48); grava(gf(s(c,.0,.34)*(.7+.3*a),.8,mode='wrap')-.45*(1-s(d,.0,.05))*s(gf(fino(20),1),-.4,1.)+.06*fino(1.),.13,'T_det_couro_normal.jpg')
