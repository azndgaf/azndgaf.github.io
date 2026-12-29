"""Folhas de pele soltas: relevo em cm, normal OpenGL, cor em alfa. python3 folhas_pele.py saida. Tudo desenhado por conta, sem foto."""
import numpy as np,cv2,sys
from scipy.spatial import cKDTree
S=sys.argv[1].rstrip('/')+'/';sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));cl=lambda a:np.clip(a,0,1)
def G(a,s): return cv2.GaussianBlur(a.astype('f4'),(0,0),s,borderType=cv2.BORDER_REFLECT)
def W(a,s):      # borra dando a volta: a folha se repete
    p=min(int(4*s)+2,a.shape[0]);return cv2.GaussianBlur(np.pad(a.astype('f4'),p,mode='wrap'),(0,0),s)[p:-p,p:-p]
n01=lambda a:(a-a.mean())/(a.std()+1e-9);RN=lambda s:np.random.default_rng(s)
def rui(N,s,sd,vol=True,M=None): return n01((W if vol else G)(RN(sd).normal(size=(N,M or N)),s))
def normal(h,cm,vol=True):
    px=cm/h.shape[1];d=(lambda a,e:(np.roll(a,-1,e)-np.roll(a,1,e))/(2*px)) if vol else (lambda a,e:np.gradient(a,px,axis=e));gx,gy=d(h,1),d(h,0);n=np.stack([-gx,gy,np.ones_like(h)],-1);return n/np.linalg.norm(n,axis=-1,keepdims=True)*.5+.5
def grava(nm,a,q=92):
    a=(cl(a)*255+.5).astype('u1');a=a[...,[2,1,0,3]] if a.ndim==3 and a.shape[2]==4 else a[...,::-1] if a.ndim==3 else a;cv2.imwrite(S+nm,a,[cv2.IMWRITE_JPEG_QUALITY,q] if nm.endswith('jpg') else [cv2.IMWRITE_PNG_COMPRESSION,9])
def celula(N,dens,sd,an=1.,k=2):
    p=RN(sd).random((dens,2))*N;gy,gx=np.mgrid[0:N,0:N];t=cKDTree(np.concatenate([(p+[i*N,j*N])*[1,an] for i in(-1,0,1) for j in(-1,0,1)]));d,i=t.query(np.stack([gy.ravel(),gx.ravel()*an],1),k=k,workers=-1);return d.reshape(N,N,k),(i[:,0]%dens).reshape(N,N)
def pinta(h,x,y,r,f):      # carimba f(dx,dy) dando a volta
    N,M=h.shape[:2];R=int(r)+2;ys=np.arange(int(y)-R,int(y)+R+1);xs=np.arange(int(x)-R,int(x)+R+1);dy,dx=np.meshgrid(ys-y,xs-x,indexing='ij');h[np.ix_(ys%N,xs%M)]+=f(dx,dy)
# ---- 1. poro aberto: 2048 px = 4 cm
N=2048;C=4.;P=N/C
d,_=celula(N,int((C/.060)**2),1,.8);l1=d[...,1]-d[...,0];d,_=celula(N,int((C/.034)**2),2,1.25);l2=d[...,1]-d[...,0]
h=.0032*sm(0,.013*P,l1)+.0014*sm(0,.008*P,l2)+.0022*rui(N,.05*P,3)+.0010*rui(N,.012*P,4);cav=np.zeros((N,N),'f4');rn=RN(5);q=rn.random((9000,2))*N;ok=[];t=[]
dens=cl(.55+.35*rui(N,.35*P,6));bk=set()
for x,y in q:
    k=(int(x/(.052*P)),int(y/(.052*P)))
    if k in bk or rn.random()>dens[int(y),int(x)]: continue
    bk.add(k);ok.append((x,y))
for x,y in ok[:1900]:
    r=P*np.clip(rn.lognormal(-3.95,.38),.009,.048);an=rn.normal(1.35,.35);e=rn.uniform(1.15,1.9);c,s=np.cos(an),np.sin(an);pf=.012*(r/(.03*P))**.8
    def f(dx,dy,mode=0):
        u=dx*c+dy*s;v=(-dx*s+dy*c)*e;u=u*np.where(u>0,.78,1.15);w=np.hypot(u,v)/r;return np.exp(-(w/.72)**2.6) if mode else -pf*np.exp(-(w/.75)**2.4)+pf*.22*np.exp(-((w-1.45)/.38)**2)
    pinta(h,x,y,r*3,f);pinta(cav,x,y,r*3,lambda a,b:f(a,b,1)*rn.uniform(.45,1.))
