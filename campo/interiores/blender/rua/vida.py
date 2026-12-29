# As coisas soltas da calçada. Cada uma vira uma malha só, com a base no zero. (roda dentro de monta.py)
def SOLTO(nome, kg, mt, M_, fn, conj='solto', *a):
    global CJ, CAPT
    CJ = conj; CAPT = []; fn(*a); L = CAPT; CAPT = None; [x.select_set(False) for x in S.objects]; [x.select_set(True) for x in L]; bpy.context.view_layer.update(); bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True) if 0 else None
    o = L[0]
    for x in L: x.data = x.data.copy() if x.data.users > 1 else x.data; x.data.transform(x.matrix_world); x.matrix_world = Matrix()
    if len(L) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = nome; o.data.name = nome; o['solto'] = nome; o['kg'] = kg; o['mt'] = mt; o['conj'] = conj; o.matrix_world = M_; return o
def chao(x, y, rz=0, d=.12):      # assenta na calçada inclinada
    e = d; a, b = (zz(x + e, y) - zz(x - e, y)) / (2 * e), (zz(x, y + .06) - zz(x, y - .06)) / .12; z = max(zz(x + i * e * .8, y + j * e * .5) - a * i * e * .8 - b * j * e * .5 for i in (-1, 0, 1) for j in (-1, 0, 1)); m = Matrix.Translation((x, y, z)) @ Matrix.Rotation(-math.atan(a), 4, 'Y') @ Matrix.Rotation(math.atan(b), 4, 'X') @ Matrix.Rotation(rz, 4, 'Z'); return m
MADB = madeira('banquinho', '5a3a1e', '8a6238', .7, .5); n = Nos('piacava'); u = n.coord('UV'); PIA = n.fim(n.mist(lin('4a2f16'), lin('8a5f2e'), n.acaso()), .7)
def vassoura():
    tubo([(0, 0, .16), (0, .002, .7), (0, 0, 1.38)], .0118, MADV, 8, 14); lathe([(0, 1.395), (.010, 1.39), (.0125, 1.375)], 14, VERC, Matrix()); bloco(.27, .055, .045, .012, MADB, T(0, 0, .13)); Vs = []
    for i in range(420): x, y = g.uniform(-.125, .125), g.uniform(-.02, .02); dx, dy = x * .22 + g.normal() * .010, y * .8 + g.normal() * .012 + .016; t = np.linspace(0, 1, 5)[:, None]; P = np.array([x, y, .138]) + np.array([dx, dy, -.134 + abs(g.normal()) * .008]) * t + np.array([dx * .5, dy * .9, 0]) * t * t; Vs.append(varre(P, circ(.0011, 3), tampa=False))
    V, F, U, _ = junta(Vs, 'p'); poe(malha('cerda', V, F, PIA, U))
def banquinho():
    lathe([(0, .435), (.13, .436), (.148, .430), (.152, .420), (.148, .408), (.13, .404), (0, .404)], 48, MADB, Matrix())
    for k in range(4): a = k * PI / 2 + PI / 4; c, s = math.cos(a), math.sin(a); tubo([(.095 * c, .095 * s, .41), (.125 * c, .125 * s, .2), (.150 * c, .150 * s, .003)], .0145, MADB, 6, 12); b = a + PI / 2; r1 = .131; tubo([(r1 * c, r1 * s, .17), (r1 * math.cos(b), r1 * math.sin(b), .17)], .009, MADB, 4, 8)
def cavalete():
    ar = im_('lousa', 'cavalete.jpg', .5)
    for s in (-1, 1):
        A = T(0, s * .005, .82, s * .20, 0, 0)
        for x in (-.235, .235): V, F, U = ripa(.835, .040, .020, .003, 10, 5 + s, .001); poe(malha('perna', V, F, MADB, U), M=A @ T(x, 0, -.4175, 0, PI / 2))
        for z in (-.03, -.70): V, F, U = ripa(.45, .036, .018, .003, 8, 9, .001); poe(malha('trav', V, F, MADB, U), M=A @ T(0, s * -.001, z, PI / 2))
        chapa3('lousa', lambda a, b: ((a - .5) * .438 * (1 if s < 0 else -1), -.0 * a + s * .004, -.685 + .64 * b), 4, 4, ar, A); chapa3('costas', lambda a, b: ((a - .5) * .438 * (-1 if s < 0 else 1), 0 * a - s * .002, -.685 + .64 * b), 4, 4, MADB, A)
    tubo([(.24, -.10, .35), (.24, 0, .315), (.24, .10, .35)], .0022, GALV, 6, 6); [tubo([(x - .03, 0, .822), (x + .03, 0, .822)], .006, FERRO, 2, 8) for x in (-.16, .16)]
