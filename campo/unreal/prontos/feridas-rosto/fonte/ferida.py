# Feridas do rosto na mesma régua das folhas de pele (vista frente, 2048x4096, 97,4 px por cm). Pinta: corte, roxo, inchaço e o sangue com a HORA em que chega.
import numpy as np, cv2, json, os, sys
U0,V0,W,H=274,560,1500,1960; CM=97.4; R=np.random.default_rng(7)
def P(x,y):                         # ponto na foto limpa-ele2.jpg -> folha (recorte)
    v=np.interp(y,[494-355,494,636.7,696.7,819,919],[1200-1120,1200,1650,1860,2300,2660]); return np.array([1024+(x-454.3)*3.46-U0,v-V0],'f4')
YY,XX=np.mgrid[0:H,0:W].astype('f4')
def ruido(px,s=0,o=4):
    r=np.random.default_rng(s); n=np.zeros((H,W),'f4'); a=1.
    for k in range(o): c=max(px/2**k,2); n+=a*cv2.resize(r.standard_normal((int(H/c)+3,int(W/c)+3)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC); a*=.5
    return n/n.std()
def curva(pts,n=400):
    p=np.array([P(*q[:2]) for q in pts],'f4'); w=np.array([q[2] for q in pts],'f4'); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; from scipy.interpolate import PchipInterpolator as I; s=np.linspace(0,t[-1],n); return I(t,p)(s).astype('f4'),I(t,w)(s).astype('f4'),s
class Sangue:                       # e = espessura em mm, t = quando chega (0 a 1)
    def __init__(s): s.e=np.zeros((H,W),'f4'); s.t=np.ones((H,W),'f4')
    def fio(s,pts,t0,t1,esp=.45,sem=0,treme=.6,gota=1.25):
        p,w,l=curva(pts,int(1200)); r=np.random.default_rng(sem); k=np.arange(-60,61); g=np.exp(-(k/34.)**2); g/=g.sum()
        z=np.convolve(r.standard_normal(1320),g,'same')[60:1260]; z/=z.std(); z2=np.convolve(r.standard_normal(1320),g,'same')[60:1260]; z2/=z2.std()
        d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; p=p+np.c_[-d[:,1],d[:,0]]*(z*treme*CM*.055)[:,None]; w=w*(1+.17*z2); w[-90:]*=np.interp(np.linspace(0,1,90),[0,.55,1],[1,gota,.55*gota])
        for i in range(0,1200,3):
            x,y=p[i]; a=max(w[i]*CM/20,2.); m=int(a*1.7)+3; x0,y0=int(x)-m,int(y)-m
            if x0<0 or y0<0 or x0+2*m>=W or y0+2*m>=H: continue
            q=(slice(y0,y0+2*m),slice(x0,x0+2*m)); D=np.hypot(XX[q]+JX[q]-x,YY[q]+JY[q]-y)/a; b=np.clip(1-D*D,0,1)**.5*esp*(1.35 if i>1110 else 1); n=b>s.e[q]; T=t0+(t1-t0)*i/1200; s.t[q]=np.where(b>0,np.minimum(s.t[q],T),s.t[q]); s.e[q]=np.maximum(s.e[q],b)
    def mancha(s,x,y,rx,ry,esp,t,sem=0,ang=0,fura=.0):
        c=P(x,y); a=np.radians(ang); dx,dy=XX-c[0],YY-c[1]; u=(dx*np.cos(a)+dy*np.sin(a))/(rx*CM/10); v=(-dx*np.sin(a)+dy*np.cos(a))/(ry*CM/10); d=u*u+v*v+ruido(60,sem+50,5)*.22; b=np.clip(1-d,0,1)**.6*esp*np.clip(1+fura*ruido(26,sem+9,4),0,1.6); s.t=np.where(b>s.e,np.minimum(s.t,t+.06*np.sqrt(np.clip(d,0,1))),s.t); s.e=np.maximum(s.e,b)
JX,JY=ruido(34,1,4)*2.4,ruido(34,2,4)*2.4
def gor(x,y,rx,ry,ang=0,p=2.):
    c=P(x,y); a=np.radians(ang); dx,dy=XX-c[0],YY-c[1]; u=(dx*np.cos(a)+dy*np.sin(a))/(rx*CM/10); v=(-dx*np.sin(a)+dy*np.cos(a))/(ry*CM/10); return np.exp(-(u*u+v*v)**(p/2))
def corte(pts,sem,rasga=.16):      # linha irregular; valor = profundidade 0 a 1 (abre do meio para as pontas)
    p,w,l=curva(pts,500); r=np.random.default_rng(sem); g=np.exp(-(np.arange(-20,21)/7.)**2); g/=g.sum(); z=np.convolve(r.standard_normal(560),g,'same')[30:530]; z/=z.std(); d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); p=p+np.c_[-d[:,1],d[:,0]]*(z*rasga*CM*.10)[:,None]; o=np.zeros((H,W),'f4'); r2=np.convolve(r.standard_normal(560),g,'same')[30:530]; r2/=r2.std()
    for i in range(500):
        f=np.sin(np.pi*i/499)**.55; a=max(w[i]*CM/20*f*(1+.22*r2[i]),.8); x,y=p[i]; m=int(a)+4; x0,y0=int(x)-m,int(y)-m; q=(slice(y0,y0+2*m),slice(x0,x0+2*m)); D=np.hypot(XX[q]-x,YY[q]-y)/a; o[q]=np.maximum(o[q],np.clip(1-D*D,0,1)*(.35+.65*f))
    return o
