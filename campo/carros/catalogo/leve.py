"""Versões de longe feitas com a mesma modelagem: as ferramentas de pecas.py gastam menos triângulos, em vez de simplificar a malha pronta (que comia raio, tubo e retrovisor).
Q.n = 0 normal; 1 = meio nível (ônibus); 2, 3, 4 = níveis de longe. O modelo faz `from pecas import *` e depois `from leve import *`."""
import numpy as np, pecas, triangle as tr, shapely
from shapely.geometry import LineString, Polygon
from pecas import norm, poe_ori, normais, grade
class Q: n=0
TOL={1:.0022,2:.0045,3:.011,4:.024}; SEC={1:9,2:6,3:4,4:3}; VOL={1:30,2:20,3:14,4:10}; FINO={1:.0022,2:.0040,3:.0075,4:.0105}; AREA={1:7000,2:3300,3:1000,4:260}; MINT={1:60,2:28,3:12,4:8}
_v,_r,_l,_e=pecas.varre,pecas.revolve,pecas.relevo,pecas.esculpe
def _rdp(p,t):
    p=np.asarray(p,float); 
    if len(p)<3: return np.arange(len(p))
    m=np.zeros(len(p),bool); m[[0,-1]]=True; pilha=[(0,len(p)-1)]
    while pilha:
        a,b=pilha.pop()
        if b-a<2: continue
        d=p[b]-p[a]; L=np.linalg.norm(d); w=p[a+1:b]-p[a]; h=np.linalg.norm(w-np.outer(w@d,d)/max(L*L,1e-12),axis=1) if L>1e-9 else np.linalg.norm(w,axis=1); k=int(h.argmax())
        if h[k]>t: m[a+1+k]=True; pilha+=[(a,a+1+k),(a+1+k,b)]
    return np.where(m)[0]
