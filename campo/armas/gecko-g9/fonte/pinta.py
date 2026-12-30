"""Pinta a Gattolocco V9 texel a texel: cada ponto da UV sabe onde está na peça, então o gasto nasce da forma e do uso, não de mancha solta.
uso: python3 pinta.py [tamanho] [skin ...]   grava T_v9_<skin>_{cor,normal,orm} e T_v9_pecas_*"""
import os, sys, numpy as np
from numba import njit, prange
from scipy.ndimage import gaussian_filter, laplace, distance_transform_edt
from PIL import Image
import v9 as f, arte
TMP = os.environ.get('G9_TMP', '/tmp/g9'); SAI = os.environ.get('G9_SAI', TMP)
@njit(parallel=True, fastmath=True)
def raster(S, uv, tri, dado):
    n = dado.shape[1]; o = np.zeros((S, S, n), np.float32); m = np.zeros((S, S), np.uint8)
    for faixa in prange(64):
        y0f, y1f = faixa * S // 64, (faixa + 1) * S // 64
        for k in range(len(tri)):
            a, b, c = tri[k]; ax, ay = uv[a, 0] * S - .5, uv[a, 1] * S - .5; bx, by = uv[b, 0] * S - .5, uv[b, 1] * S - .5; cx, cy = uv[c, 0] * S - .5, uv[c, 1] * S - .5
            D = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(D) < 1e-9: continue
            for y in range(max(y0f, int(min(ay, by, cy))), min(y1f, int(max(ay, by, cy)) + 2)):
                for x in range(max(0, int(min(ax, bx, cx))), min(S, int(max(ax, bx, cx)) + 2)):
                    u = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / D; v = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / D; w = 1 - u - v
                    if u > -.001 and v > -.001 and w > -.001:
                        m[y, x] = 1
                        for q in range(n): o[y, x, q] = u * dado[a, q] + v * dado[b, q] + w * dado[c, q]
    return o, m
@njit(parallel=True, fastmath=True)
def tri3(F, ox, oy, oz, h, P, fora):
    o = np.empty(len(P), np.float32); A, B, C = F.shape
    for i in prange(len(P)):
        x, y, z = (P[i, 0] - ox) / h, (P[i, 1] - oy) / h, (P[i, 2] - oz) / h
        if x < 0 or y < 0 or z < 0 or x >= A - 1 or y >= B - 1 or z >= C - 1: o[i] = fora; continue
        a, b, c = int(x), int(y), int(z); x -= a; y -= b; z -= c
        o[i] = (1-x)*((1-y)*((1-z)*F[a,b,c]+z*F[a,b,c+1])+y*((1-z)*F[a,b+1,c]+z*F[a,b+1,c+1]))+x*((1-y)*((1-z)*F[a+1,b,c]+z*F[a+1,b,c+1])+y*((1-z)*F[a+1,b+1,c]+z*F[a+1,b+1,c+1]))
    return o
@njit(fastmath=True)
def _h(a, b, c, s): 
    n = (a * 374761393 + b * 668265263 + c * 1274126177 + s * 144665) & 0xffffffff; n = ((n ^ (n >> 13)) * 1103515245) & 0xffffffff; n = ((n ^ (n >> 16)) * 60493) & 0xffffffff; return ((n ^ (n >> 15)) & 0xffff) / 65535.
@njit(parallel=True, fastmath=True)
def ruido(P, ex, ey, ez, oit, s): # ruído em mm, -1 a 1, por eixo
    o = np.empty(len(P), np.float32)
    for i in prange(len(P)):
        t = 0.; amp = 1.; tot = 0.; fx, fy, fz = 1/ex, 1/ey, 1/ez
        for q in range(oit):
            x, y, z = P[i,0]*fx+q*17.3, P[i,1]*fy+q*9.1, P[i,2]*fz+q*5.7; a, b, c = int(np.floor(x)), int(np.floor(y)), int(np.floor(z)); x -= a; y -= b; z -= c; x = x*x*(3-2*x); y = y*y*(3-2*y); z = z*z*(3-2*z)
            v = (1-x)*((1-y)*((1-z)*_h(a,b,c,s)+z*_h(a,b,c+1,s))+y*((1-z)*_h(a,b+1,c,s)+z*_h(a,b+1,c+1,s)))+x*((1-y)*((1-z)*_h(a+1,b,c,s)+z*_h(a+1,b,c+1,s))+y*((1-z)*_h(a+1,b+1,c,s)+z*_h(a+1,b+1,c+1,s)))
            t += amp * (2*v-1); tot += amp; amp *= .55; fx *= 2.03; fy *= 2.03; fz *= 2.03
        o[i] = t / tot * 1.6
    return o
@njit(parallel=True, fastmath=True)
def pingo(P, passo, s): # bolinhas soltas em 3D, 0 a 1, cada uma com altura e tamanho seus: jateado e grão de molde. Ruído liso vira verme; isto vira ponto
    o = np.empty(len(P), np.float32)
    for i in prange(len(P)):
        x, y, z = P[i,0]/passo, P[i,1]/passo, P[i,2]/passo; a, b, c = int(np.floor(x)), int(np.floor(y)), int(np.floor(z)); m = 0.
        for p in range(a-1, a+2):
            for q in range(b-1, b+2):
                for r in range(c-1, c+2):
                    dx = x-p-.15-.7*_h(p,q,r,s); dy = y-q-.15-.7*_h(p,q,r,s+1); dz = z-r-.15-.7*_h(p,q,r,s+2); h = _h(p,q,r,s+3); R = .45+.45*h; d = 1-(dx*dx+dy*dy+dz*dz)/(R*R)
                    if d > 0: m = max(m, d*d*(.25+.75*_h(p,q,r,s+4)))
        o[i] = m
    return o
sv = f.suave
def mist(a, b, m): return a + (b - a) * (m[:, None] if np.ndim(a) > 1 or np.ndim(b) > 1 or (np.ndim(b) == 1 and len(b) == 3) else m)
def amostra(img, u, v): # bilinear, 0 fora
    H, W = img.shape[:2]; x, y = u * W - .5, v * H - .5; x0, y0 = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32); fx, fy = (x - x0), (y - y0)
    def g(a, b): d = (a >= 0) & (a < W) & (b >= 0) & (b < H); r = img[np.clip(b, 0, H-1), np.clip(a, 0, W-1)]; return r * (d if img.ndim == 2 else d[:, None])
    if img.ndim == 3: fx, fy = fx[:, None], fy[:, None]
    return ((g(x0, y0)*(1-fx)+g(x0+1, y0)*fx)*(1-fy)+(g(x0, y0+1)*(1-fx)+g(x0+1, y0+1)*fx)*fy).astype(np.float32)
