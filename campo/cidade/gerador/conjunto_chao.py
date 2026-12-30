"""Chão do Conjunto Palmeiral a partir de campo/palmeiral/planta/conjunto.json (metros; x leste, y norte). Lugar inventado: o relevo é desenho nosso.
Uma triangulação só para tudo (sem fresta entre peças) e uma altura por tipo de chão; onde duas alturas se encontram nasce a guia, o muro ou o corte.
python3 conjunto_chao.py /tmp/conj"""
import json, os, sys, math, numpy as np, triangle, shapely
from shapely.geometry import Polygon, LineString, Point, box, MultiPolygon
from shapely.ops import unary_union, polygonize
from shapely.affinity import rotate
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter, distance_transform_edt
AQ = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(AQ+'/../../palmeiral/planta/conjunto.json'))
A = math.radians(14); U = np.array([math.cos(A), math.sin(A)]); V = np.array([-math.sin(A), math.cos(A)]); W = lambda u, v: tuple(U*u+V*v)
# ---- cotas
Q0, PER, SOBE = 47.75, 36.2, 1.45          # primeira rua de dentro, distância entre elas, quanto sobe de uma para a outra
H1 = 6.15; DECK, TRILHO = 1.9, -5.3          # nível da primeira rua, da ponte e do trilho
def patamar(v):
    v = np.asarray(v, float); k = np.floor((v-Q0)/PER+.5); d = (v-Q0)/PER-k; a = np.clip((np.abs(d)*PER-5)/(PER/2-5), 0, 1); s = np.sign(d)*.5*(1-np.cos(a*math.pi/2))*1.0
    return H1+SOBE*(k+s)          # plano na boca de cada rua, ladeira entre elas
def cos_rampa(x, xs, ys):          # perfil com quina macia
    q = np.arange(xs[0]-30, xs[-1]+30, .5); p = gaussian_filter(np.interp(q, xs, ys), 10); return np.interp(x, q, p)
RUAS = {k: (LineString(r['linha']), r['largura']) for k, r in D['ruas'].items()}; HJ = float(patamar(np.dot((76, 90), V)))
perf_rua = lambda x: cos_rampa(x, [-260, -231, -176, -138, -12, 46, 72, 90], [0, 0, DECK, DECK, 5.55, 6.2, HJ, HJ])
AV = LineString(D['avenida']); TR = LineString(D['trilho']); SX = AV.project(Point(-246.5, 86)); perf_av = lambda s: -.012*(s-SX)*-1
# ---- casas: cada fileira tem frente, quintal e nível
FIL = {}
for i, s in enumerate(D['sobrados']): c = np.mean(s, 0); FIL.setdefault(round(float(c@V), 1), []).append((float(c@U), i))
linhas = []; U0C = 153.0775
for j, k in enumerate(sorted(FIL)):
    vc = np.mean([np.mean(D['sobrados'][i], 0)@V for _, i in FIL[k]]); f = 1 if j % 2 else -1; us = sorted(FIL[k]); fr = vc+f*4.15; rua = round((fr+f*5.6-Q0)/PER)
    vc = Q0+PER*rua-f*9.75; us = [(U0C+3.7*round((u-U0C)/3.7), i) for u, i in us]          # tira o arredondamento da planta: 3,70 exatos
    linhas.append(dict(v=vc, f=f, us=us, frente=vc+f*4.15, rua=rua, H=H1+SOBE*rua, u0=us[0][0]-1.85, u1=us[-1][0]+1.85, fundo=vc-f*8.35))
