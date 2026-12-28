#!/usr/bin/env python3
"""Camadas 14 a 17 (concreto de forma a e b, concreto sujo, concreto de grão fino) e o ruído de três canais, das fotos CC0 que o Materiais escolheu em campo/letreiros/fonte. Mesmo tratamento do assar_tex.py."""
import cv2, numpy as np, os, shutil, json
A = os.path.dirname(os.path.abspath(__file__)); S = A+'/../tex'; F = A+'/../../letreiros/fonte'
lin = lambda a: np.where(a <= .04045, a/12.92, ((a+.055)/1.055)**2.4); sr = lambda a: np.where(a <= .0031308, a*12.92, 1.055*np.power(np.maximum(a, 1e-9), 1/2.4)-.055)
le = lambda p: cv2.resize(cv2.imread(p), (1024, 1024), interpolation=cv2.INTER_AREA)
for i, (n, sat) in enumerate((('forma_a', .6), ('forma_b', .45), ('sujo_c', .6), ('grao_c', .5)), 14):
    c = lin(le(f'{F}/{n}_cor.webp').astype(np.float32)/255); y = c.mean(2, keepdims=True); c = y+(c-y)*sat
    b = np.dstack([cv2.blur(cv2.copyMakeBorder(c[..., k], 256, 256, 256, 256, cv2.BORDER_WRAP), (257, 257))[256:-256, 256:-256] for k in range(3)]); c = c/(b*.6+c.mean((0, 1))*.4); c = c/c.mean((0, 1))*.25
    cv2.imwrite(f'{S}/c{i:02d}.webp', (sr(np.clip(c, 0, 1))*255+.5).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 88])
    nr, d = le(f'{F}/{n}_normal.webp'), le(f'{F}/{n}_dados.webp'); cv2.imwrite(f'{S}/n{i:02d}.webp', np.dstack([d[..., 2], nr[..., 1], nr[..., 2]]), [cv2.IMWRITE_WEBP_QUALITY, 90]); print(n)
r = le(A+'/../../letreiros/tex/ruido.webp'); cv2.imwrite(S+'/n18.webp', r, [cv2.IMWRITE_WEBP_QUALITY, 92])
