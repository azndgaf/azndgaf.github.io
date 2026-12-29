# Prova no Blender, sem GPU: monta fachada, cômodo, mercadoria e a rua da Obra a partir dos arquivos exportados. python3 unreal-foto.py SAIDA largura amostras [câmeras]
import bpy, sys, os, json, math
from mathutils import Vector, Quaternion
AQ = os.path.dirname(os.path.abspath(__file__)); X = os.path.normpath(AQ + '/../../unreal/exporta') + '/'; S, W, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); QUAIS = sys.argv[4].split(',') if len(sys.argv) > 4 else ['dentro']
bpy.ops.wm.read_factory_settings(use_empty=True); J = json.load(open(X + 'loja/quitanda/loja.json')); V = lambda p: Vector((p[0], -p[2], p[1]))
def importa(f): a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=X + f); return [o for o in bpy.data.objects if o not in a]
for f in ('40_chao', '40_pintura', '40_rua', '40_predios', '40_fundos', '41_predios', '41_chao'): importa(f'obra/{f}.gltf')
bpy.data.objects.remove(bpy.data.objects['lote_004'])
importa('loja/quitanda/fachada.gltf'); importa('loja/quitanda/comodo.gltf'); importa('loja/quitanda/moveis_que_mexem.gltf'); M = {o.name: o for o in importa('loja/quitanda/mercadoria.gltf')}
for p in J['produtos']:
    for u in p['unidades']: o = bpy.data.objects.new(u['malha'] + '_i', M[u['malha']].data); bpy.context.scene.collection.objects.link(o); o.location = V(u['pos']); q = u['quat']; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Quaternion((q[3], q[0], -q[2], q[1]))
