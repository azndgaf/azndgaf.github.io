"""Kalma Avô, segunda forma (Direção, 30/12): curva do carregador, coronha reta, tampa baixa. Casca de jogo."""
from comum import *
S, parte, malha = oficina(); TOM = dict(caixa=.22, tampa=.27, cano=.23, mira_f=.25, mira_t=.25, guarda_b=.13, guarda_c=.13, coronha=.13, chapa=.33, punho=.13, carregador=.27, arco=.25, gatilho=.38, alavanca=.36, ferrolho=.42)
@parte('cano', (170, 436, -12, 12, -14, 44), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); a = tubo(X, Y, Z, 176, 412, 0, 7.4, .2); r = np.hypot(Y, Z)
    f = smax(r - 9.6, smax(396. - X, corte((1, 0, .9), (420, 0, 0))(X, y, Z), .3), .8)                                                                # freio de boca em bisel
    for i in range(1): f = menos(f, smax(np.abs(X - 409 - i * 6.6) - 1.7, smax(2. - Z - 0 * y, -9 - Z, .1), .2), .2)
    for i in range(24): pass
    f = menos(f, smax(.3 - np.abs(((np.arctan2(Y, Z) * 10 / np.pi) % 1) - .5), smax(np.abs(X - 399.5) - 2.2, 10.4 - r, .1), .1), .1); a = np.minimum(a, f)
    a = np.minimum(a, tubo(X, Y, Z, 214, 300, 29, 9.2, .4)); g = smax(d2(perfil([(306, -9), (304, 8), (292, 22), (276, 24), (276, 39), (296, 39.5), (312, 30), (326, 12), (328, -9)], 2.), X, Z), y - 9.6, 2.4); a = smin(a, g, 1.)        # bloco do gás
    for x0 in (236, 246, 256, 266): a = menos(a, smax(furo_y(X, Z, x0, 29, 2.6), 6 - y, .1), .3)
    a = np.minimum(a, tubo(X, Y, Z, 226, 392, -10.6, 2.1, .5)); a = np.minimum(a, smax(smax(r - 11.4, np.abs(X - 336) - 5, .1), 0 * X - 99, .8)); return menos(a, r - 3.9, .3)
@parte('mira_f', (358, 396, -12, 12, -15, 50), .4)
def _(X, Y, Z, det):
    y = np.abs(Y); p = perfil([(363, -12), (363, 9), (368, 14), (371, 34), (371, 45), (374, 47.4), (386, 47.4), (389, 45), (389, 30), (392, 12), (392, -12)], 1.2); a = smax(d2(p, X, Z), y - 9.4 + 2.4 * suave(Z, 10, 18), 1.6)
    a = menos(a, smax(d2(perfil([(374, 17), (374.6, 32), (386, 28), (388, 16)], 2.4), X, Z), y - 40, .1), .4); a = menos(a, smax(y - 4.2, 35.4 - Z, .2), .5); return np.minimum(a, smax(smax(np.hypot(X - 380, Y) - 1.3, Z - 45.4, .3), 33 - Z, .1))
@parte('guarda_b', (66, 232, -26, 26, -30, 24), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); p = perfil([(71, 21), (71, -21), (84, -24.6), (108, -25), (134, -20.6), (170, -20), (204, -20.6), (225, -19), (225, 21)], 2.5); w = 17.4 + 5.6 * np.exp(-((X - 100) / 26) ** 2) + .8 * suave(X, 150, 190)
    a = smax(d2(p, X, Z), y - w, 7.5); m = smax(d2(p, X, Z), y - 16.6, 2.); a = np.where(Z > 14, smax(a, m, .5), a)
    fer = smax(smax(d2(perfil([(219, 22), (219, -21.5), (230, -21.5), (230, 22)], 1), X, Z), y - 18.6, 5.), 0 * X - 99, .1); return np.minimum(a, fer)
