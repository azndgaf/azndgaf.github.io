# Ferramentas da porta quebrada. Metros; x = largura (0 na dobradica), y = para dentro do comodo, z = cima. Quem chuta esta em -y.
import bpy, bmesh, math, os, sys, json, numpy as np
from mathutils import Vector, Matrix, Euler
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
from scipy import ndimage as nd
AQ = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ.get('PORTA_TMP', '/tmp/porta'); os.makedirs(TMP, exist_ok=True)
def ruido(shape, comp, sem, passo=1.):
    """ruido liso em n dimensoes, media 0 e desvio 1; comp = comprimento em celulas por eixo (a fibra e o eixo comprido)"""
    r = np.random.default_rng(sem).standard_normal(shape).astype('f4'); F = np.fft.rfftn(r)
    for i, l in enumerate(comp):
        n = shape[i]; k = np.fft.rfftfreq(n) if i == len(shape) - 1 else np.fft.fftfreq(n); s = [1] * len(shape); s[i] = len(k); F *= np.exp(-2 * (np.pi * k * l) ** 2 / 2).reshape(s).astype('f4')
    a = np.fft.irfftn(F, shape); return ((a - a.mean()) / (a.std() + 1e-9)).astype('f4')
class Grade:
    def __init__(g, a, b, d):
        g.a = np.array(a, float); g.d = np.array(d, float); g.n = tuple(int(round((q - p) / s)) + 1 for p, q, s in zip(a, b, d)); g.b = g.a + g.d * (np.array(g.n) - 1)
        g.x, g.y, g.z = [(g.a[i] + g.d[i] * np.arange(g.n[i])).astype('f4').reshape([-1 if j == i else 1 for j in range(3)]) for i in range(3)]
    def r(g, lx, ly, lz, sem): return ruido(g.n, (lx / g.d[0], ly / g.d[1], lz / g.d[2]), sem)
    def malha(g, f):
        f = np.broadcast_to(f, g.n)
        if f.min() >= 0 or f.max() <= 0: return None
        v, t, _, _ = marching_cubes(np.array(f, 'f4', order='C'), 0., spacing=tuple(g.d)); return v + g.a, t
def E_(*a):
    r = a[0]
    for b in a[1:]: r = np.maximum(r, b)
    return r
def OU(*a):
    r = a[0]
    for b in a[1:]: r = np.minimum(r, b)
    return r
def obj(n, V, F, mats=(), mi=None, uv=None):
    me = bpy.data.meshes.new(n); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); [me.materials.append(m) for m in mats]
    if mi is not None: me.polygons.foreach_set('material_index', np.asarray(mi, 'i4'))
    if uv is not None: l = me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv', np.asarray(uv, 'f4').ravel())
    me.update(); o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); return o
def verts(o): a = np.empty(len(o.data.vertices) * 3, 'f4'); o.data.vertices.foreach_get('co', a); return a.reshape(-1, 3).astype(float)
def poe(o, V): o.data.vertices.foreach_set('co', np.asarray(V, 'f4').ravel()); o.data.update()
def tris(o): o.data.calc_loop_triangles(); a = np.empty(len(o.data.loop_triangles) * 3, 'i4'); o.data.loop_triangles.foreach_get('vertices', a); return a.reshape(-1, 3)
def aplica(o):
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); v = o.data; o.data = me; me.name = o.name
def dizima(o, alvo):
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=2e-5); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-6); bmesh.ops.triangulate(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.update()
    for _ in range(4):
        n = len(tris(o))
        if n <= alvo * 1.03: break
        m = o.modifiers.new('d', 'DECIMATE'); m.ratio = alvo / n; m.use_collapse_triangulate = True; aplica(o)
def limpa(o, minv=30):
    """tira pedacinho solto que a grade deixa flutuando; fica so o maior"""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    F = tris(o); n = len(o.data.vertices); e = np.concatenate([F[:, :2], F[:, 1:]]); _, l = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)), False); c = np.bincount(l); k = l == c.argmax()
    if k.all(): return
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.verts[i] for i in np.where(~k)[0]], context='VERTS'); bm.to_mesh(o.data); bm.free(); o.data.update()
def quinas(o, ang=40):
    """quina viva onde muda o material ou o angulo passa do limite; o resto fica liso"""
    me = o.data; bm = bmesh.new(); bm.from_mesh(me); c = math.radians(ang)
    for f in bm.faces: f.smooth = True
    for e in bm.edges:
        L = e.link_faces; e.smooth = len(L) == 2 and L[0].material_index == L[1].material_index and e.calc_face_angle(0) < c
    bm.to_mesh(me); bm.free(); me.update()
def volume(o):   # negativo = malha do avesso
    V = verts(o); F = tris(o); m = V.mean(0); V = V - m; a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; v = np.einsum('ij,ij->i', a, np.cross(b, c)) / 6; s = v.sum(); assert s > 0, (o.name, s); return s, ((a + b + c) / 4 * v[:, None]).sum(0) / s + m
def pivo(o, c):
    poe(o, verts(o) - np.array(c)); o.location = Vector(c)
def caixa(n, a, b, m, bis=0., seg=1):
    a, b = np.array(a, float), np.array(b, float); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector(((np.array(v.co) + .5) * (b - a) + a).tolist())
    if bis: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bis, segments=seg, affect='EDGES', profile=.5)
    me = bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); quinas(o, 50 if bis else 30); return o
def junta(n, L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.join(); L[0].name = n; L[0].data.name = n; return L[0]