for o in M.values(): o.hide_render = True
for m in bpy.data.materials:         # cor de vértice vezes a textura, como pede o LEIA
    b = m.node_tree and next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b: continue
    s = b.inputs['Base Color']; T = m.node_tree
    if any(n.type in ('VERTEX_COLOR', 'ATTRIBUTE') for n in T.nodes): continue
    c = T.nodes.new('ShaderNodeVertexColor'); x = T.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[6].default_value = s.default_value
    if s.is_linked: T.links.new(s.links[0].from_socket, x.inputs[6])
    T.links.new(c.outputs['Color'], x.inputs[7]); T.links.new(x.outputs[2], s)
    if 'vidro_geladeira' in m.name:      # no Cycles, vidro fino: transparente com reflexo
        T.nodes.clear(); o = T.nodes.new('ShaderNodeOutputMaterial'); g = T.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .02; t = T.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (.93, .96, .95, 1); f = T.nodes.new('ShaderNodeFresnel'); f.inputs[0].default_value = 1.45; k = T.nodes.new('ShaderNodeMixShader'); T.links.new(f.outputs[0], k.inputs[0]); T.links.new(t.outputs[0], k.inputs[1]); T.links.new(g.outputs[0], k.inputs[2]); T.links.new(k.outputs[0], o.inputs[0])
    if '_luz_' in m.name: b.inputs['Emission Strength'].default_value = 9
    if 'vidro_vitrine' in m.name:         # transparente com reflexo, mais o pó e o dedo da textura
        im = next(n for n in T.nodes if n.type == 'TEX_IMAGE'); im = im.image; T.nodes.clear(); N_ = T.nodes.new; o = N_('ShaderNodeOutputMaterial'); g = N_('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .02; t = N_('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (.95, .98, .97, 1); f = N_('ShaderNodeFresnel'); f.inputs[0].default_value = 1.25; k = N_('ShaderNodeMixShader'); d = N_('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (.6, .6, .58, 1); e = N_('ShaderNodeMixShader'); i = N_('ShaderNodeTexImage'); i.image = im; L = T.links.new; L(f.outputs[0], k.inputs[0]); L(t.outputs[0], k.inputs[1]); L(g.outputs[0], k.inputs[2]); mm = N_('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = .55; L(i.outputs[1], mm.inputs[0]); L(mm.outputs[0], e.inputs[0]); L(k.outputs[0], e.inputs[1]); L(d.outputs[0], e.inputs[2]); L(e.outputs[0], o.inputs[0])
C = bpy.context.scene; bpy.data.objects['porta_de_aco'].hide_render = 'fechada' not in QUAIS; giro = -math.radians(J['colisao'][0]['unreal']['yaw'])
for l in J['luzes']: a = bpy.data.lights.new(l['nome'], 'AREA'); a.shape = 'RECTANGLE'; g = l['forca_no_jogo'] > 5; a.size, a.size_y = (1.2, .12) if g else (1, .08); a.energy = 5.2 * l['forca_no_jogo'] if g else 9; a.color = l['cor_linear']; o = bpy.data.objects.new(l['nome'], a); o.location = V(l['pos']) - Vector((0, 0, .09)); o.rotation_euler = (0, 0, giro + (0 if g else math.pi / 2)); C.collection.objects.link(o)
s = bpy.data.lights.new('sol', 'SUN'); s.energy = 9; s.angle = .01; s.color = (1, .90, .76); o = bpy.data.objects.new('sol', s); o.rotation_euler = Vector((.62, -.42, -.66)).to_track_quat('-Z', 'Y').to_euler(); C.collection.objects.link(o)
w = bpy.data.worlds.new('ceu'); C.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.50, .68, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 3.2
if 'aberta' in QUAIS:
    [setattr(bpy.data.objects[p['objeto']], 'rotation_mode', 'XYZ') or setattr(bpy.data.objects[p['objeto']], 'rotation_euler', (0, 0, math.radians(p['abre_graus']))) for p in J['portas'] if p['tipo'] == 'porta']; vp = bpy.data.objects['vidro_porta']; vp.rotation_mode = 'XYZ'; vp.rotation_euler = (0, 0, math.radians(88))
C.render.engine = 'CYCLES'; C.cycles.samples = N; C.cycles.use_denoising = True; C.cycles.max_bounces = 7; C.cycles.sample_clamp_indirect = 4; C.view_settings.view_transform = 'AgX'; C.view_settings.look = 'AgX - Medium High Contrast'; C.render.resolution_x = W; C.render.resolution_y = W * 9 // 16; C.render.image_settings.file_format = 'JPEG'; C.render.image_settings.quality = 90
at = J['colisao'][0]['centro']; R = math.radians(J['colisao'][0]['giro_graus']); LO = Vector((at[0], 0, at[2])); y0 = at[1] + .1
def loja(x, y, z): dx, dz = x - 3, z - 5.15; return V((at[0] + math.cos(R) * dx + math.sin(R) * dz, y0 + y, at[2] - math.sin(R) * dx + math.cos(R) * dz))
CAM = {'fechada': ((4.4, 1.65, -5.2), (2.9, 1.45, 0), 26, -.1), 'dentro': ((1.25, 1.62, 8.2), (3.6, 1.12, 0), 21, .3), 'caixa': ((4.75, 1.60, 7.6), (1.0, 1.0, 1.0), 24, .3), 'rua': ((4.4, 1.65, -5.2), (2.9, 1.45, 0), 26, -.1), 'aberta': ((4.3, 1.6, 4.4), (4.3, 1.1, 8), 22, .3), 'prateleira': ((2.9, 1.5, 5.6), (.3, 1.0, 4.6), 26, .3)}
for q in QUAIS:
    p, a, mm, ex = CAM[q]; c = bpy.data.cameras.new(q); c.lens = mm; c.clip_start = .05; o = bpy.data.objects.new(q, c); o.location = loja(*p); o.rotation_euler = (loja(*a) - loja(*p)).to_track_quat('-Z', 'Y').to_euler(); C.collection.objects.link(o); C.camera = o; C.view_settings.exposure = ex; C.render.filepath = f'{S}/{q}.jpg'; bpy.ops.render.render(write_still=True)
