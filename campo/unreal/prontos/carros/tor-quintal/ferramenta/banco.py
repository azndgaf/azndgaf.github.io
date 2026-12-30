# Bancos da frente e cintos. O do motorista esta rasgado na aba da porta, meio costurado a mao com linha verde.
from pecas import *; from painel import X
from scipy.interpolate import make_interp_spline as sp
rg = np.random.default_rng(11); _g = rg.standard_normal((48, 48, 48)).astype('f4')
from scipy import ndimage as nd; _g = nd.gaussian_filter(_g, .8, mode='wrap'); _g /= _g.std()
def rn(p, e):   # ruido 3D barato
    q = (p / e) % 48; return nd.map_coordinates(_g, [q[..., i] for i in range(3)], order=1, mode='grid-wrap').astype('f4')
SX = .345; HL = .248
FA = T_(0, -.065, .432) @ R_('x', -4); FE = T_(0, .178, .470) @ R_('x', -21)
def rasgo(q):   # coordenada do rasgo na aba do assento: s atravessa, v acompanha
    u, v, w = X(q); s = ((u - .2325) * .75 - (w - .052) * .66); vv = v + .050; n = .20 * rn(q, .006) + .12 * rn(q, .0025)
    return L_(vv / .066, s / (.0215 * (1 - .45 * np.clip(vv / .07, -1, 1)))) + np.clip(n, -.35, .35) * 1.0, s, v
def assento_(q, rasga=False):
    u, v, w = X(q); au = np.abs(u); lar = HL - .012 * sg(.0, -.27, v); d = caixa(q, (0, 0, 0), (1., .268, .078), .048); d = smax(d, au - lar, .070)
    aba = .024 * sg(.150, .205, au) * sg(.0, .05, w); d = d - aba; cen = (au < .160)
    gomo = np.abs(((v + .015) / .064 + .5) % 1 - .5) * .064; d = d + (.0068 * np.exp(-(gomo / .0055) ** 2) - .003) * sg(.160, .150, au) * sg(-.235, -.215, v) * sg(.03, .05, w); d = d + .0075 * np.exp(-((au - .158) / .0050) ** 2) * sg(.02, .05, w)
    d = d + .006 * np.exp(-((v + .228) / .0050) ** 2) * sg(.158, .150, au) * sg(.02, .05, w); d = d + .012 * np.exp(-(u / .11) ** 2 - ((v - .07) / .13) ** 2) * (w > 0)   # afundado de uso
    d = d + .0035 * np.exp(-((w + .012) / .004) ** 2) * sg(.2, .23, np.maximum(au, np.abs(v) - .03)) - .0012 * rn(q, .030)
    if rasga:
        k, s, vv = rasgo(q); t = sg(1.04, .93, k); d = d + t * (.0050 - .0045 * np.clip(1 - k, 0, 1) + .0016 * rn(q, .0022) + .0011 * rn(q, .0010)); d = d - .0022 * np.exp(-((k - 1.12) / .10) ** 2) * (w > 0)
        fenda = np.exp(-(s / .0020) ** 2) * sg(-.200, -.192, v) * sg(-.108, -.116, v) * (w > 0) * (u > 0); d = d + .0042 * fenda - .0016 * np.exp(-(np.abs(s) - .0045) ** 2 / .003 ** 2) * sg(-.204, -.19, v) * sg(-.10, -.12, v) * (u > 0)
    return d
def encosto_(q):
    u, f, h = X(q); au = np.abs(u); lar = HL - .004 - .040 * sg(.28, .62, h) - .01 * sg(.1, 0, h); d = caixa(q, (0, 0, .300), (1., .058 - .0, .325), .050); d = smax(d, au - lar, .066); frente = sg(.0, -.045, f)
    d = d - .030 * sg(.55, .85, au / lar) * frente * sg(.02, .12, h) * sg(.60, .50, h) * (1 - .3 * sg(.95, 1.1, au / lar)); d = d - .010 * np.exp(-((h - .17) / .10) ** 2) * frente + .010 * np.exp(-(u / .12) ** 2 - ((h - .40) / .13) ** 2) * frente
    lc = .152 - .018 * sg(.28, .62, h); gomo = np.abs(((h - .02) / .066 + .5) % 1 - .5) * .066; d = d + (.0068 * np.exp(-(gomo / .0055) ** 2) - .003) * sg(lc, lc - .010, au) * frente * sg(.545, .525, h) * sg(.02, .04, h); d = d + .0075 * np.exp(-((au - lc) / .0050) ** 2) * frente + .006 * np.exp(-((h - .540) / .0050) ** 2) * sg(lc, lc - .008, au) * frente
    d = d + .0035 * np.exp(-((f + .000) / .004) ** 2) * sg(.17, .20, np.maximum(au, h - .39)); b = cx2(u, h - .24, .165, .13, .02); d = d - .004 * sg(.004, -.004, b) * sg(.03, .05, f) + .004 * np.exp(-((h - .37) / .003) ** 2) * (au < .16) * sg(.03, .05, f); return d - .0012 * rn(q, .035)
