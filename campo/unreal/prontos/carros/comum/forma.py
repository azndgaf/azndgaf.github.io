"""Ferramentas de modelar por fórmula para os carros da Unreal. Metros; +X esquerda, -Y frente, +Z cima (o que o Blender mostra ao importar os nossos glTF).
Obra junta peças; cada peça tem nó, material e uso. Nada sai com quina viva."""
import numpy as np, math, shapely, triangle as tr
from shapely.geometry import Polygon, box, Point, LineString
from shapely.ops import unary_union
from shapely import affinity
PI=math.pi; TAU=2*PI
norm=lambda a:np.asarray(a,float)/np.maximum(np.linalg.norm(np.asarray(a,float),axis=-1,keepdims=True),1e-12)
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def suave(p,n=8,fecha=False):
    """Catmull-Rom pelos pontos"""
    p=np.asarray(p,float); q=np.vstack([p[-1],p,p[:2]]) if fecha else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in np.arange(n)/n: o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o if fecha else o+[p[-1]])
def passo(p,d,fecha=False):
    """repassa a linha com distância d"""
    p=np.asarray(p,float); p=np.vstack([p,p[:1]]) if fecha else p; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; n=max(2,int(round(s[-1]/d))); t=np.linspace(0,s[-1],n+1)[:-1 if fecha else None]; return np.stack([np.interp(t,s,p[:,k]) for k in range(p.shape[1])],-1)
def ret(w,h,r=0,cx=0,cy=0,n=5):
    r=min(r,w/2-1e-5,h/2-1e-5); return box(cx-w/2,cy-h/2,cx+w/2,cy+h/2) if r<=0 else box(cx-w/2+r,cy-h/2+r,cx+w/2-r,cy+h/2-r).buffer(r,quad_segs=n)
def quina(g,r,n=5): return g.buffer(-r,quad_segs=n).buffer(2*r,quad_segs=n).buffer(-r,quad_segs=n)
def circ(r,cx=0,cy=0,n=12): return Point(cx,cy).buffer(r,quad_segs=n)
class Quadro:
    """plano com origem o, u para a direita de quem olha, v para cima, w para fora"""
    def __init__(s,o,w,cima=(0,0,1)): s.o=np.array(o,float); s.w=norm(w); s.u=norm(np.cross(cima,s.w)); s.v=np.cross(s.w,s.u)
    def __call__(s,a,b,c=0.): a,b,c=np.broadcast_arrays(a,b,c); return s.o+a[...,None]*s.u+b[...,None]*s.v+c[...,None]*s.w
    def em(s,a,b,c=0.,gira=0.,inc=0.,lado=0.):
        q=Quadro.__new__(Quadro); q.o=s(a,b,c); cg,sg=math.cos(gira),math.sin(gira); u,v,w=s.u*cg+s.v*sg,-s.u*sg+s.v*cg,s.w
        if inc: v,w=v*math.cos(inc)+w*math.sin(inc),w*math.cos(inc)-v*math.sin(inc)
        if lado: u,w=u*math.cos(lado)+w*math.sin(lado),w*math.cos(lado)-u*math.sin(lado)
        q.u,q.v,q.w=u,v,w; return q
