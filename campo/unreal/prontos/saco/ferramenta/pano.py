# Saco de lixo: plástico que não estica caindo sobre um recheio de coisas. Pano por posição (PBD), nosso, em três finuras.
# Uso: python3 pano.py <nome> <saida.npz>. Metros, Z para cima, chão em 0.
import numpy as np, sys, math, time
from numba import njit
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as Rot
from scipy.ndimage import gaussian_filter
TIPOS = {  # C: volta do plástico aberto; R, H: recheio; orelha: sobra acima do nó; n: pregas; suga: quanto o plástico gruda no recheio (em g)
 'mercado': dict(C=.78, R=.112, H=.17, orelha=.135, n=12, itens=13, seed=5, lobos=True, suga=.35),
 'saco30':  dict(C=1.18, R=.165, H=.27, orelha=.12, n=16, itens=26, seed=11, lobos=False, suga=.30),
 'saco100': dict(C=1.52, R=.225, H=.44, orelha=.16, n=20, itens=46, seed=23, lobos=False, suga=.30),
 'rasgado': dict(C=1.18, R=.172, H=.215, orelha=.12, n=16, itens=22, seed=37, lobos=False, suga=.2),
}
def recheio(P, rng, h=.004):
    R, H = P['R'], P['H']; L = R * 1.45; n = int(2 * L / h); nz = int((H * 1.35 + .03) / h); g = (np.arange(n) + .5) * h - L; z = (np.arange(nz) + .5) * h - .02
    X, Y, Z = np.meshgrid(g, g, z, indexing='ij'); D = np.full(X.shape, 9., 'f'); itens = []
    def barriga(t): return R * (1 - .06 * (1 - min(1, t / .15)) ** 2) * (1 - max(0, (t - .22) / .78) ** 2.2) ** .55
    def poe(c, r, tipo, m):
        nonlocal D; q = np.stack([X - c[0], Y - c[1], Z - c[2]], -1) @ r
        if tipo == 'caixa': e = np.abs(q) - m; d = np.linalg.norm(np.maximum(e, 0), axis=-1) + np.minimum(e.max(-1), 0)
        elif tipo == 'lata': a = np.hypot(q[..., 0], q[..., 1]) - m[0]; b = np.abs(q[..., 2]) - m[1]; d = np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0)
        else: d = (np.linalg.norm(q / m, axis=-1) - 1) * min(m)
        D = np.minimum(D, d.astype('f'))
    for k in range(7):
        t = .10 + .72 * k / 6; r = barriga(t) * .80; poe((rng.normal(0, .05) * R, rng.normal(0, .05) * R, H * t), np.eye(3), 'bola', np.array([r, r, max(H * .16, .03)]))
    s0 = .62 + R * 1.7
    for k in range(P['itens']):
        t = rng.uniform(.10, .88); a = k * 2.399 + rng.normal(0, .3); s = s0 * rng.uniform(.8, 1.25); d = max(0, barriga(t) - .046 * s); r = Rot.random(random_state=int(rng.integers(1e9))).as_matrix(); c = (math.cos(a) * d, math.sin(a) * d, H * t)
        q = k % 4
        if q == 0: poe(c, r, 'caixa', np.array([.045, .032, .062]) * s)
        elif q == 1: poe(c, r, 'lata', np.array([.032, .060]) * s)
        elif q == 2: poe(c, r, 'bola', np.array([.045, .040, .038]) * s)
        else: poe(c, r, 'caixa', np.array([.060, .050, .012]) * s)
    D = gaussian_filter(D, 2.2); D = np.maximum(D, -(Z - .002)).astype('f')
    return D, np.array([-L, -L, -.02]) + h / 2, h
