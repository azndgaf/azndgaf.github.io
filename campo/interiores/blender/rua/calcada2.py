# Calçada do trecho 4 para cima: cada dono fez a sua. A guia, a sujeira e a água são as mesmas de calcada.py. TR=4 python3 calcada2.py
from pinta import *
import sys; perto = lambda a, b: b > X0 - .8 and a < X1 + .8
PX_ = 1024; W, H = PX_ * 9, PX_; T = Tela(W, H, LG, 1.46, (JX - .5, 0, 9., 1.46)); X, S = T.X, T.Y; r = T.ru
MT = UN + 'exporta/materiais/'; v1, v2, v3, v4 = r(1.6, 1, 4), r(.5, 2, 5), r(.14, 3, 5), r(.035, 4, 4); g = np.random.default_rng(5)
cg = T.textura(MT + 'T_cimento_gasto_cor.jpg', 3.6, 's'); lum = cg.mean(-1, keepdims=True) / cg.mean(); del cg
Hh = np.zeros_like(X); cor = np.zeros(X.shape + (3,), f4); zero = lambda: np.zeros_like(X); gasto, lc, mosa, va, bur, cova, m1, m2, m3 = [zero() for _ in range(9)]
def poe(a, b, h, c, j=.004):      # zona de a até b (metros da rua), com a beira irregular
    global Hh, cor
    t = .010 * (v3 - .5); m = ss(lx(a) - j, lx(a) + j, X + t) * ss(lx(b) + j, lx(b) - j, X + t); Hh = Hh * (1 - m) + h * m; cor = mx(cor, c, m); return m
def janela(a, b): i0, i1 = [int(np.clip((lx(q) - T.ox) * T.px, 0, W)) for q in (a - .03, b + .03)]; return slice(i0, i1)
def cimento(tom, sem, junta, x0, risco=.007):      # laje batida, junta serrada
    h = (r(1.7, sem, 4) - .5) * .008 + (v3 - .5) * .003 + (v4 - .5) * .0012; c = lin(tom) * lum * (.66 + .42 * v2[..., None]); jc = np.exp(-((((X - lx(x0)) / junta + .5) % 1 - .5) * junta / .0045) ** 2) + np.exp(-((S - .58) / .0045) ** 2); jc = np.clip(jc, 0, 1); return h - jc * risco, c * (1 - .72 * jc)[..., None]