def cabeca(q): u, f, h = X(q); d = caixa(q, (0, 0, 0), (.128 - .02 * np.clip(h / .08, 0, 1), .043, .078), .036); return d + .010 * np.exp(-(u / .07) ** 2 - (h / .06) ** 2) * (f < 0) + .003 * np.exp(-((f - .004) / .003) ** 2) - .0008 * rn(q, .02)
def saia(q):   # plastico do pe do banco, lado da porta
    u, v, w = X(q); return rmax(rmax(np.abs(v - .02) - .235 + .4 * np.maximum(-w, 0), np.abs(w + .010) - .040 + .06 * v, .012), np.abs(u) - .009, .004)
def alav(q): u, v, w = X(q); return smin(cap(q, (0, 0, 0), (0, -.11, .012), .0095, .0075), rmax(L_(v, w) - .024, np.abs(u) - .010, .004), .008)
def trilho(q): return E_(caixa(q, (0, 0, 0), (.016, .24, .010), .002), -caixa(q, (0, 0, .008), (.006, 1, .010)))
def fivela(q): u, v, w = X(q); d = rmax(cx2(u, w, .0165, .036, .008), np.abs(v) - .0105, .004); d = np.maximum(d, -cx2(u, v, .0125, .0022, .001) if False else -E_(cx2(u, v, .0125, .0022, .001), .02 - w)); return np.maximum(d, -np.maximum(E_(cx2(u, w - .018, .0115, .0085, .002), .0088 - v), -E_(cx2(u, w - .018, .0110, .0080, .002), .0085 - v) * 1.) if False else d)
def pontos():   # a costura da Dirce: linha verde grossa atravessando a fenda, e as tres ultimas arrebentadas
    L = []; r = np.random.default_rng(3)
    def sup(s, v, f=.0009):   # corre por cima do pano inteiro, para a linha atravessar a fenda no ar
        q = A(.2325 + s * .75 + .0, v, .052 - s * .66)[None].astype('f4')
        for _ in range(12): g = grad(assento_, q, .0008); d = assento_(q)[:, None] - f; q = q - np.clip(d, -.02, .02) * g / (np.sum(g * g, 1, keepdims=True) + 1e-6)
        return q[0]
    vs = np.linspace(-.198, -.082, 17) + r.normal(0, .0012, 17)
    for k, v in enumerate(vs):
        a, b = r.normal(.0085, .0014), r.normal(.0085, .0014); de = r.normal(.004, .0016)
        if k < 13: ts = np.linspace(0, 1, 9); Q = np.array([sup(-a + (a + b) * t, v + de * t, [-.0016, .0030][int(0 < i < 8)]) for i, t in enumerate(ts)]); L.append(tubo(sp(ts, Q, k=2)(np.linspace(0, 1, 9)), .00068, 5))
        elif k % 2: q = sup(-a * .8, v, .001); g = q + A(.004, .002, .010); L.append(tubo(sp(np.arange(5), np.array([sup(-a, v, -.001), q, g, g + A(.006, .005, .004), g + A(.010, .003, -.004)]), k=2)(np.linspace(0, 4, 16)), .00055, 6))
    q = sup(.004, -.080, .001); L.append(tubo(sp(np.arange(6), np.array([q, q + A(.004, .006, .008), q + A(.012, .010, .004), q + A(.018, .004, -.010), q + A(.016, .014, -.024), q + A(.022, .020, -.036)]), k=2)(np.linspace(0, 5, 30)), .0006, 6)); return soma(L)
