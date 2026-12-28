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
    def __init__(s): s.g=[];s.o=[];s.p=[];s.n=[];s.uv=[];s.c=[];s.t=[];s.k=0
    def poe(s,P,Nn,larg,tile,cor,v=(0,1),abre=.45,torce=0.,ordem=None):
        """P (m,3) caminho; Nn (m,3) para fora; larg (m) meia largura"""
        m=len(P);T=nor(np.gradient(P,axis=0));l=nor(np.cross(T,Nn))
        if np.ndim(torce) or torce: a=np.broadcast_to(torce,(m,))[:,None];l=nor(l*np.cos(a)+np.cross(l,T)*np.sin(a))
        nn=nor(np.cross(l,T));nn*=np.sign((nn*Nn).sum(1,keepdims=True)+1e-9);nn=nor(nn*.35+Nn*.65);vv=np.linspace(*v,m);u0,u1=tile
        for sg,u in((-1,u0),(1,u1)): s.p.append(P+l*larg[:,None]*sg);s.g.append(T);s.n.append(nor(nn+l*sg*abre));s.uv.append(np.stack([np.full(m,u),vv],1));s.c.append(np.broadcast_to(np.asarray(cor,float).reshape(-1,1) if np.ndim(cor) else cor,(m,3)).copy())
        a=np.arange(m-1)+s.k;s.o.append(float(np.clip(pele(P[len(P)//2:len(P)//2+1])[0][0],0,4)) if ordem is None else ordem);s.t.append(np.concatenate([np.stack([a,a+m,a+1],1),np.stack([a+1,a+m,a+m+1],1)]));s.k+=2*m
    # cartão de fora primeiro: os de dentro já nem são calculados onde ele tapa
    def fim(s): s.t=[s.t[i] for i in np.argsort(-np.array(s.o),kind='stable')];return dict(P=np.concatenate(s.p),TG=np.concatenate(s.g),N=np.concatenate(s.n),UV=np.concatenate(s.uv),C=np.concatenate(s.c),T=np.concatenate(s.t))
TI=[(4/2048,508/2048),(516/2048,1020/2048),(1028/2048,1532/2048),(1540/2048,1884/2048),(1890/2048,2014/2048),(2034/2048,2040/2048)]
espelha=lambda t:t if rn.random()<.5 else t[::-1]
cab=Tiras();x,y,z=XC.T;h=linha(NOME,x,y,z);couro=(h>0)&fora[F].all(1)
if ELA:
    i=np.nonzero((np.abs(Q[:,0])<.3)&(Q[:,2]<-10)&(np.abs(Q[:,1]-1.2)<.3))[0];NO=Q[i[Q[i,2].argmin()]]+np.array([0,.1,-1.0])
    VT=lambda P:.95*sm(2.5,8.5,P[:,1])*sm(5.5,-3,P[:,2])*sm(-19.5,-13,P[:,2])+.30*sm(-2,2,P[:,1])      # volume: um dedo de ar no alto e nos lados
    def penteia_(p,n,alt,solta,ons):
        """da raiz, afastando da risca, por cima da cabeça até o elástico"""
        o=[p-n*.05];q=p.copy();ld=np.sign(p[0]-RISCA) or 1.;frente_=sm(-9,-1,p[2])*sm(3.5,6.5,p[1]);s=0.;v0=None
        for k in range(70):
            v=NO-q;D=np.linalg.norm(v)
            if D<1.7: break
            _,nn=pele(q);w=frente_*np.exp(-(s/6.5)**2);al=nor(v)*(1-w)+np.array([ld*1.15,-.15,-.35])*w;t=nor(al-nn*(al@nn)*.95)
            if v0 is not None: t=nor(v0*.45+t*.55)
            v0=t;pas=min(1.15,D*.45);q=q+t*pas;s+=pas;dd,nn=pele(q);f=sm(0,3.2,s);h_=(alt+VT(q[None])[0])*f+solta*np.sin(s*.9+ons)*f;q=q+nn*(h_-dd)*(1 if D>4 else max(D-1.2,0)/2.8*.85);o.append(q.copy())
        o.append(NO+rn.normal(0,.30,3)*[1,1,.4]);return np.array(o)
    def liso(P,pas):
        for _ in range(2): P=np.concatenate([P[:1],(P[:-2]+2*P[1:-1]+P[2:])/4,P[-1:]])
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];m=max(4,int(s[-1]/pas)+1);u=np.linspace(0,s[-1],m);return np.stack([np.interp(u,s,P[:,j]) for j in range(3)],1),s[-1]
    livre=1-risca(x,y,z)
    for cam,(n,alt,la,ti,co) in enumerate(((880,.05,.58,(0,),.58),(780,.20,.46,(0,1),.82),(460,.36,.33,(1,1,2),1.0),(340,.07,.34,(0,),.60))):
        w=couro*livre*np.exp(-((x-RISCA-1.25)/1.0)**2)*(z>-10)*(y>4.5) if cam==3 else couro*livre*(1.5*np.exp(-h/1.1)+np.exp(-h/3)*.6+.13+1.3*np.exp(-((x-RISCA)/1.0)**2)*(z>-8)*(y>5));R_,Nr,Xr=raizes(w,n)
        for iq,(p,nr) in enumerate(zip(R_,Nr)):
            P,c=liso(penteia_(p,nr,alt*rn.uniform(.6,1.4),.05*(cam%3),rn.uniform(0,6)),2.0);_,nn=pele(P);m=len(P);t=np.linspace(0,1,m);hb=linha(NOME,*Xr[iq]);ral=hb<rn.uniform(.5,1.9);lw=la*rn.uniform(.8,1.2)*(np.interp(hb,[0,2.2],[.36,.48])*(1-sm(0,.3,t))+sm(0,.3,t))*(1-.55*sm(.72,1,t))*(1.4 if ral else 1)
            cab.poe(P,nn,lw,espelha(TI[2 if ral else rn.choice(ti)]),co*rn.uniform(.75,1.2)*(1-.25*sm(.85,1,t)),(0,.9),torce=rn.normal(0,.10*(cam%3)))
    cen=np.array([[0,0,0],[.2,.1,-1.9],[.9,-1.4,-3.5],[1.9,-5,-4.3],[2.9,-9.5,-4.1],[3.7,-14,-3.7],[4.3,-18.5,-3.7],[4.5,-23,-4.0],[4.4,-27,-4.4]])*1.;s0=np.linspace(0,1,len(cen))
    for k in range(360):
        a=rn.uniform(0,6.283);r=np.sqrt(rn.uniform(0,1));fim=rn.uniform(.66,1.) if r<.8 else rn.uniform(.5,1);t=np.linspace(0,fim,20);C=np.stack([np.interp(t,s0,cen[:,j]) for j in range(3)],1)
        for _ in range(2): C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
        rr=r*(.75+2.5*sm(0,.45,t)-1.3*sm(.6,1,t))*(1+.1*np.sin(t*9+a*2));T=nor(np.gradient(C,axis=0));e1=nor(np.cross(T,[1,0,.2]));e2=np.cross(T,e1);fz=np.round(a*1.2)/1.2+rn.normal(0,.45);on=(.12+.62*sm(.12,.6,t));w1=np.sin(t*24+fz)*on;w2=np.cos(t*24+fz*1.3)*on*.7
        P=NO+C+e1*(np.cos(a)*rr+w1)[:,None]+e2*(np.sin(a)*rr+w2)[:,None];dd,nn=pele(P);P=P+nn*np.clip(.5-dd,0,3)[:,None]*(P[:,1]<NO[1]-3)[:,None];ou=nor(e1*np.cos(a)+e2*np.sin(a));cab.poe(P,ou,rn.uniform(.40,.62)*(1-.35*sm(.6*fim,fim,t)),espelha(TI[rn.choice([0,0,1,1])]),(.50+.55*r)*rn.uniform(.8,1.2),(.1,1),torce=rn.normal(0,.35),ordem=5+r)
    for k in range(16):
        a=np.linspace(0,4.2,12)+rn.uniform(0,6.28);P=NO+np.stack([np.cos(a)*1.12,np.sin(a)*1.12,-.55+rn.uniform(-.35,.35)+.1*np.sin(a)],1);cab.poe(P,nor(P-NO-[0,0,-.5]),np.full(12,.30),TI[1],.75,(.2,.8))
    # penugem na linha do cabelo: curta, fina, para todo lado
    w=couro*np.exp(-((h-.15)/.35)**2)*(1-.8*np.exp(-((x-RISCA)/1.3)**2));R_,Nr,Xr=raizes(w*(XC[:,2]>-10),420)
    for p,nr,xr in zip(R_,Nr,Xr):
        fr_=nor(np.array([np.sign(p[0]-RISCA)*1.1,-.10,-.45]))*np.exp(-abs(p[0]-RISCA)/3)+nor(NO-p)*.6;t0=nor(nor(fr_-nr*(fr_@nr))+rn.normal(0,.10,3));lado_=nor(np.cross(nr,t0));c=rn.uniform(.7,1.9);t=np.linspace(0,1,5);cv=rn.normal(0,.30);P=p+t0*(t*c)[:,None]+lado_*(cv*t**2*c*.6)[:,None]+nr*(.02+.12*np.sin(t*2.2))[:,None];_,nn=pele(P);cab.poe(P,nn,rn.uniform(.035,.07)*(1-.4*t),espelha(TI[4]),.55,(.0,1))
    # fio rebelde: por cima de tudo, contra a luz
    R_,Nr,_=raizes(couro*(h>.5),260)
    for p,nr in zip(R_,Nr):
        P,c=liso(penteia_(p,nr,rn.uniform(.45,1.25),.16,rn.uniform(0,6)),1.5);a0=int(len(P)*rn.uniform(0,.3));P=P[a0:a0+max(5,int(len(P)*rn.uniform(.3,.7)))];tt=np.linspace(0,1,len(P));_,nn=pele(P);P=P+nn*(rn.uniform(0,.8)*tt**2)[:,None];cab.poe(P,nn,np.full(len(P),.085),TI[4],1.05,(0,1),torce=rn.normal(0,.6))
    # mechas soltas: saem da risca, contornam a maçã e param no queixo; mais dois ou três fios na testa
    def mecha(p,sg,comp,fz,abre_,la,ti,co):
        m=19;c=comp;P=np.zeros((m,3));P[0]=p;v=nor(np.array([sg*abre_*1.5,.10,.55]))
        for k in range(1,m): f=k/(m-1);g=nor(np.array([sg*(.85*np.sin(f*3.6+.35)-.12),-1,-.45*f]));v=nor(v*.60+g*.40);P[k]=P[k-1]+v*c/(m-1)
        t=np.linspace(0,1,m);P+=np.stack([sg*.34*np.sin(t*7.5+fz)*t,0*t,.32*np.cos(t*7.5+fz)*t],1)
        for k in range(1,m):
            dd,nn=pele(P[k])
            if dd<.25: P[k:]+=nn*(.25-dd)
        _,nn=pele(P);cab.poe(P,nn,la*(1-.55*t**2)*(.5+.5*sm(0,.2,t)),espelha(TI[rn.choice(ti)]),co,(0,1),torce=rn.normal(0,.45))
    for sg,nn_,comp,cx,cy in((1,20,13.0,5.0,4.2),(-1,24,14.0,4.6,4.9)):
        w=couro*np.exp(-((x-sg*cx)/.75)**2-((y-cy)/.8)**2);R_,Nr,_=raizes(w,nn_);fz=rn.uniform(0,6)
        for p in R_: mecha(p,sg,comp*rn.uniform(.62,1.05),fz+rn.normal(0,.3),.95+rn.normal(0,.10),rn.uniform(.13,.26),(1,1,2),rn.uniform(.75,1.1))
    w=couro*np.exp(-((x-RISCA)/1.6)**2-((h-.5)/.6)**2)*(z>-4);R_,Nr,_=raizes(w,7)
    for p in R_: mecha(p,np.sign(p[0]-RISCA) or 1,rn.uniform(5,10),rn.uniform(0,6),rn.uniform(.9,1.5),.06,(4,),1.)
else:
    gr_n=np.degrees(np.arccos(np.clip(NC[:,1],-1,1)));fz_=sm(-9.5,-4.5,z);topo=np.maximum(sm(1.6,4.8,h)*sm(74,30,gr_n),fz_*sm(.55,2.3,h+.45*np.sin(x*2.3+1.)*np.sin(x*.9)+.25*np.sin(x*5.1))*sm(92,75,gr_n)*sm(3.8,5.8,y));REM=np.array([1.4,10.2,-13.4])
    def campo_(p): return np.array([np.sin(p[0]*1.35+p[2]*.9)+np.sin(p[2]*1.9-p[0]*.6+1.3),0,np.sin(p[0]*1.1-p[2]*1.5+2.1)])*.30        # mecha: vizinhos vão juntos
    def cai(p,n,c,m,cam,alt):
        """nasce em pé por meio centímetro e deita: do redemoinho para a frente, com a franja para o lado"""
        q=p-REM;q[1]=0;bf_=sm(-6.5,-2.0,p[2]);fr_=nor(nor(q)*[.8,0,.55]+np.array([.30+1.05*bf_,.55*bf_,.85-.55*bf_])+campo_(p));t=nor(fr_-n*(fr_@n)+rn.normal(0,.10,3));P=[p-n*.04];v=nor(n*.75+t)
        for k in range(m-1):
            _,nn=pele(P[-1]);t=nor(t-nn*(t@nn)+np.array([0,-.10,0]));v=nor(v*.35+t*.75);P.append(P[-1]+v*c/(m-1))
        P=np.array(P);dd,nn=pele(P);t_=np.linspace(0,1,m);al=alt*np.sin(np.clip(t_*1.9,0,1.57))*(1-.35*t_**3);P+=nn*(al-dd)[:,None]*np.clip(t_*3,0,1)[:,None];return P,nn
    for cam,(n,cmin,cmax,la,ti,co,al) in enumerate(((1450,2.0,2.9,.40,(0,),.50,.25),(1600,2.8,4.0,.30,(0,1),.78,.80),(1250,3.2,4.7,.20,(1,2,2),1.02,1.35))):
        w=couro*topo;R_,Nr,Xr=raizes(w*(1+.5*np.exp(-h/1.2)),n);ho=linha(NOME,*Xr.T);fr=sm(-2,1,Xr[:,2]);cp=sm(.4,5.,ho)*sm(78,40,np.degrees(np.arccos(np.clip(Nr[:,1],-1,1))))
        for p,nr,xr,hh,ff,kk in zip(R_,Nr,Xr,ho,fr,cp):
            if cam<2 and ff>.3 and hh<rn.uniform(1.8,3.6): continue          # a borda da testa é só de mecha fina
            c=rn.uniform(cmin,cmax)*(.50+.50*kk)*(1+.10*ff)*(1+ff*(1-sm(0,2.2,hh))*rn.uniform(-.45,.55));P,nn=cai(p,nr,c,5,cam,al*rn.uniform(.7,1.3)*(.40+.60*kk));t=np.linspace(0,1,5);ral=hh<rn.uniform(.3,1.0) or (ff>.3 and hh<rn.uniform(1.6,4.2));la_=la*(1-.50*ff*sm(4.5,1.2,hh));cab.poe(P,nn,la_*rn.uniform(.8,1.2)*(1-.25*t**2)*(.8 if ral else 1),espelha(TI[2 if ral else rn.choice(ti)]),co*rn.uniform(.75,1.2)*(1+.16*np.sin(p[0]*2.3+p[2]*1.4)*np.sin(p[2]*2.9-p[0]*1.1))*(.6+.4*t),(0,1),torce=rn.normal(0,.22))
    # entrada da testa: fio a fio, do ralo ao cheio, cada um com o seu tamanho e o seu rumo
    w=couro*(z>-6)*sm(-.25,1.3,h+.35*np.sin(x*2.3+1.)*np.sin(x*.9))*sm(5.0,2.4,h)*(1-sm(6.0,7.2,np.abs(x)));R_,Nr,Xr=raizes(w,3000);ho=linha(NOME,*Xr.T)
    for p,nr,hh in zip(R_,Nr,ho):
        c=rn.uniform(.5,1.5)+rn.uniform(.8,2.3)*sm(.2,2.2,hh);P,nn=cai(p,nr,c,4,0,rn.uniform(.10,.35)+.55*sm(.3,2.4,hh)*rn.random());so=hh<1.0 or rn.random()<.35;t=np.linspace(0,1,4);cab.poe(P,nn,(.011*(1-.55*t) if so else rn.uniform(.05,.10)*(1-.35*t)),TI[5] if so else espelha(TI[4]),(rn.uniform(1.8,3.2) if so else rn.uniform(.75,1.15)),(.4,.9) if so else (0,1),torce=rn.normal(0,.3),abre=.3)
    # lateral em degradê: do pele a pele até emendar em cima
    for cam,(n,la,co) in enumerate(((4600,.09,.62),(1700,.075,.85))):
        w=couro*(1-topo*.85)*(1.35-.6*sm(1.5,3.5,h))*sm(-.3,.8,h);R_,Nr,Xr=raizes(w,n);ho=linha(NOME,*Xr.T)
        for p,nr,xr,hh in zip(R_,Nr,Xr,ho):
            c=(.22+1.20*sm(.4,5.0,hh)**1.2)*rn.uniform(.8,1.25)*(1+.35*cam);t0=nor(np.array([0,-1.,-.35])*(1 if xr[2]>-12 else 1));t0=nor(t0-nr*(t0@nr)+rn.normal(0,.10,3));t=np.linspace(0,1,3);P=p+(nr*(.34*t-.18*t**2)[:,None]+t0*(.88*t)[:,None])*c;fino=hh<rn.uniform(2.6,4.6);cab.poe(P,np.repeat(nr[None],3,0),(np.array([.0095,.0085,.0045])*rn.uniform(.8,1.3) if fino else min(.20,c*.34)*(1-.30*t)),TI[5] if fino else espelha(TI[3]),(rn.uniform(1.4,2.0) if fino else co*rn.uniform(.8,1.2)*(.6+.4*t)),(.4,.9) if fino else (0,1),abre=.3)
pe=Tiras()
# sobrancelha
w,sx,rr=sobr(NOME,x,y,z);R_,Nr,Xr=raizes(np.maximum(w,0)*(w>.15)*np.interp(np.abs(x),[1.1,1.7,2.4,5.0],[.35,.7,1,1])*(1-(np.exp(-((x+.35*(y-1.6)-FALHA[0])/FALHA[1])**4) if ELA else 0)),760 if ELA else 820)
for p,nr,xr in zip(R_,Nr,Xr):
    s=np.sign(xr[0]);a=abs(xr[0]);_,_,q=sobr(NOME,*xr);g=np.radians(np.interp(a,[1.1,1.6,2.4,3.4,4.6,5.5],[84,64,40,22,2,-22])-q*(16 if a>1.9 else 4)+rn.normal(0,11));t0=np.array([s*np.cos(g),np.sin(g),0]);t0=nor(t0-nr*(t0@nr));c=np.interp(a,[1.1,1.7,3.5,5.5],[.55,.80,.80,.45])*rn.uniform(.8,1.15);t=np.linspace(0,1,4);P=p-nr*.015+(t0*t[:,None]+np.array([s*.18,-.10,0])*(t**2)[:,None])*c+nr*(.075*np.sin(t*2.6))[:,None];pe.poe(P,np.repeat(nr[None],4,0),(.050 if ELA else .058)*np.interp(a,[1.1,3.5,5.5],[1,1,.7])*(1-.5*t),espelha(TI[4]),rn.uniform(.7,1.1),(0,1),abre=.2)
import trimesh;from trimesh.ray.ray_pyembree import RayMeshIntersector
# cílios: raiz na beira da pálpebra, medida na malha
uv_=Tiras();OLH=[];LAG=[];BOS=[]
for v,s in((d['eL'],1),(d['eR'],-1)):
    c=v.mean(0);R=np.linalg.norm(v-c,axis=1).mean();BO={}
    # a borda de verdade: raios de frente; o olho aparece onde o globo está na frente da pele
    if s==1: RQ=RayMeshIntersector(trimesh.Trimesh(Q,np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]),process=False))
    us=np.linspace(-1.12,1.16,58);yy=np.linspace(-.85,.75,320);uu,yv=np.meshgrid(us,yy,indexing='ij');o_=np.stack([c[0]+uu.ravel()*s,c[1]+yv.ravel(),np.full(uu.size,9.)],1);loc,ri,_=RQ.intersects_location(o_,np.tile([0,0,-1.],(len(o_),1)),multiple_hits=False);zp=np.full(uu.size,-9.);zp[ri]=loc[:,2]-c[2];ve=(np.sqrt(np.clip(R*R-uu**2-yv**2,0,None))>zp.reshape(uu.shape))&(uu**2+yv**2<R*R);abr_=ve.sum(1)>6;yb_=np.array([yv[k][ve[k]].min() if abr_[k] else np.nan for k in range(len(us))]);yc_=np.array([yv[k][ve[k]].max() if abr_[k] else np.nan for k in range(len(us))])
    for cima,vals in((True,yc_),(False,yb_)):
        u0,v0=us[abr_],vals[abr_];vs=np.convolve(np.pad(v0,2,'edge'),np.ones(5)/5,'valid');fy=(lambda u,u0=u0,vs=vs:np.interp(u,u0,vs));fz=(lambda u,fy=fy,R=R:np.sqrt(np.clip((R+.03)**2-np.asarray(u)**2-fy(u)**2,.02,None)));BO[cima]=(u0.min(),u0.max(),fy,fz)
    print('abertura do olho',s,'%.2f x %.2f cm'%(np.ptp(us[abr_]),np.nanmax(yc_-yb_)))
    for cima in(True,False):
        uu=us[abr_];fy,fz=BO[cima][2:];n=(175 if ELA else 130) if cima else (85 if ELA else 60)
        for k in range(n):
            u=np.interp((k+rn.random())/n,[0,1],[max(min(uu),-1.05),min(max(uu),1.24)]);f=(u+1.1)/2.35;p=c+np.array([u*s,fy(u)+(.015 if cima else -.015),fz(u)+.07]);le=(np.interp(f,[0,.3,.75,1],[.32,.52,.72,.62]) if cima else np.interp(f,[0,.5,1],[.18,.28,.32]))*rn.uniform(.8,1.12)*(1 if ELA else .82);ab=np.interp(f,[0,1],[-.40,.80]);ab=ab+rn.normal(0,.03);par_=(1 if k%2 else -1);t=np.linspace(0,1,5);up=(1 if cima else -1)
            D=np.array([np.sin(ab)*s,0,np.cos(ab)]);P=p+(D*(t-.18*t**2)[:,None]+np.array([0,up,0])*((-.20*t+.62*t**2) if cima else (.22*t+.18*t**2))[:,None])*le+np.outer(-par_*.022*(1-t)+par_*.022*0+par_*.0*t,[s,0,0]);pe.poe(P,np.repeat(np.array([[0,up*.9,.4]]),5,0),(.0150 if cima else .0085)*(1-.85*t),TI[5],.07,(.4,.9),abre=.1)
    OLH.append((c,R));BOS.append(BO);tt=np.linspace(BO[False][0]+.03,BO[False][1]-.03,34);LAG.append(np.stack([c[0]+tt*s,c[1]+BO[False][2](tt)+.004,c[2]+BO[False][3](tt)+.005],1))
if not ELA:                      # barba de três dias também no contorno
    lb=labio(NOME,x,y,z);forte=1+1.3*np.exp(-((np.abs(x)-.9)/1.4)**2-((y+5.55)/.5)**2)+1.1*np.exp(-(x/1.9)**2-((y+9.6)/1.3)**2);falha=np.clip(.75+.7*np.sin(x*2.1+y*1.3)*np.sin(y*2.7-x*.8+z),.12,1.3);falha=np.where((np.abs(x)>3.2)&(y>-9),falha,1)
    w=barba(x,y,z)*forte*falha*(1-(lb[2]&(np.minimum(lb[0],lb[1])>-.05)))*(NC[:,2]>-.9)*fora[F].all(1);R_,Nr,Xr=raizes(w,6600)
    for p,nr,xr in zip(R_,Nr,Xr):       # fio a fio: bigode desce para o lado, queixo para baixo, pescoço sobe
        ax_=abs(xr[0]);dr=np.array([np.sign(xr[0])*(.75 if (xr[1]>-6.5 and ax_<3) else .25),-1. if xr[1]>-12 else .7,-.15]);t0=nor(dr-nr*(nr@dr)+rn.normal(0,.22,3));c=rn.uniform(.07,.21)*(1.3 if (ax_<2.6) else 1);P=p+np.outer([0,1.],t0*.86+nr*.42)*c;pe.poe(P,np.repeat(nr[None],2,0),np.array([.0074,.0040])*rn.uniform(.8,1.25),TI[5],rn.uniform(1.6,3.2),(.4,.9),abre=.2,ordem=.1)
# ---------- olho com córnea, carúncula e filete de lágrima
def globo(c,R,A_=36,B_=40):
    th=np.concatenate([np.linspace(0,.70,26),np.linspace(.74,2.0,B_-26)]);f=np.linspace(0,2*np.pi,A_+1);T_,F_=np.meshgrid(th,f,indexing='ij');n=np.stack([np.sin(T_)*np.cos(F_),np.sin(T_)*np.sin(F_),np.cos(T_)],-1);r=1+.073*np.clip(1-(T_/.60)**2,0,1)**1.25;P=n*r[...,None];g=np.arange((len(th)-1)*A_);i=g//A_*(A_+1)+g%A_;t=np.concatenate([np.stack([i,i+A_+1,i+1],1),np.stack([i+1,i+A_+1,i+A_+2],1)]);P=P.reshape(-1,3)
    nn=nor(np.cross(np.gradient(P.reshape(len(th),-1,3),axis=0),np.gradient(P.reshape(len(th),-1,3),axis=1))).reshape(-1,3);nn[:A_+1]=[0,0,1];nn*=np.sign((nn*P).sum(1,keepdims=True)+1e-9);return P*R+c,nn,P,t
def junta(L_):
    o={k:np.concatenate([q[k] for q in L_]) for k in L_[0] if k!='T'};k=0;T=[]
    for q in L_: T.append(q['T']+k);k+=len(q['P'])
    o['T']=np.concatenate(T);return o
OM=junta([dict(P=p,N=n,OL=l,T=t) for p,n,l,t in[globo(c,R) for c,R in OLH]])
UM=[]
for cc,s in zip(d['car'],(1,-1)):
    p,n,l,t=globo(np.zeros(3),1,20,34);k=l*np.array([.27,.165,.17]);UM.append(dict(P=k+cc+np.array([0,.0,.02]),N=nor(l/np.array([.27,.165,.17])),T=t))
for P in LAG:
    m=len(P);T_=nor(np.gradient(P,axis=0));a=np.linspace(0,2*np.pi,7);e1=nor(np.cross(T_,[0,0,1.]));e2=np.cross(T_,e1);r=.024*np.sin(np.linspace(.15,3,m));n=e1[:,None]*np.cos(a)[None,:,None]+e2[:,None]*np.sin(a)[None,:,None];V=P[:,None]+n*r[:,None,None];i=(np.arange(m-1)[:,None]*7+np.arange(6)).ravel();UM.append(dict(P=V.reshape(-1,3),N=n.reshape(-1,3),T=np.concatenate([np.stack([i,i+7,i+1],1),np.stack([i+1,i+7,i+8],1)])))
for q in UM: q['C']=np.ones((len(q['P']),3))
def bola(A_,B_):
    T_,F_=np.meshgrid(np.linspace(0,np.pi,B_+1),np.linspace(0,2*np.pi,A_+1),indexing='ij');P=np.stack([np.sin(T_)*np.cos(F_),np.cos(T_),np.sin(T_)*np.sin(F_)],-1).reshape(-1,3);g=np.arange(B_*A_);k=g//A_*(A_+1)+g%A_;return P,P.copy(),P,np.concatenate([np.stack([k,k+A_+1,k+1],1),np.stack([k+1,k+A_+1,k+A_+2],1)])
# boca por dentro: duas arcadas com gengiva, língua e o fundo; a parte de baixo gira com o queixo (JA=1). A cor escurece para trás: é a luz que não chega
yd=(-6.80 if ELA else -7.27);zd=2.24 if ELA else 1.98;ES=1 if ELA else 1.07
for q in UM: q['JA']=np.zeros(len(q['P']))
fundo_=lambda z_:np.interp(z_,[zd-3.6,zd-1.6,zd-.5,zd+.1],[.05,.22,.66,1.])
def arcada(larg,alt,y0,zc,cima):
    """y0: beira que morde; alt: meia altura de cada dente"""
    larg=np.array(larg)*ES;curva=lambda a:zc-.46*(a/1.45)**2-.05*(a/2.0)**4;sy=1 if cima else -1;ja=0. if cima else 1.;xs=[];gy=[]
    for s in(1,-1):
        x_=.010
        for k,(lg_,al_) in enumerate(zip(larg,alt)):
            xm=x_+lg_/2;x_+=lg_+.010;an_=np.arctan2(.92*xm/1.45**2,1)*s+rn.normal(0,.045);al_=al_*ES*rn.uniform(.96,1.04);p,n,l,t_=bola(12,12);sup=np.sign(l)*np.abs(l)**np.array([.50,.46,.60]);colo=np.clip(sup[:,1]*sy,-1,1)
            v=sup*np.array([lg_/2,al_,.14 if k<3 else .24]);v[:,0]*=1-.20*sm(.0,1.,colo)-(.30*sm(-.3,-1.,colo) if k==2 else .05*sm(-.6,-1.,colo));v[:,2]-=.05*colo*(1 if cima else .5);v[:,1]+=rn.normal(0,.012);dy_=rn.normal(0,.012)+(.075*sy if (cima and k==1) else 0)-(.03*sy if k==2 else 0)
            nn=nor(np.sign(l)*np.abs(l)**np.array([1.25,1.25,.9]));c_,s_=np.cos(an_),np.sin(an_);M=np.array([[c_,0,s_],[0,1,0],[-s_,0,c_]]);cor_=np.array([1.62,2.45,2.20])*(np.array([.96,.90,.80]) if k==2 else 1)*(1 if cima else .92);C_=np.tile(cor_,(len(v),1))*np.interp(colo,[-1,-.75,.2,.8],[.80,1.0,.96,.80])[:,None]*np.interp(colo[:,None],[-.2,.8],[0,1])**0
            C_*=1-np.interp(colo,[.1,.8],[0,1])[:,None]*np.array([.02,.10,.20]);P=v@M.T+np.array([s*xm,y0+sy*al_+dy_,curva(xm)+rn.normal(0,.012)]);UM.append(dict(P=P,N=nn@M.T,T=t_,C=C_*(fundo_(P[:,2])*np.interp(k,[0,5],[1,.72]))[:,None],JA=np.full(len(P),2.+ja)));xs.append((s*xm,lg_/2,y0+dy_+sy*al_*1.42))
    # gengiva: borda em arcos, um por dente, com a ponta que entra entre eles
    xs.sort();gx=np.linspace(xs[0][0]-.1,xs[-1][0]+.1,150);b_=np.array([min(((abs(a-c)/w_)**2,g_) for c,w_,g_ in xs) for a in gx]);yb=b_[:,1]-sy*.26*np.clip(b_[:,0],0,1.1)**1.3;yb=np.convolve(np.pad(yb,2,'edge'),np.ones(5)/5,'valid');H_=np.array([0,.03,.10,.28,.55,.95]);Z_=np.array([.03,.12,.165,.15,.10,-.1]);PG=np.stack([np.repeat(gx[:,None],6,1),yb[:,None]+sy*H_,curva(np.abs(gx))[:,None]+Z_-.02],-1);nn=nor(np.cross(np.gradient(PG,axis=0),np.gradient(PG,axis=1)));nn*=np.sign(nn[...,2:]+1e-9)
    g=(np.arange(149)[:,None]*6+np.arange(5)).ravel();P=PG.reshape(-1,3);UM.append(dict(P=P,N=nn.reshape(-1,3),T=np.concatenate([np.stack([g,g+6,g+1],1),np.stack([g+1,g+6,g+7],1)]),C=np.array([1.22,.72,.76])*(fundo_(P[:,2])*np.interp(np.tile(H_,150),[0,.1,.95],[1.1,1.,.45]))[:,None],JA=np.full(len(P),2.+ja)))
arcada([.44,.335,.385,.35,.34,.48],[.50,.43,.50,.42,.39,.36],yd-.02,zd,True)
arcada([.275,.305,.345,.34,.35,.50],[.41,.41,.45,.40,.37,.34],yd+.10,zd-.23,False)
p,n,l,t_=bola(24,22);v=l*np.array([1.42,.50,2.1]);v[:,1]+=-.10*np.exp(-(l[:,0]/.16)**2)*(l[:,1]>0)+.22*l[:,2]*-1*0+.16*(1-l[:,2]**2);P=v+np.array([0,yd-.62,zd-2.45]);UM.append(dict(P=P,N=nor(l/np.array([1.42,.50,2.1])),T=t_,C=np.array([1.30,.74,.76])*(fundo_(P[:,2])*np.interp(l[:,1],[-.3,.6],[.45,1]))[:,None]*(1+.10*np.sin(P[:,0:1]*31)*np.sin(P[:,2:3]*27)),JA=np.full(len(P),2.92)))
p,n,l,t_=bola(24,22);l=l[:,[0,1,2]]*[1,1,-1];P=l*np.array([2.05,1.25,2.6])+np.array([0,yd-.1,zd-2.0]);t_=t_[(P[t_][:,:,2]<zd-.85).all(1)];UM.append(dict(P=P,N=-nor(l/np.array([2.05,1.25,2.6])),T=t_,C=np.array([.80,.36,.36])*fundo_(P[:,2])[:,None],JA=2+sm(.3,-.5,l[:,1])))
UM=junta(UM)
# ---------- camiseta: pele do tronco afastada, amaciada, cortada na linha da gola
gola=lambda P:P[:,1]-((-18.9 if ELA else -18.4)+np.clip(-P[:,2]-3,-3,20)*(.42 if ELA else .40)-(2.5 if ELA else 1.5)*np.exp(-(P[:,0]/(5.6 if ELA else 4.2))**2)*sm(-9.5,-6.5,P[:,2]))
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
MA['camisa']=leve(CA,9000)
# quanto céu cada ponto vê, com cabelo e camiseta no caminho (a folha _pele só conhece a própria cabeça)
import trimesh;from trimesh.ray.ray_pyembree import RayMeshIntersector
def rala(m,f): t=m['T'];return dict(P=m['P'],T=t[rn.random(len(t))<f])
# de cada ponto da malha leve para a base: pelo UV, que não confunde lábio com lábio nem um lado da dobra da pálpebra com o outro
LUG={(0,0):(.555,-.028,-.024),(0,2):(.555,.472,-.024),(0,1):(.40,-.005,.34),(0,3):(.40,.247,.34),(1,1):(.40,.475,.33),(1,3):(.40,-.02,.555),(1,0):(.40,.745,.425),(1,2):(.40,.815,.425),(3,0):(.40,.17,.42),(3,2):(.40,.37,.42)}
def empac(uv):
    t=np.floor(uv.mean(1)).astype(int);o=np.empty_like(uv)
    for k,(s,x,y) in LUG.items():
        m=(t==k).all(1);o[m]=(uv[m]-np.array(k))*s+np.array([x,y])
    return o.astype('f4')
_ub=empac(b['uv']).reshape(-1,2);_uv=MA['cabeca']['UV'];KU=cKDTree(_ub);_e=[KU.query(np.c_[_uv[:,0],v_],k=1)[0].mean() for v_ in(_uv[:,1],1-_uv[:,1])];UVB=np.c_[_uv[:,0],_uv[:,1] if _e[0]<_e[1] else 1-_uv[:,1]];_d,_i=KU.query(UVB,k=4);IB=F.reshape(-1)[_i];WB=1/(_d+1e-5);WB/=WB.sum(1,keepdims=True);print('erro do UV',_e,'afastamento cm',np.percentile(np.linalg.norm(Q[IB[:,0]]-MA['cabeca']['P'],axis=1),[50,99,100]))
# piscada: uma lâmina de pele guardada atrás da prega desce sobre o globo com os cílios na beira; a pele de fora não se mexe
def lamina(nu=34,nv=14):
    PR=[];PC=[];NR=[];UVs=[];T=[];k=0;hf=.44 if ELA else .27
    for (c,R),B,s in zip(OLH,BOS,(1,-1)):
        b=B[True];uu=np.linspace(b[0]-.03,b[1]+.03,nu);un=np.linspace(-1,1,nu);U=np.clip(uu,b[0],b[1]);yc=b[2](U);yb=np.minimum(B[False][2](U)-.03,yc);top=yc+hf*(1-un**6)+.02;t=np.linspace(0,1,nv)[:,None]
        y0=top+(yc+.03-top)*t;y1=top+(yb-top)*t;r0=R+np.full_like(y0,.02);r1=R+np.interp(t[:,0],[0,.18,.45,1],[.10,.20,.19,.125])[:,None]-.05*np.abs(un)**4
        z=lambda y,r:np.sqrt(np.clip(r**2-uu**2-y**2,.02,None));mk=lambda y,r:np.stack([np.broadcast_to(uu*s,y.shape),y,z(y,r)],-1).reshape(-1,3)
        p0,p1=mk(y0,r0),mk(y1,r1);PR.append(p0+c);PC.append(p1-p0);NR.append(nor(p1))
        q=Q-c;ys=(1.12,1.55) if ELA else (.85,1.25);f_=(np.abs(q[:,0])<1.2)&(q[:,1]>ys[0])&(q[:,1]<ys[1])&(q[:,2]>.8)&(N[:,2]>.2);iv=np.nonzero(f_[F].all(1))[0];vi=F[iv].ravel();uv=_ub.reshape(-1,4,2)[iv].reshape(-1,2);A=np.c_[q[vi][:,:2],q[vi][:,:2]**2,np.ones(len(vi))];M=np.linalg.lstsq(A,uv,rcond=None)[0];e=np.abs(A@M-uv).max();a_=np.broadcast_to(uu*s*.95,y0.shape).ravel();b_=np.broadcast_to(ys[1]+(ys[0]-ys[1])*t,y0.shape).ravel();w=np.c_[a_,b_,a_**2,b_**2,np.ones(len(a_))]@M;w[:,1]=w[:,1] if _e[0]<_e[1] else 1-w[:,1];UVs.append(w);print('lâmina: uv erro',e,'faces',len(iv))
        g=(np.arange(nv-1)[:,None]*nu+np.arange(nu-1)).ravel()+k;f1=np.stack([g,g+nu,g+1],1);f2=np.stack([g+1,g+nu,g+nu+1],1);t_=np.concatenate([f1,f2]);T.append(t_ if s==1 else t_[:,::-1]);k+=nu*nv
    return dict(P=np.concatenate(PR),N=np.concatenate(NR),UV=np.concatenate(UVs),T=np.concatenate(T)),np.concatenate(PC)
def pisca_cilio(P):
    o=np.zeros_like(P)
    for (c,R),B,s in zip(OLH,BOS,(1,-1)):
        q=P-c;u=np.clip(q[:,0]*s,-1.3,1.25);yc=B[True][2](u);m=(np.linalg.norm(q,axis=1)<R+1.15)*(np.abs(q[:,0])<1.5)*(q[:,1]>yc-.12)*(q[:,1]<yc+.62)*(q[:,2]>.2);yt=B[False][2](u)+.0;zt=np.sqrt(np.clip((R+.125)**2-u**2-yt**2,.02,None));o[:,1]+=np.minimum(yt-yc,0)*m;o[:,2]+=(zt-B[True][3](u)-.03)*m*(yt<yc)
    return o
NCB=len(MA['cabeca']['P']);LM,LD=lamina();cb_=MA['cabeca'];MA['cabeca']=dict(P=np.concatenate([cb_['P'],LM['P']]),N=np.concatenate([cb_['N'],LM['N']]),UV=np.concatenate([cb_['UV'],LM['UV']]),T=np.concatenate([cb_['T'],LM['T']+NCB]),PI=np.concatenate([np.zeros((NCB,3)),LD]))
if os.environ.get('SEMPALP'): MA['cabeca']=dict(cb_,PI=np.zeros((NCB,3)))
MA['pelo']['PI']=pisca_cilio(MA['pelo']['P'])
# ---------- expressões: quanto cada ponto anda, em cm. O repouso não muda; tudo é soma
EXPR=['dentro','fora_E','fora_D','franze','aperta_E','aperta_D','sorri_E','sorri_D','fecha','abre','narina','engole']
KX=cKDTree(np.c_[Q,N*.5]);from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import dijkstra
E_=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]])
# lábio de cima ou de baixo? pelo caminho na pele: as duas bordas se encostam, mas por fora ficam longe
fc_=(np.abs(X[:,0])<6)&(X[:,1]>-13)&(X[:,1]<-3)&(X[:,2]>-8);k_=fc_[E_].all(1);G_=coo_matrix((np.linalg.norm(X[E_[k_,0]]-X[E_[k_,1]],axis=1)+1e-4,(E_[k_,0],E_[k_,1])),shape=(len(X),len(X))).tocsr();G_=G_.maximum(G_.T)
LS,LI=(-6.25,-7.35) if ELA else (-6.75,-7.65)
def semente(yl): c_=np.linspace(-1.9,1.9,25);al=np.stack([c_,yl+(.45 if yl==LI else -.35)*(np.abs(c_)/2.2)**2,np.full(25,3.4)],1);f_=np.nonzero(fc_&(X[:,2]>.8))[0];return np.unique(f_[cKDTree(X[f_]*[1,1,.15]).query(al*[1,1,.15])[1]])
dS=dijkstra(G_,indices=semente(LS),min_only=True);dI=dijkstra(G_,indices=semente(LI),min_only=True);DB=np.where(np.isfinite(dS)&np.isfinite(dI),sm(-.55,.55,np.where(np.isfinite(dS),dS,0)-np.where(np.isfinite(dI),dI,0)),0)
def expr(P,Np):
    i_=IB[:,0] if len(P)==len(IB) else KX.query(np.c_[P,Np*.5])[1];r=X[i_]+(P-Q[i_]);x,y,z=r.T;ax=np.abs(x);sg=np.sign(x);fr=sm(-6.5,-2.5,z);O=[];dyb=0 if ELA else -.33
    g=lambda cx,cy,rx,ry:np.exp(-(((ax-cx)/rx)**2+((y-cy)/ry)**2))*fr
    v=lambda a_,b_,c_:np.stack([np.asarray(a_)*np.ones(len(x)),np.asarray(b_)*np.ones(len(x)),np.asarray(c_)*np.ones(len(x))],1)
    sob=lambda cx,rx:np.exp(-((ax-cx)/rx)**2)*np.where(y>1.4,np.exp(-((y-1.4)/3.0)**2),np.exp(-((y-1.4)/.62)**2))*fr          # testa sobe junto, pálpebra pouco
    meio_=lambda s_:sm(-.9,.9,x*s_)
    O.append(v(0,.42,.03)*sob(1.2,1.5)[:,None])
    for s_ in(1,-1): O.append(v(0,.46,.03)*(sob(4.2,1.7)*meio_(s_))[:,None])
    O.append((np.stack([-sg*.22,-.20*np.ones(len(x)),.10*np.ones(len(x))],1))*g(1.35,1.55,1.3,.85)[:,None]+v(0,.05,-.03)*g(0,1.7,.35,.9)[:,None])
    for s_ in(1,-1): O.append((v(0,.17,.02)*g(3.35,-.62,1.5,.45)[:,None]+v(0,.20,.10)*g(4.0,-1.9,1.7,1.0)[:,None]+v(0,-.07,0)*g(4.3,1.2,1.5,.6)[:,None])*meio_(s_)[:,None])
    cx_=2.62 if ELA else 2.98;by=-6.85 if ELA else -7.2
    for s_ in(1,-1): O.append((np.stack([sg*.42,.36*np.ones(len(x)),-.16*np.ones(len(x))],1)*g(cx_,by,1.05,.95)[:,None]+np.stack([sg*.12,.30*np.ones(len(x)),.20*np.ones(len(x))],1)*g(4.1,-3.0+dyb,1.7,1.5)[:,None]+v(0,.05,.02)*g(3.4,-.7,1.6,.5)[:,None])*meio_(s_)[:,None])
    O.append(np.stack([0*x,-.10*np.sign(y-by)*np.exp(-((y-by)/.9)**2),-.11*np.ones(len(x))],1)*g(0,by,2.7,1.0)[:,None])
    # queixo: gira para baixo em volta do côndilo; o lábio de baixo vai junto, o de cima fica
    dentro_=(ax<cx_-.1)&(z>-3)&(y>by-1.6)&(y<by+1.6);livre_=sm(by+1.6,by-1.4,y)*sm(-9.5,-5,z);ww=DB[i_];lat=sm(cx_-1.55,cx_+.15,ax);baixo=np.where(np.abs(y-by)<1.6,ww*(1-lat)+sm(by+1.2,by-1.2,y)*lat,livre_);baixo=np.where(z<-1.5,np.where(ax<2.6,np.where(np.abs(y-by)<2.5,ww,livre_),livre_),baixo);baixo*=sm(-15.5,-11.5,y+np.clip(-z-2,0,9)*.35);an=np.radians(7.);yy,zz_=y+1.6,z+7.6;O.append(np.stack([0*x,(yy*np.cos(an)-zz_*np.sin(an))-yy,(yy*np.sin(an)+zz_*np.cos(an))-zz_],1)*baixo[:,None])
    O.append(np.stack([sg*.10,.05*np.ones(len(x)),0*x],1)*g(1.6,-3.75+dyb,.65,.8)[:,None])
    O.append(v(0,.55,.05)*(np.exp(-(x/1.3)**2-((y+13.2)/1.6)**2)*sm(-9,-5,z))[:,None])
    return np.stack(O).astype('f4')
