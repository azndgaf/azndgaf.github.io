"""Fio a fio: python3 fios.py ela|ele. Sai /home/claude/tmp/ret/fios_<nome>.npz: por grupo, pontos (n,k,3) em cm no quadro da cabeça, raio na raiz e na ponta, tom."""
import numpy as np,sys
from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/jogo/campo/personagem/escultura');import zonas as Z
n=sys.argv[1];ELA=n=='ela';b=np.load(f'/home/claude/tmp/ret/base_{n}.npz');X,Q,N,F=[b[k].astype(float) if k!='F' else b[k] for k in 'XQNF'];rn=np.random.default_rng(11 if ELA else 12);sm=Z.sm
nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);OUT={}
hc=(X[:,1]>-17);KH=cKDTree(Q[hc]);QH,NH=Q[hc],N[hc]
def sup(p): d,i=KH.query(p,k=4);w=1/(d+.02);w/=w.sum(-1,keepdims=True);nn=nor((NH[i]*w[...,None]).sum(-2));q=(QH[i]*w[...,None]).sum(-2);return q,nn,((p-q)*nn).sum(-1)
fc=X[F].mean(1);ar=np.linalg.norm(np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]]),axis=1)/2
def raizes(peso,m):
    p=np.clip(peso,0,None)*ar;i=rn.choice(len(F),m,p=p/p.sum());u,v=rn.random((2,m,1));f=F[i];mix=lambda A:(A[f[:,0]]*(1-u)*(1-v)+A[f[:,1]]*u*(1-v)+A[f[:,2]]*u*v+A[f[:,3]]*(1-u)*v)
    return mix(Q),nor(mix(N)),mix(X)
def ruido(p,f,s):          # ruído suave barato
    r=np.random.default_rng(s);o=0
    for _ in range(5): k=r.normal(0,f,3);o=o+np.sin(p@k+r.random()*6.28)
    return o/2.2
def mechas(P,nc,forca,perfil,al=1.):
    """aproxima cada fio do fio-guia da sua mecha"""
    m=len(P);c=rn.choice(m,nc,replace=False);mid=P.shape[1]//3;_,i=cKDTree(np.c_[P[c,0],P[c,mid]*.5]).query(np.c_[P[:,0],P[:,mid]*.5]);G=P[c][i];d=P-G;w=(forca[:,None] if np.ndim(forca) else forca)*perfil[None];return G+d*(1-w)[...,None],i
