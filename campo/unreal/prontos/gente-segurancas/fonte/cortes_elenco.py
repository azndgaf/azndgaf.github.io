"""Cortes de cabelo fio a fio. python3 corte.py <corte> seco|umido saida.npz . Cada corte é uma receita: para onde penteia, quanto levanta, onde a tesoura passa. cm, origem no meio dos olhos."""
import numpy as np,sys
from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/jogo/campo/personagem/escultura');import zonas as Z
corte,modo,saida=sys.argv[1:4];UM=modo=='umido';n='ela' if corte in('ombro','marluce','odete') else 'ele';ELA=n=='ela';T='/home/claude/tmp/ret/'
b=np.load(T+'base_'+n+'.npz');X,Q,N=[b[k].astype(float) for k in 'XQN'];F=b['F'];rn=np.random.default_rng(91);sm=Z.sm;nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);st=lambda *a:np.stack(np.broadcast_arrays(*a),-1)
hc=X[:,1]>-15;c3=np.load(T+'corpo3_'+n+'.npz');B,BF=c3['X'],c3['F'];fn=np.cross(B[BF[:,2]]-B[BF[:,0]],B[BF[:,3]]-B[BF[:,1]]);BN=np.zeros_like(B)
for a in range(3):
    for c in range(4): BN[:,a]+=np.bincount(BF[:,c],fn[:,a],len(B))
BN=nor(BN);kb=(B[:,1]<-13)&(B[:,1]>-75);PV=np.concatenate([Q[hc],B[kb]+BN[kb]*1.1]);PN=np.concatenate([N[hc],BN[kb]]);K=cKDTree(PV)
def sup(p): s=p.shape;q=p.reshape(-1,3);d,i=K.query(q,k=4,workers=-1);w=1/(d+.03);w/=w.sum(-1,keepdims=True);nn=nor((PN[i]*w[...,None]).sum(-2));return nn.reshape(s),((q-(PV[i]*w[...,None]).sum(-2))*nn).sum(-1).reshape(s[:-1])
def fora(P,mi,v=3):
    for _ in range(v): nn,d=sup(P);P=P+nn*(np.maximum(0,mi-d)*.9)[...,None]
    return P
fc=X[F].mean(1);x,y,z=fc.T;ar=np.linalg.norm(np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]]),axis=1)/2;ore=(np.abs(Q[F].mean(1)[:,0])>5.9)&(((y+3.0)/3.75)**2+((z+8.6)/3.05)**2<1);BX=1.15 if ELA else 1.25;lin=lambda *q:Z.linha(n,*q)+BX*sm(-8.5,-5.5,q[2]);h=lin(x,y,z);couro=(h>-.5)&~ore&(z>-22)
def rui(p,f,s): r=np.random.default_rng(s);return sum(np.sin(p@r.normal(0,f,3)+r.random()*6.28) for _ in range(6))/2.45
def raizes(w,m): p=np.clip(w,0,None)*ar;i=rn.choice(len(F),m,p=p/p.sum());u,v=rn.random((2,m,1));f=F[i];mx=lambda A:A[f[:,0]]*(1-u)*(1-v)+A[f[:,1]]*u*(1-v)+A[f[:,2]]*u*v+A[f[:,3]]*(1-u)*v;return mx(Q),nor(mx(N)),mx(X)
W0=couro*np.where(z>-6,sm(-.2,1.5,h+.55*rui(fc,.8,3)+.35*rui(fc,2.4,4))**1.1+.03*(h>-.4),sm(-.4,.8,h))
def lado(XX,risc): return np.where((XX[:,0]>risc(XX[:,2]))|(XX[:,2]<-13),1.,-1.)
def grupos(R,k,sd):
    g=cKDTree(R[rn.choice(len(R),k,replace=False)]).query(R)[1];return lambda a,b,s=0:np.random.default_rng(sd+s).uniform(a,b,k)[g]
def simula(R,NN,L,KT,v,D,mi,teto,iner=.87):
    """D(p,s,v)->empurrão; mi(s,p)->distância mínima do couro; teto(s,p)->distância máxima"""
    ds=(L/(KT-1))[:,None];p=R.copy();P=[p.copy()]
    for k in range(1,KT):
        s=k*ds[:,0];v=nor(v*iner+D(p,s,v));p=p+v*ds;nn,d=sup(p);m=mi(s,p);p=p+nn*(np.maximum(0,m-d)*.7)[:,None]-nn*(np.clip(d-teto(s,p),0,.35)*.6)[:,None];vn=(v*nn).sum(1);v=nor(v-nn*(np.minimum(0,vn)*(d<m+.25))[:,None]-nn*(np.maximum(0,vn)*sm(-.1,.9,d-teto(s,p)+.5)*.45)[:,None]);P.append(p.copy())
    return np.stack(P,1)
def tesoura(P,L,yc,smin=2.):
    KT=P.shape[1];s=np.linspace(0,1,KT)[None]*L[:,None];b_=(P[...,1]<yc[:,None])&(s>smin);e=np.where(b_.any(1),b_.argmax(1),KT-1);j=np.linspace(0,1,KT)[None]*e[:,None];a=np.floor(j).astype(int).clip(0,KT-2);f=(j-a)[...,None];i=np.arange(len(P))[:,None];return P[i,a]*(1-f)+P[i,a+1]*f,L*e/(KT-1)
def onda(P,L,am,lam,fa,e0,e1_):
    t=np.linspace(0,1,P.shape[1]);s=t[None]*L[:,None];tn=nor(np.gradient(P,axis=1));e1=nor(np.cross(tn,np.array([.12,.05,1.])));e2=np.cross(tn,e1);env=sm(e0,e1_,s);ir=.22*np.sin(s*.17+fa[:,None]*1.7);f=2*np.pi*s/lam[:,None]+fa[:,None]+ir*1.5;return P+(e1*(am[:,None]*env*(1+ir)*np.sin(f))[...,None]+e2*(am[:,None]*env*.66*np.cos(f*1.02+.7))[...,None])
