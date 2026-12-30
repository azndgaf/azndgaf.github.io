# Miolo do painel: mostradores, radio, ar, luz, chave, e os objetos da Dirce, costureira.
from pecas import *; import painel as pn, arte
from painel import FC, FQ, FV, X, IG
def dec(n, M, w, h, prof=.004, **k): return dict(img=arte.D[n], M=M, w=w, h=h, prof=prof, **k)
FR = FC @ T_(0, .046, .0035)
BOT = [(-.025 + .0152 * j, -.0133, .0066, .0036) for j in range(6)] + [(-.041, .006, .0072, .0036), (-.041, -.003, .0072, .0036), (.072, .004, .0058, .0070), (.085, .004, .0050, .0070)]
def radio(p):
    u, v, w = X(p); d = rmax(cx2(u, v, .0912, .0258, .003), np.abs(w + .010) - .010 - .0015 * (1 - (u / .091) ** 2), .0012); d = np.maximum(d, -ext(cx2(u - .016, v - .0055, .0445, .0092, .0015), w, -.0012, .1)); d = np.maximum(d, -ext(cx2(u - .016, v - .0205, .058, .0013, .0008), w, -.012, .1)); d = np.maximum(d, -ext(cx2(u - .078, v + .0135, .0072, .0030, .0006), w, -.010, .1))
    for a, b, l, h in BOT: r = rmax(cx2(u - a, v - b, l, h, .0010), np.abs(w + .004) - .0068, .0007); d = np.maximum(d, -ext(cx2(u - a, v - b, l + .0005, h + .0005, .0012), w, -.004, .1)); d = np.minimum(d, r)
    return np.maximum(d, -ext(L_(u + .066, v - .000) - .0152, w, -.003, .1))
def botao(R, H, n=16, risco=True):
    def f(p):
        u, v, w = X(p); r = L_(u, v); a = np.arctan2(v, u); d = rmax(r - R + .0010 * np.maximum(0, np.cos(a * n)) ** 3 * (w > .003) + .10 * w, np.abs(w - H / 2) - H / 2 + 8 * r * r * (w > H / 2) * .5, .0012); return np.maximum(d, -E_(np.abs(u) - .0008, .004 - v, H - .0010 - w - 4 * r * r)) if risco else d
    return f
def clima_botao(p):
    u, v, w = X(p); o = oct2(u, v, .0205, .0205, .012, .003); b = rmax(o, np.abs(w - .003) - .003, .0010); pega = rmax(cx2(u, v, .0052 + .10 * np.maximum(.016 - w, 0) * .25, .0195, .003), np.abs(w - .010) - .0098, .0018); return smin(b, pega, .004)
def tecla(l, h, H): return lambda p: rmax(cx2(p[..., 0], p[..., 1], l, h, .0015), np.abs(p[..., 2]) - H + 30 * p[..., 0] ** 2 * .5, .0008)
def moeda(R): return lambda p: rmax(L_(p[..., 0], p[..., 1]) - R, np.abs(p[..., 2]) - .0009 + .0003 * (L_(p[..., 0], p[..., 1]) < R - .0014), .0003)
def chave(p):
    u, v, w = X(p); c = rmax(oct2(u, v, .0125, .0140, .008, .004), np.abs(w) - .0042, .002) ; return c
def almofadinha(p):
    x, y, z = X(p); a = np.arctan2(y, x); r = L_(x, y); g = .0022 * (1 - np.abs(np.cos(a * 4))) ** 2 ; return (L_(r / .031, z / .021) - 1) * .021 + g * 0 + .0035 * (1 - np.abs(np.cos(a * 4))) ** 6 * sg(0, .02, r) + .004 * np.exp(-(r / .006) ** 2) * (z > 0)
