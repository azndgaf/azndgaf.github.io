# Monta as tres portas, fase por fase, e grava um GLB por porta.   python3 monta.py popular|apartamento|blindada
from base import *
import peles as P
QUEM = sys.argv[1] if len(sys.argv) > 1 else 'popular'
bpy.ops.wm.read_factory_settings(use_empty=True); CO = bpy.context.scene.collection
W, H = .80, 2.10; T = dict(popular=.035, apartamento=.040, blindada=.056)[QUEM]; zL = 1.0; ZC = .948; MZ = .070 if QUEM == 'popular' else .085; XF = W - (.055 if QUEM != 'blindada' else .062)
FECH = (os.environ.get('FECHADURAS') or os.path.abspath(AQ + '/../../fechadura')) + '/fechadura-' + dict(popular='comum', apartamento='reforcada', blindada='multiponto')[QUEM] + '.glb'   # a de Materiais
FASES = dict(blindada=['inteira', 'marcada', 'castigada']).get(QUEM, ['inteira', 'marcada', 'lascada', 'aberta'])
JAN = P.JAN; BY = T + .004; EIXO = np.array([-.0015, BY + .0063, 0.])                    # BY = face de dentro do batente
RZ = (.50, 1.50); RX = dict(popular=W - .108, apartamento=W - .180, blindada=W)[QUEM]; JZ = (.66, 1.40)
bpy.ops.import_scene.gltf(filepath=FECH); [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]   # ja cria o no de oclusao do glTF
# ---------- materiais
def mat(n, tex=None, cor=None, rug=.5, met=0., forca=1.):
    m = bpy.data.materials.get(n)
    if m: return m
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    if tex:
        def im(s, nc):
            i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f'{TMP}/{tex}_{s}.jpg', check_existing=True); i.image.name = f'{tex}_{s}'
            if nc: i.image.colorspace_settings.name = 'Non-Color'
            return i
        t.links.new(im('cor', 0).outputs[0], b.inputs['Base Color']); o = im('orm', 1); s = t.nodes.new('ShaderNodeSeparateColor'); t.links.new(o.outputs[0], s.inputs[0]); t.links.new(s.outputs[1], b.inputs['Roughness']); t.links.new(s.outputs[2], b.inputs['Metallic'])
        g = bpy.data.node_groups['glTF Material Output']
        gn = t.nodes.new('ShaderNodeGroup'); gn.node_tree = g; t.links.new(s.outputs[0], gn.inputs['Occlusion']); n_ = t.nodes.new('ShaderNodeNormalMap'); n_.inputs[0].default_value = forca; t.links.new(im('normal', 1).outputs[0], n_.inputs[1]); t.links.new(n_.outputs[0], b.inputs['Normal'])
    else: b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = met
    return m
# ---------- UV por lugar
def uv_jan(V, eixo='f'): x = V[..., 0] if eixo == 'f' else W + V[..., 1]; return np.stack([(x - JAN[0]) / (JAN[1] - JAN[0]), (V[..., 2] - JAN[2]) / (JAN[3] - JAN[2])], -1)
def uv_base(V, eixo='f', lado=1): x = {'f': V[..., 0], 'b': W - V[..., 0], 'e': .80 + V[..., 1]}[eixo]; return np.stack([x / P.DOM[1], V[..., 2] / H], -1)
def uv_cru(V, N, d=(0, 0)):
    k = np.abs(N[:, 0]) > np.abs(N[:, 1]); u = np.where(k[:, None], V[..., 1], V[..., 0]); return np.stack([u / .10 + d[0], V[..., 2] / .40 + d[1]], -1)
def normais(V, F): n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
CRUS = dict(popular=['miolo'], apartamento=['miolo', 'borda', 'chapa']).get(QUEM, [])
def nomes_mat(fase): return [('folha', 'folha'), ('fecho_' + fase, 'fecho_' + fase)] + ([('fundo_' + fase, 'fundo_' + fase)] if fase in ('lascada', 'aberta') else []) + [(c, c) for c in CRUS]
# ---------- folha fora da zona que racha
def perfil():
    """altura da frente (m, para dentro) em funcao da distancia para dentro da almofada"""
    if QUEM == 'blindada': return [(0, 0), (.0016, .0022), (.0050, .0022), (.0066, 0)]   # friso fresado na chapa
    return [(0, 0), (.0015, .0035), (.009, .0065), (.0095, .0105), (.022, .0105), (.034, .0050), (.036, .0046)]
