#!/usr/bin/env python3
"""Junta o levantamento do Urbanista (campo/cidade/dados/augusta-levantamento.json) com o acabamento criado aqui e escreve dados/quadra1.json:
Rua Augusta, lado do centro, da Paulista (z = 24) à Rua Luís Coelho (z = 177). Lugar, frente, altura, recuo, uso, ladeira, largura, poste, árvore e lixeira: levantamento.
Época, material, cor, estado, térreo e letreiro: criação nossa, pela regra do FACHADAS.md (mistura de referências da época, sem copiar prédio nenhum)."""
import json, os, math
A = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(A+'/../../cidade/dados/augusta-levantamento.json')); R = L['ruas'][0]
E = [(e, m, c) for e, m, c in zip(R['eixo'], R['meia'], R['calcada']) if 28 < e[1] < 205]
# na boca, a rua sai com a largura que a main já tem (7,5 m de cada lado) e chega à medida oficial em z = 37
eixo = [[571,24,0],[571,26.5,0]]+[e for e,_,_ in E]; meia = [[7.5,7.5],[7.4,7.3]]+[m for _,m,_ in E]; calc = [[2.5,2.5],[2.5,2.6]]+[c for _,_,c in E]; meia[2] = [7.0,6.4]
yL = -6.41
D = dict(formato='obra-1', sobre='Rua Augusta, da Paulista à Rua Luís Coelho. Eixos do jogo: x rumo à Consolação, z rumo ao centro, y para cima, metros.',
  licenca='Lote, altura, ladeira, largura, árvore e poste: GeoSampa, Prefeitura de São Paulo, CC BY-SA 4.0 (este arquivo segue a mesma licença). Dois contornos (o1, o2): © colaboradores do OpenStreetMap, ODbL.',
  emenda=dict(z=24, y=0, x=[545,600]), ruas=[dict(id='augusta', nome='Rua Augusta', tipo='secundaria', piso='asfalto', faixas=3, mao='dupla', sentido=1, eixo=eixo, meia=meia, calcada=calc),
  dict(id='luis-coelho', nome='Rua Luís Coelho', tipo='local', piso='asfalto', faixas=2, mao='unica', sentido=1, eixo=[[536,177.3,yL],[567.34,178.0,yL],[604,178.9,yL]], meia=[[4.4,4.4]]*3, calcada=[[2.6,2.6]]*3, nota='largura e ladeira da travessa: estimadas')], lotes=[], fundos=[], mobilia=[])
