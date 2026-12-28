# Fotografa a simulação com luz de seis lados e grava três folhas (webp): luz A (direita, esquerda, cima), luz B (baixo, frente, trás), C (quanto tapa, movimento).
#   python3 folha.py motor|jato|chama entrada.raw PREFIXO PRIMEIRO QUADROS PULO SIGMA
import sys, json, numpy as np, cv2
q, e, s, p0, nq, pulo, sig = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7])
import os; NX = int(os.environ.get('LADO', 80)); NZ = 2 * NX; A = np.memmap(e, np.float32, 'r').reshape(-1, 6, NZ, NX, NX); larg = {'jato': 1.2, 'chama': 3.2, 'motor': 2.8}.get(q, 2.3); h = larg / NX; CX = 8; CY = -(-nq // CX)
dm = json.load(open(s + '.json'))['dmax']; F = [np.zeros((CY * NZ, CX * NX, 3), np.float32) for _ in range(3)]
b = np.ones(NX); b[:6] = np.linspace(0, 1, 6); b[-6:] = b[:6][::-1]; zb = np.ones(NZ); zb[0] = 0; zb[-14:] = np.linspace(1, 0, 14); B = (zb[:, None, None] * b[None, :, None] * b[None, None, :]).astype(np.float32)
def tapa(d, eixo, inv):      # parede entre o ponto e a luz, com espalhamento: a luz passa bem mais do que a reta diz
    x = np.flip(d, eixo) if inv else d; t = np.cumsum(x, eixo) - x * .5; t = np.flip(t, eixo) if inv else t; t = t * h * sig; return .62 * np.exp(-t) + .38 * np.exp(-t * .28)
for i in range(nq):
    k = p0 + i * pulo; d = np.clip(np.array(A[k, 0]) / dm, 0, 1.6) * B; t = np.cumsum(d, 1) - d; T = np.exp(-t * h * sig); a = 1 - np.exp(-d * h * sig); w = T * a; O = w.sum(1); n = np.maximum(O, 1e-4)
    L = [tapa(d, 2, True), tapa(d, 2, False), tapa(d, 0, True), tapa(d, 0, False), tapa(d, 1, False), tapa(d, 1, True)]; L = [(w * l).sum(1) / n for l in L]
    vx, vz = (np.array(A[k, 3]) * w).sum(1) / n, (np.array(A[k, 5]) * w).sum(1) / n; mx, mz = vx * pulo / 24 / larg, vz * pulo / 24 / (2 * larg); m = np.clip(O * 8, 0, 1); g = lambda x: cv2.GaussianBlur(x, (0, 0), 3); mm = g(m) + 1e-3; mx, mz = g(mx * m) / mm, g(mz * m) / mm
    c = [cv2.inpaint((np.clip(np.stack(L[j:j + 3], -1), 0, 1) * 255).astype(np.uint8), (O < .012).astype(np.uint8), 3, cv2.INPAINT_NS).astype(np.float32) / 255 for j in (0, 3)] + [np.stack([O, .502 + mx / .4, .502 + mz / .4], -1)]
    y, x = i // CX * NZ, i % CX * NX
    for f, v in zip(F, c): f[y:y + NZ, x:x + NX] = np.clip(v[::-1], 0, 1)
for k, f in zip('abc', F): cv2.imwrite(f'{s}-{k}.webp', cv2.cvtColor((f * 255 + .5).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_WEBP_QUALITY, 88])
j = json.load(open(s + '.json')); json.dump(dict(cx=CX, cy=CY, quadros=nq, qps=24 / pulo, larg=larg, alto=2 * larg, sig=sig, tempo=j['tempo']), open(s + '-folha.json', 'w')); print(q, 'folha', F[0].shape)
