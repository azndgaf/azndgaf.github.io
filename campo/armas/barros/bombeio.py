"""Coice Portão: espingarda de bombeio, de portaria."""
from comum import *
S, parte, malha = oficina(); TOM = dict(caixa=.22, cano=.24, tubo=.25, telha=.13, coronha=.13, soleira=.09, gatilho=.38, guarda=.18, miudos=.40, barras=.36)
A, T = 13., -14.6
@parte('cano', (92, 572, -14, 14, -2, 36), .55)
def _(X, Y, Z, det):
    y = np.abs(Y); r = np.hypot(Y, Z - A); a = smax(r - 10.6 - 1.4 * suave(-X, -190, -110), smax(96. - X, X - 566, .1), .5); a = menos(a, r - 9.0, .3)
    fita = smax(smax(y - 3.3, smax(Z - 29.4, 27.0 - Z, .1), .25), smax(100. - X, X - 556, .1), .3)                                 # fita ventilada
    for i in range(12): fita = np.minimum(fita, smax(smax(y - 1.8, smax(Z - 27.6, 20 - Z, .1), .3), np.abs(X - 118 - i * 38.5) - 3.6, .8))
    if det:
        for i in range(90): pass
        fita = menos(fita, smax(np.abs((X % 3.2) - 1.6) - .5, 29.0 - Z, .1), .08)
    m = smax(d2(perfil([(532, 28), (556, 28), (555, 30), (541, 34.4), (539, 34.4)], .3), X, Z), y - 1.7, .3); return np.minimum(np.minimum(a, fita), m)
@parte('tubo', (96, 562, -18, 18, -34, 14), .55)
def _(X, Y, Z, det):
    y = np.abs(Y); a = tubo(X, Y, Z, 98, 530, T, 11.4, .3); r = np.hypot(Y, Z - T); an = np.arctan2(Y, Z - T)
    c = smax(r - 13.2, smax(518. - X, X - 556, .1), 1.6); c = menos(c, smax(.30 - np.abs(((an * 14 / np.pi) % 1) - .5), smax(np.abs(X - 533) - 8, 12.7 - r, .1), .1), .12); c = menos(c, smax(np.abs(X - 545) - .8, 12.4 - r, .1), .2)
    b = smax(smin(r - 13.4, np.hypot(Y, Z - A) - 12.9, 3.), np.abs(X - 498) - 7.5, .8); b = menos(b, np.hypot(Y, Z - A) - 10.2, .1); arg = smax(np.abs(np.hypot((X - 498) * .8, Z + 34) - 5) - 1.3, y - 1.4, .5)
    return np.minimum(np.minimum(a, c), b)
@parte('barras', (92, 214, -14, 14, -20, -8), .4)
def _(X, Y, Z, det): return caixa(X, np.abs(Y), Z, 94, 212, 10.8, 12.9, -18.6, -10.4, .4)
@parte('telha', (184, 362, -26, 26, -42, 8), .5)
def _(X, Y, Z, det): # telha: barriga de madeira, costela em ferradura
    y = np.abs(Y); t = suave(X, 188, 206) * suave(-X, -358, -334); p = perfil([(190, -2), (190, -29), (200, -36), (232, -39.4), (300, -39.4), (338, -36), (356, -28), (356, -2), (346, 2.4), (200, 2.4)], 4)
    a = smax(d2(p, X, Z), y - 18.2 - 3.4 * t, 10.); a = menos(a, np.hypot(Y, Z - A) - 13.2, .8); a = menos(a, np.hypot(Y, Z - T) - 11.6, .4)
    for i in range(9): a = menos(a, smax(np.abs(X - 214 - i * 14.6 - .020 * (Z + 16) ** 2) - 1.7, smax(np.abs(Z + 17) - 16.5, 15 - y - .5 * np.maximum(-Z - 26, 0), .5), 1.), .7)
    return a
