# O que a loja tem além do canto: mais hortaliça, embalagem com rótulo nosso, peças de feira
from frutas import *
import frutas as FR, subprocess, os
EMB = '/home/claude/azndgaf.github.io/campo/marca/embalagens/'; TMP = '/tmp/c/'
_fruta0 = FR.fruta
def mats2():
    M = mats()
    if 'repolho' in M: return M
    def liso(a, b, rug, bump=.0005, esc=50, pinta=None):
        def f(n):
            p = n.por_peca(); c = n.mist(lin(a), lin(b), n.faixa(n.ruido(13, p), .3, .7))
            if pinta: c = n.mist(c, lin(pinta), n.mat('MULTIPLY', n.faixa(n.ruido(48, p, 6), .60, .72), .6))
            return c, n.faixa(n.ruido(40, p), .3, .8, max(.05, rug - .06), rug + .12), n.relevo(n.ruido(esc, p, 4), bump, .5)
        return f
    for k, a in {'pim_verm': ('9a0c08', 'c4200e', .13), 'pim_amar': ('d8920a', 'eab41c', .13), 'pim_verde': ('1c4a12', '35701c', .14), 'berinjela': ('150716', '2a0d2a', .10), 'siciliano': ('dca80c', 'eccb28', .34)}.items(): M[k] = pele(k, liso(*a), sss=.06, Coat_Weight=.3, Coat_Roughness=.08)
    def cen(n): z = n.eixo(n.coord(), 2); p = n.por_peca(); r = n.ruido(6, n.mapa(p, (.2, .2, 22)), 4); c = n.mist(lin('c8500c'), lin('ea7a1c'), r); return n.mist(c, lin('5a3010'), n.mat('MULTIPLY', n.faixa(r, .62, .72), .55)), .5, n.relevo(r, .0016, .8)
    M['cenoura'] = pele('cenoura', cen)
    def pep(n): p = n.por_peca(); u = n.eixo(n.coord('UV'), 0); w = n.faixa(n.mat('SINE', n.mat('MULTIPLY', u, TAU * 9)), .3, 1); c = n.mist(lin('17380f'), lin('4f7a28'), n.mat('MULTIPLY', w, .7)); q = n.vor(75, p); return n.mist(c, lin('9aa860'), n.mat('MULTIPLY', n.faixa(q, .22, .05), .5)), .3, n.relevo(n.faixa(q, .4, 0), .0016, .8)
    M['pepino'] = pele('pepino', pep)
    M['chuchu'] = pele('chuchu', liso('7fa048', 'b0c468', .4, .0012, 60, '6a7a34')); M['beterraba'] = pele('beterraba', liso('3a0f1c', '6a2434', .6, .0012, 70, '5a4430')); M['doce'] = pele('doce', liso('5e2430', '8a4448', .65, .0016, 50, '4a3222'))
    def abo(n): u = n.eixo(n.coord('UV'), 0); g_ = n.faixa(n.mat('COSINE', n.mat('MULTIPLY', u, TAU * 11)), -1, .2); c = n.mist(lin('8a3a08'), lin('d0741a'), g_); p = n.por_peca(); c = n.mist(c, lin('5a6a2c'), n.mat('MULTIPLY', n.faixa(n.ruido(9, p, 5), .55, .7), .6)); return n.mist(c, lin('d8b070'), n.mat('MULTIPLY', n.faixa(n.ruido(40, p, 6), .62, .7), .4)), .42, n.relevo(n.ruido(35, p, 5), .0022, .6)
    M['abobora'] = pele('abobora', abo, sss=.02)
    def coc(n): p = n.por_peca(); c = n.mist(lin('5f7a24'), lin('9aa63a'), n.faixa(n.ruido(8, p), .35, .7)); return n.mist(c, lin('6a4a24'), n.mat('MULTIPLY', n.faixa(n.ruido(11, p, 6), .52, .68), .8)), .38, n.relevo(n.ruido(30, p, 5), .0015, .6)
    M['coco'] = pele('coco', coc, sss=.02)
    M['repolho'] = m_folha('repolho', '6f9a52', 'b9cf86', 'f0f3cf', .95, .0024); M['alface'] = m_folha('alface', '5f9a26', 'a8cc4a'); M['couve'] = m_folha('couve', '1f4a26', '3f7238', 'a8c486', .85, .0016); M['cheiro'] = m_folha('cheiro', '2c6a1c', '5a9632'); return M
