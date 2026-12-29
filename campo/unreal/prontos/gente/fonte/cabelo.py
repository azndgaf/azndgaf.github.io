"""Cabelo dos dois, guia por guia: peso, raiz levantada, choque na cabeça e no ombro, onda e mecha. python3 cabelo.py ela|ele seco|umido -> fios_<n>_<modo>.npz (cm, origem no meio dos olhos)"""
import numpy as np,sys
from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/jogo/campo/personagem/escultura');import zonas as Z
n,modo=sys.argv[1:3];ELA=n=='ela';UM=modo=='umido';T='/home/claude/tmp/ret/';b=np.load(T+'base_'+n+'.npz');X,Q,N,F=[b[k].astype(float) if k!='F' else b[k] for k in 'XQNF'];rn=np.random.default_rng(77);sm=Z.sm;nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
hc=X[:,1]>-15;c3=np.load(T+'corpo3_'+n+'.npz');B,BF=c3['X'],c3['F'];fn=np.cross(B[BF[:,2]]-B[BF[:,0]],B[BF[:,3]]-B[BF[:,1]]);BN=np.zeros_like(B)
for a in range(3):
    for c in range(4): BN[:,a]+=np.bincount(BF[:,c],fn[:,a],len(B))
BN=nor(BN);kb=(B[:,1]<-13)&(B[:,1]>-75);PV=np.concatenate([Q[hc],B[kb]+BN[kb]*1.35]);PN=np.concatenate([N[hc],BN[kb]]);K=cKDTree(PV)      # corpo com a folga da jaqueta
def sup(p): s=p.shape;q=p.reshape(-1,3);d,i=K.query(q,k=4,workers=-1);w=1/(d+.03);w/=w.sum(-1,keepdims=True);nn=nor((PN[i]*w[...,None]).sum(-2));return nn.reshape(s),((q-(PV[i]*w[...,None]).sum(-2))*nn).sum(-1).reshape(s[:-1])
fc=X[F].mean(1);x,y,z=fc.T;ar=np.linalg.norm(np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]]),axis=1)/2;h=Z.linha(n,x,y,z);ore=(np.abs(Q[F].mean(1)[:,0])>7.)&(y<1.6)&(y>-7)&(z<-5.5)&(z>-11.5);BX=(1.15 if ELA else 1.25);lin=lambda *q:Z.linha(n,*q)+BX*sm(-8.5,-5.5,q[2]);h=lin(x,y,z);couro=(h>-.5)&~ore&(z>-22)      # linha do cabelo desce na frente
def rui(p,f,s): r=np.random.default_rng(s);return sum(np.sin(p@r.normal(0,f,3)+r.random()*6.28) for _ in range(6))/2.45
def raizes(w,m): p=np.clip(w,0,None)*ar;i=rn.choice(len(F),m,p=p/p.sum());u,v=rn.random((2,m,1));f=F[i];mx=lambda A:A[f[:,0]]*(1-u)*(1-v)+A[f[:,1]]*u*(1-v)+A[f[:,2]]*u*v+A[f[:,3]]*(1-u)*v;return mx(Q),nor(mx(N)),mx(X)

KT=46 if ELA else 26;t=np.linspace(0,1,KT);M=42000 if ELA else 47000;G=1000 if ELA else 1150
risca=(lambda z_:-1.9+.30*np.sin(z_*.55+.8)+.14*np.sin(z_*1.7)) if ELA else (lambda z_:2.6+.5*np.sin(z_*.8))
frente=sm(-6,-1.5,z);w=couro*np.where(z>-6,sm(-.2,1.5,h+.55*rui(fc,.8,3)+.35*rui(fc,2.4,4))**1.1+.03*(h>-.4),sm(-.4,.8,h))
if ELA: w=w*(1+.9*np.exp(-((x-risca(z))/.9)**2)*(y>4))*(1-.40*np.exp(-((x-risca(z))/.04)**2)*sm(-9,-5,z)*(y>5))
else: w=w*(1+1.5*np.exp(-((x-2.3)/2.2)**2)*sm(-9,-4,z)*sm(3.5,5,y)+1.3*np.exp(-((x-2.5)/3.)**2)*sm(-6,-9,z)*sm(1,4,y))
def lado(XX): return np.where(XX[:,0]>risca(XX[:,2]),1.,-1.)
def fora(P,mi):
    for _ in range(3): nn,d=sup(P);P=P+nn*(np.maximum(0,mi-d)*.9)[...,None]
    return P
