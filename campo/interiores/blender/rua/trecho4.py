# Trecho 4: Panificadora Flor da Augusta. A última fornada é às 22h; o pão que sobrou fica pendurado do lado de fora, para quem precisar. (roda dentro de monta.py)
PX0, PX1, PZ, PT = -24.186, -19.786, 1.358, 4.058      # vão: esquerda, direita, piso, topo
EN0, EN1 = -21.60, PX1      # a entrada, combinada com o interior: 1,81 m de vão livre, sem folha; a porta de aço enrola em cima do vão inteiro
CTA = 2.170      # tampo do balcão da calçada
pano('parede_faixa', -24.60, -19.38, 4.05, 6.28, 0, 0, 4096, 1758, -24.60, -19.38, 4.04, 6.28, 'detb')
# ---------------- azulejo, peça por peça: cada uma com o seu prumo, a sua onda e a sua quina; o rejunte é vão de verdade
YA = -9.074; pisoC = lambda x: np.array([zc(q, -9.10) for q in np.atleast_1d(x)]); LZ_, JU_, ES_ = .15, .0024, .0072; AZ_ = []
def azul(nome, o, d, nor, W_, z0f, z1, col0=0., sem=1, fina=True, cedo=()):      # o: canto (x, y); d: rumo na planta; nor: para onde olha; z0f(s): pé
    q = np.random.default_rng(sem); Vs, Fs, Us, Cs, k = [], [], [], [], 0; a_ = np.array([0, .0006, .0016, .0034, .0062]) / LZ_; m_ = np.linspace(.0062 / LZ_ + .06, 1 - .0062 / LZ_ - .06, 8) if fina else []; g_ = np.concatenate([a_, m_, 1 - a_[::-1]]) if fina else np.array([0., 1.]); n = len(g_); S_, T_ = np.meshgrid(g_, g_); F0 = [(b * n + a, b * n + a + 1, (b + 1) * n + a + 1, (b + 1) * n + a) for b in range(n - 1) for a in range(n - 1)]
    for c in range(int(np.floor(-col0 / LZ_)) - 1, int((W_ - col0) / LZ_) + 2):
        for r_ in range(-6, 19):
            s0, s1, t0, t1 = col0 + c * LZ_ + JU_ / 2, col0 + (c + 1) * LZ_ - JU_ / 2, PZ + .002 + r_ * LZ_ + JU_ / 2, PZ + .002 + (r_ + 1) * LZ_ - JU_ / 2; cs0, cs1 = max(s0, 0), min(s1, W_)
            if cs1 - cs0 < .012: continue
            ct0, ct1 = max(t0, z0f((cs0 + cs1) / 2)), min(t1, z1)
            if ct1 - ct0 < .012: continue
            z_ = q.random(12); bar = r_ < 5 or r_ == 17
            if fina and (z_[0] < .010 and r_ < 4 or (c, r_) in cedo): AZ_.append((o, d, nor, cs0, cs1, ct0, ct1, q.random() * 6)); continue      # caiu: fica a massa com o pente
            tp = 7 if r_ == 5 else 8 if z_[1] < .022 else (4 + int(np.searchsorted([.55, .86], z_[2])) if bar else int(np.searchsorted([.42, .74, .92], z_[2]))); gir = 0 if tp == 7 else int(z_[3] * 4); tl, tr = (z_[4] - .5) * .013, (z_[5] - .5) * .013; f1, f2, f3 = z_[6:9] * 6.28; s = cs0 + (cs1 - cs0) * S_; t = ct0 + (ct1 - ct0) * T_; u, v = (s - s0) / (s1 - s0), (t - t0) / (t1 - t0); e = np.minimum(np.minimum(S_, 1 - S_) * (cs1 - cs0), np.minimum(T_, 1 - T_) * (ct1 - ct0)); h = ES_ + (z_[9] - .5) * .0007 + (u - .5) * LZ_ * tl + (v - .5) * LZ_ * tr
            if fina: h = h - .0022 * (1 - np.clip(e / .0024, 0, 1)) ** 2 - (e <= 0) * .0045 + .00016 * np.exp(-((e - .0050) / .0026) ** 2) + .000055 * (np.sin(u * 7 + f1) * np.cos(v * 6 + f2) + .6 * np.sin(u * 13 + v * 5 + f3))      # quina redonda, cordão de esmalte e a ondinha que quebra o reflexo
            P = np.stack([o[0] + d[0] * s + nor[0] * h, o[1] + d[1] * s + nor[1] * h, t], -1).reshape(-1, 3); uu, vv = [(u, v), (v, 1 - u), (1 - u, 1 - v), (1 - v, u)][gir]; ci, cj = tp % 3, tp // 3; Us.append(np.stack([(ci * 683 + uu * 682) / 2048, 1 - (cj * 683 + (1 - vv) * 682) / 2048], -1).reshape(-1, 2)); al = t - z0f((cs0 + cs1) / 2); su = (np.exp(-al / .13) * .62 + .16 * np.exp(-((al - .45) / .25) ** 2)) * (.6 + .8 * z_[10]) * fina; tom = (.84 + .16 * z_[11]) * (1 - .35 * su); cc = np.stack([tom, tom * (1 - .10 * su), tom * (1 - .28 * su), np.ones_like(tom)], -1).reshape(-1, 4); Vs.append(P); Cs.append(cc); Fs += [tuple(k + a for a in f) for f in F0]; k += n * n
    me = malha(nome, np.concatenate(Vs), Fs if d[0] * nor[1] - d[1] * nor[0] < 0 else [f[::-1] for f in Fs], textu('M_rua_esmalte', 'T_rua_esmalte'), np.concatenate(Us)); at = me.color_attributes.get('Cor') or me.color_attributes.new('Cor', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate(Cs).astype(np.float32).ravel()); ob = _poe(me, nome); ob['pronto'] = 'T_rua_esmalte'; return ob
