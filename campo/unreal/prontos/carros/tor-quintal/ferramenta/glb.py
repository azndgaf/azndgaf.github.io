# Junta malhas e atlas num GLB, com um no por peca que mexe e o resto fundido por atlas.
import bpy, numpy as np, pickle, sys, os
from mathutils import Matrix
import pecas; from pecas import P; from sdf import quadro; import pinta
S = '/tmp/tq/sai/'; MT = {}
def limpa_(): bpy.ops.wm.read_factory_settings(use_empty=True); MT.clear()
def mat(a, dupla=False):
    if a in MT: return MT[a]
    m = bpy.data.materials.new('M_tq_' + a); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; m.use_backface_culling = not dupla
    if a == 'vidros':
        n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(f'{S}vidros_cor.png'); t.links.new(n.outputs[0], b.inputs['Base Color']); t.links.new(n.outputs[1], b.inputs['Alpha']); o = t.nodes.new('ShaderNodeTexImage'); o.image = bpy.data.images.load(f'{S}vidros_orm.jpg'); o.image.colorspace_settings.name = 'Non-Color'; s = t.nodes.new('ShaderNodeSeparateColor'); t.links.new(o.outputs[0], s.inputs[0]); t.links.new(s.outputs[1], b.inputs['Roughness']); m.surface_render_method = 'BLENDED'; m.use_backface_culling = False; MT[a] = m; return m
    if a == 'radio_tela':
        n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load('/tmp/tq/radio/T_tq_radio_liga_ultima.png'); n.image.name = 'T_tq_radio_liga_ultima'; n.extension = 'EXTEND'; t.links.new(n.outputs[0], b.inputs['Base Color']); t.links.new(n.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.; b.inputs['Roughness'].default_value = .35; b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat Roughness'].default_value = .06; MT[a] = m; return m
    if a == 'radio_vidro':
        n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load('/tmp/tq/radio/T_tq_radio_vidro.png'); n.image.name = 'T_tq_radio_vidro'; n.extension = 'EXTEND'; t.links.new(n.outputs[0], b.inputs['Base Color']); t.links.new(n.outputs[1], b.inputs['Alpha']); b.inputs['Roughness'].default_value = .12; m.surface_render_method = 'BLENDED'; MT[a] = m; return m
    if a.startswith('lata'): b.inputs['Coat Weight'].default_value = 0.
    if a == 'vidro': b.inputs['Base Color'].default_value = (.8, .85, .85, 1); b.inputs['Roughness'].default_value = .04; b.inputs['Alpha'].default_value = .10; m.surface_render_method = 'BLENDED'; MT[a] = m; return m
    def im(s, dados):
        n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(f'{S}{a}_{s}.jpg'); n.image.name = f'T_tq_{a}_{s}'; n.interpolation = 'Cubic' if False else 'Linear'
        if dados: n.image.colorspace_settings.name = 'Non-Color'
        return n
    t.links.new(im('cor', 0).outputs[0], b.inputs['Base Color']); n = t.nodes.new('ShaderNodeNormalMap'); t.links.new(im('normal', 1).outputs[0], n.inputs['Color']); t.links.new(n.outputs[0], b.inputs['Normal']); s = t.nodes.new('ShaderNodeSeparateColor'); t.links.new(im('orm', 1).outputs[0], s.inputs[0]); t.links.new(s.outputs[1], b.inputs['Roughness']); t.links.new(s.outputs[2], b.inputs['Metallic'])
    g = bpy.data.node_groups.get('glTF Material Output')
    if g is None: g = bpy.data.node_groups.new('glTF Material Output', 'ShaderNodeTree'); g.interface.new_socket('Occlusion', in_out='INPUT', socket_type='NodeSocketFloat')
    gn = t.nodes.new('ShaderNodeGroup'); gn.node_tree = g; t.links.new(s.outputs[0], gn.inputs['Occlusion'])
    if os.path.exists(f'{S}{a}_brilho.jpg'): t.links.new(im('brilho', 0).outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.
    MT[a] = m; return m
def obj(n, V, F, N, UV, m):
    assert F.min() >= 0 and F.max() < len(V) == len(N), (n, F.min(), F.max(), len(V), len(N))
    ruim = ~np.isfinite(N).all(1) | (np.linalg.norm(N, axis=1) < .1); N = N.copy(); N[ruim] = (0, 0, 1); r_ = ((F[:, 0] == F[:, 1]) | (F[:, 1] == F[:, 2]) | (F[:, 0] == F[:, 2])).sum(); print(n, len(V), len(F), ruim.sum(), r_, flush=True) if ruim.any() or r_ or os.environ.get('FALA') else None
    me = bpy.data.meshes.new(n); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype('f4').ravel()); me.loops.add(len(F) * 3); me.loops.foreach_set('vertex_index', F.astype('i4').ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(len(F), dtype='i4') * 3)
    if UV is not None: l = me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv', UV[F].astype('f4').ravel())
    me.materials.append(m); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.normals_split_custom_set_from_vertices(N.tolist()); o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); return o
