#!/usr/bin/env python3
"""Ficha de cada prédio do trecho-vitrine: os lotes dos dois lados e os 71 de trás. Escreve ../dados/masp-predios.json e ../dados/masp-predios.png.
Altura oficial e volumes: GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0). Lugar e contorno: masp.json (© colaboradores do OpenStreetMap, ODbL). Cor, janela, varanda, aparelho e topo: criação nossa, na regra do FACHADAS.md.
Uso: python3 masp_predios.py"""
import json, math, random, cv2, numpy as np
from trecho import po, VAL, qd
O = json.load(open('../../obra/dados/masp.json')); ALT = cv2.cvtColor(cv2.imread('entrada/altmm.jpg'), cv2.COLOR_BGR2RGB).astype(int)
PXM = 1/.37722**2
def oficial(poli, dx=0):
    """altura de cada volume do cadastro dentro do contorno: [(altura, fração da área)]"""
    q = np.array([po(x+dx, z, 2) for x, z in poli]).round().astype(np.int32); m = np.zeros(ALT.shape[:2], np.uint8)
    if q[:, 0].min() < 9 or q[:, 0].max() > 1518 or q[:, 1].min() < 6 or q[:, 1].max() > 782: return None
    cv2.fillPoly(m, [q], 1); m = cv2.erode(m, np.ones((3, 3), np.uint8)); c = ALT[m > 0]
    if len(c) < 20: return None
    c = c[c.min(1) < 40] if (c.min(1) < 40).any() else c[:0]; c = c[c[:, 2] < 25]           # tira o branco (sem prédio)
    if len(c) < .35*m.sum(): return None
    dz = np.array([VAL[min(5*i, 99)] for i in range(20)]); h = np.abs(dz[None]-c[:, :1]).argmin(1)*10+qd(c[:, 1])/10
    h = h[h > 1]                 # zero é prédio sem altura no cadastro
    if len(h) < .35*m.sum(): return None
    v, n = np.unique(h.round(1), return_counts=True); g = [(float(a), b/len(h)) for a, b in zip(v, n) if b > .05*len(h)]
    return sorted(g, key=lambda t: -t[1])