n = Nos('rejunte'); P = n.geo('Position'); c = n.mist(lin('9a917c'), lin('5e5443'), n.faixa(n.ruido(6, P, 6), .35, .7)); c = n.mist(c, lin('2a2218'), n.mat('MULTIPLY', n.faixa(n.eixo(P, 2), 1.75, 1.25), .75)); REJ = n.fim(c, .92, n.relevo(n.ruido(420, P, 5, .7), .0010, .9)); CJ = 'pedra'
XE_, XD_ = -24.59, -19.385; pe_ = lambda x0: (lambda s: float(pisoC(x0 + s)[0]) - .012)
azul('azulejo_esq', (XE_, YA + .0072), (1, 0), (0, -1), PX0 - XE_, pe_(XE_), 4.055, (PX0 - XE_) % LZ_, 101); azul('azulejo_esq_volta', (PX0 - .0072, YA + .004), (0, 1), (1, 0), .155, lambda s: PZ + .0, 4.055, .002, 102)
azul('azulejo_dir', (PX1, YA + .0072), (1, 0), (0, -1), XD_ - PX1, pe_(PX1), 4.055, 0., 103); azul('azulejo_dir_volta', (PX1 + .0072, YA + .004), (0, 1), (-1, 0), .155, lambda s: PZ + .0, 4.055, .002, 104)
azul('azulejo_mureta', (PX0, YA + .012 + .0072), (1, 0), (0, -1), EN0 - .10 - PX0, pe_(PX0), CTA - .037, 0., 105, cedo=((9, 1),))
for x0, x1, y, z0_, z1_ in ((XE_, PX0, YA + .0072 - .0040, 0, 4.055), (PX1, XD_, YA + .0072 - .0040, 0, 4.055), (PX0, EN0 - .10, YA + .0192 - .0040, 0, CTA - .037)): chapa3('rejunte', lambda s, t: (x0 + (x1 - x0) * s, y + .0008 * np.sin((pisoC(x0)[0] + 2.8 * t) * 300) * 0 + 0 * s, float(pisoC((x0 + x1) / 2)[0]) - .03 + (z1_ - float(pisoC((x0 + x1) / 2)[0]) + .03) * t), 6, 40, REJ)
for x, sg in ((PX0 - .0072 + .0040, 1), (PX1 + .0072 - .0040, -1)): chapa3('rejunte', lambda s, t: (x + 0 * s, YA + .004 + .155 * s, PZ + (4.055 - PZ) * t), 2, 20, REJ)
for o, d, nor, a0, a1, b0, b1, fa in AZ_:      # onde a peça caiu: cordões da desempenadeira dentada e a marca lisa do tardoz que descolou
    def massa(s, t): h = .0044 + .0024 * np.abs(np.sin(t * PI * 9 + .7 * np.sin(s * 3 + fa))) ** .7; ch = ss(-.3, .5, np.sin(s * 5 + fa) + np.sin(t * 6 + 2 * fa)); h = h * (1 - .55 * ch) + .0060 * .55 * ch + .0003 * np.sin(s * 90 + t * 70) * (1 - ch); return o[0] + d[0] * (a0 + (a1 - a0) * s) + nor[0] * h, o[1] + d[1] * (a0 + (a1 - a0) * s) + nor[1] * h, b0 + (b1 - b0) * t
    chapa3('massa_pente', massa, 30, 80, REJ)
# ---------------- materiais
def marmore(nome, a, b, veio): n = Nos(nome); P = n.geo('Position'); v = n.ruido(2.6, n.mapa(P, (1, 1.8, 1.8), (0, 0, 0), (.3, .5, .6)), 9, .66, .5); c = n.mist(lin(a), lin(b), n.faixa(n.mat('ABSOLUTE', n.mat('SUBTRACT', v, .5)), .016, .0, 0, .55)); s = n.ruido(4, P, 7, .6); c = n.mist(c, lin(veio), n.mat('MULTIPLY', n.faixa(s, .45, .7), .45)); c = n.mist(c, lin('1e1a15'), n.mat('MULTIPLY', n.faixa(n.fresta(.05), .85, .3), .6)); return n.fim(c, n.faixa(s, .35, .7, .18, .42), n.relevo(n.ruido(70, P, 5), .0005, .5))
MARC = marmore('marmore_creme', 'c9bfa8', '9c8f78', '9a8a6c'); INOX = metal('inox', 'b4b3ae', .20, .05); BORD = esmalte('ferro_bordo', '5a1712', '6e2219', .70, '3a1c10', .42); MADC = madeira('madeira_clara', '8a6236', 'b0854e', .55, .5); MADE = madeira('madeira_escura2', '4a2c18', '6e4526', .55, .5); LATG = metal('latao_gasto', '9a7a3a', .30, .12)
n = Nos('marquise'); P = n.geo('Position'); c = n.mist(lin('b9aa8a'), lin('cdbf9e'), n.ruido(1.4, P, 6)); q = n.mat('ADD', n.ruido(2.2, P, 8, .64), n.mat('MULTIPLY', n.ruido(11, P, 6), .16)); d_ = n.faixa(q, .655, .667); c = n.mist(c, lin('7c7568'), d_); c = n.mist(c, lin('5a2c14'), n.mat('MULTIPLY', n.faixa(q, .735, .77), .85)); c = n.mist(c, lin('3a3326'), n.mat('MULTIPLY', n.faixa(n.ruido(3, n.mapa(P, (1, 1, .2)), 7), .5, .8), .55)); c = n.mist(c, lin('1c1811'), n.mat('MULTIPLY', n.faixa(n.fresta(.05), .85, .3), .6)); MARQ = n.fim(c, .82, n.relevo(n.mat('SUBTRACT', n.mat('MULTIPLY', n.ruido(60, P, 5), .25), d_), .004, .9))
OPAC = Nos('aceso_globo'); OPAC.b.inputs['Emission Color'].default_value = (1, .72, .40, 1); OPAC = OPAC.fim((.95, .88, .74, 1), .22, Emission_Strength=9.)
def pao_m(nome, a, b, c3):      # casca de pão: em cima tosta, na pestana e embaixo é clara; farinha
    n = Nos(nome); P = n.coord(); p = n.por_peca(); u = n.coord('UV'); pe = n.eixo(n.cor()[0] if 0 else u, 1); z = n.faixa(n.eixo(n.geo('Normal'), 2), -.35, .75); c = n.mist(lin(b), lin(a), n.mat('MULTIPLY', z, n.faixa(n.ruido(22, p, 5), .25, .75, .60, 1.))); c = n.mist(c, lin('5a2808'), n.mat('MULTIPLY', n.faixa(n.ruido(30, p, 5), .55, .75), n.mat('MULTIPLY', z, .55))); c = n.mist(c, lin(c3), n.faixa(n.fresta(.010), .86, .55)); c = n.mist(c, lin('e6dcc4'), n.mat('MULTIPLY', n.faixa(n.ruido(120, p, 4), .66, .76), .22)); return n.fim(c, n.faixa(n.ruido(40, p, 5), .3, .7, .62, .86), n.relevo(n.mat('ADD', n.ruido(90, p, 6, .65), n.mat('MULTIPLY', n.faixa(n.vor(150, p, 'DISTANCE_TO_EDGE'), .0, .10), .10)), .0016, .7), Subsurface_Weight=.05, Subsurface_Scale=.004)
