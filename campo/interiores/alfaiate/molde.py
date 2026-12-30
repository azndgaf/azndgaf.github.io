# Calça reta, denim 13 oz, pelo molde ELE 1. Cada perna é uma folha: u vai do gancho da frente, pela lateral, até o gancho de trás; h é a altura. Dobra desenhada, grossa e com quina.
from corpo import *; from scipy.spatial import ConvexHull; from scipy.interpolate import RegularGridInterpolator as RG, PchipInterpolator as PC; from scipy.ndimage import gaussian_filter, gaussian_filter1d
PI = np.pi; ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)); US = .47      # costura lateral
M_, OSSO, JP, PAI, _ = le(PR + 'corpo-dos-dois/ele_corpo.glb'); CP = M_[0]; DY = np.array([0, 1.6958, 0]); CX = CP['POSITION'].astype(float) + DY; JP = JP + DY; TN, *_ = le(PR + 'roupa-basica/ele_tenis.glb'); TN = TN[0]['POSITION'].astype(float); TN = TN[TN[:, 0] > 0]; BR = np.array([any(q in n for q in ('arm', 'hand', 'clav')) for n in OSSO]); SB = (CP['WEIGHTS_0'] * BR[CP['JOINTS_0']]).sum(1) < .4
HC, HT, HW = .800, .885, 1.030      # gancho, fim da curva do gancho, base do cós
CIRC = PC([0, .06, .25, .50, .62, .72, .80], [.430, .430, .437, .455, .515, .580, .622]); QUA = PC([.80, .86, .92, .98, 1.03, 1.08], [1.075, 1.070, 1.050, .985, .905, .875])
def raio(P, c, th):      # raio do casco convexo visto de c
    h = P[ConvexHull(P).vertices] - c; a = np.arctan2(h[:, 1], h[:, 0]); o = np.argsort(a); h = h[o]; r = np.zeros(len(th)); d = np.stack([np.cos(th), np.sin(th)], -1); p, q = h, np.roll(h, -1, 0)
    for i in range(len(h)): e = q[i] - p[i]; den = d[:, 0] * e[1] - d[:, 1] * e[0]; t = (p[i, 0] * e[1] - p[i, 1] * e[0]) / np.where(abs(den) < 1e-12, 1e-12, den); s = (p[i, 0] * d[:, 1] - p[i, 1] * d[:, 0]) / np.where(abs(den) < 1e-12, 1e-12, den); r = np.where((t > 0) & (s >= -1e-6) & (s <= 1 + 1e-6), np.maximum(r, t), r)
    return r
