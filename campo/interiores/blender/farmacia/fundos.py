# Os fundos: estoque, sala do farmacêutico, escritório com cofre e a saída para a viela
YB, XD, YM = YF + .125, -1.71, 10.81; PASS = (.10, .95, 2.08)      # começo dos fundos; parede entre estoque e salas; parede entre sala e escritório; vão entre as duas
CAL = parede_m('caiacao', 'c3c1b2', 'cfcdbf', 'a9b0a2', (((-5.9, 12.9, 2.6), 1.0), ((3.6, 12.6, .2), .7), ((-1.7, 11.4, 3.3), .6)), None, False); SAL = parede_m('parede_da_sala', 'c4cbc3', 'd0d5cc', 'a9b0a2', (((3.6, 10.7, 3.3), .7),), '7f9a98', False)
n = Nos('cimento_liso'); P = n.coord(); a1, a2, a3 = n.ruido(1.3, P, 6, .6), n.ruido(7, P, 7, .62), n.ruido(70, P, 5, .6); c = n.mist(lin('77736a'), lin('8d897f'), n.faixa(a1, .32, .68)); c = n.mist(c, lin('5a554c'), n.mat('MULTIPLY', n.faixa(a2, .50, .74), .5)); c = n.mist(c, lin('2a251f'), n.mat('MULTIPLY', n.faixa(n.fresta(.16), .85, .25), .6)); tr_ = n.mat('MULTIPLY', n.faixa(n.vor(.7, n.mapa(P, d=(1.1, .4, 0)), 'DISTANCE_TO_EDGE'), .004, 0), n.faixa(a1, .48, .55)); c = n.mist(c, lin('332e28'), n.mat('MULTIPLY', tr_, .8)); CIM = cj(n.fim(c, n.faixa(a2, .3, .7, .48, .78), n.relevo(n.mat('SUBTRACT', n.mat('ADD', n.mat('MULTIPLY', a3, .3), n.mat('MULTIPLY', a2, .5)), tr_), .0018, .7)), 'chao')
pe_('fundos_piso'); V, F, U = grade(48, 24, lambda s, t: (X0 + s * (X1 - X0), YF - .01 + t * (YE - YF + .01), -.002 + .0008 * ondas(np.stack([s * 10, t * 5, 0 * s], -1), 2, 7))); poe(malha('piso_fundos', V, F, CIM, U))
pe_('fundos_parede')
def parede2(o, d, nn, L, furos=(), m=CAL):      # furos: (s0, s1, altura)
    s = 0.
    for a, b, h in sorted(furos): a - s > .02 and pano((o[0] + d[0] * s, o[1] + d[1] * s), d, nn, a - s, 0, PD, 'parede_fundos', m); pano((o[0] + d[0] * a, o[1] + d[1] * a), d, nn, b - a, h, PD, 'parede_fundos', m); s = b
    pano((o[0] + d[0] * s, o[1] + d[1] * s), d, nn, L - s, 0, PD, 'parede_fundos', m)
