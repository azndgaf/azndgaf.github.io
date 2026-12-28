"""Peças para desenhar letreiro e embalagem: letra em contorno, arco, ícones e neon em linha de centro. Milímetros, y para cima."""
import os,math,shutil,glob
import numpy as np
import letras as L
from shapely.geometry import Polygon,LineString,MultiLineString,Point,box
from shapely.ops import unary_union,transform
from shapely import affinity as af
FT=os.environ.get('FONTES','/home/claude/fontes')
def fonte(f):
    p=os.path.join(L.PASTA,f+'.ttf')
    if not os.path.exists(p):
        shutil.copy(f'{FT}/ttf/{f}.ttf',p); b=f.rsplit('-',2)[0]; shutil.copy(f'{FT}/node_modules/@fontsource/{b}/LICENSE',f'{L.PASTA}/licencas/{b}.txt')
    return f
def T(txt,f,h,x=0,y=0,anc='m',**k):
    """letra em contorno; h = altura da maiúscula; (x,y) = meio da altura; anc m, e (começa em x) ou d (termina em x)"""
    f=f if f[-6:] in('normal','italic') else f+'-normal'
    L.E['_']=dict(f=fonte(f),**k); d=L.escreve(txt,'_',h)['letra']; a=d.bounds
    return af.translate(d,{'m':x-(a[0]+a[2])/2,'e':x-a[0],'d':x-a[2]}[anc],y-h/2)
def larga(g): return g.bounds[2]-g.bounds[0]
def cabe(txt,f,h,w,x=0,y=0,**k):
    g=T(txt,f,h,x,y,**k); return T(txt,f,h*w/larga(g),x,y,**k) if larga(g)>w else g
def arco(g,R,x=0,y=0):
    """curva a palavra num arco de raio R (positivo: barriga para cima); (x,y) = centro do círculo"""
    g=g.segmentize(max(2,abs(R)*.01))
    def f(X,Y,z=None):
        X=np.asarray(X);Y=np.asarray(Y); r=abs(R)+(Y if R>0 else -Y); a=X/abs(R)
        return x+r*np.sin(a), y+(r*np.cos(a) if R>0 else -r*np.cos(a))
    return transform(f,g).buffer(0)
def U(*g): return unary_union([q for q in g if q is not None])
def m(g,x=0,y=0,e=1,giro=0,o=(0,0)):
    if e!=1: g=af.scale(g,e,e,origin=o)
    if giro: g=af.rotate(g,giro,origin=o)
    return af.translate(g,x,y)
def R(w,h,x=0,y=0,r=0,canto='round'):
    q=box(x-w/2,y-h/2,x+w/2,y+h/2)
    return q.buffer(-r,join_style='mitre').buffer(r,join_style=canto) if r else q
def C(r,x=0,y=0,ry=None): 
    c=Point(0,0).buffer(1,48); return af.translate(af.scale(c,r,ry or r,origin=(0,0)),x,y)
