# A casinha térrea vira sobrado: o que foi modelado e assado na planta antiga (medidas.py) anda inteiro para o lugar novo, e aqui nascem a casca, a escada e o que é dela.
from fixas import *; import sobrado_med as S_; from sobrado_med import *
R9, R18 = -PI / 2, PI
G = {'tv': T(3.40, 3.57, 0, 0, 0, PI), 'sofa': T(2.585, 3.39, 0, 0, 0, PI), 'braco': T(2.585, 4.62, 0, 0, 0, PI), 'mesa': T(0, .35), 'pia': T(.24, 3.25), 'janela': T(.45, 3.25), 'fogao': T(-1.35, 7.70, 0, 0, 0, R9), 'gel': T(-1.35, 9.19, 0, 0, 0, R9),
     'vento': T(1.74, .285) @ T(rz=math.radians(-93)) @ T(-3.055, -.67), 'cama': T(6.05, 4.75, Z2, 0, 0, PI), 'jan_q': T(6.45, 4.75, Z2, 0, 0, PI), 'arara': T(4.90, -3.66, Z2, 0, 0, PI / 2), 'ferr': T(.0, .0)}
QUEM = {'tv': 'rack prateleira tv aceso_tv casinha_pronta santa vela capacete carne_da_tv caixinha_do_sinal', 'sofa': 'sofa assentos encostos manta chinelo_dele chinelo_dela', 'braco': 'controle celular carregador_emendado',
        'mesa': 'luminaria aceso_bulbo mesa cadeira_1 cadeira_2 casinha_em_obra jornal palito telha cola estilete regua lata_de_fosforo caneca_dele caneca_dela pao prato_do_pao jaqueta_dela',
        'pia': 'azulejo pia arame_da_pia cortininha_pia cortininha_pia_barra torneira escorredor prato copo porta_talher garfo colher detergente esponja filtro_de_barro cafe tapete_da_pia', 'janela': 'basculante vidro_basculante calha aceso_tubo planta_na_lata planta_no_vaso',
        'fogao': 'fogao forno botijao capinha panela frigideira chaleira pano_de_prato pano_de_prato_barra', 'gel': 'geladeira geladeira_porta_cima geladeira_porta_baixo pinguim conta_de_luz lista desenho ima_fruta garrafa_dagua margarina', 'vento': 'ventilador helice',
        'jan_q': 'quarto_janela_frente quarto_vidro_frente quarto_cortina quarto_cortina_2 quarto_cortina_barra quarto_cortina_2_barra quarto_varao', 'cama': 'flamula flamula_haste colchao lencol_dele lencol_novo cobertor travesseiro cama_de_sobra abajur aceso_abajur tenis_dela caderno_dele aceso_lampada_quarto',
        'arara': 'arara caixote_criado camiseta_cinza camiseta_branca camisa_do_trampo blusa_dela vestido_dela caixa_de_papelao roupa_dobrada_dele roupa_dobrada_dela botas_dele'}
ONDE = {n: g for g, q in QUEM.items() for n in q.split()}
SAI = 'parede quarto_parede chao quarto_chao rodape quarto_rodape batentes quarto_batentes eletrica quarto_eletrica fora_muro fora_banheiro'.split()
def anda(M):
    for k in SAI: FIXO.pop(k, None)
    MEXE.pop('porta_banheiro', None); MEXE.pop('porta_quarto', None)
    for k, q in {**FIXO, **MEXE}.items():
        if k in ONDE: q['M'] = G[ONDE[k]] @ q['M']
    def g_(k, v, m):
        x, y = m.translation[:2]
        if k == 'cabide_de_arame': return 'arara' if x > 3.5 else None
        if k == 'aceso_lampada_nova': return 'cama' if x > 3.5 else None
        if k == 'lata_de_pincel': return 'tv' if v == 'd' else 'mesa'
        if k == 'garrafa_termica': return 'mesa' if v == 'd' else 'pia'
        return ONDE.get(k)
    for k, q in SOLTO.items(): q['un'] = [(v, (G[g_(k, v, m)] @ m) if g_(k, v, m) else m) for v, m in q['un']]
    for k in ('abajur', 'aceso_abajur'): SOLTO[k]['un'] = [(v, T(-1.255) @ m) for v, m in SOLTO[k]['un']]
    for k in ('aceso_lampada_quarto', 'aceso_lampada_nova'): SOLTO[k]['un'] = [(v, T(0, 0, H2 - H) @ m if m.translation[2] > 3 else m) for v, m in SOLTO[k]['un']]
    for k in ('quarto_janela_frente', 'quarto_vidro_frente'): FIXO.pop(k)      # a janela da rua, em cima, vem da Obra
    for k in [k for k in FIXO if k.startswith('quarto_cortina') and '_2' not in k]: pass
    for k, dx in (('quarto_cortina', .0), ('quarto_cortina_barra', .0), ('quarto_cortina_2', .52), ('quarto_cortina_2_barra', .52), ('quarto_varao', .0)): FIXO[k]['M'] = T(dx) @ FIXO[k]['M']
    FIXO['quarto_varao_2'] = dict(FIXO['quarto_varao'], M=T(.56) @ FIXO['quarto_varao']['M'], copia='F_varao')
    q = SOLTO['caixa_de_ferramenta']; q['un'] = [('ad', T(3.10, 4.52, .001, 0, 0, PI + .06))]
    LG = {'tv': 'tv', 'mesa': 'mesa', 'pia': 'janela', 'casinha': 'tv', 'abajur': 'cama', 'quarto_quente': 'cama', 'quarto': 'cama'}
    for l in LUZ:
        g = LG.get(l['nome']); 
        if g: l['p'] = list(G[g] @ Vector(l['p'])); l['dire'] = l['dire'] and tuple(G[g].to_3x3() @ Vector(l['dire']))
        if l['nome'] == 'pia': l['lm'] = 1300
        if l['nome'] == 'quarto_quente': l['lm'] = 380
        if l['nome'] in ('quarto', 'quarto_quente'): l['p'][2] += H2 - H
        if l['nome'] == 'abajur': l['p'][0] -= 1.255
        if l['nome'] == 'quintal': l['p'] = [1.7, 9.9, 2.9]
        if l['nome'] == 'quintal_quarto': l['p'] = [1.2, -2.2, 5.0]; l['nome'] = 'poste_no_quarto'; l['nota'] = 'o mesmo poste, visto de cima'
    for e_ in ESCONDE:
        if e_['comodo'] == 'sala': e_['pos'] = list(G['mesa'] @ Vector(e_['pos']))
        if e_['comodo'] == 'quarto': e_['pos'] = list(G['arara'] @ Vector(e_['pos'])); e_['comodo'] = 'quarto da frente'
    esconde('cozinha', 'debaixo da saia de crochê do botijão, encostada no aro do fundo', tuple(G['fogao'] @ Vector((.213, 4.40, .05))), 'levantar a barra da capinha pela frente', 'ninguém tira a roupa do botijão')