def fios(GP,GR,L,ld,w,M,junta,gz,r0,tomb,nome='cabelo',per_=4.,mistura=.40,solto=900,risc=None,frizz=1.):
    """guias viram fio: mistura das duas vizinhas do mesmo lado, juntando em mecha"""
    KT=GP.shape[1];t=np.linspace(0,1,KT);R,NN,XX=raizes(w,M);l2=np.zeros(M) if risc is None else lado(XX,risc);dd,ii=cKDTree(np.c_[GR,ld*4]).query(np.c_[R,l2*4],k=2);i=ii[:,0];mz=(rn.random(M)*mistura*2*dd[:,0]/(dd.sum(1)+1e-6)*(.35 if UM else 1.))[:,None,None];cx=rn.uniform(.80,1.03,M);jj=np.clip(t[None]*cx[:,None],0,1)*(KT-1);a=np.floor(jj).astype(int).clip(0,KT-2);fq=(jj-a)[...,None];pega=lambda q:GP[q[:,None],a]*(1-fq)+GP[q[:,None],a+1]*fq;C1,C2=pega(i),pega(ii[:,1]);pr=(np.linalg.norm(C1-C2,axis=2).max(1)<per_)[:,None,None];C=C1*(1-mz*pr)+C2*mz*pr;R0=GR[i]*(1-mz[:,0]*pr[:,0])+GR[ii[:,1]]*mz[:,0]*pr[:,0]
    s=t[None]*(L[i]*cx)[:,None];ju=1-junta[0]*sm(junta[1],junta[2],s)*rn.uniform(.75,1.08,M)[:,None];tn=nor(np.gradient(C,axis=1));e1=nor(np.cross(tn,np.array([.1,.2,1.])));e2=np.cross(tn,e1);an=rn.uniform(0,6.28,M)[:,None]+s*.08;ra=np.sqrt(rn.random(M))[:,None]*(.05+gz*sm(1.,junta[2],s)-gz*(.95 if UM else .62)*sm(.55,1.,t)[None]).clip(.012)
    P=C+(R-R0)[:,None]*ju[...,None]+(e1*(np.cos(an)*ra)[...,None]+e2*(np.sin(an)*ra)[...,None])+np.cumsum(rn.normal(0,(.0042 if UM else .0075)*frizz,(M,KT,3)),1)*sm(.05,.5,t)[None,:,None];pi=np.minimum(.03+2.*t[None],.15)*np.ones((M,1));P[:,0]=R-NN*.04;P=fora(P,pi);P[:,0]=R-NN*.04;hh=lin(*XX.T)
    tom=tomb*(1+.13*rui(R,1.2,31)+rn.normal(0,.13,M)+.18*(rn.random(M)<.07));o={nome+'_P':P,nome+'_r0':r0*(.42+.58*sm(-.2,1.2,hh)),nome+'_r1':np.full(M,.0016),nome+'_tom':tom}
    if solto:
        m=solto//(4 if UM else 1);j=rn.choice(M,m,replace=False);S=P[j]+np.cumsum(np.cumsum(rn.normal(0,.0055,(m,KT,3)),1),1)*sm(0,.4,t)[None,:,None]+sup(P[j])[0]*(rn.uniform(.05,.8,m)[:,None]*np.sin(np.pi*t*.8)[None])[...,None];o['S']=fora(S,.04)
    return o
def borda(m,Lm,dr,tomb,forca=1.):
    """fio novo e fino da linha do cabelo"""
    w=couro*np.exp(-((h-.30)/.60)**2)*(z>-13)*(.45+np.clip(rui(fc,1.3,14),0,1));R,NN,XX=raizes(w,m);v=nor(NN*rn.uniform(.10,.45,m)[:,None]+dr(XX)*.8+rn.normal(0,.33,(m,3)));L=rn.uniform(.4,Lm,m)*(.45+.55*sm(-.4,1.,lin(*XX.T)));p=R.copy();C=[R-NN*.03];cv=rn.normal(0,.12,(m,3))
    for k in range(1,KTc): v=nor(v+cv*.22+np.array([0,-.020,0]));p=p+v*(L/(KTc-1))[:,None];C.append(p.copy())
    return fora(np.stack(C,1),.03)
def curtos(w,M,Lf,Df,ra,tomb,lev=.8,des=.16,nome='curto',K_=6):
    """fio curto direto do couro: comprimento e direção por lugar"""
    R,NN,XX=raizes(w,M);L=Lf(XX)*rn.uniform(.82,1.12,M);d=Df(XX);d=nor(d-NN*(d*NN).sum(1,keepdims=True));v=nor(NN*(lev if np.isscalar(lev) else lev(XX)[:,None])+d+rn.normal(0,des,(M,3)));p=R.copy();C=[R-NN*.03]
    for k in range(1,K_): v=nor(v+d*.10+np.array([0,-.012,0]));p=p+v*(L/(K_-1))[:,None];C.append(p.copy())
    return {nome+'_P':fora(np.stack(C,1),.012,1),nome+'_r0':ra*(.55+.45*sm(-.2,1.1,lin(*XX.T))),nome+'_r1':np.full(M,ra*.55),nome+'_tom':tomb*(1+rn.normal(0,.15,M))}
KTc=10
TINTA=None      # (cor escura, cor clara, parte clara por lugar)
def fecha(o,bd=None,tomb=1.):
    S=o.pop('S',None);L=[]
    if S is not None: k=S.shape[1];j=np.round(np.linspace(0,k-1,24)).astype(int);L.append((S[:,j],.0024,.0007))
    if bd is not None: j=np.linspace(0,KTc-1,24);a=np.floor(j).astype(int).clip(0,KTc-2);f=(j-a)[None,:,None];L.append((bd[:,a]*(1-f)+bd[:,a+1]*f,.0016,.0007))
    if L: o.update(solto_P=np.concatenate([a[0] for a in L]),solto_r0=np.concatenate([np.full(len(a[0]),a[1]) for a in L]),solto_r1=np.concatenate([np.full(len(a[0]),a[2]) for a in L]),solto_tom=np.full(sum(len(a[0]) for a in L),1.1*tomb))
    if TINTA:
        for k in [k[:-2] for k in o if k.endswith('_P')]:
            R=np.asarray(o[k+'_P'])[:,0];m=len(R);es,cl,fr=TINTA;q=rn.random(m)<np.clip(fr(R)+.10*rui(R,.5,71),0,1);c=np.array(es)[None]*(1+rn.normal(0,.18,m)+.12*rui(R,1.2,31)).clip(.4,2)[:,None];c[q]=np.array(cl)[None]*rn.uniform(.65,1.15,q.sum())[:,None];o[k+'_cor']=c;o[k+'_tom']=np.ones(m)
    for k in [k for k in o if k.endswith('_P')]: _,d=sup(o[k][:,2:]);print(corte,modo,k[:-2],len(o[k]),'fios | dentro %.2f %%'%((d<-.03).mean()*100))
    np.savez(saida,**{k:np.asarray(v,'f4') for k,v in o.items()})