R,NN,XX=raizes(w,G);ld=lado(XX);hg=lin(*XX.T);fr=sm(-7.5,-1.5,XX[:,2]);up=sm(2.5,6.,XX[:,1]);dr=np.abs(XX[:,0]-risca(XX[:,2]));grp=cKDTree(R[rn.choice(G,130,replace=False)]).query(R)[1];rg=lambda a,b,s=0:np.random.default_rng(500+s).uniform(a,b,130)[grp]
if ELA:
    nuca=sm(-1,-6,XX[:,1]);L=rn.normal(46,3.,G)-9*nuca+rn.uniform(-6,2,G);cor_=(fr*sm(4.6,1.2,hg)>.40)&(rg(0,1,1)<.72);L=np.where(cor_,rg(17,31,2)+rn.normal(0,1.2,G),L)      # franja comprida, aberta, em camadas
    solta=cor_&(rg(0,1,3)<.34);alto=(.12+.62*rn.random(G)**1.2)*sm(-.3,2.5,hg)*(.60+.75*up*sm(-13,-7,XX[:,2]))*(.62 if UM else 1.)*(.40+.60*sm(.2,2.6,dr))+.05;d0=np.stack([ld*(.10+.62*sm(-12.5,-5,XX[:,2])),.45*up-.35*sm(-9,-14,XX[:,2]),-.25-.45*fr*(1-.75*cor_)],1)+rn.normal(0,.07,(G,3));lev=(.52 if not UM else .34)
    v=nor(NN*lev*(.5+.8*up)[:,None]+d0);ds=(L/(KT-1))[:,None];p=R.copy();P=[p.copy()];tras=np.where(rg(0,1,4)<np.interp(XX[:,2],[-16,-8,0],[.97,.58,.22]),-1.,1.);vento=np.stack([rui(R,.35,5),0*ld,rui(R,.35,6)],1)*.035
    for k in range(1,KT):
        s=k*ds[:,0];g=np.stack([0*s,-.17-.17*sm(2,8,s),0*s],1);ax=p[:,0]*ld;perto=sm(-7.5,-3.5,p[:,2])*sm(6.4,3.0,p[:,1])*sm(-15,-11,p[:,1]);alvo=np.where(solta,rg(3.9,5.3,5),6.5);g[:,0]+=ld*np.where(solta,.22,.40)*perto*sm(alvo,alvo-1.6,ax);g[:,2]-=np.where(solta,-.02,.10)*perto
        # franja: abre na altura do olho e volta para a maçã
        g[:,0]+=ld*cor_*(.18*sm(3.,.5,p[:,1])*sm(-3.5,-.5,p[:,1])-.13*sm(-3.,-5.5,p[:,1])*sm(-13,-9,p[:,1]));om=sm(-13,-18,p[:,1]);g[:,2]+=om*tras*.085;g[:,0]+=ld*om*.012
        v=nor(v*.87+g+vento);p=p+v*ds;nn,d=sup(p);mi=alto*sm(0,3.,s)+.03+.45*om*alto;p=p+nn*(np.maximum(0,mi-d)*.7)[:,None];v=nor(v-nn*(np.minimum(0,(v*nn).sum(1))*(d<mi+.25))[:,None]);v=nor(v-nn*(np.clip((v*nn).sum(1),0,1)*sm(mi+.1,mi+1.2,d)*.35*(p[:,1]>-9))[:,None]);P.append(p.copy())
    P=np.stack(P,1);am=np.clip(rg(.80,1.65,6)*rn.uniform(.85,1.12,G),.4,1.9)*(1. if not UM else .80);lam=np.clip(rg(11.5,16.5,7)+rn.normal(0,.35,G),10,19);e0,e1_=3.5,14.
