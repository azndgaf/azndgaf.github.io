import bpy, numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/repo/campo/unreal/exporta/carros/tor-quintal-l0.glb'); bpy.context.view_layer.update(); D = {}
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    me = o.data; M = np.array(o.matrix_world); n = len(me.loops); vi = np.empty(n, 'i4'); me.loops.foreach_get('vertex_index', vi); nn = np.empty(n * 3, 'f4'); me.corner_normals.foreach_get('vector', nn); nn = nn.reshape(-1, 3) @ np.linalg.inv(M[:3, :3]); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12
    V = np.array([v.co for v in me.vertices]) @ M[:3, :3].T + M[:3, 3]; uv = np.zeros((n, 2), 'f4'); 
    if me.uv_layers: me.uv_layers[0].data.foreach_get('uv', uv.ravel()); u2 = np.empty(n * 2, 'f4'); me.uv_layers[0].data.foreach_get('uv', u2); uv = u2.reshape(-1, 2)
    k = np.c_[np.round(V[vi], 5), np.round(nn, 2)]; u, i, inv = np.unique(k, axis=0, return_index=True, return_inverse=True); D[o.name + '|V'] = V[vi][i].astype('f4'); D[o.name + '|N'] = nn[i].astype('f4'); D[o.name + '|F'] = inv.reshape(-1, 3).astype('i4'); D[o.name + '|M'] = np.array([p.material_index for p in me.polygons]); D[o.name + '|m'] = np.array([m.name.split('.')[0] for m in me.materials]); D[o.name + '|U'] = uv[i]
np.savez_compressed('lata.npz', **D); print(len(D) // 6, {n: str(set(D[n + '|m'])) for n in ('emblema_t', 'farol_e', 'cofre', 'malas_e', 'retrovisor_e', 'placa_t', 'grade_e', 'escapamento', 'radiador')})
# onde estao os canecos do farol
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
for n, mt in (('farol_e', 'refletor'), ('farol_e', 'bulbo'), ('farol_e', 'cromado'), ('farol_e', 'ambar'), ('lanterna_e', 'refletor'), ('lanterna_e', 'bulbo')):
    V, F, M, m = [D[n + '|' + k] for k in 'VFMm']; f = F[np.isin(m[M], [mt])]; u, i = np.unique(np.round(V, 4), axis=0, return_inverse=True); f = i.reshape(-1)[f]; _, l = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (len(u), len(u))), False)
    for c in np.unique(l[f[:, 0]]): q = u[np.unique(f[l[f[:, 0]] == c])]; print(n, mt, len(q), q.min(0).round(3), q.max(0).round(3))