# ============ receitas
def ombro():      # DELA 3: ombro, onda solta, franja de lado, cheio na raiz
    KT=46;G=1300;TB=.50;risca=lambda z_:-3.3-.10*(z_+2)+.18*np.sin(z_*1.1);risca2=lambda z_:np.where(z_>-13,risca(np.maximum(z_,-13)),-2.2);w=W0*(1+.7*np.exp(-((x-risca2(z))/1.)**2)*(y>3))*(1+.6*sm(-12,-15,z)*sm(3,6,y))*(1-.40*np.exp(-((x-risca2(z))/.05)**2)*sm(-11,-7,z)*(y>4))
    R,NN,XX=raizes(w,G);fb=sm(-13.5,-9,XX[:,2]);ld=lado(XX,risca2);dr=np.abs(XX[:,0]-risca2(XX[:,2]))+4*(1-fb);rg=grupos(R,170,500);fr=sm(-9,-3,XX[:,2]);up=sm(2.5,6.,XX[:,1])
    fj=(ld>0)*sm(-9.5,-5.5,XX[:,2])*sm(3.2,5.2,XX[:,1])*sm(6.4,4.6,XX[:,0])      # franja: varre a testa da risca até a têmpora esquerda
    vol=(.25+1.30*up*(.10+.90*sm(.0,3.8,dr)))*(.55+.75*rn.random(G))*(.55 if UM else 1.);v=nor(NN*(.75 if not UM else .45)*(.5+.8*up)[:,None]+st(ld*(.40+.50*fr)*fb,.10*up-.3*(1-up),-.10+.62*fj)+rn.normal(0,.06,(G,3)))
    ab_=(rn.random(G)*.55+.45*rg(0,1,11))**1.15;cam=rg(0,1,3);yc=-17.2+1.5*sm(-6,-12,XX[:,2])+rg(-1.6,1.4,4)+rn.normal(0,.5,G);yc=np.where(cam<.20,rg(-11.5,-4.5,5)+rn.normal(0,.5,G),yc);L=np.clip(XX[:,1]-yc+5.+6.5*fj+2.5*up,8,46);sai=rg(-1,1,6);vt=st(rui(R,.35,5),0*ld,rui(R,.35,6))*.030
    def D(p,s,v):
        px=p[:,0]*ld;pas=fj*sm(7.0,5.2,p[:,0])*sm(-3.,.5,p[:,1]);g=st(0*s,-.15-.17*sm(2,8,s),0*s)
        yt=np.interp(p[:,0],[-3.5,-1,1.5,4,5.6,7],[6.2,3.1,1.5,.6,-.3,-2.4])+3.4*ab_*sm(7.5,2,p[:,0]);g[:,0]+=(.14+.18*sm(-3,1.5,p[:,0]))*pas+ld*fb*.22*sm(6.9,5.0,px)*sm(-12.5,-8,p[:,1])*sm(7,3,p[:,1])*(p[:,2]>-9)*(1-pas);g[:,1]+=pas*(-g[:,1]+np.clip((yt-p[:,1])*.13,-.36,.30));g[:,2]+=pas*(.19*sm(2.8,-1.5,p[:,2])-.10*sm(3.5,6,p[:,0]))-.05*(1-pas)*sm(7,3,p[:,1])*(p[:,2]>-4)
        om=sm(-11,-15.5,p[:,1]);g[:,0]+=ld*om*.05*(sai+.35);g[:,2]+=om*sai*.05;nn,_=sup(p);return g+vt+nn*(om*.08*np.maximum(sai,-.2))[:,None]
    mi=lambda s,p:np.maximum(vol*sm(0,2.6,s)*(1-.35*sm(6,14,s)),fj*.55*sm(1,4,s)*(p[:,1]>-2))+.04+.5*sm(-13,-17,p[:,1])*rg(.2,1,7);te=lambda s,p:vol*1.15+.9+1.6*sm(3,-6,p[:,1])+6*sm(-7,-11,p[:,1])
    P=simula(R,NN,L,KT,v,D,mi,te,.86);P,L=tesoura(P,L,yc,5.);am=rg(.70,1.35,8)*(.85 if UM else 1.);P=onda(P,L,am,rg(8.5,12.5,9)+rn.normal(0,.3,G),rg(0,6.28,10)+rn.normal(0,.18,G),(6.+6*fj)[:,None],(15.+6*fj)[:,None]);P=fora(P,.05*np.ones((G,KT))*sm(0,.05,np.linspace(0,1,KT))[None])
    o=fios(P,R,L,ld,w,44000,(.86,1.,10.) if UM else (.66,2.,13.),.17 if UM else .27,.0037,TB,risc=risca2,per_=4.5,solto=1300);l_=lambda XX:np.where(XX[:,0]>risca2(XX[:,2]),1.,-1.);fecha(o,borda(4200,2.6,lambda XX:st(l_(XX),.25,-.35),TB),TB)
