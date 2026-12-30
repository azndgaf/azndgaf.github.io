# Fotos so com os arquivos entregues; cidade ao fundo, luz e o resto do carro sao cenario.
import bpy, sys, os, math, numpy as np
from mathutils import Vector
R = '/home/claude/repo/campo/unreal/'
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
ARQ, SAIDA, CAMS = sys.argv[1].split(','), sys.argv[2], sys.argv[3].split(','); ESC = (sys.argv[4].split(',') if len(sys.argv) > 4 else [])
for a in ARQ: bpy.ops.import_scene.gltf(filepath=a)
novos = {o.name for o in bpy.data.objects}
if os.environ.get('VELHO', '1') == '1':
    bpy.ops.import_scene.gltf(filepath=R + 'exporta/carros/tor-quintal-l0.glb'); SAEM = ('chassi', 'teto_int', 'tampao', 'banco_t', 'painel', 'quadro', 'centro', 'console', 'volante', 'banco_f', 'cinto') + tuple(ESC)
    for o in list(bpy.data.objects):
        if o.name not in novos and o.type == 'MESH' and o.name.startswith(SAEM): bpy.data.objects.remove(o); continue
        if o.name not in novos and o.type == 'MESH' and o.name.startswith('porta_'):   # da porta antiga fica so a lata
            ix = [i for i, m_ in enumerate(o.data.materials) if m_.name.split('.')[0] in ('painel', 'tecido2', 'forro', 'preto', 'preto_liso', 'cromado')]; import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in ix], context='FACES'); bm.to_mesh(o.data); bm.free()
for nm, eixo_, g in [x.split(':') for x in os.environ.get('ABRE', '').split(',') if x]: o = bpy.data.objects[nm]; o.rotation_mode = 'XYZ'; o.rotation_euler[dict(x=0, y=1, z=2)[eixo_]] += math.radians(float(g))
bpy.context.view_layer.update()
if os.environ.get('RADIO'):   # estado do radio, direto do radio.json entregue
    import json; from mathutils import Matrix, Euler; J = json.load(open('/tmp/tq/radio/radio.json')); E_r = [q for q in J['estados'] if q['nome'] == os.environ['RADIO']][0]
    def troca(m, arq): [setattr(n, 'image', bpy.data.images.load('/tmp/tq/radio/' + arq + '.png')) for n in bpy.data.materials[m].node_tree.nodes if n.type == 'TEX_IMAGE']
    troca('M_tq_radio_tela', E_r['tela']); troca('M_tq_radio_vidro', E_r['vidro']); os.environ['TELA'] = '0' if not E_r['acende'] else os.environ.get('TELA', '')or'.30'; bpy.data.materials['M_tq_radio'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1. if E_r['acende'] else 0.
    for n_, q in E_r['pose'].items():
        o = bpy.data.objects[n_]
        if q.get('solta'): W0 = bpy.data.objects['radio'].matrix_world.copy() @ Matrix.Translation((0, -.046, -.0035)); o.parent = None; o.matrix_world = SOLTO = W0 @ Matrix.Translation(q['repouso_pilha']) @ Euler((math.radians(-68), 0, .5)).to_matrix().to_4x4(); continue
        o.matrix_local = o.matrix_local @ Matrix.Translation(q['t']) @ Euler([math.radians(a) for a in q['r']]).to_matrix().to_4x4()
s.render.engine = 'CYCLES'; s.cycles.samples = int(os.environ.get('AM', 32)); s.cycles.use_denoising = True; s.cycles.max_bounces = 7; s.cycles.transparent_max_bounces = 12; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False; s.cycles.sample_clamp_indirect = 6
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']; g = t.nodes.new('ShaderNodeTexGradient'); m = t.nodes.new('ShaderNodeMapping'); tc = t.nodes.new('ShaderNodeTexCoord'); cr = t.nodes.new('ShaderNodeValToRGB'); m.inputs['Rotation'].default_value = (0, math.radians(90), 0); t.links.new(tc.outputs['Generated'], m.inputs[0]); t.links.new(m.outputs[0], g.inputs[0]); t.links.new(g.outputs[0], cr.inputs[0]); t.links.new(cr.outputs[0], bg.inputs[0]); e = cr.color_ramp.elements; e[0].color = (.36, .50, .75, 1); e[1].color = (.36, .50, .75, 1); bg.inputs[1].default_value = float(os.environ.get('CEU', 1.1))
def luz(tipo, p, a, en, tam, c): l = bpy.data.lights.new('l', tipo); l.energy = en; l.color = c; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(a) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); setattr(l, 'angle' if tipo == 'SUN' else 'size', tam); return o
luz('SUN', (3.2, 2.6, 3.0), (0, -.4, .7), float(os.environ.get('SOL', 4.2)), math.radians(1.2), (1., .74, .46)); luz('AREA', (.0, .55, 1.33), (0, -.7, .75), float(os.environ.get('CHEIO', 5)), .5, (1., .86, .70))
# cidade desfocada em volta, a foto da nossa rua
if os.path.exists(R + 'prontos/rua-hotel/foto-do-meio-da-rua.jpg'):
    im = bpy.data.images.load(R + 'prontos/rua-hotel/foto-do-meio-da-rua.jpg'); mt = bpy.data.materials.new('cid'); mt.use_nodes = True; tt = mt.node_tree; b = tt.nodes['Principled BSDF']; ti = tt.nodes.new('ShaderNodeTexImage'); ti.image = im; em = tt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = 1.5; tt.links.new(ti.outputs[0], em.inputs[0]); tt.links.new(em.outputs[0], tt.nodes['Material Output'].inputs[0])
    for k, (x, y, r) in enumerate(((0, -9, 0), (9, 0, 90), (-9, 0, -90), (0, 9, 180))):
        if k == 1 and os.environ.get('LADO') == '1': continue
        me = bpy.data.meshes.new('c'); me.from_pydata([(-9, 0, -1.2), (9, 0, -1.2), (9, 0, 5), (-9, 0, 5)], [], [(0, 1, 2, 3)]); me.materials.append(mt); l = me.uv_layers.new(); [setattr(l.data[i], 'uv', c) for i, c in enumerate(((0, 0), (1, 0), (1, .62), (0, .62)))]; o = bpy.data.objects.new('c', me); s.collection.objects.link(o); o.location = (x, y, 0); o.rotation_euler[2] = math.radians(r); o.visible_shadow = False
