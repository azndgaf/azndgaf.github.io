# Fechadura provisoria, so por fora, nas medidas do alvo da mixa. Troque pela de Materiais: mesmo lugar, mesmo centro.
from monta import *
MET = dict(popular=('latao', 'latao'), apartamento=('aco', 'aco'), blindada=('preto', 'aco'))[QUEM]
def tubo(P, r, m, res=6, bis=5):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = bis; cu.resolution_u = res; s = cu.splines.new('BEZIER'); s.bezier_points.add(len(P) - 1)
    for p, c in zip(s.bezier_points, P): p.co = c; p.handle_left_type = p.handle_right_type = 'AUTO'
    cu.use_fill_caps = True; return de_curva(cu, m)
def de_curva(cu, m):
    o = bpy.data.objects.new('t', cu); CO.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m); o = bpy.data.objects.new('t', me); CO.objects.link(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); return o
def chapa(lacos, esp, bis, m, br=2):
    """chapa plana em (x, z), furada pelos lacos de dentro; face da frente em y = -esp, costas em y = 0"""
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    for P in lacos:
        s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = True
        for k, (a, b) in enumerate(P): s.points[k].co = (a, b, 0, 1)
    cu.extrude = esp / 2 - bis; cu.bevel_depth = bis; cu.bevel_resolution = br; cu.offset = -bis; o = de_curva(cu, m); V = verts(o); poe(o, np.c_[V[:, 0], -V[:, 2] - esp / 2, V[:, 1]]); return o
