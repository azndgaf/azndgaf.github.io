# Assa os conjuntos que são nós do Blender (parede, movel, coisas, miudas). Os atlas prontos passam direto. python3 assa.py parede movel coisas miudas
import sys, os, json, time; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(AQ)); from base import *; from PIL import Image
TMP = os.environ.get('KTMP', '/tmp/f/'); bpy.ops.wm.open_mainfile(filepath=TMP + 'loja.blend'); S = bpy.context.scene; RES = {'fora': (4096, 2048, 6), 'rua': (4096, 2048, 8), 'porta': (4096, 2048, 6), 'calcada': (4096, 2048, 6), 'parede': (4096, 2048, 6), 'movel': (4096, 2048, 6), 'balcao': (4096, 4096, 8), 'armario': (4096, 2048, 6), 'chao': (4096, 2048, 6), 'coisas': (4096, 2048, 8), 'miudas': (2048, 2048, 8)}; RES.update(json.loads(os.environ.get('RES', '{}')))
S.render.engine = 'CYCLES'; S.cycles.use_denoising = False; S.render.bake.margin = 8; OB = sorted([o for o in S.objects if o.type == 'MESH'], key=lambda o: o.name)
def conj(m, o): c = m.get('cj', 'coisas') if m else 'coisas'; return 'miudas' if c in ('coisas', 'movel') and o.name.startswith('S_') else 'armario' if c == 'movel' and 'armario' in o.name else 'balcao' if c == 'movel' and o.name == 'balcao' else c
def assa(nome):
    t0 = time.time(); r1, r2, am = RES[nome]; Vs, Li, Lt, Mi, At, onde, ms, k = [], [], [], [], {'Loc': [], 'Ac': [], 'Cob': [], 'Cor': []}, [], [], 0; UVo = []; nn = 0
    for o in OB:
        me = o.data; cs = [conj(m, o) for m in me.materials] or ['coisas']
        if nome not in cs: continue
        P = len(me.polygons); mi = np.zeros(P, np.int32); me.polygons.foreach_get('material_index', mi); lt = np.zeros(P, np.int32); me.polygons.foreach_get('loop_total', lt); ls = np.zeros(P, np.int32); me.polygons.foreach_get('loop_start', ls); li = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); ok = np.array([c == nome for c in cs])[mi]
        if not ok.any(): continue
        lo = np.concatenate([np.arange(a, a + b) for a, b in zip(ls[ok], lt[ok])]); us, inv = np.unique(li[lo], return_inverse=True); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)[us]; M = np.array(o.matrix_world); solto = o.name.startswith('S_')
        if solto: co = co + [nn % 20 * 2., nn // 20 * 2., -50]; nn += 1
        else: co = co @ M[:3, :3].T + M[:3, 3]
        ix = [0 if c != nome else ms.index(m) if m in ms else (ms.append(m), len(ms) - 1)[1] for m, c in zip(me.materials, cs)]; Vs.append(co); Li.append(inv + k); Lt.append(lt[ok]); Mi.append(np.array(ix)[mi[ok]]); u = np.zeros(len(li) * 2, np.float32); me.uv_layers['UVMap'].data.foreach_get('uv', u); UVo.append(u.reshape(-1, 2)[lo]); onde.append((o.name, lo)); k += len(us)
        for n, w, q in (('Loc', 3, 'vector'), ('Ac', 1, 'value'), ('Cob', 4, 'color'), ('Cor', 4, 'color')): a = np.zeros(len(me.vertices) * w, np.float32); me.attributes[n].data.foreach_get(q, a); At[n].append(a.reshape(-1, w)[us])
    V, Li, Lt = np.concatenate(Vs), np.concatenate(Li), np.concatenate(Lt); me = bpy.data.meshes.new('assando'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(len(Li)); me.loops.foreach_set('vertex_index', Li.astype(np.int32)); me.polygons.add(len(Lt)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(Lt)[:-1]]).astype(np.int32)); me.polygons.foreach_set('loop_total', Lt); me.polygons.foreach_set('material_index', np.concatenate(Mi).astype(np.int32)); me.polygons.foreach_set('use_smooth', [True] * len(Lt)); [me.materials.append(m) for m in ms]; me.update(calc_edges=True); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.concatenate(UVo).ravel())
    for n, tp, q in (('Loc', 'FLOAT_VECTOR', 'vector'), ('Ac', 'FLOAT', 'value'), ('Cob', 'FLOAT_COLOR', 'color'), ('Cor', 'FLOAT_COLOR', 'color')): me.attributes.new(n, tp, 'POINT').data.foreach_set(q, np.concatenate(At[n]).ravel())
    [setattr(o, 'hide_render', True) for o in S.objects]; ob = bpy.data.objects.new('assando', me); S.collection.objects.link(ob); [o.select_set(False) for o in S.objects]; ob.select_set(True); bpy.context.view_layer.objects.active = ob; uv = me.uv_layers.new(name='Assado'); me.uv_layers.active = uv; me.uv_layers['UVMap'].active_render = True
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(80 if nome == 'parede' else 66), island_margin=.0008, area_weight=.3, correct_aspect=False, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); u = np.zeros(len(me.loops) * 2, np.float32); me.uv_layers['Assado'].data.foreach_get('uv', u); u = u.reshape(-1, 2); k = 0; d = {}
    for n, lo in onde: d[n + '|lo'] = lo; d[n + '|uv'] = u[k:k + len(lo)]; k += len(lo)
    np.savez(f'{TMP}uv_{nome}.npz', **d); print(nome, len(Lt), 'faces, uv', round(time.time() - t0), 's', flush=True); vol = []
    for m in ms:
        nt = m.node_tree; out = next(x for x in nt.nodes if x.type == 'OUTPUT_MATERIAL'); b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); im = nt.nodes.new('ShaderNodeTexImage'); em = nt.nodes.new('ShaderNodeEmission'); cb = nt.nodes.new('ShaderNodeCombineColor'); ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 4; ao.inputs['Distance'].default_value = .12; nt.links.new(ao.outputs['AO'], cb.inputs[0])
        for i, q in ((1, 'Roughness'), (2, 'Metallic')): q = b.inputs[q]; nt.links.new(q.links[0].from_socket, cb.inputs[i]) if q.is_linked else setattr(cb.inputs[i], 'default_value', q.default_value)
        nt.nodes.active = im; vol.append((nt, out, b, im, em, cb))
    for tipo, r, a_ in (('cor', r1, am), ('normal', r2, 4), ('orm', r2, 12)):
        img = bpy.data.images.new(tipo, r, r); img.colorspace_settings.name = 'sRGB' if tipo == 'cor' else 'Non-Color'
        for nt, out, b, im, em, cb in vol:
            im.image = img; q = b.inputs['Base Color']
            if tipo == 'normal': nt.links.new(b.outputs[0], out.inputs[0]); continue
            [nt.links.remove(l) for l in list(em.inputs[0].links)]; nt.links.new(em.outputs[0], out.inputs[0])
            if tipo == 'orm': nt.links.new(cb.outputs[0], em.inputs[0])
            elif q.is_linked: nt.links.new(q.links[0].from_socket, em.inputs[0])
            else: em.inputs[0].default_value = q.default_value
        S.cycles.samples = a_; bpy.ops.object.bake(type='NORMAL' if tipo == 'normal' else 'EMIT'); px = np.zeros(r * r * 4, np.float32); img.pixels.foreach_get(px); a = px.reshape(r, r, 4)[::-1, :, :3]; Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(f'{TMP}T_fa_{nome}_{tipo}.jpg', quality=91); bpy.data.images.remove(img); print(' ', tipo, round(time.time() - t0), 's', flush=True)
if __name__ == '__main__': assa(sys.argv[1])
