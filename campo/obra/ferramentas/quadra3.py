#!/usr/bin/env python3
"""Soma a terceira quadra (Antônio Carlos à Matias Aires) ao dados/augusta.json. Roda depois de casas.py e antes de vida.mjs; pode repetir.
Entrada: campo/cidade/dados/augusta-1-2-3.json (Cidade; frente, altura, ladeira, árvore, poste e largura: GeoSampa, CC BY-SA 4.0). Época, cor, térreo e loja: criação nossa."""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); le = lambda p: json.load(open(A + p)); D = le('/../dados/augusta.json'); C = le('/../../cidade/dados/augusta-1-2-3.json')
ATLAS = {'cafe-compasso': 'compasso', 'casa-nanquim': 'CASA NANQUIM', 'chaveiro-volta-e-meia': 'VOLTA E MEIA', 'academia-segunda-feira': 'ACADEMIA SEGUNDA-FEIRA'}      # nome da ficha -> nome no atlas; os outros são iguais
CAMPOS = ('id','numero','rua','lado','frente','fundo','altura_m','andares','uso','comercio_no_terreo','tipo','decada','material','cor','estado','terreo','terreo_lado','esquina')
D['sobre'] = C['sobre'].replace(' As duas primeiras são as da Obra, sem mudança.', ''); D['relevo'] = C['relevo']; D['fim'] = 'z=402'; D['vaos'] = C['vaos']
tem = {l['id'] for l in D['lotes']}; novos = [l for l in C['lotes'] if l['id'] not in tem or l['frente'][0][1] > 288]; D['lotes'] = [l for l in D['lotes'] if l['frente'][0][1] <= 288]
for l in novos:
    o = {k: l[k] for k in CAMPOS if l.get(k) is not None}; o['fonte'] = 'GeoSampa; acabamento nosso'; o['fundo'] = min(o['fundo'], 40); o['terreo'] = [dict({k: v for k, v in t.items() if k in ('tipo', 'larg', 'ramo', 'marca', 'aberta')}, **({'atlas': ATLAS.get(t['marca'], t['nome'])} if t.get('marca') else {'atlas': t['nome']} if t.get('nome') else {})) for t in o['terreo']]; D['lotes'].append(o)
# o vão do lado oeste é muro com portão no mapa oficial
D['lotes'].append(dict(id='mur-q3', rua='augusta', lado='oeste', tipo='murada', frente=[[553.9, 363.1], [554.04, 358.9]], fundo=5, altura_m=2.9, andares=0, estado=.65, cor='#a79c88', portao=[.18, 2.4], fonte='vão do mapa oficial; muro nosso'))
D['ruas'] = [next((c for c in C['ruas'] if c['id'] == r['id'] and r['id'] == 'augusta'), r) for r in D['ruas'] if r['id'] != 'matias-aires']; D['ruas'].append(next(c for c in C['ruas'] if c['id'] == 'matias-aires'))
meio = lambda f: [sum(p[i] for p in f['contorno']) / len(f['contorno']) for i in (0, 1)]; D['fundos'] = [f for f in D['fundos'] if f.get('de') not in ('quadra3', 'q3')] + [dict(altura_m=f['altura_m'], contorno=f['contorno'], de='q3') for f in C['fundos'] if meio(f)[1] > 288]
base = [m for m in D['mobilia'] if m.get('de') not in ('q3', 'vida') and not (m['tipo'] == 'tapume' and m['z'] > 290)]; chave = lambda m: (m['tipo'], m['x'], m['z']); ja = {chave(m) for m in base}
D['mobilia'] = base + [dict(m, de='q3') for m in C['mobilia'] if m['z'] > 288 and chave(m) not in ja and m.get('de') != 'vida']
json.dump(D, open(A + '/../dados/augusta.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(D['lotes']), 'lotes', len(D['fundos']), 'fundos', len(D['mobilia']), 'peças', os.path.getsize(A + '/../dados/augusta.json') // 1024, 'KB')
