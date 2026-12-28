"""Prepara cada figura: tom (0 escuro..1 claro), máscara e direção das linhas. Saída em px do original em alta da nota (24 px/mm)."""
import cv2,numpy as np
from talho import *
MM=24
def nivel(T,M,g=1.,lo=2,hi=98):
    v=T[M>.6]; a,b=np.percentile(v,(lo,hi)); return np.clip((T-a)/(b-a),0,1)**g
def realce(T,s,k): return np.clip(T+k*(T-cv2.GaussianBlur(T,(0,0),s)),0,1)
def esc(im,alt): f=alt/im.shape[0]; return cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC)
def caramelo(alt_mm):
    g=cv2.imread('caramelo.jpg'); g=cv2.resize(g,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); M=cv2.imread('caramelo_m.png',0)/255.; s=g.shape[1]/664.
    # sombra do chão entre as patas não é cachorro
    x=np.zeros(M.shape,np.uint8); cv2.fillPoly(x,[np.int32(np.array(P)*s) for P in([(185,835),(270,820),(300,838),(440,848),(440,880),(400,872),(300,868),(275,905),(240,880),(205,870)],[(100,740),(90,742),(120,800),(150,812),(130,790)],[(486,870),(500,880),(545,905),(486,905)])],1)
    lab=cv2.cvtColor(g,cv2.COLOR_BGR2LAB).astype(np.float32); br=((lab[...,2]-128)<9)&(lab[...,0]>150); br&=x.astype(bool); M=M*(1-cv2.GaussianBlur(br.astype(np.float32),(0,0),1.5))
    L=lab[...,0]/255.; sat=np.clip((lab[...,2]-130)/14,0,1); branco=cv2.GaussianBlur(((1-sat)*np.clip((L-.5)/.2,0,1)).astype(np.float32),(0,0),7)
    peito=np.zeros(L.shape,np.float32); cv2.fillPoly(peito,[np.int32(np.array([(300,310),(415,300),(470,430),(445,560),(375,670),(300,600),(270,420)])*s)],1); peito=cv2.GaussianBlur(peito,(0,0),30)
    L=L*(1-branco*(.50-.24*peito))                       # malha branca vira caramelo; o peito fica só um pouco mais claro
    foc=np.zeros(L.shape,np.float32); cv2.ellipse(foc,(int(292*s),int(282*s)),(int(46*s),int(36*s)),0,0,360,1,-1); L=L*(1-.28*cv2.GaussianBlur(foc,(0,0),16))   # focinho escuro
    v=np.zeros(L.shape,np.float32); cv2.ellipse(v,(int(360*s),int(790*s)),(int(74*s),int(75*s)),0,0,360,1,-1); v=cv2.GaussianBlur(v,(0,0),34); L=L*(1-v)+v*(.16+.22*cv2.GaussianBlur(L,(0,0),9))   # barriga na sombra
    yy,xx=np.mgrid[0:L.shape[0],0:L.shape[1]].astype(np.float32); luz=1.10-.34*np.clip((xx/s-300)/260,-.3,1); L=L*luz
    H=int(alt_mm*MM); y0,y1,x0,x1=[int(q*s) for q in(80,945,62,552)]; c=lambda a:esc(a[y0:y1,x0:x1].astype(np.float32),H); L,M=c(L),c(M); L=nivel(realce(realce(L,30,.55),5,1.3),M,1.0)*.80
    a,co,_=tensor(L*255,2.2,20); G=campo(*L.shape,[(.3,.1,25),(.75,.08,-30),(.42,.13,70),(.36,.22,80),(.62,.2,60),(.45,.3,20),(.3,.42,115),(.5,.4,85),(.78,.42,70),(.42,.6,100),(.4,.8,95),(.78,.8,88),(.2,.8,60),(.93,.78,110),(.08,.88,20),(.5,.72,90)])
    return L,np.clip(M,0,1),mistura(G,a,np.clip(co*1.5,0,.93))