PAOF = pao_m('casca_de_pao', '8a3f0e', 'b8742c', 'dcb876'); SONH = pao_m('massa_de_sonho', '7a380f', 'a8642a', 'c48a48'); CREM = plano('creme', 'd89e24', .38, .0005); FUBA = pao_m('bolo_de_fuba', 'a8661a', 'c48a24', 'd8a840'); ACUC = plano('acucar', 'e9e4d8', .75, .0012)
SACK = im_('saco_kraft', 'saco.jpg', .78); SAC2 = im_('saco_kraft2', 'saco2.jpg', .78); LOU = im_('lousa', 'lousa.jpg', .72); FARI = im_('saco_farinha', 'farinha.jpg', .85); QUAD = im_('quadro', 'quadro.jpg', .5)
# ---------------- pães
def pao(M_=None, l=.155, sem=1):      # francês: bico nas pontas, pestana aberta em cima
    gg = rnd(sem); w = l * gg.uniform(.38, .44); to = gg.uniform(-.06, .06)
    def f(u, v):
        x = np.cos(v * PI) if 0 else -np.cos(v * PI); r = np.sqrt(np.clip(1 - np.abs(x) ** 2.5, 0, 1)) ** .92; y, z = r * np.cos(u), r * np.sin(u); an = np.arctan2(y - .10 + to * x, np.maximum(z, 1e-3)); ab = np.exp(-(an / .20) ** 2) * (z > 0) * ss(.86, .55, np.abs(x)); lab = np.exp(-((an - .36) / .11) ** 2) * (z > 0) * ss(.84, .5, np.abs(x)); k = 1 - .34 * ab + .24 * lab; z = np.where(z < 0, z * .62, z) * .82; return x * l / 2, y * k * w / 2 + .04 * l * np.sin(x * 2 + to * 9) * .4, z * k * w / 2
    V, F, U = bola(f, 36, 22); V = np.array(V); V[:, 2] -= V[:, 2].min(); o = malha('pao', V, F, PAOF, U); return o
PAES = [pao(sem=i, l=.15 + .004 * (i % 4)) for i in range(5)]
def umpao(M_, i=0): o = poe(PAES[i % 5], M=M_); return o
def sonho(M_):
    V, F, U = bola(lambda u, v: (lambda r, z: (r * np.cos(u), r * np.sin(u), .032 + z))(.045 * np.sin(v * PI) ** .72, .032 * np.cos(v * PI)), 32, 18); poe(malha('sonho', V, F, SONH, U), M=M_); V, F, U = grade(32, 5, lambda s, t: ((.0415 + .0055 * np.sin(t * PI) + .0012 * np.sin(s * TAU * 7)) * np.cos(s * TAU), (.0415 + .0055 * np.sin(t * PI) + .0012 * np.sin(s * TAU * 7)) * np.sin(s * TAU), .026 + .014 * t)); poe(malha('creme', V, F, CREM, U), M=M_); V, F, U = grade(24, 6, lambda s, t: (.040 * t * np.cos(s * TAU), .040 * t * np.sin(s * TAU), .0650 - .0145 * t ** 2.4 + .0006 * np.sin(s * 50) * t)); poe(malha('acucar', V, F, ACUC, U), M=M_)
def cesta(w, d, h, M_):      # trançada de vime, borda grossa
    for k in range(int(h / .012)): z = .006 + k * .012; p = retred(w * (.88 + .12 * z / h), d * (.88 + .12 * z / h), .03, 5); P_ = [(x, y, z + .0018 * (1 if (i + k) % 2 else -1)) for i, (x, y) in enumerate(p)]; tubo(P_ + [P_[0]], .0052, MADC, 1, 6, cur=False)
    p = retred(w, d, .03, 5); tubo([(x, y, h) for x, y in p] + [(p[0][0], p[0][1], h)], .010, MADC, 1, 8, cur=False); bloco(w * .86, d * .86, .006, .002, MADC, M_ @ T(0, 0, .002)) if 0 else None; b = CAPT if CAPT is not None else list(bpy.context.scene.collection.objects); return b
# ---------------- frente: soleira, balcão da calçada, trilhos, porta enrolada
CJ = 'pedra'
def soleira(s, t): x = EN0 - .10 + (EN1 - EN0 + .10) * s; pe = np.interp(x, np.linspace(EN0 - .1, EN1, 20), [zc(q, -9.16) - .03 for q in np.linspace(EN0 - .1, EN1, 20)]); ga = .010 * np.exp(-((x + 20.95) / .34) ** 2) * ss(.1, .5, t); y = np.where(t < .6, -8.70 - .42 * t / .6, -9.12 - .012 * np.clip((t - .6) / .08, 0, 1)); z = np.where(t < .6, PZ - ga, PZ - ga - .010 * np.clip((t - .6) / .08, 0, 1) ** 2); k = np.clip((t - .68) / .32, 0, 1); return x, y, np.where(t > .68, z + (np.minimum(pe, PZ - .03) - z) * k, z)
V, F, U = grade(120, 26, soleira); poe(malha('soleira', V, [f[::-1] for f in F], MARC, U))
bloco(EN0 - .06 - PX0 + .02, .46, .036, .010, MARC, T((PX0 + EN0 - .06) / 2, -9.035, CTA - .036))      # o tampo passa 19 cm para a calçada: é onde se toma o pingado
bloco(.10, .30, CTA - .036 - PZ, .006, MARC, T(EN0 - .11, -8.93, PZ))
CJ = 'ferro'
[trilho(x, PZ + .002 if x > EN0 else CTA + .001, 3.90, 0) for x in (PX0 + .028, EN0 - .11, PX1 - .028)]
for x0, x1 in ((PX0 + .05, EN0 - .135), (EN0 - .085, PX1 - .05)):      # a cortina recolhida: só os últimos gomos e a barra
    V, F, U = grade(60, 28, lambda s, t: (x0 + (x1 - x0) * s, -9.140 - .013 * np.abs(np.sin(t * PI * 2.6)) ** .8, 3.80 + .26 * t)); poe(malha('gomos', V, F, BORD, U)); V, F, U = ripa(x1 - x0, .050, .030, .004, 20, 3, .001); poe(malha('barra', V, F, BORD, U), M=T((x0 + x1) / 2, -9.145, 3.785)); xm = (x0 + x1) / 2; tubo([(xm - .06, -9.165, 3.79), (xm - .055, -9.20, 3.792), (xm + .055, -9.20, 3.792), (xm + .06, -9.165, 3.79)], .006, FERRO)