else:
    bk=sm(-6.5,-12.5,XX[:,2]);topo=sm(.4,5.4,XX[:,1]+.9*sm(-9,-15,XX[:,2]));L=np.where(topo>.5,0,0)+(2.2+1.6*sm(-3,1.5,XX[:,1]))*(1-topo)+topo*(8.8+2.4*fr-3.2*bk)*rg(.84,1.14,1)+rn.normal(0,.35,G);L=np.maximum(L*(1-.35*sm(-3,-6.5,XX[:,1])),.9);cai=topo*fr*sm(4.4,1.4,hg)*((rg(0,1,2)<.42)&(XX[:,0]<3.6)&(rn.random(G)<.72))      # umas mechas da frente caem na testa
    bag=rg(-.55,.55,3)*sm(6.5,4.,np.abs(XX[:,0]));esq=sm(.6,5.9,XX[:,0]+rg(-1.3,1.3,9)+rn.normal(0,.5,G))*(1-.85*bk);d0=np.stack([(-.62*(1-esq)+.10*esq)*topo*(1-.5*cai)+.35*bag*topo+ld*.12*(1-topo),.20*topo*(1-bk)*(1-1.9*esq)-.95*bk*topo-.80*(1-topo),np.where(cai>.4,.62,-.62-.10*fr)*topo*(1-.72*bk)-.30*(1-topo)*(1-.8*bk)+.30*rg(-1,1,4)*topo],1);v=nor(NN*(.30+(.80 if not UM else .50)*topo*(1-.6*bk))[:,None]+d0*.72+rn.normal(0,.06,(G,3)));ds=(L/(KT-1))[:,None];alto=(.10+(1.45 if not UM else .85)*topo*(1-.55*bk)*(.35+.65*rn.random(G))*(1-.45*cai));p=R.copy();P=[p.copy()]
    for k in range(1,KT):
        s=k*ds[:,0];nn,d=sup(p);tg=nor(d0-nn*(d0*nn).sum(1,keepdims=True));g=tg*(.085+.05*topo)[:,None]+np.stack([0*s,-(.018+.050*sm(2.5,8,s)+.055*cai*sm(2.,5.,s)),0*s],1)
        v=nor(v*.90+g+np.stack([rui(p,.55,41),.4*rui(p,.55,42),rui(p,.55,43)],1)*.020*topo[:,None]);p=p+v*ds;nn,d=sup(p);mi=alto*sm(0,2.6,s)*(1-.55*sm(.75,1.,s/L))+.03;p=p+nn*(np.maximum(0,mi-d)*.6)[:,None]-nn*(np.clip(d-(mi+1.5+1.4*topo),0,.3)*.6)[:,None];v=nor(v-nn*(np.minimum(0,(v*nn).sum(1))*(d<mi+.2))[:,None]);P.append(p.copy())
    P=np.stack(P,1);am=np.clip(rg(.06,.30,6)*topo,.01,.5);lam=np.clip(rg(6.5,11,7),6,12);e0,e1_=1.2,6.
