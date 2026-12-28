"""Cabelo em cartões, sobrancelha, cílio, barba, olho e camiseta, e tudo num GLB. python3 monta.py ela|ele"""
import numpy as np,sys,os,json,struct
from scipy.spatial import cKDTree
from zonas import *
NOME=sys.argv[1];ELA=NOME=='ela';A=os.path.dirname(os.path.abspath(__file__));SA=A+'/../protagonistas/';rn=np.random.default_rng(7 if ELA else 8)
d=np.load(f'/home/claude/tmp/{NOME}.npz');b=np.load('/home/claude/tmp/base_%s.npz'%('female' if ELA else 'male'));L=np.load(f'/home/claude/tmp/{NOME}_leve.npz');Q=d['baixo'].astype(float);X=b['X'];F=b['F']
nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def normais(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);o=np.zeros_like(V)
    for i in range(3):
        for j in range(4): o[:,i]+=np.bincount(F[:,j],n[:,i],len(V))
    return nor(o)
N=normais(Q,F)
fora=~((X[:,2]<0)&(np.abs(X[:,0])<4)&(X[:,1]<-3)&(X[:,1]>-11)&(X[:,2]>-7));KI=np.nonzero(fora)[0];KD=cKDTree(Q[KI])
def pele(p):
    """distância com sinal e normal macia da pele perto de p"""
    e,i=KD.query(p,k=8);i=KI[i];w=1/(e+.05);w/=w.sum(-1,keepdims=True);n=nor((N[i]*w[...,None]).sum(-2));q=(Q[i]*w[...,None]).sum(-2);return ((p-q)*n).sum(-1),n
AR=np.linalg.norm(np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]]),axis=1)/2;XC=X[F].mean(1);QC=Q[F].mean(1);NC=nor(N[F].mean(1))
def raizes(peso,n):
    """n pontos na pele, espalhados, com densidade peso (por face)"""
    p=peso*AR;c=rn.choice(len(F),n*4,p=p/p.sum());w=rn.dirichlet([1]*4,len(c));P=(Q[F[c]]*w[...,None]).sum(1);r=np.sqrt(1/np.maximum(peso[c]/p.sum()*n,1e-9))*.62;ok=[];T=cKDTree(P);viz=T.query_ball_point(P,r);on=np.zeros(len(P),bool)
    for i in range(len(P)):
        if not on[viz[i]].any(): on[i]=True;ok.append(i)
        if len(ok)>=n: break
    ok=np.array(ok);return P[ok],NC[c[ok]],(X[F[c[ok]]]*w[ok][...,None]).sum(1)
class Tiras:
    def __init__(s): s.p=[];s.n=[];s.uv=[];s.c=[];s.t=[];s.k=0
    def poe(s,P,Nn,larg,tile,cor,v=(0,1),abre=.45,torce=0.):
        """P (m,3) caminho; Nn (m,3) para fora; larg (m) meia largura"""
        m=len(P);T=nor(np.gradient(P,axis=0));l=nor(np.cross(T,Nn))
        if np.ndim(torce) or torce: a=np.broadcast_to(torce,(m,))[:,None];l=nor(l*np.cos(a)+np.cross(l,T)*np.sin(a))
        nn=nor(np.cross(l,T));nn*=np.sign((nn*Nn).sum(1,keepdims=True)+1e-9);nn=nor(nn*.35+Nn*.65);vv=np.linspace(*v,m);u0,u1=tile
        for sg,u in((-1,u0),(1,u1)): s.p.append(P+l*larg[:,None]*sg);s.n.append(nor(nn+l*sg*abre));s.uv.append(np.stack([np.full(m,u),vv],1));s.c.append(np.broadcast_to(np.asarray(cor,float).reshape(-1,1) if np.ndim(cor) else cor,(m,3)).copy())
        a=np.arange(m-1)+s.k;s.t.append(np.concatenate([np.stack([a,a+m,a+1],1),np.stack([a+1,a+m,a+m+1],1)]));s.k+=2*m
    def fim(s): return dict(P=np.concatenate(s.p),N=np.concatenate(s.n),UV=np.concatenate(s.uv),C=np.concatenate(s.c),T=np.concatenate(s.t))
