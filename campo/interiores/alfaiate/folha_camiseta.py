# Camiseta dele, molde ELE 1 (peito 60, comprimento 78, manga 22, boca 17, cava 23, decote 19). Só quadrado, uns 2,3 cm de lado. A folha é o que simula.
from corpo import *; from scipy.spatial import cKDTree; import scipy.sparse as sp
PI = np.pi; ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)); DY = np.array([0, 1.6958, 0]); _M, OSSO, _J, PAI, _ = le(PR + 'corpo-dos-dois/ele_corpo.glb'); CP = _M[0]; CX = CP['POSITION'].astype(float) + DY; CN = CP['NORMAL'].astype(float); JP = _J + DY; J = {n: p for n, p in zip(OSSO, JP)}
NC, NT, NP, NG, NM = 26, 23, 13, 10, 10      # colunas por painel, linhas do tubo, linhas do painel, colunas da gola, linhas da manga
YA, COMP = 1.290, .78
def denso(m): W = np.zeros((len(m['POSITION']), len(OSSO))); [np.add.at(W, (np.arange(len(W)), m['JOINTS_0'][:, i]), m['WEIGHTS_0'][:, i].astype(float)) for i in range(4)]; return W / W.sum(1, keepdims=True)
WB = denso(CP)
def monta():
    top = lambda x0, z0=None: CX[(np.abs(np.abs(CX[:, 0]) - x0) < .008) & (CX[:, 1] < 1.62) & (CX[:, 1] > 1.35)]; k = top(.098); HPS = k[np.argmax(k[:, 1])]; k = top(.205); PT = k[np.argmax(k[:, 1])]; yb = HPS[1] + .008 - COMP; print('ombro no pescoço', HPS.round(3), 'ponta', PT.round(3), 'barra em', round(yb, 3))
    V, Q, UV, PAN = [], [], [], []; id_ = {}
    def v(p): V.append(p); return len(V) - 1
    zc = -.108; a, b = .216, .158; nT = 2 * NC; an = lambda c: PI - PI * c / NC      # coluna 0 no lado direito dele, frente primeiro
    T = np.zeros((NT + 1, nT), int)
    for r in range(NT + 1):
        for c in range(nT): t = an(c); y = yb + (YA - yb) * r / NT; T[r, c] = v([a * np.cos(t), y, zc + b * np.sin(t)])
    pan = {}
    for lado, sg in (('f', 1), ('t', -1)):
        P = np.zeros((NP + 1, NC + 1), int); cols = [c for c in range(NC + 1)] if sg > 0 else [(nT - c) % nT for c in range(NC + 1)]; P[0] = T[NT, cols]; ni = (NC - NG) // 2
        for r in range(1, NP + 1):
            for c in range(NC + 1):
                w = r / NP; s = c / NC * 2 - 1; t = PI - PI * c / NC; p0 = np.array([a * np.cos(t), YA, zc + b * np.sin(t) * sg])
                if c <= ni or c >= NC - ni: k = c / ni if c <= ni else (NC - c) / ni; x = (.250 + (.098 - .250) * k) * np.sign(s); p1 = np.array([x, PT[1] + .012 + (HPS[1] - PT[1] - .004) * ss(0, 1.1, k) - .012 * (1 - k), (PT[2] + (HPS[2] - PT[2]) * k)])
                else: g = (c - ni) / NG * PI; de = .098 if sg > 0 else .022; x = -.098 * np.cos(g); p1 = np.array([x, HPS[1] + .008 - de * np.sin(g) ** .8, HPS[2] + (.085 if sg > 0 else -.050) * np.sin(g)])
                aro = ss(0, .3, w) * (1 - ss(.55, 1, w)) * .022 * np.sign(s) * np.abs(s) ** 5; bo = np.sin(PI * w) * .030 * sg * (1 - .6 * np.abs(s) ** 3); p = p0 * (1 - w) + p1 * w; p[0] -= aro; p[2] += bo
                if r == NP and sg < 0 and (c <= ni or c >= NC - ni): P[r, c] = pan['f'][r, c]      # costura do ombro
                elif sg < 0 and c in (0, NC) and False: pass
                else: P[r, c] = v(p)
        pan[lado] = P
    M = {}
    for sg, col in ((-1, 0), (1, NC)):      # manga: a cava é a volta frente-cima-costas
        up, lo = J['upperarm_l'] * [sg, 1, 1], J['lowerarm_l'] * [sg, 1, 1]; d = (lo - up) / np.linalg.norm(lo - up); anel = list(pan['f'][:, col]) + list(pan['t'][:-1, col][::-1])[:-1]; n = len(anel); C = up + d * .205; e1 = np.array([0, 0, 1.]) - d * d[2]; e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1); e2 = e2 if e2[0] * sg > 0 or e2[1] > 0 else -e2; e2 = e2 * np.sign(e2[1] + e2[0] * sg); R = np.zeros((NM + 1, n), int); R[0] = anel; P0 = np.array([V[i] for i in anel])
        for r in range(1, NM + 1):
            for i in range(n): t = -PI / 2 + 2 * PI * i / n; p1 = C + .0555 * (np.cos(t) * e1 + np.sin(t) * e2); w = r / NM; R[r, i] = v(P0[i] * (1 - w) + p1 * w)
        M[sg] = R
    q = []; reg = []
    def bloco(G, fecha, nome): m = G.shape[1]; [(q.append((G[r, c], G[r, (c + 1) % m], G[r + 1, (c + 1) % m], G[r + 1, c])), reg.append((nome, r, c))) for r in range(G.shape[0] - 1) for c in range(m if fecha else m - 1)]
    bloco(T, True, 'tubo'); bloco(pan['f'], False, 'f'); bloco(pan['t'][:, ::-1], False, 't'); bloco(M[-1], True, 'md'); bloco(M[1][:, ::-1], True, 'me')
    return np.array(V), np.array(q), reg, dict(T=T, pan=pan, M=M, yb=yb)
