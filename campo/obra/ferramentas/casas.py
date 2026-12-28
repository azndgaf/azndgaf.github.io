#!/usr/bin/env python3
"""A rua de casas: liga a Luís Coelho, pelo lado de cima da ladeira, ao trecho residencial levantado pela Cidade, e junta tudo no dados/augusta.json. Rode depois do quadra2.py.
Entradas (campo/cidade/dados, GeoSampa, CC BY-SA 4.0): rua-frontino-guimaraes.json (rua, rotatória, relevo), rua-casas-fase2.json (18 casas) e casas-entrar.json (porta, janela, caixa de dentro).
Terreno, volume, largura e ladeira são medidos. O lugar na cidade, o nome da rua, a fachada, o muro e o morador são criação nossa e não descrevem as casas que existem lá."""
import json, os, math, numpy as np
from scipy.ndimage import spline_filter
from shapely.geometry import Polygon, box
from shapely import affinity
A = os.path.dirname(os.path.abspath(__file__)); le = lambda p: json.load(open(A + p)); n2 = lambda v: round(float(v), 2)
D = le('/../dados/augusta.json'); F = le('/../../cidade/dados/rua-frontino-guimaraes.json'); C2 = le('/../../cidade/dados/rua-casas-fase2.json'); CE = {c['id']: c for c in le('/../../cidade/dados/casas-entrar.json')['casas']}
D['lotes'] = [l for l in D['lotes'] if l['tipo'] not in ('casa', 'murada')]
lc = next(r for r in D['ruas'] if r['id'] == 'luis-coelho'); lc.update({k: v for k, v in next(r for r in le('/../../cidade/dados/augusta-1-2.json')['ruas'] if r['id'] == 'luis-coelho').items() if k != 's'}); fr = next(r for r in F['ruas'] if r['id'] == 'frontino')
# ---- de lá para cá: o ponto z0 da rua de casas cai no fim da Luís Coelho medida, no mesmo rumo
fim, ant = lc['eixo'][-1], lc['eixo'][-2]; rw = math.atan2(fim[0] - ant[0], fim[1] - ant[1])
i0 = next(i for i, e in enumerate(fr['eixo']) if e[1] > 209); a0, a1 = fr['eixo'][i0], fr['eixo'][i0 + 1]; rl = math.atan2(a1[0] - a0[0], a1[1] - a0[1]); G = rw - rl; cg, sg = math.cos(G), math.sin(G)
P0 = (fim[0] + 4 * math.sin(rw), fim[1] + 4 * math.cos(rw)); DY = fim[2] + .12 - a0[2]
T = lambda p: [n2(P0[0] + (p[0] - a0[0]) * cg + (p[1] - a0[1]) * sg), n2(P0[1] - (p[0] - a0[0]) * sg + (p[1] - a0[1]) * cg)]
def V(p): x, z = p; return [x * cg + z * sg, -x * sg + z * cg]
def volta(x, z): dx, dz = x - P0[0], z - P0[1]; return a0[0] + dx * cg - dz * sg, a0[1] + dx * sg + dz * cg
Y = lambda y: n2(y + DY)
# ---- a rua: um eixo só, para não haver cruzamento de mentira na emenda. `lisa`: daqui para a frente não há faixa pintada
eixo = [e for e in lc['eixo']]; meia = list(lc['meia']); calc = list(lc['calcada']); comp = sum(math.dist(eixo[i][:2], eixo[i + 1][:2]) for i in range(len(eixo) - 1))
for e, m, c in zip(fr['eixo'][i0:], fr['meia'][i0:], fr['calcada'][i0:]): eixo.append([*T(e), Y(e[2])]); meia.append(m); calc.append(c)
lc.update(eixo=eixo, meia=meia, calcada=calc, lisa=n2(comp - 14), termina=True, mao='dupla', nota='até x = 627, Luís Coelho medida; dali em diante, rua de casas medida em outro bairro e trazida para cá')
R = F['rotatoria']; RC = T(R['centro']); re, ri = R['raio_guia_externa'], R['raio_ilha']; rm, mr = (re + ri) / 2, (re - ri) / 2; YR = Y(R['y'])
D['ruas'] = [r for r in D['ruas'] if r['id'] != 'rotatoria'] + [dict(id='rotatoria', nome='Rotatória', tipo='residencial', piso='asfalto', faixas=1, mao='unica', sentido=1, disco=[RC[0], RC[1], n2(rm)], lisa=0, eixo=[[n2(RC[0] + rm * math.sin(k / 24 * 2 * math.pi)), n2(RC[1] + rm * math.cos(k / 24 * 2 * math.pi)), YR] for k in range(25)], meia=[[n2(mr), n2(mr)]] * 25, calcada=[[1.6, 1.6]] * 25)]
# ---- chão: uma superfície só. Lê as duas, mistura em 14 m na emenda e refaz os coeficientes
def leitor(r):
    M = np.array(r['mm'], float).reshape(r['nz'], r['nx']); b = lambda t: np.array([(1 - t) ** 3, 3 * t ** 3 - 6 * t * t + 4, -3 * t ** 3 + 3 * t * t + 3 * t + 1, t ** 3]) / 6
    def f(x, z):
        u = min(max((x - r['x0']) / r['passo'], 0), r['nx'] - 3.001); v = min(max((z - r['z0']) / r['passo'], 0), r['nz'] - 3.001); i, j = int(u), int(v); return r['y0'] + float(b(v - j) @ M[j:j + 4, i:i + 4] @ b(u - i)) / 1000
    return f