ALM = [(.108, .352, .20, .86), (.448, .692, .20, .86), (.108, .352, 1.10, 1.98), (.448, .692, 1.10, 1.98)] if QUEM == 'popular' else [(.085, .645, .15, .66), (.085, .645, .74, 1.36), (.085, .645, 1.44, 1.95)] if QUEM == 'blindada' else []
def fundura(x, z):
    d = 0.
    for a, b, c, e in ALM:
        q = min(x - a, b - x, z - c, e - z)
        if q > 0: d = np.interp(q, *zip(*perfil()))
    return d
def folha_base(fase, buraco, afunda=None):
    q = [p for p, _ in perfil()]; X = {0, W, JAN[0], RX}; Z = {0, H, JAN[2], JAN[3], *RZ}
    for a, b, c, e in ALM: X |= {a + d for d in q} | {b - d for d in q}; Z |= {c + d for d in q} | {e - d for d in q}
    if afunda is not None: X |= set(np.linspace(JAN[0], W, 34)); Z |= set(np.linspace(JAN[2], JAN[3], 60)); X |= set(np.arange(.545, .775, .0052)); Z |= set(np.arange(.575, .965, .0068))
    u = lambda S: (lambda L: np.array([v for i, v in enumerate(L) if i == 0 or v - L[i - 1] > 1e-6]))(sorted(round(s, 6) for s in S)); X, Z = u(X), u(Z); nx, nz = len(X), len(Z)
    D = np.array([[fundura(x, z) for x in X] for z in Z]); xx, zz = np.meshgrid(X, Z); d2 = D if afunda is None else D + afunda(xx, zz); Vf = np.stack([xx, d2, zz], -1).reshape(-1, 3); Vb = np.stack([xx, T - D, zz], -1).reshape(-1, 3); V = np.concatenate([Vf, Vb]); F = []; L = []
    ix = lambda i, j, s=0: s * nx * nz + j * nx + i
    for j in range(nz - 1):
        for i in range(nx - 1):
            cx, cz = (X[i] + X[i + 1]) / 2, (Z[j] + Z[j + 1]) / 2
            if buraco and cx > RX and RZ[0] < cz < RZ[1]: continue
            a, b, c, d = D[j, i], D[j, i + 1], D[j + 1, i + 1], D[j + 1, i]; diag = abs(a - c) <= abs(b - d); q_ = [(0, 1, 2), (0, 2, 3)] if diag else [(0, 1, 3), (1, 2, 3)]
            for s in (0, 1):
                v = [ix(i, j, s), ix(i + 1, j, s), ix(i + 1, j + 1, s), ix(i, j + 1, s)]
                for t in q_: F.append([v[k] for k in (t if s == 0 else t[::-1])]); L.append('fb'[s])
    def borda(P0, P1, l): F.extend([[P0[0], P1[0], P1[1]], [P0[0], P1[1], P0[1]]]); L.extend([l, l])
    for j in range(nz - 1):
        if not (buraco and RZ[0] < (Z[j] + Z[j + 1]) / 2 < RZ[1]): borda((ix(nx - 1, j), ix(nx - 1, j + 1)), (ix(nx - 1, j, 1), ix(nx - 1, j + 1, 1)), 'e')
        borda((ix(0, j, 1), ix(0, j + 1, 1)), (ix(0, j), ix(0, j + 1)), 'h')
    for i in range(nx - 1): borda((ix(i, nz - 1), ix(i + 1, nz - 1)), (ix(i, nz - 1, 1), ix(i + 1, nz - 1, 1)), 't'); borda((ix(i, 0, 1), ix(i + 1, 0, 1)), (ix(i, 0), ix(i + 1, 0)), 't')
    return V, np.array(F), np.array(L)
def veste_folha(o, L, fase, tem_fundo):
    """material e UV da folha plana"""
    V = verts(o); F = tris(o); C = V[F].mean(1); mi = np.zeros(len(F), 'i4'); uv = uv_base(V[F]); jan = (C[:, 0] > JAN[0]) & (C[:, 2] > JAN[2]) & (C[:, 2] < JAN[3]) & (fase != 'inteira')
    for l, e in (('b', 'b'), ('e', 'e'), ('h', 'e'), ('t', 'f')): uv[L == l] = uv_base(V[F[L == l]], e)
    k = jan & (L == 'f'); uv[k] = uv_jan(V[F[k]]); mi[k] = 1; k = jan & (L == 'e'); uv[k] = uv_jan(V[F[k]], 'e'); mi[k] = 1
    if tem_fundo: k = jan & (L == 'b'); uv[k] = uv_jan(V[F[k]]); mi[k] = 2
    return mi, uv
