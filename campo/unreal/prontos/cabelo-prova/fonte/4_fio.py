"""Cabelo dela, fio por fio. python3 fio.py saida.npz [escala do numero de fios]
Metros; x lado (+ = esquerda dela), -y frente, z alto, origem entre os olhos.
Cada fio e' marchado: sai do couro, segue o pente, pesa, bate no corpo. Depois junta em mecha grande, media e pequena."""
import numpy as np,sys
from scipy.ndimage import map_coordinates,gaussian_filter1d
from scipy.spatial import cKDTree
sai=sys.argv[1];ESC=float(sys.argv[2]) if len(sys.argv)>2 else 1
R=np.random.default_rng(27);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
c=np.load('cabeca.npz');V,T=c['V'],c['T'];g=np.load('sdf_roupa.npz');D,lo,h=g['D'],g['lo'],float(g['h']);GR=np.stack(np.gradient(D,h),0)
def am(A,p): return map_coordinates(A,((p-lo)/h).T,order=1,mode='nearest')
sd=lambda p:am(D,p)
def nor(p): return nz(np.stack([am(GR[k],p) for k in range(3)],-1))
def ruido(p,esc,s):      # ruido macio 3D barato
    q=np.random.default_rng(s);o=0
    for _ in range(6): w=q.normal(size=3)*esc;o=o+np.sin(p@w+q.uniform(0,6.28))
    return o/2.45
# ---------- linha do cabelo: angulo a partir da frente -> altura
A_=np.array([0,12,22,33,43,52,60,68,76,86,100,107,113,122,140,160,180]);Z_=np.array([.0575,.0590,.0615,.0655,.0610,.0480,.0290,.0080,-.0040,.0065,.0070,-.0100,-.0360,-.0560,-.0660,-.0710,-.0690])
ang=lambda p:np.degrees(np.arctan2(np.abs(p[...,0]),-(p[...,1]-.075)))
zl=lambda a:np.interp(a,A_,Z_)
P3=V[T];ar=np.linalg.norm(np.cross(P3[:,1]-P3[:,0],P3[:,2]-P3[:,0]),axis=1)/2
def sorteia(n,peso=None):
    t=R.choice(len(T),n,p=ar_/ar_.sum());u=R.random((n,2));f=u.sum(1)>1;u[f]=1-u[f];return P3[t,0]+(P3[t,1]-P3[t,0])*u[:,:1]+(P3[t,2]-P3[t,0])*u[:,1:]
