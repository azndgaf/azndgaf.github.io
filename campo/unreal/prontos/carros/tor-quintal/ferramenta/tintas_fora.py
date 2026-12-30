# Tinta do lado de fora: vermelho queimado de sol, poeira, risco de estacionamento, barro de roda, pneu com letra, freio, farol.
import numpy as np; from sdf import *; from ruido import *; from scipy import ndimage as nd
from tintas import C, mix, cheio, poeira, plast, metal, riscos, PO, grao
VERM = (.430, .0075, .0135); BARRO = C(.30, .215, .145)
_PV = None
def fita(w, a, b, larg, sem, eixo=(1, 2)):
    """risco comprido de a ate b no plano (y, z), com falha"""
    u, v = w[:, eixo[0]], w[:, eixo[1]]; a, b = np.array(a), np.array(b); d = b - a; L = np.hypot(*d); d = d / L; t = (u - a[0]) * d[0] + (v - a[1]) * d[1]; s = -(u - a[0]) * d[1] + (v - a[1]) * d[0]; s = s + .0022 * np.interp(t, np.linspace(0, L, 40), np.random.default_rng(sem).normal(0, 1, 40)); return t, s, sg(0, .02, t) * sg(L, L - .05, t)
def lata(q, E):
    p, w, nw, ao = E['p'], E['w'], E['nw'], E['ao']; N = len(p); x, y, z = w.T; b = q['papel_']; c = cheio(p, VERM); h = np.zeros(N, 'f4'); r = np.full(N, .17, 'f4'); me = 0 * x
    # lado de dentro: pinta fosca sem brilho; dentro da cabine vira acabamento escuro
    eixo = np.stack([x * .35, np.clip(y, -1.35, 1.25), np.full(N, .62)], 1); fora = ((w - eixo) * nw).sum(1) > .0; cab = (~fora) & (y > -1.0) & (y < 1.72) & (z > .93) & (b in ('carroceria', 'teto', 'tampa', 'paralama', 'porta_f', 'porta_t'))
    c = c * (1 + .03 * fbm(w, .0009, 201, 2))[:, None]; h = h + .012 * fbm(w, .0035, 202, 2)   # casca de laranja da repintura
    cima = sg(.55, .92, nw[:, 2]) * fora; n1 = fbm(w, .19, 203, 6, .58); alvo = cima * (sg(1.28, 1.36, z) * 1.0 + (y < -1.0) * sg(.80, .9, z) * .75); q1 = n1 + 1.55 * alvo; quei = sg(1.72, 1.78, q1) * (alvo > .05); halo = sg(1.15, 1.72, q1) * (alvo > .05)
    c = mix(c, c * .80 + C(.050, .022, .020), halo * .65); c = mix(c, C(.44, .185, .165) * (1 + .10 * fbm(w, .004, 204, 4))[:, None], quei * .85); h = h - .05 * quei; r = r + .10 * halo; r = np.where(quei > .5, .74, r)
    bor = np.exp(-((q1 - 1.75) / .022) ** 2) * (alvo > .05); c = mix(c, C(.62, .42, .38), bor * .6)
    mic = riscos(w, nw, [((0, -1.4, .85), (.35, .25, .05), 60), ((.0, .2, 1.40), (.3, .5, .03), 40), ((.79 if x.mean() > 0 else -.79, .1, .7), (.03, .7, .15), 90)], 205 + (x.mean() > 0), (.03, .16), .00028); c = mix(c, c * 1.35 + .05, mic * .5 * fora); r = r + .15 * mic * fora
    # pedrinha na frente
    k = celula(w, .017, 206); fr = sg(-1.45, -1.95, y) * (nw[:, 1] < .5) * fora * sg(.35, .5, z); ch = sg(.10, .07, k[:, 0] + .03 * fbm(w, .001, 207, 2)) * (k[:, 2] > 1 - .42 * fr); c = mix(c, np.where((k[:, 2] > .85)[:, None], C(.58, .57, .54), C(.055, .05, .05)), ch); h = h - .08 * ch; r = r + .4 * ch
    ra_ = np.zeros(N, 'f4'); fu_ = np.zeros(N, 'f4'); rg_ = np.random.default_rng(210)
    if b in ('porta_f', 'porta_t', 'carroceria') and x.mean() < 0:   # direita: alguem raspou saindo da vaga. Feixe de fios finos, nao mancha
        for k_ in range(26):
            y0 = rg_.uniform(-.25, .55); y1 = y0 + rg_.uniform(.25, .95); dz = rg_.normal(0, .017); lg = rg_.choice([.0006, .0010, .0016, .0030], p=[.35, .35, .22, .08]); t, s, m = fita(w, (y0, .632 + .022 * y0 + dz), (min(y1, 1.36), .632 + .022 * min(y1, 1.36) + dz + rg_.normal(0, .004)), lg, 300 + k_)
            f = sg(lg * 1.1, lg * .5, np.abs(s)) * m * sg(-.9, .5, fbm(w * C(1, .08, 1), .006, 340 + k_, 3)) * fora; ra_ = np.maximum(ra_, f * rg_.uniform(.45, 1)); fu_ = np.maximum(fu_, f * (lg > .0025))
    if b in ('parachoque_f', 'parachoque_t'):
        can = sg(.60, .72, np.abs(x)) * ((x > 0) == (b == 'parachoque_f')) * fora; ang = np.arctan2(x, -y if b == 'parachoque_f' else y) * .8
        for k_ in range(30 if b == 'parachoque_f' else 16):
            z0 = rg_.normal(.50, .045); lg = rg_.choice([.0007, .0013, .0024, .0055], p=[.35, .35, .2, .1]); cz = z0 + .004 * np.sin(ang * 30 + k_) + rg_.normal(0, .02) * (np.abs(x) - .7); a0 = rg_.uniform(.60, .72); a1 = a0 + rg_.uniform(.05, .22); f = sg(lg * 1.1, lg * .5, np.abs(z - cz)) * sg(a0, a0 + .02, np.abs(x)) * sg(a1, a1 - .02, np.abs(x)) * can * sg(-.9, .5, fbm(w * C(.2, .2, 1), .006, 380 + k_, 3)); ra_ = np.maximum(ra_, f * rg_.uniform(.5, 1)); fu_ = np.maximum(fu_, f * (lg > .002))
    c = mix(c, C(.60, .585, .56), ra_ * .85 * (1 - fu_)); c = mix(c, C(.045, .045, .046) if b.startswith('para') else C(.24, .23, .225), fu_ * .95); h = h - .09 * ra_ - .05 * fu_; r = r + (.6 - r) * ra_
    # ferrugem no labio do para-lama de tras
    for yy, zz in ((1.232, .288),): ra = L_(y - yy, z - zz); fe = np.exp(-((ra - .345) / .012) ** 2) * sg(.4, 1.4, fbm(w, .022, 226, 5)) * (y > .85) * (z > .30) * fora; c = mix(c, mix(cheio(p, (.16, .050, .018)), C(.32, .13, .045), sg(-1, 1, fbm(w, .003, 227, 3))), sg(.25, .6, fe)); h = h + .25 * sg(.25, .6, fe) * fbm(w, .0025, 228, 3); r = np.where(fe > .4, .9, r)
    # maos na macaneta e na tampa: brilho onde se pega, sujeira em volta; barro que a roda joga
    limpo = 0 * x
    for hy, hz in ((.06, .86), (1.00, .86)): limpo = np.maximum(limpo, np.exp(-(((y - hy) / .11) ** 2 + ((z - hz) / .05) ** 2)) * (np.abs(x) > .6))
    filme = (.10 + .22 * sg(.2, .95, nw[:, 2]) + .20 * sg(.80, .35, z)) * (.8 + .12 * fbm(w, .14, 230, 5)); esc = np.abs(fbm(w * C(3.2, 3.2, .10), .035, 231, 4)); filme = filme * (1 - .30 * sg(.8, 1.6, esc) * (np.abs(nw[:, 2]) < .5)); bar = 0 * x
    for yy in (-1.232, 1.232): dy = (y - yy); bar = np.maximum(bar, sg(.62, .18, z) * np.exp(-(np.maximum(dy, -dy * 1.8) / .42) ** 2)); 
    ping = celula(w, .0075, 232); pg = sg(.26, .16, ping[:, 0] + .05 * fbm(w, .0012, 233, 2)) * (ping[:, 2] > .80 - .62 * bar) * sg(.02, .4, bar + .10 * (z < .5)); barro = np.clip(sg(.38, 1.1, bar + .16 * fbm(w, .03, 234, 6, .62)) * sg(.05, .30, bar) * .70 + pg * .8, 0, .95) * fora
    d = np.clip(filme * (1 - .85 * limpo), 0, .6) * fora; fr_ = sg(.75, .35, ao) * fora; d = np.maximum(d, fr_ * .55); c = mix(c, PO * .95, d); r = r + (.80 - r) * np.clip(d * (.55 + 1.1 * sg(.2, .9, nw[:, 2])), 0, 1); c = mix(c, BARRO * (1 + .12 * fbm(w, .004, 235, 3))[:, None], barro); h = h + .10 * barro * (1 + .5 * fbm(w, .0016, 236, 2)); r = r + (.93 - r) * barro
    # bicho e passarinho
    if b == 'teto': v = L_(x - .22, y + .02) + .010 * fbm(w, .012, 240, 4); co = sg(.026, .020, v) * fora; c = mix(c, C(.66, .64, .58), co); c = mix(c, C(.13, .12, .07), sg(.012, .008, v) * fora); h = h + .3 * co; r = np.where(co > .5, .85, r)
    i = ~fora; c[i] = c[i] * .55 + C(.030, .010, .009) * .3; r[i] = .48; dd = poeira(E, 1.2, 241); c = np.where(i[:, None], mix(c, PO * .8, dd * .9), c); r = np.where(i, np.maximum(r, .5 + .4 * dd), r); c = np.where(cab[:, None], C(.060, .060, .062) * (1 + .1 * fbm(w, .002, 242, 2))[:, None], c); r = np.where(cab, .8, r); h = np.where(cab, .04 * fbm(w, .0012, 243, 2), h)
    c = c * (.45 + .55 * np.clip(ao * 1.5, 0, 1))[:, None]; return c, h, np.clip(r, .06, .97), me
