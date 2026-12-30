"""Assa as folhas no UV de qualquer cabeça ou corpo. Roda fora da Unreal: pip install numpy opencv-python numba
  python assa_no_metahuman.py cabeca.obj ele2 pontos.json saida [4096] [melanina]
cabeca.obj: exportado da Unreal na pose de referência, em triângulos ou quadrados, com UV. Rode de novo com o corpo e os MESMOS pontos.
pontos.json, em cm, medidos no obj: {"lado":[1,0,0],"cima":[0,0,1],"frente":[0,-1,0],"olho":..,"nariz":..,"boca":..,"queixo":..,"pup":..,"meio":..,"ponta_nariz":..,"orelha":..}
  lado = para a esquerda DELE. olho, nariz (base), boca e queixo = altura. meio = no eixo do lado. ponta_nariz e orelha = no eixo da frente (a ponta é o número maior).
Já há um pontos.json pronto em ele2/ e ele3/, com as medidas do PC.
Sai: _cor.png (sRGB, pronta), _orm.png (R fundo do sulco, G roughness, B brilho de óleo), _normal.png (DirectX, tangente do UV), _pelo.png (R barba e raspado, G lábio, B raiz)."""
import numpy as np,cv2,json,sys,os; from numba import njit
A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A)
def obj(f):
    V,T,F,G=[],[],[],[]
    for l in open(f,errors='ignore'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': T.append([float(x) for x in p[1:3]])
        elif p[0]=='f':
            q=[x.split('/') for x in p[1:]]; a=[int(x[0]) for x in q]; b=[int(x[1]) for x in q]; a=[x-1 if x>0 else len(V)+x for x in a]; b=[x-1 if x>0 else len(T)+x for x in b]
            for i in range(1,len(a)-1): F.append((a[0],a[i],a[i+1])); G.append((b[0],b[i],b[i+1]))
    return np.array(V),np.array(T),np.array(F),np.array(G)
@njit(fastmath=True)
def raster(U,R,ti,ba):
    for t in range(len(U)):
        a,b,c=U[t]; x0=max(int(min(a[0],b[0],c[0])-1),0);x1=min(int(max(a[0],b[0],c[0])+2),R);y0=max(int(min(a[1],b[1],c[1])-1),0);y1=min(int(max(a[1],b[1],c[1])+2),R); d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-12: continue
        for y in range(y0,y1):
            for x in range(x0,x1):
                p=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/d; q=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/d
                if p>=-.002 and q>=-.002 and p+q<=1.002: ti[y,x]=t; ba[y,x,0]=p; ba[y,x,1]=q
nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def assa(V,T,F,G,quem,k,saida,R=4096,Mel=None):
    import cor
    Mel=Mel or json.load(open(A+f'/../{quem}/ficha.json'))['melanina']; L,C,D=[nor(np.array(k[x],float)) for x in('lado','cima','frente')]; sg=np.sign(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])@D)
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V); [np.add.at(N,F[:,i],n) for i in range(3)]; N=nor(N); c=V.mean(0)
    pn=V[(V@D).argmax()]; s=np.sign(N[(V@D).argmax()]@D); N*=s if s else 1      # se o obj veio do avesso, desvira
    x,z,f=V@L-k['meio'],V@C,V@D; E=640/k['pup']; O,Na,Bo,Q=k['olho'],k['nariz'],k['boca'],k['queixo']
    v=200+np.where(z>Na,1000+(O-z)/(O-Na)*450,np.where(z>Bo,1450+(Na-z)/(Na-Bo)*210,np.where(z>Q,1660+(Bo-z)/(Bo-Q)*440,2100+(Q-z)*E))); uf=1024+x*E; ul=200+(k['ponta_nariz']-f)*930/(k['ponta_nariz']-k['orelha'])
    U=T[G]; U=np.stack([(U[...,0]%1.0000001)*R-.5,(1-U[...,1]%1.0000001)*R-.5],-1); ti=np.full((R,R),-1,np.int32); ba=np.zeros((R,R,2),np.float32); raster(U,R,ti,ba); yy,xx=np.nonzero(ti>=0); t=ti[yy,xx]; b=np.c_[ba[yy,xx],1-ba[yy,xx].sum(1)]; mi=lambda a:(a[F[t]]*(b if a.ndim==1 else b[...,None])).sum(1)
    X_=np.stack([mi(uf),mi(ul),mi(v)],1).astype('f4'); Nn=nor(mi(N)); wf=sm(.12,.62,Nn@D)[:,None]; wl=sm(-.6,.6,mi(x))[:,None]; q=4096//2048
    def le(sf):
        o=[]
        for vi,co in(('frente',0),('esq',1),('dir',1)):
            i=cv2.imread(A+f'/../{quem}/T_{quem}_{vi}_{sf}.jpg').astype('f4'); e=i.shape[1]/2048; bl=cv2.GaussianBlur(cv2.resize(i,(128,256),interpolation=3),(0,0),7); H=len(X_); W=4096; m=np.zeros((-(-H//W),W,2),'f4'); m.reshape(-1,2)[:H]=X_[:,[co,2]]*e; s_=cv2.remap(i,m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).reshape(-1,3)[:H]; ex=m.reshape(-1,2)[:H]/e; fo=np.maximum(np.maximum(sm(90,20,ex[:,0]),sm(1958,2028,ex[:,0])),np.maximum(sm(60,8,ex[:,1]),sm(4030,4088,ex[:,1])))[:,None]; s2=cv2.remap(bl,m[...,0]/e/16,m[...,1]/e/16,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(-1,3)[:H]; o.append((s_*(1-fo)+s2*fo)[:,::-1]/255)      # fora da folha (ombro): a cor de perto, sem riscar
        return o[0]*wf+(o[1]*wl+o[2]*(1-wl))*(1-wf),o
    m,_=le('mse'); op,_=le('opp'); cc,_=le('ccl'); m,op,cc=[a.clip(0,1) for a in(m,op,cc)]
    c_=cor.le(cor.lut(),Mel*(m[:,0]/.78)**.85,.0094*(np.maximum(m[:,1],.02)/.135)**1.45); c_*=1-m[:,2:]*np.array([.24,.115,.035]); c_*=1-cc[:,:1]*np.array([.17,.24,.27]); c_*=1-cc[:,2:]*np.array([.46,.44,.38]); sr=np.where(c_<=.0031308,c_*12.92,1.055*np.maximum(c_,1e-6)**(1/2.4)-.055)
    # normal: da folha para o espaço da cabeça, e daí para a tangente do UV
    _,nn=le('n'); P=[]
    for i,(a,e) in enumerate(((L,1),(-D,1),(-D,1))): q=nn[i]*2-1; di=nor(a-Nn*(Nn@a)[:,None]); ba_=nor(-C-Nn*(Nn@-C)[:,None]); P.append(di*q[:,:1]+ba_*q[:,1:2]+Nn*q[:,2:])
    W=nor(P[0]*wf+(P[1]*wl+P[2]*(1-wl))*(1-wf)); e1,e2=V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]; u1,u2=T[G[:,1]]-T[G[:,0]],T[G[:,2]]-T[G[:,0]]; r=1/np.where(np.abs(u1[:,0]*u2[:,1]-u2[:,0]*u1[:,1])<1e-12,1e-12,u1[:,0]*u2[:,1]-u2[:,0]*u1[:,1]); tg=(e1*u2[:,1:]-e2*u1[:,1:])*r[:,None]; bt=(e2*u1[:,:1]-e1*u2[:,:1])*r[:,None]; tV=np.zeros_like(V);bV=np.zeros_like(V); [(np.add.at(tV,F[:,i],nor(tg)),np.add.at(bV,F[:,i],nor(bt))) for i in range(3)]; Tt=mi(tV); Tt=nor(Tt-Nn*(Tt*Nn).sum(1)[:,None]); Bt=np.cross(Nn,Tt); Bt*=np.sign((Bt*mi(bV)).sum(1))[:,None]; nt=np.stack([(W*Tt).sum(1),-(W*Bt).sum(1),(W*Nn).sum(1)],1)
    ma0=(ti>=0).astype('u1'); ke=np.ones((3,3),'u1')
    def sai(nome,a,vazio):
        I=np.zeros((R,R,3),'f4'); I[:]=vazio; I[yy,xx]=a; ma=ma0.copy()
        for _ in range(12): nm=cv2.dilate(ma,ke); no=(nm>0)&(ma==0); s_=cv2.blur(ma.astype('f4'),(3,3)); aa=cv2.blur(I*ma[...,None],(3,3)); I[no]=aa[no]/s_[no][:,None]; ma=nm
        cv2.imwrite(f'{saida}_{nome}.png',(I.clip(0,1)*255+.5).astype('u1')[...,::-1])
    sai('cor',sr,sr.mean(0)); sai('orm',np.stack([cc[:,0],(.63-.25*op[:,0]).clip(.25,1),op[:,0]],1),(0,.5,.4)); sai('normal',nt*.5+.5,(.5,.5,1)); sai('pelo',np.stack([op[:,2],cc[:,1],cc[:,2]],1),(0,0,0)); print('pronto',saida,len(yy),'pontos')
if __name__=='__main__': a=sys.argv; assa(*obj(a[1]),a[2],json.load(open(a[3])),a[4],int(a[5]) if len(a)>5 else 4096,float(a[6]) if len(a)>6 else None)
