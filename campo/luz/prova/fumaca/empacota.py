# Transforma a simulação (gas.c) no volume do jogo: 40x40x80 por quadro, densidade e calor em 8 bits, telhas numa textura 3D só, comprimido com gzip.
#   python3 empacota.py chama|motor|jato entrada.raw saida.vol PRIMEIRO QUADROS PULO
import sys, json, gzip, numpy as np
q, e, s, p0, nq, pulo = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
import os; NX = int(os.environ.get('LADO', 80)); NZ = 2 * NX; n = NX * NX * NZ; A = np.memmap(e, np.float32, 'r').reshape(-1, 6, NZ, NX, NX); TX = 8; TY = -(-nq // TX); X, Z = 40, 80; M = NX // X
larg = {'jato': 1.2, 'chama': 3.2, 'motor': 2.8, 'cabine': 3.2, 'coluna': 4.5}.get(q, 2.3); V = np.zeros((Z, TY * X, TX * X, 2), np.uint8); vz = np.zeros(Z); pz = np.zeros(Z); per = []; em = []
red = lambda a: a.reshape(Z, M, X, M, X, M).mean((1, 3, 5))
pico = lambda a: (lambda p: p if q == 'fechado' else .3 * p + .7 * red(a))(a.reshape(Z, M, X, M, X, M).max((1, 3, 5)))      # calor: o pico, para a língua fina não se diluir
D = [red(np.array(A[p0 + i * pulo, 0])) for i in range(nq)]; T = [(pico if q not in ('motor', 'jato', 'coluna') else red)(np.array(A[p0 + i * pulo, 1])) for i in range(nq)]
dm, tm = np.percentile(np.stack(D)[np.stack(D) > .01], 99.8), np.percentile(np.stack(T)[np.stack(T) > .02], 99.9)
b = np.ones(X); b[0] = b[-1] = 0; b[1] = b[-2] = .5; zb = np.ones(Z); zb[0] = 0; zb[-6:] = np.linspace(1, 0, 6); BORDA = zb[:, None, None] * b[None, :, None] * b[None, None, :]
for i in range(nq):
    d, t = np.clip(D[i] / dm, 0, 1) * BORDA, np.clip(T[i] / tm, 0, 1) * BORDA; y, x = i // TX * X, i % TX * X
    V[:, y:y + X, x:x + X, 0] = np.round(np.sqrt(d) * 255); V[:, y:y + X, x:x + X, 1] = np.round(np.sqrt(t) * 255)
    w = red(np.array(A[p0 + i * pulo, 5])); vz += (w * d).sum((1, 2)); pz += d.sum((1, 2)); f = (d * np.clip(T[i] - .9, 0, 9) ** 3).sum((1, 2)) if q not in ('motor', 'jato', 'coluna') else np.zeros(Z); em.append(f.sum()); per.append(f.reshape(8, -1).sum(1))
v = np.where(pz > 1e-3 * pz.max(), vz / np.maximum(pz, 1e-6), 0); v = np.maximum.accumulate(np.where(v > 0, v, .2)); v = np.convolve(np.pad(v, 3, 'edge'), np.ones(7) / 7, 'valid'); dz = larg * 2 / Z; t = np.cumsum(dz / np.maximum(v, .3)); em = np.array(em); per = np.array(per)
gz = gzip.compress(V.tobytes(), 9); open(s, 'wb').write(gz)
json.dump(dict(nx=X, ny=X, nz=Z, tx=TX, ty=TY, quadros=nq, qps=24 / pulo, larg=larg, alto=larg * 2, dmax=round(float(dm), 4), tmax=round(float(tm), 4), tempo=[round(float(a), 3) for a in t[::8]] + [round(float(t[-1]), 3)], fogo=[round(float(a / max(em.mean(), 1e-9)), 3) for a in em], perfil=[[round(float(c / max(l.sum(), 1e-9)), 3) for c in l] for l in per] if q not in ('motor', 'jato', 'coluna') else None), open(s.replace('.vol', '.json'), 'w'))
print(q, V.shape, 'cheio %.1f%%' % (100 * (V[..., 0] > 2).mean()), 'dmax %.2f tmax %.2f' % (dm, tm), 'sobe', np.round(v[::16], 1), 'MB %.2f' % (len(gz) / 1e6))
