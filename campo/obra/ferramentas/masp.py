#!/usr/bin/env python3
"""Trecho-vitrine da Paulista (nº 1480 a 1640, os dois lados, e os prédios que aparecem na primeira imagem do jogo). Escreve dados/masp.json.
Contorno e altura: © colaboradores do OpenStreetMap, ODbL (paulista/data/osm_avenida.json, da main). Acabamento: criação nossa. Medidas do MASP: as que o jogo já usa (shared.js e city.js).
Uso: python3 masp.py CAMINHO/paulista"""
import json, math, sys, os
A = os.path.dirname(os.path.abspath(__file__)); J = sys.argv[1]; O = json.load(open(J+'/data/osm_avenida.json'))
o0 = (-23.56167, -46.65614); R = math.radians(312); my = 110850; mx = 111320*math.cos(math.radians(23.56))
def f(p): n = (p[0]-o0[0])*my; e = (p[1]-o0[1])*mx; return n*math.cos(R)+e*math.sin(R), n*math.sin(R)-e*math.cos(R)
m = [f(p) for p in next(p for p in O['predios'] if p['nome_edificio'] == 'Museu de Arte de São Paulo' and p['altura'] == '24.75')['geo']]
cx = (min(a for a,b in m)+max(a for a,b in m))/2; cz = (min(b for a,b in m)+max(b for a,b in m))/2; s = 1 if cz > 0 else -1
X0, X1 = -112, 200
D = dict(formato='obra-1', sobre='Avenida Paulista em volta do MASP. Eixos do jogo: x rumo à Consolação, z rumo à Bela Vista (lado par), y para cima, metros.', licenca='Contornos e alturas: © colaboradores do OpenStreetMap, ODbL. Acabamento: nosso.', plano=True, corte=dict(x=[X0, X1], z=[-60, 62]),
  ruas=[dict(id='paulista', nome='Avenida Paulista', tipo='avenida', piso='asfalto', faixas=8, mao='dupla', eixo=[[X0,0,0],[X1,0,0]], meia=[[13.8,13.8]]*2, piso_calcada='grafite', calcada=[[10.2,10.2]]*2),
    dict(id='casa-branca', piso_calcada='grafite', nome='Travessa ao lado do museu', faixas=3, mao='unica', eixo=[[-52.5,-60,0],[-52.5,62,0]], meia=[[6.5,6.5]]*2, calcada=[[3,3]]*2),
    dict(id='otavio', piso_calcada='grafite', nome='Travessa do lado par', faixas=2, mao='unica', fecha=True, eixo=[[45,0,0],[45,62,0]], meia=[[6,6]]*2, calcada=[[2.4,2.4]]*2),
    dict(id='peixoto', piso_calcada='grafite', nome='Travessa do 1700', faixas=3, mao='unica', eixo=[[127,-60,0],[127,62,0]], meia=[[6.5,6.5]]*2, calcada=[[3,3]]*2)], lotes=[], fundos=[], mobilia=[], marcos=[])