# mão-francesa do balcão
for x in (PX0 + .06, EN0 - .43, EN0 - .16): tubo([(x, -9.085, 1.90), (x, -9.15, 1.99), (x, -9.215, 2.128)], .009, BORD, 6, 8); tubo([(x, -9.085, 2.126), (x, -9.225, 2.128)], .008, BORD, 1, 8)
# ---------------- marquise de laje fina, com reboco caindo, pingadeira e três globos
CJ = 'pedra'; QX0, QX1, QZ, QY = -24.72, -19.26, 4.150, -9.99
V, F, U = almofada(QX1 - QX0, -9.07 - QY, .115, .012, 4); V = np.array(V); V[:, 2] += -.012 * (V[:, 1] < 0) * (-V[:, 1] / .5) + .004 * np.sin(V[:, 0] * 2.1); poe(malha('laje', V, F, MARQ, U), M=T((QX0 + QX1) / 2, (QY - 9.07) / 2, QZ))
CJ = 'ferro'; V, F, U = varre([(QX0 - .004, -9.09, QZ + .06), (QX0 - .004, QY - .004, QZ + .048), (QX1 + .004, QY - .004, QZ + .048), (QX1 + .004, -9.09, QZ + .06)], [(-.004, -.062), (.004, -.062), (.004, .062), (-.004, .062)]); poe(malha('testa', V, F, BORD, U))
for x in (-23.55, -21.98, -20.41):
    lathe([(0, .0), (.050, -.004), (.056, -.016), (.040, -.030), (.030, -.046), (.034, -.058)], 28, LATG, T(x, -9.53, QZ - .010), c=3); CJ = 'aceso'; V, F, U = bola(lambda u, v: (.105 * np.sin(np.clip(v * .93 + .07, 0, 1) * PI) * np.cos(u), .105 * np.sin(np.clip(v * .93 + .07, 0, 1) * PI) * np.sin(u), .105 * np.cos(np.clip(v * .93 + .07, 0, 1) * PI)), 32, 20); poe(malha('globo', V, F, OPAC, U), M=T(x, -9.53, QZ - .165)); CJ = 'ferro'
# ---------------- letreiro de lona, em cima da marquise
LX0, LX1, LZ0, LZ1, LY = -23.69, -20.27, 4.50, 5.36, -9.335
casca('letreiro_face', *grade(40, 12, lambda s, t: (LX0 + .02 + (LX1 - LX0 - .04) * s, LY + .008 - .010 * np.sin(PI * s) * np.sin(PI * t) - .004 * np.sin(s * 17) * np.sin(PI * t), LZ0 + .02 + (LZ1 - LZ0 - .04) * t)), 'T_rua_letreiro', 'T_rua_letreiro_brilho.jpg')
for (a, b), (c, d_) in (((LX0, LZ0), (LX1, LZ0)), ((LX0, LZ1), (LX1, LZ1)), ((LX0, LZ0), (LX0, LZ1)), ((LX1, LZ0), (LX1, LZ1))): vert = a == c; L = abs(c - a) + abs(d_ - b) + .03; V, F, U = ripa(L, .24, .030, .004, 12, 2, .001); poe(malha('caixa', V, F, BORD, U), M=T((a + c) / 2, LY + .115, (b + d_) / 2, PI if not vert else 0, PI / 2 if vert else 0))
chapa3('fundo_caixa', lambda s, t: (LX0 + (LX1 - LX0) * s, -9.115 + 0 * s, LZ0 + (LZ1 - LZ0) * t), 1, 1, BORD); [tubo([(x, -9.20, QZ + .11), (x, -9.20, LZ0)], .014, FERRO, 1, 8) for x in (LX0 + .3, (LX0 + LX1) / 2, LX1 - .3)]; fio([(LX1 - .1, -9.13, LZ1), (LX1 + .15, -9.125, LZ1 + .10), (-19.72, -9.125, 5.62), (-19.57, -9.125, 5.9), (-19.57, -9.125, 6.25)])
# ---------------- placa redonda dos dois lados, no braço de ferro
bx, bz = -19.52, 3.30; tubo([(bx, -9.08, bz + .42), (bx, -9.30, bz + .44), (bx, -9.82, bz + .43)], .012, BORD, 8, 10); tubo([(bx, -9.08, bz + .22), (bx, -9.20, bz + .34), (bx, -9.33, bz + .43)], .009, BORD, 8, 8); [tubo([(bx, y, bz + .42), (bx, y, bz + .27)], .004, FERRO, 1, 6) for y in (-9.42, -9.66)]
_n = 64; q = torno([(.285, -.055), (.292, -.050), (.292, .050), (.285, .055)], _n); poe(malha('aro', q[0], q[1], BORD, q[2]), M=T(bx, -9.54, bz, 0, PI / 2))
for s in (-1, 1): V, F, U = grade(48, 10, lambda a, t: (.284 * t * np.cos(a * TAU), .284 * t * np.sin(a * TAU), .006 * np.cos(t * PI / 2))); V = np.array(V); W_ = np.stack([s * (.050 + V[:, 2]), V[:, 0] * s, V[:, 1]], -1) + (bx, -9.54, bz); casca('placa_face_' + 'ed'[s > 0], W_, F, np.stack([.5 + V[:, 0] / .56, .5 + V[:, 1] / .56], -1), 'T_rua_placa', 'T_rua_placa_brilho.jpg')
# ---------------- a tábua do pão de ontem e os ganchos
CJ = 'papel'; BX0, BX1, BZ = -24.06, -22.10, 1.965; YT = YA - .006
CJ = 'ferro'; V, F, U = ripa(BX1 - BX0, .150, .020, .003, 24, 7, .001); poe(malha('tabua', V, F, MADC, U), M=T((BX0 + BX1) / 2, YT - .004, BZ, PI / 2)); casca('tabua_face', *grade(2, 2, lambda s, t: (BX0 + .004 + (BX1 - BX0 - .008) * s, YT - .0146 + 0 * s, BZ - .072 + .144 * t)), 'T_rua_tabua')
CJ = 'ferro'; GX = [BX0 + .13 + i * .2125 for i in range(9)]
for x in GX: tubo([(x, YT - .013, BZ - .052), (x, YT - .035, BZ - .060), (x, YT - .052, BZ - .056), (x, YT - .054, BZ - .040)], .0032, FERRO, 5, 7)
# ---------------- vitrine de balcão: moldura de inox, prateleira e vidro curvo; mora em cima do tampo, do lado de dentro
VX0, VX1, VY0, VY1, VZ = PX0 + .10, EN0 - .42, -8.86, -8.46, CTA + .001; CJ = 'ferro'; bloco(VX1 - VX0, VY1 - VY0, .05, .006, INOX, T((VX0 + VX1) / 2, (VY0 + VY1) / 2, VZ)); PERF = [(VY0 + .015, .05), (VY0 + .012, .28), (VY0 + .04, .40), (VY0 + .13, .47), (VY1 - .06, .485)]
for x in (VX0 + .01, (VX0 + VX1) / 2, VX1 - .01): tubo([(x, y, VZ + z) for y, z in PERF], .008, INOX, 6, 8); tubo([(x, VY1 - .02, VZ + .05), (x, VY1 - .02, VZ + .485)], .008, INOX, 1, 8)
[tubo([(VX0, y, VZ + z), (VX1, y, VZ + z)], .007, INOX, 1, 8) for y, z in ((VY1 - .02, .485), (VY1 - .02, .27), (VY0 + .05, .27), PERF[-1])]; CJ = 'vidro'; cp = curvo(np.array([(0, y - .009, z) for y, z in PERF]), 6); V, F, U = grade(2, len(cp) - 1, lambda s, t: (VX0 + (VX1 - VX0) * s, np.interp(t, np.linspace(0, 1, len(cp)), cp[:, 1]), VZ + np.interp(t, np.linspace(0, 1, len(cp)), cp[:, 2]))); poe(malha('vidro_curvo', V, F, BRANCO, U)); chapa3('vidro_prat', lambda s, t: (VX0 + .01 + (VX1 - VX0 - .02) * s, VY0 + .045 + (VY1 - VY0 - .07) * t, VZ + .279 + 0 * s), 1, 1, BRANCO)
for x in (VX0 + .002, VX1 - .002): chapa3('vidro_lado', lambda s, t: (x + 0 * s, (VY0 + .012) * (1 - s) + (VY1 - .02) * s, VZ + .05 + t * (np.interp(s, [0, .08, .3, 1], [.23, .36, .425, .435]))), 8, 1, BRANCO)
CJ = 'ferro'; BVI = plano('borda_de_vidro', '2f6a52', .08); [tubo([(x, y - .009, VZ + z) for y, z in PERF], .0022, BVI, 6, 6) for x in (VX0 - .001, VX1 + .001)]; tubo([(VX0 + .01, VY0 + .044, VZ + .2795), (VX1 - .01, VY0 + .044, VZ + .2795)], .0024, BVI, 1, 6)
CJ = 'aceso'; V, F, U = ripa(VX1 - VX0 - .06, .020, .012, .003, 4, 1, 0); poe(malha('tubo_vitrine', V, F, OPAC, U), M=T((VX0 + VX1) / 2, VY1 - .10, VZ + .468))
CJ = 'vitrine'      # bandejas: embaixo pão francês, em cima sonho e bolo
for i, x in enumerate(np.linspace(VX0 + .27, VX1 - .27, 4)): bloco(.44, .30, .008, .003, INOX, T(x, -8.665, VZ + .052)); g2 = rnd(40 + i); [umpao(T(x - .15 + .10 * a + g2.normal() * .006, -8.75 + .085 * b + g2.normal() * .006, VZ + .061 + .050 * c_, 0, 0, PI / 2 + g2.normal() * .16 + (.5 if c_ else 0)), a + b + i) for c_ in range(2) for a in range(4 - c_) for b in range(2 if c_ else 3) if g2.random() > (.08 if not c_ else .35)] if i < 3 else None
x = np.linspace(VX0 + .27, VX1 - .27, 4)[3]
def bolo(M_, falta_=.9):      # fubá, forma de furo, com a fatia que já foi
    V, F, U = grade(60, 26, lambda s, t: (lambda u, v: ((.080 + .040 * np.cos(v) * (1 + .05 * np.cos(u * 16))) * np.cos(u), (.080 + .040 * np.cos(v) * (1 + .05 * np.cos(u * 16))) * np.sin(u), .042 + .042 * np.sin(v)))(falta_ + s * (TAU - falta_), t * TAU)); poe(malha('bolo', V, [f[::-1] for f in F], FUBA, U), M=M_)
    for a in (falta_, TAU): V, F, U = grade(24, 6, lambda s, t: ((.080 + .040 * t * np.cos(s * TAU)) * math.cos(a), (.080 + .040 * t * np.cos(s * TAU)) * math.sin(a), .042 + .042 * t * np.sin(s * TAU))); poe(malha('miolo', V, F, FUBA, U), M=M_)
