# Derrama produto no cestão com a física do Blender e grava onde cada um parou.
import bpy, numpy as np; from g import *; from mathutils import Matrix, Vector
def derrama(SM, SL, caixas, unidade):
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; bpy.ops.rigidbody.world_add(); W = S.rigidbody_world; col = bpy.data.collections.new('fis'); S.collection.children.link(col); W.collection = col; W.substeps_per_frame = 12; W.solver_iterations = 30; W.point_cache.frame_end = 170; S.frame_end = 170; g = np.random.default_rng(12); L = []
    def corpo(o, tp, massa=1.): col.objects.link(o) if o.name not in col.objects else 0; b = o.rigid_body; b.type = tp; b.collision_shape = 'BOX'; b.mass = massa; b.friction = .55; b.restitution = .02; b.use_margin = True; b.collision_margin = .0006; b.linear_damping = .1; b.angular_damping = .3
    def bloco(w, d, h, M): me = bpy.data.meshes.new('b'); V = [(x * w / 2, y * d / 2, z * h / 2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; me.from_pydata(V, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); o = bpy.data.objects.new('b', me); S.collection.objects.link(o); o.matrix_world = M; return o
    for i, lista in caixas:
        x, y, a, _ = SL.CEST[i]; B = Matrix(np.array(SL.T(x, y, 0, 0, 0, a)).tolist()); hw, hd = SL.CW / 2 - .004, SL.CD / 2 - .004
        for w, d, h, p in ((.8, .7, .1, (0, 0, SL.CZ0 + .002 - .05)), (.1, .8, 1.6, (-hw - .05, 0, 1.2)), (.1, .8, 1.6, (hw + .05, 0, 1.2)), (.9, .1, 1.6, (0, -hd - .05, 1.2)), (.9, .1, 1.6, (0, hd + .05, 1.2))): corpo(bloco(w, d, h, B @ Matrix.Translation(p)), 'PASSIVE')
        q = [k for k, n in lista for _ in range(n)]; g.shuffle(q)
        for j, k in enumerate(q): s = SM[k]; w, h, d = s['medida_m']; M = B @ Matrix.Translation((((j % 3) - 1) * .17 + g.normal(0, .012), ((j // 3) % 2 - .5) * .19 + g.normal(0, .01), SL.CZ0 + .10 + (j // 6) * .075)) @ Matrix.Rotation(g.uniform(0, 6.28), 4, 'Z') @ Matrix.Rotation(PI2 + g.normal(0, .3), 4, 'X') @ Matrix.Rotation(g.normal(0, .3), 4, 'Y'); o = bloco(w, d, h, M); corpo(o, 'ACTIVE', s['massa_kg']); L.append((o, k))
    for f in range(1, 171): S.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get(); G = np.array([[1., 0, 0], [0, 0, 1], [0, -1, 0]]); n = 0
    for o, k in L:
        M = np.array(o.evaluated_get(dg).matrix_world); R = M[:3, :3]; R = R / np.linalg.norm(R, axis=0)
        if M[2, 3] > SL.CZ1 + .10 or M[2, 3] < SL.CZ0: continue
        SM[k]['unidades'].append(unidade(SM[k], jogo(M[:3, 3]), G @ R @ G.T)); n += 1
    print('derramados', n, 'de', len(L), flush=True)
PI2 = np.pi / 2
