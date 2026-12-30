import numpy as np, sys
from malha import *; from fisica import *
for n, p in (('mercado','tm'),('saco30','t30'),('saco100','t100'),('rasgado','tr')):
    G = monta(n, np.load(f'/tmp/w/saco/{p}.npz')); tri = sum(len(f) - 2 for f in G['F']); print(n, 'tri', tri, 'normal média', G['N'].mean((0, 1)).round(2), 'caixa', np.ptp(G['V'], 0).round(3)); salva_n(G['N'], f'/tmp/w/saco/n_{n}.png')
    for to in (None, (1.57, 0, 0), (0, 1.57, 0), (-1.57, 0, 0), (0, -1.57, 0), (.8, .8, 0)):
        s = Saco(n, (0, 0, .30 if to else .1), 0, to); M = Mundo([s]); M.roda_ate(4); z = pele(G, s)[:, 2]; co = G['w'][:, -1] < .4; print('     bojo afunda', round(-z[co].min() * 1000), 'mm, 1% pior', round(-np.percentile(z[co], 1) * 1000)); print('  ', to, 'dorme', s.dormiu and round(s.dormiu, 2), 'malha mais baixa', round(z.min() * 1000, 1), 'mm; pontos a menos de 5 mm', (z < .005).sum(), 'inclinado', round(math.degrees(math.acos(np.clip(s.R[2, 2], -1, 1)))))
