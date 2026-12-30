"""Monta um bloco da base em glTF, no formato de campo/unreal/exporta/obra (mesma origem, mesmos materiais, mesmas texturas, que ficam lá).
Usa as funções de campo/unreal/ferramentas/monta.py. Atrás de todo vidro entra um cômodo de verdade: piso, teto, três paredes e cortina.
python3 base_monta.py /tmp/saida ../../unreal/prontos/base/cruzamento"""
import sys, os, json, collections, math, numpy as np
E, S = sys.argv[1:3]; AQ = os.path.dirname(os.path.abspath(__file__)); FM = os.path.join(AQ, '../../unreal/ferramentas/monta.py'); OBRA = os.path.join(AQ, '../../unreal/exporta/obra/')
src = open(FM).read(); sys.argv = ['monta', E, S]; __file__ = FM
exec(src.split("atlas(); ARQ=")[0]); ARQ = {0: 'T_atlas0.jpg', 1: 'T_atlas1.png', 2: 'T_atlas2.png', 3: 'T_atlas3.png'}
_g = grava
def grava(a, n):          # textura que já existe na obra não se copia
    if not os.path.exists(OBRA+n): _g(a, n)
exec('def material(k):'+src.split('def material(k):')[1].split('GRUPO=')[0]); mat0 = material
NOVO = {200: ('M_vidro_escuro', [.022, .026, .030, .46], .06, None), 201: ('M_vidro_alto', [.022, .026, .030, .62], .06, None), 202: ('M_sala_parede', [1, 1, 1, 1], .9, 'reboco'), 203: ('M_sala_piso', [1, 1, 1, 1], .55, 'cimento'), 204: ('M_sala_luz_fria', [1, 1, 1, 1], .8, (.80, .92, 1.)), 205: ('M_sala_luz_quente', [1, 1, 1, 1], .8, (1., .74, .42)), 206: ('M_cortina', [1, 1, 1, 1], .95, None),
  207: ('M_movel', [1, 1, 1, 1], .6, 'metal'), 210: ('M_pintura_branca', [.62, .62, .6, 1], .65, None), 211: ('M_pintura_amarela', [.62, .40, .05, 1], .65, None), 212: ('M_pintura_ciclovia', [.14, .030, .020, 1], .8, None), 220: ('M_totem', [1, 1, 1, 1], .4, 'T_base_totem.png'), 230: ('M_colisao', [.5, .5, .5, 1], 1, None)}
def material(k):
    if k[0] < 200: return mat0(k)
    n, c, r, t = NOVO[k[0]]; m = {'name': n, 'pbrMetallicRoughness': {'baseColorFactor': c, 'metallicFactor': 0., 'roughnessFactor': r}}; p = m['pbrMetallicRoughness']
    if c[3] < 1: m['alphaMode'] = 'BLEND'
    if k[0] in (202, 203, 207): p['baseColorTexture'] = tex(f'T_{t}_cor.jpg'); m['normalTexture'] = tex(f'T_{t}_normal.jpg')
    if k[0] in (204, 205): m['emissiveFactor'] = list(t)
    if k[0] == 206: m['doubleSided'] = True
    if k[0] == 220: p['baseColorTexture'] = tex(t); m['emissiveTexture'] = tex(t); m['emissiveFactor'] = [.5, .5, .5]
    return m
L = json.load(open(E+'/lista.json')); X0, X1 = L['x']; eixo = lambda x: np.where(np.asarray(x) >= 524, -3.17+.0148*(np.asarray(x, float)-571), np.interp(x, L['tabela']['x'], L['tabela']['eixo'])); arqs = collections.defaultdict(list); tot = collections.Counter()
A_ = json.load(open(E+'/altura.json')); ZN = int(A_['z1']-A_['z0'])+1; YG = np.array(A_['y']).reshape(-1, ZN)
def yb(x, z):          # asfalto por baixo, para o que o motor desenha no plano zero (canteiro e faixa tátil)
    x = np.clip(np.asarray(x, float)-A_['x0'], 0, YG.shape[0]-1.001); z = np.clip(np.asarray(z, float)-A_['z0'], 0, ZN-1.001); i = x.astype(int); j = z.astype(int); a = x-i; b = z-j
    return YG[i, j]*(1-a)*(1-b)+YG[i+1, j]*a*(1-b)+YG[i, j+1]*(1-a)*b+YG[i+1, j+1]*a*b
