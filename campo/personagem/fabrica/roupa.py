"""Costura as peças sobre o corpo médio (homem e mulher), simula o caimento e guarda presas à pele."""
from vejo import *
import scipy.sparse as sp, sys, pickle
from scipy.spatial import cKDTree
C_=ctypes.CDLL('/home/claude/tmp/pano.so'); pt=lambda a:a.ctypes.data_as(ctypes.c_void_p); cf=ctypes.c_float
z=np.load('/home/claude/tmp/monta.npz'); T0=np.concatenate([z['T_cab'],z['T_cor']]); nI=int(z['nI']); nPe=int((z['uI']<11248).sum())
H=json.loads(open('/home/claude/tmp/cab.json').read()); OS=H['ossos']; wi=np.fromfile('/home/claude/tmp/wi.bin','u1').reshape(-1,4); ww=np.fromfile('/home/claude/tmp/ww.bin','u1').reshape(-1,4)/255.
W=np.zeros((len(wi),len(OS))); np.add.at(W,(np.repeat(np.arange(len(wi)),4),wi.ravel()),ww.ravel()); wo=lambda *n:sum(W[:,OS.index(k)] for k in n)
corpos,info=solta([dict(S=base(sexo=0,altura=1.75,idade=32)),dict(S=base(sexo=1,altura=1.63,idade=32))],True); info=[json.loads(l) for l in info.strip().split('\n')]
def cana(P,A):
    """parâmetro 0..n ao longo de uma linha de juntas e distância a ela"""
    best=np.full(len(P),9.);s=np.zeros(len(P));ax=np.zeros((len(P),3))
    for i in range(len(A)-1):
        d=A[i+1]-A[i];L=np.linalg.norm(d);t=((P-A[i])@d)/L**2; tt=np.clip(t,-9 if i==0 else 0,9 if i==len(A)-2 else 1); q=np.linalg.norm(P-A[i]-tt[:,None]*d,axis=1);m=q<best;best[m]=q[m];s[m]=(i+tt)[m];ax[m]=d/L
    return s,best,ax
class Corpo:
    def __init__(s,k):
        P,o=corpos[k];s.P=P;s.N=normais(P,T0);s.J={b[0].replace('Bip01 ',''):np.array(b[1]) for b in info[k]['ossos']};J=s.J;s.sx='mf'[k]
        n=len(P);s.lado=np.sign(P[:,0]); s.braco=np.zeros(n);s.perna=np.zeros(n);s.eixo=np.tile([0,1.,0],(n,1)); wb=wo('L UpperArm','L Forearm','L Torce','L Hand','R UpperArm','R Forearm','R Torce','R Hand')+sum(wo(k) for k in OS if 'Finger' in k); wp=wo('L Thigh','L Calf','L Foot','L Toe0','R Thigh','R Calf','R Foot','R Toe0'); wc=wo('L Clavicle','R Clavicle'); s.wb,s.wp=wb,wp
        for sd,sg in(('L',1),('R',-1)):
            m=s.lado==sg if sg==1 else s.lado<=0
            a,_,ax=cana(P,[J[sd+' UpperArm'],J[sd+' Forearm'],J[sd+' Hand']]); b,_,bx=cana(P,[J[sd+' Thigh'],J[sd+' Calf'],J[sd+' Foot']]); s.braco[m]=a[m];s.perna[m]=b[m]; f=np.clip(wb*1.2,0,1)[:,None]; g=np.clip(wp*1.2,0,1)[:,None]; e=s.eixo*(1-f)*(1-g)+ax*f+bx*g; s.eixo[m]=(e/np.linalg.norm(e,axis=1,keepdims=True))[m]
        s.bb=wb>.5; s.dentro_mao=s.braco>1.98
        # tronco: altura relativa 0 (virilha) .. 1 (base do pescoço)
        s.y0=J['L Thigh'][1]-.055; s.y1=J['Neck'][1]; s.h=(P[:,1]-s.y0)/(s.y1-s.y0); s.cz=P[:,2]-J['Neck'][2]
CP=[Corpo(0),Corpo(1)]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def corta(P,T,f,at):
    """recorta a malha em f>0, criando vértice novo exatamente na borda. at: atributos por vértice"""
    f=np.where(np.abs(f)<1e-6,1e-6,f); nv=len(P); novo={}; Pn=[];An=[];b=[]
    def meio(i,j):
        k=(min(i,j),max(i,j))
        if k not in novo: t=f[i]/(f[i]-f[j]); novo[k]=nv+len(Pn); Pn.append((i,j,t))
        return novo[k]
    o=[]
    for a in T:
        s=f[a]>0; n=s.sum()
        if n==3:o.append(list(a))
        elif n:
            k=int(np.argmax(s if n==1 else ~s)); i,j,l=a[k],a[(k+1)%3],a[(k+2)%3]; p,q=meio(i,j),meio(i,l)
            if n==1:o.append([i,p,q])
            else:o+=[[p,j,l],[p,l,q]]
    I=np.array([x[0] for x in Pn],int);J_=np.array([x[1] for x in Pn],int);t=np.array([x[2] for x in Pn])
    ex=lambda A:np.concatenate([A,A[I]*(1-t).reshape((-1,)+(1,)*(A.ndim-1))+A[J_]*t.reshape((-1,)+(1,)*(A.ndim-1))]) if len(Pn) else A
    o=np.array(o); u=np.unique(o); m=-np.ones(nv+len(Pn),int);m[u]=np.arange(len(u)); return ex(P)[u],m[o],{k:ex(v)[u] for k,v in at.items()}
def refina(P,T,at,k=1):
    for _ in range(k):
        e={};n=len(P)
        def md(a,b):
            q=(min(a,b),max(a,b)); return e.setdefault(q,n+len(e))
        o=[]
        for a,b,c in T: x,y,w=md(a,b),md(b,c),md(c,a);o+=[[a,x,w],[x,b,y],[w,y,c],[x,y,w]]
        E=np.array(list(e.keys())); f=lambda A:np.concatenate([A,(A[E[:,0]]+A[E[:,1]])/2]); P=f(P);at={k_:f(v) for k_,v in at.items()};T=np.array(o)
    return P,T,at
def bordas(T):
    c={}
    for t in T:
        for i in range(3): c[(t[i],t[(i+1)%3])]=1
    return np.array([[a,b] for a,b in c if (b,a) not in c])
def laços(B):
    nx={a:b for a,b in B};L=[]
    while nx:
        a=next(iter(nx));l=[a]
        while l[-1] in nx:l.append(nx.pop(l[-1]))
        if len(l)>6:L.append(np.array(l[:-1]))
    return L
def viz(T,n):
    e=np.unique(np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1),axis=0);A=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr();return e,sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
