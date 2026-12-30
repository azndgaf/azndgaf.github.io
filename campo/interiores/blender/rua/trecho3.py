# Trecho 3: a Cantina Tia Zuleika, fechada por luto, e o ponto de ônibus. Flor, vela, bilhete e um garrafão com dois copos. (roda dentro de monta.py)
pano('parede_faixa', -13.4, -5.70, 3.345, 5.2, 0, 0, 4096, 1070, -13.4, -5.70, 3.28, 5.2, 'etb'); pano('parede_esquerda', -13.4, -12.205, .38, 3.345, 0, 1086, 1080, 2717, -13.4, -12.16, .20, 3.32, 'd'); pano('parede_direita', -6.615, -5.70, .22, 3.345, 1096, 1086, 836, 2717, -6.66, -5.70, .20, 3.32, 'e')
KX0, KX1, KZ, KT = -12.21, -6.61, .705, 3.335; DA, DB = -9.93, -8.87      # vão, piso, teto; porta
def pedra_lisa(nome, a, b, veio): n = Nos(nome); P = n.geo('Position'); v = n.ruido(2.6, n.mapa(P, (1, 1.8, 1.8), (0, 0, 0), (.3, .5, .6)), 9, .66, .5); c = n.mist(lin(a), lin(b), n.faixa(n.mat('ABSOLUTE', n.mat('SUBTRACT', v, .5)), .016, .0, 0, .55)); s = n.ruido(4, P, 7, .6); c = n.mist(c, lin(veio), n.mat('MULTIPLY', n.faixa(s, .45, .7), .6)); c = n.mist(c, lin('1e1a15'), n.mat('MULTIPLY', n.faixa(n.fresta(.05), .85, .3), .7)); return n.fim(n.mist(c, (0, 0, 0, 1), .2 * MOLH), n.faixa(s, .35, .7, .22, .5), n.relevo(n.ruido(70, P, 5), .0008, .5))
MARM = pedra_lisa('marmore', 'b5b1a6', '8b8780', '857d6d'); VCAN = esmalte('verde_cantina', '1b3a2b', '274d39', .70, '5e4128', .42); MESC = madeira('madeira_escura', '3a2212', '5c3a20', .6, .45); LATV = metal('latao_velho', '8f743c', .34, .15)
n = Nos('xadrez'); u = n.coord('UV'); a, b = [n.mat('GREATER_THAN', n.mat('FRACT', n.mat('MULTIPLY', n.eixo(u, i), k)), .5) for i, k in ((0, 26), (1, 9))]; s_ = n.mat('MULTIPLY', n.mat('ADD', a, b), .5); c = n.mist(lin('cfc6b0'), lin('8e1c20'), s_); XAD = n.fim(n.mist(c, lin('4a4030'), n.mat('MULTIPLY', n.faixa(n.ruido(8, None, 6), .5, .75), .4)), .9, n.relevo(n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), 3000)), .0003, .4))
CORT = plano('cortina_vinho', '2c0f12', .92, .0008); PALH = madeira('palha', '8a6a34', 'b8924e', .5, .8); VGAR = plano('garrafa_verde', '101c10', .08); ROLH = plano('rolha', '8a6844', .8); CERA = Nos('cera'); CERA = CERA.fim(lin('d9d2bf'), .45, None, Subsurface_Weight=.0); CEL = Nos('vidro_celofane'); CELM = CEL.fim((.9, .92, .95, 1), .08, None, Alpha=.16); VIDR = Nos('vidro_fino'); VIDR = VIDR.fim((.8, .86, .84, 1), .04, None, Alpha=.14); FLAM = Nos('aceso_chama'); FLAM.b.inputs['Emission Color'].default_value = (1, .55, .17, 1); FLAM = FLAM.fim((1, .7, .3, 1), .5, Emission_Strength=14.)
def petala(nome, a, b): n = Nos(nome); p = n.por_peca(); c = n.mist(lin(a), lin(b), n.ruido(40, p, 4)); return n.fim(c, .55, None, Subsurface_Weight=.05, Subsurface_Scale=.002)
PB, PA, PV = petala('petala_branca', 'd8d4c6', 'b8b29c'), petala('petala_amarela', 'c99a26', 'a87414'), petala('petala_vinho', '7a1524', '520c18'); VTAL = petala('talo_verde', '3d5a26', '2a4018')
# ---------------- soleira de mármore, painel de tábua, caixilho e porta recuada
CJ = 'pedra'
def soleira(s, t): x = KX0 + (KX1 - KX0) * s; pe = np.interp(x, np.linspace(KX0, KX1, 60), [zc(q, -9.37) - .03 for q in np.linspace(KX0, KX1, 60)]); ga = .012 * np.exp(-((x + 9.40) / .34) ** 2); y = np.where(t < .55, -8.60 - .755 * t / .55, -9.355 - .012 * np.clip((t - .55) / .1, 0, 1)); z = np.where(t < .55, KZ - ga * ss(.2, .5, t), KZ - ga - .012 * np.clip((t - .55) / .1, 0, 1) ** 2); k = np.clip((t - .65) / .35, 0, 1); return x, y, np.where(t > .65, z + (np.minimum(pe, KZ - .06) - z) * k, z)
V, F, U = grade(320, 36, soleira); poe(malha('soleira', V, [f[::-1] for f in F], MARM, U))
CJ = 'ferro'      # tudo que é madeira pintada e ferragem vai neste conjunto
def pau(x0, z0, x1, z1, w, d, y, m=VCAN, sem=1): L = math.hypot(x1 - x0, z1 - z0); V, F, U = ripa(L, d, w, .004, 10, sem, .0012); poe(malha('pau', V, F, m, U), M=T((x0 + x1) / 2, y, (z0 + z1) / 2, 0, PI / 2 if abs(x1 - x0) < 1e-6 else 0))
pau(KX0 + .02, KT - .06, KX1 - .02, KT - .06, .10, .10, -9.01); JAN_ = [(KX0 + .02, DA - .06), (DB + .06, KX1 - .02)]
for a, b in JAN_:
    pau(a, 1.24, b, 1.24, .075, .15, -9.03, VCAN, 3); pau(a, KZ + .05, b, KZ + .05, .10, .07, -9.01, VCAN, 4); n_ = 3; xs = np.linspace(a, b, n_ + 1); [pau(x + (.035 if i == 0 else -.035 if i == n_ else 0), KZ, x + (.035 if i == 0 else -.035 if i == n_ else 0), KT - .1, .07, .08, -9.01, VCAN, 7 + i) for i, x in enumerate(xs)]; pau(a, 2.58, b, 2.58, .05, .07, -9.01, VCAN, 5)
    for i in range(int((b - a) / .098)): x = a + .05 + i * .098; V, F, U = ripa(.43, .094, .014, .003, 4, 60 + i, .001); poe(malha('tabua', V, F, VCAN, U), M=T(x, -9.004, 1.0, PI / 2, 0, 0) @ T(rz=PI / 2))
    CJ = 'vidro'; [chapa3('vidro', lambda s, t, p=p, q=q, z0=z0, z1=z1: (p + (q - p) * s, -9.012 + 0 * s, z0 + (z1 - z0) * t), 1, 1, VIDR) for p, q in zip(xs, xs[1:]) for z0, z1 in ((1.27, 2.56), (2.60, KT - .1))]; CJ = 'ferro'
    chapa3('fundo_tabua', lambda s, t: (a + (b - a) * s, -8.985 + 0 * s, KZ + .01 + .56 * t), 1, 1, CORT); [chapa3('lado_vitrine', lambda s, t, x_=x_: (x_ + 0 * s, -8.50 - .47 * s, 1.2 + 2.10 * t), 1, 1, CORT) for x_ in (a + .012, b - .012)]; chapa3('teto_vitrine', lambda s, t: (a + (b - a) * s, -8.50 - .47 * t, 3.235 + 0 * s), 1, 1, CORT)
    # vitrine rasa de verdade: xadrez a meia altura, cortina fechada no fundo, garrafa de palha, alho e salame
    CJ = 'toldo'; chapa3('xadrez', lambda s, t: (a + .05 + (b - a - .1) * s, -8.90 + .022 * np.sin(s * (b - a) * 34 + 2 * np.sin(s * 9)) * (1 - .35 * t), 1.27 + .66 * t + .006 * np.sin(s * (b - a) * 34) * (t < .05)), 220, 10, XAD); chapa3('fundo', lambda s, t: (a + (b - a) * s, -8.50 + .035 * np.sin(s * (b - a) * 22 + 1.5 * np.sin(s * 7)), 1.2 + 2.06 * t), 160, 8, CORT); CJ = 'ferro'
    tubo([(a + .02, -8.90, 1.945), ((a + b) / 2, -8.90, 1.940), (b - .02, -8.90, 1.945)], .007, LATV, 4, 10); [bloco(b - a - .06, .20, .022, .004, MESC, T((a + b) / 2, -8.66, z)) for z in (1.98,)]
    for i, x in enumerate(np.arange(a + .16, b - .1, .235)):
        x += g.normal() * .02; h = .9 + .2 * g.random()
        if i % 4 == 2 and h > .95: continue
        lathe([(0, 2.004), (.045, 2.003), (.056, 2.015), (.060, 2.06), (.052, 2.10), (.026, 2.145), (.0155, 2.175), (.0145, 2.245), (.017, 2.25), (.017, 2.262), (0, 2.263)], 24, VGAR, T(x, -8.66 + g.normal() * .015, 0), c=3); lathe([(.030, 2.003), (.049, 2.003), (.0605, 2.018), (.0645, 2.06), (.057, 2.10), (.050, 2.104)], 28, PALH, T(x, -8.66, 0), c=3)
    pau(a + .02, 3.12, b - .02, 3.12, .03, .03, -8.75, MESC, 9)
    for i, x in enumerate(np.arange(a + .3, b - .2, .42)):
        if i % 2: lathe([(0, 2.70), (.022, 2.71), (.031, 2.74), (.033, 2.86), (.030, 2.98), (.016, 3.02), (0, 3.025)], 18, plano('salame', '4a1f18', .6, .002), T(x, -8.75, 0)); tubo([(x, -8.75, 3.02), (x + .002, -8.75, 3.11)], .002, BRANCO, 2, 5)
        else:
            for k in range(11): q = 2.72 + k * .034; ang = k * 2.1; poe(malha('alho', *bola(lambda u, v: (.021 * np.sin(PI * v) * (1 + .08 * np.cos(6 * u)) * np.cos(u), .021 * np.sin(PI * v) * (1 + .08 * np.cos(6 * u)) * np.sin(u), .020 * np.cos(PI * v) + .010 * (1 - v) ** 4), 14, 8)[:2], BRANCO), M=T(x + .024 * math.cos(ang), -8.75 + .024 * math.sin(ang), q))
            tubo([(x, -8.75, 2.70), (x, -8.75, 3.11)], .006, PALH, 3, 6)
