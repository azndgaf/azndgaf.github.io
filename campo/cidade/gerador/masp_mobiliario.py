#!/usr/bin/env python3
"""Mobiliário do trecho-vitrine (Paulista 1480 a 1640), nos eixos do masp.json. Escreve ../dados/masp-mobiliario.json.
Cadastro: GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0). Banca, faixa, portão, estátua, base: © colaboradores do OpenStreetMap (ODbL).
Uso: python3 masp_mobiliario.py"""
import json, math
from trecho import obra, op, _im as im, np, cv2
X0, X1 = -112, 75; C = []; FORA = []
def mm(t, x, z, giro=0, base='regra', **k): C.append(dict(tipo=t, x=round(float(x), 2), z=round(float(z), 2), giro=giro, **k, base=base))
par = lambda z: 180 if z > 0 else 0          # frente da peça para a pista, como no masp.json
# 1) luz ------------------------------------------------------------------
for l in open('postes_masp.txt').read().replace('\n', '').split('|'):
    a = l.split(); x, z = obra(float(a[0]), float(a[1])); n = int(a[-1][1:]) if a[-1][0] == 'x' else 1
    if not X0 <= x <= X1 or 'T' in a: continue
    if abs(z) > 24:                          # poste da travessa que o cadastro põe no asfalto vai para a guia
        for g0, g1 in ((-59, -46), (39, 51) if z > 0 else (0, 0)):
            if g0 < x < g1: x = g0 - .6 if x - g0 < g1 - x else g1 + .6
    if n == 10: mm('mastro', x, 0, 0, 'cadastro', altura=20, coroa=18, luminarias=10, potencia_W=190, luz='LED branca neutra; 8 no alto, 4 para cada pista, e 2 mais baixas, a uns 8 m, para a ciclovia (a divisão 8 + 2 é nossa)', fonte_altura='Prefeitura, 2011: estrutura de 20 m, quatro tubos. Pela foto de 2016 eu tinha estimado 17', desenho='quatro tubos de aço finos juntos no pé, que abrem de leve para cima; pé de aço liso até 3 m; coroa de refletores retangulares e um anel menor 2 m abaixo', placas=[dict(qual='velocidade_50', y=2.9), dict(qual='proibido_estacionar', y=2.35)])
    elif -28 < z < -24: mm('poste', next((p + math.copysign(4, x-p) for p in (59.0, 15.5, -34.0) if abs(x-p) < 4), x), -24.0, 180, 'cadastro', so_luz=True, altura=6, luminarias=1, desenho='poste baixo de pedestre, claro, junto da grade do parque')
    elif -20 < z < -16: mm('poste', x, z, 180, 'cadastro', so_luz=True, altura=6, luminarias=1, desenho='poste baixo de pedestre')
    elif 'ORN' in a: mm('poste_parque', x, z, 0, 'cadastro', altura=4, luminarias=n, desenho='ornamental do parque, globo leitoso')
    elif abs(z) < 62: mm('poste', x, z, 90 if x > -52 else 270, 'cadastro', so_luz=True, altura=8.9, luminarias=n, desenho='braço da travessa')
# 2) semáforo, totem e faixa ----------------------------------------------
FA = [dict(id='museu-leste', x=-41.5, larg=4, semaforo=True, base='desenho da Obra'), dict(id='museu-oeste', x=-63.5, larg=4, semaforo=True, base='desenho da Obra'),
      dict(id='meio-do-museu', x=-12.4, larg=4, semaforo=True, base='mapa aberto', falta='o canteiro da Obra passa direto aqui: abrir 5 m, com piso rebaixado'),
      dict(id='nº 1460', x=-106.4, larg=4, semaforo=True, base='mapa aberto', falta='fica no limite do recorte')]
for f in FA:
    x = f['x']                              # pista do museu corre para +x; a do parque corre para -x
    # o foco fica logo depois da faixa, virado para quem chega
    for z, s in ((14.35, 1), (-14.35, -1)): mm('totem_semaforo', x + s*2.9, z, 270 if s > 0 else 90, altura=4.6, secao=[.45, .25], focos=['veiculo', 'pedestre'], cor='preto fosco', travessia=f['id'])
    for s in (1, -1): mm('totem_semaforo', x + s*2.9, .55*s, 270 if s > 0 else 90, altura=4.6, secao=[.45, .25], focos=['veiculo', 'pedestre'], cor='preto fosco', travessia=f['id'])
