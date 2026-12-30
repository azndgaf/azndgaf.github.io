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
def curvo(*pts, n=10): # contorno fechado em curva; ponto com terceiro valor é canto vivo
    P = [np.array(p[:2], float) for p in pts]; V = [len(p) > 2 for p in pts]; o = []; N = len(P)
    for i in range(N):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % N], P[(i + 2) % N]
        if V[i]: a = 2 * b - c
        if V[(i + 1) % N]: d = 2 * c - b
        if V[i] and V[(i + 1) % N]: o.append(b); continue
        L = [max(np.linalg.norm(q - p), 1e-3) ** .5 for p, q in ((a, b), (b, c), (c, d))]                       # centrípeta: não faz laço
        m1 = (b - a) / L[0] - (c - a) / (L[0] + L[1]) + (c - b) / L[1]; m2 = (c - b) / L[1] - (d - b) / (L[1] + L[2]) + (d - c) / L[2]; m1, m2 = m1 * L[1], m2 * L[1]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(b * (2*t**3 - 3*t*t + 1) + m1 * (t**3 - 2*t*t + t) + c * (3*t*t - 2*t**3) + m2 * (t**3 - t*t))
    return np.array(o)
def d2(p, X, Z):
    x = X[:, 0, :]; z = Z[:, 0, :]; return _dist(p[:, 0].copy(), p[:, 1].copy(), x.ravel().astype(np.float64), z.ravel().astype(np.float64)).reshape(x.shape)[:, None, :]
def caixa(X, Y, Z, x0, x1, y0, y1, z0, z1, k=.4):
    a = np.maximum(x0 - X, X - x1); b = np.maximum(y0 - Y, Y - y1); c = np.maximum(z0 - Z, Z - z1); return smax(smax(a, b, k), c, k)
def cilx(Y, Z, y, z, r): return np.hypot(Y - y, Z - z) - r
EIX = np.array([.312, .950]) # eixo do cabo, no plano de lado
def cabo(X, Z): # coordenadas no cabo: u para a frente, v para cima
    dx, dz = X + 40.6, Z + 45; return dx * EIX[1] - dz * EIX[0], dx * EIX[0] + dz * EIX[1]
def escama(u, v, p=2.75): # telha de lagartixa: fileiras alternadas, cada escama cai sobre a de baixo
    a, b = p, p * .80; r = np.floor(v / b); o = np.full(np.broadcast(u, v).shape, -9., np.float32)
    for j in (0, 1, 2):
        q = r + j; cu = (np.floor((u - (q % 2) * a / 2) / a) + .5) * a + (q % 2) * a / 2; du, dv = u - cu, v - (q + .1) * b
        d = np.sqrt((du / (.56 * a)) ** 2 + (dv / (1.12 * b)) ** 2); h = np.where(dv < .45 * b, 1 - suave(d, .80, 1.0) - .28 * (dv / b + 1.0), -9); o = np.maximum(o, h)
    return np.clip(o, 0, 1)

S = {}
def parte(nome, lim, h=.35): 
    def f(fn): S[nome] = (lim, h, fn); return fn
    return f

FUNDO, TOPO, ALMA = -7.8, 14., 3.4
def corte(*n): # meio espaço: normal (x, |y|, z) e um ponto da face
    (a, b, c), (px, py, pz) = n; m = np.sqrt(a * a + b * b + c * c); return lambda X, y, Z: (a * (X - px) + b * (y - py) + c * (Z - pz)) / m
def secao(Y, Z, folga=0): # caixa de lado e topo retos; quina quebrada a 45 graus, viva
    y = np.abs(Y); a = smax(y - (12.75 - folga), Z - (TOPO - folga), .18); return smax(a, (y + Z) * .7071 - ((12.75 + TOPO - 1.9) * .7071 - folga), .22)
