# Lê e grava glTF em numpy, e modela em medida de planta (X para a direita de quem olha da rua, y para dentro, z para cima).
import json, os, sys, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); BL = AQ + '/../../../../interiores/blender'; sys.path[:0] = [BL, BL + '/farmacia']
XC = -1.173; CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
jogo = lambda p: np.stack([np.asarray(p, float)[..., 0] - XC, np.asarray(p, float)[..., 2], -np.asarray(p, float)[..., 1]], -1)
planta = lambda p: np.stack([np.asarray(p, float)[..., 0] + XC, -np.asarray(p, float)[..., 2], np.asarray(p, float)[..., 1]], -1)
class Arq:      # nós com partes: P, N, UV, C, I, mat
    def __init__(s, cam=None):
        s.nos = []; s.mat = {}
        if not cam: return
        j = json.load(open(cam)); b = np.frombuffer(open(cam[:-4] + 'bin', 'rb').read(), np.uint8); im = [i['uri'] for i in j.get('images', [])]; tx = [im[t['source']] for t in j.get('textures', [])]
        def ac(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); k = NC[a['type']]; d = np.dtype(CT[a['componentType']]); q = np.frombuffer(b[o:o + a['count'] * k * d.itemsize].tobytes(), d); return q.reshape(-1, k) if k > 1 else q
        def troca(o): return {k: ({**v, 'index': tx[v['index']]} if isinstance(v, dict) and 'index' in v else troca(v) if isinstance(v, dict) else v) for k, v in o.items()}
        ms = [troca(m) for m in j['materials']]; s.mat = {m['name']: m for m in ms}
        for n in j['nodes']:
            ps = []
            for p in j['meshes'][n['mesh']]['primitives']: t = p['attributes']; c = ac(t['COLOR_0']) if 'COLOR_0' in t else None; ps.append(dict(P=ac(t['POSITION']).astype(float), N=ac(t['NORMAL']).astype(float), UV=ac(t['TEXCOORD_0']).astype(float), C=None if c is None else c[:, :3] / (65535. if c.dtype == np.uint16 else 255. if c.dtype == np.uint8 else 1.), I=ac(p['indices']).reshape(-1, 3).astype(np.int64), mat=ms[p['material']]['name']))
            s.nos.append(dict(nome=n['name'], t=np.array(n.get('translation', [0, 0, 0]), float), ps=ps))
    def no(s, n): return next((q for q in s.nos if q['nome'] == n), None)
    def tri(s): return sum(len(p['I']) for n in s.nos for p in n['ps'])
    def grava(s, cam):
        B = []; o = 0; V = []; A = []; im = []; us = []
        def poe(a, tp, ct, alvo, mm=False, norm=False):
            nonlocal o; b = a.tobytes(); b += b'\0' * (-len(b) % 4); V.append(dict(buffer=0, byteOffset=o, byteLength=len(b), target=alvo)); o += len(b); B.append(b); q = dict(bufferView=len(V) - 1, componentType=ct, count=a.size if tp == 'SCALAR' else len(a), type=tp); mm and q.update(min=a.min(0).tolist(), max=a.max(0).tolist()); norm and q.update(normalized=True); A.append(q); return len(A) - 1
        def ix(n): n in im or im.append(n); return im.index(n)
        def volta(m): return {k: ({**v, 'index': ix(v['index'])} if isinstance(v, dict) and 'index' in v else volta(v) if isinstance(v, dict) else v) for k, v in m.items()}
        ms = []; ns = []
        for n in s.nos:
            pr = []; juntos = {}
            for p in n['ps']: len(p['I']) and juntos.setdefault((p['mat'], p['C'] is None), []).append(p)
            for (mt, semc), L in juntos.items():
                k = np.cumsum([0] + [len(p['P']) for p in L]); P, N, U = [np.concatenate([p[a] for p in L]) for a in ('P', 'N', 'UV')]; I = np.concatenate([p['I'] + a for p, a in zip(L, k)]); us_, inv = np.unique(I, return_inverse=True); I = inv.reshape(-1, 3); P, N, U = P[us_], N[us_], U[us_]; N = N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12); mt in us or us.append(mt)
                at = dict(POSITION=poe(P.astype('<f4'), 'VEC3', 5126, 34962, True), NORMAL=poe(N.astype('<f4'), 'VEC3', 5126, 34962), TEXCOORD_0=poe(U.astype('<f4'), 'VEC2', 5126, 34962))
                if not semc: C = np.concatenate([p['C'] for p in L])[us_]; at['COLOR_0'] = poe((np.clip(np.c_[C, np.ones(len(C))], 0, 1) * 65535 + .5).astype('<u2'), 'VEC4', 5123, 34962, norm=True)
                pr.append(dict(attributes=at, indices=poe(I.astype('<u4').ravel(), 'SCALAR', 5125, 34963), material=us.index(mt)))
            if pr: ms.append(dict(name=n['nome'], primitives=pr)); ns.append(dict(name=n['nome'], mesh=len(ms) - 1, translation=[round(float(x), 5) for x in n['t']]))
        mats = [volta(s.mat[m]) for m in us]; j = dict(asset=dict(version='2.0', generator='prontos/farmacia/ferramenta'), scene=0, scenes=[dict(nodes=list(range(len(ns))))], nodes=ns, meshes=ms, materials=mats, accessors=A, bufferViews=V, buffers=[dict(uri=os.path.basename(cam)[:-4] + 'bin', byteLength=o)])
        if im: j.update(textures=[dict(source=i, sampler=int('fa_madeira' in n)) for i, n in enumerate(im)], samplers=[dict(wrapS=10497, wrapT=10497), dict(wrapS=33648, wrapT=33648)], images=[dict(uri=n) for n in im])
        json.dump(j, open(cam, 'w'), ensure_ascii=False, separators=(',', ':')); open(cam[:-4] + 'bin', 'wb').write(b''.join(B))
