"""Gattolocco V9 completa: a forma aprovada (g9b.py) sem mudar nada por fora, mais o que o movimento mostra pela janela.
Boneco de videogame: casca, brilho do latão e escuro lá dentro. Não há peça interna."""
from g9b import *
import g9b as G
_ferrolho, _carregador = S['ferrolho'][2], S['carregador'][2]
@parte('ferrolho', (-82, 99, -14, 14, -7, 16), .28)
def _(X, Y, Z, det): return np.minimum(_ferrolho(X, Y, Z, det), caixa(X, Y, Z, -56, -10.2, -9.7, 9.7, 1.9, 9.6, .3))      # fundo da janela: parede lisa
@parte('carregador', (-94, 0, -16, 16, -114, 1), .35)
def _(X, Y, Z, det):
    u, v = eixo(X, Z); y = np.abs(Y); a = smax(smax(np.abs(u + .5) - 20.5, y - 10.2 + 2.2 * suave(Z, -30, -18), 2.4), smax(Z + 1.4, -(Z + 102.7 + (X + 60) * .081 + 2.5), .2), .4)
    a = smax(a, -smax(smax(np.abs(u + .5) - 19.0, y - 5.0, 1.5), -8.6 - Z, .3), .3)                                              # boca aberta em cima, com aba dos dois lados
    for i in range(6): a = smax(a, -smax(np.hypot(y, (v - 34 + 9 * i)) - 1.5, u + 20.2, .1), .2)
    return np.minimum(a, smax(_carregador(X, Y, Z, det), v + 24, .1))
def deitado(X, Y, Z, so=False):
    r = np.hypot(Y, Z); a = smax(r - 4.86, np.abs(X) - 9.5, .35); a = smax(a, -smax(np.abs(X + 7.7) - .55, 4.3 - r, .1), .15); e = np.maximum(np.abs(r - 2.25) - .13, X + 9.2); a = smax(a, -e, .03)
    return smax(smax(a, -smax(r - 4.45, -8 - X, .4), .15), -smax(r - 1.2, X + 9.2, .1), .1) if so else a
@parte('estojo', (-11, 11, -6, 6, -6, 6), .14)
def _(X, Y, Z, det): return deitado(X, Y, Z, True)
@parte('latao', (-11, 11, -6, 6, -6, 6), .14)
def _(X, Y, Z, det): return deitado(X, Y, Z)
@parte('ponta', (7, 22, -6, 6, -6, 6), .14)
def _(X, Y, Z, det): r = np.hypot(Y, Z); return smax(np.hypot(np.maximum(X - 9, 0) * .42, r) - 4.5, 8. - X, .1)
def casca(X, Y, Z): y = np.abs(Y); return smax(d2(CORPO, X, Z), y - 12.6 - 2.3 * suave(-Z, 28, 50), .9 + 5.2 * suave(-Z, 28, 50))
def volta(u, v, Y): k = (v + .17 * u * np.clip(Y / 4, -1, 1) + .6 * np.sin(u * .17 + 1) + 34) / 9.8; return np.floor(k), k - np.floor(k)
@parte('fita', (-96, -12, -20, 20, -106, -40), .4)
def _(X, Y, Z, det): # luva de fita: voltas tortas, cada uma pisa na de baixo, a última descola na ponta
    u, v = eixo(X, Z); y = np.abs(Y); d = casca(X, Y, Z); k, fr = volta(u, v, Y)
    topo = smax(v - 20.5 - 1.1 * np.sin(u * .21 + 1.) * np.sign(Y + .001) * suave(y, 0, 6) - .10 * u, -(v + 26.4 + .7 * np.sin(u * .19)), .3); a = smax(smax(d - .40 - .34 * fr, topo, .3), -(d + .5), .05)
    q = smax(np.abs(v - 9.5 - .10 * u) - 4.6, np.abs(u - 4) - 9, .8); aba = smax(smax(np.abs(d - .85 - 2.1 * suave(-u, -4, 5) * suave(u, -7, -1)) - .24, q, .1), 6 - Y, .1); return np.minimum(a, aba)
def lado(P): # quanto falta para a borda do painel do cabo (negativo dentro)
    x, y, z = P[:, 0].astype(np.float64), np.abs(P[:, 1]), P[:, 2].astype(np.float64); u, v = eixo(x, z); p = F._dist(CORPO[:, 0].copy(), CORPO[:, 1].copy(), x, z)
    return smax(smax(smax(smax(np.abs(u - .2 - .05 * v) - 17.0 - .06 * (-v), smax(v - 23, -(v + 27.5), 2.5), 2.5), 6 - y, .5), p + 7.4, 1.), 4 - y, .1).astype(np.float32)
grade = F.grade
