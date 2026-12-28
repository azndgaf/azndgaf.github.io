#!/usr/bin/env python3
"""Fila 3: conversas, telefone e pregao com as vozes que ja estao no jogo (nao depende de escolher ninguem). Tambem fecha o orcamento em ORCAMENTO.md.
A fila 4 (as 26 pessoas) usa as mesmas contas e so vira arquivo quando cada pessoa tiver voz escolhida em elenco.json (campo "escolhida")."""
import json, os, subprocess
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c: json.load(open(c, encoding='utf-8')); main = lambda f: json.loads(subprocess.check_output(['git', '-C', A, 'show', 'origin/main:' + f]))
VJ = {}
for t in main('paulista/tools/vozes_jeito.json'):
    if len(t['vozes']) == 1: j, s = t['arq'].split('_')[:2]; VJ[j, s] = t['vozes'][0]
D = main('paulista/data/falas_jeito.json')['jeitos']; K = le(P('conversas.json')); Q = []; prox = {}
for s in K['soltas']:      # a posicao continua a lista que o jogo ja tem
    L = D[s['jeito']]['falas'].get(s['sit'], []); ja = next((i for i, x in enumerate(L) if x.get('t') == s['t']), None); k = (s['jeito'], s['sit']); prox.setdefault(k, len(L)); s['k'] = ja if ja is not None else prox[k]; prox[k] += ja is None
    for sx in s['sexos']: Q.append({'arq': f"solta/{s['jeito']}_{sx}_{s['sit']}_{s['k']}.opus", 'vozes': [VJ[s['jeito'], sx]], 'linhas': [[0, s['t']]], 'ev': 'solta', 'sit': s['sit'], 'n': s['k'], 'jeito': s['jeito'], 'forca': 2 if s['sit'] == 'vende' else 1, 'quem': s['jeito']})
for c in K['conversas']:
    if c['fila'] != 3: continue
    v = [VJ[c['a'], c['sexos'][0]], VJ[c['b'], c['sexos'][1]]]; assert v[0] != v[1], c
    Q.append({'arq': f"conversa/{c['id']}.opus", 'vozes': v, 'linhas': [[i % 2, f] for i, f in enumerate(c['falas'])], 'ev': 'conversa', 'sit': c['onde'], 'n': 0, 'jeito': c['a'] + '+' + c['b'], 'forca': 1, 'quem': c['a'] + '+' + c['b']})
json.dump(K, open(P('conversas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); json.dump(Q, open(P('filas', '3-conversas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
let = lambda q: sum(len(x) for t in q for _, x in t['linhas']); l3 = let(Q); f2 = le(P('filas', '2-amostras.json')); l2 = let(f2)
G = le(P('falas-gente.json'))['jeitos']; todas = sum(len(x) for g in G.values() for l in g['falas'].values() for x in l); am = sum(let([t]) for t in f2 if t['ev'] == 'gente' and t['quem'].endswith('-a')); l4 = todas - am + sum(len(f) for c in K['conversas'] if c['fila'] == 4 for f in c['falas']); n4 = sum(len(l) for g in G.values() for l in g['falas'].values()) - 52 + sum(c['fila'] == 4 for c in K['conversas'])
SALDO, SOM, RES, T = 41255, 10000, 6200, .44; cr = lambda l: int(l * T + .999); sobra = SALDO - cr(l2) - cr(l3) - cr(l4) - SOM - RES; rep = 1200; l5 = int((sobra - rep) / T); m = lambda n: f'{n:,}'.replace(',', '.')
json.dump({'rodada': 9, 'modo': 'grava', 'fila': 'filas/3-conversas.json', 'confirmar': 'sim', 'teto': int(l3 * .5) + 100, 'reserva': SOM + RES, 'juntos': 3}, open(P('filas', 'PEDIDO-3.json'), 'w'), indent=1)
open(P('ORCAMENTO.md'), 'w', encoding='utf-8').write(f'''# Orçamento fechado do crédito
Saldo lido em 28/12 às 04h43: **{m(SALDO)}**. Acaba em **04/01/2027 às 16h40 de Brasília**. Conta feita pela taxa mais alta já medida (0,44 crédito por letra); a média das últimas rodadas foi 0,40, então deve sobrar um pouco. Nada aqui compra crédito nem muda o plano.

| Ordem | O quê | Arquivos | Letras | Créditos, no máximo | Disparar até |
|---|---|---|---|---|---|
| fila 2 | regravações, balcão, amostras das 49 vozes, teste de reação | {len(f2)} | {m(l2)} | {m(cr(l2))} | 28/12 |
| fila 3 | conversas, telefone e pregão, com as vozes de hoje | {len(Q)} | {m(l3)} | {m(cr(l3))} | 29/12 |
| fila 4 | as 26 pessoas novas e as conversas delas | {n4} | {m(l4)} | {m(cr(l4))} | 30/12 |
| Som | efeitos que o Som pedir | | | {m(SOM)} | lista até 2/1, gravar até 3/1 às 12h |
| fila 5 | grito, dor, susto, riso e tosse em todas as vozes; mais versões do que se ouve a cada minuto | | {m(l5)} | {m(cr(l5))} | 2/1 |
| consertos | regravar o que a conferência reprovar nas filas 2 a 5 | | | {m(rep)} | 3/1 |
| reserva | só para defeito, até 3/1 às 18h | | | {m(RES)} | ver abaixo |
| **Soma** | | | | **{m(cr(l2) + cr(l3) + cr(l4) + SOM + cr(l5) + rep + RES)}** | |

## Para nada vencer sem uso
- **2/1, 18h:** o Som ainda não pediu? O que ele não listou volta para mais gente na rua.
- **3/1, 18h:** a reserva deixa de ser reserva e vira a fila 6, que eu deixo escrita até 2/1, sobrando 500 créditos.
- **4/1, 15h:** o programa se recusa a gravar depois disso. Sobra 1h40 antes de o crédito acabar, para ninguém ficar com rodada pela metade.
- A escolha das 26 vozes depende da fila 2. Se ela atrasar, a fila 3 pode ir sozinha: não usa voz nova.
''')
print(len(Q), 'arquivos', l3, 'letras, teto', int(l3 * .5) + 100); print('fila 4:', n4, l4, cr(l4), '| sobra para fila 5', sobra - rep)