ce=P3.mean(1);ar_=ar*((ce[:,2]>-.085)&(ce[:,2]>zl(ang(ce))-.02))
S=sorteia(700000);S=S[(np.abs(S[:,0])<.0835)|(S[:,2]>.006)]      # orelha nao tem cabelo
borda=S[np.abs(S[:,2]-zl(ang(S)))<.0006];kb=cKDTree(borda)
def dist(p): d,_=kb.query(p,workers=-1);return np.where(p[:,2]>zl(ang(p)),d,-d)
# ---------- risca de lado (esquerda dela), que nao e' reta, e redemoinho na coroa
Yp=np.linspace(-.03,.108,60);Xp=np.interp(Yp,[-.03,.0,.04,.08,.108],[.0325,.031,.0285,.022,.011])+.0011*np.sin(Yp*160+.6)+.0007*np.sin(Yp*410);Zp=np.interp(Yp,[-.03,.0,.03,.075,.108],[.06,.083,.101,.107,.104]);LP=np.stack([Xp,Yp,Zp],1);kr=cKDTree(LP)
def risca(p): d,i=kr.query(p,workers=-1);return d,i,p-LP[i]
def lado(p): return np.where(p[:,1]<.108,np.sign(p[:,0]-np.interp(p[:,1],Yp,Xp)),np.sign(p[:,0]-.011))
d=dist(S);dr,_,_=risca(S);frente=sm(75,40,ang(S))
linha=d+.0034*ruido(S,330,1)+.0020*ruido(S,1100,2)
dens=sm(-.0005,.013,linha)**1.2*(1+.75*frente*sm(.03,.005,d)+.8*sm(.016,.004,dr)+1.1*np.exp(-(np.linalg.norm(S-[.011,.112,.104],axis=1)/.02)**2))*np.where(ang(S)>105,1-.3*sm(.09,.03,d),1)
dens*=1-.93*sm(.0012,.0004,dr+.0004*ruido(S,900,3))*sm(.085,.060,S[:,1])      # o risco do pente: quase sem raiz
N=int(39500*ESC);X=S[R.choice(len(S),N,replace=False,p=dens/dens.sum())]
def marcha(X,K,solto=0.,curto=None,H=.006):
    n=len(X);lk=ruido(X,190,31);nr=nor(X);dr,_,v=risca(X);ld=lado(X);a=ang(X);dl=np.clip(dist(X),0,1)
    fr=sm(70,25,a);u=np.clip(dr*0+sm(.10,.0,dr),0,1);cam=np.clip((.12+.88*R.random(n)**.8)*(.40+.45*u+.15*ruido(X,260,5)),0,1)      # enche a camada de baixo a cima, nao so' a casca
    tuck=(ld>0)&(X[:,1]<.122)&(X[:,2]>-.002);esc=tuck&(a>50)&(a<66)&(dl<.011)&(ruido(X,300,8)>.35);tuck&=~esc
    alvo=np.stack([np.full(n,.080),.108+.010*R.random(n)+.030*sm(.06,.12,X[:,1]),.008+.045*np.clip(sm(.0,.075,X[:,2])*.75+.25*cam,0,1)],1)
    pent=nz(np.stack([v[:,0],v[:,1],v[:,2]*0],1)+nr*0);pent[dr<.002,0]=ld[dr<.002]
    th=np.radians(28)*sm(.045,.0,np.linalg.norm(X-[.011,.112,.104],axis=1));pent=np.stack([pent[:,0]*np.cos(th)-pent[:,1]*np.sin(th),pent[:,0]*np.sin(th)+pent[:,1]*np.cos(th),0*th],1)
    pent[:,1]+=np.where(ld<0,.34-.20*sm(.025,.0,dl)*(lk>.2),.5)*fr;pent[:,1]=np.maximum(pent[:,1],np.where((ld<0)&(X[:,1]>.03),.16+.25*sm(.06,.10,X[:,1]),-1));pent=nz(pent+R.normal(0,.05,(n,3)))
    tg=lambda w,nn:w-(w*nn).sum(-1,keepdims=True)*nn
    baixo=lambda w,nn,p:w+np.array([0,0,-1.])*(np.clip(1-nn[:,2],0,1)*np.where(tuck,.0,1-.93*fr*sm(-.075,-.060,p[:,0])))[:,None]
    levanta=.55+.50*sm(.03,.0,dr)*sm(.10,.075,X[:,1])+.25*fr*sm(.02,.004,dl)*(ld<0)+R.normal(0,.10,n)
    levanta=np.where(tuck,.30+.3*sm(.02,.0,dr),levanta);levanta=np.where(a>110,.32+.12*sm(.03,.0,dr),levanta)
    d=nz(nz(tg(np.where(tuck[:,None],nz(alvo-X),baixo(pent,nr,X)),nr))+nr*np.maximum(levanta,.12)[:,None]*(1+solto));P=np.empty((n,K,3));P[:,0]=X-nr*.0008;p=X.copy();pes=R.normal(1,.12,n)
    fim=np.zeros(n)
    for k in range(1,K):
        s=k*H;dn=sd(p);nn=nor(p);ativo=sm(.02,.055,np.full(n,s));co=np.where(tuck[:,None],nz(alvo-p),baixo(pent,nn,p))
        co=tg(co,nn);pas=np.where(tuck,sm(.090,.102,p[:,1]),np.where((ld<0)&(fr>.25),sm(-.052-.007*lk,-.066-.005*lk,p[:,0]),sm(.075,.15,s)))[:,None];fim=np.maximum(fim,pas[:,0]);pas=fim[:,None]
        forca=(1-pas)*np.where(tuck,75,38)[:,None]*co*(.35 if solto else 1)
        alto=sm(.02,.075,p[:,2]);teto=np.where(tuck,.0022+(.0050+.0060*alto)*cam*(1-.55*sm(.05,.075,p[:,1])*sm(.11,.10,p[:,1])),.0025+(.0140+.0035*alto)*cam)*np.where(p[:,2]<-.12,.55+.5*cam,1)
        solta=np.clip((dn-teto-.001)/.010,0,1.3)*sm(-.045,.015,p[:,2])*(1-solto);forca=forca-nn*(solta*50)[:,None]
        gv=np.array([0,0,-1.])*((9+26*ativo)*pes*(1-.85*np.where(tuck,1-fim,0))*(1-(.45+.45*fr)*(1-fim)*(~tuck))*(1-.62*solto))[:,None]
        fora=np.stack([p[:,0],p[:,1]-.08,0*s*p[:,0]],1);fora=nz(fora)*(1.2*sm(-.09,-.16,p[:,2]))[:,None]
        d=nz(d+H*(forca+gv+fora));q=p+H*d
        off=np.minimum(.0004+.24*s,teto);e=sd(q);m=e<off
        if m.any(): q[m]+=nor(q[m])*(off[m]-e[m])[:,None];
        d2=nz(q-p);q=p+H*d2;d=nz(.35*d+.65*d2);P[:,k]=q;p=q
    return P,dict(cam=cam,tuck=tuck,esc=esc,ld=ld,ang=a,dl=dl,dr=dr,nr=nr)
