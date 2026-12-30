# A camiseta cai de verdade: molde no papel, peso, dobra e atrito, contra o corpo e a calça. python3 cai.py  ->  /tmp/al/caida.npz (em pé e sentado)
from folha_camiseta import *; from scipy.spatial.transform import Rotation as Ro, Slerp; import numba as nb, pickle, time
K = np.load('/tmp/al/calca.npz'); PO = json.load(open(PR + 'corpo-dos-dois/ele_dez_poses.json'))['poses']; KP = K['V']
def ossos(pose, t):      # interpola osso por osso, do molde parado até a pose
    M = np.array([PO[pose][n] for n in OSSO]); R1 = Ro.from_matrix(M[:, :3, :3]).as_matrix(); jp = (JP - DY) * 100; ix = {n: i for i, n in enumerate(OSSO)}; G = np.zeros((len(OSSO), 4, 4)); P = np.zeros((len(OSSO), 3)); RG = np.zeros((len(OSSO), 3, 3)); alvo = np.einsum('bij,bj->bi', M[:, :3, :3], jp) + M[:, :3, 3]
    for i, n in enumerate(OSSO):
        p = ix[PAI[n]] if PAI[n] else None; loc = R1[i] if p is None else R1[p].T @ R1[i]; loc = Ro.from_rotvec(Ro.from_matrix(loc).as_rotvec() * t).as_matrix(); RG[i] = loc if p is None else RG[p] @ loc; d = (alvo[i] - (alvo[p] if p is not None else 0)) if p is not None else None
        P[i] = jp[i] * (1 - t) + alvo[i] * t if p is None else P[p] + RG[p] @ ((jp[i] - jp[p]) * (1 - t) + (R1[p].T @ d) * t); G[i, :3, :3] = RG[i]; G[i, :3, 3] = P[i] - RG[i] @ jp[i]
    return G
def leva(P, W, G): q = (P - DY) * 100; return (np.einsum('vb,bij,vj->vi', W, G[:, :3, :3], q) + W @ G[:, :3, 3]) / 100 + DY
def normais(P, I): fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); n = np.zeros_like(P); [np.add.at(n, I[:, k], fn) for k in range(3)]; return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
calc = np.array([any(z in n for z in ('thigh', 'calf', 'foot', 'ball')) for n in OSSO]); IC = CP['I'][((WB * calc).sum(1) < .6)[CP['I']].all(1)]; uC = np.unique(IC); _, iu = np.unique(np.round(KP, 4), axis=0, return_index=True); uK = iu[(K['V'][iu, 1] > .62)]
def parede(G, se=0.):      # pontos e normais do corpo + calça na pose
    A = leva(CX, WB, G); B = leva(KP + K['SE'] * se, K['W'], G); nA = normais(A, CP['I'])[uC]; W = K['W'][uK]; nB = np.einsum('vb,bij,vj->vi', W, G[:, :3, :3], K['N'][uK]); nB /= np.linalg.norm(nB, axis=1, keepdims=True); return np.r_[A[uC], B[uK]], np.r_[nA, nB]
@nb.njit(cache=True, fastmath=True)
def resolve(X, E, l0, ke, kc, Tr, kb, it, w):
    for _ in range(it):
        for e in range(len(E)):
            i, j = E[e]; dx = X[j, 0] - X[i, 0]; dy = X[j, 1] - X[i, 1]; dz = X[j, 2] - X[i, 2]; l = (dx * dx + dy * dy + dz * dz) ** .5 + 1e-9; c = (l - l0[e]) / l; c *= ke[e] if c > 0 else kc[e]; s = w[i] + w[j] + 1e-9; a = c * w[i] / s; b = c * w[j] / s; X[i, 0] += a * dx; X[i, 1] += a * dy; X[i, 2] += a * dz; X[j, 0] -= b * dx; X[j, 1] -= b * dy; X[j, 2] -= b * dz
        for t in range(len(Tr)):
            a, b, c = Tr[t]
            for k in range(3): d = kb[t] * ((X[a, k] + X[c, k]) * .5 - X[b, k]); X[b, k] += d * .5 * w[b]; X[a, k] -= d * .25 * w[a]; X[c, k] -= d * .25 * w[c]
@nb.njit(cache=True)
def afasta(X, Pa, esp):
    for p in range(len(Pa)):
        i, j = Pa[p]; d = X[j] - X[i]; l = (d * d).sum() ** .5 + 1e-9
        if l < esp: s = d / l * (esp - l) * .5; X[i] -= s; X[j] += s