def mat_atlas(nome, c, **k): t = lambda q: dict(index=f'T_fa_{c}_{q}.jpg'); return dict(name=nome, doubleSided=True, pbrMetallicRoughness=dict(metallicFactor=1., roughnessFactor=1., baseColorTexture=t('cor'), metallicRoughnessTexture=t('orm')), normalTexture=t('normal'), occlusionTexture=t('orm'), **k)
def tris(F): return np.array([t for f in F for t in [(f[0], f[i], f[i + 1]) for i in range(1, len(f) - 1)]], np.int64)
def normais(P, I, ang=40):      # quina viva acima do ângulo: separa os vértices
    c = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); fn = c / (np.linalg.norm(c, axis=1, keepdims=True) + 1e-15); _, w = np.unique(np.round(P, 6), axis=0, return_inverse=True); w = w.ravel()[I]; viz = {}; cs = np.cos(np.radians(ang)); N = np.zeros((len(I), 3, 3))
    for f in range(len(I)):
        for k in range(3): viz.setdefault(w[f, k], []).append(f)
    for f in range(len(I)):
        for k in range(3): q = np.array(viz[w[f, k]]); q = q[fn[q] @ fn[f] > cs]; v = c[q].sum(0); N[f, k] = v / (np.linalg.norm(v) + 1e-15)
    return N
class Cena:      # junta partes feitas à mão
    def __init__(s): s.nos = {}
    def poe(s, nome, V, F, UV, mat, C=(1, 1, 1), M=None, ang=40):
        V = np.asarray(V, float); I = tris(F)
        if M is not None: M = np.array(M); V = V @ M[:3, :3].T + M[:3, 3]; I = I[:, ::-1] if np.linalg.det(M[:3, :3]) < 0 else I
        N = normais(V, I, ang); C = np.broadcast_to(np.asarray(C, float), (len(V), 3)); k = np.concatenate([I.reshape(-1, 1), np.round(N.reshape(-1, 3) * 200).astype(int)], 1); _, pri, inv = np.unique(k, axis=0, return_index=True, return_inverse=True); vi = I.ravel()[pri]
        s.nos.setdefault(nome, []).append(dict(P=V[vi], N=N.reshape(-1, 3)[pri], UV=np.asarray(UV, float)[vi], C=np.clip(C[vi], 0, 1), I=inv.reshape(-1, 3), mat=mat))
    def junta(s, arq, piv={}, solto=()):      # solto: nome fica no próprio eixo, com o pivô no meio
        for n, ps in s.nos.items():
            t = jogo(np.array(piv[n], float)) if n in piv else np.zeros(3); q = [{**p, 'P': jogo(p['P']) - t if n not in solto else np.stack([p['P'][:, 0], p['P'][:, 2], -p['P'][:, 1]], -1), 'N': np.stack([p['N'][:, 0], p['N'][:, 2], -p['N'][:, 1]], -1)} for p in ps]
            if n in solto: P = np.concatenate([p['P'] for p in q]); m = (P.min(0) + P.max(0)) / 2; [p.update(P=p['P'] - m) for p in q]
            arq.nos.append(dict(nome=n, t=t, ps=q))
def quat(R):      # matriz para x, y, z, w
    from scipy.spatial.transform import Rotation as Ro; return Ro.from_matrix(R).as_quat()
def unidade(s, centro, R):      # centro da caixa em volta, no jogo; R no jogo
    p = np.asarray(centro) - R @ np.array(s.get('centro_da_caixa_m', [0, 0, 0])); q = quat(R); return dict(pos=[round(float(x), 4) for x in p], quat=[round(float(x), 5) for x in q], esc=1.0, unreal=dict(pos_cm=[round(float(p[i]) * 100, 2) for i in (0, 2, 1)], quat=[round(float(x), 5) for x in (-q[0], -q[2], -q[1], q[3])]))
def roda(yaw=0, tomba=0, deita=0):      # yaw no eixo de cima; tomba de lado (eixo da frente); deita para trás (eixo da largura)
    from scipy.spatial.transform import Rotation as Ro; return (Ro.from_euler('y', yaw) * Ro.from_euler('z', tomba) * Ro.from_euler('x', deita)).as_matrix()