# ---------- rachadura -> malha
def campo_em(g, f, Pt): return nd.map_coordinates(np.broadcast_to(f, g.n), ((Pt - g.a) / g.d).T, order=1, mode='nearest')
def leva(g, f, ida, volta=9):
    """campo da peca depois de andar: procura de onde veio cada ponto"""
    G_ = np.stack(np.broadcast_arrays(g.x, g.y, g.z), -1).reshape(-1, 3).astype('f8'); f = np.array(np.broadcast_to(f, g.n), 'f4'); z = np.where((f < .004).any((0, 1)))[0]; z0, z1 = g.a[2] + g.d[2] * (z.min() - 3), g.a[2] + g.d[2] * (z.max() + 3); k = (G_[:, 2] > z0 - .02) & (G_[:, 2] < z1 + .02); Q = G_[k]; O_ = Q.copy()
    for _ in range(volta): O_ += .9 * (Q - ida(O_))
    r = np.full(len(G_), .02, 'f4'); r[k] = nd.map_coordinates(f, ((O_ - g.a) / g.d).T, order=1, mode='nearest'); return r.reshape(g.n)
def bloco(g, a, b, M=None, ida=None):
    """caixa a..b (com a pose M, 4x4) como campo"""
    G_ = np.stack(np.broadcast_arrays(g.x, g.y, g.z), -1).reshape(-1, 3).astype('f8'); G_ = G_ if ida is None else ida(G_)
    if M is not None: R = np.array(M.inverted()); G_ = G_ @ R[:3, :3].T + R[:3, 3]
    q = np.maximum(np.array(a) - G_, G_ - np.array(b)); return (np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)).reshape(g.n).astype('f4')
def cava(o, blocos):
    for a, b, *r in blocos:
        c = caixa('corte', a, b, mat('vao', cor=(.004, .0035, .003), rug=.8)) if not r else None
        if r: bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=r[0], depth=T + .02, location=(a[0], T / 2, a[2]), rotation=(math.pi / 2, 0, 0)); c = bpy.context.object; c.data.materials.append(mat('vao', cor=(.004, .0035, .003), rug=.8))
        m = o.modifiers.new('b', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.solver = 'EXACT'; m.object = c; m.material_mode = 'TRANSFER'; bpy.context.view_layer.update(); aplica(o); bpy.data.objects.remove(c)
    me = o.data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); quinas(o, 28); return o
def peca(nome, g, f, S, alvo, veste, fase):
    r = g.malha(f); o = obj(nome, *r); limpa(o); V = verts(o)
    for ax, v in ((1, 0), (1, T), (0, W)) if veste == 'folha' else ((0, W + .003), (1, BY)): k = np.abs(V[:, ax] - v) < .00025; V[k, ax] = v
    poe(o, V); dizima(o, alvo); V = verts(o); F = tris(o); N = normais(V, F); C = V[F].mean(1); fora = (np.abs(campo_em(g, S, C)) < .0005) & (np.abs(campo_em(g, S, V[F].reshape(-1, 3))).reshape(-1, 3).max(1) < .0007); cru = ~fora
    M = nomes_mat(fase) if veste == 'folha' else [('batente_' + fase, 'batente_' + fase), ('miolo', 'miolo')]; idx = {n: i for i, (n, _) in enumerate(M)}; h = abs(hash_(nome)); uv = uv_cru(V[F], N, ((h % 97) / 97, (h % 89) / 89)); mi = np.full(len(F), idx['miolo'])
    if veste == 'folha':
        if QUEM == 'apartamento': mi[C[:, 0] > W - .030] = idx['borda']; mi[(C[:, 1] < .0045) | (C[:, 1] > T - .0045)] = idx['chapa']
        fr = fora & (N[:, 1] < -.5); tr = fora & (N[:, 1] > .5); te = fora & ~fr & ~tr; jan = (C[:, 2] > JAN[2]) & (C[:, 2] < JAN[3])
        mi[fr | te] = idx['fecho_' + fase]; uv[fr] = uv_jan(V[F[fr]]); uv[te] = uv_jan(V[F[te]], 'e'); mi[tr] = idx['fundo_' + fase]; uv[tr] = uv_jan(V[F[tr]])
    else: mi[fora] = 0; uv[fora] = uv_bat(V[F[fora]], N[fora])
    m2 = obj(nome, V, F, [mat(a, b) for a, b in M], mi, uv.reshape(-1, 2)); bpy.data.objects.remove(o); m2.name = nome; quinas(m2, 48); return m2
def hash_(s): return sum((i + 1) * 131 ** (i % 4) * ord(c) for i, c in enumerate(s))
UB = (.10, .60, 1.50)       # batente: largura desdobrada, z0, z1
def uv_bat(V, N): s = np.where((np.abs(N[:, 0]) > .6)[:, None], np.clip(V[..., 1] + .004, 0, .048), .050 + np.clip(V[..., 0] - W, 0, .048)); return np.stack([s / UB[0], (V[..., 2] - UB[1]) / (UB[2] - UB[1])], -1)