[pau(x, KZ, x, KT - .1, .09, .42, -8.86, VCAN, 20) for x in (DA - .01, DB + .01)]; YD = -8.74; pau(DA, 2.80, DB, 2.80, .07, .07, YD, VCAN, 21); CJ = 'vidro'; chapa3('vidro', lambda s, t: (DA + (DB - DA) * s, YD + 0 * s, 2.83 + .38 * t), 1, 1, VIDR); CJ = 'ferro'; chapa3('escuro', lambda s, t: (DA + (DB - DA) * s, YD + .10 + 0 * s, KZ + 2.55 * t), 1, 1, CORT)
for s in (-1, 1):
    a, b = ((DA + .05, -9.404) if s < 0 else (-9.396, DB - .05)); [pau(x, KZ + .012, x, 2.75, .085, .045, YD, VCAN, 30 + s) for x in (a + .043, b - .043)]; [pau(a + .08, z, b - .08, z, h_, .045, YD, VCAN, 33) for z, h_ in ((2.70, .09), (1.55, .10), (KZ + .10, .17))]; V, F, U = almofada(b - a - .19, .58, .022, .016, 4); poe(malha('almofada', V, F, VCAN, U), M=T((a + b) / 2, YD + .004, 1.195, PI / 2)); CJ = 'vidro'; chapa3('vidro', lambda q, t: (a + .08 + (b - a - .16) * q, YD - .004 + 0 * q, 1.60 + 1.06 * t), 1, 1, VIDR); CJ = 'toldo'
    n = Nos('renda' if s < 0 else 'renda2'); u = n.coord('UV'); f = n.vor(60, u, 'F1'); REN = n.fim(n.mist(lin('b9b19c'), lin('3a3226'), n.faixa(f, .28, .34)), .95); chapa3('renda', lambda q, t: (a + .08 + (b - a - .16) * q, YD + .035 + .010 * np.sin(q * 26), 1.60 + 1.06 * t), 60, 6, REN); CJ = 'ferro'
