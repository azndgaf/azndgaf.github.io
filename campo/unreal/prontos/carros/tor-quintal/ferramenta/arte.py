# Tudo o que e impresso no carro: mostradores, radio, simbolos, papeis da dona. Desenho nosso, letras OFL.
import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G = '/usr/share/fonts/truetype/google-fonts/ofl/'; FT = dict(med=G + 'firasans/FiraSans-Medium.ttf', semi=G + 'firasans/FiraSans-SemiBold.ttf', mono='/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', monob='/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf', mao='/tmp/fontes/ReenieBeanie.ttf', gochi='/tmp/fontes/GochiHand-Regular.ttf', pincel='/tmp/fontes/CaveatBrush-Regular.ttf', anton=G + 'anton/Anton-Regular.ttf')
O = '/tmp/tq/arte'; os.makedirs(O, exist_ok=True); D = {}
def f(n, s): return ImageFont.truetype(FT[n], int(s))
def nova(w, h, c=(0, 0, 0, 0)): i = Image.new('RGBA', (int(w), int(h)), c); return i, ImageDraw.Draw(i)
def txt(d, x, y, s, fo, c=(235, 235, 230, 255), a='mm'): d.text((x, y), s, font=fo, fill=c, anchor=a)
def guarda(n, i): D[n] = np.asarray(i.convert('RGBA'), 'f4') / 255; i.save(f'{O}/{n}.png')
BR = (232, 230, 222, 255); VM = (225, 52, 28, 255); LAR = (240, 120, 30, 255)
def simb(d, nome, x, y, s, c=BR, w=None):
    w = int(w or s * .11); P = lambda *q: [(x + a * s, y + b * s) for a, b in q]
    if nome == 'farol': d.arc([x - s * .1, y - s * .55, x + s * .9, y + s * .55], -90, 90, c, w); d.line(P((.4, -.55), (.05, -.55), (.05, .55), (.4, .55)), c, w); [d.line(P((-.95, k), (-.15, k - .12)), c, w) for k in (-.4, 0, .4)]
    if nome == 'nevoa': d.arc([x - s * .1, y - s * .55, x + s * .9, y + s * .55], -90, 90, c, w); d.line(P((.4, -.55), (.05, -.55), (.05, .55), (.4, .55)), c, w); [d.line(P((-.95, k + .14), (-.15, k - .12)), c, w) for k in (-.4, 0, .4)]
    if nome == 'gasolina': d.rectangle([x - s * .55, y - s * .6, x + s * .15, y + s * .7], outline=c, width=w); d.rectangle([x - s * .35, y - s * .42, x - s * .05, y - s * .1], fill=c); d.line(P((.15, .1), (.4, .1), (.4, .5), (.62, .5), (.62, -.3), (.35, -.6)), c, w)
    if nome == 'temp': d.line(P((0, -.75), (0, .3)), c, w); d.ellipse([x - s * .2, y + s * .15, x + s * .2, y + s * .55], fill=c); [d.line(P((0, k), (.3, k)), c, w) for k in (-.6, -.35, -.1)]; d.line(P((-.7, .6), (-.45, .45), (-.3, .62)), c, w); d.line(P((.3, .62), (.45, .45), (.7, .6)), c, w)
    if nome == 'oleo': d.polygon(P((-.7, -.15), (.2, -.15), (.8, -.45), (.4, .4), (-.6, .4)), outline=c, width=w); d.line(P((-.3, -.15), (-.3, -.4), (0, -.4)), c, w); d.ellipse([x + s * .75, y - s * .1, x + s * .95, y + s * .2], fill=c)
    if nome == 'bateria': d.rectangle([x - s * .7, y - s * .35, x + s * .7, y + s * .5], outline=c, width=w); d.line(P((-.45, -.5), (-.2, -.5)), c, w); d.line(P((.2, -.5), (.45, -.5)), c, w); d.line(P((-.5, .05), (-.15, .05)), c, w); d.line(P((.15, .05), (.5, .05)), c, w); d.line(P((.325, -.12), (.325, .22)), c, w)
    if nome == 'freio': d.ellipse([x - s * .5, y - s * .5, x + s * .5, y + s * .5], outline=c, width=w); d.line(P((0, -.28), (0, .08)), c, int(w * 1.3)); d.ellipse([x - s * .07, y + s * .2, x + s * .07, y + s * .34], fill=c); d.arc([x - s * .8, y - s * .8, x + s * .8, y + s * .8], 140, 220, c, w); d.arc([x - s * .8, y - s * .8, x + s * .8, y + s * .8], -40, 40, c, w)
    if nome == 'motor': d.polygon(P((-.6, -.2), (-.3, -.2), (-.3, -.42), (.3, -.42), (.3, -.2), (.55, -.2), (.55, .4), (-.2, .4), (-.4, .2), (-.6, .2)), outline=c, width=w); d.line(P((-.8, -.25), (-.8, .25)), c, w); d.line(P((-.2, -.6), (.2, -.6)), c, w)
    if nome == 'cinto': d.ellipse([x - s * .17, y - s * .75, x + s * .17, y - s * .4], fill=c); d.line(P((-.35, .6), (-.35, -.1), (.35, -.1), (.35, .6)), c, w); d.line(P((-.35, -.1), (.35, .55)), c, w)
    if nome == 'vent': [d.pieslice([x + s * .42 * math.cos(a) - s * .38, y + s * .42 * math.sin(a) - s * .38, x + s * .42 * math.cos(a) + s * .38, y + s * .42 * math.sin(a) + s * .38], math.degrees(a) - 100, math.degrees(a) + 80, fill=c) for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6)]
    if nome == 'vidro': d.arc([x - s * .9, y - s * .55, x + s * .9, y + s * 1.2], 205, 335, c, w); d.arc([x - s * .55, y + s * .1, x + s * .55, y + s * .9], 215, 325, c, w); d.line(P((-.8, -.02), (-.45, .3)), c, w); d.line(P((.8, -.02), (.45, .3)), c, w); [d.line(P((k, .55), (k + .06, .2), (k - .06, -.1), (k, -.4)), c, max(2, w - 2)) for k in (-.25, 0, .25)]
    if nome == 'pessoa': d.ellipse([x - s * .12, y - s * .7, x + s * .2, y - s * .38], fill=c); d.line(P((.05, -.35), (.0, .2), (.45, .25), (.5, .7)), c, int(w * 1.6)); d.line(P((-.85, -.1), (-.3, -.1)), c, w); d.polygon(P((-.32, -.25), (-.08, -.1), (-.32, .05)), fill=c)
    if nome == 'pes': d.ellipse([x - s * .12, y - s * .7, x + s * .2, y - s * .38], fill=c); d.line(P((.05, -.35), (.0, .2), (.45, .25), (.5, .7)), c, int(w * 1.6)); d.line(P((-.6, .1), (-.35, .5)), c, w); d.polygon(P((-.5, .55), (-.18, .75), (-.22, .38)), fill=c)
    if nome == 'gira': d.arc([x - s * .6, y - s * .5, x + s * .6, y + s * .5], -60, 210, c, w); d.polygon(P((-.75, .15), (-.35, .15), (-.55, .5)), fill=c)