fa=rg(0,6.28,8)+rn.normal(0,.20,G);s=t[None]*L[:,None];tn=nor(np.gradient(P,axis=1));e1=nor(np.cross(tn,np.array([.12,.05,1.])));e2=np.cross(tn,e1);env=sm(e0,e1_,s)*(1-.12*sm(.9,1,t)[None]);ir=.22*np.sin(s*.17+fa[:,None]*1.7);f=2*np.pi*s/lam[:,None]+fa[:,None]+ir*1.5;P=P+(e1*(am[:,None]*env*(1+ir)*np.sin(f))[...,None]+e2*(am[:,None]*env*.66*np.cos(f*1.02+.7))[...,None]);GP=fora(P,(.03+np.minimum(alto,.5)*.5)[:,None]*sm(0,.06,t)[None]);GR=R
# fio a fio: mistura das duas guias vizinhas do mesmo lado, junta em mecha; seco abre, úmido cola
R,NN,XX=raizes(w,M);l2=lado(XX)*(1. if ELA else .0);dd,ii=cKDTree(np.c_[GR,ld*(4 if ELA else 0)]).query(np.c_[R,l2*4],k=2);i=ii[:,0];mz=(rn.random(M)*.40*(dd[:,0]/(dd.sum(1)+1e-6))*2*(.35 if UM else 1.))[:,None,None];cx=rn.uniform(.80,1.03,M);jj=np.clip(t[None]*cx[:,None],0,1)*(KT-1);a=np.floor(jj).astype(int).clip(0,KT-2);fq=(jj-a)[...,None];pega=lambda q:GP[q[:,None],a]*(1-fq)+GP[q[:,None],a+1]*fq;C1,C2=pega(i),pega(ii[:,1]);per=(np.linalg.norm(C1-C2,axis=2).max(1)<(5.5 if ELA else 2.6))[:,None,None];C=C1*(1-mz*per)+C2*mz*per;R0=GR[i]*(1-mz[:,0]*per[:,0])+GR[ii[:,1]]*mz[:,0]*per[:,0]
s=t[None]*(L[i]*cx)[:,None];dl=R-R0;jm=(.84,1.,11.) if UM else (.55,2.,17.);jm=jm if ELA else ((.80,.4,5.) if UM else (.52,.8,7.));ju=1-jm[0]*sm(jm[1],jm[2],s)*rn.uniform(.75,1.08,M)[:,None];tn=nor(np.gradient(C,axis=1));e1=nor(np.cross(tn,np.array([.1,.2,1.])));e2=np.cross(tn,e1);an=rn.uniform(0,6.28,M)[:,None]+s*.08;gz=(.20 if UM else .40)*(1. if ELA else .62);ra=np.sqrt(rn.random(M))[:,None]*(.06+gz*sm(1.5,11 if ELA else 5,s)-(gz*.95 if UM else gz*.62)*sm(.55,1.,t)[None]).clip(.012)
P=C+dl[:,None]*ju[...,None]+(e1*(np.cos(an)*ra)[...,None]+e2*(np.sin(an)*ra)[...,None])+np.cumsum(rn.normal(0,.0042 if UM else .0075,(M,KT,3)),1)*sm(.05,.5,t)[None,:,None];P[:,0]=R-NN*.04;P=fora(P,np.minimum(.03+.25*t[None]*8,.15)*np.ones((M,1)));P[:,0]=R-NN*.04
hh=lin(*XX.T);r0=(.0036 if ELA else .0042)*(.42+.58*sm(-.2,1.2,hh));tom=1+.13*rui(R,1.2,31)+rn.normal(0,.13,M)+.18*(rn.random(M)<.07);o=dict(cabelo_P=P.astype('f4'),cabelo_r0=r0.astype('f4'),cabelo_r1=np.full(M,.0016,'f4'),cabelo_tom=tom.astype('f4'))
# fio solto no ar e fio novo da borda
m=(260 if UM else 1100) if ELA else (160 if UM else 700);j=rn.choice(M,m,replace=False);S=P[j]+np.cumsum(np.cumsum(rn.normal(0,.0045 if ELA else .010,(m,KT,3)),1),1)*sm(0,.4,t)[None,:,None]+sup(P[j])[0]*(rn.uniform(.05,.9 if ELA else .7,m)[:,None]*np.sin(np.pi*t*.8)[None])[...,None];S=fora(S,.04)
wb=couro*np.exp(-((h-.30)/.60)**2)*(z>-13)*(.45+np.clip(rui(fc,1.3,14),0,1));R,NN,XX=raizes(wb,5200 if ELA else 3800);l2=lado(XX);v=nor(NN*rn.uniform(.10,.45,len(R))[:,None]+(np.stack([l2,.35+0*l2,-.75+0*l2],1) if ELA else np.stack([-.55+0*l2,.35+0*l2,-.55+0*l2],1))*.8+rn.normal(0,.33,(len(R),3)));Lb=rn.uniform(.5,3.4 if ELA else 2.2,len(R))*(.45+.55*sm(-.4,1.,lin(*XX.T)));p=R.copy();C=[R-NN*.03];cv=rn.normal(0,.12,(len(R),3))
for k in range(1,KT): v=nor(v+cv*.22+np.array([0,-.020,0]));p=p+v*(Lb/(KT-1))[:,None];C.append(p.copy())
C=fora(np.stack(C,1),.03);o.update(curto_P=np.concatenate([S,C]).astype('f4'),curto_r0=np.r_[np.full(m,.0026),np.full(len(R),.0016)].astype('f4'),curto_r1=np.full(m+len(R),.0007,'f4'),curto_tom=np.full(m+len(R),1.1,'f4'))
_,d=sup(P[:,2:]);print(n,modo,'fios',M,'cm médio',np.linalg.norm(np.diff(P,axis=1),axis=2).sum(1).mean().round(1),'| dentro %.2f %%'%((d<-.03).mean()*100));np.savez(T+f'fios_{n}_{modo}.npz',**o)