MAIS = {'pim_verm': 'pim', 'pim_amar': 'pim', 'pim_verde': 'pim'}
def monta(nome, partes, ms, casca=0):      # partes: [(V, F, U, C, indice do material)]
    V, F, U, C = junta([p[:4] for p in partes], nome); me = malha(nome, V, F, ms, U, C); me.polygons.foreach_set('material_index', [p[4] for p in partes for _ in p[1]]); casca and me.__setitem__('n_casca', casca); return me
def fruta(tipo, sem=0):
    M = mats2(); g = rnd(sem * 13 + FR.hash_(tipo)); TL = M['talo']; dip = lambda t, k, w: k * np.exp(-(t / w) ** 2); nm = f'{tipo}_{sem}'
    def esf(R, ex, nu, nv, d=lambda u, t: 1, irr=.02):
        def f(u, v): t = PI * v; q = np.stack([np.sin(t) * np.cos(u), np.sin(t) * np.sin(u), np.cos(t)], -1); r = R * (1 + irr * ondas(q, 2.4, sem + 5, 5)) * d(u, t); return r * q[..., 0] * ex[0], r * q[..., 1] * ex[1], r * q[..., 2] * ex[2]
        return bola(f, nu, nv)
    def alonga(pr, L, R, k=.0, nu=30, nv=40, lob=0, nl=5):
        pr = curvo(pr, 6); s = np.linspace(0, 1, len(pr)); a0 = g.uniform(0, TAU)
        def f(u, v): r = np.interp(v, s, pr[:, 0]) * R * (1 + lob * np.cos(nl * u)); z = np.interp(v, s, pr[:, 1]) * L; w = 1 + .035 * ondas(np.stack([np.cos(u), np.sin(u), z * 25], -1), 1.6, sem); b = k * np.sin(PI * v); return r * np.cos(u) * w + b * math.cos(a0), r * np.sin(u) * w + b * math.sin(a0), L / 2 - z
        return bola(f, nu, nv)
    def cal(z, n, l, w, cor, inc=.2, cai=1.0): return [(lambda q: (gira(q[0], T(0, 0, z, 0, inc, i * TAU / n + g.normal() * .1)), q[1], q[2], np.tile(cor, (len(q[0]), 1)), 1))(folha(l, w, i, cai, .001, .3, 4, 7)) for i in range(n)]
    if tipo.startswith('pim_'):
        n = int(g.integers(3, 5)); b = esf(.039 * g.uniform(.93, 1.06), (1, 1, 1.18), 48, 34, lambda u, t: 1 + .075 * np.cos(n * u) * np.sin(t) ** .6 - dip(t, .36, .42) - dip(PI - t, .24, .34) * (1 - .4 * np.cos(n * u)) - .05 * np.cos(t) * -1, .03); q = talo((0, 0, .026), (g.normal() * .2, .1, 1), .032, .0046, (.13, .24, .05), .5, sem); return monta(nm, [(*b, None, 0), (*q, 1)] + cal(.028, 5, .015, .012, (.13, .24, .05), .1, .6), [M[tipo], TL], len(b[0]))
    if tipo == 'berinjela': L, R = .175, .036; b = alonga([(0, 0), (.42, .015), (.56, .10), (.70, .30), (.92, .56), (1, .78), (.72, .95), (.3, .995), (0, 1)], L, R, .012, 38, 42); return monta(nm, [(*b, None, 0), (*talo((0, 0, L / 2 - .002), (.2, 0, 1), .026, .0042, (.12, .20, .06), .6, sem), 1)] + cal(L / 2 + .002, 5, .038, .022, (.12, .20, .06), .35, 1.25), [M[tipo], TL], len(b[0]))
    if tipo == 'cenoura': L, R = .17, .0165; b = alonga([(0, 0), (.62, .004), (.95, .03), (1, .09), (.88, .35), (.66, .66), (.40, .90), (.16, .975), (.04, 1), (0, 1)], L, R, .004, 24, 44); return monta(nm, [(*b, None, 0)] + [(*talo((.004 * math.cos(a), .004 * math.sin(a), L / 2 - .003), (.25 * math.cos(a), .25 * math.sin(a), 1), g.uniform(.02, .05), .0022, (.14, .25, .07), .4, i), 1) for i, a in enumerate(np.arange(6) * 1.05)], [M[tipo], TL], len(b[0]))
    if tipo in ('pepino', 'doce'):
        L, R = (.19, .021) if tipo == 'pepino' else (.16, .031); b = alonga([(0, 0), (.45, .008), (.78, .06), (1, .25), (1, .5), (1, .75), (.75, .94), (.4, .992), (0, 1)] if tipo == 'pepino' else [(0, 0), (.2, .01), (.45, .12), (.95, .36), (1, .58), (.7, .82), (.25, .97), (0, 1)], L, R, .010, 30, 42, .02, 5); return monta(nm, [(*b, None, 0), (*talo((0, 0, L / 2 - .002), (0, 0, 1), .010, .0025, sem=sem), 1)], [M[tipo], TL], len(b[0]))
    if tipo == 'chuchu': b = alonga([(0, 0), (.4, .01), (.56, .12), (.78, .36), (1, .66), (.92, .86), (.55, .97), (.2, .955), (0, .93)], .115, .037, .003, 44, 36, .05, 5); return monta(nm, [(*b, None, 0), (*talo((0, 0, .056), (0, 0, 1), .010, .002, sem=sem), 1)], [M[tipo], TL], len(b[0]))
    if tipo == 'siciliano': b = esf(.028, (1, 1, 1.22), 34, 28, lambda u, t: 1 + dip(PI - t, .24, .17) + dip(t, .10, .2) - dip(t, .10, .09)); return monta(nm, [(*b, None, 0)], [M[tipo], TL], len(b[0]))
    if tipo == 'beterraba': b = esf(.036, (1, 1, .92), 36, 28, lambda u, t: 1 + dip(PI - t, .75, .13) + dip(t, .10, .2), .05); return monta(nm, [(*b, None, 0)] + [(*talo((.006 * math.cos(a), .006 * math.sin(a), .034), (.3 * math.cos(a), .3 * math.sin(a), 1), g.uniform(.03, .07), .0028, (.28, .03, .07), .3, i), 1) for i, a in enumerate(np.arange(7) * .9)], [M[tipo], TL], len(b[0]))
    if tipo == 'abobora': b = esf(.135 * g.uniform(.9, 1.08), (1, 1, .66), 110, 40, lambda u, t: 1 + (.075 * (np.abs(np.cos(5.5 * u)) ** .7) - .03) * np.sin(t) ** .5 - dip(t, .34, .42) - dip(PI - t, .2, .4)); return monta(nm, [(*b, None, 0), (*talo((0, 0, .045), (.3, .1, 1), .06, .011, (.22, .22, .09), .5, sem), 1)], [M[tipo], TL], len(b[0]))
    if tipo == 'coco': b = esf(.078, (.94, .94, 1.12), 44, 32, lambda u, t: 1 + .05 * np.cos(3 * u) * np.sin(t) - dip(t, .1, .2), .03); return monta(nm, [(*b, None, 0), (*talo((0, 0, .075), (0, 0, 1), .016, .009, (.30, .26, .13), .1, sem), 1)] + cal(.078, 5, .026, .022, (.33, .29, .15), .1, .9), [M[tipo], TL], len(b[0]))
    if tipo == 'repolho':
        P = []; R = .075; P.append((*bola(lambda u, v: (R * .95 * np.sin(PI * v) * np.cos(u), R * .95 * np.sin(PI * v) * np.sin(u), R * .86 * np.cos(PI * v)), 30, 20), None, 0)); nb = len(P[0][0])
        for i in range(9):
            a = i * 2.4; r0 = R * (.98 + .018 * i); ab = g.uniform(1.5, 1.9)
            def f(s, t, r0=r0, ab=ab, i=i): th = PI * .97 - t * 2.15; w = (s - .5) * ab * 1.5 * np.sin(PI * np.clip(t * .85 + .12, 0, 1)) ** .5; ab_ = ss(.72, 1, t) * (.05 + .028 * i) + ss(.30, .5, np.abs(s - .5)) * .05; r = r0 * (1 + ab_ + .02 * np.sin(s * 26 + i) * ss(.6, 1, t)); return r * np.sin(th) * np.cos(w), r * np.sin(th) * np.sin(w), r * .9 * np.cos(th)
            V, F, U = grade(16, 16, f); P.append((gira(V, T(rz=a)), F, U, None, 0))
        return monta(nm, P, [M[tipo]], nb)
    if tipo == 'alface':
        P = []; n = 30
        for i in range(n): q = i / n; l = .075 + .075 * q; V, F, U = folha(l, l * .95, i + sem * 50, .3 + 1.1 * q, .010 + .008 * q, .25, 12, 12); P.append((gira(V, T(0, 0, -.045 + .012 * (1 - q), 0, -1.35 + 1.0 * q, i * 2.4)), F, U, None, 0))
        return monta(nm, P, [M[tipo]])
    if tipo == 'couve':
        P = []
        for i in range(8): l = g.uniform(.24, .30); V, F, U = folha(l, l * .55, i + sem * 9, g.uniform(-.3, .5), .010, .22, 12, 20); Mx = T(-.05 + g.normal() * .008, g.normal() * .016, (i - 4) * .009, g.normal() * .4, g.normal() * .06, g.normal() * .16); P.append((gira(V, Mx), F, U, None, 0)); st = varre(gira(np.stack([np.linspace(-.11, l * .7, 10), np.zeros(10), -.002 - .004 * np.linspace(1, 0, 10)], -1), Mx), circ(1, 7), np.linspace(.0042, .0012, 10)); P.append((*st, np.tile((.33, .42, .18), (len(st[0]), 1)), 1))
        for k in range(2): a = np.linspace(0, TAU, 24); st = varre(np.stack([-.10 + k * .006 + 0 * a, .034 * np.cos(a), .040 * np.sin(a)], -1), circ(.002, 6)); P.append((*st, np.tile((.6, .5, .25), (len(st[0]), 1)), 1))
        return monta(nm, P, [M[tipo], TL])
    if tipo == 'cheiro':
        P = []
        for i in range(34):
            l = g.uniform(.14, .22); d = np.array([1, g.normal() * .20, g.normal() * .16]); p0 = np.array([-.10, g.normal() * .008, g.normal() * .008]); t = np.linspace(0, 1, 6)[:, None]; pt = p0 + d * l * t + np.array([0, 0, -.03]) * t * t; st = varre(pt, circ(.0011, 5)); P.append((*st, np.tile((.18, .34, .08), (len(st[0]), 1)), 1))
            for q in range(5): V, F, U = folha(.026, .020, q + i, .6, .004, .3, 4, 5); P.append((gira(V, Matrix.Translation(pt[-1 - (q > 2)]) @ T(0, 0, 0, g.normal() * .6, g.normal() * .6, (q - 2) * .7)), F, U, None, 0))
        a = np.linspace(0, TAU, 20); st = varre(np.stack([-.055 + 0 * a, .015 * np.cos(a), .015 * np.sin(a)], -1), circ(.0018, 6)); P.append((*st, np.tile((.7, .12, .08), (len(st[0]), 1)), 1)); return monta(nm, P, [M[tipo], TL])
    if tipo == 'pinha' : pass
    return _fruta0(tipo, sem)
