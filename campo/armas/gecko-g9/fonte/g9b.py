"""Gattolocco G9, segunda forma (Direção, 30/12). Só casca de boneco de jogo, em milímetros de tela.
Proporção tirada no olho de foto pública de lado; ranhura, cabo, janela, frente e traseira são desenho nosso."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formas import *
import formas as F
S = {k: v for k, v in F.S.items() if k in ('cano', 'haste')}; F.S = S
FD, TP = -5.4, 14.0          # fundo e topo do ferrolho
F.TOPO = TP
def eixo(X, Z):               # cabo: u para a frente, v para cima, ao longo da inclinação
    a = np.array([.375, .927]); dx, dz = X + 52., Z + 72.; return dx * a[1] - dz * a[0], dx * a[0] + dz * a[1]
def risco(X, Z, x0, z0, x1, z1, w): # corte de unha: largo em cima, morre em ponta embaixo
    dx, dz = x1 - x0, z1 - z0; L2 = dx * dx + dz * dz; t = np.clip(((X - x0) * dx + (Z - z0) * dz) / L2, 0, 1)
    cv = 1.1 * np.sin(np.pi * t); d = np.hypot(X - x0 - dx * t - cv, Z - z0 - dz * t); return d - w * (1 - .78 * t ** 1.6)
@parte('ferrolho', (-82, 99, -14, 14, -7, 16), .28)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(smax(y - 12.75, Z - TP, .15), (y + Z) * .7071 - (12.75 + TP - 1.15) * .7071, .5); a = smax(a, FD - Z, .2)
    a = smax(smax(a, X - 97., .5), -79.6 - X, .5)
    a = smax(a, corte((.30, 1, 0), (97, 11.3, 0))(X, y, Z), .5); a = smax(a, corte((1, 0, .55), (97, 0, 11.6))(X, y, Z), .5)
    a = smax(a, -caixa(X, Y, Z, -56, 88, -9.6, 9.6, -30, 9.4, .5), .2)
    a = smax(a, -smax(cilx(Y, Z, 0, ALMA, 7.3), 20. - X, .1), .3); a = smax(a, -smax(cilx(Y, Z, 0, -5.0, 3.0), 80. - X, .1), .2)
    a = smax(a, -smax(caixa(X, Y, Z, -9, 60, -20, 4.6, 3.6, 30, .5), corte((1, 0, -.42), (19.5, 0, 3.6))(X, y, Z), .5), .15)
    for i in range(6):        # unhada: seis riscos, os do meio mais longos
        x0 = -74.6 + i * 5.3; l = (11.6, 14.6, 16.6, 16.8, 15.2, 12.2)[i]
        a = smax(a, -smax(risco(X, Z, x0 + 3.4, 11.4, x0 - .6, 11.4 - l, 1.28), 11.55 - y, .35), .3)
    a = smax(a, -caixa(X, Y, Z, -34, -9, -14, -11.8, 4.6, 8.2, .25), .12); a = np.minimum(a, caixa(X, Y, Z, -33, -9.8, -12.9, -9, 5.1, 7.7, .2))
    pl = smax(np.abs(y) - 8.6, np.abs(Z - 3.4) - 6.6, 2.2); a = smax(a, -smax(np.abs(pl) - .18, X + 78.6, .02), .05)
    return smax(a, -smax(smax(smax(Z + 4.3, 32 - X, .4), X - 48, .4), -Z - 9, .1), .3) if False else a
# contorno de lado: ponta, guarda-pó, cabo que nasce fino e engorda, dedos na frente, rabo curto em cima
FR = [(96.0, FD + .1, 1), (96.0, -17.6, 1), (93.4, -20.6, 1), (57.5, -22.6, 1), (50, -23.6), (44.5, -26.2), (40, -28, 1), (-6, -28, 1), (-13.6, -40), (-18.4, -50.6), (-20.4, -54.4),
      (-20.0, -58.4), (-20.6, -62.4), (-23.9, -66.6), (-24.6, -69.0), (-24.4, -73.2), (-25.6, -78.2), (-28.6, -82.4), (-29.6, -85.0), (-29.4, -89.4), (-30.6, -94.6), (-32.0, -100.6), (-34.2, -104.6, 1),
      (-88.6, -100.2, 1), (-91.6, -96.4), (-92.0, -92.6), (-89.6, -84), (-84.6, -71), (-78.2, -57), (-71.8, -45), (-67.4, -36.4), (-66.4, -30.6), (-68.4, -25.2), (-73.2, -20.8), (-79.0, -17.6), (-81.8, -14.4), (-82.2, -10.4), (-81.0, FD + .1, 1)]
CORPO = perfil(curvo(*FR), .45)
GF = perfil(curvo((52, -22, 1), (46.4, -27.2), (43.6, -33), (43.2, -40), (44.2, -47.4), (45.6, -51.4), (44.6, -53.6), (41.6, -54.2, 1), (6, -55.4, 1), (-4, -55.4), (-12, -53.2), (-19, -49.6, 1), (-12, -22, 1)), .7)
GV = perfil(curvo((31, -27.0, 1), (35.6, -28.6), (37.4, -32.6), (37.4, -41), (36.0, -45.8), (32.6, -48.0), (26, -48.6, 1), (4, -49.6, 1), (-5, -48.4), (-11.4, -44.6), (-13.2, -40.4), (-10.8, -35), (-6.6, -29.4), (-2, -27.0, 1)), .6)
def papila(u, v, p=1.75):    # língua de gato: pontas miúdas viradas para trás
    b = p * .92; r = np.floor(v / b); cu = (np.floor((u - (r % 2) * p / 2) / p) + .5) * p + (r % 2) * p / 2; du, dv = u - cu, v - (r + .5) * b
    e = np.hypot(du / 1.0, np.where(du < 0, dv * 1.0, dv * (1 + .5 * du))); return np.clip(1 - suave(np.hypot(du * .8, dv) , .35, .98), 0, 1) * (.65 + .35 * np.clip(.5 - du / p, 0, 1))
@parte('corpo', (-94, 98, -18, 18, -108, -4), .3)
def _(X, Y, Z, det):
    y = np.abs(Y); p = d2(CORPO, X, Z); m = suave(-Z, 28, 50); u, v = eixo(X, Z)
    w = 12.6 + 2.3 * m; k = .9 + 5.2 * m; a = smax(p, y - w, k)
    a = smax(a, -smax(smax(56.6 - X, y * -1 + 10.4, .4), smax(Z + 9.6, -Z - 21.5, .2) - 0, .9), .6)     # guarda-pó mais estreito, com degrau
    a = smin(a, smax(smax(p, y - 11.6, .5), smax(-X + 50, Z + 16.6, .1), .3), .3) if False else a
    a = smax(a, -caixa(X, Y, Z, 64.0, 70.0, -20, 20, -40, -19.6, .4), .3)
    g = smax(smax(d2(GF, X, Z), -d2(GV, X, Z), 1.2), y - (4.7 + 5.0 * suave(-X, 0, 16)), 1.9); a = smin(a, g, 3.0)
    # descanso do polegar: onda rasa, sem quina
    t = np.hypot((X + 40) / 20., (Z + 31.5) / 7.2); a = a + 1.5 * np.exp(-(t ** 2) * 1.5) * suave(y, 6, 11)
    # berço pequeno da trava de desmontar
    a = smax(a, -smax(smax(np.abs(X - 19.4) - 5.0 + .12 * (Z + 6), np.abs(Z + 11.6) - 5.0, 1.6), 11.5 - y, .9), .6)
    a = smin(a, caixa(X, Y, Z, -33.4, -16.6, 8, 13.6, -14.8, -12.8, .7), 1.2)                           # prateleira do retém
    a = smax(a, -smax(np.abs(p + 7.6) - .22, smax(w - .75 - y, smax(X + 58, Z + 25, .1), .05), .1), .12)  # linha da peça de trás
    a = smax(a, -caixa(X, Y, Z, -58, 93, -8.9, 8.9, -14, 9, .6), .3)
    a = smax(a, -smax(np.abs(u + .5) - 21.5, smax(y - 10.9, v - 40, .1), 2.), .5)
    a = smax(a, -caixa(X, Y, Z, -8, 16, -4.1, 4.1, -33, -14, .5), .3)
    if det:
        lado = smax(smax(smax(np.abs(u - .2 - .05 * v) - 17.0 - .06 * (-v), smax(v - 23 , -(v + 27.5), 2.5), 2.5), 6 - y, .5), p + 7.4, 1.); ov = np.hypot(u + 8.6, v + 15.5) - 6.4
        a = a + (.30 - .56 * papila(u, v)) * suave(-lado, 0, 1.0) * suave(ov, 0, .8)
        fr = smax(smax(y - 9.8, np.minimum(np.minimum(np.abs(Z + 60.4) - 4.6, np.abs(Z + 77.4) - 5.0), np.abs(Z + 94.0) - 5.2), .8), X + 20 - 0 * Y + (Z + 60) * -.2, .5); a = a + (.22 - .55 * papila(Y, Z, 1.8)) * suave(-fr, 0, .8) * suave(p + 4, 0, 2)
        tr = smax(smax(y - 7.4, smax(Z + 44, -(Z + 95), 1.), .8), X + 60, .5); a = a + (.2 - .5 * papila(Y, v, 1.8)) * suave(-tr, 0, .8) * suave(p + 4, 0, 2)
    return a
TRI = perfil(curvo((7.4, -21, 1), (6.6, -28), (4.6, -33), (4.4, -37.6), (6.6, -42.4), (9.6, -45.6), (8.6, -46.8), (4.4, -45.0), (-2.2, -39.8), (-6.2, -33.6), (-7.4, -27), (-6.4, -21, 1)), .5)
@parte('gatilho', (-12, 14, -6, 6, -49, -18), .16)
def _(X, Y, Z, det): a = smax(d2(TRI, X, Z), np.abs(Y) - 3.6, 1.1); return smax(a, -smax(np.abs(Y) - 1.45, 2.6 - (X + 4 + .0 * Z), .1), .15) if False else smax(a, -smax(np.abs(np.abs(Y) - 1.55) - .16, -d2(TRI, X, Z) - 2.2, .05), .06)
def corpo_c(X, Y, Z):
    u, v = eixo(X, Z); return smax(smax(np.abs(u + .5) - 20.5, np.abs(Y) - 10.2, 2.4), smax(v - 40, -(v + 30.), .2), .4)
@parte('carregador', (-94, -20, -16, 16, -114, -30), .35)
def _(X, Y, Z, det):
    t = (Z + 102.7 + (X + 60) * .081) * .997; y = np.abs(Y); s = X + 62.4
    b = smax(smax(np.abs(s + .6) - 24.6 + .22 * np.maximum(-t - 1, 0), y - 12.6, 3.6), smax(t + .55, -t - 7.6, .3), 1.5); b = smax(b, corte((1, 0, -1.0), (21.5, 0, -7.6))(s, y, t), .8)
    return smin(corpo_c(X, Y, Z), smax(b, -smax(np.abs(t + 2.6) - .25, -smax(np.abs(s + .6) - 24., y - 12.1, 3.4), .05), .1), .1)
@parte('retem', (-36, -14, 9, 16, -15, -3), .15)
def _(X, Y, Z, det):
    a = smax(caixa(X, Y, Z, -30.6, -19.6, 11, 14.3 , -12.6, -6.6, .5), corte((0, 1, .30), (0, 14.4, -10.6))(X, Y, Z), .3); a = smin(a, caixa(X, Y, Z, -26, -16, 11, 13.2, -10.6, -7.8, .3), .3)
    for i in range(4): a = smax(a, -smax(np.abs(Z + 11.4 - i * 1.3) - .32, 13.2 - Y, .05), .12)
    return a
@parte('botao', (-32, -12, 8, 18, -48, -34), .15)
def _(X, Y, Z, det):
    c, s = .94, .34; a_ = (X + 21.6) * c - (Z + 40.6) * s; b_ = (X + 21.6) * s + (Z + 40.6) * c; a = smax(smax(np.abs(a_) - 5.4, np.abs(b_) - 3.7, .7), smax(9. - Y, Y - 15.6, .1), .5)
    for i in range(6): a = smax(a, -smax(np.abs(a_ - (i - 2.5) * 1.6) - .34, 14.9 - Y, .05), .12)
    return a
@parte('desmonte', (14, 25, -14, 14, -17, -6), .12)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(smax(np.abs(X - 19.4) - 1.7, np.abs(Z + 11.4) - 3.3, .3), smax(9 - y, y - 12.7, .1), .3)
    for i in range(3): a = smax(a, -smax(np.abs(Z + 13 - i * 1.5) - .3, 12.2 - y, .05), .1)
    return a
@parte('pinos', (-72, 14, -16, 16, -42, -7), .18)
def _(X, Y, Z, det):
    o = None; y = np.abs(Y)
    for x, z, r, w in ((7.4, -15.6, 2.0, 12.62), (3.6, -8.6, 1.25, 12.6), (-62.6, -34.6, 1.7, 13.0)):
        a = smax(np.hypot(X - x, Z - z) - r, y - w, .4); a = smax(a, -smax(np.hypot(X - x, Z - z) - r * .45, w - .35 - y, .1), .1); a = smax(a, 7. - y, .1); o = a if o is None else np.minimum(o, a)
    return o
MT = perfil([(-77.6, 13.4), (-69.6, 13.4), (-69.6, 15.0), (-72.2, 18.2), (-77.0, 18.2)], .3)
@parte('mira_tras', (-80, -66, -12, 12, 12, 21), .16)
def _(X, Y, Z, det): y = np.abs(Y); a = smax(d2(MT, X, Z), y - 8.6 + (Z - 14) * .35, .3); return smax(a, -smax(y - 1.8, 15.6 - Z, .2), .12)
MF = perfil([(86.6, 13.4), (93.0, 13.4), (92.4, 14.4), (89.6, 17.8), (87.2, 17.8)], .3)
@parte('mira_frente', (84, 95, -4, 4, 12, 20), .14)
def _(X, Y, Z, det): return smax(d2(MF, X, Z), np.abs(Y) - 1.8, .4)
def malha(nome, det=False, h=None): return F.malha(nome, det, h)
TOM = {}