loja = lambda w, ramo, **k: dict(tipo='loja', larg=w, ramo=ramo, **k); porta = lambda w=1.8, **k: dict(tipo='portaria', larg=w, **k); sala = lambda w: dict(tipo='sala', larg=w); gar = lambda w=3.4: dict(tipo='garagem', larg=w)
def lote(id, num, lado, x0, x1, z, fundo, h, n, **k): D['lotes'].append(dict(id=id, numero=num, rua='paulista', lado='par' if lado > 0 else 'impar', frente=[[x1,z],[x0,z]] if lado > 0 else [[x0,-z],[x1,-z]], fundo=fundo, altura_m=h, andares=n, comercio_no_terreo=k.pop('com', True), **k))
P, I = 1, -1
lote('m1636', 1636, P, 53, 71, 25, 58, 66, 17, tipo='vidro', solto=True, decada=2008, material='vidro', cor='#4f6f92', estado=.08, terreo=[sala(5), porta(5), sala(4)])
lote('m1682', 1682, P, 100, 118, 27, 40, 66.65, 18, tipo='comercial', solto=True, decada=1978, material='concreto', cor='#d9d5c9', estado=.3, terreo=[sala(4.4), porta(4.6), gar(3.4)])
lote('m1728', 1728, P, 138, 161, 30, 20, 66.5, 18, tipo='vidro', solto=True, decada=2003, material='vidro', cor='#4f8f8c', estado=.08, terreo=[loja(7,'cafe'), porta(5), loja(7,'livraria')])
lote('m1754', 1754, P, 169, 191, 25, 30, 77.8, 22, tipo='anos60', solto=True, decada=1966, material='pastilha', cor='#d6cfc0', estado=.35, terreo=[loja(6,'papelaria'), porta(4), loja(7,'roupa')])
lote('m1510', 1510, P, -75, -61, 26, 30, 70, 14, tipo='museu', solto=True, decada=2023, material='vidro', cor='#3b3d40', estado=.05, terreo=[sala(4), porta(5)], com=False)
lote('m1490', 1490, P, -95, -78, 25, 23, 40.75, 12, tipo='comercial', solto=True, decada=1972, material='granilite', cor='#c8bfae', estado=.35, terreo=[loja(5.6,'cafe'), porta(2.6), loja(5.6,'papelaria')])
lote('m1499', 1499, I, -88, -60, 25, 40, 14.7, 4, tipo='comercial', decada=1998, material='granilite', cor='#b8b0a2', estado=.2, terreo=[loja(5.4,'livraria'), loja(5.4,'cafe'), porta(3.4), loja(5.4,'lanchonete', aberta=True), loja(4.4,'papelaria')])
lote('m1471', 1471, I, -107, -93, 34, 16, 58.8, 18, tipo='anos60', solto=True, decada=1964, material='pastilha', cor='#c9b79a', estado=.4, terreo=[porta(3), sala(6)], com=False)
lote('m1745', 1745, I, 138, 184, 26, 36, 84.9, 26, tipo='anos60', solto=True, decada=1956, material='pastilha', cor='#cfc8b8', estado=.4, terreo=[loja(6,'cafe'), sala(5), porta(5), sala(5), loja(6,'livraria')])
D['lotes'] += [dict(id='masp', numero=1578, rua='paulista', tipo='praca', frente=[[39.0,24],[-41,24]], fundo=30, altura_m=26, andares=2, estado=.4, piso='granito', cor='#888888', terreo=[]),
  dict(id='trianon', numero=1700, rua='paulista', tipo='praca', frente=[[-45,-24.6],[118,-24.6]], fundo=36, altura_m=1, andares=1, estado=.4, piso='concreto', cor='#888888', terreo=[])]
for l in D['lotes']: l['piso'] = 'grafite'
D['marcos'] = [dict(tipo='masp', x=0, z=32, r=40, h=26), dict(tipo='vao', x=0, z=37, r=42, h=1), dict(tipo='esqueleto', x=88.5, z=41, r=20, h=36, x0=81, x1=96, z0=23, z1=61), dict(tipo='trianon', x=36, z=-24.6, r=60, h=5, x0=-45, x1=118)]
for a, b in [(X0, -66), (-39, 113.5), (140.5, X1)]: D['marcos'].append(dict(tipo='canteiro', x=(a+b)/2, z=0, r=(b-a)/2, h=.2, x0=a, x1=b))
for x, w, p in ((-51.8, 21, 6.5), (45, 16.8, 6), (127, 19, 6.5)): D['marcos'].append(dict(tipo='fim_rua', x=x, z=60.6, r=10, h=2, larg=w, pista=p))      # as travessas acabam em cima do vale: mureta, para ninguém ver rua cortada
D['marcos'].append(dict(tipo='horizonte', x=0, z=130, r=600, h=120))
for z, L in ((19.6, [(X0, -60), (-45, 38), (52, 118), (136, X1)]), (-19.6, [(X0, -60), (-45, 118), (136, X1)])):
    for a, b in L: D['marcos'].append(dict(tipo='tatil', x=(a+b)/2, z=z, r=(b-a)/2, h=.2, x0=a, x1=b))
