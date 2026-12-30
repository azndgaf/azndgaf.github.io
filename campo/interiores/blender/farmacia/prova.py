# A prova: monta no Blender SÓ o que foi entregue (glTF + loja.json) e fotografa. python3 prova.py SAIDA% LARGURA AMOSTRAS CAM,CAM|sorteio [barro]
import sys, os, json, math; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy, numpy as np; from mathutils import Vector, Quaternion, Matrix; import camera_f, camera as C
Q = os.environ.get('LOJA_EM', AQ + '/../../../unreal/prontos/farmacia/'); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; J = json.load(open(Q + 'loja.json')); V = lambda p: Vector((p[0], -p[2], p[1]))
def imp(f): a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); return [o for o in bpy.data.objects if o not in a]
fs = sorted(f for f in os.listdir(Q) if f.endswith('.gltf')); [imp(Q + f) for f in fs if not f.startswith('solto')]; M = {}; [M.update({o.name: o for o in imp(Q + f)}) for f in fs if f.startswith('solto')]
for s in J['soltos']:
    for u in s['unidades']: o = bpy.data.objects.new(s['malha'] + '_i', M[s['malha']].data); S.collection.objects.link(o); o.location = V(u['pos']); q = u['quat']; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Quaternion((q[3], q[0], -q[2], q[1])); o.scale = [u['esc']] * 3
