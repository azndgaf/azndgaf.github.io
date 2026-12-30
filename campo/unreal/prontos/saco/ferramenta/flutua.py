# Mede quanto cada coisa solta da calçada nasce acima (ou dentro) do chão, na ladeira. Uso: python3 flutua.py
import math, json, numpy as np, trimesh, os, sys
from numba import njit, prange
B = '/home/claude/repo/campo/unreal/prontos/'
@njit(fastmath=True)
def desce(P, A, E1, E2, sobe):  # para cada ponto, distância até a primeira face abaixo (Y para cima)
    o = np.full(len(P), 99.)
    for t in range(len(A)):
        d = E1[t, 0] * E2[t, 2] - E1[t, 2] * E2[t, 0]
        if abs(d) < 1e-14: continue
        x0 = min(0, E1[t, 0], E2[t, 0]) + A[t, 0]; x1 = max(0, E1[t, 0], E2[t, 0]) + A[t, 0]; z0 = min(0, E1[t, 2], E2[t, 2]) + A[t, 2]; z1 = max(0, E1[t, 2], E2[t, 2]) + A[t, 2]
        for i in range(len(P)):
            if P[i, 0] < x0 or P[i, 0] > x1 or P[i, 2] < z0 or P[i, 2] > z1: continue
            px = P[i, 0] - A[t, 0]; pz = P[i, 2] - A[t, 2]; u = (px * E2[t, 2] - pz * E2[t, 0]) / d; v = (pz * E1[t, 0] - px * E1[t, 2]) / d
            if u >= -1e-6 and v >= -1e-6 and u + v <= 1.000001:
                q = P[i, 1] + sobe - (A[t, 1] + u * E1[t, 1] + v * E2[t, 1])
                if q >= 0 and q - sobe < o[i]: o[i] = q - sobe
    return o
C = {}
def le(p):
    p = os.path.normpath(p)
    if p not in C: C[p] = trimesh.load(p, force='scene')
    return C[p]
def tris(s, so=None, sem=()):
    o = []
    for n in s.graph.nodes_geometry:
        if so is not None and n != so and s.graph[n][1] != so: continue
        if n in sem: continue
        T, g = s.graph[n]; o.append(trimesh.transform_points(s.geometry[g].vertices, T)[s.geometry[g].faces])
    return np.concatenate(o) if o else np.zeros((0, 3, 3))
