# Lambe-lambe dos personagens no muro, com a Empena passada de rolo por cima
import numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter as gf,map_coordinates,distance_transform_edt as edt
import tinta
K='/home/claude/campo-repo/campo/'; Wd,Ht=2400,1698; r=np.random.default_rng(7)
def lad(f,s): a=Image.open(f).convert('RGB'); a=a.resize((s,s)); W=Image.new('RGB',(Wd,Ht)); [W.paste(a.transpose(Image.FLIP_LEFT_RIGHT) if (x//s+y//s)%2 else a,(x,y)) for x in range(0,Wd,s) for y in range(0,Ht,s)]; return np.asarray(W).astype(np.float32)/255
m=lad(K+'unreal/prontos/kit-portao/T_kit_muro_reboco.jpg',1200); n=np.asarray(Image.open(K+'unreal/prontos/kit-portao/T_kit_muro_reboco_normal.jpg').convert('RGB').resize((1200,1200))).astype(np.float32)/255; n=np.tile(n,(2,2,1))[:Ht,:Wd]
no=lambda s:(lambda q:q/q.std())(gf(r.normal(0,1,(Ht//4+1,Wd//4+1)),s/4).repeat(4,0).repeat(4,1)[:Ht,:Wd]); luz=1+.55*(n[...,0]-.5)+.4*(n[...,1]-.5); M=m/m.mean()*.62*np.array([.98,.97,.93]); M=(M*luz[...,None]*(1+.06*no(160)[...,None]))
yy=np.linspace(0,1,Ht)[:,None]; M*= (1-.22*np.clip((yy-.72)/.28,0,1)*(.6+.4*no(60)))[...,None]
def cartaz(img,papel,x0,y0,w,h,giro,sem):
    global M; q=np.random.default_rng(sem); a=Image.open(img).convert('L').resize((w,int(w*853/640)),Image.LANCZOS); a=np.asarray(a).astype(np.float32)/255; a=a[int((a.shape[0]-h)*.30):][:h]; h=a.shape[0]
    a=np.clip((a-np.percentile(a,3))/(np.percentile(a,96)-np.percentile(a,3)),0,1); loc=gf(a,60); a=np.clip(.5+(a-loc)*1.7+(loc-.5)*.85,0,1)**1.08
    Y,X=np.mgrid[0:h,0:w].astype(np.float32); t=math.radians(38) if False else .66; u=(X*np.cos(t)+Y*np.sin(t))/8.2; v=(-X*np.sin(t)+Y*np.cos(t))/8.2; ret=.5+.25*(np.cos(u*6.283)+np.cos(v*6.283)); T=np.clip((ret-(1-(1-a))**1.0+ .0)*4.2+.5,0,1); T=np.clip((1-a-ret*.92+.06)*5+.5,0,1)       # reticula de cartaz
    dob=sum((lambda s:(lambda z:np.exp(-np.abs(z)/.05)*q.uniform(.3,1))((lambda z:z/z.std())(gf(q.normal(0,1,(h//4+1,w//4+1)),s/4).repeat(4,0).repeat(4,1)[:h,:w])))(s) for s in(70,110,40)); gro=(lambda z:z/z.std())(gf(q.normal(0,1,(h,w)),1.4))
    P=np.array(papel)/255; C=P*(1-.93*T[...,None]*(.985+.015*gro[...,None]))*(1+.10*(dob[...,None]-.4))*(1+.035*(lambda z:z/z.std())(gf(q.normal(0,1,(h//4+1,w//4+1)),30).repeat(4,0).repeat(4,1)[:h,:w])[...,None])
    b=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); ras=(lambda s:(lambda z:z/z.std())(gf(q.normal(0,1,(h//2+1,w//2+1)),s/2).repeat(2,0).repeat(2,1)[:h,:w])); borda=b-6-5*ras(9)-10*np.clip(ras(60)-.4,0,9); fal=ras(75)*.8+ras(16)*.34+ras(5)*.12-2.05+1.3*np.clip(1-b/170,0,1); A=np.clip(np.minimum(borda/2,-fal*16),0,1); claro=np.clip(1-np.abs(np.minimum(borda/9,-fal*4)-.5)*2,0,1)*(A>.4)   # miolo branco no rasgo
    C=C*(1-claro[...,None]*.8)+np.array([.90,.88,.84])*claro[...,None]*.8; ly=np.clip(M[y0:y0+h,x0:x0+w].mean(-1)/.6,.75,1.2)
    im=Image.fromarray((np.dstack([np.clip(C*(.80+.2*ly[...,None]),0,1),A])*255).astype(np.uint8),'RGBA').rotate(giro,expand=True,resample=Image.BICUBIC); I=np.asarray(im).astype(np.float32)/255; hh,ww=I.shape[:2]; Y0,X0=max(0,y0),max(0,x0); hh=min(hh,Ht-Y0); ww=min(ww,Wd-X0); I=I[:hh,:ww]; s=gf(I[...,3],7); S=M[Y0:Y0+hh,X0:X0+ww]; S*=(1-.42*s[...,None]); S[:]=S*(1-I[...,3:])+I[...,:3]*I[...,3:]
import math
cartaz('/home/claude/livro/img/ele3.jpg',(232,228,216),1240,36,960,1260,1.6,5)
cartaz('/home/claude/livro/img/ele2.jpg',(240,180,0),170,64,960,1260,-1.2,9)
im=Image.fromarray((np.clip(M,0,1)*255).astype(np.uint8))
tinta.pinta(['NiNguÉm é rePeTidO'],470,560,(16,16,18),'/tmp/np.png',sem=11,falha=.12,esc=1.5,marg=110); t=Image.open('/tmp/np.png'); s=2380/t.width; t=t.resize((2380,int(t.height*s)),Image.LANCZOS); im.paste(t,(20,Ht-t.height+70),t); im.save('/home/claude/livro/img/gente.jpg',quality=90); im.resize((1500,1061)).save('/tmp/a.jpg',quality=88); print(t.size)
