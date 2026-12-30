# Farmácia Anchieta, Rua do Conjunto, Palmeiral. O armário é de 1938 e deu o nome à loja; ela abriu em 1983. python3 farmacia.py foto SAIDA% LARGURA AMOSTRAS CAM,CAM | monta
import sys; from kit import *; from medidas import *
MODO = sys.argv[1]; UC = json.load(open(TMP + 'caixas.json')); UP = json.load(open(TMP + 'papel.json')); UC, DC = UC['uv'], UC['cx']; UB = json.load(open(TMP + 'bairro.json'))
# ================================================================ materiais
PEROBA = cj(madeira('peroba', '5a3826', '7d553c', .42, .40, .0006), 'movel'); PINHO = cj(madeira('pinho', '9a7a54', 'b79a70', .4, .6), 'movel'); FUNDO = cj(madeira('fundo_armario', '4a2d1c', '6a4329', .5, .55), 'movel')
def mt(nome, cor, rug, bump=.0003, c='coisas', **k): return cj(plano(nome, cor, rug, bump, **k), c)
def met(nome, cor, rug, fer=0, c='coisas'): return cj(metal(nome, cor, rug, fer), c)
NIQ = met('niquel', 'b9b7ae', .22, .12); LAT = met('latao_velho', 'a98a52', .30); FER = met('ferro_preto', '4a4844', .5, .4); ACO_ = met('aco_liso', 'bcbdba', .20)
BRANCO = cj(esmalte('esmalte_branco', 'd9d9cf', 'cfcfc2', .12, '7a4a2c', .22), 'coisas'); AZUL = cj(esmalte('esmalte_azul', '3f6478', '4a7085', .42, '5f4636', .20), 'coisas'); PRT = mt('preto_plastico', '1d1d1f', .34); CZ = mt('cinza_plastico', '8f918c', .42); LOUCA = mt('louca', 'e2dfd2', .12, .0001, Coat_Weight=.5, Coat_Roughness=.05); BOR = mt('borracha', '232221', .72, .0008); VERD = mt('verde_tampa', '3c6b58', .35); KRA = mt('papelao', 'a5835a', .85, .0006); PRATA = mt('fita', 'c9b98c', .28); ROSC = mt('tampa_preta', '26221f', .4, .0004); ALG = mt('algodao', 'e8e6de', .95, .004); GELB = mt('forro_gelado', 'dfe3df', .32)
VID = m_vidro('vidro_balcao', (.95, .985, .97, 1), .018); VIDA = m_vidro('vidro_armario', (.95, .965, .94, 1), .03, .05); AMB = m_vidro('vidro_ambar', (.34, .13, .03, 1), .55, .06); VIDF = m_vidro('vidro_frio', (.92, .96, .97, 1), .06, .05); FOSCO = m_vidro('vidro_fosco', (.80, .86, .84, 1), .62, .4); GELC = m_vidro('gel', (.75, .88, .92, 1), .30, .06)
GLOBO = m_aceso('globo', (1, .80, .58), 3.4); TUB = m_aceso('tubo', (.86, 1, .93), 15); FRIO = m_aceso('frio', (.74, .90, 1), 7); LEDZ = m_aceso('led', (.2, 1, .35), 4); LEDF = m_aceso('lampada', (.80, .92, 1), 6); FAIXA = m_aceso('armario', (1, .78, .52), 4)
ATC, ATP, ATB, ATL, ATZ = m_atlas('caixas'), m_atlas('papel'), m_atlas('bairro'), m_atlas('ladrilho', True), m_atlas('azulejo', True)
def parede_m(nome, a, b, velha, mancha=()):      # tinta de rolo, demão antiga aparecendo, escorrido e pé encardido
    n = Nos(nome); P = n.coord(); g1, g2 = n.ruido(2.2, P, 6, .6), n.ruido(11, P, 6, .6); rolo = n.ruido(170, P, 3, .6); z = n.eixo(P, 2); c = n.mist(lin(a), lin(b), n.faixa(g1, .32, .68)); c = n.mist(c, (0, 0, 0, 1), n.mat('MULTIPLY', n.ruido(30, n.mapa(P, (1, 1, .10)), 4), .16)); c = n.mist(c, lin('5d5443'), n.mat('MULTIPLY', n.faixa(n.fresta(.22), .90, .30), .62)); c = n.mist(c, lin('77705c'), n.mat('MULTIPLY', n.faixa(z, 1.80, 1.54), n.mat('MULTIPLY', n.faixa(n.ruido(26, n.mapa(P, (1, 1, .22)), 6, .62), .36, .66), .42))); um = None
    for p, r in mancha: q = n.n('VectorMath', operation='DISTANCE'); n.liga(P, q.inputs[0]); q.inputs[1].default_value = p; d = n.faixa(n.mat('ADD', q.outputs[1], n.mat('MULTIPLY', n.mat('SUBTRACT', n.ruido(2.6, P, 5, .6), .5), r * 1.7)), r, 0); um = d if um is None else n.mat('MAXIMUM', um, d)
    if um: an = n.mat('SINE', n.mat('MULTIPLY', n.mat('ADD', um, n.mat('MULTIPLY', g1, 1.3)), 13)); c = n.mist(c, lin('8d7a50'), n.mat('MULTIPLY', n.faixa(n.mat('ADD', um, n.mat('MULTIPLY', n.mat('SUBTRACT', g1, .5), 1.4)), .20, .75), .55)); c = n.mist(c, lin('6b5530'), n.mat('MULTIPLY', n.mat('MULTIPLY', n.faixa(an, .86, 1), um), .38))
    q = n.mat('ADD', n.mat('MULTIPLY', um or 0., .22), n.mat('ADD', n.mat('MULTIPLY', g1, .4), n.mat('MULTIPLY', n.ruido(17, P, 6, .62), .6))); l1, l2 = n.faixa(q, .672, .677), n.faixa(q, .705, .710); c = n.mist(n.mist(c, lin(velha), l1), lin('a39a86'), l2); h = n.mat('ADD', n.mat('MULTIPLY', n.mat('ADD', l1, l2), -1.2), n.mat('MULTIPLY', rolo, .20)); return cj(n.fim(c, n.mist(n.faixa(g2, .3, .7, .52, .70), .9, l1), n.relevo(h, .0016, .8, n.relevo(n.ruido(60, P, 4), .0012, .4))), 'parede')
TINTA = parede_m('tinta_parede', 'a3b1aa', 'b2bcb3', '8fa7a4', (((3.6, 4.3, 3.2), .9), ((-3.2, 8.8, 3.1), .8))); GESSO = parede_m('gesso_forro', 'd2d0c4', 'dad8cc', 'bdb7a6', (((3.3, 4.4, 3.4), .7), ((-2.2, 7.6, 3.4), .9))); OLEO = parede_m('barra_a_oleo', '4f6f7a', '5b7c85', 'a9aa98', (((-5.9, 1.2, .3), .8),)); MASSA = cj((lambda n: n.fim(n.mist(lin('8a8374'), lin('5d5648'), n.faixa(n.ruido(12, None, 6), .3, .7)), .92, n.relevo(n.ruido(120, None, 4), .0015, .8)))(Nos('rejunte')), 'parede')
n = Nos('marmore'); P = n.coord(); v1 = n.ruido(2.4, P, 8, .62, 1.1); v2 = n.ruido(6, P, 6, .6, .9); f1 = n.mat('ABSOLUTE', n.mat('SUBTRACT', v1, .5)); f2 = n.mat('ABSOLUTE', n.mat('SUBTRACT', v2, .5)); c = n.mist(lin('d6d3ca'), lin('c3c1b9'), n.faixa(n.ruido(4, P, 5), .3, .7)); c = n.mist(c, lin('7d7f80'), n.mat('MULTIPLY', n.faixa(f1, .030, .0), .62)); c = n.mist(c, lin('8f8c86'), n.mat('MULTIPLY', n.faixa(f2, .016, .0), .38)); c = n.mist(c, lin('9a8259'), n.mat('MULTIPLY', n.faixa(n.ruido(6, P, 6), .56, .74), .30)); MARM = cj(n.fim(c, n.faixa(n.ruido(9, P, 6), .3, .7, .14, .36), n.relevo(n.ruido(40, P, 5), .0005, .5)), 'movel')
n = Nos('granito_soleira'); P = n.coord(); q = n.vor(260, P); GRAN = cj(n.fim(n.mist(n.mist(lin('8f8c86'), lin('55524e'), n.faixa(q, .25, .55)), lin('b5afa2'), n.faixa(n.ruido(150, P, 2), .56, .62)), n.faixa(n.ruido(8, P, 5), .3, .7, .3, .6), n.relevo(n.ruido(90, P, 4), .0006, .5)), 'parede')
# ================================================================ casca
CO_A = ['d8d9cf', 'd0d2c8', 'dddcd0', 'c6cbc4']
def ladr(w, h, e, chf): q = np.array([-1, -1 + chf, -1 + 3 * chf, 1 - 3 * chf, 1 - chf, 1]); m = len(q); X, Y = np.meshgrid(q * w / 2, q * h / 2); k = np.array([.25, .85, 1, 1, .85, .25]); V = np.stack([X, Y, e * np.minimum(k[None], k[:, None])], -1).reshape(-1, 3); F = [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(m - 1) for i in range(m - 1)]; b = list(range(m)) + [j * m + m - 1 for j in range(1, m)] + [(m - 1) * m + i for i in range(m - 2, -1, -1)] + [j * m for j in range(m - 2, 0, -1)]; k0 = len(V); V = np.concatenate([V, V[b] * (1, 1, 0) - (0, 0, .004)]); return V, F + [(b[i], k0 + i, k0 + (i + 1) % len(b), b[(i + 1) % len(b)]) for i in range(len(b))]
def casas(w, h, e, chf, mt_, nome):      # 16 variantes, cada uma lendo a sua casa do atlas
    V, F = ladr(w, h, e, chf); o = []
    for v in range(16): c, l = v % 4, v // 4; U = np.stack([(c + .5 + V[:, 0] / w * .985) / 4, (l + .5 + V[:, 1] / h * .985) / 4], -1); o.append(malha(f'{nome}{v}', V, F, mt_, U))
    return o
LA, AZ = casas(.1975, .1975, .008, .012, ATL, 'ladrilho'), casas(.1515, .1515, .008, .016, ATZ, 'azulejo')
pe_('piso'); NX, NY = int((X1 - X0) / .2) + 1, int((YF - Y0) / .2) + 1; r_ = rnd(5)
for i in range(NX):
    for j in range(NY):
        x, y = X1 - .1 - i * .2, YF - .1 - j * .2
        if x < LADR[0] or y < LADR[1]: continue
        # caminho: da porta até o balcão, a frente do balcão e a balança
        d = min(abs(x - .9) if y < 6.4 else 9, abs(y - 6.05) * 1.1 if -1.2 < x < 3.4 else 9, np.hypot(x - 2.85, y - 5.28) * 1.2); gas = r_.random() < np.clip(1.25 - d / .62, .04, .95); v = int(r_.integers(8)) + (8 if gas else 0); v = v if v not in (3, 6, 11, 14) or r_.random() < .30 else (v + 2) % 8 + (8 if gas else 0); q = poe(LA[v], M=T(x + r_.normal() * .0005, y + r_.normal() * .0005, -.0085 + r_.normal() * .0005, r_.normal() * .0022, r_.normal() * .0022, int(r_.integers(4)) * PI / 2 + r_.normal() * .0025)); k = r_.uniform(.62, .74) * (1 - .12 * (y > 7.3)) * (1 - .30 * np.clip(1 - min(X1 - x, x - X0, 9 if y < 6 else abs(y - 6.42), abs(YF - y)) / .22, 0, 1)); q.color = (k, k * .985, k * .94, 1)