pe_1, ps_1 = PORTA_ESTOQUE, PORTA_SALA
parede2((X0, YB), (1, 0), (0, 1), XD - .07 - X0, [(pe_1[0] - .045 - X0, pe_1[1] + .045 - X0, pe_1[2] + .06)]); parede2((XD + .07, YB), (1, 0), (0, 1), X1 - XD - .07, [(ps_1[0] - .045 - XD - .07, ps_1[1] + .045 - XD - .07, ps_1[2] + .06)], SAL)
parede2((X0, YB), (0, 1), (1, 0), YE - YB); parede2((X1, YB), (0, 1), (-1, 0), YM - YB, (), SAL); parede2((X1, YM), (0, 1), (-1, 0), YE - YM, [(FUGA[0] - YM, FUGA[1] - YM, 2.12)]); parede2((X0, YE), (1, 0), (0, -1), X1 - X0); parede2((XD - .07, YB), (0, 1), (-1, 0), YE - YB); parede2((XD + .07, YB), (0, 1), (1, 0), YM - YB, (), SAL); parede2((XD + .07, YM), (0, 1), (1, 0), YE - YM)
for y, nn in ((YM - .06, (0, -1)), (YM + .06, (0, 1))): parede2((XD + .07, y), (1, 0), nn, X1 - XD - .07, [(PASS[0] - XD - .07, PASS[1] - XD - .07, PASS[2])], SAL if y < YM else CAL)
V, F, U = grade(60, 28, lambda s, t: (X0 + s * (X1 - X0), YB + t * (YE - YB), PD + .003 * ondas(np.stack([s * 7, t * 4, 0 * s], -1), 1.6, 8))); poe(malha('forro_fundos', V, [q[::-1] for q in F], GESSO, U))
for x0, x1, y0, y1, z0, z1 in ((X0 - .16, X0 - .012, YB, YE + .16, -.05, PD + .2), (X1 + .012, X1 + .16, YB, FUGA[0] - .03, -.05, PD + .2), (X1 + .012, X1 + .16, FUGA[1] + .03, YE + .16, -.05, PD + .2), (X1 + .012, X1 + .16, FUGA[0] - .03, FUGA[1] + .03, 2.14, PD + .2), (X0 - .16, X1 + .16, YE + .012, YE + .16, -.05, PD + .2), (X0 - .16, X1 + .16, YB, YE + .16, PD + .014, PD + .2), (XD - .058, XD + .058, YB, YE, -.05, PD + .02), (XD + .06, PASS[0] - .012, YM - .048, YM + .048, -.05, PD + .02), (PASS[1] + .012, X1, YM - .048, YM + .048, -.05, PD + .02), (PASS[0] - .012, PASS[1] + .012, YM - .048, YM + .048, PASS[2] + .012, PD + .02)): bloco(x1 - x0, y1 - y0, z1 - z0, .002, MASSA, T((x0 + x1) / 2, (y0 + y1) / 2, z0), 'alvenaria', 2)
pe_('batente'); [tab(PASS[2] + .02, .15, .030, BRAP, T(x, YM, (PASS[2] + .02) / 2, 0, PI / 2), 9, .004) for x in (PASS[0] + .010, PASS[1] - .010)]; tab(PASS[1] - PASS[0] + .02, .15, .030, BRAP, T((PASS[0] + PASS[1]) / 2, YM, PASS[2] - .008), 8, .004)
[tab(2.14, .10, .035, FER, T(X1 + .01, y, 1.07, 0, PI / 2) @ T(rx=0), 7, .003) for y in (FUGA[0] + .012, FUGA[1] - .012)]; tab(FUGA[1] - FUGA[0], .10, .035, FER, T(X1 + .01, sum(FUGA) / 2, 2.12, 0, 0, PI / 2), 7, .003)
def porta_aco(M_):      # chapa cinza com tranca de barra; a folha vai para +Y
    chapa(.79, .040, 2.075, .004, M_ @ T(.40, 0, .01), CZF, 4, .0016); [bloco(.62, .006, .010, .002, CZF, M_ @ T(.40, -.021, z), s=2) for z in (.55, 1.05, 1.55)]; bloco(.05, .035, .13, .006, FER, M_ @ T(.73, -.030, .98)); tubo([tuple(M_ @ Vector(p)) for p in ((.73, -.045, 1.06), (.70, -.075, 1.06), (.60, -.078, 1.06))], .009, NIQ, 4, 12); tubo([tuple(M_ @ Vector((x, -.034, 1.36))) for x in (.42, .6, .81)], .010, NIQ, 1, 12); [bloco(.035, .024, .045, .003, FER, M_ @ T(x, -.028, 1.338), s=2) for x in (.48, .70)]
