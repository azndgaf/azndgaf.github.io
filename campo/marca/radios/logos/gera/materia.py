"""Materia: tinta de fita, cromado de aerografo, xerox e osso. Tudo conta propria em numpy/skia, sem gerador de imagem."""
from traco import *
from scipy import ndimage as nd
from PIL import Image
G=nd.gaussian_filter
def ruido(h,w,s,seed=0):
    r=np.random.RandomState(seed).randn(int(h/s)+3,int(w/s)+3); z=nd.zoom(r,s,order=3 if s>1 else 0)[:h,:w] if s>1 else r[:h,:w]; return z/ (z.std()+1e-6)
def fract(h,w,seed=0,o=(180,70,26,9)): 
    z=sum(ruido(h,w,s,seed+i)*(s/180)**.45 for i,s in enumerate(o)); return z/z.std()
def masc(g,w,h,ss=2):
    F=Folha(w*ss,h*ss,'#000000'); F.c.scale(ss,ss); F.poe(g,'#ffffff'); a=F.np()[...,0].astype(np.float32)/255; return a.reshape(h,ss,w,ss).mean((1,3))
def rgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)/255
def sobre(img,m,c): 
    c=rgb(c) if isinstance(c,str) else c; return img*(1-m[...,None])+c*m[...,None]
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def rampa(t,ps):
    x=[p[0] for p in ps]; c=np.array([rgb(p[1]) for p in ps]); return np.stack([np.interp(t,x,c[:,i]) for i in range(3)],-1)
def salva(img,f,q=93): Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8)).save(f,quality=q)