mm('totem_rua', -66.8, 14.5, 270, 'foto', altura=6.8, secao=[.55, .25], texto='R. Prof. Otávio Mendes', cor='preto, letra branca na vertical, lida de baixo para cima')
mm('totem_rua', -70.5, .5, 270, 'foto', altura=6.8, secao=[.55, .25], texto='R. Peixoto Gomide', seta='para cima: é a próxima rua', placas=[dict(qual='proibido_retornar', y=2.9), dict(qual='ciclista', y=2.3)])
mm('totem_rua', -36.0, -14.5, 90, altura=6.8, secao=[.55, .25], texto='R. Casa Branca')
mm('totem_rua', 36.5, 14.5, 270, altura=6.8, secao=[.55, .25], texto='R. Plínio Figueiredo')
# 3) placa ----------------------------------------------------------------
mm('placa', 8, 14.45, 180, qual='faixa_onibus', altura=2.9); mm('placa', 62, -14.45, 0, qual='faixa_onibus', altura=2.9)
mm('placa', -88, 14.45, 180, qual='proibido_estacionar', altura=2.9); mm('placa', 24, -14.45, 0, qual='proibido_estacionar', altura=2.9)
mm('placa', 34.6, 15.2, 0, qual='museu', altura=2.6, desenho='placa marrom de ponto turístico, fundo marrom e letra branca')
# 4) banca, ponto, base, arte --------------------------------------------
for x, z, n in ((59.2, 17.7, 'nº 1636'), (-79.7, 17.7, 'nº 1510'), (-32.5, -16.7, 'parque, canto do museu')): mm('banca', x, z, par(z), 'mapa aberto', tam=[5, 2.4, 2.8], cor='cinza e aço (regra da Prefeitura)', onde=n)
mm('ponto', 38.5, -15.0, 0, 'cadastro', placas=[dict(qual='ponto_onibus', nome='Plínio Figueiredo', numero=1578)], nota='o cadastro dá x 43,6 e o mapa aberto 33,7: a posição da Obra fica no meio e pode ficar')
mm('base_policia', -14.8, -21.3, 0, 'mapa aberto', tam=[3, 2.2, 2.7], desenho='cabine de base comunitária, branca com faixa, vidro nos quatro lados')
mm('estatua', -3.9, -15.9, 0, 'mapa aberto', altura=4.5, desenho='figura de pedra em pedestal de granito. Forma nossa: não copiar a obra real'); mm('estatua', -2.9, -21.1, 0, 'mapa aberto', altura=2.2, desenho='peça pequena de metal, forma nossa')
PORT = [dict(x=59.0, z=-24.6), dict(x=15.5, z=-24.6), dict(x=-34.0, z=-24.6)]
# 5) lixeira: o ponto do cadastro cai no asfalto; levo para a guia, a cada 7 m no mínimo
R, G, B = im[..., 0], im[..., 1], im[..., 2]; n, _, s, c = cv2.connectedComponentsWithStats(((R > 210) & (G > 170) & (B < 90)).astype(np.uint8))
P = sorted([tuple(op(*c[i])) for i in range(1, n) if s[i, 4] >= 20 and c[i][1] < 745]); P = [p for p in P if X0 <= p[0] <= X1 and abs(p[1]) < 30]; NP = len(P)
def livre(x, z, folga=0):
    for q in C:
        r = dict(banca=3.2, ponto=3.4, base_policia=2.4, estatua=1.8, totem_semaforo=.9, totem_rua=.9).get(q['tipo'], .8) + folga
        if abs(q['x']-x) < r and abs(q['z']-z) < 1.9: return False
    return -112 < x < 75 and not -60.5 < x < -44.5 and not (z > 0 and 38 < x < 52) and all(abs(x-f['x']) > 2.9 for f in FA)
L = {1: [], -1: []}
for x, z in sorted(P, key=lambda p: -abs(p[1])):
    s_ = 1 if z > 0 else -1; z_ = 14.5*s_
    for d in (0, 1.2, -1.2, 2.4, -2.4, 3.6, -3.6, 4.8, -4.8, 6, -6):
        if livre(x+d, z_) and all(abs(x+d-o) >= 7 for o in L[s_]): L[s_].append(x+d); break
for s_ in L:
    for x in sorted(L[s_]): mm('lixeira', x, 14.5*s_, par(s_), 'cadastro puxado para a guia')
# 6) câmera
for x, z, y, g, onde in ((-16.3, 0, 7, 0, 'no mastro do canteiro, giratória'), (-41.5+2.9, -14.35, 4.9, 90, 'no topo do totem, fixa'), (-34.0-3, -27.5, 3.8, 0, 'no poste depois do portão do parque, com caixa cinza'), (-14.8, -21.3, 3.1, 0, 'na base da polícia'), (-32, 18.2, 7.7, 0, 'na quina do forro do museu'), (32, 18.2, 7.7, 0, 'na quina do forro do museu'), (68, 25, 4.2, 180, 'na portaria do 1636'), (-68, 26, 4.2, 180, 'na portaria do 1510'), (-90, 25, 3.6, 180, 'na loja do 1490')):
    C.append(dict(tipo='camera', x=round(x, 2), z=z, y=y, giro=g, onde=onde, base='foto' if 'portão' in onde else 'estimado'))