def bordas(q):
    from collections import Counter; c = Counter(); [c.update([tuple(sorted((f[i], f[(i + 1) % 4])))]) for f in q for i in range(4)]; assert max(c.values()) == 2, 'aresta com três faces'; b = [e for e, n in c.items() if n == 1]; viz = {}; [(viz.setdefault(i, []).append(j), viz.setdefault(j, []).append(i)) for i, j in b]; L = []; vis = set()
    for s in viz:
        if s in vis: continue
        l = [s]; vis.add(s)
        while True:
            p = [k for k in viz[l[-1]] if k not in vis]
            if not p: break
            l.append(p[0]); vis.add(p[0])
        L.append(l)
    return L, c
def acerta(V, q, inf, IT=200, folga=.009):      # moulage: alisa e tira de dentro do corpo; a beira só anda nela mesma
    n = len(V); L, _ = bordas(q); bd = np.zeros(n, bool); [bd.__setitem__(l, True) for l in L]; E = {tuple(sorted((f[i], f[(i + 1) % 4]))) for f in q for i in range(4)}; E = np.array(sorted(E)); eb = bd[E].all(1) & np.array([e in set(tuple(sorted((l[i], l[(i + 1) % len(l)]))) for l in L for i in range(len(l))) for e in map(tuple, E)]); A = sp.lil_matrix((n, n)); [A.__setitem__((i, j), 1) or A.__setitem__((j, i), 1) for (i, j), b in zip(E, eb) if b or True]; A = A.tocsr(); Ab = sp.coo_matrix((np.ones(eb.sum() * 2), (np.r_[E[eb, 0], E[eb, 1]], np.r_[E[eb, 1], E[eb, 0]])), (n, n)).tocsr(); g = np.maximum(np.asarray(A.sum(1)).ravel(), 1); gb = np.maximum(np.asarray(Ab.sum(1)).ravel(), 1); br = np.array([any(z in o for z in ('upperarm', 'lowerarm', 'hand')) for o in OSSO]); pb = (WB * br).sum(1); tr = pb < .5; T = cKDTree(CX[tr]); Cn, Cx = CN[tr], CX[tr]; X = V.copy(); man = np.zeros(n, bool); MG = []
    for sg, R in inf['M'].items():
        up, lo = J['upperarm_l'] * [sg, 1, 1], J['lowerarm_l'] * [sg, 1, 1]; d = (lo - up) / np.linalg.norm(lo - up); ids = np.unique(R[1:]); man[ids] = True; B_ = CX[(pb > .6) & (CX[:, 0] * sg > 0)] - up; s = B_ @ d; w = B_ - s[:, None] * d; k = (s > .02) & (s < .30); MG.append((ids, up, d, s[k], w[k]))
    for k in range(IT):
        m = A @ X / g[:, None]; mb = Ab @ X / gb[:, None]; X = np.where(bd[:, None], X + .25 * (mb - X), X + .30 * (m - X)); 
        if k % 2 == 0: X = X + .35 * (V - X) * (.35 if k < IT - 20 else .15)
        d, i = T.query(X, 4); nn = Cn[i].mean(1); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; h = ((X - Cx[i].mean(1)) * nn).sum(1); X = X + np.where((h < folga) & (d[:, 0] < .09) & ~man, folga - h, 0)[:, None] * nn
        for ids, up, d_, sb, wb in MG:
            p = X[ids] - up; s = p @ d_; w = p - s[:, None] * d_; ra = np.linalg.norm(w, axis=1) + 1e-9; u_ = w / ra[:, None]; al = np.array([np.where(np.abs(sb - a_) < .025, wb @ b_, 0).max() for a_, b_ in zip(np.clip(s, .03, .28), u_)]) + folga; X[ids] += (np.maximum(al - ra, 0)[:, None] * u_)
    return X, L
