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
    R,Nr,Xr=raizes(w,m);sx=np.sign(Xr[:,0]);a=np.abs(Xr[:,0]);pb=sm(-9.6,-12.2,Xr[:,1]);q=np.stack([sx*np.where(nome=='bigode',.80,np.where(a<3,.22,-.12)),-1.+.60*pb,.26+.64*pb],1)+rn.normal(0,.17,(m,3));q=nor(q-Nr*(q*Nr).sum(1,keepdims=True));L=Lf(Xr)*np.clip(rn.normal(1,.20,m),.5,1.5);v=nor(q*deita+Nr*rn.uniform(.35,.70,m)[:,None]);p=R.copy();P=[R-Nr*.03];cv=rn.normal(0,.06,(m,3))
    for k in range(1,7): v=nor(v+q*.13+cv*.5);p=p+v*(L/6)[:,None];P.append(p.copy())
    c=np.array(cores)[rn.choice(len(cores),m,p=peso)]*rn.uniform(.8,1.25,(m,1));o.update({nome+'_P':np.stack(P,1).astype('f4'),nome+'_r0':rn.uniform(*raio,m).astype('f4'),nome+'_r1':np.full(m,.0020,'f4'),nome+'_tom':np.ones(m,'f4'),nome+'_cor':c.astype('f4')});print(nome,m,'fios',L.mean().round(2),'cm')
CO=[(.0062,.0036,.0025),(.0105,.0058,.0037),(.030,.0135,.0070)]
faz('barba',d*~bi*co*la_,23500,lambda X_:.24+.12*np.exp(-(X_[:,0]/2.6)**2-((X_[:,1]+10.2)/1.9)**2)-.05*sm(-5,-2.5,X_[:,1]),CO,[.52,.38,.10],(.0042,.0058),1.);faz('bigode',d*bi*(1-.45*np.exp(-(x/.22)**2)),1950,lambda X_:.27+0*X_[:,0],CO,[.55,.37,.08],(.0040,.0054),1.05);np.savez(T+'fios_ele_barba.npz',**o)
# ---- sobrancelha dela: miolo mais alto e fino, corpo cheio, ponta limpa, uns poucos fios fora do lugar
rn=np.random.default_rng(192);b,Q,N,fc,raizes=abre('ela');x,y,z=fc.T;o={};KH=cKDTree(Q)
def sup(p): e,i=KH.query(p,k=4);w=1/(e+.02);w/=w.sum(-1,keepdims=True);nn=nor((N[i]*w[...,None]).sum(-2));return nn,((p-(Q[i]*w[...,None]).sum(-2))*nn).sum(-1)
def sobr(x,y,z): a=np.abs(x);s=[1.15,1.7,2.6,3.6,4.6,5.5];ey=np.interp(a,s,[1.46,1.53,1.70,1.90,1.84,1.44]);lg=np.interp(a,s,[.17,.30,.335,.27,.165,.045]);r=(y-ey)/lg;return np.exp(-np.abs(r)**4.5)*sm(1.0,1.75,a)**.9*sm(5.75,5.1,a)*(z>-3),a,r
w,_,_=sobr(x,y,z);w=w+.012*np.exp(-((y-2.15)/.25)**2)*sm(1.6,2.2,np.abs(x))*sm(5,4,np.abs(x))*(z>-2);R,Nr,Xr=raizes(w,1900);m=len(R);_,a,r=sobr(*Xr.T);r=np.clip(r,-1.4,1.4);sx=np.sign(Xr[:,0]);g=np.radians(np.interp(a,[1.0,1.6,2.4,3.4,4.6,5.6],[80,62,36,16,-10,-27])-r*np.interp(a,[1,2.5,4],[4,22,15])+rn.normal(0,6,m));q=np.stack([sx*np.cos(g),np.sin(g),0*g],1);q=nor(q-Nr*(q*Nr).sum(1,keepdims=True));L=np.interp(a,[1,1.8,3.2,4.6,5.6],[.42,.70,.80,.64,.40])*rn.uniform(.72,1.08,m);v=nor(q+Nr*rn.uniform(.16,.38,m)[:,None]);p=R.copy();P=[R-Nr*.02];cu=np.stack([0*g,-.045-.05*r,0*g],1)
for k in range(1,8): v=nor(v+q*.10+cu);p=p+v*(L/7)[:,None];nn,e=sup(p);p=p+nn*np.maximum(0,.02-e)[:,None]-nn*np.clip(e-.08,0,.05)[:,None];P.append(p.copy())
o.update(sobrancelha_P=np.stack(P,1).astype('f4'),sobrancelha_r0=np.full(m,.0033,'f4'),sobrancelha_r1=np.full(m,.0009,'f4'),sobrancelha_tom=np.ones(m,'f4'),sobrancelha_cor=(np.array([.0085,.0046,.0030])*rn.uniform(.75,1.5,(m,1))).astype('f4'))
# ---- cílio: 11 a 13 mm em cima, em leque, curva que levanta, juntando de três em três
for nome,cima,q0,L0,ra in(('cilio_cima',1,210,1.10,.0050),('cilio_baixo',0,95,.62,.0034)):
    PP=[]
    for i,s in((0,1),(1,-1)):
        c,u=b[f'c{i}'].astype(float),b[f'u{i}'];yy,zz=b[f'y{i}{cima}'],b[f'z{i}{cima}'];uu=np.sort(rn.uniform(u[3],u[-2],q0));uu=uu+(np.round(uu/.085)*.085-uu)*.30;pp=np.stack([c[0]+uu*s,c[1]+np.interp(uu,u,yy),c[2]+np.interp(uu,u,zz)+.02],1);pp=pp+np.stack([0*uu,np.full(q0,.035 if cima else -.03),np.full(q0,.05)],1)+rn.normal(0,.010,(q0,3));t_=(uu-u[0])/(u[-1]-u[0]);ab=(np.round(uu/.085)*.085-u[0])/(u[-1]-u[0]);ab=(ab-.36)*1.55;L=L0*np.interp(t_,[0,.12,.45,.82,1],[.38,.62,.90,1.08,.85])*rn.uniform(.80,1.05,q0);v=nor(np.stack([ab*s*.8,np.full(q0,-.10 if cima else -.42),np.full(q0,1.)],1));P=[pp-v*.03];p=pp.copy()
        for k in range(1,12): v=nor(v+np.stack([ab*s*.075,np.full(q0,(.150*(1-.45*k/11) if cima else -.070)),np.full(q0,-.026)],1));p=p+v*(L/11)[:,None];P.append(p.copy())
        PP.append(np.stack(P,1))
    P=np.concatenate(PP);m=len(P);o.update({nome+'_P':P.astype('f4'),nome+'_r0':np.full(m,ra,'f4'),nome+'_r1':np.full(m,.0006,'f4'),nome+'_tom':np.ones(m,'f4'),nome+'_cor':np.tile(np.array([.0022,.0016,.0013],'f4'),(m,1))});print(nome,m,'fios',np.linalg.norm(np.diff(P,axis=1),axis=2).sum(1).mean().round(2),'cm')
np.savez(T+'fios_ela_olho.npz',**o)
