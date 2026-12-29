# Copiado de interiores/blender/base.py; aqui 'Loc' (lugar na peça) e 'Ac' (acaso da peça) são gravados em cada malha por oficina.py.
# Ferramentas de modelar: malha por fórmula, material por nós. Nada aqui tem quina viva. Metros, Z para cima.
import bpy, math, numpy as np
from mathutils import Vector, Matrix
PI = math.pi; TAU = 2 * PI
def rnd(s): return np.random.default_rng(s)
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def lin(h): c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)
def ondas(P, esc, sem=0, n=6):      # ruído liso barato: soma de senos em direções sorteadas
    r = rnd(sem); P = np.asarray(P, float); o = np.zeros(P.shape[:-1])
    for i in range(n): d = r.normal(size=3); d /= np.linalg.norm(d); o += np.sin(P @ d * esc * r.uniform(.6, 1.7) + r.uniform(0, TAU)) / n
    return o * 1.6
# ---------- malha
def malha(nome, V, F, mat=None, uv=None, cor=None, liso=True):
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); me.update()
    if liso: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    li = np.zeros(len(me.loops), int); me.loops.foreach_get('vertex_index', li)
    if uv is not None: u = me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv', np.asarray(uv, np.float32)[li].ravel())
    if cor is not None: c = me.color_attributes.new('Cor', 'FLOAT_COLOR', 'POINT'); q = np.ones((len(V), 4), np.float32); cor = np.asarray(cor); q[:, :cor.shape[1]] = cor; c.data.foreach_set('color', q.ravel())
    for m in (mat if isinstance(mat, (list, tuple)) else [mat]): m and me.materials.append(m)
    return me
def poe(me, nome=None, M=None, col=None, pai=None):
    o = bpy.data.objects.new(nome or me.name, me); (col or bpy.context.scene.collection).objects.link(o)
    if M is not None: o.matrix_world = M
    if pai: o.parent = pai
    return o
def T(x=0, y=0, z=0, rx=0, ry=0, rz=0, s=1): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Scale(s, 4)
def junta(partes, nome):      # [(V, F, uv, cor)] vira uma malha
    V, F, U, C, k = [], [], [], [], 0
    for p in partes:
        v, f = np.asarray(p[0], float), p[1]; V.append(v); F += [tuple(i + k for i in q) for q in f]; U.append(p[2] if len(p) > 2 and p[2] is not None else np.zeros((len(v), 2))); C.append(p[3] if len(p) > 3 and p[3] is not None else np.ones((len(v), 3))); k += len(v)
    return np.concatenate(V), F, np.concatenate(U), np.concatenate(C)
def gira(v, M): v = np.asarray(v, float); M = np.array(M); return v @ M[:3, :3].T + M[:3, 3]
def bola(f, nu=40, nv=28):      # f(u, v) -> xyz; u dá a volta, v vai do topo (0) ao pé (1)
    u = np.arange(nu) / nu * TAU; v = np.linspace(0, 1, nv + 1); U, W = np.meshgrid(u, v); P = np.stack(np.broadcast_arrays(*f(U, W)), -1); V = P.reshape(-1, 3); F = []
    for j in range(nv):
        for i in range(nu): a, b = j * nu + i, j * nu + (i + 1) % nu; F.append((a, a + nu, b + nu, b))
    return V, F, np.stack([U / TAU, W], -1).reshape(-1, 2)
def torno(perfil, n=48, fecha=False): r, z = np.array(perfil, float).T; m = len(r); u = np.arange(n) / n * TAU; V = np.stack([np.outer(r, np.cos(u)), np.outer(r, np.sin(u)), np.repeat(z[:, None], n, 1)], -1).reshape(-1, 3); F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]; s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(r), np.diff(z)))]); return V, F, np.stack([np.tile(u / TAU, m), np.repeat(s, n)], -1)
def curvo(pts, n=6):      # Catmull-Rom
    p = np.asarray(pts, float); q = np.concatenate([[2 * p[0] - p[1]], p, [2 * p[-1] - p[-2]]]); o = []
    for i in range(1, len(q) - 2):
        for t in np.arange(n) / n: a, b, c, d = q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o + [p[-1]])
