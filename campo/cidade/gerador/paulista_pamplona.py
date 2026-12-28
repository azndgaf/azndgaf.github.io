"""Avenida Paulista do lado do MASP para o Paraíso: da borda do masp.json (x = -112) até a Rua Pamplona (x = -336), dos dois lados. Grava ../dados/paulista-pamplona.json (obra-1).
Guia, calçada, divisa e número do lote, árvore, poste e ponto: folhas do GeoSampa (entrada/edp, lotp, viap.jpg). Contorno e altura dos prédios: OpenStreetMap (paulista/data/osm_avenida.json, da main).
Uso: OSM=caminho/osm_avenida.json python3 paulista_pamplona.py"""
import json, math, os, cv2, numpy as np
from pyproj import Transformer
from shapely.geometry import Polygon, box
import trecho
TR = Transformer.from_crs(4326, 31983, always_xy=True); CX, CY = 331119.76, 7393181.06; DZ = -1.05; ERR = []      # DZ: a guia do masp.json está 1 m para o lado nesta ponta; o trecho inteiro anda junto e emenda sem degrau
def pq(px, py):
    dx, dy, a = (px-763.5)*trecho.M1, (py-394.5)*trecho.M1, trecho.AN; q = trecho.obra(CX+dx*math.cos(a)+dy*math.sin(a), CY+dx*math.sin(a)-dy*math.cos(a)); return float(q[0]), float(q[1])+DZ
def geo(lat, lon): q = trecho.obra(*TR.transform(lon, lat)); return round(float(q[0]), 2), round(float(q[1])+DZ, 2)
r2 = lambda v: round(float(v), 2)
O = json.load(open(os.environ.get('OSM', '/home/claude/main/paulista/data/osm_avenida.json'))); P = {p['id']: ([geo(*q) for q in p['geo'][:-1]], float(str(p['altura'] or 0).split(';')[0])) for p in O['predios']}
E1373 = [[331083.567, 7393180.673], [331096.902, 7393168.899], [331092.121, 7393163.310], [331093.083, 7393161.964], [331090.759, 7393159.281], [331086.999, 7393157.431], [331087.407, 7393155.891], [331080.048, 7393147.556], [331075.621, 7393151.469], [331074.156, 7393154.369], [331076.668, 7393157.211], [331074.565, 7393159.184], [331076.184, 7393161.385], [331073.631, 7393162.517], [331071.270, 7393164.182], [331070.764, 7393166.311], [331072.119, 7393168.855], [331074.150, 7393169.622], [331077.582, 7393173.486]]
P['g1373'] = ([(lambda q: (r2(q[0]), r2(q[1]+DZ)))(trecho.obra(*q)) for q in E1373], 8.36)
# ---------- rua: eixo, meia pista e calçada, coluna a coluna
im = cv2.imread('entrada/viap.jpg').astype(int); red = (im[..., 2] > 205) & (im[..., 1] < 175) & (im[..., 1] > 135); eixo, meia, calc = [], [], []
for px in list(range(175, 1290, 60))+[1283]:
    c = np.where(red[:, px])[0]; a, b = c[c < 400], c[(c > 420) & (c < 620)]
    if not len(a) or not len(b): continue
    b = b[b <= b.min()+90]; x, z0 = pq(px, a.max()); _, z1 = pq(px, b.min()); eixo.append([x, (z0+z1)/2]); meia.append((z1-z0)/2); calc.append([pq(px, b.max())[1]-z1, z0-pq(px, a.min())[1]])