tubo([(-9.35, YD - .025, 1.60), (-9.35, YD - .07, 1.61), (-9.35, YD - .072, 1.78), (-9.35, YD - .025, 1.79)], .009, LATV, 6, 12); lathe([(0, .012), (.024, .010), (.028, 0)], 20, LATV, T(-9.35, YD - .022, 1.52, PI / 2))
# avental e colher de pau pendurados no puxador; coroa de flor com fita preta; o recado
CJ = 'toldo'; AVE = plano('avental', 'c9bfa6', .92, .0006); chapa3('avental', lambda s, t: (-9.35 + (s - .5) * (.13 + .17 * (1 - t) ** .7), YD - .082 - .016 * np.sin(s * 17) * (1 - .6 * t) - .012 * (1 - t), 1.22 + .47 * t - .03 * np.abs(s - .5) * (1 - t)), 40, 20, AVE); CJ = 'ferro'; tubo([(-9.31, YD - .10, 1.70), (-9.315, YD - .105, 1.55), (-9.32, YD - .112, 1.40)], .006, MESC, 4, 8); poe(malha('colher', *bola(lambda u, v: (.024 * np.sin(PI * v) * np.cos(u), .007 * np.sin(PI * v) * np.sin(u), .034 * np.cos(PI * v)), 18, 10)[:2], MESC), M=T(-9.322, YD - .114, 1.372))
CJ = 'verde'
def flor(M_, R, mt, n_=22, cam=3):
    Vs = []
    for c_ in range(cam):
        for i in range(n_ - c_ * 5):
            a = i * TAU / (n_ - c_ * 5) + c_ * .4 + g.normal() * .05; el = .25 + c_ * .42; L = R * (1 - c_ * .22) * g.uniform(.88, 1.08); V, F, U = grade(2, 4, lambda s, t: ((s - .5) * R * .30 * np.sin(PI * np.clip(t * .9 + .08, 0, 1)) ** .7, L * t, .10 * R * np.abs(s - .5) + .18 * L * t * t)); V = gira(V, T(0, 0, .002 * c_, 0, 0, a) @ T(rx=el)); Vs.append((V, F, U))
    V, F, U, _ = junta(Vs, 'f'); poe(malha('flor', V, F, mt, U), M=M_)