pe_('massa'); V, F, U = grade(40, 44, lambda s, t: (LADR[0] + s * (X1 - LADR[0] + .1), LADR[1] + t * (YF - LADR[1] + .1), -.0040 + .0005 * ondas(np.stack([s * 8, t * 8, 0 * s], -1), 9, 2))); poe(malha('massa_piso', V, F, MASSA, U)); ZA = 1.545
# vermelhão: cimento queimado com pó xadrez, encerado, gasto no caminho e remendado
n = Nos('vermelhao'); P = n.coord(); X_e, Y_e = n.eixo(P, 0), n.eixo(P, 1); a1, a2, a3 = n.ruido(1.1, P, 6, .6), n.ruido(6, P, 7, .62), n.ruido(60, P, 5, .6); c = n.mist(lin('6f3a30'), lin('87503f'), n.faixa(a1, .32, .68)); c = n.mist(c, lin('59302a'), n.mat('MULTIPLY', n.faixa(a2, .46, .80), .30)); via = n.mat('MAXIMUM', n.faixa(n.mat('ABSOLUTE', n.mat('SUBTRACT', X_e, -2.55)), .75, .15), n.mat('MAXIMUM', n.faixa(n.mat('ABSOLUTE', n.mat('SUBTRACT', X_e, .75)), 1.1, .25), n.faixa(n.mat('ABSOLUTE', n.mat('SUBTRACT', Y_e, .9)), .8, .2))); via = n.mat('MULTIPLY', via, n.faixa(n.ruido(3, P, 8, .7), .25, .75)); c = n.mist(c, lin('96786a'), n.mat('MULTIPLY', via, .55)); jx = n.mat('ABSOLUTE', n.mat('SUBTRACT', n.mat('FRACT', n.mat('ADD', n.mat('MULTIPLY', X_e, .8), n.mat('MULTIPLY', a2, .004))), .5)); jy = n.mat('ABSOLUTE', n.mat('SUBTRACT', n.mat('FRACT', n.mat('ADD', n.mat('MULTIPLY', Y_e, .8), n.mat('MULTIPLY', a2, .004))), .5)); jun = n.mat('MAXIMUM', n.faixa(jx, .0045, .0020), n.faixa(jy, .0045, .0020)); c = n.mist(c, lin('33201b'), n.mat('MULTIPLY', jun, .85)); tri = n.faixa(n.vor(.55, n.mapa(P, d=(3.1, 1.7, 0)), 'DISTANCE_TO_EDGE'), .0035, .0); tri = n.mat('MULTIPLY', tri, n.faixa(a1, .50, .56)); c = n.mist(c, lin('2c1b17'), n.mat('MULTIPLY', tri, .8)); re = n.n('VectorMath', operation='DISTANCE'); n.liga(P, re.inputs[0]); re.inputs[1].default_value = (-2.5, 5.9, 0); rem = n.faixa(n.mat('ADD', re.outputs[1], n.mat('MULTIPLY', a2, .35)), .66, .655); c = n.mist(c, n.mist(lin('8b857b'), lin('777066'), a2), rem); c = n.mist(c, lin('241a15'), n.mat('MULTIPLY', n.faixa(n.fresta(.16), .85, .25), .6)); h = n.mat('ADD', n.mat('MULTIPLY', a3, .25), n.mat('ADD', n.mat('MULTIPLY', a2, .5), n.mat('MULTIPLY', n.mat('ADD', jun, tri), -1.4))); VERMELHAO = cj(n.fim(c, n.mist(n.mist(n.faixa(a2, .3, .7, .24, .44), .62, via), .8, rem), n.relevo(h, .0018, .7)), 'chao')
def chao_v(x0, x1, y0, y1, nm): nx, ny = int((x1 - x0) / .2) + 2, int((y1 - y0) / .2) + 2; V, F, U = grade(nx, ny, lambda s, t: (x0 + s * (x1 - x0), y0 + t * (y1 - y0), .0004 * ondas(np.stack([(x0 + s * (x1 - x0)) * 2, (y0 + t * (y1 - y0)) * 2, 0 * s], -1), 3, 5))); poe(malha(nm, V, F, VERMELHAO, U))
chao_v(X0, X1, Y0 - .32, LADR[1] - .012, 'vermelhao_frente'); chao_v(X0, LADR[0] - .012, LADR[1] - .012, YF, 'vermelhao_esq'); pe_('massa'); [poe(malha('emenda', *[(q := varre(p, np.array([(-.012, -.006), (.012, -.006), (.011, .0012), (-.011, .0012)]), tampa=False))[0] + ondas(q[0], 30, 2)[:, None] * [.0012, .0012, .0004], q[1]], MASSA)) for p in (np.stack([np.linspace(LADR[0] - .012, X1, 60), np.full(60, LADR[1] - .010), np.zeros(60)], -1), np.stack([np.full(60, LADR[0] - .010), np.linspace(LADR[1] - .012, YF, 60), np.zeros(60)], -1))]
def parede_az(o, d, nn, L, nome, furos=()):      # azulejo de 15 até 1,53 m, filete azul, rodapé azul; atrás, argamassa
    global PE; pe_('azulejo'); nc = int(L / .1545) + 1; X = Vector((*d, 0)); N_ = Vector((*nn, 0)); Z = Vector((0, 0, 1)); inv = X.cross(Z).dot(N_) < 0; Xr = -X if inv else X; R_ = Matrix((Xr, Z, N_)).transposed().to_4x4(); ang = math.atan2(d[1], d[0])
    for i in range(nc):
        w = min(.1545, L - i * .1545)
        if w < .02: continue
        s = i * .1545 + w / 2
        if any(a - .02 < s < b + .02 for a, b in furos): continue
        for j in range(10):
            p = Vector((o[0] + d[0] * s, o[1] + d[1] * s, .0772 + j * .1545)); v = int(g.integers(16)); v = v if v not in (5, 13) or g.random() < .35 else 2; q = poe(AZ[v], M=Matrix.Translation(p - N_ * (.004 + g.uniform(-.0005, .0005))) @ R_ @ T(0, 0, 0, g.normal() * .0035, g.normal() * .0035, g.normal() * .003 + int(g.integers(4)) * PI / 2 * (w > .154)) @ Matrix.Diagonal((w / .1545, 1, 1, 1))); k = g.uniform(.90, 1.02) * (.80 + .20 * min(1, j / 4)) * (.90 if j == 9 else 1); k *= .82 if g.random() < .02 else 1; q.color = tuple(np.array(lin('3f6176' if j == 0 else CO_A[int(g.integers(4))])[:3]) * k) + (1,)
        q = poe(LIS_[i % 16], M=T(o[0] + d[0] * s, o[1] + d[1] * s, 1.5555 + g.normal() * .0006, 0, 0, ang) @ Matrix.Diagonal((w / .1545, 1, 1, 1))); q.color = lin('466a80')
    pe_('massa'); bordas = [0.] + [e for f in sorted(furos) for e in (f[0] + .02, f[1] - .02)] + [L]
    for a, b in zip(bordas[::2], bordas[1::2]): V, F, U = grade(2, 2, lambda s, t: (o[0] + d[0] * (a + s * (b - a)) - nn[0] * .008, o[1] + d[1] * (a + s * (b - a)) - nn[1] * .008, t * 1.56)); poe(malha('argamassa', V, F if not inv else [q[::-1] for q in F], MASSA, U))
LIS_ = []
for v in range(16): V, F, U = varre(np.stack([np.linspace(-.0758, .0758, 4), np.zeros(4), np.zeros(4)], -1), np.array([(math.cos(a) * .012, math.sin(a) * .013) for a in np.linspace(0, TAU, 11)[:-1]]), [.93, 1, 1, .93]); c, l = v % 4, v // 4; LIS_.append(malha(f'filete{v}', V, F, ATZ, np.stack([(c + .5 + V[:, 0] / .16) / 4, (l + .5 + V[:, 2] / .16) / 4], -1)))
parede_az((X1, YF), (0, -1), (-1, 0), YF - Y0, 'dir'); parede_az((X0, YF), (1, 0), (0, -1), X1 - X0, 'fundo', [(PORTA_SALA[0] - X0 - .06, PORTA_SALA[1] - X0 + .06), (PORTA_ESTOQUE[0] - X0 - .06, PORTA_ESTOQUE[1] - X0 + .06)])
pe_('parede')
def pano(o, d, nn, L, z0, z1, nome, m=TINTA, furo=()):
    f = lambda s, t: np.stack([o[0] + d[0] * s * L, o[1] + d[1] * s * L, z0 + (z1 - z0) * t], -1); nx, nz = max(4, int(L / .12)), max(3, int((z1 - z0) / .12)); s, t = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, nz + 1)); V = f(s, t).reshape(-1, 3); q = .0045 * ondas(V, 2.4, 3) + .0016 * ondas(V, 8, 6); V[:, :2] += np.array(nn)[None] * q[:, None]; w = nx + 1; F = [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(nz) for i in range(nx)]; cr = d[0] * nn[1] - d[1] * nn[0]; poe(malha(nome, V, F if cr < 0 else [k[::-1] for k in F], m))
