# As peças de concreto do poste: toco, tronco, ponta e cacos. Usa a pele do poste de perto (perto/poste.py) para trocar sem ninguém ver.
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); PT=AQ+'/../perto/'; sys.path[:0]=[AQ,PT]
from ajuda import *; import numpy as np; from fratura import quebra,liso
H=9.2; R0=.165; R1=.100; raio=lambda z:R0+(R1-R0)*z/H; parede=lambda z:.056-.0009*z
FONTE=open(PT+'poste.py').read().replace('(-2.35,.46,.10,.015),','').replace('for z in(.55,1.13,2.42):\n    fita(z)','for z in(.20,1.13,2.42):\n    fita(z)').replace('for z in(.55,1.13,2.42):\n        w=z','for z in(.20,1.13,2.42):\n        w=z')
def malha_pele(LASCA,Ns):   # a mesma conta de pele() do poste.py, em numpy
    from scipy.interpolate import RegularGridInterpolator as I
    def P(a,z):
        a=np.asarray(a,float); z=np.asarray(z,float); return np.array([Ns(x,y) for x,y in zip(a.ravel(),z.ravel())]).reshape(a.shape)
    def tabela(z0,z1,p=.004):
        A=np.linspace(-pi,pi,361); Z=np.arange(z0-.02,z1+.02+p,p); T=np.array([[Ns(a,z) for z in Z] for a in A]); T[-1]=T[0]; f=I((A,Z),T,bounds_error=False,fill_value=None); return lambda a,z:f(np.stack([np.broadcast_to(a,np.shape(z)),z],-1))
    return P,tabela
NF=8; af=[.35+2*pi*i/NF for i in range(NF)]; rf=lambda z:raio(z)-.027
FERROS=[(lambda z,a=a:np.cos(a)*rf(z),lambda z,a=a:np.sin(a)*rf(z)) for a in af]
def zona(tab,z0,z1,zc,a0,sobe,desce,nc,sem,h):
    R=np.random.default_rng(sem); dentro=lambda a,z:raio(z)-parede(z)+.004*np.sin(3*a+z*7)
    imp=lambda a:np.clip(.62+.62*np.cos(a-a0),0,1)**1.15
    S=[]; t=0   # sementes: cacos grandes na frente, miúdos na beira
    while len(S)<nc and t<9000:
        t+=1; a=a0+R.normal(0,1.15); z=zc+R.uniform(-desce,sobe)*imp(a); r=raio(z)-R.uniform(.006,.050); q=np.array([math.cos(a)*r,math.sin(a)*r,z]); d=.030+.055*R.random()**2
        if imp(a)<.10 or any(np.linalg.norm((q-s[0])*[1,1,.8])<(d+s[1])*.62 for s in S): continue
        S.append((q,d))
    from scipy.spatial import cKDTree; T=cKDTree(np.array([s[0] for s in S])*[1,1,.8])
    def rot(x,y,z,N):
        a=np.arctan2(y,x); k=imp(a); d=N[0]*.013+N[3]*.0032+N[4]*.0010; m=zc+.022*np.sin(2*a+sem)+.16*(raio(zc)-np.hypot(x,y))-.05*np.cos(a-a0)*(sem%2)+N[1]*.013+N[3]*.0038+N[4]*.0011; lo=m-desce*k*(.85+.16*N[2]); up=m+sobe*k*(.85+.16*N[2]); fino=(up-lo)<.030; lo=np.where(fino,m,lo); up=np.where(fino,m,up)
        q=np.stack([x+d,y+N[1]*.013+N[3]*.0032,(z+N[2]*.013+N[4]*.001)],-1).reshape(-1,3)*[1,1,.8]; i=T.query(q,workers=-1)[1].reshape(x.shape)+3; return np.where(z<lo,1,np.where(z>=up,2,i))
    return quebra(z0,z1,h,tab(z0,z1),dentro,rot,FERROS,sem)
def zip_aneis(A,B,ia,ib):   # costura dois anéis com números diferentes de pontos (ângulos A,B em ordem)
    f=[]; i=j=0; na,nb=len(A),len(B); A=np.r_[A,A[0]+2*pi]; B=np.r_[B,B[0]+2*pi]
    while i<na or j<nb:
        if j>=nb or(i<na and A[i+1]<=B[j+1]): f.append((ia[i%na],ia[(i+1)%na],ib[j%nb])); i+=1
        else: f.append((ia[i%na],ib[(j+1)%nb],ib[j%nb])); j+=1
    return f