@parte('ferrolho', (-82, 99, -14, 14, -9, 16), .3)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(secao(Y, Z), FUNDO - Z, .2); a = smax(a, X - 97., .3)
    a = smax(a, corte((-1, 0, .12), (-77.6, 0, 3))(X, y, Z), .3)                      # traseira inclinada
    a = smax(a, corte((-.55, 0, 1), (-77.4, 0, 11.4))(X, y, Z), .2)                   # e com a testa caída
    a = smax(a, corte((.26, 1, 0), (97, 10.6, 0))(X, y, Z), .2)                       # bochecha da boca, plana e comprida
    a = smax(a, corte((.9, 0, 1), (97, 0, 11.8))(X, y, Z), .2); a = smax(a, corte((.9, 0, -1), (97, 0, -5.6))(X, y, Z), .2)
    a = smax(a, -caixa(X, Y, Z, -56, 88, -9.6, 9.6, -30, 9.4, .5), .2)
    a = smax(a, -smax(cilx(Y, Z, 0, ALMA, 7.2), 20. - X, .1), .25); a = smax(a, -smax(cilx(Y, Z, 0, -5.4, 3.0), 80. - X, .1), .2)
    a = smax(a, -smax(caixa(X, Y, Z, -9, 60, -20, 4.2, 4.0, 30, .5), corte((1, 0, -.62), (19, 0, 4.0))(X, y, Z), .5), .15)  # janela com a frente cortada em diagonal
    c, d = np.cos(.30), np.sin(.30); uu, vv = X * d + (Z - 3) * c, -(X * c - (Z - 3) * d) # ranhura: escama fresada em fileira inclinada
    r = np.broadcast_to(smax(smax(np.abs(X - .30 * (Z - 3) + 55.6) - 15.2, np.abs(Z - 2.6) - 8.4, .5), 9. - y, .3), np.broadcast_shapes(X.shape, Y.shape, Z.shape))
    a = a + (.55 * (1 - escama(uu, vv, 3.7)) + .16) * suave(-r, 0, .35)
    a = smax(a, -caixa(X, Y, Z, -35, -8.6, -14, -11.7, 5.2, 9.2, .25), .12)           # berço do extrator
    a = np.minimum(a, smax(smax(caixa(X, Y, Z, -33.6, -9.6, -12.95, -9, 5.7, 8.7, .2), corte((-.10, -1, 0), (-14, 12.95, 0))(X, -Y, Z), .1), corte((-1, 1, 0), (-32.6, 12.6, 0))(X, -Y, Z), .1))
    pl = smax(np.abs(y) - 8.8, np.abs(Z - 2.2) - 7.4, 1.6); a = smax(a, -smax(np.abs(pl) - .16, X + 76.2, .02), .05); a = smax(a, -smax(np.hypot(Y, Z - ALMA) - 2.1, X + 75.4, .1), .15)   # tampa de trás
    return smax(a, -smax(np.abs(X + 73.6) - .13, 12.45 - np.maximum(y, Z - 1.3), .02), .04)
@parte('cano', (-12, 103, -13, 13, -11, 15), .3)
def _(X, Y, Z, det):
    t = smax(smax(cilx(Y, Z, 0, ALMA, 6.95), X - 99.4, .5), 20. - X, .3)
    b = smax(smax(secao(Y, Z, .45), smax(-8.6 - X, corte((1, 0, -.62), (18.6, 0, 4.0))(X, np.abs(Y), Z), .3), .3), -3.4 - Z, .4); b = smax(b, np.abs(Y) - 12.2, .2); b = smax(b, 3.4 - Z + 30 * (np.abs(Y) < 9), .1) if False else b
    r = np.hypot(Y, Z - ALMA); an = np.arctan2(Z - ALMA, Y) + X * .025; a = smin(t, b, 1.2)
    a = smax(a, -smax(r - (4.45 + .22 * (np.cos(an * 6) > .1)), 40. - X, .3), .3); a = smax(a, -smax(r - 4.45, 95. - X, .1), .1)
    return smax(a, -smax(r - 5.15, X - 14., .4), .4)
@parte('haste', (30, 97, -4, 4, -10, -1), .3)
def _(X, Y, Z, det): return smax(smax(smax(cilx(Y, Z, 0, -5.4, 2.7), X - 96.2, .7), 34. - X, .3), -smax(cilx(Y, Z, 0, -5.4, 1.2), 94.6 - X, .3), .3)