def balde(): lathe([(0, .004), (.095, 0), (.102, .006), (.118, .13), (.128, .245), (.136, .250), (.136, .258), (.127, .258), (.115, .13), (.098, .012), (0, .010)], 48, AZUL, Matrix(), c=3); tubo([(-.135, 0, .235)] + [(.137 * math.cos(a), -.137 * math.sin(a) * 1.0, .235 + .02 * math.sin(a)) for a in np.linspace(PI - .1, .1, 9)] + [(.135, 0, .235)], .0025, GALV, 4, 6); lathe([(0, .165), (.119, .165)], 32, ESPM, Matrix(), c=0)
ESPM = plano('agua_suja', '3a352a', .06)
n = Nos('papelao_molhado'); P = n.coord(); on = n.mat('SINE', n.mat('MULTIPLY', n.eixo(P, 0), 900)); mo_ = n.faixa(n.mat('ADD', n.eixo(P, 2), n.mat('MULTIPLY', n.ruido(9, P, 5), .16)), .24, .14); c = n.mist(lin('8a6238'), lin('6b4826'), n.ruido(14, P, 5)); c = n.mist(c, lin('33200f'), n.mat('MULTIPLY', mo_, .85)); PAPM = n.fim(c, n.mist(.85, .38, mo_), n.relevo(n.mat('ADD', n.mat('MULTIPLY', on, .3), n.ruido(24, P, 5)), .003, .7))
def papelao():      # caixa mole, aberta, afundando de um lado
    w, d, h = .42, .31, .27; ds = lambda V: V + np.stack([.030 * np.sin(V[:, 1] * 11 + V[:, 2] * 9), .024 * np.sin(V[:, 0] * 10 + V[:, 2] * 12), -.045 * ss(-.05, .21, V[:, 0]) * V[:, 2] / h + .006 * np.sin(V[:, 0] * 30) * V[:, 2] / h], -1) * np.clip(V[:, 2:3] / h, 0, 1.3)
    for a, L, o in ((0, w, d / 2), (PI / 2, d, w / 2), (PI, w, d / 2), (-PI / 2, d, w / 2)):
        c, s = math.cos(a), math.sin(a); cai = {0: 2.0, PI / 2: 2.6, PI: 1.1, -PI / 2: 1.7}[a]
        def f(u, t): x = (u - .5) * L; k = np.clip(t / .62, 0, 1); b = np.clip((t - .62) / .38, 0, 1) * .15; z = h * k + b * math.cos(cai); y = -o - b * math.sin(cai); return x * c - y * s, x * s + y * c, z
        V, F, U = grade(24, 26, f); poe(malha('aba', ds(np.array(V)), F, PAPM, U)); V2 = ds(np.array(V)); N_ = np.array([math.sin(a), -math.cos(a), 0]) * -.004; poe(malha('aba', V2 + N_, [q[::-1] for q in F], PAPM, U))
    V, F, U = grade(8, 8, lambda s, t: ((s - .5) * w, (t - .5) * d, .004 + 0 * s)); poe(malha('fundo', V, F, PAPM, U))
COCO = plano('coco_verde', '4f6b2a', .35, .001); COCB = plano('coco_corte', 'd8cfae', .6)
def coco(): V, F, U = bola(lambda u, v: (.082 * np.sin(PI * v) ** .85 * (1 + .05 * np.cos(3 * u)) * np.cos(u), .082 * np.sin(PI * v) ** .85 * (1 + .05 * np.cos(3 * u)) * np.sin(u), np.minimum(.088 + .092 * np.cos(PI * v), .158)), 60, 40); poe(malha('coco', V, F, COCO, U)); lathe([(.0, .1593), (.040, .1593), (.044, .1575)], 30, COCB, Matrix(), c=0); lathe([(0, .1598), (.017, .1598)], 20, PRETO, Matrix(), c=0); tubo([(.003, 0, .10), (.010, .004, .20), (.014, .006, .235), (.040, .014, .262)], .0030, plano('canudo', 'c23a4a', .3), 6, 10)
VIDA = Nos('copo_vidro'); VC = VIDA.fim((.85, .9, .88, 1), .04, None, Alpha=.22)
def copo():
    def f(u, v): k = np.interp(v, [0, .5, .55, 1], [0, 1, 1, .08]); r = np.interp(v, [0, .5, .55, 1], [.0245, .034, .0315, .021]) * (1 + .022 * np.cos(14 * u) * ss(.9, .5, k)); return r * np.cos(u), r * np.sin(u), .088 * k
    V, F, U = bola(f, 84, 24); poe(malha('copo', V, F, VC, U))