pano((X1, YF), (0, -1), (-1, 0), YF - Y0, 1.55, PD, 'parede_dir'); pano((X0, YF), (0, -1), (1, 0), YF - Y0, 1.55, PD, 'parede_esq'); pano((X0, YF), (0, -1), (1, 0), YF - Y0, 0, 1.55, 'barra_oleo', OLEO); perfil([(X0 + .006, YF, 1.55), (X0 + .006, (Y0 + YF) / 2, 1.55), (X0 + .006, Y0, 1.55)], np.array([(-.012, -.010), (.006, -.010), (.010, 0), (.006, .010), (-.012, .010)]), OLEO)
for a, b in ((X0, PORTA_ESTOQUE[0] - .05), (PORTA_ESTOQUE[1] + .05, PORTA_SALA[0] - .05), (PORTA_SALA[1] + .05, X1)): pano((a, YF), (1, 0), (0, -1), b - a, 1.55, PD, 'parede_fundo')
for p in (PORTA_ESTOQUE, PORTA_SALA): pano((p[0] - .05, YF), (1, 0), (0, -1), p[1] - p[0] + .1, p[2] + .05, PD, 'sobreporta')
V, F, U = grade(64, 70, lambda s, t: (X0 + s * (X1 - X0), Y0 + t * (YF - Y0), PD + .004 * ondas(np.stack([s * 7, t * 8, 0 * s], -1), 1.6, 4))); poe(malha('forro', V, [q[::-1] for q in F], GESSO, U)); 
for yv in (3.12, 6.05): x = np.linspace(X0 - .05, X1 + .05, 120); V, F, U = varre(np.stack([x, np.full(120, yv), PD - .09 + .003 * np.sin(x * 2)], -1), retred(.18, .22, .012, 4), tampa=False); V += ondas(V, 9, 7)[:, None] * .0025; poe(malha('viga', V, F, GESSO, U))
# espessura de verdade atrás da pele: sem ela o sol passa pela emenda da parede com a laje
for x0, x1, y0, y1, z0, z1 in ((X1 + .012, X1 + .16, Y0 - .25, YF + .16, -.05, PD + .2), (X0 - .16, X0 - .012, Y0 - .25, YF + .16, -.05, PD + .2), (X0 - .16, X1 + .16, Y0 - .25, YF + .16, PD + .014, PD + .2), (X0, PORTA_ESTOQUE[0] - .04, YF + .012, YF + .12, -.05, PD + .02), (PORTA_ESTOQUE[1] + .04, PORTA_SALA[0] - .04, YF + .012, YF + .12, -.05, PD + .02), (PORTA_SALA[1] + .04, X1, YF + .012, YF + .12, -.05, PD + .02), (X0, X1, YF + .012, YF + .12, 2.16, PD + .02)): bloco(x1 - x0, y1 - y0, z1 - z0, .002, MASSA, T((x0 + x1) / 2, (y0 + y1) / 2, z0), 'alvenaria', 2)
# frente: três vãos entre pilares, viga em cima, soleira de granito gasto
YA = Y0 - .25; FACH = parede_m('reboco_frente', 'a9a699', 'b5b2a5', '7f9a98'); cs = [X0 - .15] + [q for v in VAOS for q in v] + [X1 + .15]
for a, b in zip(cs[::2], cs[1::2]): V, F, U = almofada(b - a, .25, PD, .006, 3); V = np.concatenate([V]); m_ = T((a + b) / 2, Y0 - .125, 0); me = malha('pilar', V, F, FACH, U); poe(me, M=m_)
for a, b in VAOS: V, F, U = almofada(b - a + .02, .25, PD - VH, .005, 3); poe(malha('verga', V, F, FACH, U), M=T((a + b) / 2, Y0 - .125, VH)); pe_('soleira'); bloco(b - a, .27, .022, .004, GRAN, T((a + b) / 2, Y0 - .13, -.018)); pe_('parede')
# ================================================================ grade de enrolar: de dia sobe para a caixa, à noite fecha; a do meio tem a janelinha do plantão
GAL = met('galvanizado', '9a9c9a', .36, .30); pe_('caixa_da_grade')
for k, (a, b) in enumerate(VAOS): V, F, U = varre([(a + .01, Y0 + .115, VH + .16), ((a + b) / 2, Y0 + .115, VH + .16), (b - .01, Y0 + .115, VH + .16)], retred(.235, .27, .012, 3)); poe(malha('caixa_grade', V, F, GAL, U)); [perfil([(x, YG, .004), (x, YG, 1.3), (x, YG, VH)], np.array([(-.022, -.018), (.022, -.018), (.022, .018), (.012, .018), (.012, -.008), (-.012, -.008), (-.012, .018), (-.022, .018)]) if k < 9 else None, GAL) for x in (a + .022, b - .022)]
JAN = (-1.22, -.82, 1.10, 1.44)      # janelinha: x0, x1, z0, z1
def grade_r(M_, a, b, jan=False):
    w = b - a - .06; x0 = -w / 2; el = []
    for i in range(int((VH - .06) / .085)):
        z = -VH + .10 + i * .085; zz = z + VH; cx_ = (a + b) / 2; tr = [(-w / 2, w / 2)]
        if jan and JAN[2] < zz < JAN[3]: tr = [(-w / 2, JAN[0] - cx_), (JAN[1] - cx_, w / 2)]
        for p, q in tr: tubo([tuple(M_ @ Vector((x, .0, z + .0015 * math.sin(x * 3 + i)))) for x in np.linspace(p, q, 5)], .0075, GAL, 1, 8)
        for j in range(int(w / .22) + 1):
            x = -w / 2 + .03 + j * .22 + (.11 if i % 2 else 0)
            if x > w / 2 or (jan and JAN[2] - .09 < zz < JAN[3] and JAN[0] - .02 < x + cx_ < JAN[1] + .02): continue
            poe(ELO, M=M_ @ T(x, 0, z + .0425))
    bloco(w, .045, .065, .006, GAL, M_ @ T(0, 0, -VH + .004)); [tubo([tuple(M_ @ Vector((x + e, -.022, -VH + z))) for e, z in ((-.05, .035), (-.045, .055), (.045, .055), (.05, .035))], .006, FER, 3, 8) for x in (-.4, .4)]
    if jan:
        c0, c1, z0, z1 = JAN[0] - cx_, JAN[1] - cx_, JAN[2] - VH, JAN[3] - VH; [bloco(l, .022, .022, .002, GAL, M_ @ T(x, 0, z), s=2) for l, x, z in ((c1 - c0 + .02, (c0 + c1) / 2, z0 - .02), (c1 - c0 + .02, (c0 + c1) / 2, z1))]; [bloco(.022, .022, z1 - z0, .002, GAL, M_ @ T(x, 0, z0), s=2) for x in (c0, c1)]; bloco(c1 - c0 + .06, .20, .012, .003, GAL, M_ @ T((c0 + c1) / 2, .02, z0 - .034)); folha('noite22', .42, .215, M_ @ T((c0 + c1) / 2, -.010, z1 + .20), UB, ATB, 0., .001, 'aviso_noite', nx=2, ny=1)
def elo_():
    V, F, U = almofada(.022, .010, .100, .003, 2); return malha('elo_grade', V - [0, 0, .05], F, GAL, U)
ELO = elo_()
for k, (a, b) in enumerate(VAOS): X_(f'grade_{k + 1}', grade_r, T((a + b) / 2, YG, VH), 0, a, b, k == 1)
pe_('parede_coisas'); bloco(.055, .022, .085, .006, PRT, T(-2.61, YA - .006, 1.30)); giro([(0, .014), (.010, .012), (.012, 0)], NIQ, T(-2.61, YA - .016, 1.345, PI / 2), 18)      # campainha
# ================================================================ caixas: seis faces, cada uma no seu lugar do atlas
CXM = {}
def cx(id_, solto=True):
    if id_ in CXM: return CXM[id_]
    q = DC[id_]; w, h, d = q['w'], q['h'], q['d']; r = .0009; Vs, Fs, Us, k = [], [], [], 0
    def face(o, a, b, la, lb, uv):      # painel com a dobra arredondada: 4x4
        nonlocal k; e = np.array([-1, -1 + 2 * r / la, 1 - 2 * r / la, 1]); e2 = np.array([-1, -1 + 2 * r / lb, 1 - 2 * r / lb, 1]); s, t = np.meshgrid(e, e2); N_ = np.cross(a, b); re = np.maximum(np.abs(s) == 1, np.abs(t) == 1) * r * .55; dent = (np.abs(s) == 1) * r * .30; dent2 = (np.abs(t) == 1) * r * .30; V = o + (s * la / 2 - np.sign(s) * dent)[..., None] * a + (t * lb / 2 - np.sign(t) * dent2)[..., None] * b - re[..., None] * N_; Vs.append(V.reshape(-1, 3)); Fs.extend([(k + j * 4 + i, k + j * 4 + i + 1, k + (j + 1) * 4 + i + 1, k + (j + 1) * 4 + i) for j in range(3) for i in range(3)]); Us.append(np.stack([uv[0] + (s + 1) / 2 * (uv[2] - uv[0]), uv[1] + (t + 1) / 2 * (uv[3] - uv[1])], -1).reshape(-1, 2)); k += 16
    X, Y, Z = np.eye(3); c = np.array([0, 0, h / 2]); f, t_, s_ = UC[id_ + ':f'], UC[id_ + ':t'], UC[id_ + ':s']; face(c - Y * d / 2, X, Z, w, h, f); face(c + Y * d / 2, -X, Z, w, h, f); face(c + X * w / 2, Y, Z, d, h, s_); face(c - X * w / 2, -Y, Z, d, h, s_); face(c + Z * h / 2, X, Y, w, d, t_); face(c - Z * h / 2, X, -Y, w, d, t_)
    me = malha('C_' + id_, np.concatenate(Vs), Fs, ATC, np.concatenate(Us)); CXM[id_] = solta(me, id_, q['kg'], 'papelao'); return me
def fila(id_, m, x, y0, z, col, prof, alt, falta=.18, folga=.0025):      # facetas lado a lado, fundo e empilhadas; y0 é a beira da frente
    q = DC[id_]; w, h, d = q['w'], q['h'], q['d']
    for c in range(col):
        some = 1 if g.random() < falta else 0; dz = int(g.integers(0, 3)) if alt > 2 and g.random() < .45 else 0
        for p in range(some, prof):
            for a in range(max(1, alt - dz) if p == some else alt): poe(cx(id_), M=m @ T(x + (c + .5) * (w + folga) + g.normal() * .0008, y0 + d / 2 + p * (d + .003) - (g.uniform(0, .006) if p == some else 0), z + a * (h + .0003), 0, 0, float(np.clip(g.normal() * .035, -.8 * min(folga / d, .003 / w), .8 * min(folga / d, .003 / w)))))
    return x + col * (w + folga)
# ================================================================ armário de peroba da farmácia velha (1938)
A0, A1, AY, AH = ARM; AL = A1 - A0; MA_ = T(A0, AY, 0); pe_('armario'); DB, DC_ = .50, .345; NB = 4; LB = AL / NB
bloco(AL - .03, DB - .05, .085, .004, FUNDO, MA_ @ T(AL / 2, -DB / 2 + .01, 0)); tab(AL + .02, .11, .022, PEROBA, MA_ @ T(AL / 2, -DB - .002, .052, PI / 2), 3, .006, .001, 14, 4)
for i in range(NB + 1): tab(.80, DB, .026, PEROBA, MA_ @ T(np.clip(i * LB, .013, AL - .013), -DB / 2, .49, 0, PI / 2), 10 + i, .003)
for z in (.105, .885): tab(AL, DB - .005, .022, PEROBA, MA_ @ T(AL / 2, -DB / 2, z), int(z * 100), .003, .001, 12)
perfil([(A0 - .028, AY - DB - .012, .915), (A0 + AL / 2, AY - DB - .012, .915), (A1 + .028, AY - DB - .012, .915)], np.array([(-.018, -.016), (.004, -.018), (.020, -.004), (.024, .008), (.016, .017), (-.018, .017)]) * (1, 1), PEROBA); tab(AL + .05, DB, .030, PEROBA, MA_ @ T(AL / 2, -DB / 2, .915), 31, .004, .0008, 14)
def gaveta(M_, w, h, k):      # frente com almofada, etiqueta de louça e puxador de concha
    bloco(w, h, .020, .003, PEROBA, M_ @ T(0, 0, 0, PI / 2), s=3); V, F, U = almofada(w - .055, h - .055, .010, .007, 4); poe(malha('almofada', V, F, PEROBA, U), M=M_ @ T(0, -.017, 0, PI / 2)); folha(f'gav{k % 24}', .098, .039, M_ @ T(0, -.0285, h * .13), UP, ATP, 0., .0008, nx=2, ny=1); [giro([(0, .0020), (.0026, .0014), (.0030, 0)], LAT, M_ @ T(s * .053, -.0275, h * .13, PI / 2), 10, 0) for s in (-1, 1)]
    a = np.linspace(0, PI, 13); V, F, U = grade(12, 6, lambda s, t: (.034 * np.cos(s * PI) * np.sin(.25 + t * 1.32), -.020 * np.sin(s * PI) ** .8 * np.sin(t * PI * .5 + .2) - .0270, .016 * np.cos(t * PI * .5) + 0 * s)); poe(malha('concha', V, F, LAT, U), M=M_ @ T(0, 0, -h * .27))
for i in range(NB * 2):
    for j in range(3): w, h = LB / 2 - .012, .245; gaveta(MA_ @ T((i + .5) * LB / 2, -DB - .001 + (.030 if False else 0) - (.055 if (i, j) == (5, 2) else 0), .245 + j * .256), w, h, i * 3 + j)