bolo(T(x, -8.665, VZ + .054, 0, 0, 1.9))
for i, x in enumerate(np.linspace(VX0 + .27, VX1 - .27, 4)): bloco(.42, .24, .006, .002, INOX, T(x, -8.655, VZ + .281)); g2 = rnd(60 + i); [sonho(T(x - .15 + .10 * a, -8.705 + .10 * b, VZ + .288, 0, 0, g2.uniform(0, 6))) for a in range(4) for b in range(2) if g2.random() > (.15 + .2 * i)]
# ---------------- provisório: 3 m de padaria de verdade atrás do vão, até o interior do Interiores 3 chegar
FY = -5.95; azul('dentro_fundo', (-24.30, FY), (1, 0), (0, -1), 4.62, lambda s: PZ, PZ + 2.69, 0., 111, False); azul('dentro_lado_a', (-24.30, FY), (0, -1), (1, 0), 2.98, lambda s: PZ, PZ + 2.69, 0., 112, False); azul('dentro_lado_b', (-19.68, FY), (0, -1), (-1, 0), 2.98, lambda s: PZ, PZ + 2.69, 0., 113, False)
CJ = 'dentro'; n = Nos('piso_dentro'); P = n.geo('Position'); a, b = [n.mat('GREATER_THAN', n.mat('FRACT', n.mat('MULTIPLY', n.eixo(P, i), 1.6667)), .5) for i in (0, 1)]; c = n.mist(lin('cdbf9c'), lin('6e2219'), n.mat('ABSOLUTE', n.mat('SUBTRACT', a, b))); c = n.mist(c, lin('4a3c2a'), n.faixa(n.ruido(2.4, P, 7), .45, .8, 0, .5)); PISD = n.fim(c, n.faixa(n.ruido(3, P, 5), .3, .7, .10, .32), n.relevo(n.ruido(40, P, 4), .0004, .5)); TETO = plano('teto', 'cfc6b2', .85, .001)
chapa3('piso_dentro', lambda s, t: (-24.30 + 4.62 * s, -8.72 + (FY + 8.72) * t, PZ + 0 * s), 2, 2, PISD); chapa3('teto_dentro', lambda s, t: (-24.30 + 4.62 * s, FY + (-8.95 - FY) * t, PZ + 2.69 + 0 * s), 2, 2, TETO)
for x0_, x1_, z0_, z1_ in ((-24.30, PX0, PZ, 4.05), (PX1, -19.68, PZ, 4.05), (-24.30, -19.68, 3.86, 4.05), (PX0, EN0 - .16, PZ, CTA - .04)): chapa3('costas', lambda s, t: (x1_ + (x0_ - x1_) * s, -8.915 + 0 * s, z0_ + (z1_ - z0_) * t), 1, 1, TETO)
KY = -6.95; bloco(3.05, .055, 1.02, .004, MADE, T(-22.70, KY - .29, PZ)); [bloco(.012, .012, .94, .003, LATG, T(q, KY - .322, PZ + .04)) for q in np.arange(-24.1, -21.2, .32)]; bloco(3.15, .64, .035, .010, MARC, T(-22.70, KY, PZ + 1.02)); bloco(.05, .60, 1.02, .004, MADE, T(-21.20, KY, PZ))
for z in (1.02, 1.42, 1.82): V, F, U = ripa(4.2, .32, .028, .004, 20, 5, .002); poe(malha('prateleira', V, F, MADC, U), M=T(-21.98, FY - .20, PZ + z)); [tubo([(q, FY - .01, PZ + z - .16), (q, FY - .15, PZ + z - .10), (q, FY - .30, PZ + z - .016)], .008, LATG, 5, 7) for q in (-23.8, -22.6, -21.4, -20.2)]
for k, z in enumerate((1.036, 1.436)):
    for i, x in enumerate(np.linspace(-23.65, -20.35, 6)):
        g2 = rnd(80 + i + 10 * k); w, d_, h = .46, .27, .12; M_ = T(x, FY - .20, PZ + z)
        for q in range(9): zz_ = .008 + q * .013; p = retred(w * (.90 + .10 * zz_ / h), d_ * (.90 + .10 * zz_ / h), .03, 3); P_ = [tuple(M_ @ Vector((a, b, zz_ + .002 * (1 if (j + q) % 2 else -1)))) for j, (a, b) in enumerate(p)]; tubo(P_ + [P_[0]], .0056, MADC, 1, 5, cur=False)
        if g2.random() > .22: [umpao(M_ @ T(-.15 + .10 * a + g2.normal() * .01, -.06 + .12 * b, .055 + .055 * c_ + g2.uniform(0, .02), g2.normal() * .25, g2.normal() * .2, PI / 2 + g2.normal() * .3), a + b + c_) for c_ in range(2) for a in range(4) for b in range(2) if g2.random() > .12 + .2 * c_]