def simula(X, q, P2, passos, pose=lambda k: (None, 0.), folga=.0045, kb=.10, amort=.985, preso=None, chao=None, V0=None, sub=6, it=5, conta=40, mu=.35, extra=None, duro=None):
    n = len(X); ps, ls, dg = [], [], []
    for a, b, g in ((0, 1, 0), (1, 2, 0), (2, 3, 0), (3, 0, 0), (0, 2, 1), (1, 3, 1)): ps.append(q[:, [a, b]]); ls.append(np.linalg.norm(P2[:, a] - P2[:, b], axis=1)); dg.append(np.full(len(q), g))
    E, iv = np.unique(np.sort(np.concatenate(ps), 1), axis=0, return_inverse=True); iv = iv.ravel(); cn = np.bincount(iv); l0 = np.bincount(iv, np.concatenate(ls)) / cn; g = np.bincount(iv, np.concatenate(dg)) > 0; 
    if extra is not None: l0 = extra(E, l0, g)
    ke = np.where(g, .22, .9); kc = np.where(g, .10, .55); o = np.random.default_rng(1).permutation(len(E)); E, l0, ke, kc = E[o].astype(np.int64), l0[o], ke[o], kc[o]
    fv = [[] for _ in range(n)]; [fv[v].append(f) for f, t in enumerate(q) for v in t]; Tr = []
    for v in range(n):
        viz = {}
        for f in fv[v]: k = list(q[f]).index(v); viz.setdefault(q[f][(k + 1) % 4], []).append(f); viz.setdefault(q[f][k - 1], []).append(f)
        u = list(viz); 
        if len(fv[v]) == 4: Tr += [(a, v, b) for i, a in enumerate(u) for b in u[i + 1:] if not set(viz[a]) & set(viz[b])]
        elif len(fv[v]) == 2: a = [k for k in u if len(viz[k]) == 1]; Tr.append((a[0], v, a[1]))
    Tr = np.array(Tr, np.int64); Tr = Tr[np.random.default_rng(2).permutation(len(Tr))]; kb = np.full(len(Tr), kb) * (1 if duro is None else duro[Tr[:, 1]]); viz2 = sp.coo_matrix((np.ones(2 * len(E)), (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), (n, n)).tocsr(); viz2 = ((viz2 @ viz2 + viz2) > 0); w = np.ones(n) if preso is None else 1 - preso; X = X.copy(); Vv = np.zeros_like(X) if V0 is None else V0; dt = 1 / 60 / sub; am = amort ** (1 / sub); ant = None
    cen = q[:, [0, 1, 2, 3]]
    for k in range(passos):
        B, Nb, cx = pose(k); T = cKDTree(B); vb = np.zeros_like(B) if ant is None or len(ant) != len(B) else B - ant; ant = B; Bi = B - vb
        pr = cKDTree(X).query_pairs(.024, output_type='ndarray').astype(np.int64); pr = pr[~np.asarray(viz2[pr[:, 0], pr[:, 1]]).ravel().astype(bool)] if len(pr) else np.zeros((0, 2), np.int64)
        for s in range(sub):
            X0 = X.copy(); Vv = Vv * am; Vv[:, 1] -= 9.8 * dt * (w > .01); X = X + Vv * dt * w[:, None]; bb = Bi + vb * (s + 1) / sub
            for z in range(2):
                resolve(X, E, l0, ke, kc, Tr, kb, it, w); afasta(X, pr, .0165)
                C = X[cen].mean(1); 
                for pts, cara in ((X, 0), (C, 1)):
                    d, i = T.query(pts, 3); nn = Nb[i].mean(1); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; h = ((pts - bb[i].mean(1)) * nn).sum(1); m = (h < folga) & (d[:, 0] < .075); f = np.where(m, folga - h, 0)[:, None] * nn
                    if cara: a = np.zeros_like(X); c_ = np.zeros(n); [(np.add.at(a, cen[m, j], f[m]), np.add.at(c_, cen[m, j], 1)) for j in range(4)]; X += a / np.maximum(c_, 1)[:, None] * .7
                    else: X += f; dX = X - X0 - vb[i[:, 0]] / sub; tg = dX - (dX * nn).sum(1, keepdims=True) * nn; X -= np.where(m, mu * .5, 0)[:, None] * tg
                if cx is not None: X = cx(X)
            Vv = np.clip((X - X0) / dt, -3, 3)
        if k % conta == conta - 1: print(k + 1, 'vel cm/s', round(np.linalg.norm(Vv, axis=1).mean() * 100, 2), 'estica p1/50/99', np.percentile(np.linalg.norm(X[E[:, 1]] - X[E[:, 0]], axis=1)[ke > .5] / l0[ke > .5], [1, 50, 99]).round(3), flush=True)
    return X, Vv
volta = lambda X, l: np.linalg.norm(X[l] - X[np.roll(l, 1)], axis=1).sum() * 100
if __name__ == '__main__':
    X, q, reg, inf, L, P2 = pickle.load(open('/tmp/al/folha.pkl', 'rb')); t0 = time.time(); B0 = parede(ossos('sentar no carro', 0.)); gola = min(L[1:], key=lambda l: -X[l][:, 1].mean()); ng = np.zeros(len(X), bool); ng[gola] = True
    aperta = lambda E, l0, g: np.where(ng[E].all(1), l0 * .93, l0)      # a ribana puxa o decote
    duro = np.ones(len(X)); duro[np.unique(np.r_[inf['pan']['f'].ravel(), inf['pan']['t'].ravel()])] = 5; duro[np.unique(np.r_[inf['T'][:2].ravel(), inf['M'][1][-2:].ravel(), inf['M'][-1][-2:].ravel()])] = 14; duro[inf['M'][1][-2:].ravel()] = duro[inf['M'][-1][-2:].ravel()] = 30; duro[ng] = 20      # bainha é pano dobrado
    KB = .0042; H = 24; suj = np.random.default_rng(4).normal(size=X.shape) * .004; X = X + suj * ~ng[:, None]; G0 = ossos('sentar no carro', 0.)
    def gira(B, a, dz=0.): f = ss(.95, 1.35, B[0][:, 1]) * a; c, s = np.cos(f), np.sin(f); z = B[0][:, 2] + .09; P = B[0].copy(); P[:, 0] = c * B[0][:, 0] + s * z; P[:, 2] = -s * B[0][:, 0] + c * z - .09 + dz; N = B[1].copy(); N[:, 0] = c * B[1][:, 0] + s * B[1][:, 2]; N[:, 2] = -s * B[1][:, 0] + c * B[1][:, 2]; return P, N
    def passo(k): e = ss(20, 45, k) * (1 - ss(110, 140, k)); return (*gira(B0, .22 * np.sin(k / 9) * e, .03 * np.sin(k / 7) * e), None)      # torce o tronco e para: a dobra nasce do movimento
    X, V = simula(X, q, P2, 330, passo, extra=aperta, amort=.96, kb=KB, duro=duro); print('em pé', round(time.time() - t0), 's; barra', volta(X, L[0]).round(1), 'peito', volta(X, inf['T'][NT - 1]).round(1), 'gola', volta(X, gola).round(1), 'y barra', X[L[0]][:, 1].min().round(3), X[L[0]][:, 1].max().round(3)); XP = X.copy()
    G1 = ossos('sentar no carro', 1.); Ps = parede(G1, 1.)[0]; qd = leva(JP, np.eye(len(OSSO)), G1); jd = {n: p for n, p in zip(OSSO, qd)}; print({n: jd[n].round(2).tolist() for n in ('pelvis', 'spine_03', 'thigh_l', 'calf_l') if n in jd}); pel = jd['pelvis']; m = np.abs(Ps[:, 2] - pel[2] - .1) < .15; yb = np.percentile(Ps[m][:, 1], 1); tr = leva(CX, WB, G1); a_ = tr[(np.abs(tr[:, 0]) < .15) & (np.abs(tr[:, 1] - pel[1] - .02) < .04)][:, 2].min(); b_ = tr[(np.abs(tr[:, 0]) < .15) & (np.abs(tr[:, 1] - pel[1] - .44) < .05)][:, 2].min(); inc = (b_ - a_) / .42; print('assento y', yb.round(3), 'encosto z', a_.round(3), 'inclina', inc.round(3)); y0 = pel[1] + .02; nb_ = np.array([0, -inc, 1.]); nb_ /= np.linalg.norm(nb_); joe = jd['calf_l'][2] - .03
    def banco(k):
        rec = (1 - ss(0, 90, k)) * .25      # o banco chega junto com ele
        def f(X): X = X.copy(); m = X[:, 2] < joe; X[m, 1] = np.maximum(X[m, 1], yb + .002 - rec); h = (X - [0, y0, a_ - .008 - rec]) @ nb_; X += np.maximum(-h, 0)[:, None] * nb_; return X
        return f
    def senta(k): t = float(ss(0, 90, k)); return (*parede(ossos('sentar no carro', t), t), banco(k))
    X, V = simula(X, q, P2, 260, senta, extra=aperta, amort=.96, kb=KB, duro=duro, V0=V); print('sentado', round(time.time() - t0), 's'); np.savez('/tmp/al/caida.npz', X=XP, S=X, q=q, banco=[yb, y0, a_ - .008, inc, joe])