def medidas(q, reg, inf):      # molde plano, em metros: o canto de cada quadrado no papel
    esp = {}; PT = 1.18 / (2 * NC); hv = (YA - inf['yb']) / NT; D = {}
    def painel(r, c, de):
        w = r / NP; s = c / NC * 2 - 1; ni = (NC - NG) // 2; x0 = s * .295; k = c / ni if c <= ni else (NC - c) / ni if c >= NC - ni else None
        if k is not None: x1 = (.250 + (.098 - .250) * k) * np.sign(s); y1 = .232 + .042 * k
        else: g = (c - ni) / NG * PI; x1 = -.098 * np.cos(g); y1 = .274 - de * np.sin(g) ** .8
        kk = 1 if k is None else k; e = (1 - kk) * ss(0, .45, w) + kk * w; x = x0 * (1 - e) + x1 * (1 - .1 * (1 - w) * (1 - kk)) * e; return np.array([x, y1 * w])
    def canto(n, r, c):
        if n == 'tubo': cc = c % (2 * NC) if c < 2 * NC else c; fr = ss(0, .35, cc / NC) * ss(1, .65, cc / NC) if cc <= NC else 0.; return np.array([c * PT, r * hv + .025 * fr * ss(0, 1, r / NT) - .025 * fr])      # 2,5 cm a mais na frente: é a barriga de quem senta
        if n in 'ft': return painel(r, c if n == 'f' else NC - c, .098 if n == 'f' else .022) * [1 if n == 'f' else -1, 1]
        m = 2 * NP; i = c % m; vol = (.50, .38); L = vol[0] + (vol[1] - vol[0]) * r / NM; comp = .125 + .055 * (1 - np.cos(2 * PI * i / m)) / 2; return np.array([L * c / m, comp * r / (NM - 1) if r < NM else comp + .020])      # a última fileira é a bainha, 2 cm certos
    P2 = np.zeros((len(q), 4, 2))
    for f, (n, r, c) in enumerate(reg):
        for k, (a, b) in enumerate(((0, 0), (0, 1), (1, 1), (1, 0))): P2[f, k] = canto(n, r + a, c + b)
    return P2