class Malha:
    def __init__(s): s.d = collections.defaultdict(lambda: [[], [], [], [], [], 0])
    def q(s, k, pts, n, uv=None, c=(1, 1, 1)):          # quadrilátero virado para n
        d = s.d[k]; p = np.asarray(pts, np.float32); n = np.asarray(n, np.float32); ix = [0, 1, 2, 0, 2, 3]
        if np.dot(np.cross(p[1]-p[0], p[2]-p[0]), n) < 0: ix = [0, 2, 1, 0, 3, 2]
        if uv is None: a = p[1]-p[0]; a = a/max(1e-6, np.linalg.norm(a)); b = np.cross(n, a); uv = np.stack([(p-p[0])@a, (p-p[0])@b], 1)/2.4
        d[0].append(p); d[1].append(np.tile(n, (4, 1))); d[2].append(np.asarray(uv, np.float32)); d[3].append(np.tile(np.float32(c), (4, 1))); d[4].append(np.array(ix)+d[5]); d[5] += 4
    def caixa(s, k, o, t, n, u0, u1, y0, y1, w0, w1, c, faces='fbtsed'):
        g = lambda u, y, w: o+t*u+np.float32([0, y, 0])+n*w; Y = np.float32([0, 1, 0])
        for f in faces:
            pts, nn = {'f': ([(u0, y0, w1), (u1, y0, w1), (u1, y1, w1), (u0, y1, w1)], n), 'b': ([(u1, y0, w0), (u0, y0, w0), (u0, y1, w0), (u1, y1, w0)], -n), 't': ([(u0, y1, w1), (u1, y1, w1), (u1, y1, w0), (u0, y1, w0)], Y), 's': ([(u0, y0, w0), (u1, y0, w0), (u1, y0, w1), (u0, y0, w1)], -Y), 'e': ([(u0, y0, w0), (u0, y0, w1), (u0, y1, w1), (u0, y1, w0)], -t), 'd': ([(u1, y0, w1), (u1, y0, w0), (u1, y1, w0), (u1, y1, w1)], t)}[f]; s.q(k, [g(*p) for p in pts], nn, c=c)
    def prims(s): return [(((0, k, 0, 0) if k in (4, 8) else (k, 0, 0, 0)), np.concatenate(d[0]), np.concatenate(d[1]), np.concatenate(d[2]), np.concatenate(d[3]), np.concatenate(d[4]).reshape(-1, 3).astype(np.uint32)) for k, d in s.d.items()]