CZF = cj(esmalte('porta_de_aco_pintada', '6f7a7c', '7d8788', .30, '6a4630', .42), 'coisas'); X_('porta_da_viela', porta_aco, T(X1 + .01, FUGA[0] + .032, .004, 0, 0, PI / 2), 95)
# ---------- estoque: aço, papelão e o que não coube na frente
def caixote_(w, d, h):
    nm = f'caixa_papelao_{int(w * 100)}'
    if nm not in KXP: ant = kit.CAP; kit.CAP = []; caixa_velha(Matrix(), w, d, h); KXP[nm] = solta(funde(nm, kit.CAP), nm, round(w * d * h * 160, 1), 'papelao'); kit.CAP = ant
    return KXP[nm]
KXP = {}; TAMC = ((.34, .28, .20), (.44, .32, .26), (.30, .25, .28))
def estoca(M_, comp, prof, z, vao):
    x = .02
    while True:
        w, d, h = TAMC[int(g.choice([0, 1, 2]))]
        if x + w > comp - .02: break
        for a in range(max(1, int((vao - .06) / (h + .012)))):
            if a and g.random() < .4: break
            poe(caixote_(w, d, h), M=M_ @ T(x + w / 2, -d / 2 - .035 - g.uniform(0, .02), z + a * (h + .008), 0, 0, PI * 0 + g.normal() * .012))
        x += w + g.uniform(.020, .07)
ZE2 = [.14, .62, 1.10, 1.58]; pe_('estoque_estantes')
def aco(M_, comp, linhas):
    lance(M_, comp, .42, ZE2, 2.05, [()] * 4, False)
    for z, l in zip(ZE2, linhas): corre(l, M_, comp, .42, z + .0004, .48) if l else estoca(M_, comp, .42, z + .0006, .48)
ne_q = len(ETQG)
for i in range(3): aco(T(X0 + .012, 9.10 + i * 1.32, 0, 0, 0, PI / 2), 1.30, [[], [('fralda', 4)] if i == 1 else [], [('absorvente', 5, 3)] if i == 0 else [], [('algodao', 6, 2)] if i == 2 else []])
for i in range(2): aco(T(XD - .082, 13.02 - i * 1.32, 0, 0, 0, -PI / 2), 1.30, [[('agua', 14)] if i == 0 else [], [('suadouro', 13)] if i == 0 else [], [('g1', 6, 5), ('g2', 4, 5)] if i == 1 else [], []])
del ETQG[ne_q:]
for x, y, k, a, z in ((-4.05, 12.55, 1, .10, 0), (-4.04, 12.56, 1, -.06, .268), (-4.02, 12.54, 0, .14, .536), (-3.52, 12.70, 2, -.10, 0), (-3.53, 12.69, 0, .05, .288), (-4.10, 12.05, 0, .55, 0)): poe(caixote_(*TAMC[k]), M=T(x, y, .003 + z, 0, 0, a))
def balde(M_): giro([(0, .006), (.100, .003), (.106, .010), (.107, .030), (.134, .225), (.135, .245), (.142, .250), (.139, .254), (.131, .248), (.130, .225), (.104, .035), (.100, .014), (0, .012)], mt('balde', '4a6f86', .42), M_, 40); tubo([tuple(M_ @ Vector((.139 * math.cos(a), .139 * math.sin(a) * .35 - .12 * math.sin(a), .235 - .10 * math.sin(a)))) for a in np.linspace(0, PI, 9)], .0025, NIQ, 3, 8)
S_('balde', .6, 'plastico', balde, T(-2.62, 12.86, .001, 0, 0, .4))
def vassoura(M_):
    tubo([tuple(M_ @ Vector((0, 0, z))) for z in (.14, .7, 1.38)], .0115, PINHO, 2, 12); bloco(.30, .045, .045, .010, VERMC, M_ @ T(z=.105)); C_ = malha('cerda', *varre([(0, 0, 0), (.001, 0, -.05), (.004, .002, -.108)], circ(.0022, 5))[:2], mt('cerdas', '2a2c30', .7)); [poe(C_, M=M_ @ T((i - 13.5) * .0104, (j - 1.5) * .010, .108, g.normal() * .05 + (j - 1.5) * .05, g.normal() * .05 + (i - 13.5) * .006)) for i in range(28) for j in range(4)]