grava('poro_aberto_normal.jpg',normal(h,C));grava('poro_aberto_altura_cavidade_rugosidade.jpg',np.stack([cl(.5+h/.03),1-cl(cav)*.55,cl(.52+.10*rui(N,.03*P,7)*.5+.22*cl(cav)-.10*sm(0,.02*P,l1))],-1));HP,CP=h,cl(cav)
# ---- 2. marca antiga de espinha: 2048 px = 8 cm, repete
C=8.;P=N/C;hb=.0022*rui(N,.10*P,11);h=hb.copy();cor=np.zeros((N,N),'f4');cor2=np.zeros((N,N),'f4');rn=RN(12);ag=[(rn.random(2)*N) for _ in range(9)]
for i in range(96):
    x,y=(ag[rn.integers(9)]+rn.normal(0,.95*P,2))%N if i<74 else rn.random(2)*N;tp=rn.choice(3,p=[.42,.30,.28]);an=rn.uniform(0,6.3);e=rn.uniform(1.,1.7);c,s=np.cos(an),np.sin(an);fa=rn.random()*6
    r=P*(rn.uniform(.035,.07) if tp==0 else rn.uniform(.10,.20) if tp==1 else rn.uniform(.22,.42));pf=(rn.uniform(.022,.042),rn.uniform(.020,.034),rn.uniform(.016,.028))[tp];ex=(2.0,3.2,2.)[tp]
    def f(dx,dy):
        u,v=dx*c+dy*s,(-dx*s+dy*c)*e;t=np.arctan2(v,u);w=np.hypot(u,v)/(r*(1+.12*np.sin(2*t+fa)+.07*np.sin(3*t-fa*2)));return -pf*np.exp(-w**ex)+pf*.16*np.exp(-((w-1.35)/.3)**2)*(tp<2)
    pinta(h,x,y,r*3,f)
for _ in range(34):
    x,y=(ag[rn.integers(9)]+rn.normal(0,1.1*P,2))%N;r=P*rn.uniform(.07,.21);fa=rn.random()*6;a=rn.uniform(.25,.85);m=rn.random()<.45
    pinta(cor if m else cor2,x,y,r*2.4,lambda dx,dy:a*np.exp(-(np.hypot(dx,dy)/(r*(1+.2*np.sin(2*np.arctan2(dy,dx)+fa)+.12*np.sin(3*np.arctan2(dy,dx)))))**2.6))
ms=W(cl((-(h-hb)-.004)/.02),.012*P);tx=1+.18*rui(N,.02*P,13);a1,a2,a3=cl(cor*tx),cl(cor2*tx),cl(ms)*.35;al=1-(1-a1*.62)*(1-a2*.55)*(1-a3);rgb=(np.array([.62,.24,.20])*(a1*.62)[...,None]+np.array([.42,.24,.16])*(a2*.55)[...,None]+np.array([.55,.34,.26])*a3[...,None])/(a1*.62+a2*.55+a3+1e-6)[...,None]
grava('espinha_antiga_normal.jpg',normal(h,C));grava('espinha_antiga_cor_alfa.png',np.dstack([rgb,al]));HE,AE=h,np.dstack([rgb,al])
# ---- 3. sarda leve: 2048 px = 8 cm, repete
def sardas(N,M,P,n,sd,peso=None):
    a=np.zeros((N,M),'f4');rn=RN(sd)
    for _ in range(n):
        x,y=rn.random()*M,rn.random()*N
        if peso is not None and rn.random()>peso[int(y),int(x)]: continue
        r=P*np.clip(rn.lognormal(-3.0,.45),.022,.15);fa=rn.random(3)*6.3;e=rn.uniform(1,1.5);f=rn.uniform(.12,.75)*(r/(.05*P))**.25
        def q(dx,dy): dx,dy=dx*np.cos(fa[0])+dy*np.sin(fa[0]),dy*np.cos(fa[0])-dx*np.sin(fa[0]);t=np.arctan2(dy*e,dx);w=np.hypot(dx,dy*e)/(r*(1+.13*np.sin(2*t+fa[0])+.08*np.sin(3*t+fa[1])+.04*np.sin(5*t+fa[2])));return f*np.exp(-w**2.2)
        pinta(a,x,y,r*2.2,q)
    return a
