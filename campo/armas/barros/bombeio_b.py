"""Coice Portão, segunda forma (Direção, 30/12): cano e tubo grossos, telha de madeira em anéis, caixa lisa, coronha com punho de verdade, cartucheira na esquerda. Casca de jogo."""
from comum import *
S, parte, malha = oficina(); TOM = dict(caixa=.22, cano=.24, tubo=.25, telha=.13, coronha=.13, soleira=.09, gatilho=.38, guarda=.18, miudos=.40, barras=.36, ferrolho=.4, sela=.1, cart=.3, base=.5, massa=.6)
A, T = 13.4, -15.4
@parte('cano', (92, 556, -17, 17, -4, 38), .55)
def _(X, Y, Z, det):
    r = np.hypot(Y, Z - A); R = 11. + 1.7 * suave(-X, -260, -110) + 1.3 * suave(-X, -140, -104); a = smax(r - R, smax(96. - X, X - 549, .1), .9); a = menos(a, r - 9.1, .4)
    p = smax(smax(np.abs(X - 538) - 5.5, np.abs(Y) - 2.6, 1.2), smax(Z - 26.4, 18 - Z, .1), .9); return smin(a, p, .9)
@parte('massa', (530, 546, -4, 4, 24, 33), .25)
def _(X, Y, Z, det): return np.sqrt((X - 538) ** 2 + Y ** 2 + (Z - 28) ** 2) - 2.3
@parte('tubo', (96, 552, -20, 20, -34, 14), .55)
def _(X, Y, Z, det):
    y = np.abs(Y); a = tubo(X, Y, Z, 98, 512, T, 12.5, .3); r = np.hypot(Y, Z - T); an = np.arctan2(Y, Z - T)
    c = smax(r - 14.3, smax(500. - X, X - 541, .1), 2.2); c = menos(c, smax(.30 - np.abs(((an * 15 / np.pi) % 1) - .5), smax(np.abs(X - 513) - 7, 13.6 - r, .1), .1), .12)
    for x0 in (523.5, 527.5): c = menos(c, smax(np.abs(X - x0) - .7, 13.4 - r, .1), .2)
    b = smax(smin(r - 14.6, np.hypot(Y, Z - A) - 13.6, 5.), np.abs(X - 478) - 8.5, 1.2); b = menos(b, np.hypot(Y, Z - A) - 11.1, .1); par = smax(np.hypot(X - 478, Z + 1.2) - 3.1, y - 14.6, .5); b = smin(b, par, .5)
    arg = smax(np.abs(np.hypot((X - 534) * .75, Z + 34) - 4.6) - 1.4, y - 1.6, .6); return np.minimum(np.minimum(a, c), np.minimum(b, arg if False else b))
@parte('barras', (92, 176, -15, 15, -21, -9), .4)
def _(X, Y, Z, det): return caixa(X, np.abs(Y), Z, 94, 174, 11.6, 13.8, -19.4, -11.4, .4)
@parte('telha', (160, 358, -28, 28, -44, 10), .5)
def _(X, Y, Z, det): # telha de anéis: quase redonda, com os dois cabos lisos
    y = np.abs(Y); q = np.hypot(Y, (Z - T) * (1 - .04 * np.sign(Z - T))); w = 21.6 - 2.6 * suave(-X, -186, -166) - 3. * suave(X, 336, 354); a = smax(q - w, smax(164. - X, X - 354, .1), 3.); a = menos(a, np.hypot(Y, Z - A) - 13.8, 1.2); a = menos(a, q - 12.7, .3)
    a = smax(a, Z - 4.4, 2.)
    for i in range(11): a = menos(a, smax(np.hypot((X - 193 - i * 13.1) / 3.7, (q - 22.6) / 3.3) * 3.3 - 3.3, 0 * X - 99, .1), 1.1)
    return a
