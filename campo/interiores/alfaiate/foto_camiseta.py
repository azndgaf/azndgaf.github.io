# Fotografa a camiseta com a calça. python3 foto_camiseta.py vista,vista LADO AMOSTRAS   (vista com s_ na frente = sentado)
import sys; ARG = sys.argv[1:]; sys.argv = ['x', 'parado:x', '100', '8']; from prova import *; from cai import ossos, leva; C = np.load('/tmp/al/camiseta.npz'); AL = '/tmp/al/'
from PIL import Image
VC = dict(frente=((.75, -1.95, 1.45), (.0, .1, 1.13), 58), costas=((-.8, 2.2, 1.5), (0, .1, 1.13), 58), barra=((.115, -.265, .815), (.06, -.075, .797), 34), gola=((.16, -.30, 1.56), (.03, -.02, 1.465), 40), manga=((.50, -.28, 1.30), (.315, .10, 1.245), 42), s_dois=((1.45, -1.55, 1.2), (0, -.05, .80), 52), s_barra=((.175, -.315, .675), (.075, -.15, .578), 32), s_lado=((2.0, -.35, 1.0), (0, -.02, .80), 52))
def pano(nome, P, N, U, U2, F, base):
    o = malha(nome, P, F); uv(o, U); uv(o, U2, 'fio'); t, b, i, n, m = tex(o.data.materials[0], base); o.data.normals_split_custom_set_from_vertices(np.stack([N[:, 0], -N[:, 2], N[:, 1]], -1).tolist()); b.inputs['Sheen Weight'].default_value = .18; b.inputs['Sheen Roughness'].default_value = .45; b.inputs['Specular IOR Level'].default_value = .25
    if nome != 'pano': return
    A, LK = t.nodes.new, t.links.new; u2 = A('ShaderNodeUVMap'); u2.uv_map = 'fio'; T = []
    for a, cs in (('cor', 0), ('normal', 1)): x = A('ShaderNodeTexImage'); x.image = bpy.data.images.load(AL + f'algodao_{a}.jpg'); LK(u2.outputs[0], x.inputs[0]); T.append(x); cs and setattr(x.image.colorspace_settings, 'name', 'Non-Color')
    d = A('ShaderNodeVectorMath'); d.operation = 'SCALE'; d.inputs[3].default_value = 4.63; LK(T[0].outputs[0], d.inputs[0]); mu = A('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; LK(i.outputs[0], mu.inputs[6]); LK(d.outputs[0], mu.inputs[7]); LK(mu.outputs[2], b.inputs['Base Color']); s = A('ShaderNodeVectorMath'); s.operation = 'SUBTRACT'; s.inputs[1].default_value = (.5, .5, 1); LK(T[1].outputs[0], s.inputs[0]); a = A('ShaderNodeVectorMath'); LK(n.outputs[0], a.inputs[0]); LK(s.outputs[0], a.inputs[1]); LK(a.outputs[0], m.inputs[1])      # 4,63 = 1 / 0,216, o cinza 128 em luz linear
def arruma(sent):
    S = cena('sentar no carro' if sent else 'parado'); [bpy.data.objects.remove(bpy.data.objects[n]) for n in ('ele_camiseta', 'pele')]; s = 'S' * sent; G = ossos('sentar no carro', float(sent)); calc = np.array([any(z in n for z in ('thigh', 'calf', 'foot', 'ball', 'pelvis')) for n in OSSO]); WB = denso(CP); ok = (WB * calc).sum(1) < .5; malha('pele', leva(CX, WB, G), CP['I'][ok[CP['I']].all(1)], (.40, .25, .17), .5)
    for m, b in (('pano', AL + 'ele_camiseta'), ('acab', AL + 'acab')): pano(m, C[f'{m}_P{s}'], C[f'{m}_N{s}'], C[f'{m}_U'], C[f'{m}_U2'], C[f'{m}_F'], b)
    if sent:
        yb, y0, z0, inc, joe = C['banco']; me = bpy.data.meshes.new('b'); x = .27; e = lambda y: z0 + inc * (y - y0); V = [(-x, -(joe), yb), (x, -(joe), yb), (x, -e(yb), yb), (-x, -e(yb), yb), (x, -e(1.12), 1.12), (-x, -e(1.12), 1.12), (-x, -joe, yb - .16), (x, -joe, yb - .16), (x, -e(yb) + .14, yb - .16), (-x, -e(yb) + .14, yb - .16), (x, -e(1.12) + .12, 1.10), (-x, -e(1.12) + .12, 1.10)]; me.from_pydata(V, [], [(0, 1, 2, 3), (3, 2, 4, 5), (0, 6, 7, 1), (1, 7, 8, 2), (0, 3, 9, 6), (2, 8, 10, 4), (3, 5, 11, 9), (5, 4, 10, 11), (8, 9, 11, 10)]); o = bpy.data.objects.new('b', me); bpy.context.scene.collection.objects.link(o); mt = bpy.data.materials.new('b'); mt.use_nodes = True; bs = mt.node_tree.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value = (.045, .042, .040, 1); bs.inputs['Roughness'].default_value = .8; me.materials.append(mt)
    k = bpy.data.lights.new('j', 'AREA'); k.energy = 14; k.size = .35; o = bpy.data.objects.new('j', k); o.location = (-.9, -.9, 1.1); o.rotation_euler = (Vector((.05, 0, .85)) - Vector(o.location)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o); return S
if __name__ == '__main__':
    LG, AM = int(ARG[1]), int(ARG[2]); L = ARG[0].split(','); an = None
    for v in sorted(L, key=lambda v: v[:2] == 's_'):
        s = v[:2] == 's_'
        if s != an: S = arruma(s); S.render.resolution_x = S.render.resolution_y = LG; S.cycles.samples = AM; an = s
        foto(S, *VC[v], AL + f'c_{v}.png', LG, LG); print('FOTO', v, flush=True)
    W = Image.new('RGB', (LG * 2, LG * ((len(L) + 1) // 2))); [W.paste(Image.open(AL + f'c_{v}.png').convert('RGB'), (i % 2 * LG, i // 2 * LG)) for i, v in enumerate(L)]; W.save('/tmp/r/c.jpg', quality=90)
