#!/usr/bin/env python3
"""Emenda a segunda quadra na primeira e escreve dados/augusta.json, que é o que o jogo lê: Rua Augusta, da Paulista à Rua Antônio Carlos.
Entradas: dados/quadra1.json (rode quadra1.py antes) e campo/cidade/dados/quadra2.json. Da terceira quadra vem só o volume dos prédios, para a rua não acabar no vazio.
Lugar, frente, altura, uso, ladeira, árvore e poste: GeoSampa, pelo levantamento da Cidade. Época, material, cor, térreo e letreiro: criação nossa."""
import json, os, copy
A = os.path.dirname(os.path.abspath(__file__)); le = lambda p: json.load(open(A + p))
D = le('/../dados/quadra1.json'); Q = le('/../../cidade/dados/quadra2.json'); Q3 = le('/../../cidade/dados/quadra3.json')
D['sobre'] = 'Rua Augusta, da Paulista à Rua Antônio Carlos: quadras 1 e 2. Eixos do jogo: x rumo à Consolação, z rumo ao centro, y para cima, metros.'
# a rua é uma só; a travessa nova entra como terceira. O relevo de uma superfície só vale daqui para baixo e entra aos poucos na emenda
a, q = D['ruas'][0], Q['ruas'][0]
for k in ('eixo', 'meia', 'calcada'): a[k] = a[k] + q[k][1:]
D['ruas'].append(Q['ruas'][1])
# a Luís Coelho medida (largura e ladeira) e o chão numa superfície só, da Paulista até embaixo, vêm da emenda da Cidade
C12 = le('/../../cidade/dados/augusta-1-2.json'); D['ruas'][1] = {k: v for k, v in next(r for r in C12['ruas'] if r['id'] == 'luis-coelho').items() if k != 's'}; D['relevo'] = C12['relevo']
loja = lambda w, ramo, **k: dict(tipo='loja', larg=w, ramo=ramo, **k); porta = lambda w=1.8, **k: dict(tipo='portaria', larg=w, **k); sala = lambda w: dict(tipo='sala', larg=w); gar = lambda w=3: dict(tipo='garagem', larg=w); cob = lambda w=2.6: dict(tipo='cobogo', larg=w)
AC = {
 # esquina de baixo da Luís Coelho: sobreloja comercial, com loja também na travessa
 'p1522': dict(tipo='comercial', cor='#b5ab98', terreo=[loja(5,'cafe',atlas='coador'), porta(2.4), loja(4.8,'tatuagem',atlas='Tatuagem Caju')], terreo_lado=[gar(3.2), sala(3.6), porta(2.2), sala(4.6), loja(6.2,'mercado',atlas='Mercado Irmãos Tanaka')]),
 'p1508': dict(tipo='hotel', cor='#c7b591', terreo=[loja(4.8,'restaurante',atlas='CHURRASCARIA LADEIRA'), loja(4.6,'salao',atlas='STUDIO MADEIXA'), porta(4.4, hotel=True, atlas='HOTEL ATLÂNTIDA'), loja(4.6,'instrumentos',atlas='MUSICAL SEMITOM'), loja(4.8,'brecho',atlas='Brechó Vovó Era Punk')]),
 # a Esfiha do Beco mudou para cá (a padaria ficou com o ponto dela na primeira quadra)
 'p1492': dict(tipo='comercial', material='pastilha', cor='#8c9a94', terreo=[loja(5.4,'lanchonete',atlas='Esfiha do Beco',aberta=True), porta(1.8), loja(5,'discos',atlas='LADO B DISCOS')]),
 'p1470': dict(tipo='sobrado', cor='#c98f7c', terreo=[loja(4.4,'barbearia',atlas='Barbearia Calabrês'), porta(1.3), loja(4,'banco',atlas='Banco Kafta')]),
 'p1448': dict(tipo='anos60', cor='#8fa9a2', terreo=[loja(5,'boteco',atlas='Bar Meia Dúzia',aberta=True), porta(2.6), sala(4), gar(3.4)], terreo_lado=[loja(5.2,'bar',atlas='Bar Lombada'), cob(2.6), sala(4)]),
 'i1509': dict(tipo='anos60', cor='#9a7f6a', terreo=[loja(6.4,'roupa',atlas='Costura Reta'), sala(6), cob(2.8), porta(3), loja(6,'farmacia',atlas='FARMÁCIA ANCHIETA'), gar(3.4), loja(6.2,'livraria',atlas='FOLHA DE ROSTO')], terreo_lado=[loja(6,'cafe',atlas='Café Catuaí'), cob(2.8), sala(5), porta(1.8), sala(4)]),
 # o cadastro diz cinema. O nome real não entra (marca só inventada): vai como galeria, com o cinema no fundo, até o Marca batizar
 'i1475': dict(tipo='galeria', cor='#c4bda9', terreo=[loja(5.2,'livraria',atlas='FOLHA DE ROSTO'), dict(tipo='galeria', larg=7, atlas='GALERIA MEIO-FIO'), loja(6.4,'cafe',atlas='coador')]),
 'i1459': dict(tipo='anos60', material='pastilha', cor='#b9b39c', terreo=[loja(4.2,'lanchonete',atlas='PASTEL & CIA LTDA',aberta=True), porta(1.4), loja(3.6,'bar',atlas='VISCONDE')]),
 'i1449': dict(tipo='comercial', cor='#8d8f8e', terreo=[loja(5.2,'banco',atlas='TEDESCO'), porta(2.8)], terreo_lado=[gar(3.2), sala(4), porta(2), cob(2.6), loja(6,'bar',atlas='Clube Asfalto')]),
}
AC['i1509']['terreo'][-1] = loja(6.2,'banco',atlas='Banco do Latino'); AC['i1509']['terreo'][4] = loja(6,'otica',atlas='ÓTICA VISTA GROSSA'); AC['i1475']['terreo'][2] = loja(6.4,'banco',atlas='SÃO TOMÉ'); AC['i1509']['terreo_lado'][0] = loja(6,'boteco',atlas='Lanches Dois Irmãos',aberta=True)
CAMPOS = ('id','numero','rua','lado','frente','fundo','altura_m','andares','uso','comercio_no_terreo','tipo','decada','material','cor','estado','terreo','esquina')
for l in Q['lotes']:
    o = {k: l[k] for k in CAMPOS if l.get(k) is not None}; o['fonte'] = 'GeoSampa; acabamento nosso'; o['fundo'] = min(o['fundo'], 40); o.update(copy.deepcopy(AC[l['id']])); D['lotes'].append(o)
