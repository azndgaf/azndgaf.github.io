# Matéria para foto a 20 cm: polímero fosco e aço usado, em metros. Do Designer de interiores 1 para o Armeiro.
# No Blender:  import de_perto as D;  obj.data.materials.append(D.polimero());  D.estudio(cena, alvo)
import bpy, math; from mathutils import Vector
lin = lambda h: tuple((lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)
class N_:      # atalhos: cada linha é um nó
    def __init__(s, nome): s.m = bpy.data.materials.new(nome); s.m.use_nodes = True; s.t = s.m.node_tree; s.b = s.t.nodes['Principled BSDF']; s.p = s.n('TexCoord').outputs['Object']
    def n(s, tp, **k): q = s.t.nodes.new('ShaderNode' + tp); [setattr(q, a, b) for a, b in k.items()]; return q
    def e(s, soq, v): s.t.links.new(v, soq) if hasattr(v, 'node') else v is not None and setattr(soq, 'default_value', v)
    def ruido(s, por_metro, esc=(1, 1, 1), det=5., r=.55): m = s.n('Mapping'); s.e(m.inputs[0], s.p); m.inputs[3].default_value = esc; q = s.n('TexNoise'); s.e(q.inputs['Vector'], m.outputs[0]); q.inputs['Scale'].default_value = por_metro; q.inputs['Detail'].default_value = det; q.inputs['Roughness'].default_value = r; return q.outputs[0]
    def grao(s, por_metro): q = s.n('TexVoronoi', feature='SMOOTH_F1'); s.e(q.inputs['Vector'], s.p); q.inputs['Scale'].default_value = por_metro; q.inputs['Smoothness'].default_value = .35; return q.outputs[0]
    def c(s, op, a, b): q = s.n('Math', operation=op); s.e(q.inputs[0], a); s.e(q.inputs[1], b); return q.outputs[0]
    def faixa(s, x, a, b, c=0., d=1.): q = s.n('MapRange', interpolation_type='SMOOTHSTEP'); [s.e(q.inputs[i], v) for i, v in enumerate((x, a, b, c, d))]; return q.outputs[0]
    def mist(s, a, b, f): q = s.n('Mix', data_type='RGBA'); s.e(q.inputs[0], f); s.e(q.inputs[6], a); s.e(q.inputs[7], b); return q.outputs[2]
    def num(s, a, b, f): q = s.n('Mix', data_type='FLOAT'); s.e(q.inputs[0], f); s.e(q.inputs[2], a); s.e(q.inputs[3], b); return q.outputs[0]
    def oclusao(s, d, dentro=False): q = s.n('AmbientOcclusion', samples=6, inside=dentro); q.inputs['Distance'].default_value = d; return q.outputs['AO']
    def quina(s, d): return s.faixa(s.oclusao(d, True), .80, .45)      # 1 na aresta que salta
    def fresta(s, d): return s.faixa(s.oclusao(d), .70, .25)      # 1 no fundo do canto
    def mao(s, pontos): # (x, y, z, raio) em metros: onde o dedo passa
        o = 0.
        for x, y, z, r in pontos: q = s.n('VectorMath', operation='DISTANCE'); s.e(q.inputs[0], s.p); q.inputs[1].default_value = (x, y, z); o = s.c('MAXIMUM', o, s.faixa(q.outputs[1], r, r * .25))
        return s.c('MULTIPLY', o, s.faixa(s.ruido(260), .30, .60, .45, 1.))
    def fim(s, cor, rug, met, *relevos): # relevos: (altura 0..1, metros)
        nor = None
        for h, d in relevos: q = s.n('Bump'); q.inputs['Distance'].default_value = d; s.e(q.inputs['Height'], h); s.e(q.inputs['Normal'], nor); nor = q.outputs[0]
        i = s.b.inputs; s.e(i['Base Color'], cor); s.e(i['Roughness'], rug); s.e(i['Metallic'], met); s.e(i['Normal'], nor); return s.m
def polimero(nome='polimero', cor='1f2022', dedos=()):
    s = N_(nome); g = s.grao(2300); q = s.quina(.0007); f = s.fresta(.0016); d = s.mao(dedos); m = s.ruido(55); r1 = s.faixa(s.ruido(900, (.035, 1, 1), 3), .70, .73); r1 = s.c('MULTIPLY', r1, s.faixa(s.ruido(40), .52, .62)); po = s.c('MULTIPLY', f, s.faixa(s.ruido(700), .35, .65))
    c = s.mist(lin(cor), lin('2a2a2b'), m); c = s.mist(c, lin('37383a'), s.c('MULTIPLY', q, .7)); c = s.mist(c, lin('141516'), s.c('MULTIPLY', d, .22)); c = s.mist(c, lin('5d5c59'), s.c('MULTIPLY', r1, .5)); c = s.mist(c, lin('8a8069'), s.c('MULTIPLY', po, .38))
    ru = s.faixa(m, .3, .7, .52, .62); ru = s.num(ru, .33, s.c('MULTIPLY', d, .85)); ru = s.num(ru, .44, q); ru = s.num(ru, .92, po); return s.fim(c, ru, 0., (s.c('MULTIPLY', g, s.num(1., .25, d)), .000045), (r1, -.00001), (s.ruido(60, det=2), .00012))
def aco(nome='aco', cor='5a5d61', nu='b9b6ae', dedos=()):
    s = N_(nome); q = s.quina(.0006); f = s.fresta(.0014); d = s.mao(dedos); m = s.ruido(45); esc = s.ruido(1500, (.02, 1, 1), 2); g = s.c('ADD', q, s.c('MULTIPLY', s.c('SUBTRACT', s.ruido(520, det=6), .5), .9)); gasto = s.faixa(g, .34, .46); r1 = s.c('MULTIPLY', s.faixa(s.ruido(700, (.03, 1, 1), 3), .70, .725), s.faixa(s.ruido(35), .50, .62)); ol = s.c('MULTIPLY', f, s.faixa(s.ruido(600), .35, .65)); fer = s.c('MULTIPLY', f, s.faixa(s.ruido(900, det=7), .60, .66))
    c = s.mist(lin(cor), lin('6a6c6e'), m); c = s.mist(c, lin('7a6f60'), s.c('MULTIPLY', d, .30)); c = s.mist(c, lin(nu), gasto); c = s.mist(c, lin(nu), s.c('MULTIPLY', r1, .75)); c = s.mist(c, lin('6d6352'), s.c('MULTIPLY', ol, .45)); c = s.mist(c, lin('5a3420'), s.c('MULTIPLY', fer, .5))
    ru = s.faixa(m, .3, .7, .36, .46); ru = s.c('ADD', ru, s.c('MULTIPLY', s.c('SUBTRACT', esc, .5), .14)); ru = s.num(ru, .27, gasto); ru = s.num(ru, .30, s.c('MULTIPLY', d, .6)); ru = s.num(ru, .85, ol); me = s.num(1., .15, ol); return s.fim(c, ru, me, (esc, .000004), (s.ruido(2600, det=2), .000008), (s.c('MAXIMUM', gasto, r1), -.00001), (s.ruido(50, det=2), .00004))
def estudio(S, alvo, k=1.):      # janela de lado, tira fina atrás para riscar a quina, rebatedor quente fraco e um painel largo junto da câmera: é o que o aço reflete
    A = Vector(alvo)
    for p, w, c, x, y in (((-.28, -.30, .34), 2.6, (.86, .93, 1), .34, .22), ((.10, .34, .22), 1.7, (1, 1, 1), .42, .025), ((.34, -.16, .05), .5, (1, .72, .46), .20, .20), ((-.16, -.62, .20), 3.4, (.95, .97, 1), .50, .16)):
        l = bpy.data.lights.new('l', 'AREA'); l.energy = w * k; l.color = c; l.shape = 'RECTANGLE'; l.size, l.size_y = x, y; o = bpy.data.objects.new('l', l); S.collection.objects.link(o); o.location = A + Vector(p); o.rotation_euler = (A - o.location).to_track_quat('-Z', 'Y').to_euler()
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .56, .65, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .05; S.render.engine = 'CYCLES'; S.cycles.use_denoising = True; S.cycles.sample_clamp_indirect = 3; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
def lente(S, de, para, mm=60, f=11): c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); S.collection.objects.link(o); o.location = de; o.rotation_euler = (Vector(para) - Vector(de)).to_track_quat('-Z', 'Y').to_euler(); c.lens = mm; c.clip_start = .005; c.dof.use_dof = True; c.dof.focus_distance = (Vector(para) - Vector(de)).length; c.dof.aperture_fstop = f; S.camera = o