eixo, meia, calc = np.array(eixo), np.array(meia), np.array(calc); bom = (meia < 14.8) & (calc.min(1) > 6.5); eixo, meia, calc = eixo[bom], meia[bom], calc[bom]      # esquina não conta
k, b0 = np.polyfit(eixo[:, 0], eixo[:, 1], 1); print('eixo desvia', round(k*100, 2), '% ; em x -112:', round(k*-112+b0, 2), 'm; meia pista', meia.min().round(1), meia.max().round(1))
xs = [-352, -330, -300, -270, -240, -210, -180, -150, -130, -112]; Z = lambda x: k*(x+112)           # na emenda vale z = 0, como no masp.json
rua = dict(id='paulista', nome='Avenida Paulista', tipo='avenida', piso='asfalto', faixas=8, mao='dupla', piso_calcada='grafite', eixo=[[x, r2(Z(x)), 0] for x in xs],
  meia=[[r2(m), r2(m)] for m in [13.8+(np.median(meia)-13.8)*min(1, (-112-x)/60) for x in xs]], calcada=[[r2(np.interp(x, eixo[:, 0], calc[:, i])+(10.2-np.interp(-112, eixo[:, 0], calc[:, i]))*max(0, 1-(-112-x)/40)) for i in (0, 1)] for x in xs])
T1 = pq(107, 640), pq(110, 180); trav = [dict(id='pamplona', nome='Rua Pamplona', tipo='local', piso='asfalto', faixas=2, mao='a confirmar', piso_calcada='grafite', eixo=[[*map(r2, pq(105, 60)), 0], [*map(r2, pq(107, 330)), 0], [*map(r2, pq(104, 520)), 0], [*map(r2, pq(116, 700)), 0]], meia=[[5.4, 5.4]]*4, calcada=[[2.4, 2.4]]*4),
  dict(id='itapeva', nome='Rua Itapeva', tipo='local', piso='asfalto', faixas=2, mao='a confirmar', piso_calcada='grafite', eixo=[[*map(r2, pq(1066, 440)), 0], [*map(r2, pq(1058, 560)), 0], [*map(r2, pq(1034, 760)), 0]], meia=[[4.6, 4.6]]*3, calcada=[[3.2, 3.2]]*3)]
