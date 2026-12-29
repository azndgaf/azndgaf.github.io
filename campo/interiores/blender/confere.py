# Nada atravessa nada, nada flutua. Mede cada coisa solta contra as vizinhas e contra as peças fixas; tira a que passa de 5 mm ou está no ar. python3 confere.py [conserta]
import sys, os, json; import bpy, numpy as np; from mathutils import Matrix, Vector, kdtree; from mathutils.bvhtree import BVHTree
TMP = '/tmp/c/'; bpy.ops.wm.open_mainfile(filepath=TMP + 'loja.blend'); L = json.load(open(TMP + 'lugares.json')); O = {o.name: o for o in bpy.data.objects if o.type == 'MESH'}; LIVRE = ('cartaz', 'uva', 'alho', 'cacho_banana', 'cesto', 'espeto')      # pendurado ou fincado de propósito
def malha(o): me = o.data; v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); return v.reshape(-1, 3), [tuple(p.vertices) for p in me.polygons]
FX = [k for k in O if not k.startswith(('S_', 'mexe', 'aceso', 'folhas', 'etiquetas', 'rejunte', 'massa', 'sacos', 'luminaria', 'ilha', 'vitrine', 'estoque_l', 'calhas', 'varao', 'miudezas'))]; V, F, k = [], [], 0
for n in FX: v, f = malha(O[n]); V.append(v); F += [tuple(i + k for i in q) for q in f]; k += len(v)
BF = BVHTree.FromPolygons(np.concatenate(V).tolist(), F); B = {}; AM = {}; RA = {}
def dentro(b, p):      # conta as cascas atravessadas em quatro direções
    k = 0
    for d in ((1, .013, .007), (-1, .017, -.011), (.019, 1, .009), (-.011, -1, .005)):
        d = Vector(d).normalized(); o = Vector(p); c = 0
        for _ in range(12):
            h = b.ray_cast(o, d, 3.)
            if h[0] is None: break
            c += 1; o = h[0] + d * 1e-5
        k += c % 2
    return k >= 3
for k in L['soltos']:
    me = O[k].data; v, f = malha(O[k]); n = me.get('n_casca', 0) or len(v); mi = [p.material_index for p in me.polygons]; so1 = k.startswith('S_P_') and 1 in mi; f = [q for q, m in zip(f, mi) if max(q) < n and (not so1 or m == 1) and me.materials[m].name[:6] != 'papel_']; B[k] = BVHTree.FromPolygons(v.tolist(), f); g = np.random.default_rng(1); us = np.unique(np.concatenate([np.array(q) for q in f])); D = g.normal(size=(60, 3)); AM[k] = v[us][np.unique(np.concatenate([(v[us] @ D.T).argmax(0), g.integers(0, len(us), 50)]))]; RA[k] = np.linalg.norm(v[us], axis=1).max()
