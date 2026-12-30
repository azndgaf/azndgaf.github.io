# O gasto do Everaldo por cima do Cidadão pronto: só textura, no mesmo UV. python3 pele.py painel|volante|simbolo|bafo  -> $KTMP/T_eve_*
import sys, os, math, json; AQ = os.path.dirname(os.path.abspath(__file__)); CP = AQ + '/../../../unreal/prontos/carros/'; sys.path[:0] = [CP + 'comum']; import bpy, numpy as np; from mathutils import Vector; from nos import K, c3; from PIL import Image, ImageFilter
TMP = os.environ.get('KTMP', '/tmp/cv/'); CI = CP + 'cidadao/'; X0 = .3695; RM = .1660; C0 = Vector((X0, -.535, .920)); W = Vector((0, .9135, .4067)); V_ = Vector((0, -.4067, .9135)); IG = (.3155, -.596, .860); VENTOSA = (-.165, -.775)
aro = lambda g, d=0: tuple(C0 + Vector((-1, 0, 0)) * (RM * math.cos(math.radians(g))) + V_ * (RM * math.sin(math.radians(g))) + W * d)      # 90 em cima, 180 na esquerda dele
def comeca(nome, orig):
    s = K(nome); s._c['Object'] = s.geo('Position'); a = [s.img(CI + f'T_cid_{orig}_{t}.jpg')[0] for t in ('cor', 'normal', 'orm')]; [setattr(q.node.image.colorspace_settings, 'name', 'Non-Color') for q in a[1:]]; sp = s.n('SeparateColor'); s.liga(a[2], sp.inputs[0]); return s, a[0], a[1], sp.outputs
def lugar(s, L):
    r = 0.
    for i, (p, a, f) in enumerate(L): q = s.vezes(s.perto(p, a), f); r = q if i == 0 else s.mat('MAXIMUM', r, q)
    return r
def normal(s, im, liso, alto=None, d=.0001): q = s.n('NormalMap'); s.liga(s.mist(im, (.5, .5, 1, 1), liso), q.inputs['Color']); return s.relevo(alto, d, 1., q.outputs[0]) if alto is not None else q.outputs[0]
def lum(s, c): q = s.n('RGBToBW'); s.liga(c, q.inputs[0]); return q.outputs[0]
def volante():
    s, cor, nor, (ao, rug, met) = comeca('eve_volante', 'volante'); P = s.geo('Position'); d = s.n('VectorMath', operation='SUBTRACT'); s.liga(P, d.inputs[0]); d.inputs[1].default_value = C0; dot = s.n('VectorMath', operation='DOT_PRODUCT'); s.liga(d.outputs[0], dot.inputs[0]); dot.inputs[1].default_value = W; h = dot.outputs['Value']; le = s.n('VectorMath', operation='LENGTH'); s.liga(d.outputs[0], le.inputs[0]); r = s.mat('SQRT', s.mat('SUBTRACT', s.vezes(le.outputs['Value'], le.outputs['Value']), s.vezes(h, h))); aro_ = s.vezes(s.faixa(r, RM - .0146, RM - .0138), s.faixa(r, RM + .03, RM + .02))
    velho = s.vezes(lugar(s, [(aro(g, z), .085, 1.) for g, z in ((150, .01), (178, .008), (35, .012))]), aro_); lu = lum(s, cor); casca = s.corta(s.vezes(s.faixa(lu, .026, .040), s.faixa(velho, .02, .12)))
    # mão esquerda parada às dez e meia o dia inteiro; a direita só às duas, porque vive no celular
    n1, n2 = s.ruido(26, d=6, r=.62), s.ruido(110, d=5); mao = lugar(s, [(aro(g, .008), .060, f) for g, f in ((168, .75), (156, 1.), (144, 1.), (132, 1.), (120, .8), (108, .45), (206, .5), (38, .6), (28, .55))]); g = s.vezes(s.faixa(s.soma(mao, s.vezes(s.mat('SUBTRACT', n1, .5), .9)), .28, .78), aro_); borda = s.vezes(s.um(s.faixa(s.mat('ABSOLUTE', s.mat('SUBTRACT', g, .35)), .05, .30)), aro_, s.faixa(n2, .42, .6))
    b = s.mist(cor, s.mist(c3(.013, .0125, .0125), c3(.024, .023, .022), n2), casca); b = s.mist(b, s.mist(c3(.0062, .0056, .0054), c3(.0115, .0100, .0092), n2), s.vezes(g, .92)); b = s.mist(b, c3(.050, .040, .031), s.vezes(borda, .30)); costura = s.vezes(s.faixa(r, RM - .0138, RM - .0146), s.faixa(r, RM - .024, RM - .019), s.faixa(mao, .05, .5)); b = s.mist(b, c3(.075, .058, .042), s.vezes(costura, s.faixa(lu, .10, .2), .75))
    ru = s.mist(rug, .50, casca); ru = s.mist(ru, s.soma(.155, s.vezes(s.faixa(n1, .3, .7), .09), s.vezes(s.faixa(n2, .45, .7), .06)), s.vezes(g, .95)); ru = s.soma(ru, s.vezes(borda, .10)); polegar = lugar(s, [(tuple(C0 + Vector((x, 0, 0)) + V_ * z + W * .012), .016, 1.) for x, z in ((.108, 0), (-.108, .009))]); ru = s.corta(s.mist(ru, .22, s.vezes(polegar, .7)))
    alto = s.soma(s.vezes(s.ruido(300, d=3), .35), s.vezes(s.vor(210, tipo='DISTANCE_TO_EDGE'), .6)); return s.fim(b, ru, normal(s, nor, s.corta(s.soma(casca, s.vezes(g, .80))), s.vezes(alto, s.soma(.25, s.vezes(casca, .6)), aro_), .00012), Metallic=met), ao
