"""Folha de fios (2048): cartões com 20 a 40 fios desenhados um a um. R tom, G fundo, B tom; alfa cobertura.  python3 fios.py"""
import numpy as np,cv2,os
S=2;W=H=2048*S;rn=np.random.default_rng(4);tom=np.full((H,W),.5,'f4');al=np.zeros((H,W),'f4');A=os.path.dirname(os.path.abspath(__file__))
def tira(x0,x1,n,lar,junta=.5,ponta=(.72,1.0),raiz=0.,onda=.02,mechas=5,margem=.05):
    w=(x1-x0)*S;x0*=S;t=np.linspace(0,1,60);mc=rn.uniform(.15,.85,mechas);fz=rn.uniform(0,6.28,mechas)
    for k in np.argsort(rn.random(n)):
        u0=margem+(1-2*margem)*(k+rn.uniform(.1,.9))/n;m=np.abs(mc-u0).argmin();fim=rn.uniform(*ponta);ini=rn.uniform(0,raiz) if raiz else 0
        u=u0+(mc[m]-u0)*junta*t**1.5*rn.uniform(.5,1.1)+onda*np.sin(t*rn.uniform(4,8)+fz[m])*t+rn.normal(0,.012)*np.sin(t*9+rn.uniform(0,6))*t;u=np.clip(u,.02,.98);y=(ini+(fim-ini)*t)*H;c=rn.uniform(.45,1.);l=lar*S*rn.uniform(.75,1.2)
        for a in range(59):
            f=t[a];th=max(1,int(round(l*(1 if f<.6 else 1-.72*(f-.6)/.4))));p=(int((x0+u[a]*w)*16),int(y[a]*16));q=(int((x0+u[a+1]*w)*16),int(y[a+1]*16));cv2.line(tom,p,q,float(c*(.9+.1*np.sin(f*20+k))),th,cv2.LINE_AA,4);cv2.line(al,p,q,1.,th,cv2.LINE_AA,4)
tira(0,512,48,8,.30,(.80,1.),raiz=.11);tira(512,1024,34,7,.45,(.62,1.),raiz=.13);tira(1024,1536,13,6,.55,(.55,1.),mechas=3,raiz=.05);tira(1536,1888,26,6,.10,(.35,1.),onda=.03,mechas=7,raiz=.25);tira(1888,2016,6,6,.1,(.6,1.),onda=.05,mechas=2,raiz=.38);al[:,2024*S:]=1;tom[:,2020*S:]=.75
# cor vaza para fora do fio, para a borda não clarear
im=cv2.resize(np.stack([tom*al,al],2),(2048,2048),interpolation=cv2.INTER_AREA);c,a=im[...,0].copy(),im[...,1].copy();o=np.where(a>.02,c/np.maximum(a,.02),0);w=(a>.02).astype('f4');b=o*w
for s in(2,6,20,60): 
    q=cv2.GaussianBlur(w,(0,0),s);v=cv2.GaussianBlur(b,(0,0),s)/np.maximum(q,1e-4);o=np.where((w<.5)&(q>.01)&(o==0),v,o)
o=np.where(o==0,.6,o);px=np.dstack([o,o,o,a]);cv2.imwrite(A+'/../protagonistas/fios.webp',(np.clip(px,0,1)*255+.5).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,101]);print('cobertura',[round(float(a[:,i:j].mean()),2) for i,j in((0,512),(512,1024),(1024,1536),(1536,1888),(1888,2016))])
