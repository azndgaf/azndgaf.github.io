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
W = json.load(open('entrada/paulista-wfs.json')); sua = lambda t: (lambda q: q*q*(3-2*q))(max(0., min(1., t)))
# o trecho do MASP (masp.json) tem a avenida reta em z = 0 e as travessas 3 m para o lado. Daqui de x 524 até lá o traçado passa do real para o dele, aos poucos
_A = PchipInterpolator([170, 201, 298, 397, 460, 524, 540, 571, 800], [-10.5, -9.9, -7.75, -6.05, -4.93, -3.866, -3.629, -3.17, 0.219])          # eixo real, meio das guias do GeoSampa
real = lambda x: -3.17+.0148*(x-571) if x >= 524 else float(_A(x))
def eixo(x):
    if x >= 524: return -3.17+.0148*(x-571)
    if x <= 200: return 0.
    k = (x-200)/324; return -3.8656*(3*k*k-2*k**3)+.0148*324*(k**3-k*k)
def T(x, z): return x-3*sua((524-x)/324), z-real(x)+eixo(x)          # do mapa para o jogo
MEIA = 14.05; meia = lambda x: 13.8+.25*sua((x-200)/324); CALC = lambda x: (11.0-2.0*sua((x-480)/44), 10.6-.8*sua((x-480)/44))
# altura do asfalto. Em volta da Augusta manda o perfil atravessado: 816,0 em z 24, 816,55 no eixo, 816,15 em z -58, 815 em -120. Dali para o MASP manda o eixo: 816,76 em x 485, 817,06 em 373, 817,25 em 300, 817,9 em 198
_c = PchipInterpolator([-140, -120, -77.5, -58.6, -24, -3, 21, 24, 60], [-1.4, -1, 0, .15, .44, .55, 0, 0, 0]); _y = PchipInterpolator([160, 180, 197, 298, 373, 485, 524, 540], [1.9, 1.9, 1.9, 1.25, 1.06, .76, .55, .55])
def base(x, z):
    a = float(_c(max(-140, min(60, z))))
    if x >= 522: return a
    k = sua((522-x)/54); return a*(1-k)+float(_y(max(160, x)))*k
X0, X1, Z0, Z1, H = 176, 790, -146, 62, 2.
nx, nz = int((X1-X0)/H)+1, int((Z1-Z0)/H)+1
rel = dict(x0=X0, z0=Z0, passo=H, nx=nx+3, nz=nz+3, y0=0, mm=[round(base(X0+i*H, Z0+j*H)*1000) for j in range(-1, nz+2) for i in range(-1, nx+2)])          # o primeiro nó da B-spline fica uma casa antes
_x = list(range(176, 524, 12))+[524, 540, 590, 640, 690, 740, 790]
trav = lambda id, nome, pts, me, ca, **k: dict(id=id, nome=nome, tipo='local', piso='asfalto', faixas=2, mao='unica', fecha=True, piso_calcada='grafite', eixo=[[*map(r2, T(*p)), 0] for p in pts], meia=[[me, me]]*len(pts), calcada=[[ca, ca]]*len(pts), **k)
ruas = [dict(id='paulista', nome='Avenida Paulista', tipo='avenida', piso='asfalto', faixas=8, mao='dupla', fecha=True, piso_calcada='grafite', eixo=[[x, round(eixo(x), 3), 0] for x in _x], meia=[[round(meia(x), 3)]*2 for x in _x], calcada=[list(map(r2, CALC(x))) for x in _x]),
  dict(id='augusta', nome='Rua Augusta', tipo='secundaria', piso='asfalto', faixas=3, mao='dupla', fecha=True, piso_calcada='grafite', eixo=[[574.8, -98, 0], [574.0, -69, 0], [573.6, -45, 0], [573.5, -30, 0], [572.9, -7, 0], [571.3, 13, 0], [571, 20, 0], [571, 24, 0]], meia=[[5.5, 5.5]]*3+[[5.9, 5.7], [7, 6.4], [7.5, 7.5], [7.5, 7.5], [7.5, 7.5]], calcada=[[2.6, 3]]*8),
  trav('rocha-azevedo', 'Alameda Ministro Rocha Azevedo', [(262.9, -75), (262.7, -28), (262.4, 0), (262.1, 30), (261.6, 66)], 4.3, 3.6), trav('frei-caneca', 'Rua Frei Caneca', [(396.6, 0), (397.4, 16), (400.4, 40), (403.2, 66)], 4.1, 3.9), trav('padre-joao-manuel', 'Rua Padre João Manuel', [(434.6, -75), (434.7, -49), (435.0, -28), (435.2, -8)], 4.1, 3.5, termina=True)]