def painel():
    s, cor, nor, (ao, rug, met) = comeca('eve_painel', 'painel'); P = s.geo('Position'); y, z, x = s.eixo(P, 1), s.eixo(P, 2), s.eixo(P, 0); cima = s.faixa(s.eixo(s.geo('Normal'), 2), .30, .75); escuro = s.faixa(lum(s, cor), .16, .08)
    dx, dy = s.mat('SUBTRACT', x, VENTOSA[0]), s.mat('SUBTRACT', y, VENTOSA[1]); dv = s.mat('SQRT', s.soma(s.vezes(dx, dx), s.vezes(dy, dy))); dentro = s.vezes(s.faixa(dv, .0325, .0295), s.faixa(z, .90, .93)); anel = s.vezes(s.faixa(dv, .0275, .0295), s.faixa(dv, .0345, .0325), s.faixa(z, .90, .93), s.faixa(s.ruido(70, d=4), .36, .52))
    # sol: perto do vidro, mais do lado de fora; o plástico desbota e resseca
    m = s.ruido(4., d=5); sol = s.vezes(cima, s.faixa(s.soma(s.vezes(y, -1.), s.vezes(s.mat('SUBTRACT', m, .5), .10)), .72, .83), s.faixa(z, .88, .95), escuro); sol = s.vezes(sol, s.um(s.vezes(dentro, .85))); b = s.mist(cor, c3(.112, .098, .080), s.vezes(sol, .85)); trinca = s.vezes(s.faixa(s.vor(46, s.torto(.02, 14.), 'DISTANCE_TO_EDGE'), 0., .018, 1., 0.), sol, s.faixa(s.ruido(5, d=3), .56, .66)); b = s.mist(b, c3(.016, .014, .012), s.vezes(trinca, .55)); b = s.mist(b, c3(.20, .185, .155), s.vezes(anel, .8))
    # pó só na fresta e no fundo do difusor: o pano dele não entra ali; na frente do passageiro está limpo
    lado = s.faixa(x, -.25, .10, .30, 1.); fr = s.vezes(s.faixa(ao, .22, .66, 1., 0.), s.faixa(s.ruido(38, d=6), .34, .60), s.faixa(s.eixo(s.geo('Normal'), 2), -.35, .10, .15, 1.), lado, escuro); b = s.mist(b, c3(.23, .20, .155), s.vezes(fr, .62)); fel = s.vezes(fr, s.faixa(s.ruido(800, d=2), .55, .68)); b = s.mist(b, c3(.38, .34, .28), s.vezes(fel, .5))
    # chave: risco curto em leque em volta da ignição e o arco que o chaveiro varre
    ri = 0.
    for i, a in enumerate((.2, .9, 1.7, 2.6)): l = s.vezes(s.faixa(s.ruido(1., s.mapa(e=(60, 1500, 1500), d=(i, 3 * i, 5), g=(a, a * .7, a)), d=2), .64, .69), s.faixa(s.ruido(90, s.mapa(d=(i * 3, 1, 0)), d=2), .48, .58)); ri = l if i == 0 else s.mat('MAXIMUM', ri, l)
    ch = s.corta(s.vezes(ri, lugar(s, [(IG, .040, 1.), ((.262, -.600, .800), .050, .8), ((.330, -.600, .815), .030, .7)]), 1.3)); b = s.mist(b, c3(.155, .150, .140), s.vezes(ch, .8))
    toque = lugar(s, [((.103, -.690, .888), .017, 1.), ((0, -.700, .793), .020, 1.), ((.0745, -.700, .793), .019, .8), ((.45, -.55, .93), .03, .5)]); dedo = s.vezes(s.faixa(s.ruido(55, d=5), .48, .66), s.faixa(y, -.70, -.66), s.faixa(z, .72, .80), s.faixa(s.mat('ABSOLUTE', x), .16, .12)); ru = s.soma(rug, s.vezes(sol, .16), s.vezes(anel, .10), s.vezes(fr, .25), s.vezes(ch, .10), s.vezes(dedo, .10)); ru = s.corta(s.mist(ru, .17, s.vezes(toque, .75)))
    return s.fim(b, ru, normal(s, nor, s.vezes(toque, .6), s.soma(s.vezes(ch, -1.), s.vezes(trinca, -1.2), s.vezes(fel, .8)), .00010), Metallic=s.vezes(met, s.um(s.vezes(fr, .6)))), ao
