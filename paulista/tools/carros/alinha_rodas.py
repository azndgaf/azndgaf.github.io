#!/usr/bin/env python3
"""Alinha as rodas de um modelo ao eixo do veículo (recado DO 2). Para cada roda (vértices com o mesmo centro no atributo _RODA):
acha o eixo real pelo menor autovalor da covariância dos vértices, gira vértices e normais até o eixo cair em Z, iguala x e raio das duas rodas do mesmo eixo,
espelha z, encosta o pneu no chão e regrava _RODA. Mexe só nos números dos vértices: o arquivo fica do mesmo tamanho. Uso: alinha_rodas.py modelo.glb [...]"""
import json, struct, sys
import numpy as np

def vista(J, B, i):
    a = J['accessors'][i]; bv = J['bufferViews'][a['bufferView']]; n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    assert a['componentType'] == 5126, 'só float'
    return np.ndarray((a['count'], n), dtype='<f4', buffer=B, offset=bv.get('byteOffset', 0) + a.get('byteOffset', 0), strides=(bv.get('byteStride') or 4 * n, 4))

def gira(a):
    """matriz que leva o vetor unitário a até (0, 0, 1)"""
    t = np.array([0., 0., 1.]); v = np.cross(a, t); s = np.linalg.norm(v); c = float(a @ t)
    if s < 1e-9: return np.eye(3)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K * ((1 - c) / (s * s))

for path in sys.argv[1:]:
    raw = open(path, 'rb').read(); nj = struct.unpack('<I', raw[12:16])[0]; J = json.loads(raw[20:20 + nj]); o = 20 + nj; nb = struct.unpack('<I', raw[o:o + 4])[0]; B = bytearray(raw[o + 8:o + 8 + nb]); rel = []
    for mi, mesh in enumerate(J['meshes']):
        prims = [(vista(J, B, p['attributes']['POSITION']), vista(J, B, p['attributes']['NORMAL']) if 'NORMAL' in p['attributes'] else None, vista(J, B, p['attributes']['_RODA']), p) for p in mesh['primitives'] if '_RODA' in p['attributes']]
        if not prims: continue
        Rall = np.vstack([r for _, _, r, _ in prims]); w = Rall[:, 2] > 0
        if not w.any(): continue
        chaves = np.unique(np.round(Rall[w][:, [0, 3]], 3), axis=0); rodas = []
        for k in chaves:
            sel = [(np.abs(r[:, 0] - k[0]) < 2e-3) & (np.abs(r[:, 3] - k[1]) < 2e-3) & (r[:, 2] > 0) for _, _, r, _ in prims]
            v = np.vstack([p[s] for (p, _, _, _), s in zip(prims, sel)]).astype(np.float64); c0 = v.mean(0); ev, evec = np.linalg.eigh(np.cov((v - c0).T)); ax = evec[:, 0]; ax = ax * (1 if ax[2] >= 0 else -1)
            M = gira(ax); v2 = (v - c0) @ M.T; lo, hi = v2.min(0), v2.max(0); bc = (lo + hi) / 2; raio = ((hi[0] - lo[0]) + (hi[1] - lo[1])) / 4
            rodas.append({'sel': sel, 'c0': c0, 'M': M, 'bc': bc, 'raio': raio, 'centro': c0 + bc, 'fora': float(np.degrees(np.arccos(min(1, abs(ax[2])))))})
        # eixos: rodas com x parecido (até 25 cm) formam um eixo; nele, x e raio iguais e z espelhado
        usados = set()
        for i, a in enumerate(rodas):
            if i in usados: continue
            par = [j for j, b in enumerate(rodas) if j not in usados and abs(b['centro'][0] - a['centro'][0]) < .25]; usados.update(par)
            x = float(np.mean([rodas[j]['centro'][0] for j in par])); raio = float(np.mean([rodas[j]['raio'] for j in par])); dois = len(par) == 2 and rodas[par[0]]['centro'][2] * rodas[par[1]]['centro'][2] < 0
            zabs = float(np.mean([abs(rodas[j]['centro'][2]) for j in par]))
            for j in par: rodas[j]['alvo'] = np.array([x, raio, (zabs if rodas[j]['centro'][2] > 0 else -zabs) if dois else rodas[j]['centro'][2]]); rodas[j]['r'] = raio
        for rd in rodas:
            for (p, nrm, r, _), s in zip(prims, rd['sel']):
                if not s.any(): continue
                p[s] = ((p[s].astype(np.float64) - rd['c0']) @ rd['M'].T - rd['bc'] + rd['alvo']).astype(np.float32)
                if nrm is not None: nrm[s] = (nrm[s].astype(np.float64) @ rd['M'].T).astype(np.float32)
                r[s] = np.array([rd['alvo'][0], rd['alvo'][1], rd['r'], rd['alvo'][2]], dtype=np.float32)
            rel.append(f"malha {mi}: roda x{rd['alvo'][0]:+.3f} z{rd['alvo'][2]:+.3f} raio {rd['r']:.3f} | estava {rd['fora']:.1f} graus fora de Z")
        for p, _, _, pr in prims:
            a = J['accessors'][pr['attributes']['POSITION']]; a['min'] = [float(x) for x in p.min(0)]; a['max'] = [float(x) for x in p.max(0)]
    js = json.dumps(J, separators=(',', ':')).encode(); js += b' ' * ((4 - len(js) % 4) % 4)
    out = b'glTF' + struct.pack('<II', 2, 12 + 8 + len(js) + 8 + len(B)) + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(B)) + b'BIN\x00' + bytes(B)
    open(path, 'wb').write(out); print(path.split('/')[-1]); print('  ' + '\n  '.join(rel))
