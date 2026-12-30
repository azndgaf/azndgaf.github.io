import sys; from molde import *; import bpy, math; from mathutils import Vector
def malha(nome, V, F, cor=(.18, .25, .38), rug=.8):
    me = bpy.data.meshes.new(nome); V = np.asarray(V); me.from_pydata(np.stack([V[:, 0], -V[:, 2], V[:, 1]], -1).tolist(), [], [tuple(map(int, f)) for f in F]); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rug; me.materials.append(m); return o
def estudio(W=700, H=1100, am=24):
    S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.samples = am; S.cycles.use_denoising = True; w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .60, .66, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .45
    for p, e, s in (((-2.2, -1.6, 2.4), 110, 1.0), ((2.4, 1.6, 2.0), 60, 1.2), ((1.8, -2.2, 1.2), 22, 1.6)): l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = s; o = bpy.data.objects.new('l', l); o.location = p; o.rotation_euler = (Vector((0, 0, .6)) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
    me = bpy.data.meshes.new('ch'); me.from_pydata([(-4, -4, -.022), (4, -4, -.022), (4, 4, -.022), (-4, 4, -.022)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('ch', me); S.collection.objects.link(o); m = bpy.data.materials.new('ch'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.30, .32, .34, 1); me.materials.append(m); S.render.resolution_x = W; S.render.resolution_y = H; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; return S
def foto(S, p, a, mm, arq, W=None, H=None):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); S.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(a) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); c.lens = mm; c.clip_start = .01; S.camera = o; W and (setattr(S.render, 'resolution_x', W), setattr(S.render, 'resolution_y', H)); S.render.filepath = arq; bpy.ops.render.render(write_still=True)
VISTAS = dict(frente=((.35, -3.0, .85), (0, .1, .53), 85), lado=((3.0, -.35, .8), (0, .1, .53), 85), costas=((-.5, 3.1, .85), (0, .1, .53), 85))
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); nu = 160
    for l in (1, 0):
        hh = np.concatenate([np.linspace(0, 1.034, 420)]); U, H = np.meshgrid(np.linspace(0, 1, nu + 1), hh); H = barra(U) + (H / 1.034) * (topo(U) - barra(U)); P, _ = ponto(U, H, l); V = P.reshape(-1, 3); w = nu + 1; F = [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(len(hh) - 1) for i in range(nu)]; malha('c%d' % l, V, F)
    T, *_ = le(PR + 'roupa-basica/ele_tenis.glb'); malha('tenis', T[0]['POSITION'], T[0]['I'], (.7, .68, .62)); S = estudio()
    for k, v in VISTAS.items(): foto(S, *v, f'/tmp/al/v_{k}.png')
