import numpy as np, numba as nb
@nb.njit(cache=True, inline='always')
def _h(i, j, k, s):
    n = np.uint32(i * 374761393 + j * 668265263 + k * 1274126177 + s * 2246822519); n = np.uint32((n ^ (n >> np.uint32(13))) * np.uint32(1274126177)); n = np.uint32(n ^ (n >> np.uint32(16))); return n
@nb.njit(cache=True, parallel=True, fastmath=True)
def fbm(P, comp, sem, oit=4, q=.5):
    """nuvem 3D em volta de 0, desvio perto de 1; comp em metros"""
    n = len(P); out = np.empty(n, np.float32)
    for t in nb.prange(n):
        a = 0.; w = 1.; f = 1. / comp; soma = 0.
        for o in range(oit):
            x, y, z = P[t, 0] * f + 100.3 * o + 1000, P[t, 1] * f + 1000 + 17.7 * o, P[t, 2] * f + 1000; i, j, k = int(np.floor(x)), int(np.floor(y)), int(np.floor(z)); u, v, r = x - i, y - j, z - k; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); r = r * r * (3 - 2 * r); s = 0.
            for d in range(8): di, dj, dk = d & 1, (d >> 1) & 1, d >> 2; s += (_h(i + di, j + dj, k + dk, sem + o) / 4294967295. * 2 - 1) * (u if di else 1 - u) * (v if dj else 1 - v) * (r if dk else 1 - r)
            a += s * w; soma += w * w; w *= q; f *= 2.03
        out[t] = a / np.sqrt(soma) * 2.9
    return out
@nb.njit(cache=True, parallel=True, fastmath=True)
def celula(P, comp, sem):
    """f1, f2 (em celulas) e numero da celula 0..1"""
    n = len(P); out = np.empty((n, 3), np.float32)
    for t in nb.prange(n):
        x, y, z = P[t, 0] / comp + 1000, P[t, 1] / comp + 1000, P[t, 2] / comp + 1000; i, j, k = int(np.floor(x)), int(np.floor(y)), int(np.floor(z)); a = 9.; b = 9.; c = 0.
        for di in range(-1, 2):
            for dj in range(-1, 2):
                for dk in range(-1, 2):
                    h = _h(i + di, j + dj, k + dk, sem); u = (h & np.uint32(1023)) / 1023.; v = ((h >> np.uint32(10)) & np.uint32(1023)) / 1023.; r = ((h >> np.uint32(20)) & np.uint32(1023)) / 1023.
                    d = (i + di + u - x) ** 2 + (j + dj + v - y) ** 2 + (k + dk + r - z) ** 2
                    if d < a: b = a; a = d; c = v
                    elif d < b: b = d
        out[t, 0] = np.sqrt(a); out[t, 1] = np.sqrt(b); out[t, 2] = c
    return out
@nb.njit(cache=True)
def risca(UV, F, V, N, R, pos, nor, tan, bit, idt, pid):
    """desenha os triangulos no atlas: posicao, normal e direcao do U por pixel"""
    for t in range(len(F)):
        a, b, c = F[t]; x0, y0, x1, y1, x2, y2 = UV[a, 0] * R - .5, UV[a, 1] * R - .5, UV[b, 0] * R - .5, UV[b, 1] * R - .5, UV[c, 0] * R - .5, UV[c, 1] * R - .5; D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(D) < 1e-9: continue
        e1 = V[b] - V[a]; e2 = V[c] - V[a]; T = (e1 * (y2 - y0) - e2 * (y1 - y0)) / D; B = (e2 * (x1 - x0) - e1 * (x2 - x0)) / D
        for y in range(max(0, int(np.floor(min(y0, y1, y2) - .6))), min(R - 1, int(np.ceil(max(y0, y1, y2) + .6))) + 1):
            for x in range(max(0, int(np.floor(min(x0, x1, x2) - .6))), min(R - 1, int(np.ceil(max(x0, x1, x2) + .6))) + 1):
                w1 = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) / D; w2 = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) / D; w0 = 1 - w1 - w2; m = min(w0, w1, w2); lim = -.75 * (abs(x1 - x0) + abs(x2 - x0) + abs(y1 - y0) + abs(y2 - y0)) / (2 * abs(D)) * 1.
                if m < max(lim, -.5): continue
                if idt[y, x] >= 0 and m < 0: continue
                for q in range(3): pos[y, x, q] = w0 * V[a, q] + w1 * V[b, q] + w2 * V[c, q]; nor[y, x, q] = w0 * N[a, q] + w1 * N[b, q] + w2 * N[c, q]; tan[y, x, q] = T[q]; bit[y, x, q] = B[q]
                idt[y, x] = pid
