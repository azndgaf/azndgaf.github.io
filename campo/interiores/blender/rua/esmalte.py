# Azulejo de perto: nove peças de 15 cm numa folha 3 x 3, 4,5 px por mm. Esmalte é vidro: ondinha, poça na borda, poro, escorrido do forno, craquelado sujo, dedo, pano, lasca. TR=4 python3 esmalte.py
from pinta import *; from scipy.spatial import cKDTree
N = 682; L_ = .15; yy, xx = np.mgrid[0:N, 0:N].astype(f4); U, V = (xx + .5) / N, 1 - (yy + .5) / N; X, Y = U * L_, V * L_; mm = .001
B_ = lambda a, r: cv2.GaussianBlur(a.astype(f4), (0, 0), r / L_ * N)
def ru(tam, sem, oit=5, k=.55):
    g = np.random.default_rng(sem); o = np.zeros((N, N), f4); a = 1.; t = 0
    for i in range(oit): c = max(2, int(L_ / (tam / 2 ** i)) + 3); o += a * cv2.resize(g.random((c, c)).astype(f4), (N, N), interpolation=cv2.INTER_CUBIC); t += a; a *= k
    o /= t; return np.clip((o - .5) * 1.6 + .5, 0, 1)
def vor(n, sem, tor=.0016):
    g = np.random.default_rng(sem); P = g.random((n, 2)) * L_ * 1.1 - .05 * L_; q = np.stack([X + tor * (ru(.02, sem + 1) - .5) * 2, Y + tor * (ru(.02, sem + 2) - .5) * 2], -1).reshape(-1, 2); d, i = cKDTree(P).query(q, 2); a, b = P[i[:, 0]], P[i[:, 1]]; return (np.abs(((q - (a + b) / 2) * (b - a)).sum(1)) / np.linalg.norm(b - a, axis=1)).reshape(N, N).astype(f4)
