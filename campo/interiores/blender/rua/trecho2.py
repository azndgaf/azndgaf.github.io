# Trecho 2: o Hotel Palácio Novo e o orelhão. O porteiro cochilou, o hóspede da mala ainda não chegou. (roda dentro de monta.py)
pano('parede_faixa', -5.70, -1.1, 3.36, 5.2, 0, 0, 2048, 762, -5.78, -1.1, 3.36, 5.2, 'tb')
HX0, HX1, HZ, HT, HF = -5.44, -1.22, .345, 3.24, -8.375      # vão, piso, teto, fundo
# ---------------- materiais só daqui
def pedra_polida(nome, a, b, c_, esc=150): n = Nos(nome); P = n.geo('Position'); v = n.ruido(esc, P, 3, .7); v2 = n.vor(esc * .8, P, 'F1', 'Color'); c = n.mist(lin(a), lin(b), n.faixa(v, .42, .60)); c = n.mist(c, lin(c_), n.faixa(n.eixo(v2, 0), .80, .86)); s = n.ruido(3, P, 7, .6); c = n.mist(c, lin('231c18'), n.mat('MULTIPLY', n.faixa(n.fresta(.05), .85, .3), .7)); return n.fim(n.mist(c, (0, 0, 0, 1), .15 * MOLH), n.faixa(s, .35, .7, .10, .34), n.relevo(n.ruido(60, P, 4), .0003, .4))
GRV = pedra_polida('granito_vinho', '4a1c1a', '6a2f28', '1c1212'); ARG = plano('argamassa', '8a8172', .92, .002); GRC = pedra_polida('granito_cinza', '77736c', '948f86', '2e2c2a')
LATV = metal('latao_velho', '8f743c', .34, .15); ALUM = metal('aluminio_porta', '9a9c9b', .30, .1); CORM = plano('couro_mala', '6a3d1e', .42, .0008); LONV = plano('caixa_vermelha', '6e1518', .30, Coat_Weight=.3); OPAL = Nos('aceso_globo'); OPAL.b.inputs['Emission Color'].default_value = (.93, 1, .97, 1); OPAL = OPAL.fim((.9, .92, .9, 1), .25, Emission_Strength=6.)
NEON = Nos('aceso_neon'); NEON.b.inputs['Emission Color'].default_value = (1, .09, .05, 1); NEON = NEON.fim((.9, .2, .15, 1), .2, Emission_Strength=12.); NEOF = Nos('neon_fraco'); NEOF.b.inputs['Emission Color'].default_value = (1, .07, .04, 1); NEOF = NEOF.fim((.6, .12, .1, 1), .2, Emission_Strength=1.6); MORTO = plano('neon_morto', '8a8478', .15)
# ---------------- piso e pórtico: placas de granito, uma caiu e mostra a cola
CJ = 'pedra'
def piso(s, t): x = HX0 - .02 + (HX1 - HX0 + .04) * s; pe = np.interp(x, np.linspace(HX0 - .02, HX1 + .02, 40), [zc(q, -9.18) - .03 for q in np.linspace(HX0 - .02, HX1 + .02, 40)]); y = np.where(t < .6, HF + (-9.145 - HF) * t / .6, -9.145 - .014 * np.sin(np.clip((t - .6) / .08, 0, 1) * PI / 2)); ga = .008 * np.exp(-((x + 3.33) / .5) ** 2) * ss(.35, .6, t); z = np.where(t < .6, HZ - ga, HZ - ga - .014 * (1 - np.cos(np.clip((t - .6) / .08, 0, 1) * PI / 2))); k = np.clip((t - .68) / .32, 0, 1); return x, y, np.where(t > .68, z + (pe - z) * k, z)
V, F, U = grade(260, 40, piso); poe(malha('piso_hotel', V, [f[::-1] for f in F], GRC, U)); [bloco(.004, .74, .0012, .0003, ARG, T(x, -8.76, HZ - .0005)) for x in np.arange(HX0 + .6, HX1, .6)]
def placa(x0, x1, z0, z1, y, mt, sem, e=.028): V, F, U = almofada(x1 - x0 - .003, z1 - z0 - .003, e, .0022, 3); a = rnd(sem).normal(size=3) * .0012; poe(malha('placa_granito', V, F, mt, U), M=T((x0 + x1) / 2, y + e, (z0 + z1) / 2, PI / 2 + a[0], a[1], 0))
for lado, (x0, x1) in enumerate(((-5.66, HX0), (HX1, -1.03))):
    zs = [zc((x0 + x1) / 2, -9.13) - .03, .95, 1.62, 2.28, 2.94, HT]
    for k, (a, b) in enumerate(zip(zs, zs[1:])):
        if lado == 1 and k == 1:      # a que caiu: cola penteada e um canto que ficou
            chapa3('cola', lambda s, t: (x0 + (x1 - x0) * s, -9.099 - .0035 * (np.sin((s * .6 + t) * 190) > .2) - .004 * ondas(np.stack([s * 3, t * 3, 0 * s], -1), 2, 2), a + (b - a) * t), 60, 160, ARG); placa(x0, x0 + .09, b - .13, b, -9.135, GRV, 5); continue
        placa(x0, x1, a, b, -9.135, GRV, k + lado * 9)
    xi = HX0 if lado == 0 else HX1; chapa3('retorno', lambda s, t: (xi + 0 * s, -9.13 + (HF + 9.13) * (s if lado == 0 else 1 - s), HZ - .02 + (HT - HZ + .02) * t), 8, 24, GRV)
