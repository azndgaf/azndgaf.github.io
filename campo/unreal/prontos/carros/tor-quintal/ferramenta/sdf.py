# Forma por campo de distancia: cada peca e uma funcao d(p); a malha sai por marching cubes, volta para a superficie exata e leva a normal do campo.
import numpy as np, fast_simplification as fs
from skimage.measure import marching_cubes
A = lambda *a: np.array(a, 'f4')
def L_(*a): return np.sqrt(sum(x * x for x in a))
def sg(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -smin(-a, -b, k)
def rmax(a, b, r): return np.minimum(np.maximum(a, b), -r) + L_(np.maximum(a + r, 0), np.maximum(b + r, 0))   # quina redonda de raio r
def E_(*a):
    r = a[0]
    for b in a[1:]: r = np.maximum(r, b)
    return r
def OU(*a):
    r = a[0]
    for b in a[1:]: r = np.minimum(r, b)
    return r
def caixa(p, c, h, r=0.):
    q = [np.abs(p[..., i] - c[i]) - h[i] + r for i in range(3)]; return L_(*[np.maximum(a, 0) for a in q]) + np.minimum(E_(*q), 0) - r
def cx2(u, v, a, b, r=0.): q = np.abs(u) - a + r; w = np.abs(v) - b + r; return L_(np.maximum(q, 0), np.maximum(w, 0)) + np.minimum(np.maximum(q, w), 0) - r
def oct2(u, v, a, b, ch, r=.002):
    """octogono: caixa a x b com quina cortada a 45, a forma da marca"""
    u = np.abs(u); v = np.abs(v); return rmax(rmax(u - a, v - b, r), (u + v - (a + b - ch)) * .70710678, r)
def cap(p, a, b, r, r2=None):
    a, b = A(*a), A(*b); d = b - a; t = np.clip((p - a) @ d / (d @ d), 0, 1); q = p - a - t[..., None] * d; return L_(q[..., 0], q[..., 1], q[..., 2]) - (r if r2 is None else r + (r2 - r) * t)
def cil(p, a, b, r, rq=0.):
    a, b = A(*a), A(*b); d = b - a; L = np.linalg.norm(d); e = d / L; h = (p - a) @ e; q = p - a - h[..., None] * e; R = L_(q[..., 0], q[..., 1], q[..., 2]); return rmax(R - r, np.abs(h - L / 2) - L / 2, rq) if rq else E_(R - r, np.abs(h - L / 2) - L / 2)
def linha(p, Q, r, fecha=False):
    d = 1e9; Q = [tuple(q) for q in Q]; Q = Q + Q[:1] if fecha else Q
    for a, b in zip(Q[:-1], Q[1:]): d = np.minimum(d, cap(p, a, b, r))
    return d
def ext(d2, h, a, b, r=0.): return rmax(d2, E_(a - h, h - b), r) if r else E_(d2, a - h, h - b)
def casca(d, e): return np.maximum(d, -(d + e))
def gir(p, eixo, g, o=(0, 0, 0)):
    """p visto por uma peca girada g graus em volta do eixo"""
    q = p - A(*o); a = np.radians(g); c, s = np.cos(a), np.sin(a); x, y, z = q[..., 0], q[..., 1], q[..., 2]
    if eixo == 'x': r = (x, c * y + s * z, -s * y + c * z)
    elif eixo == 'y': r = (c * x - s * z, y, s * x + c * z)
    else: r = (c * x + s * y, -s * x + c * y, z)
    return np.stack(r, -1)
def grad(f, V, h):
    g = np.empty(V.shape, 'f4')
    for i in range(3): e = np.zeros(3, 'f4'); e[i] = h; g[:, i] = f(V + e) - f(V - e)
    return g / (2 * h)
def colapsa(V, F, alvo):
    import bpy
    for _ in range(4):
        if len(F) <= alvo * 1.03: break
        me = bpy.data.meshes.new('t'); me.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = alvo / len(F); m.use_collapse_triangulate = True
        dg = bpy.context.evaluated_depsgraph_get(); dg.update(); ev = o.evaluated_get(dg).to_mesh(); ev.calc_loop_triangles(); V = np.empty(len(ev.vertices) * 3, 'f4'); ev.vertices.foreach_get('co', V); V = V.reshape(-1, 3); F = np.empty(len(ev.loop_triangles) * 3, 'i4'); ev.loop_triangles.foreach_get('vertices', F); F = F.reshape(-1, 3); bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    return V, F
def malha(f, lo, hi, vox, alvo, tira=None, B=16, folga=2.2, lisa=None):
    lo, hi = A(*lo), A(*hi); n = np.ceil((hi - lo) / vox).astype(int) + 1; nb = np.ceil((n - 1) / B).astype(int); n = nb * B + 1; G = np.stack(np.meshgrid(*[np.arange(k) for k in nb], indexing='ij'), -1).reshape(-1, 3)
    c = lo + (G * B + B / 2).astype('f4') * vox; d = np.concatenate([f(c[i:i + 200000]) for i in range(0, len(c), 200000)]); k = np.abs(d) < B * vox * .87 * folga; vol = np.empty(tuple(n), 'f4'); s = np.where(d > 0, 1., -1.).reshape(tuple(nb)).astype('f4') * vox * 4
    vol[:-1, :-1, :-1] = np.repeat(np.repeat(np.repeat(s, B, 0), B, 1), B, 2); vol[-1] = vol[-2]; vol[:, -1] = vol[:, -2]; vol[:, :, -1] = vol[:, :, -2]
    o = np.stack(np.meshgrid(*[np.arange(B + 1)] * 3, indexing='ij'), -1).reshape(-1, 3); K = G[k] * B; mask = np.zeros(tuple(n), bool)
    for i in range(0, len(K), 60):
        q = (K[i:i + 60, None] + o[None]); v = f((lo + q.astype('f4') * vox).reshape(-1, 3)).reshape(len(q), B + 1, B + 1, B + 1)
        for (a, b, e), w in zip(K[i:i + 60], v): vol[a:a + B + 1, b:b + B + 1, e:e + B + 1] = w; mask[a:a + B + 1, b:b + B + 1, e:e + B + 1] = True
    V, F, _, _ = marching_cubes(vol, 0., spacing=(vox,) * 3, mask=mask); V = (V + lo).astype('f4'); del vol, mask
    def volta(V, lim, vez):
        for _ in range(vez): g = grad(f, V, vox * .3); m = (g * g).sum(1) + 1e-6; s = f(V) / m; V = V - np.clip(s, -lim, lim)[:, None] * g
        return V.astype('f4')
    V = volta(V, vox * .5, 2)
    if tira is not None: fica = ~tira(V[F].mean(1)); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1); alvo = alvo * min(3.5, 1 / max(.05, ar[fica].sum() / ar.sum()))   # simplifica fechada, corta depois: borda aberta encolhe
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; F = F[np.linalg.norm(np.cross(b - a, c - a), axis=1) > 1e-12]
    if len(F) > alvo * 1.05:
        u, i = np.unique(np.round(V, 7), axis=0, return_inverse=True); F = i.reshape(-1)[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; V, F = u, F
        if len(F) > alvo * 8: V, F = fs.simplify(V.astype('f4'), F.astype('i4'), target_count=int(alvo * 8), agg=3)
        V, F = colapsa(V, F, alvo)   # o fim fino fica com o colapso do Blender, que segura a forma
    if tira is not None: F = F[~tira(V[F].mean(1))]
    V = volta(V.astype('f4'), vox * .4, 2); u = np.unique(F); m = np.zeros(len(V), int); m[u] = np.arange(len(u)); V = V[u]; F = m[F]; g = grad(f, V, vox * .35); N = g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-9)
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; fn = np.cross(b - a, c - a); av = (fn * N[F].sum(1)).sum(1); 
    if (av > 0).mean() < .5: F = F[:, ::-1]; fn = -fn
    # onde a normal do campo discorda muito da face (quina seca), a face manda
    fl = np.linalg.norm(fn, axis=1) + 1e-12; fu = fn / fl[:, None]; vn = np.zeros_like(V); [np.add.at(vn, F[:, i], fn) for i in range(3)]; vn /= np.linalg.norm(vn, axis=1, keepdims=True) + 1e-12; ruim = (vn * N).sum(1) < .75; N[ruim] = vn[ruim]; return V, F.astype('i4'), N.astype('f4')
