# Lê os GLB da Gente e da Moda: ponto, peso, osso, pose. Metros, eixo do glTF (x dele à esquerda, y cima, z frente).
import sys, json, struct, numpy as np, os; AQ = os.path.dirname(os.path.abspath(__file__)); PR = AQ + '/../../unreal/prontos/'
def le(arq):
    f = open(arq, 'rb').read(); n = struct.unpack('<I', f[12:16])[0]; J = json.loads(f[20:20 + n]); b = f[28 + n:]; T = {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5121: np.uint8}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
    def ac(i): a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; t = T[a['componentType']]; q = np.frombuffer(b, t, NC[a['type']] * a['count'], v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, NC[a['type']]); return q.astype(float) / np.iinfo(t).max if a.get('normalized') else q
    M = []
    for m in J['meshes']:
        for p in m['primitives']: M.append(dict(nome=m['name'], **{k: ac(v) for k, v in p['attributes'].items()}, I=ac(p['indices']).reshape(-1, 3).astype(int)))
    pai = {c: i for i, q in enumerate(J['nodes']) for c in q.get('children', [])}; W = {}
    def mundo(i): return W[i] if i in W else W.setdefault(i, (mundo(pai[i]) if i in pai else 0) + np.array(J['nodes'][i].get('translation', [0, 0, 0]), float))
    js = J['skins'][0]['joints'] if 'skins' in J else []; return M, [J['nodes'][i]['name'] for i in js], np.array([mundo(i) for i in js]), {J['nodes'][i]['name']: J['nodes'][pai[i]]['name'] if i in pai and pai[i] in js else None for i in js}, J