xs = [-5.66, -4.75, -3.8, -2.9, -1.95, -1.03]; [placa(a, b, HT, 3.455, -9.135, GRV, 40 + i) for i, (a, b) in enumerate(zip(xs, xs[1:]))]; TETO = plano('teto_hotel', 'b3ac9c', .85, .0012); chapa3('teto', lambda s, t: (HX0 + (HX1 - HX0) * s, -9.13 + (HF + 9.13) * t, HT + .010 * np.exp(-((s - .8) / .1) ** 2 - ((t - .4) / .3) ** 2) * -1), 40, 10, TETO)
# ---------------- porta e vitrô de alumínio, vidro jateado aceso por trás
CJ = 'ferro'; B0, B1 = HX0 + .01, HX1 - .01; mx_ = [B0, B0 + 1.05, (B0 + B1) / 2, B1 - 1.05, B1]
def perfil(x0, z0, x1, z1, w=.045, d=.05, y=HF - .012, m=ALUM): L = math.hypot(x1 - x0, z1 - z0) + w * .9; V, F, U = ripa(L, d, w, .004, 6, 2, .0004); poe(malha('perfil', V, F, m, U), M=T((x0 + x1) / 2, y, (z0 + z1) / 2, 0, PI / 2 if abs(x1 - x0) < 1e-6 else 0))
[perfil(x, HZ + .02, x, HT - .02) for x in (mx_[0] + .02, mx_[1], mx_[3], mx_[4] - .02)]; [perfil(B0 + .02, z, B1 - .02, z) for z in (HT - .03, 2.50)]; perfil(mx_[0], HZ + .035, mx_[1], HZ + .035, .07); perfil(mx_[3], HZ + .035, mx_[4], HZ + .035, .07)
for a, b in ((mx_[1] + .03, mx_[2] - .004), (mx_[2] + .004, mx_[3] - .03)): [perfil(x, HZ + .03, x, 2.46, .06, .04, HF - .03) for x in (a + .03, b - .03)]; [perfil(a + .03, z, b - .03, z, h_, .04, HF - .03) for z, h_ in ((2.44, .06), (HZ + .07, .11))]
for s in (-1, 1): x = mx_[2] + s * .075; tubo([(x, HF - .05, 1.22), (x, HF - .105, 1.235), (x, HF - .108, 1.45), (x, HF - .105, 1.665), (x, HF - .05, 1.68)], .011, LATV, 8, 14)
casca('vidro_jateado', *grade(20, 14, lambda s, t: (B0 + (B1 - B0) * s, HF - .012 + 0 * s, HZ + .02 + (HT - HZ - .04) * t)), 'T_rua_vidro', 'T_rua_vidro_brilho.jpg')
CJ = 'papel'; TAB = im_('tabela_diaria', 'tabela.png', .35); chapa3('tabela', lambda s, t: ((s - .5) * .27, 0 * s, (t - .5) * .36), 6, 8, TAB, T(HX0 + .56, HF - .0165, 1.62, 0, .015)); chapa3('adesivo', lambda s, t: ((s - .5) * .10, 0 * s, (t - .5) * .13), 4, 4, im_('panfleto', 'panfleto.png', .6), T(mx_[2] + .32, HF - .0165, .62, 0, -.06))
CAPA = im_('capacho', 'capacho.jpg', .9); chapa3('capacho', lambda s, t: (-3.33 + (s - .5) * .92, -8.72 + (t - .5) * .44, HZ + .011 + .010 * np.exp(-((s - 1) / .06) ** 2) * t + .0025 * np.sin(s * 14)), 30, 14, CAPA)
# globo do teto, com bicho dentro
CJ = 'ferro'; lathe([(0, 0), (.115, 0), (.118, -.012), (.10, -.03)], 32, ALUM, T(-3.33, -8.76, HT - .002), c=0); CJ = 'aceso'; lathe([(.10, -.028), (.135, -.055), (.140, -.09), (.105, -.135), (.05, -.155), (0, -.158)], 40, OPAL, T(-3.33, -8.76, HT)); CJ = 'pedra'; [bloco(.006, .003, .002, .0008, PRETO, T(-3.33 + .05 * math.cos(a) * r_, -8.76 + .05 * math.sin(a) * r_, HT - .1605)) for a, r_ in zip(g.uniform(0, 6, 9), g.uniform(.1, 1, 9))]
# ---------------- letreiro e o neon na vertical: o T queimou
LX0, LX1, LZ0, LZ1, LY = -5.51, -1.62, 3.485, 4.175, -9.300; casca('letreiro_face', *grade(24, 6, lambda s, t: (LX0 + .02 + (LX1 - LX0 - .04) * s, LY + .004 - .006 * np.sin(PI * s) * np.sin(PI * t), LZ0 + .02 + (LZ1 - LZ0 - .04) * t)), 'T_rua_letreiro', 'T_rua_letreiro_brilho.jpg'); CJ = 'ferro'
for a, b in (((LX0, LZ0), (LX1, LZ0)), ((LX0, LZ1), (LX1, LZ1)), ((LX0, LZ0), (LX0, LZ1)), ((LX1, LZ0), (LX1, LZ1))): vert = a[0] == b[0]; L = abs(b[0] - a[0]) + abs(b[1] - a[1]) + .03; V, F, U = ripa(L, .215, .030, .004, 12, 2, .0008); poe(malha('moldura', V, F, ALUM, U), M=T((a[0] + b[0]) / 2, -9.200, (a[1] + b[1]) / 2, 0, PI / 2 if vert else 0)); V, F, U = ripa(L - .02, .010, .034, .003, 12, 2, .0004); poe(malha('fecho', V, F, ALUM, U), M=T((a[0] + b[0]) / 2 + (0 if not vert else .012 * (1 if a[0] == LX0 else -1)), -9.305, (a[1] + b[1]) / 2 + (0 if vert else .012 * (1 if a[1] == LZ0 else -1)), 0, PI / 2 if vert else 0))
NX, NY0, NY1, NZ0, NZ1 = -1.36, -9.22, -9.74, 3.22, 5.30; bloco(.20, NY0 - NY1, NZ1 - NZ0, .010, LONV, T(NX, (NY0 + NY1) / 2, NZ0), 'caixa_neon', 4); [tubo([(NX, -9.09, z), (NX, NY0 + .01, z)], .018, FERRO, 3, 10) for z in (3.6, 5.0)]
GL = {'H': [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .52), (1, .52)]], 'O': [[(.5 + .5 * math.cos(a), .5 + .5 * math.sin(a)) for a in np.linspace(.2, TAU - .05, 26)]], 'T': [[(0, 1), (1, 1)], [(.5, 1), (.5, 0)]], 'E': [[(1, 1), (0, 1), (0, 0), (1, 0)], [(0, .52), (.8, .52)]], 'L': [[(0, 1), (0, 0), (1, 0)]]}
for lado in (-1, 1):
    for k, ch in enumerate('HOTEL'):
        zb = NZ1 - .12 - (k + 1) * .385 + .06; y0 = (NY0 + NY1) / 2; f = lambda p: (NX + lado * .122, y0 + lado * (p[0] - .5) * -.27 * -1, zb + p[1] * .27); CJ = 'aceso' if ch != 'T' else 'ferro'; m = NEON if ch in 'HOL' else NEOF if ch == 'E' else MORTO
        for li in GL[ch]:
            q = [f(p) for p in li]; tubo(q if len(q) > 5 else sum([[tuple(np.array(a) + (np.array(b) - a) * t) for t in (0, .06, .5, .94)] for a, b in zip(q, q[1:])], []) + [q[-1]], .0062, m, 2, 8)
        CJ = 'ferro'; [bloco(.008, .008, .022, .002, BRANCO, T(NX + lado * .100, y0 + dy, zb + dz, 0, lado * PI / 2)) for dy, dz in ((-.10, .02), (.10, .25))]