S_('vassoura', .7, 'madeira', vassoura, T(-3.02, 13.02, .002, -.075, 0, 0))
# ---------- sala do farmacêutico
COUR = mt('courvin_azul', '3f5a68', .44, .0008); pe_('x')
def maca(M_):
    for sx in (-1, 1):
        for sy in (-1, 1): tubo([tuple(M_ @ Vector((sx * .27, sy * .75, z))) for z in (.02, .35, .66)], .015, BRANCO, 1, 12); giro([(0, 0), (.019, 0), (.020, .03), (.016, .035)], BOR, M_ @ T(sx * .27, sy * .75, 0), 14, 0)
        tubo([tuple(M_ @ Vector((sx * .27, y, .30))) for y in (-.75, 0, .75)], .010, BRANCO, 1, 10); tubo([tuple(M_ @ Vector((sx * .27, y, .655))) for y in (-.80, 0, .80)], .015, BRANCO, 1, 12)
    [tubo([tuple(M_ @ Vector((x, sy * .75, .30))) for x in (-.27, 0, .27)], .010, BRANCO, 1, 10) for sy in (-1, 1)]; V, F, U = almofada(.62, 1.22, .075, .026, 6); poe(malha('colchonete', V, F, COUR, U), M=M_ @ T(0, -.20, .672)); V, F, U = almofada(.62, .50, .075, .026, 6); poe(malha('cabeceira', V, F, COUR, U), M=M_ @ T(0, .42, .672, .38)); V, F, U = grade(20, 50, lambda s, t: ((s - .5) * .50, -.80 + t * 1.20, .7535 + .0025 * ondas(np.stack([s * 3, t * 5, 0 * s], -1), 5, 4))); poe(malha('lencol_papel', V, F, mt('papel_macio', 'dcdad0', .9, .001), U), M=M_)
S_('maca', 24., 'metal', maca, T(1.62, 9.92, .001, 0, 0, .0))
def mesa(M_, w, d, h, m):
    bloco(w, d, .030, .004, m, M_ @ T(z=h - .030)); [tab(h - .032, .055, .055, m, M_ @ T(sx * (w / 2 - .045), sy * (d / 2 - .045), (h - .032) / 2, 0, PI / 2), 5, .004) for sx in (-1, 1) for sy in (-1, 1)]; [tab(w - .14, .09, .020, m, M_ @ T(0, sy * (d / 2 - .035), h - .080, PI / 2), 6, .003) for sy in (-1, 1)]; [tab(d - .14, .09, .020, m, M_ @ T(sx * (w / 2 - .035), 0, h - .080, 0, 0, PI / 2) @ T(rx=PI / 2), 6, .003) for sx in (-1, 1)]
S_('mesa_da_sala', 16., 'madeira', mesa, T(3.05, 9.26, .001), 1.0, .54, .76, PINHO)
def pressao(M_):      # aparelho de pressão de mesa, com braçadeira
    bloco(.14, .11, .055, .010, CZ, M_); bloco(.10, .066, .002, .001, mt('visor_pressao', '8fa39a', .12), M_ @ T(0, .008, .0545)); V, F, U = varre([(0, y, .055) for y in (-.075, 0, .075)], np.concatenate([circ(.056, 30), circ(.050, 30)[::-1]]) if False else circ(.055, 30), tampa=True); poe(malha('bracadeira', V, F, mt('pano_braca', '2f4456', .9, .0012), U), M=M_ @ T(.21, 0, 0)); tubo([tuple(M_ @ Vector(p)) for p in ((.06, .03, .03), (.10, .08, .012), (.16, .06, .02), (.17, .02, .04))], .0035, BOR, 8, 8)