CO_ = (-9.72, YD - .055, 2.12)
for k in range(46): a = k * TAU / 46; r_ = .165 + g.normal() * .012; folha_(T(CO_[0] + r_ * math.cos(a), CO_[1] - g.uniform(0, .02), CO_[2] + r_ * math.sin(a), PI / 2 + g.normal() * .35, 0, 0) @ T(rz=a + g.uniform(.4, 1.9)), .085, .034, FO3 if k % 3 else VTAL, .25, k)
for k in range(13): a = k * TAU / 13; flor(T(CO_[0] + .165 * math.cos(a), CO_[1] - .030, CO_[2] + .165 * math.sin(a), PI / 2 + g.normal() * .3, 0, g.uniform(0, 6)), g.uniform(.030, .040), PB if k % 3 else PA, 16, 2)
CJ = 'toldo'; FIT = plano('fita_preta', '0e0d10', .35); chapa3('fita', lambda s, t: (CO_[0] + (s - .5) * .035 + .05 * t * t, CO_[1] - .045 - .006 * np.sin(t * 9), CO_[2] - .15 - .30 * t), 4, 20, FIT); chapa3('fita', lambda s, t: (CO_[0] + (s - .5) * .035 - .06 * t * t, CO_[1] - .040 + .006 * np.sin(t * 8), CO_[2] - .15 - .24 * t), 4, 20, FIT)
CJ = 'papel'; LUT = im_('recado_luto', 'luto.jpg', .7); chapa3('recado', lambda s, t: (-9.08 + (s - .5) * .21, YD - .030 - .008 * (1 - t) ** 3, 2.10 + (t - .5) * .27), 8, 12, LUT, None); BIL = im_('bilhete', 'bilhete.png', .7)
# ---------------- letreiro de chapa apagado, lâmpadas de pescoço, toldo recolhido
LX0, LX1, LZ0, LZ1, LY = -10.80, -8.02, 3.43, 4.31, -9.178; casca('letreiro_face', *grade(30, 10, lambda s, t: (LX0 + (LX1 - LX0) * s, LY - .004 * np.sin(PI * s * 3) * np.sin(PI * t) + .012 * np.exp(-((s - .97) / .04) ** 2 - ((t - .05) / .12) ** 2) * -1, LZ0 + (LZ1 - LZ0) * t)), 'T_rua_letreiro'); CJ = 'ferro'
for a, b in (((LX0, LZ0), (LX1, LZ0)), ((LX0, LZ1), (LX1, LZ1)), ((LX0, LZ0), (LX0, LZ1)), ((LX1, LZ0), (LX1, LZ1))): vert = a[0] == b[0]; L = abs(b[0] - a[0]) + abs(b[1] - a[1]) + .02; V, F, U = ripa(L, .075, .022, .003, 12, 2, .001); poe(malha('moldura', V, F, FERRO, U), M=T((a[0] + b[0]) / 2, -9.145, (a[1] + b[1]) / 2, 0, PI / 2 if vert else 0))
for x in (-10.2, -8.6): tubo([(x, -9.095, 4.50), (x, -9.30, 4.60), (x, -9.52, 4.62), (x, -9.62, 4.54)], .010, FERRO, 6, 10); lathe([(.022, .05), (.03, .035), (.075, -.02), (.085, -.05), (.082, -.05), (.07, -.02), (0, .02)], 28, VCAN, T(x, -9.63, 4.52, .55), c=3)
CJ = 'toldo'; n = Nos('lona_vinho'); u = n.coord('Object'); fx = n.mat('SINE', n.mat('MULTIPLY', n.eixo(n.geo('Position'), 0), TAU / .24)); c = n.mist(lin('6e1c20'), lin('b3a88a'), n.faixa(fx, -.05, .05)); c = n.mist(c, lin('2a241a'), n.mat('MULTIPLY', n.faixa(n.ruido(6, n.geo('Position'), 7, .65), .45, .75), .75)); LONV = n.fim(n.mist(c, (0, 0, 0, 1), .25 * MOLH), .45, n.relevo(n.ruido(30, n.geo('Position'), 4), .002, .6)); V, F, U = grade(260, 40, lambda s, t: (-12.24 + 2.28 * s, -9.255 - (.030 + .045 * t) * np.cos(t * TAU * 2.6) * (1 + .04 * np.sin(s * 40)) , 3.235 + (.030 + .045 * t) * np.sin(t * TAU * 2.6) - .012 * np.sin(PI * s))); poe(malha('toldo_enrolado', V, F, LONV, U)); chapa3('aba_toldo', lambda s, t: (-12.24 + 2.28 * s, -9.33 - .010 * np.sin(s * 60) * t, 3.232 - .012 * np.sin(PI * s) - (.10 + .05 * np.abs(np.sin(s * PI * 9.5)) ** .5) * t), 220, 8, LONV); CJ = 'ferro'
tubo([(-12.27, -9.255, 3.235), (-11.1, -9.255, 3.223), (-9.93, -9.255, 3.235)], .014, GALV, 8, 12); [tubo([(x, -9.095, 3.24), (x, -9.24, 3.235)], .012, FERRO, 2, 8) for x in (-12.262, -9.94)]; [tubo([(x, -9.10, 2.45), (x, -9.17, 2.47), (x, -9.185, 2.85), (x, -9.19, 3.13)], .009, FERRO, 6, 8) for x in (-12.255, -9.945)]
[tubo([(x + .10 * math.cos(a) * 0, -9.255 - .092 * math.cos(a), 3.232 + .092 * math.sin(a)) for a in np.linspace(0, TAU, 14)], .0035, plano('corda_toldo', '8a7a58', .9), 2, 6) for x in (-11.6, -10.7)]
# ---------------- gás, fiação, cano
GAM = esmalte('cano_gas', '9a7a1c', 'b08c28', .75, '4a2412', .45); GXX, GZ = -12.90, .98; CJ = 'pedra'; [bloco(b - a, d_ - c_, .13, .008, CONC, T(GXX + (a + b) / 2, -9.085, GZ + (c_ + d_) / 2, PI / 2), s=3) for a, b, c_, d_ in ((-.24, -.20, .02, .46), (.20, .24, .02, .46), (-.24, .24, .42, .47), (-.24, .24, 0, .04))]; CJ = 'ferro'; chapa3('fundo_gas', lambda s, t: (GXX - .2 + .4 * s, -9.13 + 0 * s, GZ + .04 + .38 * t), 2, 2, CORT); [tubo([(GXX - .2, -9.213, z), (GXX, -9.215, z + .001), (GXX + .2, -9.213, z)], .005, VCAN, 2, 6) for z in GZ + .06 + np.arange(9) * .042]; bloco(.17, .20, .06, .02, GALV, T(GXX, -9.14, GZ + .22, PI / 2)); tubo([(GXX + .10, -9.165, GZ + .44), (GXX + .10, -9.12, GZ + .52), (GXX + .10, -9.118, 2.0), (GXX + .10, -9.118, 2.95)], .011, GAM, 6, 12); [tubo([(GXX + .10 - .022, -9.095, z), (GXX + .10, -9.133, z), (GXX + .10 + .022, -9.095, z)], .003, FERRO, 5, 6) for z in (1.7, 2.6)]
for k in range(6):
    P = [(-6.1, -9.125 - .006 * (k % 3), 4.36 + k * .016 + .012 * math.sin(9 * 1.7 + k)), (-6.5, -9.13, 4.40 + k * .014)]
    for i, x in enumerate(np.arange(-7.0, -13.45, -.5)): P.append((x, -9.125 - .006 * (k % 3) - (.02 if i % 2 else 0) * g.random(), 4.70 + k * .016 + .012 * math.sin(i * 1.7 + k) - (.026 if i % 2 else 0) * (1 + g.random())))
    fio(P, .0035 + .0012 * (k % 3), FIOV if k == 2 else FIOP)
