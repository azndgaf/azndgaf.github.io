# Da grade fina do pano para a malha do jogo: grade menor, normal assada, pesos dos ossos, forma "espremido", máscaras. Tudo em Z para cima, metros.
import numpy as np, math, json
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.spatial import cKDTree
from PIL import Image
from pano import TIPOS
from fisica import ossos
GRADE = {'mercado': (72, 60), 'saco30': (96, 72), 'saco100': (112, 88), 'rasgado': (96, 72)}
nrm = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)
def ruga(n=512, sem=3):
    rng = np.random.default_rng(sem); g = (np.stack(np.meshgrid(np.arange(n), np.arange(n), indexing='xy'), -1) + .5) / n; T = np.zeros((n, n, 2)); H = np.zeros((n, n))
    for q, a in ((26, .34), (90, .26), (330, .16)):
        p = rng.random((q, 2)); g2 = g + .02 * np.stack([np.sin(2 * math.pi * (g[..., 1] * 2 + rng.random())), np.sin(2 * math.pi * (g[..., 0] * 2 + rng.random()))], -1); _, i = cKDTree(p, boxsize=1).query(g2 % 1); t = rng.normal(0, a, (q, 2))[i]; T += np.stack([gaussian_filter(t[..., k], 1.6, mode='wrap') for k in (0, 1)], -1)
    return nrm(np.concatenate([T, np.ones((n, n, 1))], -1))
def salva_n(N, p): Image.fromarray(np.uint8(np.clip(N * .5 + .5, 0, 1) * 255 + .5)).save(p)
def pega(A, u, v):  # A[NV,NU,c], u em voltas, v de 0 a 1
    NV, NU = A.shape[:2]; cc = [v * (NV - 1), (u % 1) * NU]; B = np.concatenate([A, A[:, :2]], 1); return np.stack([map_coordinates(B[..., k].astype('f8'), cc, order=1, mode='nearest') for k in range(A.shape[2])], -1)
def normais(X):
    du = np.roll(X, -1, 1) - np.roll(X, 1, 1); dv = np.gradient(X, axis=0); return nrm(np.cross(du, dv)), nrm(du)
def normais_malha(X, ci):  # como o motor faz: média das faces
    N = np.zeros_like(X); a, b, c, d = X[:-1], np.roll(X, -1, 1)[:-1], np.roll(X, -1, 1)[1:], X[1:]; f = np.cross(c - a, d - b); N[:-1] += f; N[1:] += f; N[:-1] += np.roll(f, 1, 1); N[1:] += np.roll(f, 1, 1); return nrm(N)