TI=[(4/2048,508/2048),(516/2048,1020/2048),(1028/2048,1532/2048),(1540/2048,1884/2048),(1890/2048,2014/2048),(2034/2048,2040/2048)]
espelha=lambda t:t if rn.random()<.5 else t[::-1]
cab=Tiras();x,y,z=XC.T;h=linha(NOME,x,y,z);couro=(h>0)&fora[F].all(1)
if ELA:
    i=np.nonzero((np.abs(Q[:,0])<.3)&(Q[:,2]<-10)&(np.abs(Q[:,1]-3.6)<.3))[0];NO=Q[i[Q[i,2].argmin()]]+np.array([0,.1,-.9])
    def puxa(p,n,alt,solta=0.):
        """do couro até o elástico, colado na cabeça"""
        o=[p-n*.05];q=p.copy();
        for k in range(60):
            v=NO-q;D=np.linalg.norm(v)
            if D<1.6: break
            _,nn=pele(q);t=nor(v-nn*(v@nn)*.92);q=q+t*min(1.25,D*.5);dd,nn=pele(q);f=min(1,(k+1)/3);q=q+nn*(alt*f+solta*np.sin(k*.55)*f-dd)*(1 if D>3.5 else D/3.5*.8);o.append(q.copy())
        o.append(NO+rn.normal(0,.28,3)*[1,1,.4]);return np.array(o)
    def liso(P,pas):
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];m=max(4,int(s[-1]/pas)+1);u=np.linspace(0,s[-1],m);return np.stack([np.interp(u,s,P[:,j]) for j in range(3)],1),s[-1]
    for cam,(n,alt,la,ti,co) in enumerate(((900,.09,.55,(0,),.60),(760,.21,.46,(0,1),.82),(380,.32,.34,(1,1,2),1.0))):
        w=couro*(1.6*np.exp(-h/1.1)+np.exp(-h/3)*.6+.13);R_,Nr,Xr=raizes(w,n)
        for iq,(p,nr) in enumerate(zip(R_,Nr)):
            P,c=liso(puxa(p,nr,alt*rn.uniform(.8,1.25),.03 if cam else .0),2.0);
            _,nn=pele(P);m=len(P);t=np.linspace(0,1,m);hb=linha(NOME,*Xr[iq]);lw=la*rn.uniform(.8,1.2)*(np.interp(hb,[0,2.2],[.26,.8])*(1-sm(0,.3,t))+sm(0,.3,t))*(1-.55*sm(.72,1,t));ral=hb<rn.uniform(.5,1.7);lw=lw*(1.7 if ral else 1);cab.poe(P,nn,lw,espelha(TI[2 if ral else rn.choice(ti)]),co*rn.uniform(.82,1.15)*(1-.25*sm(.85,1,t)),(0,.86))
    # rabo: sai do elástico, sobe um pouco e cai em onda atrás do ombro
    cen=np.array([[0,0,0],[.2,.5,-1.8],[.9,-.6,-3.6],[1.9,-4.2,-4.6],[2.9,-9,-4.4],[3.7,-14,-3.9],[4.3,-19,-3.9],[4.5,-24,-4.2],[4.4,-28.5,-4.6]])*1.;s0=np.linspace(0,1,len(cen))
    for k in range(330):
        a=rn.uniform(0,6.283);r=np.sqrt(rn.uniform(0,1));fim=rn.uniform(.72,1.) if r<.8 else rn.uniform(.6,1);t=np.linspace(0,fim,20);C=np.stack([np.interp(t,s0,cen[:,j]) for j in range(3)],1)
        for _ in range(2): C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
        rr=r*(.75+2.3*sm(0,.45,t)-.9*sm(.65,1,t))*(1+.1*np.sin(t*9+a*2));T=nor(np.gradient(C,axis=0));e1=nor(np.cross(T,[1,0,.2]));e2=np.cross(T,e1);fz=np.round(a*1.2)/1.2+rn.normal(0,.45);on=(.12+.62*sm(.12,.6,t));w1=np.sin(t*24+fz)*on;w2=np.cos(t*24+fz*1.3)*on*.7
        P=NO+C+e1*(np.cos(a)*rr+w1)[:,None]+e2*(np.sin(a)*rr+w2)[:,None];dd,nn=pele(P);P=P+nn*np.clip(.5-dd,0,3)[:,None]*(P[:,1]<NO[1]-3)[:,None];ou=nor(e1*np.cos(a)+e2*np.sin(a)+.25*T*0);cab.poe(P,ou,rn.uniform(.38,.62)*(1-.6*sm(.6*fim,fim,t)),espelha(TI[rn.choice([0,1,1,2])]),(.50+.55*r)*rn.uniform(.85,1.15),(.1,1),torce=rn.normal(0,.35))
    # elástico coberto por uma mecha
    for k in range(16):
        a=np.linspace(0,4.2,12)+rn.uniform(0,6.28);P=NO+np.stack([np.cos(a)*1.12,np.sin(a)*1.12,-.55+rn.uniform(-.35,.35)+.1*np.sin(a)],1);cab.poe(P,nor(P-NO-[0,0,-.5]),np.full(12,.30),TI[1],.75,(.2,.8))
    # fio de bebê e fio rebelde
    w=couro*np.exp(-(h/.45)**2);R_,Nr,Xr=raizes(w*(XC[:,2]>-9),420)
    for p,nr,xr in zip(R_,Nr,Xr):
        v=NO-p;t0=nor(v-nr*(v@nr));lado_=nor(np.cross(nr,t0));c=rn.uniform(1.0,2.8);t=np.linspace(0,1,5);cv=rn.normal(0,.5);P=p+t0*(t*c)[:,None]+lado_*(cv*t**2*c*.6)[:,None]+nr*(.03+.14*np.sin(t*2.2))[:,None];_,nn=pele(P);cab.poe(P,nn,rn.uniform(.10,.20)*(1-.5*t),espelha(TI[2] if rn.random()<.5 else TI[4]),.95,(.0,1))
    R_,Nr,_=raizes(couro*(h>1),150)
    for p,nr in zip(R_,Nr):
        P,c=liso(puxa(p,nr,rn.uniform(.45,.95),.10),1.6);P=P[:max(4,int(len(P)*rn.uniform(.35,.8)))];_,nn=pele(P);cab.poe(P,nn,np.full(len(P),.13),TI[4],1.05,(0,1))
    # mechas soltas na frente da orelha, uma maior que a outra
    for sg,nn_,comp in((1,15,13.5),(-1,10,10.5)):
        w=couro*np.exp(-((np.abs(x)-6.0)/.8)**2-((y-4.2)/1.2)**2)*(np.sign(x)==sg);R_,Nr,_=raizes(w,nn_);fz=rn.uniform(0,6)
        for p,nr in zip(R_,Nr):
            m=17;t=np.linspace(0,1,m);c=comp*rn.uniform(.72,1.05);P=np.zeros((m,3));P[0]=p;v=nor(np.array([sg*.75,.35,.75]));g=np.array([sg*.02,-1,-.02])
            for k in range(1,m): v=nor(v*.62+g*.38);P[k]=P[k-1]+v*c/(m-1)
            P+=np.stack([sg*.42*np.sin(t*8.5+fz)*t,0*t,.38*np.cos(t*8.5+fz)*t],1)+rn.normal(0,.10,3)*t[:,None]
            for k in range(1,m):
                dd,nn=pele(P[k]);
                if dd<.22: P[k:]+=nn*(.22-dd)
            _,nn=pele(P);cab.poe(P,nn,rn.uniform(.12,.24)*(1-.6*t**2)+.01,espelha(TI[rn.choice([1,2,2])]),rn.uniform(.8,1.1),(0,1),torce=rn.normal(0,.5))