def caquinho(a, b, sem):      # piso de caco de cerâmica: vermelho com amarelo e preto no meio, rejunte claro
    from scipy.spatial import cKDTree
    s_ = janela(a, b); x, y = X[:, s_] - lx(a), S[:, s_]; q = np.random.default_rng(sem); P = []; d0 = .072
    for p in np.stack([q.uniform(-.1, b - a + .1, 26000), q.uniform(-.1, 1.25, 26000)], -1):      # caco é jogado à mão, mas sem buraco: distância mínima
        P.append(p) if not P or ((np.array(P[-900:]) - p) ** 2).sum(1).min() > (d0 * (.72 + .55 * ((p[0] * 7.3 + p[1] * 3.1) % 1))) ** 2 else 0
    P = np.array(P); P = P[[i for i, p in enumerate(P) if not ((np.delete(P[max(0, i - 4000):i], [], 0) - p) ** 2).sum(1).min(initial=9) < (d0 * .62) ** 2]]; w = np.stack([x, y], -1).reshape(-1, 2); d, i = cKDTree(P).query(w, 2, workers=2); A, B_ = P[i[:, 0]], P[i[:, 1]]; e = (np.abs(((w - (A + B_) / 2) * (B_ - A)).sum(1)) / np.linalg.norm(B_ - A, axis=1)).reshape(x.shape).astype(f4); k = i[:, 0].reshape(x.shape); n = len(P); print('cacos', n)
    t = q.random((6, n)).astype(f4); pal = np.stack([lin(c) for c in ('8e3323', '7c2a1d', '9a4027', '6d251b', 'b98a36', '1d1a19', 'a89c84')]); qual = np.searchsorted(np.cumsum([.30, .22, .18, .13, .08, .06, .03]), t[0]).clip(0, 6); v3_, v4_, v2_ = v3[:, s_], v4[:, s_], v2[:, s_]
    j = ss(.0052, .0022, e + .0012 * (v4_ - .5)); h = (t[1][k] - .5) * .0034 + ((x - P[k, 0]) * (t[2][k] - .5) + (y - P[k, 1]) * (t[3][k] - .5)) * .05 - j * .0032 + .0008 * ss(.0, .010, e); c = pal[qual[k]] * (.72 + .5 * t[4][k])[..., None] * (.86 + .28 * v3_[..., None])
    cam = np.exp(-((x - (lx(-20.95) - lx(a))) / .62) ** 2) + .8 * np.exp(-((y - .66) / .20) ** 2); g_ = ss(.62, .95, .55 * v2_ + .5 * cam * .75 + .25 * (v3_ - .5) + .15); c = mx(c, c * .55 + lin('8d7a68') * .42, g_ * .8)      # esmalte comido no caminho da porta
    c = mx(c, lin('9c9485') * (.55 + .5 * v3_[..., None]), j)
    f = (t[5][k] < .030) | (np.hypot(x - 3.95, (y - .92) * 1.3) + .05 * (v2_ - .5) < .17); h = np.where(f, -.007 + (v4_ - .5) * .004, h); c = np.where(f[..., None], lin('6f675a') * (.6 + .6 * v4_[..., None]), c)      # caco que soltou
    rm = ss(.010, -.010, np.maximum(np.abs(x - 1.35) - .34, np.abs(y - .30) - .19) + .05 * (v2_ - .5)); h = h * (1 - rm) + rm * (.002 + (v3_ - .5) * .004); c = mx(c, lin('8b867b') * (.7 + .4 * v3_[..., None]), rm)      # remendo de cimento
    tr = T.risca(T.trinca((lx(a) + 2.1, 0), (lx(a) + 2.75, 1.13), sem + 3, .16, 70, 3), .0022)[:, s_]; h -= tr * .004; c = c * (1 - .65 * tr)[..., None]
    im = Image.new('L', (int(.62 * 1024), int(.20 * T.py)), 0); d_ = ImageDraw.Draw(im); q_ = Image.new('L', (int(.62 * 1024), int(.20 * 1024))); ImageDraw.Draw(q_).text((q_.width / 2, q_.height / 2), '1962', font=ImageFont.truetype(AQ + '/../../../marca/letras/bevan-400-normal.ttf', 170), fill=255, anchor='mm'); q_ = np.asarray(q_.resize(im.size)).astype(f4) / 255      # o ano da casa, embutido em preto e creme na soleira
    cx, cy = lx(-20.95) - lx(a), .25; u, v = (x - cx) / .62 + .5, (y - cy) / .20 + .5; q0 = ss(0, .012, np.minimum(np.minimum(u, 1 - u) * .62, np.minimum(v, 1 - v) * .2)); le = cv2.remap(q_, (u * im.width).astype(f4), (v * im.height).astype(f4), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); le = ss(.35, .65, le); c = mx(c, mx(np.broadcast_to(lin('1b1918'), c.shape), lin('c9b98f'), le) * (.75 + .4 * t[4][k] + .25 * (v3_ - .5))[..., None], q0 * (1 - j)); bd_ = np.exp(-((le - .5) / .3) ** 2) * q0; h -= bd_ * .0012; c *= (1 - .4 * bd_)[..., None]
    H1, C1 = zero(), np.zeros_like(cor); H1[:, s_], C1[:, s_] = h, c; G1 = zero(); G1[:, s_] = np.clip(g_ + j + rm + f, 0, 1); return H1, C1, G1
def placas(tom, tom2, w, h_, sem, x0):      # placa de granito serrado
    l = np.floor(S / h_).astype(np.int32); u = (X - lx(x0)) / w + (l % 2) * .5; i = np.floor(u).astype(np.int32); fu, fv = u - i, S / h_ - l; e = np.minimum(np.minimum(fu, 1 - fu) * w, np.minimum(fv, 1 - fv) * h_); t = np.random.default_rng(sem).random((3, 997)).astype(f4); k = (i * 31 + l * 17 + 300) % 997; p = r(.006, sem, 2, .8); c = mx(np.broadcast_to(lin(tom), cor.shape), lin(tom2), ss(.45, .75, p)) * (.75 + .35 * t[0][k] + .25 * (v2 - .5))[..., None]; j = ss(.004, .0015, e); return (t[1][k] - .5) * .005 + ((fu - .5) * (t[2][k] - .5)) * .006 - j * .005, mx(c, lin('2a241c'), j * .8)
if TR == 4:
    h, c = cimento('8f8b82', 71, 1.2, -17.62); poe(-19.42, -17.0, h, c)      # cimento queimado novo, da Trapo
    h, c = placas('7e7a74', '4e4a47', .60, .38, 72, -25.4); poe(-26, -24.55, h, c)      # a portaria do prédio
    h, c, gz = caquinho(-24.60, -19.38, 73); m1 = poe(-24.55, -19.42, h, c, .003); gasto = gz; del h, c, gz