def pneu(q, E):
    import arte; p, w = E['p'], E['w']; x, y, z = p.T; R = L_(x, y); a = np.arctan2(y, x); N = len(p); c = cheio(p, (.026, .026, .027)); c = c * (1 + .10 * fbm(p, .0014, 250, 3) + .10 * fbm(p, .04, 251, 4))[:, None]; h = .03 * fbm(p, .0008, 252, 2); r = np.full(N, .80, 'f4'); lado = (R < .277) & (np.abs(z) > .066); ban = ~lado
    gz = np.abs(z); per = 2 * np.pi / 62; t = (a / per + .5 * (z > 0) + .22 * np.sin(z * 60)) % 1 - .5; om = sg(.040, .042, gz); lam = sg(.085, .06, np.abs(t)) * om; h = h - 6.0 * lam * ban; t2 = (a / (per * .5) + 9 * z) % 1 - .5; la2 = sg(.05, .03, np.abs(t2)) * (1 - om) * (np.abs(np.abs(gz - .026) - .0) < .0095); h = h - 2.0 * la2 * ban; c = c * (1 - .75 * np.maximum(lam, la2) * ban)[:, None]
    # letra em alto relevo: marca nossa, medida e setas
    I = arte.D['pneu']; H_, W_ = I.shape[:2]; k = lado & (z > 0) & (R > .183) & (R < .262); u = ((.25 - a / (2 * np.pi)) % 1) * (W_ - 1); v = (1 - (R - .183) / .079) * (H_ - 1); L = np.zeros(N, 'f4'); L[k] = nd.map_coordinates(I[..., 3], [v[k], u[k]], order=1); h = h + .75 * L; c = mix(c, c * 1.5 + .010, L * .8); fil = sg(.6, .9, np.abs(np.sin((R - .1651) * 1900))) * lado * ((R < .186) | (R > .262)); h = h + .22 * fil
    barro = sg(-.6, 2.6, fbm(w, .018, 253, 6, .65) + .9 * sg(.250, .285, R)) * .50; rac = sg(.6, .95, 1 - E['ao']) * .5; c = mix(c, C(.215, .170, .125), np.clip(barro * .52 + rac * .4 + .25 * lam * ban, 0, .8)); r = r + .12 * barro; gui = np.exp(-((R - .262) / .010) ** 2) * lado * sg(.3, 1.2, fbm(p * C(1, 1, 0), .03, 254, 4)); c = mix(c, C(.16, .155, .15), gui * .6); h = h - .1 * gui; return c, h, np.clip(r, .4, .98), 0 * x
