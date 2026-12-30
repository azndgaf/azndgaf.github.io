# Trecho 1: a Quitanda do Nélson, casca e peças (roda dentro de monta.py)
pano('parede_faixa', -1.1, 6.9, 2.80, 5.2, 0, 0, 4096, 1240, -1.1, 6.9, 2.78, 5.2, 'dtb'); pano('parede_esquerda', -1.1, -.105, -.14, 2.80, 0, 1256, 1000, 2840, -1.1, -.08, -.46, 2.82, 'd'); pano('parede_direita', 5.80, 6.9, -.46, 2.80, 1016, 1256, 1120, 2840, 5.75, 6.9, -.46, 2.82, 'ed')
cortina('porta_direita_baixada', 3.440, .085, 2.52); cortina('porta_esquerda_recolhida', -.075, 2.20, 2.52); PORTAX = (3.440, -.075)
# letreiro: caixa com um tubo morto
LX0, LX1, LZ0, LZ1, LY = 1.09, 4.61, 2.885, 3.625, -9.300; casca('letreiro_face', *grade(24, 6, lambda s, t: (LX0 + .02 + (LX1 - LX0 - .04) * s, LY + .004 - .006 * np.sin(PI * s) * np.sin(PI * t), LZ0 + .02 + (LZ1 - LZ0 - .04) * t)), 'T_rua_letreiro', 'T_rua_letreiro_brilho.jpg')
# ================================================================ degrau, porta, toldo
CJ = 'pedra'; DX0, DX1 = -.105, 5.80
def degrau(s, t):      # t dá a volta: do fundo, tampo, quina gasta, cara, até a calçada
    x = DX0 + (DX1 - DX0) * s; pe = np.interp(x, np.linspace(DX0, DX1, 60), [zc(q, -9.27) - .03 for q in np.linspace(DX0, DX1, 60)]); ga = .012 * np.exp(-((x - 2.87) / .33) ** 2) + .003 * ondas(np.stack([x * 3, t * 4, 0 * x], -1), 2, 3); k = np.clip(t / .55, 0, 1); y = -9.02 - .24 * k; z = .062 - .004 * k - ga * ss(.4, 1, k); r = .014 + ga * .9; a = np.clip((t - .55) / .15, 0, 1) * PI / 2; y = np.where(t > .55, -9.26 - r * np.sin(a) + .0, y); z = np.where(t > .55, .058 - ga - r * (1 - np.cos(a)), z); b = np.clip((t - .70) / .30, 0, 1); z0 = .058 - ga - r; z = np.where(t > .70, z0 + (pe - z0) * b, z); y = np.where(t > .70, -9.26 - r + .004 * ondas(np.stack([x * 5, b * 2, 0 * x], -1), 3, 5), y); return x, y, z
V, F, U = grade(420, 40, degrau); poe(malha('degrau', V, [f[::-1] for f in F], GRAN, U)); DG = .058
for x in (DX0, DX1): q = np.array(degrau(np.full(41, 0. if x == DX0 else 1.), np.linspace(0, 1, 41))).T; q = np.concatenate([q, [[x, -9.02, q[-1, 2]]]]); poe(malha('topo_degrau', q, [tuple(range(len(q)))[::1 if x == DX0 else -1]], GRAN, q[:, 1:]))
CJ = 'ferro'
[trilho(x, DG + .001, 2.50, 0) for x in (-.080, 2.278, 3.425, 5.780)]
for x0, z in ((3.440, .058), (-.075, 2.172)):      # barra de baixo com puxador
    V, F, U = ripa(LP - .05, .052, .030, .004, 30, 3, .001); poe(malha('barra', V, F, PINT, U), M=T(x0 + LP / 2, -9.165, z + .016, 0, 0, 0))
    [tubo([(x0 + LP * k - .06, -9.19, z + .024), (x0 + LP * k - .055, -9.222, z + .026), (x0 + LP * k + .055, -9.222, z + .026), (x0 + LP * k + .06, -9.19, z + .024)], .006, FERRO) for k in (.25, .75)]
