# A casca e o que não sai do lugar. Sala com cozinha: x 0..3,40 (esquerda para direita), y 0..4,75 (porta da rua para a pia), z 0..2,58. Origem: o canto de quem entra, à esquerda.
from tecidos import *
ESCONDE = []      # campo/cartas/CARTAS.md: um lugar de esconder por cômodo; só um da casa inteira recebe carta
def esconde(comodo, lugar, pos, pega, por_que): ESCONDE.append(dict(comodo=comodo, lugar=lugar, pos=[float(v) for v in pos], como_se_acha=pega, por_que=por_que, cabe_mm=[63, 88]))
from medidas import *
SY, SW, MX, MY = 1.53, 1.30, .315, 3.11      # sofá: centro e largura; mesa: centro
ESQ = lambda y, x=0, z=0: T(x, y, z, 0, 0, PI / 2); DIR = lambda y, x=W, z=0: T(x, y, z, 0, 0, -PI / 2); FUN = lambda x, z=0, y=D: T(x, y, z); FRE = lambda x, z=0, y=0: T(x, y, z, 0, 0, PI)
def muro(f, L, alt, furos, mt, sem, borda=None):      # f(a, z, saliência) -> xyz ; grade de 4 cm com os vãos recortados e o reboco levemente torto
    ax = lambda t, lim: np.unique(np.round(np.concatenate([np.linspace(0, lim, int(lim / .045) + 1), [v for v in t if 0 < v < lim]]), 5)); A = ax([v for q in furos for v in q[:2]], L); Z = ax([v for q in furos for v in q[2:]], alt); A = np.r_[-.014, A[1:-1], lim_ + .014] if (lim_ := L) and L > .5 else A; Z = np.r_[-.014, Z[1:-1], alt + .014]; a, z = np.meshgrid(A, Z); d = (ondas(np.stack([a, z, a * 0], -1), 3.1, sem, 7) * .0030 + ondas(np.stack([a, z, a * 0], -1), 14, sem + 1, 7) * .0008); V = np.stack(np.broadcast_arrays(*f(a, z, d)), -1).reshape(-1, 3); n = len(A); F = []
    for j in range(len(Z) - 1):
        for i in range(n - 1):
            ca, cz = (A[i] + A[i + 1]) / 2, (Z[j] + Z[j + 1]) / 2
            if not any(q[0] < ca < q[1] and q[2] < cz < q[3] for q in furos): F.append((j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i))
    return V, F, None, mt
def vao(f, q, e, mt):      # os quatro lados de dentro do vão
    a0, a1, z0, z1 = q; o = []
    for p in (((a0, z0), (a1, z0)), ((a1, z0), (a1, z1)), ((a1, z1), (a0, z1)), ((a0, z1), (a0, z0))): o.append(grade(12, 4, lambda s, t: f(p[0][0] + (p[1][0] - p[0][0]) * s, p[0][1] + (p[1][1] - p[0][1]) * s, .004 - (e + .004) * t))[:2] + (None, mt))
    return o
def casca(M):
    g = rnd(3); fE = lambda a, z, d: (d, a, z); fD = lambda a, z, d: (W - d, a, z); fT = lambda a, z, d: (a, D - d, z); fF = lambda a, z, d: (a, d, z); P = M['parede']; ps = [muro(fE, D, H, [], P, 1), muro(fD, D, H, [(PQ[0], PQ[1], 0, PQ[2])], P, 2), muro(fT, W, H, [JB], P, 3), muro(fF, W, H, [(PF[0], PF[1], 0, PF[2]), JF], P, 4)] + vao(fT, JB, .15, P) + vao(fF, JF, .15, P)
    ps.append(muro(lambda a, z, d: (a, z, H - d), W, D, [], M['teto'], 5)); fixo('parede', ps, 'parede', vira=False)
    x0, x1, y0, y1 = QX; Q = M['parede_q']; fb = lambda a, z, d: (x0 + a, y1 - d, z); q = [muro(lambda a, z, d: (x0 + d, y0 + a, z), y1 - y0, H, [(PQ[0] - y0, PQ[1] - y0, 0, PQ[2])], Q, 6), muro(lambda a, z, d: (x1 - d, y0 + a, z), y1 - y0, H, [], Q, 7), muro(fb, x1 - x0, H, [(PZQ[0] - x0, PZQ[1] - x0, 0, PZQ[2]), (JQ[0] - x0, JQ[1] - x0, JQ[2], JQ[3])], Q, 8), muro(lambda a, z, d: (x0 + a, y0 + d, z), x1 - x0, H, [(PB[0] - x0, PB[1] - x0, 0, PB[2])], Q, 9), muro(lambda a, z, d: (x0 + a, y0 + z, H - d), x1 - x0, y1 - y0, [], M['teto'], 10)] + vao(fb, (JQ[0] - x0, JQ[1] - x0, JQ[2], JQ[3]), .15, Q); fixo('quarto_parede', q, 'quarto', vira=False)
    # chão: cerâmica de 34 cm, assentada por gente; duas peças de outro lote
    L = .338; j = .005; TI = []; perfil = [(0, -.006), (0, -.0016), (.0006, -.0005), (.0018, 0)]
    def piso(cx0, cx1, cy0, cy1, ox, oy, outro=()):
        o = []
        for a in range(-1, int((cx1 - cx0) / L) + 2):
            for b in range(-1, int((cy1 - cy0) / L) + 2):
                xa, xb, ya, yb = max(cx0, cx0 + ox + a * L + j / 2), min(cx1, cx0 + ox + (a + 1) * L - j / 2), max(cy0, cy0 + oy + b * L + j / 2), min(cy1, cy0 + oy + (b + 1) * L - j / 2)
                if xb - xa < .012 or yb - ya < .012: continue
                w, d = xb - xa, yb - ya; V, F, k = [], [], None
                for i, z in perfil: s = retred(w - 2 * i, d - 2 * i, max(.003 - i, .0006), 2); k = len(s); V += [(u, v, z) for u, v in s]
                F = [(m * k + n, m * k + (n + 1) % k, (m + 1) * k + (n + 1) % k, (m + 1) * k + n) for m in range(3) for n in range(k)] + [tuple(range(3 * k, 4 * k))]; c = np.array(lin('c4a278')[:3]) * g.uniform(.93, 1.05); (a, b) in outro and (c := np.array(lin('8d9a86')[:3])); o.append((V, F, None, M['ceramica'], T((xa + xb) / 2, (ya + yb) / 2, g.uniform(-.0007, .0005), g.normal(0, .0012), g.normal(0, .0012), g.normal(0, .0015)), c))
        return o
    pl = lambda a, b, c, d, z, m: (np.array([(a, c, z), (b, c, z), (b, d, z), (a, d, z)]), [(0, 1, 2, 3)], None, m)
    ch = piso(0, W, 0, D, -.10, -.06, {(5, 5), (6, 9)}) + piso(W + .002, QX[0] - .002, PQ[0], PQ[1], 0, .03); fixo('chao', ch + [pl(-.02, W + .02, -.02, D + .02, -.0024, M['rejunte']), pl(W, QX[0], PQ[0], PQ[1], -.0024, M['rejunte'])], 'chao'); fixo('quarto_chao', piso(QX[0], QX[1], QX[2], QX[3], -.05, -.02) + [(np.array([(0, 0, 0), (2.53, 0, 0), (2.53, 3.25, 0), (0, 3.25, 0)]), [(0, 1, 2, 3)], None, M['rejunte'], T(QX[0], QX[2], -.0024))], 'chao', reusa='chao')
    # rodapé: a mesma cerâmica cortada
    rd = []
    def rod(a, b, f):
        x = a
        while x < b - .02: l = min(L, b - x); v, fc, _ = cx(l - .004, .008, .072, .002, 2); rd.append((v, fc, None, M['ceramica'], f(x + l / 2) @ T(0, -.0045, 0, g.normal(0, .004)), np.array(lin('c08f5c')[:3]) * g.uniform(.9, 1.04))); x += l
    rod(0, D, lambda s: ESQ(s)); rod(0, PQ[0] - .075, lambda s: DIR(s)); rod(PQ[1] + .075, D, lambda s: DIR(s)); rod(0, W, lambda s: FUN(s)); rod(0, PF[0] - .06, lambda s: FRE(s)); rod(PF[1] + .06, W, lambda s: FRE(s)); fixo('rodape', rd, 'chao'); rd = []; X0, X1, Y0, Y1 = QX; rod(Y0, PQ[0] - .075, lambda s: ESQ(s, X0)); rod(PQ[1] + .075, Y1, lambda s: ESQ(s, X0)); rod(Y0, Y1, lambda s: DIR(s, X1)); rod(PZQ[1] + .06, X1, lambda s: FUN(s)); rod(X0, PB[0] - .075, lambda s: FRE(s, 0, Y0)); fixo('quarto_rodape', rd, 'chao', reusa='rodape')
    # azulejo atrás da pia: quatro sobras de obra, postas em xadrez com capricho
    az = []; q = .152; xs = .955
    for l in range(3):
        for c in range(10):
            v, fc, _ = cx(.1495, .1495, .007, .0022, 3); k = (0, 2, 0, 3)[(c + 2 * l) % 4] if (c, l) not in ((4, 1), (7, 2)) else 1; u = np.stack([(k + .5 + np.asarray(v)[:, 0] / .1495 * .97) / 4, .5 + np.asarray(v)[:, 1] / .1495 * .97], -1); az.append((v, fc, u, M['azulejo'], T(xs + (c + .5) * q, D - .0030 - g.uniform(0, .0010), .895 + (l + .5) * q, PI / 2 + g.normal(0, .0062), g.normal(0, .0045), g.normal(0, .0062))))
    fixo('azulejo', az + [(np.array([(xs - .003, D - .0082, .89), (xs + 10 * q, D - .0082, .89), (xs + 10 * q, D - .0082, .893 + 3 * q), (xs - .003, D - .0082, .893 + 3 * q)]), [(0, 1, 2, 3)], None, M['rejunte_claro'])], 'azulejo')