me = bpy.data.meshes.new('chao'); me.from_pydata([(-12, -12, 0), (12, -12, 0), (12, 12, 0), (-12, 12, 0)], [], [(0, 1, 2, 3)]); mm = bpy.data.materials.new('chao'); mm.use_nodes = True; mm.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.06, .058, .055, 1); mm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .7; me.materials.append(mm); o = bpy.data.objects.new('chao', me); s.collection.objects.link(o)
if os.environ.get('NOITE') == '1':
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.data.energy = 0
    e[0].color = (.010, .016, .035, 1); e[1].color = (.010, .016, .035, 1); em.inputs[1].default_value = .035
    luz('SPOT', (3.2, -1.8, 4.6), (.2, -.6, .7), 260, .35, (1., .56, .24)) if False else luz('AREA', (3.0, -1.6, 4.4), (.2, -.6, .7), 120, .5, (1., .56, .24))
    for m_ in bpy.data.materials:
        if m_.name.startswith('M_tq_radio_tela'): m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = float(os.environ.get('TELA', .30))
        if m_.name == 'M_tq_radio' and m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value: m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .45
        if m_.name.startswith('M_tq_miudo'): m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.2
if os.environ.get('NOITE') != '1' and 'M_tq_radio_tela' in bpy.data.materials: bpy.data.materials['M_tq_radio_tela'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0 if os.environ.get('TELA') == '0' else .42
s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = float(os.environ.get('EXP', .85))
CAM = dict(radio70=((.21, .035, 1.10), (.0, -.555, .815), 62, 11), radio20=((.03, -.375, .895), (-.004, -.56, .816), 40, 11), radio40g=((-.17, -.335, .895), (.0, -.56, .816), 46, 11), calc=((.30, -.385, .60), (.285, -.485, .215), 28, 8), banco_d=((.02, -.30, .98), (-.34, -.02, .53), 26, 8), vol20=((.36, -.14, 1.17), (.27, -.45, 1.07), 40, 5), tampa_t=((.05, .75, 1.25), (-.25, 1.47, 1.0), 30, 8), canto=((-.10, .0, 1.12), (-.42, -.62, .86), 24, 11), macdentro=((.56, -.12, .97), (.745, -.47, .765), 24, 6), fora34=((2.55, -3.0, 1.25), (.05, -.35, .66), 34, 16), tras34=((-2.6, 3.1, 1.35), (0, .35, .68), 34, 16), roda40=((1.10, -1.42, .42), (.72, -1.232, .285), 25, 8), farol40=((.92, -2.18, .82), (.56, -1.80, .66), 32, 8), macfora=((1.12, -.12, 1.02), (.80, .05, .86), 32, 8), cofre=((.42, -2.12, 1.30), (.02, -1.33, .66), 26, 11), mala=((-.25, 2.35, 1.30), (0, 1.48, .58), 27, 11), risco=((-1.45, .15, .95), (-.80, .45, .64), 28, 11), vidrot=((.25, 2.35, 1.25), (.02, 1.45, 1.13), 34, 11), portae=((-.05, .10, 1.10), (.75, -.36, .66), 24, 11), chao=((.30, .02, .98), (.31, -.60, .22), 26, 8), tras=((.12, -.30, 1.18), (-.05, .95, .66), 22, 11), teto=((.10, .30, 1.02), (0, -.40, 1.27), 24, 8), bola=((.12, -.02, 1.18), (.01, -.36, 1.23), 34, 5), motorista=((.345, .12, 1.15), (.10, -.62, .86), 19, 11), painel40=((.10, -.215, .985), (.0, -.575, .815), 30, 8), quadro=((.345, -.225, 1.105), (.345, -.64, .955), 38, 11), luva=((-.24, -.18, .98), (-.33, -.65, .80), 28, 8), console=((.20, -.02, .82), (.0, -.32, .43), 28, 8), pes=((.40, -.32, .66), (.34, -.80, .36), 24, 5), difusor=((.44, -.30, 1.0), (.583, -.61, .893), 42, 5), rasgo=((.78, -.28, .80), (.565, -.12, .485), 40, 8), banco40=((.72, -.36, .98), (.36, .02, .60), 27, 11), banco=((1.05, -.62, 1.12), (.33, .12, .66), 30, 11), volante=((.33, -.04, 1.05), (.345, -.42, .92), 30, 8), tudo=((1.35, -.05, 1.25), (.0, -.35, .72), 24, 11), porta=((.92, .28, 1.12), (.05, -.50, .72), 21, 11))
s.render.resolution_x, s.render.resolution_y = [int(x) for x in os.environ.get('RES', '1200x800').split('x')]; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 93
LADO = ('porta_f_e', 'porta_t_e', 'vidro_l1_e', 'vidro_l0_e', 'vidro_l2_e', 'retrovisor_e')
for n in CAMS:
    p, a, l, f = CAM[n]; c = bpy.data.cameras.new(n); c.lens = l; c.clip_start = .01; c.dof.use_dof = True; c.dof.focus_distance = (Vector(a) - Vector(p)).length; c.dof.aperture_fstop = f; o = bpy.data.objects.new(n, c); s.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(a) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); s.camera = o
    for q in bpy.data.objects:
        if q.name.startswith('cabine_vidro'): q.hide_render = n in ()
    fora = n in ('banco', 'banco40', 'rasgo', 'tudo', 'porta'); 
    for q in bpy.data.objects:
        if q.name.startswith(LADO) or 'porta_f_e' in q.name or 'porta_t_e' in q.name or q.name == 'flanela': q.hide_render = fora
    s.render.filepath = f'{SAIDA}/{n}.jpg'; bpy.ops.render.render(write_still=True)