K=72;H=.006;B,I=marcha(X,K)
s=np.arange(K)*H;print('marchou',B.shape)
# ---------- tres tamanhos de mecha
chave=np.c_[X/np.array([1,1,1]),I['ld']*.05*(X[:,1]<.11),I['tuck']*.05,I['esc']*.09]
def mecha(n,desvio): 
    i=R.choice(N,int(n*ESC**.5),replace=False);k=cKDTree(chave[i]);_,j=k.query(chave+R.normal(0,desvio,chave.shape),workers=-1);return i[j],j
c1,j1=mecha(150,.0025);c2,j2=mecha(1300,.0014);c3,j3=mecha(7500,.0008);j2=j2[c3];c2=c2[c3];j1=j1[c2];c1=c1[c2];erra=R.random(N)<.07
r1=R.random(N)[j1];r2=R.random(N)[j2]
puxa=lambda P,c,w:P+(P[c]-P)*w
w=lambda a,b,t,q:(q[:,None]*sm(a,b,s)[None]*t)[...,None]
P=B.copy()
# ---------- onda: comeca na altura da orelha, cada mecha com a sua
def eixos(P):
    t=nz(np.gradient(P,axis=1));f=np.stack([P[...,0],P[...,1]-.075,.35*np.maximum(P[...,2],0)],-1);f=nz(f-(f*t).sum(-1,keepdims=True)*t);return t,np.cross(t,f),f