def pinta():
    # quem bate é destro: pega o lado esquerdo DELE (direita da foto) e o nariz vai para o outro lado
    C={'supercilio':corte([(531,455,1.2),(545,452,2.6),(560,455,3.1),(578,466,1.4)],3),'boca':corte([(478,697,2.0),(479,708,2.4),(477,719,1.6),(475,727,.8)],5)}
    Bx=dict(olho=np.clip(gor(550,514,22,12,6,2.6)*1.1+gor(556,470,20,8,10,2.4)*.95+gor(519,510,7,13,20)*.8,0,1),nariz=np.clip(gor(457,545,11,20,0,2.4)*.9+gor(425,520,9,8,30)*.55+gor(492,518,9,9,-30)*.6,0,1),maca=gor(572,568,16,12,-25,2.2)*.8,boca=gor(484,712,13,9)*.55+gor(500,742,14,9,-20)*.4)
    I=dict(olho=gor(553,468,19,8,8,2.6)*5.+gor(551,520,17,7,0,2.6)*4.,nariz=gor(455,545,8,16)*2.6,maca=gor(570,560,17,14,-20)*4.5,boca=gor(482,711,12,6,0,2.4)*3.2)
    S={k:Sangue() for k in ('nariz','boca','supercilio')}; s=S['nariz']
    # do nariz: sai fino da narina, abre no bigode, para na linha da boca, desce pelo canto mais baixo
    s.fio([(485,619,2.92),(486,630,3.96),(487,645,5.68),(488,660,7.05),(487,672,6.54),(484,684,4.64),(482,692,3.10)],.0,.18,.50,12,.5,1.); s.fio([(437,619,2.58),(436,632,2.92),(434,648,3.96),(433,662,4.47),(431,676,3.27),(429,689,2.06)],.04,.26,.34,11,.5,1.)
    s.mancha(491,655,9,9,.10,.10,5,-15,.6); s.mancha(429,660,7,9,.07,.16,6,0,.7); s.mancha(462,676,13,3.2,.07,.2,7,4,.8)
    s.fio([(466,691.5,.4),(476,690.5,1.2),(487,690.5,1.8),(499,692,1.1),(509,695,.9),(516,699,1.2)],.17,.34,.22,15,.2,1.); s.mancha(505,696,13,1.6,.09,.2,16,8,.9)
    s.fio([(514,697,1.61),(520,710,1.55),(521,728,1.74),(515,750,1.49),(508,772,1.67),(503,795,1.43),(500,811,2.23)],.3,.74,.46,13,.7); s.fio([(483,690,2.58),(485,705,2.48),(483,720,2.11),(478,738,1.43),(477,757,1.24)],.22,.55,.36,14,.5)
    s=S['boca']; s.mancha(478,710,4.6,7.5,.30,.0,21,0,.35); s.mancha(470,714,14,4.5,.06,.05,24,0,.8); s.fio([(478,716,2.23),(474,734,1.86),(467,752,1.49),(464,775,1.74),(461,798,1.43),(462,814,2.23)],.08,.6,.46,22,.7); s.fio([(393,699,0.93),(389,711,1.12),(391,730,0.87),(396,748,0.99)],.4,.75,.24,23,.6); s.mancha(470,790,20,7,.045,.5,25,0,1.)
    s=S['supercilio']; s.mancha(556,458,10,2.2,.34,.0,31,9,.3); s.mancha(560,466,13,5,.06,.04,36,10,.8)
    s.fio([(573,463,1.61),(584,477,1.55),(590,496,1.36),(590,520,1.55),(585,550,1.30),(581,580,1.55),(577,612,1.36),(569,650,1.55),(560,690,1.36),(550,730,1.61),(536,768,1.36),(518,803,2.23)],.04,.8,.46,32,.8); s.fio([(557,459,1.24),(553,470,1.18),(549,480,1.36)],.02,.12,.32,33,.3,1.); s.fio([(524,499,0.62),(545,507,1.05),(566,505,0.87),(578,497,0.62)],.12,.24,.26,34,.1,1.); s.fio([(566,506,0.93),(569,524,0.93),(571,545,0.81),(568,572,1.05)],.26,.55,.32,35,.6); s.mancha(588,535,5,22,.05,.3,37,4,.9)
    for k_ in S:                   # pele molhada em volta, gota solta e borda macia
        q=S[k_]; q.e=np.maximum(cv2.GaussianBlur(q.e,(0,0),3.2)*1.04,cv2.GaussianBlur(q.e,(0,0),13)*.16*np.clip(.6+.5*ruido(40,61,4),0,1.5)); q.e*=np.clip(1+.20*ruido(70,63,4),.45,1.5); q.e[q.e<.012]=0; m=(q.t<1).astype('f4'); n=cv2.GaussianBlur(m,(0,0),16)+1e-6; esp=cv2.GaussianBlur(np.where(m>0,q.t,0),(0,0),16)/n; q.t=np.where(m>0,q.t,np.where(n>.01,esp,1))
    r=np.random.default_rng(4); q=S['nariz']
    for _ in range(34):
        x,y=458+r.normal(0,46),735+r.normal(0,34); a=r.lognormal(-.35,.5)*CM/20; c=P(x,y); D=np.hypot(XX-c[0],(YY-c[1])*r.uniform(.6,1))/max(a,1.4)
        if y>640 and abs(x-458)<62 and y<806: b=np.clip(1-D*D,0,1)**.5*.2; q.t=np.where(b>0,np.minimum(q.t,r.uniform(.2,.9)),q.t); q.e=np.maximum(q.e,b)
    return C,Bx,I,S