L = lambda w, ramo, atlas=None, **k: dict(tipo='loja', larg=w, ramo=ramo, **({'atlas': atlas} if atlas else {}), **k); P = lambda w=2.6: dict(tipo='portaria', larg=w); S = lambda w=4.2: dict(tipo='sala', larg=w); G = lambda w=3.4: dict(tipo='garagem', larg=w)
lotes = []
def lote(id, lado, x0, x1, z, fundo, h, andares, tipo, decada, material, cor, terreo, estado=.3, z1=None, **k):
    a, b = ((x0, z), (x1, z if z1 is None else z1)) if k.get('longe') else (T(x0, z), T(x1, z if z1 is None else z1)); a, b = [r2(a[0]), r2(a[1])], [r2(b[0]), r2(b[1])]; lotes.append(dict(id=id, rua='paulista', lado=lado, frente=[a, b] if lado == 'impar' else [b, a], fundo=fundo, altura_m=h, andares=andares, tipo=tipo, decada=decada, material=material, cor=cor, estado=estado, comercio_no_terreo=True, piso='grafite', terreo=terreo, **k))
# as duas esquinas do lado ímpar (as do lado par já estão em exporta/obra: p1712 e i1693)
lote('b2150', 'impar', 581.2, 604.2, -26.8, 34, 78.8, 22, 'comercial', 1979, 'granilite', '#6f6358', [L(6.2, 'banco', vitrine=True), P(4.2), L(5.6, 'cafe', vitrine=True)], .22, z1=-26.75, solto=True, esquina='esquerda', terreo_lado=[S(4), P(2.4), L(5.8, 'papelaria'), G(), S(4)])
lote('b2073', 'impar', 506, 566.3, -26.4, 46, 11.6, 3, 'galeria', 1958, 'concreto', '#b9b3a4', [L(6.4, 'livraria', vitrine=True), L(5.2, 'roupa'), dict(tipo='galeria', larg=5), L(6.0, 'discos'), L(5.2, 'otica'), L(5.6, 'cafe', vitrine=True), P(3), L(6.2, 'farmacia', vitrine=True)], .32, z1=-25.5, solto=True, esquina='direita', terreo_lado=[L(6, 'lanchonete', vitrine=True), P(2.4), L(5.2, 'chaveiro'), S(4)])
lote('b2181', 'impar', 616.2, 639.2, -26.5, 38, 79.9, 23, 'vidro', 2001, 'vidro', '#4c6b74', [S(5.2), P(5), S(5.2)], .1, z1=-26.1, solto=True)
lote('b2165', 'impar', 605, 615.4, -33, 34, 7.2, 2, 'comercial', 1972, 'reboco', '#a39a88', [L(5, 'lanchonete'), P(1.8)], .45)
lote('b2200', 'par', 616.2, 627, 22.1, 44, 78.5, 24, 'anos60', 1967, 'pastilha', '#bdb49a', [L(5.4, 'restaurante', vitrine=True), P(2.6)], .4, solto=True)
lote('b2190', 'par', 610.2, 615.8, 22.6, 20, 4.4, 1, 'comercial', 1975, 'reboco', '#8f8a80', [G(3.4)], .5)
# ---------- da Augusta para o MASP. Contorno e altura do mapa; nome, loja e fachada nossos
F = lambda n: [S(4.4), P(3.4), S(4.4)][:n]
lote('b2039', 'impar', 442.6, 505.6, -27.6, 46, 11.6, 3, 'galeria', 1958, 'concreto', '#b9b3a4', [L(6, 'restaurante', vitrine=True), L(5.4, 'papelaria'), L(5.2, 'instrumentos'), P(3), L(6.4, 'mercado', vitrine=True), L(5.2, 'roupa'), L(5.6, 'brecho'), L(6.2, 'cafe', vitrine=True)], .32, z1=-26.5, solto=True, esquina='esquerda', terreo_lado=[L(6, 'lanchonete'), S(4), P(2.4), L(5, 'chaveiro')])
lote('b1985', 'impar', 406.4, 427, -29.4, 42, 78.3, 23, 'anos60', 1969, 'pastilha', '#a8a79c', [L(5.6, 'banco', vitrine=True), P(4), L(5.4, 'livraria')], .33, solto=True, esquina='direita', terreo_lado=[S(4), P(2.4), S(4), G()])
lote('b1965', 'impar', 381, 401.2, -32, 6.2+27, 7.8, 2, 'comercial', 1983, 'granilite', '#8d8578', [L(6, 'farmacia', vitrine=True), P(2.4), L(5.6, 'otica')], .3)
lote('b1941', 'impar', 358.6, 380.4, -31.4, 34, 3.2, 1, 'estacionamento', 1990, 'reboco', '#8f8a80', [G(4)], .55)
lote('b1919', 'impar', 342, 356.8, -33, 34, 8.6, 2, 'sobrado', 1905, 'reboco', '#b48f6a', [P(1.8), S(3.6), S(3.6)], .62, solto=True)
lote('b1893', 'impar', 326.4, 341, -31.8, 30, 14.5, 4, 'anos60', 1962, 'pastilha', '#9fae a6'.replace(' ', ''), [L(5, 'salao'), P(2.2), L(4.4, 'tatuagem')], .42)
lote('b1811', 'impar', 228, 250, -31.6, 24, 8.7, 2, 'comercial', 1988, 'concreto', '#a59f92', [L(7, 'banco', vitrine=True), P(3.6), L(6.4, 'livraria', vitrine=True)], .25, solto=True)
lote('b1793', 'impar', 207.6, 224.4, -37.9, 40, 30, 9, 'anos40', 1951, 'reboco', '#c0b290', [L(5.2, 'lanchonete', vitrine=True), P(2.4), L(5, 'chaveiro')], .45, solto=True)
lote('b1777', 'impar', 203.4, 207.2, -30.4, 22, 3.6, 1, 'comercial', 1980, 'reboco', '#958f83', [L(2.8, 'boteco')], .55)
lote('b2064', 'par', 482.5, 519, 28.6, 48, 70.3, 20, 'comercial', 1976, 'concreto', '#a39c8d', [S(5), L(6, 'banco', vitrine=True), P(5), L(6, 'cafe', vitrine=True), S(5)], .3, solto=True)
lote('b2034', 'par', 463, 480.4, 19.4, 40, 69.2, 20, 'anos60', 1964, 'pastilha', '#b6a58c', [L(6, 'lanchonete', vitrine=True), P(2.8), L(5, 'discos')], .4, solto=True)
lote('b2006', 'par', 433, 457, 18.9, 30, 69.2, 20, 'vidro', 1998, 'vidro', '#55707a', [S(5), P(5.4), S(5)], .12, solto=True)
lote('b1992', 'par', 409, 425.3, 18.5, 27, 68.9, 20, 'anos60', 1961, 'pastilha', '#c4b79e', [L(5.4, 'farmacia'), P(2.6), L(5, 'papelaria')], .42, solto=True, esquina='direita', terreo_lado=[S(4), G(), S(4)])
lote('b1998', 'par', 425.9, 432.4, 19, 20, 4.6, 1, 'comercial', 1970, 'reboco', '#8a867c', [L(4.6, 'boteco')], .55)
lote('b2020', 'par', 457.6, 462.4, 19.6, 18, 4.2, 1, 'comercial', 1978, 'reboco', '#918b80', [G(3.2)], .5)
lote('b1938', 'par', 374.6, 392.6, 18.2, 40, 10.6, 3, 'galeria', 1971, 'concreto', '#aba596', [L(5.4, 'cafe', vitrine=True), P(2.6), L(5.6, 'roupa')], .34, solto=True, esquina='esquerda', terreo_lado=[S(4), P(2.4), S(4)])
lote('b1912', 'par', 356.5, 374.2, 17.9, 42, 59, 17, 'comercial', 1981, 'granilite', '#7c7266', [S(4.6), P(4.2), S(4.6)], .24, solto=True)
lote('b1900', 'par', 332.4, 349, 20.2, 40, 59.1, 17, 'vidro', 1996, 'vidro', '#5a6a5e', [S(4.4), P(4.4), S(4.4)], .15, solto=True)
lote('b1904', 'par', 349.6, 355.9, 18.4, 26, 6.4, 2, 'comercial', 1985, 'reboco', '#a09684', [L(4.6, 'salao')], .45)
lote('b1880', 'par', 310, 331.6, 19.0, 26, 13, 4, 'anos60', 1959, 'pastilha', '#a3b0ae', [L(6, 'mercado', vitrine=True), P(2.4), L(5.4, 'brecho')], .45)
lote('b1842', 'par', 273.4, 308.7, 24.6, 34, 93.5, 27, 'vidro', 2005, 'vidro', '#46606f', [S(6), L(7, 'cafe', vitrine=True), P(6), S(6)], .08, solto=True, esquina='direita', terreo_lado=[S(5), S(5)])
lote('b1804', 'par', 219.8, 250.1, 27.6, 40, 82.1, 22, 'comercial', 1967, 'concreto', '#98938a', [S(5), S(5), P(6), S(5)], .3, solto=True, esquina='esquerda')
lote('b1780', 'par', 196.6, 217.6, 24.6, 30, 3.2, 1, 'estacionamento', 1992, 'reboco', '#8f8a80', [G(4)], .5)
def praca(id, lado, x0, x1, z, fundo): a, b = T(x0, z), T(x1, z); a, b = list(map(r2, a)), list(map(r2, b)); lotes.append(dict(id=id, rua='paulista', lado=lado, tipo='praca', frente=[a, b] if lado == 'impar' else [b, a], fundo=fundo, altura_m=1, andares=1, estado=.4, piso='concreto', cor='#888888', terreo=[]))
# longe: o que se vê das esquinas e ainda não tem bloco. Retângulo do contorno do mapa
O = json.load(open(os.environ.get('OSM', '/home/claude/main/paulista/data/osm_avenida.json'))); usados = [Polygon([(l['frente'][0][0], l['frente'][0][1]), (l['frente'][1][0], l['frente'][1][1]), (l['frente'][1][0], l['frente'][1][1]+(-1 if l['lado'] == 'impar' else 1)*l['fundo']), (l['frente'][0][0], l['frente'][0][1]+(-1 if l['lado'] == 'impar' else 1)*l['fundo'])]).buffer(1) for l in lotes]
usados += [Polygon([(583, 21), (611, 21), (611, 72), (583, 72)]), Polygon([(524, 21), (562, 21), (562, 60), (524, 60)]), Polygon([(545, 24), (600, 24), (600, 520), (545, 520)])]
rua_ = [Polygon([(x, eixo(x)-24) for x in range(160, 801, 20)]+[(x, eixo(x)+24) for x in range(800, 159, -20)]), Polygon([(566, -160), (581.5, -160), (581.5, 0), (566, 0)]), Polygon([(689, -160), (702, -160), (702, 160), (689, 160)]), Polygon([(251, -160), (268, -160), (268, 160), (251, 160)]), Polygon([(389, 0), (403, 0), (409, 160), (396, 160)]), Polygon([(425, -160), (440, -160), (440, 0), (425, 0)]), Polygon([(100, -200), (196, -200), (196, 200), (100, 200)])]; nl = 0
for p in O['predios']:
    q = np.array([T(*lib.jogo(*TR.transform(a[1], a[0]))) for a in p['geo'][:-1]]); c = q.mean(0); h = float(str(p['altura'] or 0).split(';')[0]) or float(p['andares'] or 0)*3.2
    if not (196 < c[0] < 740 and -135 < c[1] < 100) or h < 9 or len(q) < 4: continue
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
# da Augusta para o MASP: árvore, poste do canteiro e ponto nos pontos do GeoSampa
for p in W['arvore']:
    x, z = T(*lib.jogo(*p)); lado = 1 if z > 0 else -1
    if 200 < x < 524 and abs(z-eixo(x)) < meia(x)+7: M('arvore', x, z, porte=round(.62+.4*((x*.618) % 1), 2))
