import bpy, numpy as np, math, os
from mathutils import Matrix, Vector
from malha import *; from fisica import *
RAIZ = '/home/claude/repo/campo/unreal/prontos/saco/'; MAT = RAIZ + '../../exporta/materiais/'; DADOS = {'mercado': 'tm', 'saco30': 't30', 'saco100': 't100', 'rasgado': 'tr'}
def limpa(): bpy.ops.wm.read_factory_settings(use_empty=True)
def imagem(p, cor=False): i = bpy.data.images.load(p, check_existing=True); i.colorspace_settings.name = 'sRGB' if cor else 'Non-Color'; return i
def material(nome, jogo=False):
    m = bpy.data.materials.new('M_' + nome); m.use_nodes = True; T = m.node_tree; N = T.nodes; K = T.links.new; b = N['Principled BSDF']; uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'
    def tex(p, cor=False, v=None): t = N.new('ShaderNodeTexImage'); t.image = imagem(p, cor); K((v or uv).outputs[0], t.inputs['Vector']); return t
    n = tex(RAIZ + f'T_{nome}_normal.png'); nm = N.new('ShaderNodeNormalMap'); nm.uv_map = 'UVMap'; K(n.outputs[0], nm.inputs['Color']); K(nm.outputs[0], b.inputs['Normal']); branco = nome == 'mercado'
    if branco: c = tex(RAIZ + 'T_mercado_cor.jpg', True); K(c.outputs[0], b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = (.010, .010, .012, 1)
    b.inputs['Roughness'].default_value = .36 if branco else .30
    if jogo: return m
    # receita da Unreal, igual à do LEIA: ruga que cresce quando amassa, sujeira, rasgo, luz que atravessa
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3, 2, 1) if nome != 'saco100' else (4, 3, 1); K(uv.outputs[0], mp.inputs[0]); r = tex(RAIZ + 'T_saco_ruga_normal.png', v=mp); mx = N.new('ShaderNodeMix'); mx.data_type = 'VECTOR'; soma = N.new('ShaderNodeVectorMath'); soma.operation = 'ADD'; su = N.new('ShaderNodeVectorMath'); su.operation = 'SUBTRACT'; su.inputs[1].default_value = (.5, .5, 1); K(r.outputs[0], su.inputs[0]); es = N.new('ShaderNodeVectorMath'); es.operation = 'SCALE'; es.name = 'amassa'; es.inputs['Scale'].default_value = .30; K(su.outputs[0], es.inputs[0]); K(n.outputs[0], soma.inputs[0]); K(es.outputs[0], soma.inputs[1]); K(soma.outputs[0], nm.inputs['Color']); N.remove(mx)
    k = tex(RAIZ + f'T_{nome}_mask.png'); sp = N.new('ShaderNodeSeparateColor'); K(k.outputs[0], sp.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .30 if not branco else .36; mr.inputs['To Max'].default_value = .72; K(sp.outputs[0], mr.inputs[0]); K(mr.outputs[0], b.inputs['Roughness'])
    if not branco: cm = N.new('ShaderNodeMix'); cm.data_type = 'RGBA'; cm.inputs[6].default_value = (.010, .010, .012, 1); cm.inputs[7].default_value = (.055, .048, .040, 1); K(sp.outputs[0], cm.inputs[0]); K(cm.outputs[2], b.inputs['Base Color'])
    fora = N['Material Output']; ult = b.outputs[0]
    if branco: tr = N.new('ShaderNodeBsdfTranslucent'); K(c.outputs[0], tr.inputs[0]); K(nm.outputs[0], tr.inputs['Normal']); ms = N.new('ShaderNodeMixShader'); ms.inputs[0].default_value = .35; K(ult, ms.inputs[1]); K(tr.outputs[0], ms.inputs[2]); ult = ms.outputs[0]
    ab = N.new('ShaderNodeMath'); ab.operation = 'LESS_THAN'; ab.name = 'rasgo'; ab.inputs[1].default_value = 1.1; K(sp.outputs[1], ab.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; K(ab.outputs[0], mu.inputs[0]); gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .5; K(sp.outputs[2], gt.inputs[0]); K(gt.outputs[0], mu.inputs[1]); ts = N.new('ShaderNodeBsdfTransparent'); m2 = N.new('ShaderNodeMixShader'); K(mu.outputs[0], m2.inputs[0]); K(ts.outputs[0], m2.inputs[1]); K(ult, m2.inputs[2]); K(m2.outputs[0], fora.inputs[0]); return m
def objeto(nome, G, m, V=None):
    me = bpy.data.meshes.new(nome); me.from_pydata((G['V'] if V is None else V).tolist(), [], G['F']); u = me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv', np.array([x for f in G['uv'] for x in f], 'f').ravel()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(m); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o
def poe_v(o, V): o.data.vertices.foreach_set('co', V.astype('f').ravel()); o.data.update()
def chao(qual='calcada_geo', t=4., esc=1.0, molhado=.5):
    bpy.ops.mesh.primitive_plane_add(size=16); o = bpy.context.object; m = bpy.data.materials.new('chao'); m.use_nodes = True; N = m.node_tree.nodes; K = m.node_tree.links.new; b = N['Principled BSDF']; g = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / t,) * 3; K(g.outputs['Object'], mp.inputs[0])
    for s, soc in (('cor', 'Base Color'), ('normal', 'Normal'), ('orm', 'Roughness')):
        i = N.new('ShaderNodeTexImage'); i.image = imagem(MAT + f'T_{qual}_{s}.jpg', s == 'cor'); K(mp.outputs[0], i.inputs[0])
        if s == 'normal': n = N.new('ShaderNodeNormalMap'); K(i.outputs[0], n.inputs['Color']); K(n.outputs[0], b.inputs['Normal'])
        elif s == 'orm': sp = N.new('ShaderNodeSeparateColor'); K(i.outputs[0], sp.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 1 - molhado; K(sp.outputs[1], mu.inputs[0]); K(mu.outputs[0], b.inputs[soc])
        else: K(i.outputs[0], b.inputs[soc])
    o.data.materials.append(m); return o
def luz(ceu=.55, sol=2.2, dia=True):
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; N = w.node_tree.nodes; K = w.node_tree.links.new; tc = N.new('ShaderNodeTexCoord'); se = N.new('ShaderNodeSeparateXYZ'); ra = N.new('ShaderNodeValToRGB'); K(tc.outputs['Generated'], se.inputs[0]); K(se.outputs[2], ra.inputs[0]); e = ra.color_ramp.elements; e[0].position = .02; e[0].color = (.10, .095, .09, 1); e[1].position = .42; e[1].color = (.62, .70, .80, 1); K(ra.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = ceu
    for loc, en, sx, sy, c in (((-2.2, -1.2, 2.6), 60 * sol, 1.6, .5, (1, .95, .88)), ((2.6, 1.6, 2.2), 45 * sol, 1.2, .35, (.85, .92, 1))):
        l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.energy = en; l.size = sx; l.size_y = sy; l.color = c; o = bpy.data.objects.new('l', l); o.location = loc; o.rotation_euler = (Vector((0, 0, .1)) - o.location).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
def camera(de, para, mm=45, f=None):
    sc = bpy.context.scene; c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); o.location = de; o.rotation_euler = (Vector(para) - Vector(de)).to_track_quat('-Z', 'Y').to_euler(); c.lens = mm; sc.collection.objects.link(o); sc.camera = o
    if f: c.dof.use_dof = True; c.dof.focus_distance = (Vector(para) - Vector(de)).length; c.dof.aperture_fstop = f
def tira(p, w, h, am):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = am; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6; sc.cycles.transparent_max_bounces = 8; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.use_persistent_data = True; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 90; sc.render.filepath = p; bpy.ops.render.render(write_still=True)
