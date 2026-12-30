# Da folha simulada à camiseta vestida: bainha virada, gola canelada, mapa do molde, pesos, GLB. python3 veste.py [semtex]
from cai import *; from suave import nivel, cantos; from malha_tex import ruido, normal, png, grava, lin, COR; from scipy.interpolate import CubicSpline; from PIL import Image, ImageDraw; from scipy import ndimage as nd
AL = '/tmp/al/'; Z = np.load(AL + 'caida.npz'); X0, q, reg, inf, L, P2 = pickle.load(open(AL + 'folha.pkl', 'rb')); XP, XS = Z['X'], Z['S']; M1, Q1, DO = nivel(len(XP), q); C1 = cantos(P2); nome = np.array([r[0] for r in reg]); lin_ = np.array([r[1] for r in reg]); col = np.array([r[2] for r in reg]); HT = .519; ni = (NC - NG) // 2; T1 = 1.18; ATL = 1.2; N4 = 4096
HV = (YA - inf['yb']) / NT * NT; tub, man = nome == 'tubo', (nome == 'md') | (nome == 'me')
def atlas(C, dono): o = np.zeros((len(C), 1, 2)); n = nome[dono]; o[n == 'f'] = (.295, HV); o[n == 't'] = (.885, HV); o[n == 'me'] = (.0, HV + .31); o[n == 'md'] = (.56, HV + .31); return C + o + [.01, .032]
A1 = atlas(C1, DO); bain = (tub & (lin_ == 0)) | (man & (lin_ == NM - 1)); b1 = bain[DO]; k1 = np.tile(np.arange(4), len(q))
fr = np.array([[[0, 0], [.5, 0], [.5, .5], [0, .5]], [[1, 0], [1, .5], [.5, .5], [.5, 0]], [[1, 1], [.5, 1], [.5, .5], [1, .5]], [[0, 1], [0, .5], [.5, .5], [.5, 1]]])[k1]      # onde o canto fica no quadrado de origem (coluna, linha)
fx = fr[..., 0]; fy = fr[..., 1]; tb = tub[DO][:, None]; dist = np.where(tb, fy, 1 - fy) * .0228; volt = np.where(tb, (col[DO][:, None] + fx) / (2 * NC) * 12, (col[DO][:, None] + fx) / (2 * NP) * 4)
def norm(P, F): F = np.asarray(F); n = np.zeros_like(P); a = P[F]; m = F.shape[1]; fn = np.cross(a[:, 2] - a[:, 0], a[:, 3 if m == 4 else 1] - a[:, 1 if m == 4 else 0]) * (1 if m == 4 else -1); [np.add.at(n, F[:, k], fn) for k in range(m)]; return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
def laco(l1): return l1
LB, _ = bordas(Q1); LB = sorted(LB, key=len); gola_l = min(LB, key=lambda l: -(M1 @ XP)[l][:, 1].mean()); bar_l = [l for l in LB if l is not gola_l]
adj = {}; [adj.setdefault(int(v), []).append(f) for f, t in enumerate(Q1) for v in t]
def sobe(l):      # do vértice da beira para os dois de cima, na coluna
    s = set(l); r = []
    for cam in range(2):
        a = l if cam == 0 else r[-1]; ant = s if cam == 0 else set(r[-2] if cam > 1 else l) | set(a); o = []
        for v in a: viz = [int(t[(list(t).index(v) + d) % 4]) for f in adj[v] for t in [Q1[f]] for d in (1, 3)]; o.append(next(u for u in viz if u not in ant and viz.count(u) == 2))
        r.append(o)
    return r
