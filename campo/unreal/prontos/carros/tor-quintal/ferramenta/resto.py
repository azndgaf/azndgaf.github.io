# O resto da cabine: carpete, tapetes sujos, soleira, banco de tras, tampao, teto, retrovisor com a bola de croche.
from pecas import *; from painel import X; import arte, miolo as mi, banco as bc
from miolo import folha, dec
VH = np.load('/tmp/tq/velho.npz')
def velho(n, mats=None, fica=None, liso=50):
    """pega um pedaco da malha antiga, solda e refaz a normal lisa com quina viva"""
    V, F, M, N = [VH[n + '|' + k] for k in 'VFMN']; k = np.ones(len(F), bool) if mats is None else np.isin(N[M], mats); F = F[k]; V = V.astype('f8')
    if fica is not None: F = F[fica(V[F].mean(1))]
    u, i = np.unique(np.round(V, 5), axis=0, return_inverse=True); F = i.reshape(-1)[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; return lisa(u, F, liso)
def lisa(V, F, ang=50):
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; fn = np.cross(b - a, c - a); ar = np.linalg.norm(fn, axis=1, keepdims=True) + 1e-14; fu = fn / ar; from collections import defaultdict; inc = defaultdict(list)
    for t, f in enumerate(F): [inc[v].append(t) for v in f]
    Vo, No, Fo = [], [], []; cache = {}; co = np.cos(np.radians(ang))
    for t, f in enumerate(F):
        g = []
        for v in f:
            L = inc[v]; m = [s for s in L if fu[s] @ fu[t] > co]; n = fn[m].sum(0); n = n / (np.linalg.norm(n) + 1e-14); k = (v, *np.round(n, 3))
            if k not in cache: cache[k] = len(Vo); Vo.append(V[v]); No.append(n)
            g.append(cache[k])
        Fo.append(g)
    return np.array(Vo, 'f4'), np.array(Fo, 'i4'), np.array(No, 'f4')
def piso_h(x, y):
    ax = np.abs(x); h = .214 + .36 * sg(-.80, -.985, y) ** 1.3 + .050 * sg(.115, .085, ax); h = np.maximum(h, .60 * sg(-.945, -.985, y)); h = smax(h, .214 + .165 * sg(.665, .715, ax), .03); r = L_(y + 1.232, 0 * y); arco = .288 + np.sqrt(np.maximum(.385 ** 2 - (y + 1.232) ** 2, 0)); h = np.where((ax > .52) & (r < .385), np.maximum(h, .214 + (arco - .214) * sg(.52, .58, ax)), h); return np.maximum(h, .214 + .105 * sg(.50, .54, y))
def caixa_roda(x, y, z, r=.338): return E_(L_(y - 1.232, z - .288) - r, .612 - np.abs(x))   # vao da roda de tras, com folga da mola
def piso(p): x, y, z = X(p); return smin((z - piso_h(x, y)) * .55, caixa_roda(x, y, z, .342), .01)
TP = (.345, -.545)
def tapete(p):
    x, y, z = X(p); u, v = x - TP[0], y - TP[1]; o = oct2(u - .015 * sg(0, -.2, v), v, .205 + .012 * sg(.1, -.2, v), .235, .085, .012); f = z - piso_h(x, y) - .0008; borda = .0085 * np.exp(-((o + .010) / .0065) ** 2); nerv = .0026 * sg(.35, .55, np.abs(((u / .017) % 1) - .5) * 2) * sg(-.022, -.028, o); k = oct2(u - .02, v - .085, .088, .072, .040, .004); nerv = np.where(k < .0, .0030 * (np.maximum(np.abs(((u + v) / .015) % 1 - .5), np.abs(((u - v) / .015) % 1 - .5)) < .34) * (k < -.006) + .0035 * (k > -.004), nerv)
    return rmax(o, np.maximum(f - .0036 - borda - nerv, -f), .0012) * .8
CALC = (.268, -.455)
def furo_calcanhar(x, y): from ruido import fbm; q = np.stack([x, y, 0 * x], -1).reshape(-1, 3).astype('f4'); n = fbm(q, .012, 501, 4).reshape(np.shape(x)); return L_((x - CALC[0]) / .030, (y - CALC[1]) / .021) + .13 * n   # onde o calcanhar do acelerador mora
def tapete_e(p): x, y, z = X(p); k = furo_calcanhar(x, y); d = tapete(p); d = d + .0030 * sg(2.6, 1.0, k) * (z > piso_h(x, y) + .002); return np.maximum(d, (1. - k) * .018)
def boina(p):
    x, y, z = X(p); d = (L_(x / .118, (y + .012) / .128, (z - .004 - .10 * y) / .046) - 1) * .044 + .0022 * np.sin(np.arctan2(y, x) * 5 + 40 * x) * sg(.03, .10, L_(x, y)); ab = rmax(L_(x / .085, (y - .085) / .070) * .07 - .07, np.abs(z + .022 + 1.8 * x * x) - .0035, .003); d = smin(E_(d, -z - .030), ab, .012); return np.minimum(d, (L_(x, y + .01, z - .050) - .0075)) if True else d
def saco(p): x, y, z = X(p); e = .024 * np.sqrt(np.clip(1 - (np.abs(y) / .128) ** 2.4, 0, 1)) * np.sqrt(np.clip(1 - (np.abs(x) / .092) ** 4, 0, 1)); d = E_(np.abs(z) - e - .0017 + .0022 * np.sin(x * 130 + 40 * y) * sg(.05, .11, np.abs(y)) - .0012 * np.sin(y * 170 + x * 60) * sg(.090, .06, np.abs(x)), np.abs(x) - .086, np.abs(y) - .140 - .0012 * np.sign(np.sin(x / .0012))) ; return d * .6
def trava(p): a = cap(p, (-.27, 0, 0), (.24, 0, 0), .0105); b = rmax(cx2(p[..., 1], p[..., 2], .022, .019, .006), np.abs(p[..., 0] - .02) - .055, .005); g = OU(*[linha(p, [(k, 0, 0), (k, .042, 0), (k + s * .030, .055, 0), (k + s * .044, .036, 0)], .0062) for k, s in ((-.262, 1), (.062, -1))]); return OU(a, b, g, cap(p, (.24, 0, 0), (.30, 0, 0), .0145))
def termica(p): r = L_(p[..., 1], p[..., 2]); x = p[..., 0]; d = rmax(r - .0335, np.abs(x) - .085, .005); d = np.minimum(d, rmax(r - .029, np.abs(x - .105) - .022, .004)); return d + .0010 * np.exp(-((x - .083) / .0012) ** 2)
def soleira(p): x, y, z = X(p); d = rmax(np.abs(x - .714) - .022, z - .372 - .008 * sg(.72, .74, x), .008); d = E_(d, .25 - z, np.abs(y + .30) - .47); return d + .0012 * sg(.5, .7, np.abs(((y / .012) % 1) - .5) * 2) * (z > .37) * (np.abs(y + .30) < .30)
def assento_t(p):
    x, y, z = X(p); q = p - A(0, .745, .392); u, v, w = X(q); au = np.abs(u); d = caixa(q, (0, 0, 0), (.655, .262, .092), .050); d = d + (.30 * np.maximum(-w, 0) * 0); ce = np.abs(au - .315); aba = .012 * sg(.150, .20, ce) * sg(0, .05, w); d = d - aba; gomo = np.abs(((v + .015) / .064 + .5) % 1 - .5) * .064; d = d + (.0060 * np.exp(-(gomo / .0055) ** 2) - .002) * sg(.180, .172, ce) * sg(-.205, -.185, v) * sg(.03, .06, w) + .0070 * np.exp(-((ce - .180) / .005) ** 2) * sg(.02, .06, w); return np.maximum(d - .0012 * bc.rn(p, .032), -caixa_roda(x, y, z, .350))
FT_ = T_(0, 1.045, .440) @ R_('x', -20)
def encosto_t(q):
    u, f, h = X(q); au = np.abs(u); d = caixa(q, (0, 0, .270), (.650 - .05 * sg(.35, .55, h), .056, .285), .046); ce = np.abs(au - .315); fr = sg(0, -.045, f); d = d - .010 * sg(.145, .20, ce) * fr * sg(.02, .1, h); gomo = np.abs(((h - .02) / .066 + .5) % 1 - .5) * .066; d = d + (.0060 * np.exp(-(gomo / .0055) ** 2) - .002) * sg(.176, .168, ce) * fr * sg(.50, .47, h) + .0070 * np.exp(-((ce - .176) / .005) ** 2) * fr; d = d + .008 * np.exp(-(u / .004) ** 2); w = q @ FT_[:3, :3].T.astype('f4') + FT_[:3, 3].astype('f4'); return smax(d - .0012 * bc.rn(q, .034), -caixa_roda(*X(w), .350), .012)
def cabeca_t(q): return bc.cabeca(q * A(1.05, 1.2, 1.35)) / 1.35
def retro(p): u, v, w = X(p); return rmax(oct2(u, v - .10 * u * u, .1180, .0330, .018, .010), np.abs(w + .010) - .011 + .5 * (v ** 2) * 0 + 1.3 * u * u * (w < -.01) + 9 * v * v * (w < -.01), .006)
def quebra(p): u, v, w = X(p); d = rmax(cx2(u, v, .165 - .1 * np.clip(-v, 0, .1), .078, .030), np.abs(w) - .0085, .007); return d + .0015 * np.exp(-((L_(w) - .000) / .0015) ** 2)
def alca(p): u, v, w = X(p); a = .078; return smin(cap(p, (-a, 0, .030), (a, 0, .030), .0085), OU(cap(p, (-a, 0, .030), (-a - .012, 0, 0), .0085, .011), cap(p, (a, 0, .030), (a + .012, 0, 0), .0085, .011)), .012)
def bolinha(p): r = L_(*X(p)); a = p / (r[..., None] + 1e-6); return r - .0270
def caixa_vestido(p): d = caixa(p, (0, 0, 0), (.205, .150, .045), .004); t = np.abs(p[..., 2] - .022) - .0006; return d + .0014 * (p[..., 2] < .022) 
def vidro8(a, b, c):
    Q = [(a, -b + c), (a, b - c), (a - c, b), (0, b), (-a + c, b), (-a, b - c), (-a, -b + c), (-a + c, -b), (0, -b), (a - c, -b)]; V = A((0, 0, 0), *[(x, y + .10 * x * x * 0, 0) for x, y in Q]); n = len(Q); return V, np.array([[0, i + 1, (i + 1) % n + 1] for i in range(n)], 'i4'), np.tile(A(0, 0, 1), (n + 1, 1))
def lateral_t(p): x, y, z = X(p); b = np.minimum(.668 + .085 * sg(.98, .84, y), .668 - .062 * sg(.352, .338, L_(y - 1.232, z - .288))); d = np.maximum(b - x, x - b - .03) * .8; return E_(d, .20 - z, z - .985 - .02 * sg(1., 1.2, y), .835 - y, y - 1.33) + .0025 * np.exp(-((z - .70) / .003) ** 2)
def lateral_f(p): x, y, z = X(p); d = rmax(rmax(.702 - x, x - .734, .004), rmax(y + .727, -.925 - y, .006), .004); return E_(d, .30 - z, z - .895)
def solta_capo(p): u, v, w = X(p); return rmax(cx2(u, v, .017, .030, .006), np.abs(w - .010 - 9 * (v + .01) ** 2) - .003, .002)
def faz():
    r = np.random.default_rng(8); at = 'cabine'
    peca('carpete', piso, (-.745, -.995, .19), (.745, 1.32, .66), .0045, 20000, 'carpete', at, tira=lambda c: (c[:, 2] < .2100) | (np.abs(c[:, 0]) > .7365) | (c[:, 1] > 1.30) | (c[:, 1] < -.992))
    tt = lambda c: c[:, 2] < piso_h(c[:, 0], c[:, 1]) + .0011
    peca('tapete_e', tapete_e, (.10, -.80, .20), (.60, -.29, .32), .0014, 17000, 'borracha_tapete', at, tira=tt); peca('tapete_d', tapete, (.10, -.80, .20), (.60, -.29, .32), .0014, 17000, 'borracha_tapete', at, M=np.diag([-1., 1, 1, 1]), tira=tt)
    # folha seca no tapete; notas do posto no bolso; o lanche, a termica, a trava e a boina dele
    fo = lambda u, v: (u * np.clip(1 - np.abs(v / .0312) ** 1.7, .01, 1) ** .9 * 1.15, v, .0035 + 14 * u ** 2 + .5 * (v + .02) ** 2 * 3 + .0015 * np.sin(v * 260)); reg('folha_seca', folha(.030, .062, 9, fo), 'folha_seca', at, M=T_(.432, -.615, piso_h(np.array([.432]), np.array([-.615]))[0] + .0062) @ R_('z', 47), escala=1.8)
    for k, (y, g, dx, n) in enumerate(((-.265, 8, .0, 'posto'), (-.295, -13, .006, 'posto'))): reg(f'nota_posto_{k + 1}', folha(.057, .090, 8, lambda u, v, k=k: .004 * np.sin(v * 70 + k) + .10 * np.maximum(v - .01, 0) ** 1.5), 'papel', at, M=quadro((.706 + dx, y, .468), (-1, 0, .12)) @ R_('z', g), decal=[dec(n, T_(0, 0, .01), .057, .090, .05, papel=1)], escala=1.5)
    peca('polvilho', saco, (-.096, -.146, -.032), (.096, .146, .032), .0014, 3000, 'embalagem', at, M=T_(-.300, -.120, .5480) @ R_('z', 160) @ R_('x', 4), decal=[dec('polvilho', T_(0, 0, .0), .184, .280, .05, papel=1)], escala=1.6)
    peca('termica', termica, (-.09, -.037, -.037), (.13, .037, .037), .0018, 1600, 'lata_flor', at, M=T_(-.395, .070, .5400) @ R_('z', 12), escala=1.2)
    peca('trava_volante', trava, (-.275, -.03, -.025), (.32, .065, .025), .0020, 2800, 'trava', at, M=T_(-.408, -.400, .2480) @ R_('z', -27), escala=1.1)
    peca('boina', boina, (-.13, -.15, -.035), (.13, .165, .062), .0024, 3000, 'tweed', at, M=T_(-.27, 1.440, .9880 + .030) @ R_('z', 205), escala=1.2)
    peca('soleira', soleira, (.69, -.80, .24), (.752, .20, .386), .0016, 3000, 'plastico_baixo', at, inst=[I4, np.diag([-1., 1, 1, 1])], tira=lambda c: c[:, 2] < .262)
    for n, f, a, b, k in (('lateral_t', lateral_t, (.65, .82, .19), (.80, 1.34, 1.02), 3000), ('lateral_f', lateral_f, (.69, -1.0, .28), (.75, -.72, .97), 1400)): peca(n, f, a, b, .0026, k, 'plastico_baixo', at, inst=[I4, np.diag([-1., 1, 1, 1])], tira=(lambda c: c[:, 0] > np.minimum(.668 + .085 * sg(.98, .84, c[:, 1]), .668 - .062 * sg(.352, .338, L_(c[:, 1] - 1.232, c[:, 2] - .288))) + .008) if n == 'lateral_t' else None)
    peca('solta_capo', solta_capo, (-.02, -.033, .0), (.02, .033, .03), .0009, 500, 'plastico_miudo', at, M=quadro((.700, -.80, .50), (-1, 0, 0)))
    reg('vedacao_porta', tubo([(.752, -.742, .930), (.760, -.742, .80), (.762, -.742, .55), (.757, -.742, .315)], .019, 9), 'borracha', at, inst=[I4, np.diag([-1., 1, 1, 1])], escala=.6)
    # pedrinhas, folha seca, espuma caida e a nota do armarinho amassada
    from trimesh.creation import icosphere; ic = icosphere(subdivisions=0); L = []
    for k in range(34):
        s = r.uniform(.0014, .0046) if k > 5 else r.uniform(.0045, .0072); V = ic.vertices * r.uniform(.75, 1.2, 3) * (1 + r.normal(0, .09, (len(ic.vertices), 1))) * s; x, y = TP[0] + r.normal(.01, .085), TP[1] + r.normal(.04, .10); V = V + [x, y, piso_h(np.array([x]), np.array([y]))[0] + .0052 + s * .55]; L.append(lisa(V, ic.faces, 70))
    reg('pedrinhas', soma(L), 'pedra', at); L = []
    for k in range(9): s = r.uniform(.002, .0055); V = ic.vertices * (1 + r.normal(0, .22, (len(ic.vertices), 1))) * s; x, y = .50 + r.normal(0, .035), -.36 + r.normal(0, .04); V = V + [x, y, piso_h(np.array([x]), np.array([y]))[0] + .004 + s * .5]; L.append(lisa(V, ic.faces, 80))
    reg('farelo_espuma', soma(L), 'farelo', at)
    am = lambda u, v: .0045 * np.sin(u * 170 + 60 * v) * np.sin(v * 95 + 1) + .003 * np.sin(v * 210 + u * 120) + .10 * np.maximum(v + .02, 0) ** 1.6 * 1.6 + .011 + .05 * np.maximum(-v - .05, 0)
    reg('nota_fiscal', folha(.058, .138, 12, lambda u, v: (u, v, am(u, v))), 'papel', at, M=T_(.425, -.452, .2262) @ R_('z', -28), decal=[dec('nota', T_(0, 0, .01), .058, .138, .04, papel=1)])
    # porta-luvas: manual, caixa de oculos e a lata de botoes
    M = T_(-.385, -.795, .6535) @ R_('z', 176); peca('manual', lambda p: caixa(p, (0, 0, 0), (.104, .074, .0088), .0025) + .0006 * np.sin(p[..., 2] / .0004) * (p[..., 1] > .072), (-.108, -.078, -.011), (.108, .078, .011), .0012, 700, 'capa_manual', at, M=M, decal=[dec('manual', T_(0, 0, .009), .206, .146, .003)], escala=1.8)
    peca('caixa_oculos', lambda p: (L_(p[..., 0] / .078, p[..., 1] / .031, p[..., 2] / .021) - 1) * .021 + .0012 * np.exp(-((p[..., 2] - .002) / .0012) ** 2), (-.082, -.034, -.024), (.082, .034, .024), .0014, 1100, 'courino_vinho', at, M=T_(-.435, -.745, .6850) @ R_('z', 12), escala=1.4)
    reg('lata_botoes', torno([(1e-7, .0), (.033, .0), (.0345, .002), (.0345, .032), (.0358, .032), (.0360, .043), (.0345, .0448), (.031, .0440), (1e-7, .0440)], 40), 'lata_flor', at, M=T_(-.232, -.735, .6430), escala=1.5)
    # banco de tras
    peca('banco_t_assento', assento_t, (-.70, .44, .27), (.70, 1.04, .53), .0030, 15000, 'tecido', 'banco_t', tira=lambda c: c[:, 2] < .33, papel_='assento_t', ras=False)
    peca('banco_t_encosto', encosto_t, (-.70, -.09, -.05), (.70, .09, .58), .0030, 13000, 'tecido', 'banco_t', M=FT_, papel_='encosto_t', tira=lambda c: (c[:, 1] > .035) & (c[:, 2] < .30))
    peca('banco_t_cabeca', cabeca_t, (-.13, -.05, -.07), (.13, .05, .07), .0024, 3000, 'tecido', 'banco_t', inst=[FT_ @ T_(s * .315, .012, .625) for s in (1, -1)], papel_='cabeca')
    for s in (1, -1): reg(f'banco_t_fivela_{1 if s > 0 else 2}', soma([poe(mi.caixa_m(.015, .009, .028), np.eye(3), (s * .07, .985, .500)), tubo([(s * .07, .99, .48), (s * .07, 1.01, .44)], .010, 8, chato=(1, .4), cima=(0, 1, 0))]), 'plastico_miudo', at)
    # a encomenda: caixa do vestido com fita de cetim
    B = T_(-.32, .735, .546) @ R_('z', 9); peca('caixa_vestido', caixa_vestido, (-.21, -.155, -.05), (.21, .155, .05), .0022, 1400, 'papelao', at, M=B, decal=[dec('atelie', T_(-.10, -.075, .046), .11, .05, .004)])
    f = [tubo([(0, -.1512, -.0450), (0, -.1512, .0462), (0, .1512, .0462), (0, .1512, -.0450)], .0125, 10, chato=(1, .05), cima=(1, 0, 0)), tubo([(-.2062, 0, -.0450), (-.2062, 0, .0468), (.2062, 0, .0468), (.2062, 0, -.0450)], .0125, 10, chato=(1, .05), cima=(0, 1, 0))]
    from scipy.interpolate import make_interp_spline as sp
    for s in (-1, 1): f += [tubo(sp(np.linspace(0, 1, 6), np.array([(0, 0, .050), (s * .030, .006, .072), (s * .062, .010, .070), (s * .066, .012, .056), (s * .032, .006, .051), (0, 0, .052)]), k=3)(np.linspace(0, 1, 16)), .0110, 8, chato=(1, .06), cima=(0, 1, 0)), tubo(sp(np.linspace(0, 1, 4), np.array([(0, 0, .052), (s * .020, -.030, .054), (s * .034, -.062, .050), (s * .058, -.090, .0480)]), k=3)(np.linspace(0, 1, 10)), .0100, 8, chato=(1, .06), cima=(1, .5, 0))]
    f.append(poe(malha(lambda p: L_(p[..., 0] / .012, p[..., 1] / .010, p[..., 2] / .008) * .008 - .008, (-.013, -.011, -.009), (.013, .011, .009), .001, 260), np.eye(3), (0, 0, .053))); reg('fita_caixa', soma(f), 'fita_cetim', at, M=B)
    # tampao, teto, colunas
    peca('tampao', lambda p: rmax(rmax(cx2(p[..., 0], p[..., 1] - 1.503, .600 - .06 * np.clip(p[..., 1] - 1.45, 0, 1), .185, .03), np.abs(p[..., 2] - .974) - .0075, .004) - .004 * sg(.002, -.002, oct2(np.abs(p[..., 0]) - .40, p[..., 1] - 1.50, .105, .075, .045, .01)) * (p[..., 2] > .974), -9 + 0 * p[..., 0], .001), (-.62, 1.30, .955), (.62, 1.70, .995), .0024, 3000, 'feltro', at)
    fica = lambda c: ~((np.abs(c[:, 0]) > .55) & (c[:, 2] > .80) & (c[:, 2] < 1.07) & (((c[:, 1] > -.70) & (c[:, 1] < .13)) | ((c[:, 1] > .28) & (c[:, 1] < .93)))) & ~((c[:, 2] < .47) & (((c[:, 1] > -.80) & (c[:, 1] < .15)) | ((c[:, 1] > .25) & (c[:, 1] < .82))))
    for l in 'ed': reg('forro_teto_' + l, velho('teto_int_' + l, ['forro'], fica), 'forro_teto', at)
    F = quadro((0, -.335, 1.318), (.30, .93, -.12)); peca('retrovisor_interno', retro, (-.122, -.040, -.036), (.122, .040, .004), .0013, 2600, 'plastico_miudo', at, M=F)
    reg('retrovisor_espelho', vidro8(.1115, .0290, .0160), 'espelho', at, M=F @ T_(0, .0010, .0016)); reg('retrovisor_haste', tubo([(0, -.345, 1.330), (0, -.352, 1.352), (0, -.350, 1.392)], .0085, 12), 'plastico_miudo', at)
    zq = .176; C0 = A(0.010, -.352, 1.345); cd = np.array([C0, C0 + A(.004, .006, -.045), C0 + A(.004, .008, -.115)]); BO = cd[-1] + A(0, 0, -.026); reg('bola_cordao', tubo(cd, .0009, 6), 'linha_crua', at, pai=None); peca('bola_croche', bolinha, (-.03, -.03, -.03), (.03, .03, .03), .0014, 1600, 'croche', at, M=T_(*BO) @ R_('x', 20))
    for s, g in ((1, 0), (-1, 0)): peca(f'quebra_sol_{"e" if s > 0 else "d"}', quebra, (-.175, -.09, -.014), (.175, .09, .014), .0020, 2400, 'forro_teto', at, M=quadro((s * .335, -.243, 1.356), (0, .42, -1), (0, 1, 0)))
    for k, (x, y, g) in enumerate(((-.565, -.14, 1), (.565, .62, 1), (-.565, .62, 1))): s = np.sign(x); peca(f'alca_teto_{k + 1}', alca, (-.105, -.014, -.012), (.105, .014, .042), .0013, 1700, 'plastico_miudo', at, M=quadro((s * .572, y, 1.318), (-s * .75, 0, -.55), (0, 0, 1)))
    peca('luz_teto', lambda p: rmax(oct2(p[..., 0], p[..., 1], .062, .036, .022, .006), np.abs(p[..., 2]) - .013 + 3 * p[..., 0] ** 2, .004), (-.066, -.040, -.016), (.066, .040, .016), .0014, 1000, 'acrilico', at, M=quadro((0, .20, 1.400), (0, 0, -1), (0, 1, 0)))
if __name__ == '__main__': faz(); print(sum(len(q['F']) * len(q['inst'] or [1]) for q in P))
