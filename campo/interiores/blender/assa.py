# Assa um conjunto em cor, relevo (OpenGL) e oclusão/rugosidade/metal. python3 assa.py CONJUNTO ...
import sys, os, json, time; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from base import *
from PIL import Image
TMP = '/tmp/c/'; bpy.ops.wm.open_mainfile(filepath=TMP + os.environ.get('BL', 'loja.blend')); S = bpy.context.scene
class It:
    def __init__(s, me, M_): s.me = me; s.M = M_; s.color = (1, 1, 1, 1)
t = open(AQ + '/loja.py').read(); exec(t[t.index('CA = {}'):t.index('def S_(')].replace('if vp.any(): L_', "if vp.any(): print('desviraria', me.name)\n        if False: L_"), globals())      # aqui a ordem dos cantos não pode mudar: a UV volta para a malha original
LG = json.load(open(TMP + os.environ.get('LU', 'lugares.json'))); NM = {k: v['nome'] for k, v in LG['soltos'].items()}; [NM.setdefault(o.name, o.data['solto']) for o in S.objects if o.name.startswith('S_')]
FR1 = 'laranja limao tomate maca manga goiaba mamao pim_verm pim_amar pim_verde cenoura berinjela mexerica siciliano pera maracuja'.split(); FR2 = 'chuchu beterraba pepino abacate roxa batata cebola doce repolho alface couve cheiro coco melancia meia_melancia abobora abacaxi uva banana cacho_banana alho'.split()
def qual(o):
    n = o.name
    if n.startswith('S_'):
        k = NM[n]
        return 'fruta1' if k in FR1 else 'fruta2' if k in FR2 else 'caixote' if k.startswith('caixote') else 'cartaz' if k.startswith('cartaz') else 'mercearia' if o.data.name.startswith('P_') else 'coisas'
    if n.startswith('aceso') or 'vidro' in n: return None
    return {'reboco': 'reboco', 'chao': 'chao', 'azulejo': 'azulejo', 'rejunte': 'rejunte', 'massa_chao': 'rejunte', 'estoque': 'estoque', 'sacos': 'sacos', 'balcao': 'movel', 'geladeira': 'movel', 'estante': 'movel', 'mexe:porta_geladeira_1': 'movel', 'mexe:porta_geladeira_2': 'movel', 'etiquetas': 'miudos', 'miudezas': 'miudos', 'varao': 'miudos'}.get(n, 'banca' if n.startswith(('banca', 'estrado', 'batente', 'mexe:porta_fundos', 'mexe:ventilador')) else 'miudos')
