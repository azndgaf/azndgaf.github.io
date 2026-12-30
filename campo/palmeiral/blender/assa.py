# Assa um conjunto de cada vez em cor, relevo (OpenGL) e oclusão/rugosidade/metal. python3 assa.py CONJUNTO ...   (antes: casa.py monta e confere.py zerado)
import sys, os, json, time; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from oficina import *; from PIL import Image
DE = os.environ.get('DE', P_); bpy.ops.wm.open_mainfile(filepath=DE + 'casa.blend'); S = bpy.context.scene; L = json.load(open(DE + 'lugares.json'))      # DE: uma cópia da cena, para assar enquanto a de cima muda
RES = {'parede_fundo': (4096, 4096, 2048), 'azulejo': (2048, 2048, 2048), 'parede': (4096, 2048, 2048), 'chao': (4096, 2048, 2048), 'cozinha': (4096, 2048, 2048), 'sala': (4096, 2048, 2048), 'casa': (2048, 2048, 1024), 'fundos_coisas': (2048, 1024, 1024), 'cima': (4096, 2048, 1024), 'escada': (2048, 2048, 1024), 'escada_coisas': (2048, 1024, 1024), 'panos': (2048, 2048, 1024), 'solto_grande': (2048, 2048, 1024), 'solto_miudo': (4096, 2048, 2048), 'casinha': (2048, 2048, 1024), 'panos_soltos': (4096, 2048, 2048), 'quarto': (4096, 2048, 1024), 'quarto_coisas': (2048, 2048, 1024), 'banho': (2048, 1024, 512), 'banho_coisas': (2048, 1024, 1024), 'quintal': (4096, 2048, 1024), 'quintal_coisas': (2048, 1024, 1024)}
def info(o): p, k = o.name[:2], o.name[2:]; return (L['fixo'] if p == 'F_' else L['mexe'] if p == 'X_' else L['soltos'])[k]
def pega(me, nm, w, tp, n): a = np.zeros(n * w, np.float32); me.attributes[nm].data.foreach_get(tp, a); return a.reshape(n, w)
def assa(nome):
    t0 = time.time(); obs = [o for o in sorted(S.objects, key=lambda o: o.name) if o.type == 'MESH' and o.name[1:2] == '_' and info(o)['conj'] == nome and not info(o).get('copia') and not info(o).get('reusa')]; [setattr(o, 'hide_render', o in obs or not o.name.startswith(('F_', 'X_')) or nome.startswith(('solto', 'casinha', 'panos_soltos'))) for o in S.objects]
    V, F, U, mi, ms, at, k, faixa, dens = [], [], [], [], [], {'Cor': [], 'Loc': [], 'Ac': []}, 0, [], []
    for i, o in enumerate(obs):
        me = o.data; n, l = len(me.vertices), len(me.loops); co = np.zeros(n * 3); me.vertices.foreach_get('co', co); M = np.array(o.matrix_world if o.name[0] != 'S' else Matrix.Translation((i % 9 * 4., i // 9 * 4., -60))); V.append(co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); F += [tuple(v + k for v in p.vertices) for p in me.polygons]; u = np.zeros(l * 2, np.float32); me.uv_layers['UVMap'].data.foreach_get('uv', u); U.append(u.reshape(-1, 2)); m_ = [(ms.append(m), m)[1] if m not in ms else m for m in me.materials]; mi += [ms.index(m_[p.material_index]) for p in me.polygons]; [at[a].append(pega(me, a, w, t, n)) for a, w, t in (('Cor', 4, 'color'), ('Loc', 3, 'vector'), ('Ac', 1, 'value'))]; faixa.append((o.name, l)); dens.append(np.full(n, info(o)['dens'])); k += n
    V, dens = np.concatenate(V), np.concatenate(dens); me = bpy.data.meshes.new('assando'); me.from_pydata((V * dens[:, None]).tolist(), [], F); me.polygons.foreach_set('material_index', mi); me.polygons.foreach_set('use_smooth', [True] * len(F)); [me.materials.append(m) for m in ms]; assert len(me.polygons) == len(F); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.concatenate(U).ravel()); [me.attributes.new(a, t, 'POINT').data.foreach_set(c, np.concatenate(at[a]).ravel()) for a, t, c in (('Cor', 'FLOAT_COLOR', 'color'), ('Loc', 'FLOAT_VECTOR', 'vector'), ('Ac', 'FLOAT', 'value'))]
    ob = bpy.data.objects.new('assando', me); S.collection.objects.link(ob); [o.select_set(False) for o in S.objects]; ob.select_set(True); bpy.context.view_layer.objects.active = ob; uv = me.uv_layers.new(name='Assado'); me.uv_layers.active = uv; me.uv_layers['UVMap'].active_render = True
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(80 if nome in ('parede', 'parede_fundo', 'cima', 'quarto', 'panos', 'panos_soltos') else 66), island_margin=.0012 if RES[nome][0] > 2048 else .002, area_weight=.3, correct_aspect=False, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); me = ob.data; me.vertices.foreach_set('co', V.ravel()); me.update(); normais(me)
    u = np.zeros(len(me.loops) * 2, np.float32); me.uv_layers['Assado'].data.foreach_get('uv', u); u = u.reshape(-1, 2); k = 0
    for n, l in faixa: np.save(f'{P_}uv_{n}.npy', u[k:k + l]); k += l
    print(nome, len(obs), 'peças', len(F), 'faces, uv', round(time.time() - t0), 's', flush=True); S.render.engine = 'CYCLES'; S.cycles.use_denoising = False; b_ = S.render.bake; b_.margin = 6; b_.use_clear = True; vol = []
    for m in ms:
        nt = m.node_tree; out = next(x for x in nt.nodes if x.type == 'OUTPUT_MATERIAL'); b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); im = nt.nodes.new('ShaderNodeTexImage'); em = nt.nodes.new('ShaderNodeEmission'); cb = nt.nodes.new('ShaderNodeCombineColor'); ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 4; ao.inputs['Distance'].default_value = .14; nt.links.new(ao.outputs['AO'], cb.inputs[0])
        for i, s in ((1, 'Roughness'), (2, 'Metallic')): q = b.inputs[s]; nt.links.new(q.links[0].from_socket, cb.inputs[i]) if q.is_linked else setattr(cb.inputs[i], 'default_value', q.default_value)
        nt.nodes.active = im; vol.append((nt, out, b, im, em, cb))
    for tipo, r, am in zip(('cor', 'normal', 'orm'), RES[nome], (6, 4, 12)):
        img = bpy.data.images.new(tipo, r, r); img.colorspace_settings.name = 'sRGB' if tipo == 'cor' else 'Non-Color'
        for nt, out, b, im, em, cb in vol:
            im.image = img; q = b.inputs['Base Color']
            if tipo == 'normal': nt.links.new(b.outputs[0], out.inputs[0]); continue
            [nt.links.remove(l) for l in list(em.inputs[0].links)]; nt.links.new(em.outputs[0], out.inputs[0])
            if tipo == 'orm': nt.links.new(cb.outputs[0], em.inputs[0])
            elif q.is_linked: nt.links.new(q.links[0].from_socket, em.inputs[0])
            else: em.inputs[0].default_value = q.default_value
        S.cycles.samples = am; bpy.ops.object.bake(type='NORMAL' if tipo == 'normal' else 'EMIT'); px = np.zeros(r * r * 4, np.float32); img.pixels.foreach_get(px); a = px.reshape(r, r, 4)[::-1, :, :3]; Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(f'{P_}T_pm_{nome}_{tipo}.jpg', quality=91 if tipo != 'orm' else 88); bpy.data.images.remove(img); print(' ', tipo, round(time.time() - t0), 's', flush=True)
if __name__ == '__main__': assa(sys.argv[1])      # um por processo: a memória não aguenta dois
