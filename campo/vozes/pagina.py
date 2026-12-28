#!/usr/bin/env python3
"""Junta em ouvir.json o que a pagina ouvir.html mostra: elenco, medidas e algumas falas de cada voz."""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c, d=None: json.load(open(c, encoding='utf-8')) if os.path.exists(c) else d
R, J, G, M = le(P('prova-respostas-medidas.json'), {}), le(P('prova-jeito-medidas.json'), {}), le(P('gravado.json'), {}), le(P('medidas.json'), {}); V = []; GE = le(P('falas-gente.json'))['jeitos']
PAPEL = {'policial': 'policial', 'vitima': 'motorista na rua', 'testemunha': 'testemunha', 'central': 'rádio da polícia', 'desmanche': 'desmanche', 'fregues': 'freguês da padaria', 'delegado': 'delegado'}
IDADE = {'idoso': 'idosa', 'adulto': 'adulta'}


def rotulo(v):
    if v.get('uso') == 'pessoa': return GE[v['serve']]['nome'].split(', ', 1)[1]
    if v.get('uso') == 'papel': return PAPEL[v['serve']].replace('freguês', 'freguesa' if v['sexo'] == 'f' else 'freguês')
    return IDADE.get(v['idade'], v['idade']) if v['sexo'] == 'f' else v['idade']


for v in le(P('elenco.json'))['vozes']:
    if not v['estado'].startswith('aprovada'): continue
    fs = [{'u': 'https://azndgaf.github.io/paulista/assets/voz/' + d + a, 't': m['pedido'], 'g': m['g']} for d, L in (('jeito/', J), ('respostas/', R)) for a, m in L.items() if m['voz'] == v['id'] and not m['reprova'] and 14 < len(m['pedido']) < 95]
    ns = [{'u': a, 't': ' '.join(x for _, x in t['linhas']), 'g': t.get('g', 1), 'nova': 1} for a, t in G.items() if t['vozes'] == [v['id']] and not a.startswith(('jeito/', 'reacao/')) and not M.get(a, {}).get('reprova')]
    V.append({'n': GE[v['serve']]['nome'].split(',')[0] if v.get('uso') == 'pessoa' else v['nome'].split(' - ')[0].replace('- BR', '').strip(), 's': v['sexo'], 'i': rotulo(v), 'x': v['medidas']['altura_hz'], 'y': v['medidas']['brilho_hz'], 'f': ns[:30] + fs[::max(1, len(fs) // 12)][:12]})
json.dump({'vozes': V, 'novas': len(G)}, open(P('ouvir.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(len(V), 'vozes', [len(v['f']) for v in V])