@parte('guarda_c', (112, 232, -22, 22, 20, 54), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(np.hypot(Y, np.maximum(Z - 29, 0) * .92) - 17.6 - 1.2 * np.exp(-((X - 170) / 34) ** 2), smax(caixa(X, y, Z, 118, 224, -1, 40, 23.4, 70, .3), 0 * X - 99, .1), 1.8)
    return menos(a, smax(np.abs(Z - 32) - 1.1, smax(np.abs(X - 171) - 42, 14 - y, .1), .5), .5)
@parte('mira_t', (62, 126, -18, 18, 18, 66), .4)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(d2(perfil([(66, 20), (66, 47), (72, 53), (88, 54), (110, 49), (120, 43), (120, 20)], 1.5), X, Z), y - 15 + .22 * np.maximum(Z - 30, 0), 2.); a = menos(a, caixa(X, y, Z, 74, 118, -1, 8, 47.4, 80, .6), .3)
    f = smax(d2(perfil([(76, 48), (72, 54.6), (72.4, 61.4), (75.6, 61.4), (77.4, 55.6), (116, 50.4), (116, 47)], .7), X, Z), y - 7.2, .4); f = menos(f, smax(y - 1.5, smax(57.4 - Z, X - 82, .1), .2), .2)
    for i in range(9): f = menos(f, smax(np.abs(X - 84 - i * 3.4) - .3, smax(corte((-.14, 0, -1), (90, 0, 53.4))(X, y, Z), 3.8 - y, .1), .05), .08)
    return np.minimum(a, f)
@parte('caixa', (-202, 76, -20, 20, -28, 32), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); p = perfil([(71, 25), (71, -20), (20, -21.6), (-176, -21.6), (-192, -20), (-196, -14), (-196, 25)], 1.); a = smax(d2(p, X, Z), y - 15.4, 1.6)
    a = np.minimum(a, smax(caixa(X, y, Z, -192, 70, -1, 16.6, 20, 25.4, .5), 0 * X - 99, .1)); mu = smax(caixa(X, y, Z, 14, 72, -1, 17., -21.6, 25.4, 1.2), 0 * X - 99, .1); a = np.minimum(a, mu); mt = caixa(X, y, Z, -198, -160, -1, 16.7, -21.4, 25.4, 1.2); a = np.minimum(a, mt)
    a = menos(a, smax(smax(np.abs(X + 8) - 13, np.abs(Z + 5) - 6.5, 5.), 14.6 - y, .3), .5)                                                          # estampo acima do carregador
    a = menos(a, caixa(X, Y, Z, -88, 48, -40, -9, 10.5, 27, 1.), .4)                                                                                 # janela
    for x, z in ((28, -12), (28, 10), (60, -12), (60, 8), (-168, -10), (-168, 12), (-187, -10), (-187, 12), (-64, -14), (-122, -14)): a = smin(a, np.sqrt((X - x) ** 2 + (Z - z) ** 2 + ((y - (16.4 if x > 10 or x < -150 else 15.)) * 1.7) ** 2) - 2.9, .25)
    return menos(a, caixa(X, Y, Z, -48, 16, -11, 11, -40, -5, 1.), .4)
@parte('tampa', (-196, 72, -19, 19, 22, 58), .45)
def _(X, Y, Z, det):
    y = np.abs(Y); p = perfil([(66, 24), (66, 51), (60, 52), (-158, 52), (-172, 48), (-187, 34), (-190, 24)], 2.5); a = smax(d2(p, X, Z), smax(y - 16., np.hypot(y, np.maximum(Z - 36, 0)) - 16.2, .5), .8); a = menos(a, caixa(X, Y, Z, -86, 80, -40, -7, 20, 39, 1.5), .4)
    for x0 in (-128, -112, -36, -20, 40): n = np.abs(np.abs(X - x0) + .0 * Z) - 3.2; a = smin(a, smax(smax(np.abs(X - x0 - .32 * y) - 2.4, 0 * X - 99, .1), smax(np.hypot(y, np.maximum(Z - 36, 0)) - 16.7, 34 - Z, .1), .9), .9)     # nervura em espinha
    return smin(a, smax(smax(np.hypot(y, Z - 40) - 5., smax(-193 - X, X + 180, .1), .8), 0 * X - 99, .1), .5)
@parte('ferrolho', (-92, 66, -42, -4, 24, 46), .4)
def _(X, Y, Z, det):
    a = smax(np.hypot(Y, Z - 33) - 13.4, smax(-84 - X, X - 60, .1), .5); a = smax(a, Y + 7.5, .1); h = smax(d2(perfil([(44, 27), (56, 27), (56, 37), (44, 37)], 2), X, Z), smax(Y + 10, -30 - Y, .1), 1.); c = np.sqrt((X - 48 - .25 * (Y + 30)) ** 2 + ((Y + 30) * .8) ** 2 + (Z - 32) ** 2) - 7.; return smin(smin(a, h, 1.), c, 1.5)
@parte('alavanca', (-152, -28, -22, -13, -12, 20), .3)
def _(X, Y, Z, det):
    p = perfil([(-146, 3), (-140, 9.6), (-128, 10.6), (-112, 9), (-90, 13.6), (-34, 15.8), (-32, 11), (-50, 6.4), (-88, 4), (-112, -4), (-132, -7), (-143, -4)], 1.6); a = smax(d2(p, X, Z), smax(-Y - 18., Y + 16.2, .1), .4); a = np.minimum(a, smax(furo_y(X, Z, -133, 2, 5.4), smax(-Y - 20, Y + 16, .1), .8)); return np.minimum(a, smax(caixa(X, Y, Z, -52, -42, -21, -16.4, 4.5, 14.4, .6), 0 * X - 99, .1))
@parte('arco', (-128, -28, -10, 10, -64, -18), .4)
def _(X, Y, Z, det):
    y = np.abs(Y); f = perfil([(-122, -20), (-122, -26), (-117, -42), (-108, -51.6), (-100, -53.6), (-58, -53.6), (-54, -51), (-54, -20)], 2); g = perfil([(-119, -23.4), (-113.6, -41), (-106, -48.8), (-99, -50.6), (-59, -50.6), (-57, -48), (-57, -23.4)], 2.5); a = smax(smax(d2(f, X, Z), -d2(g, X, Z), .3), y - 7.4, .7)
    return np.minimum(a, smax(d2(perfil([(-54, -20), (-54, -46), (-51, -60), (-46, -62), (-44.6, -58), (-47.4, -44), (-46, -20)], 1.), X, Z), y - 5.6, .8))
@parte('gatilho', (-104, -76, -6, 6, -50, -18), .28)
def _(X, Y, Z, det): return smax(d2(perfil([(-84, -19), (-84.6, -30), (-83, -38), (-78.6, -44.6), (-80.6, -47.4), (-87.6, -43), (-92, -34), (-95, -19)], 1.), X, Z), np.abs(Y) - 3.8, 1.4)
@parte('punho', (-216, -122, -18, 18, -134, -16), .5)
def _(X, Y, Z, det):
    y = np.abs(Y); P = perfil([(-128, -21.4), (-127, -30), (-131, -42), (-139, -62), (-152, -96), (-160, -121), (-166, -126), (-196, -119), (-203, -112), (-200, -100), (-188, -64), (-182, -40), (-184, -28), (-183, -21.4)], 3.); p = d2(P, X, Z); w = 13.2 + 1.8 * np.exp(-((Z + 82) / 26) ** 2); a = smax(p, y - w, 7.)
    if det:
        q = smax(smax(p + 6, smax(Z + 44, -110 - Z, .1), 2.), w - 4 - y, .5); xis = lambda s: np.abs(((X * .7 + s * Z * .714) % 3.4) - 1.7) - .45; a = a + .45 * suave(-q, 0, .5) * np.minimum(suave(-xis(1), -.3, .2) + suave(-xis(-1), -.3, .2), 1); a = menos(a, smax(np.abs(q) - .45, 6 - y, .1), .15)
    return np.minimum(a, smax(d2(perfil([(-157, -112.5), (-164, -129), (-200, -121), (-204, -113), (-200, -102.6)], 2.5), X, Z), smax(y - w - .8, corte((.28, 0, 1), (-180, 0, -112))(X, y, Z), .1), 5.))
COR = perfil(curvo((-194, 20, 1), (-212, 18.6), (-238, 13.4), (-262, 9.6), (-290, 9.2), (-340, 9.4), (-440, 9, 1), (-452, -100, 1), (-440, -98, 1), (-350, -71), (-290, -50), (-246, -33), (-218, -23), (-194, -20, 1)), 2)
@parte('coronha', (-442, -190, -24, 24, -114, 28), .6)
def _(X, Y, Z, det):
    y = np.abs(Y); p = d2(COR, X, Z); w = 14.8 + 4.4 * suave(-X, 214, 330); s = suave(-X, 196, 226); a = smax(p, y - w, 2.5) * (1 - s) + smax(p, y - w, 12.) * s
    return smax(a, -(X + 427 - .092 * (Z - 6)), .4)
@parte('chapa', (-450, -414, -24, 24, -116, 0), .45)
def _(X, Y, Z, det):
    y = np.abs(Y); q = X + 427 - .092 * (Z + 9); p = perfil([(-400, -1.6), (-430.4, -6), (-440.4, -112), (-430, -110.4), (-400, -96.4)], 2.); a = smax(smax(d2(p, X, Z), y - 19.9, 9.), np.where(Z > -14, q - 14, q), .4)
    for z in (-28, -90): a = menos(a, smax(np.hypot(Y, Z - z) - 3.4, X + 430.6 + .09 * (-Z - 16), .1), .3)
    return a
def arco_c(X, Z): # carregador: anel com centro à frente; s corre para baixo, t atravessa
    cx, cz, R = 158., -4., 186.; dx, dz = X - cx, Z - cz; r = np.hypot(dx, dz); th = np.arctan2(-dz, -dx); return th * R, r - R
@parte('carregador', (-64, 110, -16, 16, -216, 2), .5)
def _(X, Y, Z, det):
    s, t = arco_c(X, Z); y = np.abs(Y); c = t; a = smax(smax(np.abs(t) - 29.5, y - 12.2, 2.2), smax(-4 - s, s - 176, .3), .5); a = smax(a, y - 11.2 - 20 * suave(s, -12, -6), .3) if False else a
    for q, m in ((-17, 0), (-5, 0), (7, 0), (19, 0)):
        k = smax(np.abs(t - q) - 3.1, smax(34 + .5 * np.abs(t) - s, s - 158 - .25 * t, .1), 1.2); a = smin(a, smax(k, y - 13.7, 1.1), .7)
    b = smax(smax(np.abs(t) - 31.2, y - 14.2, 2.5), smax(169 - s, s - 179, .1), .8); return np.minimum(a, b)

MAT = dict(guarda_b='mad', guarda_c='mad', coronha='mad', punho='bake', ferrolho='claro', gatilho='claro', carregador='cinza')
_m = malha
def malha(n, det=False, h=None): # receptor mais baixo: tudo acima do cano encolhe junto, menos a mira da frente
    v, t = _m(n, det, h)
    if n in ('chapa',): v[:, 2] += 13.4
    elif n != 'mira_f': v[:, 2] = np.where(v[:, 2] > 0, v[:, 2] * .86, v[:, 2])
    return v, t