S_('aparelho_de_pressao', .9, 'plastico', pressao, T(2.92, 9.22, .762, 0, 0, .15)); poe(next(q for q in ITENS if q.me.get('solto') == 'cadeira').me, M=T(2.78, 9.93, .0005, 0, 0, .2)); poe(FR['alcool'], M=T(3.36, 9.18, .762)); poe(FR['algodao'], M=T(3.36, 9.36, .762, 0, 0, -.3))
def pia(M_):
    chapa(.62, .46, .80, .005, M_, BRANCO, 9, .001); [bloco(.285, .010, .68, .004, BRANCO, M_ @ T(s * .148, -.234, .07)) for s in (-1, 1)]; [bloco(.012, .016, .10, .004, NIQ, M_ @ T(s * .025, -.246, .52), s=3) for s in (-1, 1)]; w, d, r = .66, .50, .19
    V, F, U = torno(curvo([(.03, -.135), (.10, -.132), (.16, -.105), (.180, -.03), (.190, .003), (.215, .006)], 5), 48); V = V * (1.18, .92, 1); poe(malha('cuba', V, F, ACO_, U), M=M_ @ T(0, .0, .815)); a = np.arange(48) / 48 * TAU; c0, s0 = np.cos(a), np.sin(a); qk = 1 / np.maximum(np.abs(c0) / (w / 2), np.abs(s0) / (d / 2)); V = np.concatenate([np.stack([.213 * 1.18 * c0, .213 * .92 * s0, 0 * a + .820], -1), np.stack([qk * c0, qk * s0, 0 * a + .820], -1), np.stack([qk * c0, qk * s0, 0 * a + .800], -1)]); F = [(j * 48 + i, j * 48 + (i + 1) % 48, (j + 1) * 48 + (i + 1) % 48, (j + 1) * 48 + i) for j in range(2) for i in range(48)]; poe(malha('tampo_pia', V, F, ACO_), M=M_)
    tubo([tuple(M_ @ Vector(p)) for p in ((0, .20, .82), (0, .20, 1.02), (0, .17, 1.07), (0, .09, 1.07), (0, .05, 1.03))], .011, NIQ, 6, 14); giro([(0, 0), (.018, .002), (.020, .03), (.012, .04), (0, .042)], NIQ, M_ @ T(.055, .20, .82), 20)
pe_('pia'); pia(T(-1.28, 10.40, 0, 0, 0, PI / 2)); pe_('fundos_coisas')
def lixeira(M_): giro([(0, .004), (.120, .002), (.128, .010), (.129, .030), (.134, .30), (.135, .33), (.140, .34)], BRANCO, M_, 40); giro([(.142, .335), (.140, .355), (.09, .395), (0, .405)], BRANCO, M_, 40); bloco(.07, .06, .012, .004, FER, M_ @ T(0, -.155, .012))
S_('lixeira', 1.8, 'metal', lixeira, T(-.62, 10.56, .001, 0, 0, .4)); moldura('alvara2', .21, .29, T(-.05, YM - .064, 1.72)); folha('pressao', .40, .172, T(2.70, YM - .064, 1.62) @ T(0, -.003, 0), UB, ATB, .004, .001, 'aviso_pressao')
# ---------- escritório: mesa do Agenor, arquivo, cofre
MES = T(-.10, 12.78, .001); S_('mesa_do_agenor', 32., 'madeira', mesa, MES, 1.45, .68, .77, PEROBA); zt_ = .7725
def radio(M_):
    V, F, U = almofada(.32, .13, .19, .018, 6); poe(malha('radio', V, F, PEROBA, U), M=M_); bloco(.27, .006, .145, .006, mt('tela_radio', '9a8a68', .8, .001), M_ @ T(0, -.064, .022)); [bloco(.25, .004, .0035, .001, LAT, M_ @ T(0, -.0675, .035 + i * .0125), s=2) for i in range(7)]; bloco(.17, .003, .028, .001, mt('dial_radio', 'cdbd8c', .25), M_ @ T(-.035, -.0675, .128), s=2); bloco(.002, .003, .026, .0004, VERMC, M_ @ T(-.01, -.0695, .129), s=2); [giro([(0, .016), (.012, .015), (.014, .004), (.014, 0)], CZ, M_ @ T(x, -.066, .142, PI / 2), 20) for x in (.078, .115)]; tubo([tuple(M_ @ Vector(p)) for p in ((.14, .04, .185), (.20, .05, .36), (.26, .06, .54))], .0025, NIQ, 1, 8)
