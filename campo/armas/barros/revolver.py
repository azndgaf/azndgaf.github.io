"""Silva & Wilson Autenticado: revólver médio, quatro dedos de cano."""
from comum import *
S, parte, malha = oficina(); TOM = dict(corpo=.24, cano=.24, tambor=.33, cabo=.13, cao=.40, gatilho=.40, haste=.42, grua=.27, botao=.36, miudos=.40)
A, T = 12., -.4                                                                     # alma e eixo do tambor
@parte('cano', (12, 112, -9, 9, -9, 32), .3)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(smax(cilx(Y, Z, 0, A, 8.6), y - 7.7, .3), smax(16. - X, X - 108, .1), .5)              # lados aplainados
    fita = smax(smax(y - 3.6, smax(Z - 22.8, A - Z, .1), .25), smax(16. - X, X - 107.2, .1), .3); a = smin(a, fita, .6)
    for i in range(18): a = menos(a, smax(np.abs(X - 30 - i * 3.1) - .55, 22.3 - Z, .1), .1)
    luva = smax(smax(y - 5.6, smax(-7.6 - Z, Z - A, .1), 1.6), smax(16. - X, corte((1, 0, -.75), (66, 0, -7.6))(X, y, Z), .1), .6); a = smin(a, luva, .8)
    a = menos(a, tubo(X, Y, Z, 0, 64, T, 3.6), .3); a = menos(a, caixa(X, y, Z, 26, 60, 4.7, 9, -.9, 5.8, 1.0), .25)
    mira = smax(d2(perfil([(78, 20), (106, 20), (105.4, 24.2), (92.6, 30.6), (91.4, 30.6), (90.6, 25), (79, 23.4)], .25), X, Z), y - 1.7, .2)
    for i in range(6): mira = menos(mira, smax(np.abs(X * .42 + Z * .907 - 66.2 - i * 0 - (i - 2.5) * 0) - 0 if False else np.abs((X - 93.4 - i * 1.9)) - .3, corte((-.45, 0, -1), (92.6, 0, 30.2))(X, y, Z), .1), .08)
    a = np.minimum(a, mira); r = np.hypot(Y, Z - A); a = menos(a, r - 4.5, .2); return menos(a, smax(r - 6.0 - (107.4 - X) * -.0, 107.2 - X, .1), .25)
JAN = perfil([(7.4, -20.2), (7.4, 18.6), (-39.8, 18.6), (-39.8, -20.2)], 1.2)
CORPO = curvo((19, 24.4, 1), (18.6, 3, 1), (19, -8, 1), (18, -24, 1), (13, -30.8), (4, -31.6, 1), (-46, -31.8, 1), (-55, -35), (-64, -43), (-72, -44, 1), (-96, -30, 1), (-92.6, -13, 1), (-85, -7.4), (-74, -.5), (-66, 7.6), (-59.4, 18), (-54.6, 23.2), (-50, 24.4, 1))
CABO = curvo((-63, -22, 1), (-68, -14), (-77, -9.2), (-86, -8.4), (-92.6, -11.6, 1), (-98.6, -20), (-104, -34), (-110.4, -52), (-117.6, -78), (-123.2, -101), (-122.4, -106, 1), (-84, -106.4, 1), (-82.4, -100), (-83.6, -84), (-84.2, -70), (-81.4, -56), (-74, -45), (-66.6, -37), (-62.6, -30))
@parte('corpo', (-126, 21, -19, 19, -109, 27), .42)
def _(X, Y, Z, det):
    y = np.abs(Y); p = d2(CORPO, X, Z); w = 8.3 - 1.6 * suave(-X, 78, 92) * suave(-Z, 10, 24); a = smax(p, y - w, 1.0); a = smax(a, (y * .55 + Z * .835) - (.55 * 8.3 +   .835 * 21.0), .4)
    esc = smax(smax(cilx(Y, Z, 0, T, 17.2), y - 15.6, 2.), smax(-52.6 - X, X + 40.4, .2), 1.6); esc = smax(esc, corte((-1, 1.1, 0), (-52, 10.6, 0))(X, y, Z), .8); a = smin(a, esc, 2.6)   # escudo atrás do tambor
    a = np.minimum(a, smax(d2(CABO, X, Z) + .5, y - 6.6, .4)); a = menos(a, d2(JAN, X, Z), .4); a = menos(a, smax(smax(y - 1.7, 23.6 - Z, .2), X + 4, .1), .2)                                  # mira de trás: canaleta
    a = menos(a, caixa(X, Y, Z, -82, -57, -2.9, 2.9, -6, 30, .4), .3)                                                               # vão do cão
    linha = np.abs(d2(perfil([(0, -24), (-44, -24), (-58, 4), (-74, -6), (-88, -14), (-90, -34), (-60, -37), (-4, -29.6)], 3), X, Z)) - .14; a = menos(a, smax(linha, 7.9 + Y, .05), .06)   # tampa lateral
    f, g = curvo((3.4, -29, 1), (4.2, -40), (1.4, -53), (-5, -62.6), (-15, -67.4), (-27, -68), (-38.6, -65), (-47.6, -57.6), (-52.4, -46), (-53, -29, 1)), curvo((.2, -30.8, 1), (.8, -41), (-1.8, -52), (-7.4, -60), (-16.4, -64), (-27.4, -64.6), (-37, -61.8), (-44, -55), (-48, -45), (-48.4, -31.4, 1))
    a = smin(a, smax(smax(d2(f, X, Z), -d2(g, X, Z), .5), y - 3.6 - 1.6 * suave(-X, 34, 48), 1.3), 1.4); a = menos(a, smax(np.abs(Z + 30.6) - 6, smax(np.abs(X + 27) - 9.5, y - 2.9, .3), .3), .3)
    return a