faixa = lambda u0, u1, v0, v1: Polygon([W(u0, v0), W(u1, v0), W(u1, v1), W(u0, v1)])
flat = lambda l, w: l.buffer(w, cap_style=2, join_style=1)
anel = Polygon(D['ruas']['Rua do Meio']['linha']+D['ruas']['Volta de Cima']['linha'][1:]+D['ruas']['Rua da Escola']['linha'][::-1][1:2])
# ---- blocos e estacionamento
BLO = []; _n = dict(A=0, B=0); NIV = dict(B1=6.0, B2=6.0, B3=7.6, B4=7.6, B5=7.6, B6=9.0, B7=9.0, B8=9.0, A1=4.75, A2=4.75, A3=5.85, A4=5.85, A5=4.5, A6=4.5, A7=5.55, A8=5.55)          # nível do pátio; a lâmina de cima fica 1,40 m acima, que é o nível da fileira seguinte
for b in D['blocos']:
    _n[b['grupo']] += 1; k = b['grupo']+str(_n[b['grupo']]); c = np.mean(b['patio'], 0); t = np.array(b['cima'][0])-b['cima'][3]; t = t/np.linalg.norm(t); w = np.mean(b['baixo'], 0)-c; w = w/np.linalg.norm(w); BLO.append(dict(nome=k, grupo=b['grupo'], num=_n[b['grupo']], c=c, t=t, w=w, L=NIV[k], viela=bool(b['viela'])))
ret = lambda b, u0, u1, w0, w1: Polygon([tuple(b['c']+b['t']*u+b['w']*w) for u, w in ((u0, w0), (u1, w0), (u1, w1), (u0, w1))])
for b in BLO: b['d'] = 18 if b['viela'] else 14.6; b['e'] = -13 if any(o['viela'] and np.linalg.norm(o['c']+o['t']*31-b['c']) < 3 for o in BLO) else -14.6
BL = [ret(b, b['e'], b['d'], -11.9, 17.4) for b in BLO]; FILAS = [('B', 5), ('B', 8), ('A', 2), ('A', 4), ('A', 6), ('A', 8)]          # rua de estacionamento na frente de cada fileira
_e = np.array([(9.5, 212.7), (1.5, 208), (-2.8, 198)]+[tuple(p) for p in D['estradinha']['linha'][2:]], float)          # a planta corta a quina do bloco B 6: a entrada desvia 5 m para oeste
for _ in range(3): _e = np.concatenate([_e[:1], np.stack([_e[:-1]*.75+_e[1:]*.25, _e[:-1]*.25+_e[1:]*.75], 1).reshape(-1, 2), _e[-1:]])
EST = LineString(_e); CHU = Polygon(D['churrasqueira'])
# ---- pista
av_p = flat(AV, 10.8); av_c = flat(AV, 15); cant = flat(AV, 1.0)
eixoR = LineString([(-246, 85), *D['ruas']['Rua do Conjunto']['linha'][1:]]); pr = [flat(eixoR, 5)]+[flat(l, w/2) for n, (l, w) in RUAS.items() if n != 'Rua do Conjunto']; pr += [Point(l.coords[i]).buffer(w/2) for n, (l, w) in RUAS.items() for i in (0, -1) if n != 'Rua dos Blocos' or i == 0]
LOT = unary_union([faixa(l['u0'], l['u1'], min(l['fundo'], l['frente']+l['f']*2.6), max(l['fundo'], l['frente']+l['f']*2.6)) for l in linhas])
for g_, n_ in FILAS:
    b = next(o for o in BLO if o['grupo'] == g_ and o['num'] == n_); r_ = RUAS['Rua do Meio' if g_ == 'B' else 'Rua dos Blocos'][0]; i0 = min(float(np.dot(o['c']-b['c'], b['t'])) for o in BLO if o['L'] == b['L'] and o['grupo'] == g_); p0 = b['c']+b['w']*20.4; ea = LineString([tuple(p0+b['t']*(i0-60)), tuple(p0+b['t']*90)]); x_ = ea.intersection(LineString([r_.interpolate(0), *r_.coords[1:-1], tuple(np.array(r_.coords[-1])*2-np.array(r_.coords[-2]))])); x_ = x_ if x_.geom_type == 'Point' else x_.geoms[0]; q_ = ea.project(x_); oeste = q_ < 60; l_ = shapely.ops.substring(ea, q_, 60-i0+18) if oeste else shapely.ops.substring(ea, 45, q_); b['rua'] = l_; pr.append(flat(l_, 3.0))
