"""Base da rua para a Unreal: Avenida Paulista, da Augusta para o MASP, num arquivo só (../dados/base-paulista.json, formato obra-1).
Os blocos de campo/unreal/prontos/base/ são cortes deste arquivo: base_despeja.mjs e base_monta.py.
Guia, calçada, árvore, poste, cota: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0 (entrada/viaj0, via0, cotj0, cot0). Contorno e altura dos prédios: © colaboradores do OpenStreetMap, ODbL. Fachada, loja e cor: nossas.
Eixos do jogo: x rumo à Consolação, z rumo ao centro, y para cima; y = 0 no asfalto da Augusta em z = 24. Uso: OSM=.../osm_avenida.json python3 base_rua.py"""
import json, math, os, sys, random, numpy as np
from pyproj import Transformer
from shapely.geometry import Polygon
from scipy.interpolate import PchipInterpolator
import lib
TR = Transformer.from_crs(4326, 31983, always_xy=True); r2 = lambda v: round(float(v), 2)
eixo = lambda x: -3.17+.0148*(x-571)                       # medido: guias em 507 a 637
MEIA, CALC = 14.05, (9.0, 9.8)                              # calçada ímpar, par
# altura do asfalto por z, em volta da Augusta: 816,0 em z 24, 816,55 no eixo da Paulista, 816,15 em z -58, 816 em -77, 815 em -120
_c = PchipInterpolator([-140, -120, -77.5, -58.6, -24, -3, 21, 24, 60], [-1.4, -1, 0, .15, .44, .55, 0, 0, 0])
def base(x, z): return float(_c(max(-140, min(60, z))))
X0, X1, Z0, Z1, H = 440, 790, -146, 46, 2.
nx, nz = int((X1-X0)/H)+1, int((Z1-Z0)/H)+1
rel = dict(x0=X0-H, z0=Z0-H, passo=H, nx=nx+3, nz=nz+3, y0=0, mm=[round(base(X0+(i)*H, Z0+(j)*H)*1000) for j in range(-1, nz+2) for i in range(-1, nx+2)])
rel['x0'], rel['z0'] = X0, Z0                               # o primeiro nó da B-spline fica uma casa antes
ruas = [dict(id='paulista', nome='Avenida Paulista', tipo='avenida', piso='asfalto', faixas=8, mao='dupla', fecha=True, piso_calcada='grafite', eixo=[[x, r2(eixo(x)), 0] for x in range(X0, X1+1, 50)], meia=[[MEIA, MEIA]]*8, calcada=[[9.0, 9.8]]*8),
  dict(id='augusta', nome='Rua Augusta', tipo='secundaria', piso='asfalto', faixas=3, mao='dupla', fecha=True, piso_calcada='grafite', eixo=[[574.8, -98, 0], [574.0, -69, 0], [573.6, -45, 0], [573.5, -30, 0], [572.9, -7, 0], [571.3, 13, 0], [571, 20, 0], [571, 24, 0]], meia=[[5.5, 5.5]]*3+[[5.9, 5.7], [7, 6.4], [7.5, 7.5], [7.5, 7.5], [7.5, 7.5]], calcada=[[2.6, 3]]*8)]
L = lambda w, ramo, atlas=None, **k: dict(tipo='loja', larg=w, ramo=ramo, **({'atlas': atlas} if atlas else {}), **k); P = lambda w=2.6: dict(tipo='portaria', larg=w); S = lambda w=4.2: dict(tipo='sala', larg=w); G = lambda w=3.4: dict(tipo='garagem', larg=w)
lotes = []
def lote(id, lado, x0, x1, z, fundo, h, andares, tipo, decada, material, cor, terreo, estado=.3, z1=None, **k):
    a, b = [x0, z], [x1, z if z1 is None else z1]; lotes.append(dict(id=id, rua='paulista', lado=lado, frente=[a, b] if lado == 'impar' else [b, a], fundo=fundo, altura_m=h, andares=andares, tipo=tipo, decada=decada, material=material, cor=cor, estado=estado, comercio_no_terreo=True, piso='grafite', terreo=terreo, **k))