CORPO = perfil(curvo((95.4, -8.2, 1), (95.4, -17.6, 1), (91.6, -21.6, 1), (54, -22.6, 1), (48, -23.4), (42.6, -26.4), (36, -28, 1), (-3, -28, 1), (-8.4, -39), (-11.4, -47), (-14.4, -52.4), (-17.4, -58), (-22.6, -75), (-27.2, -91), (-28.2, -97), (-31.4, -101.6), (-37, -103.3, 1), (-73.6, -99.9, 1), (-80.6, -96.4, 1), (-82.2, -90.8), (-79.8, -80), (-75.0, -66), (-68.6, -51.6), (-63.4, -40), (-61.6, -31.6), (-63.6, -25), (-69, -20), (-76.6, -16.8), (-80, -14.4, 1), (-80.4, -11.2, 1), (-78, -8.2, 1)), .5)
GF = perfil(curvo((47, -23, 1), (43.8, -27.5), (42.2, -34), (42.6, -43), (44.6, -48.6), (46.8, -51.6, 1), (43.8, -54.4, 1), (10, -55, 1), (0, -54.2), (-7.6, -51.6), (-13, -47.4, 1), (-8, -23, 1)), .6)
GV = perfil(curvo((31, -26.8, 1), (34.4, -28.6), (36.2, -32.6), (36.4, -42), (35, -46.4), (31, -48.4), (22, -49, 1), (6, -49.2, 1), (-1, -48.2), (-5.8, -45), (-7.8, -40), (-6.2, -34), (-3.6, -29), (0, -26.8, 1)), .5)
@parte('corpo', (-85, 98, -18, 18, -106, -6), .32)
def _(X, Y, Z, det):
    y = np.abs(Y); m = suave(-Z, 25, 43); u, v = cabo(X, Z); p = d2(CORPO, X, Z)
    w = 12.25 + 2.55 * m + .35 * np.exp(-((v + 30) / 14) ** 2); k = .7 + 4.6 * m
    a = smax(smax(p, y - w, k), X - 53.4 - .22 * (Z + 15), 1.0)                       # corpo largo termina num degrau
    frente = smax(smax(p, y - 10.7, .5), corte((0, .75, -1), (0, 10.7, -17.8))(X, y, Z), .3); a = np.minimum(a, frente)
    for z0 in (-13.7,): a = smax(a, -caixa(X, y, Z, 56.4, 99, 9.5, 30, z0 - 1.25, z0 + 1.25, .15), .15)      # trilho
    for x0 in (66.5, 79.5): a = smax(a, -caixa(X, Y, Z, x0 - 2.6, x0 + 2.6, -20, 20, -40, -20.2, .2), .2)
    g = smax(smax(d2(GF, X, Z), -d2(GV, X, Z), .9), y - (5.0 + 4.0 * suave(-X, -3, 11)), 1.4); a = smin(a, g, 2.2)
    # berço do polegar: plano fundo, quina viva em cima, morre embaixo
    t = smax(smax(np.abs(X + 32.5 + .3 * (Z + 32)) - 13.6, Z + 25.6 - .05 * (X + 34), 3.), corte((0, -1, -.19), (0, 10.9, -26))(X, y, Z), .5); a = smax(a, -t, .7)
    # base da alavanca de desmontar e prateleira do retém
    a = smin(a, smax(np.hypot(X - 20, Z + 14.4) - 6.2, y - 12.75, .35), .5); a = smax(a, -smax(np.hypot(X - 20, Z + 14.4) - 4.7, 12.0 - y, .1), .15)
    a = smin(a, caixa(X, Y, Z, -36, -12.5, 8, 14.2, -16.8, -15.0, .35), .6)
    a = smax(a, -smax(smax(np.abs(p + 9.6) - .17, w - .55 - y, .05), smax(smax(X + 44 - .25 * (Z + 60), Z + 33, .1), -99. - Z, .1), .1), .08)   # linha da peça de trás
    a = smax(a, -smax(caixa(X, Y, Z, -56, 93, -8.9, 8.9, -15.2, 9, .6), 0 * y - 9, .1), .3)
    a = smax(a, -smax(np.abs(u + 1.2) - 16.6, smax(y - 10.9, v - 40, .1), 2.0), .5); a = smax(a, -smax(smax(np.abs(u + 1.2) - 17.6, y - 11.9, 2.), v + 57., .1), .3)
    a = smax(a, -caixa(X, Y, Z, -5, 16, -4.1, 4.1, -32, -14, .5), .3)
    a = smax(a, -caixa(X, -Y, Z, -7, 14.2, 11.9, 30, -24.9, -20.5, .5), .15)          # rebaixo da plaqueta
    if det:
        lado = smax(smax(smax(np.abs(u - .6) - 19.4, smax(v - 6., -(v + 53.5), 1.2), 1.2), p + 10.6, .5), 5 - y, .5); ov = np.hypot(u + 6.5, v + 43) - 7.2
        h = escama(u, v) * suave(-lado, 0, .7) * suave(ov, 0, .6); a = a - .42 * h + .24 * suave(-lado, 0, .5) * suave(ov, 0, .4)
        fr = smax(smax(y - 9.6, smax(v - 0., -(v + 53), .6), .6), np.where(u > 0, -u + 8, u + 8), 1.); a = a - .42 * escama(Y, v, 2.6) * suave(-fr, 0, .8) * suave(np.abs(u + .6), 22.4, 24.)
    return a