def nit(im): return np.asarray(im, np.float32) / 255
def lin(c): c = np.asarray(c, np.float32); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def srgb(c): c = np.clip(c, 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)

def riscos(S=2048, n=2600, seed=3, L=(20, 260)): # folha de riscos finos, ladrilho de 60 mm
    from PIL import ImageDraw; import random, math; r = random.Random(seed); im = Image.new('L', (S, S)); d = ImageDraw.Draw(im)
    for i in range(n):
        x, y = r.uniform(0, S), r.uniform(0, S); a = r.gauss(0, .5) if r.random() < .6 else r.uniform(0, 3.14); l = r.uniform(*L) * (3 if r.random() < .04 else 1); b = r.gauss(0, .12); p = [(x + math.cos(a + b*k/6) * l*k/6, y + math.sin(a + b*k/6) * l*k/6) for k in range(7)]; w = r.choice((1, 1, 1, 2)); v = r.randint(60, 255)
        for ox in (0, -S, S): d.line([(q[0] + ox, q[1]) for q in p], fill=v, width=w)
    return nit(im)
_RASPA = {}
def raspa(P, N, nome, D, sem): # ralado de verdade: feixe de 6 a 18 fios claros, rasos, quase paralelos, que nascem e somem. Devolve 0 a 1
    k = (nome, round(D, 2), sem); e = 15; x0, z0, w, h = (-82, 16, 182, 24) if nome == 'ferrolho' else (-92, -5, 192, 56)
    if k not in _RASPA:
        o = []
        for lado in (1, -1):
            g = np.random.default_rng(sem + 17 * (lado + 2) + len(nome)); im = np.zeros((h * e, w * e), np.float32); n = int(np.interp(D, [0, .15, .42, .86, 1.07], [0, 2, 9, 26, 48]))
            for i in range(n):
                cx = g.uniform(-60, 92) if nome == 'ferrolho' else g.uniform(-20, 92); cz = g.uniform(-4, 12.5) if nome == 'ferrolho' else g.uniform(-26, -7); a = g.normal(0, .09) if g.random() < .75 else g.uniform(-1.3, 1.3); L = g.uniform(3, 16) * (1 if g.random() < .8 else 1.8); forca = g.uniform(.25, .85); nf = int(g.integers(4, 18)); lar = g.uniform(.15, 1.3); cv = g.normal(0, .02)
                for f_ in range(nf):
                    l = L * g.uniform(.25, 1); m = g.normal(0, .25) * L; d = g.normal(0, lar); s = np.linspace(-l / 2, l / 2, max(int(l * e), 4)); xx = cx + (s + m) * np.cos(a) - (d + cv * s * s / 4) * np.sin(a); zz = cz + (s + m) * np.sin(a) + (d + cv * s * s / 4) * np.cos(a); v = forca * g.uniform(.3, 1) * np.sin(np.pi * (s / l + .5)) ** .6
                    px, py = (xx - x0) * e, (z0 - zz) * e; ix, iy = px.astype(int), py.astype(int); ok = (ix > 0) & (ix < w * e - 1) & (iy > 0) & (iy < h * e - 2); fy = py - iy; np.maximum.at(im, (iy[ok], ix[ok]), (v * (1 - fy * .6))[ok].astype(np.float32)); np.maximum.at(im, (iy[ok] + 1, ix[ok]), (v * (.4 + fy * .6))[ok].astype(np.float32))
            o.append(im)
        _RASPA[k] = o
    o = np.zeros(len(P), np.float32)
    for im, lado in zip(_RASPA[k], (1, -1)): m = N[:, 1] * lado > .8; o[m] = amostra(im, (P[m, 0] - x0) / w, (z0 - P[m, 2]) / h)
    return o
RIS = riscos(n=700, L=(15, 120)); IMG = {}
def img(k):
    if k not in IMG: 
        g = lambda im, s: gaussian_filter(nit(im), s)
        IMG[k] = dict(letra=lambda: g(arte.letreiro(), 4.2), letra_d=lambda: g(arte.letreiro_dir(), 3.2), lag=lambda: g(arte.gato(900, 1.05), 2.5), pata=lambda: g(arte.pata(700), 3), placa=lambda: g(arte.placa(), 3), provas=lambda: g(arte.provas(), 3), dig=lambda: arte.digital(), dig2=lambda: arte.digital(seed=5)[:, ::-1].copy())[k]()
    return IMG[k]
FIA = None
def tripl(im, P, N, mm): # folha ladrilhada na face que o texel olha
    H, W = im.shape; a = np.abs(N); e = np.argmax(a, 1); u = np.where(e == 0, P[:, 1], P[:, 0]); v = np.where(e == 2, P[:, 1], P[:, 2]); return im[(v / mm * H).astype(np.int64) % H, (u / mm * W).astype(np.int64) % W]
def decal(k, P, N, lado, x0, z0, w, h, ang=0): # desenho no lado: canto de cima perto da boca (esq.) ou da culatra (dir.)
    im = img(k) if isinstance(k, str) else k; c, s = np.cos(ang), np.sin(ang); dx = (x0 - P[:, 0]) if lado > 0 else (P[:, 0] - x0); dz = z0 - P[:, 2]; u, v = (dx * c + dz * s) / w, (dz * c - dx * s) / h
    r = np.zeros((len(P),) + im.shape[2:], np.float32); m = (N[:, 1] * lado > .55) & (u > -.05) & (u < 1.05) & (v > -.05) & (v < 1.05)
    if m.any(): r[m] = amostra(im, u[m], v[m])
    return r
class Pecas: pass
def onde(P, *l): # lugares de mão: (lado ou 0, x, z, raio x, raio z, força)
    o = np.zeros(len(P), np.float32)
    for s, x, z, a, b, k in l: o = np.maximum(o, k * np.exp(-((P[:, 0] - x) / a) ** 2 - ((P[:, 2] - z) / b) ** 2) * (1 if s == 0 else sv(P[:, 1] * s, 1, 5)))
    return o
def traco(P, lado, pts, w): # risco com causa, em mm, no plano do lado
    d = np.full(len(P), 99., np.float32)
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        ex, ez = bx - ax, bz - az; t = np.clip(((P[:, 0] - ax) * ex + (P[:, 2] - az) * ez) / (ex * ex + ez * ez), 0, 1); d = np.minimum(d, np.hypot(P[:, 0] - ax - t * ex, P[:, 2] - az - t * ez))
    return sv(w - d, -.07, .06) * (P[:, 1] * lado > 6)