def ret(w, h, r, n=6, cx=0, cz=0): return [(cx + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * k / n)), cz + sz * (h / 2 - r) + r * math.sin(math.radians(a + 90 * k / n))) for sx, sz, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for k in range(n + 1)]
circ = lambda r, n=28, cx=0, cz=0: [(cx + r * math.cos(2 * math.pi * k / n), cz + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
def furo(f, cz):
    R, w, h = .0088 + f, .0052 + f, .017 + f; return [(R * math.cos(math.radians(-54 + 288 * k / 18)), cz + R * math.sin(math.radians(-54 + 288 * k / 18))) for k in range(19)] + [(-w, cz - h + w)] + [(w * math.cos(math.radians(a)), cz - h + w + w * math.sin(math.radians(a))) for a in range(200, 360, 20)] + [(w, cz - h + w)]
def torno(P, m, n=22, cz=0):
    V = []; F = []
    for r, y in P: V += [(r * math.cos(2 * math.pi * i / n), -y, cz + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    for k in range(len(P) - 1):
        for i in range(n): a, b = k * n + i, k * n + (i + 1) % n; F += [(a, b, b + n), (a, b + n, a + n)]
    c = len(V); V.append((0, -P[-1][1], cz)); F += [((len(P) - 1) * n + i, (len(P) - 1) * n + (i + 1) % n, c) for i in range(n)]; return obj('t', V, F, [m])
def uv_metal(o):
    V = verts(o); F = tris(o); N = normais(V, F); A = np.abs(N); ax = A.argmax(1); P_ = V[F]; uv = np.where((ax == 1)[:, None, None], P_[..., [0, 2]], np.where((ax == 0)[:, None, None], P_[..., [1, 2]], P_[..., [0, 1]])) / .10
    me = o.data; mi = np.empty(len(F), 'i4'); me.loop_triangles.foreach_get('material_index', mi); n = obj(o.name, V, F, list(me.materials), mi, uv.reshape(-1, 2)); nm = o.name; bpy.data.objects.remove(o); n.name = nm; return n
VAO = lambda: mat('vao', cor=(.004, .0035, .003), rug=.8)
def parafuso(m, x, y, z, r=.0042, g=30):
    o = torno([(r, 0), (r, .0006), (r * .8, .0013), (r * .3, .0016)], m, 16); f = caixa('f', (-r * .82, -.0018, -.0005), (r * .82, -.00135, .0005), VAO()); V = verts(f); a = math.radians(g); poe(f, np.c_[V[:, 0] * math.cos(a) - V[:, 2] * math.sin(a), V[:, 1], V[:, 0] * math.sin(a) + V[:, 2] * math.cos(a)]); o = junta('p', [o, f]); poe(o, verts(o) + [x, y, z]); return o
def espelho(nome, dentro=False):
    """a fechadura de Materiais, mais leve; zero no eixo do miolo, na face da porta, igual ao arquivo dela"""
    antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=FECH); bpy.context.view_layer.update(); novos = [o for o in bpy.data.objects if o not in antes]; L = [o for o in novos if o.type == 'MESH']; m = bpy.data.materials.get('fechadura') or L[0].data.materials[0]; m.name = 'fechadura'
    for o in L:
        M = o.matrix_world.copy(); o.parent = None; o.matrix_world = Matrix.Identity(4); o.data.transform(M); o.data.materials.clear(); o.data.materials.append(m); alvo = {'espelho': 1500, 'macaneta': 1000, 'miolo': 420}[o.name.split('.')[0]]
        for u in list(o.data.uv_layers)[1:]: o.data.uv_layers.remove(u)
        o.data.uv_layers[0].name = 'UVMap'; dizima(o, alvo if not dentro else int(alvo * .47))
    for o in novos:
        if o.type != 'MESH': bpy.data.objects.remove(o)
    o = junta(nome, L); quinas(o, 38)
    if dentro:
        V = verts(o); V[:, 1] *= -1; poe(o, V); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); quinas(o, 38)
    return o
def olho_magico(nome):
    a = mat(MET[0], MET[0]); o = uv_metal(junta('o', [torno([(.0115, 0), (.0115, .0016), (.0095, .0028), (.0068, .0028), (.0060, .0012)], a, 24), torno([(.0058, .0012), (.0035, .0021)], mat('vidro_olho', cor=(.01, .012, .014), rug=.06), 20)])); quinas(o, 35); o.name = nome; o.location = (W / 2, -.0002, 1.50); return o
def caixa_trinco(nome):
    """caixa de embutir, testa e as duas linguas, vistas so por fora; origem no centro do espelho, na linha do meio da folha"""
    a = mat('aco', 'aco'); x1 = W - XF; L = [caixa('c', (W - .077 - XF, -.0072, -.080), (x1 - .0032, .0072, .080), a, .0008), caixa('t', (x1 - .0032, -.0110, -.117), (x1 - .0002, .0110, .117), mat(MET[0], MET[0]), .0006), caixa('l', (x1 - .0004, -.0058, -.064), (x1 + .0155, .0058, -.034), mat(MET[1], MET[1]), .0010)]
    V = [(x1 - .0004, -.0055, .040), (x1 - .0004, .0055, .040), (x1 + .0115, .0055, .040), (x1 + .0115, .0035, .040)]; V += [(p[0], p[1], .062) for p in V]; L.append(obj('g', V, [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6), (0, 3, 7), (0, 7, 4), (3, 2, 6), (3, 6, 7), (2, 1, 5), (2, 5, 6), (1, 0, 4), (1, 4, 5)], [mat(MET[1], MET[1])]))
    for z in (-.103, .103): p = parafuso(a, 0, 0, 0, .0036, 60); V = verts(p); poe(p, np.c_[-V[:, 1] + x1 - .0004, V[:, 0], V[:, 2] + z]); L.append(p)
    o = uv_metal(junta(nome, L)); quinas(o, 35); return o
def contratesta(nome):
    """chapinha do batente. origem no parafuso de baixo; plano x = 0, face para -x"""
    a = mat('aco', 'aco'); o = chapa([ret(.0236, .170, .004, 3), ret(.0135, .034, .001, 1, cz=-.049), ret(.0135, .030, .001, 1, cz=.050)], .0017, .0004, a, 1); L = [o, parafuso(a, 0, -.0016, .076, .0036, 20), parafuso(a, 0, -.0016, -.076, .0036, 80)]; o = uv_metal(junta(nome, L)); V = verts(o); poe(o, np.c_[V[:, 1], V[:, 0], V[:, 2]]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); quinas(o, 35); return o
def dobradica(nome, lado):
    a = mat(MET[1], MET[1]); L = []
    for z in ((.25, 1.05, 1.85) if QUEM != 'blindada' else (.22, .80, 1.35, 1.90)):
        for k in range(3):
            if (k == 1) == (lado == 'folha'): o = torno([(.0058, .0), (.0058, .0296)], a, 14); V = verts(o); poe(o, np.c_[V[:, 0] + EIXO[0], V[:, 2] + EIXO[1], -V[:, 1] + z - .045 + .030 * k]); L.append(o)
        x = (-.0012, -.0003) if lado == 'folha' else (-.0028, -.0019); L.append(caixa('p', (x[0], .008, z - .045), (x[1], T + .003, z + .045), a))
    o = uv_metal(junta(nome, L)); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); quinas(o, 35); return o