RES = {'reboco': (4096, 2048), 'chao': (4096, 2048), 'banca': (4096, 2048), 'mercearia': (4096, 2048), 'fruta1': (4096, 2048), 'fruta2': (4096, 2048), 'coisas': (4096, 2048), 'movel': (4096, 2048), 'azulejo': (2048, 2048), 'caixote': (2048, 2048), 'cartaz': (2048, 1024), 'miudos': (2048, 2048), 'estoque': (2048, 1024), 'sacos': (2048, 2048), 'rejunte': (1024, 1024)}
CONJ = {}; [CONJ.setdefault(qual(o), []).append(o) for o in sorted(S.objects, key=lambda o: o.name) if o.type == 'MESH']
S.render.engine = 'CYCLES'; S.cycles.use_denoising = False; S.render.bake.margin = 8; S.render.bake.use_clear = True
def assa(nome):
    t0 = time.time(); obs = CONJ[nome]; res, res2 = RES[nome]; [setattr(o, 'hide_render', True) for o in S.objects]
    if nome == 'azulejo':      # só as 16 casas do atlas: a parede inteira lê daqui
        me0 = obs[0].data; its = []; P = arr(me0)
        V, F = pec()
        for v in range(16):
            m = malha(f'cel{v}', V, F, [bpy.data.materials['azulejo'], bpy.data.materials['barro_do_azulejo']]); li = arr(m)[1]; co = arr(m)[0]; c, l = v % 4, v // 4; uv = np.stack([(c + .5 + co[li, 0] / .1545 * .97) / 4, (l + .5 + co[li, 1] / .1545 * .97) / 4], -1); m.uv_layers.new(name='UVMap').data.foreach_set('uv', uv.astype(np.float32).ravel()); CA.pop(m.name); its.append(It(m, T(c * .3, l * .3, -50)))
    else: its = [It(o.data, (Matrix.Translation((i % 40 * 3., i // 40 * 3., -50)) if o.name.startswith('S_') else o.matrix_world.copy())) for i, o in enumerate(obs)]
    me = funde('assando', its); ob = bpy.data.objects.new('assando', me); S.collection.objects.link(ob); [o.select_set(False) for o in S.objects]; ob.select_set(True); bpy.context.view_layer.objects.active = ob; uv = me.uv_layers.new(name='Assado'); me.uv_layers.active = uv; me.uv_layers['UVMap'].active_render = True; n = len(me.loops); li = np.zeros(n, np.int32); me.loops.foreach_get('vertex_index', li); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)[li]
    if nome == 'chao': u = np.stack([(co[:, 0] + .1) / 9.05, (co[:, 1] + 8.9) / 9.05], -1); uv.data.foreach_set('uv', u.astype(np.float32).ravel())
    elif nome == 'azulejo': a = np.zeros(n * 2, np.float32); me.uv_layers['UVMap'].data.foreach_get('uv', a); uv.data.foreach_set('uv', a)
    else: bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(80 if nome == 'reboco' else 66), island_margin=.0006 if nome not in ('rejunte', 'estoque', 'sacos') else .002, area_weight=.3, correct_aspect=False, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
    print(nome, len(me.polygons), 'faces, uv', round(time.time() - t0), 's', flush=True); u = np.zeros(n * 2, np.float32); me.uv_layers['Assado'].data.foreach_get('uv', u); u = u.reshape(-1, 2)
    if nome != 'azulejo':
        k = 0
        for o in obs: q = len(o.data.loops); np.save(f'{TMP}uv_{o.name.replace(":", "_")}.npy', u[k:k + q]); k += q
    ms = [m for m in me.materials if m]; vol = {}
    for m in ms:
        nt = m.node_tree; out = next(x for x in nt.nodes if x.type == 'OUTPUT_MATERIAL'); b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); im = nt.nodes.new('ShaderNodeTexImage'); em = nt.nodes.new('ShaderNodeEmission'); cb = nt.nodes.new('ShaderNodeCombineColor'); ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 4; ao.inputs['Distance'].default_value = .14; nt.links.new(ao.outputs['AO'], cb.inputs[0])
        for k, s in ((1, 'Roughness'), (2, 'Metallic')): q = b.inputs[s]; nt.links.new(q.links[0].from_socket, cb.inputs[k]) if q.is_linked else setattr(cb.inputs[k], 'default_value', q.default_value)
        nt.nodes.active = im; vol[m.name] = (nt, out, b, im, em, cb)
    for tipo, r, am in (('cor', res, 6), ('normal', res2, 4), ('orm', res2, 14)):
        img = bpy.data.images.new(f'{nome}_{tipo}', r, r); img.colorspace_settings.name = 'sRGB' if tipo == 'cor' else 'Non-Color'
        for nt, out, b, im, em, cb in vol.values():
            im.image = img; q = b.inputs['Base Color']
            if tipo == 'normal': nt.links.new(b.outputs[0], out.inputs[0])
            else:
                [nt.links.remove(l) for l in list(em.inputs[0].links)]; nt.links.new(em.outputs[0], out.inputs[0])
                if tipo == 'orm': nt.links.new(cb.outputs[0], em.inputs[0])
                elif q.is_linked: nt.links.new(q.links[0].from_socket, em.inputs[0])
                else: em.inputs[0].default_value = q.default_value
        S.cycles.samples = am; bpy.ops.object.bake(type='NORMAL' if tipo == 'normal' else 'EMIT'); px = np.zeros(r * r * 4, np.float32); img.pixels.foreach_get(px); a = px.reshape(r, r, 4)[::-1, :, :3]; Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(f'{TMP}T_qt_{nome}_{tipo}.jpg', quality=91 if tipo != 'orm' else 88); bpy.data.images.remove(img); print(' ', tipo, round(time.time() - t0), 's', flush=True)
    for nt, out, b, im, em, cb in vol.values(): nt.links.new(b.outputs[0], out.inputs[0])
    bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); CA.clear()
def pec():
    c = open(AQ + '/canto.py').read(); l = next(x for x in c.split('\n') if x.startswith('def peca(')); i = c.index(l); d = {}; s = c[i:c.index('PC = malha')].replace('m = 14; q = np.sort(np.concatenate([np.linspace(-1, 1, m), [-.985, -.965, -.94, .94, .965, .985]]))', 'q = np.array([-1, -.985, -.955, -.90, -.3, .3, .90, .955, .985, 1])'); exec(s, globals(), d); return d['peca']()
if __name__ == '__main__': [assa(n) for n in sys.argv[1:]]
