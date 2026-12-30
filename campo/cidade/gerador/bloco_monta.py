"""Um bloco do Palmeiral: duas lâminas de quatro andares, pátio de 5 m, três escadas de concreto atravessando pelo ar, garagem coberta e viela de degrau.
python3 bloco_monta.py SAIDA/bloco-b7 B 7
Peça solta: x ao longo da lâmina, z positivo morro abaixo (garagem), y zero no pátio e no térreo da lâmina de baixo. A lâmina de cima fica 1,40 m mais alta: meio andar."""
import sys, os
from conjunto_base import *
import triangle, shapely
from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
AQ = os.path.dirname(os.path.abspath(__file__)); SAI, GR, NUM = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(SAI, exist_ok=True); SEM = NUM+(0 if GR == 'B' else 40)
MAT.update(placa_p=(CM+'placa_pintada', 5.2, (1, 1, 1), 1), escada=(CM+'escada', 2.6, (1, 1, 1), 1), caco=(CM+'caco', 2., (1, 1, 1), 1), fibro=(CM+'fibro', 3., (1, 1, 1), 1), folhagem=('../conjunto-comum/T_conj_folhas.png', 1, (1, 1, 1), .7, 'folha'), aluminio=(None, 1, (1, 1, 1), .45), plastico=(None, 1, (1, 1, 1), .5), pano=(None, 1, (1, 1, 1), .95, 'dois'), luz_cor1=(None, 1, (1, 1, 1), .8, (1., .55, .20)), luz_cor2=(None, 1, (1, 1, 1), .8, (.62, .85, 1.)), luz_cor3=(None, 1, (1, 1, 1), .8, (1., .80, .55)))
AN, L2, VERDE, PESS = 2.80, 13., np.array((.47, .52, .45)), np.array((.76, .57, .43)); SALM = np.array((.76, .47, .37)); AZUL = (.045, .13, .30); CEM = np.array((.84, .82, .77)); B = 'b'
h = lambda *a: sorte(SEM*1.13+.7, *[x*1.0+.31 for x in a]); m = lambda arq, nome: novo(B, arq, nome)
O = lambda ma, u=0, y=0, w=0, n=(0, 0, 1): F(ma, (u, y, w), n)
def colide(nome, u0, u1, y0, y1, w0, w1): caixa_col(B, nome, O(None), u0, u1, y0, y1, w0, w1)
def texto(f, t, alt, u, y, w, k='pintura_branca', c=(1, 1, 1), fonte='archivo-black-400-normal.ttf'):
    """letra pintada, em malha: u é o meio, y o pé da letra"""
    p = TextPath((0, 0), t, size=100, prop=FontProperties(fname=AQ+'/../../marca/letras/'+fonte)); po = [shapely.Polygon(q) for q in p.to_polygons() if len(q) > 3]; po.sort(key=lambda q: -q.area); g = shapely.Polygon()
    for q in po: q = q.buffer(0); g = g.difference(q) if g.contains(q.representative_point()) else g.union(q)
    x0, y0, x1, y1 = g.bounds; e = alt/(y1-y0)
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        for tr in shapely.constrained_delaunay_triangles(q).geoms: X = np.array(tr.exterior.coords)[:3]; X = (X-[(x0+x1)/2, y0])*e; P = np.array([f.p(u+a, y+b, w) for a, b in X]); I = [0, 1, 2] if np.cross(P[1]-P[0], P[2]-P[0])@f.n > 0 else [0, 2, 1]; f.m.tri(k, P, [f.n]*3, X, [c]*3, I)
def tubo(ma, k, a, b, r, c=(1, 1, 1), n=8):
    a, b = np.array(a, float), np.array(b, float); d = b-a; L = np.linalg.norm(d); d /= L; p = np.cross(d, (0, 1, 0) if abs(d[1]) < .9 else (1, 0, 0)); p /= np.linalg.norm(p); q = np.cross(d, p); an = np.linspace(0, 2*math.pi, n+1); P, N, U, I = [], [], [], []; e = MAT[k][1]
    for j, t in enumerate(an): o = p*math.cos(t)+q*math.sin(t); P += [a+o*r, b+o*r]; N += [o, o]; U += [(j/n*6.28*r/e, 0), (j/n*6.28*r/e, L/e)]
    for j in range(n): i = 2*j; I += [i, i+1, i+3, i, i+3, i+2]
    if np.cross(P[1]-P[0], P[3]-P[0])@N[0] < 0: I = [x for t in range(0, len(I), 3) for x in (I[t], I[t+2], I[t+1])]
    ma.tri(k, P, N, U, [c]*len(P), I)
def sala(f, a, b, *q):          # cômodo que nunca passa da ponta da lâmina
    lo, hi = LIM; f.sala(max(a, lo+.62), min(b, hi-.62), *q)
LIM = (-13, 13)
def grade(f, a, b, d, e, w, c, passo=.115): [f.caixa('aluminio', u-.007, u+.007, d, e, w-.007, w+.007, c, 'fbed') for u in np.arange(a+.05, b-.01, passo)]; [f.caixa('aluminio', a, b, y-.012, y+.012, w-.010, w+.010, c, 'fbts') for y in (d+.10, (d+e)/2, e-.10)]
def veneziana(f, a, b, d, e, w, s, luz=None):
    """janela branca de correr: duas folhas de veneziana e duas de vidro; cada família para a sua num lugar"""
    t = .045; br = np.array((.60, .60, .57))*(.86+.14*h(s, 1)); i = w-.07; f.caixa('aluminio', a, b, d, d+t, i-.05, w+.012, br, 'fbts'); f.caixa('aluminio', a, b, e-t, e, i-.05, w+.004, br, 'fbts'); [f.caixa('aluminio', x, x+t, d, e, i-.05, w+.004, br, 'fbed') for x in (a, b-t)]
    lar = (b-a-2*t)/2; ab = [0, 0, .35, .7, .92, .55][int(h(s, 2)*6)]; lados = (0, 1) if h(s, 3) < .4 else (0,) if h(s, 3) < .7 else (1,)
    for q in (0, 1):          # vidro atrás
        x = a+t+q*lar; [f.caixa('aluminio', p, p+.03, d+t, e-t, i-.045, i-.02, br*.95, 'fbed') for p in (x, x+lar-.03)]
    f.q('vidro', [(a+t, d+t, i-.03), (b-t, d+t, i-.03), (b-t, e-t, i-.03), (a+t, e-t, i-.03)], (0, 0, 1))
    for q in lados:          # veneziana na frente, com lâmina de verdade
        x = a+t+(q*lar if q == 0 else lar)+(1 if q == 0 else -1)*lar*ab*(len(lados) == 1); [f.caixa('aluminio', p, p+.035, d+t, e-t, i-.01, i+.02, br, 'fbed') for p in (x, x+lar-.035)]; [f.caixa('aluminio', x, x+lar, y, y+.035, i-.01, i+.02, br, 'fts') for y in (d+t, e-t-.035)]
        for y in np.arange(d+t+.045, e-t-.05, .046): f.q('aluminio', [(x+.035, y, i+.016), (x+lar-.035, y, i+.016), (x+lar-.035, y+.050, i-.006), (x+.035, y+.050, i-.006)], (0, .4, 1), c=br*.93)
    grade(f, a+t, b-t, d+t, e-t, i-.10, (.62, .62, .6) if h(s, 5) < .6 else (.05, .05, .055), .125); sala(f, a, b, d-.9, e+.35, w-.24, h(s, 6), 2.7, luz)