def janelas(M):
    B = M['ferro_branco']; g = rnd(8); a, b, z0, z1 = JB; o = []; y = D + .07; w = b - a; h = z1 - z0
    for p, l, r in ((((a + b) / 2, y, z0 + .014), w, 0), (((a + b) / 2, y, z1 - .014), w, 0)): o.append(cx(l, .05, .028, .003)[:3] + (B, T(p[0], p[1], p[2] - .014)))
    for x in (a + .014, (a + b) / 2, b - .014): o.append(cx(.028, .05, h - .05, .003)[:3] + (B, T(x, y, z0 + .025)))
    vd = []; ph = (h - .056) / 3
    for lado in (0, 1):
        xc = a + w * (.25 + .5 * lado); lw = w / 2 - .05
        for i in range(3):
            an = (.42 if lado and i == 2 else .02); m = T(xc, y, z0 + .028 + ph * (i + .5)) @ T(rx=an)
            for zz in (-ph / 2 + .008, ph / 2 - .008): o.append(cx(lw, .014, .014, .002, 2)[:3] + (B, m @ T(0, 0, zz - .007)))
            for xx in (-lw / 2 + .007, lw / 2 - .007): o.append(cx(.014, .012, ph - .024, .002, 2)[:3] + (B, m @ T(xx, 0, -ph / 2 + .012)))
            vd.append(cx(lw - .022, .004, ph - .022, .001, 2)[:3] + (M['vidro_canelado'], m @ T(0, 0, -ph / 2 + .011)))
    o.append(tubo([(b - .03, y - .03, z0 + .10), (b - .03, y - .06, z0 + .13), (b - .03, y - .045, z0 + .30)], .005)[:3] + (M['ferro_preto'],)); o.append(cx(w + .06, .25, .022, .005)[:3] + (M['sobra'], T((a + b) / 2, D + .015, z0 - .003))); fixo('basculante', o, 'casa'); fixo('vidro_basculante', vd, None)
    a, b, z0, z1 = JF; o = []; y = -.085; w = b - a; h = z1 - z0
    for zz in (z0, z1 - .035): o.append(cx(w, .07, .035, .004)[:3] + (B, T((a + b) / 2, y, zz)))
    for x in (a + .017, b - .017): o.append(cx(.034, .07, h - .06, .004)[:3] + (B, T(x, y, z0 + .03)))
    vd = []
    for i, (xc, yy) in enumerate(((a + w * .27, y - .014), (b - w * .27, y + .014))):
        lw = w / 2 - .02
        for zz in (z0 + .036, z1 - .036 - .03): o.append(cx(lw, .022, .03, .003, 2)[:3] + (B, T(xc, yy, zz)))
        for x in (xc - lw / 2 + .013, xc + lw / 2 - .013): o.append(cx(.026, .022, h - .13, .003, 2)[:3] + (B, T(x, yy, z0 + .065)))
        vd.append(cx(lw - .05, .004, h - .13, .001, 2)[:3] + (M['vidro'], T(xc, yy, z0 + .065)))
    for i in range(9): x = a + .06 + i * (w - .12) / 8; o.append(reto((x, -.142, z0 + .01), (x, -.142, z1 - .01), .006)[:3] + (M['ferro_porta'],))
    for zz in (z0 + .2, z1 - .2): o.append(cx(w - .02, .005, .02, .001, 2)[:3] + (M['ferro_porta'], T((a + b) / 2, -.150, zz)))
    fixo('janela_frente', o, 'casa'); fixo('vidro_frente', vd, None)
    # cortina de voal, num cano de água
    def pano_velho(w, h, n, fundo, sem, nx=150, ny=26): r = rnd(sem); fa = r.uniform(-.5, .5, 9); return dupla(grade(nx, ny, lambda s, t: ((s - .5) * w + .006 * np.sin(s * n * TAU * 1.03 + 1) * (1 - t), -fundo * (.55 + .45 * (1 - t)) * np.sin(s * n * TAU + .6 * np.sin(s * 7 + fa[0]) + .5 * (1 - t) * np.sin(s * 11)) + .006 * np.sin(s * 5 + t * 4), t * h + .004 * np.sin(s * n * TAU) * (1 - t))), .0011)
    cn = reto((2.00, .085, 2.20), (3.20, .085, 2.20), .011, 12)[:3]; o = [cn + (M['cromo'],)] + [tubo([(x, .002, 2.235), (x, .06, 2.235), (x, .085, 2.186)], .004, 6)[:3] + (M['ferro_preto'],) for x in (2.04, 3.16)]; fixo('varao', o, 'casa')
    for nm, xc, sm in (('cortina', 2.29, 4), ('cortina_2', 2.905, 9)):
        q, pin, nx, ny = franzida(1.12, 1.255, .50, .0285, 'cortina de janela', sm, solidos=[parede_(.085 - .020)], prof=.03); V = np.asarray(q[0]); V[pin, 1] = np.clip(V[pin, 1], -.030, .030); m = FRE(xc, .945, .085); topo = V[:, 2] > 1.232; V[topo, 1] = np.where(np.abs(V[topo, 1]) < .0125, np.where(V[topo, 1] < 0, -.0125, .0125), V[topo, 1])
        fixo(nm, pano(nm, (V, q[1], q[2]), M['voal'], pin, 'cortina de janela', corre=True, bate=['janela_frente'], barra=nm + '_barra', varao='varao', nota='enfiada no cano; a mão junta as dobras'), 'panos', m); fixo(nm + '_barra', bainha(nm + '_barra', V, nx, 0, M['voal'], ny), 'panos', m)
    return None