a=sardas(N,N,P,1500,21);a=cl(W(a,.007*P)*(1+.10*rui(N,.010*P,22)))*.55;t=rui(N,.2*P,23)*.5;grava('sarda_cor_alfa.png',np.dstack([.50+.05*t,.29+.03*t,.17+.02*t,a]));AS=np.dstack([.50+.05*t,.29+.03*t,.17+.02*t,a])
# ---- 4. cicatriz na sobrancelha: 1024 x 512 px = 4 x 2 cm, carimbo
M_,N_=1024,512;P=256.;y,x=np.mgrid[0:N_,0:M_]/P;x-=2;y-=1;an=-1.02;u=x*np.cos(an)+y*np.sin(an);v=-x*np.sin(an)+y*np.cos(an);v=v-.10*np.sin(u*1.7)-.030*np.sin(u*6.1+1)-.012*np.sin(u*17);r1=rui(N_,8,31,False,M_);r2=rui(N_,2.4,32,False,M_)
lg=.055+.030*np.sin(u*3.1+.6)+.016*np.sin(u*9)+.010*r1;lg=np.maximum(lg,.012);pt=sm(-.96,-.70,u)*sm(.98,.62,u);ce=np.exp(-(np.abs(v)/lg)**3.2)*pt;bo=np.exp(-((np.abs(v)-lg*1.45)/.045)**2)*pt
br=np.exp(-((v-.16*(u-.25))/(.028))**2)*sm(.05,.2,u)*sm(.62,.4,u)*.6;h=.018*ce*(1+.22*r1)-.010*bo+.004*ce*np.sin(u*70+2*r1)*.6+.008*br
for ux in(-.55,-.18,.22,.6): 
    for s in(-1,1): h-=.013*np.exp(-(((u-ux-.03*s)/.030)**2+((v-s*.24)/.030)**2)**1.3)
pont=sum(np.exp(-(((u-ux-.03*s)/.040)**2+((v-s*.24)/.040)**2)**1.3) for ux in(-.55,-.18,.22,.6) for s in(-1,1))
al=cl(ce*.86+bo*.42+br*.6+pont*.42);t=cl(ce+br)[...,None];rgb=np.array([.86,.66,.58])*t+np.array([.64,.33,.27])*(1-t)+.02*r2[...,None];sem=cl(np.exp(-(np.abs(v)/(lg*1.9+.03))**4)*pt)
grava('cicatriz_sobrancelha_normal.png',normal(h,4.,False));grava('cicatriz_sobrancelha_cor_alfa.png',np.dstack([rgb,al]));grava('cicatriz_sobrancelha_sem_pelo.png',1-sem);HC,AC,SC=h,np.dstack([rgb,al]),sem
# ---- 5. lábio ressecado: 2048 x 1024 px = 6 x 3 cm; a linha da boca passa no meio
M_,N_=2048,1024;P=M_/6.;y,x=np.mgrid[0:N_,0:M_]/P;x-=3;y-=1.5;rn=RN(41);h=.0030*rui(N_,.05*P,42,False,M_)+.0016*rui(N_,.012*P,43,False,M_);cor=np.zeros((N_,M_),'f4');sang=cor.copy()
xs=np.cumsum(rn.gamma(5,.0135,110));xs=xs[xs<6]-3
for x0 in xs:
    a=rn.uniform(.35,1.);fa=rn.random(3)*6.3;L0,L1=-rn.uniform(.35,1.05),rn.uniform(.45,1.25);c=x0+(.10+.05*np.abs(x0))*np.sign(x0)*np.abs(y)**1.3*.5+.022*np.sin(y*5+fa[0])+.010*np.sin(y*14+fa[1]);w=(.010+.012*a)*(1+.3*np.sin(y*9+fa[2]));m=np.abs(x-c)<.2;g=np.where(m,np.exp(-((x-c)/w)**2)*sm(L0-.25,L0+.15,y)*sm(L1+.25,L1-.15,y),0);h-=.016*a*g;cor+=.35*a*g
def racha(p0,p1,w,pf,s):
    global h,sang
    d=np.array(p1)-p0;t=cl(((x-p0[0])*d[0]+(y-p0[1])*d[1])/(d@d));q=np.hypot(x-p0[0]-t*d[0]-.03*np.sin(t*9+s)*(1-t),y-p0[1]-t*d[1]);k=np.exp(-(q/(w*(1.05-t*.8)))**2);h-=pf*k;sang=np.maximum(sang,k)
