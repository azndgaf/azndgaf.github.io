#!/usr/bin/env python3
"""Empacota os carros (.glb, 4 degraus) em dois arquivos por modelo: <id>.a.pac (medio, longe, minimo: bastam para jogar) e <id>.b.pac (perto, chega depois).
Posicao em 16 bits dentro da caixa do modelo, normal em octaedro de 2 x 16 bits, cor em 8 bits com raiz quadrada, roda por tabela, indices em diferencas; tudo em gzip.
Formato: 'PAC1', tamanho do cabecalho (uint32), cabecalho JSON, blocos alinhados em 4 bytes. Leitura em js/pac.js. Uso: empacota.py pasta_dos_carros"""
import glob, gzip, json, os, struct, sys
import numpy as np
D = sys.argv[1]
def le(f):
    b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
    def acc(i):
        a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; c = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4}[a['type']]; dt = {5126: '<f4', 5123: '<u2', 5125: '<u4'}[a['componentType']]; s = np.dtype(dt).itemsize * c
        o = v.get('byteOffset', 0) + a.get('byteOffset', 0); st = v.get('byteStride') or s
        return np.ndarray((a['count'], c), dt, B, o, (st, np.dtype(dt).itemsize)).copy()
    return j, acc
tot = [0, 0]; pior = {'pos': 0, 'normal': 0, 'cor': 0}
for f in sorted(glob.glob(D + '/*.glb')):
    j, acc = le(f)
    for parte, nomes in (('a', ('medio', 'longe', 'minimo')), ('b', ('perto',))):
        cab, blocos, pos = {'niveis': {}}, [], 0
        def poe(a):
            global_ = a.tobytes(); r = len(b''.join(blocos)); blocos.append(global_ + b'\0' * (-len(global_) % 4)); return r
        for m in j['meshes']:
            if m['name'] not in nomes: continue
            L = cab['niveis'][m['name']] = []
            for p in m['primitives']:
                P, N, C, W, I = (acc(p['attributes'][k]) for k in ('POSITION', 'NORMAL', 'COLOR_0', '_RODA')) if False else (acc(p['attributes']['POSITION']), acc(p['attributes']['NORMAL']), acc(p['attributes']['COLOR_0']), acc(p['attributes']['_RODA']), acc(p['indices'])[:, 0].astype(np.int64))
                # ordem dos vertices pela primeira aparicao nos indices: as diferencas ficam pequenas e o gzip rende mais
                _, prim = np.unique(I, return_index=True); ordem = I[np.sort(prim)]; novo = np.full(len(P), -1); novo[ordem] = np.arange(len(ordem)); P, N, C, W, I = P[ordem], N[ordem], C[ordem], W[ordem], novo[I]
                lo, hi = P.min(0), P.max(0); e = np.maximum(hi - lo, 1e-6); q = np.round((P - lo) / e * 65535).astype(np.uint16)
                n = N / np.maximum(np.abs(N).sum(1, keepdims=True), 1e-9); o = np.where(n[:, 2:3] < 0, (1 - np.abs(n[:, [1, 0]])) * np.where(n[:, :2] >= 0, 1, -1), n[:, :2]); o = np.round(np.clip(o, -1, 1) * 2047).astype(np.int16)
                c = np.round(np.sqrt(np.clip(C, 0, 1)) * 255).astype(np.uint8); tab, w = np.unique(np.round(W, 5), axis=0, return_inverse=True); w = np.asarray(w).reshape(-1)
                d = lambda a: np.diff(a, axis=0, prepend=a[:1] * 0).T.reshape(-1)
                # medida da perda
                v = o / 2047; z = 1 - np.abs(v).sum(1); t = np.maximum(-z, 0); x = v - np.where(v >= 0, 1, -1) * t[:, None]; nn = np.c_[x, z]; nn /= np.linalg.norm(nn, axis=1, keepdims=True); N1 = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
                pior['pos'] = max(pior['pos'], np.abs(q / 65535 * e + lo - P).max()); pior['normal'] = max(pior['normal'], np.degrees(np.arccos(np.clip((nn * N1).sum(1), -1, 1))).max()); pior['cor'] = max(pior['cor'], np.abs((c / 255) ** 2 - C).max())
                L.append({'mat': j['materials'][p['material']]['name'], 'n': len(P), 'ni': len(I), 'lo': [float(k) for k in lo], 'tam': [float(k) for k in e], 'rodas': tab.tolist(),
                          'p': poe(d(q).astype(np.uint16)), 'o': poe(d(o).astype(np.int16)), 'c': poe(d(c.astype(np.int16)).astype(np.uint8)), 'w': poe(w.astype(np.uint8)), 'i': poe(np.diff(I, prepend=0).astype(np.int32).astype(np.int16) if np.abs(np.diff(I, prepend=0)).max() < 32768 else np.diff(I, prepend=0).astype(np.int16))})
        h = json.dumps(cab, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); out = b'PAC1' + struct.pack('<I', len(h)) + h + b''.join(blocos); g = gzip.compress(out, 9, mtime=0); open(f[:-4] + f'.{parte}.pac', 'wb').write(g); tot[parte == 'b'] += len(g)
print('para jogar', tot[0] / 1e6, 'MB; perto', tot[1] / 1e6, 'MB; pior erro', {k: float(v) for k, v in pior.items()})
