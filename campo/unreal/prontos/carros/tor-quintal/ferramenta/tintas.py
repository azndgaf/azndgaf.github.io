# A tinta de cada material, por ponto 3D: base, sujeira, gasto e relevo em mm.
import numpy as np; from sdf import *; from ruido import *; from scipy import ndimage as nd
C = lambda *a: np.array(a, 'f4')
def mix(a, b, t): t = np.clip(np.asarray(t), 0, 1)[..., None]; return a * (1 - t) + b * t
PO = C(.36, .315, .245); SEM = 5
def cheio(p, c): return np.broadcast_to(C(*c), (len(p), 3)).copy()
def carimba(d, p, n, c, h, r, me, lz):
    M = d['M']; q = em(p, M); nz = n @ M[:3, 2].astype('f4'); m = (np.abs(q[:, 0]) < d['w'] / 2) & (np.abs(q[:, 1]) < d['h'] / 2) & (np.abs(q[:, 2]) < d['prof']) & (nz > .25)
    if not m.any(): return c, h, r, me, lz
    I = d['img']; H, W = I.shape[:2]; u = (q[m, 0] / d['w'] + .5) * W - .5; v = (.5 - q[m, 1] / d['h']) * H - .5; k = max(1., W / d['w'] / 9000); J = I if k < 1.3 else np.stack([nd.gaussian_filter(I[..., i], k * .42) for i in range(4)], -1); S = np.stack([nd.map_coordinates(J[..., i], [v, u], order=1, mode='nearest') for i in range(4)], -1); a = S[:, 3]; cc = np.clip(S[:, :3], 0, 1) ** 2.2
    g_ = np.zeros(m.sum(), 'f4')
    for x_, y_, R_ in d.get('gasta', []): g_ = np.maximum(g_, np.exp(-(L_(q[m, 0] - x_, q[m, 1] - y_) / R_) ** 2))
    a = a * (1 - np.clip(1.25 * g_ * sg(-1.2, .8, fbm(p[m], .0035, 71, 3)), 0, .92))
    # simbolo so some onde o dedo passa
    c = c.copy(); c[m] = mix(c[m], cc, a) if not d.get('papel') else c[m] * cc / .86
    if d.get('rel'): h = h.copy(); h[m] += a * d['rel']; r = r.copy(); r[m] = r[m] * (1 - a) + .32 * a
    if d.get('brilho') and d['brilho'] >= 1: lz = lz.copy(); lz[m] = np.maximum(lz[m], (C(*d['luz']) if d.get('luz') else cc) * a[:, None] * .5 * (cc.max(1, keepdims=True) > .02))
    return c, h, r, me, lz
def grao(p, tam=.0011, f=.045, sem=3): k = celula(p, tam, sem); return f * (sg(.0, .22, k[:, 1] - k[:, 0]) - .6 + .3 * k[:, 2])
def poeira(E, forca=1., sem=9):
    p, nw, ao = E['w'], E['nw'], E['ao']; n1 = fbm(p, .035, sem, 5, .6); n2 = fbm(p, .0016, sem + 1, 3, .7); cima = sg(.25, .95, nw[:, 2]); canto = sg(.62, .22, ao) * sg(-.2, .5, nw[:, 2]) + .8 * E['conc'] * sg(-.4, .3, nw[:, 2])
    return np.clip((cima * sg(-2.4, 2.4, n1) * .36 + canto * .8) * (.65 + .35 * sg(-1, 1, n2)) * forca, 0, .9)
def riscos(p, n, lista, sem, comp=(.01, .05), larg=.00022):
    """riscos finos espalhados em volta de pontos: lista de (centro, raio, quantos)"""
    r = np.random.default_rng(sem); o = np.zeros(len(p), 'f4')
    for c, R, k in lista:
        for _ in range(k):
            a = A(*c) + r.normal(0, R, 3).astype('f4'); d = r.standard_normal(3).astype('f4'); d /= np.linalg.norm(d); L = r.uniform(*comp); m = np.where((np.abs(p - a) < L).all(1))[0]
            if len(m): q = p[m] - a; t = np.clip(q @ d, -L / 2, L / 2); e = np.linalg.norm(q - t[:, None] * d - (n[m] * ((q - t[:, None] * d) * n[m]).sum(1, keepdims=True)), axis=1); w = larg * r.uniform(.5, 1.6); o[m] = np.maximum(o[m], sg(w, w * .3, e) * r.uniform(.35, 1) * (1 - (np.abs(t) * 2 / L) ** 4) * (np.abs((q * n[m]).sum(1)) < .012))
    return o
def plast(E, base, claro=.0, gr=.0011, fg=.045, rug=.56, po=1., gasto=.35, risc=(), sem=3, var=.12):
    p, w = E['p'], E['w']; c = cheio(p, base) * (1 + var * .5 * fbm(w, .09, sem + 20, 4) + .05 * fbm(w, .0012, sem + 21, 2))[:, None]; h = grao(p, gr, fg, sem); q = E['conv'] * sg(-.6, 1.2, fbm(w, .018, sem + 22, 4)); liso = sg(.25, .8, q) * gasto; c = mix(c, c * 1.5 + .035, liso); h = h * (1 - .8 * liso); r = rug + (.015 if E.get('calmo') else .04) * fbm(w, .05, sem + 23, 4) - .22 * liso + .05 * fbm(w, .004, sem + 24, 2)
    eng = sg(-.1, 1.6, fbm(w, .11, sem + 25, 5)) ; r = r - (.025 if E.get('calmo') else .07) * eng; k = riscos(p, E['n'], risc, sem) if risc else 0
    if risc: c = mix(c, c * 1.6 + .07, k * .75); h = h - .05 * k; r = r + .12 * k
    d = poeira(E, po, sem + 9); c = mix(c, PO, d); r = r + (.93 - r) * np.minimum(1, d * 1.5); c = c * (.55 + .45 * np.clip(E['ao'] * 1.5, 0, 1))[:, None]; return c, h, np.clip(r, .12, .98), 0 * r
def metal(E, base, rug, sujo=.5, sem=40, esc=.0):
    p, w = E['p'], E['w']; c = cheio(p, base) * (1 + .05 * fbm(w, .01, sem, 3))[:, None]; n = fbm(w, .008, sem + 1, 5, .65); m = np.ones(len(p), 'f4'); f = sg(.5, 1.5, n + 1.2 * E['conc'] + (1 - E['ao']) * .8) * sujo; c = mix(c, C(.09, .06, .04), f); m = m * (1 - f); r = rug + .10 * np.clip(fbm(w, .003, sem + 2, 4), -1, 2) * .5 + .4 * f; return c, -.02 * f + .004 * fbm(p, .0008, sem + 3, 2), np.clip(r, .06, .95), m
