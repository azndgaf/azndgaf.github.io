"""Barba falhada dele, cinco a sete dias: densidade da folha de frente, três tons, comprimentos diferentes. Sai fios_barba.npz"""
import numpy as np,sys,cv2
from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/jogo/campo/personagem/escultura');import zonas as Z
T='/home/claude/tmp/ret/';b=np.load(T+'base_ele.npz');X,Q,N,F=[b[k].astype(float) if k!='F' else b[k] for k in 'XQNF'];rn=np.random.default_rng(91);sm=Z.sm;nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);m3=cv2.imread('/home/claude/tmp/ent2/gente/pele/frente_mascaras_3_sarda_barba_lapis.png')[...,1]/255.
fc=X[F].mean(1);x,y,z=fc.T;ar=np.linalg.norm(np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]]),axis=1)/2;ore=(np.abs(x)>7.)&(y<1.6)&(y>-7)&(z<-5.5)&(z>-11.5)
u=(1024+x*100).astype(int).clip(0,2047);v=(1000-y*100*.93).astype(int).clip(0,2559);d=m3[v,u]*sm(-8.6,-6.8,z)*~ore;d=np.clip((d-.16)/.84,0,1)**1.35;pes=sm(-15.4,-12.2,y+.62*np.clip(-z-1.5,0,9))*(z>-7)*(y<-10.2)*(np.abs(x)<6)*.26;d=np.where(y<-10.6,np.maximum(d*.7,pes),d);la=Z.labio('ele',x,y,z);d*=1-(sm(-.10,.10,la[0])*sm(-.10,.10,la[1])*la[2]);nf=nor(N[F].mean(1));d*=(z>-8.6)
bi=(y>-6.55)&(np.abs(x)<3.3)&(z>.5)
def raizes(w,m): p=np.clip(w,0,None)*ar;i=rn.choice(len(F),m,p=p/p.sum());a,c=rn.random((2,m,1));f=F[i];mx=lambda A:A[f[:,0]]*(1-a)*(1-c)+A[f[:,1]]*a*(1-c)+A[f[:,2]]*a*c+A[f[:,3]]*(1-a)*c;return mx(Q),nor(mx(N)),mx(X)
o={};K=8
def faz(nome,w,m,Lf,cores,peso,raio):
    R,Nr,Xr=raizes(w,m);sx=np.sign(Xr[:,0]);ax=np.abs(Xr[:,0]);pb=Xr[:,1]<-10.6
    red=.35*np.sin(Xr[:,0]*2.1+1)*np.cos(Xr[:,1]*1.7);q=np.stack([sx*np.where(nome=='bigode',.75,np.where(ax<3,.30,-.10))+red,np.where(pb,-.35,-1.),np.where(pb,.95,.28)],1)+rn.normal(0,.27,(m,3));q=nor(q-Nr*(q*Nr).sum(1,keepdims=True));L=Lf(Xr)*rn.choice([.45,.75,1.,1.25],m,p=[.22,.28,.38,.12])*rn.uniform(.8,1.2,m);v=nor(q*.8+Nr*rn.uniform(.35,.95,m)[:,None]);p=R.copy();P=[R-Nr*.03];cv=rn.normal(0,.10,(m,3))
    for k in range(1,K): v=nor(v+q*.10+cv*.6+np.array([0,-.03,0]));p=p+v*(L/(K-1))[:,None];P.append(p.copy())
    c=np.array(cores)[rn.choice(len(cores),m,p=peso)]*rn.uniform(.75,1.3,(m,1));o.update({nome+'_P':np.stack(P,1).astype('f4'),nome+'_r0':rn.uniform(*raio,m).astype('f4'),nome+'_r1':np.full(m,.0016,'f4'),nome+'_tom':np.ones(m,'f4'),nome+'_cor':c.astype('f4')});print(nome,m,'fios, cm médio',L.mean().round(2))
qx=lambda X_:.42+.38*np.exp(-(X_[:,0]/2.4)**2-((X_[:,1]+10.3)/1.7)**2)-.12*sm(-5.5,-3.0,X_[:,1])
faz('barba',d*~bi,9800,qx,[(.0065,.0036,.0024),(.012,.0062,.0038)],[.6,.4],(.0038,.0058));faz('barba_clara',d*~bi*(.35+.65*np.clip(np.sin(x*1.3+.5)*np.cos(y*.9)+.5,0,1)),3900,lambda X_:qx(X_)*1.05,[(.045,.017,.0075),(.055,.034,.019),(.22,.20,.175)],[.55,.30,.15],(.0032,.0050));faz('bigode',(.30+.70*np.clip(d*2.2,0,1))*sm(-6.75,-6.35,y)*sm(-4.75,-5.1,y)*sm(3.2,2.4,np.abs(x))*(1-.8*np.exp(-(x/.28)**2))*(1-sm(-.12,.02,la[0]))*(.55+.45*np.clip(np.sin(x*3.1+1.2)+.4,0,1))*bi,2100,lambda X_:.40+0*X_[:,0],[(.0085,.0045,.0028),(.036,.0145,.0065)],[.7,.3],(.0036,.0052));np.savez(T+'fios_barba.npz',**o)