CX = perfil(curvo((101, 27.8, 1), (101, -28.6, 1), (92, -30.4), (-92, -30.4), (-104, -29, 1), (-106, 9, 1), (-101, 16), (-88, 23.6), (-70, 27.4), (-50, 27.8, 1)), .8)
@parte('caixa', (-112, 106, -22, 22, -34, 31), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(d2(CX, X, Z), y - 17.4 + .8 * suave(-X, 60, 104), 1.2); a = smax(a, np.hypot(np.maximum(y - 4.6, 0), np.maximum(Z - 14.6, 0)) - 13.2, .5)
    a = menos(a, smax(caixa(X, Y, Z, -8, 74, -30, -8, 2.6, 20.4, 5.), 0 * X - 99, .1), .5); a = menos(a, caixa(X, Y, Z, 2, 92, -12, 12, -44, -20, 5.), .8)          # janela e boca de carga
    a = menos(a, smax(np.hypot(Y, Z - A) - 12.6, 92 - X, .1), .3); a = menos(a, smax(np.abs(X - 93.5) - .35, smax(15.6 - y, 0 * X - 99, .1), .05), .08)
    fe = smax(np.abs(np.hypot(X + 62, (Z - 1) * .9) - 8) - 1.1, Z - 6.4, .3); a = menos(a, smax(fe, 16.6 - y, .1), .15)
    for an in (-2.5, -1.9, -1.24, -.64): a = menos(a, smax(np.hypot(X + 62 - 11.6 * np.cos(an), Z - 1 - 12.6 * np.sin(an)) - .8, 16.4 - y, .1), .1)
    v = smax(np.abs(d2(perfil([(-84, 14.4), (-84, 13), (-30, 13), (-30, 14.4)], .3), X, Z)) - 0 * X - .0, 0 * X + 1, .1)
    return a
@parte('ferrolho', (-10, 78, -17, 0, -2, 25), .4)
def _(X, Y, Z, det): a = smax(np.hypot(Y, Z - 12.4) - 14., smax(-7 - X, X - 73, .1), .4); a = smax(a, Y + 6, .1); a = menos(a, caixa(X, Y, Z, 48, 72, -30, -13., 12.4, 17.4, .5), .2); return menos(a, smax(np.abs(X - 20) - .5, Y + 12.6, .05), .1)
@parte('guarda', (-110, 20, -12, 12, -68, -28), .4)
def _(X, Y, Z, det):
    y = np.abs(Y); b = smax(d2(curvo((8, -29, 1), (6, -33.4), (-4, -35.4), (-88, -36), (-100, -33.4), (-103, -29, 1)), X, Z), y - 10.4, 1.4)
    f = curvo((4, -32, 1), (0, -41), (-6.4, -52), (-17, -59.6), (-32, -62.4), (-54, -61.6), (-68, -57), (-78, -48.6), (-90, -38), (-98, -33, 1)); g = curvo((-9, -34.4, 1), (-10.6, -42), (-15, -50.6), (-22.6, -56), (-33, -58.4), (-53, -57.8), (-64.4, -54), (-71.6, -46.6), (-74, -38), (-74, -34.4, 1))
    w = 5.6 + 1.2 * np.exp(-((X + 40) / 26) ** 2); a = smin(b, smax(smax(d2(f, X, Z), -d2(g, X, Z), .7), y - w, 1.8), 2.4); bt = smax(np.hypot(X + 84, Z + 40.6) - 4., y - 9.2, .7); return smin(a, bt, .6)
@parte('gatilho', (-62, -28, -5, 5, -58, -30), .25)
def _(X, Y, Z, det): return smax(d2(curvo((-36, -32, 1), (-38.6, -40), (-39, -46), (-36.6, -52), (-33, -55.6), (-35.6, -57), (-41.4, -53), (-45.6, -46), (-48.4, -39), (-50, -32, 1)), X, Z), np.abs(Y) - 3.9, 1.4)
COR = curvo((-104.6, 11., 1), (-118, 9.), (-138, 3.6), (-160, -1.6), (-180, -3.4), (-196, -1), (-214, .8), (-240, .2), (-441, -15, 1), (-452, -148, 1), (-440, -146), (-330, -111), (-262, -91.6), (-232, -86), (-216, -86.6), (-205, -91), (-195, -92.6), (-186, -87), (-174, -71), (-158, -54), (-138, -41.6), (-118, -35), (-104.6, -32, 1))
@parte('coronha', (-436, -101, -26, 26, -152, 18), .65)
def _(X, Y, Z, det):
    y = np.abs(Y); p = d2(COR, X, Z); w = 16.8 - 1.2 * suave(-X, 120, 150) + 1. * np.exp(-((X + 190) / 26) ** 2) * suave(-Z, 40, 70) + 5.2 * suave(-X, 200, 340); s = suave(-X, 106, 128); a = smax(p, y - w, 3.) * (1 - s) + smax(p, y - w, 13.) * s
    a = smax(a, -(X + 424.6 + (Z + 16) * .084), .2); q0 = smax(np.hypot((X + 176) * .55, Z - 5.5) - 10.5, 9.5 - y, 3.); a = menos(a, q0, 4.)                                                   # canelura atrás do punho
    if det:
        q = smax(smax(p + 5, smax(np.abs(X + 168 + .62 * (Z + 44)) - 27, Z + 14 + .22 * (X + 168), .5), 1.5), w - 5 - y, .5); xis = lambda s: np.abs(((X * .86 + s * Z * .51) % 2.9) - 1.45) - .38; a = a + .42 * suave(-q, 0, .5) * np.minimum(suave(-xis(1), -.3, .2) + suave(-xis(-1), -.3, .2), 1); a = menos(a, smax(np.abs(q) - .45, 7 - y, .1), .15)
    return a
@parte('soleira', (-466, -414, -26, 26, -154, -8), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); p = curvo((-400, -11.9, 1), (-436, -14.6), (-444.6, -19), (-444, -50), (-444.6, -90), (-450, -134), (-451, -145), (-446, -149.6, 1), (-400, -133.6, 1)); q = X + 424.8 + (Z + 16) * .084; a = smax(smax(d2(p, X, Z), y - 22.2, 11.), q, .2)
    a = menos(a, smax(np.abs(q + 3.4) - .7, 0 * X - 99, .1) + 90 * (p[0][0] * 0), .1) if False else a
    for i in range(3): a = menos(a, smax(smax(np.abs(q + 7.5 + i * 3.4) - .8, np.abs(Z + 82) - 47, .3), 21. - y, .1), .3)
    return a
@parte('miudos', (-104, 10, -22, 22, -30, 33), .35)
def _(X, Y, Z, det):
    o = 0 * X + 9.
    for x, z in ((-74, -20), (-20, -24.4)): o = np.minimum(o, smax(furo_y(X, Z, x, z, 3.4), np.abs(Y) - 18., .5))
    return o
@parte('sela', (-66, 74, 16, 43, -24, 15), .4)
def _(X, Y, Z, det):
    a = caixa(X, Y, Z, -62, 70, 17.4, 20, -20, 11, 2.)
    for i in range(6): a = np.minimum(a, smax(np.hypot(X + 51 - i * 22, Y - 28.6) - 12.1, smax(np.abs(Z + 4 ) - 8.5, Y - 41.2, .1), .8))
    a = smax(a, 17.4 - Y, .1)
    for i in range(6): a = menos(a, np.hypot(X + 51 - i * 22, Y - 28.6) - 10.3, .2)
    return a
def _cart(X, Y, Z, z0, z1, r, k): 
    o = 0 * X + 9.
    for i in range(6): d = 1.6 * np.sin(i * 2.4); o = np.minimum(o, smax(np.hypot(X + 51 - i * 22, Y - 28.6) - r, smax(z0 + d - Z, Z - z1 - d, .1), k))
    return o
@parte('cart', (-64, 74, 16, 41, -40, 24), .4)
def _(X, Y, Z, det): return _cart(X, Y, Z, -34, 14, 10.1, 1.6)
@parte('base', (-64, 74, 16, 41, 10, 34), .3)
def _(X, Y, Z, det):
    o = _cart(X, Y, Z, 13.6, 26, 10.3, .3); return np.minimum(o, _cart(X, Y, Z, 26, 28.4, 11.2, .5))
MAT = dict(telha='nog', coronha='nog', soleira='borr', gatilho='claro', ferrolho='claro', miudos='claro', sela='bak', cart='verm', base='latao', massa='latao')
