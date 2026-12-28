"""Embalagens da padaria e da Trapo para ver na mão. Cada objeto tem um atlas de 2.048 px com três mapas:
<id>.webp cor (alfa = recorte), <id>-n.webp normal (tangente, OpenGL), <id>-orm.webp R oclusão, G aspereza, B metal.
A forma está em perto/perto.js. python3 perto.py [ids]"""
import os,sys,math,json,numpy as np,cv2,cairocffi as cairo
from PIL import Image
from embalagens3 import *
from embalagens3 import ART,T as TT
AQUI=os.path.dirname(os.path.abspath(__file__)); OUT=AQUI+'/../perto'
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
A_={a['id']:a for a in ART}
class Pano:
    """um pedaço plano da embalagem: w x h em mm, k px por mm (trabalha no dobro)"""
    def __init__(s,w,h,k,sem,base): s.w,s.h,s.k=w,h,k*2; s.W,s.H=int(round(w*s.k)),int(round(h*s.k)); s.r=np.random.RandomState(sem); s.C=np.ones((s.H,s.W,3),np.float32)*hx(base); s.A=np.ones((s.H,s.W),np.float32); s.Z=np.zeros((s.H,s.W),np.float32); s.S=np.full((s.H,s.W),.86,np.float32); s.O=np.ones((s.H,s.W),np.float32); s.M=np.zeros((s.H,s.W),np.float32); yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); s.X,s.Y=xx/s.k,yy/s.k
    def ru(s,e,ex=None):
        ex=ex or e; return cv2.resize(s.r.randn(max(4,int(s.h/e)+3),max(4,int(s.w/ex)+3)).astype(np.float32),(s.W,s.H),interpolation=cv2.INTER_CUBIC)
    def fr(s,e,n=4): return sum(.55**i*s.ru(e/2**i) for i in range(n) if e/2**i*s.k>1.2)
    def masc(s,g,dx=0,dy=0):
        q=cairo.ImageSurface(cairo.FORMAT_A8,s.W,s.H); c_=cairo.Context(q); c_.scale(s.k,s.k); c_.translate(s.w/2+dx,s.h/2+dy); c_.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for p in getattr(g,'geoms',[g]):
            if p.geom_type!='Polygon': continue
            for a in [p.exterior,*p.interiors]:
                for i,(x,y) in enumerate(a.coords): (c_.line_to if i else c_.move_to)(x,-y)
                c_.close_path()
            c_.fill()
        q.flush(); return np.frombuffer(q.get_data(),np.uint8).reshape(s.H,q.get_stride())[:,:s.W].astype(np.float32)/255.
    def tinta(s,g,cor,cobre=.94,falha=.3,registro=0,brilho=None,espreme=.35,fibra=True):
        """flexografia: a tinta falha onde a fibra sobe, junta na borda e às vezes sai fora do lugar"""
        a=s.r.uniform(0,6.28); m_=s.masc(g,registro*math.cos(a),registro*math.sin(a)) if not isinstance(g,np.ndarray) else g; b=cv2.GaussianBlur(m_,(0,0),.35*s.k); borda=np.clip((m_-b)*2.2,0,1); f=np.clip(1-falha*np.clip(s.fr(.7,3)*.6+.35*s.fr(9,2)-.35,0,1.6),0,1) if fibra else 1; t=np.clip(m_*(cobre*f+espreme*borda*.25),0,1); s.C=s.C*(1-t[...,None])+hx(cor)*t[...,None]*(1-.10*borda[...,None]); 
        if brilho is not None: s.S=s.S*(1-t)+brilho*t
        return m_
    def amassa(s,n,amp,lado=60,sem=0):
        """papel amassado: dobras retas, curtas e de tamanho variado; cada uma levanta um lado"""
        r=np.random.RandomState(sem+17)
        for i in range(n):
            x,y,a=r.uniform(0,s.w),r.uniform(0,s.h),r.uniform(0,math.pi); l=r.gamma(2.2,lado/2.2)+6; u=(s.X-x)*math.cos(a)+(s.Y-y)*math.sin(a); v=-(s.X-x)*math.sin(a)+(s.Y-y)*math.cos(a); e=np.exp(-(u/l)**2-(v/(l*.8))**2); p=amp*r.uniform(.3,1)*r.choice([-1,1])*l/lado
            s.Z+=p*(1-np.sqrt((v/(l*.35))**2+.0008))*e; q=np.exp(-(v/.45)**2)*np.exp(-(u/l)**2)*min(1,abs(p)*2.2); s.C*=(1-.075*q*s.gasto)[...,None]; s.C+=(.05*q*s.gasto*np.clip(s.ru(1.1),0,1))[...,None]
    gasto=1.
    def vinco(s,x=None,y=None,p=.5,l=.8,claro=.10):
        d=(s.X-x if x is not None else s.Y-y)+.12*s.ru(20); v=np.exp(-(d/l)**2); s.Z-=p*v; s.C=s.C*(1-.10*v[...,None])+claro*np.exp(-((d-l)/(.5*l))**2)[...,None]*np.clip(.5+.6*s.ru(1.5),0,1)[...,None]*.5; s.O*=1-.25*v
    def gordura(s,x,y,t,f=.5):
        q=np.clip(1.25-np.hypot((s.X-x),(s.Y-y)*1.15)/t+.10*s.fr(t*1.1,3),0,1); q=cv2.GaussianBlur(np.clip(q*2.2,0,1),(0,0),.5*s.k); b=np.clip(cv2.GaussianBlur(q,(0,0),.5*s.k)-q*.8,0,1)*q; s.C*=1-f*(q+.45*b)[...,None]*np.array([.17,.25,.38],np.float32); s.S-=.36*f*q
    def fim(s,forca=1.):
        for a in 'CAZSOM': setattr(s,a,getattr(s,a).astype(np.float32))
        z=cv2.GaussianBlur(s.Z,(0,0),.6); gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)/8*s.k*forca; gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)/8*s.k*forca; n=np.dstack([-gx,gy,np.ones_like(z)]); n/=np.linalg.norm(n,axis=2,keepdims=True); o=(s.W//2,s.H//2); q=lambda a:cv2.resize(a,o,interpolation=cv2.INTER_AREA); s.O*=np.clip(1-.5*np.clip(cv2.GaussianBlur(z,(0,0),2.2*s.k)-z,0,1),.4,1); return q(np.clip(s.C,0,1)),q(s.A),q(n),q(np.dstack([np.clip(s.O,0,1),np.clip(s.S,.04,1),np.clip(s.M,0,1)]))
def kraft(p,claro=0):
    fib=p.ru(.35,5)*.5+p.ru(.5,14)*.5; p.C*=(1+.040*fib+.035*p.fr(26,3)+claro)[...,None]; q=np.clip(p.ru(.55,1.6)-2.0,0,1); p.C*=(1-.42*q)[...,None]; q=np.clip(p.ru(.5,2.2)-2.2,0,1); p.C+=.20*q[...,None]; p.Z+=.010*fib+.010*p.ru(.6)
    lis=.5+.5*np.sin(p.X*2*math.pi/1.9); p.C*=(1-.018*lis)[...,None]; p.S+=.04*fib      # o listrado do rolo
def cartao(p): p.C*=(1+.012*p.ru(.5,2)+.012*p.fr(40,3))[...,None]; p.Z+=.006*p.ru(.5)+.006*p.ru(.9); p.S[:]=.62
def camadas(p,id,pula=1,dx=0,dy=0,**k): [p.tinta(af.translate(g,dx,dy),cor,**k) for g,cor,ac in A_[id]['cam'][pula:]]
def esfrega(p,f=.5):   # canto gasto: a tinta sai e o papel aparece
    b=np.minimum(np.minimum(p.X,p.w-p.X),np.minimum(p.Y,p.h-p.Y)); q=np.clip(np.exp(-b/.7)*(.75+.45*p.fr(2.2,3))-.22,0,1)*f; p.C=p.C*(1-q[...,None])+hx('#d9cbb0')*q[...,None]; p.S+=.2*q
OBJ={}
def saco():
    k=5.6; f=Pano(180,330,k,3,'#c49a66'); f.gasto=1.; kraft(f); camadas(f,'saco-pao',1,registro=.35,falha=.42,cobre=.90); f.amassa(26,1.5,46,2); f.amassa(46,.55,18,5); [f.gordura(x,y,t,v) for x,y,t,v in((52,196,21,.9),(128,238,30,.75),(96,276,15,1.),(150,168,8,.7),(34,262,6,.9))]
    [f.vinco(y=v,p=.7) for v in(38,)]; q=(np.abs(((f.X/3.2)%1)-.5)*2*2.2); f.A=np.clip((f.Y-q)*f.k,0,1)
    l=Pano(50,330,k,4,'#bd9460'); kraft(l,-.03); l.vinco(x=25,p=1.1); l.amassa(20,1.0,26,7); l.vinco(y=38,p=.7); q=(np.abs(((l.X/3.2)%1)-.5)*2*2.2); l.A=np.clip((l.Y-q)*l.k,0,1); l.gordura(30,240,15,.7)
    c_=Pano(180,330,3.0,5,'#c49a66'); kraft(c_); s_=np.exp(-((c_.X-90)/7)**8); c_.Z+=.25*s_; c_.C*=(1-.05*s_)[...,None]; c_.amassa(24,1.4,46,11); c_.amassa(30,.5,18,12); c_.gordura(84,252,26,.7); c_.vinco(y=38,p=.7); q=(np.abs(((c_.X/3.2)%1)-.5)*2*2.2); c_.A=np.clip((c_.Y-q)*c_.k,0,1); c_.tinta(U(TT('kraft 40 g  ·  100% papel','barlow-600',4.2,0,-138)),'#8c2f1b',falha=.5)
    return dict(frente=f,lado=l,costas=c_)
def copo():
    p=Pano(222,82,8.9,8,'#f6ead0'); cartao(p); p.S[:]=.42; camadas(p,'copo-cafe',1,registro=.12,falha=.08,cobre=.97,espreme=.2)
    e=np.exp(-((p.X-3.2)/.35)**2); p.Z+=.22*(1/(1+np.exp(-np.clip((p.X-3.2)*9,-50,50))))*np.exp(-np.maximum(p.X-3.2,0)/26); p.C*=(1-.18*e)[...,None]; p.Z+=.02*p.fr(30,2)
    # o café que escorreu do lado da boca, e o dedo úmido
    r=p.r
    for x,l,w in((74,33,1.5),(77.5,17,.9)):
        xx=x+.35*np.sin(p.Y*.16+x); y1=l; m_=np.clip((w*(.62+.38*np.exp(-((p.Y-y1+1.6)/2.2)**2)*2.1)-np.abs(p.X-xx))*p.k*.5,0,1)*np.clip((y1+1.4-p.Y)*p.k*.4,0,1); b=np.clip(m_-cv2.GaussianBlur(m_,(0,0),.32*p.k)*.86,0,1); p.C=p.C*(1-(.36*m_+.45*b)[...,None])+hx('#5a3015')*(.36*m_+.45*b)[...,None]; p.S-=.10*m_
    q=np.clip(np.exp(-p.Y/3.0)*(1+.8*p.fr(9,2))-.35,0,1); p.C*=(1-.12*q[...,None]*np.array([.6,1,1.5],np.float32)); esfrega(p,.0)
    cf=Pano(72,72,3.7,9,'#2b1409'); d=np.hypot(cf.X-36,cf.Y-36); an=np.clip((d-29.5)/3.5,0,1); bo=np.clip(cv2.GaussianBlur(cf.fr(9,4),(0,0),.35*cf.k)*.16-.10+an*1.0,0,1); cf.C=cf.C*(1-.8*bo[...,None])+hx('#b9834a')*.8*bo[...,None]
    for _ in range(170):
        a=cf.r.uniform(0,6.28); R_=34.6-cf.r.gamma(1.1,1.7); x,y,t=36+R_*math.cos(a),36+R_*math.sin(a),cf.r.uniform(.25,1.0); q=np.hypot(cf.X-x,cf.Y-y); an=np.exp(-((q-t)/.13)**2); cf.C+=.20*an[...,None]*hx('#e9c08a'); cf.Z+=.25*np.sqrt(np.clip(t*t-q*q,0,None))
    cf.S[:]=.07+.25*bo
    dn=Pano(74,74,3.6,10,'#efe2c8'); cartao(dn); dn.tinta(U(anel(20,.5),TT('180 ml','barlow-600',4.5,0,5),TT('PAPEL','barlow-600',3,0,-4,esp=.3)),'#b09a72',falha=.4)
    return dict(lateral=p,cafe=cf,fundo=dn)
def caixa():
    t=Pano(264,264,5.0,13,'#f3e2bd'); cartao(t); camadas(t,'caixa-bolo',1,registro=.18,falha=.12,cobre=.96,espreme=.25); t.S[:]=.5; t.amassa(7,.35,90,21); t.gordura(196,204,17,.6); t.gordura(214,186,6,.7); esfrega(t,.8)
    # marca do barbante apertado
    for ax in(t.X,t.Y): t.Z-=.55*np.exp(-((ax-132)/1.5)**2); t.O*=1-.35*np.exp(-((ax-132)/2.4)**2)
    a=Pano(264,38,5.0,14,'#8c2f1b'); cartao(a); a.tinta(U(*[C(2.1,x,y) for x in range(-126,127,14) for y in(-9,9)]),'#e9cf98',falha=.1); a.tinta(cabe('PANIFICADORA FLOR DA AUGUSTA','jost-600',6,150,0,0,esp=.3),'#f8edd2',falha=.1); a.S[:]=.5; esfrega(a,.55); a.Z-=.4*np.exp(-((a.X-132)/1.5)**2)
    b=Pano(260,95,4.6,15,'#f3e2bd'); cartao(b); b.tinta(U(*[R(5,95,x,0) for x in range(-125,126,10)]),'#ecd3a0',falha=.15); b.tinta(U(cabe('carregue pelo fundo','lobster-400',12,110,0,-22)),'#8c2f1b',falha=.12); b.S[:]=.5; b.amassa(5,.3,60,3); esfrega(b,.9); b.O*=np.clip(.55+b.Y/70,0,1); q=np.clip(np.exp(-(95-b.Y)/9)*(1+.7*b.fr(14,3))-.3,0,1); b.C*=(1-.16*q[...,None]*np.array([.6,1,1.6],np.float32))
    return dict(tampa=t,aba=a,lado=b)
def sacola_():
    k=5.1; f=Pano(300,380,k,23,'#d6d0c1'); f.C*=(1+.018*f.ru(.45,1.6)+.020*f.fr(60,3))[...,None]; q=np.clip(f.ru(.4,2.4)-2.3,0,1); f.C*=(1-.25*q)[...,None]; f.Z+=.012*f.ru(.5)+.010*f.ru(.8,2); f.S[:]=.88
    m_=f.tinta(cabe('TRAPO','archivo-black-400',60,240,0,-130),'#161616',falha=.10,cobre=.98,brilho=.40,espreme=.1); f.Z-=.10*cv2.GaussianBlur(m_,(0,0),.18*f.k)
    f.vinco(y=48,p=.35,l=.6); f.Z+=.16/(1+np.exp(np.clip((f.Y-48)*6,-50,50))); f.amassa(8,.7,110,31); f.amassa(9,.25,30,32)
    for x in(-55,55):
        d=np.hypot(f.X-150-x,f.Y-24); f.A*=np.clip((d-3.1)*f.k,0,1); o=np.exp(-((d-4.6)/1.1)**2); f.C=f.C*(1-o[...,None])+hx('#2a2a2b')*o[...,None]; f.Z+=.5*o; f.S=f.S*(1-o)+.35*o; f.M=np.maximum(f.M,np.clip(o*1.3-.2,0,1)*.9)
    esfrega(f,.35)
    l=Pano(110,380,3.2,24,'#d0cabb'); l.C*=(1+.018*l.ru(.6,1.6)+.02*l.fr(50,3))[...,None]; l.Z+=.012*l.ru(.7); l.S[:]=.88; l.vinco(x=55,p=.9,l=.9); l.vinco(y=48,p=.3,l=.6); q=np.abs(np.abs(l.X-55)-(l.Y-325)*1.0); v=np.exp(-(q/.9)**2)*(l.Y>325); l.Z-=.6*v; l.C*=(1-.10*v)[...,None]; l.amassa(8,.5,60,41)
    n=Pano(110,300,2.4,25,'#cbc5b5'); n.C*=(1+.02*n.ru(.8))[...,None]; n.tinta(TT('esta sacola é de papel','barlow-600',4,0,-40),'#6a665c',falha=.4)
    return dict(frente=f,lado=l,fundo=n)
def etiqueta():
    # tecido de tear: urdume e trama de verdade, um fio passa por cima do outro
    p=Pano(60,30,27,31,'#cfc8b6'); u,v=p.X/.30,p.Y/.24; iu,iv=np.floor(u),np.floor(v); g=U(cabe('TRAPO','archivo-black-400',11,46,0,0)); fora=p.masc(g); fio=cv2.resize(cv2.resize(fora,(int(60/.30),int(30/.24)),interpolation=cv2.INTER_AREA),(p.W,p.H),interpolation=cv2.INTER_NEAREST)>.5
    par=((iu+iv)%2==0); fu,fv=u-iu-.5,v-iv-.5; urd=np.sqrt(np.clip(1-(fu/.47)**2,0,1)); tra=np.sqrt(np.clip(1-(fv/.49)**2,0,1)); cima=np.where(fio,True,~par); z=np.where(cima,tra*(.75+.25*np.cos(fu*math.pi)),urd*(.75+.25*np.cos(fv*math.pi))); p.Z=.085*z
    rf=lambda n:p.r.randn(n).astype(np.float32); vu=rf(int(60/.30)+2)[np.clip(iu.astype(int),0,None)]; vv=rf(int(30/.24)+2)[np.clip(iv.astype(int),0,None)]; torc=np.where(cima,np.sin((p.X*9+p.Y*30)),np.sin((p.Y*9+p.X*30))); cor=np.where((cima&fio)[...,None],hx('#1b1b1c'),np.where(cima[...,None],hx('#d6d0bf'),hx('#c4bca8'))); p.C=cor*(1+.05*np.where(cima,vv,vu)+.06*torc)[...,None]*(.42+.62*z)[...,None]; p.O=.45+.55*z; p.S[:]=.92-.10*np.where(cima&fio,1,0)
    for y in(2.6,27.4):   # a costura que prende
        for x in np.arange(1.2,60,2.6):
            uu=(p.X-x-.95)/.95; w=(p.Y-y-.10*np.sin(x))/.24; q=np.clip(1-(np.abs(uu)**3+w*w),0,1); k_=np.clip(q*6,0,1); tr=.5+.5*np.sin((p.X*1.0+p.Y*2.2)*14); p.C=p.C*(1-k_[...,None])+hx('#232323')*(.65+.55*tr)[...,None]*k_[...,None]; p.Z=np.maximum(p.Z,k_*(.16+.10*np.sqrt(q)+.02*tr)); d=np.exp(-(np.hypot(np.abs(uu)-1.08,w*.5)/.16)**2); p.Z-=.12*d; p.O*=1-.6*d
    f=np.clip(np.minimum(p.X,60-p.X)*2.4-.4-.5*p.ru(.35,.8),0,1); p.A=np.clip(f*6,0,1)*np.clip(np.minimum(p.Y,30-p.Y)*p.k,0,1)
    j=Pano(120,90,11,32,'#2b2d30'); a,b=j.X/.62,j.Y/.46; ia=np.floor(a); fa=a-ia-.5; fb=(b-np.abs(fa)*1.5)%1-.5; z=np.sqrt(np.clip(1-((np.abs(fa)-.24)/.21)**2,0,1))*(.6+.4*np.cos(fb*2*math.pi)); j.Z=.10*z; j.C=hx('#34363a')*(.35+.85*z)[...,None]*(1+.05*j.fr(9,3))[...,None]; j.O=.4+.6*z; j.S[:]=.95     # malha de camiseta preta
    return dict(etiqueta=p,malha=j)
def tag():
    p=Pano(50,95,13,41,'#d9d3c4'); p.C*=(1+.022*p.ru(.35)+.03*p.fr(18,3))[...,None]; q=np.clip(p.ru(.35,1.2)-2.2,0,1); p.C*=(1-.4*q)[...,None]; p.Z+=.012*p.ru(.3)+.01*p.ru(.6); p.S[:]=.9
    m_=p.tinta(cabe('TRAPO','archivo-black-400',11,40,0,12),'#161616',falha=.12,brilho=.5); p.Z-=.16*cv2.GaussianBlur(m_,(0,0),.10*p.k); p.tinta(U(TT('CAMISETA','barlow-600',2.6,-20,-2,anc='e',esp=.12),TT('algodão','barlow-600',2.6,20,-2,anc='d'),R(40,.25,0,-6.5),R(40,.25,0,-24),TT('M','archivo-black-400',9,-20,-15,anc='e'),TT('lave raramente','barlow-600',2.2,20,-15,anc='d')),'#161616',falha=.15); b=barra(0,-33,30,9,7); [p.tinta(g,cor,falha=.05,fibra=False) for g,cor,_ in b[1:]]
    v=Pano(50,95,9,42,'#1a1a1b'); v.C*=(1+.05*v.ru(.4))[...,None]; v.S[:]=.7; v.Z+=.01*v.ru(.3); v.tinta(U(cabe('a fila começa ali','barlow-600',3.2,38,0,-30)),'#d9d3c4',falha=.2)
    for q in(p,v):
        d=np.hypot(q.X-25,q.Y-9); q.A=np.clip((d-1.9)*q.k,0,1); o=np.clip(1-np.abs(d-2.9)/1.0,0,1)**.5; q.C=q.C*(1-(o>0)[...,None])+hx('#b9bcc0')*(o>0)[...,None]; q.Z+=.3*o; q.M=(o>0).astype(np.float32); q.S=np.where(o>0,.28,q.S); cx,cy=np.minimum(q.X,50-q.X),q.Y; q.A*=np.clip((cx+cy-7)*q.k*.7,0,1); esfrega(q,.5) if q is p else 0
    return dict(frente=p,verso=v)
OBJ=dict(saco=('Saco de pão','flor-da-augusta','saco-pao',saco),copo=('Copo de café','flor-da-augusta','copo-cafe',copo),caixa=('Caixa de bolo','flor-da-augusta','caixa-bolo',caixa),sacola=('Sacola da Trapo','trapo','sacola-trapo',sacola_),etiqueta=('Etiqueta de pano','trapo','etiqueta-trapo',etiqueta),tag=('Etiqueta pendurada','trapo',None,tag))
def grava(id):
    P={n:p.fim() for n,p in OBJ[id][3]().items()}; T=2048; L_=sorted(P.items(),key=lambda q:-q[1][0].shape[0]); pos={}; sky=np.zeros(T,int)
    for n,(c_,*_) in L_:
        h,w=c_.shape[0]+8,c_.shape[1]+8; assert w<=T and h<=T,(id,n,w,h); top=np.array([sky[x:x+w].max() for x in range(0,T-w+1,4)]); x=int(top.argmin())*4; y=int(top.min()); assert y+h<=T,(id,n,'não coube',y+h); sky[x:x+w]=y+h; pos[n]=(x+4,y+4)
    H=T if sky.max()>1024 else 1024; C_=np.zeros((H,T,3),np.float32);A=np.zeros((H,T),np.float32);N=np.zeros((H,T,3),np.float32);N[...,2]=1;M=np.ones((H,T,3),np.float32)*[1,.9,0]; uv={}
    for n,(c_,a,no,o) in P.items():
        x,y=pos[n]; h,w=a.shape
        for D,s in((C_,c_),(A,a),(N,no),(M,o)): s4=s; e=4; D[y-e:y+h+e,x-e:x+w+e]=cv2.copyMakeBorder(s4,e,e,e,e,cv2.BORDER_REPLICATE)
        uv[n]=[round(x/T,5),round(1-(y+h)/H,5),round((x+w)/T,5),round(1-y/H,5)]
    recorte=bool((A[A>0]<.5).any()); g=lambda a,f,q:Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f'{OUT}/{f}.webp',quality=q,method=6)
    g(np.dstack([C_,A]) if recorte else C_,id,92); N/=np.linalg.norm(N,axis=2,keepdims=True); g(N*.5+.5,id+'-n',93); g(M,id+'-orm',86); print(id,(T,H),list(uv)); return dict(id=id,nome=OBJ[id][0],marca=OBJ[id][1],arte=OBJ[id][2],px=[T,H],recorte=recorte,uv=uv)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); f=OUT+'/perto.json'; J={o['id']:o for o in json.load(open(f))['objetos']} if os.path.exists(f) else {}
    for i in sys.argv[1:] or OBJ: J[i]=grava(i)
    json.dump(dict(unidade='metro na forma, mm no desenho',mapas='<id>.webp cor; <id>-n.webp normal; <id>-orm.webp R oclusão, G aspereza, B metal',forma='perto.js: cria(THREE, id, pasta)',objetos=[J[i] for i in OBJ if i in J]),open(f,'w'),ensure_ascii=False,indent=1)
