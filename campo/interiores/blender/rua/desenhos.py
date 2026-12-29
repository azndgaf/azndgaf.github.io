# Letreiro com o tubo falhando, cavalete, placa e papéis. python3 desenhos.py
from pinta import *; from PIL import ImageFilter
MA = UN + '../marca/letras/'; g = np.random.default_rng(2)
def F(n, t): return ImageFont.truetype(MA + n + '.ttf' if '/' not in n else n, int(t))
LOB, BOW = 'lobster-400-normal', 'bowlby-one-sc-400-normal'
def melancia(d, cx, cy, R, a):
    p = lambda r, k0=0, k1=np.pi: [(cx + r * np.cos(t + a), cy + r * np.sin(t + a)) for t in np.linspace(k0, k1, 60)]; d.polygon(p(R), fill=(24, 96, 44)); d.polygon(p(R * .92), fill=(222, 226, 180)); d.polygon(p(R * .84), fill=(200, 34, 34))
    for r, k in ((.62, 5), (.38, 3)):
        for t in np.linspace(.35, np.pi - .35, k): x, y = cx + R * r * np.cos(t + a), cy + R * r * np.sin(t + a); d.ellipse((x - 9, y - 15, x + 9, y + 15), fill=(28, 14, 10))
W, H = 2048, 432; im = Image.new('RGB', (W, H), (236, 190, 40)); d = ImageDraw.Draw(im); d.rectangle((0, H - 40, W, H - 24), fill=(28, 104, 50)); melancia(d, 290, 130, 185, .22)
d.text((760, 108), 'QUITANDA', font=F(BOW, 128), fill=(190, 26, 26), anchor='lm'); d.text((930, 268), 'do Nélson', font=F(LOB, 215), fill=(240, 236, 214), anchor='lm', stroke_width=9, stroke_fill=(240, 236, 214)); d.text((930, 268), 'do Nélson', font=F(LOB, 215), fill=(190, 26, 26), anchor='lm'); d.text((1890, 118), 'desde 1987', font=F(LOB, 58), fill=(28, 104, 50), anchor='rm')
T = Tela(W, H, 3.5, .74); a = s2l(np.asarray(im).astype(f4) / 255); r = T.ru; v2, v3 = r(.5, 2, 5), r(.08, 3, 5); esc = r(.08, 4, 5, .6, .4, 5.)
suj = np.clip(ss(.55, .0, .74 - T.Y) * .10 + ss(.10, .0, .74 - T.Y - .03 * v3) * .75 + ss(.05, 0, np.minimum(T.X, 3.5 - T.X)) * .4 + ss(.45, .9, esc) * .18, 0, 1); a = a * (.92 + .16 * v2[..., None]); a = mx(a, a.mean(-1, keepdims=True) * .3 + a * .8, .25 * v2)
bic = np.zeros((H, W), f4); bi = Image.new('L', (W, H)); bd = ImageDraw.Draw(bi)      # mosca e mariposa mortas no fundo da caixa
for k in range(75):
    x, y, s_ = g.uniform(20, W - 20), H - 30 - abs(g.normal()) * 26, g.uniform(2.2, 4.5); an = g.uniform(0, 3.1); dx, dy = np.cos(an) * s_ * 1.7, np.sin(an) * s_ * 1.7; bd.line((x - dx, y - dy, x + dx, y + dy), fill=235, width=int(s_)); [bd.line((x, y, x + g.normal() * s_ * 2.4, y + g.normal() * s_ * 2.4), fill=150, width=1) for _ in range(5)]