def meio():       # DELE 1: risca quase no meio, cortina até a maçã, nuca comprida virando para fora
    KT=36;G=1300;TB=2.0;risca=lambda z_:1.1+.25*np.sin(z_*.7)+.05*(z_+4);w=W0*(1+.9*np.exp(-((x-risca(z))/1.)**2)*(y>3))*(1-.35*np.exp(-((x-risca(z))/.05)**2)*sm(-11,-7,z)*(y>4))
    R,NN,XX=raizes(w,G);fb=sm(-14.5,-10.5,XX[:,2]);ld=lado(XX,risca);dr=np.abs(XX[:,0]-risca(XX[:,2]))+4*(1-fb);rg=grupos(R,170,900);fr=sm(-9,-3,XX[:,2]);up=sm(2.5,6.,XX[:,1]);tz=sm(-9,-15,XX[:,2]);co=fr*up
    vol=(.20+1.45*up*(.10+.90*sm(0,3.4,dr)))*(.55+.75*rn.random(G))*(.55 if UM else 1.);v=nor(NN*(.85 if not UM else .5)*(.4+.9*up)[:,None]+st(ld*(.35+.45*fr)*fb,.15*up-.35*(1-up),.05+.50*co-.25*tz-.55*(1-co)*(1-tz))+rn.normal(0,.06,(G,3)))
    ab_=(rn.random(G)*.5+.5*rg(0,1,12));yf=np.where(ld<0,rg(-3.4,.6,3),rg(-4.4,-.6,3));yc=yf*(1-tz)+rg(-12.4,-9.3,4)*tz-3.6*sm(-4,-10,XX[:,2])*(1-tz)+rn.normal(0,.45,G);cam=rg(0,1,5)<.36;yc=np.where(cam,yc*rg(.35,.75,13)+.8,yc);yc=np.minimum(np.maximum(yc,-11.5),XX[:,1]-1.6);L=np.clip(XX[:,1]-yc+3.5+5*co+2*up,3,34);sai=rg(-.1,1.25,6);vt=st(rui(R,.35,5),0*ld,rui(R,.35,6))*.028
    def D(p,s,v):
        px=p[:,0]*ld;ab=co*sm(6.6,4.8,px)*sm(-4,1.5,p[:,1]);g=st(0*s,-.13-.14*sm(1.5,7,s),0*s);g[:,0]+=ld*(.30*ab+.12*sm(7.6,6.6,px)*sm(-8,-3,p[:,1])*sm(6,2,p[:,1])*(p[:,2]>-12));dir_=(ld<0)*co*sm(6.4,5.,px)*sm(-3,0,p[:,1]);yt=np.interp(px,[-1.1,.8,2.5,4,5.5,6.5],[7.,5.3,3.8,2.2,.4,-1.5])+3.4*ab_*sm(6.8,2,px);g[:,1]+=.08*ab*sm(6,2,s)*(ld>0)+dir_*(-g[:,1]+np.clip((yt-p[:,1])*.13,-.34,.25));g[:,2]+=.12*dir_*sm(3,-1.5,p[:,2]);tr=sm(5.2,7.2,px)*sm(5.5,1,p[:,1])*sm(-13,-8,p[:,2])*(ld*0+1);g[:,2]-=(.17*(1-dir_)*np.where((ld<0)&(co>.4),.35,1.))*tr;g[:,2]+=.02*ab-.10*(1-co)*sm(5,1,p[:,1])*(p[:,2]>-11)-.05*co*sm(1,-2,p[:,1])
        nn,_=sup(p);pt=sm(yc+4.2,yc+.4,p[:,1]);return g+vt+nn*(pt*.30*sai)[:,None]+st(tz*np.sign(p[:,0])*.07*pt*sm(1,3,np.abs(p[:,0])),.10*pt*np.maximum(sai,0),-.05*pt)
    mi=lambda s,p:vol*sm(0,2.4,s)*(1-.35*sm(5,12,s))+.04;te=lambda s,p:vol*1.15+.8+1.3*sm(3,-3,p[:,1])+4*sm(-6,-10,p[:,1])
    P=simula(R,NN,L,KT,v,D,mi,te,.86);P,L=tesoura(P,L,yc,2.);P=onda(P,L,rg(.18,.60,8)*(.85 if UM else 1.),rg(9,14,9),rg(0,6.28,10)+rn.normal(0,.2,G),3.,10.);P=fora(P,.05*np.ones((G,KT))*sm(0,.05,np.linspace(0,1,KT))[None])
    o=fios(P,R,L,ld,w,47000,(.82,.6,7.) if UM else (.56,1.2,9.),.15 if UM else .27,.0042,TB,risc=risca,per_=3.6,solto=1000);l_=lambda XX:np.where(XX[:,0]>risca(XX[:,2]),1.,-1.);fecha(o,borda(3600,2.2,lambda XX:st(l_(XX),.3,-.3),TB),TB)
CR=np.array([1.0,8.2,-13.5])      # redemoinho
def rod(XX,giro=.55):
    """direção do fio curto: sai do redemoinho, girando"""
    d=XX-CR;q=np.linalg.norm(d,axis=1,keepdims=True);g=np.cross(nor(XX-[0,0,-7.5]),nor(d))*np.exp(-(q/3.5)**2)*2.2*giro;return nor(nor(d)+g+np.array([0,-.25,0])*sm(5,1,XX[:,1:2]))
alt=lambda XX:XX[...,1]+1.3*sm(-9,-15,XX[...,2])
def raspado():    # máquina dois em cima, degradê até a pele
    TB=1.9;fcX=fc;w=couro*sm(-.05,.35,h+.10*rui(fc,3.,4))*(1-sm(4.6,-5.2,alt(fcX)+.25*rui(fc,1.2,5))**.85)*(.90+.10*rui(fc,1.5,6))
    Lf=lambda XX:.035+.10*sm(-2.,3.,alt(XX))+.66*sm(2.4,7.2,alt(XX));o=curtos(w,88000,Lf,rod,.0040,TB,lev=.62,des=.17,K_=5);fecha(o)
def lados(w,M,Lf,TB,Df=None,lev=.40): return curtos(w,M,Lf,Df or (lambda XX:nor(st(0*XX[:,0],-1.,-.55*sm(-15,-10,XX[:,2])))),.0040,TB,lev=lev,des=.13,K_=6)
def lateral():    # social de lado: risca aberta, topo penteado, lado baixo
    KT=26;G=900;TB=1.7;risca=lambda z_:4.1+.10*np.sin(z_*.8)-.35*sm(-9,-14,z_);tpf=lambda XX:sm(3.6,5.6,alt(XX)+.0)*(XX[:,0]<risca(XX[:,2]))*sm(-17.6,-15.5,XX[:,2]);tp=tpf(fc);fech=1-np.exp(-((x-risca(z))/.085)**2)*sm(-12.5,-9,z)*(y>3)
    R,NN,XX=raizes(W0*tp*fech,G);rg=grupos(R,120,300);fr=sm(-8,-2,XX[:,2]);tz=sm(-9,-14,XX[:,2]);dx=np.clip(risca(XX[:,2])-XX[:,0],0,12);L=np.maximum(9.4+1.0*fr-3.4*tz-.62*dx,2.6)*rg(.95,1.05,1)+rn.normal(0,.25,G);vol=(.35+1.15*fr*sm(0,3,dx)+.45*sm(0,4,dx))*(1-.6*tz)*(.80+.18*rn.random(G))*(.5 if UM else 1.);d0=nor(st(-1.*(1-.75*tz),.10-.6*tz,-.50-.2*tz-.15*fr));v=nor(NN*(.35+.30*fr)[:,None]+d0+st(0*fr,.85*fr*sm(0,2.5,dx),-.35*fr))
    D=lambda p,s,v:d0*.10+st(0*s,-.035-.10*sm(4,8,s),-.05*sm(2,5,s))+st(rui(p,.3,4),0*s,rui(p,.3,5))*.004;P=simula(R,NN,L,KT,v,D,lambda s,p:vol*sm(0,2.4,s)*(1-.75*sm(5,10,s))+.03,lambda s,p:vol+.35,.86)
    o=fios(P,R,L,np.zeros(G),W0*tp*fech,34000,(.62,1.,6.),.13 if UM else .15,.0042,TB,per_=2.2,mistura=.35,solto=260,frizz=.45);wl=W0*(1-tp)*fech*(1-.88*sm(.5,-4.8,alt(fc)));o.update(lados(wl,34000,lambda XX:.08+.40*sm(-4.,1,alt(XX))+1.35*sm(0,5.5,alt(XX)),TB));fecha(o,borda(1500,1.2,lambda XX:st(-.6+0*XX[:,0],.2,-.7),TB),TB)