def costura(c,nome,f,folga,longo,alisa=70,mar=.004,sub=1,grav=2.2,passos=110,fixa=None,dobra=.18,ruido=.35,seams=None,estica=1.):
    """f: função de recorte por vértice; folga: circunferência; longo: comprimento a mais (vira dobra)"""
    P,T=c.P,T0; n=len(P); at=dict(bar=np.eye(1)); 
    ok=(np.arange(n)<nPe)|(np.arange(n)>=nI); Tk=T[ok[T].all(1)]
    fv=np.where(ok,f(c),-1.); keep=(fv[Tk]>-.05).any(1)|(fv[Tk]>0).any(1); Tk=Tk[keep]; u=np.unique(Tk); m=-np.ones(n,int);m[u]=np.arange(len(u)); 
    src=sp.identity(n,format='csr')[u]
    at=dict(f=fv[u],eixo=c.eixo[u],cur=c.N[u],id=u.astype(float))
    # fonte por vértice: guarda (i,j,t) encadeado por matriz esparsa
    Pp=P[u];Tt=m[Tk]; F=np.where(np.abs(at['f'])<1e-6,1e-6,at['f'])
    # recorte com matriz
    nv=len(Pp);novo={};L=[];o=[]
    def meio(i,j):
        k=(min(i,j),max(i,j))
        if k not in novo:novo[k]=nv+len(L);t=np.clip(F[i]/(F[i]-F[j]),.02,.98);L.append((i,j,t))
        return novo[k]
    for a in Tt:
        s=F[a]>0;q=s.sum()
        if q==3:o.append(list(a))
        elif q:
            k=int(np.argmax(s if q==1 else ~s));i,j,l=a[k],a[(k+1)%3],a[(k+2)%3];p,r=meio(i,j),meio(i,l);o+=[[i,p,r]] if q==1 else [[p,j,l],[p,l,r]]
    o=np.array(o); rows=np.arange(len(L));I=np.array([x[0] for x in L]);J=np.array([x[1] for x in L]);t=np.array([x[2] for x in L]); X=sp.vstack([sp.identity(nv,format='csr'),sp.csr_matrix((np.r_[1-t,t],(np.r_[rows,rows],np.r_[I,J])),(len(L),nv))]).tocsr()
    uu=np.unique(o);mm=-np.ones(nv+len(L),int);mm[uu]=np.arange(len(uu));Tt=mm[o];S=(X[uu]@src).tocsr()
    for _ in range(sub):
        e=np.unique(np.sort(np.concatenate([Tt[:,[0,1]],Tt[:,[1,2]],Tt[:,[2,0]]]),1),axis=0);N=S.shape[0];ei={(a,b):N+i for i,(a,b) in enumerate(e)};g=lambda a,b:ei[(min(a,b),max(a,b))]
        Tt=np.array([q for a,b,d in Tt for x,y,w in [(g(a,b),g(b,d),g(d,a))] for q in([a,x,w],[x,b,y],[w,y,d],[x,y,w])]); r=np.arange(len(e)); S=sp.vstack([S,(sp.csr_matrix((np.full(2*len(e),.5),(np.r_[r,r],e.T.ravel())),(len(e),N))@S)]).tocsr()
    N=S.shape[0];x=S@P;nn=S@c.N;nn/=np.linalg.norm(nn,axis=1,keepdims=True);ax=S@c.eixo;ax/=np.linalg.norm(ax,axis=1,keepdims=True); val=lambda v:S@v
    e,A=viz(Tt,N); bd=np.zeros(N,bool);bd[np.unique(bordas(Tt))]=True; w=np.where(bd,.0,1.)[:,None]
    y=x+nn*.007
    for _ in range(alisa): y=y+.6*w*(A@y-y)
    d=((y-x)*nn).sum(1); y=y+nn*np.maximum(0,.004-d)[:,None]
    # comprimentos de repouso com folga por direção
    fc=folga(c,val) if callable(folga) else np.full(N,folga);fl=longo(c,val) if callable(longo) else np.full(N,longo)
    def rep(a,b): d=y[b]-y[a];ex=ax[a]+ax[b];ex/=np.linalg.norm(ex,axis=1,keepdims=True);pa=(d*ex).sum(1);pe=np.sqrt(np.maximum((d*d).sum(1)-pa**2,0));return np.sqrt((pa*(fl[a]+fl[b])/2)**2+(pe*(fc[a]+fc[b])/2)**2)
    op={}; 
    for a,b,d_ in Tt:
        for p,q,r in((a,b,d_),(b,d_,a),(d_,a,b)): op.setdefault((min(p,q),max(p,q)),[]).append(r)
    be=np.array([v for v in op.values() if len(v)==2]); E=np.concatenate([e,be]).astype('i4');L_=np.concatenate([rep(e[:,0],e[:,1]),rep(be[:,0],be[:,1])*.995]).astype('f4');K=np.concatenate([np.full(len(e),.95),np.full(len(be),dobra)]).astype('f4')
    g=np.random.default_rng(1);per=g.permutation(len(E)); E,L_,K=E[per].copy(),L_[per].copy(),K[per].copy()
    im=np.ones(N,'f4'); 
    if fixa is not None: im[fixa(c,val)]=0
    x0=(y).astype('f4').copy(); mg=(mar(c,val) if callable(mar) else np.full(N,mar)).astype('f4').copy()
    P2,T2=densa(c); n2=normais(P2,T2); bp=np.concatenate([P2]).astype('f4').copy();bn=n2.astype('f4').copy()
    C_.simula(N,pt(x0),pt(im),len(E),pt(E),pt(L_),pt(K),len(bp),pt(bp),pt(bn),pt(mg),passos,26,cf(grav),cf(.35),cf(ruido))
    x1=x0.astype(float)
    for _ in range(2): x1=x1+.35*w*(A@x1-x1)
    x1=x1-0*x; h=(x1[:,1].min(),x1[:,1].max()); print(f'{c.sx} {nome}: {N} vértices {len(Tt)} tri, y {h[0]:.2f}..{h[1]:.2f}, desvio médio {np.linalg.norm(x1-x,axis=1).mean()*100:.1f} cm')
    return dict(nome=nome,sx=c.sx,S=S,T=Tt,x=x1,x0=x,val=val,bd=bd,nn=nn)
DEN={}
def densa(c):
    if c.sx in DEN:return DEN[c.sx]
    ok=np.arange(len(c.P));keep=((T0<nPe)|(T0>=nI)).all(1);T=T0[keep]; Pq=c.P.copy(); e,A=viz(T,len(Pq)); w=(ss(.02,.2,c.h)*(c.wb<.3)*(c.h<.93)*.8)[:,None]
    for _ in range(44): Pq=Pq+w*(A@Pq-Pq)
    pe_=np.where((c.h>.55)&(c.h<.92)&(c.wb<.3),.30,.75); Pq=Pq+c.N*(np.maximum(0,((c.P-Pq)*c.N).sum(1))*pe_)[:,None]; P,T,_=refina(Pq,T,{},1);DEN[c.sx]=(P,T);return P,T
# ---------------- recortes ----------------
def gola(c,raio,frente,vfrente=0.):
    """distância à base do pescoço: gola careca, V, canoa"""
    J=c.J['Neck'];P=c.P;az=P[:,2]-J[2]-.012;x=P[:,0];y=P[:,1]-J[1]; r=np.sqrt((x/1.08)**2+(az/1.0)**2+(np.where(y>0,y*.8,y*.9))**2*0); hh=y-(raio-.07+(.034 if c.sx=='f' else 0)+.040*ss(.05,-.06,az)-frente*ss(-.02,.09,az)-vfrente*ss(.075,0,np.abs(x))*ss(0,.06,az)); return hh  # >0 acima da gola
def tronco(c,barra,manga,gl,cava=None):
    hy=c.h-barra; f=np.where(c.wb>.5,manga-c.braco,9); f=np.minimum(f*.27,hy*.5)
    if cava is not None: f=np.minimum(f,np.where(c.wb+wo('L Clavicle','R Clavicle')*0>.02,cava-np.abs(c.P[:,0]),9))
    f=np.minimum(f,-gl); f=np.where((c.wp>.5)&(c.perna>.45),-1,f); return f
def baixo(c,cos,comp): f=np.minimum((cos-c.h)*.5,(comp-c.perna)*.4); f=np.where(c.wb>.35,-1,f); f=np.where((c.wp<.5)&(c.h>-.2),(cos-c.h)*.5,f); return np.where(c.wb+wo('L Clavicle','R Clavicle')>.2,-1,f)
J_=lambda c:c.J