loc = unary_union(pr).difference(faixa(-400, 400, -400, -399)); loc = loc.buffer(4).buffer(-4).difference(LOT.buffer(.9)).difference(unary_union(BL)).buffer(0); pista = unary_union([loc, av_p]); pista = pista.buffer(3).buffer(-3).difference(LOT.buffer(.9))
corte_cant = Point(-246.5, 86).buffer(11); cant = cant.difference(corte_cant); pista = pista.difference(cant)
# ---- comércio alinhado com o eixo da rua
eR = RUAS['Rua do Conjunto'][0]; LOJ = []
for c in D['comercios']:
    p = eR.intersection(LineString([(c['x'], 0), (c['x'], 200)])); s = eR.project(p); a = np.array(eR.interpolate(s-1).coords[0]); b = np.array(eR.interpolate(s+1).coords[0]); t = (b-a)/np.linalg.norm(b-a); n = np.array([-t[1], t[0]])*(1 if c['lado'] == 'N' else -1); o = np.array(p.coords[0])
    q = lambda u, w: tuple(o+t*u+n*w); LOJ.append(dict(nome=c['nome'], entra=c['entra'], lado=c['lado'], o=o, t=t, n=n, pol=Polygon([q(-11.5, 8), q(11.5, 8), q(11.5, 30), q(-11.5, 30)]), H=float(perf_rua(o[0]))+.15, porta=tuple(o+n*8)))
frente_l = unary_union([Polygon([tuple(l['o']+l['t']*u+l['n']*w) for u, w in ((-13, 4), (13, 4), (13, 8.5), (-13, 8.5))]) for l in LOJ])
bar = Polygon([(-218, 70.5), (-180.3, 70.5), (-180.3, 122.4), (-206, 122.4)]).difference(unary_union([l['pol'] for l in LOJ]))
calc = unary_union([flat(eixoR, 8.5), frente_l]+[flat(l, w/2+1.6) for n, (l, w) in RUAS.items() if n != 'Rua do Conjunto']+[Point(l.coords[i]).buffer(w/2+1.6) for n, (l, w) in RUAS.items() for i in (0, -1)]+[av_c]).buffer(2).buffer(-2)
# ---- ruas de dentro
dentro = [faixa(40, 260, Q0+PER*k-3, Q0+PER*k+3).intersection(anel) for k in range(7)]
D14 = D['sobrados'].index(D['casa_dele']); L14 = next(l for l in linhas if any(i == D14 for _, i in l['us'])); u14 = next(u for u, i in L14['us'] if i == D14)
troca = faixa(u14+1.85-6.34, u14+1.85+.94, L14['frente'], L14['frente']+6.52)          # onde o `chao` da casa 14 entra por cima
# ---- trilho
caixa = flat(LineString([TR.interpolate(TR.project(Point(-161, y))) for y in (12, 30, 50, 70, 90, 106)]), 11); dT = lambda X, Y: shapely.distance(TR, shapely.points(X, Y))
ponte = caixa.intersection(unary_union([flat(eR, 8), Polygon([(-190, 71), (-130, 71), (-130, 95), (-190, 90)])]))
CAMPO = box(*D['campo']); BIQ = Polygon([(272, 268), (300, 264), (306, 290), (276, 294)]); FAV = [Polygon(p) for p in D['favelinha']]; ADM = Polygon(D['adm'])
def macia(p, k=3):          # a viela torce com curva macia, não com quina
    p = np.array(p, float); q = [p[0]]
    for a, b, c in zip(p, p[1:], p[2:]): q += [b+(a-b)*min(.5, 2.2/np.linalg.norm(a-b)), b, b+(c-b)*min(.5, 2.2/np.linalg.norm(c-b))]
    p = np.array(q+[p[-1]])
    for _ in range(k): p = np.concatenate([p[:1], np.stack([p[:-1]*.75+p[1:]*.25, p[:-1]*.25+p[1:]*.75], 1).reshape(-1, 2), p[-1:]])
    return LineString(p)