def flor(u, v): x, y = u - .5, v - .5; d = np.hypot(x, y); a = np.arctan2(y, x); return d - .33 * (.55 + .45 * np.abs(np.cos(a * 4))), d - .088, np.hypot(np.abs(x) - .5, np.abs(y) - .5) - .16
def peca(tipo, sem, lasca=(), craq=.5, escorre=1, dedo=False, pano=True):
    g = np.random.default_rng(sem); e = np.minimum(np.minimum(U, 1 - U), np.minimum(V, 1 - V)) * L_; v1, v2, v3 = ru(.06, sem), ru(.02, sem + 3), ru(.004, sem + 6)
    # altura em metros: onda do esmalte, cordão de esmalte grosso perto da borda, queda na quina
    H = (ru(.045, sem + 9, 2) - .5) * .16 * mm + (ru(.012, sem + 10, 2) - .5) * .022 * mm + .07 * mm * np.exp(-((e - .0042) / .0018) ** 2) - .25 * mm * np.exp(-e / .0011); esp = .5 + .6 * np.exp(-((e - .0042) / .0022) ** 2) - .75 * np.exp(-e / .0009) + .35 * (v1 - .5)      # esp: espessura do esmalte
    if tipo == 'creme': cor = mx(np.broadcast_to(lin('d6c594'), (N, N, 3)), lin('c4ad74'), np.clip(esp - .35, 0, 1)); fundo = lin('b98d62')
    elif tipo == 'bordo': cor = mx(np.broadcast_to(lin('6a1d17'), (N, N, 3)), lin('3c0d0b'), np.clip(esp - .35, 0, 1)); fundo = lin('9a4a30')
    elif tipo == 'branco': cor = mx(np.broadcast_to(lin('ccd2d2'), (N, N, 3)), lin('b4bcc0'), np.clip(esp - .35, 0, 1)); fundo = lin('c8b8a4')
    else:
        cor = mx(np.broadcast_to(lin('dccfa6'), (N, N, 3)), lin('c8b486'), np.clip(esp - .35, 0, 1)); fundo = lin('b98d62'); tr = (v3 - .5) * .010 + (v2 - .5) * .012; pe, mi, ca = [q + tr for q in flor(U, V)]      # pintada com máscara e pincel: borda treme, tinta acumula no contorno
        for d, c in ((pe, '7e2417'), (ca, '2c553a'), (mi, 'b87f24')): m = ss(.006, -.006, d); c_ = lin(c) * (1 - .38 * np.exp(-(d / .012) ** 2) + .30 * (ru(.05, sem + 12, 3) - .5) + .18 * (v2 - .5))[..., None]; cor = mx(cor, c_, m * (.93 + .07 * v3)); H += m * .012 * mm
    cor = cor * (.95 + .10 * v1)[..., None]; cor = mx(cor, fundo * .85, np.exp(-e / .0007) * .8); rug = .045 + .03 * v2; pt = np.zeros((N, N), f4)      # na quina o esmalte afina e o barro aparece
    for _ in range(26):      # poro e grão que estourou no forno
        x, y, r_ = g.uniform(.004, .146), g.uniform(.004, .146), g.uniform(.00018, .00050); d = np.hypot(X - x, Y - y); m = ss(r_ * 1.3, r_ * .6, d); H -= m * .10 * mm; H += .02 * mm * np.exp(-((d - r_ * 1.5) / (r_ * .5)) ** 2); cor = mx(cor, lin('2a1c12'), m * .7); pt = np.maximum(pt, m)
    for _ in range(escorre):      # esmalte que escorreu em pé no forno
        x, y0, l_, w = g.uniform(.02, .13), g.uniform(.05, .13), g.uniform(.02, .06), g.uniform(.0011, .0020); xc = x + .0012 * np.sin(Y * 90); w2 = w * (1 + .8 * np.exp(-((Y - (y0 - l_)) / .003) ** 2)); m = np.exp(-((X - xc) / w2) ** 2) * ss(y0 - l_ - .002, y0 - l_ + .001, Y) * ss(y0 + .012, y0 - .004, Y); H += m * .11 * mm; cor *= (1 - .10 * m)[..., None]
    if craq:      # craquelado em duas idades: linha grossa suja, linha fina clara
        d1, d2 = vor(150, sem + 20), vor(620, sem + 30); on = ss(.35, .65, ru(.07, sem + 40, 3) + (craq - .5)); c1, c2 = np.exp(-(d1 / .00010) ** 2) * on, np.exp(-(d2 / .00007) ** 2) * on * ss(.45, .7, ru(.05, sem + 41, 3)); halo = np.exp(-(d1 / .0007) ** 2) * on; cor = mx(cor, lin('2e2010'), np.clip(c1 * .75 + c2 * .32 + halo * .10, 0, .85)); H -= (c1 * .020 + c2 * .008) * mm; rug = np.maximum(rug, c1 * .35)
    risco = np.zeros((N, N), f4)
    if pano:      # marca do pano em arco, fininha, só contra a luz
        for cx, cy, R0 in ((g.uniform(-.1, .05), g.uniform(-.12, .0), .14), (g.uniform(.1, .25), g.uniform(-.05, .05), .11)): R = np.hypot(X - cx, Y - cy); f = np.sin(R * 5200 + 3 * v1) * .5 + .5; risco = np.maximum(risco, ss(.75, .98, f) * ss(.035, .0, np.abs(R - R0)) * ss(.35, .65, v1))
    rug = rug + .10 * risco + .13 * ss(.52, .78, ru(.05, sem + 50, 4)) * (.4 + .6 * v2)
    if dedo:      # três dedos de farinha e gordura
        for x, y, a in ((.050, .085, .3), (.074, .094, .2), (.098, .088, .05)): u, w = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); m = ss(1.05, .8, np.hypot(u / .0075, w / .0105)); f = np.sin(np.hypot(u, (w + .012) * .8) * 14500 + 6 * v2) * .5 + .5; rug += m * (.10 + .22 * ss(.4, .7, f)); cor = mx(cor, lin('cfc2a4'), m * f * .07)
    for _ in range(int(g.integers(1, 5))): x, y, r_ = g.uniform(.01, .14), g.uniform(.01, .14), g.uniform(.0008, .0034); d = np.hypot(X - x, (Y - y) * g.uniform(.85, 1.1)) + .0004 * (v3 - .5); an = np.exp(-((d - r_) / .00022) ** 2); rug += an * .30 + ss(r_, r_ * .8, d) * .05; cor = mx(cor, lin('d8d2c4'), an * .045 * ss(.3, .7, v2))      # respingo que secou: anel de cal
    met = np.zeros((N, N), f4); fenda = np.zeros((N, N), f4)
    for cx, cy, R, s2 in lasca:      # lasca: degrau vivo no esmalte, barro com grão, concha por dentro
        d = np.hypot(X - cx, Y - cy) / R + .34 * (ru(.012, s2, 5) - .5) * 2 + .10 * (ru(.003, s2 + 1, 3) - .5); m = ss(1.0, .985, d); br = np.exp(-((d - .992) / .022) ** 2); gr = ru(.0022, s2 + 2, 4, .7); prof = (.45 + .75 * np.clip(1 - d, 0, 1)) * mm + (gr - .5) * .22 * mm + .06 * mm * np.sin(np.hypot(X - cx, Y - cy) * 2600); H = H * (1 - m) - prof * m; ba = mx(np.broadcast_to(lin('a8694a'), (N, N, 3)), lin('c79a78'), gr) * (.75 + .5 * v2[..., None]); ba = mx(ba, lin('3a2a1c'), ss(.55, .85, ru(.008, s2 + 5)) * .55); cor = mx(cor, ba, m); cor = mx(cor, lin('e4d6bc'), br * .55); rug = rug * (1 - m) + (.86 + .1 * gr) * m; fenda = np.maximum(fenda, np.exp(-((d - .97) / .03) ** 2) * m)
    H = H.astype(f4); px = N / L_; gx, gy = cv2.Sobel(H, cv2.CV_32F, 1, 0, ksize=3) / 8 * px, cv2.Sobel(H, cv2.CV_32F, 0, 1, ksize=3) / 8 * px; n = 1 / np.sqrt(gx * gx + gy * gy + 1); return np.stack([-gx * n, gy * n, n], -1), l2s(cor), np.stack([1 - .5 * fenda - .3 * np.exp(-e / .001), np.clip(rug, .035, .97), met], -1)
