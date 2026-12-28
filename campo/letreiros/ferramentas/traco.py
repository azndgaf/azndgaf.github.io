"""Letra vira peça: contorno fechado em metros (letra-caixa, recorte) e linha de centro (tubo de neon).
Só fonte livre (OFL) de letras/ e de ../marca/letras/. Origem no centro da caixa; x para a direita, y para cima, metros."""
import os, math, numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon, MultiPolygon, LineString
from shapely.ops import unary_union
from shapely import affinity
AQUI=os.path.dirname(os.path.abspath(__file__)); _F={}
def fonte(n):
    if n not in _F:
        for p in (f'../letras/{n}.ttf',f'../../marca/letras/{n}.ttf',f'../../filme/{n}.ttf'):
            p=os.path.join(AQUI,p)
            if os.path.exists(p): _F[n]=TTFont(p); break
        else: raise SystemExit('sem fonte '+n)
    return _F[n]
def _kern(t,a,b):
    try:
        for lk in t['GPOS'].table.LookupList.Lookup:
            for st in lk.SubTable:
                if st.LookupType==9: st=st.ExtSubTable
                if st.LookupType!=2 or a not in st.Coverage.glyphs: continue
                if st.Format==1:
                    for r in st.PairSet[st.Coverage.glyphs.index(a)].PairValueRecord:
                        if r.SecondGlyph==b: return r.Value1.XAdvance if r.Value1 else 0
                else:
                    r=st.Class1Record[st.ClassDef1.classDefs.get(a,0)].Class2Record[st.ClassDef2.classDefs.get(b,0)]
                    if r.Value1 and getattr(r.Value1,'XAdvance',0): return r.Value1.XAdvance
    except KeyError: pass
    return 0
def _aneis(t,g,n=14):
    """contornos do glifo em linha quebrada, n pedaços por curva"""
    gs=t.getGlyphSet(); p=DecomposingRecordingPen(gs); gs[g].draw(p); A=[]; c=[]
    for op,a in p.value:
        if op=='moveTo': c=[a[0]]
        elif op=='lineTo': c.append(a[0])
        elif op=='curveTo':
            P=[c[-1],*a]
            for i in range(1,n+1): s=i/n; c.append(tuple((1-s)**3*P[0][k]+3*(1-s)**2*s*P[1][k]+3*(1-s)*s*s*P[2][k]+s**3*P[3][k] for k in (0,1)))
        elif op=='qCurveTo':
            a=list(a)
            if a[-1] is None: a=a[:-1]; m=tuple((a[0][k]+a[-1][k])/2 for k in (0,1)); c=[m]; a=a+[m]
            pts=[]
            for i in range(len(a)-1): fim=a[i+1] if i==len(a)-2 else tuple((a[i][k]+a[i+1][k])/2 for k in (0,1)); pts.append((a[i],fim))
            for q,f in pts:
                o=c[-1]
                for i in range(1,n+1): s=i/n; c.append(tuple((1-s)**2*o[k]+2*(1-s)*s*q[k]+s*s*f[k] for k in (0,1)))
        elif op in('closePath','endPath') and len(c)>2: A.append(c); c=[]
    return A
def glifos(texto,fnt,espaco=0.):
    """[(letra, polígono em unidade de em, x)]"""
    t=fonte(fnt); cm=t.getBestCmap(); em=t['head'].unitsPerEm; x=0; o=[]; ant=None
    for ch in texto:
        g=cm.get(ord(ch)); 
        if g is None: raise SystemExit(f'{fnt} sem "{ch}"')
        if ant: x+=_kern(t,ant,g)
        P=Polygon()
        for a in _aneis(t,g):
            q=Polygon(a).buffer(0); P=P.symmetric_difference(q) if P.contains(q.representative_point()) else P.union(q)
        o.append((ch,affinity.scale(affinity.translate(P,x,0),1/em,1/em,origin=(0,0)),x/em)); x+=t['hmtx'][g][0]+espaco*em; ant=g
    return o
def contorno(texto,fnt,alt=None,larg=None,espaco=0.,tol=.0006,engorda=0.):
    """união das letras (cursiva emendada vira uma peça só). alt = altura total ou larg = largura total, em m."""
    U=unary_union([p for _,p,_ in glifos(texto,fnt,espaco)]); x0,y0,x1,y1=U.bounds; k=alt/(y1-y0) if alt else larg/(x1-x0); U=affinity.scale(affinity.translate(U,-(x0+x1)/2,-(y0+y1)/2),k,k,origin=(0,0))
    if engorda: U=U.buffer(engorda)
    return U.simplify(tol)