def quadros(p, cima=(0, 0, 1)):
    t = np.gradient(p, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-12; n = np.cross(t[0], cima); n = n if np.linalg.norm(n) > 1e-3 else np.cross(t[0], (1, 0, 0)); N = [n / np.linalg.norm(n)]
    for k in t[1:]: q = N[-1] - k * (N[-1] @ k); N.append(q / np.linalg.norm(q))
    N = np.array(N); return t, N, np.cross(t, N)
def varre(p, sec, esc=None, tampa=True, cima=(0, 0, 1)):      # corre a seção (k,2) pelo caminho; esc por ponto
    p = np.asarray(p, float); sec = np.asarray(sec, float); n, k = len(p), len(sec); e = np.ones(n) if esc is None else np.asarray(esc, float); e = e[:, None] if e.ndim == 1 else e; t, N, B = quadros(p, cima)
    S = sec[None] * (e[:, None, :] if e.shape[1] == 2 else e[:, :, None]); V = (p[:, None] + S[..., :1] * N[:, None] + S[..., 1:] * B[:, None]).reshape(-1, 3); F = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(n - 1) for i in range(k)]; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    if tampa: F += [tuple(range(k))[::-1], tuple(range((n - 1) * k, n * k))]
    return V, F, np.stack([np.tile(np.arange(k) / k, n), np.repeat(L, k)], -1)
circ = lambda r, k=12: np.stack([np.cos(np.arange(k) / k * TAU), np.sin(np.arange(k) / k * TAU)], -1) * r
def retred(w, h, r, s=4): r = min(r, w / 2 - 1e-5, h / 2 - 1e-5); o = []; [o.append((cx * (w / 2 - r) + r * math.cos(a), cy * (h / 2 - r) + r * math.sin(a))) for q, (cx, cy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))) for a in (np.arange(s + 1) / s + q) * PI / 2]; return np.array(o)
def ripa(l, w, h, r=.002, n=10, sem=0, torto=.0015, s=3):      # tábua ao longo de X, canto quebrado, empenada
    g = rnd(sem); rr = r; x = np.concatenate([[0, rr * .3, rr], np.linspace(rr * 2, l - rr * 2, n), [l - rr, l - rr * .3, l]]) - l / 2; e = np.ones((len(x), 2)); f = lambda d: np.array([1 - 2 * d / w, 1 - 2 * d / h]); e[0] = e[-1] = f(rr * .95); e[1] = e[-2] = f(rr * .35); V, F, U = varre(np.stack([x, x * 0, x * 0], -1), retred(w, h, rr, s), e); a = g.uniform(-1, 1, 4); k = V[:, 0] / l * 2
    V[:, 1] += torto * (a[0] * k * k + a[1] * np.sin(k * 2.3)); V[:, 2] += torto * (a[2] * k * k + a[3] * k * V[:, 1] / max(w, .01) * 2); return V, F, U
def almofada(w, d, h, r, s=5):      # bloco macio, base em z=0
    x = np.array([(0, 0)] + [(r * (1 - math.cos(a)), r * math.sin(a)) for a in np.linspace(0, PI / 2, s)][0:0]); V = []; k = None; an = [(r * (1 - math.sin(a)), r * (1 - math.cos(a))) for a in np.linspace(0, PI / 2, s)]
    niv = [(r - q[0] if 0 else r * (1 - math.sin(a)), r * (1 - math.cos(a))) for q, a in zip(an, np.linspace(0, PI / 2, s))]; niv = niv + [(i, h - z) for i, z in niv[::-1]]
    for i, z in niv: q = retred(w - 2 * i, d - 2 * i, max(r * 1.2 - i, .0004), s); k = len(q); V += [(a, b, z) for a, b in q]
    F = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(len(niv) - 1) for i in range(k)] + [tuple(range(k))[::-1], tuple(range((len(niv) - 1) * k, len(niv) * k))]; return np.array(V), F, np.array(V)[:, :2]
def grade(nx, ny, f):      # f(s, t) em 0..1 -> xyz
    s, t = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, ny + 1)); V = np.stack(np.broadcast_arrays(*f(s, t)), -1).reshape(-1, 3); w = nx + 1; return V, [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(ny) for i in range(nx)], np.stack([s, t], -1).reshape(-1, 2)