def fatia(h, lado): k = SB & (abs(CX[:, 1] - h) < .0065) & ((CX[:, 0] > 0) if lado else True); P = CX[k][:, [0, 2]]; return P if lado else np.concatenate([P, P * [-1, 1]])
def reparte(P, k, n):      # reparte por comprimento, com a costura lateral no lugar
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); nf = int(round(US * n)); s = np.concatenate([np.linspace(0, L[k], nf + 1), np.linspace(L[k], L[-1], n - nf + 1)[1:]]); return np.stack([np.interp(s, L, P[:, i]) for i in range(P.shape[1])], -1), L[-1]
NU = 240; ALT = np.concatenate([np.linspace(0, HC, 401), np.linspace(HC, HT, 61)[1:], np.linspace(HT, 1.085, 101)[1:]])
def base():
    hs = np.arange(.12, HC, .02); K = []
    for h in hs: P = fatia(h, 1); K.append([(P[:, 0].min() + P[:, 0].max()) / 2, (P[:, 1].min() + P[:, 1].max()) / 2, np.ptp(P[:, 0]) / 2, np.ptp(P[:, 1]) / 2])
    K = np.array(K); cx = np.poly1d(np.polyfit(hs, K[:, 0], 2)); cz = np.poly1d(np.polyfit(hs, K[:, 1], 2)); th = PI - 2 * PI * np.linspace(0, 1, 721); S = np.zeros((len(ALT), NU + 1, 3)); Cc = np.zeros(len(ALT)); RB = {}
    XO = None
    def perna(h):
        q = max(h, .10); f = ss(.30, .02, h); c = np.array([cx(q) + .004 * ss(.3, .7, q) * 0 - .003, cz(q) - .006 * ss(.75, .2, h) + .012 * f]); a = 1 + .05 * ss(.45, .75, h) - .15 * f; b = 1 / a; al_ = ss(.60, .79, h); n = 2.25; r = (abs(np.cos(th) / a) ** n + abs(np.sin(th) / b) ** n) ** (-1 / n); per = lambda R: np.linalg.norm(np.diff(np.stack([R * np.cos(th), R * np.sin(th)], -1), axis=0), axis=1).sum(); r = r * CIRC(h) / per(r)
        if al_ > 0:      # em cima, a coxa vai do meio do corpo até a lateral do quadril, sem calombo
            xo = XO + .0015; ax = (xo - .003) / 2 * al_ + r[360] * (1 - al_); c = np.array([c[0] * (1 - al_) + (xo - ax) * al_, c[1]]); lo, hi = .05, .16
            for _ in range(30): bz = (lo + hi) / 2; rt = (abs(np.cos(th) / ax) ** n + abs(np.sin(th) / bz) ** n) ** (-1 / n); lo, hi = (bz, hi) if per(rt) < CIRC(h) else (lo, bz)
            r = rt
        Q_ = [fatia(h, 1)] if h > .10 else []; tq = TN[(TN[:, 1] > h - .004) & (TN[:, 1] < h + .012) & (TN[:, 2] < (9 if h > .060 else -.080))][:, [0, 2]]; Q_ += [tq] if len(tq) > 8 else []
        if Q_: rb = raio(np.concatenate(Q_), c, th) + .0035 + .0105 * ss(.24, .17, h) + .017 * ss(.175, .115, h); k = .004; r = np.logaddexp(r / k, rb / k) * k; r = gaussian_filter1d(r, 6, mode='wrap')
        return c + np.stack([r * np.cos(th), r * np.sin(th)], -1)
    def quadril(h):
        P = fatia(h, 0); c = np.array([0, (P[:, 1].min() + P[:, 1].max()) / 2]); t2 = PI / 2 - PI * np.linspace(0, 1, 721); r = raio(P, c, t2); r = gaussian_filter1d(r, 14, mode='nearest'); q = c + np.stack([r * np.cos(t2), r * np.sin(t2)], -1); L = 2 * np.linalg.norm(np.diff(q, axis=0), axis=1).sum(); d = np.clip((QUA(h) - L) / 2 / PI, .003, .03); r = r + d; q = c + np.stack([r * np.cos(t2), r * np.sin(t2)], -1); q[0, 0] = q[-1, 0] = 0; return q
    XO = quadril(HT)[:, 0].max(); pc = perna(HC)
    for i, h in enumerate(ALT):
        if h <= HC: q = perna(h); k = 360; y = np.full(721, h)
        else:
            q = quadril(h); y = np.full(721, h)
            if h < HT: t = (HT - h) / (HT - HC); w = 1 - np.sqrt(np.clip(1 - t ** 2, 0, 1)); s = np.linspace(0, 1, 721); pe = np.exp(-(np.minimum(s, 1 - s) / .10) ** 1.5); w2 = w * pe + ss(0, 1, t) * (1 - pe); q = q * (1 - w2[:, None]) + pc * w2[:, None]
            k = int(np.argmax(q[:, 0]))
        q, L = reparte(np.c_[q, y], k, NU); S[i] = q[:, [0, 2, 1]]; Cc[i] = L
    S = np.stack([gaussian_filter1d(S[..., k], 5, axis=0, mode='nearest') for k in range(3)], -1); S[:, 0, 0] *= np.where(ALT > HC + .01, 0, 1); S[:, -1, 0] *= np.where(ALT > HC + .01, 0, 1); return S, gaussian_filter1d(Cc, 4)