def cena(): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=CI + 'cidadao-interior.gltf')
def assa(nome, r, r2):
    cena(); alvo = 'M_cid_' + nome; S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.use_denoising = False; S.render.bake.margin = 10; m, ao = globals()[nome](); t = m.node_tree; b = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); out = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); im = t.nodes.new('ShaderNodeTexImage'); t.nodes.active = im; em = t.nodes.new('ShaderNodeEmission'); cb = t.nodes.new('ShaderNodeCombineColor'); t.links.new(ao, cb.inputs[0]); [t.links.new(b.inputs[q].links[0].from_socket, cb.inputs[i]) for i, q in ((1, 'Roughness'), (2, 'Metallic'))]; obs = []
    vaz = bpy.data.materials.new('nada'); vaz.use_nodes = True; q = vaz.node_tree.nodes.new('ShaderNodeTexImage'); q.image = bpy.data.images.new('lixo', 8, 8); vaz.node_tree.nodes.active = q
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        tem = False
        for sl in o.material_slots:
            if sl.material and sl.material.name.startswith(alvo): sl.material = m; tem = True
            else: sl.material = vaz
        o.hide_render = not tem; tem and obs.append(o)
    [o.select_set(o in obs) for o in S.objects]; bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.join(); ob = bpy.context.view_layer.objects.active
    for tipo, k, am in (('cor', r, 4), ('normal', r, 3), ('orm', r2, 4)):
        g = bpy.data.images.new(tipo, k, k); g.colorspace_settings.name = 'sRGB' if tipo == 'cor' else 'Non-Color'; im.image = g; [t.links.remove(l) for l in list(em.inputs[0].links)]; t.links.new(b.outputs[0] if tipo == 'normal' else em.outputs[0], out.inputs[0])
        if tipo != 'normal': t.links.new(b.inputs['Base Color'].links[0].from_socket if tipo == 'cor' else cb.outputs[0], em.inputs[0])
        S.cycles.samples = am; bpy.ops.object.bake(type='NORMAL' if tipo == 'normal' else 'EMIT'); p = np.zeros(k * k * 4, np.float32); g.pixels.foreach_get(p); Image.fromarray((np.clip(p.reshape(k, k, 4)[::-1, :, :3], 0, 1) * 255 + .5).astype(np.uint8)).save(f'{TMP}T_eve_{nome}_{tipo}.jpg', quality=92); print(nome, tipo, flush=True)