cl = lambda f, lo=None, hi=None: (lambda a, z, d: f(np.clip(a, lo, hi), z, d))      # canto vivo: a parede não passa da quina
def casca2(M):
    P, Q, B, F_, Te = M['parede'], M['parede_q'], M['parede_b'], M['parede_f'], M['teto']; ps = []; A = ps.append
    A(muro(lambda a, z, d: (d, a, z), FUNDO, H, [], P, 1)); A(muro(lambda a, z, d: (W - d, a, z), FUNDO, H, [], P, 2)); fF = lambda a, z, d: (a, d, z); fS = lambda a, z, d: (a, YS - d, z); fT = lambda a, z, d: (a, FUNDO - d, z)
    A(muro(fF, W, H, [(PF[0], PF[1], 0, PF[2]), JF], P, 4)); A(muro(fS, W, H, [(VC[0], VC[1], 0, VC[2])], P, 3)); A(muro(lambda a, z, d: (a, YC + d, z), W, H, [(VC[0], VC[1], 0, VC[2])], P, 5)); PF_ = M['parede_fundo']; fixo('parede_fundo', [muro(fT, W, H, [(PZ[0], PZ[1], 0, PZ[2]), JZ], PF_, 6)] + vao(fT, JZ, .15, PF_), 'parede_fundo', vira=False)
    ps += vao(fF, JF, .15, P) + vao(fS, (VC[0], VC[1], -.02, VC[2]), .15, P); fu = (ES['x0'], W + .05, YL - CH, YE)
    A(muro(lambda a, z, d: (a, z, H - d), W, YS, [fu], Te, 7)); A(muro(lambda a, z, d: (a, YC + z, H - d), W, FUNDO - YC, [], Te, 8)); fixo('parede', ps, 'parede', vira=False)
    up = T(0, 0, Z2); ps = []; al = H2; A = lambda q: ps.append((*q, up))
    # quarto da frente, com o nicho da arara
    A(muro(lambda a, z, d: (d, a, z), YQ, al, [], Q, 11)); f = lambda a, z, d: (a, d, z); A(muro(f, W, al, [JQ1], Q, 12)); [A(v) for v in vao(f, JQ1, .15, Q)]; A(muro(cl(lambda a, z, d: (W - d, a, z), None, YN), YN + .03, al, [], Q, 13)); A(muro(cl(lambda a, z, d: (XQ + a, YN - d, z), 0), W - XQ, al, [], Q, 14)); A(muro(cl(lambda a, z, d: (XQ - d, YN + a, z), 0), YQ - YN, al, [], Q, 15))
    A(muro(lambda a, z, d: (a, YQ - d, z), XQ, al, [(PQ1[0], PQ1[1], 0, PQ1[2])], Q, 16)); A(muro(lambda a, z, d: (a, z, al - d), W, YQ, [(XQ, W + .05, YN, YQ + .05)], Te, 17))
    # escada e corredor
    A(muro(lambda a, z, d: (W - d, YL + a, z - .12), YB1 - YL, al + .12, [], Q, 18)); A(muro(cl(lambda a, z, d: (ES['x0'] + a, YL + d, z - .12 + CH), None, .814), .80, al + .12 - CH, [], Q, 19)); A(muro(cl(lambda a, z, d: (ES['x0'] + d, YL + a, z - .12), None, YB0 - YL), YB0 - YL, al + .12, [], Q, 20))
    A(muro(cl(lambda a, z, d: (XC + a, YB0 + d, z), None, ES['x0'] - XC), ES['x0'] - XC, al, [(PQ1[0] - XC, PQ1[1] - XC, 0, PQ1[2])], Q, 21)); A(muro(lambda a, z, d: (XC + d, YB0 + a, z), YB1 - YB0, al, [(PBN[0] - YB0, PBN[1] - YB0, 0, PBN[2])], Q, 22)); A(muro(lambda a, z, d: (XC + a, YB1 - d, z), W - XC, al, [(PQ2[0] - XC, PQ2[1] - XC, 0, PQ2[2])], Q, 23)); A(muro(lambda a, z, d: (XC + a, YL + z, al - d), W - XC, YB1 - YL, [(-1, ES['x0'] - XC, -1, YB0 - YL)], Te, 24))
    x0 = ES['x0']; ps.append((*grade(16, 4, lambda s, t: (x0 + .001 + 0 * s, YB0 + (YE - YB0) * s, Z2 - .12 + .12 * t))[:2], None, Q)); ps.append((*grade(16, 3, lambda s, t: (x0 + .80 * s, YL - CH * (1 - t), H + CH * t))[:2], None, Q)); ps.append((np.array([(x0, YL - CH, H), (x0, YL, H), (x0, YL, H + CH)]), [(0, 1, 2)], None, Q))
    # quarto dos fundos
    d2 = FUNDO - YF; A(muro(lambda a, z, d: (d, YF + a, z), d2, al, [], F_, 25)); A(muro(lambda a, z, d: (W - d, YF + a, z), d2, al, [], F_, 26)); f = lambda a, z, d: (a, FUNDO - d, z); A(muro(f, W, al, [JQ2], F_, 27)); [A(v) for v in vao(f, JQ2, .15, F_)]; A(muro(lambda a, z, d: (a, YF + d, z), W, al, [(PQ2[0], PQ2[1], 0, PQ2[2])], F_, 28)); A(muro(lambda a, z, d: (a, YF + z, al - d), W, d2, [], Te, 29))
    # banheiro
    b2 = YB1 - YB0; A(muro(lambda a, z, d: (d, YB0 + a, z), b2, al, [], B, 30)); A(muro(lambda a, z, d: (XB - d, YB0 + a, z), b2, al, [(PBN[0] - YB0, PBN[1] - YB0, 0, PBN[2])], B, 31)); A(muro(lambda a, z, d: (a, YB0 + d, z), XB, al, [], B, 32)); A(muro(lambda a, z, d: (a, YB1 - d, z), XB, al, [], B, 33)); c_ = (CL[0], CL[1], CL[2] - YB0, CL[3] - YB0); f = lambda a, z, d: (a, YB0 + z, al - d); A(muro(f, XB, b2, [c_], Te, 34)); [A(v) for v in vao(f, c_, .34, B)]; fixo('cima_parede', ps, 'cima', vira=False)
    g = rnd(3); L = .338; j = .005; perfil = [(0, -.006), (0, -.0016), (.0006, -.0005), (.0018, 0)]
    def piso(cx0, cx1, cy0, cy1, ox, oy, z=0, outro=()):
        o = []
        for a in range(-1, int((cx1 - cx0) / L) + 2):
            for b in range(-1, int((cy1 - cy0) / L) + 2):
                xa, xb, ya, yb = max(cx0, cx0 + ox + a * L + j / 2), min(cx1, cx0 + ox + (a + 1) * L - j / 2), max(cy0, cy0 + oy + b * L + j / 2), min(cy1, cy0 + oy + (b + 1) * L - j / 2)
                if xb - xa < .012 or yb - ya < .012: continue
                w, d = xb - xa, yb - ya; V, k = [], None
                for i, zz in perfil: s = retred(w - 2 * i, d - 2 * i, max(.003 - i, .0006), 2); k = len(s); V += [(u, v, zz) for u, v in s]
                F = [(m * k + n, m * k + (n + 1) % k, (m + 1) * k + (n + 1) % k, (m + 1) * k + n) for m in range(3) for n in range(k)] + [tuple(range(3 * k, 4 * k))]; c = np.array(lin('c4a278')[:3]) * g.uniform(.93, 1.05); (a, b) in outro and (c := np.array(lin('8d9a86')[:3])); o.append((V, F, None, M['ceramica'], T((xa + xb) / 2, (ya + yb) / 2, z + g.uniform(-.0007, .0005), g.normal(0, .0012), g.normal(0, .0012), g.normal(0, .0015)), c))
        return o + [(np.array([(cx0 - .02, cy0 - .02, 0), (cx1 + (.02 if cx1 != ES['x0'] else 0), cy0 - .02, 0), (cx1 + (.02 if cx1 != ES['x0'] else 0), cy1 + .02, 0), (cx0 - .02, cy1 + .02, 0)]), [(0, 1, 2, 3)], None, M['rejunte'], T(0, 0, z - .0024))]
    fixo('chao', piso(0, W, 0, YS, -.10, -.06, 0, {(5, 5), (6, 9)}) + piso(VC[0], VC[1], YS + .002, YC - .002, 0, -.05) + piso(0, W, YC, FUNDO, -.21, -.12, 0, {(3, 2), (7, 6)}), 'chao'); u = Z2
    fixo('cima_chao', piso(0, XQ, 0, YQ, -.05, -.02, u) + piso(XQ + .002, W, 0, YN, -.05, -.02, u) + piso(PQ1[0], PQ1[1], YQ + .002, YB0 - .002, 0, 0, u) + piso(XC, ES['x0'], YB0, YB1, -.1, -.1, u) + piso(ES['x0'] + .002, W, YE, YB1, -.02, 0, u) + piso(PQ2[0], PQ2[1], YB1 + .002, YF - .002, 0, 0, u) + piso(0, W, YF, FUNDO, -.12, -.2, u) + piso(XB + .002, XC - .002, PBN[0], PBN[1], 0, 0, u), 'chao', reusa='chao')
    rd = []
    def rod(a, b, f):
        x = a
        while x < b - .02: l = min(L, b - x); v, fc, _ = cx(l - .004, .008, .072, .002, 2); rd.append((v, fc, None, M['ceramica'], f(x + l / 2) @ T(0, -.0045, 0, g.normal(0, .004)), np.array(lin('c08f5c')[:3]) * g.uniform(.9, 1.04))); x += l
    rod(0, YS, lambda s: ESQ(s)); rod(YC, FUNDO, lambda s: ESQ(s)); rod(0, ES['y0'] - .01, lambda s: DIR(s)); rod(2.50, YS, lambda s: DIR(s)); rod(YC, FUNDO, lambda s: DIR(s)); rod(0, PF[0] - .02, lambda s: FRE(s)); rod(PF[1] + .02, W, lambda s: FRE(s)); rod(0, VC[0], lambda s: FUN(s, 0, YS)); rod(VC[1], W, lambda s: FUN(s, 0, YS)); rod(0, VC[0], lambda s: FRE(s, 0, YC)); rod(VC[1], W, lambda s: FRE(s, 0, YC)); rod(0, PZ[0] - .02, lambda s: FUN(s, 0, FUNDO)); rod(PZ[1] + .02, W, lambda s: FUN(s, 0, FUNDO)); fixo('rodape', rd, 'chao'); rd = []; k = .068
    rod(0, YQ, lambda s: ESQ(s, 0, u)); rod(0, W, lambda s: FRE(s, u)); rod(0, YN, lambda s: DIR(s, W, u)); rod(XQ, W, lambda s: FUN(s, u, YN)); rod(YN, YQ, lambda s: DIR(s, XQ, u)); rod(0, PQ1[0] - k, lambda s: FUN(s, u, YQ)); rod(PQ1[1] + k, XQ, lambda s: FUN(s, u, YQ)); rod(YB0, PBN[0] - k, lambda s: ESQ(s, XC, u)); rod(PBN[1] + k, YB1, lambda s: ESQ(s, XC, u)); rod(YE, YB1, lambda s: DIR(s, W, u)); rod(XC, PQ2[0] - k, lambda s: FUN(s, u, YB1)); rod(PQ2[1] + k, W, lambda s: FUN(s, u, YB1)); rod(PQ1[1] + k, ES['x0'], lambda s: FRE(s, u, YB0))
    rod(YF, FUNDO, lambda s: ESQ(s, 0, u)); rod(YF, FUNDO, lambda s: DIR(s, W, u)); rod(0, W, lambda s: FUN(s, u, FUNDO)); rod(0, PQ2[0] - k, lambda s: FRE(s, u, YF)); rod(PQ2[1] + k, W, lambda s: FRE(s, u, YF)); fixo('cima_rodape', rd, 'chao', reusa='rodape')
