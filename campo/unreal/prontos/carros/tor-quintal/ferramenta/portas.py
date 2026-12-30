# Forros das quatro portas, com macaneta, manivela de vidro, bolso, alto-falante e apoio gasto. O lado direito e o espelho do esquerdo.
from pecas import *; from painel import X, EMB
PV = dict(f=(.7522, -.7931, .6), t=(.7556, .1993, .6)); ESP = np.diag([-1., 1, 1, 1])
def par(q, M=I4): return [T_(*PV[q]) @ M, ESP @ T_(*PV[q]) @ M]
_z = [.28, .33, .47, .61, .70, .75, .82, .89, .93, .965, .99]; XB = dict(f=np.interp(np.linspace(.28, .99, 200), _z, [.739, .741, .748, .755, .754, .751, .741, .722, .709, .699, .697]), t=np.interp(np.linspace(.28, .99, 200), _z, [.745, .748, .753, .758, .757, .756, .751, .742, .736, .728, .726]))
def xb(z, k): return np.interp(np.clip(z, .28, .99), np.linspace(.28, .99, 200), XB[k]).astype('f4')
def poli2(u, v, Q, r=.0):
    """distancia com sinal a um poligono convexo ou nao"""
    Q = A(*Q); d = 1e9; s = np.ones_like(u)
    for i in range(len(Q)): a, b = Q[i], Q[i - 1]; e = b - a; wx, wy = u - a[0], v - a[1]; t = np.clip((wx * e[0] + wy * e[1]) / (e @ e), 0, 1); d = np.minimum(d, (wx - e[0] * t) ** 2 + (wy - e[1] * t) ** 2); c1 = v >= a[1]; c2 = v < b[1]; c3 = e[0] * wy > e[1] * wx; s = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -s, s)
    return s * np.sqrt(d) - r
CONT = dict(f=[(-.725, .345), (-.690, .315), (.165, .315), (.183, .335), (.183, .985), (-.725, .985)], t=[(.218, .335), (.235, .315), (.775, .315), (.80, .34), (.835, .52), (.985, .765), (1.02, .84), (1.02, .985), (.218, .985)])
PANO = dict(f=[(-.60, .700), (-.565, .672), (.085, .672), (.120, .700), (.120, .835), (.092, .860), (-.565, .860), (-.60, .832)], t=[(.285, .700), (.315, .672), (.80, .672), (.885, .79), (.885, .840), (.865, .860), (.315, .860), (.285, .832)])
AP = dict(f=(-.50, .10), t=(.30, .72)); BOJO = dict(f=(-.475, .765), t=(.36, .765)); MAN = dict(f=(-.300, .560), t=(.50, .560)); ALT = (-.585, .555)
def forro_(k):
    a0, a1 = AP[k]; by, bz = BOJO[k]; my, mz = MAN[k]
    def f(p):
        x, y, z = X(p); x = x + PV[k][0]; y = y + PV[k][1]; z = z + PV[k][2]; b = xb(z, k); t = b - x; pn = poli2(y, z, PANO[k], .004)
        s = .0035 * sg(.003, -.003, pn) * 0 - .0045 * np.exp(-(pn / .0030) ** 2) + .003 * sg(.0, -.03, pn)
        aa = np.maximum(np.maximum(a0 - y, y - a1), 0); br = .058 * np.exp(-(aa / .050) ** 2) * sg(.590, .628, z) * sg(.672, .650, z); s = np.maximum(s, br) + .010 * np.exp(-((z - .60) / .035) ** 2) * np.exp(-(aa / .06) ** 2)
        if k == 'f': bo = .046 * sg(-.70, -.66, y) * sg(-.06, -.10, y) * sg(.325, .345, z) * sg(.482, .470, z); s = np.maximum(s, bo); r = oct2(y - ALT[0], z - ALT[1], .070, .070, .041, .006); s = s + .0055 * sg(.002, -.003, r) + .002 * sg(0, -.06, r)
        s = s + .010 * sg(.905, .955, z); d = (t - s) * .75; d = np.maximum(d, x - b - .010); d = rmax(d, poli2(y, z, CONT[k]), .004)
        if k == 'f': d = np.maximum(d, -E_(np.abs(y + .38) - .275, .345 - z, z - .52, t - .040, .004 - t))
        d = smax(d, -caixa(p + A(*PV[k]), (b - .048, (a0 + a1) / 2 - .05, .668), (.013, .075, .040), .010), .005) if False else d
        cu = oct2(y - (a0 + a1) / 2 - .10, t - .030, .062, .013, .010, .004); d = np.maximum(d, -E_(cu, .632 - z)); bj = oct2(y - by, z - bz, .062, .034, .026, .006); d = smax(d, -E_(bj, -t - .008), .004); 
        for (u, v) in ((my, mz),): d = smin(d, E_(L_(y - u, z - v) - .024, t - .009), .006)
        return d
    return f
