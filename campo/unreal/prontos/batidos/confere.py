# Lata dentro do pneu: conta vértice e meio de triângulo de qualquer peça que a batida empurra para dentro de uma roda.   python3 confere.py 48x
import sys, json, numpy as np; from faz import le, acc, AQ, C
for id in sys.argv[1:] or ['48x', 'chaveco', 'cidadao', 'grisalho']:
    j, B = le(AQ + f'/{id}-batido.glb'); R = json.load(open(C + id + '.json'))['rodas']; ruim = {}
    for nd in j['nodes']:
        if 'mesh' not in nd or nd['name'].startswith('roda'): continue
        me = j['meshes'][nd['mesh']]; s, t = np.array(nd.get('scale', [1, 1, 1])), np.array(nd.get('translation', [0, 0, 0]))
        for p in me['primitives']:
            P = acc(j, B, p['attributes']['POSITION']) * s + t; I = acc(j, B, p['indices']).reshape(-1, 3); m = lambda X: np.concatenate([X, X[I].mean(1)])
            def den(X): r = np.zeros(len(X)); return np.max([np.minimum(w['raio'] - np.hypot(X[:, 1] - w['centro'][1], X[:, 2] - w['centro'][2]), w['largura'] / 2 - np.abs(X[:, 0] - w['centro'][0])) for w in R.values()], 0)
            b = den(m(P))
            for c, a in zip(me.get('extras', {}).get('targetNames', []), p.get('targets', [])):
                d = den(m(P + acc(j, B, a['POSITION']) * s)); g = (d > .004) & (b < .002); 
                if g.any(): k = (c, nd['name']); o = ruim.get(k, (0, 0)); ruim[k] = (o[0] + int(g.sum()), max(o[1], round(float(d[g].max()) * 1e3)))
    print(id, 'pontos de lata dentro de pneu:', sum(v[0] for v in ruim.values())); [print('   ', k, v[0], 'pontos,', v[1], 'mm') for k, v in ruim.items()]
