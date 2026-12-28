#!/usr/bin/env python3
"""Junta em ouvir.json o que a pagina ouvir.html mostra: elenco, medidas e algumas falas de cada voz."""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c, d=None: json.load(open(c, encoding='utf-8')) if os.path.exists(c) else d
R, J, G, M = le(P('prova-respostas-medidas.json'), {}), le(P('prova-jeito-medidas.json'), {}), le(P('gravado.json'), {}), le(P('medidas.json'), {}); V = []
for v in le(P('elenco.json'))['vozes']:
    if not v['estado'].startswith('aprovada'): continue
    fs = [{'u': 'https://azndgaf.github.io/paulista/assets/voz/' + d + a, 't': m['pedido'], 'g': m['g']} for d, L in (('jeito/', J), ('respostas/', R)) for a, m in L.items() if m['voz'] == v['id'] and not m['reprova'] and 14 < len(m['pedido']) < 95]
    ns = [{'u': a, 't': ' '.join(x for _, x in t['linhas']), 'g': t.get('g', 1), 'nova': 1} for a, t in G.items() if t['vozes'] == [v['id']] and not M.get(a, {}).get('reprova')]
    V.append({'n': v['nome'].split(' - ')[0].strip(), 's': v['sexo'], 'i': {'idoso': 'idosa', 'adulto': 'adulta'}.get(v['idade'], v['idade']) if v['sexo'] == 'f' else v['idade'], 'r': (v['sotaque'][:-1] + 'a' if v['sexo'] == 'f' and v['sotaque'].endswith('o') else v['sotaque']) if 'sem região' not in v['sotaque'] else '', 'x': v['medidas']['altura_hz'], 'y': v['medidas']['brilho_hz'], 'f': ns[:30] + fs[::max(1, len(fs) // 12)][:12]})
json.dump({'vozes': V, 'novas': len(G)}, open(P('ouvir.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(len(V), 'vozes', [len(v['f']) for v in V])
