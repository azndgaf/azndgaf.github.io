"""Uso: nova, circulada, surrada, com durex, molhada. Trabalha em 2.048 e grava em 1.024."""
import numpy as np,cv2,math
W,H=2048,866; K=W/156.
def ru(r,s,oit=3,aniso=1.):
    o=0;k=1.
    for i in range(oit): e=max(1.5,s/2**i); a=r.randn(int(H/e)+3,int(W/(e*aniso))+3).astype(np.float32); o=o+k*cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC); k*=.55
    return o/np.std(o)
def vinco(r,p,q,larg,trem):
    """dobra: linha quase reta com tremor; devolve distância assinada em mm e a força ao longo dela"""
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/K; dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy); u=((xx-p[0])*dx+(yy-p[1])*dy)/L; d=((xx-p[0])*dy-(yy-p[1])*dx)/L; n=np.cumsum(r.randn(400))*.02; n-=np.linspace(n[0],n[-1],400); f=np.interp(u.ravel(),np.linspace(0,L,400),n*trem).reshape(H,W); return d+f.astype(np.float32),((u>0)&(u<L))
def gasta(img,rel,estado,sem,verso=False,outra=None):
    """img BGR 0..1 1024 -> BGR, alfa, altura (0..1, .5 = plano), brilho"""
    P=cv2.resize(img.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); R=cv2.resize(rel.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); r=np.random.RandomState(sem); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/K
    A=np.ones((H,W),np.float32); Z=R*.10; G=np.zeros((H,W),np.float32); g={'nova':0.,'circulada':.45,'surrada':1.,'durex':.85,'molhada':.55}[estado]
    pap=np.array([.80,.88,.915],np.float32); X=lambda a:W/K-a if verso else a; borda=np.minimum(np.minimum(xx,156-xx),np.minimum(yy,66-yy))
    if g>0:
        am=ru(r,42)*.5+ru(r,14)*.35; cr=1-np.abs(np.tanh(ru(r,90,4,1.3)*1.5)); cr=np.clip((cr-.90)/.10,0,1)**1.4; Z+=g*(.045*am+.12*cr)          # amassado fino
        gx=cv2.Sobel(cv2.GaussianBlur(Z,(0,0),2.2),cv2.CV_32F,1,1,ksize=3)*0+cv2.Sobel(cv2.GaussianBlur(Z,(0,0),2.0),cv2.CV_32F,.0 and 1 or 1,0,ksize=3); P*=(1-np.clip(gx*g*.55,-.10,.14))[...,None]
        P=P*(1-(cr*g*.16)[...,None])
        suj=np.clip(ru(r,170,3)*.16+.30,0,1)+.55*np.exp(-borda/3.2)+.25*np.exp(-(((xx-X(122))/26)**2+((yy-46)/20)**2)); P=P*(1-(g*.40*suj)[...,None]*(1-np.array([.44,.62,.72],np.float32)))
        F=[((X(78),-2),(X(78.6),68),1.)]
        if g>.4: F+=[((X(39.5),-2),(X(38.9),68),.6),((X(117.6),-2),(X(117.0),68),.6),((-2,33.4),(158,32.7),.45 if estado!='circulada' else .18)]
        if g>.8: F+=[((X(20),-2),(X(3),30),.5),((X(150),68),(X(133),40),.45),((X(60),30),(X(98),68),.22)]
        for p,q,f in F:
            d,m=vinco(r,p,q,1,1.); f=f*g; e=ru(r,10,3); ab=np.abs(d); Z+=-f*.42*np.exp(-(d/.55)**2)+f*.10*np.exp(-(d/2.6)**2); P*=(1-f*.13*np.exp(-((d-.55)/.8)**2)+f*.07*np.exp(-((d+.6)/.8)**2)-f*.12*np.exp(-(d/3.5)**2))[...,None]
            come=np.clip((np.exp(-(d/(.30+.45*f))**2)*(1.15*f+.28*e*f)-.30)*3.2,0,1)*m; P=P*(1-.86*come[...,None])+pap*(1-.10*np.abs(e))[...,None]*.86*come[...,None]
        ge=np.clip((g*1.25-borda/(.5+.9*g)+.35*ru(r,8))*.8,0,1)*g; P=P*(1-.55*ge[...,None])+pap*.94*.55*ge[...,None]                     # borda esfiapada
        lim=.10+.55*g*np.clip(ru(r,26,4)*.45+.30,0,3); A=np.clip((borda-lim*.55)*K*.7+.5,0,1)
        for i in range(int(1+5*max(0,g-.4))):                                                                       # rasguinhos
            x=r.uniform(8,148); y=0 if r.rand()<.5 else 66; h=r.uniform(.8,3.6)*g; a=r.uniform(-.5,.5); s=1 if y==0 else -1; c=np.int32(np.array([(x-.22,y),(x+a*h*.5,y+s*h*.55),(x+a*h,y+s*h),(x+a*h*.5+.1,y+s*h*.5),(x+.35,y)])*K); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[c],255,cv2.LINE_AA); A*=1-m/255.
        # orelha: canto dobrado para trás
        for (cx,cy),t in(((X(156),0),7.*g),((X(0),66),4.2*max(0,g-.5)*2)):
            if t<1.5: continue
            sx=-1 if cx>78 else 1; sy=1 if cy<33 else -1; u=(xx-cx)*sx+(yy-cy)*sy*1.15; A*=np.clip((u-t)*K*.7+.5,0,1); P*=(1-.20*np.exp(-np.clip(u-t,0,None)/1.1)*(u>t-1))[...,None]; dob=(u>t)&(u<t*1.92)&False
        P=cv2.addWeighted(P,1-.10*g,cv2.GaussianBlur(P,(0,0),1.3),.10*g,0); c_=P.mean(2,keepdims=True); P=P*(1-.13*g)+c_*.13*g; P=P*(1-.04*g)+.035*g
    if estado in('surrada','durex') and not verso:                                                                # caneta: recado quase apagado
        m=np.zeros((H,W),np.uint8); o=[int(66*K),int(47.2*K)] if 0 else [int(116*K),int(12.6*K)]; q=np.random.RandomState(sem+5)
        for ch in '9 74-1 8':
            if ch==' ': o[0]+=int(2.3*K); continue
            pts={'9':[(1,.5),(.3,.6),(.1,.3),(.6,0),(1,.3),(.8,1)],'7':[(0,0),(1,.05),(.4,1)],'4':[(.6,0),(0,.65),(1,.6)],'-':[(.1,.5),(.8,.48)],'1':[(.3,.2),(.6,0),(.5,1)],'8':[(.8,.15),(.2,.2),(.8,.7),(.4,1),(.1,.7),(.8,.1)]}[ch]; Pp=np.int32([(o[0]+a*1.5*K+q.uniform(-2,2),o[1]+b*2.5*K+q.uniform(-2,2)) for a,b in pts]); cv2.polylines(m,[Pp],False,255,2,cv2.LINE_AA); o[0]+=int(2.1*K)
        m=cv2.GaussianBlur(m,(0,0),.8)/255.*np.clip(.62+.3*ru(r,30),0,1)*.62; P=P*(1-m[...,None]*(1-np.array([.52,.22,.20],np.float32)))
    if estado=='durex':
        a=math.radians(86); u=(xx-X(96))*math.sin(a)+(yy-33)*math.cos(a)*(-1 if verso else 1); d,_=vinco(r,(X(95.2),-2),(X(97.2),68),1,5.); rg=np.exp(-(d/.10)**2); P=P*(1-.75*rg[...,None])+.14*.75*rg[...,None]; Z-=.3*rg
        f=np.clip((8.2-np.abs(u))*K*.7+.5,0,1)*np.clip((yy-1.3+.25*np.sign(np.sin(xx*9)))*K+.5,0,1)*np.clip((64.4-yy+.25*np.sign(np.sin(xx*9)))*K+.5,0,1); bo=np.clip(ru(r,24)*.8-1.1,0,1); P=P*(1-f[...,None]*(1-np.array([.80,.925,.965],np.float32)*(1-.05*bo[...,None]))); e=np.exp(-((np.abs(u)-8.2)/.22)**2)*(yy>1.3)*(yy<64.4); P*=(1-.20*e)[...,None]; G=np.maximum(G,f*(1-.6*bo)); Z+=f*.07+.05*e
    if estado=='molhada':
        m=np.clip(ru(r,420,2)*.55+np.exp(-borda/14)*1.5-.05,0,1); m=m*m*(3-2*m); bd=np.clip(1-np.abs(m-.5)*3.2,0,1)
        if outra is not None: o=cv2.resize(outra[:,::-1].astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); o=cv2.GaussianBlur(o,(0,0),2.4); P=P*(1-m[...,None]*(1-np.clip(o/ .93,0,1))*.34)
        P=P*(1-m[...,None]*(1-np.array([.70,.755,.785],np.float32))); P*=(1-.05*bd)[...,None]; ond=ru(r,120,2); Z+=m*.10*ond; got=np.zeros((H,W),np.float32)
        for i in range(70): x,y,s=r.uniform(3,153),r.uniform(3,63),r.uniform(.25,1.3); q=((xx-x)/s)**2+((yy-y)/(s*r.uniform(.75,1.1)))**2; got=np.maximum(got,np.sqrt(np.clip(1-q,0,1)))
        P=P*(1-.10*(got>0)[...,None]); hx=cv2.Sobel(got,cv2.CV_32F,1,0,ksize=5)+cv2.Sobel(got,cv2.CV_32F,0,1,ksize=5); P+=np.clip(hx/ (np.percentile(np.abs(hx),99.9)+1e-6),0,1)[...,None]*.16; Z+=got*.5; G=np.maximum(G,np.maximum(m*.72,(got>0)*1.))
    q=lambda a:cv2.resize(a.astype(np.float32),(1024,433),interpolation=cv2.INTER_AREA); return np.clip(q(P),0,1),np.clip(q(A),0,1),np.clip(q(Z)*.5+.5,0,1),np.clip(q(G),0,1)
