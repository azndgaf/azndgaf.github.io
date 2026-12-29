"""Cabelo solto, longo e úmido dela: guia por guia, com peso, choque na cabeça e no ombro, onda irregular e mecha. Sai fios_solto.npz (cm, origem no meio dos olhos)."""
import numpy as np,sys
from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/jogo/campo/personagem/escultura');import zonas as Z
T='/home/claude/tmp/ret/';b=np.load(T+'base_ela.npz');X,Q,N,F=[b[k].astype(float) if k!='F' else b[k] for k in 'XQNF'];rn=np.random.default_rng(77);sm=Z.sm;nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
hc=X[:,1]>-15;c3=np.load(T+'corpo3_ela.npz');B,BF=c3['X'],c3['F'];fn=np.cross(B[BF[:,2]]-B[BF[:,0]],B[BF[:,3]]-B[BF[:,1]]);BN=np.zeros_like(B)
for a in range(3):
    for c in range(4): BN[:,a]+=np.bincount(BF[:,c],fn[:,a],len(B))
BN=nor(BN);kb=(B[:,1]<-13)&(B[:,1]>-75);PV=np.concatenate([Q[hc],B[kb]+BN[kb]*1.35]);PN=np.concatenate([N[hc],BN[kb]]);K=cKDTree(PV)      # corpo com a folga da jaqueta
def sup(p): s=p.shape;q=p.reshape(-1,3);d,i=K.query(q,k=4,workers=-1);w=1/(d+.03);w/=w.sum(-1,keepdims=True);nn=nor((PN[i]*w[...,None]).sum(-2));return nn.reshape(s),((q-(PV[i]*w[...,None]).sum(-2))*nn).sum(-1).reshape(s[:-1])
fc=X[F].mean(1);x,y,z=fc.T;ar=np.linalg.norm(np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]]),axis=1)/2;h=Z.linha('ela',x,y,z);ore=(np.abs(Q[F].mean(1)[:,0])>7.)&(y<1.6)&(y>-7)&(z<-5.5)&(z>-11.5);couro=(h>-.5)&~ore&(z>-22)
def rui(p,f,s): r=np.random.default_rng(s);return sum(np.sin(p@r.normal(0,f,3)+r.random()*6.28) for _ in range(6))/2.45
def raizes(w,m): p=np.clip(w,0,None)*ar;i=rn.choice(len(F),m,p=p/p.sum());u,v=rn.random((2,m,1));f=F[i];mx=lambda A:A[f[:,0]]*(1-u)*(1-v)+A[f[:,1]]*u*(1-v)+A[f[:,2]]*u*v+A[f[:,3]]*(1-u)*v;return mx(Q),nor(mx(N)),mx(X)
risca=lambda z_:1.1+.35*np.sin(z_*.55+.8)+.18*np.sin(z_*1.7)-.05*z_*0      # risca torta, feita com o dedo
KT=46
def desce(R,NN,XX,L,ld,cara,alto):
    """anda o fio-guia: penteado com o dedo, depois só peso e choque"""
    m=len(R);ds=(L/(KT-1))[:,None];fr=sm(-11,-1,XX[:,2]);p=R.copy();v=nor(NN*.55+np.stack([ld*(.10+.95*sm(-12.5,-5,XX[:,2])),.25*np.ones(m)-.35*sm(-9,-14,XX[:,2]),-.15-.55*fr],1)+rn.normal(0,.10,(m,3)));P=[p.copy()];tras=np.where(rn.random(m)<np.interp(XX[:,2],[-16,-8,0],[.97,.62,.30]),-1.,1.);vento=np.stack([rui(R,.35,5),0*ld,rui(R,.35,6)],1)*.05
    for k in range(1,KT):
        s=k*ds[:,0];g=np.stack([0*s,-.20-.10*sm(4,14,s),0*s],1);ax=p[:,0]*ld;perto=sm(-7.5,-3.5,p[:,2])*sm(5.6,3.2,p[:,1])*sm(-17,-13,p[:,1]);g[:,0]+=ld*np.where(cara,.02,.55)*perto*sm(7.6,5.4,ax);g[:,2]-=np.where(cara,0,.16)*perto
        om=sm(-13,-18,p[:,1]);g[:,2]+=om*tras*.085;g[:,0]+=ld*om*.02;v=nor(v*.86+g+vento);p=p+v*ds;nn,d=sup(p);mi=alto*sm(0,3.5,s)+.03+.55*om*alto;f=np.maximum(0,mi-d);p=p+nn*(f*.75)[:,None];v=nor(v-nn*(np.minimum(0,(v*nn).sum(1))*(d<mi+.25))[:,None]);P.append(p.copy())
    return np.stack(P,1),ds
