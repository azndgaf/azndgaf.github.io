# A prova: monta no Blender só o que vai para a Unreal (glTF + loja.json) com a rua da Obra na vitrine, de noite. python3 prova.py SAIDA% LARGURA AMOSTRAS CAMERA,CAMERA [barro]
import sys, os, json, math; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy; from mathutils import Vector, Quaternion; from camera import camera, luzes, ajusta
U = AQ + '/../../unreal/'; Q = U + 'prontos/quitanda/'; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; J = json.load(open(Q + 'loja.json')); V = lambda p: Vector((p[0], -p[2], p[1]))
def imp(f): a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); return [o for o in bpy.data.objects if o not in a]
SA, LG, AM, CAMS = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4].split(','); barro = 'barro' in sys.argv
for f in ('40_chao', '40_pintura', '40_rua', '40_predios', '40_fundos'): imp(U + f'exporta/obra/{f}.gltf')
bpy.data.objects.remove(bpy.data.objects['lote_004']); imp(U + 'exporta/loja/quitanda/fachada.gltf'); bpy.data.objects['porta_de_aco'].hide_render = True
for f in ('casca_reboco', 'casca_chao', 'casca_azulejo', 'casca_estoque', 'moveis', 'mexem'): imp(Q + f + '.gltf')
M = {}
for f in sorted({s['arquivo'] for s in J['soltos']}): M.update({o.name: o for o in imp(Q + f)})
for s in J['soltos']:
    for u in s['unidades']: o = bpy.data.objects.new(s['malha'] + '_i', M[s['malha']].data); S.collection.objects.link(o); o.location = V(u['pos']); q = u['quat']; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Quaternion((q[3], q[0], -q[2], q[1])); o.scale = [u['esc']] * 3