def pele(q, E):
    m = q['mat']; p, w, nw, ao = E['p'], E['w'], E['nw'], E['ao']; N = len(p); x, y, z = p.T
    if m == 'lata': return lata(q, E)
    if m == 'pneu': return pneu(q, E)
    if m == 'aco_roda':
        c, h, r, me = metal(E, (.30, .30, .31), .45, .6, 260); me = me * .5; f = sg(.4, 1.6, fbm(w, .018, 261, 5)); c = mix(c, C(.17, .065, .028), f * .75); fr = sg(.13, .10, L_(x, y)); c = mix(c, C(.13, .075, .05), fr * .5); return mix(c, C(.05, .043, .038), .4 * sg(.8, .3, ao)), h, np.clip(r + .25 * f, .3, .95), me
    if m == 'calota':
        R = L_(x, y); c = cheio(p, (.50, .505, .515)) * (1 + .05 * fbm(p, .0007, 262, 2))[:, None]; h = .008 * fbm(p, .0010, 263, 2); r = np.full(N, .36, 'f4'); me = np.full(N, .55, 'f4'); a = np.arctan2(y, x)
        ra = sg(.140, .160, R) * sg(-.6, .9, fbm(np.stack([a * .3, R * 6, 0 * R], 1), .02, 264, 4)) * sg(-.3, .8, np.sin(a * 1.0 + 2.2) + .5 * np.sin(a * 3)); fi = sg(.1, .9, fbm(np.stack([a * .02, R, 0 * R], 1), .0007, 265, 2)); g = ra * fi; c = mix(c, C(.13, .13, .135), g * .8); h = h - .12 * g; r = r + .35 * g; me = me * (1 - g)
        fre = sg(-2.2, 2.4, fbm(p, .02, 266, 6, .62)) * (.35 + .5 * sg(.09, .15, R)); jan = E['conc']; po = np.clip(fre * .55 + .8 * jan + .3 * sg(.8, .4, ao), 0, .92); c = mix(c, C(.075, .058, .045), po); r = r + (.88 - r) * po; me = me * (1 - po); return c, h, np.clip(r, .2, .95), me
    if m == 'disco': R = L_(x, y); g = np.sin(R * 14000 + 2 * fbm(p, .01, 270, 2)); face = (R > .066) & (R < .1185); c, h, r, me = metal(E, (.48, .47, .46), .28, .1, 271); fe = np.where(face, sg(.115, .1185, R) + sg(.071, .067, R), 1.) * (.7 + .3 * sg(-1, 1, fbm(p, .006, 272, 4))); c = mix(c, C(.21, .085, .035), np.clip(fe, 0, 1)); h = h + .012 * g * face + .2 * np.clip(fe, 0, 1) * fbm(p, .002, 273, 3) * .3; return c, h, np.clip(r + .5 * np.clip(fe, 0, 1), .15, .95), me * (1 - np.clip(fe, 0, 1))
    if m == 'pinca': c, h, r, me = metal(E, (.23, .215, .20), .55, .7, 275); f = sg(-.3, 1.3, fbm(w, .014, 276, 5)); c = mix(c, C(.19, .08, .035), f * .8); return mix(c, C(.05, .042, .036), .5 * sg(.8, .3, ao)), h + .15 * fbm(p, .0016, 277, 3), np.clip(r + .3 * f, .3, .95), me * (1 - f)
    if m == 'tambor': f = sg(-1.2, 1., fbm(w, .02, 278, 5)); c = mix(cheio(p, (.07, .066, .062)), C(.20, .085, .036), f * .85); return c, .22 * fbm(p, .0018, 279, 3), np.full(N, .85, 'f4'), .3 * (1 - f)
    if m == 'plastico_fora':
        c, h, r, me = plast(E, (.030, .030, .031), gr=.0009, fg=.03, rug=.62, po=.8, gasto=0, sem=280); f = sg(-1.4, 1.2, fbm(w, .12, 281, 5)); c = mix(c, C(.115, .112, .108), f * .55); ba = sg(.42, .22, w[:, 2]) * sg(-.8, 1, fbm(w, .04, 282, 5)); c = mix(c, BARRO, ba * .7); r = r + .2 * ba; return c, h, np.clip(r, .3, .97), me
    if m == 'preto_fosco': return plast(E, (.014, .014, .014), rug=.8, po=1.2, gasto=0, sem=283)
    if m == 'preto_brilho': c = cheio(p, (.010, .010, .011)); d = .25 * sg(-1, 1.6, fbm(w, .05, 284, 4)); return mix(c, PO, d), 0 * x, .14 + .5 * d, 0 * x
    if m == 'borracha_porta': c, h, r, me = plast(E, (.016, .016, .016), gr=.0009, fg=.02, rug=.78, po=1.4, gasto=0, sem=285); f = sg(.5, 1.6, fbm(w, .03, 286, 4)); return mix(c, C(.09, .083, .072), f * .5), h, r, me
    if m == 'cilindro': c, h, r, me = metal(E, (.62, .61, .59), .25, .4, 297); fe = (np.abs(w[:, 2] - .800) < .0011) * (np.abs(w[:, 1] - .135) < .0062); c = np.where(fe[:, None], C(.006, .006, .006), c).astype('f4'); return c, h - .4 * fe, np.where(fe, .9, r), me * (1 - fe)
    if m == 'emblema': fu = z < .0004; c, h, r, me = metal(E, (.78, .78, .77), .12, .5, 287); c = np.where(fu[:, None], C(.012, .012, .013), c); d = E['conc'] * .8; c = mix(c, C(.16, .13, .10), d); return c, 0 * h, np.where(fu, .25, r) + .4 * d, np.where(fu, 0, me)
    if m == 'cromo': c, h, r, me = metal(E, (.76, .76, .75), .13, .35, 288); pi = celula(w, .0045, 289); pt = sg(.14, .07, pi[:, 0]) * (pi[:, 2] > .72); return mix(c, C(.18, .10, .06), pt * .7), h + .05 * pt, r + .4 * pt, me * (1 - pt)
    if m == 'refletor': c, h, r, me = metal(E, (.88, .885, .89), .07, 0, 290); d = sg(.0, 2.2, fbm(p, .02, 291, 4)) * .35 + .3 * sg(.0, -.03, y) * .6; return mix(c, C(.42, .37, .29), d * .5), 0 * h, r + .30 * d, np.ones(N, 'f4')
    if m == 'mascara': c, h, r, me = plast(E, (.050, .051, .053), gr=.0010, fg=.012, rug=.42, po=.7, gasto=0, sem=292); return c, h + .05 * (np.abs(((w[:, 2] / .006) % 1) - .5) < .12), r, me
    if m == 'vidro_bulbo': return cheio(p, (.62, .64, .64)), 0 * x, np.full(N, .06, 'f4'), np.full(N, .55, 'f4')
    if m == 'ambar_solido': return cheio(p, (.85, .22, .012)), 0 * x, np.full(N, .10, 'f4'), 0 * x
    if m == 'escape': c, h, r, me = metal(E, (.24, .20, .17), .55, .5, 293); f = sg(-.8, 1., fbm(w, .03, 294, 5)); return mix(c, C(.17, .075, .035), f * .8), h, r + .2 * f, me * (1 - .7 * f)
    if m == 'placa':
        global _PV
        if _PV is None: from PIL import Image; _PV = np.asarray(Image.open('/tmp/tq/velha_0.jpeg').convert('RGB'), 'f4') / 255
        f = E['faixa']; H_, W_ = _PV.shape[:2]; c = np.stack([nd.map_coordinates(_PV[..., i], [(1 - f[:, 1]) * H_ - .5, f[:, 0] * W_ - .5], order=1, mode='nearest') for i in range(3)], 1) ** 2.2; d = np.clip(.12 + .22 * sg(-.5, 1.5, fbm(w, .03, 295, 5)) + .3 * sg(.7, .3, ao), 0, .7); return mix(c, PO * .8, d), .02 * fbm(p, .0008, 296, 2), np.clip(.35 + .5 * d, 0, .95), 0 * x
    return None