CJ = 'dentro'; V, F, U = ripa(1.62, .86, .03, .004, 6, 2, 0); poe(malha('quadro_moldura', V, F, MADE, U), M=T(-21.98, FY - .03, PZ + 2.31, PI / 2)); chapa3('quadro_face', lambda s, t: (-22.76 + 1.56 * s, FY - .0465 + 0 * s, PZ + 1.92 + .78 * t), 1, 1, QUAD)
CM = T(-23.35, KY + .02, PZ + 1.056); bloco(.72, .46, .10, .015, INOX, CM); bloco(.70, .40, .26, .03, INOX, CM @ T(0, .02, .20)); bloco(.72, .44, .05, .012, BORD, CM @ T(0, .01, .46)); [tubo([tuple(CM @ Vector(p)) for p in ((q, -.18, .30), (q, -.235, .30), (q, -.235, .20))], .014, INOX, 3, 10) for q in (-.18, .18)]; [tubo([tuple(CM @ Vector(p)) for p in ((q, -.235, .245), (q + .02, -.36, .235))], .011, PRETO, 1, 8) for q in (-.18, .18)]; [poe(malha('eagle', *torno([(0, .0), (.03, .01), (.036, .05), (.02, .06), (0, .06)], 16)[:2], LATG), M=CM @ T(0, 0, .51))]
[lathe([(0, .002), (.020, 0), (.030, .045), (.033, .062), (.031, .062), (.026, .044), (0, .010)], 20, BRANCO, CM @ T(-.28 + .075 * i, .08 * (j % 2), .512 + .058 * k), c=0) for i in range(4) for j in range(2) for k in range(2)]
bloco(.36, .34, .20, .02, PRETO, T(-21.55, KY + .02, PZ + 1.056)); bloco(.30, .02, .20, .006, PRETO, T(-21.55, KY + .06, PZ + 1.26, -.25))
for x in (-23.3, -21.98, -20.6): CJ = 'dentro'; tubo([(x, -7.75, PZ + 2.69), (x, -7.75, PZ + 2.26)], .004, PRETO, 1, 6); lathe([(.02, .10), (.035, .09), (.12, .02), (.155, -.02), (.150, -.022), (.115, .015), (.03, .08)], 32, BORD, T(x, -7.75, PZ + 2.18), c=3); CJ = 'aceso'; V, F, U = bola(lambda u, v: (.034 * np.sin(v * PI) * np.cos(u), .034 * np.sin(v * PI) * np.sin(u), .045 * np.cos(v * PI)), 16, 12); poe(malha('lampada', V, F, OPAC, U), M=T(x, -7.75, PZ + 2.20))
# ================================================================ soltos
def saco_pao(cheio, mt, sem):      # saco de papel com pão dentro, dobrado em cima e furado pelo gancho; pendura pelo topo (0, 0, 0)
    def f():
        gg = rnd(sem); w, d, h = .185, .095, .30; p1, p2 = gg.uniform(0, 6, 2)
        def s_(s, t):
            u = s * TAU; e = ss(1.0, .60, t); qx = np.sign(np.cos(u)) * np.abs(np.cos(u)) ** .55; qy = np.sign(np.sin(u)) * np.abs(np.sin(u)) ** .75; bo = cheio * np.sin(np.clip(t * 1.35, 0, 1) * PI) ** .7; am = (.0034 * np.sin(u * 5 + t * 13 + p1) * np.sin(t * 19 + u * 2 + p2) + .0014 * np.sin(u * 11 + t * 37)) * (.35 + e); x = qx * w / 2 * (1 - .06 * bo) ; y = qy * (d / 2 * e * (.45 + .75 * bo) + .0022); return x * (1 - .10 * ss(.75, 1., t)) + am * .4, y + am * (.4 + .8 * e), -h + (h - .010) * t + .006 * np.sin(u * 3 + p1) * (t < .02)
        V, F, U = grade(64, 40, s_); poe(malha('papel_saco', V, F, mt, U)); V, F, U = grade(64, 5, lambda s, t: tuple(a * k + 0 for a, k in zip(s_(s, 0 * t), (1 - t, 1 - t, 1)))); poe(malha('fundo_saco', V, [q[::-1] for q in F], mt, np.asarray(U) * (.2, .1)))
        chapa3('dobra', lambda s, t: ((s - .5) * w * .90, -.0045 - .0012 * np.sin(t * PI) + 0 * s, -.040 + .032 * t), 8, 3, mt)
    return f