# ---------------------------------------------------------------- embalagem
def arte(n):
    p = f'{TMP}art_{n}.png'
    if not os.path.exists(p): subprocess.run(['rsvg-convert', '-h', '700', EMB + n + '.svg', '-o', p], check=True)
    return p
MP = {}
def m_arte(n, rug=.35, amassa=.0012, met=0.):
    k = 'arte_' + n
    if k in MP: return MP[k]
    N = Nos(k); c = N.img(arte(n))[0]; p = N.por_peca(k=11); c = N.mist(c, lin('7a6a50'), N.mat('MULTIPLY', N.faixa(N.ruido(9, p, 6), .56, .78), .28)); a = N.ruido(17, p, 3); MP[k] = N.fim(c, N.faixa(N.ruido(30, p, 5), .3, .75, rug - .08, rug + .16), N.relevo(a, amassa, .7), Metallic=met); return MP[k]
def m_cor(h, rug=.35, met=0., transm=0.):
    k = f'pl_{h}_{rug}_{met}'
    if k in MP: return MP[k]
    N = Nos(k); p = N.por_peca(k=11); c = N.mist(lin(h), (0, 0, 0, 1), N.mat('MULTIPLY', N.ruido(12, p, 6), .22)); MP[k] = N.fim(c, N.faixa(N.ruido(30, p, 5), .3, .75, max(.04, rug - .08), rug + .14), N.relevo(N.ruido(22, p, 3), .0008, .6), Metallic=met); return MP[k]