CAFE = plano('cafe', '1c0f08', .10)
# gato: volume por soma de elipsoides e pelo por cima
def gato():
    from skimage.measure import marching_cubes
    h = .0032; lo = np.array([-.23, -.16, -.005]); n_ = (np.array([.23, .17, .235]) - lo) / h; G = np.stack(np.meshgrid(*[lo[i] + np.arange(int(n_[i])) * h for i in range(3)], indexing='ij'), -1).astype(np.float32); D = None
    def soma(d, k=.018):
        nonlocal D
        if D is None: D = d
        else: q = np.clip(.5 + .5 * (D - d) / k, 0, 1); D = D * (1 - q) + d * q - k * q * (1 - q)
    def el(c, r, rz=0., ry=0.): q = G - np.array(c, np.float32); c1, s1 = math.cos(rz), math.sin(rz); x, y = q[..., 0] * c1 + q[..., 1] * s1, -q[..., 0] * s1 + q[..., 1] * c1; c2, s2 = math.cos(ry), math.sin(ry); x, z = x * c2 + q[..., 2] * s2, -x * s2 + q[..., 2] * c2; k = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); return (k - 1) * min(r)
    soma(el((-.015, 0, .086), (.128, .092, .086))); soma(el((-.075, .050, .062), (.078, .052, .062), -.25), .03); soma(el((-.075, -.050, .062), (.078, .052, .062), .25), .03); soma(el((.070, 0, .100), (.062, .066, .072)), .03); soma(el((.118, .012, .150), (.054, .057, .047), .25), .022); soma(el((.160, .023, .136), (.024, .029, .020), .25), .012)
    for s_ in (-1, 1): soma(el((.128 - s_ * .009, .013 + s_ * .040, .140), (.024, .020, .024), .25), .02); soma(el((.108 - s_ * .010, .010 + s_ * .037, .192), (.0055, .021, .033), .25 - s_ * .45, .15), .010); soma(el((.112, s_ * .034, .018), (.050, .022, .018)), .014); soma(el((.168 - .004 * s_, .025 + s_ * .010, .131), (.012, .012, .010), .25), .007)
    p = suave_([(-.130, -.02, .035), (-.155, -.075, .022), (-.10, -.118, .017), (-.01, -.122, .016), (.07, -.100, .016), (.115, -.062, .016)]); [soma(np.linalg.norm(G - q.astype(np.float32), axis=-1) - .0175 * (1 - .25 * i / len(p)), .006) for i, q in enumerate(p)]
    V, F, N_, _ = marching_cubes(D, 0, spacing=(h, h, h), gradient_direction='ascent'); V = V + lo; V[:, 2] = np.maximum(V[:, 2], .0005); N_ = N_ / (np.linalg.norm(N_, axis=1, keepdims=True) + 1e-9); N_ = N_ * (1 if (N_ * (V - V.mean(0))).sum() > 0 else -1)
    def corp(P):      # malhado laranja: listra, barriga e focinho claros
        x, y, z = P.T; q = np.sin(x * 105 + 9 * np.abs(y) * 6 + 2.6 * ondas(P, 16, 4)); c = np.where(x[:, None] > 0, 1, 1) * np.array([.42, .19, .060]); c = c + (np.array([.17, .062, .018]) - c) * (ss(.15, .75, q) * ss(.03, .07, z) * .8)[:, None]; cl = np.clip(ss(.08, .13, x) * ss(.125, .085, z) + ss(.140, .158, x) * ss(.152, .136, z) + ss(.05, .02, z) * ss(.05, .1, x), 0, 1); c = c + (np.array([.62, .55, .45]) - c) * cl[:, None]; ore = np.exp(-(((z - .188) / .018) ** 2)) * ss(.135, .15, x) * ss(.165, .15, x) * 0; return c * (.85 + .3 * (ondas(P, 60, 2)[:, None] * .5 + .5))
    def cara_(V, c):      # focinho, olho fechado, testa riscada
        na = np.exp(-(np.linalg.norm(V - [.1835, .0295, .1425], axis=1) / .0052) ** 2); c = c + (np.array([.42, .13, .10]) - c) * np.clip(na * 1.5, 0, 1)[:, None]
        for s_ in (-1, 1): d = V - np.array([.166 - s_ * .0065, .024 + s_ * .026, .1575]); ol = np.exp(-((d[:, 2] - .0022 + 55 * d[:, 1] ** 2 * -1 * -1) / .0017) ** 2) * ss(.0135, .009, np.abs(d[:, 1])) * ss(.03, .018, np.abs(d[:, 0])); c = c * (1 - .96 * np.clip(ol * 1.3, 0, 1)[:, None])
        te = ss(.35, .8, np.sin((V[:, 1] - .02) * 420)) * ss(.168, .180, V[:, 2]) * ss(.09, .11, V[:, 0]); return c * (1 - .5 * te[:, None])
    c = cara_(V, corp(V))
    Vs = [V]; Cs = [c * .7]; Fs = [F]; k = len(V); A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); idx = g.choice(len(F), 70000, p=A / A.sum()); w = g.dirichlet((1, 1, 1), len(idx)); P = (V[F[idx]] * w[:, :, None]).sum(1); Nn = N_[F[idx, 0]]; cara = (P[:, 0] > .135) & (P[:, 2] > .12); L = np.where(cara, .0026 + .010 * ss(.150, .125, P[:, 0]), np.where((P[:, 2] < .045) & (P[:, 0] > .055), .0060, .0165)) * g.uniform(.6, 1.25, len(P)); L = np.where(P[:, 2] > .198, .005, L); fl = np.array([-1., 0, -.35]) - Nn * (Nn @ np.array([-1., 0, -.35]))[:, None]; fl /= np.linalg.norm(fl, axis=1, keepdims=True) + 1e-6; dr = fl * .80 + Nn * .62 + g.normal(size=P.shape) * .24; dr /= np.linalg.norm(dr, axis=1, keepdims=True); si = np.cross(dr, Nn); si /= np.linalg.norm(si, axis=1, keepdims=True) + 1e-9; wd = .00036; tip = P + dr * L[:, None] - np.array([0, 0, .10]) * L[:, None]; mid = P + (Nn * .30 + dr * .7) * L[:, None] * .6; cc = cara_(P, corp(P)) * g.uniform(.55, 1.75, (len(P), 1)); vv = np.stack([P - si * wd, P + si * wd, mid - si * wd * .8, mid + si * wd * .8, tip], 1).reshape(-1, 3); b = k + np.arange(len(P))[:, None] * 5; vv[:, 2] = np.maximum(vv[:, 2], .0004); Vs.append(vv); Cs.append(np.repeat(cc, 5, 0)); Fs += [b + np.array([0, 1, 3]), b + np.array([0, 3, 2]), b + np.array([2, 3, 4])]
    for s_ in (-1, 1):
        for i in range(5): q = np.array([.176, .028 + s_ * .013, .133]); t = np.linspace(0, 1, 6)[:, None]; e = np.array([.012 - .006 * i, s_ * .045, (i - 2) * .008]); W = q + e * t + np.array([0, 0, -.006]) * t * t; k2 = sum(len(a) for a in Vs); Vs.append(np.concatenate([W - [0, 0, .00022], W + [0, 0, .00022]])); Cs.append(np.full((12, 3), .7)); Fs.append(np.array([(k2 + j, k2 + j + 1, k2 + j + 7) for j in range(5)] + [(k2 + j, k2 + j + 7, k2 + j + 6) for j in range(5)]))
    n = Nos('pelo'); PELO = n.fim(n.cor()['Color'], .55, None, Subsurface_Weight=0.); V = np.concatenate(Vs); poe(malha('gato', V, np.concatenate(Fs).tolist(), PELO, None, np.concatenate(Cs)))
def suave_(p): return curvo(np.array(p), 10)
SOLTO('vassoura', .7, 'madeira', T(-.29, -9.305, zc(-.29, -9.31) + .02, -.098, .0, .08), vassoura)
BQ = chao(2.07, -9.52, .3, .13); SOLTO('banquinho', 2.4, 'madeira', BQ, banquinho); GA = SOLTO('gato', 4.2, 'bicho', BQ @ T(-.012, .0, .4365, 0, 0, -1.95, .95), gato, 'pelo')
SOLTO('cavalete', 5.5, 'madeira', chao(3.86, -9.62, .42, .22), cavalete); SOLTO('balde', .6, 'plastico', chao(.02, -9.43, .4, .1), balde); SOLTO('caixa_papelao', .8, 'papelao', chao(1.02, -9.88, .16, .18), papelao)
SOLTO('coco', 1.4, 'fruta', chao(1.93, -10.04, .5, .05), coco); SOLTO('copo', .12, 'vidro', T(3.22, -9.17, DG - .0015), copo, 'vidro'); CJ = 'solto'; CAPT = None; 
