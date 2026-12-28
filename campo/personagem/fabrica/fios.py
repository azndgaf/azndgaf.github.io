"""Desenha os fios: 8 colunas de 256 px (raiz em cima). R = tom do fio, G = altura no tufo, B = posição, A = cobertura."""
import numpy as np,cv2
from PIL import Image
W,H,S=256,1024,2; g=np.random.default_rng(4); out=np.zeros((H,W*8,4),'u1')
def col(n,l0,l1,larg,onda,freq,espal,ponta=(.80,1.),miolo=1.,junta=.35,tufos=6,cacho=0):
    w,h=W*S,H*S; tom=np.full((h,w),90,'u1'); alt=np.zeros((h,w),'u1'); al=np.zeros((h,w),'u1'); t=np.linspace(0,1,200 if cacho else 60)
    ct=g.uniform(.12,.88,tufos); ordem=np.linspace(0,1,n)
    for i in range(n):
        x0=np.clip(.5+(g.beta(1.6,1.6)-.5)*.94,.03,.97); k=ct[np.argmin(np.abs(ct-x0))]; fim=g.uniform(*ponta); tt=t*fim; f=g.uniform(0,6.28) if g.random()<.4 else k*9
        x=x0+(k-x0)*junta*tt**1.3+(x0-.5)*espal*tt+onda*np.sin(tt*freq*6.28+f)*(.25+.75*tt)+.010*np.sin(tt*g.uniform(4,9)+g.uniform(0,6))
        y=tt*1.0
        if cacho: y=np.clip(tt+cacho*np.cos(tt*freq*6.28+f)*.55,0,1); 
        lw=g.uniform(l0,l1)*S*larg; pt=np.stack([x*w,y*h],1); c=int(np.clip(118+g.normal()*46,30,240)); z=int(60+190*ordem[i])
        for a in range(len(t)-1):
            e=1-.72*max(0,(t[a]-.55)/.45)**1.4; e*=min(1,.75+t[a]*6); q=(pt[a:a+2]*16).astype(int).reshape(-1,1,2); th=max(1,int(round(lw*e)))
            cv2.polylines(tom,[q],False,int(np.clip(c*(.92+.16*np.sin(a*.7+i)),0,255)),th+1,cv2.LINE_AA,4); cv2.polylines(alt,[q],False,z,th,cv2.LINE_AA,4); cv2.polylines(al,[q],False,int(255*min(1,lw*e/1.0)*miolo),th,cv2.LINE_AA,4)
    r=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA); b=np.repeat((np.linspace(0,255,H)).astype('u1')[:,None],W,1); return np.stack([r(tom),r(alt),b,r(al)],-1)
C=[col(105,1.6,2.8,1.,.012,1.2,.02,junta=.30),col(80,1.6,3.0,1.,.018,1.6,.03,junta=.55,tufos=4),col(62,1.5,2.6,1.,.03,1.4,.06,(.55,1.),junta=.5,tufos=5),col(11,1.1,1.9,1.,.05,1.1,.25,(.5,1.),junta=.1),
   col(74,1.7,3.0,1.,.055,3.4,.02,(.8,1.),junta=.55,tufos=3),col(46,1.8,3.0,1.,.15,9.,.05,(.6,1.),junta=.35,tufos=5,cacho=.030),col(8,7,11,1.,.03,.5,.18,(.6,1.),junta=.1)]
# trança: gomos em V, opaca
yy,xx=np.mgrid[0:H,0:W]; u=(xx/W-.5)*2; per=128.; f=((yy+np.abs(u)*70)%per)/per; lad=np.where(u>0,1,-1); f2=((yy+np.abs(u)*70+(u>0)*per/2)%per)/per
gomo=np.sin(np.pi*f2)**.6; bor=np.clip(1-np.abs(u)**6,0,1); fio=.5+.5*np.sin((f2*9+u*3*lad)*6.28+np.sin(yy*.05)); tr=np.stack([90+90*fio*gomo,255*gomo*bor,yy/H*255,255*((np.abs(u)<.82+.10*gomo))],-1)
C.append(cv2.GaussianBlur(tr.clip(0,255).astype('u1'),(3,3),0))
for i,c in enumerate(C): out[:,i*W:(i+1)*W]=c
im=Image.fromarray(out,'RGBA'); im.save('../pele/fios.webp',quality=88,alpha_quality=92,method=6,exact=True)
bg=Image.new('RGB',im.size,(60,90,60)); bg.paste(Image.merge('RGB',(im.getchannel(0),)*3),(0,0),im.getchannel(3)); bg.save('/home/claude/tmp/a.png')
import os; print(os.path.getsize('../pele/fios.webp')//1024,'KB')