sorte = lambda *a: math.modf(abs(math.sin(sum(v*(i*71.7+12.9) for i, v in enumerate(a))))*43758.5)[0]
PAREDES = [(.40, .37, .31), (.33, .35, .33), (.44, .42, .38), (.30, .27, .22)]; CORT = [(.36, .33, .27), (.22, .24, .26), (.40, .38, .34), (.24, .12, .10), (.14, .18, .15)]
nsalas = [0, 0]
def salas(dono, P, N, UV, A, M, K, tri):
    """agrupa as vidraças pelo cômodo que elas dividem e ergue o cômodo"""
    G = {}
    for f in tri:
        n = N[f[0]].copy(); n[1] = 0; n /= max(1e-6, np.linalg.norm(n)); t = np.float32([n[2], 0, -n[0]]); o = P[f[0]]-t*UV[f[0], 0]; o[1] = P[f[0], 1]-UV[f[0], 1]; pl = float(P[f]@n @ np.ones(3)/3); k = (round(float(n[0]), 1), round(float(n[2]), 1), round(float(o@t)/.5), round(float(o[1])/.5), round(pl/.9))
        g = G.setdefault(k, dict(n=n, t=t, o=o, u=[], y=[], w=[], A=A[f[0]], c=M[f[0], 3]/255., luz=K[f[0], 3]/255.)); g['u'] += list((P[f]-o)@t); g['y'] += list(P[f, 1]-o[1]); g['w'] += list(P[f]@n)
    m = Malha()
    for k, g in G.items():
        n, t = g['n'], g['t']; u0, u1 = min(g['u'])-.1, max(g['u'])+.1; w = min(g['w'])-.03; o = g['o']-n*(g['o']@n-w); y0 = max(-.02, min(g['y'])-1.0); y1 = min(max(g['y'])+.25, max(2.6, min(3.4, g['A'][1]))) if g['luz'] < .5 else max(g['y'])+.12; y1 = max(y1, max(g['y'])+.02); loja = g['luz'] > .5 or (y1-y0 > 2.9 and u1-u0 > 2.6)
        D = 6. if loja else 3.0; W = u1-u0; h = sorte(float(o[0]), float(o[1]), float(o[2])); c = np.array(PAREDES[int(h*97) % 4])*(.75 if loja else .85); q = lambda u, y, z: o+t*u+np.float32([0, y, 0])+n*z; nsalas[int(loja)] += 1
        m.q(202, [q(u0, y0, -D), q(u1, y0, -D), q(u1, y1, -D), q(u0, y1, -D)], n, c=c); m.q(202, [q(u0, y0, 0), q(u0, y0, -D), q(u0, y1, -D), q(u0, y1, 0)], t, c=c*.85); m.q(202, [q(u1, y0, -D), q(u1, y0, 0), q(u1, y1, 0), q(u1, y1, -D)], -t, c=c*.85)
        m.q(203, [q(u0, y0, 0), q(u1, y0, 0), q(u1, y0, -D), q(u0, y0, -D)], (0, 1, 0), c=c*.6); m.q(202, [q(u0, y1, 0), q(u0, y1, -D), q(u1, y1, -D), q(u1, y1, 0)], (0, -1, 0), c=c*1.2)
        lz = 204 if h*13 % 1 < .6 else 205
        if loja or h*7.3 % 1 < .35:
            for j in range(3 if loja else 1): a = W*.5; z = -D*(j+.7)/(3.4 if loja else 1.6); m.caixa(lz, o, t, n, u0+a-min(.6, W*.3), u0+a+min(.6, W*.3), y1-.05, y1-.01, z-.09, z+.09, (1, 1, 1), 'sfbed')
        if loja:          # balcão e prateleira: fundo de verdade, sem mercadoria (é do detalhe)
            m.caixa(207, o, t, n, u0+W*.12, u0+W*.62, y0, y0+1.02, -4.3, -3.7, (.16, .11, .07), 'fted')
            for j in range(4): m.caixa(207, o, t, n, u0+.12, u1-.12, y0+.35+j*.55, y0+.39+j*.55, -D+.02, -D+.42, (.24, .21, .17), 'fts')
            for s, e in ((u0+.02, u0+.40), (u1-.40, u1-.02)): m.caixa(207, o, t, n, s, e, y0, y0+1.7, -3.2, -1.3, (.20, .18, .16), 'fted')
        elif g['c'] > .12:          # cortina com prega, puxada de um lado ou dos dois
            cc = np.array(CORT[int(h*53) % 5]); tot_ = W*min(.92, g['c']*.8); lados = ((u0, u0+tot_/2), (u1-tot_/2, u1)) if h*31 % 1 < .6 else ((u0, u0+tot_),)
            for a, b in lados:
                r = max(4, int((b-a)/.09)); us = np.linspace(a, b, r+1); zs = -.10-.022*np.cos(np.arange(r+1)*math.pi)
                for j in range(r): p = [q(us[j], y0+.1, zs[j]), q(us[j+1], y0+.1, zs[j+1]), q(us[j+1], y1-.03, zs[j+1]), q(us[j], y1-.03, zs[j])]; d = p[1]-p[0]; nn = np.float32([-d[2], 0, d[0]]); nn = nn/np.linalg.norm(nn); m.q(206, p, nn if nn@n > 0 else -nn, c=cc*(.8+.2*(j % 2)))
    return m.prims()
