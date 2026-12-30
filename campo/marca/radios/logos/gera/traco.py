"""Mesa de desenho do Letrista. Nenhuma fonte: toda letra e ponto marcado a mao.
forma(pts)  contorno fechado; ponto com 'c' e quina, sem 'c' e curva.
risco(pts)  traco de largura variavel (x, y, largura), ponta redonda ou seca."""
import math, random
import numpy as np, skia
from shapely.geometry import Polygon, Point, MultiPoint, LineString, box
from shapely.ops import unary_union, transform
from shapely import affinity as af

def _cr(p, n=14):
    p = np.asarray(p, float)
    if len(p) == 2: return np.linspace(p[0], p[1], 2)
    q = np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]]); out = []
    t = np.linspace(0, 1, n, endpoint=False)[:, None]
    for i in range(1, len(q)-2):
        a, b, c, d = q[i-1], q[i], q[i+1], q[i+2]
        out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    out.append(p[-1:]); return np.vstack(out)

def forma(pts, furos=(), mole=0):
    k = next((i for i, p in enumerate(pts) if len(p) > 2), None)
    if k is None:
        m = len(pts); q = [pts[i % m] for i in range(-1, m+2)]
        c = _cr(q); c = c[14:-14]
    else:
        q = list(pts[k:])+list(pts[:k+1]); seg = [q[0][:2]]; c = []
        for p in q[1:]:
            seg.append(p[:2])
            if len(p) > 2: c.append(_cr(seg)); seg = [p[:2]]
        c = np.vstack(c)
    g = Polygon(c).buffer(0)
    if mole: g = g.buffer(-mole).buffer(2*mole).buffer(-mole)
    for f in furos: g = g.difference(forma(f) if isinstance(f, list) else f)
    return g

def limpa(g, m=.6):
    "tira furinho e aresta minima que a uniao deixa"
    g = g.buffer(.06, 4).buffer(-.05, 4).simplify(.03)
    return unary_union([Polygon(q.exterior, [r for r in q.interiors if Polygon(r).area > m]) for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon'])

def risco(pts, liso=True, seco=False, n=14):
    p = np.asarray(pts, float); c = _cr(p, n) if liso and len(p) > 2 else np.vstack([np.linspace(p[i], p[i+1], 12) for i in range(len(p)-1)])
    d = np.gradient(c[:, :2], axis=0); L = np.hypot(*d.T)[:, None]; L[L == 0] = 1; nrm = np.c_[-d[:, 1], d[:, 0]]/L
    w = np.maximum(c[:, 2:3], .02)/2; a = c[:, :2]+nrm*w; b = c[:, :2]-nrm*w; gs = []
    for i in range(len(c)-1):
        gs.append(MultiPoint([a[i], a[i+1], b[i+1], b[i]]).convex_hull)
    r = c[1:-1] if seco else c
    gs += [Point(x, y).buffer(max(ww, .02)/2, 10) for x, y, ww in r]
    return limpa(unary_union([g for g in gs if g.area > 0]))

def U(*g): return unary_union([x for y in g for x in (y if isinstance(y, (list, tuple)) else [y])])
def mv(g, x=0, y=0, s=1, sy=None, r=0, sk=0):
    g = af.scale(g, s, sy or s, origin=(0, 0))
    if sk: g = af.skew(g, xs=sk, origin=(0, 0))
    if r: g = af.rotate(g, r, origin='center')
    return af.translate(g, x, y)
def dens(g, d=2): return g.segmentize(d)
def warp(g, f):
    def a(r):
        c = np.asarray(r.coords)[:, :2]; x, y = f(c[:, 0], c[:, 1]); return np.c_[x, y]
    g = dens(limpa(g)); o = []
    for q in getattr(g, 'geoms', [g]):
        if q.geom_type != 'Polygon': continue
        p = Polygon(a(q.exterior)).buffer(0)
        for r in q.interiors: p = p.difference(Polygon(a(r)).buffer(0))
        o.append(p)
    return unary_union(o)
def tomba(g, dx, dy, n=28):
    "bloco: a letra arrastada na direcao (dx,dy)"
    return U([af.translate(g, dx*i/n, dy*i/n) for i in range(n+1)]).buffer(.4)
def treme(g, amp, passo, seed=0):
    "mao: desloca o contorno com ruido suave"
    r = np.random.RandomState(seed); P = r.rand(6)*6.28; F = (1/passo)*(.6+r.rand(6))
    return warp(g, lambda x, y: (x+amp*(np.sin(y*F[0]+P[0])+np.sin(x*F[1]+y*F[2]+P[1]))/2, y+amp*(np.sin(x*F[3]+P[2])+np.sin(x*F[4]-y*F[5]+P[3]))/2))

def path(g):
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for q in getattr(g, 'geoms', [g]):
        if q.geom_type != 'Polygon': continue
        for r in [q.exterior, *q.interiors]:
            p.addPoly([skia.Point(*c[:2]) for c in r.coords[:-1]], True)
    return p
def svgd(g):
    o = []
    for q in getattr(g, 'geoms', [g]):
        if q.geom_type != 'Polygon': continue
        for r in [q.exterior, *q.interiors]: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y, *_ in r.coords[:-1])+'Z')
    return ''.join(o)
def cor(h, a=1): h = h.lstrip('#'); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16), int(255*a))
def tinta(c, a=1, **k): return skia.Paint(AntiAlias=True, Color=cor(c, a), **k)

class Folha:
    def __init__(s, w, h, bg='#ffffff'): s.S = skia.Surface(w, h); s.c = s.S.getCanvas(); s.w, s.h = w, h; s.c.clear(cor(bg) if bg else 0)
    def poe(s, g, c, a=1, **k): s.c.drawPath(path(g), tinta(c, a, **k))
    def np(s): return s.S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def encaixa(gs, x, y, w, h):
    "encaixa uma lista de camadas na caixa, na mesma escala"
    b = U(list(gs)).bounds; k = min(w/(b[2]-b[0]), h/(b[3]-b[1]))
    ox = x+(w-k*(b[2]-b[0]))/2-b[0]*k; oy = y+(h-k*(b[3]-b[1]))/2-b[1]*k
    return [af.affine_transform(g, [k, 0, 0, k, ox, oy]) for g in gs]
# algarismos de anotar na folha, no traco
_N = {'0':[[(12,0),(2,20),(12,40),(22,20),(12,0)]],'1':[[(5,8),(13,0),(12,40)]],'2':[[(3,8),(14,0),(20,12),(2,40),(23,38)]],'3':[[(3,3),(18,4),(10,18),(21,28),(3,39)]],'4':[[(14,0),(2,26),(23,25)],[(16,14),(15,40)]],'5':[[(20,0),(5,1),(4,17),(19,22),(16,38),(2,38)]],'6':[[(17,0),(4,20),(8,39),(20,30),(5,24)]],'7':[[(2,1),(22,0),(9,40)]],'8':[[(12,18),(3,8),(12,0),(20,8),(12,18),(2,30),(12,40),(22,30),(12,18)]],'9':[[(20,12),(8,18),(5,4),(19,4),(18,22),(10,40)]]}
def num(t, w=4): return U([mv(risco([(x, y, w) for x, y in s]), i*30) for i, ch in enumerate(str(t)) for s in _N[ch]])