loja = lambda w, ramo, **k: dict(tipo='loja', larg=w, ramo=ramo, **k); porta = lambda w=1.8, **k: dict(tipo='portaria', larg=w, **k); sala = lambda w: dict(tipo='sala', larg=w); gar = lambda w=3: dict(tipo='garagem', larg=w); cob = lambda w=2.6: dict(tipo='cobogo', larg=w)
AC = { # acabamento por número oficial
 'i1655': dict(tipo='comercial', decada=1984, material='granilite', cor='#b9ad97', estado=.35, terreo=[sala(7), gar(3.4), porta(4.2), sala(7), sala(5)]),
 'i1619': dict(tipo='vidro', decada=2014, andares=6, material='vidro', cor='#6f8791', estado=.05, terreo=[loja(7.2,'roupa'), porta(4.6), loja(8,'restaurante')]),
 'i1603': dict(tipo='sobrado', decada=1931, material='reboco', cor='#9c4a3c', estado=.65, terreo=[loja(4.7,'tatuagem'), porta(1.2), loja(1.9,'chaveiro', fechada=True)]),
 'i1593': dict(tipo='sobrado', decada=1948, material='reboco', cor='#cdbb94', estado=.6, terreo=[loja(4.6,'boteco', aberta=True), porta(1.0), loja(1.9,'chaveiro')]),
 'i1585': dict(tipo='anos60', decada=1961, andares=4, material='pastilha', cor='#7fa6a0', estado=.5, terreo=[loja(5.1,'livraria'), porta(1.8)]),
 'i1577': dict(tipo='estacionamento', decada=1970, material='reboco', cor='#d2cdbf', estado=.55, terreo=[]),
 'i1563': dict(tipo='sobrado', decada=1927, material='reboco', cor='#d9c9a3', estado=.45, terreo=[loja(5.4,'barbearia'), porta(1.3)]),
 'i1559': dict(tipo='sobrado', decada=1938, material='reboco', cor='#3f5f57', estado=.35, esquina='esquerda', terreo=[loja(6.4,'boteco', aberta=True)]),
 'p1680': dict(tipo='galeria', decada=1968, andares=2, material='concreto', cor='#c9c2ae', estado=.4, terreo=[loja(7,'papelaria'), dict(tipo='galeria', larg=5.6), loja(7,'discos')]),
 'p1638': dict(tipo='sobrado', decada=1950, andares=2, material='reboco', cor='#e4dccb', estado=.4, terreo=[loja(5.4,'cafe'), porta(1.2), loja(3.2,'brecho')]),
 'o1': dict(tipo='anos40', decada=1943, material='reboco', cor='#a8a493', estado=.5, terreo=[loja(4.6,'instrumentos'), porta(1.9), loja(4.4,'lanchonete', aberta=True), loja(4.4,'roupa')]),
 'o2': dict(tipo='hotel', decada=1947, material='reboco', cor='#b98d6a', estado=.55, terreo=[loja(5.6,'restaurante'), porta(4.2, hotel=True), loja(5.8,'mercado')]),
 'p1594': dict(tipo='anos60', decada=1958, material='pastilha', cor='#b7a07c', estado=.5, terreo=[loja(3.9,'salao'), porta(2.2), loja(3.3,'bar', aberta=True)]),
 'p1562': dict(tipo='anos60', decada=1955, esquina='direita', material='pastilha', cor='#6f86a3', estado=.45, terreo=[sala(4.4), cob(3), sala(4.4), porta(3.2), gar(3.4), loja(6.2,'farmacia', atlas='Drogaria Sossego')], terreo_lado=[loja(5.8,'farmacia', atlas='Drogaria Sossego'), cob(2.6), porta(1.6), sala(3.4), cob(2.6)]),
}
osm = lambda i, z0, z1, x0, x1, h, n: dict(id=i, lado_obra='leste', numero=None, frente=[[x0,z0],[x1,z1]], fundo=30, altura_m=h, andares=n, uso='comércio', ja_no_jogo=False, fonte='OpenStreetMap (contorno); ausente no GeoSampa; altura nossa: CONFIRMAR')
fonte = [l for l in L['lotes'] if l['rua']=='augusta-centro' and l['frente'][0][1] < 172 and l['id'] != 'p1522'] + [osm('o1',84.3,103.6,576.4,575.9,15.4,4), osm('o2',104.0,124.3,575.85,575.25,24.5,7)]
for l in fonte:
    if l['id'] == 'p1592': l['id'] = 'p1594'      # a Cidade corrigiu o número; o id fica, porque letreiro e ficha de loja já apontam para ele
    a = AC.get(l['id'], {}); f = l['frente']; h = max(l['altura_m'], 3.7) if l['andares'] == 1 and a.get('tipo') != 'estacionamento' else l['altura_m']
    o = dict(id=l['id'], numero=l['numero'], rua='augusta', lado=l['lado_obra'], frente=f, fundo=min(l['fundo'], 40), altura_m=h, andares=l['andares'], uso=l['uso'], comercio_no_terreo=l.get('comercio_no_terreo'), fonte=l['fonte'] if isinstance(l['fonte'], str) else 'GeoSampa; acabamento nosso')
    # as duas esquinas com a Paulista eram os prédios do jogo antigo; desde a v66 são nossos, com loja nas duas ruas (as lojas são escolha nossa, não levantamento)
    if l['id'] == 'p1712': o.update(tipo='anos60', solto=True, esquina='esquerda', frente=[[584.47,22.4],[584.0,43.25]], andares=17, decada=1964, material='pastilha', cor='#a9b3ab', estado=.35, comercio_no_terreo=True,
        terreo=[loja(6.4,'farmacia',atlas='FARMÁCIA ANCHIETA'), porta(4.2), loja(6.2,'livraria',atlas='SEBO TRAÇA GORDA')], terreo_lado=[loja(6.4,'otica',atlas='ÓTICA VISTA GROSSA'), porta(4.6), loja(7.4,'cafe',atlas='Café Catuaí')])
    elif l['id'] == 'i1693': o.update(tipo='comercial', solto=True, esquina='direita', frente=[[560.52,59.02],[561.2,22.4]], andares=26, decada=1974, material='concreto', cor='#b3b2aa', estado=.3, comercio_no_terreo=True,
        terreo=[loja(8,'mercado',atlas='EMPÓRIO 24 E POUCO'), loja(5.6,'papelaria',atlas='Xerox do Seu Abílio'), porta(4.8), loja(7.6,'roupa',atlas='RUA DE BAIXO')], terreo_lado=[loja(7.4,'lanchonete',atlas='LANCHES RECREIO'), loja(6,'discos',atlas='Discoteca Martins'), porta(4.8), loja(7.4,'roupa',atlas='TRAPO')])
    o.update(a)
    if o.get('tipo') == 'sobrado' and o['andares'] == 2 and o['altura_m'] < 7.15: o['altura_medida'] = o['altura_m']; o['altura_m'] = 7.15      # térreo comercial da época tem uns 3,8 m de pé-direito; com menos, a placa não cabe acima da porta
    D['lotes'].append(o)