else:
    gr_n=np.degrees(np.arccos(np.clip(NC[:,1],-1,1)));fz_=sm(-6.5,-3.5,z);topo=np.maximum(sm(1.6,4.8,h)*sm(70,20,gr_n),fz_*sm(-.1,.5,h)*sm(92,75,gr_n)*sm(3.8,5.8,y));REM=np.array([1.2,10.4,-13.2])
    def penteia(p,n,xr,c,m,dei,sorte):
        q=p-REM;q[1]=0;fr_=nor(np.array([.42,0,1.])+.55*nor(q)*[1,0,1]);t=nor(fr_-n*(fr_@n)+rn.normal(0,.22+sorte,3));P=[p-n*.04];v=nor(n*(1.25-dei)+t*dei)
        for k in range(m-1): v=nor(v+t*.30*dei-np.array([0,.10*dei,0])+rn.normal(0,.05,3));P.append(P[-1]+v*c/(m-1))
        P=np.array(P);dd,nn=pele(P);P+=nn*np.clip(.05+.04*np.arange(m)-dd,0,1)[:,None];return P,nn
    for cam,(n,cmin,cmax,la,ti,co) in enumerate(((2000,1.4,2.1,.42,(0,3),.55),(2500,2.0,2.9,.32,(0,1),.80),(1100,2.4,3.4,.25,(1,2),1.05))):
        w=couro*topo;R_,Nr,Xr=raizes(w*(1+1.6*np.exp(-h/1.2)),n);ho=linha(NOME,*Xr.T);fr=sm(-2,1,Xr[:,2])
        for p,nr,xr,hh,ff in zip(R_,Nr,Xr,ho,fr):
            c=rn.uniform(cmin,cmax)*(.62+.38*sm(.5,4.,hh))*(1+.12*ff);P,nn=penteia(p,nr,xr,c,5,rn.uniform(.92,1.08)-.06*ff,.05*cam);t=np.linspace(0,1,5);ral=hh<rn.uniform(.4,1.3);cab.poe(P,nn,la*rn.uniform(.8,1.2)*(1-.30*t**2)*(.8 if ral else 1),espelha(TI[2 if ral else rn.choice(ti)]),co*rn.uniform(.8,1.2)*(.55+.45*t),(0,1),torce=rn.normal(0,.35))
    # lateral em degradê: do pele a pele até emendar em cima
    for cam,(n,la,co) in enumerate(((4200,.20,.70),(3600,.15,1.0))):
        w=couro*(1-topo*.85)*sm(.9,2.8,h);R_,Nr,Xr=raizes(w,n);ho=linha(NOME,*Xr.T)
        for p,nr,xr,hh in zip(R_,Nr,Xr,ho):
            c=(.16+1.25*sm(.6,5.0,hh)**1.3)*rn.uniform(.8,1.25)*(1+.35*cam);t0=nor(np.array([0,-1.,-.35])*(1 if xr[2]>-12 else 1));t0=nor(t0-nr*(t0@nr)+rn.normal(0,.10,3));t=np.linspace(0,1,3);P=p+(nr*(.28*t-.14*t**2)[:,None]+t0*(.9*t)[:,None])*c;cab.poe(P,np.repeat(nr[None],3,0),min(la,c*.32)*(1-.4*t),espelha(TI[3]),co*rn.uniform(.8,1.2)*(.6+.4*t),(0,1),abre=.3)