def emjson(U):
    G=U.geoms if isinstance(U,MultiPolygon) else [U]; r=lambda c:[round(v*1e4) for p in list(c)[:-1] for v in p]
    return [dict(f=r(g.exterior.coords if g.exterior.is_ccw else list(g.exterior.coords)[::-1]),b=[r(i.coords if not i.is_ccw else list(i.coords)[::-1]) for i in g.interiors]) for g in G if g.area>1e-6]
# ---- linha de centro
def centro(P,px=420,poda=.10):
    """esqueleto de um glifo (polígono em em) -> lista de linhas suaves. Emenda ramos que seguem a mesma direção no cruzamento."""
    import cv2; from skimage.morphology import skeletonize; from scipy.ndimage import distance_transform_edt, gaussian_filter1d
    if P.is_empty: return []
    x0,y0,x1,y1=P.bounds; m=12; W=int((x1-x0)*px)+2*m; H=int((y1-y0)*px)+2*m; I=np.zeros((H,W),np.uint8)
    pt=lambda c:np.array([[(x-x0)*px+m,(y-y0)*px+m] for x,y in c.coords])
    for g in (P.geoms if hasattr(P,'geoms') else [P]):
        cv2.fillPoly(I,[np.round(pt(g.exterior)*16).astype(np.int32)],1,shift=4)
        for f in g.interiors: cv2.fillPoly(I,[np.round(pt(f)*16).astype(np.int32)],0,shift=4)
    D=distance_transform_edt(I); S=skeletonize(I>0); pts={(x,y) for y,x in zip(*np.nonzero(S))}
    viz=lambda p:[(p[0]+i,p[1]+j) for i in(-1,0,1) for j in(-1,0,1) if (i or j) and (p[0]+i,p[1]+j) in pts and not(i and j and ((p[0]+i,p[1]) in pts or (p[0],p[1]+j) in pts))]
    no={p for p in pts if len(viz(p))!=2}; R=[]; vis=set()
    for a in no:
        for b in viz(a):
            if (a,b) in vis: continue
            c=[a,b]; vis.add((a,b))
            while c[-1] not in no: c.append(next(q for q in viz(c[-1]) if q!=c[-2]))
            vis.add((c[-1],c[-2])); R.append(c)
    solto=pts-{p for r in R for p in r}
    while solto:
        a=solto.pop(); c=[a]
        while True:
            q=[v for v in viz(c[-1]) if v in solto]
            if not q: break
            solto.discard(q[0]); c.append(q[0])
        if len(c)>12: R.append(c+[a])
    grau=lambda p:sum((r[0]==p)+(r[-1]==p) for r in R)
    mudou=True
    while mudou: # galho curto na ponta é ruído do esqueleto
        mudou=False
        for r in R:
            ga,gb=grau(r[0]),grau(r[-1])
            if len(r)<poda*px+D[r[0][1],r[0][0]]*.0 and ((ga==1)!=(gb==1)) :
                no_=r[0] if gb==1 else r[-1]
                if len(r)<max(poda*px,1.35*D[no_[1],no_[0]]) : R.remove(r); mudou=True; break
    # junta nós vizinhos (cruzamento vira dois nós colados) e emenda pela direção
    def dire(r,p): q=r if r[0]==p else r[::-1]; k=min(len(q)-1,int(.10*px)); j=min(2,k); v=np.array(q[k],float)-q[j]; return v/(np.linalg.norm(v)+1e-9)
    mudou=True
    while mudou:
        mudou=False; J={}
        for i,r in enumerate(R): J.setdefault(r[0],[]).append(i); J.setdefault(r[-1],[]).append(i)
        for p,L in J.items():
            if len(L)<2: continue
            best=None
            for i in range(len(L)):
                for j in range(i+1,len(L)):
                    if L[i]==L[j]: continue
                    c=float(np.dot(dire(R[L[i]],p),dire(R[L[j]],p))); 
                    if best is None or c<best[0]: best=(c,L[i],L[j])
            if best and best[0]<(-.55 if len(L)>2 else 1.1):
                a,b=R[best[1]],R[best[2]]; a=a if a[-1]==p else a[::-1]; b=b if b[0]==p else b[::-1]; R=[r for k,r in enumerate(R) if k not in best[1:]]+[a+b[1:]]; mudou=True; break
    o=[]
    for r in R:
        a=np.array(r,float); f=r[0]==r[-1] and len(r)>12
        if len(a)<8: continue
        s=max(2.,.022*px); a2=gaussian_filter1d(a,s,axis=0,mode='wrap' if f else 'nearest')
        if not f: # ponta volta até onde a letra acaba, menos meia grossura
            for e,d in((0,a2[0]-a2[min(12,len(a2)-1)]),(-1,a2[-1]-a2[-min(13,len(a2))])): pass
        o.append((np.stack([(a2[:,0]-m)/px+x0,(a2[:,1]-m)/px+y0],1),f))
    return o
def reduz(a,tol): return np.array(LineString(a).simplify(tol).coords)