def coroa(w,h,cx,cy,rx,ry,alt):
    """coroa de torres: caixas num anel visto de baixo; devolve tom e máscara"""
    T=np.ones((h,w),np.float32);M=np.zeros((h,w),np.float32); r=np.random.RandomState(8); B=[]
    n=22
    for i in range(n):
        t=np.pi*(1.02+ .96*i/(n-1)*1.0) ; B.append((t,r.uniform(.62,1.0),r.choice([0,1,2,3])))
    alts=[.55,.7,.62,.85,.66,.95,.72,1.0,.8,1.18,1.42,1.1,.86,1.25,.78,1.0,.7,.88,.6,.74,.56,.5]
    def pq(P,v): cv2.fillPoly(T,[np.int32(P)],float(v),cv2.LINE_AA); cv2.fillPoly(M,[np.int32(P)],1.,cv2.LINE_AA)
    ordem=sorted(range(n),key=lambda i:-abs(i-n/2+.5))
    for i in ordem:
        t=B[i][0]; x=cx-rx*np.cos(np.pi-t+np.pi) if 0 else cx+rx*np.cos(t); y=cy-ry*np.sin(-t+np.pi*0) if 0 else cy+ry*(-np.sin(t))*-1*-1 ; lg=rx*.135*max(.28,abs(np.sin(t))); hh=alt*alts[i]; f=np.cos(t)
        y=cy+ry*abs(np.sin(t))*-1*-1-ry; lado=rx*.05*f*-1
        x0,x1=x-lg/2,x+lg/2; base=y+alt*.30; topo=y-hh; tom=.80-.38*(f*.5+.5)
        pq([(x1,topo),(x1-lado*1.2,topo-3),(x1-lado*1.2,base),(x1,base)] if f<0 else [(x0,topo),(x0-lado*1.2,topo-3),(x0-lado*1.2,base),(x0,base)],tom*.5)
        pq([(x0,topo),(x1,topo),(x1,base),(x0,base)],tom)
        nc=max(2,int(lg/15)); ny=max(3,int(hh/19))
        for a in range(nc):
            for b in range(ny):
                u=x0+lg*(a+.28)/nc;u2=x0+lg*(a+.78)/nc; v=topo+9+(hh-6)*b/ny; pq([(u,v),(u2,v),(u2,v+(hh/ny)*.52),(u,v+(hh/ny)*.52)],tom*.42)
        k=B[i][2]
        if k==1: pq([(x0+lg*.25,topo-14),(x1-lg*.25,topo-14),(x1-lg*.25,topo),(x0+lg*.25,topo)],tom*.8)
        if k==2: pq([(x-1.8,topo-44),(x+1.8,topo-44),(x+1.8,topo),(x-1.8,topo)],.25)
        if k==3: pq([(x0,topo),(x,topo-20),(x1,topo)],tom*.7)
    A=[(cx+rx*1.03*np.cos(t),cy-ry+ry*abs(np.sin(t))+alt*.17) for t in np.linspace(np.pi,0,60)]; Bx=[(x,y+alt*.26) for x,y in A]
    for i in range(59): f=np.cos(np.pi-np.pi*i/59)*1; pq([A[i],A[i+1],Bx[i+1],Bx[i]],.86-.42*(i/59))
    for d in(.0,.26): cv2.polylines(T,[np.int32([(x,y+alt*d) for x,y in A])],False,.12,5,cv2.LINE_AA)
    for i in range(3,57,4): x,y=A[i]; cv2.circle(T,(int(x),int(y+alt*.13)),int(alt*.05),.25,-1,cv2.LINE_AA)
    return T,M
def garoa(alt_mm):
    b=cv2.imread('garoa.jpg').astype(np.float32); M=cv2.imread('garoa_m.png',0)/255.; q=b.shape[1]/740.; M[int(445*q):int(480*q),int(60*q):int(85*q)]=1; lim=np.zeros(M.shape,np.float32); cv2.fillPoly(lim,[np.int32(np.array([(0,345),(52,345),(50,420),(68,520),(84,600),(0,600)])*q)],1.); M=M*(1-cv2.GaussianBlur(lim,(0,0),2))
    L=(.72*b[...,2]+.28*b[...,1])/255.; H=int(alt_mm*MM*.80); L,M=esc(L,H),esc(M.astype(np.float32),H); h,w=L.shape; topo=int(alt_mm*MM)-H; k=h/987.
    L=nivel(realce(realce(L,40,.55),7,.8),M,1.0); pad=30; L=cv2.copyMakeBorder(L,topo,0,pad,pad,cv2.BORDER_CONSTANT,value=1.);M=cv2.copyMakeBorder(M,topo,0,pad,pad,cv2.BORDER_CONSTANT,value=0.)
    cT,cM=coroa(L.shape[1],L.shape[0],pad+int(300*k),topo+int(176*k),int(243*k),int(92*k),int(118*k)); L=L*(1-cM)+cT*cM; Mb=M.copy(); M=np.maximum(M,cM)
    yy,xx=np.mgrid[0:L.shape[0],0:L.shape[1]].astype(np.float32); fim=np.clip((L.shape[0]-yy-(xx/L.shape[1]-.5)**2*260)/120,0,1); L=1-(1-L)*fim
    a,co,_=tensor(L*255,2.6,17); f=lambda x,y:((pad+x*k)/L.shape[1],(topo+y*k)/L.shape[0])
    G=campo(*L.shape,[(*f(x,y),an) for x,y,an in((200,260,-6),(330,290,14),(100,420,-20),(190,500,85),(150,590,30),(300,430,8),(420,520,38),(330,620,40),(440,700,62),(230,790,25),(320,810,8),(170,720,70),(120,640,65),(500,420,60),(560,600,95),(300,900,-12),(450,900,-20),(580,900,-30),(520,250,70),(640,300,100))])
    a=mistura(a,np.pi/2*np.ones_like(a),cM*.0); th=mistura(G,a,np.clip((co-.12)*1.35,0,.92)); th=np.where(cM>.5,np.pi/2*0+np.radians(90),th); return L,np.clip(M,0,1),th.astype(np.float32),cM