def caixa(nm, art, w, h, d, cor, lado=None):
    V, F, U = almofada(w, d, h, .0035, 5); V = V.copy(); nf = len(F); P = []; V[:, 1] *= 1 + .02 * np.sin(PI * V[:, 2] / h)
    sub = [(q, abs(np.cross(V[q[1]] - V[q[0]], V[q[2]] - V[q[1]])[1]) / (np.linalg.norm(np.cross(V[q[1]] - V[q[0]], V[q[2]] - V[q[1]])) + 1e-12) > .9 and np.ptp(V[list(q), 2]) > h * .5 and np.ptp(V[list(q), 0]) > w * .5) for q in F]
    for sy in (-1, 1):
        def f(s, t, sy=sy): x = (s - .5) * w * .992; bo = np.sin(PI * np.clip(s, .0, 1)) ** .5 * np.sin(PI * np.clip(t, 0, 1)) ** .5; return x * -sy, sy * (d / 2 + .0002 + .0022 * bo + .0006 * ondas(np.stack([x, 0 * x, t * h], -1), 40, 3)), t * h * .985 + h * .0075
        q = grade(12, 14, f); P.append((*q, None, 0))
    P.insert(0, (V, F, U, None, 1)); return monta(nm, P, [m_arte(art), m_cor(cor)])