def carretel(p): x, y, z = X(p); r = L_(x, y); d = OU(E_(r - .0125, np.abs(np.abs(z) - .0215) - .0022), r - .008 + 0 * z); d = E_(d, np.abs(z) - .0237); return np.maximum(d, .0032 - r)
def linha_(p): x, y, z = X(p); r = L_(x, y); a = np.arctan2(y, x); return E_(r - .0116 - .0003 * np.sin(z * 2600 + a + np.sin(z * 200)) + 14 * z * z * .1, np.abs(z) - .0190)
def folha(w, h, n, f, esp=.00015):
    """papel fino, com altura f(u, v); sai com frente e verso"""
    m = max(3, int(n * h / w)); u, v = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-h / 2, h / 2, m)); q = f(u, v); q = q if isinstance(q, tuple) else (u, v, q); V = np.stack(q, -1).reshape(-1, 3).astype('f4'); i = np.arange((n - 1) * m).reshape(m, n - 1) if False else np.array([[a * n + b for b in range(n - 1)] for a in range(m - 1)]).ravel(); F = np.r_[np.c_[i, i + 1, i + n + 1], np.c_[i, i + n + 1, i + n]]
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; fn = np.cross(b - a, c - a); N = np.zeros_like(V); [np.add.at(N, F[:, k], fn) for k in range(3)]; N /= np.linalg.norm(N, axis=1, keepdims=True); k = len(V); return np.r_[V, V - N * esp].astype('f4'), np.r_[F, F[:, ::-1] + k].astype('i4'), np.r_[N, -N].astype('f4')
def faz():
    r = np.random.default_rng(2)
    # mostradores
    peca('quadro_fundo', lambda p: rmax(oct2(p[..., 0], p[..., 1], .156, .065, .074, .009), np.abs(p[..., 2] + .012) - .002, .001), (-.16, -.07, -.016), (.16, .07, -.008), .0015, 700, 'mostrador', 'miudo', M=FQ, tira=lambda c: c[:, 2] < -.0125, decal=[dec('quadro', T_(0, 0, -.010), .300, .124, .003, brilho=1)])
    YQ = -.002
    for n, x, R, g in (('velocidade', 0, .047, 225), ('gasolina', -.093, .031, 196), ('temperatura', .093, .031, 118)):
        reg('aro_' + n, torno([(R, 0), (R, .0045), (R + .0012, .0060), (R + .0032, .0052), (R + .0040, .0)], 72), 'cromo_fosco', 'miudo', M=FQ @ T_(x, YQ, -.0099)); L = R * .86
        ag = lambda p, L=L: OU(rmax(E_(np.abs(p[..., 1]) - .0011 + .0006 * np.clip(p[..., 0] / L, 0, 1), -p[..., 0] - L * .24, p[..., 0] - L), np.abs(p[..., 2] - .0038) - .0006, .0004), rmax(L_(p[..., 0], p[..., 1]) - R * .13 - .001, np.abs(p[..., 2] - .0035) - .0022, .0008))
        peca('ponteiro_' + n, ag, (-.02, -.009, -.001), (.05, .009, .008), .0004, 700, 'ponteiro', 'miudo', M=FQ @ T_(x, YQ, -.0095) @ R_('z', g))
    v, u = np.meshgrid(np.linspace(-.0645, .0645, 9), np.linspace(-.1555, .1555, 25), indexing='ij'); ok = oct2(u, v, .157, .066, .075, .010)
    reg('quadro_vidro', folha(.311, .129, 25, lambda u, v: (np.clip(u, -(.155 - np.maximum(np.abs(v) - .0, 0) * 0), .155) * np.clip((.156 + .065 - .075 - np.abs(v)) / .155, .5, 1), v, .016 + .012 * (1 - (v / .065) ** 2) - .10 * v), .0012), 'vidro_quadro', 'vidro', M=FQ)
    # radio
    peca('radio', radio, (-.094, -.028, -.022), (.094, .028, .005), .0006, 9000, 'radio', 'miudo', M=FR, tira=lambda c: c[:, 2] < -.013, decal=[dec('radio', T_(0, 0, .002), .182, .052, .006, brilho=.25, gasta=[(-.066, -.021, .012), (-.025, -.0133, .006), (-.041, -.003, .007)])])
    peca('radio_visor', lambda p: rmax(cx2(p[..., 0], p[..., 1], .0443, .0090, .0014), np.abs(p[..., 2]) - .0006, .0003), (-.046, -.011, -.001), (.046, .011, .001), .0005, 500, 'visor', 'miudo', M=FR @ T_(.016, .0055, .0000), decal=[dec('visor', T_(0, 0, .0006), .088, .017, .002, brilho=2)])
    peca('radio_volume', botao(.0140, .0135, 24), (-.016, -.016, -.001), (.016, .016, .016), .0005, 2200, 'plastico_miudo', 'miudo', M=FR @ T_(-.066, 0, -.0025) @ R_('z', -38))
    # ar
    P_ = [q for q in P if q['nome'] == 'pilha'][0]; P_['decal'] = [dec('clima', T_(0, -.029, -.0042), .194, .064, .0025, gasta=[(0, 0, .030)])]
    for n, x, g in (('temperatura', -.064, 120), ('vento', 0, 38), ('direcao', .064, -60)): peca('clima_' + n, clima_botao, (-.023, -.023, -.001), (.023, .023, .022), .0006, 2000, 'plastico_miudo', 'miudo', M=FC @ T_(x, -.029, -.0040) @ R_('z', g))
    for n, x, d_ in (('ac', -.032, 'ac'), ('recircula', .032, 'gira')): peca('clima_' + n, tecla(.0068, .0068, .0022), (-.008, -.008, -.003), (.008, .008, .003), .0004, 420, 'plastico_miudo', 'miudo', M=FC @ T_(x, -.0505, -.0030), decal=[dec(d_, T_(0, 0, .002), .0088, .0088, .002)])
    peca('alerta', tecla(.0143, .0113, .006), (-.016, -.013, -.007), (.016, .013, .007), .0005, 700, 'vermelho_botao', 'miudo', M=FC @ T_(0, .112, -.002), decal=[dec('alerta', T_(0, 0, .005), .0165, .0132, .004)])
    # luz: disco giratorio e reostato, a esquerda do volante
    q = pn.FL; peca('luz_moldura', lambda p: rmax(np.maximum(oct2(p[..., 0], p[..., 1], .0612, .0292, .0175, .003), -(L_(p[..., 0] + .020, p[..., 1]) - .0205)), np.abs(p[..., 2] + .006) - .0072, .0012), (-.064, -.032, -.014), (.064, .032, .003), .0010, 1500, 'plastico_miudo', 'miudo', M=q, decal=[dec('luz', T_(-.020, .0015, .0012), .058, .058, .002)], tira=lambda c: c[:, 2] < -.0115)
    peca('luz_botao', clima_botao, (-.023, -.023, -.001), (.023, .023, .022), .0006, 2000, 'plastico_miudo', 'miudo', M=q @ T_(-.020, 0, -.006) @ np.diag([.96, .96, .96, 1]), nada=1)
    peca('luz_reostato', lambda p: rmax(L_(p[..., 1], p[..., 2]) - .0105 - .0003 * np.sign(np.sin(np.arctan2(p[..., 2], p[..., 1]) * 34)), np.abs(p[..., 0]) - .0040, .0005), (-.005, -.012, -.012), (.005, .012, .012), .0005, 700, 'plastico_miudo', 'miudo', M=q @ T_(.036, 0, -.006))
    # chave no contato e chaveiro
    reg('contato', torno([(.0068, .002), (.0068, .0065), (.0160, .0065), (.0170, .0050), (.0170, -.004)], 40), 'cromo_gasto', 'miudo', M=FV @ IG); K = FV @ IG @ T_(0, 0, .0065)
    reg('chave_lamina', soma([torno([(0, .0005), (.0066, .0005), (.0066, .003), (.0, .0035)], 24), poe(caixa_m(.0040, .0012, .010), np.eye(3), (0, 0, .010))]), 'aco', 'miudo', M=K @ R_('z', 60)); peca('chave_cabeca', chave, (-.014, -.016, -.006), (.014, .016, .006), .0006, 900, 'plastico_miudo', 'miudo', M=K @ R_('z', 60) @ T_(0, 0, .030) @ R_('x', 90) @ T_(0, 0, 0), decal=[])
    C = (K @ R_('z', 60) @ np.array([0, 0, .0415, 1.]))[:3]
    a = np.linspace(0, 2 * np.pi, 33)[:-1]; reg('chaveiro_argola', tubo(np.c_[C[0] + .013 * np.cos(a), np.full(32, C[1] + .002), C[2] - .012 + .013 * np.sin(a)], .0009, 6, fecha=True), 'cromo_gasto', 'miudo')
    reg('chaveiro_fita', soma([poe(folha(.017, .072, 9, lambda u, v: .0035 * np.sin(v * 60) + .0012 * np.sin(u * 200), .0012), quadro((0, 0, 0), (.15, 1, .12))[:3, :3], (C[0], C[1] + .003, C[2] - .060))]), 'fita_cetim', 'miudo')
    # cinzeiro virou porta-moedas; tomada com carregador
    for k, (x, y, R, m, g) in enumerate(((-.040, -.1385, .0135, 'moeda_ouro', 12), (-.0125, -.1382, .0115, 'moeda_prata', -9), (.0135, -.1386, .0135, 'moeda_ouro', 4), (-.031, -.1360, .0115, 'moeda_cobre', 26))): reg(f'moeda_{k + 1}', torno([(1e-8, -.0008), (R - .0014, -.0008), (R - .0010, -.0011), (R, -.0009), (R, .0009), (R - .0010, .0011), (R - .0014, .0008), (1e-8, .0008)], 36), m, 'miudo', M=FC @ T_(x, y + .0012 * (k == 3), -.030 - .004 * k) @ R_('x', -90 + g * .25) @ R_('y', g * .4))
    for k, (x, g, c) in enumerate(((.031, 80, 'bala_verde'), (.0575, 97, 'bala_rosa'))):
        b = malha(lambda p: OU(cap(p, (-.008, 0, 0), (.008, 0, 0), .0062), E_(np.abs(np.abs(p[..., 0]) - .019) - .0055, (np.abs(p[..., 2]) - .0010 - .0008 * np.sin(p[..., 1] * 1800)) * .6, np.abs(p[..., 1]) - .0030 - .50 * np.maximum(np.abs(p[..., 0]) - .0145, 0))), (-.026, -.010, -.008), (.026, .010, .008), .0005, 900); reg(f'bala_{k + 1}', b, c, 'miudo', M=FC @ T_(x, -.1335, -.030 + .002 * k) @ R_('x', -90) @ R_('z', g))
    F1 = pn.F12; reg('tomada', torno([(.0108, .0006), (.0108, .0020), (.0168, .0020), (.0172, .0), (.0142, -.004), (.0108, -.018)], 36), 'cromo_gasto', 'miudo', M=F1); reg('carregador', torno([(.0, .016), (.0088, .016), (.0102, .013), (.0102, -.010), (0, -.012)], 32), 'plastico_branco', 'miudo', M=F1)
    a0 = (F1 @ np.array([0, 0, .016, 1.]))[:3]; Q = [a0, a0 + A(0, .012, .010), a0 + A(-.010, .035, -.004), a0 + A(-.035, .045, -.050), a0 + A(-.052, .055, -.095), a0 + A(-.058, .10, -.150)]; from scipy.interpolate import make_interp_spline as sp; t = np.linspace(0, 1, len(Q)); reg('carregador_fio', tubo(sp(t, np.array(Q), k=3)(np.linspace(0, 1, 48)), .0016, 7), 'plastico_branco', 'miudo')
    # ---- a dona: Dirce, costureira
    AP = T_(0, -.150, .4005) @ R_('x', 5) @ R_('z', 20); peca('alfineteiro', almofadinha, (-.034, -.034, -.024), (.034, .034, .024), .0009, 3000, 'pano_poa', 'miudo', M=AP); L = []; 
    for k in range(15):
        a, e = r.uniform(0, 6.28), np.radians(r.uniform(35, 85)); d = A(np.cos(a) * np.cos(e), np.sin(a) * np.cos(e), np.sin(e)); o = d * A(.029, .029, .0175); L.append((o, d + A(*r.normal(0, .15, 3))))
    for c in range(3): reg(f'alfinetes_{c + 1}', soma([m for o, d in L[c::3] for d in [d / np.linalg.norm(d)] for m in (tubo([o - d * .004, o + d * .013], .00035, 5), poe(torno([(1e-8, -.0019), (.0014, -.0013), (.0019, 0), (.0014, .0013), (1e-8, .0019)], 12), np.eye(3), o + d * .0145))]), ('alfinete_a', 'alfinete_b', 'alfinete_c')[c], 'miudo', M=AP)
    CR = T_(.0255, -.054, .4112) @ R_('z', 4) @ R_('x', 90); peca('carretel', carretel, (-.014, -.014, -.025), (.014, .014, .025), .0007, 1400, 'plastico_branco', 'miudo', M=CR); peca('carretel_linha', linha_, (-.013, -.013, -.020), (.013, .013, .020), .0006, 2600, 'linha_verde', 'miudo', M=CR)
    # fita metrica enrolada na bandeja do console, com a ponta pendurada
    a = np.linspace(0, 2 * np.pi * 7, 220); rr = .011 + .00075 * a / (2 * np.pi) * 1.6; ql = np.c_[rr * np.cos(a), rr * np.sin(a), np.zeros(len(a))]; e0 = ql[-1]; tail = [e0 + A(-.006 * s * 0 + .0 + .010 * s, .024 * s, .034 * float(sg(.1, 1.3, s))) for s in np.linspace(.15, 2.6, 24)]; ql = np.r_[ql, tail]; h = .0078; n = len(ql); tg = np.gradient(ql, axis=0); nn = np.c_[tg[:, 1], -tg[:, 0], 0 * tg[:, 0]]; nn /= np.linalg.norm(nn, axis=1, keepdims=True); V = []; Nn = []; F = []
    comp = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ql, axis=0), axis=1))]
    for sgn in (1, -1): k = len(V) * 1; V += [*(ql + nn * .0002 * sgn + A(0, 0, -h)), *(ql + nn * .0002 * sgn + A(0, 0, h))]; Nn += [*(nn * sgn)] * 2; j = np.arange(n - 1) + k; f_ = np.r_[np.c_[j, j + 1, j + 1 + n], np.c_[j, j + 1 + n, j + n]]; F.append(f_ if sgn > 0 else f_[:, ::-1])
    V, F, Nn = np.array(V, 'f4'), np.concatenate(F), np.array(Nn, 'f4'); b_, c_, d_ = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; m = (np.cross(c_ - b_, d_ - b_) * Nn[F].sum(1)).sum(1) < 0; F[m] = F[m][:, ::-1]
    reg('fita_metrica', (V, F.astype('i4'), Nn), 'fita_metrica', 'miudo', M=T_(-.0285, -.054, .4068), faixa=np.tile(np.r_[np.c_[comp, 0 * comp], np.c_[comp, 0 * comp + 1]], (2, 1)))
    # papel no painel: desenho do neto preso com fita crepe, bilhete da entrega
    y0 = pn.faceU(-.215); PD = quadro((-.232, y0 + .0045, .8985), (0, .985, .12)) @ R_('z', -3); reg('desenho', folha(.105, .077, 26, lambda u, v: .0012 + .012 * np.maximum(u / .0525, 0) ** 3 * np.maximum(-v / .0385, 0) ** 1.5 + .0008 * np.sin(u * 60)), 'papel', 'miudo', M=PD, decal=[dec('desenho', T_(0, 0, 0), .105, .077, .03, papel=1)])
    for k, (u, v, g) in enumerate(((-.047, .034, 40), (.047, .034, -38))): reg(f'fita_crepe_{k + 1}', folha(.030, .014, 8, lambda u, v: .0016 + .0002 * np.sin(u * 900)), 'crepe', 'miudo', M=PD @ T_(u, v, .0004) @ R_('z', g))
    PB = FC @ T_(.0, .0, 0) ; q = FQ @ T_(.118, -.071, .040); reg('bilhete', folha(.060, .060, 20, lambda u, v: .0010 + .011 * np.maximum((.03 - v) / .06, 0) ** 2.2 + .001 * np.sin(u * 80)), 'papel', 'miudo', M=quadro((.152, pn.faceU(.15) + .0042, .900), (0, .985, .12)) @ R_('z', 4), decal=[dec('bilhete', T_(0, 0, 0), .060, .060, .03, papel=1)])
    [q.update(decal=q.get('decal', []) + [dec('marchas', T_(0, 0, .021), .030, .030, .006, branco=1)]) for q in P if q['nome'] == 'cambio_pomo']
    [q.update(decal=[dec('quintal', quadro((-.445, pn.faceU(-.445) + .001, .905), (0, .985, .12)), .088, .0208, .012, rel=.45)]) for q in P if q['nome'] == 'painel_cima']
def caixa_m(a, b, c):
    V = A(*[[x, y, z] for x in (-a, a) for y in (-b, b) for z in (-c, c)]); L = []
    for ax in range(3):
        for s in (-1, 1): i = np.where(V[:, ax] * s > 0)[0]; v = V[i]; n = np.zeros(3, 'f4'); n[ax] = s; f = A([0, 1, 3], [0, 3, 2]).astype(int); g = np.cross(v[1] - v[0], v[3] - v[0]) @ n; L.append((v, f if g > 0 else f[:, ::-1], np.tile(n, (4, 1))))
    return soma(L)
