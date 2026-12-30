"""Silva & Wilson Autenticado, segunda forma (Direção, 30/12): cano cônico, haste solta embaixo, moldura fina, cabo inteiro de nogueira. Casca de jogo."""
from comum import *
S, parte, malha = oficina(); TOM = dict(corpo=.24, cano=.24, tambor=.33, cabo=.13, cao=.40, gatilho=.40, haste=.42, grua=.27, botao=.36, miudos=.40, medalha=.6)
A, T = 12.6, -.4
def P(*pts): return [((608 - p[0]) * .455 - 39.4, (413 - p[1]) * .45 - .4) + tuple(p[2:]) for p in pts]
@parte('cano', (8, 118, -12, 12, -9, 33), .3)
def _(X, Y, Z, det):
    y = np.abs(Y); r = np.hypot(Y, Z - A); R = 7.5 + 1.5 * suave(-X, -98, -22) ; a = smax(r - R, smax(18. - X, X - 112, .1), 1.); a = smin(a, smax(r - 9.3, smax(12. - X, X - 25.5, .1), 1.4), 1.8)       # ombro junto da moldura
    orelha = smax(smax(d2(curvo((60, -4.2), (62, -5.8), (70, -5.8), (73, -3), (75, 5, 1), (54, 5, 1)), X, Z), 0 * y + y - 3.9, 1.2), 0 * X - 9, .1); a = smin(a, orelha, 1.6)                                          # orelha que segura a haste
    m = smax(d2(curvo((80, 18, 1), (82, 21.4), (87, 25.2), (94, 27.4), (101, 27.4), (106, 25), (108.6, 21.4), (109.4, 18, 1)), X, Z), y - 1.75, .35); b = smax(caixa(X, y, Z, 78, 110.4, -1, 2.8, 17, 21., .8), 0 * X - 9, .1); a = smin(a, b, 1.6); a = np.minimum(a, m)
    a = menos(a, r - 4.6, .2); return menos(a, smax(r - 6.2, 111.3 - X, .1), .5)
JAN = perfil([(5.6, -19.8), (5.6, 18.3), (-39.9, 18.3), (-39.9, -19.8)], 1.6)
CORPO = curvo((22.6, 21, 1), (22.6, 2, 1), (22.2, -6), (20.6, -12, 1), (21, -30), (18, -34.4), (12, -34.6), (4, -33.2, 1), (-49, -33.4, 1), (-58, -38), (-66, -41.6), (-73, -42.4, 1), (-88, -36, 1), (-94.4, -10, 1), (-90, -7.6), (-80, -4.8), (-70, -.6), (-62.4, 6.4), (-56.4, 14.6), (-52.4, 21), (-48.8, 23.6), (-44, 24, 1), (14, 23.6, 1))
CABO = curvo((-62, -8, 1), (-94.8, -8.4, 1), (-98, -16), (-102.8, -30), (-110.6, -48), (-119.8, -70), (-127.4, -91), (-130.4, -102), (-129.6, -106.4, 1), (-85.2, -104, 1), (-84, -98), (-85.4, -84), (-85.6, -70), (-82.6, -58), (-77.4, -47.4), (-73.6, -40.6), (-72.6, -33), (-75, -25), (-82, -17), (-90, -10))
@parte('corpo', (-128, 25, -20, 20, -109, 27), .42)
def _(X, Y, Z, det):
    y = np.abs(Y); p = d2(CORPO, X, Z); w = 7.7 - .9 * suave(-X, 72, 94); a = smax(p, y - w, 1.6); a = smax(a, (y * .62 + Z * .785) - (.62 * 7.7 + .785 * 20.4), .8)
    esc = smax(smax(cilx(Y, Z, 0, T, 17.), 0 * X - 9, .1), smax(-49.6 - X - .30 * (17 - np.hypot(Y, Z - T)) * 0, X + 40.6, .2), 2.4); esc = smax(esc, corte((-1, .85, 0), (-46.6, 13.4, 0))(X, y, Z), 1.6); a = smin(a, esc, 3.2); a = smin(a, smax(np.hypot(Y, Z - A) - 9.8, smax(7.6 - X, X - 22.4, .1), 1.4), 4.)
    a = np.minimum(a, smax(smax(d2(CABO, X, Z) + 1.2, y - 5.8, .4), 0 * X - 9, .1)); a = menos(a, d2(JAN, X, Z), .5); a = menos(a, smax(smax(y - 1.5, 22.4 - Z, .2), X + 6, .1), .2)
    a = menos(a, caixa(X, Y, Z, -84, -57.6, -2.7, 2.7, -8, 30, .4), .3)
    f = curvo(*P((527, 484, 1), (526, 508), (530, 529), (541, 546), (560, 558), (582, 562), (605, 558), (623, 545), (634, 525), (640, 503), (646, 486, 1))); g = curvo(*P((534.6, 484, 1), (533, 510), (538.6, 528), (549, 541), (565, 550), (582, 553), (603, 549.6), (617, 539), (625, 522), (628.6, 505), (628, 486, 1)))
    a = smin(a, smax(smax(d2(f, X, Z), -d2(g, X, Z), .6), y - 3.4 - 1.5 * suave(-X, 34, 52), 1.7), 2.2); a = menos(a, smax(np.abs(Z + 33) - 7, smax(np.abs(X + 30) - 10, y - 2.8, .3), .3), .3)
    lin = np.abs(d2(curvo((-2, -26, 1), (-40, -25.4, 1), (-47, -20), (-50, -6), (-56, 5), (-66, .6), (-76, -5.6), (-84, -9, 1), (-82, -17), (-74, -26), (-70, -35), (-60, -35), (-50, -30.6), (-4, -30.4, 1)), X, Z)) - .13; return menos(a, smax(lin, 7.2 + Y, .05), .06)