def fiapos(S=2048, n=26, seed=8):
    from PIL import ImageDraw; import random, math; r = random.Random(seed); im = Image.new('L', (S, S)); d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y, a = r.uniform(0, S), r.uniform(0, S), r.uniform(0, 6.3); q = [(x, y)]
        for k in range(r.randint(10, 34)): x += 3.6 * math.cos(a); y += 3.6 * math.sin(a); a += r.gauss(0, .3); q.append((x, y))
        d.line(q, fill=r.randint(110, 230), width=1)
    for _ in range(260): x, y, k = r.uniform(0, S), r.uniform(0, S), r.choice((.6, .8, 1.3)); d.ellipse([x - k, y - k, x + k, y + k], fill=r.randint(60, 170))
    return nit(im)
def prepara(g, S):
    """atlas: posição na superfície de verdade, normal, tangente, curvatura e sombra de contato, por parte"""
    import malha; partes = list(malha.GRUPO[g]); U = {}; T = {n: np.load(f'{TMP}/{n}.npz') for n in partes}; o = []; grades = {}
    for n in partes: grades[n] = f.grade(n, False)
    for n in partes:
        d = T[n]; D = np.concatenate([d['pos'], d['nor'], d['tan'], d['sig'][:, None]], 1).astype(np.float32); R, m = raster(S, d['uv'].astype(np.float32), d['tri'], D); ii = np.flatnonzero(m); R = R.reshape(-1, 10)[ii]; q = Pecas(); q.nome, q.idx = n, ii
        P = R[:, :3].copy(); nr = lambda v: v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9); q.NL = nr(R[:, 3:6]); q.T = nr(R[:, 6:9] - q.NL * (R[:, 6:9] * q.NL).sum(1, keepdims=True)); q.B = np.cross(q.NL, q.T) * np.sign(R[:, 9:10])
        F, og, h = grades[n]; Fd, *_ = f.grade(n, True); 
        def grad(F, P, e=None): e = e or h * .9; v = [tri3(F, *og, h, P + s * np.eye(3, dtype=np.float32)[a] * e, 0.) for a in range(3) for s in (1, -1)]; return nr(np.stack([v[0]-v[1], v[2]-v[3], v[4]-v[5]], 1))
        for _ in range(3): P -= np.clip(tri3(F, *og, h, P, 0.), -.4, .4)[:, None] * grad(F, P)
        q.P, q.N0, q.NG = P, grad(F, P), None
        Pd = P.copy()
        for _ in range(2): Pd -= np.clip(tri3(Fd, *og, h, Pd, 0.), -.5, .5)[:, None] * q.N0
        q.N1 = grad(Fd, Pd, h * .8); q.alt = tri3(Fd, *og, h, P, 0.) * -1            # quanto a escama sobe
        c1 = laplace(gaussian_filter(F, .45 / h)) / h / h; q.q1 = tri3(c1.astype(np.float32), *og, h, P - q.N0 * .15, 0.)
        c2 = laplace(gaussian_filter(Fd, .8 / h)) / h / h; q.q2 = tri3(c2.astype(np.float32), *og, h, P - q.N0 * .1, 0.)
        ao = np.zeros(len(P), np.float32)
        for s, w in ((.7, .25), (1.6, .3), (3.6, .28), (8., .22)):
            Q = P + q.N0 * s; dm = np.full(len(P), s, np.float32)
            for k, (G, a, hh) in grades.items():
                if k in ('estojo', 'latao', 'ponta') and k != n: continue
                dm = np.minimum(dm, tri3(G if k != n else Fd, *a, hh, Q, 99.))
            ao += w * np.clip(1 - dm / s, 0, 1)
        q.ao = np.clip(1 - ao, 0, 1); viz = np.full(len(P), 9., np.float32)      # viz: mm até a peça vizinha; é dali que nasce a fresta escura
        for k, (G, a, hh) in grades.items():
            if k != n and k not in ('estojo', 'latao', 'ponta') and not (n in SOBE and k in SOBE) and {n, k} != {'corpo', 'pinos'}: va = tri3(G, *a, hh, P, 9.); va = np.where(tri3(G, *a, hh, P + q.N0 * .3, 9.) - va > .18, 9., va); viz = np.minimum(viz, va)      # vizinho atrás da parede não conta
        q.viz = viz; o.append(q)
    return o