IT = [(k, i, np.array(m).reshape(4, 4)) for k, q in L['soltos'].items() for i, m in enumerate(q['M'])]; NO = [L['soltos'][k]['nome'] for k, _, _ in IT]; vivo = np.ones(len(IT), bool); cen = np.array([m[:3, 3] for _, _, m in IT]); W = [AM[k] @ m[:3, :3].T + m[:3, 3] for k, _, m in IT]; INV = [Matrix(m.tolist()).inverted() for _, _, m in IT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from planta import TAM, SAC; import math; PI_4 = math.pi / 4; PLT = set(TAM) | {'laranja', 'tomate', 'mamao'}; dupla = lambda i, j: ('caixote' in NO[i]) != ('caixote' in NO[j])
SOLTO = lambda i: NO[i] in PLT
def empurra(voltas):      # separa quem se encosta demais: metade do que entrou, para o lado de fora da vizinha
    for v in range(voltas):
        kd = kdtree.KDTree(len(IT)); [kd.insert(c, i) for i, c in enumerate(cen) if vivo[i]]; kd.balance(); mv = {}; mx = 0; n = 0
        for i, (k, _, m) in enumerate(IT):
            if not vivo[i] or not SOLTO(i): continue
            em = Vector(); pf = 0
            for c, j, d in [(None, -1, 0)] + kd.find_range(cen[i], RA[k] + .45):
                if j == i or (j >= 0 and (d > RA[k] + RA[IT[j][0]] or NO[j].startswith(LIVRE))): continue
                b, mi, mj = (BF, None, None) if j < 0 else (B[IT[j][0]], INV[j], Matrix(IT[j][2].tolist())); me_ = 0; ve = None
                for p in W[i]:
                    w = Vector(p); q_ = w if j < 0 else mi @ w; q = b.find_nearest(q_, .03)
                    if q[0] and (q_ - q[0]).dot(q[1]) < 0 and q[3] > max(.0004, me_) and dentro(b, q_): me_ = q[3]; ve = (q[0] if j < 0 else mj @ q[0]) - w
                if ve: em += ve * (1. if j < 0 or not SOLTO(j) else .55); pf = max(pf, me_)
            if pf > .0008: mv[i] = em if em.length < .012 else em.normalized() * .012; mx = max(mx, pf); n += 1
        for i, d in mv.items(): IT[i][2][:3, 3] += np.array(d); cen[i] = IT[i][2][:3, 3]; W[i] = W[i] + np.array(d); INV[i] = Matrix(IT[i][2].tolist()).inverted()
        print(f'empurrão {v}: {n} encostavam demais, o pior {mx * 1000:.1f} mm', flush=True)
if len(sys.argv) > 1: empurra(14)
SEM = []
for volta in range(9):
    pior, sai, ar = [], set(), 0; kd = kdtree.KDTree(len(IT)); [kd.insert(c, i) for i, c in enumerate(cen) if vivo[i]]; kd.balance()
    for i, (k, _, m) in enumerate(IT):
        if not vivo[i] or NO[i].startswith(LIVRE): continue
        perto = 9.; fundo = 0.; com = ''; ap = []; bx = cen[i][2] - .30 * (cen[i][2] - W[i][:, 2].min())      # apoio: onde encosta por baixo, para que lado
        for p in W[i]:
            q = BF.find_nearest(p, .03)
            if q[0] and q[3] < .006 and p[2] < bx: ap.append(p[:2] - cen[i][:2])
            if q[0]: d = q[3]; perto = min(perto, d); ((Vector(p) - q[0]).dot(q[1]) < 0 and max(.0015, fundo) < d and dentro(BF, p)) and (fundo := d, com := 'fixo')
        for c, j, d in kd.find_range(cen[i], RA[k] + .45):
            if j == i or d > RA[k] + RA[IT[j][0]] + .01 or NO[j].startswith(LIVRE): continue
            kj = IT[j][0]; mi = INV[j]
            for p in W[i]:
                q = B[kj].find_nearest(mi @ Vector(p), .03)
                if q[0] and q[3] < .006 and p[2] < bx: ap.append(p[:2] - cen[i][:2])
                if q[0]: perto = min(perto, q[3]); ((mi @ Vector(p) - q[0]).dot(q[1]) < 0 and q[3] > max(.0015, fundo) and dentro(B[kj], mi @ Vector(p))) and (fundo := q[3], com := NO[j])
        if fundo > .0015: pior.append((round(fundo * 1000, 1), NO[i], com, i))
        if NO[i] in ('alface', 'couve', 'cheiro', 'repolho'): perto = 0; fundo = min(fundo, .0029)
        cai = False
        if SOLTO(i) and cen[i][2] < 1.4 and not any(math.hypot(cen[i][0] - x, cen[i][1] - y) < r * 1.35 for x, y, r, h, *_ in SAC.values()):      # nove prumos: o que há logo embaixo?
            viz = [IT[j][0] + '|' + str(j) for c, j, d in kd.find_range(cen[i], RA[k] + .30) if j != i]; folga = 9.; r_ = .6 * min(np.ptp(W[i][:, 0]), np.ptp(W[i][:, 1])) / 2
            for a in range(17):
                r_ = (.6 if a < 9 else .9) * min(np.ptp(W[i][:, 0]), np.ptp(W[i][:, 1])) / 2; o = Vector((cen[i][0] + (a > 0) * r_ * math.cos(a * PI_4), cen[i][1] + (a > 0) * r_ * math.sin(a * PI_4), cen[i][2])); h = B[k].ray_cast(INV[i] @ o, (INV[i].to_3x3() @ Vector((0, 0, -1))).normalized(), .5); z = (Matrix(m.tolist()) @ h[0]).z if h[0] else W[i][:, 2].min(); o.z = z - .0002 + .004; h = BF.ray_cast(o, Vector((0, 0, -1)), .3); folga = min(folga, h[3] - .004 if h[0] else 9)
                for v_ in viz:
                    kj, j = v_.split('|'); j = int(j); h = B[kj].ray_cast(INV[j] @ o, (INV[j].to_3x3() @ Vector((0, 0, -1))).normalized(), .3)
                    if h[0]: folga = min(folga, o.z - (Matrix(IT[j][2].tolist()) @ h[0]).z - .004)
            cai = folga > .022
        if perto > .009 or cai: ar += 1; sai.add(i); SEM.append((NO[i], [round(float(x), 2) for x in cen[i]])) if cai else 0
        elif fundo > .003 and NO[i] not in ('caixote', 'caixote_alto', 'caixote_forrado', 'caixote_banca'): sai.add(i)
        if i in sai and len(sys.argv) > 1 and NO[i] in PLT: vivo[i] = False; kd = None; kd = kdtree.KDTree(len(IT)); [kd.insert(c, q) for q, c in enumerate(cen) if vivo[q]]; kd.balance()
    pior.sort(reverse=True); print(f'volta {volta}: {int(vivo.sum())} peças, {len(pior)} entram mais de 1,5 mm, {len([p for p in pior if p[0] > 5])} mais de 5 mm, {ar} no ar; piores', [p[:3] for p in pior[:14]], flush=True); import collections; print('   ', collections.Counter((a, b) for d, a, b, _ in pior if d > 5).most_common(16))
    if len(sys.argv) < 2 or not sai: break
    if not any(NO[i] in PLT for i in sai): break
print('NO AR', collections.Counter(NO[i] for i in sai if vivo[i])); print('SEM APOIO', len(SEM), SEM[:40]); print('RESTO', [(d, a, b, [round(float(x), 2) for x in cen[i]]) for d, a, b, i in pior if d > 4 and a != 'salgadinho'])
if len(sys.argv) > 1:
    N = {}; [N.setdefault(k, []).append([round(float(x), 5) for r in m_ for x in r]) for v, (k, i, m_) in zip(vivo, IT) if v]; [L['soltos'][k].__setitem__('M', N.get(k, [])) for k in L['soltos']]; L['soltos'] = {k: v for k, v in L['soltos'].items() if v['M']}; json.dump(L, open(TMP + 'lugares.json', 'w')); print('tirei', int((~vivo).sum()))