@parte('grua', (3, 23, -11, 12, -35, 9), .3)
def _(X, Y, Z, det):
    a = smax(smax(cilx(Y, Z, 0, T, 7.2), smax(6.6 - X, X - 20.6, .1), .5), -22 - Z, .1); b = smax(caixa(X, Y, Z, 7.4, 20.4, -4, 8.3, -30, -1, 5.), 0 * X - 9, .1); c = smax(np.hypot(Y - 3.4, Z + 28.6) - 6., smax(5.6 - X, X - 22.4, .1), 1.); return np.minimum(smin(a, b, 4.), c) if False else smin(smin(a, b, 4.), c, 2.)
@parte('tambor', (-41, 9, -20, 20, -22, 19), .32)
def _(X, Y, Z, det):
    z = Z - T; r = np.hypot(Y, z); an = np.arctan2(Y, z); a = smax(r - 18.4, smax(-39.4 - X, X - 4.8, .1), .5); a = smax(a, (r + X) * .7071 - (17.6 + 3.8) * .7071, .5)
    q = (an + np.pi / 6) % (np.pi / 3) - np.pi / 6; q2 = an % (np.pi / 3) - np.pi / 6
    dx = np.minimum(X + 17., 0); g = np.sqrt((r * np.sin(q2)) ** 2 + (r * np.cos(q2) - 22.2) ** 2 + (dx * .62) ** 2) - 6.9; a = menos(a, g, .7)                        # sulco comprido, em gota
    a = menos(a, np.hypot(r * np.sin(q), r * np.cos(q) - 12.4) - 4.1, .3); a = menos(a, r - 3., .2); a = menos(a, smax(smax(np.abs(r * np.sin(q + .10)) - 1.7, np.abs(X + 32.4) - 2.6, .9), 17.3 - r, .1), .2)
    return menos(a, smax(np.abs(X + 37.2) - .3, 18.05 - r, .05), .1)
@parte('haste', (6, 90, -6, 6, -7, 6), .25)
def _(X, Y, Z, det):
    a = tubo(X, Y, Z, 8, 60., T, 2.6, .4); r = np.hypot(Y, Z - T); p = smax(r - 3.4 + .5 * suave(X, 66, 82), smax(55. - X, X - 60.4, .1), .8); an = np.arctan2(Y, Z - T); p = menos(p, smax(.35 - np.abs(((an * 9 / np.pi) % 1) - .5), 2.9 - r, .05), .08); b = tubo(X, Y, Z, 72, 84.5, T + .6, 2.5, 1.2) if False else p; return np.minimum(a, b)
@parte('cao', (-96, -52, -5, 5, -8, 32), .22)
def _(X, Y, Z, det):
    p = curvo((-58, -6, 1), (-57.4, 6), (-59, 12.6), (-63.4, 16.4), (-68, 17.6), (-71.4, 20.4), (-75.4, 23), (-78, 22.4), (-79, 20.4), (-77, 18.6), (-74, 16.4), (-72.4, 13), (-73.6, 7), (-78, 2), (-82, -3), (-82, -7, 1)); y = np.abs(Y); a = smax(d2(p, X, Z), y - 2.5 - 1.9 * suave(-X, 68, 74) * suave(Z, 14.6, 18), .7)
    for i in range(5): a = menos(a, smax(np.abs(X + 71.4 + i * 1.35) - .3, 19.6 - .55 * (X + 71) * -.6 - Z, .05), .08)
    return a