@njit(fastmath=True, cache=True)
def olha_sdf(D, o, h, x, y, z):
    a = (x - o[0]) / h; b = (y - o[1]) / h; c = (z - o[2]) / h; i = int(a); j = int(b); k = int(c)
    if i < 0 or j < 0 or k < 0 or i >= D.shape[0] - 1 or j >= D.shape[1] - 1 or k >= D.shape[2] - 1: return 9., 0., 0., 0.
    a -= i; b -= j; c -= k
    v000 = D[i, j, k]; v100 = D[i+1, j, k]; v010 = D[i, j+1, k]; v110 = D[i+1, j+1, k]; v001 = D[i, j, k+1]; v101 = D[i+1, j, k+1]; v011 = D[i, j+1, k+1]; v111 = D[i+1, j+1, k+1]
    x0 = v000 + (v100 - v000) * a; x1 = v010 + (v110 - v010) * a; x2 = v001 + (v101 - v001) * a; x3 = v011 + (v111 - v011) * a; y0 = x0 + (x1 - x0) * b; y1 = x2 + (x3 - x2) * b
    gx = (((v100 - v000) * (1 - b) + (v110 - v010) * b) * (1 - c) + ((v101 - v001) * (1 - b) + (v111 - v011) * b) * c) / h
    gy = ((x1 - x0) * (1 - c) + (x3 - x2) * c) / h; gz = (y1 - y0) / h; n = math.sqrt(gx * gx + gy * gy + gz * gz) + 1e-9
    return y0 + (y1 - y0) * c, gx / n, gy / n, gz / n
@njit(fastmath=True, cache=True)
def liga(X, a, b, c, d, L, k, soempurra):
    dx = X[c, d, 0] - X[a, b, 0]; dy = X[c, d, 1] - X[a, b, 1]; dz = X[c, d, 2] - X[a, b, 2]; l = math.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9
    if soempurra and l > L: return
    f = k * .5 * (l - L) / l; X[a, b, 0] += dx * f; X[a, b, 1] += dy * f; X[a, b, 2] += dz * f; X[c, d, 0] -= dx * f; X[c, d, 1] -= dy * f; X[c, d, 2] -= dz * f
