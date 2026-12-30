# Texturas de cada porta. dom = porta inteira; o pedaco do fecho (janela) tem mapa proprio, mais fino, por fase.
from tinta import *
W, H = .80, 2.10
JAN = (W - .36, W + .05, .45, 1.55)          # x passa de W: e a testa da folha desdobrada (y = x - W)
def campos(sem, tam=(4096, 2048)):
    ppm = (tam[1] / 850, tam[0] / 2100); F = {}
    F['veio'] = fb(tam, ppm, (5, 160), sem + 1, 6, .62); F['las'] = fb(tam, ppm, (34, 60), sem + 2, 6, .62); F['suj'] = fb(tam, ppm, (90, 170), sem + 3, 6, .6)
    F['pv'] = fb(tam, ppm, (1.1, 90), sem + 4, 3, .7); F['ph'] = fb(tam, ppm, (90, 1.1), sem + 5, 3, .7); F['esc'] = fb(tam, ppm, (3.2, 220), sem + 6, 3, .6); F['mancha'] = fb(tam, ppm, (160, 260), sem + 7, 3, .5); return F
DOM = (0, .85, 0, H)
def grade(box, tam): x = np.linspace(box[0], box[1], tam[1], dtype='f4') * 1000; z = np.linspace(box[2], box[3], tam[0], dtype='f4') * 1000; return np.meshgrid(x, z)
def estrago(tipo, X, Z, fase):
    """marca de sola, ombro e pancada; vale para qualquer pele. mm"""
    L = 800; e = {k: np.zeros(X.shape, 'f4') for k in ('sola', 'afunda', 'risco', 'po')}
    if fase == 'inteira': return e
    n1 = ruido(X.shape, (3, 3), 91) * .5 + ruido(X.shape, (18, 14), 92); dn = sm(-.9, .7, n1)
    P = [(L - 168, 872, 7, 1.)] + ([(L - 205, 760, -11, .8)] if fase != 'marcada' else []) + ([(L - 128, 905, 16, .9)] if fase in ('aberta', 'castigada') else [])
    for k, (cx, cz, a, f) in enumerate(P):
        um = f if k == 0 else 0.   # um pe so: os outros golpes amassam, mas nao carimbam
        falha = sm(.05, 1.15, n1 + .9 * np.exp(-(((X - cx - 14) / 34) ** 2 + ((Z - cz - 62) / 58) ** 2)) + .5 * np.exp(-(((X - cx) / 30) ** 2 + ((Z - cz + 104) / 26) ** 2)) - .15); b = bota(X, Z, cx, cz, a); e['sola'] = np.maximum(e['sola'], b * falha * um); s = np.radians(a); sx, sz = cx + 105 * np.sin(s), cz - 105 * np.cos(s)
        e['afunda'] += f * (1.5 * np.exp(-(((X - sx) / 30) ** 2 + ((Z - sz) / 26) ** 2) ** 1.4) + .7 * np.exp(-(((X - cx) / 46) ** 2 + ((Z - cz - 50) / 70) ** 2) ** 1.5)); e['po'] = np.maximum(e['po'], bota(X, Z, cx, cz, a, 1.02) * sm(-.1, -1.5, n1) * .45 * um)
    om = np.exp(-(((X - (L - 190)) / 105) ** 2 + ((Z - 1400) / 62) ** 2) ** 1.6); e['afunda'] += .8 * om; e['po'] = np.maximum(e['po'], om * sm(-.2, 1.4, ruido(X.shape, (40, 5), 95)) * .55)
    e['risco'] = np.maximum(riscos(X, Z, L - 170, 860, (60, 90), 16 if fase == 'marcada' else 30, 7, (78, 28), (25, 120), .55), riscos(X, Z, L - 190, 1390, (80, 45), 9, 8, (12, 20), (40, 160), .45)); return e
