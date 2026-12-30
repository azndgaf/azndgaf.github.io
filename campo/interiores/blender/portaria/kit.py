# Ferramentas da portaria: peça -> triângulo com normal, UV em metros, cor de vértice; e a escrita em glTF, um nó por coisa que mexe
import sys, os, json, math, shutil, numpy as np; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ + '/..']
import bpy; from mathutils import Matrix, Vector; from base import rnd, ss, lin as lin4, ondas, T, bola, curvo, quadros, circ, retred, grade, gira, TAU, PI
TX = os.environ.get('TX', '/tmp/p/tx/'); LETRA = AQ + '/../../../marca/letras/'
TAM = dict(concreto=2.4, tinta_creme=2.4, tinta_verde=2.4, tinta_branca=2.4, ferro_verde=1., ferro_amarelo=1., ferro_branco=1., ferro_grafite=1., galvanizado=.6, inox=.5, granilite=1., madeira=1., plastico=.3, curvim=.3, pano=.2)
c = lambda h: np.array(lin4(h)[:3]); BR = np.ones(3)
B = {}; PIV = {}; INFO = {}; g_ = rnd(77); E = dict(g='fixo', suja=1.)      # B[(grupo, material)] = lista de (P, N, U, C, S, I); E: estado corrente
def poe(mat, P, N, U, I, cor=None, M=None, suja=None):
    P, N = np.asarray(P, float), np.asarray(N, float); C = np.ones((len(P), 3)) if cor is None else np.broadcast_to(np.asarray(cor, float), (len(P), 3)).copy()
    if E.get('M') is not None: M = E['M'] @ (M or Matrix())
    if M is not None: m = np.array(M); P = P @ m[:3, :3].T + m[:3, 3]; k = np.linalg.inv(m[:3, :3]); N = N @ k; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12; I = I[:, ::-1] if np.linalg.det(m[:3, :3]) < 0 else I
    L = TAM.get(mat); U = np.asarray(U, float) if L is None else np.asarray(U, float) / L + g_.random(2)
    B.setdefault((E['g'], mat), []).append((P, N, U, C, np.full(len(P), E['suja'] if suja is None else suja), np.asarray(I)))
def solta(mat, V, F, U, cor=None, M=None, ang=40, suja=None):      # malha qualquer: solda, acha a quina viva e devolve normal por canto
    V = np.asarray(V, float); U = np.asarray(U, float); _, pr, iv = np.unique(np.round(V, 6), axis=0, return_index=True, return_inverse=True); iv = iv.ravel(); Fo = [(f, [int(iv[i]) for i in f]) for f in F]; Fo = [(a, b) for a, b in Fo if len(set(b)) > 2]; lim = []
    for a, b in Fo: k = [i for i in range(len(b)) if b[i] != b[i - 1]]; lim.append(([a[i] for i in k], [b[i] for i in k]))
    me = bpy.data.meshes.new('t'); me.from_pydata(V[pr].tolist(), [], [b for _, b in lim]); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(ang)); me.calc_loop_triangles(); nl = len(me.loops); n = np.zeros(nl * 3, np.float32); me.corner_normals.foreach_get('vector', n); n = n.reshape(-1, 3); lt = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('loops', lt); vi = np.concatenate([np.array(a) for a, _ in lim]); assert len(vi) == nl; bpy.data.meshes.remove(me)
    k = np.concatenate([vi[:, None], np.round(n * 200).astype(int)], 1); _, p, inv = np.unique(k, axis=0, return_index=True, return_inverse=True); cc = None if cor is None else np.broadcast_to(np.asarray(cor, float), (len(V), 3))[vi[p]]; poe(mat, V[vi[p]], n[p], U[vi[p]], inv.ravel()[lt].reshape(-1, 3), cc, M, suja)