fio([(-8.6, -9.13, 4.70), (-8.62, -9.12, 4.62), (-8.6, -9.11, 4.52)], .004); fio([(-10.2, -9.13, 4.70), (-10.22, -9.12, 4.62), (-10.2, -9.11, 4.52)], .004); tubo([(-6.34, -9.118, 5.2), (-6.34, -9.118, 3.6), (-6.34, -9.118, 2.26)], .0135, GALV, 5, 14); bloco(.11, .11, .045, .006, CINZA, T(-6.34, -9.088, 2.20, PI / 2))
# ---------------- chão: mato, pétala que a água leva, folha, bituca do ponto
for x, y, n_, h in [(-13.35, -9.14, 22, .11), (-12.3, -9.24, 10, .05), (-6.2, -9.14, 18, .08), (-16.4, -10.2, 14, .05), (-14.6, -9.65, 10, .04), (-13.4, -9.9, 16, .06), (-10.6, -9.8, 22, .05), (-10.45, -9.72, 14, .04), (-11.8, -10.2, 12, .05), (-9.6, -10.18, 10, .04), (-15.4, -10.2, 9, .04)]: x > X0 + .05 and x < X1 - .05 and moita(x, y, n_, h)
CJ = 'verde'
for k in range(130):
    w = g.random(); x, y = (g.uniform(-17.0, -9.2), -10.42 - g.exponential(.08)) if w < .6 else (g.uniform(-17, -9.2), g.uniform(-10.15, -9.35)) if w < .8 else (g.uniform(-17, -9.2), -10.8 - g.exponential(1.2))
    if y > -15.3: cai(x, y, g.uniform(.022, .034) if g.random() < .6 else g.uniform(.05, .08), [FO1, FO2, FO1, FO3][int(g.integers(4))], k)
