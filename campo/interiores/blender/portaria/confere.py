# Nada entra em nada: cada solto e cada coisa que mexe contra o resto. python3 confere.py
import bpy, pickle, numpy as np; from mathutils.bvhtree import BVHTree
R, PIV, INFO, *_ = pickle.load(open('/tmp/p/portaria.pkl', 'rb')); G = {}
for g, ms in R.items():
    V, F, k = [], [], 0
    for m, q in ms.items(): V.append(q[0]); F.append(q[5] + k); k += len(q[0])
    V, F = np.concatenate(V), np.concatenate(F); G[g] = (V, F, BVHTree.FromPolygons(V.tolist(), F.tolist()))
n = 0; L = list(G)
for i, a in enumerate(L):
    for b in L[i + 1:]:
        A, B = G[a][0], G[b][0]
        if (A.min(0) > B.max(0)).any() or (B.min(0) > A.max(0)).any(): continue
        o = G[a][2].overlap(G[b][2])
        if o: f = G[b if not b.startswith('fixo') else a]; j = 1 if not b.startswith('fixo') else 0; c = f[0][f[1][[q[j] for q in o]]].reshape(-1, 3); print(a, 'x', b, len(o), 'onde', c.min(0).round(2), c.max(0).round(2)); n += 1
for g in L:      # boiando?
    if INFO.get(g, {}).get('solto') and not INFO[g].get('preso'):
        V = G[g][0]; z = V[:, 2].min(); p = V[V[:, 2] < z + .004]; d = [h[3] for v in p[:: max(1, len(p) // 40)] for h in [min((G[b][2].ray_cast((v[0], v[1], v[2] + .002), (0, 0, -1)) for b in L if b != g), key=lambda h: h[3] if h[0] else 9)] if h[0]]; d and min(d) > .008 and print('boiando', g, round((min(d) - .002) * 1000, 1), 'mm')
print(n, 'encontros')
