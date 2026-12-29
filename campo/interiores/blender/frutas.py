# Frutas e folhas da Quitanda. Cada função devolve variantes de malha; o material varia por peça.
from base import *
def pele(nome, cor, rug=.38, poro=None, sss=.10, **k): n = Nos(nome); c, r, h = cor(n); return n.fim(c, r if r is not None else rug, h, Subsurface_Weight=sss, Subsurface_Radius=(.6, .25, .1), Subsurface_Scale=.012, **k)
def talo(p0, d, l, r, cor=(.16, .11, .05), curva=.3, sem=0): g = rnd(sem); d = np.array(d, float); d /= np.linalg.norm(d); q = np.cross(d, g.normal(size=3)); q /= np.linalg.norm(q); t = np.linspace(0, 1, 7)[:, None]; P = np.array(p0) + d * l * t + q * l * curva * t * t; V, F, U = varre(P, circ(r, 8), 1 + .5 * np.abs(t[:, 0] * 2 - 1) ** 3); return V, F, U, np.tile(cor, (len(V), 1))
def folha(l=.09, w=.036, sem=0, cai=.5, onda=.004, dobra=.5, nx=10, ny=18):      # base na origem, cresce em +X
    g = rnd(sem); c, o, tw = cai * g.uniform(.5, 1.3), g.uniform(0, TAU), g.uniform(-.5, .5)
    def f(s, t): a = c * t; lar = w / 2 * np.sin(PI * np.clip(t, 0, 1) ** .78) ** .8 * (1 - .25 * t) + .0006; y = (s * 2 - 1) * lar; x = np.where(abs(c) < 1e-3, l * t, l * np.sin(a) / c); z = -l * (1 - np.cos(a)) / c + np.abs(y) * dobra + onda * np.sin(t * 17 + o + s * 3) * np.abs(s * 2 - 1); return x, y * np.cos(tw * t) - z * 0, z + y * np.sin(tw * t)
    V, F, U = grade(nx, ny, f); return V, F, U
def m_folha(nome='folha', a='2f5a1c', b='6f9a35', veia='a9bd62', fv=.55, alt=.0006):
    n = Nos(nome); u = n.coord('UV'); s, t = n.eixo(u, 0), n.eixo(u, 1); m = n.mat('ABSOLUTE', n.mat('SUBTRACT', s, .5)); v = n.mat('SINE', n.mat('MULTIPLY', n.mat('SUBTRACT', t, n.mat('MULTIPLY', m, .35)), 75)); ner = n.mat('MAXIMUM', n.faixa(m, .035, .0), n.mat('MULTIPLY', n.faixa(v, .86, 1), .5)); c = n.mist(lin(a), lin(b), n.mat('ADD', n.mat('MULTIPLY', n.acaso(), .5), n.mat('MULTIPLY', n.ruido(40), .4))); c = n.mist(c, lin(veia), n.mat('MULTIPLY', ner, fv)); c = n.mist(c, lin('8a6a2c'), n.faixa(n.ruido(55, n.por_peca()), .64, .72)); return n.fim(c, .34, n.relevo(ner, alt, .7 if alt < .001 else 1.), Transmission_Weight=0, Subsurface_Weight=.25, Subsurface_Scale=.004, Subsurface_Radius=(.5, 1, .2))