for k in range(120): x = -9.3 - g.exponential(1.0) if k < 60 else g.uniform(-10.4, -9.15); y = -10.41 - abs(g.normal()) * .07 if k < 60 else g.uniform(-10.05, -9.24); x > -16.9 and x < -9.12 and cai(x, y, g.uniform(.014, .024), [PB, PB, PA, PV][int(g.integers(4))], k)
CJ = 'papel'
def toco_cig(x, y, z): a = g.uniform(0, TAU); d = Vector((math.cos(a), math.sin(a), 0)); p = Vector((x, y, z + .0036)); L = g.uniform(.006, .02); [poe(malha('bituca', *varre([tuple(p + d * u), tuple(p + d * (u + (v - u) / 2) + Vector((0, 0, .0004))), tuple(p + d * v)], circ(.0036, 8))[:2], m)) for u, v, m in ((0, .021, FILT), (.0205, .0205 + L, BIT))]
for k in range(40): x, y = g.uniform(-16.9, -12.6), (-9.55 + g.normal() * .2 if k < 26 else -10.18 + g.normal() * .03); y = min(max(y, -10.25), -9.32); toco_cig(x, y, zz(x, y))
PF = im_('panfleto2', 'panfleto.png', .6); papel_(-13.9, -9.7, .105, .15, .9, PF, .004, 3); papel_(-15.8, -10.62, .105, .15, 2.1, PF, .004, 4)
# ================================================================ soltos: a homenagem
def sol(x, y, rz=0): return T(x, y, KZ - .012 * math.exp(-((x + 9.40) / .34) ** 2) * float(ss_(-8.87, -9.29, y)), 0, 0, rz)
def buque(mt, sem, n_=9):      # deitado: cone de celofane, talo, flor
    def f():
        gg = rnd(sem); global CJ
        for i in range(n_): a = gg.uniform(0, TAU); r_ = .075 * math.sqrt(gg.random()); p1 = Vector((.40 + gg.uniform(-.04, .05), r_ * math.cos(a), .085 + r_ * math.sin(a) * .85)); tubo([(0, .008 * math.cos(a), .028 + .008 * math.sin(a)), (.2, r_ * .4 * math.cos(a), .052 + r_ * .4 * math.sin(a)), tuple(p1)], .0024, VTAL, 4, 6); flor(Matrix.Translation(p1) @ Vector((1, r_ * 3 * math.cos(a), r_ * 3 * math.sin(a) + .2)).to_track_quat('Z', 'Y').to_matrix().to_4x4(), gg.uniform(.034, .044), mt[i % len(mt)], 18, 3); [folha_(T(.22 + .05 * k, r_ * .5 * math.cos(a), .06 + r_ * .5 * math.sin(a), 0, -.5, gg.uniform(-1.2, 1.2) - PI / 2), .07, .026, FO3, .2, k) for k in range(2)]
        V, F, U = grade(40, 14, lambda s, t: (.06 + .36 * t + .012 * np.sin(s * 40) * t, (.018 + .095 * t ** .8) * (1 + .06 * np.sin(s * TAU * 5 + t * 3)) * np.cos(s * TAU), .030 + .055 * t + (.018 + .080 * t ** .8) * (1 + .06 * np.sin(s * TAU * 5)) * np.sin(s * TAU))); V = np.array(V); V[:, 2] = np.maximum(V[:, 2], .002); poe(malha('papel_buque', V, F, PAPB, U)); tubo([(.07, .026 * math.cos(a), .036 + .026 * math.sin(a)) for a in np.linspace(0, TAU, 12)], .0045, FIT, 3, 6)
    return f
PAPB = plano('papel_buque', 'b9ab8c', .75, .001)
def vela(acesa, alt):
    def f():
        lathe([(0, .002), (.027, .001), (.030, .008), (.030, .165), (.0285, .167), (.0275, .163), (.0275, .010), (0, .008)], 28, VIDG, Matrix(), c=0); lathe([(0, alt), (.018, alt - .001), (.0268, alt + .004), (.0268, .0095), (0, .0095)], 24, CERA, Matrix(), c=0); tubo([(0, 0, alt - .001), (.001, 0, alt + .006), (.003, .001, alt + .011)], .0008, PRETO, 3, 5)
    return f
VIDG = Nos('copo_vermelho'); VIDG = VIDG.fim((.62, .03, .02, 1), .05, None, Alpha=.5)
def copo_vela(): lathe([(0, .002), (.027, .001), (.0305, .008), (.0300, .100), (.0312, .112), (.0296, .114), (.0284, .108), (.0278, .010), (0, .008)], 40, VIDG, Matrix(), c=3)      # vidro de verdade, a vela mora dentro
def cera_copo(alt, sem):
    def f():
        gg = rnd(sem); f1 = gg.uniform(0, 6); V, F, U = grade(72, 24, lambda s, t: (lambda u, r: (r * np.cos(u), r * np.sin(u), np.where(t < .5, .0125 + (alt - .0125) * t * 2 + .0012 * np.sin(2 * u + f1) * np.clip(t * 4 - 1, 0, 1), alt + .0012 * np.sin(2 * u + f1) - .0050 * np.sin(np.clip((t - .5) * 2.6, 0, 1) * PI / 2))))(s * TAU, np.where(t < .5, .0246, .0246 * (1 - (t - .5) * 2)))); poe(malha('cera_copo', V, F, CERA, U)); zb = alt - .0050; P_ = [(0, 0, zb - .002), (.0004, .0002, zb + .005), (.0014, .0004, zb + .010), (.0036, .0008, zb + .0135)]; tubo(P_, .00085, PRETO, 5, 8)
    return f