m_ = MA_ @ T(5.5 * LB / 2, -DB - .056 + .20, .757); w_ = LB / 2 - .03; [bloco(.010, .36, .17, .001, PINHO, m_ @ T(s * w_ / 2, 0, -.10), s=2) for s in (-1, 1)]; bloco(w_, .36, .006, .001, PINHO, m_ @ T(z=-.095), s=2)      # a gaveta aberta tem lado e fundo
for i in range(NB): tab(.78, .020, .018, FUNDO, MA_ @ T((i + .5) * LB, -DB + .010, .49, 0, PI / 2), 60 + i, .002)
ZP = [.932, 1.300, 1.560, 1.820, 2.085]; ZT = 2.345      # nichos
for i in range(NB + 1): x = np.clip(i * LB, .014, AL - .014); tab(ZT - .92, DC_, .026, PEROBA, MA_ @ T(x, -DC_ / 2, (ZT + .92) / 2, 0, PI / 2), 80 + i, .003, .0008); perfil([(A0 + x, AY - DC_ - .004, .934), (A0 + x, AY - DC_ - .004, 1.6), (A0 + x, AY - DC_ - .004, ZT)], np.array([(-.018, .0), (-.018, .006), (-.010, .008), (-.006, .013), (.006, .013), (.010, .008), (.018, .006), (.018, 0)]) if False else np.array([(0., -.018), (.006, -.018), (.008, -.010), (.013, -.006), (.013, .006), (.008, .010), (.006, .018), (0, .018)]), PEROBA, cima=(1, 0, 0))
for z in ZP[1:] + [ZT]: [tab(LB - .026, DC_ - .012, .019, PEROBA, MA_ @ T((i + .5) * LB, -DC_ / 2 + .004, z - .0098, g.normal() * .002, g.normal() * .0015), int(z * 100) + i, .003, .0014) for i in range(NB)]
for k in range(int(AL / .098)): tab(ZT - .92, .096, .010, FUNDO, MA_ @ T(.049 + k * .098, -.006, (ZT + .92) / 2, 0, PI / 2) @ T(rz=0, rx=PI / 2), 120 + k, .002, .0004, 6)
co = np.array([(0, 0), (.012, 0), (.012, .020), (.020, .030), (.032, .036), (.044, .050), (.050, .072), (.066, .078), (.066, .094), (0, .094)]); zc = AH - .094      # cornija
for z0 in (zc,):
    p = [(0, 0), (0, -DC_), (AL, -DC_), (AL, 0)]; Vv = []; nn = [(-1, 0), (-1, -1), (1, -1), (1, 0)]; k = len(co); Vv = np.array([(A0 + a + na * c, AY + b + nb * c, z0 + h) for (a, b), (na, nb) in zip(p, nn) for c, h in co]); F = [(j * k + i, (j + 1) * k + i, (j + 1) * k + i + 1, j * k + i + 1) for j in range(3) for i in range(k - 1)]; fp = []
    for j in range(3):      # facetas separadas, para a quina ficar viva na esquadria e macia no perfil
        q = Vv[j * k:(j + 2) * k]; poe(malha('cornija', q, [(i, k + i, k + i + 1, i + 1) for i in range(k - 1)], PEROBA))
tab(AL, DC_, .02, PEROBA, MA_ @ T(AL / 2, -DC_ / 2, AH - .02), 140, .003, .001, 12); folha('friso', AL - .05, .118, MA_ @ T(AL / 2, -DC_ - .006, (ZT + zc) / 2 + .003), UP, ATP, 0., .002, 'friso', nx=24, ny=1); bloco(AL, .012, zc - ZT, .002, PEROBA, MA_ @ T(AL / 2, -DC_ + .004, ZT))
pe_('aceso_armario')
for i in range(NB): bloco(LB - .10, .012, .006, .002, FAIXA, MA_ @ T((i + .5) * LB, -DC_ + .040, ZT - .0275), s=2)
[LUZ.append(dict(nome=f'armario_{i + 1}', tipo='RectLight', p=(A0 + (i + .5) * LB, AY - DC_ + .040, ZT - .032), lm=150, k=2700, cor=(1, .72, .44), tam=(LB - .12, .012), mat='armario', nota='fita escondida no alto do armário')) for i in range(NB)]
# armário trancado: a última baia ganha duas portas de vidro com chave
def porta_arm(M_, s):
    w, h = LB / 2 - .010, ZT - 1.305
    for x, z, l, a, b in ((.021, h / 2, h, PI / 2, .042), (w - .021, h / 2, h, PI / 2, .042), (w / 2, .022, w - .07, 0, .044), (w / 2, h - .022, w - .07, 0, .044)): tab(l, b, .020, PEROBA, M_ @ T(s * x, 0, z) @ T(ry=a) @ T(rx=PI / 2), int(700 + x * 99 + z * 9), .003, .0004, 5)
    V, F, U = almofada(w - .06, h - .06, .003, .0008, 2); poe(malha('vidro', V, F, VIDA, U), M=M_ @ T(s * w / 2, .002, h / 2, PI / 2))
    [giro([(0, .008), (.004, .007), (.005, -.03), (.004, -.037), (0, -.038)], LAT, M_ @ T(s * -.001, -.010, z), 10) for z in (.12, h - .10)]
    if s > 0: giro([(0, .005), (.010, .004), (.012, 0)], LAT, M_ @ T(w - .021, -.011, h * .48, PI / 2), 20)
for i, s in ((1, 1), (2, -1)): X_(f'porta_armario_{i}', porta_arm, MA_ @ T(3 * LB + .015 if s > 0 else AL - .015, -DC_ - .021, 1.302), -100 * s, s)
ym = -DC_ + .022; r_ = MA_      # mercadoria: cada baia tem um assunto
PRAT = {(0, 1): 'sdor:3:3:4 g1:2:3:4', (0, 2): 'alivio:2:3:3 sfebre:3:3:4', (0, 3): 'pulso:3:3:4 cabeca:2:3:4', (0, 4): 'g2:3:3:3 sereno:2:3:3', (1, 1): 'folego:4:3:1 tosse:7:3:1', (1, 2): 'brisa:2:3:3 garganta:4:3:3', (1, 3): 'noite:3:2:3 mare:3:3:4', (1, 4): 'gastura:4:3:2 broto:3:3:2', (2, 1): 'narizinho:5:4:2 barriga:5:4:2 vista:2:4:2', (2, 2): 'pefirme:2:4:5 pelemansa:2:4:5', (2, 3): 'g3:2:3:4 sgases:3:3:4', (2, 4): 'joelho:4:3:3 g1:2:3:4', (3, 1): 'g3:2:3:3 noite:3:2:2', (3, 2): 'sereno:3:3:3 pulso:2:3:2', (3, 3): 'cabeca:3:3:3', (3, 4): 'g2:2:3:3 sereno:2:3:2'}
for (b, p), t in PRAT.items():
    x = b * LB + .022; alv = LB - .044; it = [q.split(':') for q in t.split()]; us = []
    for id_, c, pr, al in it:
        w = DC[id_]['w'] + .0025; c = min(int(c), int((alv - sum(us)) / w)); alm = int(((ZP + [ZT])[p + 1] - ZP[p] - .045) / DC[id_]['h'])
        if c > 0: fila(id_, MA_, x + sum(us), ym, ZP[p] + .0008, c, int(pr), min(int(al), alm), .22 if (b, p) not in ((1, 2), (2, 3), (3, 3)) else .62); us.append(c * w + .010)
# nicho de baixo: vidros âmbar de manipulação, almofariz, algodão
def frasco(M_, r, h, k):
    global CAP; giro([(0, .002), (r * .9, .001), (r, .006), (r, h * .20), (r, h * .42), (r, h * .60), (r * .93, h * .70), (r * .42, h * .80), (r * .36, h * .84), (r * .36, h * .93), (r * .44, h * .94), (r * .44, h * .965), (r * .30, h * .97)], AMB, M_, 28); giro([(0, .004), (r * .92, .004), (r * .94, h * (.30 + .06 * k))], mt_liq, M_, 20, 0); giro([(0, h * 1.10), (r * .26, h * 1.095), (r * .40, h * 1.06), (r * .36, h * 1.0), (r * .27, h * .965), (r * .25, h * .90)], mt_tampa, M_, 20); rotulo(f'rot{k}', r + .0004, h * .16, h * .56, 1.9, M_, UP, ATP)
mt_liq = mt('liquido', '3a1a0a', .3); mt_tampa = mt('rolha_vidro', '6a3a1a', .15)
for i, (x, r, h) in enumerate(((.10, .046, .22), (.215, .040, .19), (.32, .046, .22), (.425, .038, .18), (.535, .046, .22), (.78, .046, .21), (.89, .040, .18))): S_(f'frasco_{i % 5}', .42, 'vidro', frasco, MA_ @ T(x, -.12 + g.normal() * .012, ZP[0] + .001, 0, 0, g.normal() * .18), r, h, i % 5)
def almofariz(M_): giro([(0, .004), (.040, .003), (.044, .010), (.036, .022), (.050, .045), (.064, .082), (.068, .088), (.063, .090), (.058, .084), (.044, .045), (.024, .026), (0, .022)], LOUCA, M_, 40); q = M_ @ T(.012, 0, .030, 0, .55); giro([(0, 0), (.012, .003), (.015, .012), (.009, .030), (.007, .090), (.010, .118), (.007, .128), (0, .130)], LOUCA, q, 24)
S_('almofariz', .62, 'ceramica', almofariz, MA_ @ T(1.06, -.17, ZP[0] + .001, 0, 0, .7))
def pote_alg(M_): giro([(0, .003), (.062, .002), (.068, .010), (.068, .145), (.060, .158), (.060, .170)], VID, M_, 36); V, F, U = bola(lambda u, v: (.058 * np.sin(PI * v) ** .6 * np.cos(u) * (1 + .06 * np.sin(u * 5 + v * 9)), .058 * np.sin(PI * v) ** .6 * np.sin(u) * (1 + .06 * np.cos(u * 4 + v * 7)), .070 + .060 * np.cos(PI * v)), 26, 16); poe(malha('algodao', V, F, ALG, U), M=M_); giro([(0, .198), (.012, .196), (.014, .184), (.030, .178), (.066, .176), (.067, .168), (.058, .166), (0, .166)], ACO_, M_, 36)
S_('pote_algodao', .55, 'vidro', pote_alg, MA_ @ T(1.24, -.16, ZP[0] + .001))
x = 2 * LB + .03; fila('tirazica', MA_, x, ym, ZP[0] + .001, 5, 3, 2, .3); fila('broto', MA_, x + .32, ym, ZP[0] + .001, 4, 3, 2, .3); None
def sacola(M_, k, h=.235, w=.155, d=.075):      # saquinho de papel dobrado em cima e grampeado
    r9 = rnd(400 + k); f0 = r9.uniform(-.012, .012)
    def f(s, t, sy):
        e = (1 - .86 * ss(.45, .97, t)); x = (s - .5) * w * (1 + .04 * t); bo = np.sin(PI * np.clip(s, 0, 1)) ** .35; q = np.stack([s * 3 + sy, t * 4, 0 * s + k], -1); am = .0045 * ondas(q, 4.2, k) * ss(0, .3, t) + .0018 * ondas(q, 11, k + 3); return x * -sy, sy * (d / 2 * e * bo + .0008) + am + f0 * t, t * h
    for sy in (-1, 1): V, F, U = grade(18, 24, lambda s, t: f(s, t, sy)); poe(malha('sacola', V, F, ATB, cola_uv(U, UB[f'sacola{k}'])), M=M_)
    tab(w * .98, .026, .0040, mt('papel_dobra', 'c2ae88', .85), M_ @ T(0, f0, h - .010, PI / 2 + .1), k, .0008, .001, 6); [tab(.012, .0016, .0016, NIQ, M_ @ T(x, f0 - .0035, h - .012), 1, .0003, 0, 3) for x in (-.02,)]
for i, (x, y, a) in enumerate(((.122, -.12, .04), (.283, -.13, -.12), (.44, -.115, .05), (.59, -.14, -.06))): S_(f'sacola_{i}', .15, 'papel', sacola, MA_ @ T(3 * LB + x - .012, y, ZP[0] + .001, 0, 0, a), i, .235 if i % 2 else .215)
def fiado(M_):
    for s in (-1, 1):
        V, F, U = grade(16, 10, lambda u, t: (s * u * .150, (t - .5) * .205, .013 * np.sin(PI * np.clip(u, 0, 1) ** .55) * (1 - .3 * u) + .004 + .0012 * np.sin(t * 5 + s) * u + .010 * ss(.78, 1, u) * ss(.25, 0, t) * (s > 0))); U = U if s > 0 else np.stack([1 - U[:, 0], U[:, 1]], -1); poe(malha('pagina', V, F if s > 0 else [q[::-1] for q in F], ATB, cola_uv(U, UB['fiado0' if s < 0 else 'fiado1'])), M=M_); W = V * (1.012, 1.01, .7); poe(malha('miolo_c', W, F, mt('miolo', 'd5d0be', .85)), M=M_)
    bloco(.312, .216, .0035, .0015, mt('capa_fiado', '3a4a3c', .6), M_, s=2)