MF = {}
def mats():
    if MF: return MF
    def citr(a, b, verde, esc):
        def f(n):
            p = n.por_peca(); z = n.mat('SUBTRACT', 1, n.eixo(n.coord('UV'), 1)); c = n.mist(lin(a), lin(b), n.faixa(n.ruido(22, p), .3, .7)); c = n.mist(c, lin(verde), n.mat('MULTIPLY', n.faixa(n.mat('ADD', n.ruido(16, p), n.mat('MULTIPLY', n.acaso(), .22)), .60, .80), .8)); c = n.mist(c, lin('8d6d3c'), n.mat('MULTIPLY', n.faixa(n.ruido(70, p, 6), .67, .73), .6)); por = n.vor(esc); fu = n.faixa(por, 0, .45); return n.mist(c, (0, 0, 0, 1), n.mat('MULTIPLY', n.mat('SUBTRACT', 1, fu), .14)), n.faixa(n.ruido(30, p), .3, .7, .30, .46), n.relevo(fu, .00035, .75, n.relevo(n.ruido(120), .0005, .4))
        return f
    MF['laranja'] = pele('laranja', citr('e85a00', 'f27a06', '8a8a1a', 620)); MF['limao'] = pele('limao', citr('2f6e12', '5a9018', 'a8a828', 760)); MF['mexerica'] = pele('mexerica', citr('ea6a06', 'f2860e', '7f8f2a', 480))
    def tom(n): p = n.por_peca(); v = n.eixo(n.coord('UV'), 1); c = n.mist(lin('a80f07'), lin('cf260c'), n.ruido(25, p)); c = n.mist(c, lin('e07a22'), n.mat('MULTIPLY', n.faixa(n.mat('ADD', v, n.mat('MULTIPLY', n.acaso(), .16)), .30, .02), .75)); return n.mist(c, lin('f0b060'), n.mat('MULTIPLY', n.faixa(n.vor(260), .10, .03), .25)), n.faixa(n.ruido(60, p), .3, .8, .10, .24), n.relevo(n.ruido(90), .0004, .3)
    MF['tomate'] = pele('tomate', tom, sss=.12, Coat_Weight=.3, Coat_Roughness=.08)
    def mac(n):
        p = n.por_peca(); u = n.coord('UV'); v = n.eixo(u, 1); c = n.mapa(u, (34, 2.2, 1)); c2 = n.n('VectorMath', operation='ADD'); n.liga(c, c2.inputs[0]); q = n.n('CombineXYZ'); n.liga(n.mat('MULTIPLY', n.acaso(), 91), q.inputs[2]); n.liga(q.outputs[0], c2.inputs[1]); est = n.ruido(2.2, c2.outputs[0], 5); lado = n.mat('ADD', n.mat('MULTIPLY', n.ruido(9, p), .9), n.mat('MULTIPLY', est, .55)); r = n.mist(lin('cf9f34'), lin('b82a12'), n.faixa(lado, .52, .72)); r = n.mist(r, lin('8a0f12'), n.faixa(lado, .68, .95)); r = n.mist(r, lin('7f8a35'), n.faixa(v, .12, .02)); return n.mist(r, lin('e8cf90'), n.mat('MULTIPLY', n.faixa(n.vor(230), .11, .04), .8)), n.faixa(n.ruido(40, p), .3, .8, .16, .32), n.relevo(n.ruido(70), .0005, .3)
    MF['maca'] = pele('maca', mac, sss=.08, Coat_Weight=.25, Coat_Roughness=.12)
    def per(n): p = n.por_peca(); c = n.mist(lin('9aa336'), lin('cdbb4c'), n.faixa(n.ruido(14, p), .3, .7)); c = n.mist(c, lin('a8542a'), n.mat('MULTIPLY', n.faixa(n.ruido(10, n.por_peca(k=53)), .58, .75), .6)); return n.mist(c, lin('6f5a22'), n.mat('MULTIPLY', n.faixa(n.vor(420), .16, .05), .7)), .42, n.relevo(n.vor(420), .0002, .4)
    MF['pera'] = pele('pera', per)
    def man(n): p = n.por_peca(); v = n.eixo(n.coord('UV'), 1); x = n.eixo(n.coord(), 0); k = n.mat('ADD', n.mat('MULTIPLY', v, .8), n.mat('ADD', n.mat('MULTIPLY', n.ruido(12, p), .7), n.mat('MULTIPLY', x, 4))); c = n.rampa(k, [(.35, lin('8e1f1c')), (.52, lin('cc4a1c')), (.7, lin('e39a26')), (.95, lin('7f9a32'))]); c = n.mist(c, lin('e6c070'), n.mat('MULTIPLY', n.faixa(n.vor(330), .13, .05), .55)); return n.mist(c, lin('2c1a10'), n.faixa(n.ruido(34, p, 5), .69, .74)), .33, n.relevo(n.ruido(60), .0006, .35)
    MF['manga'] = pele('manga', man)
    def mam(n): p = n.por_peca(); v = n.eixo(n.coord('UV'), 1); k = n.mat('ADD', n.mat('MULTIPLY', v, .5), n.mat('MULTIPLY', n.ruido(8, p), .8)); c = n.rampa(k, [(.35, lin('4a6a1c')), (.62, lin('a89a24')), (.92, lin('e07d14'))]); return n.mist(c, lin('4a3a18'), n.mat('MULTIPLY', n.faixa(n.ruido(60, p, 6), .66, .74), .7)), .40, n.relevo(n.ruido(40), .001, .4)
    MF['mamao'] = pele('mamao', mam)
    def aba(n): p = n.por_peca(); q = n.vor(230); c = n.mist(lin('1f3312'), lin('46611f'), n.faixa(n.ruido(14, p), .35, .7)); return n.mist(c, lin('7d8b3a'), n.mat('MULTIPLY', n.faixa(q, .45, .1), .35)), .33, n.relevo(q, .0011, .7)
    MF['abacate'] = pele('abacate', aba, sss=.03)
    def mrc(n): p = n.por_peca(); c = n.mist(lin('d9a520'), lin('e8c040'), n.ruido(20, p)); c = n.mist(c, lin('8f9a35'), n.faixa(n.ruido(12, p), .56, .7)); return n.mist(c, lin('8a5a20'), n.mat('MULTIPLY', n.faixa(n.vor(300), .14, .05), .5)), .36, n.relevo(n.ruido(75, p, 3), .0028, .7)
    MF['maracuja'] = pele('maracuja', mrc)
    def goi(n): p = n.por_peca(); return n.mist(lin('b9bf4c'), lin('ecd45e'), n.faixa(n.ruido(12, p), .3, .6)), .45, n.relevo(n.ruido(80, p, 3), .0018, .6)
    MF['goiaba'] = pele('goiaba', goi)
    def uv(n): p = n.por_peca(); b = n.faixa(n.ruido(70, p), .35, .75); c = n.mist(lin('1e0a1e'), lin('54162f'), n.ruido(45)); return n.mist(c, lin('8a8098'), n.mat('MULTIPLY', b, .42)), n.faixa(b, 0, 1, .22, .62), None
    MF['uva'] = pele('uva', uv, sss=.12)
    def ban(n):
        c = n.cor(); cc, a = c['Color'], n.eixo(c['Vector'], 0); t = n.eixo(c['Vector'], 1); p = n.por_peca(n.coord(), 3); y = n.mist(lin('e2ae1c'), lin('f2cc3a'), n.ruido(18)); y = n.mist(y, lin('8f9f2e'), n.mat('MULTIPLY', n.faixa(n.mat('ADD', n.mat('ABSOLUTE', n.mat('SUBTRACT', t, .48)), n.mat('MULTIPLY', n.ruido(20), .25)), .44, .62), .85)); y = n.mist(y, lin('7a4c14'), n.mat('MULTIPLY', n.faixa(n.vor(150), .13, .05), .8)); y = n.mist(y, lin('4a2a0c'), n.mat('MULTIPLY', n.faixa(n.ruido(48, None, 6), .64, .70), .85)); y = n.mist(y, lin('7d5a1c'), n.mat('MULTIPLY', n.faixa(n.eixo(c['Vector'], 2), .8, 1), .35)); return n.mist(y, lin('1c130a'), n.faixa(t, .955, .985)), .42, n.relevo(n.ruido(90), .0004, .35)
    MF['banana'] = pele('banana', ban)
    def talob(n): v = n.coord(); return n.mist(lin('5f6a2a'), lin('8f8a48'), n.ruido(30, n.mapa(v, (4, 4, .5)))), .6, n.relevo(n.ruido(60, n.mapa(v, (3, 3, .3))), .002, .7)
    MF['talob'] = pele('talob', talob)
    def aba2(n): c = n.cor()['Vector']; h, e = n.eixo(c, 0), n.eixo(c, 1); y = n.mist(lin('6a4a14'), lin('c98a1e'), n.faixa(h, .1, .7)); y = n.mist(y, lin('5c6a26'), n.mat('MULTIPLY', n.faixa(n.ruido(12, n.por_peca()), .4, .65), .6)); return n.mist(y, lin('4a2c14'), n.faixa(e, .3, .8)), .5, n.relevo(n.ruido(160), .0008, .5)
    MF['abacaxi'] = pele('abacaxi', aba2)
    def coroa(n): u = n.coord('UV'); return n.mist(lin('35502a'), lin('8a9a5c'), n.mat('ADD', n.mat('MULTIPLY', n.eixo(u, 1), .5), n.mat('MULTIPLY', n.ruido(60, n.mapa(None, (1, 1, .2))), .5))), .48, None
    MF['coroa'] = pele('coroa', coroa)
    def mel(n): u = n.coord('UV'); w = n.mat('ADD', n.mat('MULTIPLY', n.eixo(u, 0), 11 * TAU), n.mat('MULTIPLY', n.ruido(22, None, 5), 5.5)); s = n.faixa(n.mat('SINE', w), -.15, .5); c = n.mist(lin('7d9a50'), lin('17360f'), s); c = n.mist(c, lin('d8c98a'), n.faixa(n.ruido(3.2, n.por_peca()), .66, .72)); return c, .25, n.relevo(n.ruido(14), .002, .3)
    MF['melancia'] = pele('melancia', mel, sss=.02)
    def polpa(n): r = n.eixo(n.cor()['Vector'], 0); c = n.rampa(n.mat('ADD', r, n.mat('MULTIPLY', n.mat('SUBTRACT', n.ruido(60), .5), .05)), [(.0, lin('980806')), (.80, lin('a80e0b')), (.885, lin('ee9a86')), (.925, lin('eef0cf')), (.965, lin('a9c878')), (1., lin('2f5a1e'))]); return n.mist(c, lin('e0483e'), n.mat('MULTIPLY', n.faixa(n.ruido(90), .5, .7), .25)), n.faixa(n.ruido(120), .3, .7, .42, .62), n.relevo(n.ruido(240), .0004, .5)
    MF['polpa'] = pele('polpa', polpa, sss=.05, Specular_IOR_Level=.18)
    n = Nos('semente'); MF['semente'] = n.fim(lin('1a0f0a'), .2)
    def bat(n): p = n.por_peca(); c = n.mist(lin('a5814a'), lin('c9a868'), n.faixa(n.ruido(18, p), .3, .7)); c = n.mist(c, lin('5a4022'), n.mat('MULTIPLY', n.faixa(n.ruido(35, p, 6), .5, .72), .75)); return c, .75, n.relevo(n.ruido(90, p, 6), .0012, .7)
    MF['batata'] = pele('batata', bat, sss=.04)
    def ceb(n): u = n.mapa(n.coord('UV'), (46, 1.2, 1)); p = n.ruido(1.4, u, 5); c = n.mist(lin('a85f22'), lin('dca050'), n.faixa(p, .35, .7)); c = n.mist(c, lin('6e2f12'), n.mat('MULTIPLY', n.faixa(n.ruido(10, n.por_peca()), .55, .7), .6)); return c, .28, n.relevo(p, .0007, .6)
    MF['cebola'] = pele('cebola', ceb)
    def rox(n): u = n.mapa(n.coord('UV'), (46, 1.2, 1)); p = n.ruido(1.4, u, 5); return n.mist(lin('5a1230'), lin('a04a6a'), n.faixa(p, .35, .7)), .25, n.relevo(p, .0007, .6)
    MF['roxa'] = pele('roxa', rox)
    def alh(n): u = n.mapa(n.coord('UV'), (40, 1.5, 1)); p = n.ruido(1.6, u, 4); c = n.mist(lin('e9e0cf'), lin('c9b8a8'), n.faixa(p, .4, .7)); return n.mist(c, lin('8a5a78'), n.mat('MULTIPLY', n.faixa(n.ruido(20, n.por_peca()), .55, .75), .45)), .45, n.relevo(p, .0006, .6)
    MF['alho'] = pele('alho', alh, sss=.2)
    def pim(n): return n.mist(lin('a80f08'), lin('d23a10'), n.mat('ADD', n.mat('MULTIPLY', n.acaso(), .7), n.mat('MULTIPLY', n.ruido(30), .3))), .12, None
    MF['pimenta'] = pele('pimenta', pim)
    n = Nos('talo'); MF['talo'] = n.fim(n.mist(n.cor()['Color'], (.03, .02, .01, 1), n.mat('MULTIPLY', n.ruido(200), .5)), .7, n.relevo(n.ruido(300), .0006, .6)); MF['folha'] = m_folha(); MF['folhaseca'] = m_folha('folhaseca', '6b5320', 'a08a3c'); return MF