# letreiro, vão, porta e toldo vêm da ficha do Diretor de Marca (campo/marca/letreiros/letreiros.json): x a partir do meio da loja, z a partir do piso, em metros
FX = json.load(open(A+'/../../marca/letreiros/letreiros.json'))['lojas']; por = {l['id']: l for l in D['lotes']}
for f in FX:
    l = por.get(f['lote']); t = f['terreo']
    if not l: continue
    alvo = l['terreo'][t] if isinstance(t, int) else next((q for q in l['terreo'] if q.get('hotel') or q['tipo'] == t), None)
    pc = [dict(id=p['id'], tecnica=p['tecnica'], onde=p['onde'], x=p['centro_mm']['x']/1000, y=p['centro_mm']['z']/1000, larg=p['largura_mm']/1000, alt=p['altura_mm']/1000, fundo=p['fundo_mm']/1000, na_fachada=p['anuncio_na_fachada'], luz=(p['luz'] or {}).get('forca', 0)) for p in f['pecas']]
    if alvo is None: l['pecas'] = pc; l['loja'] = f['id']; continue
    alvo.update(loja=f['id'], nome=f['nome'], atlas=f['nome_no_atlas_de_hoje'], pecas=pc)
    if alvo['tipo'] != 'loja': continue
    F = [p for p in pc if p['na_fachada'] and not p['tecnica'].startswith(('bandeirola', 'toldo'))]
    alvo['vao'] = round(max(2.38, min(2.85, min([p['y']-p['alt']/2 for p in F] or [2.95]) - .1)), 3)
    if F: p = F[0]; alvo['placa'] = [p['x'], p['y'], p['larg'], p['alt'], p['luz']]
    for p in pc:
        if p['tecnica'] == 'toldo': alvo['toldo'] = [p['x'], min(p['y']+p['alt']/2, alvo['vao']+.07) if F else p['y']+p['alt']/2, p['larg'], p['alt'], p['fundo']]
    if f['id'] == 'cantina-tia-zuleika': alvo['frente_loja'] = dict(porta=[1.2, 2.46], vidro=[.86, 2.56, .745, 2.46])      # medida fabricada pelo Materiais
    alvo['bandeira'] = any(p['tecnica'] == 'bandeirola' for p in pc)
# decisão da Direção (28/12): o ponto o1:2 é da Panificadora Flor da Augusta, com o interior dos Interiores. A ficha de letreiro fabricado ainda não existe; vale o do nosso atlas, com luminária por cima
_p = por['o1']['terreo'][2]; _p.clear(); _p.update(tipo='loja', larg=4.4, ramo='padaria', aberta=True, loja='padaria-flor-da-augusta', nome='Panificadora Flor da Augusta', atlas='Panificadora Flor da Augusta', vao=2.7, placa=[0.0, 3.2, 3.4, .85, .8], bandeira=False, sem_lixo=True,
  pecas=[dict(id='fachada', tecnica='lona com luz por trás', onde='fachada', x=0.0, y=3.2, larg=3.4, alt=.85, fundo=.12, na_fachada=True, luz=.8)])
D['lotes'].sort(key=lambda l: (l['lado'], l['frente'][0][1]))
D['fundos'] = [dict(altura_m=f['altura_m'], contorno=f['contorno']) for f in L['fundos'] if 495 < sum(p[0] for p in f['contorno'])/len(f['contorno']) < 645 and 66 < sum(p[1] for p in f['contorno'])/len(f['contorno']) < 172]
# ---------- mobília: posição do levantamento, assentada na distância certa da guia
def em(z):
    for i in range(len(eixo)-1):
        a, b = eixo[i], eixo[i+1]
        if a[1] <= z <= b[1]: t = (z-a[1])/(b[1]-a[1]); return a[0]+(b[0]-a[0])*t, [meia[i][k]+(meia[i+1][k]-meia[i][k])*t for k in (0,1)]
M = D['mobilia']
def m(t, lado, z, d, **k):
    x, w = em(z); M.append(dict(tipo=t, x=round(x-w[0]-d if lado < 0 else x+w[1]+d, 2), z=round(z, 2), **k))