RA = le('/../../cidade/dados/augusta-1-2.json')['relevo']; ha, hf = leitor(RA), leitor(F['relevo']); H = 2.0; x0, z0 = RA['x0'], RA['z0']; nx, nz = int((776 - x0) / H) + 1, RA['nz']
ss = lambda a, b, t: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, (t - a) / (b - a)))); S = np.zeros((nz, nx))
for j in range(nz):
    for i in range(nx):
        x, z = x0 + (i - 1) * H, z0 + (j - 1) * H; t = ss(P0[0] - 12, P0[0] + 2, x); S[j, i] = (ha(x, z) if t < 1 else 0) * (1 - t) + ((hf(*volta(x, z)) + DY) if t > 0 else 0) * t
S = np.clip(S, -14, 1.5); y0 = float(S.mean()); K = spline_filter(S - y0, order=3, mode='nearest') * 1000
D['relevo'] = dict(tipo='bspline3', x0=x0, z0=z0, passo=H, nx=nx, nz=nz, y0=round(y0, 3), mm=[int(round(v)) for v in K.ravel()], nota='asfalto no eixo. Junta o relevo da Augusta e o da rua de casas, os dois do GeoSampa.')
# ---- casas
def frente(a, b, dentro):   # ordem em que a normal (-tz, tx) olha para a rua
    t = (b[0] - a[0], b[1] - a[1]); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); return [b, a] if (-t[1]) * (dentro[0] - m[0]) + t[0] * (dentro[1] - m[1]) > 0 else [a, b]