# ---------- material
class Nos:
    def __init__(s, nome): s.m = bpy.data.materials.new(nome); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear(); s.b = s.n('BsdfPrincipled'); s.o = s.n('OutputMaterial'); s.liga(s.b.outputs[0], s.o.inputs[0]); s._c = {}
    def n(s, tp, **k): q = s.t.nodes.new('ShaderNode' + tp); [setattr(q, a, b) for a, b in k.items()]; return q
    def liga(s, a, b): s.t.links.new(a, b)
    def ent(s, soq, v):
        if v is None: return
        if hasattr(v, 'is_output'): s.liga(v, soq)
        else: soq.default_value = v if not (soq.type == 'RGBA' and isinstance(v, (int, float))) else (v, v, v, 1)
    def coord(s, q='Object'):
        if q not in s._c: s._c[q] = s.n('Attribute', attribute_name='Loc').outputs['Vector'] if q == 'Object' else s.n('UVMap', uv_map='UVMap').outputs[0] if q == 'UV' else s.n('TexCoord').outputs[q]
        return s._c[q]
    def acaso(s): return s.n('Attribute', attribute_name='Ac').outputs['Fac']
    def geo(s, q): return s.n('NewGeometry').outputs[q]
    def mapa(s, v=None, e=(1, 1, 1), d=(0, 0, 0), g=(0, 0, 0)): q = s.n('Mapping'); s.ent(q.inputs[0], v or s.coord()); s.ent(q.inputs[1], d); q.inputs[2].default_value = g; q.inputs[3].default_value = e; return q.outputs[0]
    def por_peca(s, v=None, k=37.): c = s.n('CombineXYZ'); r = s.mat('MULTIPLY', s.acaso(), k); [s.liga(r, c.inputs[i]) for i in range(3)]; q = s.n('VectorMath', operation='ADD'); s.ent(q.inputs[0], v or s.coord()); s.liga(c.outputs[0], q.inputs[1]); return q.outputs[0]
    def ruido(s, e, v=None, d=4., r=.55, dist=0.): q = s.n('TexNoise'); s.ent(q.inputs['Vector'], v or s.coord()); q.inputs['Scale'].default_value = e; q.inputs['Detail'].default_value = d; q.inputs['Roughness'].default_value = r; q.inputs['Distortion'].default_value = dist; return q.outputs[0]
    def vor(s, e, v=None, tipo='F1', sai='Distance'): q = s.n('TexVoronoi', feature=tipo); s.ent(q.inputs['Vector'], v or s.coord()); q.inputs['Scale'].default_value = e; return q.outputs[sai]
    def mat(s, op, a, b=None, c=None): q = s.n('Math', operation=op); s.ent(q.inputs[0], a); s.ent(q.inputs[1], b); s.ent(q.inputs[2], c); return q.outputs[0]
    def faixa(s, x, a, b, c=0., d=1., liso=True): q = s.n('MapRange', interpolation_type='SMOOTHSTEP' if liso else 'LINEAR'); s.ent(q.inputs[0], x); [q.inputs[i + 1].__setattr__('default_value', v) for i, v in enumerate((a, b, c, d))]; return q.outputs[0]
    def mist(s, a, b, f, modo='MIX'): q = s.n('Mix', data_type='RGBA', blend_type=modo); s.ent(q.inputs[0], f); s.ent(q.inputs[6], a); s.ent(q.inputs[7], b); return q.outputs[2]
    def rampa(s, f, l): q = s.n('ValToRGB'); s.ent(q.inputs[0], f); e = q.color_ramp.elements; [e.new(.5) for _ in range(len(l) - 2)]; [(setattr(x, 'position', p), setattr(x, 'color', c)) for x, (p, c) in zip(e, l)]; return q.outputs[0]
    def eixo(s, v, i): q = s.n('SeparateXYZ'); s.ent(q.inputs[0], v); return q.outputs[i]
    def cor(s): return s.n('Attribute', attribute_name='Cor').outputs
    def relevo(s, h, dist, forca=1., nor=None): q = s.n('Bump'); q.inputs['Strength'].default_value = forca; q.inputs['Distance'].default_value = dist; s.ent(q.inputs['Height'], h); s.ent(q.inputs['Normal'], nor); return q.outputs[0]
    def fresta(s, d=.02, n=4): q = s.n('AmbientOcclusion', samples=n); q.inputs['Distance'].default_value = d; return q.outputs['AO']
    def img(s, arq, v=None): q = s.n('TexImage'); q.image = bpy.data.images.load(arq, check_existing=True); s.ent(q.inputs[0], v or s.coord('UV')); return q.outputs
    def fim(s, cor=None, rug=None, nor=None, **k):
        for a, v in {'Base Color': cor, 'Roughness': rug, 'Normal': nor, **{x.replace('_', ' '): y for x, y in k.items()}}.items(): v is not None and s.ent(s.b.inputs[a], v)
        return s.m
