# A prova: monta no Blender só o que vai para a Unreal (glTF + casa.json). python3 prova.py SAIDA% LARGURA AMOSTRAS antes|depois CAMERA,... [barro]   (sorteio = cinco lugares de perto, na sorte)
import sys, os, json, math; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy; from mathutils import Vector, Quaternion; from camera import *
Q = os.environ.get('QUAL', AQ + '/../../unreal/prontos/palmeiral/'); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; J = json.loads(open(Q + 'casa.json').read().replace('M_pn_', 'M_pm_')); V = lambda p: Vector((p[0], -p[2], p[1])); SA, LG, AM, VE, CAMS = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5].split(','); barro = 'barro' in sys.argv
def imp(f): a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); return [o for o in bpy.data.objects if o not in a]
FX = [o for f in sorted(os.listdir(Q)) if f.endswith('.gltf') and 'solto' not in f for o in imp(Q + f)]
if os.path.exists(Q + 'cima_casca.gltf'): J2 = imp(Q + '../palmeiral-frente/janela_cima.gltf'); FX += J2; [setattr(o, 'location', o.location + Vector((-.075, .15, -.1))) for o in J2 if o.parent is None]      # a janela de cima é da Obra
M = {}; [M.update({o.name: o for o in imp(Q + f)}) for f in sorted({s['arquivo'] for s in J['soltos']})]; INST = []
for s in J['soltos']:
    for u in s['unidades']:
        if VE not in u['quando']: continue
        o = bpy.data.objects.new(s['malha'] + '_i', M[s['malha']].data); S.collection.objects.link(o); o.location = V(u['pos']); q = u['quat']; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Quaternion((q[3], q[0], -q[2], q[1])); o.scale = [u['esc']] * 3; INST.append(o)
[setattr(o, 'hide_render', True) for o in M.values()]; [setattr(o, 'hide_viewport', True) for o in M.values()]
for m in bpy.data.materials:
    T = m.node_tree; b = T and next((n for n in T.nodes if n.type == 'BSDF_PRINCIPLED'), None); n = m.name.split('.')[0].replace('M_pn_', 'M_pm_')
    if not b: continue
    for vc in [n_ for n_ in T.nodes if n_.type in ('VERTEX_COLOR', 'ATTRIBUTE') and n.startswith('M_pm_')]:      # o vermelho do vértice é do tecido (preso), não é tinta
        for l_ in list(vc.outputs[0].links): mx_ = l_.to_node; tx_ = next(n_ for n_ in T.nodes if n_.type == 'TEX_IMAGE' and n_.image and '_cor' in n_.image.name); [T.links.new(tx_.outputs[0], z_.to_socket) for o_ in mx_.outputs for z_ in list(o_.links)]
    if n in J['forca_do_emissivo_na_foto']: b.inputs['Emission Strength'].default_value = J['forca_do_emissivo_na_foto'][n] * J['acende'].get(n, {}).get(VE, 1) * (0 if HORA == 'dia' else 1)
    if n.startswith('M_pm_vidro'):
        c = 'canelado' in n; [T.links.remove(l) for l in list(b.inputs['Alpha'].links)]; b.inputs['Alpha'].default_value = 1; b.inputs['Transmission Weight'].default_value = 1; b.inputs['Base Color'].default_value = (.86, .93, .90, 1) if c else (.95, .98, .96, 1); b.inputs['IOR'].default_value = 1.45
        if c: x = T.nodes.new('ShaderNodeTexCoord'); w = T.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 60; bp = T.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value = .0015; T.links.new(x.outputs['Object'], w.inputs[0]); T.links.new(w.outputs[1], bp.inputs['Height']); T.links.new(bp.outputs[0], b.inputs['Normal'])
    if n in J.get('detalhe', {}).get('materiais', ()):      # a casca do rolo por cima da textura assada, como na Unreal
        uv_ = T.nodes.new('ShaderNodeUVMap'); uv_.uv_map = 'UVMap.001'; ti = T.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(Q + J['detalhe']['mascara'], check_existing=True); ti.image.colorspace_settings.name = 'Non-Color'; T.links.new(uv_.outputs[0], ti.inputs[0]); sp = T.nodes.new('ShaderNodeSeparateColor'); T.links.new(ti.outputs[0], sp.inputs[0]); bp = T.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value = .00022; T.links.new(sp.outputs[0], bp.inputs['Height']); T.links.new(b.inputs['Normal'].links[0].from_socket, bp.inputs['Normal']); T.links.new(bp.outputs[0], b.inputs['Normal'])
        so = T.nodes.new('ShaderNodeMath'); so.operation = 'ADD'; sb = T.nodes.new('ShaderNodeMath'); sb.operation = 'SUBTRACT'; sb.inputs[1].default_value = .5; T.links.new(sp.outputs[1], sb.inputs[0]); T.links.new(b.inputs['Roughness'].links[0].from_socket, so.inputs[0]); T.links.new(sb.outputs[0], so.inputs[1]); T.links.new(so.outputs[0], b.inputs['Roughness'])
    if n.startswith('M_pm_vidro'): o = next(x for x in T.nodes if x.type == 'OUTPUT_MATERIAL'); lp = T.nodes.new('ShaderNodeLightPath'); tr = T.nodes.new('ShaderNodeBsdfTransparent'); mx = T.nodes.new('ShaderNodeMixShader'); T.links.new(lp.outputs['Is Shadow Ray'], mx.inputs[0]); T.links.new(b.outputs[0], mx.inputs[1]); T.links.new(tr.outputs[0], mx.inputs[2]); T.links.new(mx.outputs[0], o.inputs[0])      # vidro deixa a luz passar
    if n == 'M_pm_voal': o = next(x for x in T.nodes if x.type == 'OUTPUT_MATERIAL'); tr = T.nodes.new('ShaderNodeBsdfTranslucent'); mx = T.nodes.new('ShaderNodeMixShader'); T.links.new(b.inputs['Base Color'].links[0].from_socket, tr.inputs[0]); T.links.new(b.outputs[0], mx.inputs[1]); T.links.new(tr.outputs[0], mx.inputs[2]); T.links.new(mx.outputs[0], o.inputs[0])