# fundos: tudo que o mapa tem em volta e que não virou lote
ocup = [(min(l['frente'][0][0], l['frente'][1][0]), max(l['frente'][0][0], l['frente'][1][0]), *sorted((l['frente'][0][1], l['frente'][0][1]+(l['fundo'] if l['lado' ] == 'par' else -l['fundo'])))) for l in D['lotes'] if 'lado' in l] + [(-41,39,14,56),(79,98,20,68),(-45,118,-62,-24)]
for p in O['predios']:
    q = [f(a) for a in p['geo']]; q = [(round(x-cx-1.2, 2), round(z*s-cz*s+32-5.9, 2)) for x, z in q]; q = q[:-1] if q[0] == q[-1] else q
    a, b, c, d = min(x for x,z in q), max(x for x,z in q), min(z for x,z in q), max(z for x,z in q)
    try: h = float(p['altura'])
    except (TypeError, ValueError): h = float(p['andares'] or 0)*3.2
    if h < 7 or b < -190 or a > 260 or d < -190 or c > 230 or len(q) > 40: continue
    ax, az = (a+b)/2, (c+d)/2
    if any(x0-1 < ax < x1+1 and z0-1 < az < z1+1 for x0, x1, z0, z1 in ocup) or abs(az) < 26: continue
    if any(min(b, x1)-max(a, x0) > 1 and min(d, z1)-max(c, z0) > 1 for x0, x1, z0, z1 in ocup): continue
    D['fundos'].append(dict(altura_m=round(h, 1), contorno=[list(v) for v in q], **(dict(fundura=-34) if az > 50 else {})))
# rua: poste, árvore, lixeira, banca, placa. Posições das bancas e do ponto: OpenStreetMap; o resto é criação, no passo de 32 m que o jogo já usa
M = D['mobilia']; mm = lambda t, x, z, g=0, **k: M.append(dict(tipo=t, x=x, z=z, giro=g, **k))
for x in range(-96, 200, 32):
    for sd in (1, -1):
        if min(abs(x-c) for c in (-52.5, 127)) > 9 and not (sd > 0 and abs(x-45) < 8): mm('poste', x, sd*14.5, 180 if sd < 0 else 0, so_luz=True, alto=1.38)
for x in (56, 63, 70, 101, 109, 117, 139, 147, 155, 170, 178, 186, -64, -73, -86, -95): mm('arvore', x, 15.4, porte=[.5,.8,.62][x % 3])
for x in (-62, -71, -80, -90, -36, 30, 52, 66, 80, 95, 110): mm('arvore', x, -15.4, porte=[.55,.75,.9][x % 3])
for i, x in enumerate(range(-40, 116, 9)): mm('arvore', x+2*math.sin(x), -31-(i*7) % 11, porte=[1.15,.95,1.3][i % 3])
for i in range(30):
    x = -42+158*((i*.618) % 1); z = -41-17*((i*.377) % 1)
    if abs(x) > 5: mm('arvore', round(x, 1), round(z, 1), porte=[1.7,2.1,1.5,1.9][i % 4])
# o fundo da mata também é nosso: a do jogo tinha um miolo de bolas verdes lisas. Grade torta de uns 11 m, copa de 14 a 18 m
for i in range(15):
    for j in range(5):
        x = -39 + i*11 + 3.5*math.sin(i*2.3+j*1.7); z = -65 - j*10.5 + 3*math.sin(i*1.1+j*3.1)
        if abs(x) > 4: mm('arvore', round(x, 1), round(z, 1), porte=[1.9,2.4,2.1,1.7,2.3][(i*2+j) % 5])