ACO, LATAO, COBRE = np.array([.50, .49, .47], np.float32), np.array([.80, .56, .22], np.float32), np.array([.72, .36, .22], np.float32)
FERRUGEM, PO, AREIA = np.array([.115, .047, .021], np.float32), np.array([.150, .132, .108], np.float32), np.array([.235, .180, .115], np.float32)
SOBE = {'ferrolho', 'mira_tras', 'mira_frente'}; PINOS = ((7.4, -15.6, 2.0), (3.6, -8.6, 1.25), (-62.6, -34.6, 1.7))
METAL = {'ferrolho', 'cano', 'haste', 'retem', 'desmonte', 'pinos', 'mira_tras', 'mira_frente'}; CARR = {'carregador'}
ESTADOS = dict(nova_na_caixa=0., seminova=.18, usada=.42, bem_usada=.86, velharia=1.07)
lim = lambda x: np.clip(x, 0, 1)
smin4 = lambda a, b: np.minimum(a, b)
LASER = os.environ.get('LASER', '1') == '1'   # na página o laser é desenhado na hora (pagina/app.js), sai daqui
def pinta(q, skin, D, sem):
    """D: desgaste de 0 a 1 (o estado). sem: semente do exemplar, muda risco, lasca e queda de lugar. Devolve também as três máscaras de limiar."""
    P, N, n = q.P, q.N0, q.nome; X, Y, Z = P.T; ya = np.abs(Y); M = len(P); z = np.zeros(M, np.float32); um = z + 1; u, v = f.eixo(X, Z); S0 = P + np.float32(sem % 997) * np.array([1.31, .77, 2.03], np.float32)
    g1, g2, g3 = ruido(S0, 9, 9, 9, 4, 1), ruido(S0, 1.7, 1.7, 1.7, 3, 2), ruido(S0, 28, 28, 28, 3, 7); fino = ruido(P, .34, .34, .34, 2, 4); ris = tripl(RIS, S0, N, 60); ris2 = tripl(RIS, S0[:, [2, 1, 0]] * 1.7 + 11, N[:, [2, 1, 0]], 60)
    quina, vinco = np.clip(q.q1, 0, 2), np.clip(-q.q2, 0, 2); alt = []
    global FIA
    if FIA is None: FIA = fiapos()
    fia = tripl(FIA, S0, N, 60); usado, bem, vet = sv(D, .15, .45), sv(D, .45, .78), sv(D, .78, 1.); novo = 1 - sv(D, 0, .18); gav = sv(D, .05, .18)
    sapata = (Z + 102.7 + (X + 60) * .081 < -.35) if n in CARR else np.zeros(M, bool); metal = n in METAL or n in CARR; poli = n in ('corpo', 'gatilho', 'botao')
    # onde a mão e o coldre passam; nada fora daqui clareia antes de Bem Usada
    mao = lim(onde(P, (0, -78, -16, 9, 5, 1.), (0, -67, -31, 6, 11, .9), (1, -40, -31, 18, 7, .9), (-1, 0, -16, 24, 4.5, .75), (-1, -60, -70, 15, 25, .85), (0, -26, -74, 7, 22, .9), (1, -33, -74, 8, 20, .75), (1, -21.6, -41, 7, 7, .7), (0, 10, -52, 9, 5, .4)) * (.78 + .45 * g1)) * (.55 * usado + .45 * bem)
    pux = onde(P, (1, -59, 4, 17, 9, 1.), (-1, -59, 4, 17, 9, .85)) if n == 'ferrolho' else z
    col = z
    if n == 'ferrolho': col = lim(sv(X, 84, 96) * (.55 + .45 * (Y < 0)) + onde(P, (-1, 62, -4, 34, 3, .8), (-1, 60, 12, 30, 3, .75), (1, 78, -4, 14, 3, .5), (0, -78, 12, 3, 4, .6), (-1, -9, 6, 3, 5, .7)) + .3 * pux)
    if n in ('mira_tras', 'mira_frente'): col = um * .45
    if n in ('retem', 'desmonte'): col = um * .22
    if n == 'corpo': col = lim(onde(P, (0, 90, -20, 6, 8, .8), (0, 44, -50, 7, 9, .7), (0, -34, -102, 5, 4, .8), (0, -90, -98, 6, 6, .9)) + .5 * mao)
    # limiar: em que desgaste cada texel perde o acabamento (0 cedo, 1 nunca)
    limiar = np.clip(1.40 - quina * (.20 + .60 * col) - .34 * col * sv(quina, .02, .5) - (.10 * g2 + .05 * fino) * sv(quina, 0, .3) - .14 * g1, .16, 2.); nu = lim((D * 1.06 - limiar) * 2.4 + .35) * (D > .1)
    lustra = lim(col * .8 + pux * .6 + .25 * quina * bem) * (.6 * usado + .4 * bem) * lim(.75 + .4 * g1)
    nr = [0, 2, 9, 26, 60][int(np.searchsorted([.1, .3, .6, .9], D))]; rng = np.random.default_rng(sem + sum(map(ord, n))); tr = z.copy(); lista = []
    if n in ('ferrolho', 'corpo'):
        cx, hx, cz, hz = {'ferrolho': (8, 82, 4, 8), 'corpo': (20, 62, -14, 7)}[n]
        for k in range(nr): # risco tem direção: coldre corre com o cano; bancada é qualquer uma
            L = rng.uniform(4, 15) * (1.5 if k < 2 else 1); a = rng.normal(0, .10) if rng.random() < .7 else rng.uniform(-1.2, 1.2); x0, z0 = cx + rng.uniform(-hx, hx), cz + rng.uniform(-hz, hz); lista.append((rng.choice((-1, 1)), [(x0, z0), (x0 + L * np.cos(a), z0 + L * np.sin(a) + rng.normal(0, .3))], rng.uniform(.045, .065) + (.05 if D > .6 and k % 6 == 0 else 0), rng.uniform(.4, 1.)))
    fr = lambda Q: np.maximum.reduce([z] + [traco(Q, l, p_, w) * k for l, p_, w, k in lista]) if lista else z
    tr = fr(P) * lim(.7 + .5 * g2) * (.25 + .75 * bem); ral = raspa(P, N, n, D, sem) if n in ('ferrolho', 'corpo') and D > .1 else z
    beira = sv(quina, .22, .85) * usado * (.30 + .70 * lim(col * 1.3)) * lim(.62 + .55 * g2 + .35 * g1)      # a quina que roça no coldre e na mão perde o banho primeiro
    # quedas: Bem Usada tem três, Velharia nove; amassa e rasga o acabamento
    qd = []
    if D > .6:
        base = [(-78.6, 12.5, 13), (97, -12, -4.5), (-78, -9, 14), (96, 12, 13), (40, -12.7, 13), (-88, 11, -101), (45, 4.5, -53), (-34, -14, -103), (10, 12.7, 14)]
        for k in range(3 if D < .9 else 9): x0, y0, z0 = base[(k + sem) % len(base)]; qd.append((x0 + rng.normal(0, 3), y0, z0 + rng.normal(0, 1), rng.uniform(1.3, 2.6)))
    def queda(Q): 
        o = z
        for x0, y0, z0, r0 in qd: d = np.sqrt((Q[:, 0] - x0) ** 2 + (Q[:, 1] - y0) ** 2 + (Q[:, 2] - z0) ** 2) + 1.1 * ruido(Q, .9, .9, .9, 3, 77); o = np.maximum(o, sv(1 - d / r0, 0, .5))
        return o
    qm = queda(P) if qd else z
    junta = np.exp(-np.abs(Z + 5.4) / 1.0) * (n in ('ferrolho', 'corpo')) * sv(ya, 9, 11); oleo = lim(junta * (.7 + .6 * g1)) * (.55 + .45 * novo); dg = lim(sum(decal(k, P, N, l, x, zz, 15, 19, a) for k, l, x, zz, a in (('dig', 1, 12, 14, .5), ('dig2', 1, -20, 13, .25), ('dig2', -1, 34, 13.5, .6), ('dig', -1, -36, 13, -.4)))) * (.25 + .75 * usado) * gav * (.4 if skin == 'cromo_baile' else 1) if n == 'ferrolho' else z
    grav = z
    if n == 'ferrolho' and LASER: 
        G = lambda Q: decal('letra', Q, N, 1, 90.4, 8.4, 66, 8) + decal('letra_d', Q, N, -1, 35, 7.0, 42, 5); grav = lim(G(P)); alt.append(lambda Q: -.16 * G(Q))
    if n == 'corpo':
        def LG(Q):
            uu, vv = f.eixo(Q[:, 0], Q[:, 2]); s = np.sign(Q[:, 1]); m = (np.hypot(uu + 8.6, vv + 15.5) < 6.6) & (np.abs(N[:, 1]) > .5); r = np.zeros(M, np.float32); r[m] = amostra(img('lag'), (.5 + -(uu + 8.6) * s / 12.4)[m], (.5 - (vv + 15.5) / 12.4)[m]); return r
        grav = LG(P); alt.append(lambda Q: .26 * LG(Q))
    if n == 'carregador':
        def PT(Q): r = np.zeros(M, np.float32); m = (N[:, 2] < -.7) & (np.hypot(Q[:, 0] + 62, Q[:, 1]) < 6.4); r[m] = amostra(img('pata'), (.5 + Q[:, 1] / 9.6)[m], (.5 - (Q[:, 0] + 62) / 9.6)[m]); return r
        alt.append(lambda Q: -.32 * PT(Q))
    MIUDO = 1. if LASER else .30      # na página o grão miúdo também é desenhado na hora: aqui fica só o que se lê de longe
    grao = lambda Q: pingo(Q, .47, 61) * 1.5 + .22 * ruido(Q, .24, .24, .24, 1, 62) - .5      # polímero: ponto de molde de uns 0,4 mm, solto, cada um com a sua altura
    gp = grao(P); fais = lim(gp * 1.7 - .38); jato = pingo(P, .25, 5) * 2.4 - .8      # aço: jateado de 0,2 mm
    gp = grao(P); jato = ruido(P, .24, .24, .24, 2, 5); poro_ = lim(ruido(P, .30, .30, .30, 1, 6) * 1.6 - .75); fais = lim(gp * 2.2 - .95)      # jateado do aço e o poro que fica no banho
    cor = np.zeros((M, 3), np.float32); r = z + .5; met = z.copy(); usa_liso = z.copy()
    crom = skin == 'cromo_baile' and n not in ('estojo', 'latao', 'ponta', 'fita')
    if metal: # ---- aço oxidado fosco (ou cromo)
        if not crom: 
            claro = {'retem': (.34, .33, .325), 'pinos': (.46, .45, .44), 'desmonte': (.030, .030, .032), 'mira_tras': (.026, .026, .027), 'mira_frente': (.026, .026, .027)}.get(n, (.182, .177, .180)); fosco = 1. if n in ('ferrolho', 'carregador') else .35
            c = np.array(claro, np.float32) * (1 + .012 * g3 + fosco * (.10 * jato))[:, None]; r = (.36 if n in ('retem', 'pinos') else .43) + .012 * g1 - .05 * jato * fosco
        else: c = np.array([.79, .80, .82], np.float32) * np.ones((M, 1), np.float32); r = .06 + .02 * g1 * usado + .015 * fino + .10 * lim(ris * 1.4 - .4) * (.2 + .8 * usado) + .05 * lim(g3) * usado
        c = mist(c, c * 1.35 if not crom else c * .93, lustra * .45); r = r - (.11 * lustra if not crom else 0) + (.05 if not crom else .15) * dg
        roc = lim(col * 1.3 - .5 + .5 * ruido(S0, 30, 1.1, 1.1, 3, 71)) * usado * (n == 'ferrolho'); c = mist(c, ACO * .55, roc * .30 * (not crom)); r = r - .05 * roc * (not crom) + .10 * roc * crom
        sob = np.array([.52, .44, .33], np.float32) if crom else ACO * .78
        cam = np.maximum.reduce([nu, lim(tr * (.35 + .45 * D)), qm * .9]); c = mist(mist(c, sob * .40, lim(cam * 2.2)), sob * (.86 + .14 * g2 + .05 * fino)[:, None], cam ** 1.7); r = r * (1 - cam) + (.31 + .06 * g2) * cam
        c = mist(c, ACO * .80, lim(beira * .85) * (not crom)); c = mist(c, ACO * .88, lim(ral * .95) * (not crom)); r = r - (.10 * beira + .05 * ral) * (not crom); halo = lim(sv(D * 1.06 - limiar, -.42, .05) - cam * .7); fer = lim((halo * .75 + vinco * .55 + .45 * g1 + .30 * g2 + (.30 * fino + .34 * ruido(S0, .55, .55, .55, 2, 91)) * sv(halo + .5 * g1, .0, .5) - .53) * 1.9) * vet * (1 - .7 * lim(pux * .8 + lustra)) * (.7 if crom else 1); c = mist(c, mist(np.array([.026, .017, .013], np.float32) * np.ones((M, 1), np.float32), FERRUGEM * .80, lim(fer * 1.5 - .35 + .35 * g2)), lim(fer * 1.25)); r = r + .42 * fer
        c *= (1 - .3 * oleo * (1 - cam))[:, None]; r = r - .13 * oleo * (not crom)
        if n == 'ferrolho':
            fum = onde(P, (-1, 21, 10, 5, 6, .8), (0, 97, 3, 3, 9, .5)) * (.5 + .5 * g1) * gav; c *= (1 - .45 * lim(fum))[:, None]; r += .12 * lim(fum); c = mist(c, LATAO * .6, lim(onde(P, (-1, -10.6, 9, 1.5, 4, 1.)) * (.6 + g2) - .35) * .5 * usado)
            c = mist(c, (np.array([.009, .0085, .0085], np.float32) if not crom else np.array([.10, .095, .09], np.float32)), grav * .92); r = r * (1 - grav) + .62 * grav; c = mist(c, PO * .55, grav * usado * lim(.35 + .8 * g2) * .55)      # sulco: fundo escuro e fosco, a luz fica na borda
        po = lim(vinco * .8 - .3 + .4 * g1) * (1 - oleo) * (.55 * gav + .25 * bem) + fia * .30 * gav; c = mist(c, PO * .9, lim(po)); r = r * (1 - lim(po)) + .85 * lim(po); met = (1 - lim(po)) * (1 - .9 * fer) * (1 - .5 * grav); cor = c
        alt.append(lambda Q: .0060 * MIUDO * pingo(Q, .25, 5) * (not crom and n in ('ferrolho', 'carregador')) - .004 * tripl(RIS, Q + S0 - P, N, 60) * usado - (.012 + .038 * bem) * fr(Q) - .32 * (queda(Q) if qd else 0) + .02 * ruido(Q, .6, .6, .6, 2, 78) * fer - .02 * nu)
        if n == 'cano': # aço claro, escovado no sentido do vaivém; em volta da câmara a cor de quem esquentou
            b = sv(-X, -27, -25.5); esco = ruido(P, 9., .13, .13, 2, 9); fio_ = lim(ruido(P, 16, .30, .30, 2, 19) * 2.2 - 1.0); esc = lim(.35 + .5 * g1 + .3 * ruido(P, 14, 1.2, 1.2, 3, 9)) * (.10 + .90 * usado)
            cor = mist(ACO * .82 * np.ones((M, 1), np.float32), np.array([.262, .254, .246], np.float32), b * (1 - .5 * nu)) * (1 + .13 * esco + .55 * fio_ * b * (.35 + .65 * usado))[:, None]; cor = mist(cor, np.array([.06, .057, .054], np.float32), lim(b * esc * .40 + sv(4.7 - np.hypot(Y, Z - f.ALMA), 0, .4))); r = .27 + .05 * esco + .06 * ris * usado + .06 * b - .08 * fio_ * b + .14 * b * esc; fu = sv(X, 97, 100.4) * (.6 + .4 * g1) * gav; cor *= (1 - .6 * lim(fu))[:, None]; r += .2 * lim(fu); PV = lambda Q: decal('provas', Q, N, -1, -5.5, 11.2, 13, 3); pv = lim(PV(P)) * LASER; cor = mist(cor, np.array([.03, .028, .026], np.float32), pv * .9); r += .25 * pv; met = um; alt[-1] = lambda Q: .0035 * ruido(Q, 9., .13, .13, 2, 9) - .005 * tripl(RIS, Q, N, 60) * usado - .09 * LASER * PV(Q)
        if n == 'haste': cor = mist(cor, ACO * .75, um * .75); r = .30 + .08 * g2
    if poli or sapata.any(): # ---- polímero fosco, granulado; o dedo apaga o grão e lustra
        s = sapata if n in CARR else np.ones(M, bool); troca = vet > .5 and n in CARR and skin != 'cromo_baile'
        c = (AREIA if troca else np.array([.0112, .0111, .0112], np.float32)) * (1 + .05 * g3 + .03 * g1 + (.25 * gp + 2.4 * fais) * (n in ('corpo', 'carregador')))[:, None]; rr = .58 + .02 * g1 - .27 * fais * (n in ('corpo', 'carregador')); fundo = z; pal = z
        if n == 'corpo': pal = sv(q.alt, .08, .24) * (np.abs(q.alt) > .02) * lim(.12 * usado + mao * 1.05 + .25 * g1 * usado); fundo = sv(-q.alt, .10, .25); costura = lambda Q: np.exp(-(Q[:, 1] / .10) ** 2) * (np.abs(N[:, 1]) < .5) * (Q[:, 2] < -26); alt.append(lambda Q: .035 * costura(Q) * (1 - .8 * mao))
        borra = np.clip(ruido(S0, 3.5, 3.5, 3.5, 3, 63), -1, 1); rr = rr - (.31 + .10 * borra) * mao - .10 * pal - .22 * oleo * .6; c = mist(c, c * .74, mao * .45)
        ras = lim(np.maximum.reduce([nu * .75, tr * (.3 + .6 * D), qm])) ; c = mist(c, np.array([.074, .073, .071], np.float32) if not troca else AREIA * 1.3, ras * .8); rr += .08 * ras
        po = lim(vinco * .75 + fundo * .8 - .36 + .4 * g1 - .3 * mao) * (1 - oleo) * (.45 * gav + .35 * bem); po = np.maximum(po, fia * .5 * gav * (1 - .7 * mao)); c = mist(c, np.array([.052, .051, .050], np.float32), lim(ral * 1.1 + beira * .45)); c = mist(c, PO, lim(po) * .36); rr = rr * (1 - po) + .88 * po
        if n in ('gatilho', 'botao'): rr = rr - .12 * sv(X, 2, 7) - .10; c = c * 1.5
        if n == 'corpo': rr = rr - .15 * grav; c = mist(c, np.array([.040, .040, .041], np.float32), grav * (.5 + .3 * usado))
        c[s] = c[s]; cor[s], r[s], met[s] = c[s], rr[s], 0.
        alt.append(lambda Q: (MIUDO * (.034 if n not in ('gatilho', 'botao') else .006) * grao(Q) * (1 - .85 * np.maximum(mao, .5 * pal)) - (.012 + .038 * bem) * fr(Q) - .30 * (queda(Q) if qd else 0) + .05 * grao(Q * .6) * qm ) * s)
        if crom and n in ('gatilho', 'botao'): cor = np.array([.79, .80, .82], np.float32) * np.ones((M, 1), np.float32); r = .08 + .08 * lim(ris * 1.4 - .4) * usado + .05 * lim(g1) * usado; met = um; alt = []
    if n == 'corpo' and skin == 'cromo_baile': # placa de jacarandá encaixada no lado
        borda = f.lado
        b = borda(P); m = sv(-b, -.1, .15); usa_liso = m; ov = np.hypot(u + 8.6, v + 15.5); poro = lambda Q: lim(ruido(np.stack([f.eixo(Q[:, 0], Q[:, 2])[0], Q[:, 1], f.eixo(Q[:, 0], Q[:, 2])[1] * .05], 1).astype(np.float32), .15, .15, .15, 2, 23) - .32); po = poro(P)
        uw = u + 4.8 * ruido(P, 30, 30, 30, 2, 21); an = .5 + .5 * np.sin((np.hypot(uw + 26, Y * .8) + 2.6 * ruido(np.stack([uw, Y, v * .16], 1).astype(np.float32), 7, 7, 7, 3, 22)) * 3.6); c = mist(np.array([.074, .031, .017], np.float32) * np.ones((M, 1), np.float32), np.array([.022, .009, .005], np.float32), lim(an ** 2 * .42 + .22 * g1 + .10 * g2)); c = mist(c, np.array([.010, .005, .004], np.float32), lim(po * 1.6) * .9)
        pal = lim(np.exp(-((v + 2) / 17) ** 2 - ((u + 1) / 15) ** 2) + .3 * g1) * usado; c = c * (1 + .5 * pal)[:, None]; rr = .24 + .22 * pal + .10 * po + .04 * g2; c *= (1 - .7 * np.exp(-((b + 1.5) / .28) ** 2))[:, None]; am = lim(ris2 * 1.3 - .5) * bem + qm; c = mist(c, np.array([.20, .11, .06], np.float32), lim(am) * .6)
        pr = np.hypot(u - 3, v - 14); par = sv(2.6 - pr, 0, .15); c = mist(c, LATAO * .8, par); c = mist(c, np.array([.02, .015, .01], np.float32), par * (np.abs((u - 3) * .6 + (v - 14) * .8) < .34)); rr = rr * (1 - par) + .25 * par; ml = sv(6.3 - ov, 0, .15); c = mist(c, LATAO * (.42 + .53 * grav)[:, None], ml); rr = rr * (1 - ml) + (.36 - .14 * grav) * ml; cor, r, met = mist(cor, c, m), r * (1 - m) + rr * m, met * (1 - m) + lim(par + ml) * m; a0 = alt[1:]
        alt = [lambda Q: 0.26 * LG(Q) + (.35 * sv(-borda(Q), 0, .9) - .22 * np.exp(-((borda(Q) + 1.5) / .3) ** 2)) * (np.abs(N[:, 1]) > .3) + sum((a(Q) for a in a0), 0) * (1 - m) - .02 * m * poro(Q)]
    if n == 'fita': # ---- isolante gasta: volta pisa em volta, cola preta com fiapo na borda, lustro na palma
        kk, ff = f.volta(u, v, Y); rg = ruido(np.stack([u, Y, v * .25 + kk * 9], 1).astype(np.float32), 5, 5, 5, 3, 51); bo = np.exp(-(1 - ff) / .045) + np.exp(-ff / .03) * .5; palma = lim(onde(P, (-1, -60, -70, 14, 26, 1.), (0, -25, -74, 7, 20, 1.), (1, -33, -74, 9, 22, .9), (0, -78, -58, 7, 24, .9)) * (.8 + .4 * g1))
        cor = np.array([.0150, .0150, .0158], np.float32) * (1 + .22 * rg)[:, None]; cor = mist(cor, np.array([.105, .094, .078], np.float32), lim(bo * (.10 + 1.0 * g2 + .5 * g1)) * .6); cor = mist(cor, np.array([.055, .052, .048], np.float32), lim(fia * .7 + lim(vinco * .7 - .2 + .3 * g1) * .5)); cor = mist(cor, np.array([.045, .044, .043], np.float32), lim(quina * .5 - .2 + .3 * g2) * .5); r = .47 + .06 * rg - .20 * palma * (.8 + .4 * g2) + .30 * lim(bo) * .6
        dob = lambda Q: ruido(np.stack([Q[:, 0] * .5 + Q[:, 2] * .9, Q[:, 1] * 1.2, Q[:, 2] * .2 + kk * 13], 1).astype(np.float32), 2.6, 2.6, 2.6, 2, 52); alt = [lambda Q: .16 * dob(Q) * lim(.25 + np.abs(u) / 20 + .4 * g1) + .010 * ruido(Q, .5, .5, .5, 2, 53) * (1 - .6 * palma) + .10 * np.exp(-((f.volta(*f.eixo(Q[:, 0], Q[:, 2]), Q[:, 1])[1] - .93) / .035) ** 2) * lim(.3 + g1)]
    if n in ('estojo', 'latao'): # latão: volta fina de torno, marca do extrator no aro, boca mais escura, uma encostada do carregador
        an = np.arctan2(Y, Z); torno = ruido(np.stack([X, an * .5, z], 1).astype(np.float32), .16, 3., 1., 2, 3); ext = np.exp(-((an - 1.9) / .16) ** 2) * sv(-X, 6.6, 8.2); enc = np.exp(-((an - .55 + .05 * np.sin(X * 2)) / .035) ** 2) * sv(4.5 - np.abs(X + 1), 0, 2)
        cor = np.array([.68, .45, .165], np.float32) * (1 + .05 * g1 + .09 * torno)[:, None]; cor = mist(cor, np.array([.30, .17, .08], np.float32), lim(.4 * vinco + (sv(X, 6.5, 9.4) * .45 if n == 'estojo' else sv(X, 7.6, 9.4) * .35))); cor = mist(cor, np.array([.90, .70, .36], np.float32), lim(ext + .7 * enc)); cor = mist(cor, np.array([.05, .035, .02], np.float32), lim(vinco * .8 - .25)); r = .27 + .05 * torno + .04 * g1 - .08 * enc + .05 * ext; met = um; alt = [lambda Q: .003 * ruido(np.stack([Q[:, 0], np.arctan2(Q[:, 1], Q[:, 2]) * .5, z], 1).astype(np.float32), .16, 3., 1., 2, 3) - .10 * np.exp(-((np.arctan2(Q[:, 1], Q[:, 2]) - 1.9) / .12) ** 2) * sv(-Q[:, 0], 6.6, 8.2)]
    if n == 'ponta': cor = COBRE * (1 + .1 * g1)[:, None]; r = .24 + .08 * g2; met = um
    if n == 'mira_tras':
        for yy in (-5.0, 5.0): m = sv(.95 - np.hypot(Y - yy, Z - 16.0), 0, .12) * (N[:, 0] < -.5); cor = mist(cor, np.array([.72, .74, .68], np.float32), m * .92 * (1 - .5 * lim(g2) * bem)); r = r * (1 - m) + .5 * m; met = met * (1 - m)
    if n in ('corpo', 'pinos'): # cabeça de aço dentro de um furo escuro com beira macia
        for x0, z0, r0 in PINOS:
            d = np.hypot(X - x0, Z - z0); face = np.abs(N[:, 1]) > .6; cab = sv(r0 * .84 - d, -.05, .08) * face; anel = sv(d, r0 * .80, r0 * .90) * sv(r0 + .52 - d, 0, .22) * face; cor = mist(mist(cor, np.array([.004, .004, .004], np.float32), anel), ACO * .80 * (1 + .10 * jato)[:, None], cab); r = mist(r, .85, anel) * (1 - cab) + (.33 + .05 * jato) * cab; met = np.maximum(met * (1 - anel), cab)
            alt.append(lambda Q, x0=x0, z0=z0, r0=r0: (lambda d: -.30 * sv(d, r0 * .74, r0 * .92) * sv(r0 + .62 - d, 0, .5) - .05 * sv(d, r0 * .45, r0 * .8) * sv(r0 - d, 0, .1))(np.hypot(Q[:, 0] - x0, Q[:, 2] - z0)) * face)
    if n in ('corpo', 'ferrolho'): # beira do vão: quina de 0,4 mm que pega luz dos dois lados
        bz = (lambda Q: -.26 * sv(Q[:, 2], -6.15, -5.45)) if n == 'corpo' else (lambda Q: -.22 * sv(-Q[:, 2], 4.75, 5.3)); alt.append(lambda Q: bz(Q) * sv(np.abs(Q[:, 1]), 10.5, 11.5))
    if n not in ('fita', 'estojo', 'latao', 'ponta'): # onde duas peças se encontram há um vão: preto no fundo, sombra que abre em meio milímetro
        suj = np.exp(-((q.viz - .55) / .35) ** 2) * usado * lim(.25 + .9 * g2 + .4 * g1); cor = mist(cor, PO * .8, suj * .45); r = r + .15 * suj; vao = sv(.34 - q.viz, 0, .16); som = np.exp(-np.maximum(q.viz, 0) / .55); cor = cor * (1 - .45 * som)[:, None]; cor = mist(cor, np.array([.0022, .0021, .0020], np.float32), vao); r = r * (1 - vao) + .9 * vao; met = met * (1 - vao)
    if n == 'mira_frente': m = sv(.85 - np.hypot(Y, Z - 16.1), 0, .12) * (N[:, 0] < -.35); cor = mist(cor, np.array([.74, .76, .70], np.float32), m * .92 * (1 - .5 * lim(g2) * bem)); r = r * (1 - m) + .5 * m; met = met * (1 - m)
    if n == 'corpo': # plaquinha de série no lado direito, do Armeiro
        PX, PZ = 76.5, -13.2; ps = lambda Q: smin4(8.5 - np.abs(Q[:, 0] - PX), 2.3 - np.abs(Q[:, 2] - PZ)); mp = sv(ps(P), 0, .12) * (N[:, 1] < -.6); tp = lim(decal('placa', P, N, -1, PX - 8.5, PZ + 2.3, 17, 4.6)) * mp * LASER; cp = mist(ACO * (.46 + .05 * ruido(P, 8., .14, .14, 2, 41))[:, None], np.array([.012, .011, .011], np.float32), tp * .95); cor = mist(cor, cp, mp); r = r * (1 - mp) + (.34 + .3 * tp) * mp; met = np.maximum(met * (1 - mp), mp * (1 - .5 * tp)); a1 = alt; alt = [lambda Q: sum((a(Q) for a in a1), z) * (1 - mp) + .16 * sv(ps(Q), -.05, .22) * mp - .08 * LASER * lim(decal('placa', Q, N, -1, PX - 8.5, PZ + 2.3, 17, 4.6)) * mp]
    if n == 'pinos': fc = np.abs(N[:, 1]) > .6; q.N1 = np.where(fc[:, None], np.stack([z, np.sign(Y), z], 1), q.N1); alt = alt[-len(PINOS):]
    n0 = N * usa_liso[:, None] + q.N1 * (1 - usa_liso)[:, None]; n0 /= np.maximum(np.linalg.norm(n0, axis=1, keepdims=True), 1e-6)
    if alt:
        H = lambda Q: sum((a(Q) for a in alt), np.zeros(M, np.float32)); e = .06; h0 = H(P); hu, hv = (H(P + q.T * e) - h0) / e, (H(P + q.B * e) - h0) / e; n0 = n0 - np.clip(hu, -1.6, 1.6)[:, None] * q.T - np.clip(hv, -1.6, 1.6)[:, None] * q.B; n0 /= np.linalg.norm(n0, axis=1, keepdims=True)
    nt = np.stack([(n0 * q.T).sum(1), (n0 * q.B).sum(1), np.maximum((n0 * q.NL).sum(1), .05)], 1); nt /= np.linalg.norm(nt, axis=1, keepdims=True)
    masc = np.stack([lim(limiar / 1.06), lim(np.maximum(col, mao)), lim(.5 + .5 * g1 + .3 * vinco)], 1)
    return np.clip(cor, 0, 1), np.clip(r, .04, 1), np.clip(met, 0, 1), nt, masc
