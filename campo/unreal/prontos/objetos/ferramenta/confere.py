# python3 confere.py : reprova a tabela se um número não se sustenta. Lê só o que foi entregue, mais as malhas da mercadoria
import json, math, os, re, warnings, logging, numpy as np
warnings.filterwarnings('ignore'); logging.disable(50); S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = json.load(open(S + '/objetos.json')); B = json.load(open(S + '/botoes.json')); O = {o['id']: o for o in D['objetos']}; ruim = 0
def ok(n, c, x=''):
    global ruim; ruim += not c; print(('certo  ' if c else 'ERRADO ') + n, x)
MAT = {s['material'] for s in json.load(open(S + '/../../../som/arquivos/material/material.json'))['sons']}
ok('nome único', len(O) == len(D['objetos']), len(O)); ok('material é um dos 12 do Som', all(o['material'] in MAT for o in O.values()))
ok('todo objeto tem pega, e duas mãos têm duas', all(len(o['pegas']) >= 1 and (o['maos'] == 1 or {'D', 'E'} <= {p['mao'] for p in o['pegas']}) for o in O.values()), [i for i, o in O.items() if not o['pegas'] or o['maos'] == 2 and not {'D', 'E'} <= {p['mao'] for p in o['pegas']}])
FX = dict(cilindro_grosso=(.012, .045), cilindro_fino=(.006, .014), gancho=(0, .012), pinca=(0, .006), pinca_larga=(.004, .040), palma=(0, .0011)); e = [(i, p['tipo'], p['r']) for i, o in O.items() for p in o['pegas'] if not FX[p['tipo']][0] - 5e-4 <= p['r'] <= FX[p['tipo']][1] + 5e-4]; ok('raio cabe na mão (PEGAS.md)', not e, e)
e = [i for i, o in O.items() for p in o['pegas'] if abs(np.dot(p['palma'], p['dedos'])) > .25]; ok('dedos a 90° da palma', not e, e)
e = [(i, round(w, 2)) for i, o in O.items() if o['maos'] == 2 for w in [math.dist(*[next(p['p'] for p in o['pegas'] if p['mao'] == m) for m in 'DE'])] if w > 1.35]; ok('as duas mãos alcançam (até 1,35 m)', not e, e)
e = [(i, round(k)) for i, o in O.items() for k in [o['massa_kg'] / np.prod(o['medida_m'])] if not .5 <= k <= 2200]; ok('massa cabe no tamanho (0,5 a 2.200 kg/m³ de caixa)', not e, e)
P = dict(maca=(77, 37), refrigerante_lata=(70, 32), teclado=(58, 19), garrafa_600_cheia=(53, 20), tijolo=(41, 14), saco_de_lixo=(32, 8), cadeira_de_plastico=(29, 6), caixa_registradora=(22, 5), caixote_banca=(14, 2), botijao_13kg=(7, 1))
for i, (k, m) in P.items(): a = O[i]['arremesso']; ok('bate com o PEGAR.md: ' + i, abs(a['kmh'] - k) <= max(3.5, k * .05) and abs(a['alcance_m'] - m) <= max(1.3, m * .2), f"{a['kmh']} km/h e {a['alcance_m']} m, contra {k} e {m}")
import trimesh; C = S + '/../../exporta/loja/quitanda/mercadoria.gltf'; s = trimesh.load(C); G = {}
for n in s.graph.nodes_geometry: p = s.graph.transforms.parents.get(n); G.setdefault(p if p != 'world' else n, []).append(s.geometry[s.graph[n][1]])
pior, fora = (0, ''), []
for i, o in O.items():
    if o['grupo'] != 'mercadoria': continue
    m = trimesh.util.concatenate([trimesh.Trimesh(g.vertices, g.faces, process=False) for g in G['P_' + i]])
    for p in o['pegas']:                               # do ponto de pega, volta em direção à mão: a casca tem de estar a r
        h = m.ray.intersects_location([np.array(p['p']) + np.array([.0011, .0007, .0013]) * (np.array(p['palma']) == 0)], [[-x for x in p['palma']]])[0]; d = min((abs(np.linalg.norm(q - p['p']) - p['r']) for q in h), default=9)
        if d > .006: fora.append((i, p['nome'], round(d * 1000)))
        elif d > pior[0]: pior = (d, i)
ok('a mão encosta na malha da mercadoria (até 6 mm)', not fora, fora or f'pior: {pior[0] * 1000:.1f} mm, {pior[1]}')
A = B['acoes']; T = {}
for a in A:
    for c in a['contexto']:
        for k in list(a['teclado']) + a['controle']: T.setdefault((c, k), []).append(a['acao'])
for c in ('IMC_Mao',):
    for (x, k), l in list(T.items()):
        if x == c and (('IMC_Pe', k) in T): l += T[('IMC_Pe', k)]
e = {k: v for k, v in T.items() if len(v) > 1}; ok('nenhum botão com duas ações ao mesmo tempo', not e, e); ok('toda ação tem teclado e controle', all(a['teclado'] and a['controle'] for a in A), len(A))
print('tudo certo' if not ruim else f'{ruim} erradas'); raise SystemExit(ruim > 0)
