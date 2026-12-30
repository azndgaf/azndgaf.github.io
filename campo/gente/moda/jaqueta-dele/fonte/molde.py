# molde -> malha -> pano. Tudo em metro. Painel: contorno por arestas nomeadas, sentido anti-horario.
import numpy as np,ctypes
from scipy.spatial import Delaunay,cKDTree
from scipy import ndimage as nd
from matplotlib.path import Path
def cr2(a,b):return a[:,0]*b[:,1]-a[:,1]*b[:,0]
lib=ctypes.CDLL('./pano.so')
def bez(p0,p1,p2,p3,n=60):
    t=np.linspace(0,1,n)[:,None];p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3))
    return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3
def reta(*p):return np.array(p,float)
def comp(c):return np.linalg.norm(np.diff(c,axis=0),axis=1).sum()
def reamostra(c,n):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];t=np.linspace(0,d[-1],n+1)
    return np.c_[np.interp(t,d,c[:,0]),np.interp(t,d,c[:,1])]
class Peca:
    """paineis: {nome:(lista de (aresta,curva)), poe(xy)->xyz}; costuras: [(pA,aA,pB,aB,inverte)]"""
    def __init__(s,h):s.h=h;s.P={};s.S=[];s.ordem=[]
    def painel(s,nome,arestas,poe,grao=0):s.P[nome]=dict(a=arestas,poe=poe);s.ordem.append(nome)
    def cose(s,pA,aA,pB,aB,inv=True):s.S.append((pA,aA,pB,aB,inv))
    def malha(s,mult=1):
        h=s.h;N={}
        for pA,aA,pB,aB,_ in s.S:
            l=max(comp(dict(s.P[pA]['a'])[aA]),comp(dict(s.P[pB]['a'])[aB]));k=(pA,aA),(pB,aB)
            v=max(2,int(round(l/h)));v=max(v,N.get(k[0],0),N.get(k[1],0));N[k[0]]=N[k[1]]=v
        for _ in range(3):
            for pA,aA,pB,aB,_i in s.S:
                v=max(N[pA,aA],N[pB,aB]);N[pA,aA]=N[pB,aB]=v
        UV=[];F=[];PN=[];X=[];s.idx={};s.borda={};base=0
        rng=np.random.default_rng(3)
        for ip,nome in enumerate(s.ordem):
            P=s.P[nome];pts=[];ids={}
            for a,c in P['a']:
                n=N.get((nome,a)) or max(1,int(round(comp(c)/h)));q=reamostra(np.asarray(c,float),n);ids[a]=(len(pts),n);pts+=list(q[:-1])
            B=np.array(pts);nb=len(B)
            area=.5*np.sum(B[:,0]*np.roll(B[:,1],-1)-np.roll(B[:,0],-1)*B[:,1]);assert area>0,(nome,'sentido')
            for a,(i0,n) in ids.items(): s.idx[nome,a]=base+(np.arange(i0,i0+n+1)%nb)
            lo,hi=B.min(0),B.max(0);gx=np.arange(lo[0],hi[0]+h,h);gy=np.arange(lo[1],hi[1]+h,h*.866)
            G=np.array([(x+(h/2 if j%2 else 0),y) for j,y in enumerate(gy) for x in gx]);G+=rng.normal(0,h*.06,G.shape)
            path=Path(B);seg=np.concatenate([np.linspace(B[i],B[(i+1)%nb],4)[:-1] for i in range(nb)])
            G=G[path.contains_points(G)];G=G[cKDTree(seg).query(G)[0]>h*.55]
            U=np.r_[B,G];t=Delaunay(U).simplices;ce=U[t].mean(1);t=t[path.contains_points(ce)]
            a2=cr2(U[t[:,1]]-U[t[:,0]],U[t[:,2]]-U[t[:,0]]);t=t[abs(a2)>1e-9];a2=a2[abs(a2)>1e-9];t[a2<0]=t[a2<0][:,::-1]
            UV.append(U);F.append(t+base);PN+= [ip]*len(U);X.append(P['poe'](U));s.borda[nome]=base+np.arange(nb);s.P[nome]['faixa']=(base,base+len(U));base+=len(U)
        s.uv=np.concatenate(UV);s.f=np.concatenate(F);s.pn=np.array(PN,np.int32);s.x=np.concatenate(X)
        cs=[]
        for pA,aA,pB,aB,inv in s.S:
            i=s.idx[pA,aA];j=s.idx[pB,aB];cs.append(np.c_[i,j[::-1] if inv else j])
        s.cs=np.concatenate(cs) if cs else np.zeros((0,2),int);s.cs=s.cs[s.cs[:,0]!=s.cs[:,1]]
        return s
    def molas(s,estica=1e-7,dobra=1e-3,longe=None,comprime=None):
        f=s.f;e=np.sort(np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]],1);op=np.r_[f[:,2],f[:,0],f[:,1]]
        o=np.lexsort((e[:,1],e[:,0]));e=e[o];op=op[o];m=(e[1:]==e[:-1]).all(1);E=np.unique(e,axis=0)
        D=np.c_[op[:-1][m],op[1:][m]]
        L=lambda q:np.linalg.norm(s.uv[q[:,0]]-s.uv[q[:,1]],axis=1)
        rng=np.random.default_rng(1)
        ee=[E,D];C=[np.full(len(E),estica),np.full(len(D),dobra)];Cc=[np.full(len(E),comprime or estica*4),np.full(len(D),dobra)]
        if longe: # molas compridas no molde: pano grosso nao faz dobra miuda
            for r,k in longe:
                for nome in s.ordem:
                    a,b=s.P[nome]['faixa'];t=cKDTree(s.uv[a:b]);q=t.query_pairs(r*1.1,output_type='ndarray');q=q[np.linalg.norm(s.uv[a+q[:,0]]-s.uv[a+q[:,1]],axis=1)>r*.9]
                    q=q[rng.permutation(len(q))[:(b-a)*4]]+a;ee.append(q);C.append(np.full(len(q),k*.3));Cc.append(np.full(len(q),k))
        e=np.concatenate(ee);C=np.concatenate(C);Cc=np.concatenate(Cc);l=L(e)
        if getattr(s,'iguala',True):
            key={(int(a),int(b)):i for i,(a,b) in enumerate(E)}
            for pA,aA,pB,aB,inv in s.S:
                i=s.idx[pA,aA];j=s.idx[pB,aB];j=j[::-1] if inv else j
                for q in range(len(i)-1):
                    a=key.get((min(i[q],i[q+1]),max(i[q],i[q+1])));b=key.get((min(j[q],j[q+1]),max(j[q],j[q+1])))
                    if a is not None and b is not None:l[a]=l[b]=(l[a]+l[b])/2
        if getattr(s,'vinco',None) is not None:   # linhas onde o pano dobra livre: (painel, y0)
            for nome,y0 in s.vinco:
                a,b=s.P[nome]['faixa'];m=(e[:,0]>=a)&(e[:,0]<b)&(e[:,1]>=a)&(e[:,1]<b)&((s.uv[e[:,0],1]-y0)*(s.uv[e[:,1],1]-y0)<0);m[:len(E)]=False;C[m]=1;Cc[m]=1
        p=rng.permutation(len(e))
        s.e,s.L,s.C,s.Cc=e[p].astype(np.int32),l[p].astype('f'),C[p].astype('f'),Cc[p].astype('f');return s
    def sim(s,campo,quadros,sub=16,marg=.003,atr=.5,grav=9.8,amort=2.,esp=None,rampa=0,vmax=2.,peso=.2,alvo=None,kalvo=None,auto=True,vento=None,fixo=None):
        n=len(s.x);x=np.ascontiguousarray(s.x,'f').copy()
        if not hasattr(s,'v') or s.v is None:s.v=np.zeros((n,3),'f')
        if not hasattr(s,'w'):
            a=.5*abs(cr2(s.uv[s.f[:,1]]-s.uv[s.f[:,0]],s.uv[s.f[:,2]]-s.uv[s.f[:,0]]));m=np.bincount(s.f.ravel(),np.repeat(a/3,3),n)*peso;m=np.maximum(m,np.median(m)*.4);s.w=(1/m/ (1/np.median(m))).astype('f');s.mm=np.median(m)
        w=s.w.copy()
        if fixo is not None:w[fixo]=0
        g=campo;P=lambda a:a.ctypes.data_as(ctypes.c_void_p) if a is not None else None
        cs=s.cs.astype(np.int32);cs=np.ascontiguousarray(cs[np.random.default_rng(0).permutation(len(cs))]);sl=np.linalg.norm(x[cs[:,0]]-x[cs[:,1]],axis=1).astype('f')
        mg=np.broadcast_to(np.asarray(marg,'f'),(n,)).copy();F=ctypes.c_float
        uv=np.ascontiguousarray(s.uv,'f');al=None if alvo is None else np.ascontiguousarray(alvo,'f');ka=None if kalvo is None else np.ascontiguousarray(kalvo,'f')
        vt=None if vento is None else np.array(vento,'f')
        lib.sim(n,P(x),P(s.v),P(w),len(s.e),P(s.e),P(s.L),P(s.C),P(s.Cc),len(cs),P(cs),P(sl),P(g.d),*g.d.shape,P(g.o),F(g.c),P(mg),F(atr),F(grav),F(amort),quadros,sub,F(esp or s.h*.75),P(uv),P(s.pn),F(rampa),F(vmax),P(al),P(ka),int(auto),P(vt))
        s.x=x.astype(float);assert np.isfinite(x).all();return s
    def solda(s):
        """indice unico por vertice costurado"""
        n=len(s.x);r=np.arange(n)
        def a(i):
            while r[i]!=i:r[i]=r[r[i]];i=r[i]
            return i
        for i,j in s.cs:
            p,q=a(i),a(j)
            if p!=q:r[max(p,q)]=min(p,q)
        r=np.array([a(i) for i in range(n)]);u,inv=np.unique(r,return_inverse=True);k=np.bincount(inv)
        X=np.c_[[np.bincount(inv,s.x[:,i])/k for i in range(3)]].T;return X,inv
    def normais(s):
        X,inv=s.solda();t=X[inv[s.f]];q=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);N=np.zeros_like(X)
        for k in range(3):np.add.at(N,inv[s.f[:,k]],q)
        N/=np.linalg.norm(N,axis=1)[:,None]+1e-12;return X,inv,N[inv]