def fruta(tipo, sem=0):      # -> (malha, raio do casco)
    M = mats(); g = rnd(sem * 7 + hash_(tipo)); T_ = []; a = lambda V: ondas(V, 45, sem + 3, 5)
    def esf(R, ex=(1, 1, 1), nu=44, nv=30, def_=None, irr=.02):
        def f(u, v): t = PI * v; d = np.stack([np.sin(t) * np.cos(u), np.sin(t) * np.sin(u), np.cos(t)], -1); r = R * (1 + irr * ondas(d, 2.4, sem + 5, 5)); r = r if def_ is None else r * def_(u, t); return r * d[..., 0] * ex[0], r * d[..., 1] * ex[1], r * d[..., 2] * ex[2]
        return bola(f, nu, nv)
    dip = lambda t, k, w: k * np.exp(-(t / w) ** 2)
    if tipo in ('laranja', 'mexerica'):
        R = .038 if tipo == 'laranja' else .034; b = esf(R, (1, 1, .94 if tipo == 'laranja' else .78), 48, 32, lambda u, t: 1 - dip(t, .07, .22) * (1 + .3 * np.cos(5 * u)) - dip(PI - t, .035, .15)); k = R * (.94 if tipo == 'laranja' else .78) * .93
        T_ = [(*bola(lambda u, v: (.0042 * (1 + .25 * np.cos(5 * u)) * np.sin(PI * v) * np.cos(u), .0042 * (1 + .25 * np.cos(5 * u)) * np.sin(PI * v) * np.sin(u), k + .0011 * np.cos(PI * v)), 20, 8), np.tile((.22, .26, .08), (180, 1)))]
    elif tipo == 'limao': b = esf(.0265, (1, 1, 1.12), 40, 30, lambda u, t: 1 + dip(PI - t, .16, .16) + dip(t, .05, .2) - dip(t, .06, .09))
    elif tipo == 'tomate':
        lo = int(g.integers(5, 8)); b = esf(.037 * g.uniform(.92, 1.08), (1, 1, .82), 56, 34, lambda u, t: 1 + .035 * np.cos(lo * u) * np.exp(-(t / 1.0) ** 2) - dip(t, .22, .34) - dip(PI - t, .03, .2)); z = .0235; T_ = [talo((0, 0, z), (0, 0, 1), .010, .0021, (.18, .28, .06), .5, sem)]
        for i in range(5): an = i * TAU / 5 + g.uniform(-.2, .2); V, F, U = folha(g.uniform(.022, .03), .007, sem + i, g.uniform(-1.4, .9), .001, .3, 4, 8); T_.append((gira(V, T(0, 0, z + .003, 0, .15, an)), F, U, np.tile((.10, .22, .04), (len(V), 1))))
    elif tipo == 'maca': b = esf(.038 * g.uniform(.94, 1.06), (1, 1, .92), 52, 36, lambda u, t: 1 + .05 * np.sin(t) * 0 + .05 * np.exp(-((t - 1.1) / .7) ** 2) - dip(t, .42, .30) - dip(PI - t, .2, .30) + .035 * np.cos(5 * u) * np.exp(-((PI - t) / .6) ** 2)); T_ = [talo((0, 0, .019), (0, 0, 1), .021, .0011, curva=.45, sem=sem)]
    elif tipo in ('pera', 'abacate'):
        q = tipo == 'pera'; L, R = (.095, .034) if q else (.115, .037); pr = curvo([(0, 0), (.30, .02), (.36, .12), (.46, .28), (.72, .46), (.98, .68), (.95, .86), (.6, .98), (.0, .985)] if q else [(0, 0), (.32, .02), (.52, .14), (.72, .34), (.95, .56), (1, .74), (.8, .91), (.42, .99), (0, 1)], 6); s = np.linspace(0, 1, len(pr))
        def f(u, v): r = np.interp(v, s, pr[:, 0]) * R; z = np.interp(v, s, pr[:, 1]) * L; k = .006 * np.sin(z / L * 2.4 + sem); w = 1 + .03 * ondas(np.stack([np.cos(u), np.sin(u), z * 30], -1), 1.6, sem); return r * np.cos(u) * w + k, r * np.sin(u) * w, L * .55 - z
        b = bola(f, 40, 40); T_ = [talo((0, 0, L * .54), (0, 0, 1), .022 if q else .006, .0014 if q else .003, curva=.5, sem=sem)]
    elif tipo == 'manga': b = esf(.05, (.82, .70, 1.18), 48, 34, lambda u, t: 1 + .10 * np.cos(u) * np.sin(t * 1.0) * np.cos(t) + .05 * np.cos(u - .4) * np.sin(t) - dip(t, .06, .2)); T_ = [talo((0, 0, .055), (0, 0, 1), .008, .0024, sem=sem)]
    elif tipo == 'mamao': b = esf(.058, (.78, .78, 1.6), 48, 40, lambda u, t: 1 - .20 * np.cos(t) * np.sin(t) ** .5 * 1 - dip(t, .12, .16) + .018 * np.cos(5 * u) * np.sin(t)); T_ = [talo((0, 0, .069), (0, 0, 1), .012, .0045, (.35, .33, .12), sem=sem)]
    elif tipo == 'maracuja': b = esf(.034, (1, 1, 1.05), 40, 28, lambda u, t: 1 - dip(t, .05, .14), .03); T_ = [talo((0, 0, .033), (0, 0, 1), .016, .0015, sem=sem)]
    elif tipo == 'goiaba':
        b = esf(.034, (1, 1, 1.1), 40, 28, lambda u, t: 1 - .10 * np.cos(t) - dip(PI - t, .06, .12), .04)
        for i in range(5): V, F, U = folha(.009, .007, i, -.8, 0, .2, 3, 4); T_.append((gira(V, T(0, 0, -.0395, 0, .9, i * TAU / 5)) * (1, 1, 1), F, U, np.tile((.18, .13, .06), (len(V), 1))))
    elif tipo == 'batata': e = g.uniform(.8, 1.25, 3); b = esf(.036, tuple(e), 34, 24, lambda u, t: 1 - .10 * np.exp(-((u - 2) ** 2 + (t - 1.3) ** 2) * 14) - .08 * np.exp(-((u - 4.4) ** 2 + (t - 1.9) ** 2) * 18), .09)
    elif tipo in ('cebola', 'roxa'): b = esf(.036, (1, 1, .86), 44, 32, lambda u, t: 1 + dip(t, .55, .16) - .0 + dip(PI - t, .05, .1) + .012 * np.cos(9 * u)); T_ = [talo((np.cos(x) * .001, np.sin(x) * .001, .046), (np.cos(x) * .3, np.sin(x) * .3, 1), .014, .0016, (.45, .30, .14), .6, i + sem) for i, x in enumerate(np.arange(4) * 1.6)] + [talo((0, 0, -.030), (np.cos(x) * .7, np.sin(x) * .7, -.7), .009, .0004, (.4, .32, .2), .8, i) for i, x in enumerate(np.arange(12) * .55)]
    elif tipo == 'alho': b = esf(.024, (1, 1, .82), 54, 30, lambda u, t: 1 + .09 * np.abs(np.cos(4.5 * u)) * np.sin(t) + dip(t, 1.1, .17)); T_ = []
    elif tipo == 'pimenta': P = curvo([(0, 0, 0), (.012, 0, -.004), (.032, .003, -.002), (.05, .001, .006), (.066, -.004, .016)], 4); V, F, U = varre(P, circ(.0062, 12), np.interp(np.linspace(0, 1, len(P)), [0, .08, .3, .7, 1], [.5, .95, 1, .62, .05])); b = (V, F, U); T_ = [talo((0, 0, 0), (-1, 0, .3), .018, .0014, (.16, .25, .05), .4, sem)]
    cas = malha(f'{tipo}_{sem}', *(lambda j: (j[0], j[1]))(junta([(b[0], b[1])], '')), None); nb = len(b[1]); V, F, U, C = junta([(b[0], b[1], b[2])] + T_, tipo); bpy.data.meshes.remove(cas); me = malha(f'{tipo}_{sem}', V, F, [M[tipo], M['talo']], U, C); me.polygons.foreach_set('material_index', [0] * nb + [1] * (len(F) - nb)); me['n_casca'] = len(b[0]); return me