@parte('grua', (5, 21, -10, 12, -32, 8), .3)
def _(X, Y, Z, det):
    a = smax(smax(cilx(Y, Z, 0, T, 7.6), caixa(X, Y, Z, 8.2, 17.6, -30, 30, -40, 20, .2), .4), -20 - Z, .1); b = smax(caixa(X, Y, Z, 8.2, 18.2, 1.2, 9.3, -30.2, -3, 1.6), 0 * X - 9, .1); return smin(a, b, 1.)
@parte('tambor', (-41, 9, -20, 20, -22, 19), .32)
def _(X, Y, Z, det):
    z = Z - T; r = np.hypot(Y, z); an = np.arctan2(Y, z); a = smax(r - 18.2, smax(-39.4 - X, X - 6.6, .1), .4); a = smax(a, (r + X) * .7071 - (17.4 + 5.) * .7071, .3)
    q = (an + np.pi / 6) % (np.pi / 3) - np.pi / 6; q2 = an % (np.pi / 3) - np.pi / 6
    dx = np.minimum(X + 15.5, 0); g = np.sqrt((r * np.sin(q2)) ** 2 + (r * np.cos(q2) - 21.6) ** 2 + (dx * .9) ** 2) - 6.3; a = menos(a, g, .5)                        # sulco curto, de ponta reta
    a = menos(a, np.hypot(r * np.sin(q), r * np.cos(q) - 12.4) - 4.1, .25); a = menos(a, r - 3.2, .2)
    for s in (0,): a = menos(a, smax(smax(np.abs(r * np.sin(q + .10)) - 1.5, np.abs(X + 31.2) - 2.6, .4), 17.2 - r, .1), .15)
    return menos(a, smax(np.abs(X + 36.4) - .35, 17.8 - r, .05), .1)
@parte('haste', (6, 63, -5, 5, -7, 4), .25)
def _(X, Y, Z, det):
    a = tubo(X, Y, Z, 8, 60.6, T, 2.5, .3); p = tubo(X, Y, Z, 51, 61.4, T, 3.3, .6); an = np.arctan2(Y, Z - T); p = menos(p, smax(.35 - np.abs(((an * 9 / np.pi) % 1) - .5), 3.05 - np.hypot(Y, Z - T), .05), .08); return np.minimum(a, p)