def dial(d, cx, cy, R, n, de, ate, a0, a1, rot, cada, fo, menores=1, c=BR, verm=None):
    for i in range(n * (menores + 1) + 1):
        t = i / (n * (menores + 1)); a = math.radians(a0 + (a1 - a0) * t); g = i % (menores + 1) == 0; r1 = R * (.82 if g else .88); col = VM if verm and t >= verm else c
        d.line([(cx + math.cos(a) * r1, cy - math.sin(a) * r1), (cx + math.cos(a) * R * .96, cy - math.sin(a) * R * .96)], col, int(R * (.030 if g else .014)))
        if g and (i // (menores + 1)) % cada == 0 and rot: txt(d, cx + math.cos(a) * R * .66, cy - math.sin(a) * R * .66, rot[i // (menores + 1)], fo, c)
def quadro_():
    k = 10; W, H = 300 * k, 124 * k; i, d = nova(W, H, (9, 10, 12, 255)); cx, cy = W / 2, H / 2 + 2 * k
    for (x, R) in ((cx, 47 * k), (cx - 93 * k, 31 * k), (cx + 93 * k, 31 * k)): d.ellipse([x - R, cy - R, x + R, cy + R], fill=(16, 18, 21, 255)); d.ellipse([x - R * .50, cy - R * .50, x + R * .50, cy + R * .50], fill=(12, 13, 15, 255), outline=(40, 43, 47, 255), width=k // 2)
    dial(d, cx, cy, 46 * k, 9, 0, 180, 225, -45, [str(20 * j) for j in range(10)], 1, f('med', 6.4 * k), 3); txt(d, cx, cy - 15 * k, 'km/h', f('med', 3.6 * k), (170, 172, 172, 255))
    d.rounded_rectangle([cx - 16 * k, cy + 12 * k, cx + 16 * k, cy + 24 * k], 2 * k, fill=(150, 158, 132, 255), outline=(30, 32, 30, 255), width=5); txt(d, cx, cy + 16.2 * k, '148237', f('monob', 7 * k), (24, 28, 22, 255)); txt(d, cx - 6 * k, cy + 21.6 * k, '5:48', f('monob', 3.6 * k), (24, 28, 22, 255)); txt(d, cx + 8 * k, cy + 21.6 * k, '312.4', f('monob', 3.6 * k), (24, 28, 22, 255))
    x = cx - 93 * k; dial(d, x, cy, 30 * k, 4, 0, 1, 210, -30, ['0', '', '1/2', '', '1'], 1, f('med', 5 * k), 1); simb(d, 'gasolina', x, cy + 17 * k, 4.2 * k); d.line([(x + math.cos(math.radians(a)) * 28 * k, cy - math.sin(math.radians(a)) * 28 * k) for a in range(210, 183, -2)], VM, 9)
    x = cx + 93 * k; dial(d, x, cy, 30 * k, 4, 0, 1, 210, -30, ['C', '', '', '', 'H'], 1, f('med', 5 * k), 1); simb(d, 'temp', x, cy + 17 * k, 4.6 * k); d.line([(x + math.cos(math.radians(a)) * 28 * k, cy - math.sin(math.radians(a)) * 28 * k) for a in range(-3, -31, -2)], VM, 9)
    for j, (s, c) in enumerate((('oleo', (120, 26, 16, 255)), ('bateria', (120, 26, 16, 255)), ('freio', (235, 52, 24, 255)), ('motor', (245, 150, 20, 255)), ('cinto', (120, 26, 16, 255)), ('nevoa', (40, 90, 40, 255)))): simb(d, s, cx + (-70 + 28 * j) * k + (0 if j < 3 else 0), cy + 48 * k, 3.3 * k, c)
    [txt(d, cx + s * 56 * k, cy - 38 * k, t, f('semi', 8 * k), (30, 70, 34, 255)) for s, t in ((-1, '«'), (1, '»'))]; txt(d, cx + 93 * k, cy - 43 * k, 'TOR', f('semi', 4 * k), (150, 152, 150, 255)); guarda('quadro', i)
def radio_():
    k = 20; W, H = 182 * k, 52 * k; i, d = nova(W, H); X = lambda x: (x + 91) * k; Y = lambda y: (26 - y) * k; c = (214, 226, 216, 255)
    txt(d, X(-70.5), Y(20.4), 'ZABUMBA', f('semi', 4.7 * k), c); txt(d, X(-70.5), Y(-22.6), 'VOLUME', f('med', 2.3 * k), c); d.line([(X(-81), Y(16.9)), (X(-60), Y(16.9))], c, 5); [txt(d, X(-70.5 + s * 17.6), Y(-14.5), t, f('med', 2.1 * k), c) for s, t in ((-.62, 'GRAVE'), (.62, ' AGUDO'))] if False else None
    for j in range(6): txt(d, X(-39 + 15.6 * j), Y(-19.2), str(j + 1), f('semi', 4.3 * k), c)
    x, y = X(70.5), Y(16.9); d.polygon([(x - 1.9 * k, y + .3 * k), (x + 1.9 * k, y + .3 * k), (x, y - 1.7 * k)], fill=c); d.rectangle([x - 1.9 * k, y + 1.0 * k, x + 1.9 * k, y + 1.7 * k], fill=c)
    for s in (-1, 1):
        for q in (0, 1.9): x, y = X(70.5 + s * (9.2 + q)), Y(4.5); d.polygon([(x, y - 1.35 * k), (x, y + 1.35 * k), (x + s * 1.9 * k, y)], fill=c)
    txt(d, X(70.5), Y(4.5), 'BUSCA', f('semi', 2.6 * k), c); txt(d, X(70.5), Y(-7.9), 'LADO A/B', f('semi', 2.7 * k), c); txt(d, X(62.2), Y(-19.2), 'AM/FM', f('semi', 2.6 * k), c); txt(d, X(78.8), Y(-19.2), 'MUDO', f('semi', 2.6 * k), c); guarda('radio', i)
    k = 34; W, H = 80 * k, int(7.6 * k); i, d = nova(W, H, (232, 224, 200, 255)); d.rectangle([0, 0, W, int(.75 * k)], fill=(176, 62, 44, 255)); d.line([(2 * k, 6.5 * k), (78 * k, 6.5 * k)], (150, 160, 170, 255), 4); txt(d, 3.2 * k, 3.8 * k, 'A', f('semi', 4.4 * k), (176, 62, 44, 255)); txt(d, 43 * k, 3.75 * k, 'pra Dirce  -  baile de 94', f('gochi', 6.2 * k), (30, 42, 110, 255)); guarda('fita_marido', i)
def clima():
    k = 14; W, H = 194 * k, 64 * k; i, d = nova(W, H); c = (225, 226, 222, 255)
    for x in (-64, 0, 64):
        cx, cy = (97 + x) * k, 32 * k
        for j in range(11):
            a = math.radians(220 - 26 * j); r = 25.2 * k
            if x == -64: t = j / 10; col = (int(60 + 180 * t), int(120 - 50 * t), int(230 - 190 * t), 255); d.line([(cx + math.cos(a) * r, cy - math.sin(a) * r), (cx + math.cos(a) * r * 1.07, cy - math.sin(a) * r * 1.07)], col, 26)
        if x == 0: [txt(d, cx + math.cos(math.radians(a)) * 26 * k, cy - math.sin(math.radians(a)) * 26 * k, s, f('semi', 4.4 * k), c) for a, s in ((215, '0'), (162, '1'), (109, '2'), (56, '3'), (3, '4'))]
        if x == 64: [simb(d, s, cx + math.cos(math.radians(a)) * 26.5 * k, cy - math.sin(math.radians(a)) * 26 * k, 4.6 * k, c) for a, s in ((205, 'pessoa'), (150, 'pes'), (90, 'pes'), (30, 'vidro'))]
    simb(d, 'vent', 97 * k, 57.5 * k, 3.2 * k, c); guarda('clima', i)
    i, d = nova(300, 300); simb(d, 'gira', 150, 150, 170, BR, 22); guarda('gira', i); i, d = nova(300, 300); txt(d, 150, 150, 'A/C', f('semi', 120)); guarda('ac', i)
    i, d = nova(400, 320); d.polygon([(200, 30), (360, 290), (40, 290)], outline=(250, 235, 230, 255), width=22); d.polygon([(200, 115), (288, 256), (112, 256)], outline=(250, 235, 230, 255), width=16); guarda('alerta', i)
    i, d = nova(400, 400); c = BR; L = [(110, 90), (110, 310), (200, 90), (200, 310), (290, 90), (290, 310)]; [d.line([L[j], L[j + 1]], c, 12) for j in (0, 2, 4)]; d.line([(110, 200), (290, 200)], c, 12); [txt(d, x, y + (-34 if y < 200 else 36), s, f('semi', 62), c) for (x, y), s in zip(L, '12345 ')]; txt(d, 290, 346, 'R', f('semi', 62), c); [txt(d, 290, 56, '5', f('semi', 62), c)]; d.rectangle([250, 20, 330, 88], fill=(0, 0, 0, 0)); txt(d, 290, 56, '5', f('semi', 62), c); guarda('marchas', i)
    i, d = nova(600, 600); simb(d, 'farol', 300, 90, 60, BR); simb(d, 'farol', 480, 200, 38, BR); txt(d, 120, 200, '0', f('semi', 70)); guarda('luz', i)
    i, d = nova(1100, 260); txt(d, 550, 130, 'Quintal', ImageFont.truetype(G + 'firasans/FiraSans-MediumItalic.ttf', 210), (205, 205, 200, 255)); guarda('quintal', i)
def papeis():
    r = np.random.default_rng(4)
    # desenho do neto, giz de cera
    W, H = 1500, 1100; b, d = nova(W, H, (243, 240, 230, 255)); 
    def giz(P, c, w):
        n = max(2, int(math.dist(P[0], P[-1]) / 3)) if len(P) == 2 else None; P = [(P[0][0] + (P[1][0] - P[0][0]) * t, P[0][1] + (P[1][1] - P[0][1]) * t) for t in np.linspace(0, 1, n)] if n else P
        for x, y in P: 
            for _ in range(int(w * 1.1)): a, q = r.normal(0, w * .33, 2); d.point((x + a, y + q), c); d.point((x + a + 1, y + q), c)
    def poli(P, c, w): [giz([P[i], P[(i + 1) % len(P)]], c, w) for i in range(len(P))]
    for y in np.arange(850, 1080, 13): giz([(20, y + r.normal(0, 8)), (1480, y + r.normal(0, 14))], (70, 150, 60, 255), 13)
    poli([(300, 480), (820, 470), (830, 860), (290, 870)], (190, 60, 50, 255), 16); poli([(250, 490), (560, 290), (880, 470)], (120, 60, 30, 255), 18); poli([(500, 650), (620, 645), (625, 862), (498, 864)], (60, 70, 160, 255), 14); poli([(350, 560), (450, 556), (452, 640), (348, 644)], (60, 70, 160, 255), 10); [giz([(260 + k * 26, 500 - min(k, 22 - k) * 17), (300 + k * 26, 480)], (190, 100, 40, 255), 12) for k in range(20)]
    a = np.linspace(0, 6.3, 150); giz([(1080 + 88 * math.cos(t), 850 + 88 * math.sin(t)) for t in a], (20, 20, 24, 255), 14); poli([(1050, 820), (1105, 818), (1120, 868), (1078, 895), (1036, 865)], (20, 20, 24, 255), 12)
    giz([(1260 + 95 * math.cos(t), 200 + 95 * math.sin(t)) for t in a], (240, 180, 20, 255), 26); [giz([(1260 + 120 * math.cos(t), 200 + 120 * math.sin(t)), (1260 + 185 * math.cos(t), 200 + 185 * math.sin(t))], (240, 180, 20, 255), 15) for t in np.linspace(0, 5.7, 10)]
    giz([(1290, 600 + 0), (1290, 780)], (60, 60, 160, 255), 14); giz([(1290 + 38 * math.cos(t), 560 + 38 * math.sin(t)) for t in a], (120, 70, 40, 255), 12); giz([(1290, 640), (1220, 700)], (60, 60, 160, 255), 12); giz([(1290, 640), (1360, 690)], (60, 60, 160, 255), 12); giz([(1290, 780), (1240, 880)], (60, 60, 160, 255), 13); giz([(1290, 780), (1340, 880)], (60, 60, 160, 255), 13)
    txt(d, 640, 160, 'PRA VÓ DIRCE', f('gochi', 140), (200, 40, 120, 255)); txt(d, 1330, 1020, 'CAIO', f('gochi', 100), (30, 40, 120, 255)); guarda('desenho', b)
    # bilhete
    b, d = nova(760, 760, (250, 226, 92, 255)); [txt(d, 380, y, s, f('mao', q), (30, 45, 130, 255)) for y, s, q in ((150, 'Ana Paula', 190), (300, 'vestido', 180), (440, 'sábado 18h', 180), (600, 'bainha 4 cm!!', 150))]; d.line([(200, 505), (570, 492)], (30, 45, 130, 255), 7); guarda('bilhete', b)
    # nota do armarinho
    b, d = nova(800, 1900, (240, 237, 228, 255)); y = 70
    for s, fo, al in (('ARMARINHO PONTO FIRME', f('monob', 52), 'mm'), ('Rua Augusta, fundos', f('mono', 38), 'mm'), ('São Paulo, SP', f('mono', 38), 'mm'), ('-' * 32, f('mono', 38), 'mm'), ('CUPOM  29/12  09:12', f('mono', 40), 'mm'), ('-' * 32, f('mono', 38), 'mm')): txt(d, 400, y, s, fo, (60, 58, 72, 255)); y += 62
    for a_, p in (('LINHA VERDE 120  2 un', '9,80'), ('ZIPER INVIS 60CM 1', '6,50'), ('ENTRETELA 1 M', '12,00'), ('ALFINETE CX 1', '7,90'), ('BOTAO PEROLA 12', '18,00'), ('FITA CETIM 3 M', '8,40'), ('ELASTICO 2 M', '5,20')): txt(d, 40, y, a_, f('mono', 40), (60, 58, 72, 255), 'lm'); y += 50; txt(d, 760, y, p, f('mono', 40), (60, 58, 72, 255), 'rm'); y += 66
    txt(d, 400, y, '-' * 32, f('mono', 38), (60, 58, 72, 255)); y += 80; txt(d, 40, y, 'TOTAL', f('monob', 70), (60, 58, 72, 255), 'lm'); txt(d, 760, y, '67,80', f('monob', 70), (60, 58, 72, 255), 'rm'); y += 90; txt(d, 40, y, 'DINHEIRO 70,00  TROCO 2,20', f('mono', 40), (60, 58, 72, 255), 'lm'); y += 110; txt(d, 400, y, 'VOLTE SEMPRE, DIRCE!', f('monob', 48), (60, 58, 72, 255)); y += 80; txt(d, 400, y, 'sem valor fiscal', f('mono', 36), (60, 58, 72, 255)); guarda('nota', b)
    # fita metrica, 60 cm de repeticao
    b, d = nova(6000, 190, (246, 205, 40, 255))
    for c in range(60): x = c * 100; d.line([(x, 0), (x, 95)], (20, 20, 20, 255), 5); d.line([(x + 50, 0), (x + 50, 66)], (20, 20, 20, 255), 4); [d.line([(x + 10 * m, 0), (x + 10 * m, 40)], (20, 20, 20, 255), 3) for m in range(1, 10) if m != 5]; txt(d, x + (100 if c else 100), 138, str(c + 1), f('semi', 74), (190, 30, 20, 255) if (c + 1) % 10 == 0 else (20, 20, 20, 255))
    guarda('fita', b)
def atelie():
    i, d = nova(1100, 500); txt(d, 550, 170, 'Ateliê da Dirce', f('pincel', 170), (90, 30, 60, 255)); txt(d, 550, 330, 'costura e conserto', f('med', 80), (90, 30, 60, 255)); d.line([(180, 420), (920, 420)], (90, 30, 60, 255), 8); guarda('atelie', i)
def fora():
    k = 1; W, H = 8192, 404; i, d = nova(W, H); fo = ImageFont.truetype(FT['anton'], 250); fm = ImageFont.truetype(FT['anton'], 110)
    for c, (s, f_) in enumerate((('PIRAPORA', fo), ('175/70 R13  82T', fm), ('PIRAPORA', fo), ('TUBELESS  RADIAL', fm))): txt(d, W * (c + .5) / 4, H * .5, s, f_, (255, 255, 255, 255))
    for c in range(4): x = W * c / 4 + 60; [d.polygon([(x + s * 60, 120), (x + 26 + s * 60, 120), (x + 6 + s * 60, 290), (x - 20 + s * 60, 290)], fill=(255, 255, 255, 255)) for s in range(2)]
    guarda('pneu', i.filter(ImageFilter.GaussianBlur(2)))
    i, d = nova(1900, 700); f_ = f('mao', 460); txt(d, 760, 300, 'me lava', f_, (255,) * 4); [txt(d, 760 + a, 300 + b, 'me lava', f_, (255,) * 4) for a in (-9, 0, 9) for b in (-9, 0, 9)]; d.ellipse([1420, 200, 1700, 480], outline=(255,) * 4, width=30); d.polygon([(1560, 275), (1628, 325), (1602, 405), (1518, 405), (1492, 325)], outline=(255,) * 4, width=26); d.arc([700, 440, 1300, 660], 20, 150, (255,) * 4, 28); guarda('me_lava', i.filter(ImageFilter.GaussianBlur(5)))
def cofre():
    i, d = nova(1500, 550); f_ = ImageFont.truetype(G + 'firasans/FiraSans-SemiBoldItalic.ttf', 330); txt(d, 640, 200, 'TOR', f_, BR); txt(d, 1180, 235, '1.0', ImageFont.truetype(G + 'firasans/FiraSans-SemiBoldItalic.ttf', 210), BR); txt(d, 750, 450, 'FLEX  8V', f('semi', 130), BR); guarda('motor', i)
    i, d = nova(300, 300); simb(d, 'oleo', 150, 150, 110, (250, 210, 60, 255)); guarda('oleo', i); i, d = nova(1100, 600); txt(d, 550, 230, 'DOPPELGÄNGER', f('semi', 150), BR); txt(d, 550, 400, 'troque a cada 10.000 km', f('med', 78), BR); guarda('filtro', i)
    i, d = nova(1500, 1000, (222, 196, 40, 255)); d.rectangle([0, 0, 1500, 330], fill=(24, 40, 96, 255)); txt(d, 750, 165, 'FAGULHA', f('anton', 250), (250, 250, 245, 255)); txt(d, 750, 480, '45 Ah  12 V', f('anton', 190), (24, 40, 96, 255)); txt(d, 750, 680, 'corrosivo: não abra', f('semi', 96), (180, 20, 20, 255)); txt(d, 750, 840, '18 meses de garantia', f('med', 84), (24, 40, 96, 255)); guarda('bateria', i)
    i, d = nova(1300, 750); [d.rounded_rectangle([60 + 300 * a, 60 + 160 * b, 330 + 300 * a, 190 + 160 * b], 16, outline=(210, 210, 200, 255), width=6) for a in range(4) for b in range(4)]; [txt(d, 195 + 300 * a, 125 + 160 * b, s, f('med', 54), (210, 210, 200, 255)) for (a, b), s in zip([(a, b) for b in range(4) for a in range(4)], ['FAROL 10', 'FAROL 10', 'SETA 15', 'BUZINA 15', 'VENT 30', 'VIDRO 20', 'RÁDIO 15', 'TOMADA 15', 'LIMP 20', 'RÉ 10', 'FREIO 10', 'PAINEL 5', 'BOMBA 15', 'INJ 10', 'A/C 25', 'RES 15'])]; guarda('fusivel', i)
    i, d = nova(1600, 480); txt(d, 800, 190, 'Rouxinol', ImageFont.truetype(G + 'firasans/FiraSans-MediumItalic.ttf', 280), (214, 178, 90, 255)); txt(d, 800, 390, 'ZIGUE-ZAGUE  7', f('semi', 90), (214, 178, 90, 255)); guarda('maquina', i)
    i, d = nova(1400, 700); txt(d, 700, 260, 'RETALHO', f('pincel', 300), (30, 30, 40, 255)); txt(d, 700, 520, 'bom p/ boneca', f('mao', 260), (30, 30, 40, 255)); guarda('retalhos', i)
def manual():
    i, d = nova(2060, 1460); f_ = ImageFont.truetype(G + 'firasans/FiraSans-MediumItalic.ttf', 330); txt(d, 1030, 520, 'Quintal', f_, BR); txt(d, 1030, 800, 'MANUAL DO PROPRIETÁRIO', f('semi', 112), BR); txt(d, 1030, 1240, 'Doppelgänger do Brasil  ·  1.0 Flex', f('med', 78), (170, 180, 200, 255))
    for s in (-1, 1): x = 1030 + s * 60; d.polygon([(x + 40, 130), (x + 90, 130), (x + 10, 310), (x - 40, 310)], fill=BR)
    guarda('manual', i)
def vida():
    i = Image.open('/tmp/tq/polvilho.png').convert('RGBA'); D['polvilho'] = np.asarray(i, 'f4') / 255
    i, d = nova(700, 1100, (238, 236, 228, 255)); y = 80
    for s, q in (('POSTO PETROGAMA', 62), ('Rua Augusta', 44), ('-' * 22, 44), ('ETANOL COMUM', 50), ('10,02 L x 3,99', 46), ('TOTAL  40,00', 66), ('-' * 22, 44), ('29/12  07:41', 46), ('BOMBA 3', 46), ('sem valor fiscal', 36)): txt(d, 350, y, s, f('mono', q), (70, 66, 84, 255)); y += 96
    guarda('posto', i)
for g in (vida, manual, cofre, fora, atelie, quadro_, radio_, clima, papeis): g()