@njit(fastmath=True, cache=True)
def passo(X, V, D, o, h, Lu, Lv, viva, jn, rn, dt, its, suga, kb, pares, dmin, esp, alvo, G, kg):
    NV, NU, _ = X.shape; A = X.copy()
    for j in range(NV):
        for i in range(NU):
            d, gx, gy, gz = olha_sdf(D, o, h, X[j, i, 0], X[j, i, 1], X[j, i, 2]); s = suga * 9.8 if (d < 1. and j < jn) else 0.; peso = 9.8
            if j > jn: peso = 1.5
            V[j, i, 0] = (V[j, i, 0] - gx * s * dt) * .985; V[j, i, 1] = (V[j, i, 1] - gy * s * dt) * .985; V[j, i, 2] = (V[j, i, 2] - (gz * s + peso) * dt) * .985
            for q in range(3): X[j, i, q] += V[j, i, q] * dt
    for it in range(its):
        for j in range(1 if it % 2 else 0, NV):
            for i in range(NU):
                e = (i + 1) % NU; ok = viva[j, i]
                if j + 1 < NV:
                    if ok or viva[j, i - 1]: liga(X, j, i, j + 1, i, Lv[j], 1., False)
                    if ok: dg = math.sqrt(Lv[j] ** 2 + Lu[j] ** 2); liga(X, j, i, j + 1, e, dg, .25, False); liga(X, j, e, j + 1, i, dg, .25, False)
                if ok or (j and viva[j - 1, i]): liga(X, j, i, j, e, Lu[j], 1., False)
                liga(X, j, i, j, (i + 2) % NU, 2 * Lu[j] * .97, kb, True)
                if j + 2 < NV: liga(X, j, i, j + 2, i, (Lv[j] + Lv[j + 1]) * .97, kb, True)
        if it % 3 == 2:
            for q in range(len(pares)):
                a, b = pares[q, 0], pares[q, 1]; liga(X, a // NU, a % NU, b // NU, b % NU, dmin, .8, True)
        for j in range(jn + 2, NV):                                   # orelha: tufo de braços finos, puxado de leve para o desenho dele
            for i in range(NU):
                for q in range(3): X[j, i, q] += (G[j, i, q] - X[j, i, q]) * kg
        cx = 0.; cy = 0.; cz = 0.                                    # nó: aperta o anel, que anda solto
        for i in range(NU): cx += X[jn, i, 0]; cy += X[jn, i, 1]; cz += X[jn, i, 2]
        cx /= NU; cy /= NU; cz /= NU; sx = (alvo[0] - cx) * .5; sy = (alvo[1] - cy) * .5; sz = (alvo[2] - cz) * .5   # o plástico juntado segura o nó de pé
        for w in range(-1, 2):
            for i in range(NU): X[jn + w, i, 0] += sx; X[jn + w, i, 1] += sy; X[jn + w, i, 2] += sz
        cx += sx; cy += sy; cz += sz
        for w in range(-1, 2):
            for i in range(NU):
                a = X[jn + w, i, 0] - cx; b = X[jn + w, i, 1] - cy; l = math.sqrt(a * a + b * b) + 1e-9
                if l > rn: X[jn + w, i, 0] = cx + a * rn / l; X[jn + w, i, 1] = cy + b * rn / l
        for j in range(NV):
            for i in range(NU):
                d, gx, gy, gz = olha_sdf(D, o, h, X[j, i, 0], X[j, i, 1], X[j, i, 2])
                if d < esp:
                    X[j, i, 0] += gx * (esp - d); X[j, i, 1] += gy * (esp - d); X[j, i, 2] += gz * (esp - d)
                    for q in range(3): A[j, i, q] += (X[j, i, q] - A[j, i, q]) * .25          # atrito
                if X[j, i, 2] < .0008: X[j, i, 2] = .0008; A[j, i, 0] += (X[j, i, 0] - A[j, i, 0]) * .3; A[j, i, 1] += (X[j, i, 1] - A[j, i, 1]) * .3
    for j in range(NV):
        for i in range(NU):
            l = 0.
            for q in range(3): V[j, i, q] = (X[j, i, q] - A[j, i, q]) / dt; l += V[j, i, q] ** 2
            l = math.sqrt(l)
            if l > 1.6:
                for q in range(3): V[j, i, q] *= 1.6 / l
def faz(nome, fator=1.):
    P = TIPOS[nome]; rng = np.random.default_rng(P['seed']); D, o, h = recheio(P, rng); R, H, C = P['R'], P['H'], P['C']; t0 = time.time()
    Lf = C / 2 / math.pi; no = H + R * .30; Ll = (no + R * 1.12); Lo = P['orelha']; Lt = Lf + Ll + Lo; X = None
    for nivel, (NU, NV, n) in enumerate(((96, 80, 420), (192, 160, 260), (384, 320, 130))):
        NU, NV, n = int(NU), int(NV), int(n * fator); s = np.linspace(.004, Lt, NV); u = np.arange(NU) / NU * 2 * math.pi; U, S = np.meshgrid(u, s); alvo0 = (R * .10, -R * .07); jn = int(np.argmin(abs(s - Lf - Ll)))
        Lu = np.minimum(2 * math.pi * s, C) / NU; Lv = np.diff(s)
        if X is None:
            tf, tn = Lf / Lt * .92, (Lf + Ll) / Lt; pr = []
            for t in s / Lt:
                if t < tf: pr.append((t / tf * R * 1.10, .002))
                elif t < tn: q = (t - tf) / (tn - tf); pr.append((max(.018, R * 1.10 * (1 - q ** 3) ** .7), .002 + no * q ** .9))
                else: q = (t - tn) / (1 - tn); pr.append((.016 + .05 * q, no + Lo * q * .85))
            pr = np.array(pr); r0 = pr[:, :1]; z0 = pr[:, 1:]; f = rng.uniform(0, 6.28, 5); N = P['n']
            on = np.cos(N * U + 1.1 * np.sin(2 * U + f[0]) + .8 * np.sin(3 * U + f[1])) + .35 * np.cos((N * 2 - 3) * U + f[2]); so = np.clip((Lu[:, None] * NU / (2 * math.pi * r0)) ** 2 - 1, 0, None); a = np.minimum(r0 / N * np.sqrt(2 * so), r0 * .72) * (z0 > .02)
            rad = np.maximum(r0 + a * on * .8, .003); x, y = rad * np.cos(U), rad * np.sin(U)
            if P['lobos']: l = np.clip((z0 - no) / Lo, 0, 1); y = y * (1 - .75 * l); x = x * (1 + 1.2 * l) + np.sign(np.cos(U) + 1e-6) * .05 * l
            X = np.stack([x, y, z0 + rng.normal(0, .0006, U.shape)], -1)
        else:                                                                                      # dobra a finura e continua
            B = np.zeros((NV, NU, 3)); vi = np.linspace(0, X.shape[0] - 1, NV); a = np.minimum(vi.astype(int), X.shape[0] - 2); fr = (vi - a)[:, None, None]; M = X[a] * (1 - fr) + X[a + 1] * fr
            B[:, ::2] = M; B[:, 1::2] = (M + np.roll(M, -1, 1)) / 2; X = B + rng.normal(0, .00035, B.shape)
        q = np.clip((S - Lf - Ll) / Lo, 0, 1); br = 2 if P['lobos'] else 3; rg = np.random.default_rng(P['seed'] + 7); fz = rg.uniform(0, 6.28); forca = rg.uniform(.62, 1.05, br); setor = ((U + fz) / (2 * math.pi) * br) % 1; ks = (((U + fz) / (2 * math.pi) * br) % br).astype(int); f = forca[ks]
        braco = np.sin(setor * math.pi) ** .45; w = Lo * (.10 + (.95 if P['lobos'] else .72) * q ** .8) * f; r = .0135 + .05 * R * (1 - q) + w * braco * np.clip(q * 5, 0, 1) - .012 * np.clip(q * 5, 0, 1); r = np.maximum(r, .003)
        ac = (ks + .5) / br * 2 * math.pi - fz + (setor - .5) * (2 * math.pi / br) * (1 - .93 * np.clip(q * 3, 0, 1)) + q * (.5 - .9 * f) * 1.4; dobra = .010 * np.clip(q * 4, 0, 1) * np.sin(setor * 2 * math.pi * 7 + 9 * q) + .012 * q * np.sin(9 * q + ks * 2.1 + 4 * setor)
        G = np.stack([alvo0[0] + r * np.cos(ac) - dobra * np.sin(ac), alvo0[1] + r * np.sin(ac) + dobra * np.cos(ac), no + Lo * (q ** .8 * (.62 - .25 * f) + .25 * q * np.sin(setor * 6.28 * 1.5 + ks)*.35) + Lo * (.62 * w / Lo - .80 * (w / Lo) ** 2 * (.7 + .6 * f)) * braco], -1)
        if nivel == 0: X = np.where((np.arange(NV) > jn)[:, None, None], G, X)
        X = np.ascontiguousarray(X); V = np.zeros_like(X); viva = np.ones((NV, NU), bool)
        if nome == 'rasgado':
            r2 = np.random.default_rng(9); de = np.interp(np.arange(NV) / NV * 80, np.arange(80), r2.normal(0, 1, 80)); J, I = np.meshgrid(np.arange(NV) / NV, np.arange(NU) / NU, indexing='ij'); t = (J - .68) / .105
            viva = ~((abs(t) < 1) & (abs(I - .75 - .015 * np.sin(J * 30) - .006 * de[:, None]) < .075 * np.clip(1 - t * t, 0, 1) ** .7))
        alvo = np.array([R * .10, -R * .07, no]); esp = C / NU; dmin = esp * .8; idx = np.arange(NU * NV)
        for k in range(n):
            if k % 4 == 0:
                p = cKDTree(X.reshape(-1, 3)).query_pairs(dmin * 1.25, output_type='ndarray'); a, b = p[:, 0], p[:, 1]; dj = abs(a // NU - b // NU); di = abs(a % NU - b % NU); di = np.minimum(di, NU - di); p = p[((dj > 2) | (di > 2)) & (a // NU > NV // 10)].astype(np.int64)
            passo(X, V, D, o, h, Lu, Lv, viva, jn, .0135 + .05 * R, 1 / 150, 12 if nivel < 2 else 8, P['suga'], (.05, .03, .02)[nivel], np.ascontiguousarray(p.reshape(-1, 2)), dmin, .0016, alvo, G, (.10, .05, .012)[nivel])
        print(nome, NU, NV, 'tempo', round(time.time() - t0), 's caixa', X.reshape(-1, 3).min(0).round(3), X.reshape(-1, 3).max(0).round(3), 'vel', np.linalg.norm(V, axis=-1).mean().round(3), flush=True)
    return dict(X=X.astype('f'), S=s, jn=jn, viva=viva, C=C, Lt=Lt, D=D, o=o, h=h)
if __name__ == '__main__': np.savez_compressed(sys.argv[2], **faz(sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1.))