def torno(R, n=40, fecha=False):
    """perfil [(raio, altura)] girado em z; quina viva onde o perfil vira mais de 35 graus"""
    R = np.array(R, 'f4'); a = np.arange(n) * 2 * np.pi / n; V = []; N = []; F = []
    seg = np.diff(R, axis=0); t = seg / (np.linalg.norm(seg, axis=1, keepdims=True) + 1e-12); nr = np.stack([t[:, 1], -t[:, 0]], 1); C = np.stack([np.cos(a), np.sin(a)], 1); k = 0
    for i in range(len(seg)):
        n0 = nr[i]; n1 = nr[i]
        if i > 0 and nr[i - 1] @ nr[i] > .8: n0 = nr[i - 1] + nr[i]
        if i < len(seg) - 1 and nr[i + 1] @ nr[i] > .8: n1 = nr[i + 1] + nr[i]
        for (r, h), m in ((R[i], n0), (R[i + 1], n1)): m = m / np.linalg.norm(m); V.append(np.c_[C * r, np.full(n, h)]); N.append(np.c_[C * m[0], np.full(n, m[1])])
        j = np.arange(n); q = (j + 1) % n; a0, a1, b0, b1 = k + j, k + q, k + n + j, k + n + q
        if R[i][0] > 1e-7: F.append(np.c_[a0, a1, b1])
        if R[i + 1][0] > 1e-7: F.append(np.c_[a0, b1, b0])
        k += 2 * n
    V = np.concatenate(V).astype('f4'); N = np.concatenate(N).astype('f4'); F = np.concatenate(F).astype('i4'); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    if (np.cross(b - a, c - a) * N[F].sum(1)).sum() < 0: F = F[:, ::-1]
    return V, F, N
