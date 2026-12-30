# Nada entra em nada: mede cada coisa solta contra o chão, a parede e as outras. python3 confere_rua.py
import sys, os, json, math; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy, numpy as np; from mathutils import Vector, Quaternion, Matrix; from mathutils.bvhtree import BVHTree; from pinta import SAI
bpy.ops.wm.read_factory_settings(use_empty=True); J = json.load(open(SAI + 'rua.json')); V = lambda p: Vector((p[0], -p[2], p[1]))
def imp(f): a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.normpath(f)); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in a and o.type == 'MESH']
fixo = {}
for f in [k for k in ('chao', 'parede', 'porta', 'pecas') if os.path.exists(SAI + k + '.gltf')]:
    for o in imp(SAI + f + '.gltf'): fixo[o.name] = o
if 'rua-cantina' in SAI: fixo['calcada_do_vizinho'] = next(o for o in imp(SAI.replace('rua-cantina', 'rua-hotel') + 'chao.gltf') if o.name.startswith('calcada'))
def malha(obs, A=Matrix()):
    P, T, k = [], [], 0
    for o in obs: me = o.data; me.calc_loop_triangles(); m = A @ o.matrix_world; c = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', c); m = np.array(m); c = c.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]; t = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', t); P.append(c); T.append(t.reshape(-1, 3) + k); k += len(c)
    return np.concatenate(P), np.concatenate(T)
FX = {n: malha([o]) for n, o in fixo.items() if n != 'folhas_e_mato' and n != 'papeis'}; BF = {n: BVHTree.FromPolygons(p.tolist(), t.tolist()) for n, (p, t) in FX.items()}; un = []
ch = {}; S_ = {o.name: o for o in imp(SAI + 'solto.gltf')}
def mat(u): q = u['quat']; return Matrix.Translation(V(u['pos'])) @ Quaternion((q[3], q[0], -q[2], q[1])).to_matrix().to_4x4() @ Matrix.Scale(u['esc'], 4)
for s in J['soltos']: un += [(s['malha'], *malha([S_[s['malha']]], mat(u) @ S_[s['malha']].matrix_world.inverted())) for u in s['unidades']]
for s in J['de_fora']:
    if s['arquivo'] not in ch: ch[s['arquivo']] = imp(SAI + s['arquivo'])
    l = [o for o in ch[s['arquivo']] if s['malha'] in ('*', 'saco_de_lixo') or o.name == s['malha']]
    for i, u in enumerate(s['unidades']): un.append((s['malha'].replace('*', 'bicicleta') + f'_{i}', *malha(l, mat(u) @ (l[0].matrix_world.inverted() if len(l) == 1 and s['malha'] != '*' else Matrix()))))
def grava(u, A):
    q = A.to_quaternion(); p = A.to_translation(); g = [q.x, q.z, -q.y, q.w]; c = [p.x, p.z, -p.y]; f = lambda v, k: [round(float(x), k) for x in v]; u.update(pos=f(c, 4), quat=f(g, 5), unreal={'pos_cm': f((c[0] * 100, c[2] * 100, c[1] * 100), 2), 'quat': f((-g[0], -g[2], -g[1], g[3]), 5)})
