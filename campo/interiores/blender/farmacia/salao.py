# O salão: gôndolas, estante da esquerda, quadro de avisos, banco, ventilador
import kit; n = Nos('chapa_gondola'); p = n.por_peca(); c = n.mist(lin('c9c9be'), lin('bdbdb1'), n.ruido(3, p, 4)); gq = n.faixa(n.mat('ADD', n.ruido(22, p, 6, .65), n.mat('MULTIPLY', quina(n, .006), .20)), .70, .72); c = n.mist(c, lin('75706a'), gq); c = n.mist(c, lin('6a6456'), n.mat('MULTIPLY', n.faixa(n.fresta(.05), .8, .2), .55)); c = n.mist(c, lin('9a9484'), n.mat('MULTIPLY', n.faixa(n.ruido(9, p, 6), .56, .74), .30)); GON = cj(n.fim(c, n.faixa(n.ruido(30, p, 5), .3, .7, .30, .52), n.relevo(n.mat('SUBTRACT', n.mat('MULTIPLY', n.ruido(240, p, 2), .15), gq), .0004, .6)), 'coisas'); FURO = mt('fundo_gondola', 'a9aaa0', .5); PVC = mt('perfil_preco', '3f5f74', .3)
def frasco_r(nome, k, pf, z0, z1, arco, cor, tampa, zt, rt, ht, kg, c0=-PI / 2, transl=None, elip=1.):      # frasco com rótulo em volta
    def f(M_):
        q = M_ @ Matrix.Diagonal((1, elip, 1, 1)); giro(pf, transl or mt('corpo_' + nome, cor, .26, .0002), q, 30, 3); rotulo(k, 0, z0, z1, arco, q, UB, ATB, c0, 20, pf); giro([(rt * .96, zt), (rt, zt + .002), (rt, zt + ht * .9), (rt * .9, zt + ht), (0, zt + ht)], mt('tampa_' + tampa, tampa, .35), q, 20, 0)
    ant = kit.CAP; kit.CAP = []; f(Matrix()); me = solta(funde('F_' + nome, kit.CAP), nome, kg, 'plastico'); kit.CAP = ant; return me
