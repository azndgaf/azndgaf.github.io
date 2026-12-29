# python3 fotos.py porta-x.glb pasta fase:camera ...   luz de corredor. So usa o GLB entregue; parede, piso e luz sao cenario.
import bpy, sys, math, os; from mathutils import Vector
arq, PASTA, *L = sys.argv[1:]; ID = os.path.basename(arq)[6:-4]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=arq); sc = bpy.context.scene; CO = sc.collection
TX = os.environ.get('MATERIAIS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../exporta/materiais'); W, H = .80, 2.10
def mt(n, tex, esc, cor=None, cor2=None, alt=1.25, rug=None):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; g = t.nodes.new('ShaderNodeNewGeometry'); mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / esc,) * 3; t.links.new(g.outputs['Position'], mp.inputs[0])
    def im(s, nc):
        i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f'{TX}/T_{tex}_{s}.jpg', check_existing=True); i.projection = 'BOX'; i.projection_blend = .1; t.links.new(mp.outputs[0], i.inputs[0])
        if nc: i.image.colorspace_settings.name = 'Non-Color'
        return i.outputs[0]
    c = im('cor', 0); al = im('altura', 1); bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .004; t.links.new(al, bp.inputs['Height']); t.links.new(bp.outputs[0], b.inputs['Normal'])
    if cor:
        s = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'], s.inputs[0]); q = t.nodes.new('ShaderNodeMath'); q.operation = 'GREATER_THAN'; q.inputs[1].default_value = alt; t.links.new(s.outputs[2], q.inputs[0]); mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*(cor2 or cor), 1); mx.inputs[7].default_value = (*cor, 1); t.links.new(q.outputs[0], mx.inputs[0]); hs = t.nodes.new('ShaderNodeMix'); hs.data_type = 'RGBA'; hs.blend_type = 'MULTIPLY'; hs.inputs[0].default_value = .55; t.links.new(mx.outputs[2], hs.inputs[6]); bw = t.nodes.new('ShaderNodeMapRange'); bw.inputs[1].default_value = .15; bw.inputs[2].default_value = .65; bw.inputs[3].default_value = .55; bw.inputs[4].default_value = 1.15; t.links.new(al, bw.inputs[0]); t.links.new(bw.outputs[0], hs.inputs[7]); t.links.new(hs.outputs[2], b.inputs[0])
    else: t.links.new(c, b.inputs[0])
    b.inputs['Roughness'].default_value = rug or .6; return m
PAR = dict(popular=((.62, .56, .44), (.20, .29, .30)), apartamento=((.66, .62, .55), (.66, .62, .55)), blindada=((.55, .53, .50), (.55, .53, .50)))[ID]; mp_ = mt('parede', 'reboco', 1.2, *PAR, rug=.62); mc = mt('dentro', 'reboco', 1.2, (.50, .47, .42)); pi = mt('piso', dict(popular='cimento_gasto', apartamento='granito', blindada='granito')[ID], 1.0, rug=dict(popular=.55, apartamento=.22, blindada=.16)[ID])
def cx(a, b, m): bpy.ops.mesh.primitive_cube_add(size=1, location=[(p + q) / 2 for p, q in zip(a, b)]); o = bpy.context.object; o.scale = [q - p for p, q in zip(a, b)]; o.data.materials.append(m); return o
f = .0465 if ID == 'blindada' else .0385; tz = 2.103 + f - .003; yb = {'blindada': .060}.get(ID, .0395 if ID == 'popular' else .044)
for a, b in (((-3, -.0995, 0), (-f, yb - .0005, 2.7)), ((W + f, -.0995, 0), (4, yb - .0005, 2.7)), ((-f, -.0995, tz), (W + f, yb - .0005, 2.7))): cx(a, b, mp_)
cx((-3, -4, -.1), (4, 4, 0), pi); cx((-3, -1.75, 0), (4, -1.65, 2.7), mp_); cx((-3, -1.7, 2.62), (4, 0, 2.7), mc); cx((-3, 3.0, 0), (4, 3.1, 2.7), mc); cx((-3, 0.05, 2.62), (4, 3, 2.7), mc); cx((-3.05, -2, 0), (-2.95, 3, 2.7), mc); cx((3.95, -2, 0), (4.05, 3, 2.7), mc)
def luz(p, alvo, w, h, en, k):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size = w; l.size_y = h; l.energy = en; l.color = k; o = bpy.data.objects.new('l', l); o.location = p; o.rotation_euler = (Vector(alvo) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); CO.objects.link(o); o.visible_camera = False; return o
luz((1.35, -.72, 2.55), (.9, -.5, 0), .26, .26, 36, (1, .84, .64)); luz((-1.9, -1.0, 2.5), (-1.2, -.6, 0), .26, .26, 26, (1, .84, .66)); luz((-.6, 2.2, 1.9), (.7, .2, .7), .9, .9, 7, (.55, .72, 1)); luz((1.3, .9, 2.4), (.7, .5, 0), .3, .3, 16, (1, .86, .70))
luz((.2, 1.9, 2.3), (.5, .5, 1.0), .5, .5, 14, (1, .88, .74)); luz((-.95, -1.5, 1.5), (.7, 0, .85), .10, 1.6, 18 if ID == 'blindada' else 5, (1, .90, .76))   # janela do fim do corredor, de raspao
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = .0
CAM = dict(inteira=((.12, -1.60, 1.42), (.44, 0, 1.02), 22), perto=((.40, -.62, 1.22), (.715, 0, .985), 40), fecho=((.53, -.36, 1.13), (.735, 0, .985), 45), baixo=((.38, -.46, .70), (.72, 0, .90), 40), lado=((.62, -.50, 1.12), (.77, .02, 1.0), 40), batente=((.42, -.42, 1.18), (.815, .02, 1.0), 42), chao=((.20, -.95, 1.05), (.62, .42, .02), 34), dentro=((.10, 1.15, 1.35), (.70, .05, .95), 28), rasante=((.30, -.34, 1.42), (.63, 0, .80), 34), olho=((.05, -.75, 1.42), (.66, 0, .92), 40), aberto=((.86, -.55, 1.28), (.43, .55, 1.0), 38), folha=((.86, .34, 1.14), (.42, .63, .98), 36), crateras=((.30, .30, 1.12), (.80, .02, .98), 40))
sc.render.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('AMOSTRAS', 40)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6; R = os.environ.get('RES', '1200x900').split('x'); sc.render.resolution_x, sc.render.resolution_y = map(int, R); sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .35; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92
c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); CO.objects.link(co); sc.camera = co; c.clip_start = .02
RA = {o.name.split('_')[-1]: o for o in bpy.data.objects if o.type == 'EMPTY' and o.name.startswith(ID + '_')}
for s in L:
    fase, cam = s.split(':'); 
    for n, r in RA.items():
        for o in r.children_recursive: o.hide_render = n != fase
    a, b, lente = CAM[cam]; co.location = a; co.rotation_euler = (Vector(b) - Vector(a)).to_track_quat('-Z', 'Y').to_euler(); c.lens = lente; c.dof.use_dof = cam not in ('inteira',); c.dof.focus_distance = (Vector(b) - Vector(a)).length; c.dof.aperture_fstop = 9; sc.render.filepath = f'{PASTA}/{ID}-{fase}-{cam}.jpg'; bpy.ops.render.render(write_still=True)
