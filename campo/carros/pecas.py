# Ferramentas de peça: revolução, varredura, chapa em relevo, escultura por função
import numpy as np, triangle as tr, shapely
from shapely.geometry import Polygon, Point
from casca import densa, limpa, curva, rmax, rmin, degrau, rampa
def norm(a): return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def base(eixo,cima=(0,0,1)):
    w=norm(np.array(eixo,float)); u=np.cross(np.array(cima,float),w); 
    if np.linalg.norm(u)<1e-3: u=np.cross([1.,0,0],w)
    u=norm(u); return np.stack([u,np.cross(w,u),w],0)      # linhas: u,v,w
def poe_ori(M,v,n,f,m,uv=None):
    f=np.asarray(f); g=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); s=(g*(n[f[:,0]]+n[f[:,1]]+n[f[:,2]])).sum(1); f=np.where((s<0)[:,None],f[:,::-1],f); M.poe(v,n,f,m,uv)
def grade(nl,n,fecha=True):
    i=np.arange(n if fecha else n-1); j=(i+1)%n; F=[]
    for l in range(nl-1): F+=[np.stack([i+l*n,j+l*n,j+(l+1)*n],-1),np.stack([i+l*n,j+(l+1)*n,i+(l+1)*n],-1)]
    return np.vstack(F)
def revolve(M,perfis,o,eixo,mat,n=48,uvs=(1,1),a0=0,a1=2*np.pi,cima=(0,0,1),vh=None):
    """perfis: lista de trechos lisos [(r,h),...]; quina viva entre trechos. normal para a esquerda do sentido do perfil"""
    B=base(eixo,cima); fecha=abs(a1-a0-2*np.pi)<1e-6
    for p in perfis:
        p=np.array(p,float); t=np.gradient(p,axis=0) if len(p)>2 else np.repeat(p[1:]-p[:1],2,0); nn=norm(np.stack([t[:,1],-t[:,0]],-1)); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        a=np.linspace(a0,a1,n+1); V=[];N=[];U=[]
        for (r,h),(nr,nh),dd in zip(p,nn,d): V.append(np.stack([r*np.cos(a),r*np.sin(a),0*a+h],-1)); N.append(np.stack([nr*np.cos(a),nr*np.sin(a),0*a+nh],-1)); U.append(np.stack([a/(2*np.pi)*uvs[0],0*a+(dd/max(d[-1],1e-9)*uvs[1] if vh is None else (h-vh[0])/(vh[1]-vh[0]))],-1))
        poe_ori(M,np.vstack(V)@B+np.array(o,float),np.vstack(N)@B,grade(len(p),n+1,False),mat,np.vstack(U))
def varre(M,pts,sec,mat,cima=(0,0,1),fecha_sec=True,tampas=True,escala=None):
    """varre a seção 2D (u,v) pela curva 3D. u = lado, v = 'cima'"""
    p=np.array(pts,float); s=np.array(sec,float); t=norm(np.gradient(p,axis=0)); c=np.array(cima,float); c=np.broadcast_to(c,p.shape); u=norm(np.cross(t,c)); v=np.cross(u,t)
    ds=norm(np.roll(s,-1,0)-np.roll(s,1,0)); ns=np.stack([ds[:,1],-ds[:,0]],-1); 
    if (np.roll(s,-1,0)[:,0]*s[:,1]-s[:,0]*np.roll(s,-1,0)[:,1]).sum()>0: ns=-ns
    e=np.ones(len(p)) if escala is None else np.asarray(escala); V=(p[:,None]+u[:,None]*s[None,:,:1]*e[:,None,None]+v[:,None]*s[None,:,1:]*e[:,None,None]); N=u[:,None]*ns[None,:,:1]+v[:,None]*ns[None,:,1:]
    poe_ori(M,V.reshape(-1,3),N.reshape(-1,3),grade(len(p),len(s),fecha_sec),mat)
    if tampas:
        for i,sg in ((0,-1),(-1,1)):
            T=tr.triangulate(dict(vertices=s,segments=np.stack([np.arange(len(s)),(np.arange(len(s))+1)%len(s)],-1)),'pQ'); q=T['vertices']; poe_ori(M,p[i]+u[i]*q[:,:1]*e[i]+v[i]*q[:,1:]*e[i],np.repeat(t[i][None]*sg,len(q),0),T['triangles'],mat)
