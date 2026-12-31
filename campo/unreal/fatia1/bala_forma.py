# Mede o corpo de uma pessoa para a bala: triângulos da pele em repouso, separados por osso. Roda uma vez no editor. Serve para qualquer boneco MetaHuman.
# Sai corpo_forma.json: {pessoa: {osso: [centro, raio, pontos, triângulos]}}, em cm, na pose de repouso (a mesma do Pre-Skinned Local Position).
import json, math, os, unreal as X
import roupa_dele as RD
BW = X.GeometryScript_BoneWeights; SE = X.get_editor_subsystem(X.SkeletalMeshEditorSubsystem)
PARTES = ['head', 'neck_01', 'pelvis']+['spine_0%d' % i for i in range(1, 6)]+[o+l for l in ('_l', '_r') for o in ('clavicle', 'upperarm', 'lowerarm', 'hand', 'thigh', 'calf', 'foot')]
def mede(corpo, rosto):
    R = {}
    for sk, so_cab in ((corpo, False), (rosto, True)):
        n = SE.get_lod_count(sk); l = min(range(n), key=lambda i: abs(SE.get_num_verts(sk, i)-(1900 if so_cab else 3900))); d = RD.le_sk(sk, l); V = RD.pontos(d); F = RD.tris(d); I = [x for x in BW.get_all_bones_info(d) if isinstance(x, (list, X.Array))][0]; nome = {i.index: str(i.name) for i in I}; pai = {i.index: i.parent_index for i in I}; D = {}
        def dono(b):
            if b not in D:
                k = b
                while k >= 0 and nome.get(k) not in PARTES: k = pai.get(k, -1)
                D[b] = nome.get(k, 'pelvis')
            return D[b]
        O = [dono(RD.acha(BW.get_largest_vertex_bone_weight(d, i), X.GeometryScriptBoneWeight).bone_index) for i in range(len(V))]
        for f in F:
            o = [O[i] for i in f]; o = max(o, key=o.count)
            if so_cab and o not in ('head', 'neck_01'): continue
            P = R.setdefault(o, dict(ix={}, t=[], orig={}))
            P['t'].append([P['ix'].setdefault((l, so_cab, i), len(P['ix'])) for i in f]); P['orig'].update({P['ix'][(l, so_cab, i)]: V[i] for i in f})
    S = {}
    for o, P in R.items():
        v = [P['orig'][i] for i in range(len(P['orig']))]; c = [sum(p[k] for p in v)/len(v) for k in range(3)]; S[o] = [[round(x, 2) for x in c], round(max(math.dist(p, c) for p in v), 2), [[round(x, 2) for x in p] for p in v], P['t']]
    return S