SB_ = [sobe(l) for l in bar_l]
def monta_(Xs, G):      # todas as peças para uma pose; topologia sempre igual
    Y = M1 @ Xs; N = norm(Y, Q1); s = 1.
    bw = leva(CX, WB, G); nb_ = normais(bw, CP['I']); T = cKDTree(bw); d, i = T.query(Y, 1); s = np.sign(((Y - bw[i]) * N).sum()); N = N * s; pc = []
    Y = Y + np.maximum(.0035 - ((Y - bw[i]) * nb_[i]).sum(1), 0)[:, None] * nb_[i] * (d < .02)[:, None]; pc.append(('pano', Y, N))
    for l, (r1, r2) in zip(bar_l, SB_):      # bainha por dentro
        e, a, b = Y[l], Y[r1], Y[r2]; ne, na, nb = N[l], N[r1], N[r2]; dn = e - a; dn /= np.linalg.norm(dn, axis=1, keepdims=True); t = (.0138 - .0114) / .0114; m = a * (1 - t) + b * t; nm = na * (1 - t) + nb * t
        R = [e, e - ne * .0006 + dn * .0006, e - ne * .0015 + dn * .0001, a - na * .0016, m - nm * .0016, m - nm * .0016, b - nb * .0012, b - nb * .0004]; NN = [ne * .75 + dn * .65, dn, dn * .5 - ne * .85, -na, -nm, -nm, -nb, -nb + dn * -.8]; NN = [n / np.linalg.norm(n, axis=1, keepdims=True) for n in NN]; R = [np.r_[r, r[:1]] for r in R]; NN = [np.r_[r, r[:1]] for r in NN]; pc.append(('bainha', np.concatenate(R), np.concatenate(NN)))
    l = gola_l; e = Y[l]; m = len(l); tg = np.roll(e, -1, 0) - np.roll(e, 1, 0); dn = np.array([Y[Q1[adj[v]]].mean((0, 1)) for v in l]); t = np.cross(N[l], tg); t *= np.sign(((e - dn) * t).sum(1))[:, None]; t /= np.linalg.norm(t, axis=1, keepdims=True); t = t + [0, .45, 0]; f = lambda A, k: sum(np.roll(A, j, 0) for j in range(-k, k + 1)) / (2 * k + 1); t = f(f(t, 2), 2); nn = f(f(N[l], 2), 1); th = np.arange(m + 1) / m; g = np.arange(NGO + 1) / NGO; cs = lambda A: CubicSpline(th, np.r_[A, A[:1]], bc_type='periodic')(g); E, t, nn = cs(e), cs(t), cs(nn); t /= np.linalg.norm(t, axis=1, keepdims=True); nn -= (nn * t).sum(1, keepdims=True) * t; nn /= np.linalg.norm(nn, axis=1, keepdims=True)
    tope = E + t * .0162; d, i = T.query(tope, 3); no = nb_[i].mean(1); h = ((tope - bw[i].mean(1)) * no).sum(1); empur = np.maximum(.0035 - h, 0)[:, None] * no; empur = np.array(sum(np.roll(empur[:-1], j, 0) for j in range(-3, 4)) / 7); empur = np.r_[empur, empur[:1]]; P = np.stack([E + t * a + nn * b + empur * np.clip(a / .0162, 0, 1) for a, b in PG]); dP = np.gradient(P, axis=0); dg = np.gradient(P, axis=1); dg[:, 0] = dg[:, -1] = (dg[:, 0] + dg[:, -1]) / 2; n = np.cross(dP, dg); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-12; n *= np.sign((n[3] * nn).sum()); pc.append(('gola', P.reshape(-1, 3), n.reshape(-1, 3))); return pc
NGO = 120; PG = [(-.0020, .0001), (-.0012, .0008), (.0006, .0008), (.0020, .0016), (.0080, .0019), (.0145, .0016), (.0160, .0008), (.0163, -.0003), (.0155, -.0012), (.0080, -.0013), (-.0010, -.0010), (-.0030, -.0008)]
def grade(a, b): I = np.arange(a * b).reshape(a, b); return np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)
def tri(F): F = np.asarray(F); return np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]])
def junta(Xs, G):      # duas matérias: pano e acabamento; vértice repetido onde o molde tem costura
    pc = monta_(Xs, G); Y, N = pc[0][1], pc[0][2]; out = {}
    for mat in ('pano', 'acab'): out[mat] = [Y[CH[mat][0]], N[CH[mat][0]]]
    P = [out['acab'][0]] + [p for _, p, _ in pc[1:]]; NN = [out['acab'][1]] + [n for *_, n in pc[1:]]; out['acab'] = [np.concatenate(P), np.concatenate(NN)]; return out