S_('radio', 1.9, 'madeira', radio, MES @ T(-.48, .16, zt_, 0, 0, .18))
def cadernos(M_):
    for i, (c, a) in enumerate((('3a4a3c', .05), ('6a3a30', -.08), ('35465a', .12), ('3a4a3c', -.03), ('5a5040', .06), ('6a3a30', .15))): m = M_ @ T(g.normal() * .006, g.normal() * .005, i * .0155, 0, 0, a); bloco(.155, .215, .0024, .001, mt('capa_' + c, c, .6), m, s=2); bloco(.150, .210, .0100, .0008, mt('miolo', 'd5d0be', .85), m @ T(.001, 0, .0024), s=2); bloco(.155, .215, .0024, .001, mt('capa_' + c, c, .6), m @ T(z=.0124), s=2)
S_('fiados_antigos', 2.1, 'papel', cadernos, MES @ T(.47, .14, zt_, 0, 0, -.1))
def caneca(M_): giro([(0, .004), (.030, .001), (.036, .004), (.037, .050), (.0385, .088), (.0360, .089), (.0345, .05), (.033, .010), (0, .009)], LOUCA, M_, 36); giro([(0, .058), (.0342, .058)], mt('cafe', '23150c', .10), M_, 30, 0); V, F, U = varre(curvo([(.036, 0, .070), (.058, 0, .068), (.063, 0, .046), (.054, 0, .024), (.036, 0, .020)], 6), retred(.007, .011, .003, 3), cima=(0, 1, 0)); poe(malha('asa', V, F, LOUCA, U), M=M_)
S_('caneca_de_cafe', .42, 'ceramica', caneca, MES @ T(.12, -.12, zt_, 0, 0, -.7))
def termica(M_): giro([(0, .003), (.052, .001), (.056, .008), (.056, .20), (.050, .222), (.040, .232)], mt('termica', '7a3a30', .30), M_, 40); giro([(.044, .228), (.046, .232), (.044, .285), (.036, .292), (0, .293)], mt('tampa_termica', 'cfcabb', .35), M_, 36)
S_('garrafa_termica', 1.1, 'plastico', termica, MES @ T(.24, .19, zt_)); poe(next(q for q in ITENS if q.me.get('solto') == 'caderno_do_fiado').me, M=MES @ T(-.06, .02, zt_ + .0004, 0, 0, .06)); poe(next(q for q in ITENS if q.me.get('solto') == 'cadeira').me, M=T(-.02, 12.02, .0005, 0, 0, PI + .22))
def arquivo_(M_): chapa(.46, .60, 1.32, .006, M_, CZF, 12, .0014); [(bloco(.425, .014, .295, .004, CZF, M_ @ T(0, -.305, .045 + i * .315)), bloco(.13, .018, .018, .005, NIQ, M_ @ T(0, -.320, .235 + i * .315)), folha(f'gav{(9, 10, 13, 17)[i]}', .085, .034, M_ @ T(0, -.3135, .295 + i * .315), UP, ATP, 0, .0006, nx=1, ny=1)) for i in range(4)]
pe_('arquivo'); arquivo_(T(-1.33, 11.42, .001, 0, 0, PI / 2)); poe(caixote_(*TAMC[0]), M=T(-1.35, 11.44, 1.3235, 0, 0, PI / 2 + .1))
CX_, CY_ = COFRE; VDC = mt('verde_cofre', '40594c', .38, .0006); mc_ = T(3.27, 11.30, .001, 0, 0, -PI / 2); CW_, CD_, CH_ = .60, .56, .92; pe_('cofre')
for s in (-1, 1): bloco(.07, CD_, CH_, .012, VDC, mc_ @ T(s * (CW_ / 2 - .035), 0, 0), s=5)
for z in (0, CH_ - .08): bloco(CW_ - .10, CD_, .08, .006, VDC, mc_ @ T(0, 0, z), s=4)
bloco(CW_ - .10, .08, CH_ - .12, .004, VDC, mc_ @ T(0, CD_ / 2 - .04, .06), s=3); bloco(CW_ - .15, CD_ - .12, .014, .003, VDC, mc_ @ T(0, .02, .46), s=2)
def porta_cofre(M_):      # pivô na direita de quem olha; a folha vai para -X
    w, h = CW_ - .150, CH_ - .170; c = -w / 2 - .003; bloco(w, .075, h, .008, VDC, M_ @ T(c, .005, 0), s=5); V, F, U = almofada(w - .07, h - .07, .008, .006, 4); poe(malha('painel', V, F, VDC, U), M=M_ @ T(c, -.0315, h / 2, PI / 2)); giro([(0, .034), (.016, .033), (.030, .028), (.034, .018), (.044, .012), (.046, 0)], NIQ, M_ @ T(c - .06, -.037, h * .62, PI / 2), 48); [bloco(.0016, .0012, .007, .0004, PRT, M_ @ T(c - .06, -.0505, h * .62) @ T(ry=i * TAU / 20) @ T(0, 0, .036), s=2) for i in range(20)]
    m = M_ @ T(c + .08, -.037, h * .62, PI / 2); giro([(0, .045), (.016, .043), (.018, .020), (.026, .004), (.028, 0)], NIQ, m, 30); [tubo([tuple(m @ Vector((r_ * math.cos(a), r_ * math.sin(a), .034))) for r_ in (.010, .04, .075)], .0060, NIQ, 1, 12) or giro([(0, -.010), (.008, -.006), (.010, 0), (.008, .006), (0, .010)], NIQ, m @ T(.078 * math.cos(a), .078 * math.sin(a), .034), 16) for a in (.5, .5 + TAU / 3, .5 + 2 * TAU / 3)]; [giro([(0, -.045), (.011, -.044), (.011, .044), (0, .045)], NIQ, M_ @ T(.004, -.030, z), 18, 0) for z in (.10, h - .10)]