QUAIS = {0: (.95, SACK), 1: (.8, SACK), 3: (1., SAC2), 6: (.9, SACK), 7: (.75, SACK)}      # nove ganchos, quatro já levaram; um tem dono
for i, (ch, mt) in QUAIS.items(): gg = rnd(200 + i); SOLTO(f'saco_de_pao_{i + 1}', .32, 'papel', T(GX[i], YT - .0505 - .009, BZ - .036, -.02, gg.normal() * .05, gg.normal() * .06), saco_pao(ch, mt, 300 + i), 'carta')
def pingado():      # copo americano pela metade, com a marca do café com leite
    PER = [(0, .004), (.022, .0), (.0235, .004), (.030, .072), (.0325, .088), (.0308, .089), (.0285, .070), (.0215, .010), (0, .009)]; V, F, U = grade(60, 16, lambda s, t: (lambda r, z: (r * (1 + .018 * np.cos(s * TAU * 12) * (z < .068)) * np.cos(s * TAU), r * (1 + .018 * np.cos(s * TAU * 12) * (z < .068)) * np.sin(s * TAU), z))(np.interp(t, np.linspace(0, 1, 9), [q[0] for q in PER]), np.interp(t, np.linspace(0, 1, 9), [q[1] for q in PER]))); poe(malha('copo', V, F, BRANCO, U))
CAFE = plano('cafe_com_leite', '8a5a34', .12); ESPU = plano('espuma', 'c7a478', .6, .0006)
cpx, cpy = -23.86, -9.15; SOLTO('copo_pingado', .14, 'vidro', T(cpx, cpy, CTA + .0062), pingado, 'vidro'); SOLTO('pingado', .08, 'liquido', T(cpx, cpy, CTA + .0062), lambda: (lathe([(0, .0115), (.0196, .0115), (.0238, .0466), (0, .0466)], 40, CAFE, Matrix(), c=0), lathe([(.0240, .0466), (.0236, .0480), (.0229, .0476), (.0224, .0466)], 40, ESPU, Matrix(), c=0)))
SOLTO('pires', .15, 'louca', T(cpx, cpy, CTA + .0002), lambda: lathe([(0, .004), (.030, .0005), (.034, .002), (.058, .010), (.070, .016), (.0695, .018), (.056, .0125), (.034, .0052), (0, .0058)], 40, BRANCO, Matrix(), c=2))
MIO = plano('miolo_de_pao', 'e2cf9f', .9, .0016)
def napa():
    chapa3('guardanapo', lambda s, t: ((s - .5) * .15, (t - .5) * .15, .0010 + .0045 * np.abs(np.sin(s * 5 + t * 3)) * np.abs(s - .5)), 14, 14, ACUC); M_ = T(.0, 0, .0045, 0, 0, .5); XB = .018      # meio pão: casca até a mordida, miolo aberto na cara
    sec = lambda x: np.sqrt(np.clip(1 - np.abs(x / .078) ** 2.5, 0, 1)) ** .92
    def crosta(s, t): x = -.078 + (.078 + XB + .0035 * np.sin(s * TAU * 3 + 1)) * t; r = sec(x); a = s * TAU; ab = np.exp(-((a - PI / 2) / .26) ** 2) * ss(-.07, -.045, x); lab = np.exp(-((np.abs(a - PI / 2) - .42) / .15) ** 2) * ss(-.07, -.045, x); k = 1 - .30 * ab + .18 * lab; return x, .031 * r * k * np.cos(a), .020 + np.where(np.sin(a) < 0, .62, 1.) * .026 * r * k * np.sin(a)
    V, F, U = grade(56, 30, crosta); poe(malha('metade', V, F, PAOF, U), M=M_)
    def miolo(s, t): x0, y, z = crosta(s, np.ones_like(t)); q = 1 - t; P3_ = np.stack(np.broadcast_arrays(0 * s, y * 60, z * 60), -1); bu = ondas(np.stack([0 * s, y * q * 260, z * 260 * q], -1), 1.6, 4) + .6 * ondas(np.stack([0 * s, y * q * 620, z * 620 * q], -1), 1.4, 9); return x0 - .004 * np.sin(np.clip(t * 1.4, 0, 1) * PI / 2) + .0016 * bu * np.sin(np.clip(t * 3, 0, 1) * PI / 2), y * q * (.985), .020 + (z - .020) * q
    V, F, U = grade(56, 22, miolo); poe(malha('miolo_pao', V, F, MIO, U), M=M_)
SOLTO('pao_mordido', .05, 'pao', T(-23.62, -9.16, CTA + .0004, 0, 0, .3), napa, 'carta')
n = Nos('assento_gasto'); P = n.coord(); ve = n.ruido(4, n.mapa(P, (60, 2, 2)), 6); c = n.mist(lin('6a4320'), lin('9a6c36'), n.faixa(ve, .3, .7)); r2 = n.n('VectorMath', operation='LENGTH'); n.liga(n.mapa(P, (1, 1, 0)), r2.inputs[0]); r2 = r2.outputs[1]; c = n.mist(c, lin('c39a62'), n.mat('MULTIPLY', n.faixa(r2, .118, .146), n.faixa(n.ruido(30, P, 5), .35, .6))); an_ = None
for ax, ay in ((.046, .030), (-.030, -.052)): d_ = n.n('VectorMath', operation='DISTANCE'); n.liga(n.mapa(P, (1, 1, 0)), d_.inputs[0]); d_.inputs[1].default_value = (ax, ay, 0); k_ = n.mat('ABSOLUTE', n.mat('SUBTRACT', d_.outputs[1], .0325)); c = n.mist(c, lin('24140a'), n.mat('MULTIPLY', n.faixa(k_, .0022, .0004), n.faixa(n.ruido(26, P, 4), .30, .55, .15, .8)))
ASS = n.fim(c, n.mat('ADD', n.faixa(n.ruido(9, P, 5), .35, .7, .14, .42), n.mat('MULTIPLY', n.faixa(r2, .118, .146), .30)), n.relevo(n.mat('ADD', ve, n.mat('MULTIPLY', n.ruido(180, n.mapa(P, (6, .5, 1)), 3), .6)), .0005, .7), Coat_Weight=.2)
def banqueta():      # ferro e fórmica: assento redondo gasto, quatro pés, anel
    lathe([(0, .715), (.150, .715), (.162, .725), (.162, .745), (.150, .752), (0, .750)], 44, BORD, Matrix(), c=2); lathe([(0, .7525), (.146, .7535), (.146, .7515), (0, .7505)], 44, ASS, Matrix(), c=0)
    for k in range(4): a = k * PI / 2 + PI / 4; tubo([(.095 * math.cos(a), .095 * math.sin(a), .715), (.185 * math.cos(a), .185 * math.sin(a), .010)], .011, FERRO, 1, 10); lathe([(0, 0), (.015, 0), (.0155, .018), (.012, .022), (0, .022)], 14, BORR, T(.185 * math.cos(a), .185 * math.sin(a), 0), c=0)
    p = [(.157 * math.cos(a), .157 * math.sin(a), .245) for a in np.linspace(0, TAU, 33)]; tubo(p, .008, FERRO, 1, 8, cur=False)