CH = {}; UVs = {}; TR = {}; DON = {}
def separa(F, uv, uv2): ch = np.c_[F.ravel(), np.round(uv.reshape(-1, 2) * 1e5), np.round(uv2.reshape(-1, 2) * 1e3)].astype(np.int64); u, ix, iv = np.unique(ch, axis=0, return_index=True, return_inverse=True); return u[:, 0], uv.reshape(-1, 2)[ix], uv2.reshape(-1, 2)[ix], iv.ravel().reshape(-1, 4)
uv0 = A1 / ATL * [1, -1] + [0, 1]; uvk = A1 / .0512 * [1, -1]; v, a, b, F = separa(Q1[~b1], uv0[~b1], uvk[~b1]); CH['pano'] = (v,); UVs['pano'] = [a, b]; TR['pano'] = tri(F)
uvt = np.stack([volt, (.0228 - dist) / .0512], -1); v, a, b, F = separa(Q1[b1], uvt[b1], uv0[b1]); CH['acab'] = (v,); U = [a]; U2 = [b]; FA = [tri(F)]; k = len(v)
for l in bar_l: m = len(l) + 1; n = 12 if len(l) > 60 else 4; g = np.linspace(0, n, m); U.append(np.concatenate([np.c_[g, np.full(m, y / .0512)] for y in (.0228, .0231, .0225, .0190, .0150, .0329, .0242, .0241)])); U2.append(np.tile([[.985, .015]], (8 * m, 1))); FA.append(tri(grade(8, m)) + k); k += 8 * m
g = np.linspace(0, 5, NGO + 1); U.append(np.concatenate([np.c_[g, np.full(NGO + 1, (.0505 - np.clip(a, 0, .0163) / .0163 * .0160) / .0512)] for a, _ in PG])); U2.append(np.tile([[.985, .015]], (len(PG) * (NGO + 1), 1))); FA.append(tri(grade(len(PG), NGO + 1)) + k); UVs['acab'] = [np.concatenate(U), np.concatenate(U2)]; TR['acab'] = np.concatenate(FA)
def vira(o):      # face para o lado da normal
    for m in TR: P, N = o[m]; a = P[TR[m]]; fn = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); s = (fn * N[TR[m]].mean(1)).sum(1) < 0; TR[m][s] = TR[m][s][:, ::-1]