VIE = macia([(260, 134)]+[tuple(p) for p in D['viela']]+[(285, 272)]); CAMV = flat(VIE, 1.05); ATA = [LineString(l) for l in ([(268, 178), (296, 184)], [(256, 200), (226, 206)], [(276, 222), (300, 232)], [(250, 158), (222, 164)])]; ATA = [LineString([VIE.interpolate(VIE.project(Point(a.coords[0]))), a.coords[1]]) for a in ATA]
HC = 5.85; SOBEV = 9.5; perf_viela = lambda s: cos_rampa(s, [-20, 8, 54, 60, 104, 110, VIE.length-9, VIE.length+20], [HC, HC, HC+3.5, HC+3.75, HC+7.1, HC+7.35, HC+SOBEV, HC+SOBEV])
# ---- terreno livre: superfície macia presa nas ruas e nos patamares
X0, X1, Y0, Y1 = -335, 340, -75, 350; gx = np.arange(X0-5, X1+6.); gy = np.arange(Y0-5, Y1+6.); GX, GY = np.meshgrid(gx, gy); dent = lambda g: shapely.contains_xy(g, GX, GY)
alvo = np.full(GX.shape, np.nan)
m = dent(anel.union(unary_union([flat(RUAS[n][0], 5) for n in ('Rua da Escola', 'Rua do Meio', 'Volta de Cima')]))); alvo[m] = patamar(GX*V[0]+GY*V[1])[m]
for l in linhas: m = dent(faixa(l['u0'], l['u1'], *sorted((l['fundo'], l['frente']+l['f']*8)))); alvo[m] = l['H']
m = dent(flat(eR, 9)); alvo[m] = perf_rua(GX)[m]; m = dent(flat(RUAS['Rua dos Blocos'][0], 5)); alvo[m] = (HJ-.028*np.maximum(0, 82-GY))[m]
m = dent(av_c.buffer(1)); S_ = shapely.line_locate_point(AV, shapely.points(GX[m], GY[m])); alvo[m] = perf_av(S_)
alvo[dent(ponte.buffer(1.5))] = DECK
alvo[dent(unary_union([ret(b, b['e'], b['d'], 17, 27) for b in BLO if b['L'] == 6.0]).difference(flat(eR, 5.2)))] = np.nan          # rampa da rua até a garagem
for b in BLO:
    if 'rua' in b: m = dent(flat(b['rua'], 3.4).difference(unary_union([RUAS[n][0].buffer(11) for n in RUAS]))); alvo[m] = b['L']