EIXOS = {}
def dono(q, i):
    n = q['nome']; s = 'ed'[min(i, 1)] if q['inst'] else 'e'; no = q.get('no')
    if q['atlas'] == 'roda':
        if n == 'pinca_freio': return None
        k = i + (2 if n == 'tambor_freio' else 0); return ('roda_f_e', 'roda_f_d', 'roda_t_e', 'roda_t_d')[k]
    if no:
        if no.startswith('capo'): return 'capo'
        if no.startswith(('tampa', 'vidro_t', 'emblema_t', 'placa_t')) or n == 'emblema_tampa': return 'tampa'
        if no.startswith('porta_'): return no
        for a, b in (('vidro_l0', 'porta_f'), ('vidro_l1', 'porta_f'), ('vidro_l2', 'porta_t'), ('vidro_l3', 'porta_t'), ('retrovisor', 'porta_f')):
            if no.startswith(a): return b + no[-2:]
        if no == 'ventoinha': return 'ventoinha'
        return None
    if n.startswith(('porta_f_', 'porta_t_')): return n[:7] + '_' + s
    if n == 'flanela': return 'porta_f_e'
    if n.startswith('tampao'): return 'tampao_eixo'
    return None
def eixos():
    import portas as pt
    for k in 'ft':
        for s, g in (('e', 1), ('d', -1)): v = pt.PV[k]; EIXOS[f'porta_{k}_{s}'] = pecas.T_(g * v[0], v[1], v[2])
    import rodas, cofre as cf
    for n, M in zip(('roda_f_e', 'roda_f_d', 'roda_t_e', 'roda_t_d'), rodas.RODA): EIXOS[n] = M
    EIXOS['capo'] = pecas.T_(0, -1.0061, .9256); EIXOS['tampa'] = pecas.T_(0, 1.186, 1.357); EIXOS['ventoinha'] = quadro((.08, -1.582, .56), (0, 1, 0))
    EIXOS['tampao_eixo'] = pecas.T_(0, 1.318, .982)
def monta(mexe, grupos, raiz='tor_quintal'):
    """mexe: prefixos que viram no proprio; grupos: funcao nome -> nome da malha fundida"""
    pinta.mundo(); feito = {}; junta = {}
    for q in P:
        if 'Vu' not in q:
            a = pickle.load(open(f"{S}{q['atlas']}.pkl", 'rb')) if q['atlas'] not in feito and q['atlas'] != 'vidro' else feito.get(q['atlas'], [])
            if q['atlas'] not in feito: feito[q['atlas']] = {k['nome']: k for k in a} if a else {}
            k = feito[q['atlas']].get(q['nome']); q.update(k if k else dict(Vu=q['V'], Nu=q['N'], Fu=q['F'], UV=np.zeros((len(q['V']), 2), 'f4')))
    nos = {}; eixos(); usados = {dono(q, i) for q in P for i in range(len(q['inst'] or [1]))} - {None}
    for n in sorted(usados): nos[n] = (bpy.data.objects.new(n, None), EIXOS[n], None); bpy.context.scene.collection.objects.link(nos[n][0])
    for q in P:
        solto = any(__import__('fnmatch').fnmatch(q['nome'], m) for m in mexe)
        for i, M in enumerate([q['B'] @ M for M in q['inst']] if q['inst'] else [q['W']]):
            esp = np.linalg.det(M[:3, :3]) < 0
            if solto:
                dn = dono(q, i); n = q['nome'].replace(dn[:7], dn) if dn and dn.startswith('porta') and q['nome'].startswith('porta') else q['nome'] + (f'_{i + 1}' if q['inst'] else ''); V, F, N = q['Vu'], q['Fu'], q['Nu']; Mo = M.copy(); sc = np.cbrt(abs(np.linalg.det(M[:3, :3]))); Mo[:3, :3] /= sc; V = V * sc
                if esp: Mo[:3, 0] *= -1; V = V * [-1, 1, 1]; N = N * [-1, 1, 1]; F = F[:, ::-1]
                o = obj(n, V, F, N, q['UV'], mat(q['atlas'], q['atlas'] in ('vidro', 'vidros'))); nos[n] = (o, Mo, q['pai'] if q['pai'] in nos else dn)
            else:
                pai = q['pai'] if q['pai'] and q['pai'] in nos else dono(q, i); B = nos[pai][1] if pai else np.eye(4); L = np.linalg.inv(B) @ M; V = q['Vu'] @ L[:3, :3].T + L[:3, 3]; N = q['Nu'] @ np.linalg.inv(L[:3, :3]); N /= np.linalg.norm(N, axis=1, keepdims=True); junta.setdefault((pai, grupos(q, i)), []).append((q['atlas'], V, q['Fu'][:, ::-1] if np.linalg.det(L[:3, :3]) < 0 else q['Fu'], N, q['UV']))
    r = bpy.data.objects.new(raiz, None); bpy.context.scene.collection.objects.link(r)
    for n, (o, M, pai) in nos.items(): o.parent = nos[pai][0] if pai else r; o.matrix_local = Matrix((np.linalg.inv(nos[pai][1]) @ M if pai else M).tolist())
    for (pai, g), L in junta.items():
        L.sort(key=lambda l: l[0]); ats = sorted({l[0] for l in L}); mi = np.concatenate([np.full(len(l[2]), ats.index(l[0]), 'i4') for l in L]); L = [l[1:] for l in L]
        k = 0; Fs = []
        for V, F, N, U in L: Fs.append(F + k); k += len(V)
        Fa = np.concatenate(Fs); bom = (Fa[:, 0] != Fa[:, 1]) & (Fa[:, 1] != Fa[:, 2]) & (Fa[:, 0] != Fa[:, 2]); Fa = Fa[bom]; mi = mi[bom]
        g = g if g not in nos else g + '_lata'; o = obj(g, np.concatenate([l[0] for l in L]), Fa, np.concatenate([l[2] for l in L]), np.concatenate([l[3] for l in L]), mat(ats[0])); [o.data.materials.append(mat(a)) for a in ats[1:]]; o.data.polygons.foreach_set('material_index', mi); o.parent = nos[pai][0] if pai else r
    tot = sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'); return tot