def bicho(nome,cx,pesos=(.114,.587,.299),fim=0,g=1.,larg=(30,.5),fino=(5,1.2),guia=None,teto=.86,vira=False,lo=2,hi=98,luz=0,co0=0,ajuste=None,suave=2.4):
    """caixa em px de uma foto de 1.024; `fim` apaga o corte de baixo em mm"""
    def F_(alt_mm):
        im=cv2.imread(nome+'.jpg'); q=1024/im.shape[1]; im=cv2.resize(im,(1024,int(im.shape[0]*q)),interpolation=cv2.INTER_AREA).astype(np.float32); M=cv2.imread(nome+'_m.png',0).astype(np.float32)/255.; L=(im*np.array(pesos,np.float32)).sum(2)/255./sum(pesos); 
        if ajuste: L=ajuste(im,L,M)
        x0,y0,x1,y1=cx; H=int(alt_mm*MM); L,M=[esc(a[y0:y1,x0:x1].astype(np.float32),H) for a in(L,M)]; h,w=L.shape; k=h/1296.
        L=realce(realce(nivel(L,M,g,lo,hi),larg[0]*k,larg[1]),max(1.5,fino[0]*k),fino[1]); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
        if luz: L=L*(1.06-luz*np.clip(xx/w,0,1)-.10*np.clip(yy/h,0,1))
        L=np.clip(L,0,1)*teto; M=np.clip(M,0,1)
        if fim: t=np.clip((h-yy-(np.abs(xx/w-.5)*2)**2*fim*MM*.6)/(fim*MM),0,1); L=1-(1-L)*t; M=M*np.clip(t*3,0,1)
        a,co,_=tensor(L*255,suave,18); G=campo(h,w,guia or [(.3,.3,20),(.7,.3,-10),(.3,.7,60),(.7,.7,40)]); th=mistura(G,a,np.clip((co-co0)*1.45,0,.93))
        if vira: L,M,th=L[:,::-1],M[:,::-1],-th[:,::-1]
        return L,M,th.astype(np.float32)
    return F_
def _pombo(im,L,M):
    """asa branca ganha meio tom, para o corpo não sumir no papel"""
    return np.where(L>.5,.5+(L-.5)*.75,L*1.08)
def _clahe(L,c,n): return cv2.createCLAHE(c,(n,n)).apply((np.clip(L,0,1)*255).astype(np.uint8)).astype(np.float32)/255.
def _peixe(im,L,M): return np.clip(im[...,2]*.62+im[...,1]*.30+im[...,0]*.30,0,255)/255.
def _piranha(im,L,M):
    T=_peixe(im,L,M); T=np.maximum(T,im[...,2]/255.*.92); return _clahe(T**.75,2.2,4)*.6+T**.75*.4
def _gorila(im,L,M):
    """a foto tem o olho todo na sombra da testa; o olho é retoque nosso"""
    T=_clahe(np.clip(L,0,1)**.5,2.6,9)*.6+.4*np.clip(L,0,1)**.55; k=8; Z=cv2.resize(T[320:400,450:670],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); f=lambda P:[np.int32(np.array(P)*k)]
    for cx,cy,s in((52,38,1),(152,40,-1)):
        q=lambda P:f([(cx+s*x,cy+y) for x,y in P]); som=np.zeros(Z.shape,np.float32); cv2.ellipse(som,(cx*k,cy*k),(24*k,9*k),0,0,360,1,-1); som=cv2.GaussianBlur(som,(0,0),3.5*k); Z=Z*(1-som*.55)+.30*som*.55
        olho=[(-13,.5),(-9,-3),(-3,-4.6),(3,-4.4),(8,-2.2),(12,1.6),(7,3.6),(0,4.4),(-7,3.4)]; m=np.zeros(Z.shape,np.float32); cv2.fillPoly(m,q(olho),1.); m=cv2.GaussianBlur(m,(0,0),.5*k); Z=Z*(1-m)+.46*m
        i=np.zeros(Z.shape,np.float32); cv2.circle(i,(int((cx)*k),int((cy-.4)*k)),int(5.0*k),1.,-1); i=cv2.GaussianBlur(i,(0,0),.35*k)*m; Z=Z*(1-i)+.20*i; p=np.zeros(Z.shape,np.float32); cv2.circle(p,(int(cx*k),int((cy-.4)*k)),int(2.4*k),1.,-1); p*=m; Z=Z*(1-p)+.02*p
        for P,l,v in(([(-14,1),(-9,-3.6),(-3,-5.4),(3,-5.2),(9,-2.8),(13,2)],1.5,.02),([(-12,-5),(-4,-8.6),(5,-8.2),(13,-3.6)],.9,.10),([(-11,3.2),(-5,5.4),(1,6.2),(8,5),(13,2.4)],1.1,.62),([(-12,6),(-4,8.8),(4,9),(11,6.4)],.8,.14)):
            a=np.zeros(Z.shape,np.float32); cv2.polylines(a,q(P),False,1.,int(l*k),cv2.LINE_AA); a=np.clip(cv2.GaussianBlur(a,(0,0),.4*k),0,1); Z=Z*(1-a)+v*a
        b=np.zeros(Z.shape,np.float32); cv2.circle(b,(int((cx-1.6)*k),int((cy-2)*k)),int(1.5*k),1.,-1); b=cv2.GaussianBlur(b,(0,0),.25*k); Z=Z*(1-b)+b
    T[320:400,450:670]=cv2.resize(Z,(220,80),interpolation=cv2.INTER_AREA); return T