V, F, U = grade(60, 14, lambda s, t: (DX0 + .01 + (DX1 - DX0 - .02) * s, np.interp(t, [0, .06, .12, .55, .60, 1], [-9.10, -9.10, -9.315, -9.318, -9.31, -9.10]) - .006 * np.exp(-((s - .71) / .03) ** 2) * -1, np.interp(t, [0, .06, .12, .55, .60, 1], [2.52, 2.505, 2.500, 2.690, 2.700, 2.790]) + .004 * ondas(np.stack([s * 20, t * 3, 0 * s], -1), 1, 2))); poe(malha('caixa_da_porta', V, F, PINT, U))
CX_ = T(4.61, -9.215, .012 + .058); tubo([(4.585, -9.215, .072), (4.585, -9.215, .112), (4.594, -9.215, .124), (4.606, -9.215, .124), (4.615, -9.215, .112), (4.615, -9.215, .072)], .0042, ACO2, 5, 10); bloco(.050, .024, .040, .005, LATAO, T(4.60, -9.215, .0585)); tubo([(4.60, -9.19, .0585), (4.60, -9.19, .090), (4.60, -9.202, .100)], .006, FERRO)
# toldo
CJ = 'toldo'; TX0, TX1, TB = -.17, 3.44, -10.02; BA = [-.15, 1.09, 2.33, 3.42]; ZT, ZF = 2.835, 2.435
def lona(s, t):
    x = TX0 + (TX1 - TX0) * s; y = -9.112 + (TB + 9.112) * t; z = ZT + (ZF - ZT) * t; i = np.clip(np.searchsorted(BA, x.ravel()).reshape(x.shape) - 1, 0, 2); a, b = np.array(BA)[i], np.array(BA)[i + 1]; u = np.clip((x - a) / (b - a), 0, 1); q = np.sin(PI * u) ** .8; bar = np.array([.030, .125, .040])[i]; z = z - q * np.sin(PI * np.clip(t, 0, 1) ** 1.35) * bar; P = np.stack([x * 1.2, t * .5, 0 * x], -1)
    ru = np.sin(np.arctan2(t - .62, (u - .5) * 1.3) * 11 + 3 * ondas(P, 3, 4)) * np.exp(-((np.hypot((u - .5) * 1.2, t - .62) - .42) / .16) ** 2); z = z + .0045 * ru * (i == 1) + .003 * ondas(P * (3, 1, 1), 5, 8) * np.sin(PI * t); return x, y, np.maximum(z, np.interp(y, [-9.33, -9.10], [2.715, 2.80]) if 0 else z)