pe=Tiras()
# sobrancelha
w,sx,rr=sobr(NOME,x,y,z);R_,Nr,Xr=raizes(np.maximum(w,0)*(w>.15),400 if ELA else 520)
for p,nr,xr in zip(R_,Nr,Xr):
    s=np.sign(xr[0]);a=abs(xr[0]);_,_,q=sobr(NOME,*xr);g=np.radians(np.interp(a,[1.1,1.6,2.4,3.4,4.6,5.5],[84,64,40,22,2,-22])-q*(16 if a>1.9 else 4)+rn.normal(0,11));t0=np.array([s*np.cos(g),np.sin(g),0]);t0=nor(t0-nr*(t0@nr));c=np.interp(a,[1.1,1.7,3.5,5.5],[.55,.80,.80,.45])*rn.uniform(.8,1.15);t=np.linspace(0,1,4);P=p-nr*.015+(t0*t[:,None]+np.array([s*.18,-.10,0])*(t**2)[:,None])*c+nr*(.075*np.sin(t*2.6))[:,None];pe.poe(P,np.repeat(nr[None],4,0),(.066 if ELA else .078)*(1-.5*t),espelha(TI[4]),rn.uniform(.7,1.1),(0,1),abre=.2)
# cílios: raiz na beira da pálpebra, medida na malha
uv_=Tiras();OLH=[];LAG=[]
for v,s in((d['eL'],1),(d['eR'],-1)):
    c=v.mean(0);R=np.linalg.norm(v-c,axis=1).mean();q=Q-c;dd=np.linalg.norm(q,axis=1);per=(dd<R+.20)&(q[:,2]>-.4)&(dd>R-.1);BO={}
    for cima in(True,False):
        us=np.linspace(-1.38,1.28,38);ys=[];zs=[];uu=[]
        for u in us:
            k=per&(np.abs(q[:,0]*s-u)<.09)&((q[:,1]>-.12) if cima else (q[:,1]<.08))
            if k.sum()<2: continue
            kk=np.nonzero(k)[0];j=kk[q[kk,1].argmin() if cima else q[kk,1].argmax()];uu.append(u);ys.append(q[j,1]);zs.append(q[j,2])
        fy=np.poly1d(np.polyfit(uu,ys,5));fz=np.poly1d(np.polyfit(uu,zs,5));BO[cima]=(min(uu),max(uu),fy,fz);n=(190 if ELA else 130) if cima else (85 if ELA else 60)
        for k in range(n):
            u=np.interp((k+rn.random())/n,[0,1],[max(min(uu),-1.05),min(max(uu),1.24)]);f=(u+1.1)/2.35;p=c+np.array([u*s,fy(u)+(.015 if cima else -.015),fz(u)+.07]);le=(np.interp(f,[0,.3,.75,1],[.34,.58,.76,.62]) if cima else np.interp(f,[0,.5,1],[.18,.28,.32]))*rn.uniform(.8,1.12)*(1 if ELA else .82);ab=np.interp(f,[0,1],[-.40,.75])+rn.normal(0,.07);t=np.linspace(0,1,5);up=(1 if cima else -1)
            D=np.array([np.sin(ab)*s,0,np.cos(ab)]);P=p+(D*(t-.18*t**2)[:,None]+np.array([0,up,0])*((-.16*t+.80*t**2) if cima else (.22*t+.18*t**2))[:,None])*le;pe.poe(P,np.repeat(np.array([[0,up*.9,.4]]),5,0),(.0115 if cima else .0070)*(1-.85*t),TI[5],.45,(.4,.9),abre=.1)
    OLH.append((c,R));tt=np.linspace(max(BO[False][0],-1.25),min(BO[False][1],1.15),30);LAG.append(np.stack([c[0]+tt*s,c[1]+BO[False][2](tt)+.012,c[2]+BO[False][3](tt)+.005],1))