t,b,f=eixos(P);q=R.random((6,N));alt=P[...,2];ini=sm(.05,-.09,alt)*sm(.05,.13,s)
desce=np.where((alt<.03).any(1),(alt<.03).argmax(1),0)*H;sr=s[None]-desce[:,None]      # a onda se conta a partir da altura da orelha
viz=2.7*ruido(X,48,21)+1.0*ruido(X,150,22)                                                    # vizinhas ondulam quase juntas
lm=(.104+.016*ruido(X,45,23)+.034*(q[0][j1]-.5)+.012*(q[0][j2]-.5))[:,None];f1=2*np.pi*sr/lm+viz[:,None]+(2.6*(q[4][j1]-.5)+.8*(q[4][j2]-.5))[:,None]
fr_=(I['ang']<75)&(I['ld']<0);amp=.0128*(.30+1.0*q[1][j1]+.25*q[1][j2])
a1=np.where(fr_[:,None],(amp*1.3)[:,None]*sm(.075,-.05,alt)*sm(.05,.13,s),amp[:,None]*ini)      # na frente a onda comeca na maca do rosto
f2=2*np.pi*sr/(.058+.03*q[2][j2])[:,None]+(6.28*q[3][j2])[:,None];a2=(.0013*(.1+1.3*q[3][j2]**2))[:,None]*sm(.05,-.08,alt)*sm(.03,.10,s)
f3=2*np.pi*(s[None]/R.uniform(.025,.08,N)[:,None]+q[5][:,None]);a3=(.00020*R.gamma(2,.6,N))[:,None]*sm(.015,.09,s)
P=P+b*(a1*np.sin(f1)+a2*np.sin(f2)+0)[...,None]+f*(.6*a1*np.cos(f1)+.7*a2*np.cos(f2)+0)[...,None]
P=puxa(P,c1,w(.06,.24,.66,.45+.65*r1)*np.where(erra,.3,1)[:,None,None]);P=puxa(P,c2,w(.03,.20,.80,(.6+.45*r2)*np.where(erra,.15,1)));P=puxa(P,c3,w(.01,.12,.55,.6+.5*R.random(N)))
P=P+b*(a3*np.sin(f3))[...,None]+f*(a3*np.cos(1.3*f3))[...,None]
# ---------- marca do elastico: ela prendeu de manha
zel=-.050+.026*(R.random(N)[j1]-.5)[:,None]+.012*(R.random(N)[j2]-.5)[:,None];tras=sm(70,120,ang(P[:,0]))[:,None];P=P-f*(.0045*tras*np.exp(-((P[...,2]-zel)/.011)**2)*sm(.03,.08,s))[...,None]+f*(.0025*tras*np.exp(-((P[...,2]-zel+.032)/.018)**2))[...,None]
def resolve(P,min_):
    n,k,_=P.shape;q=P[:,1:].reshape(-1,3);e=sd(q);o=np.repeat(min_,k-1)*np.tile(np.minimum(1,.15+np.arange(1,k)/9),n);m=e<o;q[m]+=nor(q[m])*(o[m]-e[m])[:,None];P[:,1:]=q.reshape(n,k-1,3);return P
P=resolve(P,.0008+.0050*I['cam'][c2]);r0=P[:,:1].copy();P[:,1:]=gaussian_filter1d(P,1.3,axis=1)[:,1:];P[:,:1]=r0
# ---------- tesoura: clavicula, quatro meses depois
zc=-.226+.046*I['cam']+.050*sm(60,20,I['ang'])*(I['ld']<0)*sm(.05,.01,I['dl'])+.034*(R.random(N)[j2]-.5)+.026*(R.random(N)[j1]-.5)+.012*R.exponential(.6,N)
L=np.where((P[...,2]<zc[:,None]).any(1),(P[...,2]<zc[:,None]).argmax(1),K-1);L=np.minimum(L,(R.normal(.375,.018,N)/H).astype(int));quebr=R.random(N)<.05;L=np.where(quebr,(L*R.uniform(.45,.95,N)).astype(int),L);L=np.clip(L,8,K-1)
def corta(P,L,kk):      # cada fio com kk pontos no seu proprio comprimento
    a=np.linspace(0,1,kk)[None]*L[:,None];i=np.minimum(a.astype(int),P.shape[1]-2);w=(a-i)[...,None];r=np.arange(len(P))[:,None];return P[r,i]*(1-w)+P[r,i+1]*w