TRI = perfil([(9.4, -20), (8.6, -27.6), (8.2, -32), (10.0, -37.8), (13.6, -43), (13.8, -45.4), (12.0, -46.4), (6.8, -42.6), (2.0, -36.8), (-1.8, -32), (-3.4, -26), (-3, -20)], .7)
@parte('gatilho', (-8, 18, -6, 6, -49, -18), .16)
def _(X, Y, Z, det):
    p = d2(TRI, X, Z); a = smax(p, np.abs(Y) - 3.7, .8); a = smax(a, -smax(smax(np.abs(Y) - 1.5, np.abs(p + .5) - 2.6, .1), smax(X * -1 + 5.2 - .35 * np.maximum(-Z - 34, 0) * -1.2, -43.6 - Z, .1), .2), .15); return a
TRV = perfil([(8.6, -22), (3, -22), (3, -30), (4.8, -36.4), (8.6, -41.4), (11.0, -43.4), (12.6, -42.6), (9.6, -37.8), (8.0, -32), (8.8, -27.6)], .5)
@parte('trava_gatilho', (-1, 16, -3, 3, -46, -20), .14)
def _(X, Y, Z, det): return smax(d2(TRV, X, Z) - .75, np.abs(Y) - 1.1, .4)
def corpo_carregador(X, Y, Z, fim):
    u, v = cabo(X, Z); y = np.abs(Y); a = smax(smax(np.abs(u + 1.2) - 15.9, y - 10.2, 2.4), smax(v - 30., -(v + fim), .2), .4)
    a = smax(a, -smax(smax(np.abs(u + 1.2) - 14.3, y - 5.4, 2.), 21. - v, .3), .3); a = smax(a, (v - 26.6) * .8 - (u + 1.2) * .3 - .5, .4)
    a = smax(a, -smax(smax(np.abs(u - 2) - 6.5, smax(v - 16, -(v + 44), .5), 1.), 9.85 - y, .1), .3)      # rebaixo estampado na lateral
    for i in range(5): a = smax(a, -smax(np.hypot(y, v + 3 + 9 * i) - 1.6, u + 14.6, .1), .2)
    return a
def base_carregador(X, Y, Z, dv): # sapata recuada, menor que o cabo, cunha na frente e degrau em volta
    X, Z = X + dv * EIX[0], Z + dv * EIX[1]; t = (-103.4 + (-36 - X) * .0904 - Z) * .996; s = X + 55.6 - .28 * (t - 4); y = np.abs(Y)
    p = smax(smax(np.abs(s) - 22.4 - .16 * np.minimum(t, 3.), y - 12.4 - .2 * np.minimum(t, 3.), 3.2), smax(.7 - t, t - 9.0, .3), .5); p = smax(p, corte((1, 0, 1.1), (22.4, 0, 6.2))(s, y, t), .3)
    p = smax(p, -smax(np.abs(t - 3.1) - .28, -smax(np.abs(s) - 22.4, y - 12.4, 3.2), .05), .1)
    for i in range(3): p = smax(p, -smax(np.abs(s - 13 + i * 2.6) - .45, smax(12.45 - y, 3.6 - t, .1), .1), .12)
    return p
