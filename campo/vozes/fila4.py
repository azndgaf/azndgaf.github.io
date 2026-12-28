#!/usr/bin/env python3
"""Fila 4: o ciclo jogavel (policia, vitima, central, desmanche, padaria). Fila 5: as 26 pessoas e as conversas delas. Rode elenco_novo.py antes.
A amostra da voz escolhida vira a gravacao final daquela fala, sem gastar de novo."""
import json, os, shutil
import ciclo_falas as C, elenco_novo as N
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c: json.load(open(c, encoding='utf-8'))
E = le(P('elenco.json'))['vozes']; G = le(P('gravado.json')); M = le(P('medidas.json')); K = le(P('conversas.json')); J = le(P('falas-gente.json'))['jeitos']
pasta = {v['pasta']: v for v in E if v.get('pasta')}; casa = {v['nome'].split(' ')[0]: v for v in E if v['estado'] == 'aprovada pelo Victor' and not v['nome'].startswith('Roberta')}
quem = lambda x: pasta.get(x) or casa[x]; slug = lambda x: x.lower()
FEM = [('[irritado]', '[irritada]'), ('eu saio sozinho', 'eu saio sozinha'), ('Obrigado', 'Obrigada'), ('obrigado', 'obrigada')]
Q = []


def poe(papel, x, F, k=None, i=0, nota=None):
    """k: quantas falas de cada situacao esta voz grava, a partir da posicao i, para as vozes nao repetirem a mesma lista"""
    v = quem(x); sx = v['sexo']
    for sit, L in F.items():
        ns = range(len(L)) if k is None or k >= len(L) else sorted({(i * 2 + j * 3) % len(L) for j in range(k)})
        for n in ns:
            t = L[n]
            if sx == 'f':
                for a, b in FEM: t = t.replace(a, b)
            Q.append({'arq': f'ciclo/{slug(x)}/{nota or papel}_{sx}_{sit}_{n}.opus', 'vozes': [v['id']], 'linhas': [[0, t]], 'ev': papel, 'sit': sit, 'n': n, **({'dono': nota.split('-')[1]} if nota else {}), 'forca': 3 if '[gritando]' in t else 2 if '[' in t else 1, 'quem': slug(x)})


base = le(P('..', 'sistemas', 'falas-policia.json'))['falas']['policial']; grita = ('parado', 'larga_a_arma', 'perdeu')
B = {s: [('[gritando] ' if s in grita and 'Não corre' not in t else '') + t for t in base[s]] for s in ('parado', 'sai_do_carro', 'larga_a_arma', 'revista', 'liberado', 'preso', 'perdeu')}; B['sai_do_carro'][1] = 'A mão pra fora da janela! Agora!'
for x in N.PAPEL['policial']: poe('policial', x, {**B, **C.POLICIAL})
for i, x in enumerate(('Will', 'Fabio', 'Rafaella')): poe('policial', x, {s: C.POLICIAL[s] for s in ('avistado', 'perseguindo', 'prende', 'rendeu')})
for x in N.PAPEL['central']: poe('central', x, C.CENTRAL)
for i, x in enumerate(N.PAPEL['vitima']): poe('vitima_carro', x, C.VITIMA, 2, i)
for i, x in enumerate(N.PAPEL['testemunha']): poe('testemunha', x, C.TESTEMUNHA, 3, i)
for d, x in N.PAPEL['desmanche'].items(): poe('desmanche', x, C.DESMANCHE[d], nota='desmanche-' + d)
for i, x in enumerate(N.PAPEL['fregues']): poe('fregues', x, C.FREGUES, 5, i)
for papel, F in (('padeiro', C.PADEIRO), ('delegado', C.DELEGADO), ('hospital', C.HOSPITAL)):
    for x in N.PAPEL[papel]: poe(papel, x, F)
ciclo, Q = Q, []
for p, l in N.PESSOA.items():
    v = pasta[f'{p}-{l}']; g = J[p]
    for s, L in g['falas'].items():
        for n, t in enumerate(L):
            a = f"jeito/{p}/{p}_{g['sexo']}_{s}_{n}.opus"; am = f"amostra/{p}-{l}/{p}_{g['sexo']}_{s}_{n}.opus"
            if am in G and G[am]['linhas'] == [[0, t]]:
                os.makedirs(P('jeito', p), exist_ok=True); shutil.copy(P(am), P(a)); G[a] = {**G[am], 'ev': 'gente', 'quem': p}; M[a] = M[am]; continue
            Q.append({'arq': a, 'vozes': [v['id']], 'linhas': [[0, t]], 'ev': 'gente', 'sit': s, 'n': n, 'jeito': p, 'forca': 3 if t.startswith('[gritando]') else 2 if t.startswith('[') else 1, 'quem': p})
VJ = {(q['jeito'], q['arq'].split('_')[1]): q['vozes'][0] for q in le(P('filas', '3-conversas.json')) if q['ev'] == 'solta'}
VJ.update({(c['a'], c['sexos'][0]): q['vozes'][0] for q in le(P('filas', '3-conversas.json')) if q['ev'] == 'conversa' for c in K['conversas'] if q['arq'] == f"conversa/{c['id']}.opus"}); VJ.update({(c['b'], c['sexos'][1]): q['vozes'][1] for q in le(P('filas', '3-conversas.json')) if q['ev'] == 'conversa' for c in K['conversas'] if q['arq'] == f"conversa/{c['id']}.opus"})
vz = lambda j, s: pasta[f'{j}-{N.PESSOA[j]}']['id'] if j in N.PESSOA else VJ[j, s]
for c in K['conversas']:
    if c['fila'] == 4: Q.append({'arq': f"conversa/{c['id']}.opus", 'vozes': [vz(c['a'], c['sexos'][0]), vz(c['b'], c['sexos'][1])], 'linhas': [[i % 2, f] for i, f in enumerate(c['falas'])], 'ev': 'conversa', 'sit': c['onde'], 'n': 0, 'jeito': c['a'] + '+' + c['b'], 'forca': 1, 'quem': c['a'] + '+' + c['b']})
let = lambda q: sum(len(x) for t in q for _, x in t['linhas']); SALDO, SOM, RES, T = 31453, 6940, 6200, .46
for n, nome, q in ((4, '4-ciclo', ciclo), (5, '5-pessoas', Q)):
    assert len({t['arq'] for t in q}) == len(q); json.dump(q, open(P('filas', nome + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump({'rodada': n + 7, 'modo': 'grava', 'fila': f'filas/{nome}.json', 'confirmar': 'sim', 'teto': int(let(q) * .5) + 100, 'reserva': SOM + RES, 'juntos': 3}, open(P('filas', f'PEDIDO-{n}.json'), 'w'), indent=1); print(nome, len(q), 'arquivos', let(q), 'letras', round(let(q) * T), 'creditos')
json.dump(G, open(P('gravado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(P('medidas.json'), 'w', encoding='utf-8').write('{\n' + ',\n'.join(json.dumps(k) + ':' + json.dumps(v, ensure_ascii=False) for k, v in sorted(M.items())) + '\n}\n')
print('sobra depois de tudo, com Som e reserva separados:', round(SALDO - SOM - RES - (let(ciclo) + let(Q)) * T))
import collections; print(collections.Counter(t['ev'] for t in ciclo), {e: let([t for t in ciclo if t['ev'] == e]) for e in {t['ev'] for t in ciclo}})