def oval(a,b,n=14,exp=2.): t=np.linspace(0,2*np.pi,n+1)[:-1]; c,s=np.cos(t),np.sin(t); return np.stack([a*np.sign(c)*abs(c)**(2/exp),b*np.sign(s)*abs(s)**(2/exp)],-1)
def relevo(M,pol,h,o,B,mat,passo=.012,lado=.01,bisel=.0015,mat_lado=None,uv=1.,borda=.006):
    """chapa: polígono 2D (metros) com altura h(x,y); borda arredondada e parede até -lado. B: base (u,v,w)"""
    o=np.array(o,float)
    for g in (pol.geoms if hasattr(pol,'geoms') else [pol]):
        if g.area<1e-7: continue
        g=shapely.geometry.polygon.orient(g,1.); an=[limpa(densa(np.array(r.coords)[:-1],borda),min(borda*.25,r.length/60)) for r in [g.exterior,*g.interiors]]; an=[a for a in an if len(a)>2]; seg=[];k=0;al=[];info=[]
        for q in an:
            t=norm(np.roll(q,-1,0)-np.roll(q,1,0)); de=np.stack([-t[:,1],t[:,0]],-1); al.append(q+de*bisel); n=len(q); seg.append(np.stack([np.arange(n),(np.arange(n)+1)%n],-1)+k); info.append((q,de)); k+=n
        R=Polygon(al[0],al[1:]).buffer(0); x0,y0,x1,y1=R.bounds; gr=[]
        for i,yy in enumerate(np.arange(y0,y1,passo*.866)): xs=np.arange(x0-(i%2)*passo/2,x1,passo); gr.append(np.stack([xs,0*xs+yy],-1))
        gr=np.vstack(gr); gr=gr[shapely.contains_xy(R.buffer(-passo*.4),gr[:,0],gr[:,1])]; D=dict(vertices=np.vstack(al+[gr]),segments=np.vstack(seg)); ho=[list(Polygon(a).representative_point().coords[0]) for a in al[1:]]
        if ho: D['holes']=np.array(ho)
        T=tr.triangulate(D,'pQ'); q=T['vertices']; e=1e-4; H=lambda p:np.broadcast_to(np.asarray(h(p[:,0],p[:,1]),float),(len(p),))
        def N2(p): return norm(np.stack([-(H(p+[e,0])-H(p-[e,0]))/(2*e),-(H(p+[0,e])-H(p-[0,e]))/(2*e),np.ones(len(p))],-1))
        poe_ori(M,np.c_[q,H(q)]@B+o,N2(q)@B,T['triangles'],mat,q*uv)
        for (q,de) in info:
            V=[];N=[]; nz=N2(q+de*bisel); d3=np.c_[-de,0*de[:,0]]; z=H(q+de*bisel)
            for a in (0,.52,1.05,1.571): V.append(np.c_[q+de*bisel*(1-np.sin(a)),z-bisel*(1-np.cos(a))]); N.append(norm(nz*np.cos(a)+d3*np.sin(a)))
            V+= [V[-1].copy(),np.c_[q,z-lado]]; N+=[d3,d3]
            f=grade(4,len(q)); poe_ori(M,np.vstack(V[:4])@B+o,np.vstack(N[:4])@B,f,mat); poe_ori(M,np.vstack(V[4:])@B+o,np.vstack(N[4:])@B,grade(2,len(q)),mat_lado or mat)
