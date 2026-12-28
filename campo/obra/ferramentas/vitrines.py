#!/usr/bin/env python3
"""Revela as fotos cruas de vitrines.mjs. python3 vitrines.py PASTA_CRUA [saida] [lado]. Escreve NOME.webp e NOME_z.png (o que se vê) e NOMEb.webp e NOMEb_z.png (o que está atrás do primeiro objeto)."""
import sys, json, glob, os, numpy as np, cv2
P = sys.argv[1]; S = sys.argv[2] if len(sys.argv) > 2 else P; L = int(sys.argv[3]) if len(sys.argv) > 3 else 768
for f in sorted(glob.glob(P + '/*.raw')):
    n = os.path.basename(f)[:-4]; j = json.load(open(f[:-4] + '.json')); m = None
    for g, s in ((f, ''), (f + '2', 'b')):
        a = np.fromfile(g, np.float32).reshape(j['S'], j['S'], 4)[::-1]; c, z = a[..., :3], a[..., 3]
        if m is None: y = c @ np.array([.21, .72, .07], np.float32); m = np.exp(np.mean(np.log(y[y > 1e-4] + 1e-3)))
        c = c * (.27 / m); c = c * (1 + c / 9) / (1 + c * .55); c = cv2.resize(c, (L, L), interpolation=cv2.INTER_AREA); z = cv2.resize(z, (L, L), interpolation=cv2.INTER_NEAREST)
        o = np.where(c <= .0031308, c * 12.92, 1.055 * np.power(np.maximum(c, 1e-9), 1 / 2.4) - .055).clip(0, 1); o = (o * 255 + .5).astype(np.uint8)[..., ::-1]; b = cv2.GaussianBlur(o, (0, 0), .8); o = cv2.addWeighted(o, 1.35, b, -.35, 0)
        cv2.imwrite(f'{S}/{n}{s}.webp', o, [cv2.IMWRITE_WEBP_QUALITY, 86 if not s else 78]); cv2.imwrite(f'{S}/{n}{s}_z.png', (z * 255 + .5).astype(np.uint8))
    print(n, os.path.getsize(f'{S}/{n}.webp') // 1024, 'KB')