def vidro(q, E):
    """cor e opacidade dos vidros: poeira fora do leque do limpador, dedo no vidro e recado de moleque atras"""
    m = q['mat']; p, w, nw = E['p'], E['w'], E['nw']; x, y, z = w.T; N = len(p); b = q['papel_']; r = np.full(N, .03, 'f4')
    if m == 'lanterna': c = cheio(p, (.50, .006, .008)); al = np.full(N, .74, 'f4'); d = .16 * sg(-1, 1.5, fbm(w, .05, 300, 4)); return mix(c, PO, d), al + .2 * d, r + .5 * d
    if m == 'lente_re': return cheio(p, (.80, .80, .78)), np.full(N, .35, 'f4'), r
    if m == 'ambar': return cheio(p, (.85, .24, .01)), np.full(N, .8, 'f4'), r
    if m == 'lente':
        am = .30 + .7 * sg(-1.4, 2.8, .5 * fbm(w, .05, 301, 5) + 1.6 * sg(.66, .75, z)); mi = np.clip(riscos(w, nw, [((.56 * np.sign(x.mean()), -1.8, .67), (.12, .05, .04), 60)], 302, (.004, .02), .0002), 0, 1); return mix(cheio(p, (.62, .60, .52)), C(.70, .56, .30), am * .6), np.clip(.05 + .11 * am + .20 * mi, 0, .5), r + .22 * am + .2 * mi
    c = cheio(p, (.030, .045, .040)); base = .16; s = np.where(b == 'parabrisa', L_(y + .950, z - 1.015), 0 * z); lim = 0 * z; d = .12 + .03 * fbm(w, .06, 303, 5) + .03 * fbm(w, .0018, 304, 2)
    if b == 'parabrisa':
        d = .30 + .035 * fbm(w, .09, 305, 5) + .035 * fbm(w, .0016, 306, 2)
        for cx, r0, r1 in ((.02, .115, .560), (-.606, .105, .515)):
            R = L_(x - cx, s + .015); an = np.degrees(np.arctan2(s + .015, x - cx)); de = sg(r1 + .004, r1 - .004, R + .002 * fbm(w, .01, 307, 3)) * sg(r0 - .004, r0 + .004, R) * sg(2, 7, an) * sg(112, 107, an); lim = np.maximum(lim, de * (.93 + .05 * fbm(np.stack([R * 1., 0 * R, 0 * R], 1), .0011, 308, 2))); bd = np.exp(-((R - r1 - .002) / .005) ** 2) * sg(2, 7, an) * sg(114, 107, an); d = d + .16 * bd * (1 - lim); ef = np.exp(-((an - 109) / 1.6) ** 2) * sg(r1, r1 - .01, R) * sg(r0, r0 + .01, R); d = d + .18 * ef
        d = d * (1 - .88 * np.clip(lim, 0, 1)) + .05
    elif b == 'vidro_t':
        d = .38 + .03 * fbm(w, .09, 309, 5) + .035 * fbm(w, .0016, 310, 2); import arte; I = arte.D['me_lava']; H_, W_ = I.shape[:2]; u = (.37 - x) / .74 * W_; v = (1 - (z - 1.03) / .26) * H_; ok = (u > 0) & (u < W_ - 1) & (v > 0) & (v < H_ - 1); a_ = np.zeros(N, 'f4'); a_[ok] = nd.map_coordinates(I[..., 3], [v[ok], u[ok]], order=1); d = d * (1 - .86 * a_)
    if b == 'parabrisa':   # adesivo velho arrancado pela metade, no canto baixo do passageiro
        a_ = E_(np.abs(x + .520) - .032, np.abs(s - .085) - .026); fi = sg(-.1, .15, fbm(w, .013, 520, 4) + (x + .520) * 22) * (a_ < 0); d = d + .55 * fi; co = .16 * (a_ < 0) * (.6 + .4 * fbm(w, .004, 521, 3)); d = d + co
    if b in ('vidro_l2',) and x.mean() < 0:   # dedo de crianca
        for cy, cz, g_ in ((.50, 1.075, 1.), (.56, 1.10, .8), (.46, 1.13, .7), (.66, 1.07, .8)):
            for k_ in range(4): t_ = -.35 + .24 * k_; u_, v_ = y - cy - .026 * np.sin(t_) * 1.4, z - cz - .026 * np.cos(t_); e_ = L_(u_ / .0050, v_ / .0075); d = d + .22 * g_ * sg(1.05, .7, e_) * (.6 + .4 * np.sin(e_ * 16))
            d = d + .10 * g_ * sg(1.1, .6, L_((y - cy) / .017, (z - cz + .004) / .014))
    ch = sg(1.0, 1.9, np.abs(fbm(w * C(3, 3, .08), .03, 311, 4))) * .06; d = np.clip(d + ch, .0, .7); col = mix(c, PO * 1.05, np.clip(d / (base + d), 0, 1)); return col, np.clip(base + (1 - base) * d, 0, .9), np.clip(.02 + .75 * d, 0, .7)