def onda(P,L,am,lam,fa,sd):
    m=len(P);s=np.linspace(0,1,KT)[None]*L[:,None];tn=nor(np.gradient(P,axis=1));e1=nor(np.cross(tn,np.array([.12,.05,1.])));e2=np.cross(tn,e1);env=sm(3.5,15,s)*(1-.25*sm(.85,1,s/L[:,None]));ir=.32*np.sin(s*.17+fa[:,None]*1.7)+.12*np.sin(s*.43+fa[:,None]*3.1);f=2*np.pi*s/lam[:,None]+fa[:,None]+ir*1.6
    return P+(e1*(am[:,None]*env*(1+ir)*np.sin(f))[...,None]+e2*(am[:,None]*env*.62*np.cos(f*1.03+.7))[...,None])
def fora(P,mi):
    for _ in range(3): nn,d=sup(P);P=P+nn*(np.maximum(0,mi-d)*.9)[...,None]
    return P
w=couro*np.where(z>-6,sm(-.15,1.6,h+.7*rui(fc,.8,3)+.4*rui(fc,2.4,4))**1.15+.03*(h>-.4),sm(-.4,.8,h))*(1-.85*np.exp(-((x-risca(z))/.06)**2)*sm(-9,-5,z)*(y>5))
# guias
G=1150;R,NN,XX=raizes(w,G);ld=np.where(XX[:,0]>risca(XX[:,2]),1.,-1.);nuca=sm(-1,-6,XX[:,1]);L=rn.normal(43,3.6,G)-7*sm(-9,-1,XX[:,2])-9*nuca+rn.uniform(-5,2,G);cara=(rn.random(G)<.055)&(XX[:,2]>-5);alto=.08+.62*rn.random(G)**1.4*sm(0,3,Z.linha('ela',*XX.T));P,_=desce(R,NN,XX,L,ld,cara,alto)
gr=cKDTree(R[rn.choice(G,150,replace=False)]).query(R)[1];fa=rn.uniform(0,6.28,150)[gr]+rn.normal(0,.28,G);am=np.clip(rn.normal(.85,.28,150)[gr]*rn.uniform(.75,1.2,G),.2,1.6);lam=np.clip(rn.normal(13.5,2.2,150)[gr]+rn.normal(0,.5,G),9,19);P=onda(P,L,am,lam,fa,1);P=fora(P,(.03+alto*.7)[:,None]*sm(0,.06,np.linspace(0,1,KT))[None])
GP,GR,GL,GD=P,R,L,ld
# fios: cada um segue a guia da sua mecha, solta na raiz, junta no meio, abre de leve na ponta
M=41000;R,NN,XX=raizes(w,M);l2=np.where(XX[:,0]>risca(XX[:,2]),1.,-1.);_,i=cKDTree(np.c_[GR,GD*4]).query(np.c_[R,l2*4]);t=np.linspace(0,1,KT);cx=rn.uniform(.80,1.03,M);jj=np.clip(t[None]*cx[:,None],0,1)*(KT-1);a=np.floor(jj).astype(int).clip(0,KT-2);fq=(jj-a)[...,None];C=GP[i[:,None],a]*(1-fq)+GP[i[:,None],a+1]*fq
s=t[None]*(GL[i]*cx)[:,None];dl=R-GR[i];ju=1-.86*sm(1.,13.,s)*rn.uniform(.80,1.06,M)[:,None];tn=nor(np.gradient(C,axis=1));e1=nor(np.cross(tn,np.array([.1,.2,1.])));e2=np.cross(tn,e1);an=rn.uniform(0,6.28,M)[:,None]+s*.10;ra=np.sqrt(rn.random(M))[:,None]*(.09+.17*sm(3,12,s)-.20*sm(.55,1.,t)[None]+.06*np.sin(s*.31+i[:,None])).clip(.015)
P=C+dl[:,None]*ju[...,None]+(e1*(np.cos(an)*ra)[...,None]+e2*(np.sin(an)*ra)[...,None])+np.cumsum(rn.normal(0,.0055,(M,KT,3)),1)*sm(.05,.5,t)[None,:,None];P[:,0]=R-NN*.04;P[:,1]=P[:,1]*.5+(R+nor(C[:,1]-GR[i]+NN*.1)*np.linalg.norm(C[:,1]-GR[i],axis=1,keepdims=True))*.5;P=fora(P,np.minimum(.03+.25*t[None]*8,.16)*np.ones((M,1)));P[:,0]=R-NN*.04
hh=Z.linha('ela',*XX.T);r0=.0037*(.45+.55*sm(-.1,1.1,hh));tom=1+.12*rui(R,1.2,31)+rn.normal(0,.12,M)+.10*(rn.random(M)<.08)
o=dict(cabelo_P=P.astype('f4'),cabelo_r0=r0.astype('f4'),cabelo_r1=np.full(M,.0017,'f4'),cabelo_tom=tom.astype('f4'))
# fio rebelde e fio novo da borda
m=420;j=rn.choice(M,m,replace=False);S=P[j]+np.cumsum(np.cumsum(rn.normal(0,.0045,(m,KT,3)),1),1)*sm(0,.4,t)[None,:,None]+sup(P[j])[0]*(rn.uniform(.1,1.0,m)[:,None]*np.sin(np.pi*t)[None])[...,None];S=fora(S,.04)
wb=couro*np.exp(-((h-.40)/.70)**2)*(z>-13)*(.45+np.clip(rui(fc,1.3,14),0,1));R,NN,XX=raizes(wb,5200);l2=np.where(XX[:,0]>risca(XX[:,2]),1.,-1.);v=nor(NN*rn.uniform(.10,.45,len(R))[:,None]+np.stack([l2,.35+0*l2,-.75+0*l2],1)*.8+rn.normal(0,.35,(len(R),3)));Lb=rn.uniform(.6,4.2,len(R))*(.45+.55*sm(-.4,1.,Z.linha('ela',*XX.T)));p=R-NN*.03;C=[p];p=R.copy();cv=rn.normal(0,.12,(len(R),3))
for k in range(1,KT): v=nor(v+cv*.22+np.array([0,-.022,0]));p=p+v*(Lb/(KT-1))[:,None];C.append(p.copy())
C=fora(np.stack(C,1),.03);o.update(curto_P=np.concatenate([S,C]).astype('f4'),curto_r0=np.r_[np.full(m,.0028),np.full(len(R),.0017)].astype('f4'),curto_r1=np.full(m+len(R),.0007,'f4'),curto_tom=np.full(m+len(R),1.1,'f4'))
_,d=sup(P[:,2:]);print('fios',M,'guias',G,'cm médio',np.linalg.norm(np.diff(P,axis=1),axis=2).sum(1).mean().round(1),'| dentro do couro ou da roupa %.2f %%'%((d<-.03).mean()*100),'pior %.2f cm'%d.min());np.savez(T+'fios_solto.npz',**o)