fio([(NX - .02, -9.72, NZ0 + .02), (NX - .05, -9.70, NZ0 - .09), (NX - .03, -9.5, NZ0 - .05), (NX, -9.30, NZ0 + .02)], .004)
# ---------------- fiação que vem da Quitanda, ar-condicionado velho pingando, interfone
CJ = 'ferro'
for k in range(6):
    z1 = 4.36 + k * .016; P = [(-1.1, -9.125 - .006 * (k % 3), 4.20 + k * .016 + .012 * math.sin(k)), (-1.22, -9.130, 4.28 + k * .012)]
    for i, x in enumerate(np.arange(-1.6, -6.1, -.5)): P.append((x, -9.125 - .006 * (k % 3) - (.02 if i % 2 else 0) * g.random(), z1 + .012 * math.sin(i * 1.7 + k) - (.026 if i % 2 else 0) * (1 + g.random())))
    fio(P, .0035 + .0012 * (k % 3), FIOV if k == 2 else FIOP)
tubo([(-4.15, -9.118, 5.2), (-4.15, -9.118, 4.45), (-4.15, -9.12, 4.24)], .0135, GALV, 5, 14); fio([(-1.9, -9.13, 4.37), (-1.86, -9.15, 4.28), (-1.80, -9.16, 4.24), (-1.74, -9.2, 4.20)], .004)
bloco(.52, .34, .30, .02, BRANCO, T(-2.72, -9.32, 4.62), 'ar', 4); [bloco(.46, .006, .010, .002, plano('grade_ar', '8f8a7c', .5), T(-2.72, -9.494, 4.66 + k * .021)) for k in range(11)]; [tubo([(-2.72 + s * .22, -9.095, 4.40), (-2.72 + s * .22, -9.46, 4.612)], .009, FERRO, 3, 8) for s in (-1, 1)]; [tubo([(-2.72 + s * .22, -9.095, 4.612), (-2.72 + s * .22, -9.48, 4.612)], .009, FERRO, 2, 8) for s in (-1, 1)]
bloco(.10, .19, .035, .006, ALUM, T(-1.13, -9.138, 1.50, PI / 2)); [lathe([(0, .004), (.006, .004), (.0075, 0)], 12, PRETO, T(-1.15 + .04 * (k % 2), -9.174, 1.44 + .022 * (k // 2), PI / 2), c=0) for k in range(8)]
# ---------------- tampa da rampa, mato, folha, bituca
for x, y, n_, h in [(-5.72, -9.13, 24, .10), (-4.05, -10.15, 14, .05), (-2.4, -10.15, 12, .045), (-1.05, -9.14, 16, .08), (-6.9, -9.14, 20, .09), (-8.3, -10.17, 18, .07), (-7.3, -9.55, 12, .04), (-3.99, -9.6, 9, .03), (-1.72, -9.98, 10, .03), (-5.0, -10.17, 12, .05), (-8.7, -9.3, 14, .06)]: moita(x, y, n_, h)
CJ = 'verde'
for k in range(150):
    w = g.random(); x, y = (g.uniform(-9.0, -1.2), -10.37 - g.exponential(.09) + float(DY(-5))) if w < .55 else (g.uniform(-9.0, -1.2), g.uniform(-10.12, -9.4)) if w < .75 else (g.uniform(-9, -1.2), -10.7 - g.exponential(1.2))
    if y < -15.3 or (y > -9.75 and -5.4 < x < -1.2): continue
    cai(x, y, g.uniform(.022, .034) if g.random() < .6 else g.uniform(.05, .08), [FO1, FO2, FO1, FO3][int(g.integers(4))], k)
CJ = 'papel'
def toco_cig(x, y, z): a = g.uniform(0, TAU); d = Vector((math.cos(a), math.sin(a), 0)); p = Vector((x, y, z + .0036)); L = g.uniform(.006, .02); [poe(malha('bituca', *varre([tuple(p + d * u), tuple(p + d * (u + (v - u) / 2) + Vector((0, 0, .0004))), tuple(p + d * v)], circ(.0036, 8))[:2], m)) for u, v, m in ((0, .021, FILT), (.0205, .0205 + L, BIT))]
for k in range(34): x, y = (-4.85 + g.normal() * .30, -9.75 + g.normal() * .16) if k < 16 else (g.uniform(-9, -1.2), -10.14 + g.normal() * .04); y = min(y, -9.33); toco_cig(x, y, zz(x, y))
PF = im_('panfleto2', 'panfleto.png', .6); papel_(-4.45, -9.95, .105, .15, .9, PF, .004, 3); papel_(-7.6, -10.55, .105, .15, 2.1, PF, .004, 4); papel_(-5.05, -9.50, .105, .15, -.5, PF, .003, 6)
# ================================================================ soltos
def noPiso(x, y, rz=0): return T(x, y, HZ - .008 * math.exp(-((x + 3.33) / .5) ** 2) * float(ss_(-8.9, -9.13, y)), 0, 0, rz)
def mala():      # mala de couro com cinta, etiqueta e canto de latão
    w, d, h = .62, .21, .42; bloco(w, d, h, .028, CORM, Matrix(), 'corpo', 6)
    for x in (-.18, .18): V, F, U = varre([(x, y, z) for y, z in ((-d / 2 - .002, .05), (-d / 2 - .003, .2), (-d / 2 - .003, .37), (-d / 2 + .03, h + .003), (0, h + .004), (d / 2 - .03, h + .003), (d / 2 + .003, .37), (d / 2 + .002, .05))], [(-.002, -.017), (.002, -.017), (.002, .017), (-.002, .017)], cima=(1, 0, 0)); poe(malha('cinta', V, F, plano('cinta', '3a2212', .5), U)); bloco(.045, .036, .005, .002, LATV, T(x, -d / 2 - .003, .30, PI / 2))
    tubo([(-.075, 0, h - .004), (-.07, 0, h + .028), (-.03, 0, h + .045), (.03, 0, h + .045), (.07, 0, h + .028), (.075, 0, h - .004)], .0095, plano('alca', '2a180d', .45), 6, 12)
    for x in (-1, 1):
        for y in (-1, 1): bloco(.05, .05, .05, .02, LATV, T(x * (w / 2 - .024), y * (d / 2 - .024), -.0008)); bloco(.05, .05, .05, .02, LATV, T(x * (w / 2 - .024), y * (d / 2 - .024), h - .0492))
    chapa3('friso', lambda s, t: ((s - .5) * (w + .001), -d / 2 - .0012 + 0 * s, h * .5 + .012 * (t - .5)), 2, 1, LATV); tubo([(.06, -.01, h + .04), (.10, -.06, h + .01), (.115, -d / 2 - .008, h - .05)], .0012, BRANCO, 5, 5); chapa3('etiqueta', lambda s, t: (.085 + .06 * s, -d / 2 - .007 - .004 * t, h - .145 + .095 * t), 2, 3, BRANCO)
GCH = Nos('guarda_chuva'); u = GCH.coord('UV'); GCHM = GCH.fim(GCH.mist(lin('12151d'), lin('20242f'), GCH.ruido(30, None, 4)), .32, GCH.relevo(GCH.ruido(300, None, 2), .0003, .4))
def guarda():      # aberto, secando de lado no piso
    M_ = T(0, 0, .462, PI / 2 + .42, 0, 0); n8 = 8
    def cap(u, v): a = u; k = np.abs(np.sin(a * n8 / 2)) ** .9; r = .50 * np.sin(v * 1.25) / math.sin(1.25) * (1 - .13 * k * v ** 2.2); z = .26 * np.cos(v * 1.25) - .08 - .030 * k * np.sin(v * PI * .8); return r * np.cos(a), r * np.sin(a), z
    V, F, U = bola(lambda u, v: cap(u, v * .999 + .001), 96, 18); poe(malha('pano', V, F, GCHM, U), M=M_); tubo([tuple(M_ @ Vector(p)) for p in ((0, 0, .22), (0, 0, -.1), (0, 0, -.38))], .0045, ALUM, 3, 8); tubo([tuple(M_ @ Vector(p)) for p in ((0, 0, -.36), (0, 0, -.45), (0, .02, -.49), (0, .055, -.50), (0, .08, -.475))], .0095, plano('cabo_gc', '3a2010', .3), 6, 10)
    for i in range(n8): a = i * TAU / n8; tubo([tuple(M_ @ Vector((.985 * p[0], .985 * p[1], p[2] - .004))) for v in (.02, .3, .6, .9, .995) for p in [cap(np.array(a), np.array(v))]], .0016, ALUM, 3, 5)
def cinzeiro(): lathe([(0, .004), (.13, 0), (.135, .008), (.05, .024), (.014, .04), (.011, .3), (.011, .56), (.02, .575), (.085, .585), (.092, .60), (.088, .602), (.078, .590), (0, .588)], 40, ALUM, Matrix(), c=4); [toco_cig(g.uniform(-.05, .05), g.uniform(-.05, .05), .589) for _ in range(7)]
SOLTO('mala', 9., 'couro', noPiso(-2.52, -8.56, .06), mala); SOLTO('guarda_chuva', .5, 'tecido', noPiso(-4.66, -8.93, .22), guarda); SOLTO('cinzeiro', 2.2, 'metal', noPiso(-1.42, -8.98), cinzeiro); CJ = 'solto'; CAPT = None
