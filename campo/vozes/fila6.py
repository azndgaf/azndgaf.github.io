#!/usr/bin/env python3
"""Fila 6: 40 conversas novas, mais tres falas de passagem por pessoa, e os consertos que a conferencia pediu."""
import json, os
import elenco_novo as N
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c: json.load(open(c, encoding='utf-8'))
E = le(P('elenco.json'))['vozes']; G = le(P('gravado.json')); M = le(P('medidas.json')); K = le(P('conversas.json')); J = le(P('falas-gente.json'))['jeitos']; pasta = {v['pasta']: v['id'] for v in E if v.get('pasta')}
VJ = {}; por = {q['arq']: q for q in le(P('filas', '3-conversas.json'))}
for q in por.values():
    if q['ev'] == 'solta': VJ[q['jeito'], q['arq'].split('_')[1]] = q['vozes'][0]
for c in K['conversas']:
    q = por.get(f"conversa/{c['id']}.opus")
    if q: VJ[c['a'], c['sexos'][0]], VJ[c['b'], c['sexos'][1]] = q['vozes']
vz = lambda j, s: pasta[f'{j}-{N.PESSOA[j]}'] if j in N.PESSOA else VJ[j, s]; Q = []
for c in K['conversas']:
    if c['fila'] == 6: Q.append({'arq': f"conversa/{c['id']}.opus", 'vozes': [vz(c['a'], c['sexos'][0]), vz(c['b'], c['sexos'][1])], 'linhas': [[i % 2, f] for i, f in enumerate(c['falas'])], 'ev': 'conversa', 'sit': c['onde'], 'n': 0, 'jeito': c['a'] + '+' + c['b'], 'forca': 1, 'quem': c['a'] + '+' + c['b']})
for p, g in J.items():
    for s, L in g['falas'].items():
        for n, t in enumerate(L):
            a = f"jeito/{p}/{p}_{g['sexo']}_{s}_{n}.opus"
            if a in G: assert G[a]['linhas'] == [[0, t]], a; continue
            Q.append({'arq': a, 'vozes': [vz(p, g['sexo'])], 'linhas': [[0, t]], 'ev': 'gente', 'sit': s, 'n': n, 'jeito': p, 'forca': 1, 'quem': p})
novos = len(Q)
for a, m in M.items():      # o que reprovou: outra tomada do mesmo texto
    if m.get('reprova') and a in G and not a.startswith(('reacao/', 'amostra/')): Q.append({'arq': a, **{k: v for k, v in G[a].items() if k in ('vozes', 'linhas', 'ev', 'sit', 'n', 'jeito', 'dono', 'forca', 'quem')}, 'toma': G[a].get('toma', 0) + 1})
# rodada da v71: a prioridade virou queda, batida, fogo e susto. Aqui ficam os consertos e as conversas que cabem em LIMITE letras; o resto espera em 6b-resto.json o saldo de verdade
LIMITE = 2000; Q.sort(key=lambda q: 0 if q.get('toma') else 1 if q['ev'] == 'conversa' else 2); C, R, n = [], [], 0
for q in Q:
    k = sum(len(x) for _, x in q['linhas']); (C if n + k <= LIMITE else R).append(q); n += k if n + k <= LIMITE else 0
Q = C; json.dump(R, open(P('filas', '6b-resto.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('para depois:', len(R), 'arquivos,', sum(len(x) for q in R for _, x in q['linhas']), 'letras')
assert len({q['arq'] for q in Q}) == len(Q); l = sum(len(x) for q in Q for _, x in q['linhas']); json.dump(Q, open(P('filas', '6-rua.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump({'rodada': 16, 'modo': 'grava', 'fila': 'filas/6-rua.json', 'confirmar': 'sim', 'teto': int(l * .5) + 100, "reserva": 500, 'juntos': 3}, open(P('filas', 'PEDIDO-6.json'), 'w'), indent=1); print(len(Q), 'arquivos,', novos, 'novos,', l, 'letras, ate', int(l * .46), 'creditos')
