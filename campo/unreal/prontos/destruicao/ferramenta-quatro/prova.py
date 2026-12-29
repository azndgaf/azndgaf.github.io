# Fotos das formas (Blender, Cycles).   python3 prova.py 48x pasta [forma:câmera[:peso] ...]
import bpy, sys, numpy as np; from mathutils import Vector
arq, SAI, *L = sys.argv[1:]; id = arq.split('/')[-1].replace('-destruicao.glb', ''); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=arq)
O = [o for o in bpy.data.objects if o.type == 'MESH' and o.data.shape_keys]
for o in [o for o in bpy.data.objects if o.type == 'MESH']:
    if len(o.data.uv_layers) > 1: o.data.uv_layers[-1].name = 'dano'
def mat(nm, **k):
    m = bpy.data.materials.get(nm)
    if not m: return
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    for a, v in k.items():
        i = b.inputs[a.replace('_', ' ')]; [m.node_tree.links.remove(l) for l in list(i.links)]; i.default_value = v
COR = {'48x': (.045, .10, .22, 1), 'chaveco': (.40, .33, .16, 1), 'cidadao': (.42, .43, .45, 1), 'grisalho': (.30, .035, .035, 1)}.get(id, (.42, .012, .016, 1)); mat('pintura', Base_Color=COR, Roughness=.32, Metallic=0., Coat_Weight=1., Coat_Roughness=.05)
m = bpy.data.materials['pintura']; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); N, K = nt.nodes.new, nt.links.new
uv = N('ShaderNodeUVMap'); uv.uv_map = 'dano'; sp = N('ShaderNodeSeparateXYZ'); K(uv.outputs[0], sp.inputs[0]); tc = N('ShaderNodeTexCoord'); ge = N('ShaderNodeNewGeometry'); po = N('ShaderNodeSeparateXYZ'); K(ge.outputs['Position'], po.inputs[0])
def op(o, a, c):
    n = N('ShaderNodeMath'); n.operation = o
    for i, v in enumerate((a, c)):
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: K(v, n.inputs[i])
    return n.outputs[0]