if TR == 5:
    h, c = placas('7e7a74', '4e4a47', .60, .38, 72, -25.4); poe(-27.32, -24.0, h, c)
    def lajinha():      # pedra goiás em fiada fina, comprimento de sobra de pedreira
        fh = .115; l = np.floor(S / fh).astype(np.int32); q = np.random.default_rng(74).random((6, 4096)).astype(f4); b = X * 1.; u = (b + .37 * l) / .34; i = np.floor(u).astype(np.int32); k0 = (i * 37 + l * 911 + 500) % 4096; fu = u - i; co_ = .30 + .40 * q[5][k0]; meio = fu > co_; k = (k0 * 2 + meio + 13) % 4096; e = np.minimum(np.minimum(np.where(meio, fu - co_, fu), np.where(meio, 1 - fu, co_ - fu)) * .34, np.minimum(S / fh - l, 1 - S / fh + l) * fh) + .0025 * (v4 - .5); pal = np.stack([lin(c_) for c_ in ('b59a6a', 'a58a5c', 'c4ad80', '94805c', '8b8a78')]); c = pal[(q[0][k] * 4.99).astype(int)] * (.62 + .5 * q[1][k] + .22 * (v2 - .5))[..., None]; ve = r(.05, 75, 5, .6, 3., .5); c *= (.82 + .36 * ve)[..., None]; j = ss(.0065, .0025, e); h = (q[2][k] - .5) * .009 + (ve - .5) * .0035 + (v3 - .5) * .003 - j * .009; f = q[3][k] < .02; h = np.where(f, -.016 + (v4 - .5) * .006, h); c = np.where(f[..., None], lin('4a3b2a') * (.6 + .7 * v4[..., None]), c); return h, mx(c, lin('4b4234') * (.6 + .5 * v3[..., None]), j)
    h, c = lajinha(); poe(-34.5, -27.32, h, c); del h, c
jn = sum(np.exp(-((X - lx(q) + .010 * (v3 - .5)) / .006) ** 2) for q in (-27.32, -24.55, -19.42)); Hh -= jn * .007; cor = mx(cor, lin('2b251d'), np.clip(jn, 0, 1) * .75)
me = zero(); cor = cor.astype(f4); Hh = Hh.astype(f4); rl = []; t_ = open(AQ + '/calcada.py').read(); a_, b_ = t_.index('# --- guia de granito'), t_.index('# --- sujeira'); exec(t_[a_:b_])
if TR == 4:      # guia amarela de carga e descarga, gasta pelo pneu
    q = gu * ss(lx(-24.35), lx(-24.32), X) * ss(lx(-20.10), lx(-20.13), X) * ss(1.45, 1.43, S); am = q * ss(.30, .52, .5 * v3 + .3 * v2 + .2 * v4 + .12 * (S < 1.24) - .5 * las); cor = mx(cor, lin('c79a1c') * (.62 + .45 * v2[..., None]), am * .92); Hh += am * .0004
exec(t_[b_:t_.index('# --- molhado: debaixo')])
if TR == 4:      # a farinha: saco arrastado do caminhão até a porta, e o pé de quem carregou
    d = X - lx(-20.95 + 0) - .42 * (S - .1) + .05 * np.sin(S * 7); fa = np.exp(-(d / .17) ** 2) * ss(.50, .72, .6 * r(.22, 81, 5, .6, .5, 3.) + .4 * v3) * .75
    for k in range(7):
        px, py, a = lx(-20.95) + .42 * (.95 - k * .15) + (.10 if k % 2 else -.11), 1.02 - k * .15, .35 + .1 * (k % 2); u, v = (X - px) * np.cos(a) + (S - py) * np.sin(a), -(X - px) * np.sin(a) + (S - py) * np.cos(a); pl = np.maximum(ss(.048, .042, np.hypot(u, (v + .055) * .62)), ss(.034, .029, np.hypot(u, (v - .09) * .8))); fa = np.maximum(fa, pl * (.25 + .6 * ss(.35, .6, np.abs((v * 80) % 1 - .5) * 2)) * (.4 + .6 * v3) * (.55 + k * .06))
    cor = mx(cor, lin('ded6c4'), np.clip(fa, 0, 1) * .62); farinha = fa
t2 = t_[t_.index('# --- molhado: debaixo'):]; EXT = {4: ((-24.75, -19.25, .93),)}.get(TR, ())      # onde a marquise segura a chuva: x0, x1, até quanto da parede
i_ = t2.index('pe = np.zeros_like(X)'); seca = lambda: [np.maximum(o, q) for o, q in ()]
exec(t2[:i_] + "\nfor a, b, s in EXT: tol = np.maximum(tol, ss(lx(a), lx(a + .3), X) * ss(lx(b), lx(b - .3), X) * ss(s, s - .13, S + .10 * (r(.3, 61, 5) - .5)))\n" + t2[i_:].replace("Hh = Hh.astype(f4); Hs", "pgx = sum(np.exp(-((S - s) / .05) ** 2) * ss(lx(a), lx(a + .15), X) * ss(lx(b), lx(b - .15), X) for a, b, s in EXT) if EXT else 0\nHh = Hh.astype(f4); Hs").replace("; Hh = Hh * (1 - ag) + np.maximum(nivel, Hh) * ag", "; pg = np.maximum(pg, pgx); Hh = Hh * (1 - ag) + np.maximum(nivel, Hh) * ag"))