def linhas(a, b, r, p, extra=()): m = max(1, int(round((b - a - 2 * r) / p))); q = np.concatenate([[a, a + r * .3], np.linspace(a + r, b - r, m + 1), [b - r * .3, b], [e for e in extra if a + r < e < b - r]]); return np.unique(np.round(q, 6))
def caixa(mat, x0, x1, y0, y1, z0, z1, r=.008, p=.08, cor=None, M=None, amp=0., f=None, suja=None, faces='xXyYzZ', ex=(), ey=(), ez=()):      # caixa de quina redonda, malha cheia, ondinha
    lo, hi = np.array([x0, y0, z0], float), np.array([x1, y1, z1], float); r = min(r, *(hi - lo) / 2.01); G = [linhas(x0, x1, r, p, ex), linhas(y0, y1, r, p, ey), linhas(z0, z1, r, p, ez)]; Ps, Ns, Us, Is, k = [], [], [], [], 0
    for ch, eixo, lado in (('x', 0, 0), ('X', 0, 1), ('y', 1, 0), ('Y', 1, 1), ('z', 2, 0), ('Z', 2, 1)):
        if ch not in faces: continue
        a, b = [(1, 2), (0, 2), (0, 1)][eixo]; A, C_ = np.meshgrid(G[a], G[b], indexing='ij'); q = np.zeros(A.shape + (3,)); q[..., a], q[..., b], q[..., eixo] = A, C_, (hi if lado else lo)[eixo]; i = np.clip(q, lo + r, hi - r); d = q - i; n = d / np.linalg.norm(d, axis=-1, keepdims=True); P = i + n * r; na, nb = A.shape; id_ = np.arange(na * nb).reshape(na, nb); I = np.stack([id_[:-1, :-1], id_[1:, :-1], id_[1:, 1:], id_[:-1, :-1], id_[1:, 1:], id_[:-1, 1:]], -1).reshape(-1, 3); I = I if (lado == 1) != (eixo == 1) else I[:, ::-1]
        U = np.stack([A, C_], -1) if eixo < 2 else np.stack([C_, A], -1); U = U if not mat.startswith(('ferro', 'madeira', 'inox')) or np.ptp(U[..., 0]) >= np.ptp(U[..., 1]) else U[..., ::-1]; Ps.append(P.reshape(-1, 3)); Ns.append(n.reshape(-1, 3)); Us.append(U.reshape(-1, 2)); Is.append(I + k); k += na * nb
    P, N, U, I = map(np.concatenate, (Ps, Ns, Us, Is))
    if amp: P = P + N * (ondas(P, 1.7, 3) * amp + ondas(P, 9, 5) * amp * .3)[:, None]
    if f:      # deformou: a normal sai da malha nova, onde ela mudou
        P1 = P; P, N, cor = f(P, N, cor); mv = np.linalg.norm(P - P1, axis=1) > 2e-4
        if mv.any(): _, iv = np.unique(np.round(P1, 5), axis=0, return_inverse=True); iv = iv.ravel(); t = P[I]; fn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); s = np.zeros((iv.max() + 1, 3)); [np.add.at(s, iv[I[:, q]], fn) for q in range(3)]; s = s[iv]; s /= np.linalg.norm(s, axis=1, keepdims=True) + 1e-15; N = np.where(mv[:, None], s, N)
    poe(mat, P, N, U, I, cor, M, suja)
def tubo(mat, pts, sec, cor=None, M=None, n=0, tampa=True, esc=None, ang=40, suja=None):      # sec: raio ou contorno (k,2); U em metros
    p = curvo(pts, n) if n else np.asarray(pts, float); sec = circ(sec, 14 if sec > .006 else 8) if np.isscalar(sec) else np.asarray(sec, float); s2 = np.concatenate([sec, sec[:1]]); k = len(s2); t, Nn, Bb = quadros(p); e = np.ones(len(p)) if esc is None else np.asarray(esc, float); V = (p[:, None] + s2[None, :, :1] * Nn[:, None] * e[:, None, None] + s2[None, :, 1:] * Bb[:, None] * e[:, None, None]).reshape(-1, 3); cu = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(s2, axis=0), axis=1))]); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); m = len(p)
    U = np.stack([np.repeat(L, k), np.tile(cu, m)], -1); F = [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(m - 1) for i in range(k - 1)]
    if tampa: V = np.concatenate([V, V[:k - 1], V[-k:-1]]); U = np.concatenate([U, sec, sec]); b = m * k; F += [tuple(range(b, b + k - 1))[::-1], tuple(range(b + k - 1, b + 2 * k - 2))]
    if cor is not None and np.ndim(cor) == 2: cor = np.concatenate([np.repeat(cor, k, 0)] + ([np.repeat(cor[:1], k - 1, 0), np.repeat(cor[-1:], k - 1, 0)] if tampa else []))
    solta(mat, V, F, U, cor, M, ang, suja)
def roda(mat, perf, n=36, cor=None, M=None, cu=0, ang=40, suja=None):      # torno: perfil (raio, z)
    q = np.asarray(curvo(perf, cu) if cu else perf, float); m = len(q); a = np.arange(n + 1) / n * TAU; V = np.stack([np.outer(q[:, 0], np.cos(a)), np.outer(q[:, 0], np.sin(a)), np.repeat(q[:, 1:], n + 1, 1)], -1).reshape(-1, 3); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); U = np.stack([np.tile(a * q[:, 0].max(), m), np.repeat(s, n + 1)], -1); w = n + 1; solta(mat, V, [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(m - 1) for i in range(n)], U, cor, M, ang, suja)