# ---------------- peças ----------------
cl=lambda v:np.clip(v,0,1)
def frenteP(c): return (c.P[:,2]>c.J['Spine1'][2]+.0)
def abre(c,f,larg):  # abertura na frente: larg(h) em metros
    return np.where(frenteP(c)&(c.wb<.5),np.minimum(f,np.abs(c.P[:,0])-larg(c.h)),f)
cos_=lambda k,e=.035:(lambda c,v:v(c.h)>k-e)
prende_gola=lambda g,e=.010:(lambda c,v:v(g(c))>-e)
G1=lambda c:gola(c,.022,.030); GV=lambda c:gola(c,.022,.030,.055); GC=lambda c:gola(c,.030,.026,.026); GR=lambda c:gola(c,.012,.060); GM=lambda c:gola(c,.026,.036)
mh=lambda a,b:(lambda c,v:np.where(v(c.h)<.45,b,a))
def fT(tr,ma): return lambda c,v:1.05+tr*ss(.85,.25,v(c.h))+ma*cl(v(c.wb))
MODELO={
 'camiseta':dict(f=lambda c:tronco(c,.09,.62,G1(c)),folga=fT(.10,.18),longo=1.03,mar=mh(.005,.011),fixa=prende_gola(G1),q='ambos'),
 'camiseta_larga':dict(f=lambda c:tronco(c,.05,.80,G1(c)),folga=fT(.20,.34),longo=1.05,mar=mh(.006,.013),fixa=prende_gola(G1),q='ambos'),
 'baby_look':dict(f=lambda c:tronco(c,.20,.36,GV(c)),folga=fT(.02,.05),longo=1.01,mar=mh(.003,.009),fixa=prende_gola(GV),q='ambos'),
 'regata':dict(f=lambda c:tronco(c,.12,.0,GR(c),cava=.150 if c.sx=='f' else .172),folga=fT(.06,0),longo=1.02,mar=mh(.004,.010),fixa=lambda c,v:(v(GR(c))>-.008)|(v(c.h)>.93),q='ambos'),
 'polo':dict(f=lambda c:tronco(c,.09,.60,GC(c)),folga=fT(.09,.15),longo=1.02,mar=mh(.005,.011),fixa=prende_gola(GC),gola='polo',q='ambos'),
 'camisa':dict(f=lambda c:tronco(c,.06,1.96,GC(c)),folga=fT(.11,.24),longo=lambda c,v:1.02+.05*cl(v(c.wb)),mar=mh(.005,.011),fixa=lambda c,v:(v(GC(c))>-.010)|((v(c.braco)>1.90)&(v(c.wb)>.5)),gola='camisa',dobra=.24,q='ambos'),
 'camisa_curta':dict(f=lambda c:tronco(c,.06,.68,GC(c)),folga=fT(.13,.24),longo=1.02,mar=mh(.005,.012),fixa=prende_gola(GC),gola='camisa',dobra=.26,q='ambos'),
 'moletom':dict(f=lambda c:tronco(c,.10,1.99,GM(c)),folga=fT(.24,.42),longo=lambda c,v:1.05+.07*cl(v(c.wb)),mar=lambda c,v:np.where(v(c.h)<.45,.017,.012),fixa=lambda c,v:(v(GM(c))>-.012)|((v(c.braco)>1.90)&(v(c.wb)>.5)),gola='capuz',dobra=.45,q='ambos'),
 'jaqueta':dict(f=lambda c:abre(c,tronco(c,.12,1.97,GM(c)),lambda h:.022+.035*ss(.55,1.,h)),folga=fT(.22,.36),longo=lambda c,v:1.03+.05*cl(v(c.wb)),mar=lambda c,v:np.where(v(c.h)<.45,.019,.015),fixa=lambda c,v:(v(GM(c))>-.02)|((v(c.braco)>1.92)&(v(c.wb)>.5)),gola='camisa',dobra=.55,fora=1,q='ambos'),
 'blazer':dict(f=lambda c:abre(c,tronco(c,.03,1.93,GM(c)),lambda h:.012+.075*ss(.50,.98,h)+.05*ss(.35,.0,h)),folga=fT(.17,.30),longo=lambda c,v:1.0+.02*cl(v(c.wb)),mar=lambda c,v:np.where(v(c.h)<.45,.019,.014),fixa=lambda c,v:(v(GM(c))>-.02)|(v(c.h)>.93),gola='lapela',dobra=.75,fora=1,q='ambos'),
 'cardiga':dict(f=lambda c:abre(c,tronco(c,.02,1.95,GM(c)),lambda h:.045+.02*h),folga=fT(.18,.30),longo=lambda c,v:1.03+.05*cl(v(c.wb)),mar=lambda c,v:np.where(v(c.h)<.45,.018,.013),fixa=prende_gola(GM,.02),dobra=.3,fora=1,q='ambos'),
 'jeans':dict(f=lambda c:baixo(c,.36,1.95),folga=lambda c,v:1.04+.17*ss(.25,1.3,v(c.perna))*cl(v(c.wp)),longo=lambda c,v:1.0+.06*ss(.3,1.9,v(c.perna)),mar=.003,dobra=.40,fixa=cos_(.36),q='ambos'),
 'jeans_justo':dict(f=lambda c:baixo(c,.42,1.90),folga=lambda c,v:1.0+.03*ss(.6,1.6,v(c.perna)),longo=lambda c,v:1.0+.045*ss(.5,1.9,v(c.perna)),mar=.0025,dobra=.35,fixa=cos_(.42),q='ambos'),
 'calca_social':dict(f=lambda c:baixo(c,.41,1.97),folga=lambda c,v:1.05+.17*ss(.1,1.3,v(c.perna))*cl(v(c.wp)),longo=lambda c,v:1.0+.035*ss(.3,1.9,v(c.perna)),mar=.004,dobra=.30,fixa=cos_(.41),q='ambos'),
 'calca_larga':dict(f=lambda c:baixo(c,.37,1.98),folga=lambda c,v:1.08+.42*ss(.05,1.0,v(c.perna))*cl(v(c.wp)),longo=lambda c,v:1.0+.07*ss(.3,1.9,v(c.perna)),mar=.005,dobra=.42,fixa=cos_(.37),q='ambos'),
 'moletom_calca':dict(f=lambda c:baixo(c,.38,1.90),folga=lambda c,v:1.07+.28*ss(.1,1.2,v(c.perna))*cl(v(c.wp)),longo=lambda c,v:1.0+.07*ss(.3,1.8,v(c.perna)),mar=.005,dobra=.45,fixa=lambda c,v:(v(c.h)>.345)|((v(c.perna)>1.84)&(v(c.wp)>.5)),q='ambos'),
 'legging':dict(f=lambda c:baixo(c,.46,1.88),folga=1.0,longo=1.0,mar=.0018,dobra=.4,fixa=cos_(.46),grav=.4,q='ambos'),
 'bermuda':dict(f=lambda c:baixo(c,.36,1.02),folga=lambda c,v:1.06+.32*ss(.05,.8,v(c.perna))*cl(v(c.wp)),longo=1.02,mar=.005,dobra=.42,fixa=cos_(.36),q='ambos'),
 'short':dict(f=lambda c:baixo(c,.42,.42),folga=lambda c,v:1.03+.20*ss(.05,.5,v(c.perna))*cl(v(c.wp)),longo=1.01,mar=.004,dobra=.40,fixa=cos_(.42),q='ambos'),
 'baixo_short':dict(f=lambda c:baixo(c,.34,.26),folga=1.0,longo=1.0,mar=.0016,dobra=.3,fixa=cos_(.34),grav=.2,q='ambos'),
 'baixo_top':dict(f=lambda c:np.minimum(tronco(c,.66,.0,gola(c,.0,.085),cava=.135),.2),folga=1.0,longo=1.0,mar=.0016,dobra=.3,fixa=lambda c,v:(v(c.h)>.9)|(v(c.h)<.69),grav=.2,q='ambos')}