def macaneta(p): u, v, w = X(p); d = rmax(rmax(cx2(u - .012, v, .040, .0095 - .10 * np.clip(u - .02, 0, .03), .008), np.abs(w - .003 - 5 * np.maximum(u - .01, 0) ** 2) - .0030, .0015), -9 + 0 * u, .001); return smin(d, cil(p, (-.026, -.013, -.002), (-.026, .013, -.002), .0065), .006)
def bojo(p): u, v, w = X(p); o = oct2(u, v, .0680, .0400, .030, .005); return rmax(E_(o, np.abs(np.abs(w) * 0 + (w + .0105 - .0130 * sg(-.012, -.001, o))) - .0010), o, .001)
def manivela(p):
    u, v, w = X(p); d = smin(cil(p, (0, 0, .000), (0, 0, .016), .0150, .003), rmax(cx2(u - .046, v, .050, .0085 + .035 * np.clip(.02 - u * .2, 0, .02), .006), np.abs(w - .012 - .10 * np.clip(u, 0, .1)) - .0042, .002), .006); return d
def manopla(p): u, v, w = X(p); r = L_(u, v); return rmax(r - .0110 + .0022 * np.exp(-((w - .012) / .006) ** 2), np.abs(w - .012) - .0125, .003)
def pino(p): u, v, w = X(p); r = L_(u, v); return OU(rmax(r - .0032, np.abs(w - .010) - .012, .0008), rmax(r - .0060 + .0012 * np.exp(-((w - .024) / .003) ** 2), np.abs(w - .026) - .008, .003))
def linha_vidro(k): 
    L = (-.715, .160) if k == 'f' else (.245, 1.005); y = np.linspace(*L, 14); Q = np.c_[np.full(14, xb(np.array([.985]), k)[0] + .012), y, np.full(14, .984)] - np.array(PV[k]); return tubo(Q, .009, 8, chato=(.7, 1.))
def faz():
    for k in 'ft':
        a = [q - PV[k][i] for i, q in enumerate((.655, CONT[k][0][0] - .02, .30))]; b = [q - PV[k][i] for i, q in enumerate((.785, (.185 if k == 'f' else 1.04), 1.0))]; n = lambda s: f'porta_{k}_{s}'; by, bz = BOJO[k]; my, mz = MAN[k]
        peca(n('forro'), forro_(k), a, b, .0024, 19000 if k == 'f' else 14000, 'forro_porta', 'portas', inst=par(k), tira=lambda c, k=k: c[:, 0] + PV[k][0] > xb(c[:, 2] + PV[k][2], k) + .004, papel_=k)
        o = np.array([xb(np.array([bz]), k)[0] - .0005, by, bz]) - np.array(PV[k]); F = quadro(o, (-1, 0, .16)); S = 1
        peca(n('bojo'), bojo, (-.072, -.044, -.016), (.072, .044, .006), .0009, 1100, 'plastico_miudo', 'portas', inst=par(k, F)); peca(n('macaneta'), macaneta, (-.036, -.018, -.010), (.056, .018, .012), .0007, 1500, 'cromo_gasto', 'portas', inst=par(k, F @ T_(.004, 0, .001)))
        o = np.array([xb(np.array([mz]), k)[0] - .009, my, mz]) - np.array(PV[k]); F = quadro(o, (-1, 0, 0)); g = -52 if k == 'f' else 20
        peca(n('manivela'), manivela, (-.018, -.018, -.002), (.10, .018, .032), .0009, 1600, 'plastico_miudo', 'portas', inst=par(k, F @ R_('z', g))); peca(n('manivela_pomo'), manopla, (-.014, -.014, -.002), (.014, .014, .027), .0007, 700, 'plastico_miudo', 'portas', inst=par(k, F @ R_('z', g) @ T_(.084, 0, .024)))
        peca(n('pino'), pino, (-.008, -.008, -.003), (.008, .008, .036), .0006, 420, 'plastico_miudo', 'portas', inst=par(k, T_(*(np.array([xb(np.array([.985]), k)[0] - .004, .125 if k == 'f' else .945, .984]) - np.array(PV[k]))))); reg(n('pestana'), linha_vidro(k), 'borracha', 'portas', inst=par(k))
    # no bolso da motorista: flanela, tesoura dentro da capa e outro carretel
    pecas_bolso = T_(.715, -.50, .490)
    peca('flanela', lambda p: smax(L_(p[..., 0] / .012, (p[..., 1]) / .070, (p[..., 2]) / .050) * .012 - .012 + .0030 * np.sin(p[..., 1] * 95 + 30 * p[..., 2]) * sg(-.04, .02, p[..., 2]) + .0014 * np.sin(p[..., 2] * 120 + p[..., 1] * 60), -.055 - p[..., 2], .004), (-.03, -.085, -.06), (.03, .085, .06), .0013, 3400, 'flanela', 'portas', M=pecas_bolso)
if __name__ == '__main__': faz(); print(sum(len(q['F']) * len(q['inst'] or [1]) for q in P))