def anel(r,e,x=0,y=0,ry=None): return C(r,x,y,ry).difference(C(r-e,x,y,(ry-e) if ry else None))
def risco(P,e,ponta='round'): return LineString(P).buffer(e/2,cap_style=ponta)
def curva(P,n=60,fecha=False):
    """Catmull-Rom pelos pontos"""
    P=[np.array(p,float) for p in P]; Q=[P[-1]]+P+[P[0],P[1]] if fecha else [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for t in np.linspace(0,1,max(4,n//len(P)),endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not fecha: o.append(P[-1])
    return [tuple(q) for q in o]
def folha(P): return Polygon(curva(P,90,True)).buffer(0)
def vaza(g,*q): return g.difference(unary_union(q))
def gira(g,n,o=(0,0)): return U(*[af.rotate(g,360*i/n,origin=o) for i in range(n)])
# ---------- neon ----------
def neon(g,suave=1.0):
    """linha de centro do tubo, a partir de letra de traço único"""
    from skimage.morphology import skeletonize
    from skimage.draw import polygon as pg
    a=g.bounds; tr=2*g.area/max(1,g.length); px=max(tr/9,max(a[2]-a[0],a[3]-a[1])/5200); H=int((a[3]-a[1])/px)+20; W=int((a[2]-a[0])/px)+20; im=np.zeros((H,W),bool)
    for p in getattr(g,'geoms',[g]):
        for k,rg in enumerate([p.exterior,*p.interiors]):
            c=np.array(rg.coords); rr,cc=pg((c[:,1]-a[1])/px+10,(c[:,0]-a[0])/px+10,im.shape); im[rr,cc]=k==0
    sk=skeletonize(im); S=set(map(tuple,np.argwhere(sk))); viz=lambda p:[q for d in((0,1),(1,0),(0,-1),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)) if (q:=(p[0]+d[0],p[1]+d[1])) in S and not(d[0] and d[1] and ((p[0]+d[0],p[1]) in S or (p[0],p[1]+d[1]) in S))]
    V={p:viz(p) for p in S}; no={p for p in S if len(V[p])!=2}; vis=set(); seg=[]
    for p in no:
        for q in V[p]:
            if (p,q) in vis: continue
            c=[p,q]; vis|={(p,q),(q,p)}
            while c[-1] not in no:
                n=[z for z in V[c[-1]] if z!=c[-2]]
                if not n: break
                vis|={(c[-1],n[0]),(n[0],c[-1])}; c.append(n[0])
            seg.append(c)
    resto=S-{p for c in seg for p in c}-no
    while resto:
        p=next(iter(resto)); c=[p]; resto.discard(p)
        while True:
            n=[z for z in V[c[-1]] if z in resto]
            if not n: break
            c.append(n[0]); resto.discard(n[0])
        c.append(c[0]); seg.append(c)
    esp=tr/px; seg=[c for c in seg if not(len(c)<esp*.9 and (len(V.get(c[0],[]))==1 or len(V.get(c[-1],[]))==1))]
    # emenda no cruzamento pelo caminho mais reto
    def dirc(c,fim): 
        k=min(len(c)-1,int(esp*1.6)); u=np.array(c[-1])-np.array(c[-1-k]) if fim else np.array(c[0])-np.array(c[k]); return u/(np.linalg.norm(u)+1e-9)
    mudou=True
    while mudou:
        mudou=False; mel=None
        for i in range(len(seg)):
            for j in range(i+1,len(seg)):
                for fi in(0,1):
                    for fj in(0,1):
                        a1=seg[i][-1 if fi else 0]; b1=seg[j][-1 if fj else 0]
                        if math.dist(a1,b1)<=esp*.55:
                            s=float(-(dirc(seg[i],fi)@dirc(seg[j],fj)))
                            if s>.35 and (mel is None or s>mel[0]): mel=(s,i,j,fi,fj)
        if mel:
            _,i,j,fi,fj=mel; A=seg[i] if fi else seg[i][::-1]; Bq=seg[j][::-1] if fj else seg[j]; seg=[c for k,c in enumerate(seg) if k not in(i,j)]+[A+Bq]; mudou=True
    out=[]
    from scipy.ndimage import gaussian_filter1d as gf
    for c in seg:
        q=np.array(c,float); q=np.stack([(q[:,1]-10)*px+a[0],(q[:,0]-10)*px+a[1]],1); fech=math.dist(q[0],q[-1])<px*3 and len(q)>20
        if len(q)<6: continue
        s=gf(q,esp*.45*suave,axis=0,mode='wrap' if fech else 'nearest')
        if not fech: s[0],s[-1]=q[0],q[-1]
        l=LineString(s).simplify(px*.35); 
        if l.length>tr*1.2: out.append(l)
    return MultiLineString(out)
def d_linha(g,ox=0,oy=0): return ''.join('M'+'L'.join(f'{ox+x:.1f} {oy-y:.1f}' for x,y in l.coords) for l in getattr(g,'geoms',[g]))