def hash_(s): return sum(ord(c) * (i + 3) for i, c in enumerate(s)) % 9973
def dedo(L=.185, R=.0165, curva=1.5, sem=0, a0=-.25):      # uma banana: sai em +X e sobe
    g = rnd(sem); n = 22; t = np.linspace(0, 1, n); an = a0 + curva * ss(.05, 1, t) * g.uniform(.9, 1.1); d = np.stack([np.cos(an), 0 * an + g.uniform(-.1, .1), np.sin(an)], -1); P = np.concatenate([[[0, 0, 0]], np.cumsum(d[:-1] * L / (n - 1), axis=0)]); r = np.interp(t, [0, .07, .15, .26, .5, .78, .90, .955, .975, 1], [.44, .38, .50, .88, 1, .95, .62, .33, .25, .19]) * R; k = 15; f = np.arange(k) / k * TAU; sec = np.stack([np.cos(f), np.sin(f)], -1) * (1 + .055 * np.cos(5 * f))[:, None]; V, F, U = varre(P, sec, r, cima=(0, 1, 0)); q = .5 + .5 * np.cos(5 * f); return V, F, U, np.stack([np.full(len(V), g.random()), np.repeat(t, k), np.tile(q ** 4, n)], -1)
def penca(sem=0, nd=(8, 8), arco=2.1, L=.19):      # uma mão de bananas, presa na coroa, coroa na origem
    g = rnd(sem); P = []
    for f, m in enumerate(nd):
        for i in range(m): a = (i / (m - 1) - .5) * arco + (f * .5) * arco / m; V, F, U, C = dedo(L * g.uniform(.92, 1.06), .0165 * g.uniform(.94, 1.05), 1.55 + .1 * g.normal(), sem * 40 + i + f * 20, -.55 + f * .62 + .06 * g.normal()); P.append((gira(V, T(.030 * math.cos(a), .030 * math.sin(a), f * .016, 0, 0, a)), F, U, C))
    V, F, U = bola(lambda u, v: ((.034 * np.sin(PI * v)) * np.cos(u) + .006, .040 * np.sin(PI * v) * np.sin(u), .010 + .016 * np.cos(PI * v)), 24, 12); P.append((V, F, U, np.tile((.5, .05, 0), (len(V), 1)))); return P