for o in S.objects:
    if o.name.startswith(('aceso', 'vidro', 'P_aceso')): o.visible_shadow = False
for p in J['portas']:
    gr = p['abre_graus'] if ('abertas' in sys.argv or 'rua' in sys.argv) and p['tipo'] != 'ventilador' and (p['objeto'] != 'porta_rua' or 'rua' in sys.argv) else p['aberta_no_inicio_graus']
    if gr: o = bpy.data.objects[p['objeto']]; e = p['eixo']; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Quaternion(V(e), math.radians(gr))
luzes(S, [dict(nome=l['nome'], v=VE[0] if VE in l['quando'] else '-', p=V(l['pos']), k=l['kelvin'], lm=l['lumens'], tipo=l['tipo'], raio=l.get('raio_fonte_m'), tam=l.get('tamanho_m'), dire=V(l.get('aponta', (0, 1, 0)))) for l in J['luzes']], VE[0])
for y, h in ((-5, 2.8),) if os.path.exists(Q + 'quintal_casca.gltf') else ((12.35, 2.3), (-5, 2.8)):      # muro do quintal e casa da frente: só para a janela não dar no nada; não vai para o jogo
    me = bpy.data.meshes.new('fora'); me.from_pydata([(-1, y, 0), (5, y, 0), (5, y, h), (-1, y, h)], [], [(0, 1, 2, 3)]); S.collection.objects.link(bpy.data.objects.new('fora', me))
if barro:
    B = bpy.data.materials.new('barro'); b = next(n for n in B.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (.42, .41, .39, 1); b.inputs['Roughness'].default_value = .75; [me.materials.__setitem__(i, B) for me in bpy.data.meshes for i in range(len(me.materials)) if me.materials[i] and not any(k in me.materials[i].name for k in ('aceso', 'vidro'))]
if 'sorteio' in CAMS:      # a sorte é do sistema, não minha: 1 em cada 3 pontos cai em coisa fixa; câmera a 40 cm
    import random; r = random.SystemRandom(); CAMS.remove('sorteio'); dg = bpy.context.evaluated_depsgraph_get(); n = 0; fx = [o for o in FX if not o.name.startswith(('quarto', 'aceso', 'vidro'))]; so = [o for o in INST if o.location.x < 3.4 and not o.name.startswith('P_aceso')]; ja = set()
    while n < 5:
        o = r.choice(fx if r.random() < .34 else so)
        if o.data.name in ja: continue
        c = o.matrix_world @ r.choice(o.data.vertices).co
        for _ in range(60):
            a, e = r.uniform(0, 6.28), r.uniform(.05, .8); d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); z = c + d * .42; h = S.ray_cast(dg, z, -d, distance=.44)
            if not (.1 < z.x < 3.3 and .1 < z.y < 4.65 and z.z < 2.4) or not h[0] or (h[1] - c).length > .06 or S.ray_cast(dg, z, d, distance=.10)[0]: continue
            CAM[f's{n}'] = (tuple(z), tuple(c), 30, 1.25, 9); CAMS.append(f's{n}'); ja.add(o.data.name); print('sorteado', o.name, flush=True); n += 1; break
for q in CAMS: camera(S, q); ajusta(S, SA.replace('%', q), LG, AM, barro); bpy.ops.render.render(write_still=True); print('foto', q, flush=True)