def ajusta(X, q, P2, inf, IT=900, folga=.007):
    ps, ls = [], []
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)): ps.append(q[:, [a, b]]); ls.append(np.linalg.norm(P2[:, a] - P2[:, b], axis=1))
    E = np.concatenate(ps); L0 = np.concatenate(ls); ch = np.sort(E, 1); u, iv = np.unique(ch, axis=0, return_inverse=True); iv = iv.ravel(); l0 = np.bincount(iv, L0) / np.bincount(iv); dg = np.bincount(iv, np.r_[np.zeros(4 * len(q)), np.ones(2 * len(q))]) > 0; n = len(X); es = u[~dg]; A = sp.coo_matrix((np.ones(2 * len(es)), (np.r_[es[:, 0], es[:, 1]], np.r_[es[:, 1], es[:, 0]])), (n, n)).tocsr(); g = np.asarray(A.sum(1)).ravel(); LB, _ = bordas(q); bd = np.zeros(n, bool); [bd.__setitem__(l, True) for l in LB]
    br = np.array([any(z in o for z in ('upperarm', 'lowerarm', 'hand')) for o in OSSO]); pb = (WB * br).sum(1); up = CX[:, 1] > .6; arm = np.zeros(n, bool); [arm.__setitem__(np.unique(R[2:]), True) for R in inf['M'].values()]; cava = np.zeros(n, bool); [cava.__setitem__(np.unique(R[:2]), True) for R in inf['M'].values()]; cav2 = np.zeros(n, bool); [cav2.__setitem__(p[4:, [0, 1, 2, -1, -2, -3]].ravel(), True) for p in inf['pan'].values()]
    TT = [(arm, up & (pb > .45)), (~arm & ~cava & ~cav2, up & (pb < .45)), (cava | cav2, up)]; TT = [(np.flatnonzero(a), CX[b], CN[b], cKDTree(CX[b])) for a, b in TT]; cnt = np.bincount(u.ravel(), minlength=n)
    for it in range(IT):
        d = X[u[:, 1]] - X[u[:, 0]]; l = np.linalg.norm(d, axis=1) + 1e-9; c = (l - l0) / l * np.where(dg, .5, 1.) * np.where((l < l0) & (it > IT * .9), .5, 1); co = d * (c * .5)[:, None]; X = X + 1.5 * np.stack([np.bincount(u[:, 0], co[:, k], n) - np.bincount(u[:, 1], co[:, k], n) for k in range(3)], -1) / cnt[:, None]
        m = A @ X / g[:, None]; X = np.where(bd[:, None], X, X + (.22 if it < IT * .7 else .08) * (m - X))
        for a, bx, bn, T in TT:
            dd, i = T.query(X[a], 3); nn = bn[i].mean(1); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; h = ((X[a] - bx[i].mean(1)) * nn).sum(1); X[a] += np.where((h < folga) & (dd[:, 0] < .07), folga - h, 0)[:, None] * nn
    d = np.linalg.norm(X[u[:, 1]] - X[u[:, 0]], axis=1) / l0; print('estica p1/50/99', np.percentile(d[~dg], [1, 50, 99]).round(2)); return X, u[~dg], l0[~dg]
if __name__ == '__main__':
    V, q, reg, inf = monta(); X, L = acerta(V, q, inf); P2 = medidas(q, reg, inf); X, _, _ = ajusta(X, q, P2, inf); e = np.linalg.norm(X[q] - X[np.roll(q, -1, 1)], axis=-1); d1 = np.linalg.norm(X[q[:, 0]] - X[q[:, 2]], axis=1); d2 = np.linalg.norm(X[q[:, 1]] - X[q[:, 3]], axis=1); print(len(X), 'vértices', len(q), 'quadrados; bordas', [len(l) for l in L], 'aresta mm p1/50/99', (np.percentile(e, [1, 50, 99]) * 1000).round(1), 'esquadro p1', np.percentile(np.minimum(d1, d2) / np.maximum(d1, d2), 1).round(2)); ci = lambda l: np.linalg.norm(X[l] - X[np.roll(l, 1)], axis=1).sum(); print('voltas em cm', [round(ci(l) * 100, 1) for l in L], 'peito', round(ci(list(inf['T'][NT - 1])) * 100, 1))
    import pickle; pickle.dump((X, q, reg, inf, L, P2), open('/tmp/al/folha.pkl', 'wb')); import bpy; from ver import *; bpy.ops.wm.read_factory_settings(use_empty=True); F = [f for t in q for f in ((t[0], t[1], t[2], t[3]),)]; o = malha('c', X, F, (.5, .5, .52)); o.data.polygons.foreach_set('use_smooth', [False] * len(q)); w = o.modifiers.new('w', 'WIREFRAME'); w.thickness = .0022; w.use_replace = False; malha('p', CX, CP['I'], (.45, .28, .19)); S = estudio(800, 900, 10); [foto(S, p, (0, .1, 1.2), 50, f'/tmp/al/fo_{i}.png') for i, p in enumerate(((.7, -2.0, 1.5), (-.9, 2.1, 1.6)))]; from PIL import Image; Wi = Image.new('RGB', (1600, 900)); [Wi.paste(Image.open(f'/tmp/al/fo_{i}.png').convert('RGB'), (i * 800, 0)) for i in (0, 1)]; Wi.save('/tmp/r/d.jpg', quality=88)