def faixa(aneis,fecha,base_id):
    """liga anéis de pontos em tiras"""
    n=len(aneis[0]);T=[]
    for r in range(len(aneis)-1):
        for i in range(n if fecha else n-1): a=base_id+r*n+i;b=base_id+r*n+(i+1)%n;c=a+n;d=b+n;T+=[[a,b,d],[a,d,c]]
    return np.array(T)
class Peca:
    """malha com tudo que prende à pele: S (n x pele), x (posição na pessoa média)"""
    def __init__(s,g,c): s.c=c;s.S=g['S'].tolil().tocsr();s.x=g['x'];s.T=g['T'];s.nome=g['nome'];s.N0=len(s.x);s.extra=np.zeros(s.N0);s.org=np.arange(s.N0)
    def soma(s,x,ids,T,marca):  # pontos novos seguem o vértice ids
        s.S=sp.vstack([s.S,s.S[ids]]).tocsr();s.x=np.concatenate([s.x,x]);s.T=np.concatenate([s.T,T]);s.extra=np.r_[s.extra,np.full(len(x),marca)];s.org=np.r_[s.org,s.org[ids]]
def alisa_borda(p,L,vezes=60):
    """tira o serrilhado do corte (Taubin: some a quina, fica o tamanho) e leva o tecido em volta junto"""
    D=np.zeros_like(p.x);fx=np.zeros(len(p.x),bool)
    for l in L:
        if len(l)<12: continue
        P=p.x[l].copy()
        go=P[:,1].min()>p.c.y0+.80*(p.c.y1-p.c.y0) and abs(P[:,0].mean())<.03  # gola pede curva limpa
        for i in range(320 if go else vezes):
            for k in(.5,-.504 if go else -.515): P=P+k*((np.roll(P,1,0)+np.roll(P,-1,0))/2-P)
        # passo igual entre pontos: nada de ponto amontoado
        d=P-p.x[l];D[l]=d;fx[l]=True
    e=np.concatenate([p.T[:,[0,1]],p.T[:,[1,2]],p.T[:,[2,0]]]);n=len(p.x);A=sp.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr();g=np.maximum(np.asarray(A.sum(1)).ravel(),1)[:,None]
    E=D.copy()
    for i in range(14): E=np.where(fx[:,None],D,(A@E)/g*.93)
    p.x=p.x+E
    for i in range(6): # bico solto no meio do pano: só ele cede
        d=(A@p.x)/g-p.x;m=np.linalg.norm(d,axis=1);w=np.where(fx,0,np.clip((m-.0022)/.002,0,1))[:,None];p.x=p.x+d*w*.6
    print('  borda alisada até %.1f mm'%(1000*np.linalg.norm(D,axis=1).max()))