for p in W['poste_canteiro']:
    x, z = T(*lib.jogo(*p))
    if 200 < x < 524: [M('poste', x, eixo(x), q, so_luz=True, alto=1.38, no_canteiro=True) for q in (0, 180)]
for p in W['ponto']: x, z = T(*lib.jogo(*p)); s_ = 1 if z > 0 else -1; M('ponto', x, eixo(x)+s_*(meia(x)+1.5), 180 if s_ > 0 else 0)
gg = lambda x, l: eixo(x)+l*meia(x); XF = [T(x, 0)[0] for x in (414.4, 318.5, 233.6)]; faixas += [dict(rua='paulista', x=r2(x), larg=4.6) for x in XF]
XR = T(262.4, 0)[0]
for x in XF:
    retencao += [dict(rua='paulista', sentido=1, x=r2(x-3.9)), dict(rua='paulista', sentido=-1, x=r2(x+3.9))]
    for q in (1, -1): M('semaforo', x-q*4.3, gg(x, q)+q*.55, 180 if q > 0 else 0, sentido=q); M('semaforo_ped', x+2.7, gg(x, q)+q*.6, 180 if q > 0 else 0)
retencao += [dict(rua='paulista', sentido=1, x=r2(XR-9.6)), dict(rua='paulista', sentido=-1, x=r2(XR+9.6))]
for q in (1, -1): M('semaforo', XR-q*10, gg(XR, q)+q*.55, 180 if q > 0 else 0, sentido=q)
faixas += [dict(rua='rocha-azevedo', z=r2(eixo(XR)+meia(XR)+7.2), larg=3.2), dict(rua='rocha-azevedo', z=r2(eixo(XR)-meia(XR)-7.2), larg=3.2), dict(rua='frei-caneca', z=r2(eixo(394)+meia(394)+7.2), larg=3.2), dict(rua='padre-joao-manuel', z=r2(eixo(432)-meia(432)-7.2), larg=3.2)]
for x, s_ in ((380.7, 1), (421.5, 1), (285, -1)): x = T(x, 0)[0]; M('banca', x, gg(x, s_)+s_*3.0, 180 if s_ > 0 else 0)
for i, x in enumerate(range(212, 520, 27)): s_ = 1 if i % 2 else -1; M('lixeira', x, gg(x, s_)+s_*.7, 180 if s_ > 0 else 0)
for x, s_ in ((470, 1), (365, -1), (300, 1), (244, -1)): M('relogio', x, gg(x, s_)+s_*1.3, 90)
for x, s_, q in ((500, -1, 'velocidade_40'), (372, 1, 'proibido_estacionar'), (330, -1, 'proibido_estacionar'), (280, 1, 'velocidade_40')): M('placa', x, gg(x, s_)+s_*.6, 90 if s_ > 0 else 270, qual=q)
for x, z in ((452, -1), (345, 1)): M('caixa_eletrica', x, eixo(x)+z*(meia(x)+9.6), 180 if z > 0 else 0)
# praça do 1853: gramado com árvore e grade. As árvores de dentro são nossas
praca('b1853', 'impar', 270.6, 325.8, -32, 34)
for i in range(16): x = 274+48*((i*.618) % 1); z = -37-24*((i*.377+.2) % 1); x, z = T(x, z); M('arvore', x, z, porte=[1.2, .95, 1.35, 1.1][i % 4])
for x0, x1 in ((270.8, 295), (301, 325.6)): a, b = T(x0, -32.2)[0], T(x1, -32.2)[0]; M('gradil', (a+b)/2, T((x0+x1)/2, -32.2)[1], 0, larg=r2(b-a))
for l, w in ((8.0, 11.6), (-8.0, 11.6), (0, 4.2), (19.3, 10.4), (-19.3, 10.4)): M('tapume', 200.5, eixo(200.5)+l, 90, larg=w)          # some quando o trecho do MASP entrar
# ponta das travessas: tapume, porque a rua ainda não continua
for x, z, w, q in ((XR, 45.6, 15.6, 180), (XR, -60.6, 15.6, 0), (T(401, 45)[0], 45.6, 15.6, 180), (T(434.6, -60)[0], -60.6, 15, 0)): M('tapume', x, z, q, larg=w)
marcos = [dict(tipo='canteiro', x0=a, x1=b, segue=True) for a, b in ((200, XF[2]-2.9), (XF[2]+2.9, XR-8.4), (XR+8.4, XF[1]-2.9), (XF[1]+2.9, XF[0]-2.9), (XF[0]+2.9, 530.6), (536.4, 560.6), (584.4, 615.0), (620.8, 700))]+[dict(tipo='tatil', x0=a, x1=b, z=z, segue=True) for z, l in ((MEIA+5.6, ((200, XR-8.5), (XR+8.5, 386.5), (405, 559), (584, 700))), (-MEIA-5.4, ((200, XR-8.5), (XR+8.5, 423), (441, 562.4), (583.6, 700)))) for a, b in l]
for m in marcos: m.update(x=(m['x0']+m['x1'])/2, z=m.get('z', 0), r=(m['x1']-m['x0'])/2, h=.2)
D = dict(formato='obra-1', trecho='base-paulista', plano=True, sobre='Avenida Paulista, da Augusta para o MASP. Base para a Unreal: mesmos eixos de quadra1.json e masp.json.', licenca='Guia, calçada, árvore, poste, cota: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0. Contorno e altura dos prédios: © colaboradores do OpenStreetMap, ODbL 1.0.',
  cota_zero_m=816.0, relevo=rel, ruas=ruas, lotes=lotes, fundos=[], mobilia=mob, marcos=marcos, faixas_pedestre=faixas, retencao=retencao, blocos={'cruzamento': [524, 626], 'paulista-464': [464, 524], 'paulista-404': [404, 464], 'paulista-344': [344, 404], 'paulista-284': [284, 344], 'paulista-224': [224, 284], 'paulista-200': [200, 224]}, tabela=dict(x=list(range(196, 701)), eixo=[round(eixo(x), 4) for x in range(196, 701)], meia=[round(meia(x), 4) for x in range(196, 701)]), cruza=[[558.2, 587.6], [r2(XR-9.8), r2(XR+9.8)]], eixo_paulista='de x 524 para cima, z = -3,17 + 0,0148 (x - 571); para baixo, a tabela', meia_pista=MEIA)
json.dump(D, open('../dados/base-paulista.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(lotes), 'lotes,', nl, 'de longe,', len(mob), 'peças')