racha((.12,.10),(.02,.78),.030,.040,1);racha((-1.05,.14),(-1.12,.60),.020,.026,2);racha((1.35,-.12),(1.28,-.52),.017,.020,3)
# pele soltando: placa de borda levantada
pl=np.zeros((N_,M_),'f4');bd=pl.copy();r1=rui(N_,.040*P,44,False,M_);r2=rui(N_,.11*P,45,False,M_)
for _ in range(80):
    a=rn.uniform(-2.3,2.3);b=rn.choice([-1,1],p=[.35,.65])*rn.uniform(.10,.85);rx,ry=rn.uniform(.03,.10),rn.uniform(.04,.15);q=np.hypot((x-a)/rx,(y-b)/ry)+.50*r1+.30*r2;k=sm(1.05,.92,q);pl=np.maximum(pl,k*rn.uniform(.5,1));bd=np.maximum(bd,np.exp(-((q-.98)/.10)**2)*rn.uniform(.4,1)*sm(.3,-.3,(x-a)/rx*np.cos(a*9)+(y-b)/ry*np.sin(a*9)+.2))
h+=.007*pl+.013*bd;bocal=sm(2.75,2.3,np.abs(x))*sm(1.25,.95,np.abs(y));al=cl((cor*.40+sang*.9+pl*.16+bd*.42)*bocal);wt=np.stack([cor*.40,sang*.9*1.6,pl*.16+bd*.42],-1);wt/=wt.sum(-1,keepdims=True)+1e-6;rgb=wt@np.array([[.45,.16,.14],[.33,.04,.04],[.86,.70,.62]])
grava('labio_ressecado_normal.jpg',normal(h,6.,False));grava('labio_ressecado_cor_alfa.png',np.dstack([rgb,al]));HL,AL=h,np.dstack([rgb,al])
# ---- 6. folhas de frente: 2048 x 2560 px, 100 px por cm. Pupilas em (704,1000) e (1344,1000); nariz 1450; boca 1660; queixo 2100
M_,N_=2048,2560;y,x=np.mgrid[0:N_,0:M_].astype('f4');x=(x-1024)/100;y=(y-1000)/100;g=lambda cx,cy,rx,ry,s=None:np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2);d2=lambda cx,cy,rx,ry,a=1.,b=1.:a*g(-cx,cy,rx,ry)+b*g(cx,cy,rx,ry);r3,r4,r5=[rui(N_,s,60+i,False,M_) for i,s in enumerate((90,34,9))];man=1+.22*r3+.14*r4+.07*r5
def vasos(n,cx,cy,rx,ry,sd,lado=(1,-1)):
    im=np.zeros((N_,M_),'u1');rn=RN(sd)
    for s in lado:
        for _ in range(n):
            p=np.array([1024+100*(s*cx+rn.normal(0,rx)),1000+100*(cy+rn.normal(0,ry))]);a=rn.random()*6.3;q=[p.copy()]
            for _ in range(rn.integers(14,46)): a+=rn.normal(0,.42);p=p+3.4*np.array([np.cos(a),np.sin(a)]);q.append(p.copy())
            cv2.polylines(im,[np.int32(np.array(q)*8)],False,int(rn.uniform(70,220)),1,cv2.LINE_AA,3)
    return G(im/255.,.8)