def saco(nm, art, w, h, d, cor, sem=1, rug=.25, franz=1):
    P = []
    for sy in (-1, 1):
        def f(s, t, sy=sy): e = np.sin(PI * np.clip(s, 0, 1)) ** .42 * (ss(-.01, .16, t) * ss(.945, .74, t)) ** .55; x = (s - .5) * w * (1 - .10 * e) * (1 + .05 * ss(.9, 1, t) * franz); q = np.stack([x, 0 * x + sy, t * h], -1); r = ondas(q, 30, sem) * .0035 + ondas(q, 75, sem + 1) * .0016; r2 = .0028 * np.sin(s * 60) * (ss(.86, .95, t) + ss(.12, .02, t)) * franz; return x * -sy, sy * (d / 2 * e + .0004) + (r * e + r2 * .6), t * h * (1 - .01 * np.cos(s * 9)) + 0 * s
        P.append((*grade(26, 34, f), None, 0))
    return monta(nm, P, [m_arte(art, rug, .0016)])
def garrafa(nm, art, pf, z0, z1, cor, tampa, zt, rt, ht=.022, rug=.12, n=44):
    pf = np.array(pf); P = [(*torno(curvo(pf, 5), n), None, 1)]; cs = curvo(pf, 8); k = lambda z: np.interp(z, cs[:, 1], cs[:, 0])
    from PIL import Image as IM; q = IM.open(arte(art)).size; arco = (z1 - z0) * q[0] / q[1] / k((z0 + z1) / 2); arco, c0 = (TAU, .28) if arco > 4.6 else (max(arco, 1.5), .5)
    def f(s, t): z = z0 + (z1 - z0) * t; r = k(z) + .0006; a = -PI / 2 + (s - c0) * arco; return r * np.cos(a), r * np.sin(a), z
    P.append((*grade(44, 8, f), None, 0)); P.append((*torno(curvo([(rt, zt - ht * .2), (rt * 1.06, zt), (rt * 1.06, zt + ht * .8), (rt * .9, zt + ht), (0, zt + ht)], 3), 26), None, 2)); return monta(nm, P, [m_arte(art), m_cor(cor, rug), m_cor(tampa, .3)])
