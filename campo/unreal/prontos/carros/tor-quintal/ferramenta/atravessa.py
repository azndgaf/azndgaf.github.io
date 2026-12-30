# Nada atravessa nada: pares de pecas soltas ou que mexem, contra tudo em volta, no carro parado.
import trimesh, numpy as np, sys, itertools, fcl
s = trimesh.load(sys.argv[1], skip_materials=True); G = {}
for n in s.graph.nodes_geometry:
    T, g = s.graph[n]; m = s.geometry[g].copy(); m.apply_transform(T); nome = n.split('_primitive')[0]; G.setdefault(s.graph.transforms.parents.get(n, n) if g not in n and '_primitive' not in n else n, []).append(m)
G = {k: trimesh.util.concatenate(v) for k, v in G.items()}; print(len(G)); O = {}
for k, m in G.items(): b = fcl.BVHModel(); b.beginModel(len(m.vertices), len(m.faces)); b.addSubModel(m.vertices, m.faces); b.endModel(); O[k] = fcl.CollisionObject(b)
B = {k: m.bounds for k, m in G.items()}; R = []
for a, b in itertools.combinations(sorted(G), 2):
    if (B[a][0] > B[b][1]).any() or (B[b][0] > B[a][1]).any(): continue
    r = fcl.CollisionResult(); n = fcl.collide(O[a], O[b], fcl.CollisionRequest(num_max_contacts=3000, enable_contact=True), r)
    if n: p = np.array([c.pos for c in r.contacts]); R.append((n, a, b, p.min(0).round(3).tolist(), p.max(0).round(3).tolist()))
for x in sorted(R, reverse=True)[:80]: print(*x)