def vitro(f, a, b, d, e, w, s):
    br = np.array((.70, .70, .68))*(.85+.15*h(s, 1)); i = w-.06; [f.caixa('aluminio', x, x+.035, d, e, i-.03, i+.02, br, 'fbed') for x in (a, b-.035)]; [f.caixa('aluminio', a, b, y, y+.03, i-.03, i+.02, br, 'fbts') for y in (d, e-.03)]; n = max(2, round((e-d)/.2)); k = .5*h(s, 2)
    for j in range(n): y0 = d+.03+(e-d-.06)*j/n; y1 = d+.03+(e-d-.06)*(j+1)/n-.01; f.q('vidro', [(a+.035, y0, i+.10*k), (b-.035, y0, i+.10*k), (b-.035, y1, i-.04*k), (a+.035, y1, i-.04*k)], (0, k*.6, 1)); f.caixa('aluminio', a+.035, b-.035, y0-.006, y0+.006, i+.10*k-.006, i+.10*k+.006, br, 'fts')
    sala(f, a, b, d-1.2, e+.4, w-.2, h(s, 4), 1.2, None)
def porta(f, u, y, w, s, dono=True):
    cs = [(.30, .17, .09), (.66, .66, .63), (.10, .17, .26), (.24, .12, .07), (.42, .40, .36), (.16, .25, .18), (.38, .22, .11)]; c = np.array(cs[int(h(s, 1)*7)]); a, b = u-.40, u+.40; f.caixa('aluminio', a-.05, a, y, y+2.13, w-.10, w+.015, c*.8, 'fed'); f.caixa('aluminio', b, b+.05, y, y+2.13, w-.10, w+.015, c*.8, 'fed'); f.caixa('aluminio', a-.05, b+.05, y+2.10, y+2.16, w-.10, w+.015, c*.8, 'fts'); f.caixa('plastico', a, b, y+.01, y+2.10, w-.12, w-.07, c, 'f'); t = int(h(s, 2)*3)
    if t == 0: [f.caixa('plastico', a+.10, b-.10, y+q, y+q+.55, w-.07, w-.058, c*1.12, 'fted') for q in (.18, .82, 1.44)]
    elif t == 1: [f.caixa('plastico', a+.02, b-.02, y+q, y+q+.012, w-.07, w-.066, c*.55, 'f') for q in np.arange(.2, 2., .3)]
    else: f.caixa('plastico', a+.22, b-.22, y+1.15, y+1.85, w-.07, w-.06, (.12, .14, .15), 'fted')
    f.caixa('aluminio', b-.12, b-.04, y+1.0, y+1.03, w-.065, w-.01, (.72, .70, .64), 'ftsed'); f.caixa('aluminio', b-.10, b-.06, y+.90, y+1.14, w-.07, w-.06, (.66, .64, .58), 'fed')
    if h(s, 3) < .45: grade(f, a-.02, b+.02, y+.03, y+2.10, w+.035, AZUL if h(s, 4) < .3 else (.55, .55, .52) if h(s, 4) < .7 else (.04, .04, .045)); f.caixa('aluminio', a-.03, b+.03, y+.95, y+1.12, w+.02, w+.05, (.45, .45, .43), 'fbts')
    f.caixa('plastico', u+.56, u+.70, y+1.35, y+1.50, w, w+.03, (.66, .65, .60), 'ftsed'); texto(f, dono, .13, u, y+2.22, w+.006, c=(.10, .10, .11)) if isinstance(dono, str) else None
    if h(s, 5) < .62: tc = np.array([(.30, .05, .05), (.10, .16, .28), (.30, .24, .12), (.12, .22, .12), (.26, .26, .26)][int(h(s, 6)*5)]); g = .06*(h(s, 7)-.5); f.caixa('pano', a+.06+g, b-.06+g, y+.0, y+.018, w+.10, w+.52, tc, 'fbted')
