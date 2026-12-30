"""Carro virtual: quatro rodas correm a malha que foi exportada (não a função) por cima de todas as emendas. Reprova buraco e degrau acima de 1 cm.
python3 base_prova.py cruzamento [outros blocos em ordem]"""
import json, sys, os, math, numpy as np, collections
U = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../unreal/'); PAT = {l['id'] for l in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../dados/base-paulista.json')))['lotes'] if l['tipo'] == 'estacionamento'}; arqs = [f'prontos/base/{b}/{a}.gltf' for b in sys.argv[1:] for a in ('chao', 'predios')]+['exporta/obra/40_chao.gltf']; TRI = []
for f in arqs:
    g = json.load(open(U+f)); b = open(U+os.path.dirname(f)+'/'+g['buffers'][0]['uri'], 'rb').read()
    def ac(i): a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; return np.frombuffer(b, {5126: np.float32, 5125: np.uint32}[a['componentType']], a['count']*(3 if a['type'] == 'VEC3' else 1), v['byteOffset'])
    for n in g['nodes']:
        if not n['name'].startswith('chao') and n['name'] not in PAT or n['name'].endswith('_pixo'): continue          # folha e papel no chão não contam
        for p in g['meshes'][n['mesh']]['primitives']: P = ac(p['attributes']['POSITION']).reshape(-1, 3)+np.float32(n['translation'])+np.float32([570, 0, 20]); I = ac(p['indices']).reshape(-1, 3); TRI.append(P[I])
T = np.concatenate(TRI).astype(float); a, b, c = T[:, 0], T[:, 1], T[:, 2]; ar = (b[:, 0]-a[:, 0])*(c[:, 2]-a[:, 2])-(b[:, 2]-a[:, 2])*(c[:, 0]-a[:, 0]); T = T[abs(ar) > 1e-7]; G = collections.defaultdict(list)
for i, t in enumerate(T):
    for x in range(int(np.floor(t[:, 0].min()-.01)), int(np.floor(t[:, 0].max()+.01))+1):
        for z in range(int(np.floor(t[:, 2].min()-.01)), int(np.floor(t[:, 2].max()+.01))+1): G[x, z].append(i)
G = {k: np.array(v) for k, v in G.items()}
def y(x, z):
    i = G.get((math.floor(x), math.floor(z)))
    if i is None: return None
    t = T[i]; a, b, c = t[:, 0], t[:, 1], t[:, 2]; d = (b[:, 2]-c[:, 2])*(a[:, 0]-c[:, 0])+(c[:, 0]-b[:, 0])*(a[:, 2]-c[:, 2]); u = ((b[:, 2]-c[:, 2])*(x-c[:, 0])+(c[:, 0]-b[:, 0])*(z-c[:, 2]))/d; v = ((c[:, 2]-a[:, 2])*(x-c[:, 0])+(a[:, 0]-c[:, 0])*(z-c[:, 2]))/d; ok = (u > -1e-4) & (v > -1e-4) & (u+v < 1.0001)
    return float((u*a[:, 1]+v*b[:, 1]+(1-u-v)*c[:, 1])[ok].max()) if ok.any() else None