XP={};KD0=cKDTree(Q)
for n in('cabeca','pelo'):
    P0=MA[n]['P'];NV0=nor(MA[n]['N']);D_=expr(P0,N[KD0.query(P0)[1]]) if n=='pelo' else np.pad(expr(P0[:NCB],NV0[:NCB]),((0,0),(0,len(P0)-NCB),(0,0)))
    if n=='cabeca':          # a normal também muda: refeita na malha soldada, só a diferença entra
        ch_=np.round(P0*1e4).astype(np.int64);_,gi=np.unique(ch_,axis=0,return_inverse=True);gi=gi.ravel();ng_=gi.max()+1;T_=gi[MA[n]['T']]
        def nm(Pp):
            pg=np.zeros((ng_,3));pg[gi]=Pp;f_=np.cross(pg[T_[:,1]]-pg[T_[:,0]],pg[T_[:,2]]-pg[T_[:,0]]);o_=np.zeros((ng_,3))
            for a_ in range(3):
                for b_ in range(3): o_[:,a_]+=np.bincount(T_[:,b_],f_[:,a_],ng_)
            return nor(o_)[gi]
        n0_=nm(P0);sn=np.sign((n0_*NV0).sum(1).mean());DN=np.stack([(nm(P0+d_)-n0_)*sn for d_ in D_])
    else: DN=np.zeros_like(D_)
    if n=='cabeca': DN[:,NCB:]=0
    XP[n]=(D_,DN)
