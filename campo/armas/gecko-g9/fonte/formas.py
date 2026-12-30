"""Gecko G9: as formas de fora, em volume. Milímetros de jogo, boca do cano em +x, esquerda de quem segura em +y.
Boneco de videogame: casca e o que aparece pela janela. Não há peça interna."""
import numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_laplace, gaussian_filter
from shapely.geometry import Polygon
from numba import njit, prange

def smax(a, b, k):  # encontro com canto redondo de raio k
    if np.isscalar(k) and k <= 0: return np.maximum(a, b)
    u, v = np.maximum(a + k, 0), np.maximum(b + k, 0); return np.minimum(np.maximum(a, b), -k) + np.hypot(u, v)
def smin(a, b, k): return -smax(-a, -b, k)
def suave(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
@njit(parallel=True, fastmath=True)
def _dist(px, pz, X, Z):
    o = np.empty(X.size, np.float32); n = len(px)
    for i in prange(X.size):
        x, z = X[i], Z[i]; d = 1e18; s = 1.
        j = n - 1
        for a in range(n):
            ex, ez = px[j] - px[a], pz[j] - pz[a]; wx, wz = x - px[a], z - pz[a]
            t = min(1., max(0., (wx * ex + wz * ez) / (ex * ex + ez * ez + 1e-12))); bx, bz = wx - ex * t, wz - ez * t
            d = min(d, bx * bx + bz * bz); c1, c2, c3 = z >= pz[a], z < pz[j], ex * wz > ez * wx
            if (c1 and c2 and c3) or (not c1 and not c2 and not c3): s = -s
            j = a
        o[i] = s * np.sqrt(d)
    return o
def perfil(pts, r=0): # polígono de lado, cantos arredondados por r
    p = Polygon(pts).buffer(0)
    if r: p = p.buffer(-r, 24).buffer(2 * r, 24).buffer(-r, 24)
    return np.array(p.simplify(.01).exterior.coords)[:-1]
def d2(p, X, Z):
    x = X[:, 0, :]; z = Z[:, 0, :]; return _dist(p[:, 0].copy(), p[:, 1].copy(), x.ravel().astype(np.float64), z.ravel().astype(np.float64)).reshape(x.shape)[:, None, :]
def caixa(X, Y, Z, x0, x1, y0, y1, z0, z1, k=.4):
    a = np.maximum(x0 - X, X - x1); b = np.maximum(y0 - Y, Y - y1); c = np.maximum(z0 - Z, Z - z1); return smax(smax(a, b, k), c, k)
def cilx(Y, Z, y, z, r): return np.hypot(Y - y, Z - z) - r
EIX = np.array([.312, .950]) # eixo do cabo, no plano de lado
def cabo(X, Z): # coordenadas no cabo: u para a frente, v para cima
    dx, dz = X + 43.5, Z + 45; return dx * EIX[1] - dz * EIX[0], dx * EIX[0] + dz * EIX[1]
def escama(u, v, p=3.5): # telha de lagartixa: fileiras alternadas, cada escama cai sobre a de baixo
    a, b = p, p * .80; r = np.floor(v / b); o = np.full(np.broadcast(u, v).shape, -9., np.float32)
    for j in (0, 1, 2):
        q = r + j; cu = (np.floor((u - (q % 2) * a / 2) / a) + .5) * a + (q % 2) * a / 2; du, dv = u - cu, v - (q + .1) * b
        d = np.sqrt((du / (.56 * a)) ** 2 + (dv / (1.12 * b)) ** 2); h = np.where(dv < .45 * b, 1 - suave(d, .80, 1.0) - .28 * (dv / b + 1.0), -9); o = np.maximum(o, h)
    return np.clip(o, 0, 1)

S = {}
def parte(nome, lim, h=.35): 
    def f(fn): S[nome] = (lim, h, fn); return fn
    return f

FUNDO, TOPO = -13., 14.
def secao(Y, Z, folga=0): # seção do ferrolho: lado reto, dois ombros
    y = np.abs(Y); a = smax(y - (12.6 - folga), Z - (TOPO - folga), .5)
    a = smax(a, (y * .6 + Z * .8) - (.6 * 12.6 + .8 * 9.7 - folga), .5); return smax(a, (y * .26 + Z * .9656) - (.26 * 6.2 + .9656 * TOPO - folga), .8)
@parte('ferrolho', (-90, 99, -14, 14, -15, 16), .33)
def _(X, Y, Z, det):
    a = smax(secao(Y, Z), FUNDO - Z, .45); a = smax(a, smax(-87. - X, X - 97., .1), .6); y = np.abs(Y)
    a = smax(a, (X * .5 + y * .866) - (.5 * 97 + .866 * 9.6), .6)             # focinho afinado
    a = smax(a, (X * .643 - Z * .766) - (.643 * 97 + .766 * 7.5), .6)
    a = smax(a, (-X * .5 + Z * .866) - (.5 * 87 + .866 * 11.2), .6)           # queda atrás
    a = smax(a, -caixa(X, Y, Z, -66, 89, -9.4, 9.4, -30, 8.6, .6), .3)        # vão de baixo
    a = smax(a, -cilx(Y, Z, 0, 2, 7.25), .35); a = np.where(X < 60, a, a)
    a = np.where(X > 80, a, smax(smax(secao(Y, Z), FUNDO - Z, .45), a, 0)) if False else a
    a = smax(a, -smax(cilx(Y, Z, 0, -8.6, 3.9), 80. - X, .2), .3)
    a = smax(a, -caixa(X, Y, Z, -9, 26, -20, 3.4, 3.2, 30, 1.1), .35)         # janela
    zc = 1.5; esp = X - .55 * np.abs(Z - zc)                                   # ranhura em espinha
    for x0, n in ((-83.5, 7), (66.0, 3)):
        for i in range(n):
            g = np.abs(esp - (x0 + i * 3.7)) * .876 - .95; fundo = 12.6 - .85 - y
            r = smax(smax(g, fundo, .25), np.abs(Z + .6) - (10.6 if n == 7 else 8.2), .5); a = smax(a, -r, .22)
    a = smax(a, -caixa(X, Y, Z, -40, -8.6, -13.6, -12.15, 4.6, 8.4, .2), .15)  # risco do extrator
    a = smax(a, -smax(smax(np.abs(X + 84.6) - .14, .6 - (Z + 12.6), .05), -(np.maximum(y - 12.2, Z - 13.6)) - .5, .05), .05)
    return a
@parte('cano', (-12, 103, -13, 13, -11, 15), .3)
def _(X, Y, Z, det):
    t = smax(smax(cilx(Y, Z, 0, 2, 6.95), X - 100.2, .8), 20. - X, .3)
    b = smax(smax(secao(Y, Z, .45), smax(-8.4 - X, X - 25.4, .4), .5), -4.6 - Z, .8); b = smax(b, np.abs(Y) - 9.0, .4)
    r = np.hypot(Y, Z - 2); an = np.arctan2(Z - 2, Y) + X * .025; a = smin(t, b, 1.2)
    a = smax(a, -smax(r - (4.45 + .22 * (np.cos(an * 6) > .1)), 40. - X, .3), .3); a = smax(a, -(r - (4.4 + np.maximum(X - 99., 0) * 1.1)) if False else -smax(r - 4.45, 95. - X, .1), .1)
    return smax(a, -smax(r - 5.15, X - 14., .4), .4)
@parte('haste', (30, 97, -5, 5, -14, -3), .3)
def _(X, Y, Z, det): return smax(smax(smax(cilx(Y, Z, 0, -8.6, 3.55), X - 96.2, .7), 34. - X, .3), -smax(cilx(Y, Z, 0, -8.6, 1.5), 94.6 - X, .3), .3)

CORPO = perfil([(91, -13.4), (91, -21), (87.6, -24.6), (52, -24.6), (46, -27.2), (-9, -27.2), (-13, -34), (-14.6, -43), (-17.6, -50), (-21.6, -60), (-28.4, -80), (-34.6, -98), (-36.6, -104.2), (-61, -103.4), (-86.4, -99.8), (-88.4, -96.6), (-86.6, -86), (-80.6, -69), (-73.4, -52), (-69.8, -42), (-69.6, -35), (-73, -28.4), (-80.6, -23.8), (-89.6, -20.8), (-93.4, -18.2), (-92.6, -14.6), (-88, -13.4)], 1.4)
GF = perfil([(47.5, -25), (48.2, -34), (45, -46), (44.6, -51.4), (39, -54.4), (8, -54.6), (-12, -52.6), (-19, -46), (-14, -25)], 1.6)
GV = perfil([(38.6, -27.2), (39.4, -35), (36.8, -44.4), (32, -48.2), (6, -48.8), (-7, -47), (-11.4, -40), (-9.6, -31), (-7.6, -27.2)], 3.2)
@parte('corpo', (-97, 94, -18, 18, -108, -11), .4)
def _(X, Y, Z, det):
    y = np.abs(Y); m = suave(-Z, 27, 50); w = 12.0 + 3.2 * m - .9 * suave(X, 20, 60); k = 1.5 + 8.2 * m
    u, v = cabo(X, Z); w = w + .8 * suave(-v, 38, 60) - .5 * np.exp(-((v + 14) / 16) ** 2)
    a = smax(d2(CORPO, X, Z), y - w, k)
    g = smax(smax(d2(GF, X, Z), -d2(GV, X, Z), 1.1), y - (5.3 + 3.2 * suave(-X, -4, 14)), 2.2); a = smin(a, g, 3.0)
    a = smax(a, -(np.sqrt(((X + 40) / 17) ** 2 + ((Z + 37.5) / 7) ** 2 + ((y - 18.2) / 5.6) ** 2) - 1) * 5.6, 2.2)  # berço do polegar
    a = smax(a, -caixa(X, y, Z, 50, 99, 9.0, 30, -20.6, -17.2, .5), .5)       # trilho
    for x0 in (58, 70, 82): a = smax(a, -caixa(X, Y, Z, x0 - 2.1, x0 + 2.1, -20, 20, -40, -22.4, .4), .4)
    a = smax(a, -caixa(X, Y, Z, -65, 99, -8.9, 8.9, -19.4, 0, .8), .5)        # canal de cima, só vão escuro
    a = smax(a, -smax(smax(np.abs(u + .4) - 16.6, y - 10.9, 2.0), smax(v - 40, 10. - X * 0 - 99, .1), .1), .5) # poço do carregador
    a = smax(a, -caixa(X, Y, Z, -7, 17, -4.1, 4.1, -32, -15, .6), .5)
    a = smax(a, -caixa(X, y, Z, 5, 27, 10.6, 30, -26, -21.6, .8), .5)          # rebaixo da plaqueta
    if det:
        lado = smax(smax(np.abs(u + .6 - 1.2 * suave(-v, 20, 60)) - 19.2, smax(v - 6.5 + .16 * np.abs(u + 2), -(v + 57.5), 2.5), 3.), 4 - y, 1.)
        ov = np.hypot(u + 7.5, (v + 45)) - 7.4                                 # medalha lisa
        h = escama(u, v) * suave(-lado, 0, 1.4) * suave(ov, 0, .8); a = a - .55 * h + .28 * suave(-lado, 0, .8) * suave(ov, 0, .5) * suave(y, 5, 8)
        fr = smax(smax(y - 9.2, smax(v - 0., -(v + 56), 1.), 1.), np.where(u > 0, -u + 8, u + 8), 1.); h = escama(Y, v, 3.1) * suave(-fr, 0, 1.2) * suave(np.abs(u), 21.5, 23.4)
        a = a - .5 * h
        for i in range(6): a = smax(a, -(np.hypot(X - 46.8 + .3 * i, Z + 32 + i * 2.6) - .75) * 1., .2) if i < 0 else a
    return a
TRI = perfil([(9.4, -22), (-3.6, -22), (-4.4, -29), (-2.2, -37), (2.4, -43.8), (5.6, -45.6), (6.8, -44.2), (4.6, -39), (4.2, -33.6), (7.2, -27.6)], .9)
@parte('gatilho', (-8, 13, -5, 5, -48, -20), .18)
def _(X, Y, Z, det): 
    a = smax(d2(TRI, X, Z), np.abs(Y) - 3.5, 1.3); return smax(a, -smax(np.abs(Y) - 1.45, smax(-41.5 - Z, 1.2 - X + (Z + 30) * -.04, .3), .3), .25)
TRV = perfil([(7.6, -23), (2, -23), (1.8, -31), (2.6, -38), (4.6, -41), (6.3, -40.6), (5.9, -37), (5.6, -33.2), (8.4, -27.6)], .7)
@parte('trava_gatilho', (-2, 12, -3, 3, -44, -21), .15)
def _(X, Y, Z, det): return smax(d2(TRV, X, Z), np.abs(Y) - 1.05, .5)
def corpo_carregador(X, Y, Z, fim):
    u, v = cabo(X, Z); y = np.abs(Y); a = smax(smax(np.abs(u + .4) - 15.9, y - 10.2, 3.0), smax(v - 26.6, -(v + fim), .2), .5)
    a = smax(a, -smax(smax(np.abs(u + .4) - 14.3, y - 5.4, 2.), 18. - v, .5), .5); a = smax(a, (v - 23.4) * .8 - (u + .4) * .3 - .5, .6)
    for i in range(5): a = smax(a, -smax(np.hypot(y * 1. - 0, v + 5 + 9 * i) - 1.7, u + 13., .2), .3)
    return a
def base_carregador(X, Y, Z, alto, dv): # sapata: bico para a frente, três costelas
    u, v = cabo(X, Z); v = v + dv; p = smax(smax(np.abs(u - .6) - 24.6 + .25 * np.abs(v + 60), np.abs(Y) - 14.9, 7.), smax(v + 59.6 + (u) * .02, -(v + 59.6 + alto), .5), 1.5)
    y = np.abs(Y)
    for i in range(3): p = smax(p, -smax(np.abs(u - 14 + i * 3.2) - .6, 14.2 - y, .2), .25)
    return smax(p, -smax(np.abs(v + 61.6) - .35, .5 - (y - 14.0) * 1 - 99 if False else -(smax(np.abs(u - .6) - 23.9, y - 14.2, 6.5)), .1), .15)
@parte('carregador', (-96, -14, -17, 17, -120, -12), .4)
def _(X, Y, Z, det): return smin(corpo_carregador(X, Y, Z, 60.5), base_carregador(X, Y, Z, 8.6, 0), .1)
@parte('carregador_longo', (-108, -14, -17, 17, -150, -12), .4)
def _(X, Y, Z, det):
    a = smin(corpo_carregador(X, Y, Z, 60.5), base_carregador(X, Y, Z, 8.6, 29), .1); u, v = cabo(X, Z)
    l = smax(smax(np.abs(u - .2) - 21.6, np.abs(Y) - 13.4, 8.), smax(v + 60.0, -(v + 89.5), .3), .8)
    for i in range(6): l = smax(l, -smax(np.abs(v + 65.5 + i * 4.1 - .35 * np.abs(u)*.3) - .75, -(smax(np.abs(u - .2) - 21., np.abs(Y) - 12.8, 7.6)), .2), .3)
    return smin(a, l, .1)
TF = perfil([(-52, -16.2), (-27, -15.2), (-24.6, -16.4), (-26, -19), (-33, -20.4), (-50.4, -20.6), (-53.4, -18.6)], 1.0)
@parte('trava_ferrolho', (-56, -22, 9, 16, -22, -13), .18)
def _(X, Y, Z, det):
    a = smax(d2(TF, X, Z), np.abs(Y - 12.) - 1.8 - .9 * suave(-X, 38, 47), .5)
    for i in range(4): a = smax(a, -smax(np.abs(X + 51.2 - i * 1.7 - .3 * (Z + 18)) - .42, 14.0 - Y, .1), .15)
    return a
@parte('botao', (-24, -9, 8, 17, -47, -35), .18)
def _(X, Y, Z, det):
    u, v = cabo(X, Z); a = smax(smax(np.abs(u - 25.6) - 4.4, np.abs(v - 11.6) - 3.6, 1.0), np.abs(Y - 11.) - 4.0, .7)
    return a - .3 * escama(u, v, 2.0) * suave(Y, 14, 14.6)
@parte('desmonte', (24, 38, -14, 14, -21, -12), .2)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(caixa(X, y, Z, 27, 34.6, 8, 12.4, -19, -13.8, .6), 0 * X - 9, .1)
    for i in range(3): a = smax(a, -smax(np.abs(Z + 18 - i * 1.5) - .35, 12.0 - y, .1), .1)
    return a
@parte('pinos', (-72, 14, -16, 16, -45, -20), .22)
def _(X, Y, Z, det):
    o = None; y = np.abs(Y)
    for x, z, r, w, an in ((7.5, -23.6, 1.75, 12.3, .5), (-20, -26.4, 2.3, 12.35, -.7), (-66.6, -40.5, 1.6, 13.4, 1.2)):
        a = smax(np.hypot(X - x, Z - z) - r, y - w, .3); a = smax(a, -smax(np.abs((X - x) * np.cos(an) + (Z - z) * np.sin(an)) - .3, w - .7 - y, .05), .1); a = smax(a, 7. - y, .1); o = a if o is None else np.minimum(o, a)
    return o
@parte('plaqueta', (3, 29, -13, -9, -28, -20), .18)
def _(X, Y, Z, det): return caixa(X, Y, Z, 5.4, 26.6, -11.35, -10.2, -25.6, -22.0, .5)
MT = perfil([(-81, 13.4), (-66, 13.4), (-66.6, 15.6), (-73, 19.6), (-78.6, 20.4), (-80.4, 19.6)], .6)
@parte('mira_tras', (-84, -63, -12, 12, 12, 22), .2)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(d2(MT, X, Z), y - 10.4 + (Z - 13.4) * .32, .5); a = smax(a, -smax(y - 1.9, 16.7 - Z, .9), .2)
    return smax(a, -smax(np.hypot(X + 69.6, Y) - 1.3, -Z + 13, .1), .2)
MF = perfil([(84.6, 13.4), (91.8, 13.4), (91.2, 15.2), (87.4, 19.0), (85.6, 19.0)], .4)
@parte('mira_frente', (82, 94, -4, 4, 12, 21), .15)
def _(X, Y, Z, det): return smax(smax(d2(MF, X, Z), np.abs(Y) - 1.75, .35), -smax(np.hypot(Y, Z - 17) - .95, X - 86.6, .1), .1)
@parte('fibra', (84, 89, -2, 2, 15, 19), .1)
def _(X, Y, Z, det): return smax(np.hypot(Y, Z - 17) - .85, np.abs(X - 86.6) - 1.4, .3)
def cartucho(X, Y, Z, so=False): # latão deitado em x, fundo em -9.5
    r = np.hypot(Y, Z); a = smax(r - 4.86, np.abs(X) - 9.5, .35); a = smax(a, -smax(np.abs(X + 7.7) - .55, 4.3 - r, .1), .15); a = smax(a, -smax(r - 2.3, -X - 9.15, .1), .08) if False else a
    e = np.maximum(np.abs(r - 2.25) - .13, -(X + 9.3)); e = np.maximum(np.abs(r - 2.25) - .13, X + 9.2); a = smax(a, -e, .03)
    if so: return smax(a, -smax(r - 4.45, -8 - X, .4), .15)
    return a
@parte('estojo', (-11, 11, -6, 6, -6, 6), .14)
def _(X, Y, Z, det): return cartucho(X, Y, Z, True)
@parte('latao', (-11, 11, -6, 6, -6, 6), .14)
def _(X, Y, Z, det): return cartucho(X, Y, Z)
@parte('ponta', (7, 22, -6, 6, -6, 6), .14)
def _(X, Y, Z, det):
    r = np.hypot(Y, Z); return smax(np.hypot(np.maximum(X - 9, 0) * .42, r) - 4.5, 8. - X, .1)
@parte('ponto_vermelho', (-62, -10, -15, 15, 12, 42), .3)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(caixa(X, Y, Z, -57, -14, -12.2, 12.2, 13.2, 20.4, 2.0), (X * .3 + Z * .954) - (.3 * -40 + .954 * 20.6) if False else X * 0 - 9, .1)
    c = smax(smax(np.abs(X + 25.5 + (Z - 20) * .16) - 5.2, smax(y - 13.4, Z - 38.5, 5.5), 1.4), 16. - Z, .5); a = smin(a, c, 2.5)
    a = smax(a, -smax(smax(y - 10.7, Z - 36, 4.2), 21.4 - Z, 2.), .7); a = smax(a, -(np.abs(X + 45) - 3.8 + 0 * Y if False else smax(np.hypot(X + 45, Y) - 4.2, 19.8 - Z, .2)), .4)
    a = smax(a, -smax(np.abs(np.hypot(X + 45, Y)) - .7, 19.2 - Z, .1), .1); y2 = y - 12.2
    for z in (15.8, 17.6): a = smax(a, -smax(np.abs(Z - z) - .35, smax(-y2 - .5, np.abs(X + 44) - 8, .1), .1), .1)
    return a
@parte('silenciador', (99, 232, -17, 17, -15, 19), .38)
def _(X, Y, Z, det): # corpo em gomos, como rabo de lagartixa
    r = np.hypot(Y, Z - 2); an = np.arctan2(Z - 2, Y); oc = r * np.cos((an + np.pi / 8) % (np.pi / 4) - np.pi / 8)
    a = smax(smax(r - 14.8, oc - 14.1, .5), smax(104. - X, X - 228., .1), 1.4); g = smax(smax(r - 8.6, X - 110., .1), 100.6 - X, .5); a = smin(a, g, .5)
    for i in range(5): a = smax(a, -(smax(np.abs(X - 122 - i * 20.5 - 2.2 * np.cos(an * 8) * 0) - .9, 13.3 - r, .3)), .3)
    for i in range(18): a = a
    kn = smax(np.abs(X - 111) - 4.5, 13.7 - r + .7 * np.abs(((an * 14 / np.pi) % 1) - .5), .1); a = smax(a, -kn, .15)
    return smax(a, -smax(r - 4.9 - np.maximum(X - 226, 0) * .8, 150. - X, .3), .4)

def grade(nome, det=True, h=None):
    (x0, x1, y0, y1, z0, z1), h0, fn = S[nome]; h = h or h0
    ax = [np.arange(a, b + h, h, dtype=np.float32) for a, b in ((x0, x1), (y0, y1), (z0, z1))]
    X, Y, Z = ax[0][:, None, None], ax[1][None, :, None], ax[2][None, None, :]
    Xc, Zc = np.broadcast_to(X, (len(ax[0]), 1, len(ax[2]))), np.broadcast_to(Z, (len(ax[0]), 1, len(ax[2])))
    f = fn(Xc, Y, Zc, det); f = np.broadcast_to(f, tuple(map(len, ax))).astype(np.float32)
    return f, np.array([x0, y0, z0], np.float32), h
def malha(nome, det=False, h=None):
    f, o, h = grade(nome, det, h); v, t, n, _ = marching_cubes(f, 0.); return v * h + o, t[:, ::-1]