def batente(M, q, ei, p0, p1, z=0):      # caixilho de madeira de uma porta de dentro; ei 'x': vão corre em x, parede de y=p0 a y=p1
    a0, a1, h = q; w, c = a1 - a0, (a0 + a1) / 2; pm, e = (p0 + p1) / 2, p1 - p0; B = M['porta']; r = T(c, pm, z) if ei == 'x' else T(pm, c, z, 0, 0, PI / 2); o = [cx(.03, e - .005, h, .004)[:3] + (B, r @ T(s * (w / 2 - .015), 0, 0)) for s in (-1, 1)] + [cx(w - .058, e - .007, .03, .004)[:3] + (B, r @ T(0, 0, h - .03))]
    for s in (-1, 1): o += [cx(.058, .014, h - .003, .004)[:3] + (B, r @ T(t * (w / 2 + .028), s * (e / 2 + .007), 0)) for t in (-1, 1)] + [cx(w + .114, .014, .058, .004)[:3] + (B, r @ T(0, s * (e / 2 + .007), h - .002))]
    return o
def portas2(M):
    o = []; K = M['ferro_porta']
    for q, y in ((PF, -.075), (PZ, FUNDO + .075)): c = (q[0] + q[1]) / 2; w = q[1] - q[0]; o += [cx(.036, .15, q[2] + .006, .004)[:3] + (K, T(x + s * .004, y, 0)) for x, s in ((q[0] + .014, -1), (q[1] - .014, 1))] + [cx(w - .054, .148, .036, .004)[:3] + (K, T(c, y, q[2] - .03)), cx(w - .06, .15, .02, .006)[:3] + (M['rejunte_claro'], T(c, y, -.014))]
    fixo('batentes', o, 'casa'); fixo('cima_batentes', batente(M, PQ1, 'x', YQ, YB0, Z2) + batente(M, PQ2, 'x', YB1, YF, Z2) + batente(M, PBN, 'y', XB, XC, Z2), 'casa', dens=.7)
    def folha_(lw, lado):      # porta lisa de madeira pintada; lado: para onde sobra a dobradiça
        q = [cx(lw, .034, 2.058, .003)[:3] + (M['porta'], T(lw / 2, 0, .008))]
        for s in (-1, 1): q += [cx(.042, .005, .17, .002)[:3] + (M['cromo'], T(lw - .055, s * .0195, .94)), tubo([(lw - .055, s * .02, 1.04), (lw - .055, s * .058, 1.04), (lw - .075, s * .064, 1.04), (lw - .17, s * .062, 1.037)], .008, 10)[:3] + (M['cromo'],)]
        q += [reto((-.001, lado * .021, z), (-.001, lado * .021, z + .08), .004)[:3] + (M['latao'],) for z in (.2, 1.0, 1.8)]; return [(*p[:4], T(0, -lado * .021, 0) @ (p[4] if len(p) > 4 else Matrix())) for p in q]      # gira no pino
    mexe('porta_quarto', folha_(.694, -1), 'casa', T(PQ1[0] + .033, YQ - .003, Z2), 'porta', -106, -78); copia_porta('porta_fundos', 'porta_quarto', T(PQ2[1] - .033, YF + .003, Z2, 0, 0, PI), -90, 0); mexe('porta_banheiro', folha_(.594, -1), 'casa', T(XC + .017, PBN[0] + .033, Z2, 0, 0, PI / 2), 'porta', -168, 0, dens=.6)
    q = MEXE['porta_quintal']; q.update(M=T(PZ[1] - .031, FUNDO + .035, 0, 0, 0, PI), abre=88, aberta=0)