def m_penca(sem, **k): V, F, U, C = junta(penca(sem, **k), 'p'); return malha(f'penca_{sem}', V, F, mats()['banana'], U, C)
def m_cacho(sem=0, maos=6):      # cacho inteiro, talo na vertical, topo na origem
    g = rnd(sem); P = []; H = .10 + maos * .066
    for i in range(maos): z = -.13 - i * .066; k = 1.02 - .035 * i; [P.append((gira(V * k, T(0, 0, z, 0, 0, i * 2.4 + 1.2)), F, U, C)) for V, F, U, C in penca(sem * 9 + i, (9, 9), 3.7, .185)]
    V, F, U, C = junta(P, 'c'); nb = len(F); z = np.linspace(.10, -H - .13, 30); st = varre(np.stack([.006 * np.sin(z * 9), .005 * np.cos(z * 7), z], -1), circ(1, 14), .021 + .006 * np.sin(z * 74) ** 2 - .008 * ss(-H + .05, -H - .13, z), cima=(1, 0, 0)); V, F, U, C = junta([(V, F, U, C), st], 'c'); me = malha(f'cacho_{sem}', V, F, [mats()['banana'], mats()['talob']], U, C); me.polygons.foreach_set('material_index', [0] * nb + [1] * (len(F) - nb)); return me