class Obra:
    def __init__(s): s.p=[]; s.no='painel'; s.piv={}
    def poe(s,V,F,mat,N=None,uv=None,vira=None):
        """vira: ponto de dentro; a face olha para longe dele. N: normais de referência"""
        V=np.asarray(V,float).reshape(-1,3); F=np.asarray(F,int)
        if len(F)==0: return
        a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; g=np.cross(b-a,c-a); ok=np.linalg.norm(g,axis=1)>1e-13; F,g=F[ok],g[ok]
        if N is not None: N=np.asarray(N,float).reshape(-1,3); r=N[F].sum(1)
        elif vira is not None: r=V[F].mean(1)-np.asarray(vira,float)
        else: r=None
        if r is not None: k=(g*r).sum(1)<0; F[k]=F[k][:,::-1]
        s.p.append(dict(no=s.no,V=V,F=F,mat=mat,N=N,uv=np.zeros((len(V),2)) if uv is None else np.asarray(uv,float).reshape(-1,2)))
    # ---------- faixa entre linhas (nl,n,3)
    def pele(s,P,mat,fecha=False,fora=None,uv=None,vira=None):
        P=np.asarray(P,float); a,b=P.shape[:2]; i=np.arange(a-1)[:,None]*b; j=np.arange(b if fecha else b-1)[None]; k=(j+1)%b; q0,q1,q2,q3=i+j,i+k,i+b+k,i+b+j; F=np.vstack([np.stack([q0,q1,q2],-1).reshape(-1,3),np.stack([q0,q2,q3],-1).reshape(-1,3)])
        Pf=np.concatenate([P[:,-1:],P,P[:,:1]],1) if fecha else P; du=np.gradient(Pf,axis=1); du=du[:,1:-1] if fecha else du; dv=np.gradient(P,axis=0); N=norm(np.cross(du,dv)); ref=np.asarray(fora if fora is not None else P.reshape(-1,3).mean(0)); s_=np.sign(((N*(ref if ref.ndim>1 else np.broadcast_to(ref,P.shape))).sum() if fora is not None else (N*(P-(ref if vira is None else np.asarray(vira)))).sum()) or 1); s.poe(P,F,mat,N=N*s_,uv=uv)
    def tampa(s,q,mat,para,uv=None):
        """fecha um laço quase plano"""
        q=np.asarray(q,float); c=q.mean(0); w=norm(para); u=norm(np.cross([.31,.9,.2],w)); v=np.cross(w,u); a=np.stack([(q-c)@u,(q-c)@v],-1); n=len(q); T=tr.triangulate(dict(vertices=a,segments=np.stack([np.arange(n),(np.arange(n)+1)%n],-1)),'p'); t=T['vertices']; V=q if len(t)==n else c+t[:,:1]*u+t[:,1:]*v; s.poe(V,T['triangles'],mat,N=np.tile(w,(len(V),1)),uv=uv)
    def varre(s,p,sec,mat,cima=(0,0,1),esc=None,tampas=True,fecha=False,uv=None):
        p=np.asarray(p,float); sec=np.asarray(sec,float); t=norm(np.gradient(np.vstack([p[-1:],p,p[:1]]) if fecha else p,axis=0)); t=t[1:-1] if fecha else t; n=np.cross(t[0],cima); n=n if np.linalg.norm(n)>1e-3 else np.cross(t[0],(1,0,0)); L=[norm(n)]
        for k in t[1:]: q=L[-1]-k*(L[-1]@k); L.append(norm(q))
        L=np.array(L); B=np.cross(t,L); e=np.ones((len(p),2)) if esc is None else np.broadcast_to(np.asarray(esc,float).reshape(len(p),-1),(len(p),2)); S=sec[None]*e[:,None,:] if sec.ndim==2 else sec*e[:,None,:]
        P=p[:,None]+S[...,:1]*L[:,None]+S[...,1:]*B[:,None]; P=np.vstack([P,P[:1]]) if fecha else P; N=P-np.vstack([p,p[:1]] if fecha else [p])[:,None]; s.pele(P,mat,fecha=True,fora=N,uv=uv)
        if tampas and not fecha: s.tampa(P[0],mat,-t[0]); s.tampa(P[-1],mat,t[-1])
        return P
    def torno(s,Q,perfil,mat,n=40,a0=0,a1=TAU):
        """perfil [(r,altura)] em volta do eixo w do quadro Q"""
        r,z=np.array(perfil,float).T; ch=abs(a1-a0-TAU)<1e-6; a=np.linspace(a0,a1,n+1)[:-1 if ch else None]; P=Q(np.outer(r,np.cos(a)),np.outer(r,np.sin(a)),np.repeat(z[:,None],len(a),1)); dr,dz=np.gradient(r),np.gradient(z); N=dz[:,None,None]*(np.cos(a)[None,:,None]*Q.u+np.sin(a)[None,:,None]*Q.v)-dr[:,None,None]*Q.w; k=np.sign((np.gradient(z)*r).sum()) or 1
        s.pele(P,mat,fecha=ch,fora=N)
    # ---------- chapa recortada sobre uma superfície S(a,b)->xyz
    def chapa(s,S,pol,mat,vao=0.,dobra=.001,aba=.004,fundo=0.,passo=.012,borda=.004,mat_aba=None,nd=3,verso=False,sinal=None):
        """recorta pol da superfície, com borda arredondada (raio dobra) e aba para dentro"""
        e=2e-4
        def nor(q): a,b=q[:,0],q[:,1]; return norm(np.cross(S(a+e,b)-S(a-e,b),S(a,b+e)-S(a,b-e)))*sg
        sg=1. if sinal is None else sinal
        for g in s.partes(pol.buffer(-(vao+dobra),join_style=1,quad_segs=3)):
            if g.area<2e-7: continue
            g=shapely.geometry.polygon.orient(g,1.); an=[passo_(r,borda) for r in [g.exterior,*g.interiors]]; an=[a for a in an if len(a)>2]; k=0; seg=[]
            for a in an: seg.append(np.stack([np.arange(len(a)),(np.arange(len(a))+1)%len(a)],-1)+k); k+=len(a)
            x0,y0,x1,y1=g.bounds; gr=[]
            for i,yy in enumerate(np.arange(y0,y1,passo*.866)): xs=np.arange(x0-(i%2)*passo/2,x1,passo); gr.append(np.stack([xs,0*xs+yy],-1))
            al=np.vstack(an)
            if gr: gr=np.vstack(gr); d=g.buffer(-passo*.45); gr=gr[shapely.contains_xy(d,gr[:,0],gr[:,1])] if not d.is_empty else gr[:0]; al=np.vstack([al,gr])
            D=dict(vertices=al,segments=np.vstack(seg)); ho=[list(Polygon(a).representative_point().coords[0]) for a in an[1:]]
            if ho: D['holes']=np.array(ho)
            T=tr.triangulate(D,'pQ'); q=T['vertices']; n=nor(q); s.poe(S(q[:,0],q[:,1])-n*fundo,T['triangles'],mat,N=n,uv=q)
            for a in an:
                d=norm(np.roll(a,-1,0)-np.roll(a,1,0)); d2=np.stack([d[:,1],-d[:,0]],-1); p=S(a[:,0],a[:,1]); n=nor(a); b=a+d2*1e-3; ee=S(b[:,0],b[:,1])-p; ee=norm(ee-n*(ee*n).sum(1,keepdims=True)); r=max(dobra,1e-6); X,Y=[],[]
                for t in np.linspace(0,PI/2,nd+1): X.append(p+ee*r*math.sin(t)-n*(r*(1-math.cos(t))+fundo)); Y.append(n*math.cos(t)+ee*math.sin(t))
                X.append(X[-1]-n*max(aba,1e-5)); Y.append(ee); m=len(X); L=len(a); i=np.arange(m-1)[:,None]*L; j=np.arange(L)[None]; h=(j+1)%L; F=np.vstack([np.stack([i+j,i+h,i+L+h],-1).reshape(-1,3),np.stack([i+j,i+L+h,i+L+j],-1).reshape(-1,3)]); uv=np.vstack([a+d2*(x*.001) for x in range(m)])
                nb=(nd)*L; ii=np.asarray(F); de=ii.max(1)<(nd+1)*L; s.poe(np.vstack(X),F[de],mat,N=np.vstack(Y),uv=uv); s.poe(np.vstack(X),F[~de],mat_aba or mat,N=np.vstack(Y),uv=uv)
    @staticmethod
    def partes(g): return [a for a in (g.geoms if hasattr(g,'geoms') else [g]) if a.geom_type=='Polygon' and not a.is_empty]
    def placa(s,Q,pol,mat,alto=0.,lado=.004,dobra=.001,passo=.012,borda=.003,mat_aba=None,h=None,nd=3):
        """chapa plana ou abaulada h(a,b) no quadro Q: topo em `alto`, parede de `lado`"""
        f=(lambda a,b:Q(a,b,alto+h(a,b))) if h else (lambda a,b:Q(a,b,np.full(np.shape(a),alto))); s.chapa(f,pol,mat,dobra=dobra,aba=max(lado-dobra,1e-4),passo=passo,borda=borda,mat_aba=mat_aba,nd=nd,sinal=1.)
    def poco(s,Q,pol,fundo,mat,mat_fundo=None,afunila=0.,alto=0.,borda=.003,n=4):
        """buraco de verdade: parede para dentro e fundo"""
        g=s.partes(pol)[0]; a=passo_(shapely.geometry.polygon.orient(g,1.).exterior,borda); d=norm(np.roll(a,-1,0)-np.roll(a,1,0)); de=np.stack([-d[:,1],d[:,0]],-1); P=[Q(*(a+de*afunila*t).T,alto-fundo*t) for t in np.linspace(0,1,n)]; N=np.broadcast_to((de[:,:1]*Q.u+de[:,1:]*Q.v)[None],(n,len(a),3)); s.pele(np.array(P),mat,fecha=True,fora=N); s.tampa(P[-1],mat_fundo or mat,Q.w)
    def junta(s,no=None):
        """{(no): (V,F,N,uv,mats)}"""
        o={}
        for p in s.p: o.setdefault(p['no'],[]).append(p)
        return o
def passo_(r,d):
    """contorno repassado: guarda os cantos vivos e adensa as retas"""
    p=np.array(r.coords)[:-1]; o=[]
    for a,b in zip(p,np.roll(p,-1,0)): n=max(1,int(np.linalg.norm(b-a)/d)); o+=[a+(b-a)*t for t in np.arange(n)/n]
    o=np.array(o); k=np.linalg.norm(o-np.roll(o,1,0),axis=1)>min(d*.05,.0012); return o[k]
def oval(a,b,n=16,e=2.): t=np.arange(n)/n*TAU; c,s=np.cos(t),np.sin(t); return np.stack([a*np.sign(c)*abs(c)**(2/e),b*np.sign(s)*abs(s)**(2/e)],-1)
