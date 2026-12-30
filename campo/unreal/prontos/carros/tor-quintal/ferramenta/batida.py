# Leva as 26 batidas do carro antigo para o carro novo: cada ponto novo anda com os pontos antigos da mesma peca. Sai em acessor esparso.
import json, struct, numpy as np, sys, os
from scipy.spatial import cKDTree
R = '/home/claude/repo/campo/unreal/prontos/destruicao/tor-quintal-destruicao.glb'; ENT = sys.argv[1]; SAI = sys.argv[2]; LIM = .0025
CT = {5126: 'f4', 5123: 'u2', 5125: 'u4', 5121: 'u1'}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
def acc(j, B, i):
    a = j['accessors'][i]; n = NC[a['type']]; ty = np.dtype(CT[a['componentType']])
    if 'bufferView' in a: v = j['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); x = np.frombuffer(B, ty, a['count'] * n, o).reshape(-1, n).astype('f4' if ty.kind == 'f' else 'i8').copy()
    else: x = np.zeros((a['count'], n), 'f4')
    if x.dtype.kind == 'f' or True:
        s = a.get('sparse')
        if s: vi, vv = j['bufferViews'][s['indices']['bufferView']], j['bufferViews'][s['values']['bufferView']]; ii = np.frombuffer(B, CT[s['indices']['componentType']], s['count'], vi.get('byteOffset', 0) + s['indices'].get('byteOffset', 0)); x[ii] = np.frombuffer(B, ty, s['count'] * n, vv.get('byteOffset', 0) + s['values'].get('byteOffset', 0)).reshape(-1, n)
    return x
def mat(o):
    M = np.eye(4)
    if 'matrix' in o: return np.array(o['matrix']).reshape(4, 4).T
    x, y, z, w = o.get('rotation', (0, 0, 0, 1)); M[:3, :3] = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]; M[:3, :3] *= np.array(o.get('scale', (1, 1, 1))); M[:3, 3] = o.get('translation', (0, 0, 0)); return M
def mundo(j):
    W = {}
    def d(i, P): W[i] = P @ mat(j['nodes'][i]); [d(c, W[i]) for c in j['nodes'][i].get('children', [])]
    [d(i, np.eye(4)) for i in j['scenes'][0]['nodes']]; return W