def popular(nome, F, box, tam, fase, dist=None, sem=3):
    X, Z = grade(box, tam); ppm = (tam[1] / (box[1] - box[0]) / 1000, tam[0] / (box[3] - box[2]) / 1000); f = {k: amp(v, box, tam, DOM) for k, v in F.items()}; e = estrago('popular', X, Z, fase); fino = fb(tam, ppm, (.5, .7), sem + 60, 2)
    borda = fb(tam, ppm, (2.4, 4), sem + 61, 4, .7); q = f['las'] + .10 * (borda - .5)
    # onde a mao pega e onde o pe raspa a tinta ja era mais fraca
    quina = np.exp(-np.maximum(800 - X, 0) / 5) * (X < 806); uso = .035 * np.exp(-(((X - 742) / 60) ** 2 + ((Z - 960) / 130) ** 2)) + .05 * np.exp(-Z / 70) + .10 * quina; q = q + uso
    m1 = sm(.727, .734, q); m2 = sm(.772, .781, q); risc = e['risco']; m1 = np.maximum(m1, sm(.55, .7, risc)); m2 = np.maximum(m2 * 1., sm(.86, .95, risc)); borda_l = np.zeros(tam, 'f4'); cr = borda_l
    if dist is not None:
        p, b, _ = lascas(X, Z, (6.5, 13), sem + 70, dist, 6.5, 6.); p2, b2, _ = lascas(X, Z, (3.4, 11), sem + 71, dist, 2.2, 3.4); m1 = np.maximum(m1, p); m2 = np.maximum(m2, p2); m1 = np.maximum(m1, m2)
        cr = sm(.34, .10, b) * sm(26, 9, dist) * (1 - p)
    if fase != 'inteira':   # tinta trinca em volta de onde afundou
        p, b, _ = lascas(X, Z, (9, 15), sem + 80, 12 - 12 * np.clip(e['afunda'], 0, 1), 1.3, 1.6); m1 = np.maximum(m1, p); cr = np.maximum(cr, sm(.30, .08, b) * sm(.45, 1.0, e['afunda']) * (1 - p) * .9)
    tinta = mix(C(.020, .066, .050), C(.040, .112, .086), sm(.3, .7, f['suj'])); tinta = mix(tinta, tinta * .62 + C(.004, .003, .002), sm(.52, .75, f['mancha'] + .22 * np.exp(-Z / 160) + .20 * np.exp(-(((X - 735) / 45) ** 2 + ((Z - 1010) / 90) ** 2))) * .7); tinta = tinta * (1 + .35 * (fino - .5))[..., None]
    massa = mix(C(.40, .335, .23), C(.52, .455, .34), f['suj']) * (1 + .3 * (fino - .5))[..., None]; mad = mix(C(.095, .056, .032), C(.255, .165, .098), sm(.32, .68, f['veio'])); nova = mix(C(.50, .31, .16), C(.77, .58, .36), sm(.25, .75, f['veio'] * .6 + f['esc'] * .4)); perto = np.zeros(tam, 'f4') if dist is None else sm(16, 6, dist); mad = mix(mad, nova, np.maximum(perto, sm(.86, .95, risc)))
    cor = mix(tinta, massa, m1); cor = mix(cor, mad, m2); ju = np.maximum(sm(.9, .3, np.abs(X - 691.5)) * ((np.abs(Z - 980) < 122) | (Z < 200) | (Z > 1980)) * .75, 0); cor = mix(cor, C(.006, .005, .004), np.maximum(cr * .8, ju))
    cor = mix(cor, C(.012, .011, .010), e['sola'] * .80); cor = mix(cor, C(.30, .26, .20), e['po'] * .38)
    trav = ((np.abs(Z - 980) < 120) | (Z < 200) | (Z > 1980)) & (X < 692) & (X > 108); pinc = np.where(trav, f['ph'], f['pv'])
    h = (1 - m1) * .34 + (1 - m2) * .22 + (pinc - .5) * .30 * (1 - m1) + (f['veio'] - .5) * .5 * m2 + (f['esc'] - .5) * .5 * m2 + (fino - .5) * .10 - cr * .16 - ju * .35 - e['afunda'] * 1.0 - risc * .12; h = nd.gaussian_filter(h, .7)
    rug = np.clip(.30 + .16 * sm(.3, .75, f['suj']) + .34 * m1 + .10 * m2 + .22 * e['sola'] + .3 * e['po'] + .12 * (fino - .5), .12, .97); return salva(nome, cor, h, rug, 0, ppm, 1 - .5 * np.maximum(cr, ju))