def portas(M):
    B = M['porta']; o = []
    for y in (PQ[0] + .015, PQ[1] - .015): o.append(cx(.135, .03, PQ[2], .004)[:3] + (B, T(W + .06, y, 0)))
    o.append(cx(.133, PQ[1] - PQ[0] - .058, .03, .004)[:3] + (B, T(W + .06, (PQ[0] + PQ[1]) / 2, PQ[2] - .03)))
    for x, s in ((W - .007, 1), (QX[0] + .007, 1)):
        for y in (PQ[0] - .028, PQ[1] + .028): o.append(cx(.014, .058, PQ[2] - .003, .004)[:3] + (B, T(x, y, 0)))
        o.append(cx(.014, PQ[1] - PQ[0] + .115, .058, .004)[:3] + (B, T(x, (PQ[0] + PQ[1]) / 2, PQ[2] - .002)))
    for x in (PF[0] + .014, PF[1] - .014): o.append(cx(.036, .15, PF[2] + .006, .004)[:3] + (M['ferro_porta'], T(x + (-.004 if x < .7 else .004), -.075, 0)))
    o.append(cx(PF[1] - PF[0] - .054, .148, .036, .004)[:3] + (M['ferro_porta'], T((PF[0] + PF[1]) / 2, -.075, PF[2] - .03))); o.append(cx(PF[1] - PF[0] - .06, .15, .02, .006)[:3] + (M['rejunte_claro'], T((PF[0] + PF[1]) / 2, -.075, -.014))); fixo('batentes', o, 'casa')
    lw = PQ[1] - PQ[0] - .066; q = [cx(lw, .034, 2.058, .003)[:3] + (B, T(lw / 2, 0, .008))]
    for s in (-1, 1): q += [cx(.042, .005, .17, .002)[:3] + (M['cromo'], T(lw - .055, s * .0195, .94)), tubo([(lw - .055, s * .02, 1.04), (lw - .055, s * .058, 1.04), (lw - .075, s * .064, 1.04), (lw - .17, s * .062, 1.037)], .008, 10)[:3] + (M['cromo'],)]
    q += [reto((-.001, -.021, z), (-.001, -.021, z + .08), .004)[:3] + (M['latao'],) for z in (.2, 1.0, 1.8)]; mexe('porta_quarto', q, 'casa', T(QX[0] + .036, PQ[0] + .034, 0, 0, 0, PI / 2), 'porta', -172, -170)
    lw = PF[1] - PF[0] - .062; K = M['ferro_porta']; q = [cx(lw, .034, 2.052, .004)[:3] + (K, T(lw / 2, 0, .012))]
    for i in range(11): q.append(cx(lw - .13, .010, .098, .0045)[:3] + (K, T(lw / 2, .0195, .16 + i * .122 + (.42 if i > 7 else 0))))
    for k in range(3): z = 1.19 + k * .125; q += [cx(lw - .20, .003, .070, .001)[:3] + (M['vidro_fosco'], T(lw / 2, .0185, z))] + [cx(lw - .17, .010, .014, .003)[:3] + (K, T(lw / 2, .021, zz)) for zz in (z - .012, z + .068)] + [cx(.014, .010, .096, .003)[:3] + (K, T(lw / 2 + s * (lw - .19) / 2, .021, z - .013)) for s in (-1, 1)]
    q += [cx(.035, .006, .20, .002)[:3] + (M['cromo'], T(lw - .05, .020, .92)), tubo([(lw - .05, .02, 1.05), (lw - .05, .06, 1.05), (lw - .07, .066, 1.05), (lw - .165, .062, 1.047)], .0085, 10)[:3] + (M['cromo'],), cx(.03, .03, .012, .003)[:3] + (M['latao'], T(lw - .05, .03, 1.62))]
    q += [reto((lw - .05, .022, .965), (lw - .05, .052, .965), .0035)[:3] + (M['latao'],), cx(.022, .003, .026, .001)[:3] + (M['latao'], T(lw - .05, .055, .952, ry=.3))]; r = anel(.014, .0012, 24, 6); q.append(r + (M['cromo'], T(lw - .05, .056, .942, 0, PI / 2, 0))); q += [cx(.017, .0022, .048, .001)[:3] + (M['latao'], T(lw - .05 + i * .004, .057 + i * .004, .884, 0, .2 * i - .1)) for i in range(2)]
    q += [cx(lw - .13, .010, .098, .0045)[:3] + (K, T(lw / 2, -.0195, .16 + i * .122 + (.42 if i > 7 else 0))) for i in range(11)] + [cx(lw - .20, .003, .070, .001)[:3] + (M['vidro_fosco'], T(lw / 2, -.0185, 1.19 + k * .125)) for k in range(3)] + [cx(.035, .006, .20, .002)[:3] + (M['cromo'], T(lw - .05, -.0265, .92)), tubo([(lw - .05, -.026, 1.05), (lw - .05, -.062, 1.05), (lw - .07, -.068, 1.05), (lw - .165, -.064, 1.047)], .0085, 10)[:3] + (M['cromo'],)]      # o lado de fora
    mexe('porta_rua', q, 'casa', T(PF[0] + .031, -.035, 0), 'porta', 88, 0)
    r = varre(np.stack([np.linspace(0, .74, 40), .012 * np.sin(np.linspace(0, 5, 40)), np.zeros(40) + .034], -1), circ(.034, 14) * [1, 1], np.interp(np.linspace(0, 1, 40), [0, .04, .5, .96, 1], [.3, .92, 1, .92, .3])); solto('cobrinha_da_porta', [r[:2] + (r[2] * [1, 8], M['chita'])], [('ad', T(PF[0] + .03, .052, 0))], 'panos_soltos', .4, 'pano', mole=True)
