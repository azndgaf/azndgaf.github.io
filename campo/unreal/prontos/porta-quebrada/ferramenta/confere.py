# Nada atravessa nada: cruza a malha de cada par de pecas do GLB, fase por fase, e mede quanto entra.   python3 confere.py porta-x.glb
import bpy, sys, os, numpy as np, trimesh; from scipy.spatial import cKDTree
arq = sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=arq); bpy.context.view_layer.update(); ID = os.path.basename(arq)[6:-4]; TOT = 0
def malha(o): o.data.calc_loop_triangles(); V = np.array([tuple(o.matrix_world @ v.co) for v in o.data.vertices]); return V, np.array([t.vertices[:] for t in o.data.loop_triangles])
for r in [o for o in bpy.data.objects if o.type == 'EMPTY' and o.name.startswith(ID + '_')]:
    O = {o.name: malha(o) for o in r.children_recursive if o.type == 'MESH'}; M = trimesh.collision.CollisionManager(); [M.add_object(n, trimesh.Trimesh(*v, process=False)) for n, v in O.items()]; _, C = M.in_collision_internal(return_data=True); P = {}
    for c in C: P.setdefault(tuple(sorted(c.names)), []).append(c)
    pares = {}
    for (a, b), L in P.items():
        # so conta cruzamento de verdade: os vertices de um triangulo ficam dos dois lados do outro, com folga de 0,15 mm
        fundo = 0; n = 0; onde = []; vistos = set()
        for c in L:
            ia, ib = c.index(a), c.index(b)
            if (ia, ib) in vistos: continue
            vistos.add((ia, ib)); A = O[a][0][O[a][1][ia]]; B = O[b][0][O[b][1][ib]]; d = []
            for X, Y in ((A, B), (B, A)): nn = np.cross(Y[1] - Y[0], Y[2] - Y[0]); nn = nn / (np.linalg.norm(nn) + 1e-15); s = (X - Y[0]) @ nn; d.append(min(max(s.max(), 0), max(-s.min(), 0)))
            q = min(d)
            if q > .00015: n += 1; fundo = max(fundo, q); onde.append(A.mean(0))
        if n: pares[(a, b)] = (n, fundo, np.percentile(onde, (5, 95), axis=0).round(3).tolist())
    zmin = min(v[0][:, 2].min() for v in O.values()); TOT += len(pares); print(f'{r.name}: {len(O)} pecas, {sum(len(v[1]) for v in O.values())} triangulos, {len(pares)} pares que se cruzam, ponto mais baixo {zmin*1000:.1f} mm')
    for (a, b), (n, f, on) in sorted(pares.items(), key=lambda q: -q[1][0]): print('    ', a, 'x', b, n, 'triangulos, ate', round(f * 1000, 1), 'mm', on)
print(ID, 'TOTAL', TOT)