with open(SA+NOME+'_expr.bin','wb') as f_:
    f_.write(np.array([len(EXPR),len(MA['cabeca']['P']),len(MA['pelo']['P'])],'<i4').tobytes())
    for n in('cabeca','pelo'): f_.write(np.round(np.clip(XP[n][0]/100/2e-6,-32767,32767)).astype('<i2').tobytes());f_.write(np.round(np.clip(XP[n][1],-1,1)*127).astype('i1').tobytes())
print('expressões',len(EXPR),'maior passo %.2f cm'%np.abs(XP['cabeca'][0]).max(),os.path.getsize(SA+NOME+'_expr.bin')>>10,'KB')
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
    if n=='cabeca': MA[n]['C'][NCB:]=[1.0,0,0]
    print('céu',n,np.percentile(a,[5,50,95]).round(2))
a=ceu(MA['cabelo']['P'],nor(MA['cabelo']['N']),40,8.,.06);MA['cabelo']['C']*=(.34+.80*a)[:,None]
# ---------- GLB
J=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name=NOME,children=[],extras=dict(olhos=[(c/100).tolist() for c,R in OLH],raio=float(OLH[0][1]/100)))],meshes=[],materials=[],accessors=[],bufferViews=[],buffers=[]);BN=b''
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
    if 'C' in m: at['COLOR_0']=acc(np.clip(m['C'],0,4),'VEC3',34962)
    if 'TG' in m: at['_TG']=acc(nor(m['TG']),'VEC3',34962)
    if 'JA' in m: at['_BOCA']=acc(m['JA'],'SCALAR',34962)
    if 'OL' in m: at['_OL']=acc(m['OL'],'VEC3',34962)
    if 'PI' in m: at['_PISCA']=acc(m['PI']/100,'VEC3',34962)
    J['materials'].append(dict(name=n));J['meshes'].append(dict(name=n,primitives=[dict(attributes=at,indices=acc(T.ravel(),'SCALAR',34963,5123 if len(m['P'])<65535 else 5125),material=len(J['meshes']))]));J['nodes'].append(dict(name=n,mesh=len(J['meshes'])-1));J['nodes'][0]['children'].append(len(J['nodes'])-1);print(n,len(T),'tri')
J['buffers']=[dict(byteLength=len(BN))];js=json.dumps(J).encode();js+=b' '*(-len(js)%4);open(SA+NOME+'.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(BN))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(BN),0x4E4942)+BN);print(NOME,'total',sum(len(m['T']) for m in MA.values()),'tri',os.path.getsize(SA+NOME+'.glb')>>10,'KB')
