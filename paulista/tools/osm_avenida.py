#!/usr/bin/env python3
"""Baixa do OpenStreetMap (Overpass, gratis, licenca ODbL) os contornos e pontos da Avenida Paulista inteira, do Paraiso a Consolacao, e grava data/osm_avenida.json.
Roda no GitHub Actions, porque daqui a rede e limitada. So guarda dado aberto: contorno, andares, altura, tipo; nomes de comercio NAO sao guardados (as marcas do jogo sao inventadas)."""
import json, os, sys, time, urllib.parse, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__)); ALVO = os.path.join(AQUI, '..', 'data', 'osm_avenida.json')
# faixa de 170 m para cada lado da linha da avenida, do Paraiso (-23.5712, -46.6440) a Consolacao (-23.5553, -46.6628), com folga nas pontas
LINHA = '-23.5735,-46.6413,-23.5712,-46.6440,-23.5614,-46.6559,-23.5553,-46.6628,-23.5535,-46.6655'
Q = f"""[out:json][timeout:170];
(way[building](around:170,{LINHA}); relation[building](around:170,{LINHA}););out body geom;
(way[highway](around:60,{LINHA}););out tags geom;
(node[highway~"^(traffic_signals|crossing|bus_stop|street_lamp)$"](around:45,{LINHA}); node[railway=subway_entrance](around:80,{LINHA}); node[natural=tree](around:45,{LINHA}); node[amenity~"^(bicycle_rental|fountain|bench|telephone)$"](around:45,{LINHA}); node[shop](around:60,{LINHA}); node[amenity~"^(bank|restaurant|cafe|fast_food|pharmacy|bar|cinema|theatre)$"](around:60,{LINHA}););out body;"""
for url in ('https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter', 'https://overpass.private.coffee/api/interpreter') * 2:
    try:
        r = urllib.request.Request(url, data=urllib.parse.urlencode({'data': Q}).encode(), headers={'User-Agent': 'paulista-jogo/1.0 (github.com/azndgaf/azndgaf.github.io)'})
        d = json.load(urllib.request.urlopen(r, timeout=200)); print('ok', url, len(d['elements'])); break
    except Exception as e:  # noqa: BLE001
        print('falhou', url, str(e)[:200]); time.sleep(20)
else:
    sys.exit(1)
PUBLICO = ('museum', 'theatre', 'cinema', 'station', 'hospital', 'public', 'government')
sai = {'fonte': 'OpenStreetMap contributors, ODbL 1.0, via Overpass', 'data': d.get('osm3s', {}).get('timestamp_osm_base'), 'predios': [], 'ruas': [], 'pontos': []}
g = lambda L: [[round(p['lat'], 7), round(p['lon'], 7)] for p in L if p]
for e in d['elements']:
    t = e.get('tags', {})
    if e['type'] in ('way', 'relation') and 'building' in t:
        geo = g(e['geometry']) if e['type'] == 'way' else max((g(m['geometry']) for m in e.get('members', []) if m.get('role') == 'outer' and m.get('geometry')), key=len, default=[])
        if len(geo) > 3:
            sai['predios'].append({'id': f"{e['type'][0]}{e['id']}", 'tipo': t.get('building'), 'andares': t.get('building:levels'), 'altura': t.get('height'), 'numero': t.get('addr:housenumber'), 'rua': t.get('addr:street'), 'publico': t.get('name') if (t.get('tourism') in PUBLICO or t.get('amenity') in PUBLICO or t.get('office') == 'government') else None, 'nome_edificio': t.get('name') if str(t.get('name', '')).startswith(('Edif', 'Conjunto', 'Condom', 'Museu', 'Resid', 'Banco Central')) else None, 'geo': geo})
    elif e['type'] == 'way' and 'highway' in t:
        sai['ruas'].append({'id': e['id'], 'tipo': t['highway'], 'nome': t.get('name'), 'faixas': t.get('lanes'), 'mao': t.get('oneway'), 'largura': t.get('width'), 'geo': g(e['geometry'])})
    elif e['type'] == 'node':
        k = next((f'{a}={t[a]}' for a in ('highway', 'railway', 'natural', 'amenity', 'shop') if a in t), None); sai['pontos'].append({'k': k, 'p': [round(e['lat'], 7), round(e['lon'], 7)], 'numero': t.get('addr:housenumber')})
json.dump(sai, open(ALVO, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print({k: len(v) for k, v in sai.items() if isinstance(v, list)}, os.path.getsize(ALVO))