for b in BLO: alvo[dent(ret(b, b['e']-.6, b['d']+.6, -2.5, 17.9))] = b['L']; alvo[dent(ret(b, b['e']-.6, b['d']+.6, -12.4, -2.5))] = b['L']+1.4
HCH = 6.35; m = dent(flat(EST, 2.3).difference(RUAS['Volta de Cima'][0].buffer(4))); _s = shapely.line_locate_point(EST, shapely.points(GX[m], GY[m])); alvo[m] = np.interp(_s, [2, 9, EST.length-7, EST.length], [float(patamar(np.dot((9, 212), V)))-.05, float(patamar(np.dot((9, 212), V)))-.45, HCH, HCH]); alvo[dent(CHU.buffer(.5))] = HCH
for l in LOJ: alvo[dent(l['pol'])] = l['H']-.15
m = dent(flat(RUAS['Rua do Campo'][0], 5)); alvo[m] = np.interp(GX, [206, 214, 240], [float(patamar(49)), float(patamar(49)), HC])[m]
m = dent(flat(VIE, 2.2)); alvo[m] = perf_viela(shapely.line_locate_point(VIE, shapely.points(GX[m], GY[m]))); alvo[dent(CAMPO.buffer(1.5))] = HC; alvo[dent(BIQ.buffer(.5))] = HC+SOBEV
alvo[dent(Point(76, 90).buffer(10))] = np.nan; alvo[dent(av_c.buffer(1).intersection(flat(eR, 9)).buffer(2))] = np.nan
from scipy.sparse import coo_matrix, diags; from scipy.sparse.linalg import cg
h_, w_ = GX.shape; n = h_*w_; id_ = np.arange(n).reshape(h_, w_)
def dif(ix, cf): k = len(ix[0]); return coo_matrix((np.concatenate([np.full(k, c) for c in cf]), (np.tile(np.arange(k), len(ix)), np.concatenate(ix))), (k, n))
OP = [(1., dif([id_[:, :-2].ravel(), id_[:, 1:-1].ravel(), id_[:, 2:].ravel()], (1, -2, 1))), (1., dif([id_[:-2].ravel(), id_[1:-1].ravel(), id_[2:].ravel()], (1, -2, 1))), (.004, dif([id_[:, 1:].ravel(), id_[:, :-1].ravel()], (1, -1))), (.004, dif([id_[1:].ravel(), id_[:-1].ravel()], (1, -1)))]
S = sum(k*(x.T@x) for k, x in OP)
def resolve(al, z0):
    w = np.where(np.isnan(al), 0, 60.).ravel(); B = (S+diags(w)).tocsr(); z, _ = cg(B, w*np.nan_to_num(al).ravel(), x0=z0.ravel(), rtol=1e-8, maxiter=6000, M=diags(1/B.diagonal())); return z.reshape(h_, w_)
z0 = np.where(np.isnan(alvo), 5, alvo); G1 = resolve(alvo, z0); media = lambda p, G: float(G[dent(p)].mean())
HADM = round(media(ADM, G1), 2)
alvo[dent(ADM.buffer(1))] = HADM; G2 = resolve(alvo, G1); d = distance_transform_edt(np.isnan(alvo)); r = np.random.default_rng(14); ruido = sum(a*gaussian_filter(r.normal(size=GX.shape), s)*s*3.5 for a, s in ((.9, 14), (.25, 5))); G2 = G2+ruido*np.clip((d-6)/14, 0, 1)
SP = RectBivariateSpline(gy, gx, G2); G = lambda x, y: SP.ev(np.asarray(y, float), np.asarray(x, float))
def fundo_corte(x, y): return TRILHO+np.maximum(0, dT(x, y)-6.2)/1.35
# ---- tipos, do mais forte para o mais fraco
T_ = []
def poe(nome, tipo, pol, alt, area): T_.append(dict(nome=nome, tipo=tipo, pol=pol, alt=alt, area=area, id=len(T_)))
cte = lambda h: (lambda x, y: np.full(np.shape(x), float(h)))
def cai14(x, y):          # o chão pronto da casa 14 cai 4 cm até o portão e 9 cm até o meio da rua: a base acompanha, e volta a zero do outro lado
    u = np.asarray(x)*U[0]+np.asarray(y)*U[1]; w = (np.asarray(x)*V[0]+np.asarray(y)*V[1]-L14['frente'])*L14['f']; return np.interp(w, [.5, 2.6, 6.55, 8.6], [0, -.042, -.0895, 0])*np.clip((7.2-abs(u-(u14+1.85-2.7)))/3, 0, 1)
poe('chao_14_sai', 'dentro', troca, lambda x, y: L14['H']+cai14(x, y), .6)
for j, l in enumerate(linhas):
    f = l['f']; a, b, c, e = l['frente']+f*2.6, l['frente'], l['frente']-f*8.3, l['fundo']
    for nm, tp, p, q in (('frente', 'frente', a, b), ('casa', 'laje', b, c), ('quintal', 'quintal', c, e)): poe(f'{nm}_{j}', tp, faixa(l['u0'], l['u1'], *sorted((p, q))), (lambda x, y, H=l['H']: H+cai14(x, y)) if l is L14 and nm == 'frente' else cte(l['H']), .8 if l is L14 and nm == 'frente' else 3)