def lata(nm, art, r, h):
    P = [(*torno([(0, .006), (r * .6, .005), (r * .74, .0), (r * .82, .003), (r, .014)], 40), None, 1)]
    def f(s, t): a = -PI / 2 + (s - .28) * TAU; return r * np.cos(a), r * np.sin(a), .014 + (h - .030) * t
    P.append((*grade(44, 3, f), None, 0)); P.append((*torno(curvo([(r, h - .016), (r * .93, h - .008), (r * .84, h - .002), (r * .83, h), (r * .80, h - .001), (r * .78, h - .005), (0, h - .005)], 3), 40), None, 1)); a = np.linspace(0, TAU, 18); P.append((*varre(np.stack([.008 * np.cos(a), .005 + .011 * np.sin(a), h - .0032 + 0 * a], -1), circ(.0013, 6)), None, 1)); return monta(nm, P, [m_arte(art, .26, .0002, .35), m_cor('b9bab6', .22, 1.)])
def conserva(nm, art, r, h):
    P = [(*torno(curvo([(0, .003), (r * .9, .003), (r, 0), (r, .005), (r * .97, .008), (r * .97, h - .008), (r, h - .005), (r, h), (r * .93, h - .001), (r * .92, h - .004), (0, h - .004)], 3), 44), None, 1)]
    def f(s, t): a = -PI / 2 + (s - .28) * TAU; rr = r * .975 + .0006 * np.sin(t * 40) ** 2; return rr * np.cos(a), rr * np.sin(a), .009 + (h - .018) * t
    P.append((*grade(44, 12, f), None, 0)); return monta(nm, P, [m_arte(art, .5, .0006), m_cor('b0aea6', .3, 1.)])
def pote(nm, art, r, h, cor):
    P = [(*torno(curvo([(0, 0), (r * .80, 0), (r * .86, .004), (r * .97, h * .78), (r * 1.02, h * .79), (r * 1.03, h * .95), (r * .96, h), (r * .92, h - .002), (0, h - .002)], 4), 48), None, 1)]; a = np.arange(40) / 40 * TAU; V = np.stack([r * .9 * np.cos(a), r * .9 * np.sin(a), 0 * a + h - .0012], -1); P.append((V, [tuple(range(40))], np.stack([.5 + .5 * np.cos(a), .5 + .5 * np.sin(a)], -1), None, 0))
    def f(s, t): b = -PI / 2 + (s - .5) * 2.2; z = h * (.10 + .64 * t); rr = r * (.86 + .11 * z / (h * .78)) + .0007; return rr * np.cos(b), rr * np.sin(b), z
    q = grade(18, 4, f); P.append((q[0], q[1], q[2] * (1, .52) + (0, .24), None, 0)); return monta(nm, P, [m_arte(art, .3, .0004), m_cor(cor, .3)])