if not ELA:                      # barba de três dias também no contorno
    w=barba(x,y,z)*(1-(labio(NOME,x,y,z)[2]&(np.minimum(*labio(NOME,x,y,z)[:2])>-.05)))*(NC[:,2]>-.9)*fora[F].all(1);R_,Nr,Xr=raizes(w,5200)
    for p,nr in zip(R_,Nr): t0=nor(np.array([0,-1,.1])-nr*(nr@np.array([0,-1,.1]))+rn.normal(0,.35,3));c=rn.uniform(.06,.13);P=p+np.outer([0,1],nr*.62+t0*.7)*c;pe.poe(P,np.repeat(nr[None],2,0),np.array([.012,.006]),TI[5],rn.uniform(.5,.9),(.4,.9),abre=.2)
# ---------- olho com córnea, carúncula e filete de lágrima
def globo(c,R,A_=48,B_=40):
    th=np.concatenate([np.linspace(0,.70,26),np.linspace(.74,2.0,B_-26)]);f=np.linspace(0,2*np.pi,A_+1);T_,F_=np.meshgrid(th,f,indexing='ij');n=np.stack([np.sin(T_)*np.cos(F_),np.sin(T_)*np.sin(F_),np.cos(T_)],-1);r=1+.073*np.clip(1-(T_/.60)**2,0,1)**1.25;P=n*r[...,None];g=np.arange((len(th)-1)*A_);i=g//A_*(A_+1)+g%A_;t=np.concatenate([np.stack([i,i+A_+1,i+1],1),np.stack([i+1,i+A_+1,i+A_+2],1)]);P=P.reshape(-1,3)
    nn=nor(np.cross(np.gradient(P.reshape(len(th),-1,3),axis=0),np.gradient(P.reshape(len(th),-1,3),axis=1))).reshape(-1,3);nn[:A_+1]=[0,0,1];nn*=np.sign((nn*P).sum(1,keepdims=True)+1e-9);return P*R+c,nn,P,t
def junta(L_):
    o={k:np.concatenate([q[k] for q in L_]) for k in L_[0] if k!='T'};k=0;T=[]
    for q in L_: T.append(q['T']+k);k+=len(q['P'])
    o['T']=np.concatenate(T);return o