def esculpe(M,f,lo,hi,passo,mat,uv=None,mats=None):
    """malha de f(p)<0 com normais analíticas"""
    from skimage.measure import marching_cubes
    lo=np.array(lo,float);hi=np.array(hi,float); n=np.ceil((hi-lo)/passo).astype(int)+1; g=np.stack(np.meshgrid(*[lo[i]+passo*np.arange(n[i]) for i in range(3)],indexing='ij'),-1); vol=f(g.reshape(-1,3)).reshape(n)
    v,t,_,_=marching_cubes(vol,0.,spacing=(passo,)*3); v=v+lo; h=passo*.2
    gr=lambda p:np.stack([f(p+np.eye(3)[i]*h)-f(p-np.eye(3)[i]*h) for i in range(3)],-1)/(2*h)
    for _ in range(2): G=gr(v); v=v-G*(f(v)/np.maximum((G**2).sum(1),.05))[:,None].clip(-passo*.5,passo*.5)
    N=norm(gr(v))
    # junta vértices colados (triângulos em lasca)
    if mats is None: poe_ori(M,v,N,t,mat,uv(v) if uv else v[:,:2])
    elif isinstance(mats,tuple):      # (campo, material dentro, material fora): corta o triângulo na divisa, que fica lisa em vez de serrote
        g,md,mf=mats; q=g(v); V=[v]; NN=[N]; nv=len(v); ar={}; dentro=[]; fora=[]
        def meio(i,j):
            nonlocal nv
            k=(min(i,j),max(i,j))
            if k not in ar:
                a=q[i]/(q[i]-q[j]); V.append((v[i]+(v[j]-v[i])*a)[None]); NN.append(norm((N[i]+(N[j]-N[i])*a)[None])); ar[k]=nv; nv+=1
            return ar[k]
        s=q<0; k=s[t].sum(1); dentro+=t[k==3].tolist(); fora+=t[k==0].tolist()
        for T in t[(k==1)|(k==2)]:
            um=1 if s[T].sum()==1 else 0; a=int(np.where(s[T]==bool(um))[0][0]); i,j,l=T[a],T[(a+1)%3],T[(a+2)%3]; m,n_=meio(i,j),meio(i,l)
            (dentro if um else fora).append([i,m,n_]); (fora if um else dentro).extend([[m,j,l],[m,l,n_]])
        v=np.vstack(V); N=np.vstack(NN)
        for m,F_ in ((md,dentro),(mf,fora)):
            if F_: T=np.array(F_); u,i=np.unique(T,return_inverse=True); poe_ori(M,v[u],N[u],i.reshape(-1,3),m,uv(v[u]) if uv else v[u][:,:2])
    else:
        c=mats(v[t].mean(1))
        for m in sorted(set(c)): q=t[c==m]; u,i=np.unique(q,return_inverse=True); poe_ori(M,v[u],N[u],i.reshape(-1,3),m,uv(v[u]) if uv else v[u][:,:2])
def caixa(p,c,h,r):  # sdf caixa arredondada
    q=np.abs(p-np.array(c))-np.array(h)+r; return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def capsula(p,a,b,r): a=np.array(a,float);b=np.array(b,float); ab=b-a; t=np.clip(((p-a)@ab)/(ab@ab),0,1); return np.linalg.norm(p-a-t[...,None]*ab,axis=-1)-r
def suave_min(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def normais(v,f): n=np.zeros_like(v); g=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); [np.add.at(n,f[:,i],g) for i in range(3)]; return norm(n)

def copo_quadrado(M,o,eixo,R,prof,mat='refletor',exp=5.,larg=1.,n=48):
    """refletor de boca quadrada com cantos arredondados"""
    B=base(eixo); o=np.array(o,float); L=[]; N=[]; ss=np.linspace(1,.16,11)
    for s_ in ss: q=oval(R*larg*s_,R*s_,n,2+(exp-2)*s_); z=np.full((n,1),-prof*(1-s_**2)); L.append(np.hstack([q,z]))
    V=np.vstack(L); F=grade(len(ss),n); nn=normais(V@B+o,F); nn*=np.sign((nn@B[2])[:,None]+1e-9); poe_ori(M,V@B+o,nn,F,mat)
    from shapely.geometry import Polygon as Pg
    relevo(M,Pg(oval((R+.006)*larg,R+.006,n,exp)).difference(Pg(oval(R*larg*.985,R*.985,n,exp))),lambda a,b:0*a+.0012,o,B,'cromado',passo=.05,lado=.004,bisel=.0008,borda=.006)