class Peca:
    def __init__(s): s.v=[];s.f=[];s.m=[];s.c=[];s.n=0
    def poe(s,v,f,m,c): v=np.asarray(v); s.v.append(v); s.f+=[tuple(int(i)+s.n for i in q) for q in f]; s.m+=[m]*len(f); s.c.append(np.broadcast_to(c,(len(v),3))); s.n+=len(v); return s.n-len(v)
def cor_quebra(cor,tom,R):   # argamassa, pedra, cova
    a=np.ones((len(cor),3))*(.90+.16*R.random((len(cor),1))); p=np.stack([.30+.30*tom,.30+.30*tom,.33+.29*tom],1)*(.8+.4*R.random((len(cor),1))); q=np.where(tom<.13)[0]; p[q]*=[1.35,.98,.80]; a[cor==1]=p[cor==1]; a[cor==2]*=.74; return a
def monta(pele,tab,suja,h1=.0033,h2=.0038):
    z1=zona(tab,.26,.92,.60,pi,.22,.17,38,5,h1); z2=zona(tab,3.42,3.98,3.70,2.2,.10,.12,11,8,h2); R=np.random.default_rng(2); pcs={}
    def junta(nome,parts):
        p=pcs.setdefault(nome,Peca())
        for k,(v,f,cor,tom,iz) in parts.items():
            if k=='pele': c=suja(v)
            elif k=='quebra': c=cor_quebra(cor,tom,R)
            else: c=np.ones((len(v),3))*(.62 if k=='oco' else .8)
            b=p.poe(v,f,'concreto_quebrado' if k in('quebra','canal') else 'concreto',c); p.__dict__.setdefault('an',{})[(k,len(p.v))]=(v,iz,b)
        return p
    P={n:junta(n,q) for n,q in(('toco',z1[1]),)}; junta('tronco',z1[2]); junta('tronco',z2[1]); junta('ponta',z2[2])
    for i,(k,q) in enumerate(sorted((k,q) for k,q in z1.items() if k>2)): junta('caco_a%02d'%i,q)
    for i,(k,q) in enumerate(sorted((k,q) for k,q in z2.items() if k>2)): junta('caco_b%02d'%i,q)
    # segmentos lisos, com a pele detalhada do poste de perto
    def aneis(p,tipo,alto):   # borda aberta de cada zona
        o=[]
        for (k,_),(v,iz,b) in p.an.items():
            if k!=tipo: continue
            j=np.where(iz==(iz.max() if alto else 0))[0]
            if len(j): z=v[j,2]; j=j[np.abs(z-(z.max() if alto else z.min()))<1e-6]; a=np.arctan2(v[j,1],v[j,0]); s=np.argsort(a); o.append((v[j,2].mean(),a[s],j[s]+b))
        return o
    def seg(nome,Z,A,tipo,liga):   # liga: [(anel, extremo 0/-1)]
        p=pcs[nome]; na=len(A); f=[]; v=[]
        for z in Z:
            for a in A: r=pele(a,z) if tipo=='pele' else raio(z)-parede(z)+.004*math.sin(3*a+z*7); v.append((math.cos(a)*r,math.sin(a)*r,z))
        for i in range(len(Z)-1):
            for k in range(na): q=(i*na+k,i*na+(k+1)%na,(i+1)*na+(k+1)%na,(i+1)*na+k); f.append(q if tipo=='pele' else q[::-1])
        v=np.array(v); b=p.poe(v,f,'concreto',suja(v) if tipo=='pele' else .62*np.ones(3)); ext=[]
        for (z,a,j),e in liga:
            base=b+(0 if e==0 else (len(Z)-1)*na); g=zip_aneis(np.array(A),a,[base+k for k in range(na)],list(j)); g=g if (e==-1)==(tipo=='pele') else [t[::-1] for t in g]; p.f+=g; p.m+=['concreto']*len(g)
        return b,na,len(Z)
    return pcs,aneis,seg,z1,z2