for x, y in ((505, 372), (1490, 385), (1700, 60)): bd.polygon([(x, y), (x - 26, y - 14), (x - 20, y + 12)], fill=210); bd.polygon([(x, y), (x + 25, y - 17), (x + 22, y + 9)], fill=200)
bic = np.asarray(bi.filter(ImageFilter.GaussianBlur(1.6))).astype(f4) / 255
def tubo(x0, x1, z, f, pontas=0): e = np.maximum(np.maximum(x0 - T.X, T.X - x1), 0); dd = np.sqrt((T.Y - z) ** 2 + e ** 2); L = f * (.030 / (dd ** 2 + .030)) ** 1.0; return L * (1 - pontas * ss(.25, .0, np.abs(T.X - (x0 + x1) / 2) / (x1 - x0)) * .0)
Lz = .09 + tubo(.10, 1.20, .20, .62) + tubo(1.28, 2.32, .20, .06) + tubo(2.40, 3.42, .20, .60) + tubo(.10, 1.20, .55, .62) + tubo(1.28, 2.32, .55, .64) + tubo(2.40, 3.42, .55, .22); fr = lin('e8fff2'); emi = a * Lz[..., None] * fr * (1 - .82 * suj[..., None]) * (1 - .88 * bic[..., None]); cor = mx(a * .75, lin('3a3022'), suj * .8) * (1 - .5 * bic[..., None])
salva(l2s(emi), 'T_rua_letreiro_brilho.jpg', None, 93); salva(l2s(cor), 'T_rua_letreiro_cor.jpg', None, 93); H_ = (r(.5, 9, 3) - .5) * .004; salva(np.stack([np.ones_like(suj), .16 + .4 * suj, 0 * suj], -1), 'T_rua_letreiro_orm.jpg', (1024, 216))
# cavalete
W, H = 700, 1000; im = Image.new('RGB', (W, H), (26, 30, 28)); d = ImageDraw.Draw(im); CV = 'caveat-brush'; CV = UN + '../letreiros/letras/caveat-brush.ttf'
for t, y, s_, c in (('HOJE TEM', 95, 125, (240, 238, 225)), ('ABACATE', 250, 185, (150, 214, 90)), ('8,90', 440, 270, (250, 214, 70)), ('o quilo', 590, 110, (240, 238, 225)), ('COCO GELADO', 745, 120, (120, 205, 235)), ('fiado só amanhã', 900, 92, (245, 150, 150))): d.text((W / 2, y), t, font=ImageFont.truetype(CV, s_), fill=c, anchor='mm')
T = Tela(W, H, .5, .7); a = np.asarray(im).astype(f4) / 255; po = T.ru(.2, 1, 5); r2 = T.ru(.006, 2, 2); a = a * (1 - .45 * ss(.45, .75, r2)[..., None]) + (po[..., None] - .3) * .06; es = ss(.55, .75, T.ru(.05, 3, 4, .6, .35, 6.)); a = a * (1 - .45 * es[..., None]) + cv2.GaussianBlur(a, (0, 0), 1, sigmaY=22) * .4 * es[..., None]; salva(a, 'cavalete.jpg')
# placa de estacionar, número, etiqueta do relógio, panfleto
im = Image.new('RGB', (600, 600), (235, 235, 230)); d = ImageDraw.Draw(im); d.ellipse((8, 8, 592, 592), fill=(180, 20, 26)); d.ellipse((72, 72, 528, 528), fill=(236, 236, 230)); d.text((300, 305), 'E', font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 400), fill=(22, 22, 22), anchor='mm'); d.line((140, 140, 460, 460), fill=(180, 20, 26), width=54); im.save(TMP + 'placa.png')
im = Image.new('RGB', (512, 256), (22, 48, 110)); d = ImageDraw.Draw(im); d.rectangle((12, 12, 499, 243), outline=(232, 232, 224), width=7); d.text((256, 130), '1187', font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 175), fill=(236, 236, 228), anchor='mm'); im.save(TMP + 'numero.png')
im = Image.new('RGB', (420, 560), (228, 222, 120)); d = ImageDraw.Draw(im); [d.text((210, y), t, font=ImageFont.truetype(MA + 'anton-400-normal.ttf', s_), fill=(24, 22, 20), anchor='mm') for t, y, s_ in (('DINHEIRO', 80, 104), ('NA HORA', 190, 104), ('SEM CONSULTA', 290, 66), ('0555-0163', 400, 88), ('fale com o Vado', 495, 50))]; im.save(TMP + 'panfleto.png'); print('ok')