b = open(R, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; jo = json.loads(b[20:20 + n]); Bo = b[20 + n + 8:]; W = mundo(jo); ANT = {}; NOMES = []
for i, o in enumerate(jo['nodes']):
    if 'mesh' in o: NOMES += [x for x in jo['meshes'][o['mesh']].get('extras', {}).get('targetNames', []) if x not in NOMES]
for i, o in enumerate(jo['nodes']):
    if 'mesh' not in o: continue
    me = jo['meshes'][o['mesh']]; tn = me.get('extras', {}).get('targetNames', []); Vs = []; Ds = {k: [] for k in NOMES}
    for p in me['primitives']:
        V = acc(jo, Bo, p['attributes']['POSITION']); Vs.append(V @ W[i][:3, :3].T + W[i][:3, 3])
        for k in NOMES: Ds[k].append(acc(jo, Bo, p['targets'][tn.index(k)]['POSITION']) @ W[i][:3, :3].T if k in tn else np.zeros_like(V))
    ANT[o['name']] = (np.concatenate(Vs), np.stack([np.concatenate(Ds[k]) for k in NOMES]).astype('f4'))
DENTRO = [k for k in ANT if k.startswith(('painel', 'console', 'centro', 'quadro', 'chassi', 'teto_int', 'malas', 'tampao', 'volante', 'cinto', 'churrasqueira'))]
def fontes(n):
    if n in ANT: return [n]
    for a, b in (('_lata', ''), ('_forro', ''), ('_malha', ''), ('_fixo', '')):
        if n.endswith(a) and n[:-len(a)] in ANT: return [n[:-len(a)]]
    if n.startswith('porta_') and n[:9] in ANT: return [n[:9]]
    if n.startswith('freio_f_'): return ['roda_f_' + n[-1]]
    if n.startswith('banco_e') or n.startswith('banco_d'): return ['banco_f_' + n[6]]
    if n.startswith('banco_t'): return ['banco_t_e', 'banco_t_d']
    if n in ('caixa_vestido', 'fita_caixa'): return ['banco_t_d']
    if n in ('maleta', 'caixa_retalhos', 'retalhos', 'triangulo'): return ['malas_e', 'malas_d']
    if n.startswith('flanela'): return ['porta_f_e']
    if n in ('ventoinha', 'defletor'): return ['radiador']
    if n.startswith('emblema_t'): return ['emblema_t']
    return DENTRO
RIG = ('radio', 'roda_', 'freio_', 'pedal_', 'ponteiro_', 'difusor_', 'clima_', 'luz_', 'alerta', 'radio_', 'chave', 'cambio_', 'freio_mao', 'volante', 'haste_', 'moeda', 'bala', 'alfineteiro', 'carretel', 'fita_', 'desenho', 'bilhete', 'retrovisor_interno', 'bola', 'quebra', 'nota', 'caixa_', 'maleta', 'triangulo', 'retalhos', 'ventoinha', 'porta_luvas')
def kab(A, B, w=None): ca, cb = A.mean(0), B.mean(0); U, S, Vt = np.linalg.svd((A - ca).T @ (B - cb)); d = np.sign(np.linalg.det(Vt.T @ U.T)); Rr = Vt.T @ np.diag([1, 1, d]) @ U.T; return Rr, cb - Rr @ ca
j = json.load(open(ENT)); B = bytearray(open(os.path.join(os.path.dirname(ENT), j['buffers'][0]['uri']), 'rb').read()); W = mundo(j); novo = bytearray(); bv = j['bufferViews']; tot = 0; T = {}; mx = {}
def poe(a, alvo=None):
    while len(novo) % 4: novo.append(0)
    o = len(novo); novo.extend(a.tobytes()); bv.append(dict(buffer=1, byteOffset=o, byteLength=a.nbytes)); return len(bv) - 1
for i, o in enumerate(j['nodes']):
    if 'mesh' not in o: continue
    nm = o['name']; f = tuple(fontes(nm))
    if f not in T: V = np.concatenate([ANT[k][0] for k in f]); D = np.concatenate([ANT[k][1] for k in f], 1); T[f] = (cKDTree(V), V, D)
    tr, V0, D0 = T[f]; me = j['meshes'][o['mesh']]; L = [acc(j, B, p['attributes']['POSITION']) @ W[i][:3, :3].T + W[i][:3, 3] for p in me['primitives']]; X = np.concatenate(L); Ri = np.linalg.inv(W[i][:3, :3]); usa = []
    d, q = tr.query(X, k=6, workers=-1); 
    if nm.startswith('radio'): d, q = tr.query(np.array([W[[k for k, n_ in enumerate(j['nodes']) if n_['name'] == 'radio'][0]][:3, 3] + [a, b_, 0] for a in (-.09, 0, .09) for b_ in (-.03, .03)]), k=6)   # o aparelho e os botoes andam juntos, como um corpo so
    w = 1 / (d + .0008) ** 3; w /= w.sum(1, keepdims=True); rig = nm.startswith(RIG) and not nm.startswith(('porta_f', 'porta_t')); G = []
    for k in range(len(NOMES)):
        if rig: r, t = kab(V0[np.unique(q)], (V0 + D0[k])[np.unique(q)]); y = X @ r.T + t - X
        else: y = (D0[k][q] * w[..., None]).sum(1)
        G.append(y.astype('f4'))
    fr = None
    if nm.startswith('porta_') and nm.endswith('_lata'):   # friso: anda colado no triangulo da lata que esta embaixo dele
        import trimesh; Z = np.load('/tmp/tq/lata.npz'); h = nm[:9]; m_ = Z[h + '|m']; f_ = Z[h + '|F'][Z[h + '|M'] == list(m_).index('plastico')]; vf = Z[h + '|V'][np.unique(f_)]; vf = np.stack([vf[:, 0], vf[:, 2], -vf[:, 1]], 1); eh = cKDTree(vf).query(X)[0] < 1e-4; Fs = []; s0 = 0
        for p, l in zip(me['primitives'], L): Fs.append(acc(j, B, p['indices']).reshape(-1, 3) + s0); s0 += len(l)
        F_ = np.concatenate(Fs); F_ = F_[~eh[F_].any(1)]; tm = trimesh.Trimesh(X, F_, process=False); cp, _, ti = trimesh.proximity.closest_point(tm, X[eh]); bc = trimesh.triangles.points_to_barycentric(X[F_[ti]], cp); fr = (eh, F_[ti], bc)
        for y in G: y[eh] = np.einsum('nk,nkd->nd', bc, y[F_[ti]])
    for k, y in enumerate(G):
        if np.linalg.norm(y, axis=1).max() > .006: usa.append(k); mx[NOMES[k]] = max(mx.get(NOMES[k], 0), float(np.linalg.norm(y, axis=1).max()))
    if not usa: continue
    s = 0
    for p, l in zip(me['primitives'], L):
        p['targets'] = []
        for k in usa:
            y = G[k][s:s + len(l)] @ Ri.T; ii = np.where(np.linalg.norm(G[k][s:s + len(l)], axis=1) > LIM)[0]; a = dict(componentType=5126, count=len(l), type='VEC3', min=[0., 0, 0], max=[0., 0, 0])
            if len(ii): v = y[ii].astype('f4'); z = np.minimum(v.min(0), 0), np.maximum(v.max(0), 0); a['min'], a['max'] = [[float(t) for t in e] for e in z]; a['sparse'] = dict(count=len(ii), indices=dict(bufferView=poe(ii.astype('u4')), componentType=5125), values=dict(bufferView=poe(v))); tot += len(ii)
            j['accessors'].append(a); p['targets'].append(dict(POSITION=len(j['accessors']) - 1))
        s += len(l)
    me['weights'] = [0.] * len(usa); me.setdefault('extras', {})['targetNames'] = [NOMES[k] for k in usa]
j['buffers'].append(dict(uri=os.path.basename(SAI)[:-5] + '.bin', byteLength=len(novo))); open(SAI[:-5] + '.bin', 'wb').write(novo); json.dump(j, open(SAI, 'w')); print(len(novo) / 1e6, 'MB', tot, {k: round(v, 2) for k, v in mx.items()})