n = Nos('lona'); u = n.coord('UV'); fx = n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), TAU * 7.5)); li = n.faixa(fx, -.04, .04); so = n.ruido(3.2, None, 7, .6); c = n.mist(lin('1f5a3a'), lin('b7ab8b'), li); c = n.mist(c, n.mist(lin('3d6b4d'), lin('a79c80'), li), n.faixa(so, .4, .7)); es = n.ruido(26, n.mapa(None, (1.6, .10, .4)), 5); c = n.mist(c, lin('2c2618'), n.mat('MULTIPLY', n.faixa(es, .52, .74), .7)); q = n.n('Attribute', attribute_name='Cor'); mf = n.faixa(n.ruido(34, None, 6, .7), .55, .66); c = n.mist(c, lin('1d1c12'), n.mat('MULTIPLY', mf, .75)); c = n.mist(c, lin('241d12'), n.mat('MULTIPLY', n.eixo(q.outputs['Color'], 0), .75)); tr = n.mat('MULTIPLY', n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), 5200)), n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 1), 1400))); LONA = n.fim(n.mist(c, (0, 0, 0, 1), .22 * MOLH), n.mist(.30, .06, n.eixo(q.outputs['Color'], 1)), n.relevo(tr, .0006, .5))
V, F, U = grade(320, 90, lona); d = np.hypot((V[:, 0] - 1.71) / .50, (V[:, 1] + 9.70) / .26); co = np.stack([np.clip(np.exp(-((d - 1.0) / .22) ** 2) * .8 + np.exp(-(d / .8) ** 2) * .45 + .5 * np.exp(-((U[:, 1] - 1) / .06) ** 2), 0, 1), np.clip(1.25 - d, 0, 1) ** .5, 0 * d], -1); poe(malha('lona', V, F, LONA, U, co))
wv = .148      # bandô de meia-lua, com barra
def bando(s, t): x = TX0 + (TX1 - TX0) * s; k = np.abs(np.sin(PI * (x - TX0) / wv / 1.62)) ** .55; h = .085 + .065 * k; return x, TB - .022 - .012 * np.sin(x * 21 + t * 2) * t - .018 * np.sin(x * 4.3) * t, ZF - .004 - h * t
V, F, U = grade(480, 10, bando); poe(malha('bando', V, F, LONA, np.stack([U[:, 0], 1 + U[:, 1] * .15], -1), np.stack([.25 + .6 * U[:, 1] ** 2, 0 * U[:, 0], 0 * U[:, 0]], -1)))
CJ = 'ferro'; tubo([(TX0 - .02, TB, ZF - .006), (1.6, TB + .002, ZF - .010), (TX1 + .02, TB, ZF - .005)], .016, GALV, 12, 16); tubo([(TX0 - .01, -9.115, ZT - .022), (TX1, -9.115, ZT - .022)], .012, GALV, 4, 10)
for x in BA: tubo([(x, -9.095, 2.13), (x, -9.18, 2.155), (x, -9.6, 2.285), (x, TB + .02, ZF - .035), (x, TB + .003, ZF - .022)], .0095, FERRO, 5, 10); bloco(.05, .10, .006, .002, FERRO, T(x, -9.088, 2.13, PI / 2)); [lathe([(0, .006), (.007, .005), (.0085, 0)], 8, ACO2, T(x, -9.095, 2.13 + k, PI / 2), c=0) for k in (-.035, .035)]
FITA = plano('fita_prata', '9a9a98', .25); CJ = 'toldo'; V, F, U = grade(20, 6, lambda s, t: (2.62 + .30 * s + .03 * t, -9.62 - .055 * t - .10 * s, 0 * s)); bx = np.linspace(0, 1, 2); LS = RG((np.linspace(0, 1, 91), np.linspace(0, 1, 321)), grade(320, 90, lona)[0][:, 2].reshape(91, 321)); V = np.array(V); V[:, 2] = LS(np.stack([(V[:, 1] + 9.112) / (TB + 9.112), (V[:, 0] - TX0) / (TX1 - TX0)], -1)) + .0022; poe(malha('fita', V, F, FITA, U))
# caixa do letreiro
CJ = 'ferro'; ALU = metal('aluminio', '8f918f', .36, .15)
for a, b in (((LX0, LZ0), (LX1, LZ0)), ((LX0, LZ1), (LX1, LZ1)), ((LX0, LZ0), (LX0, LZ1)), ((LX1, LZ0), (LX1, LZ1))): vert = a[0] == b[0]; L = abs(b[0] - a[0]) + abs(b[1] - a[1]) + .03; V, F, U = ripa(L, .215, .030, .004, 12, 2, .0008); poe(malha('moldura', V, F, ALU, U), M=T((a[0] + b[0]) / 2, -9.200, (a[1] + b[1]) / 2, 0, PI / 2 if vert else 0))
for z in (LZ0 + .012, LZ1 - .012): V, F, U = ripa(LX1 - LX0, .010, .034, .003, 12, 2, .0004); poe(malha('fecho', V, F, ALU, U), M=T((LX0 + LX1) / 2, -9.305, z))
for x in (LX0 + .012, LX1 - .012): V, F, U = ripa(LZ1 - LZ0, .010, .034, .003, 12, 2, .0004); poe(malha('fecho', V, F, ALU, U), M=T(x, -9.305, (LZ0 + LZ1) / 2, 0, PI / 2))
# ================================================================ na parede: cano, luz, água, fio
CJ = 'ferro'; YP = -9.158; IRON = esmalte('ferro_fundido', '2a5a42', '1f4634', .8, '4a2412', .45); q = [(-1.0 + .002 * math.sin(z * 3), YP, z) for z in np.linspace(5.2, 1.36, 14)]; tubo(q, .050, PVC, 3, 24); q = [(-1.0, YP, 1.40), (-1.0, YP, .9), (-1.0, YP, .36), (-.998, YP - .006, .28), (-.99, YP - .05, .215), (-.98, YP - .10, .185)]; tubo(q, .055, IRON, 8, 24)
for z in (3.35, 1.38, .92): V, F, U = varre([(-1.0, YP, z - .045), (-1.0, YP, z - .035), (-1.0, YP, z + .03), (-1.0, YP, z + .04)], circ(.064, 28), [.86, 1, 1, .9]); poe(malha('luva', V, F, PVC if z > 1.4 else IRON, U))
for z in (4.3, 2.55, 1.75, .62): r = .060 if z < 1.4 else .055; tubo([(-1.0 - r - .03, -9.10, z), (-1.0 - r, -9.108, z), (-1.0 - r, YP, z)] + [(-1.0 - r * math.cos(a), YP - r * math.sin(a), z) for a in np.linspace(.3, PI - .3, 7)] + [(-1.0 + r, YP, z), (-1.0 + r, -9.108, z), (-1.0 + r + .03, -9.10, z)], .006, FERRO, 3, 8)
# caixa de luz com o vidro do relógio
KX, KZ = -.58, 1.44; bloco(.30, .44, .15, .012, CINZA, T(KX, -9.09, KZ + .22, PI / 2), 'caixa_luz', 6); bloco(.275, .13, .012, .005, CINZA, T(KX, -9.24, KZ + .36, PI / 2)); lathe([(.098, 0), (.102, .012), (.092, .022), (.086, .022)], 40, GALV, T(KX, -9.238, KZ + .165, PI / 2)); n = Nos('mostrador'); P = n.coord('UV'); MOST = plano('mostrador', 'c9c6b4', .3); lathe([(0, .004), (.086, .004)], 40, MOST, T(KX, -9.238, KZ + .165, PI / 2), c=0); bloco(.062, .018, .002, .0005, PRETO, T(KX, -9.243, KZ + .185, PI / 2)); [bloco(.007, .011, .001, .0003, BRANCO, T(KX - .024 + k * .012, -9.2455, KZ + .185, PI / 2)) for k in range(5)]; lathe([(0, .0015), (.035, .0015), (.035, 0)], 32, ACO2, T(KX, -9.243, KZ + .135, PI / 2), c=0)
VIDC = 'vidro_relogio'; n = Nos(VIDC); VR = n.fim((.8, .85, .8, 1), .06, None, Alpha=.16); CJ = 'vidro'; lathe([(.086, 0), (.082, .030), (.060, .056), (.03, .068), (0, .071)], 40, VR, T(KX, -9.258, KZ + .165, PI / 2)); CJ = 'ferro'; tubo([(KX + .13, -9.246, KZ + .30), (KX + .136, -9.256, KZ + .285), (KX + .13, -9.250, KZ + .265)], .0018, ACO2, 5, 6); bloco(.012, .012, .006, .002, AZUL, T(KX + .131, -9.25, KZ + .26, PI / 2)); tubo([(KX - .05, -9.15, KZ + .43), (KX - .05, -9.145, KZ + .6), (KX - .055, -9.125, 2.6), (KX - .05, -9.125, 4.1), (KX - .045, -9.13, 4.22)], .0125, GALV, 6, 14); [tubo([(KX - .05 - .025, -9.1, z), (KX - .05 - .015, -9.128, z), (KX - .05, -9.142, z), (KX - .035, -9.128, z), (KX - .025, -9.1, z)], .003, FERRO, 4, 6) for z in (2.3, 3.2, 3.95)]
# relógio de água, num abrigo com a porta torta
WX, WZ = -.56, .20; CJ = 'pedra'
for a, b, c_, d_ in ((-.24, -.20, .02, .40), (.20, .24, .02, .40), (-.24, .24, .36, .41), (-.24, .24, .0, .04)): bloco(b - a, d_ - c_, .13, .008, CONC, T(WX + (a + b) / 2, -9.085, WZ + (c_ + d_) / 2, PI / 2), s=3)
chapa3('fundo_abrigo', lambda s, t: (WX - .2 + .4 * s, -9.125 + 0 * s, WZ + .04 + .33 * t), 2, 2, CONC); CJ = 'ferro'; tubo([(WX - .15, -9.17, WZ + .03), (WX - .15, -9.17, WZ + .13), (WX - .10, -9.17, WZ + .16), (WX + .10, -9.17, WZ + .16), (WX + .15, -9.17, WZ + .13), (WX + .15, -9.17, WZ + .03)], .011, GALV, 6, 12); lathe([(0, -.03), (.035, -.03), (.043, -.02), (.043, .018), (.036, .026), (0, .028)], 28, AZUL, T(WX, -9.175, WZ + .165, PI / 2 - .5)); lathe([(0, .030), (.032, .030)], 24, MOST, T(WX, -9.175, WZ + .165, PI / 2 - .5), c=0)
Mp = T(WX - .198, -9.222, WZ + .04, 0, 0, -.42); f = lambda s, t: (.39 * s, -.006 * np.sin(PI * t) * np.sin(3 * s) - .004 * ondas(np.stack([s * 3, t * 3, 0 * s], -1), 2, 1), .315 * t); chapa3('portinha', f, 30, 24, CINZA, Mp); [bloco(.20, .006, .006, .002, PRETO, Mp @ T(.195, -.006, .20 + k * .022, PI / 2)) for k in range(4)]; [tubo([tuple(Mp @ Vector(p)) for p in a], .004, CINZA, 2, 8) for a in ([(0, 0, 0), (.39, 0, 0)], [(0, 0, .315), (.39, 0, .315)], [(.39, 0, 0), (.39, 0, .315)], [(0, 0, -.01), (0, 0, .325)])]
# fiação grampeada e emaranhada
for k in range(6):
    z0 = 4.20 + k * .016 + g.normal() * .008; P = []; xs = np.arange(-1.1, 6.95, .5)
    for i, x in enumerate(xs): P.append((x, -9.125 - .006 * (k % 3) - (.02 if i % 2 else 0) * g.random(), z0 + .012 * math.sin(i * 1.7 + k) - (.028 if i % 2 else 0) * (1 + g.random())))
    fio(P, .0035 + .0012 * (k % 3), FIOV if k == 2 else FIOP)