def corre(nome, pts, passo=.02):
    """pts: linha do carro. Rodas a 0,75 m de cada lado e 2,5 m de entre-eixos"""
    p = np.array(pts, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; q = np.arange(0, s[-1], passo); X = np.interp(q, s, p[:, 0]); Z = np.interp(q, s, p[:, 1]); tx, tz = np.gradient(X), np.gradient(Z); l = np.hypot(tx, tz); tx /= l; tz /= l; bur = 0; deg = (0, 0, 0)
    for lat in (-.75, .75):
        h = [y(x-b*lat, z+a*lat) for x, z, a, b in zip(X, Z, tx, tz)]; bur += sum(v is None for v in h); h = np.array([np.nan if v is None else v for v in h]); d = np.abs(np.diff(h)); d2 = np.abs(np.diff(h)[1:-1]-(np.diff(h)[:-2]+np.diff(h)[2:])/2)          # salto que a rampa vizinha não explica
        if len(d2) and np.nanmax(d2) > deg[0]: j = int(np.nanargmax(d2))+1; deg = (float(d2[j-1]), round(float(X[j]), 2), round(float(Z[j]), 2))
    print(f'{nome:34s} {s[-1]:6.1f} m  buracos {bur}  maior degrau {deg[0]*1000:.1f} mm em x {deg[1]} z {deg[2]}', 'OK' if not bur and deg[0] < .01 else 'REPROVADO'); return not bur and deg[0] < .01
TB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../dados/base-paulista.json')))['tabela']; eixo = lambda x: -3.17+.0148*(x-571) if x >= 524 else float(np.interp(x, TB['x'], TB['eixo'])); LX = lambda l, x1=624.4: [(x, eixo(x)+l) for x in np.r_[np.arange(XB, x1, 2), x1]]; XB = min(json.load(open(U+f'prontos/base/{b}/bloco.json'))['x_no_jogo'][0] for b in sys.argv[1:])+1.6; ok = []
def arco(p0, p1, p2, n=40): return [((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in np.linspace(0, 1, n)]
for x in (566.2, 568, 571, 573, 574.6): ok.append(corre(f'sobe a Augusta por x {x}', [(x-.4, 60), (x, 24), (571.9+(x-571)*.7, 0), (573.5+(x-571)*.6, -30), (573.8+(x-571)*.6, -60)]))
for l in (-12.6, -9.5, -6.5, -3.6, 3.6, 6.5, 9.5, 12.6): ok.append(corre(f'Paulista a {l} m do eixo', LX(l)))
ok.append(corre('Augusta, entra rumo ao MASP', [(574, 60), (574, 24)]+arco((573.5, 14), (573, -11), (556, eixo(556)-7))+LX(-7, 554)[::-1])); ok.append(corre('Paulista, desce a Augusta', [(530, eixo(530)+12)]+arco((556, eixo(556)+11), (568, eixo(568)+11), (568, 24))+[(567.5, 60)])); ok.append(corre('Paulista rumo ao MASP, desce', [(624, eixo(624)-4)]+arco((584, eixo(584)-4), (568.5, eixo(568)-3), (568.3, 24))+[(567.6, 60)]))
if XB < 230:
    for l in (17.5, 21.5, -17.5, -21.5):          # a pé pela calçada, de travessa em travessa
        for a, b in (((206, 250), (276, 380), (412, 520)) if l > 0 else ((206, 250), (276, 415), (447, 520))): ok.append(corre(f'a pé, {l} m do eixo, x {a} a {b}', [(x, eixo(x)+l) for x in range(a, b+1, 2)]))
    ok.append(corre('entra na Rocha Azevedo, centro', [(292, eixo(292)+7)][:0]+[(236, eixo(236)+11)]+arco((250, eixo(250)+11), (258.6, eixo(258)+11), (258.6, 22))+[(258.4, 42)])); ok.append(corre('Rocha Azevedo, atravessa', [(261, -56), (260.8, -30), (260.2, 0), (259.8, 20), (259.4, 42)])); ok.append(corre('entra na Padre João Manuel', [(460, eixo(460)-10)]+arco((446, eixo(446)-10), (434.0, eixo(434)-10), (433.6, -32))+[(433.5, -56)])); ok.append(corre('entra na Frei Caneca', [(372, eixo(372)+11)]+arco((386, eixo(386)+11), (395.6, eixo(395)+11), (396.6, 24))+[(399, 42)]))
for x in (561.7, 562.6, 580.6, 581.5, 583): ok.append(corre(f'a pé pela calçada, x {x}', [(x, 36), (x, 14)] if x < 583 else [(582.8, 24.6), (582.8, 14)]))
BX = [c for b in sys.argv[1:] for c in json.load(open(U+f'prontos/base/{b}/bloco.json'))['caixas']]; fora = []          # varre a calçada e o que vem atrás dela
P1 = json.load(open(U+'exporta/obra/dados/quadra1.json'))['lotes'] if os.path.exists(U+'exporta/obra/dados/quadra1.json') else json.load(open(U+'../obra/dados/quadra1.json'))['lotes']
def predio(x, z):
    for c in BX:
        a = math.cos(c['ang']); b = math.sin(c['ang']); dx, dz = x-c['x']-570, z-c['z']-20
        if abs(dx*a+dz*b) < c['hx']+.4 and abs(-dx*b+dz*a) < c['hz']+.4: return True
    return any(min(p[0] for p in l['frente'])-(l['fundo'] if l['lado'] == 'oeste' else 0) <= x <= max(p[0] for p in l['frente'])+(l['fundo'] if l['lado'] == 'leste' else 0) and min(p[1] for p in l['frente']) <= z for l in P1)
n = 0
for x in np.arange(XB, 624.6, .73):
    for z in np.arange(-60, 45 if x < 523 else 23.5, .73):
        if not predio(x, z): n += 1; y(x, z) is None and fora.append((round(float(x), 1), round(float(z), 1)))
print(f'varredura do chão fora dos prédios: {n} pontos, {len(fora)} sem chão', sorted({(round(a/4)*4, round(b/4)*4) for a, b in fora})[:16]); ok.append(not fora)
sys.exit(0 if all(ok) else 1)