GARR = m_vidro('pet', (.86, .93, .95, 1), .16, .06); LAR = m_vidro('pet_laranja', (.80, .42, .16, 1), .55, .08)
FR = {'xampu': frasco_r('xampu', 'xampu', [(0, .003), (.030, .002), (.036, .010), (.037, .08), (.036, .145), (.026, .172), (.013, .180)], .030, .135, 1.75, '1c6a70', 'd8d6ca', .178, .0145, .030, .38, elip=.66), 'condicionador': frasco_r('condicionador', 'condicionador', [(0, .003), (.030, .002), (.036, .010), (.037, .08), (.036, .145), (.026, .172), (.013, .180)], .030, .135, 1.75, 'cfe2dc', '2c7a7c', .178, .0145, .030, .38, elip=.66), 'desodorante': frasco_r('desodorante', 'desodorante', [(0, .004), (.021, .002), (.0225, .006), (.0225, .06), (.0225, .118), (.018, .126)], .010, .114, TAU * .98, '1c6a70', 'd8d6ca', .124, .0190, .034, .13), 'talco': frasco_r('talco', 'talco', [(0, .003), (.030, .002), (.034, .008), (.0345, .07), (.034, .126), (.030, .134)], .012, .122, TAU * .98, 'ecd9da', 'c98a9c', .132, .0290, .022, .22), 'agua': frasco_r('agua', 'agua', [(0, .010), (.022, .003), (.031, .010), (.032, .06), (.0305, .07), (.032, .08), (.032, .14), (.026, .172), (.013, .196), (.012, .204)], .085, .135, TAU * .98, 'cfe2ea', '2f5f92', .200, .0140, .016, .53, transl=GARR), 'suadouro': frasco_r('suadouro', 'suadouro', [(0, .006), (.028, .003), (.035, .012), (.036, .05), (.033, .066), (.036, .082), (.036, .140), (.030, .168), (.018, .184), (.017, .192)], .078, .148, TAU * .98, 'c8702e', 'd8d2c0', .188, .0200, .018, .54, transl=LAR), 'enxagua': frasco_r('enxagua', 'enxagua', [(0, .004), (.032, .002), (.038, .010), (.038, .08), (.037, .145), (.022, .172), (.013, .180)], .030, .138, TAU * .98, 'dfe5e4', '3b7490', .178, .0150, .020, .53), 'alcool': frasco_r('alcool', 'alcool', [(0, .004), (.034, .002), (.040, .010), (.040, .09), (.039, .165), (.024, .196), (.014, .204)], .035, .150, TAU * .98, 'e4e4ea', '5a5f8c', .202, .0155, .020, .46), 'plantao': frasco_r('plantao', 'plantao', [(0, .006), (.018, .005), (.024, .001), (.0265, .010), (.0265, .08), (.0265, .150), (.023, .160), (.0225, .163)], .011, .150, TAU * .98, 'c9cbc6', 'b9bab4', .160, .0215, .002, .27), 'aguaflor': frasco_r('aguaflor', 'leitedecolonia', [(0, .003), (.024, .002), (.028, .008), (.028, .06), (.026, .105), (.012, .122), (.010, .130)], .014, .092, TAU * .98, 'e6d3d2', '8a4f62', .128, .0115, .018, .18)}
def pacote(k, w, h, d, kg, cor):      # fralda e algodão: plástico estufado
    ant = kit.CAP; kit.CAP = []
    for sy in (-1, 1):
        def f(s, t, sy=sy): e = (np.sin(PI * np.clip(s, 0, 1)) ** .30) * (np.sin(PI * np.clip(t, 0, 1)) ** .28); q = np.stack([s * 4, t * 4, 0 * s + sy], -1); x = (s - .5) * w; return x * -sy, sy * (d / 2 * e) + .0035 * ondas(q, 3.1, 7) * e + .0012 * ondas(q, 12, 9) * e, t * h * (1 - .02 * np.cos(s * 9))
        V, F, U = grade(20, 18, f); poe(malha('pacote', V, F, ATB, cola_uv(U, UB[k])))
    me = solta(funde('P_' + k, kit.CAP), k, kg, 'plastico'); kit.CAP = ant; return me
FR['fralda'] = pacote('fralda', .30, .24, .16, 1.1, ''); FR['algodao'] = pacote('algodao', .15, .18, .09, .12, '')
FRW = {k: (float(np.ptp(arr(m)[0][:, 0])), float(np.ptp(arr(m)[0][:, 1])), float(np.ptp(arr(m)[0][:, 2]))) for k, m in FR.items()}
ETQG = []
def corre(lista, M_, comp, prof, z, vao, sem=0):      # enche uma prateleira: frascos e caixas, com buraco de quem levou
    x = .014
    for q in lista:
        id_, n = q[0], q[1]; w, d, h = FRW[id_] if id_ in FR else (DC[id_]['w'], DC[id_]['d'], DC[id_]['h']); fo = .006; al = max(1, min(q[2] if len(q) > 2 else 1, int((vao - .03) / h))); pf_ = max(1, int((prof - .040) / (d + .005))); x1 = x
        for i in range(n):
            if x + w > comp - .010: break
            tira = int(g.choice([0, 0, 1, 1, 2, 3])); aj = g.uniform(0, .004); topo = al - int(g.random() < .35 and al > 1)
            for p in range(min(tira, pf_ - 1) if g.random() > .07 else pf_, pf_):
                for a in range(topo if p <= tira else al): gir = float(g.normal() * (.30 if id_ in FR and abs(w - d) < .004 else .02)); poe(FR[id_] if id_ in FR else cx(id_), M=M_ @ T(x + w / 2, -prof + .018 + d / 2 + p * (d + .005) + aj, z + a * (h + .0004), 0, 0, np.clip(gir, -.8 * min(fo / d, .005 / w), .8 * min(fo / d, .005 / w)) if not (id_ in FR and abs(w - d) < .004) else gir))
            x += w + fo
        ETQG.append((M_ @ T((x1 + min(x, comp)) / 2, -prof - .013, z - .018, .16), id_)); x += .012