def verniz(nome, F, box, tam, fase, dist=None, sem=13):
    X, Z = grade(box, tam); ppm = (tam[1] / (box[1] - box[0]) / 1000, tam[0] / (box[3] - box[2]) / 1000); f = {k: amp(v, box, tam, DOM) for k, v in F.items()}; e = estrago('verniz', X, Z, fase); fino = fb(tam, ppm, (.4, 5), sem + 60, 2)
    # folha de madeira: catedral do veio + risca + poro
    on = X / 46 + 2.6 * (f['mancha'] - .5) * 3 + 1.1 * (f['las'] - .5) + ((X - 400) / 260) ** 2 * 1.5 - (Z / 1000 - .9) ** 2 * 1.3 * np.exp(-((X - 400) / 170) ** 2); an = .5 + .5 * np.sin(on * 2 * np.pi + 1.0 * (f['veio'] - .5) * 3); an = an ** 2.2 * .55; fio = fb(tam, ppm, (.8, 120), sem + 64, 3, .7); an = an + .75 * sm(.52, .74, fio); poro = sm(.60, .70, fb(tam, ppm, (.35, 9), sem + 62, 2))
    base = mix(C(.115, .050, .024), C(.205, .102, .050), sm(.25, .8, f['veio'] * .55 + f['esc'] * .45)); cor = mix(base, C(.040, .017, .009), np.clip(an * .62 + poro * .35, 0, 1)); cor *= (1 + .25 * (f['suj'] - .5))[..., None]
    risc = e['risco']; m1 = sm(.45, .7, risc) * .8; m2 = np.zeros(tam, 'f4'); cr = m2; leva = m2
    if dist is not None:
        # o folheado arranca em tira comprida: primeiro clareia o verniz, depois mostra a chapa parda
        p, b, _ = lascas(X, Z, (2.6, 46), sem + 70, dist, 6., 6.); q_, b2, _ = lascas(X, Z, (2.0, 34), sem + 71, dist, 14, 9.); m2 = p; leva = q_ * (1 - p); cr = sm(.16, .05, b) * sm(20, 6, dist) * (1 - p) * .7
    if fase != 'inteira': p, b, _ = lascas(X, Z, (3, 40), sem + 80, 12 - 12 * np.clip(e['afunda'], 0, 1), 1., 1.7); leva = np.maximum(leva, p * .8); cr = np.maximum(cr, sm(.26, .06, b) * sm(.5, 1.1, e['afunda']) * .8)
    clara = cor * 1.3 + C(.17, .115, .065); cor = mix(cor, clara, np.clip(m1 + leva * .75, 0, 1)); hdf = mix(C(.36, .235, .135), C(.54, .385, .24), fb(tam, ppm, (.8, 3), sem + 63, 3)); cor = mix(cor, hdf, m2); cor = mix(cor, C(.010, .005, .003), cr * .75); cor = mix(cor, C(.012, .011, .010), e['sola'] * .72); cor = mix(cor, C(.34, .30, .25), e['po'] * .30)
    h = -(m2 * .55) + leva * .10 * (fino - .3) - poro * .035 * (1 - m2) + (fino - .5) * (.02 + .25 * m2) - cr * .12 - e['afunda'] * .9 - risc * .10; h = nd.gaussian_filter(h, .6)
    rug = np.clip(.23 + .12 * sm(.35, .7, f['suj']) + .10 * poro + .3 * np.maximum(leva, m1) + .60 * m2 + .3 * e['sola'] + .35 * e['po'], .1, .95); return salva(nome, cor, h, rug, 0, ppm, 1 - .5 * cr)