def trama(a, b, fio, sem):
    """tecido plano: fio de urdume e de trama se cruzando; devolve altura 0..1, qual fio aparece e o numero do fio"""
    u, v = a / fio, b / fio; i, j = np.floor(u), np.floor(v); fu, fv = u - i - .5, v - j - .5; cruz = ((i + j) % 2) == 0; hu = np.sqrt(np.clip(1 - (fu * 2.05) ** 2, 0, 1)) * (.62 + .38 * np.cos(fv * np.pi) * np.where(cruz, 1, -1)); hv = np.sqrt(np.clip(1 - (fv * 2.05) ** 2, 0, 1)) * (.62 + .38 * np.cos(fu * np.pi) * np.where(cruz, -1, 1)); up = hu > hv
    rng = np.random.default_rng(sem); tu, tv = rng.random(4096).astype('f4'), rng.random(4096).astype('f4'); fio_n = np.where(up, tu[i.astype(int) % 4096], tv[j.astype(int) % 4096]); torc = np.sin(np.where(up, fu * 9 + v * 11, fv * 9 + u * 11)); return np.maximum(hu, hv) + .05 * torc, up, fio_n, i, j
def ponto(s, t, per=.0052, larg=.00055, comp=.62, sulco=1.):
    """costura de maquina: s atravessa, t acompanha. devolve (fio, altura mm, sulco mm)"""
    k = ((t / per) % 1) - .5; f = L_(np.maximum(np.abs(k) - comp / 2 + .09, 0) * per, s) ; fio = sg(larg * 1.05, larg * .6, f); alt = .42 * np.sqrt(np.clip(1 - (f / larg) ** 2, 0, 1)) * fio; furo = np.exp(-(((np.abs(k) - .5) * per / .0006) ** 2 + (s / .0006) ** 2)); return fio, alt, -.35 * np.exp(-(s / .0013) ** 2) * sulco - .5 * furo
def tecido(q, E):
    import banco as bc
    p, w, n = E['p'], E['w'], E['n']; pp = q['papel_']; u, v, z = p[:, 0], p[:, 1], p[:, 2]; au = np.abs(u); N = len(p); an = np.abs(n)
    # direcao do pano: eixo dominante
    ax = np.argmax(an * C(1., 1.02, 1.01), 1); ce = vv = ww = None; T2 = False; a = np.where(ax == 0, v, u); b = np.where(ax == 2, v, z); b = np.where((ax == 1), z, b)
    dist = p + .0012 * np.stack([fbm(p, .03, 61, 3), fbm(p, .03, 62, 3), 0 * u], 1); a = a + .0010 * fbm(p, .035, 61, 3); b = b + .0010 * fbm(p, .035, 62, 3)
    if pp.endswith('_t'):
        ce = np.abs(au - .315); T2 = pp == 'assento_t'; vv = v - .745 if T2 else z; ww = z - .392 if T2 else -v; cen = (sg(.1802, .1798, ce) * sg(-.2005, -.1995, vv) * (ww > .02)) if T2 else sg(.1762, .1758, ce) * (v < -.01) * sg(.4905, .4895, z); frente = cen > -1; a = np.where(ax == 0, v, u); b = np.where(ax == 2, v, z); lim = .1865 if T2 else .1825
    elif pp == 'assento': cen = sg(.1582, .1578, au) * sg(-.2285, -.2275, v) * (z > .02); frente = z > .015; comp_ = v
    elif pp == 'encosto': lc = .152 - .018 * sg(.28, .62, z); cen = sg(lc + .0002, lc - .0002, au) * sg(.5404, .5396, z) * (v < -.01); frente = v < 0; comp_ = z
    else: cen = np.zeros(N, 'f4'); frente = v < .004; comp_ = u
    H1, up, fn, i, j = trama(a, b, .00165, 5); H2, up2, fn2, i2, j2 = trama(a, b, .00105, 6)
    # centro: mescla cinza com os dois riscos da marca em azul; aba: malha escura fechada
    cc = mix(cheio(p, (.060, .066, .074)), C(.135, .142, .150), .55 * fn + .25 * (up > 0)); X_, Y_ = a / .034, b / .026; X_ = X_ + .5 * (np.floor(Y_) % 2); fx, fy = X_ % 1 - .5, Y_ % 1 - .5; mot = np.zeros(N, 'f4')
    for s in (-1, 1): mot = np.maximum(mot, (np.abs(fx - .32 * fy - s * .085) < .040) * (np.abs(fy) < .24))
    cc = mix(cc, mix(cheio(p, (.045, .135, .235)), C(.11, .25, .37), fn), mot * .85 * (.6 + .4 * up)); ca = mix(cheio(p, (.030, .031, .034)), C(.062, .063, .067), .7 * fn2 + .2 * up2); c = mix(ca, cc, cen); h = np.where(cen > .5, .30 * H1, .16 * H2); r = np.full(N, .90, 'f4')
    c = c * (1 + .10 * fbm(w, .05, 63, 4))[:, None]; fio = np.zeros(N, 'f4')
    def costura(s, t, cor=(.17, .175, .18)):
        nonlocal c, h, r, fio
        m = np.abs(s) < .004; f, al, su = ponto(s, t); f = f * m; c = mix(c * (1 - .45 * np.exp(-(s / .0011) ** 2) * m)[:, None], C(*cor), f); h = np.where(m, h * (1 - f) + al + su, h); r = r - .25 * f; fio = np.maximum(fio, f)
    if pp == 'assento':
        T_ = z > .02; costura(np.where(T_, au - .1645, 9), v); costura(np.where(T_ & (au < .158), v + .2345, 9), u); costura(np.where((np.abs(z + .012) < .02), z + .0055, 9), np.where(au > .2, v, u))
    if pp.endswith('_t'): costura(np.where(ww > .015, ce - lim, 9), vv); costura(np.where((ww > .015) & (ce < .176), (vv + .2065) if T2 else (z - .4965), 9), u)
    if pp == 'encosto': costura(np.where(frente, au - lc - .0065, 9), z); costura(np.where(frente & (au < lc), z - .5465, 9), u); costura(np.where((v > .03), cx2(u, z - .24, .165, .13, .02) + .006, 9), np.where(np.abs(z - .24) > .12, u, z))
    if pp == 'cabeca': costura(np.where(np.abs(v - .004) < .012, v + .0025, 9), np.where(np.abs(z) > .06, u, z))
    # pano gasto: brilho onde senta, bolinha, mancha de cafe, poeira na dobra
    uso = (np.exp(-(u / .15) ** 2 - ((v - .05) / .16) ** 2) * (n[:, 2] > .3) if pp == 'assento' else np.exp(-(u / .13) ** 2 - ((z - .38) / .16) ** 2) * (v < 0) if pp == 'encosto' else np.exp(-((ce) / .12) ** 2 - ((vv - (.02 if pp == 'assento_t' else .25)) / .16) ** 2) * .4 if pp.endswith('_t') else 0 * u); c = mix(c, c * 1.35 + .012, uso * sg(-1, 1.2, fbm(p, .03, 64, 4)) * .7); h = h * (1 - .35 * uso)
    kb = celula(p, .0062, 65); bol = sg(.17, .06, kb[:, 0]) * (kb[:, 2] > .62) * (.25 + uso) * sg(-.2, .8, fbm(p, .02, 66, 3)); c = mix(c, C(.20, .20, .205), bol * .6 * (1 - fio)); h = h + .28 * bol
    man = 0 * u
    if pp == 'assento': d = L_(u - (.055 if q['ras'] else -.06), v + .10) + .010 * fbm(p, .02, 67, 4); man = sg(.052, .046, d) * .28 + np.exp(-((d - .049) / .0022) ** 2) * .45; man = man * (z > 0) * (.8 if q['ras'] else 1.); c = mix(c, c * .45 + C(.040, .022, .010), man)
    quina = E['conv'] * sg(-.4, 1., fbm(p, .012, 68, 4)); c = mix(c, c * 1.5 + .03, sg(.12, .5, quina) * .4)
    if pp == 'assento' and q['ras']:
        k, s, vv = bc.rasgo(p); lado = (u > .12) & (z > -.04); esp = sg(1.015, .985, k) * lado; ce = celula(p, .0019, 70); cg = celula(p, .0052, 72); n4 = fbm(p, .010, 73, 5)
        fo = mix(cheio(p, (.50, .285, .070)), C(.78, .56, .22), sg(-1.1, 1.2, n4)); fo = mix(fo, C(.30, .145, .035), sg(.38, .12, ce[:, 0]) * .75 + .35 * sg(.30, .10, cg[:, 0])); fo = mix(fo, C(.13, .085, .045), sg(.72, .98, k) * .8); hf = .55 * sg(.05, .55, ce[:, 0]) + .8 * sg(.1, .6, cg[:, 0]) + .25 * fbm(p, .0008, 74, 2)
        c = mix(c, fo, esp); h = h * (1 - esp) + hf * esp; r = r * (1 - esp) + .97 * esp
        an_ = np.arctan2(s / .0215, (v + .05) / .066); fr = sg(.90, 1.0, k + .10 * np.sin(an_ * 90 + 6 * fbm(p, .004, 75, 2))) * sg(1.13, 1.05, k) * lado; ff = (np.sin(an_ * 230 + 3 * fbm(p, .003, 76, 2)) > .1); c = mix(c, C(.30, .30, .30), fr * ff * .75); h = h + .30 * fr * ff
        g2 = np.exp(-((k - 1.22) / .16) ** 2) * lado * (1 - esp); c = mix(c, c * .6 + C(.03, .022, .012), g2 * .55)
        fen = np.exp(-(s / .0016) ** 2) * sg(-.200, -.192, v) * sg(-.108, -.116, v) * lado; c = mix(c, C(.42, .25, .07), fen * .7)
    d = poeira(E, .55, 77) * (1 - .4 * uso); c = mix(c, PO * .8, d * .8); mg = celula(p, .021, 78); mi_ = sg(.055, .035, mg[:, 0]) * (mg[:, 2] > .7 - .35 * sg(.05, .3, E['conc'])) * (n[:, 2] > .4) * pp.startswith('assento'); c = mix(c, C(.52, .43, .30), mi_ * .8); h = h + .4 * mi_
    c = c * (.45 + .55 * np.clip(E['ao'] * 1.35, 0, 1))[:, None]; return c, h, np.clip(r, .3, .98), 0 * r