OM=junta([dict(P=p,N=n,OL=l,T=t) for p,n,l,t in[globo(c,R) for c,R in OLH]])
UM=[]
for cc,s in zip(d['car'],(1,-1)):
    p,n,l,t=globo(np.zeros(3),1,20,34);k=l*np.array([.27,.150,.13]);UM.append(dict(P=k+cc+np.array([0,.0,.02]),N=nor(l/np.array([.27,.150,.13])),T=t))
for P in LAG:
    m=len(P);T_=nor(np.gradient(P,axis=0));a=np.linspace(0,2*np.pi,7);e1=nor(np.cross(T_,[0,0,1.]));e2=np.cross(T_,e1);r=.028*np.sin(np.linspace(.15,3,m));n=e1[:,None]*np.cos(a)[None,:,None]+e2[:,None]*np.sin(a)[None,:,None];V=P[:,None]+n*r[:,None,None];i=(np.arange(m-1)[:,None]*7+np.arange(6)).ravel();UM.append(dict(P=V.reshape(-1,3),N=n.reshape(-1,3),T=np.concatenate([np.stack([i,i+7,i+1],1),np.stack([i+1,i+7,i+8],1)])))
UM=junta(UM)
# ---------- camiseta: pele do tronco afastada, amaciada, cortada na linha da gola
gola=lambda P:P[:,1]-((-18.9 if ELA else -18.4)+np.clip(-P[:,2]-3,-3,20)*(.42 if ELA else .40))
k=(gola(X)[F].min(1)<2.5);Fk=F[k];us=np.unique(Fk);nv=np.full(len(X),-1);nv[us]=np.arange(len(us));Fk=nv[Fk];V=Q[us].copy();Ns=N[us];E=np.concatenate([Fk[:,[0,1]],Fk[:,[1,2]],Fk[:,[2,3]],Fk[:,[3,0]]]);gr_=np.bincount(E.ravel(),minlength=len(V)).astype(float);S0=V+Ns*.42;V=S0.copy()
for it in range(160):
    M=np.stack([np.bincount(E[:,0],V[E[:,1],j],len(V))+np.bincount(E[:,1],V[E[:,0],j],len(V)) for j in range(3)],1)/gr_[:,None];V=M;dd=((V-S0)*Ns).sum(1);V+=Ns*np.clip(-dd,0,1)[:,None]
g=gola(X[us]);gar=sm(0,-.10,g)*sm(-1.95,-1.80,g);V+=Ns*(.07*gar)[:,None];Nv=normais(V,Fk)
def corta(T,at,g):
    """fica com g<0; devolve triângulos e atributos com a borda lisa"""
    n=len(g);novo={};ex=[];o=[]
    def m(a,b):
        k=(min(a,b),max(a,b))
        if k not in novo: t=g[k[0]]/(g[k[0]]-g[k[1]]);novo[k]=n+len(ex);ex.append(at[k[0]]*(1-t)+at[k[1]]*t)
        return novo[k]
    den=(g[T]<0).sum(1);o=[T[den==3]]
    for t in T[(den>0)&(den<3)]:
        i=[j for j in range(3)];
        if (g[t]<0).sum()==1: a=int(np.nonzero(g[t]<0)[0][0]);p,q,r=t[a],t[(a+1)%3],t[(a+2)%3];o.append(np.array([[p,m(p,q),m(p,r)]]))
        else: a=int(np.nonzero(g[t]>=0)[0][0]);p,q,r=t[a],t[(a+1)%3],t[(a+2)%3];u,v=m(p,q),m(p,r);o.append(np.array([[u,q,r],[u,r,v]]))
    T=np.concatenate(o);at=np.concatenate([at,np.array(ex)]);us=np.unique(T);nv=np.full(len(at),-1);nv[us]=np.arange(len(us));return nv[T],at[us],novo