def espelho_(M, p, tom=1):
    b = M['branco']; q = [cx(.075, .012, .118, .006)[:3] + (b, p @ T(0, -.0065, -.059))]
    if tom: q += [cx(.040, .004, .024, .008)[:3] + (b, p @ T(0, -.0138, -.012))] + [torno([(0, .0004), (.0027, .0004), (.003, 0), (0, 0)], 12)[:3] + (M['preto'], p @ T(x, -.0160, (.004 if x == 0 else 0), PI / 2)) for x in (-.0095, 0, .0095)]
    else: q.append(cx(.022, .010, .040, .003)[:3] + (b, p @ T(0, -.013, -.02, .12)))
    return q
def eletrica2(M):
    b = M['branco']; ro = lambda x, y, z: torno([(0, -.001), (.045, -.001), (.046, -.006), (.030, -.022), (.022, -.052), (0, -.052)], 32)[:3] + (b, T(x, y, z)); du = lambda p, h: cx(.02, .011, h, .002)[:3] + (b, p @ T(0, -.0065, 0)); xs = ES['x0']
    o = [du(FRE(1.22, 1.16), 1.42), du(ESQ(2.47, 0, .32), 2.26), cx(.62, .011, .02, .002)[:3] + (b, ESQ(2.17, 0, .30) @ T(0, -.0065, 0))] + espelho_(M, FRE(1.22, 1.10), 0) + espelho_(M, ESQ(2.47, 0, .30)) + espelho_(M, DIR(2.385, xs, .42)) + espelho_(M, FRE(1.32, 1.12, YC), 0) + [du(FRE(1.32, 1.18, YC), 1.40)] + espelho_(M, FUN(1.27, 1.45, FUNDO)) + espelho_(M, DIR(5.80, W, 1.20)) + [du(DIR(5.80, W, 1.26), 1.32)]
    gx, gy = MX + .03, MY + .02 + .35; o += [ro(1.72, 2.30, H), tubo([(gx, gy, H + .004), (gx, gy, H - .025), (gx + .008, gy, H - .036), (gx + .012, gy, H - .026)], .0022, 8)[:3] + (M['ferro_preto'],)]; t = np.linspace(0, 1, 26); a = np.array([1.72, 2.30, H - .05]); e = np.array([gx + .006, gy, H - .032]); fi = a + (e - a) * t[:, None]; fi[:, 2] -= .30 * 4 * t * (1 - t) * .8; fi = np.r_[fi, [[gx, gy, H - .06], [gx, gy, 2.0], [gx, gy, 1.905]]]; o.append(varre(curvo(fi, 3), circ(.0032, 8))[:3] + (M['preto'],)); fixo('eletrica', o, 'casa')
    zt = Z2 + H2; o = [ro(1.33, 1.70, zt), ro(2.30, 4.40, zt), ro(1.70, 6.55, zt), ro(.72, 4.75, zt)] + espelho_(M, DIR(3.10, XQ, Z2 + 1.10), 0) + [du(DIR(3.10, XQ, Z2 + 1.16), 1.34)] + espelho_(M, ESQ(2.20, 0, Z2 + .32)) + espelho_(M, FUN(1.90, Z2 + 1.10, YB1), 0) + espelho_(M, FRE(2.16, Z2 + 1.10, YF), 0) + [du(FRE(2.16, Z2 + 1.16, YF), 1.34)] + espelho_(M, ESQ(6.9, 0, Z2 + .32)); fixo('cima_eletrica', o, 'casa', dens=.7)
    q = SOLTO['aceso_lampada_nova']['un']; q.append(('d', T(2.30, 4.40, zt - .046))); SOLTO['aceso_lampada_quarto']['un'].append(('a', T(2.30, 4.40, zt - .046))); luz('corredor', (2.30, 4.40, zt - .088), 6500, 260, raio=.02, v='a', mat='aceso_lampada_quarto', nota='desce pela escada: a sala recebe um pedaço frio'); luz('corredor_quente', (2.30, 4.40, zt - .088), 2700, 230, raio=.02, v='d', mat='aceso_lampada_nova', nota='desce pela escada')