# as duas esquinas do lado ímpar (as do lado par já estão em exporta/obra: p1712 e i1693)
lote('b2150', 'impar', 581.2, 604.2, -26.8, 34, 78.8, 22, 'comercial', 1979, 'granilite', '#6f6358', [L(6.2, 'banco', 'Banco do Latino', vitrine=True), P(4.2), L(5.6, 'cafe', vitrine=True)], .22, z1=-26.75, solto=True, esquina='esquerda', terreo_lado=[S(4), P(2.4), L(5.8, 'papelaria'), G(), S(4)])
lote('b2073', 'impar', 506, 566.3, -26.4, 46, 11.6, 3, 'galeria', 1958, 'concreto', '#b9b3a4', [L(6.4, 'livraria', vitrine=True), L(5.2, 'roupa'), dict(tipo='galeria', larg=5), L(6.0, 'discos'), L(5.2, 'otica'), L(5.6, 'cafe', vitrine=True), P(3), L(6.2, 'farmacia', vitrine=True)], .32, z1=-25.5, solto=True, esquina='direita', terreo_lado=[L(6, 'lanchonete', vitrine=True), P(2.4), L(5.2, 'chaveiro'), S(4)])
lote('b2181', 'impar', 616.2, 639.2, -26.5, 38, 79.9, 23, 'vidro', 2001, 'vidro', '#4c6b74', [S(5.2), P(5), S(5.2)], .1, z1=-26.1, solto=True)
lote('b2165', 'impar', 605, 615.4, -33, 34, 7.2, 2, 'comercial', 1972, 'reboco', '#a39a88', [L(5, 'lanchonete'), P(1.8)], .45)
lote('b2200', 'par', 616.2, 627, 22.1, 44, 78.5, 24, 'anos60', 1967, 'pastilha', '#bdb49a', [L(5.4, 'restaurante', vitrine=True), P(2.6)], .4, solto=True)
lote('b2190', 'par', 610.2, 615.8, 22.6, 20, 4.4, 1, 'comercial', 1975, 'reboco', '#8f8a80', [G(3.4)], .5)
# longe: o que se vê das esquinas e ainda não tem bloco. Retângulo do contorno do mapa
O = json.load(open(os.environ.get('OSM', '/home/claude/main/paulista/data/osm_avenida.json'))); usados = [Polygon([(l['frente'][0][0], l['frente'][0][1]), (l['frente'][1][0], l['frente'][1][1]), (l['frente'][1][0], l['frente'][1][1]+(-1 if l['lado'] == 'impar' else 1)*l['fundo']), (l['frente'][0][0], l['frente'][0][1]+(-1 if l['lado'] == 'impar' else 1)*l['fundo'])]).buffer(1) for l in lotes]
usados += [Polygon([(583, 21), (611, 21), (611, 72), (583, 72)]), Polygon([(524, 21), (562, 21), (562, 60), (524, 60)]), Polygon([(545, 24), (600, 24), (600, 520), (545, 520)])]
rua_ = [Polygon([(400, eixo(400)-23), (800, eixo(800)-23), (800, eixo(800)+22), (400, eixo(400)+22)]), Polygon([(566, -160), (581.5, -160), (581.5, 0), (566, 0)]), Polygon([(689, -160), (702, -160), (702, 160), (689, 160)])]; nl = 0
for p in O['predios']:
    q = np.array([lib.jogo(*TR.transform(a[1], a[0])) for a in p['geo'][:-1]]); c = q.mean(0); h = float(str(p['altura'] or 0).split(';')[0]) or float(p['andares'] or 0)*3.2
    if not (430 < c[0] < 740 and -135 < c[1] < 100) or h < 9 or len(q) < 4: continue
    pg = Polygon(q).buffer(0)
    if pg.area < 90 or any(pg.intersection(u).area > .12*pg.area for u in usados): continue
    impar = c[1] < 0; x0, x1, z0, z1 = q[:, 0].min(), q[:, 0].max(), q[:, 1].min(), q[:, 1].max(); k = math.sqrt(pg.area/((x1-x0)*(z1-z0))); mx = (x1+x0)/2; w = (x1-x0)*(1-(1-k)*.7); x0, x1 = mx-w/2, mx+w/2     # contorno torto vira retângulo de área parecida
    R = Polygon([(x0, z0), (x1, z0), (x1, z1), (x0, z1)])
    if any(R.intersection(u).area > 1 for u in rua_): continue
    g = random.Random(p['id']); t = g.choice(['comercial', 'anos60', 'anos60', 'vidro'] if h > 25 else ['comercial', 'galeria', 'anos60']); mat, cor = dict(comercial=('granilite', ['#b1a898', '#8c8072', '#c4bba9']), anos60=('pastilha', ['#c9bfa6', '#a9b3ab', '#b7a98f', '#c2b6b0']), vidro=('vidro', ['#4f6f92', '#4c6b74', '#5a6468']), galeria=('concreto', ['#b9b3a4', '#a7a297']))[t]
    lote('l'+p['id'][1:], 'impar' if impar else 'par', r2(x0), r2(x1), r2(z1 if impar else z0), r2(z1-z0), round(h, 1), max(2, round(h/3.4)), t, 1970, mat, g.choice(cor), [S(3.6), P(2.6)] if w < 16 else [S(4), P(3), S(4)], round(.25+.3*g.random(), 2), solto=True, longe=True); usados.append(R); nl += 1