# 7) o que já está certo na Obra e o que sai
O = json.load(open('../../obra/dados/masp.json')); dentro = lambda m: X0 <= m['x'] <= X1
fica = [m for m in O['mobilia'] if dentro(m) and m['tipo'] in ('hidrante', 'caixa_eletrica', 'orelhao', 'relogio', 'paraciclo', 'camelo', 'cacamba', 'cone')]
for m in fica:
    m = dict(m); 
    if m['tipo'] == 'relogio' and not livre(m['x'], m['z']): FORA.append(m); continue
    C.append(dict(m, base='da Obra, fica'))
# bicicleta estava presa nos postes que saem: vai para poste baixo, placa e paraciclo
bic = [m for m in O['mobilia'] if m['tipo'] == 'bicicleta' and dentro(m)]
alvo = [(q['x'], q['z']+(.42 if q['z'] < -20 else .4*(1 if q['z'] > 0 else -1)), 0) for q in C if (q['tipo'] == 'poste' and -25 < q['z'] < -15) or (q['tipo'] == 'placa' and q['z'] != 15.2)]
alvo = [a for a in alvo if not any(abs(a[0]-p['x']) < 4 for p in PORT) or a[1] > -20]
solto = [b for b in bic if b['z'] < 20]; passo = max(1, len(alvo)//max(1, len(solto)))
for i, b in enumerate(bic): 
    if b['z'] >= 20: C.append(dict(b, base='da Obra, fica'))
for i, b in enumerate(solto):
    a = alvo[(i*passo) % len(alvo)]; mm('bicicleta', a[0], a[1], [0, 180][i % 2], 'miudeza, novo lugar')
from collections import Counter
sai = Counter(m['tipo'] for m in O['mobilia'] if dentro(m) and m['tipo'] in ('poste', 'lixeira', 'placa', 'semaforo_ped', 'bicicleta', 'banca', 'ponto'))
D = dict(formato='mobilia-1', trecho=[X0, X1], eixos='os do campo/obra/dados/masp.json; giro em graus, 0 olha para +z',
  licenca='Postes, ponto e lixeiras: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0. Bancas, faixas, portões, base e estátuas: © colaboradores do OpenStreetMap, ODbL. Regras de semáforo: CET, Boletim Técnico 48.',
  como_usar='tire do masp.json toda peça com x entre -112 e 75 dos tipos em `sai` e ponha `pecas`. Árvore vem em masp-arvores.json. Fora desse x, nada muda.',
  base=dict(cadastro='posição oficial, erro de 1 a 3 m', **{'mapa aberto': 'OpenStreetMap', 'foto': 'visto em foto livre, posição aproximada', 'regra': 'norma da CET aplicada; não é posição medida', 'estimado': 'criação plausível, sem fonte de posição'}),
  sai=dict(sai), pecas=C, faixas=FA, portoes_do_parque=dict(itens=PORT, larg=6, base='mapa aberto', desenho='grade de ferro verde-escura, barra vertical a cada 11 cm, 2,6 m, ponta dobrada para fora. A foto de 2026 não mostra pilar de pedra nem mureta junto ao portão'),
  canteiro=dict(ciclovia='vermelha nos dois sentidos', gradil='tubo preto, 1,10 m, dois travessões, montante a cada 2 m, nas duas bordas; para nas faixas', fonte='foto de 2015 e 2016'),
  fio=dict(aereo=0, nota='a Paulista não tem fio aéreo no trecho: tudo enterrado. Faixa de pano e fio de decoração só em evento'),
  lixeiras_no_cadastro=dict(pontos=NP, nota='o cadastro geocodifica por endereço e empilha pontos; a quantidade na rua é menor que a do cadastro e não foi contada em foto'))
json.dump(D, open('../dados/masp-mobiliario.json', 'w'), ensure_ascii=False, indent=1)
print(Counter(q['tipo'] for q in C), 'sai', dict(sai), 'fora', FORA, 'papeleiras', NP)
# colisão entre peças
for i, a in enumerate(C):
    for b in C[i+1:]:
        d = math.hypot(a['x']-b['x'], a['z']-b['z'])
        if d < .7 and 'camera' not in (a['tipo'], b['tipo']) and 'bicicleta' not in (a['tipo'], b['tipo']): print('PERTO', a['tipo'], b['tipo'], a['x'], a['z'], b['x'], b['z'])