S0, CC = base(); ug = np.linspace(0, US, int(round(US * NU)) + 1); ug = np.concatenate([ug, np.linspace(US, 1, NU - len(ug) + 2)[1:]]); fS = RG((ALT, ug), S0, bounds_error=False, fill_value=None); circ_ = lambda h: np.interp(h, ALT, CC)
# ------------------------------------------------ dobras. Caminho em (u, h); larg e alt em metros; quina = quanto a crista é viva
def risca(u, h, C, pts, larg):      # distância com sinal até o caminho, e quanto se andou nele
    P = np.array(pts, float); t = np.linspace(0, 1, 56); k = np.linspace(0, 1, len(P)); f = PC if len(P) > 2 else (lambda a, b: lambda x: np.interp(x, a, b)); uu, hh = f(k, P[:, 0])(t), f(k, P[:, 1])(t); D = np.full(u.shape, 9.); Sg = np.zeros(u.shape); Pr = np.zeros(u.shape)
    for i in range(len(t) - 1):
        ax, ay, bx, by = uu[i], hh[i], uu[i + 1], hh[i + 1]; du = u - ax; cm = C; ex, ey = (bx - ax) * cm, by - ay; px, py = du * cm, h - ay; l2 = ex * ex + ey * ey + 1e-12; q = np.clip((px * ex + py * ey) / l2, 0, 1); dx, dy = px - q * ex, py - q * ey; d = np.hypot(dx, dy); m = d < D; D = np.where(m, d, D); Sg = np.where(m, np.sign(ex * py - ey * px), Sg); Pr = np.where(m, (i + q) / (len(t) - 1), Pr)
    return D * Sg, Pr
GAN = {}      # ganho por tipo de dobra: a forma sentada mexe aqui
def dobras(lado):      # lista: (pontos, largura, altura, vale) ; vale>0 afunda do lado de baixo
    g = np.random.default_rng(10 + lado); j = lambda a: g.normal(0, a * 1.8); L = []
    for k, (h0, h1, u1, a) in enumerate(((.858, .925, .36, 2.6), (.848, .893, .40, 3.4), (.838, .858, .42, 3.0), (.826, .822, .40, 2.4), (.872, .955, .30, 1.8))): L.append(([(.045 + j(.008), h0 + j(.003)), (.16, h0 + (h1 - h0) * .35 + j(.004)), (u1 + j(.02), h1 + j(.005))], .0075, a * .00125 * g.uniform(.7, 1.25), .7, 'bigode'))      # bigode: do gancho para fora
    L += [([(.02, .772), (.12, .742 + j(.006)), (.27, .690 + j(.01))], .013, .0050, .6, 'puxa'), ([(.015, .735), (.10, .700), (.20, .640 + j(.01))], .014, .0036, .5, 'puxa')]      # puxão do gancho para a coxa
    L += [([(.985, .768), (.86, .752 + j(.006)), (.66, .768 + j(.006))], .012, .0062, .8, 'nadega'), ([(.99, .738), (.87, .716), (.70, .722 + j(.008))], .012, .0050, .8, 'nadega'), ([(.985, .700), (.88, .676), (.78, .672)], .012, .0030, .6, 'nadega')]
    for k, (a, b, c_, al) in enumerate(((.565, .548, .572, 4.2), (.538, .522, .541, 5.6), (.512, .500, .508, 6.0), (.486, .478, .478, 4.8), (.462, .452, .446, 3.0))): L.append(([(.93 + j(.012), a + j(.003)), (.76 + j(.01), b + j(.003)), (.575 + j(.015), c_ + j(.004))], .0095, al * .001, .9, 'favo'))      # atrás do joelho
    L += [([(.90, .568), (.80, .543), (.70, .520)], .007, .0030, .6, 'favo'), ([(.62, .560), (.70, .536), (.79, .508)], .007, .0032, .6, 'favo'), ([(.86, .510), (.76, .486), (.66, .470)], .007, .0026, .6, 'favo')]
    L += [([(.015, .520), (.09, .553 + j(.006)), (.20, .600 + j(.01))], .010, .0034, .6, 'joelho'), ([(.02, .492), (.10, .508), (.19, .520)], .010, .0028, .6, 'joelho'), ([(.46, .500), (.38, .515), (.30, .540)], .009, .0024, .5, 'joelho'), ([(.44, .462), (.33, .440 + j(.006)), (.20, .432)], .011, .0030, .6, 'joelho')]
    L += [([(.52, .40), (.42, .33 + j(.01)), (.30, .27)], .013, .0036, .5, 'canela'), ([(.96, .36), (.86, .30), (.74, .25 + j(.01))], .013, .0040, .5, 'canela')]
    q = 1 if lado else -1      # a quebra no tênis: três foles grossos, nenhum dá a volta inteira
    L += [([(-.06, .176 + .006 * q), (.12, .150), (.26, .138), (.42, .152), (.58, .182 - .008 * q)], .0115, .0165, 1.0, 'quebra'), ([(.02, .120), (.16, .101), (.29, .094 + .004 * q), (.44, .106), (.54, .122)], .0105, .0175, 1.0, 'quebra'), ([(.50, .142 + .006 * q), (.64, .118), (.78, .112), (.93, .128), (1.05, .146)], .0110, .0150, 1.0, 'quebra'), ([(.08, .066), (.22, .056), (.36, .060)], .0085, .0075, .8, 'quebra'), ([(.55, .218), (.70, .196), (.86, .206)], .0115, .0090, .9, 'quebra')]
    return L
