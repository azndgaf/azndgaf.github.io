# Ferramentas de interior que servem para qualquer loja nossa: itens, peça solta, parte que mexe, materiais. Usa base.py, canto.py e loja.py da Quitanda.
import sys, os, json, re; AQ = os.path.dirname(os.path.abspath(__file__)); BL = os.path.dirname(AQ); sys.path.insert(0, BL)
from base import *; import bmesh; from mathutils import Euler
os.makedirs('/tmp/c', exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; g = rnd(1964); M = {}; TMP = os.environ.get('KTMP', '/tmp/f/')
_t = open(BL + '/loja.py').read(); exec(compile(_t[_t.index('class It:'):_t.index('ME = {}; FRC')], 'loja:itens', 'exec'), globals())
_c = open(BL + '/canto.py').read(); exec(compile(_c[_c.index('def quina('):_c.index("def imagem(")].replace("MAD = madeira(", "MAD = 0 and madeira(").replace("MAD2 = madeira(", "MAD2 = 0 and madeira(").replace("VERDE = esmalte(", "VERDE = 0 and esmalte(").replace("VERDE2 = esmalte(", "VERDE2 = 0 and esmalte("), 'canto:materiais', 'exec'), globals())
def pe_(n): global PE; PE = n
def cj(m, c): m['cj'] = c; return m
def tab(l, w, h, mt, M_, sem=0, r=.0022, torto=.0012, n_=8, s=2): V, F, U = ripa(l, w, h, r, n_, abs(int(sem)), torto, s); return poe(malha('ripa', V, F, mt, U), M=M_)
def tubo(p, r, mt, n_=6, k=12, nome='tubo'): V, F, U = varre(curvo(p, n_), circ(r, k)); return poe(malha(nome, V, F, mt, U))
def bloco(w, d, h, r, mt, M_, nome='bloco', s=4): V, F, U = almofada(w, d, h, r, s); return poe(malha(nome, V, F, mt, U), M=M_)
def giro(pf, mt, M_, n=32, sua=4, nome='torno'): V, F, U = torno(curvo(pf, sua) if sua else pf, n); return poe(malha(nome, V, F, mt, U), M=M_)
def perfil(p, sec, mt, tampa=True, nome='moldura', cima=(0, 0, 1)): V, F, U = varre(p, sec, tampa=tampa, cima=cima); return poe(malha(nome, V, F, mt, U))
def chapa(w, d, h, r, M_, mt, sem=0, am=.0016):
    V, F, U = almofada(w, d, h, r, 4); me = bpy.data.meshes.new('chapa'); me.from_pydata([tuple(v) for v in V], [], F); b = bmesh.new(); b.from_mesh(me); bmesh.ops.subdivide_edges(b, edges=[e for e in b.edges if e.calc_length() > .12], cuts=6, use_grid_fill=True); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4]); b.to_mesh(me); b.free(); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); q = co - (co.max(0) + co.min(0)) / 2; co += (ondas(co, 5, sem) * am)[:, None] * np.sign(q) * (np.abs(q) > np.array([w, d, h]) * .45); me.vertices.foreach_set('co', co.ravel()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(mt); return poe(me, M=M_)
# ---------- material que lê atlas pronto; o mesmo que vai para a Unreal
def m_atlas(c, cob=False):
    n = Nos('at_' + c); q = n.img(f'{TMP}T_fa_{c}_cor.jpg')[0]; q = n.mist(q, n.n('ObjectInfo').outputs['Color'], 1., 'MULTIPLY') if cob else q; o = n.img(f'{TMP}T_fa_{c}_orm.jpg')[0]; r = n.img(f'{TMP}T_fa_{c}_normal.jpg')[0]
    for i in n.t.nodes:
        if i.type == 'TEX_IMAGE' and '_cor' not in i.image.name: i.image.colorspace_settings.name = 'Non-Color'
    s = n.n('SeparateColor'); n.liga(o, s.inputs[0]); nm = n.n('NormalMap'); nm.uv_map = 'UVMap'; n.liga(r, nm.inputs['Color']); return cj(n.fim(q, s.outputs[1], nm.outputs[0], Metallic=s.outputs[2]), c)
def m_vidro(nome, cor, alfa=.08, rug=.03):      # vidro fino: deixa passar e reflete na beira
    m = bpy.data.materials.new(nome); m.use_nodes = True; T_ = m.node_tree; T_.nodes.clear(); N = T_.nodes.new; L = T_.links.new; o = N('ShaderNodeOutputMaterial'); gl = N('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = rug; t = N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = cor; f = N('ShaderNodeFresnel'); f.inputs[0].default_value = 1.35; k = N('ShaderNodeMixShader'); bf = N('ShaderNodeNewGeometry'); fx = N('ShaderNodeMath'); fx.operation = 'MULTIPLY'; iv = N('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; L(bf.outputs['Backfacing'], iv.inputs[1]); L(f.outputs[0], fx.inputs[0]); L(iv.outputs[0], fx.inputs[1]); L(fx.outputs[0], k.inputs[0]); L(t.outputs[0], k.inputs[1]); L(gl.outputs[0], k.inputs[2]); d = N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = cor; e = N('ShaderNodeMixShader'); e.inputs[0].default_value = alfa; L(k.outputs[0], e.inputs[1]); L(d.outputs[0], e.inputs[2]); L(e.outputs[0], o.inputs[0]); m['cj'] = 'vidro'; m['cor'] = list(cor); m['alfa'] = alfa; m['rug'] = rug; return m
def m_aceso(nome, cor, forca, alb=(.9, .9, .85, 1)): n = Nos('aceso_' + nome); n.b.inputs['Emission Color'].default_value = (*cor, 1); m = n.fim(alb, .3, Emission_Strength=forca); m['cj'] = 'aceso'; m['cor'] = list(cor); m['forca'] = forca; return m
def cola_uv(U, r, gira90=False): u = np.asarray(U, float); u = np.stack([u[:, 1], 1 - u[:, 0]], -1) if gira90 else u; return u * (r[2] - r[0], r[3] - r[1]) + (r[0], r[1])
def folha(k, w, h, M_, uv, mt, cur=.006, e=.0012, nome='papel', gira90=False, nx=8, ny=8):      # papel ou placa: frente para -Y
    V, F, U = grade(nx, ny, lambda s, t: ((s - .5) * w, -e - cur * (1 - t) ** 3 * (.35 + .65 * s), (t - .5) * h)); return poe(malha(nome, V, F, mt, cola_uv(U, uv[k], gira90)), M=M_)
def rotulo(k, r, z0, z1, arco, M_, uv, mt, c0=-PI / 2, n=18, pf=None):      # papel colado em volta; com pf ele segue a barriga da peça
    cs = curvo(pf, 8) if pf is not None else None; i = np.argsort(cs[:, 1]) if pf is not None else None
    def f(s, t): z = z0 + (z1 - z0) * t; a = c0 + (s - .5) * arco; q = (np.interp(z, cs[i, 1], cs[i, 0]) if pf is not None else r) + .0007; return q * np.cos(a), q * np.sin(a), z
    V, F, U = grade(n, 10 if pf is not None else 2, f); return poe(malha('rotulo', V, F, mt, cola_uv(U, uv[k])), M=M_)
def corrente(p, mt, passo=.021, r=.0024):      # elo por elo
    p = curvo(p, 14); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); n = int(s[-1] / passo); a = np.linspace(0, TAU, 17)[:-1]; el = np.stack([.0145 * np.cos(a), .0075 * np.sin(a), 0 * a], -1); el = np.concatenate([el, el[:1]]); V, F, U = varre(el, circ(r, 6), tampa=False); me = malha('elo', V, F, mt, U)
    for i in range(n): c = np.array([np.interp((i + .5) * passo, s, p[:, k]) for k in range(3)]); d = np.array([np.interp((i + .5) * passo + .002, s, p[:, k]) - np.interp((i + .5) * passo - .002, s, p[:, k]) for k in range(3)]); q = Vector(d).to_track_quat('X', 'Z').to_matrix().to_4x4(); poe(me, M=Matrix.Translation(c) @ q @ T(rx=(i % 2) * PI / 2 + g.normal() * .12))
