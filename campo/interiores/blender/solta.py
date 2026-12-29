# Solta a mercadoria de uma zona e grava onde parou. python3 solta.py ZONA
import sys, os, json, bpy, bmesh; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mais import *; from planta import *
Z = sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; g = rnd(len(Z) * 31 + ord(Z[0])); K = 10.
S.gravity = (0, 0, -9.81 * K); bpy.ops.rigidbody.world_add(); W = S.rigidbody_world; W.substeps_per_frame = 12; W.solver_iterations = 24; S.render.fps = 60; FR = 420; W.point_cache.frame_end = FR
def corpo(o, ativo, forma, atr, massa=.15):
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(type='ACTIVE' if ativo else 'PASSIVE'); r = o.rigid_body; r.collision_shape = forma; r.use_margin = True; r.collision_margin = .004; r.friction = atr; r.restitution = .02
    if ativo: r.mass = massa; r.linear_damping = .45; r.angular_damping = .45 if Z == 'monte' else 1.0; r.use_deactivation = True; r.deactivate_linear_velocity = 1.1; r.deactivate_angular_velocity = 1.6
    o.select_set(False)
FC = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
def bloco(M_, sx, sy, sz, sobe=False, atr=.9):
    c = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]) * (sx * K, sy * K, sz * K); q = M_.copy(); q.translation *= K; o = poe(malha('b', c, FC, liso=False), M=q); corpo(o, False, 'BOX', 0. if sobe else atr)
    if sobe: o.rigid_body.kinematic = True; o.keyframe_insert('location', frame=170); o.location = o.location + q.to_3x3() @ Vector((0, 0, 1.4 * K)); o.keyframe_insert('location', frame=300)
bloco(T(2.8, -4.3, -.25), 9, 11, .5); bloco(T(-.25, -4.3, 1), .5, 11, 3); bloco(T(2.8, .25, 1), 9, .5, 3); bloco(T(5.95, -4.3, 1), .5, 11, 3); bloco(T(2.8, -8.98, .23), 9, .5, .47); bloco(T(2.8, -9.05, 1.6), 9, .3, 3.2)
def banca(M0, n, alta=True):
    L = n * .46 - .02; x = .40 + L / 2; bloco(M0 @ T(x, -.80, .22), L, .36, .44)
    if alta: bloco(M0 @ T(x, -.33, .37), L, .28, .74)
for M0, n, a in ((B1, 3, 1), (B2, 3, 1), (IA, 4, 1), (IB, 4, 1), (VI, 3, 0)): banca(M0, n, a)
LI = []; cas = {}
def cria(t, n, base, w, d, tam):
    nx, ny = max(1, int(w / tam)), max(1, int(d / tam))
    for i in range(n):
        v = int(g.integers(VAR.get(t, 4)))
        if (t, v) not in cas:
            me = m_melancia(v) if t == 'melancia' else fruta(t, v); m = me.get('n_casca', len(me.vertices)); V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3)[:m]; D = rnd(1).normal(size=(80, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); P = V[np.unique((V @ D.T).argmax(0))]; b = bmesh.new(); [b.verts.new(p * K * 1.004) for p in P]; bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=[x for x in b.verts if not x.link_faces], context='VERTS'); h = bpy.data.meshes.new('h'); b.to_mesh(h); cas[(t, v)] = h
        c, l = i % (nx * ny), i // (nx * ny); p = base @ Vector((((c % nx + .5) / nx - .5) * w * .94, ((c // nx + .5) / ny - .5) * d * .94, 0)); p.z += tam * .55 + l * tam * 1.10; e = g.uniform(0, TAU, 3)
        if t in ('alface', 'repolho'): e = np.array([g.normal() * .25 + base.to_euler().x, g.normal() * .25, e[2]])
        if t in ('couve', 'cheiro'): e = np.array([g.normal() * .3, g.normal() * .15, base.to_euler().z - PI / 2 + g.normal() * .25 + (PI if t == 'couve' and i % 5 == 0 else 0)])
        if t in ('cenoura', 'pepino', 'berinjela'): e = np.array([PI / 2 + g.normal() * .2, 0, base.to_euler().z + (g.random() < .5) * PI + g.normal() * .25 + (PI / 2 if g.random() < .25 else 0)])
        if t == 'abobora': e = np.array([g.normal() * .3, g.normal() * .3, e[2]])
        o = poe(cas[(t, v)], M=T((p.x + g.normal() * (.05 if Z == 'monte' else .002)) * K, (p.y + g.normal() * (.05 if Z == 'monte' else .002)) * K, p.z * K, *e)); corpo(o, True, 'CONVEX_HULL', 1., MASSA.get(t, .15)); LI.append((t, v, o))
for zona, L in CX.items():
    for t, m, n in L:
        bloco(m @ T(0, 0, -.018), CW, CD, .065)
        for sx in (-1, 1): bloco(m @ T(sx * (CW / 2 - .010), 0, CH / 2), .026, CD, CH)
        for sy in (-1, 1): bloco(m @ T(0, sy * (CD / 2 - .010), CH / 2), CW, .026, CH)
        if zona != Z: continue
        for q in (-1, 1): bloco(m @ T(q * (CW / 2 + .012), 0, CH + .70), .05, CD + .08, 1.4, True)
        bloco(m @ T(0, CD / 2 + .010, CH + .70), CW, .05, 1.4, True); bloco(m @ T(0, -CD / 2 - .055, CH + .70), CW, .05, 1.4, True)      # na frente a guia fica para fora: o monte passa da beira
        cria(t, n, m @ T(0, .0, .03), CW - .09, CD - .08, TAM.get(t, .084))
for k, (x, y, r, h, t, n) in SAC.items():
    bloco(T(x, y, h * .36), r * 1.7, r * 1.7, h * .72)
    for i in range(12): a = i * TAU / 12; bloco(T(x + r * math.cos(a), y + r * math.sin(a), h / 2, 0, 0, a), .03, r * .62, h + .02); Z == 'sacos' and bloco(T(x + r * .97 * math.cos(a), y + r * .97 * math.sin(a), h + .71, 0, 0, a), .03, r * .62, 1.4, True)
    if Z == 'sacos': cria(t, n, T(x, y, h * .74), r * 1.15, r * 1.15, TAM.get(t, .084))
x, y, w, d, h = MONTE; bloco(T(x, y, h / 2), w, d, h)
if Z == 'monte':
    for q in (-1, 1): bloco(T(x + q * (w / 2 + .03), y, .9), .05, d, 1.6, True); bloco(T(x, y + q * (d / 2 + .03), .9), w, .05, 1.6, True)
    cria('melancia', 9, T(x + .24, y, h), .82, d, TAM['melancia']); cria('abobora', 6, T(x - .44, y, h), .42, d, TAM['abobora'])
print(Z, len(LI), 'corpos', flush=True); onde = lambda: [o.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world.copy() for _, _, o in LI]
for f in range(1, FR + 1):
    S.frame_set(f)
    if f == FR - 6: antes = onde()
R = []
for (t, v, o), m, a in zip(LI, onde(), antes):
    if (m.translation - a.translation).length > .05: continue
    m.translation /= K; R.append((t, v, [round(x, 5) for r in m for x in r]))
json.dump(R, open(f'/tmp/c/solta_{Z}.json', 'w')); print(Z, 'parados', len(R), 'no chão', sum(m[11] < .1 for _, _, m in R), flush=True)