# ---------- lotes. divisa em x lida na folha; corpo da frente = retângulo; torre e fundos = contorno
def T(tipo, larg, ramo=None, nome=None, atlas=None, **o): return {k: v for k, v in dict(tipo=tipo, larg=larg, ramo=ramo, nome=nome, atlas=atlas, **o).items() if v is not None}
X = lambda px: r2(pq(px, 290)[0])
L = [ # número, lado, divisa em px, corpo da frente (id), torres e resto, tipo, década, material, cor, estado, térreo, nota
 (1257, 'impar', (147, 254), 'w115800664', [], 'comercial', 1958, 'pastilha', '#b9b1a0', .35, [T('loja', 5.6, 'banco', atlas='Banco do Latino'), T('portaria', 1.6), T('loja', 5.2, 'cafe', atlas='Café Catuaí')], 'casarão comercial baixo na esquina, com calçada larga na frente'),
 (1267, 'impar', (254, 360), 'w407381558', [], 'comercial', 2004, 'vidro', '#6b7a80', .12, [T('sala', 4.6), T('portaria', 3.0), T('sala', 4.0)], 'pavilhão baixo no meio de um pátio aberto; o fundo é área livre'),
 (1313, 'impar', (360, 572), None, ['w115800684', 'w407381479', 'w407381463'], 'vidro', 1979, 'metal', '#7d8285', .15, [], 'ver `marcos_novos`: o prédio inclinado'),
 (1337, 'impar', (572, 674), 'w407381560', ['w407381485'], 'vidro', 1996, 'vidro', '#54666f', .1, [T('loja', 6.4, 'banco', atlas='Banco Kafta'), T('portaria', 4.4)], 'embasamento baixo; a torre fica recuada'),
 (1345, 'impar', (674, 786), None, ['w115800676', 'w407381552', 'w407381489'], 'anos60', 1969, 'concreto', '#a39c8f', .4, [T('portaria', 4.6), T('loja', 6.8, 'roupa', 'Nó Cego', marca='no-cego')], 'torre de 49 m sobre base de 3 m'),
 (1373, 'impar', (786, 946), None, ['g1373'], 'galeria', 1935, 'reboco', '#d8cfba', .3, [T('portaria', 2.6), T('sala', 4), T('sala', 4)], 'casa grande antiga, solta no terreno, com torreão redondo na lateral; jardim na frente e muro baixo'),
 (1405, 'impar', (946, 1012), 'w407381480', ['w407381547'], 'comercial', 1974, 'azulejo', '#a7a89b', .45, [T('loja', 6.0, 'lanchonete', atlas='LANCHES RECREIO'), T('portaria', 1.4)], 'dois andares, na linha da calçada'),
 (1415, 'impar', (1012, 1126), 'w407381565', ['w115800672', 'w407381529'], 'comercial', 1971, 'granilite', '#8f8a80', .35, [T('loja', 6.4, 'farmacia', 'Meio-Dia', marca='meio-dia'), T('portaria', 4.6), T('loja', 5.0, 'livraria', atlas='Livraria Colofão')], 'galeria baixa na frente, torre de 62 a 74 m atrás'),
 (1433, 'impar', (1126, 1268), 'w407381541', ['w115800650', 'w407381507', 'w407381473', 'w407381553'], 'vidro', 1985, 'granilite', '#6e625a', .25, [T('loja', 5.6, 'banco', atlas='SÃO TOMÉ'), T('portaria', 4.6)], 'marquise de entrada saltada; torre de 65 a 71 m'),
 (1274, 'par', (165, 348), None, ['w405790911', 'w405790938', 'w405790916', 'w405790912'], 'vidro', 2006, 'vidro', '#4f6f92', .08, [T('portaria', 6), T('loja', 8, 'roupa', 'Meridiano', marca='meridiano')], 'base de 10 a 13 m com canto cortado, torre de 80 a 90 m'),
 (1294, 'par', (348, 545), None, ['w405790917', 'w405790936', 'w405790925'], 'vidro', 2012, 'vidro', '#6c8a8c', .06, [T('portaria', 6)], 'laje de 3 m de altura no terreno todo, praça em cima; torre de 90 m recuada 25 m'),
 (1374, 'par', (632, 1018), 'w405790909', ['w405790915', 'w405790913'], 'galeria', 1988, 'concreto', '#b0aaa0', .22, [T('loja', 8, 'livraria', atlas='FOLHA DE ROSTO'), T('galeria', 10), T('loja', 8, 'instrumentos', 'Geada', ramo_real='eletrodoméstico', marca='geada')], 'quadra inteira entre o calçadão e a Itapeva: caixa comprida de 14 m, com 64 m de frente'),
 (1450, 'par', (1108, 1330), None, ['w115800683', 'w115800666', 'w405790170'], 'comercial', 1977, 'concreto', '#9a9488', .3, [T('loja', 8, 'banco', atlas='IOWNU'), T('portaria', 6), T('sala', 5)], 'bloco de 63 m atrás de um pátio de 8 m, com árvores na calçada')]