@parte('cao', (-92, -52, -4, 4, -6, 30), .22)
def _(X, Y, Z, det):
    p = curvo((-57, -4, 1), (-57.6, 9), (-60.4, 17), (-66, 20.4), (-72.4, 23.8), (-79, 27.2), (-85.6, 27.8, 1), (-87, 25.6, 1), (-81, 22), (-75.6, 16), (-73, 8), (-76, -4, 1)); y = np.abs(Y); a = smax(d2(p, X, Z), y - 2.6 - 1.6 * suave(-X, 74, 80) * suave(Z, 18, 22), .4)
    for i in range(5): a = menos(a, smax(np.abs(X + 79 + i * 1.5) - .35, corte((-.32, 0, -1), (-79, 0, 26.5))(X, y, Z), .05), .08)
    return a
@parte('gatilho', (-40, -10, -5, 5, -62, -28), .2)
def _(X, Y, Z, det):
    p = curvo((-17, -28, 1), (-18, -36), (-20.6, -43.4), (-22.4, -50), (-20.4, -56), (-16.4, -59.6), (-17.4, -61.6), (-22.8, -59.4), (-28, -53), (-30, -44.6), (-31.4, -36), (-34, -28, 1)); y = np.abs(Y); a = smax(d2(p, X, Z), y - 3.5, 1.1)
    for i in range(-2, 3): a = menos(a, smax(np.abs(Y - i * 1.3) - .28, smax(-X - 23.6, Z + 36, .1), .1), .1)
    return a
@parte('cabo', (-128, -58, -19, 19, -109, -5), .38)
def _(X, Y, Z, det):
    y = np.abs(Y); p = d2(CABO, X, Z); w = 11.4 + 3.8 * suave(-Z, 20, 62) - .6 * suave(-Z, 66, 84) + 1.0 * suave(-Z, 88, 104); a = smax(p, y - w, 6.5); a = smax(a, 6.7 - y, .2)
    ch = smax(smax(p + 7.5, Z + 42, 2.), w - 2 - y, .1); xis = lambda s: np.abs(((X * .8 + s * Z * .6) % 2.3) - 1.15) - .30
    if det: a = a + .32 * suave(-ch, 0, .3) * (np.minimum(suave(-xis(1), -.25, .15) + suave(-xis(-1), -.25, .15), 1)); a = menos(a, smax(np.abs(p + 7.0) - .3, smax(Z + 41, 5 - y, .1), .1), .1)
    los = np.abs(X + 100) / 6.4 + np.abs(Z + 74) / 11 - 1; a = np.where(los < 0, np.maximum(a, smax(smax(p, y - w, 6.5), 6.7 - y, .2)), a); a = menos(a, smax(furo_y(X, Z, -100, -74, 2.7), 13.2 - y, .1), .15)
    placa = caixa(X, y, Z, -95.6, -82, 0, 40, -33.4, -25.8, 1.); return menos(a, smax(np.abs(placa) - .3, 4 - y, .1), .1)
@parte('botao', (-74, -58, 6, 15, -17, -5), .2)
def _(X, Y, Z, det):
    los = smax(np.abs((X + 66) * .94 + (Z + 10.6) * .34) - 5.8, np.abs((Z + 10.6) * .94 - (X + 66) * .34) - 3.3, 1.2); a = smax(los, smax(7 - Y, Y - 12.8, .1), .7)
    for i in range(6): a = menos(a, smax(np.abs(X + 62 + i * 1.6 + .36 * (Z + 10)) - .32, 12.4 - Y, .05), .08)
    return a
@parte('miudos', (-104, 16, -17, 17, -77, 2), .25)
def _(X, Y, Z, det):
    o = paraf(X, Y, Z, -2, -26.6, 2.1, 8.9, .6, -1); 
    for x, z, an in ((-78, -9.4, 1.1), (-62, -33.6, -.4)): o = np.minimum(o, paraf(X, Y, Z, x, z, 2.1, 8.9, an, -1))
    for s in (1, -1): o = np.minimum(o, paraf(X, Y, Z, -100, -74, 2.4, 14.6, .7, s))
    return o