def cozinha(M, _=None):
    g = rnd(21); I = M['inox']; x0, x1 = .98, 2.46; c = (x0 + x1) / 2; w = x1 - x0; ks = 5; sec = []; cu = (-.11, -.040)      # tampo de inox com cuba, numa chapa só
    for ww, dd, rr, z, of in ((w - .02, .53, .012, .845, 0), (w, .55, .016, .848, 0), (w, .55, .016, .876, 0), (w - .006, .544, .014, .880, 0), (w - .03, .52, .012, .880, 0), (w - .04, .51, .012, .876, 0), (.52, .385, .07, .875, 1), (.50, .365, .065, .872, 1), (.488, .353, .06, .862, 1), (.47, .335, .06, .74, 1), (.44, .305, .06, .722, 1), (.10, .10, .045, .716, 1), (.09, .09, .043, .712, 1)): q = retred(ww, dd, rr, ks); sec += [(a + of * cu[0], b + of * cu[1], z) for a, b in q]; k = len(q)
    F = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(12) for i in range(k)] + [tuple(range(12 * k, 13 * k))]; m = T(c, D - .284, 0); o = [(np.array(sec), F, None, I, m)]
    o += [cx(w - .01, .012, .05, .004)[:3] + (I, T(c, D - .016, .876)), torno([(0, .7125), (.012, .7125), (.030, .7145), (.034, .713)], 24)[:3] + (M['cromo'], m @ T(*cu, 0))]
    o += [cx(.025, .50, .845, .003)[:3] + (M['compensado'], T(x, D - .285, 0)) for x in (x0 + .03, x1 - .03)] + [cx(w - .09, .02, .07, .003)[:3] + (M['sobra'], T(c, D - .53, .775)), cx(w - .085, .44, .018, .002)[:3] + (M['compensado'], T(c, D - .27, .10))]
    fixo('pia', o, 'cozinha'); o = [reto((x0 + .02, D - .590, .757), (x1 - .02, D - .590, .757), .0035)[:3] + (M['cromo'],)] + [tubo([(x, D - .538, .745), (x, D - .560, .745), (x, D - .590, .751)], .0030, 7)[:3] + (M['ferro_preto'],) for x in (x0 + .035, c, x1 - .035)]; fixo('arame_da_pia', o, 'cozinha')
    q, pin, nx, ny = franzida(2.45, .70, w - .10, .0295, 'cortininha de pia', 14, solidos=[parede_(.030)]); V = np.asarray(q[0]); V[pin, 1] = np.clip(V[pin, 1], -.030, .022); tp_ = V[:, 2] > .672; V[tp_, 1] = np.where(np.abs(V[tp_, 1]) < .0055, np.where(V[tp_, 1] < 0, -.0055, .0055), V[tp_, 1]); mt_ = T(c, D - .590, .062); u_ = np.asarray(q[2]) * 1.5; fixo('cortininha_pia', pano('cortininha_pia', (V, q[1], u_), M['chita'], pin, 'cortininha de pia', corre=True, bate=['pia'], barra='cortininha_pia_barra', varao='arame_da_pia', nota='enfiada no arame'), 'panos', mt_); fixo('cortininha_pia_barra', bainha('cortininha_pia_barra', V, nx, 0, M['chita'], ny), 'panos', mt_)
    tx = c + cu[0]; tz = 1.15; y = D - .012; C = M['cromo']; fixo('torneira', [torno([(0, 0), (.028, 0), (.029, .004), (.016, .012), (.013, .05), (0, .05)], 28)[:3] + (C, T(tx, y, tz, PI / 2)), reto((tx, y - .05, tz - .03), (tx, y - .05, tz + .035), .014, 16)[:3] + (C,), tubo([(tx, y - .05, tz - .02), (tx, y - .07, tz - .035), (tx, y - .13, tz - .02), (tx, y - .20, tz - .01), (tx, y - .235, tz - .03), (tx, y - .238, tz - .065)], .0085, 12)[:3] + (C,), torno([(0, 0), (.013, 0), (.013, .016), (0, .016)], 20)[:3] + (C, T(tx, y - .238, tz - .08)), torno([(0, .03), (.008, .028), (.022, .02), (.024, .012), (.018, 0), (0, 0)], 7)[:3] + (C, T(tx, y - .05, tz + .036))], 'cozinha', dens=1.6)
    # fogão de quatro bocas: a da frente, à direita, não acende e o botão dela leva fita crepe
    E = M['fogao']; N = M['ferro_preto']; m = FUN(.682, 0, D - .03); fw, fd, fh = .50, .53, .85; o = [cx(.02, fd - .03, fh - .06, .006)[:3] + (E, m @ T(s * (fw / 2 - .01), -fd / 2, .055)) for s in (-1, 1)] + [cx(fw - .04, .015, fh - .06, .003)[:3] + (E, m @ T(0, -.02, .055)), cx(fw, fd, .028, .010)[:3] + (E, m @ T(0, -fd / 2, fh - .036)), cx(fw - .008, .022, .085, .006)[:3] + (E, m @ T(0, -fd + .012, fh - .125, .10)), cx(fw - .04, fd - .03, .012, .002)[:3] + (E, m @ T(0, -fd / 2, .20)), cx(fw - .04, fd - .03, .012, .002)[:3] + (E, m @ T(0, -fd / 2, .70)), cx(fw - .02, .018, .115, .006)[:3] + (E, m @ T(0, -fd + .016, .065)), cx(fw, .014, .11, .005)[:3] + (E, m @ T(0, -.012, fh - .012))]
    o += [torno([(0, 0), (.02, 0), (.017, .055), (0, .055)], 16)[:3] + (N, m @ T(s * .21, -fd / 2 + t * .22, 0)) for s in (-1, 1) for t in (-1, 1)] + [reto((-.21, -yy, zz), (.21, -yy, zz), .0025, 6)[:3] + (M['arame'], m) for zz in (.36,) for yy in np.linspace(.05, .46, 14)]
    for i in range(5):
        kx = -.18 + i * .09; q = m @ T(kx, -fd + .002, fh - .078, PI / 2 + .10); o += [torno([(0, .024), (.015, .024), (.0175, .020), (.019, .004), (.024, .002), (.024, 0), (0, 0)], 30)[:3] + (N, q), cx(.005, .032, .008, .002, 2)[:3] + (M['branco'], q @ T(0, 0, .022, rz=.0 if i != 3 else .2))]
        if i == 3: o.append(cx(.017, .062, .0012, .0004, 2)[:3] + (M['crepe'], q @ T(0, 0, .0315, 0, 0, .35)))
    bo = [(-.12, -.37, .034), (.12, -.37, .034), (-.12, -.15, .027), (.12, -.15, .027)]
    for i, (bx, by, r) in enumerate(bo):
        q = m @ T(bx, by, fh - .0085); o += [torno([(r + .042, .0002), (r + .040, .0022), (r + .012, -.001), (r + .008, 0)], 40)[:3] + (E, q), torno([(0, .002), (r, .002), (r + .003, .005), (r + .001, .013), (r - .006, .015), (0, .015)], 40)[:3] + (M['aluminio'], q), torno([(0, .0155), (r - .004, .0155), (r - .002, .018), (r - .004, .022), (r - .012, .024), (0, .0245)], 40)[:3] + (N, q)]
    for s in (-1, 1):
        for p in ([(s * .015, -.485, .012), (s * .015, -.485, .034), (s * .015, -.04, .034), (s * .015, -.04, .012)], [(s * .225, -.485, .012), (s * .225, -.485, .034), (s * .225, -.04, .034), (s * .225, -.04, .012)]): o.append(tubo(p, .0038, 8, 5)[:3] + (N, m @ T(0, 0, fh - .008)))
        for yy in (-.48, -.26, -.045): o.append(reto((s * .015, yy, .034), (s * .225, yy, .034), .0036)[:3] + (N, m @ T(0, 0, fh - .008)))
        for by in (-.37, -.15): o += [reto((s * .12 + a * .028, by + b * .028, .0345), (s * .12 + a * (.105 if a else .0), by + b * (.108 if b else 0), .0345), .0034)[:3] + (N, m @ T(0, 0, fh - .008)) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    fixo('fogao', o, 'cozinha', dens=1.25); q = [cx(fw - .012, .026, .50, .008)[:3] + (E, T(0, 0, 0)), cx(fw - .14, .006, .24, .010)[:3] + (M['preto_liso'], T(0, -.0135, .13)), tubo([(-.19, -.012, .455), (-.19, -.045, .455), (-.17, -.052, .455), (.17, -.052, .455), (.19, -.045, .455), (.19, -.012, .455)], .0085, 10)[:3] + (M['cromo'],)]; mexe('forno', q, 'cozinha', m @ T(0, -fd - .001, .19), 'forno', 85, 0, eixo='X')
    # botijão de capinha: crochê de barbante, nó na frente
    bx, by = .213, D - .232; o = [torno([(0, .03), (.12, .03), (.150, .045), (.175, .09), (.178, .13), (.178, .30), (.172, .345), (.140, .385), (.07, .405), (0, .408)], 48)[:3] + (M['bujao'],), torno([(.128, 0), (.132, 0), (.134, .05), (.130, .05)], 40)[:3] + (M['bujao'],)] + [tubo([(.115 * math.cos(a), .115 * math.sin(a), .385), (.118 * math.cos(a), .118 * math.sin(a), .45)], .007, 8)[:3] + (M['bujao'],) for a in (.8, 2.4, 3.9, 5.5)] + [anel(.118, .009, 48, 10, .455) + (M['bujao'],), torno([(0, .40), (.018, .40), (.018, .425), (.011, .43), (.011, .445), (0, .445)], 16)[:3] + (M['latao'],), cx(.05, .034, .03, .006)[:3] + (M['latao'], T(.0, 0, .445)), torno([(0, 0), (.026, 0), (.028, .005), (.024, .016), (0, .018)], 24)[:3] + (M['cinza'], T(.035, 0, .452)), tubo([(-.02, 0, .46), (-.09, .02, .49), (-.10, .12, .47), (-.02, .19, .50), (.14, .185, .56), (.27, .16, .60)], .0065, 10, 10)[:3] + (M['tampa_laranja'],)]
    fixo('botijao', [p[:4] + ((T(bx, by) @ p[4]) if len(p) > 4 else T(bx, by),) for p in o], 'cozinha'); n = 120; pf = curvo([(.134, .404), (.152, .394), (.181, .364), (.193, .315), (.196, .24), (.198, .14), (.202, .072)], 7); V = []; m_ = len(pf); u = np.arange(n) / n * TAU
    for i, (r, z) in enumerate(pf): t = i / (m_ - 1); V += [((r + .006 * t * np.sin(k * 20) + (.0022 * np.sin(k * 60 + i * PI))) * np.cos(k), (r + .006 * t * np.sin(k * 20) + .0022 * np.sin(k * 60 + i * PI)) * np.sin(k), z + (.011 * np.abs(np.sin(k * 10)) if i == m_ - 1 else 0)) for k in u]
    fc = lambda a, b: [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(a, b) for i in range(n)]; V = np.array(V); tr = []
    for a, b, mt in ((0, 9, 'barbante'), (9, 13, 'barbante2'), (13, 27, 'barbante'), (27, 31, 'barbante2'), (31, m_ - 1, 'barbante')): d = dupla((V, fc(a, b), np.zeros((len(V), 2))), .003); tr.append((d[0], d[1], None, M[mt], T(bx, by)))
    fixo('capinha', tr, 'panos')
def geladeira(M):
    K = M['geladeira']; m = FUN(2.93, 0, D - .03); w, d, h = .62, .60, 1.52; b = M['branco']; t = .035; o = [cx(t, d, h - .06, .012)[:3] + (K, m @ T(s * (w - t) / 2, -d / 2, .06)) for s in (-1, 1)] + [cx(w, d, t + .012, .018)[:3] + (K, m @ T(0, -d / 2, h - t - .012)), cx(w - .02, .02, h - .1, .004)[:3] + (K, m @ T(0, -.012, .07)), cx(w - .01, d - .01, .05, .006)[:3] + (K, m @ T(0, -d / 2, .06)), cx(w - .05, d - .06, .045, .006)[:3] + (b, m @ T(0, -d / 2 - .01, 1.055))]
    o += [cx(.004, d - .06, h - .16, .001, 2)[:3] + (b, m @ T(s * (w / 2 - t - .002), -d / 2 - .01, .11)) for s in (-1, 1)] + [cx(w - .075, .004, h - .16, .001, 2)[:3] + (b, m @ T(0, -.03, .11))]
    for z in (.36, .60, .83): o += [reto((-.27, -y, z), (.27, -y, z), .002, 6)[:3] + (M['arame'], m) for y in np.linspace(.06, .54, 17)] + [reto((x, -.05, z - .004), (x, -.55, z - .004), .003, 6)[:3] + (M['arame'], m) for x in (-.26, 0, .26)]
    o += [cx(.045, .045, .06, .006)[:3] + (M['ferro_preto'], m @ T(sx * .25, sy, 0)) for sx, sy in ((-1, -.55), (1, -.55), (1, -.06), (-1, -.06))] ; o += [reto((-.22, -.012 + .03, z), (.22, -.012 + .03, z), .003, 6)[:3] + (M['ferro_preto'], m @ T(0, -.012, 0)) for z in np.linspace(.4, 1.3, 12)]; fixo('geladeira', o, 'cozinha')
    def porta(ph, emb):
        q = [cx(w, .052, ph, .020, 5)[:3] + (K, T(w / 2, -.026, 0))]; bo = [(.02, 0, .02), (w - .02, 0, .02), (w - .02, 0, ph - .02), (.02, 0, ph - .02), (.02, 0, .02)]; q += [reto(a, b_, .0075)[:3] + (M['borracha'], T(0, .004, 0)) for a, b_ in zip(bo, bo[1:])]; q.append(cx(w - .08, .012, ph - .08, .004)[:3] + (M['branco'], T(w / 2, .003, .04)))
        z0, z1 = (.07, .27) if emb else (ph - .36, ph - .09); q += [tubo([(.045, -.05, z0), (.045, -.088, z0 + .02), (.045, -.092, (z0 + z1) / 2), (.045, -.088, z1 - .02), (.045, -.05, z1)], .009, 12, 6)[:3] + (M['cromo'],)] + [torno([(0, 0), (.015, 0), (.013, .006), (0, .008)], 20)[:3] + (M['cromo'], T(.045, -.051, z, PI / 2)) for z in (z0, z1)]
        return q
    p1 = porta(.40, 1); import cv2; from PIL import Image; al = np.asarray(Image.open(P_ + 'geada.png'))[..., 3]; hh, ww = al.shape; al = cv2.GaussianBlur(al, (0, 0), 1.); cs, hi = cv2.findContours((al > 128).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)      # emblema de metal, letra recortada
    from scipy.spatial import Delaunay; e = .13 / ww
    for i, c in enumerate(cs):
        if hi[0][i][3] >= 0 or len(c) < 30: continue
        ks = [c] + [cs[j] for j in range(len(cs)) if hi[0][j][3] == i and len(cs[j]) > 12]; P2 = np.concatenate([k[::4, 0].astype(float) for k in ks]); mk = np.zeros((hh, ww), np.uint8); cv2.drawContours(mk, [c], 0, 1, -1); [cv2.drawContours(mk, [k], 0, 0, -1) for k in ks[1:]]; t3 = Delaunay(P2).simplices; ce = P2[t3].mean(1).astype(int); t3 = t3[mk[ce[:, 1], ce[:, 0]] > 0]; v = np.c_[(P2[:, 0] - ww / 2) * e, 0 * P2[:, 0], -(P2[:, 1] - hh / 2) * e]; dd = dupla((v, [tuple(f) for f in t3], np.zeros((len(v), 2))), .0035); p1.append((dd[0], dd[1], None, M['cromo'], T(w - .12, -.0535, .30)))
    ab = lambda q: [p[:4] + (T(-w, 0, 0) @ (p[4] if len(p) > 4 else Matrix()),) for p in q]; mexe('geladeira_porta_cima', ab(p1), 'cozinha', m @ T(w / 2, -d - .0135, 1.115), 'porta', 90); mexe('geladeira_porta_baixo', ab(porta(1.03, 0)), 'cozinha', m @ T(w / 2, -d - .0135, .075), 'porta', 90)
def moveis(M):
    I = M['imbuia']; g = rnd(33); m = ESQ(SY, .068); w, d = SW, .78; o = []      # sofá de braço de madeira, herdado; um pé virou dois tocos
    for s in (-1, 1):
        x = s * (w / 2 - .035); a = curvo([(-.028, .42), (-.005, .545), (.10, .585), (.40, .575), (.70, .565), (.765, .545), (.77, .53)], 6); o.append(varre(np.c_[np.full(len(a), x), -a[:, 0], a[:, 1]], retred(.026, .075, .010, 4) if 0 else retred(.075, .026, .010, 4), None, True, (0, 0, 1))[:3] + (I, m))
        for yy, h, tl in ((-.70, .56, .02), (-.10, .565, -.03)): 
            if s == 1 and yy == -.70: h0 = .085
            else: h0 = 0
            p = np.array([(x, yy - tl, h0), (x, yy - tl * .6, .15), (x, yy, .35), (x, yy, h)]); o.append(varre(curvo(p, 5), retred(.045, .040, .010, 3), np.interp(np.linspace(0, 1, 16), [0, .3, 1], [.72, 1, 1]))[:3] + (I, m))
        o.append(ripa(.62, .06, .026, .006, 8, 40 + s)[:3] + (I, m @ T(x, -.40, .24, 0, 0, PI / 2)))
    o += [ripa(w - .07, .075, .024, .006, 12, 44)[:3] + (I, m @ T(0, -.715, .262, PI / 2)), ripa(w - .07, .06, .024, .006, 12, 45)[:3] + (I, m @ T(0, -.10, .25, PI / 2))] + [ripa(.60, .05, .016, .003, 6, 50 + i)[:3] + (M['sobra2'], m @ T(-.52 + i * .13, -.41, .29, .0, .03, PI / 2)) for i in range(9)]
    inc = .24; q = m @ T(0, -.105, .30, -inc)
    o += [ripa(w - .11, .06, .022, .007, 10, 61)[:3] + (I, q @ T(0, .0, .50, PI / 2)), ripa(w - .11, .045, .020, .005, 10, 62)[:3] + (I, q @ T(0, 0, .02, PI / 2))] + [ripa(.46, .042, .014, .004, 6, 70 + i)[:3] + (I, q @ T(-.50 + i * .125, .004, .26, PI / 2, PI / 2, 0)) for i in range(9)]
    for i, (a, b, c) in enumerate(((.11, .10, .045), (.095, .085, .038))): o.append(cx(a, b, c, .003)[:3] + (M['sobra' if i else 'pinus'], m @ T(w / 2 - .035, -.70, .0005 + i * .0455, 0, 0, .1 - i * .3)))
    fixo('sofa', o, 'sala'); VE = M['veludo']; Z = []
    for i, s in enumerate((-1, 1)):
        (v, f, u), b = almofadao(.555, .615, .165, 30, 4.2, 3 + i, .010); v = v.copy(); v[:, 2] -= .020 * np.exp(-((v[:, 0]) ** 2 + (v[:, 1] - .02) ** 2) / .035) * (v[:, 2] > 0); mm = m @ T(s * .290, -.428, .398, -.02); Z.append((v, f, u, VE, mm)); Z.append(tubo(b, .0055, 7, 1)[:3] + (M['vivo'], mm))
        (v, f, u), b = almofadao(.565, .46, .17, 28, 3.6, 8 + i, .014); mm = m @ T(s * .287, -.205, .712, PI / 2 - inc - .02, 0, 0); Z.append((v, f, u, VE, mm)); Z.append(tubo(b, .0055, 7, 1)[:3] + (M['vivo'], mm))
    fixo('assentos', Z[0:2] + Z[4:6], 'sala'); fixo('encostos', Z[2:4] + Z[6:8], 'sala')
    # rack e prateleira: sobra de três madeiras. A TV é maior que o rack
    m = DIR(1.72); o = []; o += [cx(1.12, .115, .020, .0025)[:3] + (M[k], m @ T(0, -.065 - i * .117, .44 + g.uniform(0, .001))) for i, k in enumerate(('sobra', 'sobra2', 'pinus'))] + [cx(1.03, .30, .015, .002)[:3] + (M['compensado'], m @ T(0, -.18, .17))]
    for s in (-1, 1): o += [cx(.045, .33, .032, .003)[:3] + (M['sobra2'], m @ T(s * .52, -.18, .408)), cx(.045, .045, .41, .004)[:3] + (M['pinus'], m @ T(s * .52, -.33, 0)), cx(.045, .045, .41, .004)[:3] + (M['pinus'], m @ T(s * .52, -.045, 0)), cx(.040, .24, .025, .003)[:3] + (M['sobra'], m @ T(s * .52, -.19, .145))]
    par = lambda p: [torno([(0, .0022), (.003, .002), (.0042, 0), (0, -.001)], 12)[:3] + (M['cromo'], p), cx(.0062, .001, .0005, .0002, 2)[:3] + (M['ferro_preto'], p @ T(0, 0, .0020, 0, 0, .6))]
    for s in (-1, 1):
        for i in range(3): o += par(m @ T(s * .52, -.065 - i * .117, .4602))
    fixo('rack', o, 'sala'); m = DIR(2.0, W, 1.66); o = [cx(.86, .13, .022, .0025)[:3] + (M['sobra2'], m @ T(-.21, -.068, 0)), cx(.415, .13, .022, .0025)[:3] + (M['pinus'], m @ T(.43, -.068, 0)), cx(1.275, .13, .022, .0025)[:3] + (M['sobra'], m @ T(0, -.200, 0))]
    for x in (-.46, .0, .46): o += [cx(.03, .245, .024, .003)[:3] + (M['pinus'], m @ T(x, -.128, -.0245)), cx(.03, .022, .17, .003)[:3] + (M['pinus'], m @ T(x, -.0115, -.195)), varre(np.array([(x, -.018, -.175), (x, -.115, -.098), (x, -.215, -.018)]), retred(.028, .018, .003, 2))[:3] + (M['pinus'], m)] + par(m @ T(x, -.0232, -.15, PI / 2)) + par(m @ T(x, -.0232, -.06, PI / 2)) + par(m @ T(x + .004, -.068, .0222)) + par(m @ T(x - .004, -.200, .0222))
    fixo('prateleira', o, 'sala', dens=1.3)
    m = DIR(1.72, W - .155, .4608); tw, th = .958, .556; o = [cx(tw, .018, th, .005)[:3] + (M['preto'], m @ T(0, 0, .065)), cx(tw * .72, .045, th * .62, .02)[:3] + (M['preto'], m @ T(0, .028, .085))] + [tubo([(s * .34 - .02, -.12, .005), (s * .35, -.05, .012), (s * .355, .0, .07)], .0065, 8)[:3] + (M['preto'], m) for s in (-1, 1)] + [tubo([(s * .34 - .02, .11, .005), (s * .35, .05, .012), (s * .355, .0, .07)], .0065, 8)[:3] + (M['preto'], m) for s in (-1, 1)] + [cx(.03, .006, .008, .002, 2)[:3] + (M['cinza'], m @ T(0, -.0095, .066))]; fixo('tv', o, 'sala')
    v, f, u = grade(1, 1, lambda s, t: ((s - .5) * (tw - .016), 0 * s - .0096, .078 + t * (th - .026))); fixo('aceso_tv', [(v, f, u, M['tv_acesa'], m)], None)
    # cabide: ripa com ganchos feitos de prego grosso
    m = FRE(1.60, 1.72); prg = lambda p: [reto((0, .004, 0), (0, -.030, .006), .0016, 7)[:3] + (M['ferro_preto'], p), torno([(0, 0), (.0038, 0), (.0036, .0012), (0, .0014)], 12)[:3] + (M['ferro_preto'], p @ T(0, -.030, .006, PI / 2))]; fixo('pregos', prg(DIR(.95, W, 1.725)) + prg(FRE(2.0, 1.42)), 'sala'); fixo('cabide', [ripa(.58, .07, .02, .004, 8, 90)[:3] + (M['sobra2'], m @ T(0, -.0112, 0, PI / 2))] + [tubo([(x, -.02, .004), (x, -.05, .0), (x, -.066, .012), (x, -.068, .034)], .0038, 8)[:3] + (M['ferro_preto'], m) for x in (-.235, 0, .235)], 'sala')
    # canaleta, interruptor, tomadas, fio da luz que ele puxou até em cima da mesa
    b = M['branco']; o = [cx(.02, .011, 1.42, .002)[:3] + (b, FRE(1.22, 1.16) @ T(0, -.0065, 0)), cx(.02, .011, 1.75, .002)[:3] + (b, ESQ(2.235, 0, .47) @ T(0, -.0065, 0)), cx(.02, .011, .53, .002)[:3] + (b, ESQ(2.235, 0, 2.05) @ T(0, -.0065, 0))][:2] + [cx(.02, .011, 1.62, .002)[:3] + (b, DIR(1.10, W, .32) @ T(0, -.0065, 0)), cx(.80, .011, .02, .002)[:3] + (b, DIR(1.50, W, .30) @ T(0, -.0065, 0))][1:]
    def espelho(p, tom=1):
        q = [cx(.075, .012, .118, .006)[:3] + (b, p @ T(0, -.0065, -.059))]
        if tom: q += [cx(.040, .004, .024, .008)[:3] + (b, p @ T(0, -.0138, -.012))] + [torno([(0, .0004), (.0027, .0004), (.003, 0), (0, 0)], 12)[:3] + (M['preto'], p @ T(x, -.0160, 0 + (.004 if x == 0 else 0), PI / 2)) for x in (-.0095, 0, .0095)]
        else: q.append(cx(.022, .010, .040, .003)[:3] + (b, p @ T(0, -.013, -.02, .12)))
        return q
    o += espelho(FRE(1.22, 1.10), 0) + espelho(ESQ(2.235, 0, .42)) + espelho(DIR(1.10, W, .30)) + espelho(FUN(2.50, 1.30)); rs = T(1.72, 2.30, H); gx, gy, gz = MX + .03, MY + .02, H; o += [torno([(0, -.001), (.045, -.001), (.046, -.006), (.030, -.022), (.022, -.052), (0, -.052)], 32)[:3] + (b, rs), tubo([(gx, gy, H + .004), (gx, gy, H - .025), (gx + .008, gy, H - .036), (gx + .012, gy, H - .026)], .0022, 8)[:3] + (M['ferro_preto'],)]
    t = np.linspace(0, 1, 26); A = np.array([1.72, 2.30, H - .05]); B = np.array([gx + .006, gy, H - .032]); fi = A + (B - A) * t[:, None]; fi[:, 2] -= .30 * 4 * t * (1 - t) * .8; fi = np.r_[fi, [[gx, gy, H - .06], [gx, gy, 2.0], [gx, gy, 1.905]]]; o.append(varre(np.r_[curvo(fi, 3)], circ(.0032, 8))[:3] + (M['preto'],)); fixo('eletrica', o, 'casa')
    # a luminária é um escorredor de macarrão: cada furo é furo
    r = .118; nl, nz = 7, 40; o = []; al = M['aluminio']; te = np.linspace(.36, 1.42, nl + 1)
    for j in range(nl):
        nn = max(10, int(round(TAU * r * math.sin((te[j] + te[j + 1]) / 2) / .0195))); V, F = [], []
        for i in range(nn):
            c0, c1 = i / nn * TAU, (i + 1) / nn * TAU; k = len(V); pt = lambda a, b: V.append((r * math.sin(b) * math.cos(a), r * math.sin(b) * math.sin(a), r * math.cos(b))); bd = [(s, 0) for s in (0, .33, .67)] + [(1, s) for s in (0, .33, .67)] + [(1 - s, 1) for s in (0, .33, .67)] + [(0, 1 - s) for s in (0, .33, .67)]; [pt(c0 + (c1 - c0) * a, te[j] + (te[j + 1] - te[j]) * b) for a, b in bd]; [pt(c0 + (c1 - c0) * (.5 + .23 * math.cos(q)), te[j] + (te[j + 1] - te[j]) * (.5 + .23 * math.sin(q))) for q in [-3 * PI / 4 + z * TAU / 12 for z in range(12)]]; F += [(k + z, k + (z + 1) % 12, k + 12 + (z + 1) % 12, k + 12 + z) for z in range(12)]
        d = dupla((np.array(V), F, np.zeros((len(V), 2))), .0011); o.append((d[0], d[1], None, al, T(gx, gy, 1.735)))
    o += [torno([(.0, .1185), (r * math.sin(.18), r * math.cos(.18)), (r * math.sin(.362), r * math.cos(.362)), (r * math.sin(.362) - .001, r * math.cos(.362) - .0015), (.0, .1168)], 48)[:3] + (al, T(gx, gy, 1.735)), torno([(r * math.sin(1.415), r * math.cos(1.415)), (r + .001, .004), (r + .006, .001), (r + .007, -.003), (r + .003, -.005), (r - .001, -.001), (r - .0015, .016)], 64)[:3] + (al, T(gx, gy, 1.735)), torno([(0, .05), (.017, .05), (.019, .045), (.019, .0), (.021, -.004), (0, -.004)], 24)[:3] + (M['preto'], T(gx, gy, 1.858))] + [tubo([(s * (r + .002), -.02, -.001), (s * (r + .028), -.014, .002), (s * (r + .028), .014, .002), (s * (r + .002), .02, -.001)], .0028, 8)[:3] + (al, T(gx, gy, 1.735)) for s in (-1, 1)]
    fixo('luminaria', o, 'sala', dens=1.6); fixo('aceso_bulbo', [torno(curvo([(.0135, .085), (.015, .07), (.026, .045), (.031, .022), (.026, .002), (.012, -.008), (0, -.010)], 4), 24)[:3] + (M['bulbo'], T(gx, gy, 1.774))], None); luz('mesa', (gx, gy, 1.785), 2700, 1000, raio=.009, mat='aceso_bulbo', nota='lâmpada comum de 60 W; a sombra dos furos do escorredor é o desenho no teto')
    m = FUN(1.70, 2.17); fixo('calha', [cx(.62, .045, .05, .006)[:3] + (b, m @ T(0, -.024, 0))] + [cx(.02, .05, .046, .004)[:3] + (b, m @ T(s * .305, -.05, -.030)) for s in (-1, 1)], 'casa'); fixo('aceso_tubo', [reto((-.295, -.055, -.012), (.295, -.055, -.012), .0085, 12)[:3] + (M['tubo_led'], m)], None); luz('pia', (1.70, D - .055, 2.143), 4000, 620, 'RectLight', tam=(.58, .03), dire=(0, -.45, -1), mat='aceso_tubo', nota='tubo de LED em cima da pia')
def ventilador(M):
    m = T(3.03, .66, 0, 0, 0, 2.55); b = M['azul']; c = M['branco']; o = [torno([(0, 0), (.165, 0), (.17, .006), (.165, .018), (.12, .03), (.045, .042), (.03, .06), (.022, .06), (0, .06)], 48)[:3] + (c, m), reto((0, 0, .055), (0, 0, .80), .011, 14)[:3] + (M['cromo'], m), torno([(0, 0), (.02, 0), (.022, .01), (.022, .10), (.018, .11), (0, .11)], 24)[:3] + (c, m @ T(0, 0, .60)), torno(curvo([(0, -.05), (.03, -.048), (.048, -.03), (.054, .02), (.050, .07), (.035, .105), (0, .115)], 4), 32)[:3] + (c, m @ T(0, .0, .86, -PI / 2 + PI)), cx(.05, .06, .05, .01)[:3] + (c, m @ T(0, .02, .79))]
    for i in range(3): o.append(cx(.02, .018, .012, .003, 2)[:3] + (b if i else M['vermelho'], m @ T((i - 1) * .026, -.115, .024, .25)))
    n = 64; gr = m @ T(0, -.085, .86, PI / 2); R = .205      # grade: arame por arame
    for f, s in ((lambda q: .052 - .052 * (q / R) ** 3.2, 1), (lambda q: -.050 + .050 * (q / R) ** 3.2, -1)):
        for i in range(n): a = i / n * TAU; q = np.linspace(.045, R, 9); o.append(varre(np.stack([q * math.cos(a), q * math.sin(a), f(q)], -1), circ(.0011, 5))[:3] + (c, gr))
        o += [anel(r_, .0013, 60, 5, float(f(r_))) + (c, gr) for r_ in (.10, .155)]
    o += [anel(R, .0045, 72, 8) + (c, gr), torno([(0, .056), (.040, .055), (.046, .050), (.044, .046), (0, .046)], 40)[:3] + (c, gr)]; v, f, u = torno([(0, .0572), (.036, .0565)], 40); v = np.asarray(v); o.append((v, f, np.stack([v[:, 0] / .076 + .5, v[:, 1] / .076 + .5], -1), M['i_ventania'], gr)); fixo('ventilador', o, 'sala')
    h = [torno([(0, .018), (.018, .016), (.024, .0), (.022, -.02), (0, -.02)], 24)[:3] + (b,)]
    for k in range(3): v, f, u = grade(14, 10, lambda s, t: (.02 + s * .155, (t - .5) * (.05 + .10 * np.sin(np.clip(s * 1.15, 0, 1) * PI * .8)) + .03 * s, (t - .5) * .045 * (1.1 - .4 * s))); d = dupla((v, f, u), .0018); h.append((d[0], d[1], None, b, T(rz=k * TAU / 3)))
    mexe('helice', h, 'sala', gr, 'ventilador', 360)
def fora(M):      # provisório: o que se vê pela janela até o quintal e a rua existirem
    fixo('fora_muro', [grade(1, 1, lambda s, t: (-1 + s * 6, 7.2 + 0 * s, t * 2.3))[:2] + (None, M['rejunte'])], None); fixo('fora_rua', [grade(1, 1, lambda s, t: (-1 + s * 6, -5 + 0 * s, t * 2.8))[:2] + (None, M['rejunte'])], None)
def noite(M):      # o poste da rua atravessa a cortina; o quintal devolve um frio pela basculante
    luz('poste_da_rua', (2.9, -2.3, 3.1), 3000, 9000, raio=.08, nota='poste da rua de dentro: é ele que desenha a grade na cortina. Vira luz da rua na etapa 4'); luz('quintal', (1.7, D + 1.4, 2.3), 6500, 160, raio=.12, nota='claridade do quintal, provisória')
def tudo(M):
    noite(M); luz('tv', (W - .19, 1.72, .81), 6500, 200, 'RectLight', tam=(.93, .53), dire=(-1, 0, 0), v='a', mat='aceso_tv', nota='o clarão do jogo; oscile uns 15% devagar'); luz('meio', (1.72, 2.30, H - .088), 2700, 300, raio=.02, v='d', mat='aceso_lampada_nova', nota='o bocal do meio estava vazio; a lâmpada é nova'); casca(M); p = janelas(M); portas(M); cozinha(M, p); geladeira(M); moveis(M); ventilador(M); fora(M)