BRASA = plano('ponta_do_pavio', '7a2408', .7)
def cera_(acesa, alt, sem, R=.0235):      # vela de cera nua: cratera em cima, borda comida, escorrido com gota, poça na base
    def f():
        gg = rnd(sem); D_ = [(gg.uniform(0, TAU), gg.uniform(.10, .19), alt * gg.uniform(.35, 1.02), gg.uniform(.0016, .0034)) for _ in range(7)]; dA = lambda u, a: (u - a + PI) % TAU - PI; f1, f2 = gg.uniform(0, TAU, 2)
        borda = lambda u: alt + .0022 * np.sin(2 * u + f1) + .0014 * np.sin(5 * u + f2) - sum(.0042 * np.exp(-(dA(u, a) / (w * 1.5)) ** 2) for a, w, _, _ in D_)
        def fora(s, t):
            u = s * TAU; top = borda(u); z = top * t; r = R * (1 + .018 * np.sin(3 * u + f2) + .012 * np.sin(z * 260 + 2 * u)) + .0016 * np.exp(-((top - z) / .006) ** 2)
            for a, w, L, h in D_:      # cada escorrido afina descendo e acaba numa gota
                zf = np.maximum(alt - L, .001); q = dA(u, a + .10 * np.sin(z * 60 + a)); k = ss(zf - .003, zf + .004, z); wz = w * (.60 + .5 * np.clip((z - zf) / alt, 0, 1)); r = r + h * .75 * k * np.exp(-(q / wz) ** 2) + h * 1.15 * np.exp(-(q / (w * .95)) ** 2 - ((z - zf - .004) / .0055) ** 2)
            return r * np.cos(u), r * np.sin(u), z
        V, F, U = grade(104, 64, fora); poe(malha('cera_fora', V, F, CERA, U))
        def cratera(s, t): u = s * TAU; x, y, z = fora(s, np.ones_like(t)); k = 1 - t; m = np.clip(t / .16, 0, 1); return x * k, y * k, z + .0012 * np.sin(m * PI) - (z - alt + .0085) * (m * m * (3 - 2 * m)) + .0012 * ss(.75, 1, t)
        V, F, U = grade(104, 16, cratera); poe(malha('cera_cratera', V, F, CERA, U))
        RP = lambda u: R + .007 + .0045 * np.sin(2 * u + f2) + .003 * np.sin(3 * u + f1) + sum(.0075 * np.exp(-(dA(u, a) / .28) ** 2) for a, w, L, h in D_ if L > alt * .75)
        def poca(s, t): u = s * TAU; e = 1 - t; r = R * .90 + (RP(u) - R * .90) * t; return r * np.cos(u), r * np.sin(u), .0002 + .0034 * np.sqrt(np.clip(1 - t ** 5, 0, 1)) + .0035 * np.clip(1 - t * 3.2, 0, 1) ** 2
        V, F, U = grade(104, 12, poca); poe(malha('cera_poca', V, F, CERA, U))
        zb = alt - .0085; P_ = [(0, 0, zb - .002), (.0004, .0002, zb + .005), (.0014, .0004, zb + .010), (.0036, .0008, zb + .0135)] if acesa else [(0, 0, zb - .002), (.0006, .0004, zb + .004), (.0030, .0010, zb + .0072), (.0062, .0016, zb + .0070)]
        tubo(P_, .00085, PRETO, 5, 8)
        if acesa: poe(malha('brasa', *(lambda q: (q[0], q[1], BRASA, q[2]))(torno([(0, -.0010), (.0009, -.0004), (.0010, .0003), (0, .0011)], 8))), M=T(*P_[-1]))
    return f
def crisantemo(mt, sem):
    def f():
        gg = rnd(sem); lathe([(0, .002), (.052, 0), (.066, .11), (.071, .112), (.071, .125), (.062, .125), (.060, .112), (0, .108)], 32, plano('vaso_barro', '6b3a24', .8, .001), Matrix(), c=0)
        for i in range(24): a, r_ = gg.uniform(0, TAU), .11 * math.sqrt(gg.random()); h = .23 + .05 * (1 - (r_ / .11) ** 2) + gg.normal() * .008; p = (r_ * math.cos(a), r_ * math.sin(a), h); tubo([(p[0] * .3, p[1] * .3, .11), (p[0] * .7, p[1] * .7, .18), p], .0018, VTAL, 3, 5); flor(T(*p) @ T(rx=-p[1] * 5, ry=p[0] * 5), gg.uniform(.024, .031), mt, 16, 3); folha_(T(p[0] * .8, p[1] * .8, .17, -.2, 0, a - PI / 2), .06, .03, FO3, .3, i)
    return f