for x in np.arange(-1.1, 6.9, 1.0): bloco(.016, .12, .010, .003, FERRO, T(x + .02, -9.118, 4.235, PI / 2)) if x > -1.05 else None
fio([(5.05, -9.13, 4.21), (5.10, -9.15, 4.05), (5.02, -9.16, 3.92), (5.16, -9.17, 3.86), (5.25, -9.16, 3.98), (5.14, -9.165, 4.07), (5.04, -9.16, 3.97), (5.12, -9.17, 3.83), (5.24, -9.16, 3.92), (5.22, -9.15, 4.10), (5.35, -9.135, 4.21)], .004); fio([(4.60, -9.13, 4.2), (4.64, -9.13, 3.9), (4.645, -9.12, 3.66), (4.63, -9.15, 3.60)], .0045); fio([(2.9, -9.13, 4.2), (2.93, -9.14, 4.05), (2.90, -9.15, 3.93), (2.96, -9.17, 3.88)], .003, FIOV); fio([(-.62, -9.13, 4.2), (-.625, -9.135, 4.15), (-.625, -9.13, 4.1)], .006)
CJ = 'ferro'; tubo([(6.70, -9.118, 5.2), (6.702, -9.116, 3.4), (6.70, -9.118, 1.66)], .0135, GALV, 5, 14); bloco(.115, .115, .045, .006, CINZA, T(6.70, -9.088, 1.60, PI / 2)); Mt = T(6.645, -9.137, 1.655, 0, .35, 0); bloco(.11, .11, .003, .001, CINZA, Mt @ T(.055, 0, -.055, PI / 2)); fio([(6.68, -9.13, 1.62), (6.67, -9.16, 1.58), (6.69, -9.17, 1.53), (6.675, -9.16, 1.49)], .0025, VERC)
CJ = 'papel'; NUM = imagem('numero', '../r/numero.png', .22, 0, .3) if 0 else None
chapa3('numero', lambda s, t: ((s - .5) * .24, -.004 * np.sin(PI * s) * np.sin(PI * t), (t - .5) * .12), 16, 8, im_('esmaltada', 'numero.png', .2), T(-.52, -9.112, 2.16, 0, .02))
# ================================================================ boca de lobo, poste da placa
CJ = 'pedra'; zt = lambda x: float(z_calc(x, -10.30)) - .062
def garg(s, t):      # vão atrás da guia: teto, fundo, piso
    x = BL[0] + (BL[1] - BL[0]) * s; k = t * 3; y = np.where(k < 1, -10.300 + .34 * k, np.where(k < 2, -9.96, -9.96 - .40 * (k - 2))); top = np.interp(x, [4.9, 5.66], [zt(4.9), zt(5.66)]); ba = np.interp(x, [4.9, 5.66], [za(4.9, -10.33) - .16, za(5.66, -10.33) - .16]); z = np.where(k < 1, top, np.where(k < 2, top + (ba - top) * (k - 1), ba + (.10 * (k - 2)) ** 1.0)); return x, y, z