D['fundos'] += [dict(altura_m=f['altura_m'], contorno=f['contorno']) for f in Q['fundos']]
for l in Q3['lotes']:       # volume, sem loja: some quando a terceira quadra entrar
    (x0, z0), (x1, z1) = l['frente']; c = ((x1-x0)**2+(z1-z0)**2)**.5; f = min(l['fundo'], 40); nx, nz = (z1-z0)/c*f, -(x1-x0)/c*f
    D['fundos'].append(dict(altura_m=l['altura_m'], contorno=[[x0,z0],[x1,z1],[round(x1+nx,2),round(z1+nz,2)],[round(x0+nx,2),round(z0+nz,2)]], de='quadra3'))
M = [m for m in D['mobilia'] if m['tipo'] != 'tapume' or abs(m['x'] - 569) > 6]
for m in Q['mobilia']:
    if m['z'] > 291: continue
    M.append({k: v for k, v in m.items() if k != 'fonte'})
E = q['eixo']; ME = q['meia']
def em(z):
    for i in range(len(E)-1):
        if E[i][1] <= z <= E[i+1][1]: t = (z-E[i][1])/(E[i+1][1]-E[i][1]); return [E[i][0]+(E[i+1][0]-E[i][0])*t, ME[i][0]+(ME[i+1][0]-ME[i][0])*t, ME[i][1]+(ME[i+1][1]-ME[i][1])*t]
def p(t, lado, z, d, **k): x, a, b = em(z); M.append(dict(tipo=t, x=round(x-a-d if lado < 0 else x+b+d, 2), z=z, **k))
# o levantamento não traz poste do lado par: de novo, só iluminação, nosso, a cada 32 m
for z in (218.5, 256.5, 288): p('poste', 1, z, .42, giro=-90, luz=True, so_luz=True)
p('orelhao', 1, 233.5, .6, giro=90)
p('placa', -1, 231, .4, giro=0, qual='proibido_estacionar'); p('placa', 1, 243.5, .4, giro=0, qual='velocidade_40'); p('hidrante', 1, 226, .5, giro=0); p('caixa_eletrica', -1, 252.5, .7, giro=90)
p('bicicleta', -1, 241.9, .55, giro=-1); p('bicicleta', 1, 257.1, .55, giro=-1); p('camelo', 1, 213, 1.1, giro=-90, vende='livro')
# limite do mapa: tapume do outro lado da Antônio Carlos e nas duas pontas dela
C = Q['ruas'][1]['eixo']
def ac(x):
    for i in range(len(C)-1):
        if C[i][0] <= x <= C[i+1][0]: t = (x-C[i][0])/(C[i+1][0]-C[i][0]); return C[i][1]+(C[i+1][1]-C[i][1])*t
for i in range(8): x = 529 + i*10; M.append(dict(tipo='tapume', x=x, z=round(ac(x) + (8.1 if abs(x-564) > 9 else 8.4), 2), giro=180, larg=10.2))
M += [dict(tipo='tapume', x=524.2, z=round(ac(524), 2), giro=90, larg=17), dict(tipo='tapume', x=603.8, z=round(ac(603.8), 2), giro=-90, larg=17)]
D['mobilia'] = M; D['fim'] = 'z=292'
json.dump(D, open(A+'/../dados/augusta.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(D['lotes']), 'lotes', len(D['fundos']), 'fundos', len(M), 'peças', os.path.getsize(A+'/../dados/augusta.json')//1024, 'KB')