ang=np.arctan2(X[us,0],-(X[us,2]+8));Tc=np.concatenate([Fk[:,[0,1,2]],Fk[:,[0,2,3]]]);at=np.concatenate([V,Nv,np.stack([ang*7,g],1)],1);Tc,at,_=corta(Tc,at,g)
# dobra da gola para dentro: a borda ganha espessura
ed=np.sort(np.concatenate([Tc[:,[0,1]],Tc[:,[1,2]],Tc[:,[2,0]]]),1);eu,ct=np.unique(ed,axis=0,return_counts=True);eb=eu[ct==1];eb=eb[(np.abs(at[eb,7])<1e-3).all(1)];bi=np.unique(eb);mp={v:i for i,v in enumerate(bi)};n0=len(at);d1=at[bi].copy();d1[:,:3]+=-at[bi,3:6]*.16+[0,.05,0];d1[:,3:6]=[0,1,0];d2=at[bi].copy();d2[:,:3]+=-at[bi,3:6]*.34+[0,-.5,0];d2[:,3:6]*=-1
at=np.concatenate([at,d1,d2]);q=len(bi);e=np.array([[mp[a],mp[b_]] for a,b_ in eb]);fx=[Tc]
for a0,b0 in((bi[e],n0+e),(n0+e,n0+q+e)): fx+=[np.stack([a0[:,0],a0[:,1],b0[:,0]],1),np.stack([a0[:,1],b0[:,1],b0[:,0]],1)]
BP=at[bi,:3];aB=np.unwrap(np.sort(np.arctan2(BP[:,0],-(BP[:,2]+8))));oB=np.argsort(np.arctan2(BP[:,0],-(BP[:,2]+8)));sB=np.r_[0,np.cumsum(np.linalg.norm(np.diff(BP[oB],axis=0),axis=1))];arco=np.zeros(len(BP));arco[oB]=sB;dB,iB=cKDTree(BP).query(at[:,:3]);at[:,6]=arco[iB];at[:,7]=-dB
CA=dict(P=at[:,:3],N=nor(at[:,3:6]),UV=at[:,6:8],T=np.concatenate(fx))
# ---------- pele: tira o que a camiseta esconde, separa vértice na costura do UV
VL,TL,UL,NL,rl=[L[k] for k in('V','T','U','N','ref')];k=(gola(rl)[TL]>-2.2).any(1);TL=TL[k];UL=UL[k];ch=np.concatenate([TL.reshape(-1,1).astype('f8'),np.round(UL.reshape(-1,2)*65536)],1);_,i,inv=np.unique(ch,axis=0,return_index=True,return_inverse=True);CB=dict(P=VL[TL.ravel()[i]],N=NL[TL.ravel()[i]],UV=UL.reshape(-1,2)[i],T=inv.reshape(-1,3))
MA=dict(cabeca=CB,camisa=CA,olho=OM,umido=UM,cabelo=cab.fim(),pelo=pe.fim())
# camiseta mais leve: a dobra larga não precisa de 70 mil triângulos
import bpy
def leve(m,alvo):
    bpy.ops.wm.read_factory_settings(use_empty=True);T=m['T'];me=bpy.data.meshes.new('c');me.from_pydata(m['P'].tolist(),[],T.tolist());u=me.uv_layers.new(name='u');u.data.foreach_set('uv',m['UV'][T.ravel()].astype('f4').ravel());o=bpy.data.objects.new('c',me);bpy.context.scene.collection.objects.link(o);d_=o.modifiers.new('d','DECIMATE');d_.ratio=alvo/len(T);e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;n=len(e.vertices);P=np.empty(n*3,'f4');e.vertices.foreach_get('co',P);P=P.reshape(-1,3);t=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',t);t=t.reshape(-1,3);_,i=cKDTree(m['P']).query(P);return dict(P=P.astype(float),N=m['N'][i],UV=m['UV'][i],T=t)