V, F, U = grade(40, 60, garg); poe(malha('garganta', V, F, CONC, U))
for x in BL: chapa3('lado_garganta', lambda s, t, x=x: (x + 0 * s, -9.955 - .36 * s, za(x, -10.33) - .17 + (zt(x) - za(x, -10.33) + .18) * t), 8, 8, CONC)
CJ = 'ferro'; tubo([(5.28, -10.303, zt(5.28) + .01), (5.282, -10.300, zt(5.28) - .08), (5.276, -10.305, za(5.28, -10.33) - .03)], .011, FERRO, 4, 10); tubo([(5.085, -10.303, zt(5.08) + .01), (5.100, -10.318, zt(5.08) - .07), (5.078, -10.304, za(5.08, -10.33) - .03)], .011, FERRO, 4, 10)
PX_, PY_ = 4.70, -10.075; pz = zc(PX_, PY_); tubo([(PX_, PY_, pz - .05), (PX_ + .004, PY_, pz + .8), (PX_ + .016, PY_ + .004, pz + 1.7), (PX_ + .034, PY_ + .006, pz + 2.62)], .025, GALV, 10, 20); lathe([(.025, .0), (.026, .008), (0, .012)], 20, GALV, T(PX_ + .034, PY_ + .006, pz + 2.62)); CJ = 'pedra'; lathe([(.026, .026), (.05, .022), (.085, .008), (.10, -.012)], 28, CONC, T(PX_, PY_, pz)); CJ = 'papel'
MPL = T(PX_ + .002, PY_ + .004, pz + 2.28, .02, 0, -PI / 2 + .10); DIS = 240; q = [(0, 0)] ; V, F, U = grade(24, 24, lambda s, t: ((2 * s - 1) * np.sqrt(1 - (2 * t - 1) ** 2 / 2) * .25, 0 * s, (2 * t - 1) * np.sqrt(1 - (2 * s - 1) ** 2 / 2) * .25)); V = np.array(V); uv = V[:, [0, 2]] / .5 + .5; V[:, 1] += .012 * np.exp(-((V[:, 0] - .2) / .07) ** 2) - .006 * V[:, 2]; poe(malha('placa', V, F, im_('placa_e', 'placa.png', .30), uv), M=MPL @ T(0, -.034)); CJ = 'ferro'; V2 = V.copy(); V2[:, 1] += .0025; poe(malha('placa_verso', V2, [f[::-1] for f in F], GALV, uv), M=MPL @ T(0, -.034)); [bloco(.09, .02, .012, .002, GALV, MPL @ T(0, -.030, z, -PI / 2)) for z in (-.1, .1)]
CJ = 'papel'; ad = im_('panfleto', 'panfleto.png', .6); chapa3('adesivo', lambda s, t: (PX_ + .008 + .0268 * np.sin((s - .5) * 3.6 - 1.4), PY_ + .002 - .0268 * np.cos((s - .5) * 3.6 - 1.4), pz + 1.28 + .13 * t), 14, 4, ad)
# ================================================================ toco e raiz
CJ = 'pedra'; TX_, TY_ = 6.42, -9.945; tz = zc(TX_ + .24, TY_ + .1) - .02
def toco(u, v): h = .27 + .035 * np.cos(u - 1.0) ; w = 1 + .055 * np.sin(5 * u + 1) + .04 * np.sin(3 * u) + .03 * np.sin(11 * u + 2 * v); r = np.interp(v, [0, .12, .22, .7, .9, 1], [.0, .148, .152, .162, .205, .265]) * w; r = r * (1 + .25 * ss(.8, 1, v) * np.sin(4 * u + .6)); r = np.where(v < .12, np.interp(v, [0, .12], [0, .148]) * w, r); h = .27 + (h - .27) * np.clip(v / .12, 0, 1); z = np.interp(v, [0, .12, .22, 1], [1, 1, .97, -.10]) * h + .006 * ondas(np.stack([r * np.cos(u) * 40, r * np.sin(u) * 9, 0 * u], -1), 1, 4) * (v < .13); return r * np.cos(u), r * np.sin(u), z
V, F, U = bola(toco, 120, 60); me = malha('toco', V, F, [CASC, COR_], U); vv = np.array([np.mean([U[i][1] for i in f]) for f in F]); me.polygons.foreach_set('material_index', (vv < .13).astype(int).tolist()); poe(me, M=T(TX_, TY_, tz))
RA = CA['raiz']
for p, r0 in zip(RA, (.050, .042, .032, .030)):
    p = np.asarray(p, float); q = []; L = np.linspace(0, 1, len(p)); rr = r0 * (1 - .72 * L) * (1 + .10 * np.sin(L * 23)); xs, ys = p[:, 0] - 17.1, -9.03 - p[:, 1]; oc = .5 + .9 * ss(.18, .30, L) * ss(1, .5, L) if 0 else None
    for k, (x, y) in enumerate(zip(xs, ys)):
        if x > 6.88 or y > -9.12: break
        q.append((x, y, zc(x, y) - rr[k] * (.30 + .9 * ss(.35, .75, L[k]) + .5 * abs(math.sin(L[k] * 9)) ** 2)))
    V, F, U = varre(np.array(q), circ(1, 14), rr[:len(q)]); poe(malha('raiz', V + ondas(V, 22, 3)[:, None] * .004, F, CASC, U))
