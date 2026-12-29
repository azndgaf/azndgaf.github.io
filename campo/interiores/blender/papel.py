# Tudo que tem letra: cartaz, caderno, calendário, mostrador, retrato. Desenhado por nós; letras OFL.
import sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
S = sys.argv[1] if len(sys.argv) > 1 else '/tmp/c'; F = lambda n, t: ImageFont.truetype(f'{S}/{n}', t); CB, GO, RB = 'CaveatBrush-Regular.ttf', 'GochiHand-Regular.ttf', 'ReenieBeanie.ttf'; random.seed(4); g = np.random.default_rng(4)
def ru(w, h, c, a): return np.asarray(Image.fromarray((g.random((c, c)) * 255).astype(np.uint8)).resize((w, h), 3)).astype(float) / 255 * a
def letra(im, xy, t, f, cor, ang=0, falha=.16):      # pincel atômico: treme e falha
    w, h = [int(v) + 60 for v in f.getbbox(t)[2:]]; c = Image.new('L', (w, h), 0); ImageDraw.Draw(c).text((30, 20), t, font=f, fill=255); a = np.asarray(c).astype(float) / 255; dx = (ru(w, h, 7, 1) - .5) * 9; dy = (ru(w, h, 9, 1) - .5) * 9; Y, X = np.mgrid[0:h, 0:w]; a = a[np.clip(Y + dy, 0, h - 1).astype(int), np.clip(X + dx, 0, w - 1).astype(int)]; a *= 1 - falha * (ru(w, h, 60, 1) > .55) - .10 * ru(w, h, 5, 1); m = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).rotate(ang, expand=True, resample=3); im.paste(Image.new('RGB', m.size, cor), xy, m)
def papelao(w, h):
    X = np.arange(w)[None]; a = np.ones((h, w, 3)) * [176, 132, 84]; a += (ru(w, h, 6, 26) - 13 + (g.random((h, w)) - .5) * 14 + 5 * np.sin(X * TAU / 15) + (ru(w, h, 90, 16) - 8))[..., None]; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
TAU = 2 * math.pi
for i, (n, p, u, x) in enumerate((('laranja', '5,90', 'kg', 'doce!'), ('limão', '6,50', 'kg', ''), ('tomate', '19,90', 'kg', 'hoje'), ('maçã', '9,90', 'kg', ''), ('manga', '7,90', 'kg', 'no ponto'), ('goiaba', '8,50', 'kg', ''), ('mamão', '6,90', 'kg', ''), ('banana', '12,80', 'dz', 'da roça'))):
    im = papelao(760, 520); f = F(CB, 150); letra(im, (30, 6), n, F(CB, 165), (30, 24, 22), 2); pr, ce = p.split(','); letra(im, (40, 170), pr, F(CB, 330), (170, 22, 18), 1); q = 60 + int(F(CB, 330).getlength(pr)) + 10; letra(im, (q, 190), ',' + ce, F(CB, 210), (170, 22, 18), 1); letra(im, (q + 190, 330), u, F(CB, 130), (30, 24, 22), 0); x and letra(im, (470, 60) if len(x) > 6 else (530, 40), x, F(GO, 66 if len(x) > 6 else 84), (28, 60, 120), 7); im.save(f'{S}/cartaz{i}.png')
im = papelao(760, 520); letra(im, (60, 20), 'FIADO', F(CB, 235), (170, 22, 18), 2); letra(im, (110, 270), 'só amanhã', F(CB, 150), (30, 24, 22), -2); im.save(f'{S}/cartaz8.png')
def folha(w, h, tom=(236, 226, 200)): a = np.ones((h, w, 3)) * tom; a += (ru(w, h, 5, 22) - 11 + (g.random((h, w)) - .5) * 6)[..., None]; return a
def caderno(k, l):
    a = folha(720, 1000); a[70::44, :] = a[70::44, :] * .6 + np.array([120, 150, 190]) * .4; a[:, 92:94] = [200, 110, 110]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for i, (n, v, ok) in enumerate(l):
        y = 40 + i * 44; c = (28, 40, 110) if i % 5 else (24, 22, 26); letra(im, (90, y - 32), n, F(RB, 62), c, random.uniform(-1, 1), .08); letra(im, (500, y - 32), v, F(RB, 62), c, 0, .08)
        if ok: d.line([(110, y + 14 + random.randint(-5, 5)), (380, y + 8), (640, y + 16 + random.randint(-6, 6))], fill=(150, 30, 30), width=4)
    im.save(f'{S}/caderno{k}.png')