SOLTO('banqueta_1', 4.2, 'metal', chao(-23.78, -9.52, .4, .13), banqueta, 'carta'); SOLTO('banqueta_2', 4.2, 'metal', chao(-24.36, -9.42, 1.1, .13), banqueta) if 0 else None
def cavalete4():
    for s in (-1, 1):
        A = T(0, s * .005, .84, s * .20, 0, 0)
        for x in (-.245, .245): V, F, U = ripa(.855, .040, .020, .003, 10, 5 + s, .001); poe(malha('perna', V, F, MADE, U), M=A @ T(x, 0, -.4275, 0, PI / 2))
        for z in (-.03, -.72): V, F, U = ripa(.47, .036, .018, .003, 8, 9, .001); poe(malha('trav', V, F, MADE, U), M=A @ T(0, s * -.001, z, PI / 2))
        chapa3('lousa', lambda a, b: ((a - .5) * .458 * (1 if s < 0 else -1), -.0 * a + s * .004, -.705 + .66 * b), 4, 4, LOU, A); chapa3('costas', lambda a, b: ((a - .5) * .458 * (-1 if s < 0 else 1), 0 * a - s * .002, -.705 + .66 * b), 4, 4, MADE, A)
SOLTO('cavalete', 6.5, 'madeira', chao(-22.02, -9.88, .16, .20), cavalete4, 'carta')
def caixote_pao(cor_):      # caixa plástica vazada de padaria, 60 x 40 x 15
    def f():
        w, d, h = .60, .40, .15; [tubo([(x, y, z) for x, y in retred(w, d, .03, 4)] + [(*retred(w, d, .03, 4)[0], z)], r_, cor_, 1, 6, cur=False) for z, r_ in ((.008, .008), (h - .010, .011), (.062, .004), (.104, .004))]
        P_ = retred(w, d, .03, 1); [tubo([(x, s * d / 2, .008), (x, s * d / 2, h - .01)], .0045, cor_, 1, 5) for x in np.linspace(-w / 2 + .04, w / 2 - .04, 13) for s in (-1, 1)]; [tubo([(s * w / 2, y, .008), (s * w / 2, y, h - .01)], .0045, cor_, 1, 5) for y in np.linspace(-d / 2 + .04, d / 2 - .04, 9) for s in (-1, 1)]; [tubo([(x, -d / 2, .008), (x, d / 2, .008)], .0045, cor_, 1, 5) for x in np.linspace(-w / 2 + .03, w / 2 - .03, 16)]; [tubo([(-w / 2, y, .009), (w / 2, y, .009)], .0045, cor_, 1, 5) for y in np.linspace(-d / 2 + .04, d / 2 - .04, 7)]
    return f
PLAB = plano('plastico_branco_velho', 'c9c2ae', .45, .0006); PLAA = plano('plastico_amarelo', 'c4932a', .42, .0006); cb = chao(-19.05, -9.36, .06, .24)
for i, c_ in enumerate((PLAB, PLAB, PLAA, PLAB)): gg = rnd(500 + i); SOLTO(f'caixa_de_pao_{i + 1}', 1.4, 'plastico', cb @ T(gg.normal() * .006, gg.normal() * .006, .1482 * i, 0, 0, gg.normal() * .035), caixote_pao(c_))
def farinha(sem):      # saco de 25 kg deitado, barriga, boca costurada
    def f():
        gg = rnd(sem); p1, p2 = gg.uniform(0, 6, 2); L, W_ = .66, .42
        def b(s, t, lado): x, y = (s - .5) * 2, (t - .5) * 2; k = np.clip(1 - np.abs(x) ** 3.2, 0, 1) ** .5 * np.clip(1 - np.abs(y) ** 2.6, 0, 1) ** .5; z = .070 * k * (1 + .10 * np.sin(x * 3 + p1) * np.cos(y * 4 + p2)) + .0035 * k * np.sin(y * 19 + 5 * x + p2) * np.abs(x); return y * W_ / 2 * (1 - .05 * x * x), x * L / 2 * (1 - .06 * (1 - y * y) * 0), .070 + (z if lado > 0 else -np.minimum(z, .066) * .98)
        V, F, U = grade(30, 40, lambda s, t: (lambda q: (q[0], q[1], q[2]))(b(t, s, 1))); poe(malha('farinha', V, F, FARI, np.asarray(U))); V, F, U = grade(30, 40, lambda s, t: b(t, s, -1)); poe(malha('farinha_b', V, [q[::-1] for q in F], FARI, np.asarray(U) * (.05, .05))); tubo([(q, .315, .070 + .003 * (-1) ** i) for i, q in enumerate(np.linspace(-.19, .19, 40))], .0014, BRANCO, 1, 4, cur=False)
    return f
fx = T(-19.98, -8.70, PZ + .0005, 0, 0, .10); SOLTO('saco_de_farinha_1', 25., 'farinha', T(-20.03, -8.45, PZ - .003, 0, 0, .06), farinha(601), 'carta'); SOLTO('saco_de_farinha_2', 25., 'farinha', T(-20.05, -8.47, PZ + .127, 0, 0, -.13), farinha(602), 'carta')
# folha, papel e mato
CJ = 'verde'
for i in range(34): x, y = (g.uniform(-25.0, -17.2), g.uniform(-10.62, -10.40)) if i % 3 else (g.uniform(-19.3, -17.2), g.uniform(-10.2, -9.2)); y = y - (.0 if y > -10.3 else .16); cai(x, y, g.uniform(.035, .062), (FO1, FO2, FO1, FO3)[i % 4], i)
[moita(x, y, n_, h) for x, y, n_, h in ((-24.62, -9.14, 12, .08), (-19.36, -9.16, 18, .10), (-17.9, -9.12, 10, .07), (-24.95, -10.50, 10, .05), (-18.6, -10.42, 9, .04))]; CJ = 'papel'