PECAS = [('creme', 11, {}), ('creme', 22, dict(craq=.75, escorre=2)), ('creme', 33, dict(craq=.25, dedo=True)), ('creme', 44, dict(lasca=((.004, .146, .030, 5), (.128, .002, .014, 6)), craq=.7)), ('bordo', 55, dict(craq=.4)), ('bordo', 66, dict(craq=.6, escorre=2, dedo=True)), ('bordo', 77, dict(lasca=((.146, .006, .036, 7), (.03, .149, .011, 8)), craq=.5)), ('flor', 88, dict(craq=.6)), ('branco', 99, dict(craq=0, escorre=0))]
if __name__ == '__main__':
    A = 2048; O = [np.zeros((A, A, 3), f4) for _ in range(3)]
    for q, (t, s, k) in enumerate(PECAS):
        j, i = divmod(q, 3)
        for o, a in zip(O, peca(t, s, **k)): o[j * 683:j * 683 + N, i * 683:i * 683 + N] = a
    O[0][O[0].sum(-1) == 0] = (0, 0, 1); salva_n(O[0], 'T_rua_esmalte_normal.jpg', None, 95); salva(O[1], 'T_rua_esmalte_cor.jpg', None, 93); salva(O[2], 'T_rua_esmalte_orm.jpg', None, 93); print('ok')
    # --- risco de uso: pedra, inox, verniz. 25 cm que repetem; R sombra, G quanto apaga o brilho, B mancha
    M = 1024; g = np.random.default_rng(5); px = M / .25; im = np.zeros((M * 3, M * 3), np.uint8)
    def lin_(p, w, f): [cv2.polylines(im, [np.round((p + [dx * M, dy * M]) * 16).astype(np.int32).reshape(-1, 1, 2)], False, int(f), w, cv2.LINE_AA, 4) for dx in (0, 1, 2) for dy in (0, 1, 2)]
    for _ in range(420): c = g.random(2) * M; R = g.uniform(60, 520); a0 = g.uniform(0, 6.28); a = np.linspace(a0, a0 + g.uniform(.1, .7), 24); lin_(np.stack([c[0] + R * np.cos(a), c[1] + R * np.sin(a)], -1), 1, g.uniform(40, 190))
    for _ in range(14): c = g.random(2) * M; an = g.uniform(0, 3.14); l = g.uniform(80, 360); t = np.linspace(0, 1, 12)[:, None]; lin_(c + t * l * np.array([np.cos(an), np.sin(an)]) + g.normal(size=(12, 2)) * 1.2, 2, 255)
    ri = im[M:2 * M, M:2 * M].astype(f4) / 255; go = np.zeros((M, M), f4); yy, xx = np.mgrid[0:M, 0:M]
    for _ in range(46): x, y, r_ = g.random() * M, g.random() * M, abs(g.normal()) * 7 + 5; dx, dy = (xx - x + M / 2) % M - M / 2, (yy - y + M / 2) % M - M / 2; d = np.hypot(dx, dy * g.uniform(.85, 1.15)); go = np.maximum(go, np.exp(-((d - r_) / 1.3) ** 2) + .25 * (d < r_))
    fr = np.fft.fftfreq(M, 1 / M); k = np.hypot(fr[None], fr[:, None]); no = lambda k0, s: (lambda z: z / z.std())(np.fft.ifft2(np.fft.fft2(np.random.default_rng(s).normal(size=(M, M))) * np.exp(-(k / k0) ** 2)).real).astype(f4); on, gr = no(9, 1), no(160, 2); H = -ri * .000012 + on * .000030 + gr * .0000022 + go * .000004; w = lambda a, ax: (np.roll(a, -1, ax) - np.roll(a, 1, ax)) / 2 * px; gx, gy = w(H, 1), w(H, 0); n = np.stack([-gx * 5, gy * 5, np.ones_like(gx)], -1); salva((H - H.min()) / (H.max() - H.min()), 'risco_altura.png'); print('faixa', H.max() - H.min()); salva_n(n, 'T_rua_risco_normal.jpg', None, 94); salva(np.stack([1 - .25 * ri, np.clip(.5 * ri + .55 * go + .10 * np.clip(no(24, 3), 0, 2) * .5, 0, 1), np.clip(.5 + .22 * on, 0, 1)], -1), 'M_rua_risco.png'); print('risco', np.abs(gx).std())