def lance(M_, comp, prof, zs, topo, linhas, fundo=True):      # um lance de prateleira de aço, costas em +Y
    [bloco(.030, .030, topo, .003, GON, M_ @ T(x, -.015, 0), s=2) for x in (0, comp)]; [bloco(.012, prof - .02, .06, .003, GON, M_ @ T(x, -prof / 2, zs[0] - .075), s=2) for x in (.0, comp)]
    fundo and bloco(comp - .03, .008, topo - zs[0] + .02, .001, FURO, M_ @ T(comp / 2, -.006, zs[0] - .02), s=2); bloco(comp - .02, .018, zs[0] - .012, .002, GON, M_ @ T(comp / 2, -prof + .012, 0), s=2)
    for z in zs:
        bloco(comp - .006, prof - .012, .016, .003, GON, M_ @ T(comp / 2, -prof / 2 - .004, z - .0165), s=3); bloco(comp - .012, .005, .036, .0015, PVC, M_ @ T(comp / 2, -prof - .004, z - .036), s=2)
    for i, (z, l) in enumerate(zip(zs, linhas)): corre(l, M_, comp, prof, z + .0004, (zs + [topo + .16])[i + 1] - zs[i])
ZGN = [.14, .50, .82, 1.12]; LN = {
 0: ([('fralda', 3), ('algodao', 2)], [('alcool', 6), ('enxagua', 5)], [('xampu', 6), ('condicionador', 6)], [('desodorante', 9), ('talco', 6)]), 1: ([('absorvente', 4, 2), ('fralda', 2)], [('absorvente', 3, 2), ('algodao', 3)], [('sabonete', 4, 4), ('dental', 3, 5)], [('aguaflor', 8), ('creme', 5)]),
 2: ([('agua', 7), ('suadouro', 6)], [('suadouro', 12)], [('plantao', 9), ('broto', 7, 2)], [('tirazica', 7, 1), ('curativo', 4, 2)]), 3: ([('enxagua', 6), ('alcool', 5)], [('repelente', 5), ('protetor', 6)], [('protetor', 5), ('repelente', 6)], [('juizo', 9, 2), ('pelemansa', 3, 3)])}
def gondola(i, x, y0, y1):
    comp = (y1 - y0 - .06) / 2; pe_(f'gondola_{i + 1}')
    for lado, rz in ((-1, -PI / 2), (1, PI / 2)):      # costas com costas, no eixo Y
        for t in range(2): M_ = T(x + lado * .008, (y1 - .03 - t * comp) if lado < 0 else (y0 + .03 + t * comp), 0, 0, 0, rz); lance(M_, comp, .36, ZGN, 1.36, LN[(i * 2 + t + (lado > 0) * (1 + i)) % 4], False)
    bloco(.008, y1 - y0 - .06, 1.24, .001, FURO, T(x, (y0 + y1) / 2, .12), s=2); bloco(.05, y1 - y0, .022, .004, GON, T(x, (y0 + y1) / 2, 1.36), s=2)