class Campo:
    """distancia com sinal numa grade: corpo mais roupas ja prontas"""
    def __init__(s,v,f,c=.004,extra=(),folga=.05,chao=None):
        s.c=c;lo=v.min(0)-folga;hi=v.max(0)+folga
        for x,_ in extra:lo=np.minimum(lo,x.min(0)-folga);hi=np.maximum(hi,x.max(0)+folga)
        s.o=lo.astype('f');D=np.ceil((hi-lo)/c).astype(int)+2;oc=np.zeros(D,bool)
        def poe(x,t):
            if t.shape[1]==4:t=np.r_[t[:,[0,1,2]],t[:,[0,2,3]]]
            T=x[t];l=np.linalg.norm(T-np.roll(T,1,1),axis=2).max(1);n=np.ceil(l/(c*.7)).astype(int)
            for k in np.unique(n):
                Q=T[n==k];k=max(k,1);ii=[(i/k,j/k) for i in range(k+1) for j in range(k+1-i)]
                for a,b in ii:
                    q=((Q[:,0]*(1-a-b)+Q[:,1]*a+Q[:,2]*b-lo)/c+.5).astype(int);oc[q[:,0],q[:,1],q[:,2]]=1
        poe(v,f)
        for x,t in extra:poe(x,t)
        for z in range(D[2]):
            if oc[:,:,z].any():oc[:,:,z]=nd.binary_fill_holes(oc[:,:,z])
        if chao is not None:oc[:,:,:max(int((chao-lo[2])/c),0)]=1
        s.oc=oc;d=nd.distance_transform_edt(~oc)-nd.distance_transform_edt(oc)+.0
        d=np.where(oc,d+.5,d-.5);s.d=np.ascontiguousarray(nd.gaussian_filter(d.astype('f'),.8)*c,'f')
def corpo(n):
    d=np.load(f'./corpo_{n}.npz');return {k:d[k] for k in d.files}