def simbolo():      # apagado só no que ele usa: volume, vento, atender
    import cv2; cena(); im = np.array(Image.open(CI + 'T_cid_simbolo_cor.png').convert('RGBA')).astype(np.float32); H, L = im.shape[:2]; r = np.random.default_rng(5); no = sum(cv2.resize(r.random((n, n)).astype(np.float32), (L, H), interpolation=cv2.INTER_CUBIC) * a for n, a in ((60, .5), (190, .35), (500, .15))); alvo = [(p, q) for p, q in (((.103, -.690, .888), .024), ((0, -.700, .793), .026), (tuple(C0 + Vector((-.0985, 0, 0)) + V_ * .009 + W * .011), .013), (tuple(C0 + Vector((.118, 0, 0)) + V_ * .009 + W * .011), .012))]; usa = np.zeros((H, L), bool); outro = np.zeros((H, L), bool)
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        me = o.data; uv = me.uv_layers[0].data
        for p in me.polygons:
            if not me.materials[p.material_index].name.startswith('M_simbolo'): continue
            c = o.matrix_world @ p.center; t = np.array([[uv[l].uv[0] * L, (1 - uv[l].uv[1]) * H] for l in p.loop_indices], np.int32); m = np.zeros((H, L), np.uint8); cv2.fillConvexPoly(m, t, 1); perto = any((c - Vector(q)).length < a for q, a in alvo); (usa if perto else outro).__ior__(m > 0)
    print('símbolos gastos', usa.sum(), 'divididos com outro botão', (usa & outro).sum()); k = np.clip((no - .47) / .10, 0, 1); im[..., 3] = np.where(usa & ~outro, im[..., 3] * (.10 + .90 * k), im[..., 3]); Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(TMP + 'T_eve_simbolo_cor.png')
def bafo():      # película no vidro, com o arco da flanela, dedo, e a metade de um adesivo que não saiu
    import cv2; n = 1024; r = np.random.default_rng(9); no = lambda k, a=1: cv2.resize(r.random((k, k * a)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC); u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n)); a = .030 + .050 * no(7) + .035 * no(40)      # u: 0 passageiro, 1 motorista; v: 0 embaixo
    for cx, cy, r0, r1, f in ((.80, -.15, .16, .86, .85), (.30, -.25, .30, .72, .6)): d = np.hypot((u - cx) * 1.5, v - cy); fa = np.clip((d - r0) / .05, 0, 1) * np.clip((r1 - d) / .05, 0, 1); raio = np.interp(d * 160, np.arange(400), r.random(400)); a = a * (1 - f * fa) + .050 * fa * np.clip(raio - .62, 0, 1) + .055 * np.exp(-((d - r1) / .012) ** 2) * no(30)
    for i in range(9): x, y, g = .06 + r.random() * .30, .10 + r.random() * .32, r.normal() * .5; X, Y = (u - x) * 1.5, v - y; p, q = X * math.cos(g) + Y * math.sin(g), -X * math.sin(g) + Y * math.cos(g); e = np.clip(1 - np.hypot(p / .0105, q / .0150), 0, 1); a += .16 * np.clip(e * 3, 0, 1) * (.45 + .55 * np.sin(np.hypot(p * 900, (q + .004) * 700)))
    L = np.dstack([np.full((n, n), k, np.float32) for k in (206, 210, 208)]); s = (np.abs(u - .055) < .030) & (np.abs(v - .10) < .055); rasga = no(24) * .6 + no(90) * .4 + (u - .055) * 9; pap = np.clip((rasga - .42) / .05, 0, 1) * s; cola_ = s * .22; a = np.maximum(np.maximum(a, cola_), pap * .93); fib = 200 + 34 * no(200); L = L * (1 - pap[..., None]) + np.dstack([fib, fib * .97, fib * .88]) * pap[..., None]; faixa_ = pap * (np.abs(v - .125) < .018) * (no(60) > .35); L = L * (1 - faixa_[..., None]) + np.array([52, 96, 122]) * faixa_[..., None]; b = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); a *= np.clip(b / .03, 0, 1); Image.fromarray(np.dstack([L, a.clip(0, 1) * 255])[::-1].clip(0, 255).astype(np.uint8), 'RGBA').save(TMP + 'T_eve_bafo_cor.png')
for q in sys.argv[1:]: {'painel': lambda: assa('painel', 4096, 2048), 'volante': lambda: assa('volante', 2048, 2048), 'simbolo': simbolo, 'bafo': bafo}[q]()
