#!/usr/bin/env python3
"""Grajau: segurancas, vizinhos e avisos do trem. Le textos/*.txt e escreve os .json no formato de comercios/. So texto: NAO cria PEDIDO."""
import collections, json, os, re
A = os.path.dirname(os.path.abspath(__file__)); le = lambda n: open(os.path.join(A, 'textos', n + '.txt'), encoding='utf-8').read().strip().splitlines(); vistos = set()
def grava(n, o): json.dump(o, open(os.path.join(A, n + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def novo(t):
    k = re.sub(r'[^\w ]', '', t.lower()).strip(); assert not re.search(r'\d', t), t; assert len(k.split()) < 4 or k not in vistos, t; vistos.add(k); return t
def pessoa(l): i, sx, idade, onde, quem = l[1:].split('|'); return i, {'id': i, 'sexo': sx, 'idade': int(idade), 'onde': onde, 'quem': quem, 'falas': []}
S = {}
for l in le('segurancas'):
    if l[0] == '@': i, p = pessoa(l); S[i] = p; continue
    h, q, tom, t = l.split('|'); assert h in ('manha', 'tarde', 'noite', 'madrugada', 'qualquer') and q in ('morador', 'visita', 'entrega', 'crianca', 'carro_de_fora', 'cachorro', 'barulho', 'chuva', 'sozinho'), l; p['falas'].append({'hora': h, 'passa': q, 'tom': tom, 'texto': novo(t)})
assert len(S) == 6 and all(len(p['falas']) == 20 for p in S.values()), {i: len(p['falas']) for i, p in S.items()}
V, C = {}, []
for l in le('vizinhos'):
    if l[0] == '@': i, p = pessoa(l); V[i] = p
    elif l[0] == '#':
        onde, h, a, b, r = l[1:].split('|'); C.append({'id': f'{onde}_{sum(c["onde"] == onde for c in C) + 1}', 'onde': onde, 'hora': 'qualquer' if h == 'chuva' else h, 'clima': 'chuva' if h == 'chuva' else 'qualquer', 'a': a, 'b': b, 'sexos': [V[a]['sexo'], V[b]['sexo']], 'falas': [novo(x) for x in r.split(' / ')]})
    else: p['falas'].append(novo(l))
assert len(V) == 20 and all(len(p['falas']) == 4 for p in V.values()), {i: len(p['falas']) for i, p in V.items()}; fala = collections.Counter(x for c in C for x in (c['a'], c['b'])); assert set(fala) == set(V), set(V) - set(fala)
T = []
for l in le('trem'): v, s, t = l.split('|'); T.append({'voz': v, 'sit': s, 'texto': novo(t)})
grava('segurancas', list(S.values())); grava('vizinhos', {'pessoas': list(V.values()), 'conversas': C}); grava('trem', T)
L = sum(len(f['texto']) for p in S.values() for f in p['falas']) + sum(len(f) for p in V.values() for f in p['falas']) + sum(len(f) for c in C for f in c['falas']) + sum(len(t['texto']) for t in T)
print('segurancas', sum(len(p['falas']) for p in S.values()), 'vizinhos', len(V), 'x 4, conversas', len(C), collections.Counter(c['onde'] for c in C), 'avisos', len(T), 'letras', L, 'custaria', round(L * .44))