G, H = -1, 1; dist = dict(poste=.42, arvore=.72, lixeira=.4, ponto_onibus=1.0); usados = []
ruim = lambda s, z, r: any(a == s and abs(b-z) < r for a, b in usados)
for q in L['mobilia']:
    if not 27 < q['z'] < (189 if q['tipo'] == 'poste' else 171) or q['tipo'] not in dist: continue
    s = G if q['lado'] == 'impar' else H; z = q['z']
    if q['tipo'] == 'lixeira' and ruim(s, z, 9): continue
    if q['tipo'] == 'arvore' and s == G and 146.5 < z < 151.5: continue
    if q['tipo'] == 'arvore' and ruim(s, z, 1.6): z += 1.4
    usados.append((s, z)); i = len(M)
    if q['tipo'] == 'poste': m('poste', s, 172.6 if s == H and 173.5 < z < 175 else z, .42, giro=90 if s < 0 else -90, luz=True)
    elif q['tipo'] == 'arvore': m('arvore', s, z, .72, porte=[.55,.8,.45,.95,.65,.35][i % 6] if s > 0 else [.7,.5,.9][i % 3])
    elif q['tipo'] == 'ponto_onibus': m('ponto', s, z - 1.6 if s == H and 100 < z < 112 else z, 1.0, giro=90 if s < 0 else -90)
    else: m('lixeira', s, z, .4, giro=90 if s < 0 else -90)
# o levantamento não traz poste do lado par entre z 24 e 174; a luz dali vem de poste só de iluminação, nosso, a cada 32 m
for z in (40, 72, 96, 131, 166.5, 187): m('poste', H, z, .42, giro=-90, luz=True, so_luz=True)
m('banca', H, 58, 3.4, giro=-90); m('orelhao', H, 112.5, .6, giro=90); m('orelhao', G, 137.4, .6, giro=-90)
m('semaforo', G, 169.6, .5, giro=90, espelho=True); m('semaforo_ped', H, 169.9, .4, giro=-90); m('caixa_eletrica', G, 172.2, .8, giro=90)
m('placa_rua', G, 170.8, 1.5, giro=0, nomes=['RUA AUGUSTA']); m('placa_rua', H, 170.8, 1.5, giro=0, nomes=['RUA LUÍS COELHO'])
m('placa', G, 88, .4, giro=0, qual='proibido_estacionar'); m('placa', H, 121, .4, giro=0, qual='velocidade_40'); m('placa', G, 152.5, .4, giro=0, qual='proibido_estacionar'); m('hidrante', H, 78, .5, giro=0)
# limite do mapa, até o dev abrir a quadra seguinte: tapume de obra
M += [dict(tipo='tapume', x=569, z=190, giro=180, larg=48), dict(tipo='tapume', x=546, z=177.5, giro=90, larg=17), dict(tipo='tapume', x=592, z=178.6, giro=-90, larg=17)]
# inventário da calçada, do Urbanista: tampa, poço, corte, papel, bicicleta e venda de rua de dia útil. Chiclete vai no material, na mesma densidade
def miudeza(n, x, z):
    Q = json.load(open(A+f'/../../cidade/dados/miudeza-{n}.json')); L = []
    for c in Q['coisas']:
        t = c['tipo']
        if t in ('tampa_ret', 'tampa_redonda', 'corte'): L.append([dict(tampa_ret='ret', tampa_redonda='red', corte='corte')[t], c['x'], c['z'], c['giro'], *c['tam']])
        elif t == 'papel': i, h = dict(guardanapo=(6, .14), copo=(11, .13), folheto=(7, .2)).get(c['que'], (8, .24)); L.append(['papel', c['x'], c['z'], 0, i, h])
        elif t == 'bicicleta' and 'M' in globals() and not (570 < c['x'] < 577 and 93 < c['z'] < 98): M.append(dict(tipo='bicicleta', x=c['x'], z=c['z'], giro=c['giro']))
        elif t == 'camelo' and 'util' in c['dias'] and c['vende'][:4] in ('guar', 'mesa', 'pano'): M.append(dict(tipo='camelo', x=c['x'], z=c['z'], giro=c['giro'], vende=dict(guar='agua', mesa='mesa', pano='livro')[c['vende'][:4]]))
    return dict(x=x, z=z, fonte=f'campo/cidade/dados/miudeza-{n}.json', coisas=L)
D['miudeza'] = miudeza('quadra1', [555, 582], [20, 150])
json.dump(D, open(A+'/../dados/quadra1.json','w'), ensure_ascii=False, separators=(',',':')); print(len(D['lotes']),'lotes',len(D['fundos']),'fundos',len(M),'peças', os.path.getsize(A+'/../dados/quadra1.json')//1024,'KB'); print([(l['id'],l['lado'],l['frente'],l['altura_m'],l['andares']) for l in D['lotes']])
