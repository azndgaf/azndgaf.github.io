#!/usr/bin/env python3
"""Põe `ficha` (cor, andar, coluna de janela, topo) nos prédios de trás de ../dados/paulista-pamplona.json, no formato que obra/js/predio.js lê.
Não gasta textura: a tabela de janelas é a mesma de obra/dados/masp-janelas.png; cada face aponta para um pedaço dela, de um prédio do mesmo tipo.
Rode depois de paulista_pamplona.py. Fachada: criação nossa, na regra do FACHADAS.md."""
import json, math, random, numpy as np
exec(open('masp_predios.py').read().split('\nP = []\n')[0])          # TIPO, colunas(), ficha(), area(): os mesmos do trecho do museu
M = json.load(open('../dados/masp-predios.json'))['predios']; J = '../dados/paulista-pamplona.json'; D = json.load(open(J)); POS = []; uso = {}; ruim = []
TETO = {}
for p in M: TETO[p['tipo']] = max(TETO.get(p['tipo'], 0), p['andares'])
def tipo_de(c, H):
    x, z = np.mean(c, 0); A = area(c)
    if H < 15: return 'baixo'
    longe = z > 62 or z < -78; k, w = (['res60', 'res70', 'res80', 'res00', 'quitinete', 'hotel', 'esc60'], [24, 20, 16, 16, 9, 8, 7]) if longe else (['esc60', 'esc80', 'esc00', 'res60', 'hotel'], [28, 34, 22, 10, 6])
    if A > 900: k, w = ['esc80', 'esc00', 'esc60', 'res70'], [35, 30, 25, 10]
    viz = {t for a, b, t in POS if math.hypot(a-x, b-z) < 45}; w = [b*(.12 if a in viz else 1)*((H-TIPO[a]['terreo']-1.1)/TIPO[a]['pp'][0] < TETO.get(a, 0)+.4) for a, b in zip(k, w)]          # só tipo que tenha andar que chegue na tabela
    return R.choices(k, w)[0] if sum(w) else max(TETO, key=lambda a: TETO[a]*TIPO[a]['pp'][1])
for i, q in enumerate(D['fundos']):
    if q['altura_m'] < 7.5: continue          # mais baixo que térreo + 1 andar: pé-direito negativo travaria a Obra
    c, H, R = q['contorno'], q['altura_m'], random.Random(f'pamplona-{i}'); t = q.get('tipo') or tipo_de(c, H); POS.append((*np.mean(c, 0), t))
    f = ficha({}, c, H, R, t, dict(decada=q['decada']) if q.get('decada') else None)
    if f['piso_a_piso'] < 2.7: f['andares'] = max(1, int((H-f['platibanda']-3.2)/2.8)); f['piso_a_piso'] = 2.8; f['terreo'] = round(H-f['platibanda']-2.8*f['andares'], 2)
    n = f['andares']
    doa = [p for p in M if p['tipo'] == t and p['andares'] >= n] or [p for p in M if p['tipo'][:3] == t[:3] and p['andares'] >= n]
    if not doa: b = max((p for p in M if p['tipo'] == t), key=lambda p: p['andares']); f['piso_a_piso'] = round((H-f['terreo']-f['platibanda'])/b['andares'], 2); f['andares'] = n = b['andares']; doa = [b]; ruim.append((i, t, H, f['piso_a_piso']))
    doa.sort(key=lambda p: uso.get(p['png']['y'], 0)); p = R.choice(doa[:3]); uso[p['png']['y']] = uso.get(p['png']['y'], 0)+1; y = p['png']['y']+(R.randint(0, p['andares']-n) if p['andares'] > n else 0); faces = []
    for a in f['faces']:
        if set(a['func']) == {'E'}: continue          # parede cega: sem face, a Obra pinta lisa
        k0 = len(a['func']); ch = []
        for k in range(k0, 0, -1):          # o maior pedaço de janelas do doador que caiba com coluna de tamanho de gente
            for g in p['faces']:
                for s in range(len(g['func'])-k+1):
                    v, l = g['col'][s:s+k], g['func'][s:s+k]; e = a['larg']/sum(v)
                    if set(l) != {'E'} and all(.6 < w*e and (w*e < 5 or o == 'E') for w, o in zip(v, l)): ch.append((g, s))
            if ch: break
        if not ch: continue
        g, s = R.choice(ch); fn, col = g['func'][s:s+k], g['col'][s:s+k]; e = a['larg']/sum(col); faces.append(dict(lado=a['lado'], func=fn, col=[round(v*e, 2) for v in col], x=g['png_x']+s))
    h = f['cor']; q.pop('cor', None); q['uso'] = f['uso']; q['tipo'] = t
    q['ficha'] = dict(tipo=t, cor=[int(h[j:j+2], 16) for j in (1, 3, 5)], faixa={'mais clara': 1, 'mais escura': -1}.get(f['cor_faixa'], 0), andares=n, piso=f['piso_a_piso'], terreo=f['terreo'], plat=f['platibanda'], estado=f['estado'], y=y, topo=[{k: v for k, v in o.items() if k in ('t', 'em', 'sobre', 'tam', 'alt')} for o in f['topo'] if 'em' in o], faces=faces)
D['janelas'] = 'dados/masp-janelas.png'; D['janelas_nota'] = 'a mesma imagem do masp.json: as duas obras dividem a textura'
json.dump(D, open(J, 'w'), ensure_ascii=False, separators=(',', ':'))
E_ = [abs(sum(a['col'])-math.dist(q['contorno'][a['lado']], q['contorno'][(a['lado']+1) % len(q['contorno'])])) for q in D['fundos'] if 'ficha' in q for a in q['ficha']['faces']]
from collections import Counter; print(Counter(q.get('tipo') for q in D['fundos']), 'andar esticado', ruim, 'maior erro de largura', round(max(E_), 2), 'coluna', min(min(a['col']) for q in D['fundos'] if 'ficha' in q for a in q['ficha']['faces']), max(max(a['col']) for q in D['fundos'] if 'ficha' in q for a in q['ficha']['faces'] if set(a['func']) != {'E'}), 'linha até', max(q['ficha']['y']+q['ficha']['andares'] for q in D['fundos'] if 'ficha' in q), 'pé-direito mínimo', min(q['ficha']['piso'] for q in D['fundos'] if 'ficha' in q))
