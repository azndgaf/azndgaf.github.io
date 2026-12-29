# Pixo que pega na parede: tira o brilho borrado do atlas velho e faz tinta de verdade. R = tinta cheia, G = névoa e pingo miúdo do spray, B = espessura (borda e escorrido)
import numpy as np, sys
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, zoom, distance_transform_edt as edt
R=np.random.default_rng(11); A=np.asarray(Image.open('../../unreal/exporta/obra/T_atlas1.png'))[...,3].astype('f4')/255; H,L=512,1024
def ruido(s,h=H,l=L): n=gf(R.standard_normal((h,l)),s,mode='wrap'); return n/n.std()
S=np.zeros((H*8,L*4,3),'u1')
for li in range(8):
    for co in range(4):
        a=A[li*256:li*256+256,co*512:co*512+512]; a=zoom(a,2,order=3); a=gf(a,1.5); T=.62
        borda=a+.035*ruido(2.2)+.05*ruido(9); m=borda>T; dentro=edt(m); fora=edt(~m)
        esc=np.zeros((H,L)); ys,xs=np.where(m&~np.roll(m,-1,0)); n=int(R.integers(5,12)); por=R.choice(len(ys),min(n,len(ys)),replace=False) if len(ys) else []
        for k in por:   # escorrido: fio que afina e termina em gota
            y,x=int(ys[k]),int(xs[k]); c=int(R.uniform(18,150)*R.random()**.6+14); w=R.uniform(1.6,3.4); dx=0
            for i in range(c):
                yy=y+i
                if yy>=H-6: break
                dx+=R.normal(0,.05); r=w*(1-.45*i/c)+(1.5*np.exp(-((c-i)/5)**2)); x0=int(x+dx-7); xx=np.arange(max(0,x0),min(L,x0+15)); esc[yy,xx]=np.maximum(esc[yy,xx],np.clip(r-abs(xx-x-dx)+.5,0,1))
        gasto=np.clip(.93+.10*ruido(1.0)+.07*ruido(22)-.25*np.clip(ruido(3)-1.9,0,1),0,1); falha=np.clip(ruido(5)*.5+ruido(1.3)*.5-1.35,0,1)*1.6
        R0=np.clip(np.clip(dentro/1.6,0,1)*gasto-falha*.8,0,1); R0=np.maximum(R0,esc*.95)
        nev=np.exp(-fora/9.)*.30*(~m); p=np.exp(-fora/16.)*.085*(~m); pt=gf((R.random((H,L))<p).astype('f4'),.7)*3.2; G0=np.clip(nev*(.55+.45*np.clip(ruido(.8),-1,1))+pt,0,1)
        B0=np.clip(.55*np.exp(-((dentro-2.5)/2.2)**2)*m+.35*m+esc*.9,0,1); S[li*H:li*H+H,co*L:co*L+L]=(np.stack([R0,G0,B0],-1)*255).astype('u1')
Image.fromarray(S).save('T_pixo_tinta.png',optimize=True); print(S.shape)