GP, GS = ossos('sentar no carro', 0.), ossos('sentar no carro', 1.); PE = junta(XP, GP); vira(PE); SE_ = junta(XS, GS)
# ---- presos e pesos
om = np.unique(np.r_[inf['pan']['f'][NP, :ni + 1], inf['pan']['f'][NP, NC - ni:], min(L[1:], key=lambda l: -XP[l][:, 1].mean())]); d, _ = cKDTree(XP[om]).query(XP); RS = 1 - ss(0, .03, d); RS[om] = 1
br = np.array([any(z in o for z in ('upperarm', 'lowerarm', 'hand')) for o in OSSO]); pa = np.array([any(z in o for z in ('calf', 'foot', 'ball', 'head')) for o in OSSO]); pb = (WB * br).sum(1); W = np.zeros((len(XP), len(OSSO))); tubo_ = np.zeros(len(XP), bool); tubo_[inf['T'].ravel()] = True; mang = np.zeros(len(XP), bool); [mang.__setitem__(np.unique(R[3:]), True) for R in inf['M'].values()]
for m, ok in ((tubo_, pb < .3), (mang, pb > .3), (~tubo_ & ~mang, pb > -1)): ix = np.flatnonzero(ok); d, i = cKDTree(CX[ix]).query(XP[m], 24); w = 1 / (d + .015) ** 2; w /= w.sum(1, keepdims=True); W[m] = (WB[ix][i] * w[..., None]).sum(1)
W[:, pa] = 0; W /= W.sum(1, keepdims=True); E = np.unique(np.sort(np.concatenate([q[:, [a, (a + 1) % 4]] for a in range(4)]), 1), axis=0); Ad = sp.coo_matrix((np.ones(2 * len(E)), (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), (len(XP),) * 2).tocsr(); Ad = sp.diags(1 / np.asarray(Ad.sum(1)).ravel()) @ Ad
for _ in range(12): W = .5 * W + .5 * (Ad @ W)
T_ = cKDTree(XP); W1, R1_ = {}, {}
for m in TR: d, i = T_.query(PE[m][0], 6); w = 1 / (d + .002) ** 2; w /= w.sum(1, keepdims=True); W1[m] = (W[i] * w[..., None]).sum(1); R1_[m] = (RS[i] * w).sum(1)
def volta_pose(P, W, G): q_ = (P - DY) * 100; A = np.einsum('vb,bij->vij', W, G[:, :3, :3]); return np.linalg.solve(A, (q_ - W @ G[:, :3, 3])[..., None])[..., 0] / 100 + DY
MO = {m: volta_pose(SE_[m][0], W1[m], GS) - PE[m][0] for m in TR}; MS = volta_pose(XS, W, GS) - XP
def mapa():      # molde 4K: costura, amasso, marca da dobra na gaveta, lavagem
    N = N4; mpp = ATL / N; li = {k: Image.new('1', (N, N)) for k in ('cava', 'ombro', 'dentro')}; dr = {k: ImageDraw.Draw(v) for k, v in li.items()}; px = lambda p: [tuple(x) for x in (p * [1, -1] + [0, ATL]) / mpp]; Q_ = atlas(P2, np.arange(len(q)))
    for f in range(len(q)):
        n, r, c = reg[f]; dr['dentro'].polygon(px(Q_[f]), fill=1)
        if n in ('md', 'me') and r == 0: dr['cava'].line(px(Q_[f][[0, 1]]), fill=1)
        if n in 'ft' and c == 0: dr['cava'].line(px(Q_[f][[0, 3]]), fill=1)
        if n in 'ft' and c == NC - 1: dr['cava'].line(px(Q_[f][[1, 2]]), fill=1)
        if n in 'ft' and r == NP - 1 and (c < ni or c >= NC - ni): dr['ombro'].line(px(Q_[f][[3, 2]]), fill=1)
    D = {k: nd.distance_transform_edt(~np.array(v)).astype(np.float32) * mpp for k, v in li.items()}; y, x = np.mgrid[:N, :N].astype(np.float32); Xm = x * mpp - .01; Ym = ATL - y * mpp - .032; h = np.zeros((N, N), np.float32); c = np.ones((N, N), np.float32); r8 = lambda sy, sx, s: np.array(Image.fromarray(ruido(1024, 1024, sy / 4, sx / 4, s).astype(np.float32)).resize((N, N), Image.BICUBIC)); pu = r8(9, 9, 1)
    for k, amp in (('cava', 1.), ('ombro', .8)): d = D[k]; h += amp * (.00045 * ss(0, .0012, d) * ss(.0085, .0050, d) + np.exp(-(d / .006) ** 2) * pu * .00009); c *= 1 - .30 * np.exp(-(d / .0007) ** 2); c *= 1 + .05 * np.exp(-((d - .0035) / .002) ** 2) * (1 + .6 * r8(5, 5, 2))
    am = .35 + .65 * np.exp(-((Ym - .10) / .13) ** 2) + .8 * np.exp(-((Ym - HV) / .10) ** 2) * (np.minimum(np.abs(Xm % .59), .59 - np.abs(Xm % .59)) < .10); am = nd.gaussian_filter(am, 40); rg = lambda a: 1 - np.abs(np.tanh(a * .9)); h += am * (00.00026 * rg(r8(26, 60, 3)) + .00030 * rg(r8(52, 30, 4)) + .00006 * rg(r8(14, 22, 5)))
    corpo_ = Ym < HV + .30; gav = lambda d, s: np.exp(-(d / .0024) ** 2) * ss(-.3, .9, r8(60, 60, s)); g_ = (gav(Xm - .295, 6) + gav(Xm - .885, 7) + gav(Ym - .37, 8) + gav(Ym - .56, 9) * (Xm < 1.18)) * corpo_; h += .00014 * g_; c *= 1 + .018 * g_
    c *= 1 + .020 * r8(200, 200, 10) + .007 * r8(36, 36, 11); bol = r8(2.2, 2.2, 12); lado = np.exp(-((np.abs((Xm % .59) - .295) - .27) / .05) ** 2) * (Ym < HV); c *= 1 + .16 * (bol > 2.9) * lado; h += .00018 * (bol > 2.9) * lado; man_ = ss(.013, .009, np.hypot((Xm - .375) * 1.2, Ym - .205) + .0022 * r8(10, 10, 13)); c *= 1 - .085 * man_ * (.65 + .35 * ss(.004, .010, np.hypot(Xm - .375, Ym - .205)))      # um pingo de café já lavado
    fora = D['dentro'] * 0; C = COR * c[..., None]; grava(C, 'ele_camiseta_cor.jpg', 92); grava(png(normal(nd.gaussian_filter(h, 1.2), mpp, 1.)), 'ele_camiseta_normal.jpg', 93); ao = np.clip(1 - .35 * np.exp(-(D['cava'] / .0012) ** 2) - .3 * np.exp(-(D['ombro'] / .0012) ** 2), .4, 1); ru = .90 - .05 * man_ + .02 * r8(30, 30, 14); Image.fromarray((np.clip(np.stack([ao, ru, 0 * ru], -1), 0, 1) * 255).astype(np.uint8)).resize((2048, 2048)).save(AL + 'ele_camiseta_orm.jpg', quality=90)
if __name__ == '__main__':
    for m in TR: print(m, len(TR[m]), 'triângulos', len(PE[m][0]), 'vértices; memória de sentado, maior passo cm', round(np.abs(MO[m]).max() * 100, 1))
    np.savez(AL + 'camiseta.npz', **{f'{m}_{k}': v for m in TR for k, v in dict(P=PE[m][0], N=PE[m][1], PS=SE_[m][0], NS=SE_[m][1], U=UVs[m][0], U2=UVs[m][1], F=TR[m], W=W1[m], R=R1_[m], M=MO[m]).items()}, banco=Z['banco'], XP=XP, q=q, RS=RS, WS=W, MS=MS); 'semtex' in sys.argv or mapa()