def fole(d, w, viva=1.18, vale=.7): return np.exp(-(np.abs(d) / w) ** viva) - vale * .62 * np.exp(-((d + 1.75 * w) / (1.0 * w)) ** 2)      # crista viva em cima, vale redondo embaixo
def desloca(u, h, lado, so=None):      # deslocamento grosso (vai na malha e na normal) e a marca da crista (vai na cor)
    C = circ_(h); D = np.zeros(u.shape); K = {}
    for pts, w, a, v, tp in dobras(lado):
        P = np.array(pts); m = (h > P[:, 1].min() - 6 * w) & (h < P[:, 1].max() + 6 * w); kk = K.setdefault(tp, np.zeros(u.shape))
        if not m.any(): continue
        for du in ((0, 1, -1) if P[:, 0].min() < .1 and P[:, 0].max() > .5 or P[:, 0].min() < 0 or P[:, 0].max() > 1 else (0,)):
            d, pr = risca(u[m] + du, h[m], C[m], pts, w); d = -d if P[0, 0] > P[-1, 0] else d; pon = np.sin(PI * np.clip(pr, .02, .98)) ** .55; pon = pon * ss(1.0, .93, np.clip(np.abs(pr - .5) * 2, 0, 1)); D[m] += a * GAN.get(tp, 1.) * pon * fole(d, w, vale=v); kk[m] = np.maximum(kk[m], pon * np.exp(-(np.abs(d) / (w * .42)) ** 1.3))
    bag = np.exp(-((h - .512) / .060) ** 2) * np.exp(-((u - .235) / .13) ** 2); D += .0085 * GAN.get('fundo', 1.) * bag      # joelho que ficou fundo
    fr = ss(HC - .01, HC + .03, h); bor = np.minimum(u, 1 - u); D *= 1 - fr * np.exp(-(bor / .02) ** 2); D *= ss(1.045, 1.0, h); lim = -.0065 - .03 * ss(.17, .26, h); D = np.where(h < .26, lim + np.logaddexp(0, (D - lim) / .0015) * .0015, D); return D, K
def barra(u): return .028 + .047 * np.exp(-((u - .24) / .16) ** 2) - .012 * np.exp(-((u - .74) / .20) ** 2)      # sobe no peito do pé, encosta atrás
def ponto(u, h, lado, D=None):      # superfície final, com x para dentro ou fora conforme o lado
    e = .0012; f = lambda a, b: fS(np.stack([b, a], -1)); P = f(u, h); du = f(np.clip(u + e, 0, 1), h) - f(np.clip(u - e, 0, 1), h); dh = f(u, h + .002) - f(u, h - .002); n = np.cross(dh, du); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-12
    if D is None: D = desloca(u, h, lado)[0]
    P = P + n * D[..., None]; P = P * ([1, 1, 1] if lado else [-1, 1, 1]); return P, n
LIN = np.concatenate([np.linspace(0, .215, 30), np.linspace(.215, .42, 12)[1:], np.linspace(.42, .60, 17)[1:], np.linspace(.60, .795, 11)[1:], np.linspace(.795, HT, 9)[1:], np.linspace(HT, HW + .004, 10)[1:]])
topo = lambda u: 1.020 + .026 * ss(.15, .95, u)      # o cós sobe para trás