# ---------- calçada: árvore e poste nos pontos do GeoSampa; o resto no lugar de costume (nosso)
mob = []; M = lambda t, x, z, giro=0, **k: mob.append(dict(tipo=t, x=r2(x), z=r2(z), giro=giro, **k))
for x, z, p in ((560.8, -19.4, .8), (551.5, -18.9, .95), (546.5, -19.9, .7), (540.8, -19.0, .9), (529.4, -18.9, .75)): M('arvore', x, z, porte=p)          # a de 532,3 cai na faixa: foi para 529,4; a de 537,6 saiu
for x in (507.1, 558.0, 613.1, 662): [M('poste', x, eixo(x), g, so_luz=True, alto=1.38, no_canteiro=True) for g in (0, 180)]
M('poste', 580.6, -33.4, 270, so_luz=True); M('poste', 566.8, -29.6, 90, so_luz=True)
faixas = [dict(rua='paulista', x=533.5, larg=5.0), dict(rua='paulista', x=617.9, larg=5.0), dict(rua='augusta', z=18.0, larg=3.4), dict(rua='augusta', z=-23.4, larg=3.4)]
g = lambda x, l: eixo(x)+l*MEIA                                   # z da guia
retencao = [dict(rua='paulista', sentido=1, x=529.6), dict(rua='paulista', sentido=1, x=558.4), dict(rua='paulista', sentido=1, x=614.0), dict(rua='paulista', sentido=-1, x=621.8), dict(rua='paulista', sentido=-1, x=587.4), dict(rua='paulista', sentido=-1, x=537.4), dict(rua='augusta', sentido=-1, z=21.2), dict(rua='augusta', sentido=1, z=-26.4)]
for x, s in ((529.2, 1), (558.0, 1), (613.6, 1), (622.2, -1), (587.8, -1), (537.8, -1)): M('semaforo', x, g(x, s)+s*.55, 180 if s > 0 else 0, sentido=s)
M('semaforo', 579.2, 21.3, 90, sentido='augusta-'); M('semaforo', 566.9, -26.6, 270, sentido='augusta+')
for x in (533.5, 617.9):
    for s in (1, -1): M('semaforo_ped', x+2.9, g(x, s)+s*.6, 180 if s > 0 else 0)
for x, z, r in ((562.8, 16.2, 90), (579.2, 16.2, 270), (567.0, -21.6, 90), (579.9, -21.6, 270)): M('semaforo_ped', x, z, r)
M('relogio', 548.5, g(548.5, 1)+1.3, 90); M('relogio', 599.5, g(599.5, -1)-1.3, 90); M('banca', 603.5, g(603.5, 1)+2.5, 180); M('banca', 554.6, g(554.6, -1)-3.4, 0)
for x, s in ((541, 1), (565.2+20, 1), (609, 1), (593, -1), (526.6, -1)): M('lixeira', x, g(x, s)+s*.7, 180 if s > 0 else 0)
M('placa', 550.5, g(550.5, 1)+.6, 90, qual='velocidade_40'); M('placa', 596, g(596, -1)-.6, 270, qual='proibido_estacionar'); M('caixa_eletrica', 606.8, 21.6, 180)
M('totem', 588.6, g(588.6, 1)+4.6, 180, texto='metro'); M('totem', 591.2, g(591.2, -1)-4.2, 0, texto='metro')
# fim do que existe: obra do metrô fecha a avenida depois da faixa de 618
for l, w in ((8.1, 11.6), (-8.1, 11.6), (0, 4.2), (18.8, 9), (-18.6, 8.6)): M('tapume', 625.5, eixo(625.5)+l, 270, larg=w)          # vira obra; some quando a Paulista abrir para a Consolação
marcos = [dict(tipo='canteiro', x0=a, x1=b, segue=True) for a, b in ((440, 530.6), (536.4, 560.6), (584.4, 615.0), (620.8, 700))]+[dict(tipo='tatil', x0=a, x1=b, z=z, segue=True) for z, l in ((MEIA+5.6, ((440, 559), (584, 700))), (-MEIA-5.4, ((440, 562.4), (583.6, 700)))) for a, b in l]
for m in marcos: m.update(x=(m['x0']+m['x1'])/2, z=m.get('z', 0), r=(m['x1']-m['x0'])/2, h=.2)
D = dict(formato='obra-1', trecho='base-paulista', plano=True, sobre='Avenida Paulista, da Augusta para o MASP. Base para a Unreal: mesmos eixos de quadra1.json e masp.json.', licenca='Guia, calçada, árvore, poste, cota: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0. Contorno e altura dos prédios: © colaboradores do OpenStreetMap, ODbL 1.0.',
  cota_zero_m=816.0, relevo=rel, ruas=ruas, lotes=lotes, fundos=[], mobilia=mob, marcos=marcos, faixas_pedestre=faixas, retencao=retencao, blocos=dict(cruzamento=[524, 626]), eixo_paulista='z = -3,17 + 0,0148 (x - 571)', meia_pista=MEIA)
json.dump(D, open('../dados/base-paulista.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(lotes), 'lotes,', nl, 'de longe,', len(mob), 'peças')