if 'conserta' in sys.argv:      # assenta: inclina até apoiar e encosta no chão de verdade
    CH = [BF[n] for n in ('calcada_e_guia', 'asfalto', 'degrau_toco_boca', 'granito_e_piso', 'soleira_e_pedra', 'calcada_do_vizinho') if n in BF]; US = [(s, u) for g_ in ('soltos', 'de_fora') for s in J[g_] for u in s['unidades']]; caixa = None
    for (s, u), (n, P, T) in zip(US, un):
        pass
    for i, ((s, u), (n, P, T)) in enumerate(zip(US, un)):
        if n.startswith(('gato', 'saco_de_lixo_2', 'Q_caixote_001', 'Q_caixote_002', 'copo_vinho', 'saco_de_pao', 'pingado', 'copo_pingado', 'saco_de_farinha', 'caixa_de_pao', 'pires', 'pao_mordido')): continue
        dentro = n.startswith(('Q_alface', 'Q_mamao', 'Q_tomate_1', 'Q_banana')); AP = CH + ([BVHTree.FromPolygons(q[1].tolist(), q[2].tolist()) for q in un if q[0] == 'caixa_papelao'] if dentro else []) + [BVHTree.FromPolygons(q[1].tolist(), q[2].tolist()) for q in un if n.startswith('Q_radio') and q[0].startswith('cadeira')]; A = Matrix()
        for volta in range(7):
            m = np.array(A); W = P @ m[:3, :3].T + m[:3, 3]; b = W[W[:, 2] < W[:, 2].min() + (.05 if n in ('cavalete', 'bicicleta_0') else .02)]; b = b[:: max(1, len(b) // 1200)]; g = []
            for p in b: z = max((h[0].z for k in AP for h in [k.ray_cast(Vector((p[0], p[1], p[2] + .06)), Vector((0, 0, -1)), 1.)] if h[0]), default=-9); g.append(p[2] - z)
            g = np.array(g); c = W.mean(0)
            if volta < 5 and n in ('cavalete', 'bicicleta_0', 'banquinho', 'balde', 'Q_caixote_0', 'caixa_papelao'):
                k = g < np.percentile(g, 35) + .004; D = np.stack([b[:, 0] - c[0], (b[:, 1] - c[1]) * (0 if n[0] == 'b' and n[1] == 'i' else 1), np.ones(len(b))], -1)[k]; s_ = np.linalg.lstsq(D, g[k], rcond=1e-4)[0] * .7; s_ = np.clip(s_, -.05, .05); R = Matrix.Rotation(math.atan(s_[0]), 4, 'Y') @ Matrix.Rotation(-math.atan(s_[1]), 4, 'X'); A = Matrix.Translation(Vector(c)) @ R @ Matrix.Translation(-Vector(c)) @ A
            else: A = Matrix.Translation((0, 0, -np.sort(g)[0 if n == 'guarda_chuva' else min(2, len(g) - 1)] + .0002)) @ A
        grava(u, A @ mat(u).normalized() if u['esc'] == 1 else A @ mat(u)); m = np.array(A); un[i] = (n, P @ m[:3, :3].T + m[:3, 3], T); BA = A if n == 'banquinho' else None
        if BA:
            for (s2, u2), k in zip(US, range(len(un))):
                if un[k][0] == 'gato': grava(u2, BA @ mat(u2)); un[k] = ('gato', un[k][1] @ m[:3, :3].T + m[:3, 3], un[k][2])
        if n == 'Q_caixote_0':
            for (s2, u2), k in zip(US, range(len(un))):
                if un[k][0].startswith(('Q_caixote_001', 'Q_caixote_002')): grava(u2, A @ mat(u2)); un[k] = (un[k][0], un[k][1] @ m[:3, :3].T + m[:3, 3], un[k][2])
    json.dump(J, open(SAI + 'rua.json', 'w'), ensure_ascii=False, separators=(',', ':'))
chao = [BF[n] for n in BF if n in ('calcada_e_guia', 'asfalto', 'degrau_toco_boca', 'granito_e_piso', 'soleira_e_pedra', 'calcada_do_vizinho')]; B = [BVHTree.FromPolygons(p.tolist(), t.tolist()) for _, p, t in un]
def fundo(P, b):      # quanto um ponto está do lado de dentro da face mais perto; só conta se um raio para os dois lados também acha casca
    d = 0
    for p in P:
        r = b.find_nearest(Vector(p), .05)
        if r[0] and (Vector(p) - r[0]).dot(r[1]) < 0:
            n = r[1]; c, o = 0, Vector(p)
            for _ in range(12):
                h = b.ray_cast(o, Vector((.31, .17, .93)))
                if not h[0]: break
                c += 1; o = h[0] + Vector((.31, .17, .93)) * 1e-5
            if c % 2: d = max(d, r[3])
    return d
for i, (n, P, T) in enumerate(un):
    Pp = P[np.random.default_rng(1).choice(len(P), min(len(P), 6000), replace=False)]; baixo = P[P[:, 2] < P[:, 2].min() + .03]; baixo = baixo[:: max(1, len(baixo) // 1500)]; af, sol = 0, 9
    for p in Pp.tolist() + baixo.tolist():
        z = max((h[0].z for b in chao for h in [b.ray_cast(Vector((p[0], p[1], p[2] + .10)), Vector((0, 0, -1)), 1.)] if h[0]), default=None)
        if z is not None: af = max(af, z - p[2]); sol = min(sol, p[2] - z)
    o = [(m, len(b.overlap(B[i]))) for m, b in BF.items() if m not in ('calcada_e_guia', 'asfalto', 'degrau_toco_boca', 'granito_e_piso', 'soleira_e_pedra', 'calcada_do_vizinho') and b.overlap(B[i])]; e = []
    for j in range(len(un)):
        if j != i and B[i].overlap(B[j]): e.append((un[j][0], round(max(fundo(Pp[:2500], B[j]), 0) * 1000, 1)))
    print(f'{n:18s} afunda {max(af, 0) * 1000:5.1f} mm  folga {sol * 1000:6.1f} mm  fixo {o}  soltos {e}', flush=True)