def lamina(mat, nx, ny, f, esc=(1, 1), cor=None, M=None, ang=80, suja=None): V, F, U = grade(nx, ny, f); solta(mat, V, F, U * np.array(esc), cor(U) if callable(cor) else cor, M, ang, suja)
def macio(mat, w, d, h, r, cor=None, M=None, est=.0, p=.02, suja=None):      # estofado: caixa redonda que estufa no meio
    def f(P, N, cor): b = np.clip(1 - (2 * P[:, 0] / w) ** 2, 0, 1) * np.clip(1 - (2 * P[:, 1] / d) ** 2, 0, 1); P = P + np.array([0, 0, 1.]) * (np.sign(N[:, 2]) * est * np.sqrt(b))[:, None]; return P, N, cor
    caixa(mat, -w / 2, w / 2, -d / 2, d / 2, 0, h, r, p, cor, M, f=f, suja=suja)
def barra(mat, a, b, w, h, r=.002, cor=None, p=.12, suja=None): a, b = Vector(a), Vector(b); v = b - a; q = v.to_track_quat('X', 'Z').to_matrix().to_4x4(); caixa(mat, 0, v.length, -w / 2, w / 2, -h / 2, h / 2, r, p, cor, Matrix.Translation(a) @ q, suja=suja)
def papel(nome, w, M, h=None, dobra=.004, mat='papel', n=10, esp=.0006):      # retângulo da folha de papéis; face para -Y, x para a direita, z para cima
    x, y, pw, ph = json.load(open(TX + 'papel.json'))[nome]; h = h or w * ph / pw; s1 = g_.uniform(0, 6)
    f = lambda s, t, k=0.: ((s - .5) * w, k - dobra * (np.sin(s * 3 + s1) * .4 + np.abs(2 * t - 1) ** 3 * (.5 + .5 * s)), (t - .5) * h); V, F, U = grade(n, n, f); U = np.stack([(x + 2 + U[:, 0] * (pw - 4)) / 2048, (y + 2 + (1 - U[:, 1]) * (ph - 4)) / 2048], -1); solta(mat, V, F, U, None, M, 80, 0.); V2 = V + np.array([0, esp, 0]); solta('plastico', V2, [q[::-1] for q in F], V[:, [0, 2]], c('cfc8b4'), M, 80, 0.)
def placa(nome, w, M, h=None, redonda=False, esp=.0022):      # chapa pintada com o papel na frente
    x, y, pw, ph = json.load(open(TX + 'papel.json'))[nome]; h = h or w * ph / pw
    if redonda: a = np.arange(65) / 64 * TAU; V = np.concatenate([[[0, 0, 0]], np.stack([np.cos(a) * w * .475, 0 * a, np.sin(a) * w * .475], -1)]); F = [(0, i + 1, i + 2) for i in range(64)]; roda('ferro_grafite', [(0, -esp - .004), (w * .478, -esp - .004), (w * .48, -esp / 2), (w * .478, -.0002), (0, -.0002)], 64, None, M @ T(rx=PI / 2))
    else: V, F, _ = grade(8, 8, lambda s, t: ((s - .5) * w, 0 * s, (t - .5) * h)); caixa('ferro_grafite', -w / 2 - .001, w / 2 + .001, .0003, esp + .004, -h / 2 - .001, h / 2 + .001, .001, .1, None, M)
    V = np.asarray(V, float); U = np.stack([(x + (V[:, 0] / w + .5) * pw) / 2048, (y + (.5 - V[:, 2] / h) * ph) / 2048], -1); solta('placa', V, F, U, None, M, 80, .6)
def letra(mat, txt, fonte, h, prof, M, cor=None, bev=.002, meio='CENTER', sai=1.):      # letra recortada, em pé, face para -Y
    d = bpy.data.curves.new('l', 'FONT'); d.body = txt; d.font = bpy.data.fonts.load(LETRA + fonte, check_existing=True); d.extrude = prof / 2; d.bevel_depth = bev; d.bevel_resolution = 1; d.align_x = meio; d.resolution_u = 10; d.space_character = sai; d.size = 1; o = bpy.data.objects.new('l', d); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = np.array([v.co for v in me.vertices]); F = [tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o); e = h / .70; V[:, :2] *= e * 1.; W = np.stack([V[:, 0], -V[:, 2], V[:, 1]], -1); solta(mat, W, F, W[:, [0, 2]] + W[:, 1:2] * .7, cor, M, 30); return W[:, 0].min(), W[:, 0].max()
class grupo:      # with grupo('porta', pivô): tudo dentro vira um nó só, com o pivô ali
    def __init__(s, nome, M=None, **k): s.n, s.M, s.k = nome, M, k
    def __enter__(s): s.a = dict(E); E['g'] = s.n; PIV[s.n] = s.M or Matrix(); INFO[s.n] = s.k; E['M'] = s.M; return s
    def __exit__(s, *a): E.clear(); E.update(s.a)
def fecha():      # {grupo: {material: [P, N, U, C, S, I]}} no quadro da portaria
    R = {}
    for (gr, m), l in B.items():
        k = 0; I = []
        for q in l: I.append(q[5] + k); k += len(q[0])
        R.setdefault(gr, {})[m] = [np.concatenate([q[i] for q in l]) for i in range(5)] + [np.concatenate(I)]
    return R