def escada(M):
    x0, x1, y0, n, e, p = [ES[k] for k in ('x0', 'x1', 'y0', 'n', 'e', 'p')]; w = x1 - x0; c = (x0 + x1) / 2; o = []; g = rnd(71); f = e / p; sob = .10 / math.cos(math.atan(f)); V_, Cm, P = M['vermelhao'], M['cimento_pintado'], M['parede']
    for i in range(1, n):      # piso de cimento queimado vermelho, boleado pela mão, com bocel de 15 mm
        y = y0 + (i - 1) * p; s = np.array([(-.016, -.030), (-.019, -.012), (-.014, -.003), (-.006, 0), (p + .002, 0), (p + .002, -.030)]); nx = 24; X = np.linspace(x0 - .006, x1, nx + 1); gs = lambda x, yy: -.0045 * math.exp(-((x - c + .02) / .17) ** 2) * math.exp(-((yy - .03) / .06) ** 2)      # gasto no meio da beira
        prof = np.concatenate([s[:4], [(u, 0) for u in np.linspace(.015, p, 12)]]); V = []; k = len(prof)
        for x in X: V += [(x, y + u + .0012 * math.sin(x * 9 + i), i * e + v + gs(x, u) * (1 if v > -.02 else 0)) for u, v in prof]
        F = [(a * k + b, a * k + b + 1, (a + 1) * k + b + 1, (a + 1) * k + b) for a in range(nx) for b in range(k - 1)]; F.append(tuple(range(k)) + (k * (nx + 1) + 0,)); V.append((x0 - .006, y + p, i * e - .030)); V += [(x1, y - .016, i * e - .030), (x0 - .006, y - .016, i * e - .030)]; F.append((k * (nx + 1) + 1, nx * k, 0)); V = np.array(V); V[:, :] -= (c, y, i * e); o.append((V, F, None, V_, T(c, y, i * e), np.full(3, g.uniform(.93, 1.05))))
    for i in range(1, n + 1):      # espelho: nos cinco primeiros, sobra do ladrilho da pia
        y = y0 + (i - 1) * p; z = (i - 1) * e; o.append((*grade(16, 4, lambda s, t: (-w / 2 + w * s, .0008 * np.sin(s * 14 + i), e * t - (.012 if i <= n - 1 else 0) * t))[:2], None, Cm, T(c, y, z)))
        if i <= 5:
            for a in range(5): v, fc, _ = cx(.1495, .1495, .007, .0022, 3); k = (0, 2, 3, 0, 2)[(a + 2 * i) % 5] if (i, a) != (3, 1) else 1; u = np.stack([(k + .5 + np.asarray(v)[:, 0] / .1495 * .97) / 4, .5 + np.asarray(v)[:, 1] / .1495 * .97], -1); o.append((v, fc, u, M['azulejo'], T(c + (a - 2) * .1525, y - .0035, z + .0055 + .0745, PI / 2 + g.normal(0, .003), g.normal(0, .003), 0)))
    perf = []      # lado de fora: dente por dente até a barriga da laje
    for i in range(1, n): y = y0 + (i - 1) * p; perf += [(y, (i - 1) * e - .0 if i > 1 else 0), (y, i * e - .029)]
    yf = y0 + (n - 1) * p; zb = lambda y: (y - y0) * f - sob; ya = 2.50; lado = []
    for i in range(1, n):
        a, b = y0 + (i - 1) * p, y0 + i * p; cor = [a, *([ya] if a < ya < b else []), b]
        for q0, q1 in zip(cor, cor[1:]):
            t = i * e - .012; b0, b1 = (0, 0) if q1 <= ya + 1e-6 else (zb(q0), zb(q1)); lado.append((*grade(5, 12, lambda s, h: (x0 + .0012 * np.sin((q0 + (q1 - q0) * s) * 5 + h * 3) * 0, q0 + (q1 - q0) * s, (b0 + (b1 - b0) * s) * (1 - h) + t * h))[:2], None, P))
    lado.append((*grade(16, 16, lambda s, h: (x0 + w * s, ya + 0 * s, max(zb(ya), 0) * h))[:2], None, P)); lado.append((*grade(16, 50, lambda s, h: (x0 + w * s, ya + (yf - ya) * h, zb(ya + (yf - ya) * h)))[:2], None, P)); vb = .14
    lado += [(*grade(16, 4, lambda s, h: (x0 + w * s, yf + vb, zb(yf) + (H + .004 - zb(yf)) * h))[:2], None, P), (*grade(16, 4, lambda s, h: (x0 + w * s, yf + vb * h, zb(yf) + 0 * s))[:2], None, P), (*grade(4, 6, lambda s, h: (x0 + 0 * s, yf + vb * s, zb(yf) + (H + .004 - zb(yf)) * h))[:2], None, P)]; lado.append((*grade(12, 4, lambda s, h: (x0 + 0 * s, yf - .23 * (1 - s), H + .0 + .12 * h))[:2], None, P) if 0 else lado.pop())
    fixo('escada', o, 'escada', vira=False); fixo('escada_lado', lado, 'escada', vira=False)
    # corrimão de cano galvanizado pintado, soldado nos cotovelos
    K = M['cano_verde']; xr, rr = x0 + .050, .0172; hz = lambda y: (y - y0) * f + e + .88; q = []; y1 = y0 + .06; y2 = yf - .10; q.append(tubo([(xr, y1 - .10, hz(y1) - .10), (xr, y1 - .10, hz(y1) - .015), (xr, y1 - .055, hz(y1 - .03)), (xr, y1 + .06, hz(y1 + .06)), (xr, 2., hz(2.)), (xr, 3., hz(3.)), (xr, y2, hz(y2)), (xr, yf + .02, Z2 + .93), (xr, yf + .06, Z2 + .935)], rr, 16, 8)[:3] + (K,)); fl = lambda y, z: torno([(0, 0), (.036, 0), (.036, .004), (.020, .007), (.018, .010), (0, .010)], 24)[:3] + (K, T(xr, y, z))
    for i in (1, 5, 9, 13): y = y0 + (i - .5) * p; q += [reto((xr, y, i * e - .001), (xr, y, hz(y) - .008), .0145, 14)[:3] + (K,), fl(y, i * e - .0045)]
    xg = xr; yg = YB0 + .0; q += [reto((xr, yf + .06, Z2 - .0), (xr, yf + .06, Z2 + .935), rr, 16)[:3] + (K,), fl(yf + .06, Z2 - .003)]; fixo('corrimao', q, 'escada', dens=1.3)
    xg = x0 - .055; q = [tubo([(xg, YB0 - .002, Z2 + .92), (xg, YB0 + .10, Z2 + .92), (xg, yf + .02, Z2 + .92), (xg, yf + .055, Z2 + .90), (xg, yf + .06, Z2 + .86)], rr, 16, 6)[:3] + (K,), reto((xg, yf + .06, Z2 - .001), (xg, yf + .06, Z2 + .87), rr, 16)[:3] + (K,), torno([(0, 0), (.036, 0), (.036, .004), (.020, .007), (.018, .010), (0, .010)], 24)[:3] + (K, T(xg, yf + .06, Z2 - .003)), torno([(0, 0), (.034, 0), (.034, .004), (.018, .008), (0, .008)], 24)[:3] + (K, T(xg, YB0 - .002, Z2 + .92, -PI / 2))]; q += [reto((xg, YB0 - .002, Z2 + z), (xg, yf + .06, Z2 + z), .009, 10)[:3] + (K,) for z in (.18, .42, .67)]; fixo('guarda_corpo', q, 'escada', dens=1.2)
def bicicleta(M):      # barra dupla de carteiro, sem marca: x para a frente, y para a esquerda, z para cima
    F_, C, B = M['bici'], M['cromo'], M['borracha']; o = []; R = .325; xa, xf = -.52, .54; zc = R + .012; an = lambda r, s, n=64, k=12, y=0, sx=1: (lambda q: (np.c_[q[0][:, 0], q[0][:, 2] * sx + y, q[0][:, 1]], q[1], None))(anel(r, s, n, k))
    for x in (xa, xf):
        m = T(x, 0, zc) @ (T(rz=.0) if x < 0 else Matrix()); o += [an(R - .010, .0215) + (B, m), an(R - .034, .0125) + (C, m), (*reto((0, -.05, 0), (0, .05, 0), .017, 16)[:3], C, m), (*reto((0, -.065, 0), (0, .065, 0), .0055, 8)[:3], C, m)]
        for i in range(28): a = i / 28 * TAU; b = a + (.42 if i % 4 < 2 else -.42); s = 1 if i % 2 else -1; o.append(reto((.018 * math.cos(b), s * .034, .018 * math.sin(b)), ((R - .042) * math.cos(a), 0, (R - .042) * math.sin(a)), .0011, 4)[:3] + (C, m))
        t = np.linspace(.25 if x < 0 else .72, PI + (.30 if x < 0 else .55), 30); o.append(varre(np.c_[(R + .028) * np.cos(t), 0 * t, (R + .028) * np.sin(t)], np.c_[(np.array([-.030, -.018, 0, .018, .030, .018, 0, -.018])), np.array([0, .008, .0105, .008, 0, .006, .0085, .006])], None, True, (0, 1, 0))[:3] + (F_, m))
    mv, se, ca = (-.08, 0, .30), (-.235, 0, .74), (.385, 0, .74); cb = (.415, 0, .635); r = .0155; tb = lambda a, b, s=r, k=12: reto(a, b, s, k)[:3] + (F_,)
    o += [tb(mv, se), tb((-.225, 0, .715), (.392, 0, .715)), tb((-.150, 0, .50), (.405, 0, .665), .011), tb(mv, cb), tb((.372, 0, .775), (.425, 0, .600), .019)] + [tb((mv[0], s * .022, mv[2]), (xa, s * .058, zc), .009) for s in (-1, 1)] + [tb((se[0] + .015, s * .016, .69), (xa, s * .058, zc), .008) for s in (-1, 1)] + [tubo([(.425, s * .025, .595), (.445, s * .050, .55), (.485, s * .056, .45), (xf, s * .058, zc)], .0095, 10, 5)[:3] + (F_,) for s in (-1, 1)] + [cx(.05, .11, .02, .008)[:3] + (F_, T(.428, 0, .585, 0, .28))]
    o += [reto((mv[0], -.036, mv[2]), (mv[0], .036, mv[2]), .021, 18)[:3] + (F_,), tubo([(.372, 0, .775), (.356, 0, .845), (.385, 0, .875), (.40, 0, .885)], .0115, 10)[:3] + (C,), tubo([(.19, -.265, .925), (.30, -.262, .925), (.392, -.17, .915), (.40, 0, .885), (.392, .17, .915), (.30, .262, .925), (.19, .265, .925)], .0108, 12, 8)[:3] + (C,)] + [reto((.175, s * .265, .925), (.29, s * .2625, .925), .0155, 14)[:3] + (M['preto'],) for s in (-1, 1)]
    o += [tubo([(.315, s * .235, .905), (.345, s * .225, .885), (.40, s * .20, .888)], .0042, 7)[:3] + (C,) for s in (-1, 1)]; o += [reto((-.235, 0, .73), (-.262, 0, .835), .0125, 12)[:3] + (C,)]; se_ = [(-.40, .105, .034), (-.36, .115, .040), (-.27, .085, .040), (-.19, .040, .034), (-.12, .022, .026), (-.095, .012, .016)]; sv = []; k = 18
    for x, w, h in se_: a = np.arange(k) / k * TAU; sv += list(zip(np.full(k, x), w * np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .8, .872 + h * np.where(np.sin(a) > 0, .55, 1.) * np.sin(a) + (.012 if x < -.35 else 0)))
    o.append((np.array(sv), [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(5) for i in range(k)] + [tuple(range(k)), tuple(range(5 * k, 6 * k))], None, M['couro'])); o += [an(.092, .0035, 44, 6, -.052, 1) + (C, T(mv[0], 0, mv[2])), an(.034, .006, 24, 6, -.052, 1) + (C, T(xa, 0, zc)), cx(.45, .008, .115, .004)[:3] + (F_, T(-.30, -.058, .255, 0, .055))]
    for s, a in ((-1, .55), (1, .55 + PI)): d = np.array([math.cos(a), 0, math.sin(a)]); p0 = np.array([mv[0], s * .068, mv[2]]); p1 = p0 + d * .165; o += [reto(p0, p1, .0085, 10)[:3] + (C,), reto(p0 - [0, s * .034, 0], p0 + [0, s * .006, 0], .010, 10)[:3] + (C,), cx(.095, .075, .022, .005)[:3] + (B, T(p1[0], p1[1] + s * .045, p1[2] - .011))]
    o += [cx(.34, .012, .010, .003)[:3] + (F_, T(-.60, y, .712)) for y in (-.06, -.02, .02, .06)] + [cx(.012, .135, .010, .003)[:3] + (F_, T(x, 0, .702)) for x in (-.75, -.60, -.45)] + [tubo([(-.70, s * .062, .704), (-.62, s * .064, .55), (xa, s * .062, zc)], .005, 7)[:3] + (F_,) for s in (-1, 1)] + [tubo([(-.44, 0, .706), (-.34, 0, .715), (-.24, 0, .735)], .006, 7)[:3] + (F_,)]
    o += [torno([(0, 0), (.030, 0), (.034, .012), (.030, .05), (.012, .062), (0, .062)], 24)[:3] + (C, T(.455, 0, .815, 0, PI / 2)), cx(.028, .062, .045, .006)[:3] + (M['vermelho'], T(-.785, 0, .655))]; return o