def monta(nome, D):
    X = D['X'].astype('f8'); NV, NU, _ = X.shape; nu, nv = GRADE[nome]; jn = int(D['jn']); vj = jn / (NV - 1)
    cv = np.unique(np.concatenate([np.linspace(0, vj, int(nv * .74)), np.linspace(vj, 1, nv - int(nv * .74) + 1)])); nv = len(cv); U = np.arange(nu) / nu
    Xs = np.stack([gaussian_filter(X[..., k], (1.1, 1.1), mode=('nearest', 'wrap')) for k in range(3)], -1); uu, vv = np.meshgrid(U, cv); L = pega(Xs, uu, vv)
    if nome == 'rasgado': pass
    N0 = normais_malha(L, None); T0 = nrm(np.roll(L, -1, 1) - np.roll(L, 1, 1))
    # normal assada
    n = 1024; tu, tv = np.meshgrid((np.arange(n) + .5) / n, 1 - (np.arange(n) + .5) / n); Nh = normais(X)[0]; Hn = nrm(pega(Nh, tu, tv)); jj = np.interp(tv, cv, np.arange(nv)) / (nv - 1); Nl = nrm(pega(N0, tu, jj)); Tl = pega(T0, tu, jj); Tl = nrm(Tl - Nl * (Tl * Nl).sum(-1, keepdims=True)); Bl = np.cross(Nl, Tl)
    M = np.stack([(Hn * Tl).sum(-1), (Hn * Bl).sum(-1), (Hn * Nl).sum(-1)], -1); M[..., 2] = np.maximum(M[..., 2], .25); M = nrm(np.stack([gaussian_filter(M[..., k], .7) for k in range(3)], -1))
    # pesos: o miolo e o que estiver perto, em volta da bola de cada osso
    nom, P, r, m = ossos(nome); V = L.reshape(-1, 3); d = np.linalg.norm(V[:, None] - P[None], axis=-1) / r[None]; w = np.exp(-(d / .85) ** 2 * 1.1); w[:, 0] *= .8; zno = P[-1, 2]; acima = 1 / (1 + np.exp(-(cv - vj + .035) / .012)); acima = np.repeat(acima, nu); w[:, -1] = 0; w = w / w.sum(1, keepdims=True); o = np.argsort(-w, 1)[:, 3:]; np.put_along_axis(w, o, 0, 1); w /= w.sum(1, keepdims=True); w *= (1 - acima)[:, None]; w[:, -1] = acima
    ce = w @ P; E = V + (np.array([.45, .45, -.72]) * (V - ce))
    # vértices de sobra: tampa do fundo, laço do nó
    F = [(j * nu + i, j * nu + (i + 1) % nu, (j + 1) * nu + (i + 1) % nu, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu)]; uvf = [((i / nu, cv[j]), ((i + 1) / nu, cv[j]), ((i + 1) / nu, cv[j + 1]), (i / nu, cv[j + 1])) for j in range(nv - 1) for i in range(nu)]
    viva = D['viva']
    if not viva.all():
        dil = np.array(viva, 'f8')[..., None]; k = [q for q in range(len(F)) if pega(dil, np.array([(q % nu + a) / nu for a in (.1, .5, .9) for b in range(3)]), np.array([cv[q // nu] + (cv[q // nu + 1] - cv[q // nu]) * b for a in range(3) for b in (.1, .5, .9)])).max() > .02]; F = [F[q] for q in k]; uvf = [uvf[q] for q in k]
    c = len(V); V = np.vstack([V, V[:nu].mean(0)]); w = np.vstack([w, w[0]]); E = np.vstack([E, E[:nu].mean(0)])
    for i in range(nu): F.append((c, (i + 1) % nu, i)); uvf.append(((i / nu, 0), ((i + 1) / nu, cv[0]), (i / nu, cv[0])))
    anel = pega(X, np.linspace(0, 1, 28, endpoint=False), np.full(28, vj)); ctr = anel.mean(0); rn = np.linalg.norm(anel - ctr, axis=1).max(); ns, nc = 60, 10; e = .0050 if nome != 'mercado' else .0036; b0 = len(V); lv = []
    for a in range(ns):
        t = a / ns * 2 * math.pi; rr = rn + e * .5 + .0015 * math.sin(3 * t + 1); z = .006 * math.sin(t + .7) + .0035 * math.sin(2 * t); gordo = 1 + 1.1 * math.exp(-((t - 4.4) / .42) ** 2)
        for q in range(nc): s = q / nc * 2 * math.pi + .9 * math.sin(t); k = 1 + .16 * math.sin(3 * s + 5 * t); lv.append(ctr + np.array([math.cos(t), math.sin(t), 0]) * (rr + e * .75 * gordo * k * math.cos(s)) + np.array([0, 0, z + e * 1.5 * gordo * k * math.sin(s)]))
    V = np.vstack([V, lv]); E = np.vstack([E, np.array(lv)]); wl = np.zeros((len(lv), w.shape[1])); wl[:, -1] = 1; w = np.vstack([w, wl])
    for a in range(ns):
        for q in range(nc): F.append(tuple(b0 + x for x in (a * nc + q, ((a + 1) % ns) * nc + q, ((a + 1) % ns) * nc + (q + 1) % nc, a * nc + (q + 1) % nc))); uvf.append(tuple((x / ns, vj - .02 + .035 * y / nc) for x, y in ((a, q), (a + 1, q), (a + 1, q + 1), (a, q + 1))))
    # cor de vértice: R = quanto o pano simulado pode sair do lugar (0 a 1), G = oclusão
    ql = np.concatenate([np.repeat(np.clip((cv - vj) / (1 - vj), 0, 1) ** 1.2, nu), [0], np.zeros(len(lv))]); fo = np.linalg.norm(V - w @ P, axis=1); oc = np.clip(V[:, 2] / .05, .35, 1)
    # máscara do rasgo no bojo e furo do já rasgado
    J, I = tv, tu; rng = np.random.default_rng(2); de = np.interp(tv[:, 0], np.linspace(0, 1, 90), rng.normal(0, 1, 90)); t = (J - .67) / .13; lar = abs(I - .80 - .012 * np.sin(J * 34) - .005 * de[:, None]) / (.055 * np.clip(1 - t * t, 0, 1) ** .8 + 1e-4); rasgo = np.clip(1 - lar, 0, 1) * (abs(t) < 1)
    al = np.clip((pega(np.array(viva, 'f8')[..., None], tu, tv)[..., 0] - .45) * 12 + .5, 0, 1)
    pe = np.clip(1 - tv / .30, 0, 1); suj = np.clip(gaussian_filter(rng.random((n, n)), 9, mode='wrap') * 14 - 6.6, 0, 1) * (.35 + .65 * pe)
    mask = np.uint8(np.stack([np.clip(suj, 0, 1), rasgo ** .5, al], -1) * 255)
    return dict(V=V, F=F, uv=uvf, w=w, E=E, N=M, mask=mask, R=ql, G=oc, ossos=nom, P=P, r=r, m=m)
def pele(G, saco):  # malha no lugar, com os ossos da simulação
    a = saco.a; V = G['V'] + a * (G['E'] - G['V']); return np.einsum('ni,nij->nj', G['w'], np.einsum('nj,kj->nkj', np.ones((len(V), 3)), saco.x) + ((V[:, None] - G['P'][None]) @ saco.R.T))
