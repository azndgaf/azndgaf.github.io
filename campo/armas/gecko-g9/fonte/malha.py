"""Malha leve do jogo: reduz cada forma, abre a UV e guarda em /tmp/g9 (ou G9_TMP). Rodar com o Python que tem o bpy."""
import os, numpy as np, bpy, fast_simplification as fs, v9 as f
TMP = os.environ.get('G9_TMP', '/tmp/g9'); os.makedirs(TMP, exist_ok=True)
GRUPO = {'arma': dict(ferrolho=8800, cano=3400, haste=240, corpo=13500, gatilho=1500, carregador=3600, retem=900, botao=900, desmonte=1100, pinos=900, mira_tras=700, mira_frente=360, estojo=620, latao=420, ponta=240),
         'fita': dict(fita=6400)}
MIUDA = dict(retem=1.7, botao=1.6, desmonte=1.8, mira_tras=1.6, mira_frente=1.8, pinos=1.5, estojo=1.4, latao=1.4, ponta=1.2)
def monta(nome, alvo):
    v, t = f.malha(nome, False); m = bpy.data.meshes.new(nome)
    if len(t) > alvo * 12: v, t = fs.simplify(v.astype(np.float32), t.astype(np.int32), target_count=alvo * 6, agg=2)
    m.from_pydata((v * .001).tolist(), [], t.tolist()); m.validate(); o = bpy.data.objects.new(nome, m); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active = o
    for _ in range(3):
        n = len(o.data.polygons)
        if n <= alvo * 1.03: break
        d = o.modifiers.new('d', 'DECIMATE'); d.ratio = alvo / n; bpy.ops.object.modifier_apply(modifier='d')
    print(nome, len(o.data.polygons)); return o
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for g, partes in GRUPO.items():
        obs = [monta(n, a) for n, a in partes.items()]
        bpy.ops.object.select_all(action='DESELECT')
        for o in obs: o.select_set(True)
        bpy.context.view_layer.objects.active = obs[0]
        for o in obs: # peça miúda ganha mais ponto de textura
            if o.name in MIUDA: o.data.transform(__import__('mathutils').Matrix.Scale(MIUDA[o.name], 4))
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False)
        bpy.ops.uv.smart_project(angle_limit=1.13, island_margin=.0012, area_weight=.6, correct_aspect=True, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
        for o in obs:
            if o.name in MIUDA: o.data.transform(__import__('mathutils').Matrix.Scale(1 / MIUDA[o.name], 4)); o.data.update()
        for o in obs: # quina viva onde a UV abre e a dobra é forte
            me = o.data; me.shade_smooth(); me.set_sharp_from_angle(angle=.87)
            md = o.modifiers.new('w', 'WEIGHTED_NORMAL'); md.keep_sharp = True; md.weight = 60
            bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='w')
            me.calc_loop_triangles(); me.calc_tangents(); nl = len(me.loops)
            def pega(col, a, n, dt=np.float32): x = np.empty(len(col) * n, dt); col.foreach_get(a, x); return x.reshape(-1, n) if n > 1 else x
            co = pega(me.vertices, 'co', 3) * 1000; vi = pega(me.loops, 'vertex_index', 1, np.int32)
            np.savez(f'{TMP}/{o.name}.npz', g=g, tri=pega(me.loop_triangles, 'loops', 3, np.int32), pos=co[vi], nor=pega(me.loops, 'normal', 3), tan=pega(me.loops, 'tangent', 3), sig=pega(me.loops, 'bitangent_sign', 1), uv=pega(me.uv_layers.active.data, 'uv', 2))
        print(g, sum(len(o.data.polygons) for o in obs), 'triângulos')
    bpy.ops.wm.save_as_mainfile(filepath=f'{TMP}/malha.blend')
