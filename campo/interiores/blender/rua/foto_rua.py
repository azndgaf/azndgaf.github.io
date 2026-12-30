# Fotografa a cena de prova_rua.py. python3 foto_rua.py CENA.blend SAIDA% LARGURA AMOSTRAS cam,cam
import sys, os, json; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ + '/..']; import bpy, numpy as np; from mathutils import Vector; import camera as CC; from camera import ajusta, CAM
CE, SA, LG, AM, CAMS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(','); bpy.ops.wm.open_mainfile(filepath=CE); S = bpy.context.scene; CAM.update(json.load(open(CE + '.json'))); barro = 'barro' in sys.argv; U = os.path.normpath(AQ + '/../../../unreal') + '/'
F = next(l for l in json.load(open(U + 'exporta/obra/dados/quadra1-lojas.json'))['lojas'] if l['id'] == 'o2:2'); ry = lambda a: np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); RL = ry(F['giro']) @ ry(np.pi); LO = np.array(F['origem']) - [570., 0, 20] + ry(F['giro']) @ np.array([3., 0, -.36]); pos = lambda p: (lambda q: Vector((q[0], -q[2], q[1])))(LO + RL @ np.array([5.85 - p[0], p[2], p[1] + 8.70]))
CAMS = [q for q in CAMS if q != 'sorteio'] + ([q for q in CAM if q[0] == 's' and q[1:].isdigit()] if 'sorteio' in CAMS else [])
EV = float(os.environ.get('EXP', 1.55))
MANHA = 'manha' in sys.argv      # manhã de sol da LUZ-24H: 29/12, 9h36, tudo seco
def manha(S):
    import math; K = .052; sl, cl, az, al = 82000, 15000, 97.3, 55.2; dv = lambda a, e: Vector((math.cos(math.radians(a - 315)) * math.cos(math.radians(e)), math.cos(math.radians(a - 225)) * math.cos(math.radians(e)), math.sin(math.radians(e))))
    for m in bpy.data.materials:
        if not m.node_tree: continue
        for n in m.node_tree.nodes:
            if n.name == 'MOLHADO': n.outputs[0].default_value = 0.
            if n.name == 'MOLHA_Y': n.inputs[0].default_value = 0.; b = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].is_linked or setattr(b.inputs['Roughness'], 'default_value', .82)
    for o in list(S.objects):
        if o.name.startswith(('chuva', 'respingo', 'gota')): bpy.data.objects.remove(o); continue
        if o.type == 'LIGHT' and o.name.startswith(('poste', 'farol', 'neon', 'hotel_letreiro', 'letreiro')): o.data.energy = 0
    if S.objects.get('sol') is None: d = bpy.data.lights.new('sol', 'SUN'); d.energy = sl * K; d.color = (1, .93, .82); d.angle = math.radians(.53); o = bpy.data.objects.new('sol', d); S.collection.objects.link(o); o.rotation_euler = dv(az, al).to_track_quat('Z', 'Y').to_euler()
    W = S.world; W.use_nodes = True; T = W.node_tree; T.nodes.clear(); N, L = T.nodes.new, T.links.new
    def mt(op, a, b):
        n = N('ShaderNodeMath'); n.operation = op; [L(q, n.inputs[i]) if hasattr(q, 'node') else setattr(n.inputs[i], 'default_value', q) for i, q in enumerate((a, b))]; return n.outputs[0]
    def mix(f_, a, b):
        n = N('ShaderNodeMix'); n.data_type = 'RGBA'; L(f_, n.inputs[0]); [L(q, n.inputs[i]) if hasattr(q, 'node') else setattr(n.inputs[i], 'default_value', (*q, 1)) for i, q in ((6, a), (7, b))]; return n.outputs[2]
    g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L(g.outputs['Incoming'], s.inputs[0]); z = mt('MAXIMUM', mt('MULTIPLY', s.outputs[2], -1.), 0.); c = mix(mt('POWER', z, .42), (.72, .87, 1.), (.18, .40, 1.)); pr = N('ShaderNodeCombineXYZ'); zz = mt('ADD', z, .10); L(mt('DIVIDE', s.outputs[0], zz), pr.inputs[0]); L(mt('DIVIDE', s.outputs[1], zz), pr.inputs[1]); pr.inputs[2].default_value = 3.
    r_ = N('ShaderNodeTexNoise'); r_.inputs['Scale'].default_value = .55; r_.inputs['Detail'].default_value = 9.; r_.inputs['Distortion'].default_value = .35; L(pr.outputs[0], r_.inputs['Vector']); q = N('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; L(r_.outputs[0], q.inputs[0]); q.inputs[1].default_value = .52; q.inputs[2].default_value = .72; c = mix(q.outputs[0], c, (2.3, 2.25, 2.15)); c = mix(mt('GREATER_THAN', s.outputs[2], 0.), c, (.06, .06, .06)); bg = N('ShaderNodeBackground'); L(c, bg.inputs[0]); bg.inputs[1].default_value = cl * K / 2.6; ou = N('ShaderNodeOutputWorld'); L(bg.outputs[0], ou.inputs[0])
    S.view_settings.exposure = float(os.environ.get('EXP', -9.15)); S.cycles.sample_clamp_indirect = 0
def corta(S):      # o que pesa e está fora do quadro não entra na memória (luz e coisa leve ficam)
    from bpy_extras.object_utils import world_to_camera_view as W; S.render.resolution_y = S.render.resolution_y; bpy.context.view_layer.update(); k = 0
    for o in list(S.objects):
        if o.type != 'MESH' or len(o.data.polygons) < 1500 or o.hide_render: continue
        c = [W(S, S.camera, o.matrix_world @ Vector(b)) for b in o.bound_box]
        if all(p.z < -.5 for p in c) or all(p.x * abs(p.z) < -.25 * abs(p.z) for p in c if p.z > 0) or all((p.x - 1.25) * abs(p.z) > 0 for p in c if p.z > 0): k += len(o.data.polygons); bpy.data.objects.remove(o)
    bpy.data.orphans_purge(do_recursive=True); print('CORTA', k, 'ficam', sum(len(o.data.polygons) for o in S.objects if o.type == 'MESH' and not o.hide_render), flush=True)
cru = 'cru' in sys.argv      # sem limpar o grão: a foto final mistura as duas, porque o limpador apaga o brilho da pedra
for q in CAMS:
    CC.camera(S, q, pos); S.camera.data.dof.focus_distance = (pos(CAM[q][1]) - pos(CAM[q][0])).length; S.camera.data.dof.aperture_fstop = 11 if q[0] != 's' else 8; ajusta(S, SA.replace('%', q + '_manha' * MANHA), LG, AM, barro); S.render.use_persistent_data = False; S.view_settings.exposure = EV; S.view_settings.look = 'AgX - Medium High Contrast'; S.cycles.max_bounces = 6; S.cycles.adaptive_threshold = .008; S.cycles.debug_use_compact_bvh = True; S.cycles.denoising_prefilter = 'FAST'; W = S.world; W.use_nodes = True; n = W.node_tree.nodes['Background']; n.inputs[0].default_value = (.92, 1., 1.12, 1); n.inputs[1].default_value = float(os.environ.get('CEU', .016))
    corta(S); S.render.use_simplify = True; S.cycles.texture_limit_render = os.environ.get('TEX', '2048'); S.cycles.use_auto_tile = True; S.cycles.tile_size = 1024; MANHA and manha(S); S.view_layers[0].use_pass_mist = True; W.mist_settings.start = 8; W.mist_settings.depth = 75; W.mist_settings.falloff = 'LINEAR'; S.cycles.use_denoising = not cru; bpy.ops.render.render(write_still=True)
