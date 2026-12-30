# Versao leve, para carro parado: mesma pele em textura menor, malha dizimada, sem motor nem miudeza.
import bpy, sys, os, re
from PIL import Image
ENT, SAI, ALVO = sys.argv[1], sys.argv[2], int(sys.argv[3]); d = os.path.dirname(SAI); os.makedirs(d, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=ENT)
FORA = re.compile(r'^(motor|bateria|radiador|ventoinha|triangulo|retalhos|caixa_retalhos|maleta|moeda|bala|pedal|ponteiro|difusor|clima|radio_|luz_|alerta|chave|alfineteiro|carretel|fita_metrica|nota|flanela|freio_f|cambio|freio_mao|porta_luvas|haste|desenho|bilhete|porta_.*(macaneta|manivela)|malas|cofre)')
for o in list(bpy.data.objects):
    if o.type == 'MESH' and FORA.match(o.name): [setattr(c, 'parent', o.parent) for c in list(o.children)]; bpy.data.objects.remove(o)
PESO = lambda n: 2.6 if re.match(r'(capo|carroceria|paralama|parachoque|porta_.*lata|tampa|teto|retrovisor_[ed]|placa|emblema|farol|lanterna|grade)', n) else 1.5 if 'vidro' in n or 'parabrisa' in n else 1.7 if n.startswith('roda') else .42
L = [o for o in bpy.data.objects if o.type == 'MESH']; tot = sum(len(o.data.polygons) * PESO(o.name) for o in L); k = ALVO / tot
import bmesh, math
for o in L:
    if o.name.startswith('roda'): bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=2e-5); bm.to_mesh(o.data); bm.free()   # solda o pneu, senao a dizimacao rasga; na lata a solda juntaria camadas
    if o.name.startswith('roda') and 'custom_normal' in o.data.attributes: o.data.attributes.remove(o.data.attributes['custom_normal'])
    r = min(1., k * PESO(o.name))
    if r < .97: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = r; m.use_collapse_triangulate = True; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='d')
    if not o.name.startswith('roda'): continue
    bm = bmesh.new(); bm.from_mesh(o.data)
    for f in bm.faces: f.smooth = True
    for e in bm.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(0) < math.radians(42)
    bm.to_mesh(o.data); bm.free()
for i in bpy.data.images:
    if not i.size[0]: continue
    t = 2048 if 'lata' in i.name and 'cor' in i.name else 1024 if ('lata' in i.name or 'vidros' in i.name or 'roda' in i.name) else 512; i.scale(t, t); i.name = i.name + '_leve'; i.pack()
print('triangulos', sum(len(o.data.polygons) for o in L if o.name in bpy.data.objects)); bpy.ops.export_scene.gltf(filepath=SAI, export_format='GLB', export_yup=True, export_image_format='JPEG' if False else 'AUTO', export_image_quality=88, export_animations=False); print(os.path.getsize(SAI) / 1e6)
