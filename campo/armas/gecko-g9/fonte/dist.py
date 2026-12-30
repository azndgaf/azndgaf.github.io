"""Distância até a casca de cada peça, em pontos soltos: serve ao teste de atravessar."""
import numpy as np, v9 as f
from scipy.ndimage import map_coordinates
CX = dict(ferrolho=(-82, 99, -14, 14, -7, 16), cano=(-12, 102, -14, 14, -6, 15), corpo=(-94, 98, -18, 18, -108, -4), mira_tras=(-80, -66, -10, 10, 12, 20), mira_frente=(84, 95, -3, 3, 12, 19), carregador=(-94, 0, -16, 16, -114, 1), haste=(32, 98, -4, 4, -10, 0))
G = {}
def grade(n, h=.4):
    if n not in G:
        a = CX[n]; e = [np.arange(a[2 * i] - 1, a[2 * i + 1] + 1, h, dtype=np.float32) for i in range(3)]; X, Y, Z = np.meshgrid(*e, indexing='ij'); G[n] = (np.asarray(f.S[n][2](X, Y, Z, False), np.float32), np.array([q[0] for q in e]), h)
    return G[n]
def dist(n, P): g, o, h = grade(n); return map_coordinates(g, ((P - o) / h).T, order=1, mode='constant', cval=9.)
if __name__ == '__main__':
    def corte(n, eixo, v, a, b):
        g, o, h = grade(n); i = int(round((v - o[eixo]) / h)); s = np.take(g, i, eixo); print(n, 'XYZ'[eixo], v); ax = [q for q in range(3) if q != eixo]
        for z in np.arange(b[1], b[0], -4.): print('%5d ' % z + ''.join('#' if s[min(max(int((x - o[ax[0]]) / h), 0), s.shape[0] - 1), min(max(int((z - o[ax[1]]) / h), 0), s.shape[1] - 1)] < 0 else '.' for x in np.arange(a[0], a[1], 2.)))
    corte('corpo', 1, 0, (-94, 98), (-108, -4)); corte('carregador', 1, 0, (-94, 98), (-114, 1)); corte('corpo', 0, -52, (-18, 18), (-108, -4))
    t = np.linspace(0, 6.28, 9)
    for r in (4.9, 5.1, 5.3): print(r, dist('cano', np.c_[np.full(9, -4.), r * np.cos(t), 3.4 + r * np.sin(t)]).min())