beta=bicho('beta',(244,158,880,634),ajuste=_peixe,g=.72,fino=(5,1.4),guia=[(.08,.12,20),(.3,.2,15),(.5,.5,75),(.7,.3,10),(.9,.4,30),(.6,.9,60)],teto=.90)
pombo=bicho('pombo_b',(56,92,750,832),ajuste=_pombo,fim=9,vira=True,guia=[(.6,.12,30),(.55,.35,60),(.2,.6,-30),(.7,.6,30),(.45,.8,90)],teto=.90)
galinha=bicho('galinha',(68,26,985,680),fim=8,g=.9,guia=[(.12,.2,80),(.2,.5,70),(.5,.7,20),(.8,.5,-40)],teto=.92,luz=.10)
gorila=bicho('gorila',(98,12,996,680),ajuste=_gorila,fim=9,g=.85,guia=[(.45,.12,0),(.45,.5,0),(.15,.8,60),(.85,.8,-60),(.45,.75,0)],teto=.84)
gato=bicho('gato',(372,298,868,574),g=.78,guia=[(.2,.5,-50),(.5,.4,10),(.8,.5,0),(.5,.8,30)],teto=.92,fino=(7,1.5))
piranha=bicho('piranha',(48,24,948,642),ajuste=_piranha,g=.80,vira=True,guia=[(.4,.3,10),(.6,.5,-5),(.3,.7,30),(.85,.4,5)],teto=.90,co0=.05)
def grava(L,M,th,passo=10.5,forca=1.,duplo=.55,sem=1,fino=.42):
    """tinta 0..1: linha principal que engrossa com a sombra, cruzada no escuro, ponto na luz; `fino` é o talho de 0,1 mm, que nesta escala só se vê como tom"""
    D=np.clip(1-L,0,1); f=listras(th,passo,semente=sem); Dl=cv2.GaussianBlur(D,(0,0),1.6); w=np.clip(.05+.86*Dl**1.05*forca,0,.95); w=np.where(Dl<.05,0,w)
    A=corta(f,w,passo); luz=np.clip((.26-Dl)/.12,0,1); f2=listras(th+np.radians(64),passo*.95,semente=sem+5,nb=24); pt=np.clip((.62-f2)*4+.5,0,1); A=A*(1-luz*(1-pt))
    B=corta(f2,np.clip((Dl-duplo)*1.5,0,.6),passo*.95); A=np.maximum(A,B)
    A=(1-fino)*A+fino*np.clip((D-.05)*1.12,0,1)**1.15; return A*np.clip(M*1.3-.15,0,1)
if __name__=='__main__':
    L,M,th=caramelo(52); a=grava(L,M,th); L2,M2,t2,_=garoa(60); b=grava(L2,M2,t2); H=max(a.shape[0],b.shape[0]); o=np.zeros((H,a.shape[1]+b.shape[1]),np.float32); o[:a.shape[0],:a.shape[1]]=a; o[:b.shape[0],a.shape[1]:]=b
    o=255*(1-o); cv2.imwrite('f_alta.png',o); T=np.ones_like(o); T[:a.shape[0],:a.shape[1]]=L*M+(1-M); T[:b.shape[0],a.shape[1]:]=L2*M2+1-M2; q=1024/(156*24); p=cv2.resize(o,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); print(p.shape); cv2.imwrite('f_final.png',cv2.resize(p,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC)); cv2.imwrite('f_tom.png',cv2.resize(T*255,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA))