for l in LOJ: poe('piso_'+l['nome'], 'laje', l['pol'], cte(l['H']), 12)
bocas = [d.intersection(anel).difference(pista) for d in dentro]; boca_m = unary_union([d.boundary.intersection(pista.buffer(2.2)) for d in bocas])
RAMP = [boca_m]+[Point(p) for p in ((-24, 91.5), (-24, 106), (-140, 87.5), (-140, 98.5), (-172, 85), (-172, 96), (62, 97), (62, 86), (-60, 93.5), (-60, 104.5), (-100, 90.3), (-100, 101.3))]; RAMP = [r if r.geom_type != 'Point' else r.buffer(1.3) for r in RAMP]; _fr = unary_union([ret(b, b['e'], b['d'], 17, 27) for b in BLO if b['L'] == 6.0])
RAMPA = unary_union(RAMP+[Point(8, 212).buffer(4), _fr.intersection(calc)]+[Point(209, 103.9).buffer(5), Point(246, 103).buffer(5)])
PISTA = pista = pista.difference(CAMPO); calc = calc.difference(CAMPO)
def alt_calc(x, y):
    P = shapely.points(x, y); h = G(x, y)+.15*np.clip((shapely.distance(RAMPA, P)-.1)/1.5, 0, 1)
    for l in LOJ:
        u = (x-l['o'][0])*l['t'][0]+(y-l['o'][1])*l['t'][1]; w = (x-l['o'][0])*l['n'][0]+(y-l['o'][1])*l['n'][1]; k = np.clip((3.2-abs(u))/2, 0, 1)*np.clip((w-6.0)/1.2, 0, 1)*(w < 8.6); h = h*(1-k)+l['H']*k
    return h
PONTE_P = ponte.intersection(pista); alt_ponte = lambda x, y: np.full(np.shape(x), DECK+.15)
PONTE_P = ponte.intersection(pista); poe('ponte_pista', 'pista', PONTE_P, G, 2.); poe('ponte_calcada', 'calcada', ponte.difference(pista), alt_calc, 2.)
poe('leito', 'brita', caixa.difference(ponte), cte(TRILHO), 6)
poe('canteiro', 'canteiro', cant, lambda x, y: G(x, y)+.15, 4)
poe('pista', 'pista', pista, G, 2.2)
for k, d in enumerate(dentro): poe(f'dentro_{k+1}', 'dentro', d, (lambda x, y: G(x, y)+cai14(x, y)) if k == L14['rua'] else G, .8 if k == L14['rua'] else 2.2)
for b in BLO:
    n, L_ = b['nome'], b['L']; fr = [('patio', 'nada', (-13, 13, -2.5, 2.5), L_, 9), ('baixo', 'laje', (-13, 13, 2.5, 10.5), L_, 12), ('cima', 'laje', (-13, 13, -10.5, -2.5), L_+1.4, 12), ('vagas', 'cimento', (-13, 10.4, 11.9, 17.4), L_, 5), ('passeio', 'passeio', (b['e'], b['d'], 10.5, 11.9), L_, 5), ('lado', 'passeio', (10.4, b['d'], 11.9, 17.4), L_, 5), ('fundos', 'passeio', (b['e'], b['d'], -11.9, -10.5), L_+1.4, 5)]
    if b['e'] < -13: fr += [('ponta', 'passeio', (-14.6, -13, -2.5, 10.5), L_, 4), ('ponta2', 'grama', (-14.6, -13, -10.5, -2.5), L_+1.4, 4), ('ponta3', 'passeio', (-14.6, -13, 11.9, 17.4), L_, 4)]
    if b['viela']: fr += [('viela_', 'nada', (13, 18, -2.5, 10.5), L_, 9), ('degraus', 'nada', (13, 18, -10.5, -2.5), L_+1.4, 9)]
    else: fr += [('fim', 'passeio', (13, 14.6, -2.5, 10.5), L_, 4), ('fim2', 'grama', (13, 14.6, -10.5, -2.5), L_+1.4, 4)]
    for a_, tp, q_, h_, ar_ in fr: poe(f'{n}_{a_}', tp, ret(b, *q_), cte(h_), ar_)