@parte('carregador', (-92, -10, -17, 17, -121, -10), .4)
def _(X, Y, Z, det): return smin(corpo_carregador(X, Y, Z, 60.), base_carregador(X, Y, Z, 0), .1)
@parte('carregador_longo', (-104, -10, -17, 17, -149, -10), .4)
def _(X, Y, Z, det):
    a = smin(corpo_carregador(X, Y, Z, 60.), base_carregador(X, Y, Z, 28), .1); u, v = cabo(X, Z)
    l = smax(smax(np.abs(u + .4) - 21.4, np.abs(Y) - 12.6, 3.2), smax((X * .0904 + Z) + 107.4, -(v + 87.5), .3), .8)
    for i in range(6): l = smax(l, -smax(np.abs(v + 63.5 + i * 4.1 - .35 * np.abs(u)*.3) - .75, -(smax(np.abs(u + .4) - 20.9, np.abs(Y) - 12.1, 3.)), .2), .3)
    return smin(a, l, .1)
TF = perfil([(-35.4, -8.4), (-31.8, -8.4), (-29.8, -10.6), (-10.4, -11.0), (-8.6, -12.6), (-10.6, -14.6), (-34, -14.8), (-35.6, -13.8)], .5)
@parte('trava_ferrolho', (-39, -6, 9, 17, -17, -7), .16)
def _(X, Y, Z, det): # chapa dobrada: braço fino e aba de apoio com degraus
    aba = suave(-X, 28.4, 30.2); a = smax(d2(TF, X, Z), smax(11. - Y, Y - 13.0 - 1.9 * aba, .1), .25)
    for i in range(4): a = smax(a, -smax(np.abs(Z + 9.6 + i * 1.25) - .3, smax(14.3 - Y, X + 29.9, .1), .05), .1)
    return a
@parte('botao', (-24, -7, 8, 17, -49, -34), .16)
def _(X, Y, Z, det):
    u, v = cabo(X, Z); a = smax(smax(np.abs(u - 21.4) - 4.6, np.abs(v - 9.6) - 3.6, .5), smax(9. - Y, Y - 15.0, .1), .35)
    for i in range(5): a = smax(a, -smax(np.abs(v - 9.6 - (i - 2) * 1.35) - .32, 14.6 - Y, .05), .1)
    return a
@parte('desmonte', (8, 28, -14, 16, -21, -8), .18)
def _(X, Y, Z, det): # alavanca de girar: disco no berço e braço para trás (traço de uma segunda arma)
    d = np.hypot(X - 20, Z + 14.4); a = smax(d - 4.4, smax(9. - Y, Y - 12.9, .1), .3)
    b = smax(smax(np.abs((X - 14) * .12 + (Z + 14.0)) - 1.75 - .10 * (14 - X), smax(9.6 - X, X - 21, .1), .8), smax(12.4 - Y, Y - 14.2, .1), .35); a = np.minimum(a, b)
    a = smax(a, -smax(smax(np.abs(Z + 14.4 - .6 * 0) - .45, d - 3., .05), 12.4 - Y, .05), .1) if False else a
    dir = smax(smax(d - 4.4, smax(9. + Y * 1, -Y - 12.6, .1) if False else smax(-Y - 12.6, Y + 9., .1), .1), -smax(np.abs((X - 20) * .5 + (Z + 14.4) * .866) - .5, 12.0 + Y, .05), .1); return np.minimum(a, dir)
@parte('pinos', (-64, 14, -16, 16, -42, -14), .22)
def _(X, Y, Z, det):
    o = None; y = np.abs(Y)
    for x, z, r, w, an in ((3.0, -18.0, 1.9, 12.55, .5), (6.4, -11.4, 1.4, 12.5, -.7), (-56.4, -35.4, 1.7, 13.55, 1.2)):
        a = smax(np.hypot(X - x, Z - z) - r, y - w, .3); a = smax(a, -smax(np.abs((X - x) * np.cos(an) + (Z - z) * np.sin(an)) - .3, w - .7 - y, .05), .1); a = smax(a, 7. - y, .1); o = a if o is None else np.minimum(o, a)
    return o
@parte('plaqueta', (-9, 16, -13.5, -9, -27, -19), .18)
def _(X, Y, Z, det): return caixa(X, Y, Z, -6.6, 13.8, -12.15, -10.2, -24.5, -20.9, .4)
MT = perfil([(-73.8, 13.4), (-63.4, 13.4), (-63.4, 15.2), (-67.4, 15.6), (-69.0, 19.2), (-73.0, 19.2)], .2)
@parte('mira_tras', (-79, -61, -12, 12, 12, 22), .2)
def _(X, Y, Z, det):
    y = np.abs(Y); a = smax(d2(MT, X, Z), y - 9.6 + (Z - 15.6) * .55 * (Z > 15.6), .2); a = smax(a, -smax(y - 1.75, 16.2 - Z, .25), .12)
    return smax(a, -smax(np.hypot(X + 65.4, Y) - 1.1, 14.6 - Z, .1), .1)