def pele(q, E):
    m = q['mat']; p, w = E['p'], E['w']; N = len(p); x, y, z = p.T
    if q['atlas'].startswith(('lata', 'roda')) or m == 'emblema':
        import tintas_fora as tf; s = tf.pele(q, E)
        if s is not None: return s
    if q['atlas'] == 'cofre':
        import tintas_cofre as tc; s = tc.pele(q, E)
        if s is not None: return s
    if m == 'tecido': return tecido(q, E)
    if m == 'plastico_cima':
        c, h, r, me = plast(E, (.036, .037, .039), gr=.0013, fg=.060, rug=.60, po=1.25, risc=[((-.3, -.62, .93), (.15, .02, .03), 14), ((.12, -.6, .9), (.05, .01, .02), 10)], sem=3)
        sol = sg(-.68, -.86, w[:, 1]) * sg(.3, .9, E['nw'][:, 2]); c = mix(c, C(.085, .076, .070), sol * .55)   # o sol desbotou perto do vidro
        t = w[:, 0] + .16; lin = w[:, 1] + .735 + .020 * np.sin(t * 38) + .006 * fbm(w, .012, 91, 4); tr = np.exp(-(lin / .00055) ** 2) * sg(-.155, -.12, t) * sg(.07, .02, t) * (E['nw'][:, 2] > .5); lin2 = t + .02 + .4 * (w[:, 1] + .735) + .005 * fbm(w, .010, 92, 4); tr = np.maximum(tr, np.exp(-(lin2 / .00045) ** 2) * sg(-.775, -.765, w[:, 1]) * sg(-.735, -.742, w[:, 1]) * (E['nw'][:, 2] > .5)); c = mix(c, C(.006, .006, .006), tr); h = h - .7 * tr + .12 * np.exp(-(lin / .004) ** 2) * sg(-.155, -.12, t) * sg(.07, .02, t); ve = L_(w[:, 0] - .055, (w[:, 1] + .735) * 1.05); up = E['nw'][:, 2] > .6; an = (sg(.0345, .0335, ve) - .75 * sg(.0305, .0295, ve)) * up; c = mix(c, C(.018, .018, .019), an * .85); r = np.where(an > .3, .38, r); h = h - .03 * an; res = np.exp(-((ve - .0350) / .0012) ** 2) * up * sg(-.3, .8, fbm(w, .004, 502, 3)); c = mix(c, C(.30, .28, .24), res * .7)   # onde morou a ventosa do suporte de celular
        dob = sg(.10, .5, E['conc']) + .7 * sg(.852, .8475, w[:, 2]); c = mix(c, PO, np.clip(dob, 0, 1) * .55 * (.7 + .3 * fbm(w, .003, 503, 3))); return c, h, r, me
    if m == 'plastico_cima2': return plast(E, (.034, .035, .037), gr=.0011, fg=.045, rug=.58, po=.9, risc=[((.055, -.02, -.158), (.012, .014, .012), 70), ((.055, -.03, -.13), (.012, .015, .02), 26)], sem=4)
    if m == 'plastico_baixo':
        c, h, r, me = plast(E, (.150, .147, .137), gr=.0012, fg=.055, rug=.60, po=.9, gasto=.25, sem=6, risc=[((.17, -.62, .66), (.06, .03, .05), 30), ((-.38, -.6, .72), (.10, .02, .05), 24), ((.0, -.30, .42), (.05, .1, .01), 30), ((.40, -.66, .64), (.08, .04, .04), 24)])
        chute = sg(.4, 1.5, fbm(w * C(1, 1, 2.5), .03, 95, 4)) * sg(.36, .24, w[:, 2]); c = mix(c, C(.05, .043, .035), chute * .7); mao = np.exp(-L_(w[:, 0] + .385, (w[:, 2] - .766) * 1.6) ** 2 / .07 ** 2) * (w[:, 1] > -.7); c = c * (1 - .28 * mao * sg(-1, 1, fbm(w, .02, 96, 4)))[:, None]; r = r - .16 * mao; return c, h, r, me
    if m == 'plastico_prata':
        c, h, r, me = plast(E, (.285, .285, .278), gr=.0010, fg=.010, rug=.42, po=.8, gasto=0., sem=8); q_ = E['conv'] + .10 * fbm(w, .006, 101, 4) + .06 * fbm(w, .03, 102, 3); u, v = p[:, 0], p[:, 1]
        toque = np.exp(-L_(u + .083, v - .062) ** 2 / .012 ** 2) + .8 * np.exp(-L_(u - .035, v + .078) ** 2 / .016 ** 2) + .7 * np.exp(-L_(u + .035, v + .078) ** 2 / .014 ** 2); ga = sg(.50, .56, 0 * q_ + .06 * fbm(w, .004, 104, 4) + .62 * toque * sg(-.6, .8, fbm(w, .007, 103, 4))); c = mix(c, C(.040, .040, .042), ga); h = h - .05 * ga; r = r + .14 * ga; k = riscos(p, E['n'], [((0, .02, 0), (.07, .02, .002), 26), ((0, -.085, 0), (.06, .02, .01), 26)], 12, (.006, .03)); c = mix(c, C(.09, .09, .09), k * .7); return c, h, r, me
    if m == 'plastico_dentro': return plast(E, (.055, .055, .056), rug=.7, po=1.3, sem=10)
    if m in ('plastico_miudo', 'plastico_pad'):
        E['calmo'] = m == 'plastico_pad'
        c, h, r, me = plast(E, (.026, .0265, .028), gr=.0007, fg=.018 if m == 'plastico_miudo' else .05, rug=.50, po=.75 if m == 'plastico_miudo' else .06, gasto=.6 if m == 'plastico_miudo' else 0, sem=11 + len(q['nome']) % 7)
        if q['nome'].startswith('clima_') and q['nome'] not in ('clima_ac', 'clima_recircula') or q['nome'] in ('luz_botao',): ri = (np.abs(p[:, 0]) < .0009) * (p[:, 1] > .006) * (E['n'][:, 2] > .5); c = mix(c, C(.80, .79, .75), ri * .9)
        if m == 'plastico_pad': u, v = p[:, 0], p[:, 1]; k = sg(.02, .06, v + .3 * np.abs(u)); r = r - .06 * k; c = mix(c, c * 1.4 + .01, .25 * k)
        if q['nome'].startswith('difusor'): fr = np.clip(sg(.15, .6, E['conc']) + .8 * sg(.55, .25, E['ao']) + .5 * sg(.3, .9, E['nw'][:, 2]), 0, 1) * (.75 + .25 * fbm(w, .0018, 504, 3)); c = mix(c, C(.33, .295, .235), fr * .62); r = r + .35 * fr; h = h + .05 * fr
        return c, h, r, me
    if m == 'volante':
        E['calmo'] = True
        c, h, r, me = plast(E, (.034, .034, .035), gr=.0013, fg=.09, rug=.68, po=.34, gasto=.2, sem=15); u, v = p[:, 0], p[:, 1]; R = L_(u, v); a = np.degrees(np.arctan2(v, u)); g = sg(.150, .172, R) * (np.exp(-((a - 118) / 26) ** 2) + .75 * np.exp(-((a - 38) / 20) ** 2) + .4 * np.exp(-((a - 178) / 22) ** 2)); g = np.clip(g * (1 + .16 * fbm(p, .012, 111, 5)), 0, 1.3)
        li = sg(.05, 1.0, g) ** .85; c = mix(c, C(.0115, .0105, .0098), li * .80); h = h * (1 - .96 * li); r = r * (1 - li) +     .20 * li + .02 * li * fbm(p, .010, 112, 3); rc = celula(p, .0032, 113); des = sg(.12, .03, rc[:, 1] - rc[:, 0]) * sg(1.05, 1.28, g) * (E['n'][:, 2] > .1); c = mix(c, C(.070, .058, .045), des * .7); h = h - .10 * des; r = r + .30 * des; return c, h, np.clip(r, .15, .95), me
    if m == 'courino':
        c, h, r, me = plast(E, (.026, .026, .027), gr=.0021, fg=.11, rug=.52, po=1.0, gasto=.3, sem=16); a = np.arctan2(p[:, 1], p[:, 0]); s = p[:, 0]; f, al, su = ponto(np.where(p[:, 1] > 0, s, 9), p[:, 2], .0045); c = mix(c, C(.13, .13, .13), f); h = h + al + su * (np.abs(s) < .004); ra = E['conv'] * sg(0, 1., fbm(p, .008, 115, 4)); c = mix(c, C(.16, .14, .12), sg(.25, .5, ra) * .6); return c, h, r, me
    if m == 'pomo':
        c, h, r, me = plast(E, (.030, .030, .031), gr=.0008, fg=.03, rug=.45, po=.08, gasto=.3, sem=17); g = sg(-.03, .01, p[:, 2]); r = r - .22 * g; h = h * (1 - .85 * g); return c, h, r, me
    if m == 'pega': c, h, r, me = plast(E, (.030, .030, .031), gr=.0008, fg=.035, rug=.55, po=.7, gasto=.7, sem=18); return c, h, r, me
    if m == 'borracha_pedal':
        c, h, r, me = plast(E, (.022, .022, .022), gr=.0010, fg=.03, rug=.82, po=1.5, gasto=.0, sem=19); lx = np.abs(p[:, 0]).max(); g = sg(-.012, .012, p[:, 0] * (1 if 'acel' not in q['nome'] else .4) - .5 * p[:, 1] + .004 * fbm(p, .010, 120, 4)) * (E['n'][:, 2] > .3); 
        if 'embreagem' in q['nome'] or q['nome'] == 'pedal_freio': li = g * sg(-.6, .6, fbm(p, .012, 121, 4)); c = mix(c, C(.060, .056, .050), li * .8); r = r - .42 * li; ac = sg(.80, .95, (p[:, 0] / lx) * .7 - (p[:, 1] / .03) * .45 + .12 * fbm(p, .004, 122, 4)) * (E['n'][:, 2] > .2); c = mix(c, C(.50, .47, .42), ac); me = np.maximum(me, ac); r = np.where(ac > .5, .34, r); h = h - .5 * ac
        ter = sg(.3, .8, E['conc'] + .25 * fbm(p, .006, 123, 3)) * (E['n'][:, 2] > -.2); c = mix(c, C(.23, .155, .095), ter * .75); return c, h + .15 * ter, np.clip(r, .2, .98), me
    if m == 'cromo': return metal(E, (.80, .80, .79), .10, .12)
    if m == 'cromo_fosco': return metal(E, (.55, .55, .56), .28, .15)
    if m == 'cromo_gasto': return metal(E, (.68, .67, .65), .20, .28 if 'macaneta' in q['nome'] else .7)
    if m == 'aco': return metal(E, (.52, .51, .49), .30, .5)
    if m == 'aco_preto': c, h, r, me = plast(E, (.022, .022, .022), gr=.0010, fg=.01, rug=.5, po=1.4, gasto=0, sem=21); f = sg(.25, .55, E['conv'] + .12 * fbm(w, .006, 125, 4) + .12 * sg(1, 2, fbm(w, .03, 126, 4))); c = mix(c, C(.20, .085, .035), f); return c, h - .05 * f, r + .3 * f, me
    if m == 'moeda_ouro': return metal(E, (.70, .50, .20), .30, .8, 50 + int(q['nome'][-1]))
    if m == 'moeda_prata': return metal(E, (.60, .59, .56), .28, .7, 54)
    if m == 'moeda_cobre': return metal(E, (.45, .22, .11), .35, .9, 56)
    if m == 'preto_fundo': c, h, r, me = plast(E, (.012, .012, .013), rug=.75, po=1.6, gasto=.2, sem=22); return c, h, r, me
    if m == 'mostrador': return cheio(p, (.010, .010, .012)), .01 * fbm(p, .0006, 130, 2), np.full(N, .55, 'f4'), np.zeros(N, 'f4')
    if m == 'ponteiro': k = L_(p[:, 0], p[:, 1]) < (.0075 if 'velo' in q['nome'] else .0052); c = np.where(k[:, None], C(.012, .012, .012), C(.85, .10, .025)); return c, 0 * x, np.full(N, .45, 'f4'), 0 * x
    if m == 'radio': c, h, r, me = plast(E, (.0165, .0168, .0175), gr=.0006, fg=.010, rug=.44, po=.95, gasto=.5, sem=23, risc=[((.0887, .0145, 0), (.004, .006, .002), 34), ((-.0887, .0145, 0), (.004, .006, .002), 26), ((0, .0235, 0), (.05, .002, .002), 16)]); return c, h, r, me
    if m == 'radio_tecla': c, h, r, me = plast(E, (.023, .0235, .0245), gr=.0005, fg=.007, rug=.50, po=.45, gasto=.7, sem=23); g = sg(.8, .1, L_(x / .006, y / .0034)) * (z > .0008); r = r - .20 * g; h = h * (1 - .8 * g); return c, h, r, me
    if m == 'radio_borracha': c, h, r, me = plast(E, (.017, .017, .0172), gr=.0004, fg=.012, rug=.70, po=.55, gasto=.25, sem=24); g = sg(.0105, .0135, L_(x, y)) * sg(-.6, .9, fbm(p, .006, 241, 3)); c = mix(c, C(.010, .010, .010), g * .5); r = r - .34 * g; ri = (np.abs(x) < .0009) * (y > .0085) * (z > .009); c = mix(c, C(.75, .78, .72), ri * .9); return c, h, r, me
    if m == 'fita_velha': c, h, r, me = plast(E, (.50, .455, .36), gr=.0008, fg=.012, rug=.40, po=.7, gasto=.3, sem=25); return c, h, r, me
    if m == 'visor': return cheio(p, (.008, .016, .026)), 0 * x, np.full(N, .10, 'f4'), 0 * x
    if m == 'vermelho_botao': return plast(E, (.42, .028, .018), gr=.0008, fg=.008, rug=.42, po=.7, gasto=.25, sem=24)
    if m == 'plastico_branco': return plast(E, (.66, .63, .55), gr=.0008, fg=.006, rug=.42, po=.5, gasto=.1, sem=25)
    if m == 'fita_cetim': H_, up, fn, i, j = trama(p[:, 0], p[:, 1], .0005, 9); c = cheio(p, (.46, .035, .16)) * (.85 + .25 * fn)[:, None]; bo = np.abs(p[:, 0]) > .0072; return mix(c, c * .6, bo * .6), .05 * H_, np.full(N, .42, 'f4'), 0 * x
    if m == 'linha_verde':
        n4 = fbm(p, .0016, 140, 3); a = np.sin((x + y * .7 + z * .4) / .00042) if 'carretel' not in q['nome'] else np.sin(z / .00012 + 3 * np.arctan2(y, x)); c = mix(cheio(p, (.010, .125, .060)), C(.045, .33, .165), .5 + .4 * a); return c * (1 + .12 * n4)[:, None], .06 * a, np.full(N, .62, 'f4'), 0 * x
    if m == 'pano_poa':
        a, b = np.arctan2(y, x) * .028, L_(x, y) - z * .8; H_, up, fn, i, j = trama(a, b, .0006, 12); c = cheio(p, (.50, .030, .040)) * (.8 + .3 * fn)[:, None]; k = celula(p, .0125, 31); c = mix(c, C(.80, .76, .68), sg(.24, .20, k[:, 0])); g = np.abs(np.cos(np.arctan2(y, x) * 4)); s_ = sg(.985, .998, g if False else np.abs(np.sin(np.arctan2(y, x) * 4 + np.pi / 2) * 0 + (1 - np.abs(np.cos(np.arctan2(y, x) * 4))))); c = mix(c, C(.75, .70, .60), s_ * .8); d = poeira(E, .5, 33); return mix(c, PO, d) * (.5 + .5 * E['ao'])[:, None], .12 * H_ + .25 * s_, np.full(N, .88, 'f4'), 0 * x
    if m.startswith('alfinete'): return cheio(p, dict(a=(.72, .70, .62), b=(.62, .035, .04), c=(.03, .16, .42))[m[-1]]), 0 * x, np.full(N, .18, 'f4'), 0 * x
    if m.startswith('bala'): c = cheio(p, (.10, .42, .13) if 'verde' in m else (.62, .10, .25)); l = np.sin(x / .0011 * np.pi) > .75; c = mix(c, C(.8, .78, .7), l * (np.abs(x) < .012) * .8); return c, .12 * fbm(p, .0018, 145, 3), np.full(N, .22, 'f4'), 0 * x
    if m in ('papel', 'crepe'): c = cheio(p, (.86, .84, .78) if m == 'papel' else (.62, .47, .27)) * (1 + .03 * fbm(p, .0012, 146, 3) + .05 * fbm(p, .03, 147, 3))[:, None]; vi = np.sin(x / .0011 + 1.5 * fbm(p, .004, 148, 2)) * (m == 'crepe'); d = .10 * sg(0, 1.5, fbm(p, .02, 149, 4)); return mix(c, PO, d), .02 * fbm(p, .0006, 150, 2) + .06 * vi, np.full(N, .86, 'f4'), 0 * x
    if m == 'fita_metrica':
        import arte; I = arte.D['fita']; H_, W_ = I.shape[:2]; f = E['faixa']; u = (f[:, 0] / .60 * W_) % W_; v = (1 - f[:, 1]) * (H_ - 1); c = np.stack([nd.map_coordinates(I[..., k], [v, u], order=1, mode='grid-wrap') for k in range(3)], -1) ** 2.2; return mix(c, PO, .12 * sg(-.5, 1.5, fbm(w, .008, 151, 3))), 0 * x, np.full(N, .38, 'f4'), 0 * x
    if m == 'cinto':
        t = w[:, 2]; a = w[:, 1]; H_ = np.sin(t / .0011 + 1.6 * np.abs(((a / .0075) % 1) - .5) * 6.28); f = np.abs(np.sin(a / .0009)); c = cheio(p, (.030, .030, .032)) * (1 + .25 * H_)[:, None]; g = np.abs(a - a.mean()) > .0185; c = mix(c, c * 1.5 + .01, g * .5 * sg(-.3, 1, fbm(w, .02, 152, 4))); d = poeira(E, .5, 34); return mix(c, PO, d), .10 * H_ + .05 * f, np.full(N, .62, 'f4'), 0 * x
    if m == 'forro_porta':
        import portas as pt; k = q['papel_']; y_, z_ = p[:, 1] + pt.PV[k][1], p[:, 2] + pt.PV[k][2]; x_ = p[:, 0] + pt.PV[k][0]; pn = pt.poli2(y_, z_, pt.PANO[k], .004); t = pt.xb(z_, k) - x_; a0, a1 = pt.AP[k]
        c, h, r, me = plast(E, (.150, .147, .137), gr=.0012, fg=.055, rug=.60, po=.7, gasto=.25, sem=60, risc=[(tuple(np.array([.74, -.1, .38]) - pt.PV[k]), (.02, .2, .04), 34), (tuple(np.array([.74, -.45, .75]) - pt.PV[k]), (.02, .05, .03), 12)])
        es = sg(.895, .899, z_); c2, h2, r2, _ = plast(E, (.036, .037, .039), gr=.0013, fg=.060, rug=.60, po=1.1, sem=61); c = mix(c, c2, es); h = np.where(es > .5, h2, h)
        pa = sg(.0004, -.0004, pn); H1, up, fn, i, j = trama(y_ + .001 * fbm(p, .03, 62, 3), z_, .00165, 5); ct = mix(cheio(p, (.060, .066, .074)), C(.135, .142, .150), .55 * fn + .25 * up); fx, fy = (y_ / .034 + .5 * (np.floor(z_ / .026) % 2)) % 1 - .5, (z_ / .026) % 1 - .5; mot = np.maximum(*[(np.abs(fx - .32 * fy - s * .085) < .040) * (np.abs(fy) < .24) for s in (-1, 1)]); ct = mix(ct, C(.075, .19, .30), mot * .8 * (.6 + .4 * up)); ct = ct * (1 + .1 * fbm(w, .05, 63, 4))[:, None]; ct = mix(ct, PO * .7, .25 * sg(-.5, 1.5, fbm(w, .04, 64, 4)) * sg(.76, .68, z_)); cot = np.exp(-(((y_ - (a0 + a1) / 2 - .16) / .10) ** 2 + ((z_ - .715) / .045) ** 2)); ct = ct * (1 - .55 * cot * (.8 + .2 * fbm(w, .02, 505, 4)))[:, None]; H1 = H1 * (1 - .5 * cot); c = mix(c, ct, pa); h = h * (1 - pa) + .30 * H1 * pa; r = r * (1 - pa) + .9 * pa
        ap = np.exp(-(np.maximum(np.maximum(a0 - y_, y_ - a1), 0) / .03) ** 2) * sg(.034, .050, t) * sg(.60, .63, z_) * (z_ < .68); g = ap * (.75 + .25 * sg(-1.6, 1.6, fbm(w, .03, 65, 4))); c = mix(c, C(.105, .094, .078), g * .65); r = r - .30 * g; h = h * (1 - .85 * g); d2 = sg(2.0, 2.25, ap + .55 * fbm(w, .011, 66, 5)) * sg(.044, .054, t) * (k == 'f'); c = mix(c, C(.30, .25, .17), d2 * .8); h = h - .30 * d2; r = r + .4 * d2
        if k == 'f':
            o = oct2(y_ - pt.ALT[0], z_ - pt.ALT[1], .064, .064, .0375, .004); a_, b_ = (y_ - pt.ALT[0]) - .32 * (z_ - pt.ALT[1]), z_ - pt.ALT[1]; fu = (np.abs(((a_ / .0052) % 1) - .5) < .24) * (np.abs(((b_ / .0145 + .5 * (np.floor(a_ / .0052) % 2)) % 1) - .5) < .38) * (o < -.002); c = mix(c, C(.004, .004, .004), fu); h = h - .9 * fu
        chu = sg(.3, 1.3, fbm(w * C(1, 1, 2.2), .025, 67, 4)) * sg(.44, .32, z_); c = mix(c, C(.05, .043, .035), chu * .75); mo = np.exp(-(((y_ - pt.BOJO[k][0]) / .07) ** 2 + ((z_ - pt.BOJO[k][1]) / .05) ** 2)); c = c * (1 - .30 * mo * sg(-1, 1, fbm(w, .015, 68, 4)))[:, None]; return c, h, np.clip(r, .15, .96), me
    if m == 'borracha': return plast(E, (.016, .016, .016), gr=.0009, fg=.012, rug=.80, po=1.3, gasto=0, sem=70)
    if m == 'flanela': H_, up, fn, i, j = trama(p[:, 1], p[:, 2], .0011, 14); c = cheio(p, (.62, .23, .045)) * (.8 + .3 * fn)[:, None]; c = mix(c, C(.08, .05, .03), sg(.2, 1.4, fbm(p, .018, 71, 4)) * .6); bo = np.abs(((p[:, 1] + p[:, 2] * .3) / .05) % 1 - .5) > .48; return mix(c, C(.75, .7, .6), bo * .7) * (.5 + .5 * E['ao'])[:, None], .15 * H_ + .15 * fbm(p, .0007, 72, 2), np.full(N, .95, 'f4'), 0 * x
    if m in ('carpete', 'feltro'):
        n1 = fbm(p, .0011, 80, 3, .8); n2 = fbm(p, .06, 81, 5); c = cheio(p, (.040, .040, .043) if m == 'carpete' else (.034, .034, .037)) * (1 + .45 * np.clip(n1, -1.4, 2))[:, None]; h = .32 * n1; k = celula(p, .0042, 82); fi = sg(.16, .06, k[:, 0]) * (k[:, 2] > .55); c = mix(c, C(.17, .16, .15), fi * .5)
        if m == 'carpete': te = .85 * sg(-1.2, 2.3, .8 * n2 + .7 * sg(.52, .30, L_(np.abs(w[:, 0]) - .36, (w[:, 1] + .50) * .8)) + .5 * fbm(w, .011, 83, 4)) * (E['nw'][:, 2] > .3); c = mix(c, C(.245, .185, .125), te * .62); k2 = celula(p, .010, 84); ar = sg(.13, .08, k2[:, 0]) * (k2[:, 2] > .55) * te; c = mix(c, C(.42, .35, .26), ar); h = h + .7 * ar; cal = np.exp(-(L_((w[:, 0] - .268) / .040, (w[:, 1] + .455) / .030)) ** 4); tr = .5 + .5 * np.sin(w[:, 0] / .00045) * np.sin(w[:, 1] / .00045); c = mix(c, mix(cheio(p, (.20, .165, .12)), C(.36, .31, .24), tr), cal * .9); h = h * (1 - .8 * cal) + .2 * tr * cal
        else: c = mix(c, C(.105, .088, .070), sg(1.40, 1.66, w[:, 1]) * .55); al = oct2(np.abs(p[:, 0]) - .40, p[:, 1] - 1.50, .100, .070, .042, .004); fu = (np.abs(((p[:, 0] / .0055 + .5 * (np.floor(p[:, 1] / .0055) % 2)) % 1) - .5) ** 2 + np.abs(((p[:, 1] / .0055) % 1) - .5) ** 2 < .09) * (al < -.003); dp = sg(.001, -.001, al); c = mix(c, C(.03, .03, .03), dp); h = h * (1 - dp); c = mix(c, C(.003, .003, .003), fu)
        return mix(c, PO, .6 * poeira(E, .6, 85)) * (.5 + .5 * np.clip(E['ao'] * 1.3, 0, 1))[:, None], h, np.full(N, .97, 'f4'), 0 * x
    if m == 'borracha_tapete':
        c, h, r, me = plast(E, (.024, .024, .024), gr=.0011, fg=.03, rug=.80, po=.6, gasto=0, sem=90); fu = E['conc']; te = sg(.12, .55, fu + .20 * fbm(w, .02, 91, 5) + .10 * fbm(w, .003, 92, 3)); al = sg(.0, 2.4, fbm(w, .022, 93, 6, .62)) * .42; cor_ = mix(cheio(p, (.27, .195, .125)), C(.40, .32, .22), sg(-1, 1, fbm(w, .008, 94, 3))); c = mix(c, cor_, np.maximum(te * .85, al)); h = h + .30 * te * (1 + .5 * fbm(w, .0016, 95, 3)); ca = np.exp(-(((np.abs(p[:, 0]) - .365) / .045) ** 2 + ((p[:, 1] + .445) / .035) ** 2)) * E['conv']; c = mix(c, C(.055, .053, .05), sg(.05, .3, ca) * .8); r = r - .3 * sg(.05, .3, ca); seco = fbm(w, .05, 96, 4); po_ = np.exp(-(np.abs(L_(p[:, 0] - .30, p[:, 1] + .60) + .012 * seco - .055) / .0025) ** 2) * .5; c = mix(c, C(.33, .27, .20), po_)
        if q['nome'] == 'tapete_e': import resto as rt; k = rt.furo_calcanhar(p[:, 0], p[:, 1]); ga = sg(2.7, 1.1, k); c = mix(c, C(.040, .038, .036), ga * .8); r = r - .35 * ga; h = h * (1 - .8 * ga); bo = sg(1.35, 1.02, k); c = mix(c, C(.11, .095, .075), bo * .7); h = h - .2 * bo * np.abs(fbm(p, .002, 507, 3))
        return c, h, np.clip(r, .3, .97), me
    if m == 'folha_seca': n = fbm(p, .008, 508, 4); ve = np.maximum(sg(.0006, .0002, np.abs(p[:, 0])), sg(.10, .03, np.abs((((p[:, 1] + 1.2 * np.abs(p[:, 0])) / .0085) % 1) - .5))) ; c = mix(cheio(p, (.30, .155, .050)), C(.46, .29, .10), sg(-1, 1, n)); return mix(c, C(.20, .10, .035), ve * .6), .08 * ve, np.full(N, .75, 'f4'), 0 * x
    if m == 'embalagem': return cheio(p, (.86, .86, .84)), .10 * fbm(p, .012, 509, 3), np.full(N, .24, 'f4'), 0 * x
    if m == 'trava': c, h, r, me = plast(E, (.62, .36, .012), gr=.0010, fg=.004, rug=.38, po=.5, gasto=0, sem=510); ab = np.abs(x - .02) < .056; c = np.where(ab[:, None], C(.42, .02, .015), c); ab = x > .236; c = np.where(ab[:, None], C(.02, .02, .02), c).astype('f4'); f = sg(.3, .6, E['conv'] + .2 * fbm(p, .006, 511, 4)); c = mix(c, C(.30, .28, .26), f * .8); return c, h - .05 * f, r, .6 * f
    if m == 'tweed': H_, up, fn, i, j = trama(p[:, 0], p[:, 1] + p[:, 2] * .7, .0013, 21); es = (np.abs(((x / .014 + np.abs(((y / .012) % 1) - .5) * .8) % 1) - .5) < .25); c = np.where(es[:, None], C(.155, .125, .090), C(.075, .062, .050)) * (.7 + .5 * fn)[:, None]; ga = sg(.25, .6, E['conv'] * sg(-.4, 1, fbm(p, .01, 512, 3))); c = mix(c.astype('f4'), C(.26, .22, .17), ga * .6); return mix(c, PO, .55 * poeira(E, .9, 513)) * (.5 + .5 * E['ao'])[:, None], .22 * H_, np.full(N, .95, 'f4'), 0 * x
    if m == 'pedra': k = np.sin(p[:, 0] * 911 // 1 * 0 + fbm(p, .02, 100, 1) * 3) * .5 + .5; c = mix(cheio(p, (.30, .28, .25)), C(.48, .40, .31), k); return c * (1 + .25 * fbm(p, .0008, 101, 3))[:, None], .10 * fbm(p, .0007, 102, 3), np.full(N, .9, 'f4'), 0 * x
    if m == 'farelo': return mix(cheio(p, (.45, .25, .06)), C(.74, .53, .20), sg(-1, 1, fbm(p, .001, 103, 2))), .2 * fbm(p, .0008, 104, 2), np.full(N, .97, 'f4'), 0 * x
    if m == 'papelao': c = cheio(p, (.80, .765, .70)) * (1 + .03 * fbm(p, .002, 105, 3) + .04 * fbm(p, .06, 106, 4))[:, None]; q_ = E['conv'] * sg(-.2, 1, fbm(p, .01, 107, 4)); c = mix(c, C(.50, .40, .28), sg(.3, .7, q_) * .7); return mix(c, PO, .3 * poeira(E, .5, 108)), .03 * fbm(p, .0015, 109, 2), np.full(N, .72, 'f4'), 0 * x
    if m == 'forro_teto':
        k = celula(w, .0016, 110); n1 = fbm(w, .0009, 111, 2); c = cheio(p, (.42, .405, .37)) * (1 + .06 * n1 + .05 * fbm(w, .12, 112, 4))[:, None]; h = .10 * sg(.1, .5, k[:, 0]) + .05 * n1; ma = np.maximum(np.exp(-(np.abs(L_(w[:, 0] - .30, w[:, 1] - .10) + .02 * fbm(w, .05, 113, 4) - .10) / .006) ** 2) * (w[:, 2] > 1.2) * .35, 0); c = mix(c, C(.23, .17, .10), ma); ab = np.exp(-(((w[:, 0] - .50) / .10) ** 2 + ((w[:, 1] + .02) / .09) ** 2)) * (w[:, 2] > 1.2) * sg(-.6, .8, fbm(w, .018, 506, 5)); c = mix(c, C(.15, .115, .08), ab * .55); mao = np.exp(-((w[:, 2] - .55) / .22) ** 2) * (w[:, 2] < 1.2); c = c * (1 - .28 * sg(-.5, 1.5, fbm(w, .05, 114, 4) + mao))[:, None]; return c * (.5 + .5 * np.clip(E['ao'] * 1.3, 0, 1))[:, None], h, np.full(N, .94, 'f4'), 0 * x
    if m == 'capa_manual': c = cheio(p, (.030, .060, .13)); b = (np.abs(p[:, 0]) > .1035) | (np.abs(p[:, 1]) > .0735); b = b & (np.abs(p[:, 2]) < .0075); c = mix(c, C(.70, .66, .55), b * 1.); return mix(c, PO, .15), .02 * fbm(p, .001, 120, 2), np.full(N, .42, 'f4'), 0 * x
    if m == 'courino_vinho': return plast(E, (.16, .018, .028), gr=.0016, fg=.07, rug=.48, po=.3, gasto=.3, sem=121)
    if m == 'lata_flor': k = celula(p, .020, 122); c = cheio(p, (.58, .50, .36)); c = mix(c, np.where((k[:, 2] > .5)[:, None], C(.55, .05, .10), C(.05, .20, .30)), sg(.30, .27, k[:, 0])); c = mix(c, C(.80, .62, .12), sg(.09, .07, k[:, 0])); f = sg(1.0, 1.6, fbm(p, .008, 123, 4)); c = mix(c, C(.20, .09, .04), f); return c, 0 * x, .30 + .5 * f, .35 * (1 - f)
    if m == 'espelho': su = sg(.4, 2.2, fbm(w, .012, 115, 5)); return mix(cheio(p, (.88, .89, .89)), PO, su * .12), 0 * x, .03 + .10 * su, np.ones(N, 'f4')
    if m == 'linha_crua': return cheio(p, (.70, .64, .52)), .03 * np.sin(p[:, 2] / .0003), np.full(N, .9, 'f4'), 0 * x
    if m == 'acrilico': su = fbm(p, .02, 116, 4); return mix(cheio(p, (.74, .60, .33)), PO, .2 * sg(0, 2, su)), .05 * np.abs(np.sin(x / .0012)) * (np.abs(y) < .028), np.full(N, .35, 'f4'), 0 * x
    if m == 'croche':
        d = p / np.linalg.norm(p, axis=1, keepdims=True); f = (1 + 5 ** .5) / 2; V = np.array([(0, a, b * f) for a in (-1, 1) for b in (-1, 1)]); V = np.concatenate([V, V[:, [1, 2, 0]], V[:, [2, 0, 1]]]).astype('f4'); V /= np.linalg.norm(V[0]); g = np.sort(d @ V.T, 1); pt_ = sg(.932, .936, g[:, -1]); li = np.exp(-((g[:, -1] - g[:, -2]) / .02) ** 2) * (1 - pt_); la = np.arcsin(np.clip(d[:, 2], -1, 1)); lo = np.arctan2(d[:, 1], d[:, 0]); nl = .13; ln = np.floor(la / nl); fv = la / nl - ln - .5; qt = np.maximum(3, np.round(6.283 * np.cos((ln + .5) * nl) / .15)); fu = (lo / 6.283 * qt) % 1 - .5; vv = np.abs(np.abs(fu) - .22 - .30 * (fv + .1)); alt = np.sqrt(np.clip(1 - (vv / .17) ** 2, 0, 1)) * (np.abs(fv) < .48); c = mix(cheio(p, (.74, .70, .62)), C(.030, .030, .036), pt_); c = mix(c, C(.25, .24, .22), li * .5) * (.45 + .6 * alt)[:, None]; return c, .9 * alt + .05 * fbm(p, .0006, 117, 2), np.full(N, .95, 'f4'), 0 * x
    raise SystemExit('sem tinta: ' + m)
