# Fotografa a cena de prova_rua.py. python3 foto_rua.py CENA.blend SAIDA% LARGURA AMOSTRAS cam,cam
import sys, os, json; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ + '/..']; import bpy, numpy as np; from mathutils import Vector; import camera as CC; from camera import ajusta, CAM
CE, SA, LG, AM, CAMS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(','); bpy.ops.wm.open_mainfile(filepath=CE); S = bpy.context.scene; CAM.update(json.load(open(CE + '.json'))); barro = 'barro' in sys.argv; U = os.path.normpath(AQ + '/../../../unreal') + '/'
F = next(l for l in json.load(open(U + 'exporta/obra/dados/quadra1-lojas.json'))['lojas'] if l['id'] == 'o2:2'); ry = lambda a: np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); RL = ry(F['giro']) @ ry(np.pi); LO = np.array(F['origem']) - [570., 0, 20] + ry(F['giro']) @ np.array([3., 0, -.36]); pos = lambda p: (lambda q: Vector((q[0], -q[2], q[1])))(LO + RL @ np.array([5.85 - p[0], p[2], p[1] + 8.70]))
CAMS = [q for q in CAMS if q != 'sorteio'] + ([q for q in CAM if q[0] == 's' and q[1:].isdigit()] if 'sorteio' in CAMS else [])
EV = float(os.environ.get('EXP', 1.55))
def corta(S):      # o que pesa e está fora do quadro não entra na memória (luz e coisa leve ficam)
    from bpy_extras.object_utils import world_to_camera_view as W; S.render.resolution_y = S.render.resolution_y; bpy.context.view_layer.update(); k = 0
    for o in list(S.objects):
        if o.type != 'MESH' or len(o.data.polygons) < 1500 or o.hide_render: continue
        c = [W(S, S.camera, o.matrix_world @ Vector(b)) for b in o.bound_box]
        if all(p.z < -.5 for p in c) or all(p.x * abs(p.z) < -.25 * abs(p.z) for p in c if p.z > 0) or all((p.x - 1.25) * abs(p.z) > 0 for p in c if p.z > 0): k += len(o.data.polygons); bpy.data.objects.remove(o)
    bpy.data.orphans_purge(do_recursive=True); print('CORTA', k, 'ficam', sum(len(o.data.polygons) for o in S.objects if o.type == 'MESH' and not o.hide_render), flush=True)
cru = 'cru' in sys.argv      # sem limpar o grão: a foto final mistura as duas, porque o limpador apaga o brilho da pedra
for q in CAMS:
    CC.camera(S, q, pos); S.camera.data.dof.focus_distance = (pos(CAM[q][1]) - pos(CAM[q][0])).length; S.camera.data.dof.aperture_fstop = 11 if q[0] != 's' else 8; ajusta(S, SA.replace('%', q), LG, AM, barro); S.render.use_persistent_data = False; S.view_settings.exposure = EV; S.view_settings.look = 'AgX - Medium High Contrast'; S.cycles.max_bounces = 6; S.cycles.adaptive_threshold = .008; S.cycles.debug_use_compact_bvh = True; S.cycles.denoising_prefilter = 'FAST'; W = S.world; W.use_nodes = True; n = W.node_tree.nodes['Background']; n.inputs[0].default_value = (.92, 1., 1.12, 1); n.inputs[1].default_value = float(os.environ.get('CEU', .016))
    corta(S); S.render.use_simplify = True; S.cycles.texture_limit_render = os.environ.get('TEX', '2048'); S.cycles.use_auto_tile = True; S.cycles.tile_size = 1024; S.view_layers[0].use_pass_mist = True; W.mist_settings.start = 8; W.mist_settings.depth = 75; W.mist_settings.falloff = 'LINEAR'; S.cycles.use_denoising = not cru; bpy.ops.render.render(write_still=True)