pk_=np.clip((s[None]-(L*H)[:,None]+.075)/.075,0,1)**1.3;wp=(pk_*(.80*np.where(erra,.1,1)*(.5+.6*r2))[:,None]).clip(0,.9)[...,None]      # ponta fecha em bico
P=P+(P[c2]-P)*wp
out={};massa=corta(P,L,46)
tom=np.clip(R.normal(0,.045,N)+.05*(R.random(N)[j2]-.5)+.03*(R.random(N)[j1]-.5),-.16,.12)
out.update(massa_P=massa,massa_r=.0000355*R.normal(1,.10,N).clip(.75,1.3)*(1-.35*sm(.012,.0,I['dl'])),massa_t=tom+.10*sm(.010,.0,I['dl'])*sm(80,60,I['ang']),massa_m=j2)
# ---------- penugem da testa e da nuca: fino, curto, claro, cada um para um lado
dd=dens*0+sm(-.0065,.0005,linha)*sm(.013,.002,linha)*(.25+sm(85,60,ang(S))+.5*sm(120,150,ang(S)));n=int(2900*ESC);xb=S[R.choice(len(S),n,replace=False,p=dd/dd.sum())]
pb,ib=marcha(xb,28,.25,H=.0022);tt=np.linspace(0,1,28)[None,:,None];gira=R.normal(0,1,(n,1,3))*.006*tt**1.6;pb=resolve(pb+gira,np.full(n,.0004));lb=np.clip(R.gamma(3.2,2.6,n)*(.55+1.0*sm(-.002,.006,ib['dl'])),3,27).astype(int)
out.update(penugem_P=corta(pb,lb,14),penugem_r=R.uniform(.000011,.000021,n),penugem_t=R.uniform(.10,.30,n),penugem_m=np.arange(n)+10**6)
# ---------- soltos: 3%, quebram o contorno
n=int(1050*ESC);i=R.choice(N,n,replace=False);ps=P[i].copy();_,_,fs=eixos(ps);bs=R.normal(0,1,(n,1,3));g_=sm(.03,.26,s)[None,:,None];on=np.sin(2*np.pi*(s[None]/R.uniform(.08,.22,n)[:,None]+R.random(n)[:,None]))[...,None]
ps+=fs*(np.minimum(R.exponential(.009,n),.026)[:,None,None])*g_*(1+.7*on)+bs*.006*g_*(1+on);ps=resolve(ps,np.full(n,.004));Ls=np.clip((L[i]*R.uniform(.55,1.03,n)).astype(int),10,K-1)
pk=np.exp(-(dr/.03)**2)+.35*sm(.02,.06,d);xk=S[R.choice(len(S),int(260*ESC),replace=False,p=(pk*dens)/(pk*dens).sum())];pc,_=marcha(xk,46,.35,H=.0016);nn=len(xk);pc+=R.normal(0,1,(nn,1,3))*.007*np.linspace(0,1,46)[None,:,None]**2;pc=resolve(pc,np.full(nn,.002));Lc=R.integers(9,45,nn)
out.update(solto_P=np.concatenate([corta(ps,Ls,46),corta(pc,Lc,46)]),solto_r=np.r_[R.uniform(.000024,.000034,n),R.uniform(.000016,.000026,nn)],solto_t=np.r_[R.normal(.04,.05,n),R.uniform(.03,.14,nn)],solto_m=np.arange(n+nn)+2*10**6)
gi=np.unique(c2);out.update(guia_P=massa[gi],guia_r=out['massa_r'][gi],guia_t=tom[gi],guia_m=j2[gi])
np.savez(sai,**{k:v.astype('f4') if v.dtype.kind=='f' else v.astype('i4') for k,v in out.items()});print({k:v.shape for k,v in out.items() if k.endswith('_P')},'fios',sum(len(v) for k,v in out.items() if k.endswith('_P')))
# pele do couro: quanto escurece (raiz por baixo)
dv=dist(V.copy());np.save('couro.npy',(sm(-.001,.012,dv)*(V[:,2]>zl(ang(V)))*((np.abs(V[:,0])<.0835)|(V[:,2]>.006))).astype('f4'))