def preso():      # comprido, puxado para trás com a mão, preso no meio da nuca, mechas soltas na frente
    KT=54;G=1100;TB=1.8;cost=sm(1.8,.2,y)*(z>-9);w=W0*(1-cost);R,NN,XX=raizes(w,G);rg=grupos(R,150,400);C=np.array([0,0.5,-7.5]);A=np.array([0,1.2,-19.0]);a=R-C;ra=np.linalg.norm(a,axis=1);b_=A-C;rb=np.linalg.norm(b_);ua=a/ra[:,None];ub=b_/rb;om=np.arccos(np.clip(ua@ub,-1,1));K1=34;u=np.linspace(0,1,K1);uu=u[None]**.95
    Pc=(np.sin((1-uu)*om[:,None])[...,None]*ua[:,None]+np.sin(uu*om[:,None])[...,None]*ub)/np.sin(om+1e-6)[:,None,None]*(ra[:,None]*(1-uu)+rb*uu)[...,None]+C;up=sm(3,8,XX[:,1]);al=(.16+1.05*up*(.45+.55*rn.random(G))+rg(0,.40,1)*sm(-1,3,XX[:,1]))*(.55 if UM else 1.);cl_=al[:,None]*np.sin(np.pi*np.clip(uu*1.02,0,1))**.7+.03;Pc=fora(Pc,cl_,4);of=nor(st(ua[:,0],ua[:,1],0*ra))*(np.sqrt(rn.random(G))*.62)[:,None];f_=sm(.72,1.,u)[None,:,None];Pc=Pc*(1-f_)+(A+of[:,None])*f_
    for _ in range(3): Pc[:,1:-1]=(Pc[:,:-2]+2*Pc[:,1:-1]+Pc[:,2:])/4
    Pc=fora(Pc,np.minimum(cl_,.05)*sm(0,.06,u)[None],2);
    for _ in range(12):      # quem cruzaria a orelha passa por cima ou por trás dela
        q=1-((Pc[...,2]+8.6)/3.5)**2;yo=-3.0+4.3*np.sqrt(np.clip(q,0,1))+.15;den=(q>0)&(np.abs(Pc[...,0])>5.2)&(Pc[...,1]<yo)&(R[:,1]>-2.5)[:,None];Pc[...,1]=np.where(den,Pc[...,1]*.5+yo*.5,Pc[...,1]);Pc[:,1:-1]=(Pc[:,:-2]+4*Pc[:,1:-1]+Pc[:,2:])/6
    Pc=fora(Pc,np.minimum(cl_,.12)*sm(0,.06,u)[None],2);Pc[:,0]=R;K2=KT-K1;Lr=rn.normal(17,2.2,G)-3*rn.random(G);p=Pc[:,-1].copy();v=nor(np.array([0,-.12,-1.])+of*.35+rn.normal(0,.05,(G,3)));T_=[]
    for k in range(K2): ds=Lr/K2;v=nor(v*.80+st(0*ds,-.24,0*ds)+of*.045+st(0*ds,0*ds,-.02));p=p+v*ds[:,None];nn,d=sup(p);p=p+nn*np.maximum(0,.55-d)[:,None];T_.append(p.copy())
    T_=np.stack(T_,1);L=np.linalg.norm(np.diff(np.concatenate([Pc,T_],1),axis=1),axis=2).sum(1);tt=np.linspace(0,1,K2);T_=T_+(rg(.10,.42,6)[:,None]*sm(.15,.6,tt))[...,None]*np.stack([np.sin(tt*Lr[:,None]/9*6.28+rg(0,6.28,7)[:,None]),0*tt+0*Lr[:,None],.7*np.cos(tt*Lr[:,None]/9*6.28+rg(0,6.28,7)[:,None])],-1);P=np.concatenate([Pc,T_],1)
    o=fios(P,R,L,np.where(XX[:,0]>0,1.,-1.),w,40000,(.80,3.,16.) if not UM else (.90,2.,10.),.14 if UM else .20,.0040,TB,per_=2.4,mistura=.45,solto=0,risc=lambda z_:0*z_,frizz=.55)
    # junta no elástico: todo fio passa por dentro do anel
    q=o['cabelo_P'];o.update(curtos(W0*cost,3500,lambda XX:.25+.9*sm(-3,1.5,XX[:,1]),lambda XX:nor(st(0*XX[:,0],-1.,-.6)),.0038,TB,lev=.3,des=.15,K_=6));zz=np.linalg.norm(q-A,axis=2);ap=np.exp(-(zz/1.5)**2)[...,None];eix=q.copy();eix[...,0]=0;eix[...,1]=np.where(True,A[1]-.10*np.maximum(0,A[2]-q[...,2]),0);rr=q-eix;rr[...,2]=0;m_=np.linalg.norm(rr,axis=2,keepdims=True);o['cabelo_P']=q-rr*ap*np.clip(1-.62/(m_+1e-6),0,1)
    mE=1500;th=rn.uniform(0,6.28,mE);ph=rn.uniform(0,6.28,mE);t9=np.linspace(0,1,24)[None];an=th[:,None]+t9*7;r_=.74+.13*np.cos(ph)[:,None];E=np.stack([r_*np.cos(an),A[1]+r_*np.sin(an),A[2]-.02+.20*np.sin(ph)[:,None]+0*an],-1)
    # mechas soltas na testa e na têmpora
    G2=46;wf=W0*np.exp(-((h-.9)/.8)**2)*(z>-6)*(np.exp(-((x+2.6)/.7)**2)+np.exp(-((x-3.9)/.6)**2)+.7*np.exp(-((x-6.3)/.7)**2)*(y<5.5)+.6*np.exp(-((x+6.4)/.6)**2)*(y<5));R2,N2,X2=raizes(wf,G2);sd=np.sign(X2[:,0]);L2=rn.uniform(9,14,G2);v2=nor(N2*.5+st(sd*.35,.25,.55));P2=simula(R2,N2,L2,KT,v2,lambda p,s,v:st(sd*(.13*sm(6.4,4.6,np.abs(p[:,0]))-.10*sm(-1,-5,p[:,1])),-.12-.10*sm(1,5,s),.03*sm(4,1,s)),lambda s,p:.5*sm(.5,3,s)+.03,lambda s,p:1.6+0*s,.88);P2=onda(P2,L2,rn.uniform(.2,.5,G2),rn.uniform(8,12,G2),rn.uniform(0,6.28,G2),2.,8.);o2=fios(P2,R2,L2,sd,wf,1300,(.75,1.,8.),.16,.0036,TB,per_=1.5,solto=0,risc=lambda z_:0*z_,frizz=1.3)
    S=np.concatenate([o2['cabelo_P'][:,np.round(np.linspace(0,KT-1,24)).astype(int)],E]);bd=borda(3400,2.4,lambda XX:st(np.sign(XX[:,0])*.35,.25,-.7),TB);m0=len(o2['cabelo_P']);fecha(o,bd,TB);z_=dict(np.load(saida));nb=len(bd);z_['solto_P']=np.concatenate([z_['solto_P'],S]);z_['solto_r0']=np.r_[z_['solto_r0'],np.full(m0,.0036),np.full(mE,.022)];z_['solto_r1']=np.r_[z_['solto_r1'],np.full(m0,.0014),np.full(mE,.022)];z_['solto_tom']=np.r_[z_['solto_tom'],np.full(m0,TB),np.full(mE,.35)];np.savez(saida,**{k:np.asarray(v,'f4') for k,v in z_.items()})