[bpy.data.objects.remove(o) for o in M.values()]
for m in bpy.data.materials:
    T = m.node_tree; b = T and next((n for n in T.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b: continue
    N, L = T.nodes.new, T.links.new
    if m.name.split('_')[-1] in ('ladrilho', 'azulejo', 'rejunte') and not any(n.type in ('VERTEX_COLOR', 'ATTRIBUTE') for n in T.nodes): s = b.inputs['Base Color']; c = N('ShaderNodeVertexColor'); x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; L(s.links[0].from_socket, x.inputs[6]); L(c.outputs['Color'], x.inputs[7]); L(x.outputs[2], s)
    rf = {k: q for q in (J['relevo_fino'] if isinstance(J.get('relevo_fino'), list) else []) for k in q['materiais']}.get(m.name)
    if rf:      # relevo fino de rolo, igual ao Detail Normal da Unreal
        nn_ = next(n for n in T.nodes if n.type == 'NORMAL_MAP'); tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs[3].default_value = [1 / rf['repete_a_cada_m']] * 3; ti = N('ShaderNodeTexImage'); ti.image = bpy.data.images.load(Q + rf['textura'], check_existing=True); ti.image.colorspace_settings.name = 'Non-Color'; ti.projection = 'BOX'; ti.projection_blend = .2; bw = N('ShaderNodeSeparateColor'); L(tc.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], ti.inputs[0]); L(ti.outputs[0], bw.inputs[0]); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .30; bp.inputs['Distance'].default_value = .0012; L(bw.outputs[0], bp.inputs['Height']); L(nn_.outputs[0], bp.inputs['Normal']); L(bp.outputs[0], b.inputs['Normal'])
    if 'aceso' in m.name: b.inputs['Emission Strength'].default_value = {'globo': 3.4, 'tubo': 15, 'frio': 7, 'armario': 4, 'lampada': 6, 'quente': 6, 'letreiro': 9}.get(m.name.split('_')[-1], 6)
    if m.name == 'M_fa_tela': b.inputs['Emission Strength'].default_value = 1.6
    if b.inputs['Alpha'].default_value < .99:      # vidro fino, como o Thin Translucent da Unreal
        cor = tuple(b.inputs['Base Color'].default_value); al, ru = b.inputs['Alpha'].default_value, b.inputs['Roughness'].default_value; import kit_vidro; kit_vidro.vidro(m, cor, al if al > .06 else .02, ru)
LO = np.array([-__import__('medidas').XC, 0, 0]); pos = lambda p: V(LO + np.array([p[0], p[2], -p[1]])); inv = lambda w: Vector((w[0] - LO[0], -(w[2] - LO[2]), w[1] - LO[1]))
COR = {2700: (1, .72, .44), 3000: (1, .77, .52), 4100: (.86, 1., .92), 6500: (.70, .87, 1.)}; LL = [dict(nome=l['nome'], tipo=l['unreal']['tipo'], p=inv(l['pos']), lm=l['lumens'], cor=COR[l['kelvin']], raio=l['unreal'].get('raio_fonte_cm', 0) / 100, tam=[x / 100 for x in l['unreal'].get('tamanho_cm', [])]) for l in J['luzes']]
CAMS = sys.argv[4].split(','); HORA = os.environ.get('HORA', 'noite')
[bpy.data.objects.remove(o) for o in list(S.objects) if 'plantao' not in sys.argv and o.name.startswith(('grade_2', 'porta_de_aco'))]; os.environ['CEU'] = HORA; from medidas import *; zr = ZC + (YG0 - YA) * .022 - .124
# a rua ainda não existe: chão neutro e céu, só para a foto
me = bpy.data.meshes.new('rua'); me.from_pydata([tuple(pos(p)) for p in ((-26, -14, zr), (24, -14, zr), (24, YG0 - .93, zr), (-26, YG0 - .93, zr))], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('rua_provisoria', me); S.collection.objects.link(o); mr = bpy.data.materials.new('rua'); mr.use_nodes = True; b = next(n for n in mr.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (.035, .035, .036, 1) if HORA in ('noite', 'chuva') else (.17, .165, .155, 1); b.inputs['Roughness'].default_value = .10 if HORA == 'chuva' else .85; me.materials.append(mr)
if HORA == 'chuva': import chuva; [chuva.molha(m) for m in bpy.data.materials if m.name == 'M_fa_calcada']
CEU = None
if 'sorteio' in CAMS:
    import random; CAMS.remove('sorteio'); r = random.Random(int(os.environ.get('SORTE', random.SystemRandom().randrange(10 ** 6)))); alvo = [(s['malha'], u) for s in J['soltos'] for u in s['unidades']]; dg = bpy.context.evaluated_depsgraph_get(); n = t = 0
    while n < 5 and t < 4000:
        t += 1; nm, u = r.choice(alvo); a = inv(u['pos']); an = r.uniform(-2.6, -.5); p = a + Vector((math.cos(an) * .55, math.sin(an) * .55, r.uniform(.02, .26))); d = (V(np.array(u['pos'])) - pos(p)); ok, h, _, _, ob, _ = S.ray_cast(dg, pos(p), d.normalized())
        if ok and ob.name.startswith(nm + '_i') and (h - pos(p)).length > .40: C.CAM[f'sorteio{n + 1}'] = (tuple(p), tuple(a), 32, 1.25, 8); CAMS.append(f'sorteio{n + 1}'); n += 1; print('sorteio', nm)
if CEU:
    aj = C.ajusta
    def ajusta(*a, **k):
        aj(*a, **k); w = S.world; w.use_nodes = True; q = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); q.inputs[0].default_value = (*CEU[0], 1); q.inputs[1].default_value = CEU[1]
    C.ajusta = ajusta; d = bpy.data.lights.new('sol', 'SUN'); d.energy = CEU[3]; d.color = CEU[2]; d.angle = .012; o = bpy.data.objects.new('sol', d); S.collection.objects.link(o); el, az = math.radians(CEU[4][0]), math.radians(CEU[4][1]); v = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
elif HORA in ('noite', 'chuva'):
    for x in (-11, 7): d = bpy.data.lights.new('poste', 'SPOT'); d.energy = 2600; d.color = (1, .82, .60); d.spot_size = 2.3; d.spot_blend = .7; d.shadow_soft_size = .12; o = bpy.data.objects.new('poste', d); S.collection.objects.link(o); o.location = pos((x, -3.4, 7.2))
camera_f.foto(S, LL, sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), CAMS, 'barro' in sys.argv, pos)