MF = perfil([(83.6, 13.4), (92.4, 13.4), (91.6, 14.6), (87.2, 18.4), (84.6, 18.4)], .2)
@parte('mira_frente', (81, 95, -4, 4, 12, 21), .15)
def _(X, Y, Z, det): return smax(smax(d2(MF, X, Z), np.abs(Y) - 1.75, .35), -smax(np.hypot(Y, Z - 16.6) - .95, X - 86.0, .1), .1)
@parte('fibra', (84, 89, -2, 2, 15, 19), .1)
def _(X, Y, Z, det): return smax(np.hypot(Y, Z - 16.6) - .85, np.abs(X - 86.0) - 1.4, .3)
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
@parte('silenciador', (99, 232, -17, 17, -14, 21), .38)
def _(X, Y, Z, det): # corpo em gomos, como rabo de lagartixa
    r = np.hypot(Y, Z - ALMA); an = np.arctan2(Z - ALMA, Y); oc = r * np.cos((an + np.pi / 8) % (np.pi / 4) - np.pi / 8)
    a = smax(smax(r - 14.8, oc - 14.1, .5), smax(104. - X, X - 228., .1), 1.4); g = smax(smax(r - 8.6, X - 110., .1), 100.6 - X, .5); a = smin(a, g, .5)
    for i in range(5): a = smax(a, -(smax(np.abs(X - 122 - i * 20.5 - 2.2 * np.cos(an * 8) * 0) - .9, 13.3 - r, .3)), .3)
    for i in range(18): a = a
    kn = smax(np.abs(X - 111) - 4.5, 13.7 - r + .7 * np.abs(((an * 14 / np.pi) % 1) - .5), .1); a = smax(a, -kn, .15)
    return smax(a, -smax(r - 4.9 - np.maximum(X - 226, 0) * .8, 150. - X, .3), .4)

@parte('fita', (-90, -4, -19, 19, -112, -30), .4)
def _(X, Y, Z, det): # luva de fita por cima do cabo: cinco voltas tortas, cada uma pisa na de baixo; serve em qualquer cabo
    u, v = cabo(X, Z); y = np.abs(Y); m = suave(-Z, 24, 46); w = 12.5 + 2.7 * m + .3 * suave(-v, 38, 60) - .4 * np.exp(-((v + 14) / 16) ** 2)
    d = smax(d2(CORPO, X, Z), y - w, 7.2); k, fr = volta(u, v, Y)
    topo = smax(v + 1.5 + 1.1 * np.sin(u * .23 + 1.) * np.sign(Y + .001) * suave(y, 0, 6), -(v + 57.5 + .8 * np.sin(u * .19)), .3)
    return smax(smax(d - .42 - .34 * fr, topo, .3), -(d + .35), .05)
def volta(u, v, Y): k = (v + .17 * u * np.clip(Y / 4, -1, 1) + .6 * np.sin(u * .17 + 1) + 62) / 10.4; return np.floor(k), k - np.floor(k)
def grade(nome, det=True, h=None):
    (x0, x1, y0, y1, z0, z1), h0, fn = S[nome]; h = h or h0
    ax = [np.arange(a, b + h, h, dtype=np.float32) for a, b in ((x0, x1), (y0, y1), (z0, z1))]
    X, Y, Z = ax[0][:, None, None], ax[1][None, :, None], ax[2][None, None, :]
    Xc, Zc = np.broadcast_to(X, (len(ax[0]), 1, len(ax[2]))), np.broadcast_to(Z, (len(ax[0]), 1, len(ax[2])))
    f = fn(Xc, Y, Zc, det); f = np.broadcast_to(f, tuple(map(len, ax))).astype(np.float32)
    return f, np.array([x0, y0, z0], np.float32), h
def malha(nome, det=False, h=None):
    f, o, h = grade(nome, det, h); v, t, n, _ = marching_cubes(f, 0.); return v * h + o, t[:, ::-1]