def grava(f, q=90):
    if f.endswith('.gltf'): bpy.ops.export_scene.gltf(filepath=f, export_format='GLTF_SEPARATE', export_yup=True, export_image_format='AUTO', export_apply=False, export_animations=False, export_normals=True, export_tangents=False); return
    bpy.ops.export_scene.gltf(filepath=f, export_format='GLB', export_yup=True, export_image_format='AUTO', export_apply=False, export_animations=False, export_normals=True, export_tangents=False)
MEXE = ['volante', 'haste_seta', 'haste_limpador', 'cambio_haste', 'cambio_pomo', 'freio_mao', 'porta_luvas_tampa', 'pedal_embreagem', 'pedal_freio', 'pedal_acelerador', 'ponteiro_*', 'difusor_lamina_*', 'difusor_aba', 'radio', 'radio_[1-6]', 'radio_ejeta', 'radio_busca', 'radio_lado', 'radio_faixa', 'radio_mudo', 'radio_grave', 'radio_volume', 'radio_fita', 'radio_porta_fita', 'radio_tela', 'radio_vidro', 'clima_temperatura', 'clima_vento', 'clima_direcao', 'alerta', 'luz_botao', 'chave_cabeca', 'alfineteiro', 'carretel', 'fita_metrica', 'desenho', 'bilhete', 'moeda_*', 'bala_*', 'banco_e_encosto', 'banco_d_encosto', 'chaveiro_fita', 'porta_?_macaneta', 'porta_?_manivela', 'porta_?_manivela_pomo', 'retrovisor_interno', 'bola_croche', 'quebra_sol_*', 'nota_fiscal', 'caixa_vestido', 'fita_caixa', 'flanela', 'banco_t_encosto', 'polvilho', 'termica', 'trava_volante', 'boina', 'nota_posto_*', 'manual', 'caixa_oculos', 'lata_botoes']
def grupo(q, i=0):
    n = q['nome']; no = q.get('no'); s = 'ed'[min(i, 1)]
    if q['atlas'] == 'roda': return 'freio_f_' + s if n == 'pinca_freio' else dono(q, i) + '_malha'
    if n == 'emblema_tampa': return 'emblema_t'
    if no: return no + '_' + s if no == 'farol' else no
    if n.startswith(('porta_f_', 'porta_t_')): return dono(q, i) + '_forro'
    if n in ('maleta', 'caixa_retalhos', 'triangulo'): return n
    if n.startswith(('trouxa', 'rolo_')): return 'retalhos'
    if n == 'tampao': return 'tampao'
    if q['pai']: return q['pai'] + '_fixo'
    return 'banco_e' if n.startswith('banco_e') else 'banco_d' if n.startswith('banco_d') else 'banco_t' if n.startswith('banco_t') else 'cabine'
if __name__ == '__main__':
    limpa_(); __import__(sys.argv[1]).faz(); print('triangulos', monta(MEXE, grupo)); grava(sys.argv[2]); print(os.path.getsize(sys.argv[2]) / 1e6, 'MB')