BOT = [(.050, .030), (.0555, .060), (.0565, .110), (.056, .160), (.050, .190)]
def botica(M_, k): giro([(0, .003), (.046, .001), (.050, .008), (.044, .018)] + BOT + [(.044, .198), (.046, .206), (.040, .208)], LOUCA, M_, 40); giro([(.050, .206), (.051, .214), (.040, .228), (.016, .240), (.010, .248), (.014, .258), (.009, .268), (0, .270)], LOUCA, M_, 36); rotulo(f'pote{k}', .056, .074, .146, 2.1, M_, UP, ATP, pf=BOT)
for i, x in enumerate((.18, .36, .55, .73, 1.55, 1.74, 1.93)): S_(f'pote_{i}', .85, 'ceramica', botica, MA_ @ T(x, -.17 + g.normal() * .02, AH + .0005, 0, 0, g.normal() * .12), i)
def caixa_velha(M_, w=.34, d=.26, h=.20):      # papelão ondulado: abas com fresta, quina amassada, fita e carimbo
    for x, y, L, a in ((0, -d / 2, w, 0), (0, d / 2, w, PI), (w / 2, 0, d, PI / 2), (-w / 2, 0, d, -PI / 2)): V, F, U = grade(14, 10, lambda s, t: ((s - .5) * L, -.0035 * np.sin(PI * t) * np.sin(PI * s) - .0012 * ondas(np.stack([s * 3 + a, t * 2, 0 * s], -1), 5, 3) * np.sin(PI * t), t * h)); poe(malha('lado_kraft', V, F, ATP, cola_uv(U, UP['kraft'])), M=M_ @ T(x, y, 0, 0, 0, a))
    for s_ in (-1, 1): V, F, U = grade(14, 6, lambda s, t: ((s - .5) * w, (.0008 + t * (d / 2 - .0008)), h + .0005 + .004 * (1 - t) * np.sin(PI * s) ** .5)); q = M_ @ (T() if s_ > 0 else T(rz=PI)); poe(malha('aba', V, F, ATP, cola_uv(U, UP['kraft'])), M=q)
    V, F, U = grade(16, 3, lambda s, t: ((s - .5) * (w + .002), (t - .5) * .052, h + .0052 * np.sin(PI * np.clip(s, 0, 1)) ** .5 + .0010)); poe(malha('fita', V, F, PRATA, U), M=M_); [poe(malha('fita', *grade(3, 4, lambda s, t: ((s - .5) * .052, -.0012 - .0005 * t, h - .075 + t * .077))[:2], PRATA), M=M_ @ T(q * w / 2, 0, 0, 0, 0, q * PI / 2)) for q in (-1, 1)]; folha('carimbo', .19, .115, M_ @ T(-.03, -d / 2 - .0036, h * .50), UP, ATP, 0, .0004, nx=2, ny=2)
S_('caixa_velha', 2.1, 'papelao', caixa_velha, MA_ @ T(1.16, -.17, AH + .0005, 0, 0, .10)); poe(ITENS[-1].me, M=MA_ @ T(2.40, -.17, AH + .0005, 0, 0, -.16))
# ================================================================ balcão: base de peroba, vitrine com caixilho de níquel, mármore
B0, B1, BY0, BY1, BZ = BALCAO; BL_ = B1 - B0; NV = 4; LV = BL_ / NV; pe_('balcao')
bloco(BL_ - .02, BY1 - BY0 - .06, .09, .004, FUNDO, T((B0 + B1) / 2, (BY0 + BY1) / 2 + .01, 0)); bloco(BL_, BY1 - BY0 - .02, .235, .005, PEROBA, T((B0 + B1) / 2, (BY0 + BY1) / 2, .085))
for i in range(NV): V, F, U = almofada(LV - .13, .135, .012, .009, 4); poe(malha('almofada', V, F, PEROBA, U), M=T(B0 + (i + .5) * LV, BY0 + .012, .20, PI / 2))
for z, s in ((.092, 1), (.318, 1)): perfil([(B0 - .006, BY0 + .010, z), ((B0 + B1) / 2, BY0 + .010, z), (B1 + .006, BY0 + .010, z)], np.array([(0, -.013), (.008, -.012), (.014, -.004), (.014, .004), (.008, .012), (0, .013)]), PEROBA)
bloco(BL_ - .03, .018, .62, .003, PEROBA, T((B0 + B1) / 2, BY1 - .018, .325)); [bloco(.022, BY1 - BY0 - .03, .625, .003, PEROBA, T(x, (BY0 + BY1) / 2 + .002, .322)) for x in (B0 + .012, B1 - .012)]
FR_ = mt('forro_vitrine', 'c9c6b8', .6); bloco(BL_ - .06, BY1 - BY0 - .06, .006, .002, FR_, T((B0 + B1) / 2, (BY0 + BY1) / 2, .322)); bloco(BL_ - .06, .004, .60, .001, FR_, T((B0 + B1) / 2, BY1 - .030, .33)); CAN = np.array([(-.009, -.009), (.007, -.009), (.009, -.007), (.009, .007), (.007, .009), (-.009, .009)])
for i in range(NV + 1): x = np.clip(B0 + i * LV, B0 + .011, B1 - .011); perfil([(x, BY0 + .016, .325), (x, BY0 + .016, .6), (x, BY0 + .016, .945)], CAN, NIQ)
for z in (.334, .938): perfil([(B0 + .01, BY0 + .016, z), ((B0 + B1) / 2, BY0 + .016, z), (B1 - .01, BY0 + .016, z)], CAN, NIQ)
def vid(nome, w, h, M_, e=.005, m=VID): V, F, U = almofada(w, h, e, .0012, 2); return poe(malha(nome, V, F, m, U), M=M_)
for i in range(NV): vid('vidro_frente', LV - .016, .598, T(B0 + (i + .5) * LV, BY0 + .021, .636, PI / 2)); vid('prateleira', LV - .012, .33, T(B0 + (i + .5) * LV, BY0 + .255, .628), .006)
for i in range(NV + 1): [bloco(.014, .30, .008, .002, NIQ, T(np.clip(B0 + i * LV, B0 + .02, B1 - .02), BY0 + .25, .619), s=2)]
# tampo de mármore, quina comida perto do caixa
def tampo(M_, w, d, h):
    nx, ny = 150, 26; V, F, U = almofada(w, d, h, .009, 5); poe(malha('tampo', V, F, MARM, U), M=M_)
tampo(T((B0 + B1) / 2, (BY0 + BY1) / 2 - .005, BZ - .032), BL_ + .05, BY1 - BY0 + .045, .032); pe_('fita_e_racha')
# o vidro quebrado do dia 12: rachas em estrela e fita
RAC = mt('racha', 'dfe8e4', .25); cr = np.array([B0 + 2.28 * LV, .52]); r9 = rnd(12); xa, xb = B0 + 2 * LV + .014, B0 + 3 * LV - .014; Vs, Fs = [], []
def risco(p, L_, a, e):
    q = [np.array(p)]
    for _ in range(max(3, int(L_ / .035))): a += r9.normal() * .16; q.append(q[-1] + .035 * np.array([math.cos(a), math.sin(a)]))
    q = np.array(q); q[:, 0] = np.clip(q[:, 0], xa, xb); q[:, 1] = np.clip(q[:, 1], .345, .926); return q
RS = [risco(cr, r9.uniform(.18, .62), i * TAU / 11 + r9.normal() * .12, 0) for i in range(11)]
for q in RS:
    t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9; e = np.linspace(.0011, .0003, len(q))[:, None]; n2 = np.stack([-t[:, 1], t[:, 0]], -1); V = np.concatenate([q + n2 * e, q - n2 * e]); k = len(q); V3 = np.stack([V[:, 0], np.full(len(V), BY0 + .0152), V[:, 1]], -1); poe(malha('racha', V3, [(i, i + 1, k + i + 1, k + i) for i in range(k - 1)], RAC))
for rr in (.035, .075, .13):
    for i in range(10):
        if r9.random() < .35: continue
        a = i * TAU / 11; p0, p1 = cr + rr * np.array([math.cos(a), math.sin(a)]) * r9.uniform(.85, 1.1), cr + rr * np.array([math.cos(a + .57), math.sin(a + .57)]) * r9.uniform(.85, 1.1); n2 = np.array([-(p1 - p0)[1], (p1 - p0)[0]]); n2 /= np.linalg.norm(n2); V = [p0 + n2 * .0006, p1 + n2 * .0006, p1 - n2 * .0006, p0 - n2 * .0006]; poe(malha('racha', [(a_, BY0 + .0151, b_) for a_, b_ in V], [(0, 1, 2, 3)], RAC))
FITA = m_vidro('fita_adesiva', (.80, .72, .50, 1), .34, .22)
for x, z, l, a in ((cr[0] + .02, .55, .50, .50), (cr[0] + .05, .50, .46, -.62), (cr[0] - .02, .62, .30, 1.25)): V, F, U = grade(20, 3, lambda s, t: ((s - .5) * l, -.0004 - .0010 * np.abs(np.sin(s * 23)) ** 6, (t - .5) * .048)); q = T(x, BY0 + .0146, z, 0, -a, 0); W = gira(V, q); W[:, 0] = np.clip(W[:, 0], xa - .01, xb + .01); W[:, 2] = np.clip(W[:, 2], .33, .94); poe(malha('fita', W, F, FITA, U))
folha('aviso_vidro', .215, .148, T(B0 + 2.70 * LV, BY0 + .0140, .765, 0, .03, 0), UP, ATP, .004)
pe_('balcao')      # tampo de levantar e meia-porta
tab(PASSA[1] - PASSA[0] - .012, BY1 - BY0 - .02, .030, PEROBA, T((PASSA[0] + PASSA[1]) / 2, (BY0 + BY1) / 2, BZ - .016), 200, .006, .001, 10, 4); tab(.60, .05, .03, PEROBA, T(3.602, (BY0 + BY1) / 2, BZ - .05, 0, 0, PI / 2), 201, .004); [bloco(.050, .060, .003, .001, LAT, T(3.555, y, BZ - .001), s=2) for y in (BY0 + .12, BY1 - .12)]
def meia(M_):
    w, h = .70, .74; bloco(w - .10, .012, h - .10, .003, FUNDO, M_ @ T(w / 2, 0, .05))
    for x, z, l, a, b in ((.045, h / 2, h, PI / 2, .09), (w - .045, h / 2, h, PI / 2, .09), (w / 2, .05, w - .17, 0, .10), (w / 2, h - .045, w - .17, 0, .09)): tab(l, b, .026, PEROBA, M_ @ T(x, 0, z) @ T(ry=a) @ T(rx=PI / 2), int(800 + x * 90 + z * 9), .004, .0006, 6)
X_('meia_porta', meia, T(PASSA[0] + .028, BY0 + .20, .13), 95)
pe_('aceso_vitrine')
for i in range(NV): bloco(LV - .09, .012, .007, .002, FAIXA, T(B0 + (i + .5) * LV, BY0 + .042, .9262), s=2); LUZ.append(dict(nome=f'vitrine_{i + 1}', tipo='RectLight', p=(B0 + (i + .5) * LV, BY0 + .042, .924), lm=42, k=3000, cor=(1, .80, .56), tam=(LV - .10, .012), mat='vitrine', nota='fita na quina de cima da vitrine'))
VM = {0: ('curativo:3:5:2 sabonete:4:5:2', 'dental:2:7:4 sabonete:4:5:3'), 1: ('juizo:5:7:3 creme:5:5:1', 'protetor:4:6:1 repelente:4:6:1'), 2: ('sabonete:4:5:3 curativo:3:6:2', 'absorvente:2:4:2 dental:2:6:4'), 3: ('creme:5:5:1 pelemansa:2:6:4', 'repelente:4:6:1 protetor:4:6:1')}      # dentro da vitrine
ETQ = []
for i, pr in VM.items():
    for z, t in zip((.6325, .3292), pr):
        x = B0 + i * LV + .035
        for q in t.split(): id_, c, p, a = q.split(':'); ETQ.append((x + int(c) * (DC[id_]['w'] + .006) / 2, z, id_)); x = fila(id_, Matrix(), x, BY0 + .075, z, int(c), int(p), int(a), .25, .006) + .014