def val(): n = N('ShaderNodeValue'); return n
kf, kt, kl = val(), val(), val(); fr = op('LESS_THAN', po.outputs[1], 0.); d = op('ADD', op('MULTIPLY', sp.outputs[0], op('ADD', op('MULTIPLY', fr, kf.outputs[0]), op('MULTIPLY', op('SUBTRACT', 1., fr), kt.outputs[0]))), op('MULTIPLY', op('SUBTRACT', 1., sp.outputs[1]), kl.outputs[0]))      # o importador vira o V
def ruido(e, s, det): mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = e; K(tc.outputs['Object'], mp.inputs[0]); r = N('ShaderNodeTexNoise'); r.inputs['Scale'].default_value = s; r.inputs['Detail'].default_value = det; r.inputs['Roughness'].default_value = .62; K(mp.outputs[0], r.inputs['Vector']); return r.outputs[0]
f = op('ADD', op('MULTIPLY', d, .26), op('ADD', op('MULTIPLY', ruido((2.2, 30, 24), 1.5, 8), .45), op('MULTIPLY', ruido((1, 1, 1), 3.2, 7), .55)))
def rampa(x, a, c, t0=0, t1=1): n = N('ShaderNodeMapRange'); n.inputs[1].default_value = a; n.inputs[2].default_value = c; n.inputs[3].default_value = t0; n.inputs[4].default_value = t1; K(x, n.inputs[0]); return n.outputs[0]
prim, aco = rampa(f, .815, .822), rampa(f, .845, .855)
def mix(a, c, t): n = N('ShaderNodeMix'); n.data_type = 'RGBA'; K(t, n.inputs[0]); n.inputs[7].default_value = c; (K(a, n.inputs[6]) if not isinstance(a, tuple) else setattr(n.inputs[6], 'default_value', a)); return n.outputs[2]
K(mix(mix(COR, (.17, .17, .165, 1), prim), (.33, .32, .31, 1), aco), b.inputs['Base Color']); K(aco, b.inputs['Metallic']); K(op('SUBTRACT', 1., prim), b.inputs['Coat Weight']); K(rampa(prim, 0, 1, .32, .6), b.inputs['Roughness'])
mat('pintura_fosca', Base_Color=tuple(v*.6 for v in COR[:3])+(1,)); mat('vidro', Base_Color=(.9, .95, .93, 1), Roughness=.02, Transmission_Weight=1.); mat('lente', Transmission_Weight=1., Roughness=.03)
sc = bpy.context.scene; W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; bg = W.node_tree.nodes['Background']; bg.inputs[0].default_value = (.55, .62, .72, 1); bg.inputs[1].default_value = .45
def area(l, r, s, e, c=(1, 1, 1)): d = bpy.data.lights.new('a', 'AREA'); d.size = s; d.size_y = s * .35; d.shape = 'RECTANGLE'; d.energy = e; d.color = c; o = bpy.data.objects.new('a', d); o.location = l; o.rotation_euler = (Vector(r) - Vector(l)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
area((-3.5, -6, 4.2), (0, -1.2, .5), 4, 520); area((4.5, -3, 2.6), (0, -1, .6), 3, 260, (1, .86, .7)); area((0, 2, 5), (0, 0, .8), 5, 300, (.8, .9, 1)); area((3.5, 6, 3.5), (0, 1.5, .6), 4, 380); area((-5, .5, 2.5), (0, 0, .6), 3, 200)
bpy.ops.mesh.primitive_plane_add(size=40); g = bpy.context.object; mm = bpy.data.materials.new('chao'); mm.use_nodes = True; q = mm.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value = (.035, .036, .04, 1); q.inputs['Roughness'].default_value = .5; g.data.materials.append(mm)
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co
AU = lambda c: 'teto' if c.endswith('teto') else '34e' if c.startswith(('quina_d','poste_d')) else '34' if c.startswith(('frente','quina','poste')) else 'trase' if c.startswith('tras_d') else 'tras' if c.startswith('tras') else 'ladod' if '_d_' in c else 'lado' if '_e_' in c else 'teto'
TOD = sorted({k.name for o in O for k in o.data.shape_keys.key_blocks[1:]}); L = [f'{c}:{AU(c)}' for c in TOD] if not L else L
CAM = {'teto': ((3.6, -4.6, 2.5), (0, 0, .7), 38), 'tras': ((2.9, 4.7, 1.55), (.1, 1.45, .62), 42), 'trase': ((-2.9, 4.7, 1.55), (-.1, 1.45, .62), 42), 'lado': ((4.4, -1.9, 1.45), (.3, .05, .6), 40), 'ladod': ((-4.4, -1.9, 1.45), (-.3, .05, .6), 40), '34': ((3.0, -4.5, 1.5), (.15, -1.3, .6), 42), '34e': ((-3.0, -4.5, 1.5), (-.15, -1.3, .6), 42), 'cima': ((1.2, -4.0, 2.9), (0, -1.4, .7), 42), 'fundo': ((.9, 4.3, 1.15), (0, 2.1, .78), 55), 'perfil': ((5, -1.4, .7), (0, -1.4, .6), 50)}
sc.render.engine = 'CYCLES'; sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.render.resolution_x = 720; sc.render.resolution_y = 450; sc.view_settings.view_transform = 'AgX'; sc.render.image_settings.file_format = 'PNG'; sc.render.use_persistent_data = False
for it in L:
    c, cm, *w = it.split(':'); w = float(w[0]) if w else 1.
    for o in O:
        for k in o.data.shape_keys.key_blocks[1:]: k.value = w if k.name in c.split('+') else 0
    kf.outputs[0].default_value = w * c.startswith(('frente','quina','poste','paralama')); kt.outputs[0].default_value = w * c.startswith(('tras','roda_tras')); kl.outputs[0].default_value = 0; P = CAM[cm]; co.location = P[0]; co.rotation_euler = (Vector(P[1]) - Vector(P[0])).to_track_quat('-Z', 'Y').to_euler(); cam.lens = P[2]; sc.render.filepath = f'{SAI}/{id}_{c}_{cm}.png'; bpy.ops.render.render(write_still=True)
