# Assa as peças modeladas, por conjunto: cor, relevo OpenGL e oclusão/rugosidade/metal. python3 assa_rua.py [conjunto...]
import bpy, sys, math, time, numpy as np; from PIL import Image
import os; TR = int(os.environ.get('TR', 1)); TMP = f'/tmp/r/t{TR}/'; bpy.ops.wm.open_mainfile(filepath=TMP + 'rua.blend'); S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.use_denoising = False; S.render.bake.margin = 8; S.render.bake.use_clear = True
GR = {'pedra': (['pedra'], 2048, 2048), 'ferro': (['ferro'], 2048, 2048), 'toldo': (['toldo'], 2048, 2048), 'miudo': (['papel', 'verde'], 2048, 1024), 'solto': (['solto'], 1024 if TR > 3 else 2048, 1024 if TR > 3 else 2048), 'carta': (['carta'], 2048, 2048), 'vitrine': (['vitrine'], 2048, 2048), 'dentro': (['dentro'], 2048, 2048)}
for nome in sys.argv[1:] or ('miudo', 'solto', 'pedra', 'ferro', 'toldo', 'vitrine', 'dentro', 'carta'):

    t0 = time.time(); cj, r1, r2 = GR[nome]; S.render.bake.margin = 8 if nome in ('ferro', 'miudo', 'vitrine', 'dentro') else 2; obs = [o for o in S.objects if o.get('conj') in cj]
    if not obs: print(nome, 'nada'); continue
    [o.select_set(False) for o in S.objects]
    if nome in ('ferro', 'miudo', 'vitrine', 'dentro'):      # muita peça: junta antes, senão a cena é montada de novo para cada uma
        novos = []
        for l in [q for q in [[o for o in obs if o['conj'] == c] for c in cj] if q]:
            for o in l: o.data = o.data.copy() if o.data.users > 1 else o.data; o.data.transform(o.matrix_world); o.matrix_world = __import__('mathutils').Matrix(); u = o.data.uv_layers; u or u.new(name='UVMap')
            [o.select_set(False) for o in S.objects]; [o.select_set(True) for o in l]; bpy.context.view_layer.objects.active = l[0]; bpy.ops.object.join(); novos.append(bpy.context.view_layer.objects.active)
        obs = novos; [o.select_set(False) for o in S.objects]
        if nome == 'miudo':      # folha, capim, papel: cada material ganha uma casa de um atlas 4 x 4, assada numa placa só
            mats = sorted({m.name for o in obs for m in o.data.materials if m}); casa = {m: (i % 4, i // 4) for i, m in enumerate(mats)}; print(casa); pl = []
            for o in obs:
                me = o.data; n = len(me.loops); u0 = np.zeros(n * 2, np.float32); (me.uv_layers.get('UVMap') or me.uv_layers[0]).data.foreach_get('uv', u0); u0 = np.clip(u0.reshape(-1, 2), 0, 1); mi = np.zeros(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi); lt = np.zeros(len(me.polygons), np.int32); me.polygons.foreach_get('loop_total', lt); ml = np.repeat(mi, lt); of = np.array([casa[m.name] for m in me.materials], np.float32)[ml]; ua = me.uv_layers.new(name='Assado'); ua.data.foreach_set('uv', ((of + .03 + u0 * .94) / 4).astype(np.float32).ravel()); o['assado'] = nome
            for m, (cx, cy) in casa.items():
                me = bpy.data.meshes.new('casa'); d = .03 if 'folha' in m or 'capim' in m else .10; N = 12; g_ = np.linspace(0, 1, N + 1); V = [((a - .5) * d + cx * .5, (b - .5) * d + cy * .5, -30.) for b in g_ for a in g_]; F = [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)]; me.from_pydata(V, [], F); me.materials.append(bpy.data.materials[m]); uu = np.array([(a, b) for b in g_ for a in g_], np.float32); li = np.array(F).ravel(); me.uv_layers.new(name='UVMap').data.foreach_set('uv', uu[li].ravel()); me.uv_layers.new(name='Assado').data.foreach_set('uv', ((np.array([cx, cy], np.float32) + .0 + uu[li]) / 4).ravel()); ob = bpy.data.objects.new('casa_' + m, me); S.collection.objects.link(ob); pl.append(ob)
            obs = pl
    for o in obs:
        if o.data.users > 1: o.data = o.data.copy()
        o.select_set(True); u = o.data.uv_layers.get('Assado') or o.data.uv_layers.new(name='Assado'); o.data.uv_layers.active = u; q = o.data.uv_layers.get('UVMap'); q and setattr(q, 'active_render', True)
    bpy.context.view_layer.objects.active = obs[0]
    if nome != 'miudo': bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.0008, area_weight=.3, correct_aspect=False, scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.0012, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
    ms = {m for o in obs for m in o.data.materials if m}; vol = []
    for m in ms:
        nt = m.node_tree; out = next(x for x in nt.nodes if x.type == 'OUTPUT_MATERIAL'); b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); im = nt.nodes.new('ShaderNodeTexImage'); em = nt.nodes.new('ShaderNodeEmission'); cb = nt.nodes.new('ShaderNodeCombineColor'); ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 4; ao.inputs['Distance'].default_value = .10; nt.links.new(ao.outputs['AO'], cb.inputs[0])
        for k, s in ((1, 'Roughness'), (2, 'Metallic')): q = b.inputs[s]; nt.links.new(q.links[0].from_socket, cb.inputs[k]) if q.is_linked else setattr(cb.inputs[k], 'default_value', q.default_value)
        nt.nodes.active = im; vol.append((nt, out, b, im, em, cb))
    for tipo, r, am in (('cor', r1, 5), ('normal', r2, 4), ('orm', r2, 10)):
        img = bpy.data.images.new(f'{nome}_{tipo}', r, r); img.colorspace_settings.name = 'sRGB' if tipo == 'cor' else 'Non-Color'
        for nt, out, b, im, em, cb in vol:
            im.image = img; q = b.inputs['Base Color']
            if tipo == 'normal': nt.links.new(b.outputs[0], out.inputs[0])
            else:
                [nt.links.remove(l) for l in list(em.inputs[0].links)]; nt.links.new(em.outputs[0], out.inputs[0])
                if tipo == 'orm': nt.links.new(cb.outputs[0], em.inputs[0])
                elif q.is_linked: nt.links.new(q.links[0].from_socket, em.inputs[0])
                else: em.inputs[0].default_value = q.default_value
        S.cycles.samples = am; bpy.ops.object.bake(type='NORMAL' if tipo == 'normal' else 'EMIT'); px = np.zeros(r * r * 4, np.float32); img.pixels.foreach_get(px); a = px.reshape(r, r, 4)[::-1, :, :3]; Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(f'{TMP}T_rua_{nome}_{tipo}.jpg', quality=91); bpy.data.images.remove(img)
    for nt, out, b, im, em, cb in vol: nt.links.new(b.outputs[0], out.inputs[0]); [nt.nodes.remove(x) for x in (im, em, cb)]
    for o in obs: o['assado'] = nome
    print(nome, len(obs), round(time.time() - t0), 's', flush=True)
    if nome == 'miudo': [bpy.data.objects.remove(o) for o in obs]
    bpy.ops.wm.save_as_mainfile(filepath=TMP + 'rua_b.blend')
import os; os.replace(TMP + 'rua_b.blend', TMP + 'rua_a.blend')