def m_abacaxi(sem=0):
    g = rnd(sem); nu, nv = 150, 110; H, R = .165, .056; cent = []; ne = 118; passo = TAU / 2.618
    for i in range(ne): cent.append((i * passo % TAU, (i + .5) / ne))
    cent = np.array(cent)
    def pr(v): return R * np.sin(PI * np.clip(v * .94 + .03, 0, 1)) ** .42
    u = np.arange(nu) / nu * TAU; v = np.linspace(0, 1, nv + 1); U, W = np.meshgrid(u, v); du = np.abs(U[..., None] - cent[:, 0]); du = np.minimum(du, TAU - du) * pr(W)[..., None]; dz = (W[..., None] - cent[:, 1]) * H * .92; d = np.sqrt(du ** 2 + dz ** 2); o = np.sort(d, -1); k1 = o[..., 0]; bd = ss(0, .0055, o[..., 1] - k1); h = .0050 * bd * (1 - .25 * (k1 / .012) ** 2) + .0030 * np.exp(-(k1 / .0024) ** 2); r = pr(W) + h - .003; V = np.stack([r * np.cos(U), r * np.sin(U), H * (.5 - W)], -1).reshape(-1, 3); F = [(j * nu + i, (j + 1) * nu + i, (j + 1) * nu + (i + 1) % nu, j * nu + (i + 1) % nu) for j in range(nv) for i in range(nu)]; C = np.stack([bd, np.exp(-(k1 / .003) ** 2), bd * 0], -1).reshape(-1, 3); P = [(V, F, None, C)]; nb = len(F)
    for i in range(46):
        q = i / 46; l = .05 + .10 * math.sin(PI * min(1, q * .8 + .25)) * g.uniform(.8, 1.1); w = .017 * (1 - .45 * q); c = 1.5 * (1 - q) ** 1.2 + .12
        def f(s, t, l=l, w=w, c=c): a = 1.35 - .25 * (1 - q) - c * t; x = .012 * (1 - q) + l * t * np.cos(a); z = l * t * np.sin(a) * (1 - .25 * t * (1 - q)); y = (s * 2 - 1) * w / 2 * (1 - t ** 1.6) ** .8; return x + np.abs(s * 2 - 1) * -.004 * (1 - t), y + .0012 * np.sin(t * 30 + i) * t, z
        V, F, U = grade(4, 12, f); P.append((gira(V, T(0, 0, H * .47 + q * .016, 0, 0, i * 2.3999)), F, U, None))
    V, F, U, C = junta(P, 'a'); me = malha(f'abacaxi_{sem}', V, F, [mats()['abacaxi'], mats()['coroa']], U, C); me.polygons.foreach_set('material_index', [0] * nb + [1] * (len(F) - nb)); me['n_casca'] = (nv + 1) * nu; return me