area = lambda p: abs(sum(p[i][0]*p[(i+1) % len(p)][1]-p[(i+1) % len(p)][0]*p[i][1] for i in range(len(p))))/2
# ---------- tipos: cada um é mistura de três famílias de prédio paulistano ----------
TIPO = {
 'res60': dict(uso='moradia', dec=(1955, 1969), pp=(3.0, 3.15), terreo=4.2, ref=['pastilha miúda com faixa de laje aparente', 'janela larga de correr em madeira ou ferro, veneziana de enrolar', 'varanda rasa de guarda-corpo de ferro só na sala'], cor=['#c9bfa6', '#b9c0b4', '#cdb9a4', '#a9b3b0', '#d3cdbd'], ac=.42, ev=.30, col='sala larga'),
 'res70': dict(uso='moradia', dec=(1968, 1979), pp=(2.9, 3.0), terreo=4.0, ref=['concreto aparente nas empenas e pilares', 'caixa de persiana saltada, pintada', 'jardineira de concreto sob a janela da sala'], cor=['#a49d90', '#b6aa96', '#978f84', '#b3a08a'], ac=.38, ev=.24, col='pilar'),
 'res80': dict(uso='moradia', dec=(1979, 1992), pp=(2.8, 2.9), terreo=3.6, ref=['tijolo à vista com laje pintada de branco', 'varanda em meia-lua ou chanfrada, guarda-corpo de alvenaria', 'janela de alumínio bronze'], cor=['#9c5f47', '#a86f52', '#c4b49c', '#8f6a55'], ac=.34, ev=.46, col='varanda'),
 'res00': dict(uso='moradia', dec=(1996, 2012), pp=(2.85, 2.95), terreo=4.5, ref=['textura acrílica em dois tons, com friso', 'varanda gourmet de vidro, metade fechada pelos donos', 'moldura falsa e coroamento recortado'], cor=['#d8d0bf', '#e0dccf', '#c9bda6', '#cfc6b8'], ac=.30, ev=.58, col='varanda'),
 'quitinete': dict(uso='moradia pequena', dec=(1950, 1966), pp=(2.85, 3.0), terreo=4.4, ref=['fachada toda de caixilho, um módulo por apartamento', 'peitoril de chapa pintada, cada um de um tom', 'cobogó na escada'], cor=['#b8bfb9', '#c6bda8', '#9fb0b3', '#c9c2b2'], ac=.30, ev=0, col='caixilho'),
 'esc60': dict(uso='escritório', dec=(1958, 1972), pp=(3.3, 3.5), terreo=5, ref=['brise de alumínio ou concreto', 'pastilha entre as faixas de janela', 'esquadria de ferro pintada, vidro liso'], cor=['#a7aeac', '#bdb7a8', '#8f9a9b', '#c4bfb2'], ac=.30, ev=0, col='faixa'),
 'esc80': dict(uso='escritório', dec=(1974, 1990), pp=(3.4, 3.6), terreo=5.5, ref=['granito polido marrom ou cinza', 'vidro fumê em faixa contínua', 'pilar marcado de cima a baixo'], cor=['#6e625a', '#7c7a76', '#8d7b6b', '#5f6466'], ac=.04, ev=0, col='faixa'),
 'esc00': dict(uso='escritório', dec=(1996, 2015), pp=(3.75, 3.95), terreo=6, ref=['pele de vidro com montante fino', 'faixa de painel cego na laje', 'aleta vertical de alumínio num dos lados'], cor=['#5d7486', '#6c8a8c', '#4c5a66', '#7f8d95'], ac=0, ev=0, col='pele'),
 'hotel': dict(uso='hotel', dec=(1975, 2004), pp=(2.95, 3.1), terreo=5.5, ref=['janela quadrada funda, uma por quarto', 'massa corrida clara com pilastra', 'ar-condicionado de caixa embutido no peitoril'], cor=['#d6cdb9', '#c2b7a3', '#b9b3a8'], ac=.95, ev=0, col='quarto'),
 'baixo': dict(uso='comércio e serviço', dec=(1940, 1985), pp=(3.2, 3.6), terreo=3.8, ref=['reboco pintado em cima e azulejo no térreo', 'platibanda reta com rufo', 'telhado de fibrocimento atrás'], cor=['#c9b592', '#a9b9ad', '#c79c82', '#b5b2a8', '#d2c8a9'], ac=.35, ev=0, col='solta')}