def faz(so='ed'):
    for l, S in (('e', T_(SX, 0, 0)), ('d', T_(-SX, 0, 0) @ np.diag([-1., 1, 1, 1]))):
        if l not in so: continue
        ras = l == 'e'; at = 'banco_' + l; n = lambda s: f'banco_{l}_{s}'; ex = np.diag([-1., 1, 1, 1]) if l == 'd' else I4; S = T_(SX if ras else -SX, 0, 0); s = 1 if ras else -1
        peca(n('assento'), lambda p: assento_(p, ras), (-.29, -.29, -.10), (.29, .29, .13), .0016 if ras else .0024, 17000 if ras else 9000, 'tecido', at, M=S @ FA, tira=lambda c: c[:, 2] < -.070, papel_='assento', ras=ras)
        peca(n('encosto'), encosto_, (-.28, -.12, -.05), (.28, .09, .66), .0024, 11000, 'tecido', at, M=S @ FE, papel_='encosto')
        CB = FE @ T_(0, .012, .722) @ R_('x', 4); peca(n('cabeca'), cabeca, (-.14, -.055, -.09), (.14, .055, .09), .0020, 3000, 'tecido', at, M=S @ CB, papel_='cabeca')
        reg(n('hastes'), soma([tubo([(k * .052, .012, .60), (k * .052, .012, .69)], .0055, 14) for k in (-1, 1)] + [poe(torno([(.007, .0), (.0135, .0), (.0135, .006), (.0115, .010), (.007, .010)], 24), np.eye(3), (k * .052, .012, .622)) for k in (-1, 1)]), 'cromo_gasto', 'miudo', M=S @ FE)
        peca(n('saia'), saia, (-.012, -.25, -.07), (.012, .27, .06), .0016, 1500, 'plastico_miudo', 'miudo', M=S @ T_(s * .246, 0, .335)); peca(n('alavanca'), alav, (-.014, -.13, -.03), (.014, .03, .03), .0011, 1000, 'plastico_miudo', 'miudo', M=S @ T_(s * .264, .175, .345))
        peca(n('trilho'), trilho, (-.02, -.25, -.012), (.02, .25, .012), .0015, 500, 'aco_preto', 'miudo', M=I4, inst=[S @ T_(k * .19, .0, .275) for k in (-1, 1)]); reg(n('pes'), soma([poe(mi.caixa_m(.013, .016, .040), np.eye(3), (kx * .19, ky, .240)) for kx in (-1, 1) for ky in (-.20, .19)]), 'aco_preto', 'miudo', M=S)
        # cinto
        x = s; pz = [(.668, .225, 1.075), (.672, .218, .95), (.676, .212, .72), (.672, .206, .48), (.664, .200, .315)]; q = sp(np.arange(5), np.array(pz), k=3)(np.linspace(0, 4, 22)); q2 = q + A(-.0045, -.006, 0); q2[:, 0] -= .006 * np.sin(np.linspace(0, 3.1, 22)); m = [tubo(k_ * A(x, 1, 1), .0235, 10, chato=(1., .03), cima=(x, 0, 0)) for k_ in (q, q2)]
        reg(n('cinto'), soma(m), 'cinto', 'miudo'); reg(n('cinto_argola'), soma([poe(malha(lambda p: rmax(np.maximum(cx2(p[..., 0], p[..., 1], .034, .022, .010), -cx2(p[..., 0], p[..., 1] + .006, .0265, .0045, .003)), np.abs(p[..., 2]) - .0035, .0015), (-.036, -.024, -.005), (.036, .024, .005), .001, 900), quadro((0, 0, 0), (-x, 0, 0))[:3, :3], (x * .664, .225, 1.080))]), 'plastico_miudo', 'miudo')
        reg(n('cinto_lingua'), soma([poe(malha(lambda p: OU(rmax(np.maximum(cx2(p[..., 0], p[..., 1], .031, .016, .006), -cx2(p[..., 0], p[..., 1] - .004, .0255, .0030, .002)), np.abs(p[..., 2]) - .0042, .0015), E_(cx2(p[..., 0], p[..., 1] + .030, .0110, .018, .003), np.abs(p[..., 2]) - .0011)), (-.033, -.05, -.005), (.033, .018, .005), .0009, 1200), quadro((0, 0, 0), (-x, .1, 0))[:3, :3], (x * .661, .207, .700))]), 'aco', 'miudo')
        peca(n('fivela'), fivela, (-.02, -.013, -.04), (.02, .013, .04), .0008, 1300, 'plastico_miudo', 'miudo', M=T_(x * .102, .185, .475) @ R_('z', -82 * x) @ R_('x', 6)); reg(n('fivela_botao'), mi.caixa_m(.0098, .0012, .0068), 'vermelho_botao', 'miudo', M=T_(x * .102, .185, .475) @ R_('z', -82 * x) @ R_('x', 6) @ T_(0, -.0104, .018)); reg(n('fivela_haste'), tubo([(x * .102, .188, .445), (x * .105, .195, .36), (x * .112, .200, .27)], .011, 8, chato=(1, .35), cima=(1, 0, 0)), 'plastico_miudo', 'miudo')
        if ras: a = f'{CX}/costura.pkl'; m = pickle.load(open(a, 'rb')) if os.path.exists(a) and 'costura' not in REFAZ else pontos(); pickle.dump(m, open(a, 'wb')); reg('banco_e_costura_verde', m, 'linha_verde', 'miudo', M=S @ FA)
import miolo as mi
if __name__ == '__main__': faz(); print(sum(len(q['F']) * len(q['inst'] or [1]) for q in P))
