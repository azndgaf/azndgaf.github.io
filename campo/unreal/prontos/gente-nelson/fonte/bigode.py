"""Pelo do rosto, versão bonita: barba curta e cheia dele (quatro a cinco dias); cílio longo e sobrancelha cheia e definida dela. Sai fios_ele_barba.npz e fios_ela_olho.npz"""
import numpy as np,sys
from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/jogo/campo/personagem/escultura');import zonas as Z
T='/home/claude/tmp/ret/';sm=Z.sm;nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
def abre(n):
    b=np.load(T+f'base_{n}.npz');X,Q,N=[b[k].astype(float) for k in'XQN'];F=b['F'];fc=X[F].mean(1);ar=np.linalg.norm(np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]]),axis=1)/2
    def raizes(w,m): p=np.clip(w,0,None)*ar;i=rn.choice(len(F),m,p=p/p.sum());a,c=rn.random((2,m,1));f=F[i];mx=lambda A:A[f[:,0]]*(1-a)*(1-c)+A[f[:,1]]*a*(1-c)+A[f[:,2]]*a*c+A[f[:,3]]*(1-a)*c;return mx(Q),nor(mx(N)),mx(X)
    return b,Q,N,fc,raizes
rui=lambda p,f,s:sum(np.sin(p@r.normal(0,f,3)+r.random()*6.28) for r in[np.random.default_rng(s)] for _ in range(6))/2.45
# ---- barba: cheia, borda macia, mais comprida no queixo; cada fio com o seu tamanho
rn=np.random.default_rng(191);b,Q,N,fc,raizes=abre('ele');x,y,z=fc.T;ax=np.abs(x);d=Z.barba(x,y,z);la=Z.labio('ele',x,y,z);d=d*(1-(sm(-.10,.10,la[0])*sm(-.10,.10,la[1])*la[2]))*(z>-8.7);bo=sm(-15.0,-12.6,y+.62*np.clip(-z-1.5,0,9));d=d*(1-(1-bo)*sm(-10.2,-11.6,y))*(1-.30*sm(-9.8,-13,y));d*=.80+.20*rui(fc,1.1,3);d*=1-.30*np.exp(-((ax-2.3)/.45)**2-((y+8.5)/.45)**2);bi=(y>-6.7)&(ax<3.4)&(z>.4);co=.50+.72*np.exp(-(x/2.7)**2-((y+9.9)/2.0)**2)+.25*np.exp(-((ax-2.9)/.6)**2-((y+7.6)/1.1)**2);la_=.62*sm(-2.4,-4.4,y)+.38;o={}
def faz(nome,w,m,Lf,cores,peso,raio,deita):
    R,Nr,Xr=raizes(w,m);sx=np.sign(Xr[:,0]);a=np.abs(Xr[:,0]);pb=sm(-9.6,-12.2,Xr[:,1]);q=np.stack([sx*np.where(nome=='bigode',.62,np.where(a<3,.22,-.12)),-1.+.60*pb,.26+.64*pb],1)+rn.normal(0,.17,(m,3));q=nor(q-Nr*(q*Nr).sum(1,keepdims=True));L=Lf(Xr)*np.clip(rn.normal(1,.20,m),.5,1.5);v=nor(q*deita+Nr*rn.uniform(.35,.70,m)[:,None]);p=R.copy();P=[R-Nr*.03];cv=rn.normal(0,.06,(m,3))
    for k in range(1,7): v=nor(v+q*.13+cv*.5);p=p+v*(L/6)[:,None];P.append(p.copy())
    c=np.array(cores)[rn.choice(len(cores),m,p=peso)]*rn.uniform(.8,1.25,(m,1));o.update({nome+'_P':np.stack(P,1).astype('f4'),nome+'_r0':rn.uniform(*raio,m).astype('f4'),nome+'_r1':np.full(m,.0020,'f4'),nome+'_tom':np.ones(m,'f4'),nome+'_cor':c.astype('f4')});print(nome,m,'fios',L.mean().round(2),'cm')
CO=[(.030,.024,.020),(.12,.11,.10),(.46,.44,.40)]
bi2=np.exp(-((ax-1.6)/1.75)**4)*sm(-6.55,-6.15,y)*sm(-3.95,-4.45,y)*(z>.4)*(ax<3.5);faz('bigode',bi2*(1-.35*np.exp(-(x/.18)**2)),5200,lambda X_:.95+.35*sm(1.2,2.8,np.abs(X_[:,0]))+.15*sm(-5.6,-4.6,X_[:,1]),CO,[.16,.24,.60],(.0044,.0062),1.1)
P=o['bigode_P'].astype(float);K2=cKDTree(Q)
for _ in range(4): e,i=K2.query(P,k=4);w_=1/(e+.03);w_/=w_.sum(-1,keepdims=True);nn=nor((N[i]*w_[...,None]).sum(-2));dd=((P-(Q[i]*w_[...,None]).sum(-2))*nn).sum(-1);t_=np.linspace(0,1,P.shape[1])[None];P=P+nn*np.maximum(0,.05+.38*np.sin(np.pi*np.clip(t_*1.1,0,1))**.6*sm(0,.4,t_)-dd)[...,None]*(t_>0)[...,None]
o['bigode_P']=P.astype('f4')
q_,a_,r_=Z.sobr('ele',x,y,z);w=q_+.10*np.exp(-((r_)/1.7)**2)*(ax>1.4)*(ax<5.4)*(z>-3);R,Nr,Xr=raizes(w,1500);m=len(R);_,a,r=Z.sobr('ele',*Xr.T);r=np.clip(r,-1.6,1.6);sx=np.sign(Xr[:,0]);g=np.radians(np.interp(a,[1.0,1.6,2.6,4.,5.6],[75,50,26,2,-24])-r*14+rn.normal(0,15,m));q=np.stack([sx*np.cos(g),np.sin(g),.15+0*g],1);q=nor(q-Nr*(q*Nr).sum(1,keepdims=True));L=rn.uniform(.75,1.35,m);v=nor(q+Nr*rn.uniform(.3,.8,m)[:,None]);p=R.copy();P=[R-Nr*.02];cv=rn.normal(0,.05,(m,3))
for k in range(1,8): v=nor(v+q*.06+cv+[0,-.03,0]);p=p+v*(L/7)[:,None];P.append(p.copy())
c=np.array(CO)[rn.choice(3,m,p=[.34,.30,.36])];o.update(sobrancelha_P=np.stack(P,1),sobrancelha_r0=np.full(m,.0042),sobrancelha_r1=np.full(m,.0014),sobrancelha_tom=np.ones(m),sobrancelha_cor=c);np.savez('/home/claude/tmp/ele/fios_nelson_rosto.npz',**{k:np.asarray(v,'f4') for k,v in o.items()})