# broto no toco
CJ = 'verde'
for k in range(7):
    a = g.uniform(0, TAU); h = g.uniform(.12, .30); b = Vector((TX_ + .15 * math.cos(a), TY_ + .15 * math.sin(a), tz + .15 + g.random() * .08)); e = b + Vector((.10 * math.cos(a), .10 * math.sin(a), h)); tubo([tuple(b), tuple(b.lerp(e, .5) + Vector((.02 * math.cos(a), .02 * math.sin(a), 0))), tuple(e)], .0022, CAPIM, 4, 5)
    for i in range(9): f = b.lerp(e, .3 + .08 * i); folha_(T(*f, g.uniform(-.1, .5), 0, g.uniform(0, TAU)), g.uniform(.035, .06), .022, FO3, .3, i)
# mato nas juntas
for x, y, n_, h in [(-.13, -9.13, 26, .10), (5.86, -9.13, 30, .13), (6.5, -9.12, 14, .06), (-.98, -9.15, 18, .07), (.45, -10.15, 12, .045), (1.33, -10.155, 16, .06), (2.62, -10.155, 9, .04), (4.80, -10.08, 22, .10), (4.63, -10.10, 14, .08), (5.88, -10.14, 16, .07), (6.22, -9.80, 34, .14), (6.62, -9.80, 26, .11), (6.60, -10.10, 24, .12), (6.24, -10.10, 20, .10), (6.42, -9.74, 22, .10), (3.60, -9.53, 10, .035), (3.72, -9.57, 8, .03), (-.90, -9.95, 8, .035), (.62, -9.62, 7, .03), (6.88, -9.6, 16, .08), (5.79, -9.75, 10, .045), (2.18, -10.05, 8, .035)]: moita(x, y, n_, h)
# folha caída, bituca, papel
CJ = 'verde'; FL = []
for k in range(260):
    w = g.random(); x, y = (4.88 - g.exponential(.45), -10.31 - abs(g.normal()) * .085 - .02) if w < .24 else (g.uniform(-1, 6.8), -10.34 - g.exponential(.10)) if w < .50 else (TX_ + g.normal() * .55, -10.0 + g.normal() * .38) if w < .72 else (g.uniform(-1, 6.8), g.uniform(-10.12, -9.35)) if w < .84 else (g.uniform(-1, 6.8), -10.6 - g.exponential(1.1))
    if not (-1.05 < x < 6.85 and -15.3 < y < -9.32): continue
    if -.1 < x < 3.4 and y > -9.95 and g.random() < .7: continue
    if y > -10.31 and math.hypot(x - TX_, y - TY_) < .24: continue
    cai(x, y, g.uniform(.022, .034) if g.random() < .55 else g.uniform(.05, .085), [FO1, FO2, FO1, FO3][int(g.integers(4))], k)