def acaba(g,c,tipo):
    p=Peca(g,c);L=laços(bordas(p.T)); neck=c.J['Neck']; ng=None
    alisa_borda(p,L); n=normais(p.x,p.T)
    for l in L:
        P=p.x[l]; m=P.mean(0); alto=(P[:,1].min()>c.y0+.80*(c.y1-c.y0)) and abs(m[0])<.03
        if alto: ng=l
    # espessura da barra: a borda vira para dentro
    for l in L:
        P=p.x[l];nn=n[l].copy()
        for _ in range(3): nn=nn+np.roll(nn,1,0)+np.roll(nn,-1,0);nn/=np.linalg.norm(nn,axis=1,keepdims=True)
        t=np.roll(P,-1,0)-np.roll(P,1,0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;dn=np.cross(nn,t) ; dn/=np.linalg.norm(dn,axis=1,keepdims=True)+1e-9
        esp=.0055 if tipo.get('fora') or g['nome'] in('moletom',) else .0028
        a1=P-nn*esp;a2=a1+dn*.016-nn*.001; b0=len(p.x); T=faixa([P,a1,a2],True,b0); p.soma(np.concatenate([P,a1,a2]),np.r_[l,l,l],T[:,[0,2,1]] if (np.cross(a1[0]-P[0],P[1]-P[0])@ (dn[0]))>0 else T,1)
    k=tipo.get('gola')
    if k and (ng is not None or tipo.get('fora')):
        l=ng if ng is not None else max(L,key=len);
        if tipo.get('fora'):  # aberta: só o trecho do pescoço
            P=p.x[l];hh=(P[:,1]-c.y0)/(c.y1-c.y0);tras=(P[:,2]<neck[2]+.055)|(hh>.90); i0=int(np.argmin(np.where((P[:,2]<neck[2]+.0)&(hh>.88),np.abs(P[:,0]),9))); l=np.roll(l,-i0+len(l)//2);P=p.x[l];hh=(P[:,1]-c.y0)/(c.y1-c.y0); mid=len(l)//2;a=mid
            lim=.90 if k!='lapela' else .52
            while a>0 and hh[a-1]>lim:a-=1
            b=mid
            while b<len(l)-1 and hh[b+1]>lim:b+=1
            l=l[a:b+1];fecha=False
        else:
            P=p.x[l];i0=int(np.argmax(P[:,2]-9*np.abs(P[:,0])));l=np.roll(l,-i0);l=np.r_[l,l[:1]];fecha=False
            if k in('camisa','polo'): a_=max(1,int(len(l)*.022));l=l[a_:-a_]
        P=p.x[l];q=P-np.array([0,0,neck[2]+.005]);out=np.stack([q[:,0],0*q[:,0],q[:,2]],1);out/=np.linalg.norm(out,axis=1,keepdims=True)
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=s/s[-1];fr=np.minimum(u,1-u); up=np.array([0,1.,0]); 
        for _ in range(6): out[1:-1]=(out[:-2]+2*out[1:-1]+out[2:])/4
        out/=np.linalg.norm(out,axis=1,keepdims=True)
        if k in('camisa','polo') :
            H=.021 if k=='camisa' else .016; W=(.038+.030*np.exp(-(fr/.085)**2))*(1 if not tipo.get('fora') else 1.15); lat=np.sign(u-.5)*-1; ab=.006*np.exp(-(fr/.02)**2)
            an=[P+up*0-out*.001,P+up*H*.6-out*.004,P+up*H-out*.006,P+up*(H+.004)+out*.000,P+up*(H-.004)+out*.0065]
            cai=np.exp(-(fr/.09)**2); f1=an[-1]+(-up*.55+out*.35)*(W*.5)[:,None]+out*.001; f2=an[-1]+(-up*(.86+.10*cai)[:,None]+out*(.42-.12*cai)[:,None])*W[:,None]; f0=(an[-1]+f1)/2;f3=(f1+f2)/2; an+=[f0,f1,f3,f2,f2-out*.0022-up*.0005,f1-out*.0024]
            kt=cKDTree(p.x[:p.N0])  # a folha da gola nunca entra no peito da camisa
            for i,mg_ in((5,.0110),(6,.0135),(7,.0140),(8,.0135),(9,.0095),(10,.0095)):
                d,j=kt.query(an[i],k=6);h=((an[i][:,None]-p.x[j])*n[j]).sum(2).min(1);em=np.maximum(0,mg_-h);em=np.maximum(em,np.convolve(np.r_[em[0],em,em[-1]],[.25,.5,.25],'valid'));m_=n[j].mean(1);an[i]=an[i]+m_/np.linalg.norm(m_,axis=1,keepdims=True)*np.minimum(em,.03)[:,None]
        elif k=='capuz':
            tr=ss(.10,.42,fr); an=[P-up*.012+out*.0065,P+up*.004+out*.0085,P+up*(.020+.016*tr)[:,None]+out*(.009+.002*tr)[:,None],P+up*(.030+.022*tr)[:,None]+out*(.012+.016*tr)[:,None],P+up*(.018+.010*tr)[:,None]+out*(.022+.036*tr)[:,None],P+up*(-.004-.020*tr)[:,None]+out*(.022+.052*tr)[:,None],P+up*(-.012-.070*tr)[:,None]+out*(.016+.050*tr)[:,None],P+up*(-.012-.110*tr)[:,None]+out*(.008+.030*tr)[:,None]]
            gz=np.random.default_rng(3);on=.0045*np.sin(u*47)+.003*np.sin(u*83+1); an=[a+out*(on*tr*(i>1))[:,None] for i,a in enumerate(an)]
            Pd,Td=densa(c);kt=cKDTree(Pd);nd=normais(Pd,Td)
            for i in range(4,8): d,j=kt.query(an[i]);h=((an[i]-Pd[j])*nd[j]).sum(1);an[i]=an[i]+nd[j]*np.maximum(0,.019-h)[:,None]
        else: # lapela: abre para fora na frente, vira gola atrás
            hh=(P[:,1]-c.y0)/(c.y1-c.y0); gol=ss(.90,.96,hh); wl=.075*ss(.52,.86,hh)*(1-gol)+.050*gol; wl=np.where((hh>.885)&(hh<.925),wl*.62,wl); side=np.stack([np.sign(P[:,0]),0*u,0*u],1); dirl=side*(1-gol)[:,None]*1.+(-up*.80+out*.6)*gol[:,None]+up*.10*(1-gol)[:,None]; dirl/=np.linalg.norm(dirl,axis=1,keepdims=True); lift=(up*.022*gol[:,None]+out*.003*gol[:,None])
            nn=n[l]; an=[P,P+lift+nn*.004,P+lift+dirl*(wl*.5)[:,None]+nn*.007,P+lift+dirl*wl[:,None]+nn*.004,P+lift+dirl*wl[:,None]+nn*.002]
            Pd,Td=densa(c);kt=cKDTree(p.x[:p.N0]);
            for i in (2,3): d,j=kt.query(an[i]);h=((an[i]-p.x[j])*n[j]).sum(1);an[i]=an[i]+n[j]*np.maximum(0,.0055-h)[:,None]
        b0=len(p.x);T=faixa(an,False,b0); A=an[0];T=np.array(T); XX=np.concatenate(an); fnn=np.cross(XX[T[:,1]-b0]-XX[T[:,0]-b0],XX[T[:,2]-b0]-XX[T[:,0]-b0]); q_=(k_fora:=(len(an)//2-1))*len(l)*0; me=len(an)-(4 if k in('camisa','polo') else 2); sel=slice((me-1)*2*(len(l)-1),me*2*(len(l)-1)); cr_=(fnn[sel]*np.tile(np.repeat(out[:-1],2,0),(1,1))).sum(1).mean(); T=T if cr_>0 else T[:,[0,2,1]]
        p.soma(np.concatenate(an),np.tile(l,len(an)),T,2)
    return p
def saia(c,nome,topo,comp,boca,pregas=0,folga0=1.):
    P=c.P;m=((c.wb<.2)&(np.arange(len(P))>=nI));Pc=P[m];M=112;R=44;y1=c.y0+topo*(c.y1-c.y0);y0=c.J['L Thigh'][1]-comp*(c.J['L Thigh'][1]-c.J['L Foot'][1]); cx=0;cz=P[(np.abs(P[:,1]-c.y0-.1)<.03)&m][:,2].mean(); a=np.arange(M)/M*2*np.pi; rr=[]
    for r in range(R):
        yy=y1+(y0-y1)*r/(R-1);q=Pc[np.abs(Pc[:,1]-yy)<.014]; d=np.stack([np.sin(a),np.cos(a)],1);sup=((q[:,None,0])*d[:,0]+(q[:,None,2]-cz)*d[:,1]).max(0); rr.append(sup)
    rr=np.array(rr);
    for r in range(1,R): rr[r]=np.maximum(rr[r],rr[r-1]*.995 if r<R*.45 else rr[r-1]*.985)
    # raio polar a partir do suporte
    rad=[]
    for s_ in rr: dif=np.cos(a[:,None]-a[None]);rad.append(np.where(dif>.15,s_[None]/np.maximum(dif,.15),9).min(1))
    rad=np.array(rad)+.006; yy=np.linspace(y1,y0,R); ab=(ss(0,1,np.linspace(0,1,R))*boca)[:,None]; rad=rad*(1+ab)
    X=np.stack([rad*np.sin(a),np.tile(yy[:,None],(1,M)),rad*np.cos(a)+cz],-1).reshape(-1,3); id=np.arange(R*M).reshape(R,M);T=[]
    for r in range(R-1):
        for j in range(M):k=(j+1)%M;T+=[[id[r,j],id[r+1,j],id[r+1,k]],[id[r,j],id[r+1,k],id[r,k]]]
    T=np.array(T); e,A=viz(T,len(X)); op={}
    for t in T:
        for p,q,r in((t[0],t[1],t[2]),(t[1],t[2],t[0]),(t[2],t[0],t[1])):op.setdefault((min(p,q),max(p,q)),[]).append(r)
    be=np.array([v for v in op.values() if len(v)==2]);E=np.concatenate([e,be]).astype('i4'); lin=np.repeat(np.arange(R),M)/R; hor=lambda i,j:np.abs(X[i,1]-X[j,1])<1e-4
    L_=np.linalg.norm(X[E[:,0]]-X[E[:,1]],axis=1); L_=L_*np.where(hor(E[:,0],E[:,1]),1+pregas*ss(.02,.35,lin[E[:,0]]),1.01); K=np.r_[np.full(len(e),.95),np.full(len(be),.12)]; pm=np.random.default_rng(1).permutation(len(E));E=E[pm].copy();L_=L_[pm].astype('f4').copy();K=K[pm].astype('f4').copy()
    x0=X+ (np.random.default_rng(2).normal(size=X.shape)*.002*(lin[:,None]>.1)); x0=x0.astype('f4').copy();im=np.ones(len(X),'f4');im[:3*M]=0;P2,T2=densa(c);n2=normais(P2,T2);mg=np.full(len(X),.006,'f4');bp=P2.astype('f4').copy();bn=n2.astype('f4').copy()
    C_.simula(len(X),pt(x0),pt(im),len(E),pt(E),pt(L_),pt(K),len(bp),pt(bp),pt(bn),pt(mg),130,26,cf(3.2),cf(.2),cf(.6)); x1=x0.astype(float)
    # prende em 4 pontos da pele, com transição suave entre as pernas
    ids=np.nonzero(m&(np.arange(len(P))%2==0))[0];k=cKDTree(P[ids]*[1,1,1]);S=sp.lil_matrix((len(X),len(P)));d,j=k.query(x1,k=4);wi_=1/(d+.01);wi_/=wi_.sum(1,keepdims=True)
    for i in range(len(X)):
        for q in range(4):S[i,ids[j[i,q]]]+=wi_[i,q]
    print(c.sx,nome,len(X),len(T)); return dict(nome=nome,sx=c.sx,S=S.tocsr(),T=T,x=x1)
SAIAS={'saia_curta':(.44,.52,.10,.05),'saia_media':(.44,1.02 if 0 else .56,.16,.10),'saia_longa':(.46,.92,.55,.45),'vestido_saia':(.50,.50,.42,.35)}

# ---------------- calçados: seções do pé real, com sola, cadarço e boca ----------------
CALCADO={'tenis':dict(sola=.030,bico=1.0,alto=.092,folga=.0065,cad=5,sal=.0),'tenis_cano':dict(sola=.028,bico=1.0,alto=.150,folga=.0065,cad=7,sal=0),'sapato':dict(sola=.022,bico=1.10,alto=.080,folga=.0045,cad=4,sal=.010),'bota':dict(sola=.032,bico=1.03,alto=.190,folga=.0085,cad=7,sal=.008),'sapatilha':dict(sola=.010,bico=1.04,alto=.045,folga=.0025,cad=0,sal=0,aberta=1),'chinelo':dict(sola=.016,bico=1.03,alto=.0,folga=.004,cad=0,sal=0,chinelo=1)}
def calcado(c,nome):
    K=CALCADO[nome];XS=[];TS=[];SS=[];F1=[];MK=[];n0=0;P=c.P
    for sd,sg in(('L',1),('R',-1)):
        m=(wo(f'{sd} Foot',f'{sd} Toe0')>.5)&(np.arange(len(P))>=nI);m2=(wo(f'{sd} Foot',f'{sd} Toe0',f'{sd} Calf')>.5)&(P[:,1]<.24);A=c.J[sd+' Foot'];B=c.J[sd+' Toe0'];d=np.array([B[0]-A[0],0,B[2]-A[2]]);d/=np.linalg.norm(d);l=np.array([d[2],0,-d[0]])*sg*1.; 
        Q=P[m];u=Q@d;v=Q@l;u0,u1=u.min()-K['folga']*.8,u.max()+K['folga']*1.6;Lp=(u1-u0)*K['bico'];Mz=26;Na=28;X=[];tm=[]
        pe=P[m2];pu=(pe@d-u0)/Lp;pv=pe@l;ph=pe[:,1]; R=0;anel=[]
        vm=np.median(v)
        def lar(t):
            k=np.abs(pu-t)<.045;q=pv[k&(ph<.055)]
            return (q.min(),q.max(),ph[k].max()) if len(q)>4 else None
        G=[lar(t) for t in np.linspace(0,1,Mz)]
        ok=[i for i,g in enumerate(G) if g];lo=np.interp(range(Mz),ok,[G[i][0] for i in ok]);hi=np.interp(range(Mz),ok,[G[i][1] for i in ok]);al=np.interp(range(Mz),ok,[G[i][2] for i in ok]); t=np.linspace(0,1,Mz)
        fe=np.sqrt(np.clip(1-((t-.5)/.5)**2,0,1)); pon=np.clip(np.minimum(t/.10,(1-t)/(.17 if K['bico']<1.05 else .26)),0,1); red=np.sqrt(1-(1-pon)**2); ce=(lo+hi)/2;me=((hi-lo)/2+K['folga'])*np.maximum(red,.04)
        for f in(lo,hi):pass
        ker=np.array([1,2,1])/4; 
        for _ in range(3): me[1:-1]=np.convolve(me,ker,'valid');ce[1:-1]=np.convolve(ce,ker,'valid');al[1:-1]=np.convolve(al,ker,'valid')
        def fila(alt,exp,dy=0,ex=0):
            """anel fechado em volta do pé, visto de cima, numa altura"""
            o=[];
            for i in list(range(Mz)): o.append((t[i],1))
            return o
        # contorno em planta: vai pelo lado de fora e volta pelo de dentro
        tt=np.r_[t,t[::-1][1:-1]];sd_=np.r_[np.ones(Mz),-np.ones(Mz-2)];ii=np.r_[np.arange(Mz),np.arange(Mz)[::-1][1:-1]];Nc=len(tt)
        def anelp(y,esc,enc=0): # y: altura por ponto; esc: fração da largura
            return u0*d+np.outer(tt*Lp*1+ (0.5-tt)*enc,d)+np.outer(ce[ii]+sd_*me[ii]*esc,l)+np.outer(y,[0,1,0])
        s=K['sola'];salto=K['sal']*(ss(.42,.30,tt)); curva=.012*ss(.72,1,tt)**2+.004*ss(.12,0,tt); base=-s+curva; topo_s=np.full(Nc,.004)+.006*ss(.8,1,tt)+.004*ss(.2,0,tt)
        rings=[(anelp(base+.001,.55),3),(anelp(base,.90),3),(anelp(base+.003,1.03),3),(anelp(base+s*.5,1.075 if s>.02 else 1.03),3),(anelp(topo_s-.001,1.05 if s>.02 else 1.03),3),(anelp(topo_s,.985),3)]
        if not K.get('chinelo'):
            alto=np.maximum(al[ii]+K['folga']*1.2,.030)*(1); gola=min(K['alto'],.092); perfil=np.interp(tt,[0,.08,.25,.38,.52,.72,.90,1],[gola,gola*1.0,gola*.86 if gola<.12 else gola,gola*.98 if gola<.12 else gola,min(gola,.085)+.004,.058,.043,.034]); perfil=np.maximum(perfil,np.interp(tt,[.45,.6,.8,1],[0,.066,.047,.03])) if not K.get('aberta') else np.interp(tt,[0,.1,.3,.6,.72,.85,1],[.050,.048,.038,.036,.046,.040,.030])
            for h,e_ in((.16,1.0),(.34,1.0),(.52,.97),(.68,.88),(.82,.72),(.92,.52)): rings.append((anelp(topo_s+(perfil-topo_s)*h*1.,e_),4))
            # boca do calçado: elipse em volta do tornozelo
            bx0,bx1=(.02,.50) if not K.get('aberta') else (.03,.70); boca=[]
            cu=(bx0+bx1)/2;ru=(bx1-bx0)/2; ang=np.arctan2(sd_*me[ii],(tt-cu)*Lp); 
            bu=cu+ru*np.cos(ang)*(1);bv=np.sin(ang);wb_=np.interp(bu,t,me)*.70;bc=np.interp(bu,t,ce); yb=np.interp(bu,[0,.08,.25,.40,.52,.72],[gola,gola,gola*.90 if gola<.12 else gola,gola*.98 if gola<.12 else gola,min(gola+.004,.092) if gola<.12 else gola,.05]) if not K.get('aberta') else np.interp(bu,[0,.1,.3,.6,.72],[.050,.047,.036,.036,.046])
            def bo(e,dy): return u0*d+np.outer((cu+(bu-cu)*e)*Lp,d)+np.outer(bc+bv*wb_*e*np.sqrt(np.clip(1-((bu-cu)/ru)**2*.0,0,1)),l)+np.outer(yb+dy,[0,1,0])
            sub=[(bo(1.10,-.012),4),(bo(1.03,-.002),4),(bo(.95,.002),4),(bo(.86,-.006),4),(bo(.80,-.030),4)]; 
            if K['alto']>.12:
                sub=sub[:2]; pt_=P[m2]; 
                for yy in np.linspace(.098,K['alto'],6):
                    q=pt_[np.argsort(np.abs(pt_[:,1]-yy))[:22]]; ud,vd=q@d,q@l; cu_,cv_=(ud.min()+ud.max())/2,(vd.min()+vd.max())/2; ra,rb_=(ud.max()-ud.min())/2+.011,(vd.max()-vd.min())/2+.011; mis=ss(.090,.118,yy); alvo_=np.outer(cu_+ra*np.cos(ang),d)+np.outer(cv_+rb_*np.sin(ang),l)+np.outer(np.full(Nc,yy),[0,1,0]); ant=bo(1.0,0); ant[:,1]=yb*(1-mis)+yy*mis; sub.append((ant*(1-mis)+alvo_*mis if mis<1 else alvo_,4))
                f_=sub[-1][0]; c_=f_.mean(0); sub+=[(c_+(f_-c_)*.93+[0,.002,0],4),(c_+(f_-c_)*.88-[0,.02,0],4)]
            rings=rings[:10]+sub
        else:
            rings.append((anelp(topo_s+.0005,.5),3))
        X=np.concatenate([r for r,_ in rings]);mk=np.concatenate([np.full(Nc,k) for _,k in rings]);T=faixa([r for r,_ in rings],True,0); cen=len(X);X=np.r_[X,[rings[0][0].mean(0)]];mk=np.r_[mk,3];T=np.r_[T,[[cen,(i+1)%Nc,i] for i in range(Nc)]]
        ex_=[];
        def fitinha(pts,w,up,k):
            pts=np.array(pts);tg=np.gradient(pts,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);la=np.cross(tg,up);la/=np.linalg.norm(la,axis=1,keepdims=True);a=[pts-la*w-up*.0006,pts-la*w*.6+up*.0018,pts+la*w*.6+up*.0018,pts+la*w-up*.0006];return np.concatenate(a),faixa(a,False,0),k
        kt=cKDTree(X)
        if K['cad']:
            for q in range(K['cad']):
                tq=.50+.020+.17*(1-q/(K['cad']-1)) if q<5 else .50-.012*(q-4); yq=np.interp(tq,[.45,.52,.72],[.098,.092,.060]) if q<5 else .108+.022*(q-4); w0=.021-.0010*q; w0=max(w0,.014); pts=[]
                for a in np.linspace(-1,1,9): p=u0*d+(tq+.012*a*(1 if q%2 else -1)*.5)*Lp*d+(np.interp(tq,t,ce)+a*w0)*l+np.array([0,yq-.010*a*a,0]);pts.append(p)
                ex_.append(fitinha(pts,.0030,np.array([0,1,0])+d*.45,5))
        if K.get('chinelo'):
            piv=u0*d+.80*Lp*d+(ce[int(.8*Mz)]-me[int(.8*Mz)]*.30*sg*sg)*l+np.array([0,.010,0])
            for e_ in(-1,1):
                fim=u0*d+.42*Lp*d+(np.interp(.42,t,ce)+e_*np.interp(.42,t,me)*1.0)*l+np.array([0,.004,0]); mei=(piv+fim)/2; pts=[]
                for a in np.linspace(0,1,14): p=piv*(1-a)+fim*a; kk=(np.abs(pu-((p@d-u0)/Lp))<.03)&(np.abs(pv-p@l)<.012);y=(ph[kk].max()+.004) if kk.any() else .02; p=p.copy();p[1]=max(.006,y)*np.sin(np.pi*min(1,max(.0,a*.94+.06)))**.35;pts.append(p)
                ex_.append(fitinha(pts,.0055,np.array([0,1,0])*1.,6))
        for a,b,k in ex_: T=np.r_[T,b+len(X)];X=np.r_[X,a];mk=np.r_[mk,np.full(len(a),k)]
        nn=np.cross(X[T[:,1]]-X[T[:,0]],X[T[:,2]]-X[T[:,0]]); sel=(mk[T]==3).all(1)|(mk[T]==4).all(1); cen_=X[mk==4].mean(0) if (mk==4).any() else X.mean(0)+np.array([0,.02,0])
        for k in (3,4,5,6):
            z_=(mk[T]==k).all(1)
            if z_.any():
                ref=(X[T[z_]].mean(1)-cen_)*np.array([1,.4,1]) if k<5 else np.tile([0,1.,0],(z_.sum(),1)); 
                if (nn[z_]*ref).sum(1).sum()<0:T[z_]=T[z_][:,[0,2,1]]
        z_=~((mk[T]==mk[T][:,:1]).all(1)); 
        if z_.any() and (nn[z_]*(X[T[z_]].mean(1)-cen_)).sum()<0:T[z_]=T[z_][:,[0,2,1]]
        ids=np.nonzero(m2&(np.arange(len(P))>=nI))[0];k=cKDTree(P[ids]);dd,j=k.query(X,k=4);w=1/(dd+.012);w/=w.sum(1,keepdims=True);Sx=sp.csr_matrix((w.ravel(),(np.repeat(np.arange(len(X)),4),ids[j].ravel())),(len(X),len(P)))
        XS.append(X);TS.append(T+n0);SS.append(Sx);MK.append(mk);F1.append(np.stack([(X@d-u0)/Lp,X@l-np.interp((X@d-u0)/Lp,t,ce)],1));n0+=len(X)
    g=dict(nome=nome,sx=c.sx,S=sp.vstack(SS).tocsr(),T=np.concatenate(TS),x=np.concatenate(XS),bd=None); p=Peca(g,c);p.extra=np.concatenate(MK);p.pe=np.concatenate(F1);p.sola=K['sola'];return p
# ---------------- gravação ----------------
def campos(p,c,g):
    """distâncias de costura em cm: gola, barra, lado, frente | cava, membro, altura, marca"""
    S=p.S;v=lambda a:S@a;x=p.x;n=len(x);far=99.; G=np.full(n,far);B_=np.full(n,far); O=x[p.org]
    if hasattr(p,'pe'): return np.stack([p.pe[:,0]*100,p.pe[:,1]*100,x[:,1]*100,0*G,0*G,0*G,0*G,p.extra*1.],1)
    base=p.T[(p.T<p.N0).all(1)];
    for l in laços(bordas(base)):
        m=p.x[l].mean(0);alto=(p.x[l][:,1].min()>c.y0+.78*(c.y1-c.y0)) and abs(m[0])<.03; d=cKDTree(p.x[l]).query(O)[0]*100
        if alto:G=np.minimum(G,d)
        else:B_=np.minimum(B_,d)
    s=v(c.braco);per=v(c.perna);wb=v(c.wb);wp=v(c.wp);h=v(c.h); lado=np.full(n,far); fr=np.where(x[:,2]>c.J['Spine1'][2],x[:,0]*100,far)
    # costura lateral: no braço por baixo, na perna dos dois lados, no tronco embaixo do braço
    for sd,sg in(('L',1),('R',-1)):
        q=(x[:,0]*sg>0); _,_,ax=cana(x,[c.J[sd+' UpperArm'],c.J[sd+' Forearm'],c.J[sd+' Hand']]); Aa=np.array([c.J[sd+' UpperArm'],c.J[sd+' Forearm'],c.J[sd+' Hand']]); i=np.clip(s.astype(int),0,1);tt=np.clip(s,0,2)-i;ce=Aa[i]*(1-tt)[:,None]+Aa[i+1]*tt[:,None];r=x-ce;fz=np.cross(ax,[0,0,1.]);baixo_=np.sign(r@np.array([0,-1.,0]));dz=np.abs(r[:,2])*100; m=q&(wb>.5);lado[m]=np.where(baixo_>0,dz,far)[m]
        zq=c.J[sd+' Thigh'][2];zk=c.J[sd+' Calf'][2];zf=c.J[sd+' Foot'][2]; zl=np.interp(per,[0,1,2],[zq,zk,zf]); m=q&(wp>.5)&(wb<.3); lado[m]=(np.abs(x[:,2]-zl)*100)[m]; m=q&(wp<=.5)&(wb<=.5); lado[m]=(np.where(np.abs(x[:,0])>.05,np.abs(x[:,2]-(c.J['Spine1'][2]+.01))*100,far))[m]
    cava=np.where(wb>.05,np.abs(s-.0)*np.linalg.norm(c.J['L Forearm']-c.J['L UpperArm'])*100,far); cava=np.where(np.abs(x[:,0])>.05,np.minimum(cava,np.abs(wb-.42)*22),far); memb=np.where(wb>.5,s,np.where(wp>.3,10+per,-1))
    return np.stack([G,B_,lado,fr,cava,memb,h*100,p.extra],1)
def grava(p,c,g,tipo,lod=(1.,.45,.12,.035)):
    import subprocess
    S=p.S.tocsr();n=len(p.x);nrm=normais(p.x,p.T); C=campos(p,c,g); bw=S@W
    off=p.x-S@c.P; ix=np.zeros((n,4),'u2');wq=np.zeros((n,4),'u1')
    for i in range(n):
        a,b=S.indptr[i],S.indptr[i+1];j=np.argsort(-S.data[a:b])[:4];ix[i,:len(j)]=S.indices[a:b][j];q=S.data[a:b][j];q=np.round(q/q.sum()*255).astype(int);q[0]+=255-q.sum();wq[i,:len(j)]=q
    if p.nome.startswith(('saia','vestido')): # saia não segue uma perna só
        f=ss(.0,.10,np.abs(p.x[:,0]))*.5+.5; 
        for k in('Thigh','Calf'): a,b=OS.index('L '+k),OS.index('R '+k);t=bw[:,a]+bw[:,b];e=p.x[:,0]>0;bw[:,a]=t*np.where(e,f,1-f);bw[:,b]=t*np.where(e,1-f,f)
        for sd in'LR':a,b=OS.index(sd+' Thigh'),OS.index(sd+' Calf');bw[:,a]+=bw[:,b]*.6;bw[:,b]*=.4
    if tipo.get('f') is not None and p.nome in MODELO and MODELO[p.nome].get('folga') is not None and p.nome in('camiseta','camiseta_larga','baby_look','regata','polo','camisa','camisa_curta','moletom','jaqueta','blazer','cardiga'): # barra da blusa acompanha a bacia, não a coxa
        pv=OS.index('Pelvis')
        for sd in'LR':a=OS.index(sd+' Thigh');t_=bw[:,a].copy();fk=np.where(p.x[:,2]>c.J['Spine1'][2],.72,.28);bw[:,a]=t_*fk;bw[:,pv]+=t_*(1-fk)
    for sd in 'LR': a,b=OS.index(sd+' Forearm'),OS.index(sd+' Torce');bw[:,a]+=bw[:,b];bw[:,b]=0
    bi=np.argsort(-bw,1)[:,:4];bq=np.take_along_axis(bw,bi,1);bq/=bq.sum(1,keepdims=True);bq=np.round(bq*255).astype(int);bq[:,0]+=255-bq.sum(1)
    if hasattr(p,'sob'): bi,bq=p.bi,p.bq
    tmp='/home/claude/tmp/lod'; p.x.astype('f4').tofile(tmp+'.x');np.c_[nrm,C[:,7]*.2].astype('f4').tofile(tmp+'.n');p.T.astype('u4').tofile(tmp+'.t')
    alvo=json.dumps([int(len(p.T)*f) for f in lod]); r=subprocess.run(['node','reduz.mjs',tmp,alvo],capture_output=True,text=True); 
    if r.returncode: raise SystemExit(r.stderr)
    L=[np.fromfile(f'{tmp}.{i}','u4') for i in range(len(lod))]; u=np.unique(L[0]);mp=-np.ones(n,int);mp[u]=np.arange(len(u)); L=[mp[l] for l in L]; assert all((l>=0).all() for l in L)
    cob=np.zeros(len(c.P)) # o que a peça esconde na pele, em cm para dentro da borda
    if hasattr(p,'pe'):
        ft=wo('L Foot','R Foot','L Toe0','R Toe0');cob=np.where((ft>.5)&(c.P[:,1]<(.055 if p.nome!='sapatilha' else .030)),9.,0); cob=np.where(p.nome=='chinelo',0,cob)
    elif p.nome in SAIAS: t=SAIAS[p.nome];cob=np.where((c.wb<.2)&(c.wp<.5)&(c.h<t[0]-.03),9.,0)
    else: cob=np.clip(tipo['f'](c),0,.09)*100; cob=np.where(np.arange(len(c.P))<nI,np.where(np.arange(len(c.P))<nPe,cob,0),cob)
    H=dict(nome=p.nome,sx=c.sx,n=len(u),sola=getattr(p,'sola',0));B=bytearray()
    def put(a,t):
        while len(B)%4:B.append(0)
        a=np.ascontiguousarray(a,t);o=len(B);B.extend(a.tobytes());return[o,int(a.size),t]
    pl=lambda a:(lambda b:np.r_[b[0::2],b[1::2]])(np.ascontiguousarray(a.T,'i2').view('u1').ravel())
    H['ix']=put(ix[u].T,'u2');H['iw']=put(wq[u].T,'u1');H['off']=put(np.round(off[u]*1e4).T,'i2');H['ref']=put(np.round(p.x[u]*1e4).T,'i2');H['nor']=put(np.round(nrm[u]*127).T,'i1');H['bi']=put(bi[u].T,'u1');H['bw']=put(bq[u].T,'u1');H['campo']=put(np.round(np.clip(C[u],-320,320)*100).T,'i2');H['lod']=[put(l,'u2') for l in L]
    if hasattr(p,'sob'): H['sob']=p.sob;H['pr']=put(np.round(p.pr[u]*1e4).T,'i2');H['ao']=put(np.round(p.ao[u]*200),'u1')
    nz_=np.nonzero(cob>0)[0]; H['cob']=[put(np.diff(np.r_[0,nz_]),'u2'),put(np.clip(cob[nz_]*20,0,255),'u1')]
    import gzip;j=json.dumps(H,separators=(',',':')).encode();j+=b' '*((4-len(j)%4)%4);raw=np.uint32(len(j)).tobytes()+j+bytes(B);o=gzip.compress(raw,9,mtime=0);os.makedirs('../roupa',exist_ok=True);open(f'../roupa/{p.nome}-{c.sx}.bin.gz' if not hasattr(p,'sob') else f'../roupa/{p.nome}@{p.sob}.bin.gz','wb').write(o); print('  gravado',p.nome,c.sx,'v',len(u),'tri',[len(l)//3 for l in L],len(o)//1024,'KB',flush=True)
def faz(c,n):
    if n in SAIAS: g=saia(c,n,*SAIAS[n]);t={};p=acaba(g,c,{})
    elif n in CALCADO: return calcado(c,n),{},None
    else: t=dict(MODELO[n]);a={k:t[k] for k in('folga','longo','mar','fixa','dobra','grav') if k in t};g=costura(c,n,t['f'],**a);p=acaba(g,c,t)
    return p,t,g
if __name__=='__main__':
    nomes=sys.argv[1:] or [*MODELO,*SAIAS,*CALCADO]
    for c in CP:
        for n in nomes:
            if c.sx=='m' and n in('baixo_top',*SAIAS,'sapatilha'):continue
            p,t,g=faz(c,n); alvo=5200 if n in('jeans','calca_larga','moletom_calca','moletom','camisa','jaqueta','blazer','cardiga') else 4200; f=min(1,alvo/len(p.T)); grava(p,c,g,t,(f,f*.42,f*.12,f*.035))