MARC = {f"{m['tipo']}_{i:03d}": m for i, m in enumerate(L['marcos'])}
for l in L['lista']:
    b = f"{E}/{l['nome']}."; rd = lambda c, t, w: np.fromfile(b+c, t).reshape(-1, w); P = rd('P', np.float32, 3)+np.float32([l['ox'], 0, l['oz']]); N = rd('N', np.int8, 4)[:, :3].astype(np.float32); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-6); UV = rd('UV', np.float32, 2); K = rd('K', np.uint8, 4); M = rd('M', np.uint8, 4).astype(int); A = rd('A', np.float32, 4); I = rd('I', np.uint32, 3); raw = UV.copy()
    C = np.power(K[:, :3]/255., 2.2); tp = M[:, 0]; uv = UV.copy(); ch = np.zeros((len(P), 4), np.int32); ch[:, 0] = tp; s = tp == 0; la = M[:, 1].astype(int); la = np.minimum(np.select([la == 14, la == 15, la == 16], [6, 9, 1], la), 17); uv[s] /= np.float32(MET)[la[s]][:, None]; ch[s, 1] = la[s]; ch[s, 2] = np.round(M[s, 2]/255*2); ch[s, 3] = M[s, 3] > 110
    for t, c in ((3, 7), (4, 8)): s = tp == t; uv[s] /= 2.6; ch[s, 1] = c
    C[tp == 3] = 1; C[tp == 4] *= .75; C[(tp == 1) | (tp == 2)] = 1
    for t in (2, 8): s = tp == t; ch[s, 1] = np.clip(np.round(A[s, 0]), 0, 3) if t == 2 else np.where(A[s, 0] > 2.5, 3, 2)
    s = (tp == 8) & (A[:, 0] <= 1.5); uv[s] = np.stack([uv[s, 0]*.25, .75+uv[s, 1]*.25], -1); s = tp == 8; C[s] = C[s]*2.2+.05; ch[tp == 9, 1] = 1; ch[tp == 5, 1] = np.round(M[tp == 5, 2]/25.5); uv[:, 1] = 1-uv[:, 1]; C = np.clip(C, 0, 1)
    for t, idn, a, n, f in l['faixas']:
        q = I[a//3:(a+n)//3]; PP = P; g = 'longe' if f else {'lote': 'predios', 'chao': 'chao', 'marco': 'chao'}.get(t, 'rua')
        if t == 'marco': PP = P.copy(); mz = MARC[idn].get('z', 0); v = np.unique(q); PP[v, 2] += eixo(P[v, 0]); PP[v, 1] += yb(P[v, 0], eixo(P[v, 0])+mz) - (.15 if idn.startswith('tatil') else 0)
        gl = tp[q[:, 0]] == 1; nome = f"{idn}{'_pixo' if l['nome'].endswith('rec'+str(f)) else ''}"
        if gl.any():
            v, ix = np.unique(q[gl], return_inverse=True); alto = P[v, 1].min(); tri = q[gl]; b_ = np.array([P[f_, 1].min() < 16 for f_ in tri])
            for alt, kk in ((True, 200), (False, 201)):
                if (b_ == alt).any(): v, ix = np.unique(tri[b_ == alt], return_inverse=True); arqs['longe_vidro' if f else 'vidro'].append((f'{nome}_{"baixo" if alt else "alto"}', [((kk, 0, 0, 0), P[v], N[v], uv[v]*.4, np.ones((len(v), 3)), ix.reshape(-1, 3).astype(np.uint32))]))
            sl = salas(idn, P, N, raw, A, M, K, tri); arqs['longe' if f else 'salas'].append((f'{nome}_salas', sl)); tot['longe' if f else 'salas'] += sum(len(p[5]) for p in sl); q = q[~gl]
        if t == 'chao': ct = P[q].mean(1); q = q[(ct[:, 0] >= X0) & (ct[:, 0] < X1) & (ct[:, 2] >= A_['z0']) & (ct[:, 2] < A_['z1'])]          # tampa e folha do bloco vizinho não vêm junto
        if not len(q): continue
        prims = []; u, inv = np.unique(ch[q[:, 0]], axis=0, return_inverse=True); inv = inv.ravel()
        for j, k in enumerate(u): fc = q[inv == j]; v, ix = np.unique(fc, return_inverse=True); prims.append((tuple(int(e) for e in k), PP[v], N[v], uv[v], C[v], ix.reshape(-1, 3).astype(np.uint32)))
        arqs[g].append((nome, prims)); tot[g] += len(q)
# tinta
CO = dict(branca=210, branca2=210, amarela=211, ciclovia=212); m = Malha()
for cor, p in L['tinta']: p = np.float32(p); p[:, 1] += .003*(cor == 'branca2'); h = .82+.18*sorte(*map(float, p[0])); m.q(CO[cor], p, (0, 1, 0), c=(h, h, h))
arqs['pintura'].append(('faixas', m.prims()))
for i, c in enumerate(q for q in L['marcos'] if q['tipo'] == 'canteiro'):          # ponta do canteiro: pedra que fecha
    m = Malha()
    for x, s in ((c['x0'], -1), (c['x1'], 1)):
        if abs(x-X0) > .1 and abs(x-X1) > .1: m.caixa(4, np.float32([x, float(yb(x, eixo(x))), eixo(x)]), np.float32([0, 0, 1]), np.float32([s, 0, 0]), -2.0, 2.0, -.05, .18, -.02, .16, (.40, .385, .345))
    if m.d: arqs['chao'].append((f'ponta_canteiro_{i:03d}', m.prims()))
if L['quintal']:
    m = Malha()
    for p in L['quintal']: h = sorte(round(p[0][0]/3), round(p[0][2]/3)); m.q((8), p, (0, 1, 0), uv=[(a[0]/2.6, a[2]/2.6) for a in p], c=[.30+.05*h]*3)
    arqs['chao'].append(('chao_quintal', m.prims()))
# totem do metrô: nome real, desenho nosso, sem o símbolo oficial
D = json.load(open(os.path.join(AQ, '../dados/base-paulista.json'))); T_ = [p for p in L['nossos'] if p['tipo'] == 'totem']
if T_:
    from PIL import ImageDraw, ImageFont
    im_ = Image.new('RGB', (256, 1024), (18, 44, 92)); d = ImageDraw.Draw(im_); fo = lambda n, b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf', n); d.rectangle([0, 210, 256, 222], fill=(20, 120, 70)); t = Image.new('RGB', (640, 150), (18, 44, 92)); ImageDraw.Draw(t).text((10, 20), 'Consolação', font=fo(96), fill=(236, 238, 240)); im_.paste(t.rotate(90, expand=True), (56, 280)); d.text((26, 90), 'metrô', font=fo(62), fill=(236, 238, 240)); d.text((30, 950), 'Linha 2', font=fo(34, False), fill=(200, 206, 214)); im_.save(S+'/T_base_totem.png')
    for i, p in enumerate(T_):
        m = Malha(); s = 1 if p['giro'] == 0 else -1; o = np.float32([p['x'], float(yb(p['x'], p['z'])), p['z']]); n = np.float32([0, 0, s]); t = np.float32([s, 0, 0]); m.caixa(207, o, t, n, -.36, .36, -.15, 2.95, -.09, .09, (.10, .11, .12))
        for q in (1, -1): f = lambda u, y: o+t*(u*q)+np.float32([0, y, 0])+n*.094*q; m.q(220, [f(-.31, .35), f(.31, .35), f(.31, 2.85), f(-.31, 2.85)], n*q, uv=[(0, 1), (1, 1), (1, 0), (0, 0)])
        arqs['rua'].append((f'totem_{i:03d}', m.prims())); L['mobilia'].append({**p, 'y': float(o[1])})
for i, p in enumerate(q for q in L['nossos'] if q['tipo'] == 'gradil'):          # grade da praça, com mureta
    m = Malha(); o = np.float32([p['x'], p['y'], p['z']]); t, n = np.float32([1, 0, 0]), np.float32([0, 0, 1]); w = p['larg']/2; m.caixa(4, o, t, n, -w, w, -.1, .42, -.11, .11, (.34, .32, .28))
    for y in (.55, 1.95): m.caixa(207, o, t, n, -w, w, y, y+.045, -.02, .02, (.05, .08, .06))
    for u in np.arange(-w+.06, w, .125): m.caixa(207, o, t, n, u-.009, u+.009, .42, 2.12, -.009, .009, (.05, .08, .06), 'fbted')
    arqs['rua'].append((f'gradil_{i:03d}', m.prims())); L['mobilia'].append(p)
for i, (a, b, c, d) in enumerate(L['pracas']):          # chão da praça: terra e grama, na textura de cimento
    m = Malha(); xs = np.linspace(a, b, max(2, int((b-a)/2))); zs = np.linspace(c, d, max(2, int((d-c)/2)))
    for x0, x1 in zip(xs, xs[1:]):
        for z0, z1 in zip(zs, zs[1:]): h = sorte(float(x0), float(z0)); m.q(203, [(x, float(yb(x, z)), z) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], (0, 1, 0), uv=[(x/2.6, z/2.6) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], c=(.105+.03*h, .125+.03*h, .05))
    arqs['chao'].append((f'chao_praca_{i:03d}', m.prims()))
# colisão: caixa por prédio e por peça; o chão usa a própria malha
RAIO = dict(poste=.13, semaforo=.12, semaforo_ped=.1, arvore=.2, lixeira=.25, tapume=1, gradil=1, ponto=(2.2, .7), placa=.06, relogio=.3, banca=(1.9, 1.25), caixa_eletrica=(.5, .3), totem=(.36, .1)); ALT = dict(poste=8, semaforo=5.5, semaforo_ped=2.9, arvore=3.5, lixeira=1.1, tapume=2.5, gradil=2.1, ponto=2.5, placa=2.7, relogio=3.4, banca=2.6, caixa_eletrica=1.4, totem=2.95); caixas = [dict(nome=str(c['id']), x=c['x'], z=c['z'], hx=c['hx'], hz=c['hz'], ang=c['ang'], y0=c['y0'], y1=c['y1']) for c in L['colisao'] if any(c['id'] == a and not b for a, b in L['lotes'])]
for i, p in enumerate(L['mobilia']):
    if p['tipo'] in RAIO: r = RAIO[p['tipo']]; hx, hz = (p['larg']/2, .08) if p['tipo'] in ('tapume', 'gradil') else r if isinstance(r, tuple) else (r, r); caixas.append(dict(nome=f"{p['tipo']}_{i:03d}", x=p['x'], z=p['z'], hx=hx, hz=hz, ang=math.radians(p.get('giro', 0)), y0=p['y']-.1, y1=p['y']+ALT[p['tipo']]))
for c in caixas: m = Malha(); a = c['ang']; m.caixa(230, np.float32([c['x'], 0, c['z']]), np.float32([math.cos(a), 0, math.sin(a)]), np.float32([-math.sin(a), 0, math.cos(a)]), -c['hx'], c['hx'], c['y0'], c['y1'], -c['hz'], c['hz'], (1, 1, 1)); arqs['colisao'].append(('UCX_'+c['nome'], m.prims()))
rel = []; ORI = (570., 0., 20.); i = src.index('def fim(nome,objs):'); exec(src[i:src.index('ORI=(570.', i)])
for n, ob in sorted(arqs.items()):
    fim(n, ob); j = json.load(open(f'{S}/{n}.gltf')); j['asset']['generator'] = 'campo/cidade/gerador/base_monta.py'
    for q in j.get('images', []):
        if not os.path.exists(f"{S}/{q['uri']}"): assert os.path.exists(OBRA+q['uri']), q; q['uri'] = '../../../exporta/obra/'+q['uri']
    json.dump(j, open(f'{S}/{n}.gltf', 'w'), separators=(',', ':'))
sub = lambda p: [round(float(a-b), 3) for a, b in zip(p, ORI)]
json.dump(dict(bloco=L['bloco'], x_no_jogo=L['x'], origem_no_jogo=ORI, arquivos={r[0]: dict(objetos=r[1], triangulos=r[2], mb=r[3], materiais=r[4]) for r in rel}, pecas=[dict(tipo=p['tipo'], no=f"{p['tipo']}_{i:03d}", pos=sub((p['x'], p['y'], p['z'])), giro=p.get('giro', 0), **({'porte': p['porte']} if 'porte' in p else {})) for i, p in enumerate(L['mobilia'])], caixas=[{**c, 'x': round(c['x']-570, 3), 'z': round(c['z']-20, 3)} for c in caixas],
  luzes=dict(vitrines=[sub(q[:3])+[round(q[3], 2)] for q in L['luzes'] if q[4] != 7 or q[3] != 1], postes=[sub(q[:3]) for q in L['luzes'] if q[4] == 7 and q[3] == 1])), open(S+'/bloco.json', 'w'), ensure_ascii=False)
for r in rel: print(*r)
print('salas', nsalas, dict(tot), 'triângulos', sum(r[2] for r in rel))
