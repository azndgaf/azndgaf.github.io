# do molde simulado para: malha de jogo, malha alta, atlas pintado (altura, cor, aspereza), normal assada
import numpy as np,pickle,sys
from scipy.spatial import cKDTree,Delaunay
from scipy.ndimage import gaussian_filter,map_coordinates
from matplotlib.tri import Triangulation
from matplotlib.path import Path
from molde import Peca,cr2,bez,reta
from junta import weld,normais,bordas
mm=1e-3
def ss(a,b,x):
    t=np.clip((x-a)/(b-a+1e-12),0,1);return t*t*(3-2*t)
_R={}
def ruido(n,s,seed):
    """ruido liso periodico n x n, sigma em px (tupla y,x)"""
    k=(n,s,seed)
    r=np.random.default_rng(seed).standard_normal((n,n),dtype='f')
    f=np.fft.rfft2(r);sy,sx=(s,s) if np.isscalar(s) else s;fy=np.fft.fftfreq(n)[:,None];fx=np.fft.rfftfreq(n)[None]
    r=np.fft.irfft2(f*np.exp(-2*np.pi**2*((fy*sy)**2+(fx*sx)**2)),(n,n)).astype('f');return r/r.std()
class Atlas:
    def __init__(s,nome,T=4096,marg=.006):
        d=s.d=pickle.load(open(f'./{nome}_f.pkl','rb'));s.nome=nome;s.T=T;s.ordem=d['ordem']
        s.cont={p:[(a,np.asarray(c,float)) for a,c in d['contornos'][p]] for p in s.ordem}
        bb={p:(np.concatenate([c for _,c in s.cont[p]]).min(0)-marg,np.concatenate([c for _,c in s.cont[p]]).max(0)+marg) for p in s.ordem}
        dim={p:bb[p][1]-bb[p][0] for p in s.ordem};best=None
        for W in np.linspace(max(d_[0] for d_ in dim.values()),3,300):
            x=y=h=0;pos={};mx=0
            pr=sorted(s.ordem,key=lambda p:-dim[p][1]);
            # prateleira com empilhamento: tenta por em cima de coluna livre
            cols=[] # (x,w,y_topo)
            sk=[(0.,W,0.)]
            for p in pr:
                w,hh=dim[p];b=None
                for i in range(len(sk)):
                    x0=sk[i][0]
                    if x0+w>W+1e-9:break
                    yy=0;j=i;c=x0
                    while j<len(sk) and sk[j][0]<x0+w-1e-9:yy=max(yy,sk[j][2]);j+=1
                    if b is None or yy+hh<b[0]-1e-9:b=(yy+hh,x0,yy)
                if b is None:break
                top,x0,yy=b;pos[p]=(x0,yy);new=[]
                for (a,ww,t) in sk:
                    e=a+ww
                    if e<=x0+1e-9 or a>=x0+w-1e-9:new.append((a,ww,t));continue
                    if a<x0-1e-9:new.append((a,x0-a,t))
                    if e>x0+w+1e-9:new.append((x0+w,e-x0-w,t))
                new.append((x0,w,top));sk=sorted(new)
            else:
                L=max(W,max(t for _,_,t in sk))
                if best is None or L<best[0]:best=(L,pos)
        s.L,pos=best;s.off={p:np.array(pos[p])-bb[p][0] for p in s.ordem};s.bb=bb;s.esc=T/s.L
        print(nome,'atlas %.2f m, %.2f mm por ponto'%(s.L,1000*s.L/T))
        # mapas por texel
        s.pn=np.full((T,T),-1,np.int8);s.X=np.zeros((T,T),'f');s.Y=np.zeros((T,T),'f');s.dentro=np.zeros((T,T),bool)
        for i,p in enumerate(s.ordem):
            a=((bb[p][0]+s.off[p])*s.esc).astype(int);b=np.minimum(((bb[p][1]+s.off[p])*s.esc).astype(int)+1,T)
            xx,yy=np.meshgrid((np.arange(a[0],b[0])+.5)/s.esc-s.off[p][0],(np.arange(a[1],b[1])+.5)/s.esc-s.off[p][1])
            sl=np.s_[a[1]:b[1],a[0]:b[0]];s.pn[sl]=i;s.X[sl]=xx;s.Y[sl]=yy;s.d[p]=sl
            B=np.concatenate([c[:-1] for _,c in s.cont[p]]);s.dentro[sl]=Path(B).contains_points(np.c_[xx.ravel(),yy.ravel()]).reshape(xx.shape)
        s.h=np.zeros((T,T),'f');s.linha=np.zeros((T,T),'f')
    def uv(s,p,xy):return (np.asarray(xy)+s.off[p])/s.L
    def janela(s,p):
        sl=s.d[p];return sl,s.X[sl],s.Y[sl]
    def dist(s,p,curva):
        """distancia e arco ate uma curva, na janela do painel"""
        k=('q',p,curva if isinstance(curva,str) else None)
        if k[2] and k in s.d:return s.d[k]
        c=dict(s.cont[p])[curva] if isinstance(curva,str) else np.asarray(curva,float)
        l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];n=int(l[-1]/.0012)+2;t=np.linspace(0,l[-1],n);q=np.c_[np.interp(t,l,c[:,0]),np.interp(t,l,c[:,1])]
        sl,x,y=s.janela(p);P=np.c_[x.ravel(),y.ravel()];d,i=cKDTree(q).query(P,workers=2)
        # refina para nao serrilhar
        i0=np.clip(i,1,n-2);tg=q[i0+1]-q[i0-1];tg/=np.linalg.norm(tg,axis=1)[:,None]+1e-12;e=P-q[i];al=(e*tg).sum(1);al=np.where((i==0)|(i==n-1),np.clip(al,-.0006,.0006)*0,np.clip(al,-.0007,.0007))
        d=np.sqrt(np.maximum((e**2).sum(1)-al**2,0));r=(d.reshape(x.shape).astype('f'),(t[i]+al).reshape(x.shape).astype('f'))
        if k[2]:s.d[k]=r
        return r
    def ponto(s,p,curva,rec,passo=3.2,larg=.45,alt=.35,cor=1,afunda=.25,mask=None):
        """pesponto: rec em mm para dentro da curva"""
        d,a=s.dist(p,curva);sl=s.d[p];q=(d-rec*mm)/(larg*mm);k=np.exp(-q*q);f=np.clip(np.cos(2*np.pi*a/(passo*mm))*2.5+1.3,0,1);m=1 if mask is None else mask
        s.h[sl]+=(-afunda*np.exp(-(q/2.6)**2)+k*f*alt)*m;s.linha[sl]=np.maximum(s.linha[sl],k*f*cor*m)
    def degrau(s,p,curva,ate,alt,moleza=.6,mask=None):
        """camada extra de pano de 0 ate 'ate' mm da curva"""
        d,_=s.dist(p,curva);sl=s.d[p];s.h[sl]+=alt*ss(moleza,-moleza,(d/mm-ate))*(1 if mask is None else mask)
    def poligono(s,p,pts):
        """distancia com sinal ao poligono, mm, positivo dentro"""
        pts=np.asarray(pts,float);c=np.r_[pts,pts[:1]];d,a=s.dist(p,c);sl,x,y=s.janela(p);i=Path(pts).contains_points(np.c_[x.ravel(),y.ravel()]).reshape(x.shape);return np.where(i,d,-d)/mm,a
    # ---- malha
    def alta(s):
        d=s.d;P=d['X'][d['inv']];return P,d['f'],d['uv'],d['pn'],d['N'][d['inv']]
    def acha(s,p,xy):
        """posicao 3D, normal, eixos do molde num ponto do molde"""
        d=s.d;a,b=d['faixa'][p];k=('tri',p)
        if k not in d:
            f=d['f'];m=(f[:,0]>=a)&(f[:,0]<b);f=f[m];c=d['uv'][f].mean(1);d[k]=(f,cKDTree(c))
        f,t=d[k];xy=np.atleast_2d(xy).astype(float);_,I=t.query(xy,k=min(16,len(f)));best=None
        A=d['uv'][f[I][...,0]];B=d['uv'][f[I][...,1]];C=d['uv'][f[I][...,2]];q=xy[:,None]
        c2=lambda u,v:u[...,0]*v[...,1]-u[...,1]*v[...,0];ar=c2(B-A,C-A);w1=c2(q-A,C-A)/ar;w2=c2(B-A,q-A)/ar;w0=1-w1-w2;W=np.stack([w0,w1,w2],-1);mi=W.min(-1);j=mi.argmax(1);r=np.arange(len(xy));W=W[r,j];W=np.clip(W,-.02,None);W/=W.sum(1)[:,None];F=f[I[r,j]]
        X=d['X'][d['inv']];N=d['N'][d['inv']];T=X[F];P=(T*W[...,None]).sum(1);n=(N[F]*W[...,None]).sum(1);n/=np.linalg.norm(n,axis=1)[:,None]
        u=d['uv'][F];e1,e2=u[:,1]-u[:,0],u[:,2]-u[:,0];de=c2(e1,e2)[:,None];tu=((T[:,1]-T[:,0])*e2[:,1:]-(T[:,2]-T[:,0])*e1[:,1:])/de;tu-=(tu*n).sum(1)[:,None]*n;tu/=np.linalg.norm(tu,axis=1)[:,None];return P,n,tu,np.cross(n,tu)
    def jogo(s,h,livres,esp=1.6,dobra=14):
        """malha leve no mesmo molde. livres: [(painel,aresta)] que ganham espessura"""
        P=Peca(h);d=s.d
        for p in s.ordem:P.painel(p,s.cont[p],lambda U:np.zeros((len(U),3)))
        P.S=[tuple(c) for c in d['S']];P.malha();x=np.zeros((len(P.uv),3));n=np.zeros_like(x)
        for p in s.ordem:
            a,b=P.P[p]['faixa'];x[a:b],n[a:b],_,_=s.acha(p,P.uv[a:b])
        P.x=x;X,inv=P.solda();x=X[inv];F=P.f;uv=[P.uv];pn=[P.pn];xs=[x];fs=[F];ns=None
        N=normais(X,inv[F])[inv];ns=[N];base=len(x)
        for p,a in livres:
            i=P.idx[p,a];ip=s.ordem.index(p);c=P.uv[i];t=np.gradient(c,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-12;q=np.c_[-t[:,1],t[:,0]]  # dentro = esquerda do sentido anti-horario
            c2=c+q*dobra*mm;p2,n2,_,_=s.acha(p,c2);m=len(i);b0=x[i];n0=N[i]
            r0=b0;r1=b0-n0*esp*mm;r2=p2-n2*esp*1.15*mm
            tt=np.gradient(b0,axis=0);fora=np.cross(tt,n0);fora/=np.linalg.norm(fora,axis=1)[:,None]+1e-12
            for r,u,nn in((r0,c,fora),(r1,c,fora),(r1,c,-n0),(r2,c2,-n2)):xs.append(r);uv.append(u);pn.append(np.full(m,ip));ns.append(nn)
            k=np.arange(m-1)
            for o in(0,2*m):
                A=base+o+k;B=A+1;C=A+m;D=C+1;fs.append(np.r_[np.c_[A,C,B],np.c_[B,C,D]])
            base+=4*m
        s.lx,s.lf,s.lpn,s.ln=np.concatenate(xs),np.concatenate(fs),np.concatenate(pn),np.concatenate(ns);U=np.concatenate(uv);s.lxy=U
        s.luv=np.array([s.uv(s.ordem[a],b) for a,b in zip(s.lpn,U)]);s.ncorpo=len(P.x);s.fcorpo=len(P.f);s.P=P;s.inv=inv
        print(s.nome,'jogo',len(s.lf),'tri; alta',len(d['f']));return s
    def raster(s,uvp,f,val):
        """interpola atributo por vertice dentro do atlas, com pequena sobra"""
        T=s.T;out=np.zeros((T,T,val.shape[1]),'f');cob=np.zeros((T,T),bool);U=uvp*T-.5
        for g in range(0,len(f),4000):
            ff=f[g:g+4000];A,B,C=U[ff[:,0]],U[ff[:,1]],U[ff[:,2]];ar=cr2(B-A,C-A);lo=np.floor(np.minimum(np.minimum(A,B),C)).astype(int)-1;hi=np.ceil(np.maximum(np.maximum(A,B),C)).astype(int)+1;w=(hi-lo).max()
            j,i=np.mgrid[0:w+1,0:w+1];px=lo[:,0][:,None,None]+i;py=lo[:,1][:,None,None]+j
            wa=lambda P,Q:(Q[:,0]-P[:,0])[:,None,None]*(py-P[:,1][:,None,None])-(Q[:,1]-P[:,1])[:,None,None]*(px-P[:,0][:,None,None])
            w2=wa(A,B)/ar[:,None,None];w0=wa(B,C)/ar[:,None,None];w1=1-w0-w2;e=2.5/np.sqrt(abs(ar))[:,None,None];m=(w0>-.0005)&(w1>-.0005)&(w2>-.0005)&(px>=0)&(py>=0)&(px<T)&(py<T)
            k=np.nonzero(m);v=val[ff[k[0]]];o=w0[m][:,None]*v[:,0]+w1[m][:,None]*v[:,1]+w2[m][:,None]*v[:,2];out[py[m],px[m]]=o;cob[py[m],px[m]]=1
        return out,cob
    def curvatura(s):
        """convexo positivo: quina que gasta. por vertice da malha simulada, em varias larguras"""
        d=s.d;X,F=d['X'],d['F'];_,e=bordas(F);n=len(X);I=np.r_[e[:,0],e[:,1]];J=np.r_[e[:,1],e[:,0]];dg=np.maximum(np.bincount(I,minlength=n),1)[:,None];av=lambda A:np.c_[[np.bincount(I,A[J,k],n) for k in range(A.shape[1])]].T/dg
        N=normais(X,F);k=-((av(X)-X)*N).sum(1)[:,None];a=k.copy()
        for _ in range(3):a=av(a)*.6+a*.4
        Y=X.copy()
        for _ in range(12):Y=av(Y)
        b=((X-Y)*N).sum(1)[:,None];return np.c_[a/np.percentile(abs(a),95),b/np.percentile(abs(b),95)]
    def assa(s,forca=1.):
        """normal: malha simulada vista da malha de jogo, mais a altura pintada"""
        for k in [k for k in s.d if isinstance(k,tuple) and k[0]=='q']:del s.d[k]
        s.nj=s.na=None;d=s.d;U=np.array([s.off[p] for p in s.ordem])[d['pn']];uvh=(d['uv']+U)/s.L
        nh,c1=s.raster(uvh,d['f'],d['N'][d['inv']]);cu=s.curvatura()[d['inv']];cv,_=s.raster(uvh,d['f'],cu);s.curva=cv
        nc=s.ncorpo;f=s.lf[:s.fcorpo];nl,c2=s.raster(s.luv[:nc],f,s.ln[:nc])
        # tangente por vertice da malha leve
        x,u=s.lx[:nc],s.luv[:nc];e1,e2=x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]];a,b=u[f[:,1]]-u[f[:,0]],u[f[:,2]]-u[f[:,0]];r=1/cr2(a,b)[:,None];t=(e1*b[:,1:]-e2*a[:,1:])*r;Tn=np.zeros((nc,3))
        for k in range(3):np.add.at(Tn,f[:,k],t)
        Tn/=np.linalg.norm(Tn,axis=1)[:,None]+1e-15;tl,_=s.raster(s.luv[:nc],f,Tn)
        hx=(np.gradient(s.h,axis=1)*mm*s.esc*forca).astype('f');hy=(np.gradient(s.h,axis=0)*mm*s.esc*forca).astype('f')
        ok=c1&c2;T=s.T;M=np.zeros((T,T,3),'f');A=np.zeros((T,T,3),'f');nz=lambda q:q/(np.sqrt((q*q).sum(2))[...,None]+np.float32(1e-9))
        for a in range(0,T,256):
            q=np.s_[a:a+256];h1,l1,t1=nz(nh[q]),nz(nl[q]),tl[q];t1=nz(t1-(t1*l1).sum(2)[...,None]*l1);b1=np.cross(l1,t1);th=nz(t1-(t1*h1).sum(2)[...,None]*h1);bh=np.cross(h1,th);w=nz(h1-hx[q][...,None]*th-hy[q][...,None]*bh)
            m=np.stack([(w*t1).sum(2),(w*b1).sum(2),(w*l1).sum(2)],-1);m[~ok[q]]=0;M[q]=m;A[q]=nz(np.stack([-hx[q],-hy[q],np.ones_like(hx[q])],-1))
        del nh,nl,tl;s.nj=s.sangra(M,ok,np.array([0,0,1.],'f'));s.na=A;return s
    def sangra(s,M,ok,vazio,px=10):
        M=M.copy();o=ok.copy()
        for _ in range(px):
            ac=np.zeros_like(M);c=np.zeros(o.shape,'f')
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
                q=np.roll(o,(dy,dx),(0,1));ac+=np.roll(M,(dy,dx),(0,1))*q[...,None];c+=q
            n=(~o)&(c>0);M[n]=ac[n]/c[n][:,None];o|=n
        M[~o]=vazio;return M