[setattr(o, 'hide_render', True) for o in M.values()]
for m in bpy.data.materials:
    T = m.node_tree; b = T and next((n for n in T.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b: continue
    if m.name.startswith(('M_qt_azulejo',)) or not m.name.startswith(('M_qt', 'M_q_')):
        s = b.inputs['Base Color']
        if not any(n.type in ('VERTEX_COLOR', 'ATTRIBUTE') for n in T.nodes):
            c = T.nodes.new('ShaderNodeVertexColor'); x = T.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[6].default_value = s.default_value; s.is_linked and T.links.new(s.links[0].from_socket, x.inputs[6]); T.links.new(c.outputs['Color'], x.inputs[7]); T.links.new(x.outputs[2], s)
    if 'vidro_vitrine' in m.name:
        im = next(n for n in T.nodes if n.type == 'TEX_IMAGE').image; T.nodes.clear(); N = T.nodes.new; o = N('ShaderNodeOutputMaterial'); g = N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .02; t = N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (.95, .98, .97, 1); f = N('ShaderNodeFresnel'); f.inputs[0].default_value = 1.25; k = N('ShaderNodeMixShader'); d = N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (.6, .6, .58, 1); e = N('ShaderNodeMixShader'); i = N('ShaderNodeTexImage'); i.image = im; L = T.links.new; L(f.outputs[0], k.inputs[0]); L(t.outputs[0], k.inputs[1]); L(g.outputs[0], k.inputs[2]); mm = N('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = .35; L(i.outputs[1], mm.inputs[0]); L(mm.outputs[0], e.inputs[0]); L(k.outputs[0], e.inputs[1]); L(d.outputs[0], e.inputs[2]); L(e.outputs[0], o.inputs[0])
    if 'aceso' in m.name: b.inputs['Emission Strength'].default_value = 26 if m.name.split('aceso_')[1][:4] in ('banc', 'ilha', 'vitr', 'esto') else 12
    if 'letreiro' in m.name and 'M_qt' in m.name: b.inputs['Emission Strength'].default_value = 1.2
[setattr(o, 'visible_shadow', False) for o in bpy.data.objects if o.name.startswith(('aceso', 'vidro_porta_gel'))]
for p in J['portas']:
    if p.get('aberta_no_inicio_graus') or p['objeto'] in ('porta_rua',) and 'aberta' in sys.argv: o = bpy.data.objects[p['objeto']]; o.rotation_mode = 'XYZ'; o.rotation_euler.z += math.radians(p.get('aberta_no_inicio_graus') or p['abre_graus'])
sys.argv.append('x'); PL = {l['nome']: l for l in J['luzes']}; COR = {2700: (1, .70, .42), 2400: (1, .64, .34), 4100: (.82, 1., .89), 6500: (.66, .84, 1.)}
import numpy as np; F = next(l for l in json.load(open(U + 'exporta/obra/dados/quadra1-lojas.json'))['lojas'] if l['id'] == 'o2:2'); ry = lambda a: np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); RL = ry(F['giro']) @ ry(np.pi); LO = np.array(F['origem']) - [570., 0, 20] + ry(F['giro']) @ np.array([3., 0, -.36]); pos = lambda p: V(LO + RL @ np.array([5.85 - p[0], p[2], p[1] + 8.70]))
LL = []
for l in J['luzes']: p = np.array(l['pos']); q = RL.T @ (p - LO); LL.append(dict(nome=l['nome'], tipo=l['unreal']['tipo'], p=(5.85 - q[0], q[2] - 8.70, q[1]), lm=l['lumens'], cor=COR[l['kelvin']], raio=.024, tam=[x / 100 for x in l['unreal'].get('tamanho_cm', [])]))
luzes(S, LL, .052, pos)
for i, p in enumerate(json.load(open(U + 'exporta/obra/luzes.json'))['postes']): d = bpy.data.lights.new('poste', 'SPOT'); d.energy = 520; d.color = (1, .86, .66); d.spot_size = 2.4; d.spot_blend = .7; d.shadow_soft_size = .12; o = bpy.data.objects.new('poste', d); S.collection.objects.link(o); o.location = V(p[:3])
barro_ = barro
if barro:
    B = bpy.data.materials.new('barro'); b = next(n for n in B.node_tree.nodes if n.type == 'BSDF_PRINCIPLED') if B.node_tree else None; b.inputs['Base Color'].default_value = (.42, .41, .39, 1); b.inputs['Roughness'].default_value = .75
    for me in bpy.data.meshes: [me.materials.__setitem__(i, B) for i in range(len(me.materials)) if me.materials[i] and not any(k in me.materials[i].name for k in ('aceso', 'vidro'))]
if 'sorteio' in CAMS:      # cinco lugares tirados na sorte, câmera a 40 cm, do lado de onde dá para ver
    import random; from camera import CAM; r = random.SystemRandom(); alvo = [(s['malha'], u) for s in J['soltos'] for u in s['unidades']]; CAMS.remove('sorteio'); dg = bpy.context.evaluated_depsgraph_get(); n = 0; inv = RL.T
    while n < 5:
        nm, u = r.choice(alvo); c = V(u['pos'])
        for _ in range(40):
            a, e = r.uniform(0, 6.28), r.uniform(.15, .8); d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); h = S.ray_cast(dg, c + d * .62, -d, distance=.62)
            if S.ray_cast(dg, c + d * .62, d, distance=.35)[0] or not h[0] or (h[1] - c).length > .10: continue
            w = lambda v: (lambda q: (5.85 - q[0], q[2] - 8.70, q[1]))(inv @ (np.array([v.x, v.z, -v.y]) - LO)); CAM[f's{n}'] = (w(h[1] + d * .40), w(h[1]), 30, 1.25, 9); CAMS.append(f's{n}'); print('sorteado', nm, flush=True); n += 1; break
for q in CAMS:
    camera(S, q, pos); ajusta(S, SA.replace('%', q), LG, AM, barro); W = S.world; n = W.node_tree.nodes['Background'] if W.node_tree else None
    if n: n.inputs[0].default_value = (.20, .27, .42, 1); n.inputs[1].default_value = .035
    bpy.ops.render.render(write_still=True)