PR_ = {'curativo': 0, 'dental': 1, 'sabonete': 2, 'protetor': 3, 'repelente': 4, 'juizo': 5, 'absorvente': 6, 'creme': 7, 'pelemansa': None}; pe_('etiquetas')
for x, z, id_ in ETQ:
    if PR_[id_] is not None: folha(f'preco{PR_[id_]}', .058, .0228, T(x, BY0 + .066, z + .013, .30), UP, ATP, 0, .0006, 'preco', nx=2, ny=1)
# ================================================================ em cima do balcão
Z0 = BZ + .0006; TELA = m_atlas('papel'); TELA.name = 'tela'; bs = next(q for q in TELA.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); im = next(q for q in TELA.node_tree.nodes if q.type == 'TEX_IMAGE' and '_cor' in q.image.name); TELA.node_tree.links.new(im.outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 1.6; TELA['tela'] = 1
def monitor(M_):
    bloco(.21, .16, .012, .005, PRT, M_); tubo([tuple(M_ @ Vector(p)) for p in ((0, .03, .01), (0, .045, .08), (0, .035, .17))], .015, PRT, 4, 14); m = M_ @ T(0, 0, .165, -.10); bloco(.43, .024, .275, .008, PRT, m); folha('tela', .405, .238, m @ T(0, -.0118, .150), UP, TELA, 0, .0008, 'tela', nx=2, ny=2); bloco(.19, .030, .15, .012, PRT, m @ T(0, .024, .06)); bloco(.012, .003, .003, .001, LEDZ, m @ T(.19, -.0125, .012), s=2)
def teclado(M_):
    bloco(.42, .135, .013, .005, PRT, M_ @ T(rx=.05)); K_ = malha('tecla', *almofada(.0165, .0160, .0065, .0022, 3)[:2], mt('tecla', '34343a', .38))
    for j in range(5): [poe(K_, M=M_ @ T(rx=.05) @ T((i - 10) * .0190, (j - 2) * .0190 + .004, .0122)) for i in range(21) if not (j == 0 and 4 <= i <= 8)]
    bloco(.092, .0160, .0065, .0022, PRT, M_ @ T(rx=.05) @ T(-.076, -.034, .0122))
S_('monitor', 3.1, 'plastico', monitor, T(-.22, 6.86, Z0, 0, 0, PI - .50)); S_('teclado', .5, 'plastico', teclado, T(-.02, 6.955, Z0, 0, 0, PI - .06))
def maquininha(M_): m = M_ @ T(rx=.10, z=.010); bloco(.078, .170, .030, .010, PRT, m); bloco(.060, .050, .002, .0009, mt('visor_maq', '87a89c', .12), m @ T(0, .040, .0295), s=2); K_ = malha('tecla_m', *almofada(.0135, .0095, .004, .0018, 3)[:2], CZ); [poe(K_, M=m @ T((i - 1) * .019, .002 - j * .0145, .0285)) for i in range(3) for j in range(4)]; V, F, U = grade(6, 10, lambda s, t: ((s - .5) * .055, .085 + .055 * t - .018 * t * t, .034 + .05 * t - .04 * t * t)); poe(malha('cupom', V, F, ATP, cola_uv(U, UP['cupom'])), M=m)
S_('maquininha', .35, 'plastico', maquininha, T(.215, 6.74, Z0, 0, 0, .25))
def corta_papel(M_):      # rolo de papel de embrulho no ferro
    for s in (-1, 1): V, F, U = varre(curvo([(s * .235, .075, .005), (s * .235, .070, .05), (s * .235, .020, .150), (s * .235, -.02, .165), (s * .235, -.055, .10), (s * .235, -.080, .005)], 6), retred(.016, .010, .003, 2)); poe(malha('pe_ferro', V, F, FER, U), M=M_); giro([(0, .012), (.012, .010), (.016, 0), (.012, -.004)], FER, M_ @ T(s * .243, .005, .085, 0, s * PI / 2), 16)
    tubo([tuple(M_ @ Vector((x, -.052, .108))) for x in (-.235, 0, .235)], .006, FER, 2, 10); V, F, U = varre([(-.21, .005, .085), (0, .005, .085), (.21, .005, .085)], circ(.058, 44)); poe(malha('rolo', V, F, KRA, U), M=M_)
    def f(s, t): a = np.clip(t * 2.6, 0, 1) * 1.9; r = .0586; y0, z0 = .005 + r * np.cos(a + .3), .085 + r * np.sin(a + .3); k = np.clip(t - .385, 0, 1) / .615; s = .5 + (s - .5) * (1 - .0 * k); yb, zb = .005 + r * math.cos(2.2), .085 + r * math.sin(2.2); return (s - .5) * .42, np.where(t < .385, y0, yb - k * .088), np.where(t < .385, z0, zb - (zb - .004) * ss(0, .95, k) + (.016 * ss(.70, 1, k) * (1 + .5 * np.sin(s * 5)) + .004 * np.sin(k * 7 + s * 6)) * k)
    V, F, U = grade(20, 60, f); poe(malha('folha_kraft', V, F, ATP, cola_uv(U, UP['kraft'])), M=M_)
S_('papel_de_embrulho', 4.2, 'metal', corta_papel, T(.70, 6.80, Z0, 0, 0, .04))
def balanca2(M_):      # balança de pratos, latão
    bloco(.30, .135, .050, .006, PEROBA, M_, s=4); bloco(.27, .105, .010, .003, MARM, M_ @ T(z=.050)); giro([(0, 0), (.026, .001), (.028, .008), (.014, .016), (.008, .030), (.0075, .150), (.011, .160), (.0075, .170), (.0065, .245), (.012, .252), (.008, .262), (0, .268)], LAT, M_ @ T(z=.060), 28); m = M_ @ T(0, -.012, .292, 0, .035)
    V, F, U = varre(curvo([(-.128, 0, -.004), (-.07, 0, .007), (0, 0, .002), (.07, 0, .007), (.128, 0, -.004)], 6), retred(.007, .013, .002, 2)); poe(malha('travessao', V, F, LAT, U), M=m); tubo([tuple(m @ Vector(p)) for p in ((0, -.004, 0), (0, -.006, -.05), (0, -.006, -.105))], .0011, FER, 2, 6)
    for s in (-1, 1):
        p = m @ Vector((s * .128, 0, -.004)); q = Matrix.Translation(p); giro([(0, -.140), (.030, -.139), (.046, -.133), (.052, -.122), (.0535, -.121), (.0525, -.124), (.046, -.1345), (.030, -.1405), (0, -.1415)], LAT, q, 40); [tubo([tuple(p), tuple(p + Vector((.026 * math.cos(a), .026 * math.sin(a), -.062))), tuple(p + Vector((.051 * math.cos(a), .051 * math.sin(a), -.121)))], .0007, LAT, 3, 5) for a in (.5, .5 + TAU / 3, .5 + 2 * TAU / 3)]
    for i, (r, h) in enumerate(((.012, .026), (.010, .021), (.008, .016), (.0065, .012))): giro([(0, 0), (r, .0004), (r, h * .7), (r * .45, h * .78), (r * .4, h * .86), (r * .55, h * .95), (0, h)], LAT, M_ @ T(-.075 + i * .034, -.040, .0602), 20)
S_('balanca_de_pratos', 2.8, 'metal', balanca2, T(1.62, 6.84, Z0, 0, 0, -.10))
def baleiro(M_, cs=('b04a3a', 'c99a4a', '5a8a68', 'c88a98', 'd8d2c0')):
    giro([(0, .006), (.045, .004), (.062, .008), (.070, .022), (.071, .06), (.070, .12), (.064, .150), (.052, .166), (.050, .178)], VID, M_, 48); giro([(.050, .170), (.055, .174), (.056, .184), (.046, .196), (.014, .200), (.010, .206), (.013, .215), (.008, .222), (0, .223)], NIQ, M_, 40); r = rnd(5); V, F, U = bola(lambda u, v: ((lambda a, z: (np.where(a < .5, .0085 * np.sqrt(np.clip(1 - (a / .56) ** 2, 0, 1)) + .0012, .0020 + .0040 * ss(.55, 1, a) * (1 + .22 * np.cos(8 * u))) * np.cos(u), np.where(a < .5, .0085 * np.sqrt(np.clip(1 - (a / .56) ** 2, 0, 1)) + .0012, .0020 + .0040 * ss(.55, 1, a) * (1 + .22 * np.cos(8 * u))) * np.sin(u), z * .0165))(np.abs((v - .5) * 2), (v - .5) * 2)), 12, 12); MB = [malha('bala', V, F, mt('bala_' + c, c, .25, .0002)) for c in cs]
    for i in range(130): z = .017 + .098 * (i / 130); rr = .046 * math.sqrt(r.random()) if i % 3 else .048; a = r.uniform(0, TAU); poe(MB[int(r.integers(5))], M=M_ @ T(rr * math.cos(a), rr * math.sin(a), z, *r.uniform(0, TAU, 3), s=.80))
S_('baleiro', .9, 'vidro', baleiro, T(1.17, 6.70, Z0))
def exp_tz(M_):      # mostruário de papelão do Tira-Zica
    bloco(.265, .150, .004, .001, KRA, M_, s=2); [bloco(.265, .003, .050, .001, KRA, M_ @ T(0, y, 0), s=2) for y in (-.0735,)]; [bloco(.003, .150, .070, .001, KRA, M_ @ T(s * .131, 0, 0), s=2) for s in (-1, 1)]; bloco(.265, .003, .262, .001, KRA, M_ @ T(0, .074, 0), s=2); folha('testeira_tz', .262, .112, M_ @ T(0, .0722, .204), UP, ATP, 0, .0008, nx=2, ny=1)
me_ = T(2.12, 6.78, Z0, 0, 0, -.12); S_('mostruario_tirazica', .2, 'papelao', exp_tz, me_)
for i in range(4):
    for j in range(2):
        if (i, j) not in ((2, 0),): poe(cx('tirazica'), M=me_ @ T((i - 1.5) * .0605, -.037 + j * .0605, .0043, 0, 0, g.normal() * .01))
def bloco_rec(M_): bloco(.148, .210, .011, .001, mt('miolo', 'd5d0be', .85), M_, s=2); V, F, U = grade(8, 10, lambda s, t: ((s - .5) * .148, (t - .5) * .210, .0116 + .010 * ss(.72, 1, s) * ss(.35, 0, t))); poe(malha('receita', V, F, ATP, cola_uv(U, UP['bloco'])), M=M_)
S_('caderno_do_fiado', .38, 'papel', fiado, T(1.42, 6.64, Z0, 0, 0, -.16)); S_('bloco_de_receita', .16, 'papel', bloco_rec, T(.392, 6.605, Z0, 0, 0, .10))
def caneta(M_): giro([(0, -.070), (.0012, -.069), (.0032, -.058), (.0040, -.050), (.0040, .055), (.0046, .056), (.0046, .068), (.003, .072), (0, .072)], mt('caneta_azul', '2e4d7a', .25), M_ @ T(rx=PI / 2) , 14, 0)
S_('caneta', .01, 'plastico', caneta, T(1.46, 6.60, Z0 + .0215, 0, 0, .9))
def gel(M_): giro([(0, .002), (.030, .001), (.034, .006), (.034, .125), (.028, .142), (.014, .148), (.014, .155)], GELC, M_, 32); giro([(.0165, .150), (.017, .166), (.012, .168), (.005, .170), (.005, .188), (.012, .190), (.012, .198), (0, .199)], CZ, M_, 24, 0); tubo([tuple(M_ @ Vector(p)) for p in ((0, 0, .194), (0, -.022, .195), (0, -.042, .188))], .004, CZ, 4, 8); rotulo('rot1', .034, .035, .105, 2.4, M_, UP, ATP)
S_('alcool_gel', .45, 'plastico', gel, T(2.58, 6.66, Z0, 0, 0, .3))
def sineta(M_): giro([(0, .002), (.040, 0), (.042, .006), (.036, .010), (.010, .012)], FER, M_, 36); giro([(.036, .012), (.037, .016), (.031, .034), (.016, .046), (.006, .049), (.005, .054), (.009, .058), (0, .062)], NIQ, M_, 36)
S_('sineta', .2, 'metal', sineta, T(1.94, 6.575, Z0)); S_('sacola_4', .15, 'papel', sacola, T(2.42, 6.84, Z0, 0, 0, -.14), 4, .235); S_('sacola_5', .15, 'papel', sacola, T(2.62, 6.86, Z0, 0, 0, .10), 5, .22); [poe(cx('curativo'), M=T(.42 + .004 * i, 6.62 + .003 * i, Z0 + .0262 * i + .026 / 2 - .013 + .026, -PI / 2, 0, 0) if False else T(.93, 6.60, Z0 + i * .0265 + .0132, 0, 0, .3 + i * .10) @ T(0, .039, 0, PI / 2, 0, 0)) for i in range(3)]
# cadeira de espera, vermelha, e extintor
pe_('x'); VERMC = mt('courvin', '7e3a32', .42, .0008)
def cadeira(M_):
    P = lambda *p: tuple(M_ @ Vector(p))
    for s in (-1, 1): tubo([P(s * .195, -.215, .0), P(s * .19, -.19, .22), P(s * .185, -.165, .425), P(s * .185, .0, .438), P(s * .185, .15, .435), P(s * .185, .195, .50), P(s * .18, .235, .84)], .0105, NIQ, 6, 12); tubo([P(s * .205, .235, .0), P(s * .19, .16, .24), P(s * .185, .10, .428)], .0105, NIQ, 6, 12); [giro([(0, 0), (.014, 0), (.015, .012), (.012, .026)], BOR, M_ @ T(s * a, b, 0), 14, 0) for a, b in ((.195, -.215), (.205, .235))]
    V, F, U = almofada(.40, .39, .055, .022, 6); V[:, 2] += .010 * np.cos(V[:, 0] * 7) * np.cos(V[:, 1] * 7) * (V[:, 2] > .03); poe(malha('assento', V, F, VERMC, U), M=M_ @ T(0, -.01, .443)); V, F, U = almofada(.385, .21, .036, .016, 6); poe(malha('encosto', V, F, VERMC, U), M=M_ @ T(0, .212, .735, PI / 2 - .13))
S_('cadeira', 4.6, 'metal', cadeira, T(3.27, 4.35, .0005, 0, 0, -PI / 2 + .07))
def extintor(M_): giro([(0, .004), (.060, .002), (.066, .012), (.066, .36), (.055, .410), (.026, .436), (.018, .445), (.018, .468)], mt('extintor', '9a2c24', .28), M_, 36); bloco(.030, .030, .045, .005, PRT, M_ @ T(z=.462)); tab(.13, .018, .010, PRT, M_ @ T(0, -.035, .515, 0, 0, PI / 2) @ T(ry=.2), 1, .003); tab(.11, .018, .008, NIQ, M_ @ T(0, -.030, .492, 0, 0, PI / 2), 2, .003); tubo([tuple(M_ @ Vector(p)) for p in ((.012, 0, .475), (.055, -.01, .46), (.082, -.012, .34), (.078, -.012, .16), (.070, -.014, .07))], .0085, BOR, 6, 10); giro([(0, 0), (.014, .001), (.015, .006), (0, .008)], LAT, M_ @ T(-.016, 0, .480, 0, -PI / 2), 16); rotulo('filmado', .066, .17, .27, 1.7, M_, UP, ATP)
S_('extintor', 9.5, 'metal', extintor, T(X1 - .085, 3.72, .62, 0, 0, -PI / 2)); pe_('parede_coisas'); bloco(.05, .012, .07, .003, FER, T(X1 - .010, 3.72, 1.02, 0, 0, PI / 2)); bloco(.022, .05, .012, .002, FER, T(X1 - .035, 3.72, 1.05), s=2)
# ================================================================ geladeira das canetas: fria, trancada com corrente
GX, GY, GW, GD, GH = GEL; MG = T(GX, GY, 0); pe_('geladeira')
[chapa(.034, GD, GH - .10, .010, MG @ T(s * (GW / 2 - .017), -GD / 2, .10), BRANCO, 5 + s) for s in (-1, 1)]; chapa(GW, GD, .20, .014, MG @ T(0, -GD / 2, GH - .20), BRANCO, 7); chapa(GW, GD, .25, .012, MG @ T(0, -GD / 2, .055), BRANCO, 8); bloco(GW - .06, .03, GH - .50, .003, GELB, MG @ T(0, -.030, .30)); [bloco(.006, GD - .07, GH - .50, .002, GELB, MG @ T(s * (GW / 2 - .037), -GD / 2 + .01, .30), s=2) for s in (-1, 1)]; [bloco(.05, .05, .055, .008, PRT, MG @ T(sx * (GW / 2 - .06), -y, 0)) for sx in (-1, 1) for y in (.07, GD - .07)]; [tab(GW - .12, .012, .010, PRT, MG @ T(0, -GD - .001, .105 + i * .020, .5), i, .003, .0004, 4) for i in range(7)]
bloco(.115, .010, .052, .004, PRT, MG @ T(.18, -GD - .002, GH - .128)); folha('termometro', .098, .042, MG @ T(.18, -GD - .0075, GH - .102), UP, TELA, 0, .0005, nx=1, ny=1)
ZG = [.312, .62, .92, 1.22]
for z in ZG[1:]: [tubo([tuple(MG @ Vector((x, -.05, z))), tuple(MG @ Vector((x, -.25, z))), tuple(MG @ Vector((x, -GD + .06, z)))], .0021, NIQ, 1, 6) for x in np.linspace(-GW / 2 + .055, GW / 2 - .055, 17)]; [tubo([tuple(MG @ Vector((-GW / 2 + .042, y, z - .004))), tuple(MG @ Vector((0, y, z - .004))), tuple(MG @ Vector((GW / 2 - .042, y, z - .004)))], .003, NIQ, 1, 6) for y in (-.08, -.28, -GD + .07)]
fila('fiapo', MG, -.265, -GD + .075, ZG[3] + .0025, 3, 5, 4, .0); fila('fiapo', MG, -.265, -GD + .075, ZG[2] + .0025, 2, 4, 3, .5); fila('vista', MG, .13, -GD + .08, ZG[2] + .0025, 3, 5, 2, .2); fila('narizinho', MG, -.25, -GD + .08, ZG[1] + .0025, 6, 5, 2, .3); fila('barriga', MG, -.25, -GD + .08, ZG[0], 5, 6, 2, .3); fila('fiapo', MG, .04, -GD + .09, ZG[1] + .0025, 1, 2, 1, 0)
pe_('aceso_frio'); [tubo([tuple(MG @ Vector((s * (GW / 2 - .050), -GD + .052, z))) for z in (.34, .95, GH - .23)], .0055, FRIO, 1, 8) for s in (-1, 1)]; LUZ += [dict(nome='geladeira_canetas', tipo='RectLight', p=tuple(MG @ Vector((0, -GD + .06, GH - .215))), lm=300, k=6500, cor=(.70, .87, 1.), tam=(.46, .05), mat='frio', nota='para baixo, dentro da geladeira')]
def porta_gel(M_):      # pivô na direita; a folha vai para -X
    w, h = GW - .012, GH - .305 - .205 + .04; f = lambda x, z: M_ @ T(-x, 0, z)
    for x, z, l, a in ((.022, h / 2, h, PI / 2), (w - .022, h / 2, h, PI / 2), (w / 2, .022, w - .06, 0), (w / 2, h - .022, w - .06, 0)): tab(l, .044, .032, BRANCO, f(x, z) @ T(ry=a) @ T(rx=PI / 2), int(900 + x * 100 + z * 10), .006, .0002, 6, 4); tab(l - .02, .020, .010, BOR, f(x, z) @ T(0, .020, 0) @ T(ry=a) @ T(rx=PI / 2), 950, .003, .0003, 5)
    vid('vidro', w - .074, h - .074, f(w / 2, h / 2) @ T(rx=PI / 2), .005, VIDF); tubo([tuple(f(w - .022, z) @ Vector((0, y, 0))) for z, y in ((h * .40, -.014), (h * .405, -.044), (h * .5, -.050), (h * .60, -.044), (h * .605, -.014))], .0085, NIQ, 6, 12); folha('aviso_caneta', .205, .161, f(w * .44, h * .70) @ T(0, -.0048, 0, 0, -.04), UP, ATP, .005)
MP_ = MG @ T(GW / 2 - .006, -GD - .022, .285); X_('porta_geladeira_canetas', porta_gel, MP_, 100); hp = GH - .305 - .205 + .04
pe_('tranca_corrente'); hx_ = MP_ @ Vector((-(GW - .012 - .022), -.050, hp * .47)); lado = MG @ Vector((-GW / 2 - .012, -GD * .62, .92)); giro([(.004, 0), (.020, .001), (.022, .004), (.010, .008)], NIQ, MG @ T(-GW / 2 - .001, -GD * .62, .94, 0, -PI / 2), 20); tubo([tuple(MG @ Vector((-GW / 2 - .003 - x, -GD * .62, z))) for x, z in ((0, .955), (.018, .950), (.020, .930), (.012, .915), (0, .912))], .0038, NIQ, 4, 8)
corrente([(hx_.x + .016, hx_.y + .014, hx_.z + .01), (hx_.x - .004, hx_.y - .016, hx_.z - .008), (hx_.x - .030, hx_.y + .010, hx_.z - .085), (lado.x - .012, lado.y - .10, lado.z - .075), (lado.x - .010, lado.y - .004, lado.z + .006)], NIQ); corrente([(hx_.x - .018, hx_.y + .012, hx_.z + .004), (hx_.x - .034, hx_.y - .004, hx_.z - .06), (hx_.x - .040, hx_.y + .006, hx_.z - .165)], NIQ)
mc = T(hx_.x - .040, hx_.y + .004, hx_.z - .232, 0, .10, .25); bloco(.046, .022, .042, .004, LAT, mc); tubo([tuple(mc @ Vector(p)) for p in ((-.015, 0, .038), (-.015, 0, .060), (-.008, 0, .072), (.008, 0, .072), (.015, 0, .060), (.015, 0, .038))], .0036, NIQ, 5, 10)
# ================================================================ balança de coluna: a de graça, desde sempre
bx, by = BAL; MB_ = T(bx, by, 0, 0, 0, -PI / 2); pe_('balanca'); bloco(.36, .50, .085, .022, AZUL, MB_ @ T(0, .02, .012), s=6); bloco(.30, .30, .010, .004, NIQ, MB_ @ T(0, -.065, .097)); bloco(.272, .272, .006, .002, BOR, MB_ @ T(0, -.065, .1062)); [tab(.262, .0055, .0040, BOR, MB_ @ T(0, -.065 + (i - 11) * .0115, .1130), i, .0015, 0, 3) for i in range(23)]
V, F, U = varre(np.array([(0, .185, z) for z in (.095, .11, .16, .30, .80, 1.20, 1.28, 1.32)]), retred(.150, .110, .030, 5), [1.25, 1.22, 1.02, .90, .78, .74, .80, .95], cima=(1, 0, 0)); poe(malha('coluna', V, F, AZUL, U), M=MB_); [giro([(.0, 0), (.004, .0025), (.0058, 0)], NIQ, MB_ @ T(s * .045, .134, .15, PI / 2), 12, 0) for s in (-1, 1)]; md = MB_ @ T(0, .165, 1.485, PI / 2)
giro([(0, -.075), (.150, -.075), (.180, -.060), (.190, -.030), (.190, .035), (.196, .045), (.196, .056), (.186, .060)], AZUL, md, 64); giro([(.181, .040), (.186, .046), (.186, .063), (.178, .064), (.174, .056)], NIQ, md, 64); a = np.arange(64) / 64 * TAU; V = np.stack([.176 * np.cos(a), .176 * np.sin(a), 0 * a + .044], -1); poe(malha('mostrador', V, [tuple(range(64))], ATP, cola_uv(np.stack([.5 + .5 * np.cos(a), .5 + .5 * np.sin(a)], -1), UP['dial'])), M=md); vid_ = malha('vidro_dial', *[(q := torno([(0, .060), (.09, .0585), (.176, .054)], 48))[0], q[1]], VIDA, q[2]); poe(vid_, M=md)
aa = math.radians(150); V = [(-.0045, -.03, .047), (.0045, -.03, .047), (.0012, .135, .047), (-.0012, .135, .047)]; poe(malha('ponteiro', V, [(0, 1, 2, 3)], mt('ponteiro', '8a2f28', .3)), M=md @ T(rz=aa)); giro([(0, .052), (.010, .050), (.011, .045)], NIQ, md, 20); V, F, U = varre(curvo([(-.11, 0, .168), (-.07, 0, .215), (0, 0, .240), (.07, 0, .215), (.11, 0, .168)], 6), retred(.012, .030, .004, 3)); poe(malha('coroa', V, F, NIQ, U), M=MB_ @ T(0, .165, 1.485))
WD = lambda y, z, rz=0.: T(X1 - .004, y, z, 0, 0, -PI / 2) @ T(ry=rz)      # parede da direita: frente para -X
pe_('parede_coisas'); folha('altura', .150, 1.35, WD(TABUA, 1.225) @ T(0, -.022, 0), UP, ATP, 0., .0006, 'tabua', True, 2, 20); tab(1.36, .158, .018, PINHO, WD(TABUA, 1.225) @ T(0, -.0125, 0) @ T(ry=PI / 2) @ T(rx=PI / 2), 1, .002, .0004); [giro([(0, .0028), (.004, .002), (.005, 0)], LAT, WD(TABUA, z) @ T(.055, -.0228, 0, PI / 2), 10, 0) for z in (.60, 1.86)]
def moldura(k, w, h, M_, m=None, e=.022, vidro_=True):
    m = m or PEROBA; pf_ = np.array([(-.010, 0), (-.010, .010), (-.004, .016), (.004, .014), (.010, .008), (.010, 0)]) * (e / .02, 1)
    for x, z, l, a in ((0, h / 2, w + e, 0), (0, -h / 2, w + e, 0), (w / 2, 0, h + e, PI / 2), (-w / 2, 0, h + e, PI / 2)): tab(l, e, .018, m, M_ @ T(x, -.010, z) @ T(ry=a) @ T(rx=PI / 2), int(w * 999 + x * 77 + z * 31), .004, .0003, 4, 3)
    folha(k, w, h, M_ @ T(0, -.004, 0), UP, ATP, 0., .001, nx=1, ny=1); vidro_ and vid('vidro_quadro', w - .01, h - .01, M_ @ T(0, -.0105, 0, PI / 2), .002, VIDA)
folha('pese', .36, .26, WD(by, 2.02, .012) @ T(0, -.004, 0), UP, ATP, .004, .002); [giro([(0, .0028), (.004, .002), (.005, 0)], NIQ, WD(by, 2.02) @ T(x, -.0085, .118, PI / 2), 10, 0) for x in (-.165, .165)]
moldura('diploma', .40, .288, WD(7.62, 2.10, -.012)); moldura('alvara1', .21, .29, WD(7.18, 2.08, .008), PRT, .014); moldura('alvara2', .21, .29, WD(6.92, 2.09, -.006), PRT, .014); folha('calendario', .26, .38, WD(6.42, 2.02, .01) @ T(0, -.004, 0), UP, ATP, .016, .002, ny=14); giro([(0, .010), (.003, .009), (.0035, 0)], FER, WD(6.42, 2.195) @ T(0, 0, 0, PI / 2), 8, 0); moldura('foto', .33, .243, WD(4.52, 1.98, .02)); folha('filmado', .20, .107, WD(8.02, 1.80) @ T(0, -.002, 0), UP, ATP, .0, .0010, nx=2, ny=1)
WF = lambda x, z, rz=0.: T(x, YF - .004, z) @ T(ry=rz); mr = WF(3.22, 2.42); giro([(.0, 0), (.150, .001), (.158, .010), (.158, .030), (.150, .040), (.138, .042), (.134, .034)], NIQ, mr @ T(rx=PI / 2), 64); a = np.arange(48) / 48 * TAU; poe(malha('mostrador_relogio', np.stack([.137 * np.cos(a), .137 * np.sin(a), 0 * a + .030], -1), [tuple(range(48))], ATP, cola_uv(np.stack([.5 + .5 * np.cos(a), .5 + .5 * np.sin(a)], -1), UP['relogio'])), M=mr @ T(rx=PI / 2))
for l, w, h_ in ((.075, .007, (20 + 41 / 60) / 12), (.108, .0045, 41 / 60)): q = -h_ * TAU; V = [(-w / 2, -.018, .034), (w / 2, -.018, .034), (w / 4, l, .034), (-w / 4, l, .034)]; poe(malha('ponteiro', V, [(0, 1, 2, 3)], PRT), M=mr @ T(rx=PI / 2) @ T(rz=q))
giro([(0, -.060), (.030, -.052), (.050, -.026), (.052, 0)], mt('domo', '141618', .08), T(3.40, 8.42, PD - .030), 36); giro([(.050, -.030), (.066, -.028), (.070, -.004), (.066, 0)], BRANCO, T(3.40, 8.42, PD), 36)      # câmera nova, ligada depois do dia 12
perfil([(3.40, 8.42, PD - .006), (3.40, 8.62, PD - .006), (3.40, YF - .008, PD - .010), (3.40, YF - .008, 3.0), (3.402, YF - .008, 2.0), (3.40, YF - .008, 1.88)], retred(.016, .010, .002, 2), CZ)
# ================================================================ luz
def globo(x, y, z, i): pe_('luminaria'); giro([(0, 0), (.055, -.002), (.058, -.012), (.030, -.030), (.012, -.036)], LAT, T(x, y, PD), 32); tubo([(x, y, PD - .02), (x, y, (z + PD) / 2), (x, y, z + .15)], .0065, LAT, 2, 12); giro([(.014, .205), (.022, .190), (.046, .160), (.052, .135), (.050, .118)], LAT, T(x, y, z), 32); pe_('aceso_globo'); giro([(.047, .128), (.060, .118), (.098, .086), (.125, .035), (.129, -.010), (.112, -.066), (.070, -.108), (.030, -.123), (0, -.126)], GLOBO, T(x, y, z), 48); LUZ.append(dict(nome=f'globo_{i + 1}', tipo='PointLight', p=(x, y, z), lm=860 if i != 2 else 780, k=3000, cor=(1, .77, .52), raio=.125, mat='globo', nota='a estrela' if i == 1 else ''))
for i, (x, y) in enumerate(GLOBOS[:2]): globo(x, y, 2.38, i)
def nua(x, y, z): pe_('luminaria'); giro([(0, 0), (.055, -.002), (.058, -.012), (.030, -.030), (.012, -.036)], LAT, T(x, y, PD), 32); tubo([(x, y, PD - .02), (x, y, (z + PD) / 2), (x, y, z + .15)], .0065, LAT, 2, 12); giro([(.014, .205), (.022, .190), (.046, .160), (.052, .135), (.050, .118)], LAT, T(x, y, z), 32); giro([(.018, .150), (.019, .120), (.023, .105), (.030, .075), (.031, .068)], BRANCO, T(x, y, z), 24); pe_('aceso_lampada'); giro([(.031, .068), (.033, .050), (.030, .028), (.018, .010), (0, .005)], LEDF, T(x, y, z), 28); LUZ.append(dict(nome='globo_3', tipo='PointLight', p=(x, y, z + .03), lm=620, k=6500, cor=(.80, .92, 1.), raio=.032, mat='lampada', nota='o terceiro globo quebrou; puseram lâmpada fria no lugar'))
nua(*GLOBOS[2], 2.38)
def calha(x, y, lm, i, viva=(1, 1)):
    pe_('luminaria'); L = 1.24; z = PD - .012; V, F, U = varre([(x, y - L / 2, z), (x, y - L / 2 + .015, z), (x, y + L / 2 - .015, z), (x, y + L / 2, z)], np.array([(-.085, 0), (-.080, -.016), (-.040, -.052), (.040, -.052), (.080, -.016), (.085, 0)]), [.96, 1, 1, .96]); poe(malha('calha', V, F, BRANCO, U))
    for s, v in zip((-1, 1), viva): pe_('aceso_tubo' if v else 'luminaria'); tubo([(x + s * .045, y - L / 2 + .035, z - .066), (x + s * .045, y, z - .066), (x + s * .045, y + L / 2 - .035, z - .066)], .013, TUB if v else BRANCO, 2, 14); pe_('luminaria'); [bloco(.030, .022, .040, .004, CZ, T(x + s * .045, y + e * (L / 2 - .025), z - .084)) for e in (-1, 1)]
    LUZ.append(dict(nome=f'calha_{i + 1}', tipo='RectLight', p=(x, y, z - .092), lm=lm, k=4100, cor=(.86, 1., .92), tam=(.10, 1.15), mat='tubo', nota='' if all(viva) else 'um tubo queimado'))
for i, (x, y) in enumerate(CALHAS): calha(x, y, 560 if i != 1 else 260, i, (1, 1) if i != 1 else (1, 0))
# ================================================================ portas do fundo
def folha_sala(M_):
    w, h = .79, 2.09; L_ = ((.055, h / 2, h, PI / 2, .11), (w - .055, h / 2, h, PI / 2, .11), (w / 2, .10, w - .21, 0, .20), (w / 2, .98, w - .21, 0, .12), (w / 2, h - .06, w - .21, 0, .12))
    for x, z, l, a, b in L_: tab(l, b, .034, BRAP, M_ @ T(x, 0, z) @ T(ry=a) @ T(rx=PI / 2), int(x * 90 + z * 90), .004, .0008, 8, 3)
    bloco(w - .20, .014, .74, .003, BRAP, M_ @ T(w / 2, 0, .19)); vid('vidro_fosco', w - .19, .95, M_ @ T(w / 2, 0, 1.51, PI / 2), .004, FOSCO)
    for s in (-1, 1): giro([(0, .060), (.022, .056), (.027, .046), (.020, .034), (.010, .028), (.009, .006), (.024, .003), (.025, 0)], LAT, M_ @ T(w - .055, s * .017, 1.02, PI / 2 if s < 0 else -PI / 2), 28); bloco(.042, .003, .19, .001, LAT, M_ @ T(w - .055, s * .0185, .93), s=2)
BRAP = cj(esmalte('porta_creme', 'c4c8bc', 'b8beb2', .10, '7a5434', .34), 'movel')
for nome, p in (('porta_sala', PORTA_SALA), ('porta_estoque', PORTA_ESTOQUE)):
    pe_('batente'); [tab(p[2] + .05, .16, .034, BRAP, T(x, YF + .04, (p[2] + .05) / 2, 0, PI / 2), int(x * 50), .004, .0008) for x in (p[0] - .017, p[1] + .017)]; tab(p[1] - p[0] + .07, .16, .034, BRAP, T((p[0] + p[1]) / 2, YF + .04, p[2] + .034), 5, .004); [tab(p[2] + .10, .075, .016, BRAP, T(x, YF - .010, (p[2] + .10) / 2, 0, PI / 2) @ T(rx=PI / 2), int(x * 70), .005, .0008) for x in (p[0] - .052, p[1] + .052)]; tab(p[1] - p[0] + .20, .075, .016, BRAP, T((p[0] + p[1]) / 2, YF - .010, p[2] + .070, PI / 2), 6, .005); X_(nome, folha_sala, T(p[0] + .005, YF + .045, .006), -92)
    pe_('atras_da_porta'); V, F, U = grade(1, 1, lambda s, t: (p[0] - .2 + s * 1.3, YF + .50 + 0 * s, t * 2.4)); poe(malha('fundo_provisorio', V, F, mt('escuro', '3a3833', .9)))
exec(compile(open(AQ + '/salao.py').read(), 'salao', 'exec'), globals())
exec(compile(open(AQ + '/fecha.py').read(), 'fecha', 'exec'), globals())