def lamina(nome, y0, w0, w1, frente):
    global LIM; LIM = (-13, 13)
    """w0 < w1. frente = +1 quando a rua fica do lado de w1. Fachada em placas com junta aberta de 2 cm"""
    P = m('predio', 'lamina_'+nome); H = 4*AN; col = 12; lc = 26/col; nb = 0 if nome == 'baixo' else 1
    for face in ('rua', 'patio'):
        sn = frente if face == 'rua' else -frente; f = O(P, 0, y0, w1 if sn > 0 else w0, (0, 0, sn)); fu = .0; ps = 0 if face == 'rua' else 1
        f.q('escada', [(-13, 0, -.018), (13, 0, -.018), (13, H, -.018), (-13, H, -.018)], (0, 0, 1), c=(.34, .33, .31)) if False else None
        for a in range(4):
            for c in range(col):
                u0 = -13+c*lc; u1 = u0+lc; s = nb*1000+ps*300+a*20+c; uu = u0 if sn > 0 else -u1; lado = int((uu+13+1e-6)//(lc*2)); cor = (VERDE if (lado+nb) % 2 == 0 else PESS)*(.90+.14*h(s, 9))*(1-.05*(a == 0)); vs = []; md = (u0+u1)/2; g = .009
                if face == 'rua':
                    if c % 2 == 0: vs = [(md-.80, md+.80, a*AN+.95, a*AN+2.15)]
                    else: vs = [(u0+.30, u0+.92, a*AN+1.45, a*AN+2.10), (u0+1.18, u0+1.90, a*AN+1.05, a*AN+2.10)] if (c//2) % 2 == 0 else [(md-.80, md+.80, a*AN+.95, a*AN+2.15)]
                else:          # pátio: o que cai na boca da escada é porta
                    x = lambda q: q if sn > 0 else -q; pts = [x(e+q) for e in (-8, 0, 8) for q in (-.95, .95)]; pt = [q for q in pts if u0-.45 < q < u1+.45]
                    if not pt: vs = [(md-.75, md+.75, a*AN+1.15, a*AN+2.15)] if h(s, 8) < .5 else [(md-.72, md-.12, a*AN+1.45, a*AN+2.1), (md+.12, md+.80, a*AN+1.15, a*AN+2.1)]
                    else: vs = [(max(q-.45, u0+g), min(q+.45, u1-g), a*AN+.0, a*AN+2.16) for q in pt]
                d0, d1 = a*AN+(g if a else 0), (a+1)*AN-g; vv = [(max(v[0], u0+g), min(v[1], u1-g), max(v[2], d0), v[3]) for v in vs if min(v[1], u1-g)-max(v[0], u0+g) > .02]; f.parede('placa_p', u0+g, u1-g, d0, d1, 0, vv, cor, fundo=.14); fj = -.022
                # fundo da junta e barriga de sujeira no pé
                f.q('escada', [(max(-13, u0-.05), d0, fj), (min(13, u0+.05), d0, fj), (min(13, u0+.05), d1, fj), (max(-13, u0-.05), d1, fj)], (0, 0, 1), c=(.62, .60, .56)); f.q('escada', [(u0, d1-.05, fj), (u1, d1-.05, fj), (u1, d1+.07, fj), (u0, d1+.07, fj)], (0, 0, 1), c=(.62, .60, .56))
                for v in vs if (face == 'rua' or not pt) else []:
                    if v[3]-v[2] > 1.0 and v[1]-v[0] > 1.: veneziana(f, *v, 0, s+v[0]*.1); f.caixa('escada', v[0]-.06, v[1]+.06, v[2]-.05, v[2], -.02, .055, CEM*.9, 'fts' 'ed')
                    else: vitro(f, *v, 0, s+v[0]*.1)
                    if a == 0 and face == 'patio' or a == 0 and h(s, 10) < .4: grade(f, v[0]-.03, v[1]+.03, v[2]-.03, v[3]+.03, .03, AZUL if h(s, 11) < .35 else (.52, .52, .50))
                # ar-condicionado, varal
                q = h(s, 12)
                if (q < .13 or face == 'patio' and not vs == [] and not (face == 'patio' and pt) and q < .30) and a > 0 or face == 'patio' and not pt and a == 0 and q < .5: ar(f, md+(.2 if q < .06 else -.2), a*AN+.30, 0, s)
                elif face == 'rua' and c % 2 == 0 and h(s, 13) < .22: varal(f, md, a*AN+.92, s)
        f.q('escada', [(-13-.0, 0, fj), (-13+.05, 0, fj), (-13+.05, H, fj), (-13, H, fj)], (0, 0, 1), c=(.62, .60, .56)); f.q('escada', [(13-.05, 0, fj), (13, 0, fj), (13, H, fj), (13-.05, H, fj)], (0, 0, 1), c=(.62, .60, .56))
        # platibanda: reta, com pingadeira
        f.parede('placa_p', -13, 13, H, H+.95, 0, [], CEM*.80); f.caixa('escada', -13.04, 13.04, H+.95, H+1.02, -.18, .05, CEM*.8, 'fbtsed'); f.q('placa_p', [(-13, H+.2, -.13), (13, H+.2, -.13), (13, H+.95, -.13), (-13, H+.95, -.13)], (0, 0, -1), c=CEM*.6)
        if y0-1.5 > -.2 or nome == 'cima':
            if face == 'patio': f.parede('escada', -13, 13, -1.45, 0, 0, [], CEM*.85); f.caixa('escada', -13, 13, -.03, 0, 0, .05, CEM*.8, 'ft')
    # pontas quase cegas
    D_ = w1-w0; LIM = (0, D_)
    for u, n in ((-13, (-1, 0, 0)), (13, (1, 0, 0))):
        f = F(P, (u, y0, w0 if n[0] < 0 else w1), n); f0 = -1.45 if nome == 'cima' else 0
        for a in range(4):
            for c in range(4):
                x0 = c*D_/4; x1 = x0+D_/4; g = .009; s = 5000+nb*400+a*20+c+(200 if u > 0 else 0); vs = [(x0+.55, x0+1.45, 0., 2.12)] if a == 0 and c == 1 else [(x0+.7, x0+1.25, a*AN+1.45, a*AN+2.05)] if c == 2 and a > 0 else []; cor = (PESS if nb == 0 else VERDE)*(.93+.1*h(s, 1)); d0, d1 = a*AN+(g if a else 0), (a+1)*AN-g; f.parede('placa_p', x0+g, x1-g, d0, d1, 0, vs, cor, fundo=.12); fj = -.022; f.q('escada', [(x0-.05*(c > 0), d0, fj), (x0+.05, d0, fj), (x0+.05, d1, fj), (x0-.05*(c > 0), d1, fj)], (0, 0, 1), c=(.62, .60, .56)); f.q('escada', [(x0, d1-.05, fj), (x1, d1-.05, fj), (x1, d1+.07, fj), (x0, d1+.07, fj)], (0, 0, 1), c=(.62, .60, .56)); c == 3 and f.q('escada', [(x1-.05, d0, fj), (x1, d0, fj), (x1, d1, fj), (x1-.05, d1, fj)], (0, 0, 1), c=(.62, .60, .56))
                if vs and a == 0: v = vs[0]; f.caixa('ferro', v[0], v[1], .02, 2.10, -.10, -.06, (.30, .32, .32), 'f'); [f.caixa('ferro', v[0]+.1, v[1]-.1, y, y+.02, -.06, -.045, (.22, .24, .24), 'fts') for y in np.arange(.25, 1.1, .1)]; f.caixa('ferro', v[1]-.14, v[1]-.08, .95, 1.15, -.06, -.02, (.6, .6, .58), 'fted'); f.caixa('plastico', v[0]-.5, v[0]-.15, 1.3, 1.75, 0, .10, (.42, .43, .42), 'ftsed')
                elif vs: vitro(f, *vs[0], 0, s)
        if f0 < 0: f.parede('escada', 0, D_, f0, 0, 0, [], CEM*.8)
        f.parede('placa_p', 0, D_, H, H+.95, 0, [], CEM*.80); f.caixa('escada', -.04, D_+.04, H+.95, H+1.02, -.18, .05, CEM*.8, 'fbtsed'); f.q('placa_p', [(0, H+.2, -.13), (D_, H+.2, -.13), (D_, H+.95, -.13), (0, H+.95, -.13)], (0, 0, -1), c=CEM*.6)
        # caixinha do alto e o cano de chuva por fora
        x = D_*.5+.35; f.caixa('escada', x-.22, x+.22, H+.10, H+.55, 0, .30, CEM*.75, 'ftsed'); tubo(P, 'plastico', f.p(x, H+.12, .13), f.p(x, .25, .13), .055, (.60, .60, .57)); tubo(P, 'plastico', f.p(x, .26, .13), f.p(x+.02, .10, .34), .055, (.60, .60, .57)); [f.caixa('aluminio', x-.075, x+.075, y, y+.04, 0, .195, (.45, .45, .43), 'ftsed') for y in np.arange(1.2, H, 2.1)]
        if nome == 'baixo': texto(f, f'{GR} {NUM}', 1.40, (D_-1.85) if u > 0 else 1.85, H-2.45, .006, c=(1.25, 1.25, 1.22))
        # mancha da chuva
    # telhado baixo de fibrocimento atrás da platibanda, e a caixa mais alta no meio
    f = O(P, 0, y0+H, (w0+w1)/2); D2 = D_/2-.14; f.q('escada', [(-12.86, .20, -D2), (12.86, .20, -D2), (12.86, .20, D2), (-12.86, .20, D2)], (0, 1, 0), c=(.5, .5, .47)); ond = np.arange(-12.4, 12.41, .0443); yo = .024*np.cos((ond/.177)*2*math.pi)
    for s_ in (-1, 1):
        pz = [(0, .80), (s_*(D2-.35), .34)]; P_, N_, U_, I_ = [], [], [], []
        for j, (x, o) in enumerate(zip(ond, yo)):
            dx = -.024*2*math.pi/.177*math.sin(x/.177*2*math.pi); n_ = np.array([-dx, 1, .12*s_]); n_ /= np.linalg.norm(n_); P_ += [f.p(x, pz[0][1]+o, pz[0][0]), f.p(x, pz[1][1]+o, pz[1][0])]; N_ += [n_, n_]; U_ += [(x/3, 0), (x/3, 1.2)]; j and I_.extend([2*j-2, 2*j-1, 2*j+1, 2*j-2, 2*j+1, 2*j] if s_ > 0 else [2*j-2, 2*j+1, 2*j-1, 2*j-2, 2*j, 2*j+1])
        P.tri('fibro', P_, N_, U_, [(1, 1, 1)]*len(P_), I_)
    cx = f; cx.caixa('placa_p', -2.6, 2.6, .2, 2.75, -1.7, 1.7, PESS*.9, 'fbed'); cx.caixa('escada', -2.8, 2.8, 2.75, 2.88, -1.9, 1.9, CEM*.8); [cx.caixa('ferro', -.4+q, .4+q, .5, 1.9, 1.70, 1.72, (.30, .32, .32), 'fted') for q in (1.4,)]
    for q in range(4): x, z = -10+q*6.2+h(q, nb), (h(q, nb, 2)-.5)*4; tubo(P, 'aluminio', f.p(x, .5, z), f.p(x, 2.6+h(q, 3), z), .016, (.5, .5, .5), 5); yy = 2.5+h(q, 3); [tubo(P, 'aluminio', f.p(x-.32+abs(k)*.03, yy, z+k*.14), f.p(x+.32-abs(k)*.03, yy, z+k*.14), .006, (.6, .6, .6), 4) for k in range(-3, 4)]; tubo(P, 'aluminio', f.p(x, yy, z-.5), f.p(x, yy, z+.5), .010, (.6, .6, .6), 4)
    colide('lamina_'+nome, -13, 13, y0-1.4 if nome == 'cima' else y0, y0+H+1, w0, w1)
def ar(f, u, y, w, s):
    c = np.array((.70, .69, .64))*(.8+.2*h(s, 20)); f.caixa('aluminio', u-.38, u+.38, y, y+.52, w+.06, w+.34, c, 'fbtsed'); a = np.linspace(0, 2*math.pi, 17); f.m.tri('aluminio', [f.p(u-.08, y+.26, w+.345)]+[f.p(u-.08+.20*math.cos(t), y+.26+.20*math.sin(t), w+.345) for t in a], [f.n]*18, [(0, 0)]*18, [(.05, .05, .05)]*18, [[0, j+1, j+2] for j in range(16)]); [f.caixa('aluminio', u-.08-r, u-.08+r, y+.255, y+.265, w+.35, w+.356, c, 'fts') for r in (.2,)]; [f.caixa('aluminio', u-.085+.2*k, u-.075+.2*k, y+.26-.2*math.sqrt(1-k*k), y+.26+.2*math.sqrt(1-k*k), w+.35, w+.356, c, 'fed') for k in (-.7, -.35, 0, .35, .7)]; [f.caixa('aluminio', u+q, u+q+.03, y-.05, y, w, w+.36, (.35, .25, .18), 'fsed') for q in (-.3, .27)]; tubo(f.m, 'plastico', f.p(u+.3, y+.1, w+.05), f.p(u+.34, y-.35, w+.03), .012, (.6, .6, .56), 5)
def varal(f, u, y, s):
    [f.caixa('aluminio', u+q-.01, u+q+.01, y, y+.02, 0, .55, (.6, .6, .6), 'ftsed') for q in (-.8, .8)]; [tubo(f.m, 'aluminio', f.p(u-.8, y+.015, z), f.p(u+.8, y+.015, z), .004, (.7, .7, .7), 4) for z in (.2, .36, .52)]; x = u-.72
    for q in range(5):
        l = .22+.24*h(s, q, 30); c = np.array([(.62, .62, .6), (.34, .12, .10), (.12, .18, .30), (.10, .10, .11), (.50, .42, .24), (.46, .30, .33), (.40, .42, .40)][int(h(s, q, 31)*7)]); alt = .35+.45*h(s, q, 32); z = (.2, .36, .52)[q % 3]
        if x+l > u+.74: break
        def faixa(x0, x1, y0, y1): nx = 3; [f.q('pano', [(x0+(x1-x0)*j/nx, y1, z+.02*math.sin(j*2.2)), (x0+(x1-x0)*(j+1)/nx, y1, z+.02*math.sin((j+1)*2.2)), (x0+(x1-x0)*(j+1)/nx, y0, z+.035*math.sin((j+1)*2.2)), (x0+(x1-x0)*j/nx, y0, z+.035*math.sin(j*2.2))], (.25*(-1)**j, 0, 1), c=c*(.85+.15*(j % 2))) for j in range(nx)]
        tp = int(h(s, q, 33)*4); yt = y+.012
        if tp == 0: l = .44; faixa(x+.09, x+.35, yt-.55, yt); f.q('pano', [(x+.09, yt, z), (x+.09, yt-.17, z), (x, yt-.22, z), (x-.02, yt-.10, z)], (0, 0, 1), c=c*.9); f.q('pano', [(x+.35, yt, z), (x+.35, yt-.17, z), (x+.44, yt-.22, z), (x+.46, yt-.10, z)], (0, 0, 1), c=c*.9)          # camiseta
        elif tp == 1: l = .34; faixa(x, x+.34, yt-.22, yt); faixa(x, x+.155, yt-.86, yt-.22); faixa(x+.185, x+.34, yt-.86, yt-.22)          # calça
        else: faixa(x, x+l, yt-alt, yt)
        x += l+.05
PATAM = []
def escadas():
    """lance A sobe do andar da lâmina de baixo ao da de cima; lance B volta e chega no andar seguinte. 8 espelhos de 17,5 cm, 7 pisos de 28,6 cm"""
    E, NP = .175, 7; PI = 2/NP; LG = 1.60; lat = SALM
    def guarda(f, pts, cor=AZUL):          # ferro azul: tubo em cima, no meio e barra em pé
        for (a, b) in zip(pts, pts[1:]):
            a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b-a); up = np.array([0, 1, 0]); tubo(f, 'aluminio', a+up*1.0, b+up*1.0, .024, cor, 7); tubo(f, 'aluminio', a+up*.16, b+up*.16, .012, cor, 5); n = max(1, round(L/.125))
            for j in range(n+1): p = a+(b-a)*j/n; g = .020 if j in (0, n) else .0075; tubo(f, 'aluminio', p+up*(0 if g > .01 else .16), p+up*1.0, g, cor, 6 if g > .01 else 4)
    for ie, x in enumerate((-8, 0, 8)):
        M = m('escadas', f'escada_{ie+1}'); G_ = m('ferro', f'guarda_{ie+1}'); f = O(M, x)
        def lance(u0, u1, y, sent, nm):          # sent -1: sobe rumo à lâmina de cima (w de +1 a -1)
            ym = lambda w: y+1.4*(1-sent*-1*0) if False else y+E+(1.4-E)*((1-w)/2 if sent < 0 else (w+1)/2)
            for j in range(NP):
                a = 1-j*PI if sent < 0 else -1+j*PI; b = a+sent*PI; yy = y+(j+1)*E; w0, w1 = min(a, b), max(a, b); cg = CEM*(.92+.12*h(ie, y, j)); f.q('escada', [(u0, yy, w1), (u1, yy, w1), (u1, yy, w0), (u0, yy, w0)], (0, 1, 0), c=cg); f.q('escada', [(u0, yy-E, a), (u1, yy-E, a), (u1, yy, a), (u0, yy, a)], (0, 0, -sent), c=cg*.74); f.caixa('escada', u0, u1, yy-.022, yy+.0015, a-.004 if sent < 0 else a-.012, a+.012 if sent < 0 else a+.004, cg*.62, 'fbt'); colide(f'{nm}_{j}', x+u0, x+u1, yy-.30, yy, w0-(.012 if sent > 0 else 0), w1+(.012 if sent < 0 else 0))
            f.q('escada', [(u0, y+1.4-E, 1 if sent > 0 else -1), (u1, y+1.4-E, 1 if sent > 0 else -1), (u1, y+1.4, 1 if sent > 0 else -1), (u0, y+1.4, 1 if sent > 0 else -1)], (0, 0, -sent), c=CEM*.68)
            lo = lambda w: ym(w)-.42; f.q('escada', [(u0, lo(1), 1), (u1, lo(1), 1), (u1, lo(-1), -1), (u0, lo(-1), -1)], (0, -1, 0), c=CEM*.80)
            # viga lateral salmão, grossa, dos dois lados
            for ua, ub, fo in ((u0-.0, u0+.13, 'l'), (u1-.13, u1, 'r')):
                hi = lambda w: ym(w)+.10; 
                for uu, nn in ((ua, -1), (ub, 1)): f.q('placa_p', [(uu, lo(1), 1), (uu, lo(-1), -1), (uu, hi(-1), -1), (uu, hi(1), 1)], (nn, 0, 0), c=lat*(.95+.1*h(ie, y, ua)))
                f.q('placa_p', [(ua, hi(1), 1), (ub, hi(1), 1), (ub, hi(-1), -1), (ua, hi(-1), -1)], (0, 1, 0), c=lat*.92); [f.q('placa_p', [(ua, lo(w), w), (ub, lo(w), w), (ub, hi(w), w), (ua, hi(w), w)], (0, 0, w), c=lat) for w in (-1, 1)]
                uc = (ua+ub)/2; guarda(G_, [f.p(uc, hi(1), 1), f.p(uc, hi(-1), -1)])
            [caixa_col(B, f'{nm}_g{q}', O(None, x), a, b, y+(1.4*j/4), y+1.4*(j+1)/4+1.1, *((1-.5*(j+1), 1-.5*j) if sent < 0 else (-1+.5*j, -1+.5*(j+1)))) for q, (a, b, j) in enumerate([(a, b, j) for a, b in ((u0, u0+.13), (u1-.13, u1)) for j in range(4)])]
        def patamar(y, w0, w1, nm, borda, abre):          # laje de 16 cm com testeira salmão
            esp = .22; f.q('escada', [(-LG, y, w1), (LG, y, w1), (LG, y, w0), (-LG, y, w0)], (0, 1, 0), c=CEM*.95); f.q('escada', [(-LG, y-esp, w1), (LG, y-esp, w1), (LG, y-esp, w0), (-LG, y-esp, w0)], (0, -1, 0), c=CEM*.78); fr = w0 if borda < 0 else w1; f.q('placa_p', [(-LG, y-.42 if False else y-esp, fr), (LG, y-esp, fr), (LG, y, fr), (-LG, y, fr)], (0, 0, borda), c=lat)
            for uu, nn in ((-LG, -1), (LG, 1)):
                f.caixa('placa_p', min(uu, uu-nn*.13), max(uu, uu-nn*.13), y-.34, y+.10, w0, w1, lat*.97, 'fbtsed'); uc = uu-nn*.065; guarda(G_, [f.p(uc, y+.10, w1-.02), f.p(uc, y+.10, w0+.02)]); caixa_col(B, f'{nm}_l{nn}', O(None, x), min(uu, uu-nn*.13), max(uu, uu-nn*.13), y-.3, y+1.1, w0, w1)
            for a, b in abre: f.caixa('placa_p', a, b, y, y+.10, fr-.13 if borda > 0 else fr, fr if borda > 0 else fr+.13, lat*.95, 'fbted'); wc = fr-borda*.065; guarda(G_, [f.p(a+.03, y+.10, wc), f.p(b-.03, y+.10, wc)]); caixa_col(B, f'{nm}_f', O(None, x), a, b, y, y+1.1, min(wc-.06, wc+.06), max(wc-.06, wc+.06))
            colide(nm, x-LG, x+LG, y-esp, y, w0, w1); s = 9000+ie*100+y*7
            # lâmpada de cada andar: uma de cada cor, uma queimada
            q = h(s, 1); k = 'plastico' if ie == 1 and abs(y-5.6) < .1 else ('luz_cor1', 'luz_cor2', 'luz_cor3', 'luz_quente')[int(q*4)]; pw = w1 if borda < 0 else w0; sg = -1 if borda < 0 else 1; f.caixa('plastico', -.09, .09, y+2.28, y+2.34, *sorted((pw, pw+sg*.16)), (.5, .5, .48)); f.caixa(k, -.055, .055, y+2.16, y+2.28, *sorted((pw+sg*.03, pw+sg*.14)), (.5, .5, .48)); k != 'plastico' and LUZ[B].append([round(float(z), 2) for z in f.p(0, y+2.1, pw+sg*.2)]+['patamar']); PATAM.append((ie, y, 'baixo' if borda < 0 else 'cima'))
            vida(f, y, w0, w1, borda, s)
        for k in range(4):
            y = k*AN
            if k: patamar(y, 1.0, 2.5, f'pat_{ie}_b{k}', -1, [])
            patamar(y+1.4, -2.5, -1.0, f'pat_{ie}_c{k}', 1, [] if k < 3 else [(.02, LG-.13)]); lance(-LG, -.01, y, -1, f'deg_{ie}_a{k}')
            if k < 3: lance(.01, LG, y+1.4, 1, f'deg_{ie}_b{k}')
        # portas dos apartamentos: a cada patamar, duas de cada lado
        for nb, (y0, w, n) in enumerate(((0, 2.5, -1), (1.4, -2.5, 1))):
            fp = O(m('predio', 'portas'), 0, y0, w, (0, 0, n))
            for k in range(4):
                for q in (-.95, .95): u = (x+q)*n; ap = f'{k+1}{ie*4+nb*2+(1 if q < 0 else 2):02d}' if k else f'{ie*4+nb*2+(1 if q < 0 else 2):02d}'; porta(fp, u, k*AN, 0, 700+ie*60+nb*30+k*4+q, ap)
def vida(f, y, w0, w1, borda, s):
    """coisa de gente no patamar, sempre encostada na lateral: sobra mais de um metro para passar"""
    pw = w1 if borda < 0 else w0; sg = -1 if borda < 0 else 1; q = h(s, 40); u = (1.28 if h(s, 41) < .5 else -1.28); w = pw+sg*.95
    if y < 1 and borda < 0: return
    if q < .40: vaso(f, u, y, w, .13+.05*h(s, 42), int(h(s, 43)*3), s)
    elif q < .52: v = np.array((.03, .03, .035)); r = .17; [f.m.q('plastico', [f.p(u+r*a*math.cos(t), y+c, w+r*a*math.sin(t)), f.p(u+r*a*math.cos(t+.7), y+c, w+r*a*math.sin(t+.7)), f.p(u+r*b*math.cos(t+.7), y+d, w+r*b*math.sin(t+.7)), f.p(u+r*b*math.cos(t), y+d, w+r*b*math.sin(t))], f.t*math.cos(t+.35)+f.n*math.sin(t+.35)+Y*.3, c=v) for t in np.arange(0, 6.2, .7) for a, b, c, d in ((.9, 1.05, 0, .18), (1.05, .5, .18, .34), (.5, .15, .34, .38), (.15, .35, .38, .46))]
    elif q < .62: f.caixa('plastico', u-.14, u+.14, y, y+.30, w-.2, w+.2, (.10, .22, .40), 'fbted')
def cartao(ma, base, eixo, lado, L, W_, qd, curva, c, nseg=6, dobra=.25, v0=0.):
    """folha em fita: nasce em base, sai no rumo do eixo e cai com o peso"""
    eixo = np.array(eixo, float); eixo /= np.linalg.norm(eixo); lado = np.array(lado, float); lado -= eixo*(lado@eixo); lado /= np.linalg.norm(lado); P, N, U, C, I = [], [], [], [], []; p = np.array(base, float); d = eixo.copy(); ox, oy = (qd % 2)*.5, (qd//2)*.5
    for j in range(nseg+1):
        t = j/nseg; n = np.cross(lado, d); n = n if n[1] > 0 else -n; dz = n*W_*dobra*.5
        for k in (-1, 0, 1): P.append(p+lado*k*W_/2+(dz if k else 0)); N.append((n+lado*k*.35)/np.linalg.norm(n+lado*k*.35)); U.append((ox+.25+k*.248, oy+.498-t*.494)); C.append(np.array(c)*(.72+.28*t))
        p = p+d*L/nseg; d = d+np.array([0, -curva/nseg, 0]); d /= np.linalg.norm(d)
    for j in range(nseg):
        for k in (0, 1): a = 3*j+k; I += [a, a+1, a+4, a, a+4, a+3]
    ma.tri('folhagem', P, N, U, C, I)
def bananeira(ma, x, z, H, s, y=0):
    r = np.random.default_rng(int(s)); incl = r.normal(0, .05, 2); topo = np.array([x+incl[0]*H, y+H, z+incl[1]*H]); a = np.array([x, y-.05, z]); [tubo(ma, 'casca', a+(topo-a)*k/4, a+(topo-a)*(k+1)/4, .11-.013*k, (.62, .74, .38) if k % 2 else (.72, .72, .42), 9) for k in range(4)]
    for j in range(8): t = j*2.4+r.random()*.5; el = .35+1.1*(j/8); d = np.array([math.cos(t), el*1.5, math.sin(t)]); L_ = H*.55+r.random()*.5; cartao(ma, topo-np.array([0, .25*(1-j/8), 0]), d, np.cross(d, (0, 1, 0)), L_, .52, 0, 1.9-.9*j/8, np.array((1, 1, .9))*(.8+.35*r.random()) if j > 1 else (1.05, .8, .5), 7, .30)
def palmeira(ma, x, z, H, s, y=0):
    r = np.random.default_rng(int(s)); inc = r.normal(0, .03, 2); ps = [np.array([x+inc[0]*H*t*t, y+H*t-.05, z+inc[1]*H*t*t]) for t in np.linspace(0, 1, 9)]; [tubo(ma, 'casca', a, b, .085-.004*k, (.80, .78, .72), 9) for k, (a, b) in enumerate(zip(ps, ps[1:]))]; topo = ps[-1]; tubo(ma, 'plastico', topo, topo+np.array([0, .7, 0]), .05, (.12, .22, .06), 8)
    for j in range(13): t = j*2.4; el = -.1+1.5*(j/13); d = np.array([math.cos(t), el+.35, math.sin(t)]); cartao(ma, topo+np.array([0, .62, 0]), d, np.cross(d, (0, 1, 0)), 1.9+.3*r.random(), .95, 1, 1.7, np.array((1, 1, .95))*(.75+.4*r.random()), 7, .45)
def mamoeiro(ma, x, z, H, s, y=0):
    r = np.random.default_rng(int(s)); topo = np.array([x+r.normal(0, .08), y+H, z+r.normal(0, .08)]); tubo(ma, 'casca', (x, y-.05, z), topo, .065, (.9, .88, .80), 9)
    for j in range(17):
        t = j*2.4; el = -.35+1.5*(j/17); d = np.array([math.cos(t), el, math.sin(t)]); d /= np.linalg.norm(d); b0 = topo-np.array([0, .45*(1-j/17), 0]); L_ = .75+.2*r.random()-.3*(j/17); b1 = b0+d*L_; tubo(ma, 'plastico', b0, b1, .011, (.28, .36, .12), 5); e = np.array([d[0], -.35, d[2]]); cartao(ma, b1-e*.28, e, np.cross(e, (0, 1, 0)), .80, .80, 2, .5, np.array((1, 1, .9))*(.75+.4*r.random()), 3, .12)
    for j in range(7): t = j*2.4; torno(ma, topo+np.array([.105*math.cos(t), -.32-.06*j, .105*math.sin(t)]), [(.012, .10), (.030, .07), (.050, .02), (.060, -.05), (.052, -.12), (.028, -.165), (.002, -.18)], (.10, .20, .045) if j < 5 else (.46, .30, .05))
def torno(ma, o, perfil, c, n=10):          # corpo redondo por perfil (raio, altura)
    P, N, I = [], [], []; pf = np.array(perfil, float); tg = np.gradient(pf, axis=0)
    for (r_, y_), (dr, dy) in zip(pf, tg):
        for q in range(n): a = 2*math.pi*q/n; v = np.array([-dy*math.cos(a), dr, -dy*math.sin(a)]); P.append(o+np.array([r_*math.cos(a), y_, r_*math.sin(a)])); N.append(v/max(1e-9, np.linalg.norm(v)))
    for k in range(len(pf)-1):
        for q in range(n): a, b, e, d = k*n+q, k*n+(q+1) % n, (k+1)*n+(q+1) % n, (k+1)*n+q; I += [a, b, e, a, e, d]
    t0 = I[:3]; I = I if np.cross(P[t0[1]]-P[t0[0]], P[t0[2]]-P[t0[0]])@N[t0[0]] > 0 else [x for t in range(0, len(I), 3) for x in (I[t], I[t+2], I[t+1])]; ma.tri('plastico', P, N, [(0, 0)]*len(P), [np.array(c)*(.85+.3*sorte(q)) for q in range(len(P))], I)
def espada(ma, x, z, s, y=0, esc=1.): [cartao(ma, (x+.05*math.cos(j*2.1), y-.02, z+.05*math.sin(j*2.1)), (.16*math.cos(j*2.1), 1, .16*math.sin(j*2.1)), (math.cos(j*2.1+.8), 0, math.sin(j*2.1+.8)), (.75+.3*sorte(s, j))*esc, .42*esc, 3, .05, np.array((1, 1, .9))*(.8+.4*sorte(s, j, 2)), 2, .1) for j in range(4)]
def moita(ma, x, z, s, y=0, esc=1., qd=2): [cartao(ma, (x, y, z), (math.cos(j*2.4), .5+1.2*sorte(s, j), math.sin(j*2.4)), (-math.sin(j*2.4), 0, math.cos(j*2.4)), (.5+.4*sorte(s, j, 1))*esc, .42*esc, qd, 1.5, np.array((.9, 1, .8))*(.55+.5*sorte(s, j, 3)), 4, .3) for j in range(11)]
def vaso(f, u, y, w, r, tp, s):
    c = [(.42, .15, .08), (.55, .55, .52), (.10, .10, .11), (.12, .20, .34)][int(h(s, 50)*4)]; an = np.linspace(0, 2*math.pi, 11); H = r*1.7
    for a, b in zip(an, an[1:]): p = lambda t, k, yy: f.p(u+r*k*math.cos(t), y+yy, w+r*k*math.sin(t)); nn = f.t*math.cos((a+b)/2)+f.n*math.sin((a+b)/2); f.m.q('plastico', [p(a, .72, 0), p(b, .72, 0), p(b, 1, H), p(a, 1, H)], nn, c=c); f.m.q('plastico', [p(a, .9, H-.03), p(b, .9, H-.03), p(b, 1, H), p(a, 1, H)], Y-nn*.2, c=np.array(c)*.8); f.m.tri('terra', [p(a, .9, H-.03), p(b, .9, H-.03), f.p(u, y+H-.02, w)], [Y]*3, [(0, 0), (.1, 0), (0, .1)], [(.5, .5, .5)]*3, [0, 2, 1])
    P = f.p(u, y+H-.03, w); V = m('plantas', 'vasos'); (espada(V, P[0], P[2], s, P[1], .75) if tp == 0 else moita(V, P[0], P[2], s, P[1], .62, 2 if tp == 1 else 1))
def patio():
    C_ = m('chao', 'patio'); f = O(C_); r = np.random.default_rng(SEM); Pl = m('plantas', 'jardim')
    # faixa de caco junto das duas paredes, e a boca de cada escada; no meio, canteiro
    can = [(-12.9, -10.1), (-6.0, -2.0), (2.0, 6.0), (10.1, 12.9)]
    x0 = -13.
    def piso(a, b, c, d, k='caco', col=(1, 1, 1), y=0.):
        nx, nz = max(1, round((b-a)/1.1)), max(1, round((d-c)/1.1)); X = np.linspace(a, b, nx+1); Z = np.linspace(c, d, nz+1); [f.q(k, [(X[i], y, Z[j+1]), (X[i+1], y, Z[j+1]), (X[i+1], y, Z[j]), (X[i], y, Z[j])], (0, 1, 0), c=np.array(col)*(.78+.3*h(i, j, a))) for i in range(nx) for j in range(nz)]
    piso(-13, 13, 1.15, 2.5); piso(-13, 13, -2.5, -1.75); ant = -13
    for a, b in can: piso(ant, a, -1.75, 1.15) if a > ant else None; ant = b
    piso(ant, 13, -1.75, 1.15) if ant < 13 else None
    for i, (a, b) in enumerate(can):
        piso(a+.1, b-.1, -1.65, 1.05, 'terra', (.62, .60, .55), .10); [f.caixa('escada', *q, 0, .20, *z, CEM*.72, 'fbted') for q, z in (((a, b), (-1.75, -1.65)), ((a, b), (1.05, 1.15)), ((a, a+.1), (-1.65, 1.05)), ((b-.1, b), (-1.65, 1.05)))]; colide(f'canteiro_{i}', a, b, 0, .20, -1.75, 1.15)
    bananeira(Pl, -4.6, -.7, 3.0, 11, .1); bananeira(Pl, -3.7, .1, 2.2, 12, .1); bananeira(Pl, -5.1, .35, 1.6, 13, .1); palmeira(Pl, 5.3, -.6, 6.4, 14, .1); mamoeiro(Pl, 11.4, -.4, 3.9, 15, .1); mamoeiro(Pl, -2.5, -1.0, 2.5, 19, .1); bananeira(Pl, -11.4, -.6, 2.7, 16, .1); palmeira(Pl, -10.8, .3, 3.4, 17, .1)
    for i, (a, b) in enumerate(can):
        for j in range(9): x, z = r.uniform(a+.3, b-.3), r.uniform(-1.4, .8); (espada if j % 3 == 0 else moita)(Pl, x, z, 60+i*20+j, .1, .55+.5*r.random())
    for i, (x, z) in enumerate(((-12.2, 2.2), (-5.4, 2.25), (-2.6, 2.2), (3.2, 2.25), (5.2, 2.2), (10.9, 2.2), (-6.4, -2.2), (2.4, -2.2), (5.9, -2.2), (12.4, -2.2))): vaso(O(m('patio', 'vasos')), x, 0, z, .14+.07*h(i, 70), int(h(i, 71)*3), 300+i)
    for x, z in ((-9.4, 1.8), (1.7, 1.8), (6.6, -2.1)): g = O(m('patio', 'ralos')); g.caixa('ferro', x-.24, x+.24, 0, .004, z-.24, z+.24, (.24, .22, .20), 'ft'); [g.caixa('ferro', x-.2, x+.2, .004, .0055, z+q-.012, z+q+.012, (.05, .05, .05), 't') for q in np.arange(-.18, .19, .06)]
    # tanque e mangueira embaixo da escada do meio, cano que desce pelo canto
    g = O(m('patio', 'canos'));
    for x in (-10.35, -2.2, 5.7): tubo(g.m, 'plastico', (x, .0, 2.42), (x, 11.2, 2.42), .05, (.58, .58, .55)); tubo(g.m, 'plastico', (x+.5, .0, -2.42), (x+.5, 12.6, -2.42), .05, (.52, .53, .50))
    for w, y1 in ((2.47, 2.62), (-2.47, 4.02)): tubo(g.m, 'plastico', (-12.9, y1, w), (12.9, y1, w), .014, (.10, .10, .11), 5); tubo(g.m, 'plastico', (-12.9, y1+.06, w), (12.9, y1+.02, w), .009, (.55, .55, .52), 4)
def fora():
    C_ = m('chao', 'em_volta'); f = O(C_)
    def pl(k, a, b, c, d, ya, yb=None, col=(1, 1, 1), eixo='z', ps=2.): yb = ya if yb is None else yb; nx, nz = max(1, round((b-a)/ps)), max(1, round((d-c)/ps)); X = np.linspace(a, b, nx+1); Z = np.linspace(c, d, nz+1); y = lambda x, z: ya+(yb-ya)*((z-c)/(d-c) if eixo == 'z' else (x-a)/(b-a)); n = (0, 1, -(yb-ya)/(d-c)) if eixo == 'z' else (-(yb-ya)/(b-a), 1, 0); [f.q(k, [(X[i], y(X[i], Z[j+1]), Z[j+1]), (X[i+1], y(X[i+1], Z[j+1]), Z[j+1]), (X[i+1], y(X[i+1], Z[j]), Z[j]), (X[i], y(X[i], Z[j]), Z[j])], n, c=np.array(col)*(.88+.2*h(i, j, a))) for i in range(nx) for j in range(nz)]
    # frente: passeio de 1,4 m, garagem, rua
    pl('calcada', -13, 13, 10.5, 11.9, 0); pl('escada', -13, 10.4, 11.9, 16.9, 0, col=(.62, .61, .58)); pl('calcada', 10.4, 18, 10.5, 16.9, 0); pl('asfalto', -18, 18, 16.9, 23.5, 0); pl('grama', -18, -13, 10.5, 16.9, 0); pl('grama', -18, -13, 2.5, 10.5, 0); pl('grama', -18, -13, -2.5, 2.5, 0); pl('calcada', -14.6, -13, -2.5, 2.5, .004); pl('grama', -18, -13, -10.5, -2.5, 1.4, 0); f.q('escada', [(-13, -.02, -10.5), (-13, -.02, -2.5), (-13, 1.4, -2.5), (-13, 1.4, -10.5)], (-1, 0, 0), c=CEM*.8)
    pl('calcada', -18, 18, -11.9, -10.5, 1.4); pl('asfalto', -18, 18, -18, -11.9, 1.4); [f.q('escada', [(-18, -.6, z), (18, -.6, z), (18, y, z), (-18, y, z)], (0, 0, s_), c=CEM*.7) for z, y, s_ in ((23.5, 0, 1), (-18, 1.4, -1))]; [f.q('escada', [(x, -.6, -18), (x, -.6, 23.5), (x, 0, 23.5), (x, 1.4, -18)], (s_, 0, 0), c=(.4, .4, .38)) for x, s_ in ((-18.01, -1),)]
    # viela de degrau, do lado direito: três lances curtos ao lado da lâmina de cima
    G = m('chao', 'viela'); f = O(G); pl('calcada', 13, 18, 2.5, 10.5, 0, col=(1.12, 1.09, 1.0)); pl('calcada', 13, 18, -2.5, 2.5, 0, col=(1.12, 1.09, 1.0)); y = 0.; z = -2.5
    for q, (nd, pat) in enumerate(((3, 2.0), (2, 1.9), (3, 1.7))):
        for j in range(nd): f.q('escada', [(14.4, y, z), (16.9, y, z), (16.9, y+.175, z), (14.4, y+.175, z)], (0, 0, 1), c=CEM*.75); y += .175; dz = .30 if j < nd-1 else pat; f.q('calcada', [(14.4, y, z), (16.9, y, z), (16.9, y, z-dz), (14.4, y, z-dz)], (0, 1, 0), c=(1.12, 1.09, 1.0)); f.caixa('escada', 14.4, 16.9, y-.03, y+.002, z-.03, z+.006, CEM*.55, 'ft'); colide(f'viela_{q}_{j}', 14.4, 16.9, y-.6, y, -10.5, z); z -= dz
    f.q('calcada', [(14.4, 1.4, z), (16.9, 1.4, z), (16.9, 1.4, -10.5), (14.4, 1.4, -10.5)], (0, 1, 0), c=(1.12, 1.09, 1.0)) if z > -10.5 else None
    Pl = m('plantas', 'viela')
    for a, b in ((13., 14.4), (16.9, 18.)):          # canteiro e muretinha dos dois lados
        f.caixa('placa_p', *((b-.14, b) if a < 14 else (a, a+.14)), 0, 1.85, -10.5, -2.5, CEM*.85, 'fbted'); pl('grama', *((a, b-.14) if a < 14 else (a+.14, b)), -10.5, -2.5, 1.55, .5); f.q('escada', [(a, 0, -2.5), (b, 0, -2.5), (b, .5, -2.5), (a, .5, -2.5)], (0, 0, 1), c=CEM*.8); colide(f'mureta_{a}', a, b, 0, 1.85, -10.5, -2.5); [(moita if j % 2 else espada)(Pl, a+.4+.5*h(j, a), -3.1-j*.95, 500+j+a, .5+1.05*(.6+j*.95)/8, .8) for j in range(8)]
    # guia e canteiro de planta espinhuda na frente da garagem
    g = O(m('chao', 'guias')); 
    for j, (a, b) in enumerate(((-13, 10.4),)): pass
    g.caixa('guia', -18, 18, 1.4, 1.41, -11.92, -11.80, f='ft')
def garagem():
    G = m('garagem', 'cobertura'); f = O(G); T = m('garagem', 'chao_pintado'); t = O(T); a0, vg = -13., 2.6; fe = (.16, .10, .07); r = np.random.default_rng(8); yf, yb = 2.75, 2.35          # frente mais alta, água para trás
    pts = [a0+.06+i*vg for i in range(10)]; pts[-1] = 10.34
    for i, x in enumerate(pts):
        for z, yy in ((16.6, yf), (12.1, yb)): f.caixa('casca' if False else 'ferro', x-.05, x+.05, 0, yy-.02, z-.05, z+.05, fe, 'fbed'); f.caixa('escada', x-.16, x+.16, 0, .22, z-.16, z+.16, CEM*.8, 'fbted'); colide(f'pilar_{i}_{int(z)}', x-.08, x+.08, 0, 2.4, z-.08, z+.08)
        d = np.array([0, yb-yf, 12.1-16.6]); f.q('ferro', [(x-.04, yf-.02, 16.85), (x-.04, yb-.02, 11.95), (x-.04, yb+.08, 11.95), (x-.04, yf+.08, 16.85)], (-1, 0, 0), c=fe); f.q('ferro', [(x+.04, yf-.02, 16.85), (x+.04, yb-.02, 11.95), (x+.04, yb+.08, 11.95), (x+.04, yf+.08, 16.85)], (1, 0, 0), c=fe); f.q('ferro', [(x-.04, yf-.02, 16.85), (x+.04, yf-.02, 16.85), (x+.04, yb-.02, 11.95), (x-.04, yb-.02, 11.95)], (0, -1, 0), c=fe)
    for z in (16.6, 14.9, 13.4, 12.1): yy = yb+(yf-yb)*(z-12.1)/4.5; f.caixa('ferro', -13, 10.4, yy+.08, yy+.15, z-.03, z+.03, fe)
    f.caixa('ferro', -13, 10.4, yf-.10, yf+.14, 16.64, 16.68, np.array(fe)*1.2, 'fbts')
    ond = np.arange(-13.2, 10.61, .0443); vista = []          # telha ondulada, com a borda de verdade
    for s_, dy in ((1, 0), (-1, -.008)):
        P_, N_, U_, C_, I_ = [], [], [], [], []
        for j, x in enumerate(ond):
            o = .025*math.cos(x/.177*2*math.pi); dx = -.025*2*math.pi/.177*math.sin(x/.177*2*math.pi); n_ = np.array([-dx, 1, -.09])*s_; n_ /= np.linalg.norm(n_)
            for q, z in enumerate((17.15, 14.45, 11.75)): P_.append((x, yb+(yf-yb)*(z-12.1)/4.5+.18+o+dy, z)); N_.append(n_); U_.append((x/3, z/3)); C_.append(np.array((1, 1, 1))*(.9 if s_ > 0 else .6)*(.88+.2*h(int((x+13.2)//.92), q)))
            if j:
                for q in (0, 1): a, b = 3*(j-1)+q, 3*j+q; I_ += [a, b, b+1, a, b+1, a+1] if s_ > 0 else [a, b+1, b, a, a+1, b+1]
        G.tri('fibro', P_, N_, U_, C_, I_)
    for j in range(len(ond)-1): x, x2 = ond[j], ond[j+1]; o, o2 = (.025*math.cos(q/.177*2*math.pi) for q in (x, x2)); [f.q('fibro', [(x, yy+.18+o-.008, z), (x2, yy+.18+o2-.008, z), (x2, yy+.18+o2, z), (x, yy+.18+o, z)], (0, 0, sn)) for z, sn in ((17.15, 1), (11.75, -1)) for yy in (yb+(yf-yb)*(z-12.1)/4.5,)]
    for i in range(9):          # vaga pintada, número, batente e mancha de óleo
        x = a0+vg*i+vg/2; D = .55+.45*h(i, 80); [t.q('pintura_branca', [(x+q-.05, .004, z1), (x+q+.05, .004, z1), (x+q+.05, .004, z0), (x+q-.05, .004, z0)], (0, 1, 0), c=np.array((1, 1, 1))*D*(.8+.3*h(i, z0))) for q in ((-vg/2, vg/2) if i == 8 else (-vg/2,)) for z0, z1 in zip(np.arange(12.6, 16.7, .6), np.arange(13.2, 17.3, .6)) if z1 < 16.95]; f.caixa('escada', x-.85, x+.85, 0, .13, 12.55, 12.72, CEM*(.7+.2*h(i, 81)), 'fbted'); colide(f'batente_{i}', x-.85, x+.85, 0, .13, 12.55, 12.72); g = F(T, (x, .005, 16.4), (0, 1, 0)); g.t = np.float32([1, 0, 0])
        q = TextPath((0, 0), f'{(NUM-1)*24+i+1}', size=10, prop=FontProperties(fname=AQ+'/../../marca/letras/archivo-black-400-normal.ttf')); po = sorted([shapely.Polygon(z).buffer(0) for z in q.to_polygons() if len(z) > 3], key=lambda z: -z.area); gg = shapely.Polygon()
        for z in po: gg = gg.difference(z) if gg.contains(z.representative_point()) else gg.union(z)
        bx = gg.bounds; e = .55/(bx[3]-bx[1])
        for z in (gg.geoms if hasattr(gg, 'geoms') else [gg]):
            for tr in shapely.constrained_delaunay_triangles(z).geoms: X = (np.array(tr.exterior.coords)[:3]-[(bx[0]+bx[2])/2, bx[1]])*e; P = np.array([(x+a, .005, 16.3-b) for a, b in X]); T.tri('pintura_branca', P, [Y]*3, X, [np.array((1, 1, 1))*D]*3, [0, 1, 2] if np.cross(P[1]-P[0], P[2]-P[0])[1] > 0 else [0, 2, 1])
        if h(i, 82) < .7: an = np.linspace(0, 6.283, 15); rr = .22+.3*h(i, 83); cx, cz = x+.3*(h(i, 84)-.5), 14.+h(i, 85); T.tri('plastico', [(cx, .003, cz)]+[(cx+rr*(1+.3*math.sin(3*a+i))*math.cos(a), .003, cz+rr*(1+.25*math.cos(2*a+i))*math.sin(a)) for a in an], [Y]*16, [(0, 0)]*16, [(.055, .05, .045)]*16, [[0, j+2, j+1] for j in range(14)])
        if i in (1, 4, 7): f.caixa('plastico' if i == 4 else 'luz_fria', x-.6, x+.6, yb+.30, yb+.34, 14.4, 14.5, (.5, .5, .5)); i != 4 and LUZ[B].append([round(x, 2), yb+.25, 14.45, 'garagem'])
    Pl = m('plantas', 'garagem'); C = m('chao', 'canteiro_garagem'); f = O(C)
    for i in range(10): x = pts[i]; f.caixa('escada', x-.32, x+.32, 0, .18, 16.95, 17.45, CEM*.75, 'fbted'); f.q('terra', [(x-.27, .184, 17.4), (x+.27, .184, 17.4), (x+.27, .184, 17.0), (x-.27, .184, 17.0)], (0, 1, 0), c=(.6, .58, .54)); espada(Pl, x-.1, 17.2, 800+i, .18, .7); espada(Pl, x+.12, 17.22, 830+i, .18, .55)
lamina('baixo', 0., 2.5, 10.5, 1); lamina('cima', 1.4, -10.5, -2.5, -1); escadas(); patio(); fora(); garagem()
# paredes do térreo de baixo já nascem no nível do patamar zero; rota e lugar no mundo
lg = json.load(open(AQ+'/../../palmeiral/planta/conjunto.json'))['blocos']; doG = [b for b in lg if b['grupo'] == GR]; b = doG[NUM-1]; ce = np.mean(b['patio'], 0); u = np.array(b['cima'][0])-b['cima'][3]; u = u/np.linalg.norm(u); dn = np.mean(b['baixo'], 0)-ce; dn = dn/np.linalg.norm(dn)
A = {a: fim(SAI, a, sorted(q.items())) for a, q in sorted(OBJ[B].items())}; t = sum(a['triangulos'] for a in A.values())
json.dump(dict(peca=f'bloco {GR} {NUM}', arquivos=A, luzes=LUZ[B], patamares=PATAM, lugar=dict(planta=[round(float(c), 2) for c in ce], giro=round(math.degrees(math.atan2(dn[0], -dn[1])) % 360, 2))), open(SAI+'/bloco.json', 'w'), ensure_ascii=False); print(t, {k: v['triangulos'] for k, v in A.items()}, round(sum(a['mb'] for a in A.values()), 1), 'MB')