def coisas(M):
    m = T(3.395 - .098 - .264, 3.42, .0, 0, .10, 0) @ T(rz=PI / 2) if 0 else (T(3.032, 3.425, 0) @ T(ry=.098) @ T(rz=PI / 2)); solto('bicicleta', bicicleta(M), [('ad', m)], 'escada_coisas', 17., 'ferro', pend=True, dens=1.); mg = m @ T(-.60, 0, .7225)
    v, f, u = almofada(.30, .155, .045, .020, 5); solto('almofada_da_garupa', [(v, f, u, M['chita'])] + [tubo([(x, -.080, .01), (x, -.070, -.018), (x, .070, -.018), (x, .080, .01)], .0028, 6)[:3] + (M['corda'],) for x in (-.09, .09)], [('d', mg)], 'escada_coisas', .25, 'pano', mole=True, pend=True)
    o = [reto((0, 0, .27), (0, 0, 1.36), .0115, 12)[:3] + (M['sobra'],), torno([(0, 0), (.022, 0), (.026, .05), (.017, .09), (0, .09)], 16)[:3] + (M['vermelho'], T(0, 0, .245)), cx(.27, .036, .045, .012)[:3] + (M['vermelho'], T(0, 0, .215))]; g = rnd(12)
    for i in range(150): x = (i % 25 - 12) * .0104 + g.normal(0, .0012); y = (i // 25 - 2.5) * .0052; dx = x * .22 + g.normal(0, .006); o.append(tubo([(x, y, .222), (x + dx * .4, y * 1.4, .11), (x + dx, y * 1.9 + g.normal(0, .003), g.uniform(.0, .008))], .0013, 4, 2)[:3] + (M['palha'],))
    solto('vassoura_de_palha', o, [('ad', T(2.74, 4.612, .001, -.085, 0, .10))], 'escada_coisas', .6, 'madeira', pend=True)
def cozinha2(M):      # paneleiro que ele fez na parede vazia da cozinha: duas tábuas e seis pregos grossos
    m = ESQ(6.05, 0, 0); o = []; prg = lambda p: [reto((0, .004, 0), (0, -.040, .008), .0022, 7)[:3] + (M['ferro_preto'], p), torno([(0, 0), (.0048, 0), (.0044, .0014), (0, .0016)], 12)[:3] + (M['ferro_preto'], p @ T(0, -.040, .008, PI / 2))]
    for z, w, k in ((1.42, 1.20, 'sobra'), (1.78, 1.20, 'pinus')):
        o.append(ripa(w, .20, .022, .003, 10, int(z * 100))[:3] + (M[k], m @ T(0, -.104, z)))
        for x in (-.42, .42): o += [cx(.028, .022, .15, .003)[:3] + (M['sobra2'], m @ T(x, -.0115, z - .162)), cx(.028, .19, .022, .003)[:3] + (M['sobra2'], m @ T(x, -.100, z - .0335)), varre(np.array([(x, -.018, z - .145), (x, -.095, z - .085), (x, -.165, z - .032)]), retred(.024, .016, .003, 2))[:3] + (M['sobra2'], m)]
    o.append(cx(1.20, .020, .075, .003)[:3] + (M['sobra2'], m @ T(0, -.0105, 1.06))); [o.extend(prg(m @ T(x, -.0205, 1.10))) for x in (-.5, -.3, -.1, .1, .3, .5)]; fixo('paneleiro', o, 'escada', dens=1.)
    pote = lambda r, h, c, t: [torno(curvo([(0, 0), (r * .94, 0), (r, .006), (r, h * .84), (r * .97, h * .86), (0, h * .86)], 1), 40)[:3] + (M[c],), torno([(0, h * .845), (r * 1.03, h * .845), (r * 1.03, h * .985), (r * .96, h), (0, h)], 40)[:3] + (M[t],)]
    z1, z2 = 1.4315, 1.7915; e = lambda x, y, z, rz=0: m @ T(x, -y, z + .001, 0, 0, rz); solto('pote_grande', pote(.062, .185, 'aluminio', 'aluminio'), [('ad', e(-.47, .105, z2)), ('ad', e(-.332, .115, z2, 1)), ('d', e(-.150, .095, z2, 2))], 'escada_coisas', .5, 'metal'); solto('pote_vermelho', pote(.050, .125, 'vermelho', 'branco'), [('ad', e(.02, .10, z2)), ('d', e(.128, .118, z2, .7))], 'escada_coisas', .35, 'plastico')
    solto('vidro_de_feijao', [torno([(0, 0), (.046, 0), (.050, .006), (.050, .115), (.040, .128), (.040, .137), (0, .137)], 36)[:3] + (M['feijao'],), torno([(0, .132), (.043, .132), (.043, .150), (0, .152)], 36)[:3] + (M['cadeira2'],)], [('ad', e(.30, .10, z2)), ('d', e(.452, .115, z2, 1.4))], 'escada_coisas', .7, 'vidro')
    solto('tigela', [torno(curvo([(0, 0), (.040, 0), (.045, .006), (.080, .045), (.095, .078), (.091, .078), (.076, .047), (.042, .010), (0, .009)], 4), 48)[:3] + (M['agata'],)], [('ad', e(-.40, .11, z1)), ('ad', e(-.40, .11, z1 + .0118, 1)), ('d', e(-.40, .11, z1 + .0236, 2))], 'escada_coisas', .28, 'metal')
    solto('xicara', [torno(curvo([(0, 0), (.022, 0), (.024, .004), (.034, .030), (.038, .058), (.0355, .058), (.031, .030), (.020, .006), (0, .006)], 4), 40)[:3] + (M['louca'],), tubo([(.034, 0, .046), (.056, 0, .044), (.056, 0, .022), (.031, 0, .016)], .0035, 8)[:3] + (M['louca'],)], [('ad', e(-.12, .10, z1, .4)), ('d', e(.02, .11, z1, -.5))], 'escada_coisas', .15, 'louca')
    solto('peneira', [torno([(.105, 0), (.108, 0), (.108, .035), (.105, .035)], 48, )[:3] + (M['pinus'],)] + [reto((x, -math.sqrt(.105 ** 2 - x * x), .004), (x, math.sqrt(.105 ** 2 - x * x), .004), .0007, 4)[:3] + (M['arame'],) for x in np.linspace(-.095, .095, 22)] + [reto((-math.sqrt(.105 ** 2 - y * y), y, .0052), (math.sqrt(.105 ** 2 - y * y), y, .0052), .0007, 4)[:3] + (M['arame'],) for y in np.linspace(-.095, .095, 22)], [('ad', m @ T(-.30, -.0585, 1.006, PI / 2 - .0) @ T(0, 0, 0, 0, 0, 0))], 'escada_coisas', .12, 'madeira', pend=True)
    con = [torno(curvo([(0, 0), (.030, .004), (.043, .020), (.047, .040), (.0455, .040), (.0415, .021), (.029, .006), (0, .002)], 4), 32)[:3] + (M['aluminio'], T(0, 0, -.30)), tubo([(0, .045, -.262), (0, .046, -.15), (0, .046, -.03), (0, .043, .0), (0, .030, .010), (0, .024, .0)], .0032, 8)[:3] + (M['aluminio'],)]; solto('concha', con, [('ad', m @ T(-.065, -.052, 1.1020, 0, 0, PI / 2))], 'escada_coisas', .15, 'metal', pend=True)
    solto('ralador', [cx(.10, .055, .20, .008)[:3] + (M['aluminio'], T(0, 0, -.225)), tubo([(-.03, 0, -.026), (-.026, 0, .004), (.026, 0, .004), (.03, 0, -.026)], .003, 7)[:3] + (M['aluminio'],)], [('ad', m @ T(.10, -.052, 1.101))], 'escada_coisas', .2, 'metal', pend=True)
    # bancada de parede com dobradiça, banquinho, folhinha e relógio
    b_ = FRE(2.50, 0, YC); o = [ripa(1.00, .165, .024, .003, 10, 811 + i)[:3] + (M[k], b_ @ T(0, -.088 - i * .168, .748)) for i, k in enumerate(('pinus', 'sobra'))] + [cx(1.0, .022, .06, .003)[:3] + (M['sobra2'], b_ @ T(0, -.0115, .674))]
    for x in (-.36, .36): o += [cx(.034, .30, .026, .003)[:3] + (M['sobra2'], b_ @ T(x, -.172, .7095)), cx(.034, .022, .36, .003)[:3] + (M['sobra2'], b_ @ T(x, -.0115, .31)), varre(np.array([(x, -.020, .335), (x, -.150, .520), (x, -.280, .708)]), retred(.030, .022, .003, 2))[:3] + (M['sobra2'], b_)] + [cx(.05, .030, .003, .001, 2)[:3] + (M['latao'], b_ @ T(x, -.020, .7605))]
    fixo('bancada', o, 'escada'); q = [torno([(0, .428), (.145, .428), (.152, .434), (.153, .452), (.146, .460), (0, .461)], 44)[:3] + (M['pinus'],)] + [reto((.075 * math.cos(a), .075 * math.sin(a), .432), (.135 * math.cos(a), .135 * math.sin(a), .0012), .0145, 12)[:3] + (M['sobra2'],) for a in (.4, 1.971, 3.542, 5.113)] + [reto((.109 * math.cos(a), .109 * math.sin(a), .19), (.109 * math.cos(b), .109 * math.sin(b), .19), .008, 8)[:3] + (M['sobra'],) for a, b in ((.4, 1.971), (1.971, 3.542), (3.542, 5.113), (5.113, .4))]
    solto('banquinho', q, [('ad', T(2.26, 5.42, 0, 0, 0, .3)), ('d', T(2.76, 5.47, 0, 0, 0, 1.1))], 'escada_coisas', 1.6, 'madeira'); fr = T(2.78, 5.06, .7605); solto('fruteira', [torno(curvo([(0, 0), (.055, 0), (.060, .006), (.110, .040), (.138, .085), (.134, .086), (.106, .043), (.055, .011), (0, .010)], 4), 52)[:3] + (M['azul_agata'],)], [('ad', fr)], 'escada_coisas', .4, 'metal')
    def laranja(): t = np.linspace(-PI / 2, PI / 2, 14); return [torno(list(zip(.036 * np.cos(t), .0345 * np.sin(t) + .0345)), 26)[:3] + (M['laranja'],), torno([(0, 0), (.004, 0), (.003, .002), (0, .002)], 8)[:3] + (M['folha_seca'], T(0, 0, .0685))]
    za = .0105; solto('laranja', laranja(), [('ad', fr @ T(.036, -.005, za + .0, .3)) if 0 else ('ad', fr @ T(.0375, 0, za)), ('ad', fr @ T(-.0375, .004, za, 0, 0, 2)), ('d', fr @ T(.000, .066, za + .0125, 0, 0, 1)), ('d', fr @ T(.002, -.064, za + .0120, 0, 0, 4)), ('d', fr @ T(.0, .002, za + .0600, 0, 0, 5))], 'escada_coisas', .16, 'fruta', pend=True)
    for v in 'ad':
        g_ = grade(10, 16, lambda s, t: ((s - .5) * .215, -.0035 - .012 * (1 - t) ** 2 * (1 + .5 * np.sin(s * 3)), (t - 1) * .312)); d_ = dupla(g_, .0010); solto('folhinha_' + ('antes' if v == 'a' else 'depois'), [(d_[0], d_[1], d_[2], M['i_folhinha_' + v]), cx(.222, .006, .016, .002, 2)[:3] + (M['vermelho'], T(0, -.0045, -.006))], [(v, FRE(1.76, 1.72, YC) @ T(0, -.003, 0))], 'escada_coisas', .06, 'papel', mole=True, pend=True)
    r_ = FUN(1.92, 1.98, YS); o = [torno([(0, 0), (.118, 0), (.122, .006), (.122, .030), (.112, .034), (.108, .024), (0, .024)], 60)[:3] + (M['cadeira2'], r_ @ T(0, -.001, 0, PI / 2)), torno([(0, .0242), (.108, .0242), (.108, .0246), (0, .0250)], 48)[:3] + (M['louca'], r_ @ T(0, -.001, 0, PI / 2))]
    for i in range(12): a = i * TAU / 12; o.append(cx(.0065 if i % 3 == 0 else .004, .0012, .018 if i % 3 == 0 else .010, .0004, 2)[:3] + (M['preto'], r_ @ T(math.sin(a) * .083, -.0268, math.cos(a) * .083, 0, a)))
    for a, l, w in ((-1.29, .052, .008), (4.19, .078, .0055)): o.append(cx(w, .0014, l + .012, .0004, 2)[:3] + (M['preto'], r_ @ T(0, -.0285, 0, 0, a) @ T(0, 0, -.012)))
    fixo('relogio', o + [torno([(0, 0), (.006, 0), (.005, .003), (0, .003)], 14)[:3] + (M['vermelho'], r_ @ T(0, -.0285, 0, PI / 2))], 'escada')
def fora2(M):      # o que se vê pela janela, só para a foto
    fixo('fora_muro', [grade(1, 1, lambda s, t: (-1 + 6 * s, YM + 0 * s, 2.3 * t))[:2] + (None, M['rejunte']), grade(1, 1, lambda s, t: (-1 + 6 * s, 8.16 + 4.2 * t, 0 * s - .01))[:2] + (None, M['rejunte'])], None)
def materiais2(M):
    n = Nos('vermelhao'); P = n.coord(); r = n.ruido(4.5, P, 7, .62); g_ = n.ruido(60, P, 5, .65); x, y = n.eixo(P, 0), n.eixo(P, 1); ga = n.mat('MULTIPLY', n.faixa(n.mat('ABSOLUTE', n.mat('ADD', x, .02)), .27, .05), n.faixa(n.ruido(14, P, 6, .68), .25, .62)); c = n.mist(lin('8c3020'), lin('6d2418'), n.faixa(r, .32, .7)); c = n.mist(c, lin('a8644c'), n.mat('MULTIPLY', ga, .55)); c = n.mist(c, lin('9c948a'), n.mat('MULTIPLY', n.mat('MULTIPLY', n.faixa(y, .012, -.012), n.faixa(n.ruido(26, P, 6, .7), .46, .60)), n.faixa(n.mat('ABSOLUTE', x), .34, .16))); c = n.mist(c, lin('2a120c'), n.mat('MULTIPLY', n.faixa(n.mat('ABSOLUTE', x), .30, .40), .35)); M['vermelhao'] = n.fim(n.cor() and n.mist(c, (0, 0, 0, 1), n.mat('MULTIPLY', n.acaso(), .10)), n.mat('ADD', n.mat('MULTIPLY', r, .22), n.mat('SUBTRACT', .30, n.mat('MULTIPLY', ga, .10))), n.relevo(n.mat('ADD', n.mat('MULTIPLY', n.ruido(7, P, 4), 1.), n.mat('MULTIPLY', g_, .25)), .0016, .6))
    n = Nos('cimento_pintado'); P = n.coord(); r = n.ruido(6, P, 7, .65); z = n.eixo(P, 2); x = n.mat('ABSOLUTE', n.eixo(P, 0)); c = n.mist(lin('d8cfb6'), lin('c4b897'), n.faixa(r, .3, .7)); bt = n.mat('MULTIPLY', n.mat('MULTIPLY', n.faixa(x, .30, .10), n.faixa(z, .15, .05)), n.faixa(n.ruido(17, P, 7, .7), .48, .60)); c = n.mist(c, lin('4c3c2c'), n.mat('MULTIPLY', bt, .55)); c = n.mist(c, lin('6d2418'), n.mat('MULTIPLY', n.faixa(z, .150, .160), n.faixa(n.ruido(30, P, 5), .45, .55))); M['cimento_pintado'] = n.fim(c, .62, n.relevo(n.mat('ADD', n.mat('MULTIPLY', n.ruido(10, P, 5), 1.4), n.mat('MULTIPLY', n.ruido(160, P, 3), .3)), .0018, .7))
    [M.__setitem__('i_folhinha_' + v, imagem('i_folhinha_' + v, f'folhinha_{v}.png', .5, rel=.0002, sj=.06)) for v in 'ad']; M['laranja'] = (lambda n: n.fim(n.mist(lin('d8791e'), lin('e39a34'), n.faixa(n.ruido(20, n.por_peca(), 5), .3, .7)), .42, n.relevo(n.vor(420, None, 'SMOOTH_F1'), .0010, .6)))(Nos('laranja')); M['folha_seca'] = plastico('folha_seca', '5a6a34', .7)
    M['cano_verde'] = esmalte('cano_verde', '2f5a4c', '274b40', .34, '8a8f8e', .22); M['bici'] = esmalte('bici', '7a2420', '661c1a', .26, '4a3428', .2); M['palha'] = plastico('palha', 'c09a4e', .7, .0004); M['feijao'] = (lambda n: n.fim(n.mist(lin('5a2c18'), lin('8a5230'), n.faixa(n.vor(170, None, 'F1'), .15, .6)), .18, n.relevo(n.vor(170, None, 'SMOOTH_F1'), .0022, .8), Coat_Weight=.5))(Nos('feijao'))
def posto(faz, M, onde):      # monta um cômodo no canto dele e leva para o lugar
    f0, u0, l0, e0 = set(FIXO), {k: len(q['un']) for k, q in SOLTO.items()}, [id(l) for l in LUZ], len(ESCONDE); faz(M)
    for k, q in FIXO.items(): k in f0 or q.update(M=onde @ q['M'])
    for k, q in SOLTO.items(): n = u0.get(k, 0); q['un'] = q['un'][:n] + [(v, onde @ m) for v, m in q['un'][n:]]
    for l in [l for l in LUZ if id(l) not in l0]: l['p'] = list(onde @ Vector(l['p']))
    for z in ESCONDE[e0:]: z['pos'] = list(onde @ Vector(z['pos']))
def banho2(M):
    import banheiro; posto(banheiro.tudo, M, T(0, YB0, Z2)); d = MEXE['porta_banheiro']['M']; SOLTO['ferrolho']['un'] = [('d', d @ T(.538, .0386, 1.22, 0, 0, PI))]; SOLTO['batente_do_ferrolho']['un'] = [('d', T(XC + .017 - .0506, PBN[1] - .0302, Z2 + 1.22))]
    a0, a1, b0, b1 = CL; zt = Z2 + H2 + .30; c = ((a0 + a1) / 2, (b0 + b1) / 2); B = M['ferro_branco']; o = [cx(a1 - a0, .035, .035, .003)[:3] + (B, T(c[0], y, zt)) for y in (b0 + .0175, b1 - .0175, c[1])] + [cx(.035, b1 - b0 - .07, .034, .003)[:3] + (B, T(x, c[1], zt)) for x in (a0 + .0175, a1 - .0175)]; fixo('claraboia', o, 'banho_coisas'); fixo('vidro_claraboia', [cx(a1 - a0 - .02, b1 - b0 - .02, .005, .001, 2)[:3] + (M['vidro_canelado'], T(c[0], c[1], zt + .0355))], None)
    luz('claraboia', (c[0], c[1], zt + .22), 9000, 260, 'RectLight', tam=(.62, .62), dire=(0, 0, -1), nota='noite pela claraboia. De dia vira o facho de sol; na chuva, os pingos batem no vidro')
def tudo(M): materiais2(M); anda(M); casca2(M); portas2(M); eletrica2(M); escada(M); coisas(M); cozinha2(M); banho2(M); import fundos; posto(fundos.tudo, M, T(0, YF, Z2)); solto('cobertor', fundos.cobertor(M), [(v, m) for v, m in SOLTO['cobertor']['un']], 'panos_soltos', 1.3, 'pano', mole=True, dens=.8); import quintal; posto(quintal.tudo, M, T(0, 8.15, 0)); luz('do_vizinho', (2.7, 13.9, 5.7), 4000, 17000, raio=.06, nota='lâmpada da casa de trás: é ela que desenha a grade no chão do quarto dos fundos quando a de dentro está queimada')
