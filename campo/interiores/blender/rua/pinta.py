# Ferramentas de pintar chão e parede por conta: tudo é campo de altura em metros mais cor linear. Só numpy e opencv.
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); UN = os.path.normpath(AQ + '/../../../unreal') + '/'; TR = int(os.environ.get('TR', 1)); RZ = '/tmp/r/'; TMP = f'/tmp/r/t{TR}/'; SAI = UN + 'prontos/' + {1: 'rua', 2: 'rua-hotel', 3: 'rua-cantina', 4: 'rua-padaria', 5: 'rua-trinca', 6: 'rua-trapo'}[TR] + '/'; [os.makedirs(q, exist_ok=True) for q in (SAI, TMP)]
# a rua é uma só: tudo é sorteado na régua de 24 m (XG0 a XG1), e cada trecho de 8 m é uma janela dela. É isso que faz a emenda sumir
# do trecho 4 para cima a régua é outra, a seguinte de 24 m; na passagem, o 4 começa em cima da sobra que o 3 deixou (cola)
XG0, XG1 = (-17.1, 6.9) if TR < 4 else (-41.1, -17.1); X0 = 6.9 - 8 * TR; X1 = X0 + 8; LG = XG1 - XG0; JX = X0 - XG0; lx = lambda x: x - XG0
f4 = np.float32
def lin(h): c = np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4).astype(f4)
def s2l(a): return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4).astype(f4)
def l2s(a): a = np.clip(a, 0, 1); return np.where(a <= .0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - .055).astype(f4)
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mx(a, b, m): return a + (b - a) * (m[..., None] if np.ndim(a) == 3 or np.ndim(b) == 1 or np.ndim(b) == 3 else m)
class Tela:      # px por metro nos dois eixos; x cresce para a direita, y para baixo na imagem
    def __init__(s, w, h, lx, ly, jan=None): s.w, s.h, s.lx, s.ly = w, h, lx, ly; ox, oy, jw, jh = jan or (0, 0, lx, ly); s.ox, s.oy = ox, oy; s.px, s.py = w / jw, h / jh; s.x = ((np.arange(w) + .5) / s.px + ox).astype(f4); s.y = ((np.arange(h) + .5) / s.py + oy).astype(f4); s.X, s.Y = np.meshgrid(s.x, s.y)
    def ru(s, tam, sem, oit=4, k=.55, ex=1., ey=1.):      # ruído de 0 a 1, meio .5; tam em metros
        g = np.random.default_rng(sem); o = np.zeros((s.h, s.w), f4); a = 1.; t = 0.
        for i in range(oit):
            c = tam / 2 ** i; nx, ny = int(s.lx / (c * ex)) + 3, int(s.ly / (c * ey)) + 3
            if nx > s.lx * s.px * 1.2 or ny > s.ly * s.py * 1.2: nx, ny = min(nx, int(s.lx * s.px)), min(ny, int(s.ly * s.py))
            q = g.random((ny + 2, nx + 2)).astype(f4); kx, ky = (nx - 1) / (s.lx * s.px), (ny - 1) / (s.ly * s.py)
            M = np.array([[kx, 0, 1 + g.random() * .5 + s.ox * s.px * kx], [0, ky, 1 + g.random() * .5 + s.oy * s.py * ky]], f4); o += a * (cv2.warpAffine(q, M, (s.w, s.h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)); t += a; a *= k
        o /= t; return np.clip((o - .5) * (1.55 if oit > 2 else 1.1) + .5, 0, 1)
    def P(s, x, y): return int(round(x * s.px)), int(round(y * s.py))
    def desenha(s, fn, ssaa=1):      # fn(desenho, escala) em pixels da tela
        im = Image.new('L', (s.w, s.h)); fn(ImageDraw.Draw(im)); return np.asarray(im).astype(f4) / 255
    def dist(s, m):      # distância em metros até onde m é verdade
        k = 2 if s.w > 5000 else 1; q = cv2.resize((~m).astype(np.uint8), (int(s.w / k), int(s.h * s.px / s.py / k)), interpolation=cv2.INTER_NEAREST) if 1 else 0; d = cv2.distanceTransform(q, cv2.DIST_L2, 5) / (s.px / k); return cv2.resize(d, (s.w, s.h), interpolation=cv2.INTER_LINEAR)
    def cacos(s, n, sem, pts=None):      # voronoi: rótulo e distância à fresta (aprox.)
        from scipy.spatial import cKDTree
        g = np.random.default_rng(sem); p = np.stack([g.random(n) * s.lx, g.random(n) * s.ly], -1) if pts is None else pts; t = cKDTree(p); W, H = min(s.w, 2048), min(s.h, int(2048 * (s.h / s.py) / (s.w / s.px)) + 1); xx, yy = np.meshgrid((np.arange(W) + .5) / W * (s.w / s.px) + s.ox, (np.arange(H) + .5) / H * (s.h / s.py) + s.oy); q = np.stack([xx + .012 * np.sin(yy * 40), yy + .012 * np.sin(xx * 37)], -1).reshape(-1, 2); d, i = t.query(q, 2); a, b = p[i[:, 0]], p[i[:, 1]]; e = np.abs(((q - (a + b) / 2) * (b - a)).sum(1)) / np.linalg.norm(b - a, axis=1); return cv2.resize(i[:, 0].reshape(H, W).astype(f4), (s.w, s.h), interpolation=cv2.INTER_NEAREST).astype(int), cv2.resize(e.reshape(H, W).astype(f4), (s.w, s.h), interpolation=cv2.INTER_LINEAR), p
    def borra(s, a, r): a = a.astype(f4); return cv2.GaussianBlur(a, (0, 0), max(r * s.px, .3), sigmaY=max(r * s.py, .3))
    def trinca(s, p0, p1, sem, tor=.12, n=70, galho=2):      # risco tremido de p0 a p1, com galhos; devolve lista de linhas (m)
        g = np.random.default_rng(sem); t = np.linspace(0, 1, n)[:, None]; p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; no = np.array([-d[1], d[0]]); w = np.cumsum(g.normal(size=n)); w = w - np.linspace(w[0], w[-1], n); w = w / (np.abs(w).max() + 1e-6) * tor * L * .5 + g.normal(size=n) * min(.006 * L, .006); l = [p0 + (p1 - p0) * t + no * w[:, None]]
        for _ in range(galho): i = g.integers(n // 6, n - 6); a = g.uniform(.4, 1.1) * g.choice([-1, 1]); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); l += s.trinca(l[0][i], l[0][i] + R @ d * L * g.uniform(.12, .35), int(g.integers(1e6)), tor, 24, 0)
        return l
    def risca(s, linhas, larg):      # máscara suave de linhas
        im = np.zeros((s.h, s.w), np.uint8)
        for l in linhas: q = np.round(np.stack([(l[:, 0] - s.ox) * s.px, (l[:, 1] - s.oy) * s.py], -1) * 8).astype(np.int32); cv2.polylines(im, [q.reshape(-1, 1, 2)], False, 255, max(1, int(round(larg * s.px))), cv2.LINE_AA, 3)
        return im.astype(f4) / 255
    def textura(s, arq, tam, cs='l', gx=0, gy=0, giro=0, xx=None, yy=None):      # amostra uma textura que repete, com tam metros de lado
        a = np.asarray(Image.open(arq).convert('RGB' if cs != 'c' else 'L')).astype(f4) / 255; h, w = a.shape[:2]; f = max(1, int(w / (tam * s.px) + .3)); a = cv2.resize(a, (w // f, h // f), interpolation=cv2.INTER_AREA) if f > 1 else a; h, w = a.shape[:2]; x = s.X if xx is None else xx; y = s.Y if yy is None else yy
        if giro: x, y = x * np.cos(giro) - y * np.sin(giro), x * np.sin(giro) + y * np.cos(giro)
        o = np.zeros((s.h, s.w) + a.shape[2:], f4)
        for i in range(0, s.h, 1024): o[i:i + 1024] = cv2.remap(a, (((x[i:i + 1024] / tam + gx) % 1) * w).astype(f4), (((y[i:i + 1024] / tam + gy) % 1) * h).astype(f4), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        return s2l(o) if cs == 's' else o
    def normal(s, H, forca=1.):
        H = H.astype(f4); gx = cv2.Sobel(H, cv2.CV_32F, 1, 0, ksize=3) / 8 * s.px * forca; gy = cv2.Sobel(H, cv2.CV_32F, 0, 1, ksize=3) / 8 * s.py * forca; n = 1 / np.sqrt(gx * gx + gy * gy + 1); return np.stack([-gx * n, gy * n, n], -1)
def letreiro(txt, fonte, tam, w, h, xy=None, ang=0):
    im = Image.new('L', (w, h)); d = ImageDraw.Draw(im); f = ImageFont.truetype(fonte, tam); d.text(xy or (w / 2, h / 2), txt, font=f, fill=255, anchor='mm'); return im.rotate(ang, Image.BICUBIC) if ang else im
def salva(a, nome, tam=None, q=90): im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)); im = im if tam is None or im.size == tuple(tam) else im.resize(tam, Image.LANCZOS); im.save(TMP + nome, quality=q); return im
def salva_n(n, nome, tam=None, q=92): n = n if tam is None or (n.shape[1], n.shape[0]) == tuple(tam) else cv2.resize(n, tam, interpolation=cv2.INTER_AREA); n = n / (np.linalg.norm(n, axis=-1, keepdims=True) + 1e-6); salva(n * .5 + .5, nome, None, q)
B = dict(np.load(AQ + '/base.npz')); _i = (B['S'][1] - B['S'][0]).mean() / (B['Yc'][1] - B['Yc'][0])
if TR > 2:      # a ladeira acima da Cantina
    B2 = np.load(AQ + '/base_sobe.npz'); k = B2['X'] < B['X'][0] - .05; B.update(X=np.concatenate([B2['X'][k], B['X']]), R=np.concatenate([B2['R'][:, k], B['R']], 1), S=np.concatenate([B2['S'][:, k], B['S']], 1))
from scipy.interpolate import RegularGridInterpolator as RG
_r = RG((-B['Yr'], B['X']), B['R'], bounds_error=False, fill_value=None)
from scipy.ndimage import gaussian_filter1d as g1
_c = B['S'].mean(0); _c = np.convolve(np.pad(_c, 4, 'reflect', reflect_type='odd'), np.ones(9) / 9, 'valid')
def z_rua(x, y): return _r(np.stack(np.broadcast_arrays(-np.asarray(y, float), x), -1))
def z_calc(x, y): return np.interp(x, B['X'], _c) + (np.asarray(y) - B['Yc'].mean()) * _i

def cola(nome, G, chaves, wpx, sobra):      # trecho 3 guarda a sobra da esquerda; o 4 nasce dela e vira ele mesmo em 'sobra' metros
    n = int(round(sobra * wpx)); f = f'/tmp/r/t3/cola_{nome}.npz'
    if TR == 3: np.savez(f, **{k: G[k][:, :n].astype(np.float16 if k not in ('Hh', 'Hs') else f4) for k in chaves})
    if TR == 4:
        q = np.load(f); W_ = G[chaves[0]].shape[1]; s = slice(W_ - 2 * n, W_ - n); m = ss(.05, .95, (np.arange(n) + .5) / n)[None].astype(f4)
        for k in chaves: a = G[k]; b = q[k].astype(f4); w = m[..., None] if a.ndim == 3 else m; a[:, s] = a[:, s] * (1 - w) + b * w; a[:, W_ - n:] = b[:, -1:]; G[k] = a
def limpa(G, fica):      # solta da memória o que não vai mais ser usado
    for k in [k for k, v in G.items() if isinstance(v, np.ndarray) and v.size > 1e6 and k not in fica.split()]: del G[k]