X_('porta_cofre', porta_cofre, mc_ @ T(CW_ / 2 - .072, -CD_ / 2 + .035, .085), 105)
def envelope(M_): bloco(.23, .16, .012, .003, mt('papel_dobra', 'c2ae88', .85), M_, s=3); tab(.24, .010, .0010, BOR, M_ @ T(0, 0, .0126), 1, .0003, 0, 4)
S_('envelope', .2, 'papel', envelope, mc_ @ T(-.03, -.02, .0815, 0, 0, .15)); poe(ITENS[-1].me, M=mc_ @ T(.0, .02, .4745, 0, 0, -.2)); poe(ITENS[-2].me, M=mc_ @ T(.01, .01, .4880, 0, 0, .1)); poe(caixote_(*TAMC[2]), M=mc_ @ T(-.10, .06, CH_ + .001, 0, 0, .12)); moldura('foto', .33, .243, T(-.10, YE - .004, 1.62, 0, .015, 0)); folha('calendario', .26, .38, T(1.35, YE - .006, 1.62, 0, -.01, 0), UP, ATP, .016, .002, ny=12)
# ---------- luz dos fundos: fraca, cada sala com a sua
calha(-3.55, 11.0, 760, 4, (1, 0)); calha(1.0, 9.85, 640, 5)
def pendente(x, y, z): pe_('luminaria'); tubo([(x, y, z + .10), (x + .004, y, (z + PD) / 2), (x, y, PD)], .0035, PRT, 2, 8); giro([(.018, .150), (.019, .120), (.023, .105), (.030, .075), (.031, .068)], PRT, T(x, y, z), 24); pe_('aceso_quente'); giro([(.031, .068), (.033, .050), (.030, .028), (.018, .010), (0, .005)], QUEN, T(x, y, z), 28); LUZ.append(dict(nome='escritorio', tipo='PointLight', p=(x, y, z + .03), lm=980, k=2700, cor=(1, .72, .44), raio=.032, mat='quente', nota='lâmpada amarela em cima da mesa'))
QUEN = m_aceso('quente', (1, .70, .42), 6); pendente(.35, 12.25, 2.25)