def tubo(Q, r, n=10, fecha=False, chato=None, cima=(0, 0, 1)):
    """tubo por uma linha de pontos; r numero ou lista; chato=(a, b) para fita"""
    Q = np.array(Q, 'f4'); m = len(Q); T = (np.roll(Q, -1, 0) - np.roll(Q, 1, 0)) if fecha else np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12; u = A(*cima); U = []
    for t in T: s = u - t * (u @ t); u = s / (np.linalg.norm(s) + 1e-9) if np.linalg.norm(s) > 1e-3 else u; U.append(u)
    U = np.array(U); W = np.cross(T, U); a = np.arange(n) * 2 * np.pi / n; r = np.broadcast_to(np.asarray(r, 'f4'), (m,)); ra, rb = chato or (1, 1)
    D = np.cos(a)[None, :, None] * ra * W[:, None] + np.sin(a)[None, :, None] * rb * U[:, None]; V = Q[:, None] + D * r[:, None, None]; Nn = np.cos(a)[None, :, None] / ra * W[:, None] + np.sin(a)[None, :, None] / rb * U[:, None]; Nn = Nn / np.linalg.norm(Nn, axis=-1, keepdims=True); F = []
    for i in range(m if fecha else m - 1):
        j = np.arange(n); q = (j + 1) % n; i2 = (i + 1) % m; F += [np.c_[i * n + j, i * n + q, i2 * n + q], np.c_[i * n + j, i2 * n + q, i2 * n + j]]
    V = V.reshape(-1, 3); Nn = Nn.reshape(-1, 3)
    if not fecha: k = len(V); V = np.r_[V, Q[:1], Q[-1:]]; Nn = np.r_[Nn, -T[:1], T[-1:]]; j = np.arange(n); q = (j + 1) % n; F += [np.c_[q, j, np.full(n, k)], np.c_[(m - 1) * n + j, (m - 1) * n + q, np.full(n, k + 1)]]
    F = np.concatenate(F); a_, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    if (np.cross(b - a_, c - a_) * Nn[F].sum(1)).sum() < 0: F = F[:, ::-1]
    return V.astype('f4'), F.astype('i4'), Nn.astype('f4')
def soma(L):
    k = 0; V = []; F = []; N = []
    for v, f, n in L: V.append(v); F.append(f + k); N.append(n); k += len(v)
    return np.concatenate(V), np.concatenate(F), np.concatenate(N)
def poe(m, R, t): V, F, N = m; R = np.array(R, 'f4'); return (V @ R.T + A(*t)).astype('f4'), F, (N @ R.T).astype('f4')
def quadro(o, z, cima=(0, 0, 1)):
    """matriz 4x4: z = para fora, y = cima, x = direita de quem olha"""
    z = A(*z); z = z / np.linalg.norm(z); y = A(*cima); y = y - z * (y @ z); y = y / np.linalg.norm(y); x = np.cross(y, z); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, o; return M
def em(p, M): return (p - M[:3, 3].astype('f4')) @ M[:3, :3].astype('f4')   # mundo -> local