def cacheado():   # cacho fechado, cheio em cima, lado mais baixo
    KT=62;G=1500;TB=1.35;w=W0*(1-.55*sm(-1.5,-5,alt(fc)));R,NN,XX=raizes(w*(1+.25*sm(4,7,y)),G);tp=sm(1.,6.5,alt(XX));fr=sm(-7,-1.5,XX[:,2]);L=(1.5+1.6*sm(-4,1,alt(XX))+5.6*tp+.2*fr*tp-1.3*sm(-11,-16,XX[:,2])*tp)*rn.uniform(.80,1.12,G);v=nor(NN*1.+st(np.sign(XX[:,0])*.10,.18*tp-.4*(1-tp)+.55*fr*tp,-.45*fr)+rn.normal(0,.22,(G,3)));qd=rn.uniform(.05,.13,G)
    P=simula(R,NN,L,KT,v,lambda p,s,v:st(0*s,-qd*(.4+.6*sm(1,5,s)),.02*fr)+st(rui(p,.6,4),rui(p,.6,5),rui(p,.6,6))*.03,lambda s,p:.10*sm(0,.5,s),lambda s,p:9.+0*s,.90);rc=rn.uniform(.36,.60,G)*(.6+.4*tp)*(.85 if UM else 1.);pt=rn.uniform(1.45,2.1,G)*(.62+.38*tp)
    t=np.linspace(0,1,KT);s=t[None]*L[:,None];tn=nor(np.gradient(P,axis=1));e1=nor(np.cross(tn,np.array([.3,.1,1.])));e2=np.cross(tn,e1);env=sm(0,1.1,s)*(1-.25*sm(.8,1,t)[None]);f=2*np.pi*s/pt[:,None]*rn.choice([-1,1],G)[:,None]+rn.uniform(0,6.28,G)[:,None];P=P+(e1*(rc[:,None]*env*np.cos(f))[...,None]+e2*(rc[:,None]*env*np.sin(f))[...,None]);P=fora(P,.03*sm(0,.05,t)[None]*np.ones((G,1)))
    o=fios(P,R,L*1.7,np.zeros(G),w,34000,(.95,.2,1.2),.075,.0044,TB,per_=.01,mistura=0.,solto=900,frizz=.6);wl=W0*(.25+sm(0,-4,alt(fc)));o.update(curtos(wl,14000,lambda XX:.30+1.0*sm(-4,1,alt(XX)),lambda XX:rod(XX)+rn.normal(0,.5,XX.shape),.0036,TB,lev=.7,des=.4,K_=6));fecha(o,borda(1500,1.0,lambda XX:st(0*XX[:,0],.2,-.3),TB),TB)
def moicano():    # moicano baixo: faixa de quatro dedos em pé, lado na máquina
    KT=18;G=620;TB=1.7;lg=lambda y_,z_:2.75-.9*sm(-9,-17,z_)-.5*sm(2,-6,y_)*(z_<-10);fx=lambda XX:sm(1.12,.86,np.abs(XX[:,0]+.12*np.sin(XX[:,2]*1.3))/lg(XX[:,1],XX[:,2]))*(XX[:,1]>(-7));tp=fx(fc)*sm(-4.5,.5,alt(fc));w=W0*tp
    R,NN,XX=raizes(w,G);rg=grupos(R,150,700);tz=sm(-8,-17,XX[:,2]);fr=sm(-6,-1.5,XX[:,2]);bx=sm(4,-6,XX[:,1])*(XX[:,2]<-10);L=(4.1+.7*fr-1.3*tz-1.4*bx)*(1-.22*(np.abs(XX[:,0])/2.8)**2)*rg(.86,1.12,1)*(1-.90*sm(4.5,-3.,XX[:,1])*(XX[:,2]<-10));v=nor(NN*(1.25 if not UM else .8)+st(-XX[:,0]*.13+rg(-.12,.12,2),.25-.2*bx,rg(-.24,.10,3)-.25*(1-tz)-.30*fr)+rn.normal(0,.07,(G,3)));cv=st(rg(-1,1,4),0*L,rg(-1.2,.6,5))*.035
    P=simula(R,NN,L,KT,v,lambda p,s,v:cv+st(0*s,-.018-.02*sm(2,4,s)*(2 if UM else 1),-.03*(1-tz)),lambda s,p:.03*sm(0,.5,s),lambda s,p:9+0*s,.93);o=fios(P,R,L,np.zeros(G),w,19000,(.62,.5,3.6) if not UM else (.85,.3,3.),.07 if UM else .11,.0044,TB,per_=1.6,mistura=.5,solto=260,frizz=1.)
    wl=couro*sm(-.05,.35,h+.10*rui(fc,3.,4))*(1-tp)*(1-sm(4.4,-5.0,alt(fc)+.25*rui(fc,1.2,5))**.8);q_=lambda XX:np.abs(XX[:,0])/lg(XX[:,1],XX[:,2]);o.update(curtos(wl,66000,lambda XX:.045+.16*sm(-2.5,3,alt(XX))+.75*sm(1.9,1.05,q_(XX))*sm(0,4,alt(XX)),rod,.0040,TB,lev=.62,des=.17,K_=5));fecha(o)