def varre(M,pts,sec,mat,cima=(0,0,1),fecha_sec=True,tampas=True,escala=None):
    if not Q.n: return _v(M,pts,sec,mat,cima,fecha_sec,tampas,escala)
    s=np.asarray(sec,float); ex=np.ptp(s,axis=0)/2
    if ex.max()<FINO[Q.n]: return
    p=np.asarray(pts,float); L=np.linalg.norm(p[0]-p[-1]); k=_rdp(p if L>1e-3 else p,TOL[Q.n]) if L>1e-3 else np.unique(np.r_[_rdp(p[:len(p)//2+1],TOL[Q.n]),len(p)//2+_rdp(p[len(p)//2:],TOL[Q.n])])
    if len(k)<3: k=np.array([0,len(p)//2,len(p)-1]) if len(p)>2 else k
    n=SEC[Q.n]
    if fecha_sec and len(s)>n: g=LineString(np.vstack([s,s[:1]])).simplify(ex.max()*(.12 if Q.n==2 else .30)); q=np.array(g.coords)[:-1]; s=q if 3<=len(q)<=n+4 else s[np.linspace(0,len(s),n+1).astype(int)[:-1]]
    c=np.asarray(cima,float); _v(M,p[k],s,mat,c if c.ndim==1 else c[k],fecha_sec,tampas and Q.n<4,None if escala is None else np.asarray(escala)[k])
def lamina(M,pts,sec,mat,cima,centro,escala=None):
    """chapa aberta (para-lama, protetor) nos níveis de longe; centro: ponto (u,v) para trás da chapa"""
    p=np.asarray(pts,float); k=_rdp(p,TOL[Q.n]); c=np.broadcast_to(np.asarray(cima,float),p.shape); t=norm(np.gradient(p,axis=0)); u=norm(np.cross(t,c)); v=np.cross(u,t); e=(np.ones(len(p)) if escala is None else np.asarray(escala))[:,None,None]; s=np.asarray(sec,float)
    V=(p[:,None]+e*(u[:,None]*s[None,:,:1]+v[:,None]*s[None,:,1:]))[k]; o=(p+u*centro[0]+v*centro[1])[k]; V2=V.reshape(-1,3); F=grade(len(k),len(s),False); N=normais(V2,F); N*=np.sign(np.sum(N*(V-o[:,None]).reshape(-1,3),1))[:,None]; poe_ori(M,V2,N,F,mat)
def revolve(M,perfis,o,eixo,mat,n=48,uvs=(1,1),a0=0,a1=2*np.pi,cima=(0,0,1),vh=None):
    if not Q.n: return _r(M,perfis,o,eixo,mat,n,uvs,a0,a1,cima,vh)
    P=[np.asarray(p,float) for p in perfis]; R=max(p[:,0].max() for p in P)
    if R<FINO[Q.n]*1.6: return
    t=TOL[Q.n]*min(1,R/.10); J=np.vstack(P); k=_rdp(J,t); J=J[k]; J=J[np.r_[True,np.linalg.norm(np.diff(J,axis=0),axis=1)>1e-6]]
    if len(J)<2: return
    _r(M,[J],o,eixo,mat,min(n,max(5,int(VOL[Q.n]*min(1,(R/.15)**.5)))),uvs,a0,a1,cima,vh)
def relevo(M,pol,h,o,B,mat,passo=.012,lado=.01,bisel=.0015,mat_lado=None,uv=1.,borda=.006):
    if not Q.n: return _l(M,pol,h,o,B,mat,passo,lado,bisel,mat_lado,uv,borda)
    o=np.asarray(o,float)
    for g in (pol.geoms if hasattr(pol,'geoms') else [pol]):
        if g.area<{1:5e-5,2:2e-4,3:1.2e-3,4:6e-3}[Q.n]: continue
        g=Polygon(g.exterior,[i for i in g.interiors if Polygon(i).area>{1:1e-4,2:6e-4,3:4e-3,4:2e-2}[Q.n]]).simplify(TOL[Q.n]*.8); g=shapely.geometry.polygon.orient(g.buffer(0),1.) if g.is_valid else g
        if g.geom_type!='Polygon' or len(g.exterior.coords)<4: continue
        H=lambda q:np.broadcast_to(np.asarray(h(q[:,0],q[:,1]),float),(len(q),)); an=[]; seg=[]; k=0
        for r in [g.exterior,*g.interiors]: q=np.array(r.coords)[:-1]; an.append(q); seg.append(np.stack([np.arange(len(q)),(np.arange(len(q))+1)%len(q)],-1)+k); k+=len(q)
        x0,y0,x1,y1=g.bounds; al=np.vstack(an); curvo=np.ptp(H(np.vstack([al,np.array(g.representative_point().coords)])))>TOL[Q.n]
        if curvo: st=max(x1-x0,y1-y0)/{1:10,2:7,3:4,4:2}[Q.n]; xx,yy=np.meshgrid(np.arange(x0+st/2,x1,st),np.arange(y0+st/2,y1,st)); G=np.c_[xx.ravel(),yy.ravel()]; G=G[shapely.contains_xy(g.buffer(-st*.3),G[:,0],G[:,1])]; al=np.vstack([al,G])
        D=dict(vertices=al,segments=np.vstack(seg)); ho=[list(Polygon(a).representative_point().coords[0]) for a in an[1:]]
        if ho: D['holes']=np.array(ho)
        T=tr.triangulate(D,'pQ'); q=T['vertices']; V=np.c_[q,H(q)]@B+o; F=T['triangles']; N=normais(V,F); N*=np.sign((N@B[2])[:,None]+1e-9); poe_ori(M,V,N,F,mat,q*uv)
        if lado>TOL[Q.n]*1.2:
            for a in an: d=norm(np.roll(a,-1,0)-np.roll(a,1,0)); de=np.c_[d[:,1],-d[:,0],0*d[:,0]]; W=np.vstack([np.c_[a,H(a)],np.c_[a,H(a)-lado]]); poe_ori(M,W@B+o,np.vstack([de,de])@B,grade(2,len(a)),mat_lado or mat)
def esculpe(M,f,lo,hi,passo,mat,uv=None,mats=None):
    if not Q.n: return _e(M,f,lo,hi,passo,mat,uv,mats)
    import fast_simplification as fs
    from skimage.measure import marching_cubes
    lo=np.array(lo,float); hi=np.array(hi,float); ps=max(passo,min(passo*2.2,(hi-lo).max()/28)); n=np.ceil((hi-lo)/ps).astype(int)+1; g=np.stack(np.meshgrid(*[lo[i]+ps*np.arange(n[i]) for i in range(3)],indexing='ij'),-1); vol=f(g.reshape(-1,3)).reshape(n)
    if not (vol.min()<0<vol.max()): return
    v,t,_,_=marching_cubes(vol,0.,spacing=(ps,)*3); v=v+lo; ar=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1).sum()/2; dim=np.ptp(v,axis=0)
    if dim.max()<FINO[Q.n]*4: return
    alvo=int(min(len(t),MINT[Q.n]+ar*AREA[Q.n])); 
    if len(t)>alvo: v,t=fs.simplify(v.astype(np.float32),t.astype(np.int32),target_count=alvo); v=v.astype(float)
    e=ps*.3; N=norm(np.stack([f(v+np.eye(3)[i]*e)-f(v-np.eye(3)[i]*e) for i in range(3)],-1)); fl=norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]))
    if mats is None or Q.n>3: poe_ori(M,v,N,t,mat,uv(v) if uv else v[:,:2])
    else:
        c=mats(v[t].mean(1))
        for m in sorted(set(c)): q=t[c==m]; u,i=np.unique(q,return_inverse=True); poe_ori(M,v[u],N[u],i.reshape(-1,3),m,uv(v[u]) if uv else v[u][:,:2])
pecas.varre,pecas.revolve,pecas.relevo,pecas.esculpe=varre,revolve,relevo,esculpe          # quem importar depois já pega estas; com Q.n=0 são as de sempre