ENTRA = ['d25', 'd22', 'd31', 'd23', 'd24', 'd26', 'd30', 'd32', 'e16', 'e18']
for c in C2['casas']:
    e = CE[c['id']]; k = c['casa']; cont = [T(p) for p in c['contorno']]; pol = Polygon(cont); a, b = frente(T(c['frente'][0]), T(c['frente'][1]), (pol.centroid.x, pol.centroid.y)); L = math.dist(a, b); tx, tz = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    if e.get('interior'):
        I = e['interior']; O = T([I['origem'][0], I['origem'][2]]); ya = Y(I['origem'][1]); q = V([e['porta']['em'][0] - I['origem'][0], e['porta']['em'][1] - I['origem'][2]]); l = math.hypot(*q); X = (q[0] / l, q[1] / l); W, Pf = I['nx'] * .15, I['nz'] * .15; lv = I['lateral_livre_m']; m0, m1 = min(.42, max(.06, lv['x0'] - .04)), min(.42, max(.06, lv['x1'] - .04)); pd = I['pe_direito_m']; pt = dict(x=e['porta']['x'], larg=e['porta']['larg'], alt=e['porta']['alt']); jn = e['janelas']; dg = (e.get('degraus') or {}).get('quantos', 2); cam = [T(p) for p in e['caminho']]
    else:                    # sem caixa de dentro: corpo reto atrás da varanda
        X = (-tx, -tz); W = L - 1.6; rc = c['recuo_m'] + 1.2; O = [n2(b[0] - tx * .8 + tz * rc), n2(b[1] - tz * .8 - tx * rc)]; ya = Y(c['piso_y'][0] + .35); Pf = 9; m0 = m1 = .1; pd = 2.7; pt = dict(x=W * .3, larg=.9, alt=2.1); jn = [dict(andar=0, de=W * .5, ate=W * .5 + 1.5, peitoril=.95, topo=2.15), dict(andar=0, de=W * .78, ate=W * .78 + 1.3, peitoril=.95, topo=2.15)]; dg = 2; cam = []
    Zi = (-X[1], X[0]); alvo = pol.buffer(-.12); corpo = lambda d, f=1: Polygon([(O[0] + X[0] * x + Zi[0] * z, O[1] + X[1] * x + Zi[1] * z) for x, z in ((-m0, 0), (W + m1, 0), (W + m1, d), (-m0, d))])
    casa_p = [Polygon([T(p) for p in q]).buffer(0) for q in k['contornos']]; funda = max([(p[0] - O[0]) * Zi[0] + (p[1] - O[1]) * Zi[1] for q in casa_p for p in q.exterior.coords if q.distance(corpo(3)) < .5] + [Pf]); prof = max(Pf + .15, min(funda, Pf + 6))
    while prof > Pf + .15 and corpo(prof).difference(alvo).area > .05: prof -= .25
    # o que da casa medida sobra na frente do corpo reto (garagem coberta, varanda, quarto avançado)
    av = [q for q in (casa_p[0].difference(corpo(40)),) ]
    # edícula com laje no fundo, encostada na divisa: lavanderia embaixo, caminho por cima
    edi = None
    for sx in ((0, 1) if len(D['lotes']) % 2 else (1, 0)):
        for w_, d_, dz in ((3.2, 2.8, 1.5), (2.8, 2.4, 1.5), (2.4, 2.2, 1.3), (2.1, 2.0, 1.2), (2.1, 2.0, 2.4)):
            for desl in (0, .5, 1.0, -.5):
                x_ = (-m0 + w_ / 2 - desl) if sx == 0 else (W + m1 - w_ / 2 + desl); z_ = max(prof, Pf + .15) + dz + d_ / 2; cx, cz = O[0] + X[0] * x_ + Zi[0] * z_, O[1] + X[1] * x_ + Zi[1] * z_; q_ = Polygon([(cx + X[0] * a_ * w_ / 2 + Zi[0] * b_ * d_ / 2, cz + X[1] * a_ * w_ / 2 + Zi[1] * b_ * d_ / 2) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
                if edi is None and pol.buffer(-.16).contains(q_) and pol.buffer(-1.1).intersection(q_).area < q_.area * .93: edi = [n2(cx), n2(cz), n2(w_ / 2), n2(d_ / 2)]
    port = [dict(papel=p['papel'], de=T(p['de']), ate=T(p['ate']), alt=p['alt'], tipo=p['tipo'], cor=p['cor']) for p in c['portoes']]
    mu = {q: v for q, v in c['muro'].items() if q != 'trechos'}; mu['trechos'] = [[T(t['de']), T(t['ate'])] for t in c['muro']['trechos']]
    D['lotes'].append(dict(id=c['id'], numero=c['numero_jogo'], rua='luis-coelho', lado='sul' if c['id'][0] == 'd' else 'norte', frente=[a, b], fundo=n2(min(c['fundo_m'], 34)), altura_m=n2(k['altura_m'] + 1.2), andares=k['andares'], uso='residencial', tipo='casa', cor=k['cor'], estado=c.get('estado', .4), terreo=[], poli=cont, vagas=c['vagas'],
        casa=dict(origem=[O[0], ya, O[1]], x=[round(X[0], 5), round(X[1], 5)], larg=n2(W), dentro=n2(Pf), prof=n2(max(prof, Pf + .15)), folga=[n2(m0), n2(m1)], pd=pd, porta=pt, janelas=jn, degraus=dg, caminho=cam, entra=c['id'] in ENTRA, ano=k['ano'], estilo=k['estilo'], parede=k['parede'], telhado=k['telhado'], esquadria=k['esquadria'], geminada=k['geminada'], semente=e.get('semente', 1), quem=e.get('quem'), **({'planta': e['plantas'][0]} if e.get('plantas') else {})),
        muro=mu, portoes=port, edicula=edi, arvores=[dict(em=T(t['em']), altura=t['altura_m'], copa=t['copa_m'], onde=t.get('onde')) for t in c['arvores']], jardim=c['jardim'], detalhes=c['detalhes'], fonte='terreno e volume: GeoSampa; o resto é nosso'))
# ---- o que fecha a vista: muro comprido na travessa e em volta da rotatória
def murada(i, a, b, dentro, **k): a, b = frente(a, b, dentro); D['lotes'].append(dict(id=i, rua='luis-coelho', lado='sul', frente=[[n2(v) for v in a], [n2(v) for v in b]], fundo=k.pop('fundo', 5), altura_m=k.get('alt', 2.6), andares=1, uso='muro', tipo='murada', cor=k.pop('cor', '#b9b2a2'), estado=k.pop('estado', .6), terreo=[], **k))
def na_borda(lado, x):       # ponto na linha dos muros, seguindo a largura da rua
    for i in range(len(eixo) - 1):
        if eixo[i][0] <= x <= eixo[i + 1][0]:
            t = (x - eixo[i][0]) / (eixo[i + 1][0] - eixo[i][0]); j = 1 if lado < 0 else 0; f = lambda L: L[i][j] + (L[i + 1][j] - L[i][j]) * t; dx, dz = eixo[i + 1][0] - eixo[i][0], eixo[i + 1][1] - eixo[i][1]; l = math.hypot(dx, dz); w = f(meia) + f(calc); return [eixo[i][0] + (eixo[i + 1][0] - eixo[i][0]) * t - dz / l * lado * w, eixo[i][1] + (eixo[i + 1][1] - eixo[i][1]) * t + dx / l * lado * w]
sul = [l for l in D['lotes'] if l['id'] == 'd22'][0]['frente']; nor = [l for l in D['lotes'] if l['id'] == 'e13'][0]['frente']; xs, xn = min(sul, key=lambda p: p[0]), min(nor, key=lambda p: p[0])
murada('mur-s', na_borda(1, 615.6), [xs[0] - .05, xs[1]], (625, 215), alt=2.9, cor='#c2b49a', hera=.55, portao=[.62, 3.2]); murada('mur-n', na_borda(-1, 604.5), [xn[0] - .05, xn[1]], (625, 140), alt=2.7, cor='#a9b0a6', hera=.15, mural=True, portao=[.2, 3.0])
# volta da rotatória: da divisa do d32 à do e19, em lances retos
ang = lambda p: math.atan2(p[0] - RC[0], p[1] - RC[1]); d32, e19 = [[l for l in D['lotes'] if l['id'] == i][0]['frente'] for i in ('d32', 'e19')]; pa, pb = max(d32, key=lambda p: p[0]), max(e19, key=lambda p: p[0]); t0, t1 = ang(pa), ang(pb); t1 = t1 + 2 * math.pi if t1 < t0 else t1; RM = re + 1.75; N = 6
pts = [pa] + [[RC[0] + RM * math.sin(t0 + (t1 - t0) * i / N), RC[1] + RM * math.cos(t0 + (t1 - t0) * i / N)] for i in range(1, N)] + [pb]
est = [dict(alt=2.5, cor='#d9cdb4', hera=.35), dict(alt=2.8, cor='#8f5a45', portao=[.5, 3.4]), dict(alt=2.4, cor='#c9ccc6', hera=.8), dict(alt=2.7, cor='#6f7d74', portao=[.45, 2.8]), dict(alt=2.5, cor='#d8c08a', hera=.2), dict(alt=2.6, cor='#b7b0a4', hera=.5)]
for i in range(N): u, v = pts[i], pts[i + 1]; m = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2); murada(f'mur-r{i}', u, v, (m[0] * 2 - RC[0], m[1] * 2 - RC[1]), **est[i])
# ---- fundos: sai o que caiu em cima do bairro; atrás dos quintais entram volumes baixos, criação nossa, para a rua não acabar no vazio
todos = [Polygon(l['poli']) for l in D['lotes'] if l['tipo'] == 'casa']; rua = Polygon(); from shapely.geometry import LineString, Point
from shapely.ops import unary_union
rua = unary_union([LineString([e[:2] for e in eixo]).buffer(8.6), Point(*RC).buffer(17)]); bairro = unary_union([p.buffer(.6) for p in todos] + [rua])
D['fundos'] = [f for f in D['fundos'] if f.get('de') != 'casas' and not Polygon(f['contorno']).buffer(0).intersects(bairro)]
import random; rnd = random.Random(7); fora = bairro.buffer(5); feitos = [Polygon(f['contorno']).buffer(0) for f in D['fundos']] + [Polygon([l['frente'][0], l['frente'][1], *[[p[0] + (l['frente'][1][1] - l['frente'][0][1]) / math.dist(*l['frente']) * l['fundo'], p[1] - (l['frente'][1][0] - l['frente'][0][0]) / math.dist(*l['frente']) * l['fundo']] for p in l['frente'][::-1]]]) for l in D['lotes'] if l['tipo'] not in ('casa', 'murada')]
nov = 0
for gx in range(604, 792, 15):
    for gz in range(112, 282, 15):
        gx, gz = gx + rnd.uniform(-2.5, 2.5), gz + rnd.uniform(-2.5, 2.5); w, d = rnd.uniform(9, 14), rnd.uniform(9, 14); q = affinity.rotate(box(gx - w / 2, gz - d / 2, gx + w / 2, gz + d / 2), rnd.uniform(-9, 9)); dist = q.distance(bairro)
        if dist < 4 or any(q.distance(f) < 2 for f in feitos): continue
        alt = rnd.choice([5.5, 6.2, 7, 8.4, 9.6]) if dist < 30 or rnd.random() < .6 else rnd.uniform(24, 52); feitos.append(q); D['fundos'].append(dict(altura_m=n2(alt), contorno=[[n2(x), n2(z)] for x, z in list(q.exterior.coords)[:4]], de='casas')); nov += 1
# ---- mobília da rua
perto = lambda x, z: min(((x - e[0]) ** 2 + (z - e[1]) ** 2, e) for e in eixo)[1]; giro = lambda x, z, e: n2(math.degrees(math.atan2(e[0] - x, e[1] - z)))
M = [m for m in D['mobilia'] if m.get('de') != 'casas' and not (m['tipo'] == 'tapume' and abs(m['x'] - 592) < 1)]; po = lambda t, x, z, **k: M.append(dict(tipo=t, x=n2(x), z=n2(z), de='casas', **k))
def nac(x, lado, d): e = na_borda(lado, x); i = min(range(len(eixo)), key=lambda i: abs(eixo[i][0] - x)); c = eixo[i]; q = perto(*e); l = math.dist(e, q[:2]); return e[0] + (q[0] - e[0]) / l * d, e[1] + (q[1] - e[1]) / l * d
for m in C2['mobilia']:
    x, z = T([m['x'], m['z']]); q = perto(x, z) if math.dist((x, z), RC) > 16 else [*RC, 0]
    if m['tipo'] == 'arvore': po('arvore', x, z, porte=m.get('porte', .6), giro=0)
    if m['tipo'] == 'poste': po('poste', x, z, giro=giro(x, z, q), luz=True)
po('arvore', *RC, porte=1.05, giro=0)
for l in D['lotes']:
    if l['tipo'] == 'casa':
        yj = l['casa']['origem'][1] - l['casa']['degraus'] * .17
        for t in l['arvores']: po('arvore', *t['em'], porte=n2(min(.95, max(.05, (t['altura'] - 3.2) / 6))), giro=0, y=n2(yj))
# degraus para quem foge por cima: caixa de força colada no muro, caçamba na guia
for x, s in ((620.5, 1), (647, -1)): e = nac(x, s, .34); po('caixa_eletrica', *e, giro=giro(*e, perto(*e)))
for x, s in ((667.5, -1), (690.5, 1)): e = nac(x, s, 1.75 + 1.05); q = perto(*e); i = eixo.index(q); po('cacamba', *e, giro=n2(giro(*e, q)))
for x in (606, 623.5): X_, Z_ = nac(x, 1, 1.75 + .9); po('poste', X_, Z_, giro=giro(X_, Z_, perto(X_, Z_)), luz=True)
for x, p in ((612, .6), (630, .72)): X_, Z_ = nac(x, 1, 2.1); po('arvore', X_, Z_, porte=p, giro=0)
# o braço da luminária sai para trás do poste (giro + 180): vira todo mundo para a pista mais próxima
retas = [(a, b) for r in D['ruas'] if not r.get('disco') for a, b in zip(r['eixo'], r['eixo'][1:])]
def pista(x, z):
    best = None
    for a, b in retas:
        dx, dz = b[0] - a[0], b[1] - a[1]; t = min(1, max(0, ((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz))); q = (a[0] + dx * t, a[1] + dz * t); d = math.dist(q, (x, z))
        if best is None or d < best[0]: best = (d, q)
    return RC if math.dist(RC, (x, z)) < 16 else best[1]
for m in M:
    if m['tipo'] == 'poste':
        q = pista(m['x'], m['z']); g = math.radians(m['giro']); n = (math.sin(g), math.cos(g))
        if n[0] * (q[0] - m['x']) + n[1] * (q[1] - m['z']) > 0: m['giro'] = n2((m['giro'] + 360) % 360 - 180)
D['mobilia'] = M
pis = dict(d22='caquinho', d23='ladrilho', d24='concreto', d25='granito', d26='remendo', d27='caquinho', d28='caquinho', d29='ladrilho', d30='granito', d31='mosaico', d32='concreto', e13='remendo', e14='caquinho', e15='granito', e16='ladrilho', e17='concreto', e18='remendo', e19='remendo')
for l in D['lotes']:
    if l['tipo'] == 'casa': l['piso'] = pis[l['id']]
    if l['tipo'] == 'murada': l['piso'] = 'remendo'
D['marcos'] = [m for m in D.get('marcos', []) if m['tipo'] != 'baldio'] + [dict(tipo='baldio', x=616 + i * 32, z=128 + j * 32, r=16, h=0) for i in range(6) for j in range(5)]
json.dump(D, open(A + '/../dados/augusta.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('emenda', [n2(v) for v in P0], 'giro', round(math.degrees(G), 1), 'dy', n2(DY), 'rotatória', RC, YR, '| casas', len(todos), 'lotes', len(D['lotes']), 'fundos', len(D['fundos']), 'novos', nov, 'KB', os.path.getsize(A + '/../dados/augusta.json') // 1024)
b = bairro.bounds; print('bairro', [round(v) for v in b]); [print(l['id'], l['casa']['origem'], l['casa']['larg'], l['casa']['prof'], l['casa']['folga']) for l in D['lotes'] if l['tipo'] == 'casa']