caderno(0, [('Dona Cida', '23,50', 1), ('Seu Osmar', '14,00', 1), ('Bar  cx limão', '38,00', 0), ('Téo  banana', '6,90', 1), ('Dona Cida', '11,20', 0), ('Marlene ap 32', '27,80', 1), ('Osmar', '9,00', 0), ('Pensão', '64,40', 0), ('Zito  fiado', '5,00', 0), ('Marlene', '18,30', 1), ('Dona Cida', '7,70', 0), ('Bar  tomate', '35,60', 0), ('Téo', '3,50', 1), ('Seu Osmar', '21,00', 0), ('Rapaz do 41', '12,00', 0), ('Pensão', '58,00', 0)])
caderno(1, [('pagar o gelo', '45,00', 1), ('caixote  12', '60,00', 1), ('entreposto 4h', '', 0), ('laranja 6 cx', '', 0), ('banana 2 cachos', '', 0), ('manga  ver', '', 0), ('', '', 0), ('Dona Cida', '19,90', 0), ('Zito', '8,00', 0), ('lâmpada', '14,50', 1)])
# calendário: serra pintada em cima, dezembro embaixo (letra nossa)
w, h = 700, 1000; a = folha(w, h, (232, 222, 196)); Y, X = np.mgrid[0:470, 0:w]; sky = np.stack([240 - Y * .12, 190 - Y * .02, 130 + Y * .05], -1); a[30:500, 30:670] = sky[:, 30:670]
for i in range(6): b = 180 + i * 48 + 38 * np.sin(X[0] / (90 - i * 7) + i * 2) + 16 * np.sin(X[0] / 31 + i); m = Y > b; m[:, :30] = m[:, 670:] = False; a[30:500][m] = np.array([[150, 120, 120], [120, 110, 100], [90, 108, 82], [66, 96, 58], [48, 80, 42], [34, 62, 30]])[i]
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)); d = ImageDraw.Draw(im); d.ellipse((470, 100, 540, 170), fill=(250, 226, 170)); f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 58); f2 = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 40); d.text((40, 515), 'DEZEMBRO', font=f, fill=(150, 30, 24))
for i in range(31): c = (i + 2) % 7; r = (i + 2) // 7; d.text((56 + c * 88, 610 + r * 74), str(i + 1), font=f2, fill=(150, 30, 24) if c == 0 else (40, 36, 34)); i < 28 and d.line([(52 + c * 88, 655 + r * 74), (100 + c * 88, 612 + r * 74)], fill=(40, 60, 130), width=4)
im.save(S + '/calendario.png')
# mostrador da balança
im = Image.new('RGB', (1000, 1000), (236, 230, 212)); d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 62)
for i in range(151):
    t = math.radians(-225 + i * 270 / 150); r0 = 380 if i % 10 == 0 else 410 if i % 5 == 0 else 428; d.line([(500 + r0 * math.cos(t), 500 + r0 * math.sin(t)), (500 + 455 * math.cos(t), 500 + 455 * math.sin(t))], fill=(24, 22, 22), width=9 if i % 10 == 0 else 4)
    if i % 10 == 0: s = str(i // 10); b = f.getlength(s); d.text((500 + 318 * math.cos(t) - b / 2, 500 + 318 * math.sin(t) - 45), s, font=f, fill=(24, 22, 22))
ff = ImageFont.truetype('/home/claude/azndgaf.github.io/campo/marca/letras/shrikhand-400-normal.ttf', 84); d.text((500 - ff.getlength('Quilate') / 2, 590), 'Quilate', font=ff, fill=(150, 26, 20)); d.text((452, 730), 'kg', font=f, fill=(24, 22, 22)); im.save(S + '/mostrador.png')
# retrato antigo na feira: vultos, sem rosto
a = folha(800, 600, (178, 150, 112)); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.rectangle((0, 400, 800, 600), fill=(120, 96, 68)); [d.rectangle((x, 90, x + 150, 400), fill=c) for x, c in ((20, (150, 124, 90)), (200, (168, 140, 104)), (610, (140, 114, 84)))]
for x, y, k, c in ((250, 210, 1.05, (70, 54, 40)), (400, 190, 1.15, (96, 74, 54)), (540, 260, .8, (60, 46, 36)), (330, 330, .6, (110, 88, 66))): d.ellipse((x - 30 * k, y - 38 * k, x + 30 * k, y + 38 * k), fill=(134, 104, 76)); d.pieslice((x - 33 * k, y - 46 * k, x + 33 * k, y + 20 * k), 180, 360, fill=(46, 34, 26)); d.rounded_rectangle((x - 62 * k, y + 42 * k, x + 62 * k, 610), 40 * k, fill=c)
[d.ellipse((x, y, x + 40, y + 36), fill=(150, 112, 70)) for x in range(40, 760, 36) for y in (500 + (x * 7) % 30, 535)]; im.filter(ImageFilter.GaussianBlur(5)).save(S + '/retrato.png')
# notas espetadas, visor da calculadora, rádio
a = folha(400, 620, (240, 236, 222)); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); [letra(im, (26, 20 + i * 62), t, F(RB, 64), (30, 34, 90), 0, .1) for i, t in enumerate(('Nota 118', '3 cx laranja', '2 cx manga', '1 sc batata', '', 'R$ 412,00', 'até sexta!'))]; im.save(S + '/nota.png')
im = Image.new('RGB', (900, 220), (222, 200, 146)); d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 46)
for k, l in enumerate((('AM', '54', '60', '70', '80', '100', '120', '160'), ('FM', '88', '92', '96', '100', '104', '106', '108'))): [d.text((20 + i * 112, 28 + k * 104), t, font=f, fill=(60, 30, 20)) for i, t in enumerate(l)]
[d.line([(120 + i * 16, 100), (120 + i * 16, 118 if i % 4 else 126)], fill=(60, 30, 20), width=3) for i in range(48)]; d.line([(516, 8), (516, 212)], fill=(200, 30, 20), width=7); im.save(S + '/radio.png')
