# Pinta as peles da porta em numpy: camadas (madeira, massa, tinta), estragos e relevo. Tudo inventado aqui, sem textura de fora.
import numpy as np, os; from scipy import ndimage as nd; from scipy.spatial import cKDTree; from PIL import Image
from base import ruido, TMP
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def fb(shape, ppm, comp, sem, oit=5, q=.55):
    """nuvem com varias oitavas; comp em mm (x, z); ppm = pixels por mm (x, z). Devolve 0..1"""
    a = 0; w = 1; s = 0
    for k in range(oit):
        c = [max(.35, comp[1] * ppm[1] / 2 ** k), max(.35, comp[0] * ppm[0] / 2 ** k)]; a = a + w * ruido(shape, c, sem * 31 + k); s += w * w; w *= q
    return np.clip(.5 + a / np.sqrt(s) * .1667, 0, 1).astype('f4')
def amp(f, box, shape, dom):
    """recorta do mapa da porta inteira (dom) o pedaco box e amplia"""
    H, W = f.shape; x0, x1, z0, z1 = box; X0, X1, Z0, Z1 = dom; u = (np.linspace(x0, x1, shape[1]) - X0) / (X1 - X0) * W - .5; v = (np.linspace(z0, z1, shape[0]) - Z0) / (Z1 - Z0) * H - .5
    vv, uu = np.meshgrid(v, u, indexing='ij'); return nd.map_coordinates(f, [vv, uu], order=1, mode='nearest').astype('f4')
def lascas(X, Z, cel, sem, dist, raio, sorte):
    """tinta que salta: cada lasca e uma celula; some se nasceu perto da racha. X, Z em mm; dist: mapa em mm; devolve (perdida 0/1, borda em mm)"""
    r = np.random.default_rng(sem); x0, x1, z0, z1 = X.min(), X.max(), Z.min(), Z.max(); n = int((x1 - x0) * (z1 - z0) / (cel[0] * cel[1])); P = np.c_[r.uniform(x0, x1, n), r.uniform(z0, z1, n)]
    h, w = X.shape; ix = np.clip(((P[:, 0] - x0) / (x1 - x0) * (w - 1)).astype(int), 0, w - 1); iz = np.clip(((P[:, 1] - z0) / (z1 - z0) * (h - 1)).astype(int), 0, h - 1)
    q = np.clip(r.normal(0, 1, n), -1.5, 2.2); perd = dist[iz, ix] + q * sorte < raio
    wx = ruido(X.shape, (6, 6), sem + 1) * cel[0] * .06; wz = ruido(X.shape, (6, 6), sem + 2) * cel[1] * .06
    d, i = cKDTree(P / np.array(cel)).query(np.c_[((X + wx) / cel[0]).ravel(), ((Z + wz) / cel[1]).ravel()], k=2, workers=-1); return perd[i[:, 0]].reshape(X.shape).astype('f4'), ((d[:, 1] - d[:, 0]).reshape(X.shape) * min(cel)).astype('f4'), i[:, 0].reshape(X.shape)
def srgb(c): c = np.clip(c, 0, 1); return np.where(c < .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
def normal(h, ppm, forca=1.):
    """h em mm, linha 0 = z menor. verde para cima (padrao glTF)"""
    gz, gx = np.gradient(h); gx = gx * ppm[0] * forca; gz = gz * ppm[1] * forca; n = np.stack([-gx, -gz, np.ones_like(gx)], -1); return n / np.linalg.norm(n, axis=-1, keepdims=True)
def salva(nome, cor, h, rug, met, ppm, oc=None, q=90):
    N = normal(h, ppm); G = lambda a: Image.fromarray((np.clip(a, 0, 1)[::-1] * 255 + .5).astype('u1')); o = np.ones_like(rug) if oc is None else oc; met = np.broadcast_to(np.asarray(met, 'f4'), rug.shape)
    G(srgb(cor)).save(f'{TMP}/{nome}_cor.jpg', quality=q); G(N * .5 + .5).save(f'{TMP}/{nome}_normal.jpg', quality=q, subsampling=0); G(np.stack([o, rug, met], -1)).save(f'{TMP}/{nome}_orm.jpg', quality=q - 4, subsampling=0); return nome
C = lambda *a: np.array(a, 'f4')
def mix(a, b, t): t = np.asarray(t)[..., None]; return a * (1 - t) + b * t
def bota(X, Z, cx, cz, ang, esc=1.):
    """sola lisa inventada: contorno, salto e barrinhas. devolve contato 0..1"""
    a = np.radians(ang); u = ((X - cx) * np.cos(a) + (Z - cz) * np.sin(a)) / esc; v = (-(X - cx) * np.sin(a) + (Z - cz) * np.cos(a)) / esc
    larg = 47 - 13 * np.exp(-((v + 28) / 30) ** 2) - 6 * sm(-90, -145, v); cx_ = 6 * np.sin((v + 40) / 70); f = np.maximum(np.abs(u - cx_) - larg, np.abs(v) - 143 + 26 * (np.abs(u - cx_) / 45) ** 2.4)
    dentro = sm(1.5, -1.5, f); planta = v > -55
    tr = np.where(planta, sm(-.25, .1, np.sin((v + 5 * np.abs(u - cx_) / 12) / 11 * 2 * np.pi)), sm(-.5, -.1, np.sin(v / 9 * 2 * np.pi))); vao = sm(-62, -56, v) * sm(-40, -46, v); borda = sm(-7, -4, f)
    return dentro * np.maximum(tr, borda) * (1 - vao)
def riscos(X, Z, cx, cz, raio, n, sem, ang=(0, 40), comp=(20, 90), larg=.5):
    r = np.random.default_rng(sem); m = np.zeros(X.shape, 'f4')
    for k in range(n):
        a = np.radians(r.normal(*ang)); x, z = cx + r.normal(0, raio[0]), cz + r.normal(0, raio[1]); L = r.uniform(*comp) / 2; u = (X - x) * np.cos(a) + (Z - z) * np.sin(a); v = -(X - x) * np.sin(a) + (Z - z) * np.cos(a) + (u / L) ** 2 * r.normal(0, 2); w = larg * r.uniform(.4, 1.6) * np.clip(1 - (u / L) ** 2, 0, 1) ** .5
        m = np.maximum(m, np.clip((w - np.abs(v)) / .25 + .3, 0, 1) * (np.abs(u) < L) * r.uniform(.4, 1))
    return m