def tufo(TB,L0,Lf,dirf,vol,M,junta,gz,w=None,G=800,KT=22,solto=300,r0=.0042,frizz=.8,per=2.4,mist=.45):
    """cabelo curto penteado: guia segue dirf, com altura vol"""
    w=W0 if w is None else w;R,NN,XX=raizes(w,G);rg=grupos(R,130,300);L=Lf(XX)*rg(1-L0,1+L0,1)+rn.normal(0,.12,G);L=L.clip(.25);d0=nor(dirf(XX)+rg(-.16,.16,2)[:,None]*np.array([1.,.2,.3]));vo=vol(XX)*(.6+.6*rn.random(G))*(.5 if UM else 1.);v=nor(NN*(.35+.5*np.minimum(vo,1.2))[:,None]+d0)
    P=simula(R,NN,L,KT,v,lambda p,s,v:d0*.09+st(0*s,-.03-.05*sm(3,7,s),0*s)+st(rui(p,.4,4),0*s,rui(p,.4,5))*.010,lambda s,p:vo*sm(0,1.6,s)*(1-.6*sm(4,8,s))+.03,lambda s,p:vo+.35,.87);return fios(P,R,L,np.zeros(G),w,M,junta,gz,r0,TB,per_=per,mistura=mist,solto=solto,frizz=frizz)
def nelson():     # 63: entrada funda, coroa rala, penteado para trás com a mão, lado mais cheio, grisalho
    global TINTA;TINTA=((.030,.024,.020),(.45,.45,.44),lambda R:.50+.16*sm(3,-3,R[:,1])+.10*sm(-6,-1,R[:,2]))
    ent=1.0+2.6*np.exp(-((np.abs(x)-4.9)/2.1)**2)+1.0*np.exp(-(x/2.)**2)*.6;w=W0*np.where(z>-7.5,sm(-.1,1.7,h-ent),1.)*(1-.80*np.exp(-(x/4.2)**2-((z+12.2)/3.8)**2)*sm(4,7,y))*(1-.38*sm(5.5,8,y));lat=lambda XX:sm(4.,7.2,XX[:,1])
    o=tufo(1.,.10,lambda XX:2.6+4.0*lat(XX)-1.2*sm(-3,-7,XX[:,1]),lambda XX:st(np.sign(XX[:,0])*.22*(1-lat(XX)),.12*lat(XX)-.55*(1-lat(XX)),-1.+.35*(1-lat(XX))-.0*XX[:,0]),lambda XX:.22+.30*lat(XX)*sm(-14,-6,XX[:,2])+.25*(1-lat(XX))*sm(-4,2,XX[:,1]),33000,(.60,.8,5.),.17,w=w*(1-.5*sm(-3,-7,alt(fc))),solto=700,r0=.0040,frizz=1.1);wl=W0*sm(3.,-6.,alt(fc))*(1-.6*sm(-3,-7,alt(fc)));o.update(curtos(wl,8000,lambda XX:.5+1.1*sm(-7,-1,XX[:,1]),lambda XX:nor(st(0*XX[:,0],-1.,-.5)),.0036,1.,lev=.16,des=.22,K_=6));fecha(o)
def gilson():     # 57: social curto bem cuidado, risca de lado só insinuada
    global TINTA;TINTA=((.0075,.0055,.0045),(.36,.35,.33),lambda R:.24+.46*sm(3.5,-2,R[:,1]))
    t_=lambda XX:sm(3.2,6.4,alt(XX));w=W0*np.where(z>-7.5,sm(-.1,1.4,h-.5-1.1*np.exp(-((np.abs(x)-4.9)/2.)**2)),1.)*(1-.8*sm(0,-5,alt(fc)))
    o=tufo(1.,.07,lambda XX:.9+2.7*t_(XX),lambda XX:st(-.75*t_(XX),.10*t_(XX)-.7*(1-t_(XX)),-.35-.15*t_(XX)),lambda XX:.12+.50*t_(XX)*sm(-12,-3,XX[:,2]),30000,(.40,.6,3.),.12,w=w*(.35+.65*t_(fc)),solto=160,frizz=.5);o.update(curtos(w*(1-.7*t_(fc)),34000,lambda XX:.12+.75*sm(-3.5,3.5,alt(XX)),lambda XX:nor(st(0*XX[:,0],-1.,-.5*sm(-15,-10,XX[:,2]))),.0040,1.,lev=.42,des=.13,K_=6));fecha(o)
def vando():      # 29: crespo baixo em cima, degradê alto, pezinho feito
    global TINTA;TINTA=((.0065,.0048,.0042),(.2,.2,.2),lambda R:0*R[:,0]);a_=alt(fc);tp=sm(3.6,5.6,a_+.2*rui(fc,1.2,5));espiral(1.,3000,lambda XX:2.0+.9*sm(5,9,XX[:,1]),(.13,.20),(.42,.62),42000,W0*tp*(1+.5*sm(-11,-15,z)),KT=52,cai=.02,gz=.05,solto=500)