def aco_pintado(nome, F, box, tam, fase, fundo=None, sem=23):
    X, Z = grade(box, tam); ppm = (tam[1] / (box[1] - box[0]) / 1000, tam[0] / (box[3] - box[2]) / 1000); f = {k: amp(v, box, tam, DOM) for k, v in F.items()}; e = estrago('aco', X, Z, fase); casca = fb(tam, ppm, (1.5, 1.5), sem + 60, 3, .6); fino = fb(tam, ppm, (.3, .3), sem + 61, 1)
    cor = mix(C(.043, .047, .053), C(.058, .062, .069), f['suj']) * (1 + .22 * (fino - .5))[..., None]; risc = e['risco']; pr = sm(.42, .52, risc); me = sm(.66, .78, risc); cr = np.zeros(tam, 'f4')
    if fase != 'inteira':   # no fundo do amassado a tinta trinca e solta escama pequena
        a = np.clip(e['afunda'], 0, 1.6); p, b, _ = lascas(X, Z, (4, 4.6), sem + 80, 14 - 10 * a, 1.6, 2.4); p2, _, _ = lascas(X, Z, (2.6, 3), sem + 81, 14 - 10 * a, .2, 2.2); pr = np.maximum(pr, p); me = np.maximum(me, p2 * p); cr = sm(.22, .06, b) * sm(.75, 1.3, a) * (1 - p)
    cor = mix(cor, C(.20, .195, .185) * 1., pr); cor = mix(cor, C(.50, .49, .47), me); cor = mix(cor, C(.004, .004, .004), cr * .7); cor = mix(cor, C(.055, .053, .050), e['sola'] * .60); cor = mix(cor, C(.26, .24, .20), e['po'] * .20)
    cav = np.zeros(tam, 'f4')
    if fundo is not None:   # cava junta sombra e poeira; a beirada do amassado lustra
        d = fundo(X[::8, ::8] / 1000, Z[::8, ::8] / 1000) * 1000; d = d - nd.gaussian_filter(d, (32 * ppm[1] / 8, 32 * ppm[0] / 8)); d = nd.zoom(d, 8, order=1)[:tam[0], :tam[1]].astype('f4'); cav = np.clip(d / 4.5, -1, 1); cor = cor * (1 - .52 * np.clip(cav, 0, 1) + .55 * np.clip(-cav, 0, 1))[..., None]
    h = (casca - .5) * .045 - pr * .07 - me * .03 - risc * .06 - cr * .05; h = nd.gaussian_filter(h, .6); rug = np.clip(.29 + .10 * (f['suj'] - .5) + .20 * pr - .22 * me + .22 * e['sola'] + .3 * e['po'] + .08 * (fino - .5), .15, .95); return salva(nome, cor, h, rug, me, ppm, np.clip(1 - .4 * cr - .6 * np.clip(cav, 0, 1), 0, 1))
def quebrada(nome, claro, escuro, sem, tam=(2048, 1024), topo=.5):
    """miolo aberto: repete a cada 10 x 40 cm, v no rumo da fibra"""
    ppm = (tam[1] / 100, tam[0] / 400); fi = fb(tam, ppm, (.45, 34), sem, 3, .8); fe = fb(tam, ppm, (2.2, 90), sem + 1, 4, .65); an = fb(tam, ppm, (7, 320), sem + 2, 3, .5); fp = fb(tam, ppm, (.25, 7), sem + 3, 2, .8)
    cor = mix(C(*escuro), C(*claro), sm(.22, .72, .45 * fe + .35 * fi + .2 * an)); cor = mix(cor, C(*escuro) * .62, sm(.62, .78, an) * .5 + sm(.60, .78, 1 - fi) * .30); pelo = sm(.66, .78, fi); cor = mix(cor, np.minimum(C(*claro) * 1.22, .9), pelo * .55); cor *= (1 + .3 * (fp - .5))[..., None]
    h = nd.gaussian_filter((fi - .5) * .95 + (fe - .5) * 1.5 + (fp - .5) * .35, (.8, .5)); return salva(nome, cor, h, np.clip(.80 + .15 * (fp - .5), 0, 1), 0, ppm, np.clip(.62 + .9 * (fi - .2), .55, 1))
def metal(nome, claro, escuro, rug, sem, gasto=.5, liso=0., tam=(1024, 1024)):
    """repete a cada 10 cm"""
    ppm = (tam[1] / 100, tam[0] / 100); a = fb(tam, ppm, (12, 14), sem, 6, .65); r = fb(tam, ppm, (.3, 26), sem + 1, 2); r2 = fb(tam, ppm, (20, .3), sem + 2, 2); k = sm(gasto + .10, gasto - .08, a); cor = mix(C(*escuro), C(*claro), k); g = fb(tam, ppm, (2, 2), sem + 3, 4)
    ri = sm(.70, .78, r) * .5 + sm(.72, .8, r2) * .6; h = -(ri * .012) + (g - .5) * .02 + (r - .5) * .012 * liso; return salva(nome, cor * (1 + .15 * (g - .5))[..., None], h, np.clip(rug[0] + (rug[1] - rug[0]) * (1 - k) + .12 * (g - .5) + .10 * ri, .08, .95), 1. if claro[0] > .1 else .0, ppm)