corte = unary_union([TR.buffer(24, cap_style=2)]).difference(caixa); cal2 = calc.difference(corte.difference(flat(eR, 9)))
def alt_est(x, y):          # sulco de roda dos dois lados, lombo de mato no meio
    P = shapely.points(x, y); d = shapely.distance(EST, P); s = shapely.line_locate_point(EST, P); ponta = np.clip(np.minimum(s-4, EST.length-3-s)/8, 0, 1); k = np.exp(-((d-.78)/.24)**2); return G(x, y)+ponta*(-.075*k*(1+.5*np.sin(s*.55)+.4*np.sin(s*1.3+1))+.045*np.exp(-(d/.28)**2)+.018*np.sin(s*2.1+d*3))
poe('estradinha', 'terra', flat(EST, 1.7), alt_est, .10); poe('churrasqueira', 'terra', CHU, G, 1.)
poe('calcada', 'calcada', unary_union([cal2, bar.difference(av_p)]), alt_calc, 2.2)
poe('viela', 'viela', CAMV.difference(shapely.unary_union([CAMPO]+FAV)), G, 1.); poe('atalhos', 'viela', unary_union([flat(a, .75) for a in ATA]), G, 1.); poe('biqueira', 'terra', BIQ, cte(HC+SOBEV), 3.)
HF = [round(media(p, G2), 2) for p in FAV]
for i, (p, h) in enumerate(zip(FAV, HF)): poe(f'laje_casinha_{i}', 'laje', p, cte(h+.1), 12)
poe('laje_adm', 'laje', ADM, cte(HADM+.12), 12)
poe('campo', 'campo', CAMPO, cte(HC), 14)
poe('volta_bloco', 'cimento', unary_union([p.buffer(1.4, join_style=2) for p in [ADM]]), G, 4)
poe('corte', 'mato', corte, lambda x, y: np.minimum(G(x, y), fundo_corte(x, y)), 5)
BA = [Polygon(p).buffer(3) for p in ([(5, 203), (96, 203), (108, 160), (124, 96), (-8, 103), (-6, 140)], [(-6, 88), (68, 84), (66, -8), (-6, 2), (-14, 40)], [(74, 84), (146, 72), (156, 30), (148, -20), (74, -16)])]
poe('jardim', 'grama', unary_union(BA), G, 6); poe('sobra', 'grama', anel, G, 4); MORRO = Polygon([(212, 146), (306, 144), (318, 250), (308, 268), (308, 296), (270, 296), (268, 264), (250, 264), (220, 242)]); poe('beco', 'terra', MORRO, G, 4)
poe('beira_campo', 'terra', CAMPO.buffer(4, join_style=2), G, 6); poe('mata', 'mato', box(X0, Y0, X1, Y1), G, 22)
if __name__ == '__main__':
    S_ = sys.argv[1]; os.makedirs(S_, exist_ok=True); lim = box(X0, Y0, X1, Y1); GR = .005; lin = []
    for t in T_: g = shapely.set_precision(shapely.simplify(t['pol'].intersection(lim), .012), GR); t['pol'] = g; lin.append(g.boundary)
    # linhas de corte entre blocos
    from conjunto_blocos import LIMITES
    lin += [shapely.set_precision(l.intersection(lim), GR) for l in LIMITES]; u = shapely.set_precision(unary_union(lin), GR); u = shapely.node(u) if hasattr(shapely, 'node') else u; faces = [f for f in polygonize(u)]; 
    # face fina (sobra de arredondamento) entra na vizinha com quem divide mais borda: sem isso a malha explode em agulhas
    fina = lambda f: f.area/f.length < .09; n0 = len(faces); faces = dict(enumerate(faces))
    for i in sorted(faces, key=lambda i: faces[i].area/faces[i].length):
        f = faces[i]
        if not fina(f): continue
        viz = [(faces[j].boundary.intersection(f.boundary).length, j) for j in faces if j != i and faces[j].bounds[0] <= f.bounds[2]+.01 and faces[j].bounds[2] >= f.bounds[0]-.01 and faces[j].bounds[1] <= f.bounds[3]+.01 and faces[j].bounds[3] >= f.bounds[1]-.01]
        if viz and max(viz)[0] > 0: j = max(viz)[1]; faces[j] = unary_union([faces[j], f]); del faces[i]
    faces = [g for f in faces.values() for g in (f.geoms if hasattr(f, 'geoms') else [f])]; u = unary_union([f.boundary for f in faces]); print('faces', n0, '->', len(faces), [round(f.area/f.length, 3) for f in faces if fina(f)])
    # vértices a menos de 5 cm viram um só; ponto que não dobra a linha sai
    from shapely.ops import linemerge; from scipy.spatial import cKDTree
    ls = [np.array(shapely.simplify(l, .012).coords) for l in linemerge(u).geoms]; al = np.concatenate(ls); kd = cKDTree(al); rep = np.arange(len(al))
    for i in range(len(al)):
        if rep[i] == i:
            for j in kd.query_ball_point(al[i], .05):
                if j > i and rep[j] == j: rep[j] = i
    k = 0; nv = []
    for l in ls: q = al[rep[k:k+len(l)]]; k += len(l); q = q[np.r_[True, np.any(np.diff(q, axis=0) != 0, axis=1)]]; len(q) > 1 and nv.append(LineString(q))
    for _ in range(3):          # vértice encostado no meio de uma linha passa a fazer parte dela
        u = unary_union(nv); vs = np.unique(np.concatenate([np.array(l.coords) for l in u.geoms]), axis=0); kd = cKDTree(vs); par = set()
        for l in u.geoms:
            c = np.array(l.coords)
            for a, b in zip(c, c[1:]):
                L_ = np.linalg.norm(b-a); t = (b-a)/L_; q = np.unique(np.concatenate([kd.query_ball_point(a+t*r_, .56) for r_ in np.arange(0, L_+.5, .5)]).astype(int)); w = vs[q]-a; r_ = w@t; e = abs(w@np.array([-t[1], t[0]])); m_ = (r_ > -1e-9) & (r_ < L_+1e-9) & (e < .05); o_ = q[m_][np.argsort(r_[m_])]; par |= {(min(x, y), max(x, y)) for x, y in zip(o_, o_[1:])}
        nv = [LineString([vs[x], vs[y]]) for x, y in par]
    u = unary_union(nv); faces = [f for f in polygonize(u) if f.area > .002]; print('faces no fim', len(faces))
    if os.environ.get('SO_FACES'): sys.exit()
    dono = []; reg = []
    for i, f in enumerate(faces):
        p = f.representative_point(); t = next((t for t in T_ if t['pol'].contains(p)), T_[-1]); dono.append(t['id']); reg.append([p.x, p.y, i, t['area']])
    seg = set(); pt = {}; idp = lambda c: pt.setdefault((round(c[0], 3), round(c[1], 3)), len(pt))
    for g in (u.geoms if hasattr(u, 'geoms') else [u]):
        c = [idp(q) for q in g.coords]; seg |= {(min(a, b), max(a, b)) for a, b in zip(c, c[1:]) if a != b}
    R = triangle.triangulate(dict(vertices=np.array(list(pt)), segments=np.array(sorted(seg)), regions=np.array(reg)), 'pq22Aa'); P = R['vertices']; F = R['triangles']; fa = R['triangle_attributes'].ravel().astype(int); td = np.array(dono)[fa]; print('pontos', len(P), 'triângulos', len(F))
    np.savez(S_+'/chao.npz', P=P, F=F, dono=td); print({t['nome']: int((td == t['id']).sum()) for t in T_ if (td == t['id']).any()})