@parte('gatilho', (-46, -12, -5, 5, -62, -28), .2)
def _(X, Y, Z, det):
    p = curvo(*P((571, 480, 1), (577, 496), (580, 512), (578, 526), (571, 537), (561, 544.6), (557, 548.6), (560, 551), (570, 549), (582, 542), (591, 530), (597, 515), (603, 499), (613, 480, 1))); y = np.abs(Y); a = smax(d2(p, X, Z), y - 3.3, 1.5)
    for i in range(-2, 3): a = menos(a, smax(np.abs(Y - i * 1.25) - .26, smax(-X - 27, Z + 37, .1), .1), .1)
    return a
@parte('cabo', (-134, -68, -20, 20, -110, -5), .38)
def _(X, Y, Z, det):
    y = np.abs(Y); p = d2(CABO, X, Z); w = 8.6 + 6. * suave(-Z, 14, 56) - .6 * suave(-Z, 62, 80) + 1.3 * suave(-Z, 84, 106); a = smax(p, y - w, 7.5); a = smax(a, 5.9 - y, .2)
    eixo = -101. + (Z + 74) * .25; q = smax(smax(np.abs(X - eixo) - 13.8 + .1 * (Z + 74), smax(Z + 45.5, -100.6 - Z, .1), 3.), 5 - y, .1); los = np.abs(X + 101.) / 5.4 + np.abs(Z + 74.6) / 11 - 1; xis = lambda s: np.abs(((X * .84 + s * Z * .54) % 1.9) - .95) - .26
    if det: qq = np.maximum(q, -los * 4); a = a + .34 * suave(-qq, 0, .3) * np.minimum(suave(-xis(1), -.25, .15) + suave(-xis(-1), -.25, .15), 1); a = menos(a, smax(np.abs(q) - .4, 6 - y, .1), .2); a = menos(a, smax(np.abs(los * 4) - .35, smax(q, 6 - y, .1), .1), .12)
    a = menos(a, smax(furo_y(X, Z, -101., -74.6, 3.), 12.6 - y, .1), .2); return a
@parte('medalha', (-102, -80, -16, 16, -50, -26), .25)
def _(X, Y, Z, det):
    y = np.abs(Y); w = 8.6 + 6. * suave(-Z, 14, 56); r = np.hypot(X + 90.6, Z + 37.4); a = smax(r - 5., smax(y - w - .9, 8 - y, .1), .5); return menos(a, smax(np.abs(r - 3.7) - .3, w + .3 - y, .05), .1)
@parte('botao', (-78, -56, 5, 16, -16, 0), .2)
def _(X, Y, Z, det):
    los = smax(d2(curvo((-59.4, -5.2), (-61, -11.4), (-66, -13.8), (-71.6, -12.6), (-73.4, -7.6), (-71.4, -3.6), (-64, -3)), X, Z), 0 * X - 9, .1); a = smax(los, smax(6 - Y, Y - 11.4 + .12 * (X + 73), .1), 1.); 
    xis = lambda s: np.abs(((X + s * Z) % 1.9) - .95) - .3
    if det: a = a + .3 * suave(Y, 9, 9.4) * suave(-los, .8, 1.2) * np.minimum(suave(-xis(1), -.2, .1) + suave(-xis(-1), -.2, .1), 1)
    return a
@parte('miudos', (-106, 18, -18, 18, -78, 4), .25)
def _(X, Y, Z, det):
    o = paraf(X, Y, Z, 0, -28.2, 2.3, 8.2, .6, -1)
    for x, z, an in ((-80, -8.4, 1.1), (-66, -36.6, -.4)): o = np.minimum(o, paraf(X, Y, Z, x, z, 2.1, 7.9, an, -1))
    o = np.minimum(o, paraf(X, Y, Z, -56.4, -9.6, 2.2, 8.4, .3, 1))
    for s in (1, -1): o = np.minimum(o, paraf(X, Y, Z, -101., -74.6, 2.7, 13.8, .7, s))
    return o
MAT = dict(cabo='nogv', medalha='latao', gatilho='claro', cao='claro', miudos='claro', botao='claro', haste='claro')