def fatias(q, T=1500000): # em pedaços, para caber na memória
    for a in range(0, len(q.idx), T):
        o = Pecas(); o.nome = q.nome
        for k in ('idx', 'NL', 'T', 'B', 'P', 'N0', 'N1', 'alt', 'q1', 'q2', 'ao', 'viz'): setattr(o, k, getattr(q, k)[a:a + T])
        yield o
def grava(nome, S, ps, skin, D, sem=40918, mascara=False):
    C = np.zeros((S * S, 3), np.float32); Nn = np.tile(np.array([0, 0, 1], np.float32), (S * S, 1)); O = np.zeros((S * S, 3), np.float32); tem = np.zeros(S * S, bool); K = np.ones((S * S, 3), np.float32)
    for q in (x for y in ps for x in fatias(y)): c, r, m, n, k = pinta(q, skin, D, sem); C[q.idx] = srgb(c); Nn[q.idx] = n; O[q.idx] = np.stack([q.ao, r, m], 1); K[q.idx] = k; tem[q.idx] = True
    _, (iy, ix) = distance_transform_edt(~tem.reshape(S, S), return_indices=True); k = iy * S + ix; rng = np.random.default_rng(0)
    for suf, A, qual in (('cor', C, 93), ('normal', Nn * .5 + .5, 95), ('orm', O, 91)) + ((('desgaste', K, 92),) if mascara else ()):
        A = A[k.ravel()].reshape(S, S, 3)[::-1]; I = Image.fromarray((A * 255 + rng.random(A.shape, np.float32)).clip(0, 255).astype(np.uint8))
        if suf in ('orm', 'desgaste'): I = I.resize((S // 2, S // 2), Image.BOX)
        I.save(f'{SAI}/T_v9_{nome}_{suf}.jpg', quality=qual, subsampling=0)
        if skin == 'cromo_baile' and suf != 'cor': Image.fromarray((A * 255 + .5).clip(0, 255).astype(np.uint8)).resize((S // 2, S // 2), Image.BOX).save(f'{SAI}/T_v9_{nome}_{suf}.png', compress_level=1)   # espelho não perdoa JPG
if __name__ == '__main__': # pinta.py TAMANHO skin:estado ... fita
    import time; S = int(sys.argv[1]); sk = sys.argv[2:]; t = time.time()
    if [s for s in sk if s != 'fita']:
        ps = prepara('arma', S); print('atlas', round(time.time() - t), flush=True)
        for s in sk:
            if s != 'fita': a, e = s.split(':'); grava(f'{a}_{e}', S, ps, a, ESTADOS[e], mascara=(e == 'nova_na_caixa' and a == 'de_fabrica')); print(s, round(time.time() - t), flush=True)
        del ps
    if 'fita' in sk: grava('fita', S // 2, prepara('fita', S // 2), 'de_fabrica', ESTADOS['bem_usada']); print('fita', round(time.time() - t))