def poe(nome,P,r0,r1,tom): OUT.setdefault(nome,[]).append((P.astype('f4'),np.broadcast_to(r0,len(P)).astype('f4'),np.broadcast_to(r1,len(P)).astype('f4'),np.broadcast_to(tom,len(P)).astype('f4')))
x,y,z=fc.T;h=Z.linha(n,x,y,z);orelha=(np.abs(Q[F].mean(1)[:,0])>7.0)&(y<1.6)&(y>-7)&(z<-5.5)&(z>-11.5);couro=(h>-.6)&~orelha&(z>-22)
print('couro cm2',ar[(h>0)&~orelha].sum())
if ELA:
    K=22;bk=QH[(np.abs(QH[:,0])<.5)&(np.abs(QH[:,1]+3.4)<.4)];T=np.array([.25,-3.6,bk[:,2].min()-1.15]);print('prende em',T)
    RI=lambda z_:Z.RISCA-.35*sm(0,-9,z_)
    dr=np.abs(x-RI(z));w=couro*(1-sm(1.6,.6,y)*sm(-9.6,-8.2,z))*np.where(z>-9,sm(-.45,1.5,h+.55*ruido(fc,2.2,3)),sm(-.35,.55,h))*(1-.93*np.exp(-(dr/.075)**2)*(z>-10)*(y>4));R,Nr,Xr=raizes(w,62000);m=len(R);hh=Z.linha(n,*Xr.T)
    cam=rn.random(m)**1.6;P=np.zeros((m,K,3));P[:,0]=R-Nr*.05;p=R.copy();nn=Nr;lado=np.where(Xr[:,0]>RI(Xr[:,2]),1.,-1.);ini=np.linalg.norm(T-R,axis=1);frente=sm(-9,2,Xr[:,2])
    for k in range(1,K):
        s=k/(K-1);g=T-p;dist=np.linalg.norm(g,axis=1,keepdims=True);d=g/dist
        pt=np.exp(-np.abs(p[:,0]-RI(p[:,2]))/3.2)*sm(3.,6.,p[:,1])*sm(-13,-8,p[:,2]);d=d+np.stack([lado*1.25,-.25+0*lado,0*lado],1)*pt[:,None]
        d=d+np.stack([0*lado,.35*np.sin(s*np.pi)*sm(0,4,p[:,1]),0*lado],1)          # não despenca na orelha: passa por cima dela
        d=nor(d-nn*(d*nn).sum(1,keepdims=True)*.97);resta=(K-k);p=p+d*(dist*1.10/np.maximum(resta,1));q,nn,_=sup(p)
        hal=(.05+.42*cam+.38*sm(3,8,p[:,1])*sm(-1,-9,p[:,2])*cam**.5)*np.minimum(1,s*5)*(1+.35*ruido(p*[1,1,1],.5,8));p=q+nn*hal[:,None];P[:,k]=p
    # chega no elástico: cada fio guarda o seu lugar no feixe
    a=P[:,K-5]-T;ang=np.arctan2(a[:,1],a[:,0])+rn.normal(0,.35,m);ra=.78*np.sqrt(rn.random(m)*.75+.25*cam);an=np.stack([np.cos(ang)*ra,np.sin(ang)*ra,0*ra],1);w=sm(.70,1.,np.linspace(0,1,K))[None,:,None];P=P*(1-w)+(T+an)[:,None]*w
    P=P+np.cumsum(rn.normal(0,.016,(m,K,3)),1)*np.sin(np.linspace(0,1,K)*np.pi)[None,:,None];P,_=mechas(P,3400,.50,np.sin(np.linspace(0,1,K)*np.pi)**.6);P,ic=mechas(P,620,.62,np.sin(np.linspace(0,1,K)*np.pi)**.5)
    # cabelo molhado junta em mecha: umas altas, outras fundas, com sulco entre elas
    _q,_n,_=sup(P.reshape(-1,3));_n=_n.reshape(P.shape);alt=(rn.random(620)**1.4*.34-.05)[ic];cen=np.zeros((620,K,3));np.add.at(cen,ic,P);cen/=np.bincount(ic,minlength=620)[:,None,None].clip(1);lg=np.linalg.norm(P-cen[ic],axis=2);env=np.sin(np.linspace(0,1,K)*np.pi)**.7;P=P+_n*((alt[:,None]-np.minimum(lg,.5)**2*.9)*env[None])[...,None];_q,_n,_d=sup(P.reshape(-1,3));P=(P.reshape(-1,3)+_n*np.maximum(0,.03-_d)[:,None]).reshape(P.shape)
    # rabo
    KT=20;L=rn.normal(27,2.6,m).clip(15,33)*np.where(rn.random(m)<.12,rn.uniform(.45,.9,m),1);t=np.linspace(0,1,KT)[1:];cx=lambda s_:T[0]+1.6*sm(3,20,s_)+.35*np.sin(s_*.33);cy=lambda s_:T[1]-np.where(s_<2.2,.30*s_*s_/2.2,.33+(s_-2.2)*.965);cz=lambda s_:T[2]-1.9*(1-np.exp(-s_/1.5))-3.4*sm(2,13,s_)
    S=L[:,None]*t[None];esp=np.interp(S,[0,1.2,5,12,20,33],[1,1.5,2.35,2.3,1.7,.75]);wv=.42*np.sin(S*.42+ruido(R,1.3,21)[:,None]*3.)*sm(1.5,8,S)+.16*np.sin(S*1.3+ruido(R,2.2,22)[:,None]*4)*sm(1.5,6,S);TL=np.stack([cx(S)+an[:,0:1]*esp+wv,cy(S)+an[:,1:2]*esp*sm(4,0,S),cz(S)-an[:,1:2]*esp*sm(0,4,S)+wv*.6],-1)
    TL,_=mechas(TL,170,.70,np.linspace(0,1,KT)[1:]**.8);TL,_=mechas(TL,34,.38,np.linspace(0,1,KT)[1:]);tom=1+.10*ruido(R,1.4,31)+rn.normal(0,.10,m)
    poe('cabelo',np.concatenate([P,TL],1),.0036,.0022,tom)
    OUT['elastico']=T
    # mechas que escapam: na têmpora e na testa, molhadas, cada uma com o seu rumo
    KS=22
    def solta(x0,f0,L0,q0,abre,vira,cola=0.):
        # raiz na linha do cabelo no ângulo f0 (graus, + esquerda dela)
        c_=np.nonzero((np.abs(np.degrees(np.arctan2(x,z+7.5))-f0)<3.0)&(np.abs(h-x0)<.45)&(z>-12))[0];w=np.zeros(len(F));w[c_]=1;R,Nr,Xr=raizes(w,q0);m=len(R);L=L0*rn.uniform(.72,1.05,m);sg=np.sign(f0);p=R.copy();v=nor(Nr*.40+np.array([sg*.22,.32,.35]));P=[R-Nr*.04];fase=rn.random()*6
        for k in range(1,KS):
            s=k/(KS-1);v=nor(v+np.array([sg*vira*.10*np.cos(s*4.5+fase),-.42,.05*np.sin(s*5+fase)])+rn.normal(0,.018,(m,3)));p=p+v*(L/(KS-1))[:,None];q,nn,d=sup(p);fo=np.where(d<.10+.10*s,.10+.10*s-d,0.);p=p+nn*fo[:,None]-nn*(np.clip(d-.12,0,.35)*cola)[:,None];v=nor(v+nn*np.minimum(0,-(v*nn).sum(1))[:,None]*(d<.25)[:,None]);P.append(p.copy())
        P=np.stack(P,1);tt=np.linspace(0,1,KS);on_=np.sin(tt*rn.uniform(7,13)+rn.random()*6)*sm(.12,.8,tt)*rn.uniform(.15,.42);P=P+np.stack([on_*rn.choice([-1,1]),0*on_,np.cos(tt*rn.uniform(6,11))*sm(.1,.8,tt)*.22],1)[None]+(rn.normal(0,1,(m,1,3))*.22*sm(.25,1,tt)[None,:,None]);P,_=mechas(P,max(2,q0//14),.80,np.linspace(0,1,KS)**.55);P,_=mechas(P,1,abre*.75,np.linspace(0,1,KS)**.8);poe('solto',P,.0034,.0016,1+rn.normal(0,.08,m))
    for a in((.3,64,19,46,.55,1.0,.3),(.2,-66,16,38,.5,-.8,.3),(.5,54,21,30,.6,.35,.1),(.2,-55,18,28,.6,-.3,.1),(.15,38,13,18,.5,1.2,.5),(.15,-34,15,22,.55,1.0,.5),(.1,71,9,24,.4,.5,.6),(.1,-71,10,24,.4,.6,.6),(.2,20,8,9,.5,1.5,.7),(.2,-15,10,8,.5,-1.4,.7),(.4,47,17,7,.3,-.4,.1),(.3,-48,16,6,.3,.4,.1),(.3,-62,12,10,.3,1.4,0),(.3,60,14,9,.3,-1.5,0)): solta(*a)
    # fio curto da borda e fio rebelde
    w=couro*np.exp(-((h-.15)/.40)**2)*(z>-13);R,Nr,Xr=raizes(w,2600);m=len(R);d=T-R;d=nor(nor(d-Nr*(d*Nr).sum(1,keepdims=True))+np.stack([np.sign(Xr[:,0])*.5,0*R[:,0]-.1,0*R[:,0]],1)+rn.normal(0,.30,(m,3)));L=rn.uniform(.4,2.4,m);v=nor(d+Nr*rn.uniform(.10,.65,m)[:,None]);P=[R-Nr*.03];p=R.copy();cv=rn.normal(0,.16,(m,3))
    for k in range(1,8): v=nor(v+cv-np.array([0,.05,0]));p=p+v*(L/7)[:,None];q,nn,e=sup(p);p=p+nn*np.maximum(0,.03-e)[:,None];P.append(p.copy())
    poe('curto',np.stack(P,1),.0022,.0008,1.12)
    w=couro*sm(.5,2,h);R,Nr,Xr=raizes(w,600);m=len(R);d=T-R;d=nor(nor(d-Nr*(d*Nr).sum(1,keepdims=True))+rn.normal(0,.35,(m,3)));L=rn.uniform(2.5,8,m);v=nor(d+Nr*.35);P=[R];p=R.copy();cv=rn.normal(0,.07,(m,3))
    for k in range(1,12): v=nor(v+cv);p=p+v*(L/11)[:,None];q,nn,e=sup(p);al=.22+.22*np.sin(k/11*3);p=p+nn*np.maximum(0,al-e)[:,None];P.append(p.copy())
    poe('curto',np.stack(P,1),.0026,.0010,1.1)
else:
    f=np.degrees(np.arctan2(np.abs(x),z+7.5));on=.45*np.sin(x*2.3+1.)*np.sin(x*.9)+.25*np.sin(x*5.1)
    den=sm(-.45,1.05,h+on*(z>-4)+.45*ruido(fc,2.6,3));R,Nr,Xr=raizes(couro*den,72000);m=len(R);X_=Xr;hh=Z.linha(n,*Xr.T);f=np.degrees(np.arctan2(np.abs(X_[:,0]),X_[:,2]+7.5))
    alto=X_[:,1]+np.interp(f,[0,55,75,100,140,180],[9,4,0,0,1.0,1.6])+.35*ruido(X_,.7,5);L=np.interp(alto,[-6,-2.5,.5,2.5,4.5,6.2,8,10],[.08,.15,.30,.62,1.15,2.2,3.7,4.5])*rn.uniform(.70,1.12,m)*(1-.42*sm(2.2,6.5,X_[:,0]));frente=sm(-7,-1,X_[:,2])*sm(3.5,6,X_[:,1]);L=np.minimum(L,np.interp(hh,[-.3,.3,1.2,2.5],[.5,1.4,3.0,5.2])+3*(1-frente))
    topo=sm(1.2,3.2,L);K=16;rod=np.array([1.2,10.,-13.5]);v0=R-rod;v0=nor(v0-Nr*(v0*Nr).sum(1,keepdims=True));lado_=np.array([.95,.10,.42]);c=nor(v0*(1-.75*topo[:,None])+lado_*topo[:,None]*1.1+np.array([0,-.55,0])*(1-topo)[:,None]+np.stack([ruido(X_,.45,41),ruido(X_,.45,42)*.3,ruido(X_,.45,43)],1)*.32)
    v=nor(Nr*(.55+.55*topo*frente+.15*topo)[:,None]+c*.75+rn.normal(0,.10,(m,3)));p=R.copy();P=[R-Nr*.05];ca=rn.random(m)
    for k in range(1,K):
        s=k/(K-1);q,nn,d=sup(p);tg=nor(c-nn*(c*nn).sum(1,keepdims=True));v=nor(v+tg*.17+np.array([0,-.10,0])*topo[:,None]*(1.2*s+.2)+np.stack([ruido(p,.9,51),ruido(p,.9,52),ruido(p,.9,53)],1)*.05*topo[:,None]);p=p+v*(L/(K-1))[:,None];q,nn,d=sup(p);mi=(.03+.85*ca*topo*np.minimum(1,s*2.2)+.10*topo*s);fo=np.maximum(0,mi-d);p=p+nn*(fo*.55)[:,None];P.append(p.copy())
    P=np.stack(P,1);t=np.linspace(0,1,K);P=P+(rn.normal(0,1,(m,1,3))*.10*topo[:,None,None]*t[None,:,None]**1.5);P,_=mechas(P,2600,.60*topo*rn.uniform(.5,1.15,m)+.05,t**.9);P,_=mechas(P,420,.30*topo,t**1.2);poe('cabelo',P,np.where(topo>.3,.0037,.0033),.0018,1+.08*ruido(R,1.2,31)+rn.normal(0,.10,m))
    # fio rebelde: sai do penteado e pega a luz de trás
    i=np.nonzero(topo>.45)[0];i=rn.choice(i,1100,replace=False);G=P[i];jx=np.cumsum(np.cumsum(rn.normal(0,.010,(len(i),K,3)),1),1);G=G+jx+Nr[i][:,None]*(rn.uniform(.05,.85,len(i))[:,None]*t[None]**1.3)[...,None];poe('curto',G,.0028,.0010,1.12)
    # barba de três dias
    w=Z.barba(x,y,z);la=Z.labio(n,x,y,z);w=w*(1-sm(-.05,.05,la[0])*sm(-.05,.05,la[1])*la[2]);bo_=np.exp(-((np.abs(x)-1.4)/1.4)**2-((y+5.75)/.55)**2)*(z>0);qx=np.exp(-(x/2.2)**2-((y+10.2)/1.3)**2);w=w*(.42+.50*bo_+.65*qx+.35*np.clip(ruido(fc,1.1,61),-1,1))*(1-.45*np.exp(-((np.abs(x)-5.2)/1.4)**2-((y+5.6)/1.6)**2));R,Nr,Xr=raizes(w*(~orelha),21000);m=len(R);sx=np.sign(Xr[:,0]);pb=Xr[:,1]<-10.6
    d=np.stack([sx*np.where(np.abs(Xr[:,0])<3,.45,.05),np.where(pb,-.55,-1.),np.where(pb,.75,.25)],1)+rn.normal(0,.22,(m,3));d=nor(d-Nr*(d*Nr).sum(1,keepdims=True));L=rn.uniform(.10,.27,m);v=nor(d*.85+Nr*rn.uniform(.35,.75,m)[:,None]);P=[R-Nr*.02];p=R.copy()
    for k in range(1,4): v=nor(v+d*.12);p=p+v*(L/3)[:,None];P.append(p.copy())
    poe('barba',np.stack(P,1),rn.uniform(.0038,.0058,m),.0020,1+rn.normal(0,.22,m)+.5*(rn.random(m)<.05))
# sobrancelha
sb,ax_,rr=Z.sobr(n,x,y,z)
if ELA: sb=sb*(1-.92*np.exp(-((x+.35*(y-1.6)-Z.FALHA[0])/Z.FALHA[1])**4))
R,Nr,Xr=raizes(sb*(.45+.75*sm(1.2,2.4,np.abs(x)))*(h<0),1050 if ELA else 1450);m=len(R);_,ax,rr=Z.sobr(n,*Xr.T);sx=np.sign(Xr[:,0]);g=np.radians(np.interp(ax,[1.0,1.6,2.4,3.4,4.6,5.6],[82,66,38,14,-8,-26])-np.clip(rr,-1,1)*np.interp(ax,[1,2.5,4],[4,26,16])+rn.normal(0,9,m))
d=np.stack([sx*np.cos(g),np.sin(g),0*g],1);d=nor(d-Nr*(d*Nr).sum(1,keepdims=True));L=np.interp(ax,[1,1.8,3.2,4.6,5.6],[.42,.72,.86,.70,.42])*rn.uniform(.65,1.1,m)*(1 if ELA else 1.08);v=nor(d+Nr*rn.uniform(.22,.55,m)[:,None]);P=[R-Nr*.02];p=R.copy();cu=np.stack([sx*.0,-.05-.05*np.clip(rr,-1,1),0*g],1)
for k in range(1,8): v=nor(v+d*.10+cu);p=p+v*(L/7)[:,None];q,nn,e=sup(p);p=p+nn*np.maximum(0,.022-e)[:,None]-nn*np.clip(e-.10,0,.05)[:,None];P.append(p.copy())
P=np.stack(P,1);P,_=mechas(P,260,.45,np.linspace(0,1,8));poe('sobrancelha',P,.0036,.0010,1+rn.normal(0,.12,m))
# cílio
for i,s in((0,1),(1,-1)):
    c,Ro,u=b[f'c{i}'],float(b[f'R{i}']),b[f'u{i}']
    for cima,q0,L0 in((1,150,1.02 if ELA else .80),(0,78,.52 if ELA else .44)):
        yy,zz=b[f'y{i}{cima}'],b[f'z{i}{cima}'];uu=np.sort(rn.uniform(u[4],u[-3],q0));px=c[0]+uu*s;pp=np.stack([px,c[1]+np.interp(uu,u,yy),c[2]+np.interp(uu,u,zz)+.02],1);q,nn,_=sup(pp+[0,.05 if cima else -.05,.06]);pp=pp+np.stack([0*uu,np.full(q0,.035 if cima else -.03),np.full(q0,.05)],1)+rn.normal(0,.012,(q0,3))
        t_=(uu-u[0])/(u[-1]-u[0]);ab=(t_-.42)*1.25;L=L0*np.interp(t_,[0,.12,.45,.8,1],[.40,.62,.92,1.05,.75])*rn.uniform(.72,1.08,q0);sy=1 if cima else -1;v=nor(np.stack([ab*s,np.full(q0,-.16*sy if cima else -.42),np.full(q0,1.)],1));P=[pp-v*.03];p=pp.copy()
        for k in range(1,10): v=nor(v+np.stack([ab*s*.05,np.full(q0,(.155 if cima else -.075)*(1 if ELA else .72)),np.full(q0,-.03)],1));p=p+v*(L/9)[:,None];P.append(p.copy())
        P=np.stack(P,1);P,_=mechas(P,q0//4,.72,np.linspace(0,1,10)**1.1);poe('cilio',P,.0050 if cima else .0036,.0008,1.)
# penugem
w=(h<-.2)*(y>-13)*(z>-9)*~orelha*(1-Z.labio(n,x,y,z)[2]*(Z.labio(n,x,y,z)[0]>0)*(Z.labio(n,x,y,z)[1]>0))*(np.hypot(np.abs(x)-3.3,y*1.6)>1.5);R,Nr,Xr=raizes(w*(.5+.8*sm(3,6,np.abs(x))),26000);m=len(R);d=np.stack([np.sign(Xr[:,0])*.6,-1+0*Xr[:,0],-.1+0*Xr[:,0]],1)+rn.normal(0,.25,(m,3));d=nor(d-Nr*(d*Nr).sum(1,keepdims=True));L=rn.uniform(.10,.34,m);v=nor(d+Nr*.55);P=[R-Nr*.01];p=R.copy()
for k in range(1,4): v=nor(v+d*.2);p=p+v*(L/3)[:,None];P.append(p.copy())
poe('penugem',np.stack(P,1),.0011,.0004,1.)
o={}
for k,v in OUT.items():
    if k=='elastico': o[k]=v;continue
    ks={q[0].shape[1] for q in v}
    if len(ks)>1: mk=max(ks);v=[(np.stack([np.stack([np.interp(np.linspace(0,1,mk),np.linspace(0,1,q[0].shape[1]),q[0][i,:,a]) for a in range(3)],1) for i in range(len(q[0]))]).astype('f4'),*q[1:]) if q[0].shape[1]!=mk else q for q in v]
    for j,s in enumerate(('P','r0','r1','tom')): o[f'{k}_{s}']=np.concatenate([q[j] for q in v])
    print(k,o[f'{k}_P'].shape,'cm por fio',np.linalg.norm(np.diff(o[f'{k}_P'],axis=1),axis=2).sum(1).mean().round(2))
np.savez(f'/home/claude/tmp/ret/fios_{n}.npz',**o)