MA['camisa']=leve(CA,14000)
# quanto céu cada ponto vê, com cabelo e camiseta no caminho (a folha _pele só conhece a própria cabeça)
import trimesh;from trimesh.ray.ray_pyembree import RayMeshIntersector
def rala(m,f): t=m['T'];return dict(P=m['P'],T=t[rn.random(len(t))<f])
tudo=[MA['cabeca'],MA['camisa'],rala(MA['cabelo'],.55)];o_=0;PP=[];TT=[]
for m in tudo: PP.append(m['P']);TT.append(m['T']+o_);o_+=len(m['P'])
RI=RayMeshIntersector(trimesh.Trimesh(np.concatenate(PP),np.concatenate(TT),process=False))
def ceu(P,Nn,K=72,longe=22.,sai=.12):
    o=np.zeros(len(P));s=np.zeros(len(P));t1=nor(np.cross(Nn,np.where(np.abs(Nn[:,:1])<.9,[[1.,0,0]],[[0,1.,0]])));t2=np.cross(Nn,t1)
    for k in range(K):
        c=np.sqrt(1-(k+.5)/K);se=np.sqrt(1-c*c);f=k*2.39996+rn.random(len(P))*.5;D=Nn*c+t1*(se*np.cos(f))[:,None]+t2*(se*np.sin(f))[:,None];hit=RI.intersects_first(P+Nn*sai,D);peso=.55+.45*D[:,1];s+=peso;v=hit<0
        if (~v).any():
            q=~v;loc,ri,_=RI.intersects_location((P+Nn*sai)[q],D[q],multiple_hits=False);h=np.full(q.sum(),99.);h[ri]=np.linalg.norm(loc-(P+Nn*sai)[q][ri],axis=1);w=np.zeros(len(P));w[q]=sm(longe*.35,longe,h);o+=peso*w
        o+=peso*v
    return o/s
for n in('cabeca','camisa'):
    a=ceu(MA[n]['P'],nor(MA[n]['N']));MA[n]['C']=np.repeat(a[:,None],3,1)
    if n=='cabeca':        # só orelha e asa do nariz deixam a luz passar; a pálpebra é fina mas tem o olho atrás
        q=(X[cKDTree(Q).query(MA[n]['P'])[1]]);MA[n]['C'][:,1]=np.clip(sm(6.9,7.4,np.abs(q[:,0]))*(q[:,2]<-5)+np.exp(-((np.abs(q[:,0])-1.7)/.4)**2-((q[:,1]+3.9)/.7)**2)*.6,0,1)
    print('céu',n,np.percentile(a,[5,50,95]).round(2))
a=ceu(MA['cabelo']['P'],nor(MA['cabelo']['N']),40,8.,.06);MA['cabelo']['C']*=(.34+.80*a)[:,None]
# ---------- GLB
J=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name=NOME,children=[])],meshes=[],materials=[],accessors=[],bufferViews=[],buffers=[]);BN=b''
def acc(a,tipo,alvo,ct=5126):
    global BN
    a=np.ascontiguousarray(a,{5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[ct]);q=a.tobytes();q+=b'\0'*(-len(q)%4);J['bufferViews'].append(dict(buffer=0,byteOffset=len(BN),byteLength=len(q),target=alvo));BN+=q;c=dict(bufferView=len(J['bufferViews'])-1,componentType=ct,count=len(a),type=tipo)
    if tipo=='VEC3' and alvo==34962: c.update(min=a.min(0).tolist(),max=a.max(0).tolist())
    J['accessors'].append(c);return len(J['accessors'])-1
for n,m in MA.items():
    T=m['T'];w=np.cross(m['P'][T[:,1]]-m['P'][T[:,0]],m['P'][T[:,2]]-m['P'][T[:,0]]);inv=(w*m['N'][T].mean(1)).sum(1)<0
    if n in('cabelo','pelo','olho','umido','camisa'): T=np.where(inv[:,None],T[:,::-1],T)
    at=dict(POSITION=acc(m['P']/100,'VEC3',34962),NORMAL=acc(nor(m['N']),'VEC3',34962))
    if 'UV' in m: at['TEXCOORD_0']=acc(m['UV'],'VEC2',34962)
    if 'C' in m: at['COLOR_0']=acc(np.clip(m['C'],0,2),'VEC3',34962)
    if 'OL' in m: at['_OL']=acc(m['OL'],'VEC3',34962)
    J['materials'].append(dict(name=n));J['meshes'].append(dict(name=n,primitives=[dict(attributes=at,indices=acc(T.ravel(),'SCALAR',34963,5123 if len(m['P'])<65535 else 5125),material=len(J['meshes']))]));J['nodes'].append(dict(name=n,mesh=len(J['meshes'])-1));J['nodes'][0]['children'].append(len(J['nodes'])-1);print(n,len(T),'tri')
J['buffers']=[dict(byteLength=len(BN))];js=json.dumps(J).encode();js+=b' '*(-len(js)%4);open(SA+NOME+'.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(BN))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(BN),0x4E4942)+BN);print(NOME,'total',sum(len(m['T']) for m in MA.values()),'tri',os.path.getsize(SA+NOME+'.glb')>>10,'KB')
