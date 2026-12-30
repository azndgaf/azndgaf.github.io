# Lista do que nasce torto ou no ar na calçada velha: soltos.json, com a altura e a inclinação certas de cada um
import json, math
from flutua import *
J = json.load(open(B + '../../obra/dados/augusta-formas.json')); S = {a: le(B + '../exporta/obra/' + a) for a in ('40_chao.gltf', '41_chao.gltf')}
0 and print({n: S['40_chao.gltf'].geometry[S['40_chao.gltf'].graph[n][1]].visual.material.name for n in S['40_chao.gltf'].graph.nodes_geometry})
nos = {n: tris(s, n) for s in S.values() for n in s.graph.nodes_geometry}; F = np.concatenate(list(nos.values())); sac = [(p['x'] - 570, p['z'] - 20) for p in J['pecas'] if J['objetos'][p['f']]['tipo'] == 'saco']
piso = np.concatenate([tris(S[a], n) for a in S for n in S[a].graph.nodes_geometry if S[a].geometry[S[a].graph[n][1]].visual.material.name in ('M_calcada', 'M_pista', 'M_cimento', 'M_granito')])   # os sacos velhos são malha soldada no chão (M_reboco e M_reboco_r2)
base = {'bicicleta': [(-.53, 0), (.53, 0)], 'cavalete': [(-.28, -.2), (.28, -.2), (-.28, .2), (.28, .2)], 'saco': [(0, 0)]}; L = []
for p in J['pecas']:
    t = J['objetos'][p['f']]['tipo']; x, z = p['x'] - 570, p['z'] - 20
    if t not in base or not (30 < z < 175) or abs(x) > 15: continue
    g = math.radians(p['giro']); P = np.array([[x + a * math.cos(g) + b * math.sin(g), p['y'] + .6, z - a * math.sin(g) + b * math.cos(g)] for a, b in base[t]]); d = (desce(P, piso[:, 0], piso[:, 1] - piso[:, 0], piso[:, 2] - piso[:, 0], .5) - .6) * 1000
    L.append(dict(id=p['id'], x_m=round(x, 2), z_m=round(z, 2), giro=round(p['giro'], 1), no_ar_mm=round(float(d.max())), enterra_mm=round(float(max(0, -d.min())))))
    print(L[-1], d.round().tolist())
R = [dict(onde=q, id=r[0], no_ar_mm=round(float(r[1]), 1)) for q, ex in (('rua', ()), ('rua-hotel', ('rua/vizinho_chao.gltf',))) for r in medir(q, ex)[0]]
json.dump(dict(leia='metros, eixos da obra (Y para cima), mesma origem do rua.json. no_ar_mm acima de 5 está no ar. Negativo em trechos_novos é encosto de lado, não afundado no chão', calcada_velha=L, trechos_novos=R), open('../soltos-na-ladeira.json', 'w'), ensure_ascii=False, indent=1)