for i, (x, y0, y1) in enumerate(GONDOLAS): gondola(i, x, y0, y1)
pe_('estante_esquerda'); ne = 6; ce_ = (EST[1] - EST[0]) / ne; ZEE = [.14, .52, .88, 1.22, 1.54, 1.84]
LE_ = [([('fralda', 3), ('algodao', 1)], [('fralda', 3)], [('algodao', 5)], [('talco', 6), ('sabonete', 4, 3)], [('sabonete', 5, 3), ('talco', 5)], [('algodao', 4)]), ([('xampu', 7), ('xampu', 3)], [('condicionador', 9)], [('xampu', 6), ('condicionador', 4)], [('creme', 6), ('aguaflor', 5)], [('aguaflor', 9)], [('caixavelha', 0)][:0]), ([('absorvente', 4, 2)], [('absorvente', 4, 2)], [('desodorante', 10), ('talco', 3)], [('desodorante', 12)], [('dental', 4, 5)], [('dental', 3, 4)]), ([('alcool', 9)], [('enxagua', 9)], [('curativo', 5, 3)], [('repelente', 8)], [('protetor', 9)], [('curativo', 3, 2)]), ([('suadouro', 9)], [('agua', 10)], [('plantao', 12)], [('broto', 8, 2)], [('gastura', 6, 3)], [('folego', 9)]), ([('agua', 10)], [('suadouro', 9)], [('brisa', 6, 3)], [('garganta', 7, 3)], [('tosse', 8), ('folego', 4)], [('noite', 5, 2)])]
for i in range(ne): lance(T(X0 + .010, EST[0] + i * ce_, 0, 0, 0, PI / 2), ce_ - .002, .33, ZEE, 2.06, LE_[i])
PRE = {'dental': 1, 'sabonete': 2, 'protetor': 3, 'repelente': 4, 'juizo': 5, 'absorvente': 6, 'creme': 7, 'tirazica': 8, 'broto': 9, 'curativo': 0}; pe_('etiquetas'); BRE = mt('etiqueta_branca', 'dcd8c8', .6)
for m, id_ in ETQG: folha(f'preco{PRE[id_]}', .058, .0228, m, UP, ATP, 0, .0006, 'preco', nx=1, ny=1) if id_ in PRE else folha('bloco', .058, .0228, m, {'bloco': (UP['bloco'][0], UP['bloco'][3] - .012, UP['bloco'][2], UP['bloco'][3])}, ATP, 0, .0006, 'preco', nx=1, ny=1) if False else bloco(.050, .0012, .022, .0004, BRE, m @ T(0, 0, -.011), s=2)
# quadro de avisos do bairro
pe_('quadro_de_avisos'); CORT = (lambda n: cj(n.fim(n.mist(lin('8a6540'), lin('b08a5c'), n.faixa(n.ruido(120, None, 5, .7), .35, .65)), .92, n.relevo(n.ruido(160, None, 4), .002, .8)), 'coisas'))(Nos('cortica')); mq = WD(2.35, 1.72); bloco(1.02, .74, .010, .002, CORT, mq @ T(0, 0, 0, PI / 2), s=2)
for x, z, l, a in ((0, .375, 1.06, 0), (0, -.375, 1.06, 0), (.515, 0, .79, PI / 2), (-.515, 0, .79, PI / 2)): tab(l, .030, .020, PINHO, mq @ T(x, -.008, z) @ T(ry=a) @ T(rx=PI / 2), int(z * 100 + 50), .003, .0006, 6)
for i, (x, z, a) in enumerate(((-.32, .18, .05), (.02, .21, -.06), (.33, .16, .04), (-.27, -.15, -.05), (.06, -.13, .08), (.35, -.18, -.03))): m = mq @ T(x, -.0115 - i * .0002, z) @ T(ry=a); folha(f'aviso{i}', .255, .176, m, UB, ATB, .012, .0008, 'aviso'); giro([(0, .010), (.0055, .009), (.0065, .005), (.003, .002), (.002, 0)], mt('percevejo%d' % (i % 3), ('9a3a30', '3f6a8a', 'b08a3a')[i % 3], .3), m @ T(.0, -.001, .078, PI / 2), 14, 0)
folha('pressao', .34, .146, WD(4.52, 1.70, -.012) @ T(0, -.003, 0), UB, ATB, .004, .001, 'aviso_pressao')
# banco de madeira perto da entrada, para quem espera
def banco(M_): [tab(1.25, .105, .026, PINHO, M_ @ T(0, y, .43), int(y * 100 + 50), .005, .0015) for y in (-.12, 0, .12)]; [tab(.42, .055, .045, PINHO, M_ @ T(sx * .50, sy * .125, .21, 0, PI / 2), 3, .004) for sx in (-1, 1) for sy in (-1, 1)]; [tab(.30, .06, .024, PINHO, M_ @ T(sx * .50, 0, .385, 0, 0, PI / 2) @ T(rx=PI / 2), 4, .003) for sx in (-1, 1)]; tab(1.0, .05, .024, PINHO, M_ @ T(0, 0, .16) @ T(rx=PI / 2), 5, .003)
S_('banco', 9., 'madeira', banco, T(3.38, 2.35, .0005, 0, 0, PI / 2 + .02))
# ventilador de parede e fiação aparente, como em loja de bairro
pe_('parede_coisas')
for x, y0, y1 in ((-3.45, 1.0, 6.4), (1.05, 1.0, 5.6)): perfil([(x, y0, PD - .012), (x, (y0 + y1) / 2, PD - .012), (x, y1, PD - .012)], circ(.010, 10), CZ)
perfil([(-3.45, 3.95, PD - .012), (-1.2, 3.95, PD - .012), (1.05, 3.95, PD - .012), (X1 - .01, 3.95, PD - .012)], circ(.010, 10), CZ); perfil([(X1 - .012, 3.95, PD - .01), (X1 - .012, 3.95, 2.0), (X1 - .012, 3.95, 1.42)], circ(.010, 10), CZ, cima=(1, 0, 0)); bloco(.075, .035, .115, .005, BRANCO, T(X1 - .018, 3.95, 1.30, 0, 0, PI / 2)); bloco(.022, .006, .040, .002, CZ, T(X1 - .038, 3.95, 1.337, 0, 0, PI / 2), s=2)
def helice(M_):      # pivô no eixo, sopra para -Y
    giro([(0, .030), (.020, .028), (.030, .012), (.030, -.010)], AZUL, M_ @ T(rx=PI / 2), 24)
    for i in range(3): V, F, U = grade(8, 10, lambda s, t: ((s - .5) * (.075 + .11 * np.sin(PI * (.15 + .75 * t))), .035 * (s - .5) * (1 - .4 * t), .025 + t * .165)); poe(malha('pa', V, F, AZUL, U), M=M_ @ T(ry=i * TAU / 3))
mv = WD(3.35, 2.62) @ T(0, 0, 0); bloco(.12, .035, .15, .008, CZ, mv @ T(0, -.010, -.08)); tubo([tuple(mv @ Vector(p)) for p in ((0, -.02, -.02), (0, -.10, .0), (0, -.16, .03))], .014, CZ, 5, 12); mh = mv @ T(0, -.20, .05, .22); giro([(0, .115), (.050, .105), (.066, .070), (.066, .020), (.040, 0)], CZ, mh @ T(rx=-PI / 2), 30); [tubo([tuple(mh @ Vector((r_ * math.cos(a), y, r_ * math.sin(a)))) for a in np.linspace(0, TAU, 33)], .0032, NIQ, 1, 6) for r_, y in ((.215, -.035), (.205, -.075), (.05, -.085), (.20, .008))]
for i in range(30): a = i * TAU / 30; tubo([tuple(mh @ Vector((r_ * math.cos(a), y, r_ * math.sin(a)))) for r_, y in ((.05, -.086), (.14, -.092), (.205, -.072), (.215, -.035), (.20, .008), (.10, .022), (.06, .020))], .0012, NIQ, 2, 4)
X_('ventilador', helice, mh @ T(0, -.038, 0), 360)