LEG = {'.': 'vidro fechado, escuro por dentro', 'c': 'cortina clara', 'k': 'cortina de cor', 'p': 'persiana até o meio', 'P': 'persiana fechada, atrás do vidro: metade da claridade da parede, nunca a cor dela', 'a': 'folha aberta', 'g': 'aparelho de janela, vidro fechado', 'e': 'condensadora embaixo da janela', 'v': 'varanda aberta', 'm': 'varanda com planta ou móvel', 'r': 'varanda com roupa', 't': 'varanda com rede de proteção', 'E': 'varanda fechada com vidro', 'b': 'basculante de banheiro', 'B': 'basculante aberto', 's': 'área de serviço, cobogó ou veneziana', 'j': 'papel ou insulfilme colado', 'o': 'andar vazio ou em obra', 'x': 'parede sem janela'}
FUN = dict(S='sala', V='varanda', Q='quarto', B='banheiro', C='cozinha ou serviço', E='escada ou parede', W='janela de escritório', H='quarto de hotel')
LARG = dict(S=3.0, V=3.6, Q=2.7, B=1.2, C=1.7, E=2.2, W=1.5, H=3.4)
VAO = dict(S=[2.2, 1.35, .95], V=[2.9, 2.25, 0], Q=[1.6, 1.25, 1.0], B=[.6, .6, 1.7], C=[1.1, .95, 1.25], E=[0, 0, 0], W=[1.38, 1.7, .9], H=[1.3, 1.5, .8])   # largura, altura e peitoril do vão, em metros
def colunas(L, tipo, frente, R):
    if L < 3.2 or (not frente and L < 11 and R.random() < .45): return ['E'], [L]
    c = TIPO[tipo]['col']
    if c in ('faixa', 'pele'): s = ['W']*max(2, round(L/1.5)); 
    elif c == 'quarto': s = ['H']*max(1, round(L/3.5))
    elif c == 'caixilho': s = ['S']*max(1, round(L/3.3))
    elif c == 'solta': s = [R.choice('SQQB') for _ in range(max(1, round(L/3)))]
    else:
        ap = {'sala larga': ['SQQB', 'SVQB', 'BSSQ', 'QSBQ'], 'pilar': ['SSQ', 'SQBQ', 'QBSS'], 'varanda': ['VQQB', 'VSQ', 'BVQ', 'VQBQ']}[c] if frente else ['CBQ', 'QBCE', 'CQQB', 'ECB']
        u = R.choice(ap); w = sum(LARG[i] for i in u); n = max(1, round(L/w)); s = []
        for i in range(n): s += list(u if i % 2 == 0 else u[::-1])             # planta espelhada, como é na vida
        if n >= 2 and not frente or n >= 3: s.insert(len(s)//2, 'E')
    w = [LARG[i]*R.uniform(.92, 1.08) if c not in ('faixa', 'pele', 'quarto') else LARG[i] for i in s]; k = L/sum(w); return s, [round(i*k, 2) for i in w]
def ficha(chave, poli, alt, R, tipo=None, fixo=None, real=None):
    fixo = fixo or {}; A = area(poli); T = TIPO[tipo]; d = fixo.get('decada') or R.randint(*T['dec']); H = alt; pp = R.uniform(*T['pp']); plat = 1.1 if H > 10 else .6
    n = max(1, round((H-T['terreo']-plat)/pp)); pp = (H-T['terreo']-plat)/n; est = round(min(.75, max(.08, (2026-d)/90+R.uniform(-.12, .15))), 2)
    cor = fixo.get('cor') or R.choice(T['cor']); casa = 'moradia' in T['uso']
    # cada andar tem o seu dono: cor de peitoril, repintura, laje manchada
    faixa = R.random() < .4; dv = [round(R.gauss(0, .022)+(.05 if faixa and i % 2 else 0)-(.07 if R.random() < .05 else 0)-(.05 if i >= n-1 else 0), 3) for i in range(n)]
    N = len(poli); LF = [math.dist(poli[i], poli[(i+1) % N]) for i in range(N)]; cx, cz = np.mean(poli, 0); mai = max(LF); F = []
    vazio = {i for i in range(n) if not casa and R.random() < .07}; ap = {}
    for i in range(N):
        L = LF[i]
        if L < 1.2: continue
        frente = L > .62*mai; s, w = colunas(L, tipo, frente, R)
        if tipo in ('res60', 'res70', 'hotel') and not frente and L > 11 and R.random() < .22: s, w = ['E'], [L]    # empena cega, comum em SP
        an, lz = [], []; colac = {j: R.random() < .5 for j in range(len(s))}
        for a in range(n):
            t = l = ''; corrida = 0; est_c = '.'; acesoandar = R.random() < (.30 if not casa else 0)
            for j, f in enumerate(s):
                q = R.random(); own = ap.setdefault((a, i, j//4), dict(ev=R.random() < T['ev'], sai=R.random() < .16, cort=R.choice('cck.p'), luz=R.choice('111223'), rede=R.random() < .22))
                if a in vazio: ch = 'o'
                elif f == 'E': ch = 'x'
                elif f == 'B': ch = 'B' if q < .3 else 'b'
                elif f == 'C': ch = 's' if q < .55 else 'a' if q < .75 else '.'
                elif f == 'V': ch = 'E' if own['ev'] else 'm' if q < .36 else 't' if own['rede'] else 'r' if q < .50 else 'v'
                elif f in 'WH' and not casa:
                    if f == 'H': ch = 'g' if tipo == 'hotel' and d < 1992 else ('c' if q < .5 else 'P' if q < .72 else '.')
                    else:
                        if corrida <= 0: corrida = R.randint(2, 9); est_c = R.choices('.pPcj', [58, 22, 8, 9, 3])[0]
                        corrida -= 1; ch = est_c
                        if d < 1975 and q < .05: ch = 'a'
                        elif d < 1975 and q < .05+.18*T['ac']: ch = 'g'
                else:
                    pa = T['ac']*(1.5 if colac[j] else .5)*(1 if f == 'Q' else .55); ch = 'P' if own['sai'] else ('g' if d < 1985 and R.random() < .5 else 'e') if q < pa else 'a' if q < pa+.13 else own['cort'] if q < pa+.55 else '.'
                t += ch; ac_ = (R.random() < (.36 if casa else .92 if acesoandar else .07)) and ch not in 'xPo'; l += (own['luz'] if casa else ('3' if tipo == 'hotel' and R.random() < .3 else '1' if tipo == 'hotel' else '2')) if ac_ else '0'
            an.append(t); lz.append(l)
        F.append(dict(lado=i, larg=round(L, 2), frente=frente, func=''.join(s), col=w, janelas=an, luz=lz))
    # topo
    top = []; bx = math.sqrt(A); p = lambda k: [round(cx+R.uniform(-k, k)*bx, 2), round(cz+R.uniform(-k, k)*bx, 2)]
    if H > 20:
        a, b, h = round(min(9, bx*R.uniform(.24, .38)), 1), round(min(6, bx*R.uniform(.18, .26)), 1), round(R.uniform(2.6, 3.4), 1); c = p(.08); top.append(dict(t='casa_de_maquinas', em=c, tam=[a, h, b], porta=True, escada=True))
        top.append(dict(t='caixa_dagua', em=[round(c[0]+R.choice((-1, 1))*a*.12, 2), c[1]], sobre='casa_de_maquinas', tam=[round(a*.62, 1), round(R.uniform(2, 2.8), 1), round(b*.8, 1)], jeito=R.choice(['concreto pintado, mancha de água', 'concreto aparente com escada marinheiro', 'embutida, só a tampa aparece']))); top.append(dict(t='para_raios', em=c, sobre='caixa_dagua', alt=R.choice((2.5, 3, 4))))
        if casa:
            top.append(dict(t='antena_coletiva', em=p(.2), alt=round(R.uniform(3, 6), 1), hastes=R.randint(2, 5)))
            for _ in range(R.choice((0, 1, 2, 3))): top.append(dict(t='parabolica', em=p(.3), diam=R.choice((.6, .6, .9, 1.5)), giro=20))
            if d > 1995 or R.random() < .12: top.append(dict(t='aquecedor_solar', em=p(.25), placas=R.randint(4, 16), giro=0))
            if R.random() < .35: top.append(dict(t='cobertura', em=p(.1), tam=[round(bx*.5, 1), 2.7, round(bx*.35, 1)], jeito=R.choice(['puxadinho com telha de fibrocimento', 'telhado de vidro e piscina', 'pérgola e planta'])))
        else:
            for _ in range(R.randint(2, 5)): top.append(dict(t='condensadora_grande' if d < 1995 else 'torre_de_resfriamento', em=p(.32), tam=[2.2, 1.8, 1.6]))
            top.append(dict(t='grade_no_topo', alt=1.1) if R.random() < .6 else dict(t='veneziana_no_topo', alt=2.4))
            if R.random() < .4: top.append(dict(t='antena_de_celular', em=p(.35), paineis=R.randint(3, 9), alt=4))
            if A > 550 and R.random() < .35: top.append(dict(t='heliponto', em=[round(cx, 2), round(cz, 2)], lado=round(min(18, bx*.7), 1)))
    else:
        top.append(dict(t='telha_fibrocimento', cor='#8d8a83', limo=True)); 
        for _ in range(R.randint(1, 3)): top.append(dict(t='caixa_dagua_plastica', em=p(.25), cor='#2f62a8', diam=1.4))
        if R.random() < .5: top.append(dict(t='condensadora_grande', em=p(.3), tam=[1, 1, .5]))
    r = dict(**chave, altura_obra=round(alt, 1), uso=T['uso'], tipo=tipo, decada=d//10*10, andares=n, piso_a_piso=round(pp, 2), terreo=T['terreo'], platibanda=plat, estado=est, cor=cor, cor_faixa=R.choice(['mais clara', 'igual', 'mais escura']), desvio_andar=dv, mistura=T['ref'], marcas=[m for m, q in (('escorrido sob cada aparelho', T['ac'] > .2), ('laje com mancha de infiltração nos dois últimos andares', est > .45), ('remendo de pastilha em outro tom', tipo in ('res60', 'quitinete', 'esc60') and est > .4), ('faixa repintada até o 2º andar por causa de pixo', est > .3), ('tela de obra num trecho da fachada', R.random() < .05)) if q], topo=top, faces=F)
    if real: r['altura_oficial'] = real[0][0] if real[0][1] > .5 else max(real, key=lambda t: t[0])[0]; r['volumes_oficiais'] = [[round(a, 1), round(b, 2)] for a, b in real if b > .08]
    return r
P = []
POS = []
def escolhe(i, c, H, R):
    x, z = np.mean(c, 0); A = area(c)
    if H < 15: return 'baixo'
    longe = z > 50 or z < -76; k = ['res60', 'res70', 'res80', 'res00', 'quitinete', 'hotel', 'esc60'] if longe else ['esc60', 'esc80', 'esc00', 'res60', 'hotel', 'esc80']; w = [24, 20, 16, 16, 9, 8, 7] if longe else [26, 26, 20, 12, 10, 6]
    if A > 900: k, w = ['esc80', 'esc00', 'esc60', 'res70'], [35, 30, 25, 10]
    viz = {t for a, b, t in POS if math.hypot(a-x, b-z) < 45}; w = [b*(.12 if a in viz else 1) for a, b in zip(k, w)]; return R.choices(k, w)[0]
LT = {'m1636': 'esc00', 'm1682': 'esc80', 'm1728': 'esc00', 'm1754': 'esc60', 'm1490': 'esc60', 'm1499': 'esc80', 'm1471': 'res60', 'm1745': 'quitinete'}
for l in O['lotes']:
    if l['id'] not in LT: continue
    (x0, z0), (x1, _) = l['frente']; s = 1 if z0 > 0 else -1; c = [[x0, z0], [x1, z0], [x1, z0+s*l['fundo']], [x0, z0+s*l['fundo']]]; R = random.Random('masp'+l['id'])
    f = ficha(dict(lista='lotes', id=l['id']), c, l['altura_m'], R, LT[l['id']], dict(cor=l['cor'], decada=l['decada']), oficial(c)); P.append(f); POS.append((*np.mean(c, 0), f['tipo']))
# a torre que falta no 1499: três volumes do cadastro (alturas 77,97, 87,7 e 81,83 m)
TORRE = [([[-81.2, -26.4], [-65.4, -26.4], [-65.4, -35.4], [-81.2, -35.4]], 77.97), ([[-81.2, -35.4], [-65.2, -35.4], [-65.2, -65.2], [-81.2, -65.2]], 87.7), ([[-81.2, -65.2], [-65.4, -65.2], [-65.4, -74.2], [-81.2, -74.2]], 81.83)]
cT = [[-81.2, -26.4], [-65.3, -26.4], [-65.3, -74.2], [-81.2, -74.2]]; f = ficha(dict(lista='novo', id='torre-1499'), cT, 87.7, random.Random('torre-1499b'), 'esc80', dict(cor='#4a423c', decada=1978)); f['altura_oficial'] = 87.7; f['volumes'] = [dict(contorno=a, altura_m=b) for a, b in TORRE]; f['base_y'] = 14.7; P.append(f); POS.append((-73, -50, 'esc80'))
for p in P:
    if p.get('id') == 'm1499': p['topo'] = [dict(t='terraco', nota='a laje em volta da torre tem piso, guarda-corpo de 1,10 m e condensadoras no fundo'), dict(t='condensadora_grande', em=[-85, -58], tam=[2.2, 1.8, 1.6])]; p.pop('altura_oficial', None); p.pop('volumes_oficiais', None)
for i, q in enumerate(O['fundos']):
    c = q['contorno']; R = random.Random(f'masp-fundo-{i}'); t = escolhe(i, c, q['altura_m'], R); POS.append((*np.mean(c, 0), t)); P.append(ficha(dict(lista='fundos', i=i), c, q['altura_m'], R, t, None, oficial(c, -3)))   # museu e fundos estão alinhados com o mapa oficial; ruas e lotes do masp.json, 3 m para o lado
# ---------- quem aparece: varredura de horizonte a 1,7 m, de sete pontos ----------
OLHO = [(-30, -17), (0, -18), (35, -18), (68, 18), (-80, 18), (0, 38), (-52, 20)]; obs = []
for l in O['lotes']:
    if l['id'] == 'trianon': continue
    (x0, z0), (x1, _) = l['frente']; s = 1 if z0 > 0 else -1; obs.append((l['id'], [[x0, z0], [x1, z0], [x1, z0+s*l['fundo']], [x0, z0+s*l['fundo']]], l['altura_m'], 0))
obs.append(('torre-1499', cT, 87.7, 0))
for i, q in enumerate(O['fundos']): obs.append((i, q['contorno'], q['altura_m'], 0))
ver = {}
for ox, oz in OLHO:
    H = [[] for _ in range(1440)]
    for k, c, h, _ in obs:
        for a, b in zip(c, c[1:]+c[:1]):
            m = max(2, int(math.dist(a, b)/.7))
            for t in range(m+1):
                x, z = a[0]+(b[0]-a[0])*t/m, a[1]+(b[1]-a[1])*t/m; r = math.hypot(x-ox, z-oz)
                if r < 1.5: continue
                j = int((math.atan2(z-oz, x-ox)/math.tau % 1)*1440); H[j].append((r, (8 if k == 'masp' and oz == 38 else (h-1.7))/r, k))
    for j in range(1440):
        top, meu = 0, {}
        for r, e, k in sorted(H[j]):
            if (ox, oz) == (0, 38) and k == 'masp': continue
            if e > top: ver[k] = ver.get(k, 0)+math.degrees(math.atan(e)-math.atan(top))*.25; top = e
for p in P: p['aparece'] = round(ver.get(p.get('id', p.get('i')), 0)/len(OLHO), 1)
rk = sorted(P, key=lambda p: -p['aparece'])
for i, p in enumerate(rk): p['ordem'] = i+1
# ---------- textura: um pixel por janela ----------
COD = {k: i for i, k in enumerate(LEG)}; W = max(sum(len(f['func']) for f in p['faces']) for p in P); Hh = sum(p['andares'] for p in P); W = 2**math.ceil(math.log2(W)); im = np.zeros((2**math.ceil(math.log2(Hh)), W, 3), np.uint8); y = 0
for p in P:
    p['png'] = dict(y=y, altura=p['andares']); u = 0
    for f in p['faces']:
        f['png_x'] = u
        for a in range(p['andares']):
            for j in range(len(f['func'])): im[y+a, u+j] = (COD[f['janelas'][a][j]]*12, int(f['luz'][a][j])*80, round(128+p['desvio_andar'][a]*800))
        u += len(f['func'])
    y += p['andares']
cv2.imwrite('../dados/masp-predios.png', im[..., ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 9])
dif = [(p.get('id', p.get('i')), p['altura_obra'], p['altura_oficial']) for p in P if 'volumes_oficiais' in p and abs(p['altura_oficial']-p['altura_obra']) > 4 and max(b for _, b in p['volumes_oficiais']) > .5 and not (p['lista'] == 'fundos' and any(j != p['i'] and cv2.pointPolygonTest(np.array(O['fundos'][p['i']]['contorno'], np.float32), tuple(map(float, np.mean(r['contorno'], 0))), False) > 0 for j, r in enumerate(O['fundos'])))]
D = dict(formato='predios-1', licenca='altura_oficial e volumes_oficiais: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0. Contorno e altura_obra: © colaboradores do OpenStreetMap, ODbL (masp.json). Todo o resto: criação nossa, na regra do FACHADAS.md.',
 como_usar=['predios[k] casa com masp.json por lista + id (lotes) ou lista + i (índice em fundos).', 'faces[].lado é o lado do contorno, do ponto lado ao lado+1, na ordem do masp.json. Nos lotes: 0 frente, 1 lado, 2 fundo, 3 lado, a partir de frente[0].', 'func tem uma letra por coluna e col a largura de cada uma, em metros: a coluna não é toda igual. vaos[letra] = [largura, altura, peitoril].', 'janelas[andar][coluna] e luz[andar][coluna]; andar 0 é o primeiro acima do térreo.', 'cor do andar = cor x (1 + desvio_andar[andar]).', 'ordem diz por onde começar: 1 é o que mais aparece da calçada. aparece = graus quadrados de tela, média de sete pontos, sem contar árvore.', 'masp-predios.png é a mesma tabela em imagem, um pixel por janela: R = código x 12, G = luz x 80, B = desvio do andar (128 + desvio x 800). Leia sem filtro, sem mipmap e sem conversão de cor. Linha = png.y + andar; coluna = png_x + coluna.'],
 legenda=LEG, codigo=COD, funcao=FUN, vaos=VAO, luz={'0': 'apagada', '1': 'quente', '2': 'branca fria', '3': 'televisão, azulada, varia'}, tipos={k: dict(uso=v['uso'], mistura=v['ref'], cores=v['cor']) for k, v in TIPO.items()},
 anexo_1510='museu real: fachada de chapa perfurada escura, contínua, sem janela aparente. Sem ficha de janela, siga a Obra.', falta='torre-1499: no nº 1499, em cima do embasamento de 14,7 m, o cadastro tem uma torre recuada de 87,7 m. A Obra só tem o embasamento. Aparece em foto de 2010 e 2016, ao lado do parque', altura_a_conferir=[dict(quem=a, obra=b, oficial=c) for a, b, c in dif], altura_nota='a conferir, não corrigir às cegas: a foto aérea do cadastro é de 2004 a 2014 e não tem prédio mais novo; em 1636 e 1754 vale a altura da Obra', predios=P)
s = json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('{"lista"', '\n{"lista"'); open('../dados/masp-predios.json', 'w').write(s)
from collections import Counter
print(len(P), im.shape, len(s)//1024, 'KB', Counter(p['tipo'] for p in P)); print('dif', dif, 'com oficial', sum('altura_oficial' in p for p in P)); print([(p.get('id', p.get('i')), p['tipo'], p['aparece'], p['andares']) for p in rk[:26]], 'zero:', sum(p['aparece'] < .1 for p in P))