for k in range(46): x, y = (2.15 + g.normal() * .35, -9.50 + g.normal() * .15) if k < 14 else (g.uniform(-1, 6.8), g.choice([-10.14, -10.36, -9.6]) + g.normal() * .05); y = min(y, -9.32); z = zz(x, y); a = g.uniform(0, TAU); d = Vector((math.cos(a), math.sin(a), 0)); p = Vector((x, y, z + .0034)); L = g.uniform(.006, .02); [poe(malha('bituca', *varre([tuple(p + d * u), tuple(p + d * (u + (v - u) / 2) + Vector((0, 0, .0004))), tuple(p + d * v)], circ(.0036, 8))[:2], m)) for u, v, m in ((0, .021, FILT), (.0205, .0205 + L, BIT))]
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
n = Nos('papelao_molhado'); P = n.coord(); u = n.coord('UV'); on = n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), TAU / .0075)); mo_ = n.faixa(n.mat('ADD', n.eixo(P, 2), n.mat('MULTIPLY', n.ruido(7, P, 5), .14)), .20, .16); c = n.mist(lin('a9814f'), lin('93703f'), n.ruido(9, P, 5)); fi = n.ruido(320, n.mapa(P, (.25, .25, 1)), 3); c = n.mist(c, lin('6e5230'), n.mat('MULTIPLY', n.faixa(fi, .52, .66), .45)); c = n.mist(c, lin('4a3420'), n.mat('MULTIPLY', mo_, .80)); PAPM = n.fim(c, n.mist(.94, .70, mo_), n.relevo(n.mat('ADD', n.mat('MULTIPLY', on, n.mist(.10, .55, mo_)), n.mat('MULTIPLY', fi, .3)), .0009, .8))      # molhado, a onda da fibra marca a capa
PAPC = plano('miolo_papelao', '6b4d2c', .95, .0004)
def onda(p0, p1, no, up, esp=.0042, passo=.0075):      # o corte: duas capas e a onda no meio
    p0, p1, no, up = [np.asarray(q, float) for q in (p0, p1, no, up)]; L = np.linalg.norm(p1 - p0); m = max(8, int(L / passo * 8)); t = np.linspace(0, 1, m); w = np.sin(t * L / passo * TAU) * esp * .42; P = p0 + (p1 - p0) * t[:, None] + no * w[:, None]; k = np.arange(m - 1)
    for a, b in ((P - no * .00045, P + no * .00045),): V = np.concatenate([a, b, a - up * .010, b - up * .010]); F = [(i, i + 1, m + i + 1, m + i) for i in k] + [(i, 2 * m + i, 2 * m + i + 1, i + 1) for i in k] + [(m + i, m + i + 1, 3 * m + i + 1, 3 * m + i) for i in k]; poe(malha('onda', V, F, PAPC, V[:, :2]))