RECUO = dict(m1257='miracema', m1267='granito', m1313='granito', m1337='granilite', m1345='mosaico', m1373='caquinho', m1405='desempenado', m1415='ladrilho', m1433='granito', m1274='granito', m1294='intertravado', m1374='concreto', m1450='geometrico'); TORRE = {'esc60': '#a7aeac', 'esc80': '#6e625a', 'esc00': '#5d7486'}
lotes, fundos = [], []
for num, lado, (p0, p1), corpo, resto, tipo, dec, mat, cor, est, ter, nota in L:
    py = 290 if lado == 'impar' else 552; x0, x1 = X(p0), X(p1); id = 'm%d' % num; base = dict(id=id, numero=num, rua='paulista', lado=lado, divisa_x=[x0, x1], tipo=tipo, solto=True, decada=dec, material=mat, cor=cor, estado=est, piso='grafite', piso_do_recuo=RECUO[id], comercio_no_terreo=any(t['tipo'] in ('loja', 'galeria') for t in ter), nota=nota, fonte='divisa e número: GeoSampa; contorno e altura: '+('GeoSampa' if num == 1373 else 'OpenStreetMap')+'; década, material, cor, térreo e loja: nosso')
    frente = corpo or min(resto, key=lambda i: min(abs(q[1]) for q in P[i][0])); C, h = P[frente]; Q = np.array(C); a, b = max(x0, Q[:, 0].min())+.05, min(x1, Q[:, 0].max())-.05; perto = np.sort(np.abs(Q[:, 1]))[:2].mean(); fundo = np.abs(Q[:, 1]).max()-perto
    # retângulo na divisa de verdade: a frente segue a inclinação da avenida
    s = -1 if lado == 'impar' else 1; zf = lambda x: r2(s*perto+k*(x-(a+b)/2)); fr = [[r2(a), zf(a)], [r2(b), zf(b)]]; tot = sum(t['larg'] for t in ter)
    if tot > b-a-.4: ERR.append((id, 'térreo não cabe', tot, r2(b-a)))
    guia = Z((a+b)/2)+s*13.9; lotes.append(dict(base, frente=fr if s < 0 else fr[::-1], fundo=r2(min(fundo, 60 if not corpo else fundo)), altura_m=h, andares=max(1, round((h-1)/(3.9 if tipo == 'vidro' else 3.3))), recuo_da_guia_m=r2(abs(s*perto-guia)), terreo=ter))
    for i in resto:
        tt = 'esc60' if dec < 1973 else 'esc80' if dec < 1992 else 'esc00'
        if i != frente: fundos.append(dict(lote=id, uso='escritório', tipo=tt, cor=TORRE[tt], decada=dec, altura_m=P[i][1], contorno=[list(q) for q in P[i][0]]))
ja = {i for l in L for i in ([l[3]] if l[3] else [])+l[4]}
for i, (C, h) in P.items():                                                             # vizinhança: o que se vê por trás
    q = np.array(C)
    if i in ja or not -420 < q[:, 0].mean() < -112 or not abs(q[:, 1]).max() < 190 or h < 2.5: continue
    if any(Polygon(C).buffer(0).intersection(Polygon(f['contorno']).buffer(0)).area > .3*Polygon(C).area for f in fundos): continue
    fundos.append(dict(altura_m=h, contorno=[list(p) for p in C]))
# ---------- mobília do cadastro
mob = [dict(tipo='poste', x=r2(pq(*p)[0]), z=r2(Z(pq(*p)[0])), so_luz=True, onde='canteiro', fonte='cadastro') for p in ((246, 427), (543, 425), (863, 419), (1184, 410))]
for p in ((1173, 323), (1241, 320), (1173, 505), (1189, 504), (1207, 500), (1230, 500), (1255, 498), (1016, 614), (1011, 654), (1009, 705), (1082, 581), (1074, 625), (1075, 660)): x, z = pq(*p); mob.append(dict(tipo='arvore', x=r2(x), z=r2(z), porte=.8 if abs(p[1]-410) < 100 else .6, fonte='cadastro'))
x, z = pq(677, 514); mob.append(dict(tipo='ponto', x=r2(x), z=r2(z), giro=180, fonte='cadastro'))
for px, py in ((82, 448), (878, 434)):
    x = pq(px, py)[0]
    for s in (1, -1): mob.append(dict(tipo='semaforo', x=r2(x), z=r2(Z(x)+s*14.8), giro=90 if s > 0 else -90, fonte='lugar do conjunto: cadastro; cada poste: estimado'))