def mat(q, p, e): M = trimesh.transformations.quaternion_matrix([q[3], q[0], q[1], q[2]]); M[:3, :3] *= e; M[:3, 3] = p; return M
def medir(pasta, fixo_extra=()):
    J = json.load(open(B + pasta + '/rua.json')); F = [tris(le(B + pasta + '/' + a)) for a in J.get('fixos', ['chao.gltf', 'parede.gltf', 'pecas.gltf']) if os.path.exists(B + pasta + '/' + a)] + [tris(le(B + a)) for a in fixo_extra]; U = []
    for g in ('soltos', 'de_fora'):
        for s in J.get(g, []):
            sc = le(B + pasta + '/' + s['arquivo'])
            if s['malha'] == '*': T = tris(sc)
            else:
                nn = [n for n in sc.graph.nodes_geometry if n == s['malha'] or sc.graph[n][1] == s['malha']] or [n for n in sc.graph.nodes_geometry if n.startswith(s['malha'])]
                if not nn: print('sem malha', s['malha'], list(sc.graph.nodes_geometry)[:4]); continue
                T = np.concatenate([sc.geometry[sc.graph[n][1]].vertices[sc.geometry[sc.graph[n][1]].faces] for n in nn])
            for u in s['unidades']: U.append((s['malha'] if s['malha'] != '*' else os.path.basename(s['arquivo']), trimesh.transform_points(T.reshape(-1, 3), mat(u['quat'], u['pos'], u.get('esc', 1))).reshape(-1, 3, 3)))
    F = np.concatenate(F); R = []
    for k, (n, T) in enumerate(U):
        P = np.unique(T.reshape(-1, 3).round(5), axis=0); lo, hi = P.min(0), P.max(0); c = np.floor((P[:, [0, 2]] - lo[[0, 2]]) / max(.006, np.ptp(P[:, [0, 2]], axis=0).max() / 45)).astype(int); o = np.lexsort((P[:, 1], c[:, 1], c[:, 0])); pr = np.r_[True, (np.diff(c[o], axis=0) != 0).any(1)]; P = P[o][pr]; P = P[P[:, 1] < lo[1] + .12]
        O = np.concatenate([F] + [t for j, (_, t) in enumerate(U) if j != k]); a, b = O.min(1), O.max(1); O = O[(b[:, 0] > lo[0]) & (a[:, 0] < hi[0]) & (b[:, 2] > lo[2]) & (a[:, 2] < hi[2]) & (a[:, 1] < lo[1] + .15) & (b[:, 1] > lo[1] - .5)]
        d = desce(P, O[:, 0], O[:, 1] - O[:, 0], O[:, 2] - O[:, 0], .02); Q = np.unique(O.reshape(-1, 3).round(4), axis=0); Q = Q[(Q[:, [0, 2]] > lo[[0, 2]]).all(1) & (Q[:, [0, 2]] < hi[[0, 2]]).all(1) & (Q[:, 1] > lo[1] - .03)] * [1, -1, 1]; Q = Q[::max(1, len(Q) // 4000)]; Tn = T[T[:, :, 1].min(1) < lo[1] + .15] * [1, -1, 1]; volta = desce(Q, Tn[:, 0], Tn[:, 1] - Tn[:, 0], Tn[:, 2] - Tn[:, 0], .003).min() if len(Q) else 99.; i = d.argmin(); m = P[:, [0, 2]].mean(0); per = d < 98; ap = P[per & (d < d.min() + .003)][:, [0, 2]]; R.append((n, min(d.min(), volta) * 1000, per.any(), len(ap), np.ptp(ap, axis=0).max() * 100 if len(ap) else 0, P[i].round(2)))
    return R, F
def velhos():  # as peças antigas da Augusta (campo/obra/dados/augusta-formas.json) contra o chão da obra
    J = json.load(open(B + '../../obra/dados/augusta-formas.json')); F = np.concatenate([tris(le(B + '../exporta/obra/' + a)) for a in ('40_chao.gltf', '41_chao.gltf')]); L = {}
    for p in J['pecas']:
        o = J['objetos'][p['f']]; f = o['forma']; x, y, z = p['x'] - 570, p['y'], p['z'] - 20; pts = []
        for c in f.get('capsulas', []): pts += [(c[0], c[1] - c[6], c[2]), (c[3], c[4] - c[6], c[5])]
        for c in f.get('esferas', []): pts.append((c[0], c[1] - c[3], c[2]))
        for k in ('caixas', 'casco', 'cascos'):
            for c in f.get(k, []):
                c = np.array(c, float).ravel()
                if k == 'caixas' and len(c) >= 6: pts += [(c[0] + a * c[3], c[1] - c[4], c[2] + b * c[5]) for a in (-1, 1) for b in (-1, 1)]
        if not pts: L.setdefault(o['tipo'], []).append((p['id'], None, set(f))); continue
        pts = np.array(pts); pts = pts[pts[:, 1] < pts[:, 1].min() + .02]; g = math.radians(p['giro']); P = np.stack([x + pts[:, 0] * math.cos(g) + pts[:, 2] * math.sin(g), y + pts[:, 1], z - pts[:, 0] * math.sin(g) + pts[:, 2] * math.cos(g)], 1); d = desce(P, F[:, 0], F[:, 1] - F[:, 0], F[:, 2] - F[:, 0], .5); d = d[d < 98]
        if len(d): L.setdefault(o['tipo'], []).append((p['id'], d.min() * 1000, d.max() * 1000))
    for t, v in L.items(): print(f'{t:16s}', len(v), 'formas sem conta', sum(q[1] is None for q in v), 'folga menor/maior por peça (mm):', [(q[0].split(':')[-1], round(q[1]), round(q[2])) for q in v if q[1] is not None][:14])
if __name__ == '__main__':
    if 'velhos' in sys.argv: velhos(); sys.exit()
    for p, ex in (('rua', ()), ('rua-hotel', ('rua/vizinho_chao.gltf',)), ('rua-cantina', ())):
        if not os.path.exists(B + p + '/rua.json'): print(p, 'não publicado'); continue
        R, F = medir(p, ex); print('##', p)
        for r in R: print(f'{r[0]:22s} folga {r[1]:8.1f} mm  pontos de apoio {r[3]:4d} em {r[4]:5.1f} cm  {"<<<" if r[1] > 5 or r[1] < -5 else ""}')
    J = tris(le(B + 'rua/chao.gltf')); v = J.reshape(-1, 3); 
    for nome, a, b in (('ladeira ao longo da rua', 2, 1), ): 
        s = v[(v[:, 0] > 4.4) & (v[:, 0] < 5)]; print('ladeira ao longo da calçada %', np.polyfit(s[:, 2], s[:, 1], 1)[0] * 100); s = v[(v[:, 0] > 4.4) & (v[:, 0] < 5.4) & (abs(v[:, 2] - 99) < .3)]; print('caimento para a guia %', np.polyfit(s[:, 0], s[:, 1], 1)[0] * 100)