B2 = [(0, .006), (.030, .002), (.044, .006), (.049, .02), (.049, .09), (.046, .10), (.0485, .11), (.0485, .20), (.046, .21), (.0475, .225), (.040, .262), (.024, .292), (.0145, .302), (.0140, .318)]
PROD = {  # id: (nome, massa, fazedor)
 'arroz_5kg': ('Arroz Dois Compadres 5 kg', 5.03, lambda n, i: saco(n, 'arroz', .26, .37, .11, '', i)), 'acucar_5kg': ('Açúcar 5 kg', 5.03, lambda n, i: saco(n, 'acucar-5', .23, .33, .11, '', i + 3)),
 'refrigerante_2l': ('Refrigerante 2 L', 2.13, lambda n, i: garrafa(n, 'cola-2l' if i % 2 else 'guarana-2l', B2, .112, .198, '1a0d08' if i % 2 else '3a1a08', '6a1a14', .312, .0145)),
 'papel_higienico': ('Papel higiênico', .45, lambda n, i: saco(n, 'papel-hig', .30, .21, .21, '', i, .3)), 'feijao_kg': ('Feijão 1 kg', 1.01, lambda n, i: saco(n, 'feijao', .13, .19, .065, '', i)), 'farinha_trigo_kg': ('Farinha de trigo 1 kg', 1.01, lambda n, i: caixa(n, 'farinha', .11, .17, .075, 'e9e3d4')),
 'sabao_po_kg': ('Sabão em pó 1 kg', 1.05, lambda n, i: caixa(n, 'sabao-po', .16, .24, .07, '2f61b0')), 'agua_sanitaria': ('Água sanitária 1 L', 1.08, lambda n, i: garrafa(n, 'agua-sanitaria', [(0, .004), (.034, .002), (.040, .008), (.041, .10), (.040, .17), (.032, .205), (.018, .232), (.014, .24), (.014, .25)], .05, .15, 'e9efe9', '2a5aa0', .246, .0145)),
 'cafe_po_500': ('Café 500 g', .51, lambda n, i: caixa(n, 'cafe-500', .115, .175, .065, '2a1a14')), 'macarrao_500': ('Macarrão 500 g', .505, lambda n, i: saco(n, 'macarrao-500', .10, .28, .045, '', i, .2)),
 'detergente': ('Detergente', .54, lambda n, i: garrafa(n, 'detergente', [(0, .004), (.026, .002), (.031, .008), (.032, .08), (.030, .14), (.020, .172), (.011, .185), (.010, .19)], .035, .125, '7fb06a', 'd8d8d0', .186, .010, .026)), 'amaciante_2l': ('Amaciante 2 L', 2.09, lambda n, i: garrafa(n, 'amaciante', [(0, .004), (.052, .002), (.060, .010), (.061, .10), (.058, .19), (.045, .235), (.024, .258), (.022, .27)], .06, .17, '9cc3e6', '2a4f8a', .266, .023, .03)),
 'extrato_tomate': ('Extrato de tomate', .39, lambda n, i: conserva(n, 'extrato', .037, .105)), 'oleo_900': ('Óleo de girassol 900 ml', .85, lambda n, i: garrafa(n, 'oleo', [(0, .005), (.034, .002), (.039, .008), (.039, .11), (.0365, .12), (.039, .13), (.038, .19), (.026, .228), (.014, .245), (.013, .258)], .022, .105, 'c99a1c', 'd8a51c', .254, .0135)),
 'sabao_barra': ('Sabão em barra', .541, lambda n, i: caixa(n, 'sabao-barra', .20, .055, .07, '2f61b0')), 'multiuso': ('Multiuso', .54, lambda n, i: garrafa(n, 'multiuso', [(0, .004), (.028, .002), (.033, .008), (.033, .12), (.028, .16), (.014, .195), (.013, .21)], .035, .13, '2f7a55', 'e2e2da', .206, .0135)),
 'biscoito_maisena': ('Biscoito maisena', .2, lambda n, i: caixa(n, 'bolacha', .165, .06, .055, 'e2d2b0')), 'biscoito_recheado': ('Biscoito recheado', .14, lambda n, i: caixa(n, 'recheado', .21, .058, .055, 'c2487a')), 'pao_de_forma': ('Pão de forma', .5, lambda n, i: saco(n, 'pao-forma', .25, .125, .11, '', i, .3)), 'ovos_duzia': ('Ovos, dúzia', .71, lambda n, i: caixa(n, 'ovos', .25, .07, .11, 'c9b892')),
 'agua_500': ('Água 510 ml', .53, lambda n, i: garrafa(n, 'agua', [(0, .004), (.026, .002), (.032, .008), (.032, .06), (.0305, .07), (.032, .08), (.032, .14), (.026, .175), (.013, .198), (.012, .208)], .085, .135, 'cfe2ea', '2a6aa8', .204, .0125, .016, .06)),
 'cerveja_lata': ('Cambuci lata', .367, lambda n, i: lata(n, 'cerveja', .033, .122)), 'refrigerante_lata': ('Refrigerante lata', .377, lambda n, i: lata(n, 'guarana' if i % 2 == 0 else 'cola', .033, .122)), 'leite_litro': ('Leite 1 L', 1.06, lambda n, i: caixa(n, 'leite', .07, .20, .07, 'f0efe8')), 'margarina_250': ('Margarina 250 g', .265, lambda n, i: pote(n, 'margarina', .047, .062, 'e0b52c')), 'manteiga_200': ('Manteiga 200 g', .215, lambda n, i: pote(n, 'manteiga', .043, .060, 'd9a62a')),
 'salgadinho': ('Salgadinho', .06, lambda n, i: saco(n, 'salgadinho' if i % 2 else 'salgadinho-cebola', .17, .23, .048, '', i, .16)), 'cerveja_600': ('Cerveja 600 ml', 1.1, lambda n, i: garrafa(n, 'cerveja-600', [(0, .008), (.026, .003), (.036, .006), (.0365, .03), (.0365, .15), (.034, .175), (.020, .21), (.0145, .245), (.0135, .272)], .05, .125, '2a1406', 'a88a3a', .268, .0140, .012, .06))}