for x, s, t in ((-308, 1, 'banca'), (-196, -1, 'banca'), (-318, -1, 'lixeira'), (-262, 1, 'lixeira'), (-214, -1, 'lixeira'), (-176, 1, 'lixeira'), (-150, -1, 'lixeira'), (-290, -1, 'bicicleta'), (-232, 1, 'bicicleta'), (-166, -1, 'bicicleta'), (-222, 1, 'camelo'), (-206, 1, 'camelo'), (-128, -1, 'camelo'), (-250, -1, 'hidrante')): mob.append(dict(tipo=t, x=x, z=r2(Z(x)+s*(16.8 if t in ('banca', 'camelo') else 14.6)), giro=180 if s > 0 else 0, fonte='estimado pela regra de calçada'))
m13 = [P[i] for i in ('w115800684', 'w407381479', 'w407381463')]
marcos = [dict(tipo='torre_inclinada', lote='m1313', base=[list(p) for p in P['w115800684'][0]], topo=[list(p) for p in P['w407381463'][0]], altura_m=94, base_aberta_m=11.6, como='as quatro faces sobem inclinadas para dentro, coladas na estrutura, com malha de metal furado na frente do vidro; térreo aberto, por onde se atravessa a pé; de noite a face da avenida acende em pontos de luz', medido='contorno do pé, contorno e altura do corpo alto', nosso='a curva da inclinação entre os dois', nome=None, nota='o prédio real tem teatro e galeria de uma entidade privada: sem nome no jogo até a Direção decidir'),
  dict(tipo='calcadao', nome='Alameda Rio Claro', x0=X(545), x1=X(632), z0=r2(pq(588, 548)[1]), z1=r2(pq(588, 780)[1]), piso='pedra', como='só pedestre, com poste baixo e banco', fonte='GeoSampa'),
  dict(tipo='canteiro', x0=-323, x1=-170, segue_eixo=True, larg=4.6, ciclovia=True, fonte='ciclovia: OpenStreetMap; pontas: estimadas pelos semáforos'), dict(tipo='canteiro', x0=-160, x1=-112, segue_eixo=True, larg=4.6, ciclovia=True),
  dict(tipo='tatil', lado='impar', x0=-322, x1=-112, da_guia_m=5.8, segue_eixo=True), dict(tipo='tatil', lado='par', x0=-318, x1=-163, da_guia_m=5.8, segue_eixo=True), dict(tipo='tatil', lado='par', x0=-140, x1=-112, da_guia_m=5.8, segue_eixo=True),
  dict(tipo='faixa_pedestre', x=[-324, -172, -158], fonte='OpenStreetMap: travessias em x -181 e -302 e nas esquinas')]
D = dict(formato='obra-1', trecho='paulista-pamplona', sobre='Avenida Paulista, da borda do trecho do MASP até a Rua Pamplona. Mesmos eixos do masp.json: x rumo à Consolação, z rumo à Bela Vista (lado par), y para cima, metros. A avenida entorta %.1f grau: o eixo vem em pontos.' % math.degrees(math.atan(k)),
  licenca='Divisa, calçada, árvore, poste, ponto: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0. Contorno e altura dos prédios: © colaboradores do OpenStreetMap, ODbL.', plano=True, plano_nota='o chão foi deixado plano, como no masp.json; não li cota neste trecho', emenda_masp=dict(x=-112, z=0, meia=13.8, calcada=10.2, tirar_do_masp='os fundos do masp.json com x menor que -112 repetem prédios daqui'), corte=dict(x=[-350, -112], z=[-62, 62]), ruas=[rua]+trav, lotes=lotes, fundos=fundos, mobilia=mob, marcos_novos=marcos)
json.dump(D, open('../dados/paulista-pamplona.json', 'w'), ensure_ascii=False, indent=None, separators=(',', ':'))
print(len(lotes), 'lotes', len(fundos), 'fundos', len(mob), 'peças', 'ERROS', ERR); [print(l['id'], l['lado'], l['frente'], 'fundo', l['fundo'], 'alt', l['altura_m'], 'recuo', l['recuo_da_guia_m'], 'divisa', l['divisa_x']) for l in lotes]; print(rua['eixo'], rua['meia'], rua['calcada'])