CX = perfil([(100, 27.4), (100, -27), (96, -28.6), (-84, -28.6), (-98, -27.4), (-101, -24), (-101, 11.5), (-93, 18.6), (-76, 26.4), (-68, 27.4)], 1.2)
@parte('caixa', (-104, 103, -20, 20, -31, 30), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(d2(CX, X, Z), y - 16.6, .8); a = smax(a, np.hypot(np.maximum(y - 5.4, 0), np.maximum(Z - 15.4, 0)) - 11.8, .4)      # topo arredondado
    a = menos(a, smax(caixa(X, y, Z, -78, 92, 16.1, 30, -20, 5.6, 1.2), corte((-1, 0, .8), (-66, 0, -20))(X, y, Z), 1.), .25)                     # painel lateral rebaixado
    a = menos(a, caixa(X, Y, Z, -4, 74, -30, -7, 3.6, 21.5, 3.), .4); a = menos(a, caixa(X, Y, Z, 6, 92, -11.4, 11.4, -40, -18, 4.), .5)
    a = menos(a, smax(np.hypot(Y, Z - A) - 11.8, 92 - X, .1), .3); a = menos(a, smax(np.abs(X - 91) - .25, 0 * X - 9 + 9 - 0 * y, .02), .05) if False else a
    return smin(a, smax(smax(np.abs(X + 74) - 8, y - 5.4, 1.2), smax(24 - Z, Z - 29.2, .1), 1.), .6) if False else a
@parte('ferrolho', (-6, 78, -16, 0, 0, 25), .4)
def _(X, Y, Z, det): a = smax(np.hypot(Y, Z - 12.6) - 13.2, smax(-3 - X, X - 73, .1), .4); a = smax(a, Y + 6, .1); return menos(a, caixa(X, Y, Z, 40, 72, -30, -12.2, 13.4, 17.6, .4), .2)
@parte('guarda', (-98, 16, -10, 10, -64, -26), .4)
def _(X, Y, Z, det):
    y = np.abs(Y); b = smax(d2(perfil([(12, -27), (10, -33), (-2, -35), (-84, -35), (-92, -31), (-92, -27)], 1), X, Z), y - 8.6, 1.); f = curvo((-2, -32, 1), (-4.6, -44), (-9.6, -54), (-18, -60), (-30, -61.6), (-54, -61), (-66.6, -57), (-75, -47.6), (-82, -32, 1)); g = curvo((-7, -33.6, 1), (-9, -44), (-13.4, -52.4), (-20.6, -57), (-31, -58), (-53, -57.4), (-63.6, -54), (-70.6, -45.6), (-75.6, -33.6, 1))
    a = smin(b, smax(smax(d2(f, X, Z), -d2(g, X, Z), .6), y - 5.2, 1.6), 2.); return menos(a, smax(furo_y(X, Z, -80, -36, 0), y - 99, .1), .1)
@parte('gatilho', (-58, -28, -5, 5, -58, -30), .25)
def _(X, Y, Z, det): return smax(d2(perfil([(-34, -31), (-35.6, -40), (-35.4, -47), (-31.4, -54), (-33.6, -56), (-39.6, -51), (-43, -43), (-46, -31)], .9), X, Z), np.abs(Y) - 3.8, 1.3)
COR = curvo((-99.5, 12.4, 1), (-116, 11.4), (-140, 5.4), (-164, 1.0), (-190, -1.4), (-416, -17.4, 1), (-424, -152, 1), (-412, -150.4), (-300, -103), (-226, -75), (-200, -69.6), (-178, -71.6), (-163, -74.6), (-152, -71.4), (-141, -57), (-127, -40), (-113, -30.4), (-99.5, -27, 1))
@parte('coronha', (-408, -96, -24, 24, -150, 18), .65)
def _(X, Y, Z, det):
    y = np.abs(Y); p = d2(COR, X, Z); w = 16.3 + .8 * suave(-X, 104, 118) - 1.4 * suave(-X, 120, 150) + 5.4 * suave(-X, 170, 330); a = smax(p, y - w, 12.); m = smax(p, y - w, 4.); s = suave(-X, 100, 132); a = m * (1 - s) + a * s
    a = smax(a, -(X + 400.7 + (Z + 16) * .0622), .2)
    face = np.exp(-((X + 290) / 60) ** 2) * suave(Z, -62, -30) * 3.4 * (Y > 0); a = a - face * suave(Y, 6, 16)
    if det:
        q = smax(smax(p + 5.5, np.abs(X + 150 + .5 * (Z + 36)) - 26, 2.), w - 4 - y, .5); xis = lambda s: np.abs(((X * .82 + s * Z * .57) % 3.1) - 1.55) - .4; a = a + .4 * suave(-q, 0, .5) * np.minimum(suave(-xis(1), -.3, .2) + suave(-xis(-1), -.3, .2), 1); a = menos(a, smax(np.abs(q) - .4, 8 - y, .1), .15)
    return a
@parte('soleira', (-428, -398, -24, 24, -150, -10), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); p = curvo((-386, -15.2, 1), (-413, -17), (-417.4, -24), (-415.4, -60), (-416, -100), (-420.6, -138), (-418.6, -145, 1), (-380, -136, 1)); q = X + 400.8 + (Z + 16) * .0622; a = smax(smax(d2(p, X, Z), y - 20.8, 9.), q, .2)
    for i in range(4): a = menos(a, smax(smax(np.abs(q + 4 + i * 2.6) - .55, np.abs(Z + 80) - 50, .3), 19.9 - y, .1), .2)
    return a
@parte('miudos', (-100, 40, -20, 20, -36, 33), .35)
def _(X, Y, Z, det):
    o = None
    for x, z, an in ((-58, -16, .6), (22, -23.6, -.5)):
        for s in (1, -1): q = paraf(X, Y, Z, x, z, 3.1, 17.2, an, s); o = q if o is None else np.minimum(o, q)
    y = np.abs(Y); t = smax(smax(np.abs(X + 72) - 7.5, y - 4.6, 1.4), smax(24.4 - Z, Z - 29.6 + .16 * (X + 72), .1), .8)                          # trava em cima, traço da segunda arma
    for i in range(5): t = menos(t, smax(np.abs(X + 67 + i * 2.3) - .5, 28.2 - Z - .16 * -(X + 72), .1), .15)
    al = smax(np.hypot(Y, Z + 36) - 0 if False else 9 + 0 * X, 0 * X, .1); return np.minimum(o, t)