def espiral(TB,G,Lf,rc_,pt_,M,w,KT=62,cai=.09,gz=.075,solto=900,lado=None,des=.22,gr=None):
    """cacho ou crespo: cada guia é uma mola"""
    R,NN,XX=raizes(w,G);L=Lf(XX)*rn.uniform(.82,1.12,G);tp=sm(1.,6.5,alt(XX));fr=sm(-7,-1.5,XX[:,2]);ld=np.where(XX[:,0]>-1.6,1.,-1.);v=nor(NN+st(ld*(.75*fr if gr else .10),.18*tp-.35*(1-tp)+.45*fr*tp,-.40*fr)+rn.normal(0,des,(G,3)));P=simula(R,NN,L,KT,v,lambda p,s,v:(st(ld*.42*sm(7.6,5.2,p[:,0]*ld)*sm(-13,-9,p[:,1])*sm(8,4,p[:,1])*sm(-7.5,-4,p[:,2]),0*s,0*s) if gr else 0)+st(0*s,-cai*(.4+.6*sm(1,5,s))*(gr(s) if gr else 1.),.02*fr)+st(rui(p,.6,4),rui(p,.6,5),rui(p,.6,6))*.03,lambda s,p:.10*sm(0,.5,s)+(.6*sm(-12,-16,p[:,1]) if gr else 0),lambda s,p:9.+0*s,.90)
    rc=rn.uniform(*rc_,G);pt=rn.uniform(*pt_,G);t=np.linspace(0,1,KT);s=t[None]*L[:,None];tn=nor(np.gradient(P,axis=1));e1=nor(np.cross(tn,np.array([.3,.1,1.])));e2=np.cross(tn,e1);env=sm(0,1.1 if L.mean()>4 else .4,s)*(1-.25*sm(.8,1,t)[None]);f=2*np.pi*s/pt[:,None]*rn.choice([-1,1],G)[:,None]+rn.uniform(0,6.28,G)[:,None];P=P+(e1*(rc[:,None]*env*np.cos(f))[...,None]+e2*(rc[:,None]*env*np.sin(f))[...,None]);P=fora(P,.03*sm(0,.05,t)[None]*np.ones((G,1)))
    o=fios(P,R,L*1.7,np.zeros(G),w,M,(.95,.2,1.2),gz,.0044,TB,per_=.01,mistura=0.,solto=solto,frizz=.6)
    if corte=='vando':
        wl=couro*sm(-.05,.35,h+.10*rui(fc,3.,4))*(1-.8*tp_v())*(1-sm(3.8,-3.8,alt(fc)+.2*rui(fc,1.2,5))**.8);o.update(curtos(wl,60000,lambda XX:.05+.35*sm(0,4.5,alt(XX)),lambda XX:rod(XX)+rn.normal(0,.6,XX.shape),.0040,TB,lev=.6,des=.4,K_=5))
    else: o.update(curtos(W0*(.25+sm(0,-4,alt(fc))),12000,lambda XX:.35+.8*sm(-4,1,alt(XX)),lambda XX:rod(XX)+rn.normal(0,.5,XX.shape),.0036,TB,lev=.7,des=.4,K_=6))
    fecha(o,None if corte=='vando' else borda(1500,1.2,lambda XX:st(np.sign(XX[:,0])*.2,.2,-.3),TB),TB)
def tp_v(): return sm(3.6,5.6,alt(fc)+.2*rui(fc,1.2,5))
def odete():      # 61: curto de salão, cacho pequeno, quase todo branco
    global TINTA;TINTA=((.060,.050,.044),(.52,.50,.47),lambda R:.80+.12*sm(-6,-1,R[:,2])-.25*sm(-12,-16,R[:,2]));espiral(1.,2100,lambda XX:2.4+2.8*sm(-3,6,alt(XX)),(.30,.46),(1.2,1.8),36000,W0*(1+.5*sm(-11,-15,z)),cai=.12,solto=900)
def marluce():    # 45: cacho solto até o ombro, volume, castanho avermelhado com raiz escura
    global TINTA;TINTA=((.030,.0095,.0050),(.0085,.0050,.0040),lambda R:.30+0*R[:,0]);espiral(1.,1250,lambda XX:13.+7.*sm(2,8,XX[:,1])-2*sm(-4,0,XX[:,2]),(.42,.70),(2.1,3.1),32000,W0*(1+.4*sm(4,7,y)),KT=96,cai=.30,gz=.10,solto=1100,des=.16,gr=lambda s:.35+.65*sm(1.5,6,s))
def jeferson():   # 24: liso curto, franja para a frente que a mãe mandou cortar, redemoinho rebelde
    global TINTA;TINTA=((.012,.0070,.0048),(.030,.016,.010),lambda R:.12+0*R[:,0]);t_=lambda XX:sm(2.4,6.2,alt(XX));w=W0*(1-.6*sm(-1,-5.5,alt(fc)))
    o=tufo(1.,.12,lambda XX:1.7+3.4*t_(XX)-.6*sm(-3.5,0,XX[:,2]),lambda XX:(lambda r:st(r[:,0]*.8+.35*t_(XX),r[:,1]*.4-.35*(1-t_(XX)),r[:,2]+.35*t_(XX)))(rod(XX,.9)),lambda XX:.18+.40*t_(XX),34000,(.55,.6,3.6),.14,w=w,solto=420,frizz=1.);o.update(curtos(W0*sm(3.5,-4.,alt(fc))*(1-.7*sm(-1.5,-6,alt(fc))),16000,lambda XX:.30+1.3*sm(-5,1.5,alt(XX)),lambda XX:nor(st(0*XX[:,0],-1.,-.4*sm(-15,-10,XX[:,2]))),.0038,1.,lev=.14,des=.20,K_=6));fecha(o,borda(900,1.2,lambda XX:st(.1+0*XX[:,0],-.3,.7),1.),1.)
def edmar():      # 38: máquina três igual, com o capacete marcado
    global TINTA;TINTA=((.0085,.0058,.0045),(.3,.3,.29),lambda R:.05+.10*sm(2,-2,R[:,1]));w=couro*sm(-.05,.6,h-.5*np.exp(-((np.abs(x)-4.9)/1.8)**2)*(z>-7)+.15*rui(fc,3.,4))*(1-.7*sm(1,-5,alt(fc)));o=curtos(w,80000,lambda XX:.28+.62*sm(-2,6,alt(XX)),rod,.0040,1.,lev=.55,des=.20,K_=5);fecha(o)
if __name__=='__main__': globals()[corte]()