mm('banca', 61, 16.7, 180); mm('banca', -78, 16.7, 180); mm('banca', -30, -16.7, 0); mm('banca', 102, -16.7, 0); mm('ponto', 38.5, -15.0, 0)
for x, sd in ((-40, 1), (-12, 1), (20, 1), (74, 1), (-63, -1), (4, -1), (48, -1), (90, -1)): mm('lixeira', x, sd*14.4, 180 if sd < 0 else 0)
for x, sd in ((-44.4, 1), (-60.6, -1)): mm('semaforo_ped', x, sd*14.4, 0 if sd < 0 else 180)
# travessa do museu fechada para carro desde nov/2024 (Prefeitura, pelo Urbanista): balizador e jardineira na boca do lado par
D['marcos'].append(dict(tipo='boca_fechada', x=-52.5, z=16, r=8, h=1.2))
mm('hidrante', 27, 15); mm('hidrante', -84, -15); mm('caixa_eletrica', 52, 22.8, 180); mm('caixa_eletrica', -42, -22.6); mm('orelhao', 72.5, 17.5, 180); mm('placa', -34, -14.4, 0, qual='velocidade_40'); mm('placa', 14, 14.4, 180, qual='proibido_estacionar')
mm('relogio', -26, -14.9, 90); mm('relogio', 92, 14.9, 90); mm('paraciclo', 6, 22.4, 0, n=5); mm('bicicleta', 5.15, 22.46, 90); mm('bicicleta', 6.95, 22.36, -92); mm('cacamba', 87, 15.1, 0)
for x, z in ((83.4, 15.0), (90.7, 14.9), (90.4, 16.4)): mm('cone', x, z)
# inventário da calçada, do Urbanista: tampa, poço, corte, papel, bicicleta e venda de rua de dia útil. Chiclete vai no material, na mesma densidade
def miudeza(n, x, z):
    Q = json.load(open(A+f'/../../cidade/dados/miudeza-{n}.json')); L = []
    for c in Q['coisas']:
        t = c['tipo']
        if t in ('tampa_ret', 'tampa_redonda', 'corte'): L.append([dict(tampa_ret='ret', tampa_redonda='red', corte='corte')[t], c['x'], c['z'], c['giro'], *c['tam']])
        elif t == 'papel': i, h = dict(guardanapo=(6, .14), copo=(11, .13), folheto=(7, .2)).get(c['que'], (8, .24)); L.append(['papel', c['x'], c['z'], 0, i, h])
        elif t == 'bicicleta' and 'M' in globals(): M.append(dict(tipo='bicicleta', x=c['x'], z=c['z'], giro=c['giro']))
        elif t == 'camelo' and 'util' in c['dias'] and c['vende'][:4] in ('guar', 'mesa', 'pano'): M.append(dict(tipo='camelo', x=c['x'], z=c['z'], giro=c['giro'], vende=dict(guar='agua', mesa='mesa', pano='livro')[c['vende'][:4]]))
    # a contagem do Urbanista vem de foto de esquina; a Direção pediu espalhar. Fica uma tampa, ou um par em fila, a cada 6 m de calçada
    F = []
    for c in L:
        if c[0] in ('ret', 'red'):
            v = [k for k in F if k[0] in ('ret', 'red') and k[2]*c[2] > 0 and abs(k[1]-c[1]) < 6]
            if v and not (len(v) == 1 and c[0] == v[0][0] == 'ret' and abs(v[0][2]-c[2]) < .3 and abs(v[0][1]-c[1]) < 1.6): continue
        F.append(c)
    L = F
    return dict(x=x, z=z, fonte=f'campo/cidade/dados/miudeza-{n}.json', coisas=L)
D['miudeza'] = miudeza('masp', [X0, 75], [-24, 24])
# ficha de fachada do Urbanista (campo/cidade/dados/masp-predios.json): cor, andares, coluna de janela, o que há no topo; a tabela de janelas vai em dados/masp-janelas.png
import shutil
PR = json.load(open(A+'/../../cidade/dados/masp-predios.json'))['predios']; shutil.copy(A+'/../../cidade/dados/masp-predios.png', A+'/../dados/masp-janelas.png'); D['janelas'] = 'dados/masp-janelas.png'
def ficha(p):
    c = p['cor']; return dict(tipo=p['tipo'], cor=[int(c[i:i+2], 16) for i in (1, 3, 5)], faixa=dict(zip(('mais clara', 'mais escura'), (1, -1))).get(p.get('cor_faixa'), 0), andares=p['andares'], piso=p['piso_a_piso'], terreo=p['terreo'], plat=p['platibanda'], estado=p['estado'], y=p['png']['y'], topo=[{k: t[k] for k in ('t', 'em', 'sobre', 'tam', 'alt') if k in t} for t in p['topo'] if 'em' in t], faces=[dict(lado=f['lado'], func=f['func'], col=f['col'], x=f['png_x']) for f in p['faces']])
for p in PR:
    if p['lista'] == 'fundos': D['fundos'][p['i']]['ficha'] = ficha(p)
    elif p['lista'] == 'novo': D['fundos'].append(dict(nome=p['id'], altura_m=p['altura_obra'], base_y=p['base_y'], contorno=[[-81.2, -26.4], [-65.2, -26.4], [-65.2, -74.2], [-81.2, -74.2]], ficha=ficha(p)))
json.dump(D, open(A+'/../dados/masp.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(D['lotes']), 'lotes', len(D['fundos']), 'fundos', len(M), 'peças', len(D['marcos']), 'marcos')
