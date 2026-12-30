# Onde a portaria fica no conjunto e a altura do chão da base ali. Quadro local -> planta (x leste, y norte, z altura)
import math, numpy as np
A_ = math.atan2(-2, 54); RAIZ = np.eye(4); RAIZ[:2, :2] = [[math.cos(A_), -math.sin(A_)], [math.sin(A_), math.cos(A_)]]; RAIZ[:3, 3] = (-11., 97.185, 5.467)
def solo(u, v): g = .0265 * u; a = np.abs(v); return g + np.where((a > 5) & (a < 8.5), .15, 0) + np.where((np.abs(v) < .95) & (u > -7.25) & (u < 1.15), .16, 0)
def tampa(S):      # chão simples só para a oclusão
    import bpy
    for u0, u1, v0, v1, d in ((-14, 8, -5, 5, 0.), (-14, 8, 5, 8.5, .15), (-14, 8, -8.5, -5, .15), (-14, 8, 8.5, 16, 0.), (-14, 8, -16, -8.5, 0.)): me = bpy.data.meshes.new('chao'); me.from_pydata([(u, v, .0265 * u + d) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], [], [(0, 1, 2, 3)]); S.collection.objects.link(bpy.data.objects.new('chao', me))