def papelao():      # caixa de fruta desmontando: aresta viva, aba vincada, um canto rasgado, fundo encharcado
    w, d, h, e = .42, .31, .27, .0042
    def mole(V): V = np.array(V, float); k = np.clip(V[:, 2] / h, 0, 1.2); V[:, 2] -= .030 * ss(.02, .20, V[:, 0]) * k ** 2; V[:, 0] += .010 * k * np.sin(V[:, 1] * 9 + 1); V[:, 1] += .008 * k * np.sin(V[:, 0] * 7); return V
    for q, (a, L, o, cai_, ras) in enumerate(((0, w, d / 2, 2.15, .0), (PI / 2, d, w / 2, 2.75, .9), (PI, w, d / 2, .75, .0), (-PI / 2, d, w / 2, 1.75, .0))):
        c, s = math.cos(a), math.sin(a); G3 = lambda x, y, z: (x * c - y * s, x * s + y * c, z); no = np.array([s, -c, 0.])
        def corpo(u, t, f=0.): x = (u - .5) * (L - .001); return np.stack(G3(x, -o - f + 0 * x, h * t + 0 * x), -1)
        for f, vira in ((0, 1), (-e, -1)): V, F, U = grade(20, 16, lambda u, t: tuple(np.moveaxis(corpo(u, t, f), -1, 0))); poe(malha('pano', mole(V), F[::1] if vira > 0 else [k[::-1] for k in F], PAPM, U * (L, h)))
        ab = .145; sc, cc = math.sin(cai_), math.cos(cai_); borda = lambda u: ab * (1 - .035 * np.sin(u * 5)) if ras == 0 else ab * np.clip(.35 + 1.1 * u + .10 * np.sin(u * 37) + .06 * np.sin(u * 91), .1, 1)      # rasgo no canto
        def aba(u, t, f=0.): x = (u - .5) * (L - .012 - .03 * t); b = borda(u) * t; return np.stack(G3(x, -o - b * sc - f * cc, h + b * cc - f * sc + .004 * np.sin(u * 6) * t), -1)
        for f, vira in ((0, 1), (-e, -1)): V, F, U = grade(40, 12, lambda u, t: tuple(np.moveaxis(aba(u, t, f), -1, 0))); poe(malha('aba', mole(V), F if vira > 0 else [k[::-1] for k in F], PAPM, U * (L, ab)))
        us = np.linspace(0, 1, 2 if ras == 0 else 14)
        for u0, u1 in zip(us, us[1:]): A, B, A2 = [mole(np.array([aba(np.array(x_), np.array(y_), -e / 2)]))[0] for x_, y_ in ((u0, .999), (u1, .999), (u0, .90))]; up = A - A2; up /= np.linalg.norm(up) + 1e-9; n3 = np.cross(B - A, up); n3 /= np.linalg.norm(n3) + 1e-9; onda(A, B, n3, up)
        for ux in (0, 1): V, F, U = grade(1, 10, lambda s_, t: tuple(np.moveaxis(aba(np.full_like(t, float(ux)), t, 0) * (1 - s_[..., None]) + aba(np.full_like(t, float(ux)), t, -e) * s_[..., None], -1, 0))); poe(malha('lateral', mole(V), F, PAPC, U))
    chapa3('fundo', lambda s, t: ((s - .5) * w, (t - .5) * d, .003 + .0015 * np.sin(s * 9)), 10, 8, PAPM); tb = plano('fita_marrom', '8a6a3e', .35); V, F, U = grade(24, 4, lambda s, t: ((s - .5) * (w - .004), -d / 2 - .0012 + 0 * s, h * .46 + .05 * (t - .5) + 0 * s)); poe(malha('fita_caixa', mole(V), F, tb, U))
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