nariz=g(0,3.1,1.35,1.7);sol=cl((.95*nariz+.62*d2(3.9,2.9,2.0,1.35,1.12,.88)+.45*g(0,-4.2,4.2,1.5)+.40*g(0,9.9,1.7,.9)+.30*g(0,.6,.9,2.2))*man*(1-.8*d2(3.2,-.1,1.9,.95)));asa=cl(d2(1.65,3.75,.55,.75,1.,.85)*man);va=vasos(46,1.9,3.5,.7,.6,71)*.8+vasos(38,4.0,3.0,1.2,.8,72)*.55
curva=lambda s,f:sm(.38,.72,y)*sm(1.62+f-.17*(x*s-3.15)**2+.10*r3,.70+f-.12*(x*s-3.15)**2,y)*np.exp(-((x*s-3.0)/1.55)**4)*(x*s>0);ol=cl((curva(1,0)+1.12*curva(-1,.05)+.55*d2(1.75,.25,.55,.75))*(1+.14*r4+.06*r5));sulco=sum(np.exp(-((y-(.62+.62*(x*s-1.55)**.8*(x*s>1.55) if False else .55+.52*np.clip(x*s-1.5,0,3)))/.13)**2)*sm(1.45,1.8,x*s)*sm(3.9,2.6,x*s) for s in(1,-1));bolsa=sulco;vo=vasos(16,3.0,1.0,.9,.35,73)
brilho=cl(1.0*g(0,3.7,.62,.55)+.75*g(0,7.35,1.6,.28)+.12*g(0,2.2,.4,1.4));poro=cl(1.0*g(0,3.3,1.7,1.9)+.75*d2(2.9,3.2,1.6,1.6)+.55*g(0,9.7,2.,1.2)+.35*g(0,-2.8,2.6,1.6)+.12)
labio=(np.exp(-((y-6.6)/(1.05*np.sqrt(np.clip(1-(x/2.75)**2,0,1))+.02))**6)*(np.abs(x)<2.75));ps=cl(1.1*g(0,2.6,4.6,1.7)+.45*g(0,-3.4,5,2.2)+.35*d2(4.8,4.6,2.,1.8))*(1-.85*d2(3.2,-.1,1.7,.8))*(1-G(labio,6));sa=cl(G(sardas(N_,M_,100.,5200,81,ps),.8));espi=cl(d2(5.4,7.4,1.5,1.9,1.,.8)+.35*d2(4.6,4.8,1.2,1.2)+.25*g(0,-4.0,3.5,1.1))
# barba falhada: densa no queixo, buracos na bochecha, um lado pior que o outro
ax=np.abs(x);lin=np.interp(ax,[0,1.4,2.8,3.8,4.8,5.8,6.8,7.8],[4.75,4.85,5.3,6.2,6.2,5.1,3.0,1.0]);bz=sm(-.15,1.15,y-lin+.16*r3+.10*r4+.05*r5)*sm(12.6,10.6,y);bz*=1-.94*np.exp(-((y-6.6)/.88)**4-(x/2.9)**4);bz*=.42+.58*np.maximum(g(0,9.9,2.1,1.9),.85*d2(1.5,5.35,1.3,.55));bur=np.zeros_like(x)
for cx,cy,rx,ry in((-4.6,7.3,1.1,.75),(-5.7,8.9,.8,.9),(4.9,6.9,.8,.6),(5.9,8.6,.6,.75),(-2.35,8.5,.5,.55),(2.45,8.45,.45,.6),(-.05,5.35,.22,.5)): bur=np.maximum(bur,np.exp(-((((x-cx)/rx)**2+((y-cy)/ry)**2)*np.maximum(1+.22*r3,.3))**1.5))
bz=cl(bz*(1-.93*bur)*(1+.10*r3+.10*r4));lap=cl(sum(np.exp(-((y-(.40+.05*r4-.10*(x-s*3.2)**2/2.4))/.15)**2)*sm(1.75,2.2,x*s)*sm(4.95,4.4,x*s)*.9+np.exp(-((y-(-.52+.12*(x-s*3.2)**2/2.4))/.11)**2)*sm(1.9,2.4,x*s)*sm(5.0,4.5,x*s) for s in(1,-1))*(.75+.35*r5*.5+.3*r4*.5))+.16*cl(curva(1,-.75)+curva(-1,-.75))
Mx=lambda a:a/a.max()
grava('frente_mascaras_1_sol_olheira_brilho.png',np.dstack([sol,ol,brilho]));grava('frente_mascaras_2_poro_espinha_labio.png',np.dstack([poro,espi,labio.astype('f4')]));grava('frente_mascaras_3_sarda_barba_lapis.png',np.dstack([sa,bz,cl(lap)]))
def mult(partes):
    o=np.ones((N_,M_,3))
    for a,c in partes: o*=1-cl(a)[...,None]*(1-np.array(c))
    return o
vm=(.93,.58,.52);ro=(.72,.60,.68)
ELE=mult([(sol*.62,vm),(asa*.5,vm),(va*.55,(.80,.38,.36)),(ol*.62,ro),(bolsa*.20,(.8,.66,.62)),(vo*.25,(.6,.55,.75)),(G(bz,14)*.22,(.55,.56,.60)),(sa*.10,(.60,.42,.30))]);ELAF=mult([(asa*.62,vm),(nariz*.24*man,vm),(d2(3.9,2.9,1.8,1.2)*.20*man,vm),(va*.22,(.80,.40,.38)),(ol*.52,ro),(vo*.30,(.58,.56,.78)),(sa*.62,(.62,.42,.29)),(lap*.30,(.20,.17,.16))])
grava('frente_ele_multiplica.jpg',ELE,94);grava('frente_ela_multiplica.jpg',ELAF,94)
np.savez_compressed('/home/claude/tmp/ent2/folhas.npz',HP=HP.astype('f4'),CP=CP,HE=HE.astype('f4'),AE=AE.astype('f4'),AS=AS.astype('f4'),HC=HC.astype('f4'),AC=AC.astype('f4'),SC=SC.astype('f4'),HL=HL.astype('f4'),AL=AL.astype('f4'))