def garrafao(): lathe([(0, .004), (.105, 0), (.122, .015), (.126, .06), (.122, .20), (.095, .265), (.045, .315), (.024, .335), (.022, .385), (.027, .388), (.027, .402), (0, .403)], 40, VGAR, Matrix(), c=5); lathe([(.10, .001), (.1275, .015), (.1315, .06), (.1275, .17), (.123, .178)], 48, PALH, Matrix(), c=4); chapa3('rotulo', lambda s, t: (.1285 * np.sin((s - .5) * 1.25), -.1285 * np.cos((s - .5) * 1.25), .185 + .062 * t - .006 + .0 * s), 14, 6, im_('rotulo', 'rotulo.png', .6)); tubo([(.024, 0, .33), (.05, 0, .345), (.062, 0, .31), (.10, 0, .255)], .006, PALH, 5, 8)
VC_ = Nos('copo_vidro'); VC_ = VC_.fim((.85, .9, .88, 1), .04, None, Alpha=.22); VIN = plano('vinho', '2a0509', .06)
def copo_(cheio):
    def f(): V, F, U = bola(lambda u, v: (lambda k, r: (r * np.cos(u), r * np.sin(u), .088 * k))(np.interp(v, [0, .5, .55, 1], [0, 1, 1, .08]), np.interp(v, [0, .5, .55, 1], [.0245, .034, .0315, .021]) * (1 + .02 * np.cos(14 * u))), 70, 20); poe(malha('copo', V, F, VC_, U))
    return f
for i, (x, y, rz, mt) in enumerate(((-9.05, -8.97, 3.05, [PB, PV]), (-7.52, -9.215, 3.08, [PV, PB]), (-10.5, -9.235, -.02, [PA]))): x > -13 and SOLTO(f'buque_{i + 1}', .35, 'planta', T(0, 0, 0) @ sol(x, y, rz), buque(mt, 60 + i))
SOLTO('crisantemo_1', 1.1, 'planta', sol(-9.745, -8.90, .3), crisantemo(PB, 71)); SOLTO('crisantemo_2', 1.1, 'planta', sol(-8.98 + .02, -9.10 + .02, 1.), crisantemo(PA, 72)) if 0 else None; SOLTO('crisantemo_2', 1.1, 'planta', chao(-8.72, -9.56, .8, .06), crisantemo(PA, 72))
VL = [(-9.56, -8.835, 1, .125), (-9.575, -8.93, 1, .088), (-9.60, -9.025, 1, .056), (-9.13, -9.23, 0, .044), (-9.665, -9.15, 2, .030), (-9.04, -9.17, 2, .052), (-9.99, -9.20, 2, .044)]      # 1 acesa, no recuo da porta; 0 a chuva apagou; 2 acesa dentro do copo de vidro vermelho, que segura a chuva
for i, (x, y, ac, al) in enumerate(VL):
    SOLTO(f'vela_{i + 1}', .45 if ac < 2 else .12, 'cera', sol(x, y, i), cera_copo(al, 90 + i) if ac == 2 else cera_(ac, al, 90 + i)); ac == 2 and SOLTO(f'copo_vela_{i + 1}', .16, 'vidro', sol(x, y, i), copo_vela, 'vidro_vela')
    if ac: CJ = 'aceso'; p = sol(x, y).translation; al = al + .0035 * (ac == 2); q = torno([(0, .0), (.0020, .0012), (.0034, .0045), (.0037, .0080), (.0029, .0135), (.0015, .0190), (.0005, .0228), (0, .0245)], 20); poe(malha('chama', q[0], q[1], FLAM, q[2]), M=T(p.x + .0012 * math.cos(i), p.y + .0012 * math.sin(i), p.z + al - .0015, .05 * math.sin(i * 2.), .05))
SOLTO('garrafao', 5.2, 'vidro', sol(-8.40, -9.212, .5), garrafao); SOLTO('copo_cheio', .25, 'vidro', sol(-8.20, -9.20), copo_(1), 'vidro'); SOLTO('copo_vazio', .12, 'vidro', sol(-8.62, -9.20), copo_(0), 'vidro'); SOLTO('copo_vinho', .10, 'liquido', sol(-8.20, -9.20), lambda: lathe([(0, .060), (.0288, .060), (.0225, .010), (0, .009)], 20, VIN, Matrix(), c=0)); CJ = 'papel'
chapa3('bilhete', lambda s, t: (-9.30 + (s - .5) * .105, -9.13 + (t - .5) * .14, KZ - .012 * np.exp(-((-9.30 + (s - .5) * .105 + 9.40) / .34) ** 2) * ss_(-8.87, -9.29, -9.13 + (t - .5) * .14) + .0015 + .003 * np.sin(s * 5) * t), 8, 8, BIL); chapa3('bilhete', lambda s, t: (-8.93 + (s - .5) * .10 + .02 * t, -9.26 + (t - .5) * .13, KZ - .0045 + .0060 + .003 * np.sin(s * 6)), 8, 8, BIL); CJ = 'solto'; CAPT = None