def m_melancia(sem=0, meia=False):
    M = mats(); R = .125; e = (1, 1, 1.18); f = lambda u, v: tuple(R * e[i] * d * (1 + .012 * np.cos(10 * u) * np.sin(PI * v)) for i, d in enumerate((np.sin(PI * v) * np.cos(u), np.sin(PI * v) * np.sin(u), np.cos(PI * v))))
    if not meia: b = bola(f, 72, 48); t = talo((0, 0, R * 1.17), (0, 0, 1), .03, .003, (.3, .3, .12), .6); V, F, U, C = junta([b, t], ''); me = malha(f'melancia_{sem}', V, F, [M['melancia'], M['talo']], U, C); me.polygons.foreach_set('material_index', [0] * len(b[1]) + [1] * len(t[1])); return me
    b = bola(lambda u, v: f(u, .5 + v * .5), 72, 24); g = rnd(sem); nr = 26; r, u = np.meshgrid(np.linspace(0, 1, nr), np.arange(72) / 72 * TAU, indexing='ij'); z = .0012 * ondas(np.stack([r * np.cos(u), r * np.sin(u), 0 * r], -1), 9, sem) * (r < .97); V = np.stack([R * r * np.cos(u), R * r * np.sin(u), z], -1).reshape(-1, 3); F = [(j * 72 + i, (j + 1) * 72 + i, (j + 1) * 72 + (i + 1) % 72, j * 72 + (i + 1) % 72) for j in range(nr - 1) for i in range(72)]; C = np.stack([r, r, r], -1).reshape(-1, 3); S = []
    for k in range(46): q = R * math.sqrt(g.uniform(.16, .5)); a = round(g.uniform(0, 6)) * TAU / 6 + g.normal() * .28; v, ff, uu = bola(lambda u, v: (.0042 * np.sin(PI * v) * np.cos(u) * (1 - .3 * np.sin(PI * v) * np.cos(u)), .0026 * np.sin(PI * v) * np.sin(u), .0013 * np.cos(PI * v)), 12, 8); S.append((gira(v, T(q * math.cos(a), q * math.sin(a), .0006, 0, 0, a + g.normal() * .3)), ff, uu, None))
    V, F, U, C = junta([b, (V, F, None, C)] + S, ''); me = malha(f'meia_{sem}', V, F, [M['melancia'], M['polpa'], M['semente']], U, C); n0, n1 = len(b[1]), 72 * (nr - 1); me.polygons.foreach_set('material_index', [0] * n0 + [1] * n1 + [2] * (len(F) - n0 - n1)); return me
def m_uvas(sem=0, n=74):      # cacho pendurado pelo cabo na origem
    g = rnd(sem); P, pos = [], []; R = .0105
    for z in np.linspace(.035, .20, 16): r = .046 * math.sin(PI * min(1, ((z - .02) / .2) ** .7)) + .004; m = max(1, int(TAU * r / (R * 1.75))); [pos.append((r * math.cos(a) + g.normal() * .002, r * math.sin(a) + g.normal() * .002, -z + g.normal() * .003)) for a in np.arange(m) / m * TAU + z * 90]
    for i, p in enumerate(pos): k = R * g.uniform(.86, 1.12); V, F, U = bola(lambda u, v: (k * np.sin(PI * v) * np.cos(u), k * np.sin(PI * v) * np.sin(u), k * 1.12 * np.cos(PI * v)), 16, 12); P.append((V + p, F, U, None))
    nb = sum(len(p[1]) for p in P); P += [talo((0, 0, .03), (0, 0, -1), .16, .0022, (.30, .26, .10), .03)]; V, F, U, C = junta(P, ''); me = malha(f'uvas_{sem}', V, F, [mats()['uva'], mats()['talo']], U, C); me.polygons.foreach_set('material_index', [0] * nb + [1] * (len(F) - nb)); return me
