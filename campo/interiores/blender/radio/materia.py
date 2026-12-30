# Pele do aparelho Maritaca (Tor Quintal): plástico com grão, brilho de dedo, impressão gasta, pó na fresta; luz desigual; vidro usado. python3 materia.py
import numpy as np, cv2, json, os, sys; from PIL import Image, ImageDraw, ImageFont; AQ = os.path.dirname(os.path.abspath(__file__)); S = os.environ.get('RA', '/tmp/ra/'); MA = AQ + '/../../../marca/'; f4 = np.float32
K = 4096 / 188; W, H = 4096, 2048; Y, X = (np.mgrid[0:H, 0:W].astype(f4) + .5) / K; X -= 5; Y -= 3      # mm da frente da Marca; 21,8 px por mm
J = json.load(open(MA + 'radios/tor-quintal/medidas.json')); PC = {p['id']: p for p in J['pecas']}; g = np.random.default_rng(97)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); lin = lambda h: np.array([(lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)], f4)
def mx(a, b, m): return a + (b - a) * np.asarray(m, f4)[..., None]
B = lambda a, mm: cv2.GaussianBlur(a.astype(f4), (0, 0), max(.3, mm * K)); br = lambda s: np.random.default_rng(s).standard_normal((H, W)).astype(f4)
def ru(mm, s): h, w = max(3, int(H / K / mm) + 2), max(3, int(W / K / mm) + 2); a = cv2.resize(np.random.default_rng(s).random((h, w)).astype(f4), (W, H), interpolation=cv2.INTER_CUBIC); return np.clip(a, 0, 1)
fbm = lambda mm, s, n=4: sum(ru(mm / 2 ** i, s + i) * .55 ** i for i in range(n)) / sum(.55 ** i for i in range(n))
def rr(x, y, w, h, r): q = np.abs(X - x - w / 2) - w / 2 + r, np.abs(Y - y - h / 2) - h / 2 + r; return np.hypot(np.maximum(q[0], 0), np.maximum(q[1], 0)) + np.minimum(np.maximum(*q), 0) - r
def gz(x, y, a, b, ang=0): c, s = np.cos(ang), np.sin(ang); u, v = (X - x) * c + (Y - y) * s, -(X - x) * s + (Y - y) * c; return np.exp(-(u / a) ** 2 - (v / b) ** 2)
cor = np.zeros((H, W, 3), f4) + lin('202225'); rug = np.zeros((H, W), f4) + .55; met = np.zeros((H, W), f4); alt = np.zeros((H, W), f4); ao = np.ones((H, W), f4)
gr = B(br(1), .055) - B(br(1), .13); gr /= gr.std(); gr = np.tanh(gr * .9); fi = B(br(2), .03); fi /= fi.std(); n1, n2, n3 = fbm(28, 10), fbm(6, 20), fbm(1.2, 30)
bot = {k: rr(p['x'], p['y'], p['w'], p['h'], 1.1) for k, p in PC.items() if k not in ('volume', 'tampa_fita')}; vol = np.hypot(X - 16.5, Y - 28); tampa = rr(39.2, 4.6, 109.6, 6.2, .8); janela = rr(38, 4, 112, 12.6, 1.4); visor = rr(32.4, 18, 119.2, 24.25, .9); aro = rr(0, 0, 178, 50, 1.6)
borr = np.zeros((H, W), bool)
for d in bot.values(): borr |= d < 0
amp = np.where(borr, .35, 1.); amp = np.where(aro > .1, 1.5, amp); cor = np.where(borr[..., None], lin('2a2c2f'), cor); cor = np.where((tampa < 0)[..., None], lin('1c1d1f'), cor); cor = np.where((vol < 11.2)[..., None], lin('26282b'), cor); cor = np.where((aro > .1)[..., None], lin('191a1b'), cor); rug = np.where(borr, .62, rug); rug = np.where(tampa < 0, .30, rug); amp = np.where(tampa < 0, .12, amp); amp = np.where(vol < 11.2, .5, amp); rug = np.where(aro > .1, .66, rug)
# sol do para-brisa: o alto queimou para marrom acinzentado
sol = ss(16, -2, Y + 5 * (n1 - .5)) * (aro < .1) * (Y < 50); cor = mx(cor, lin('4a443b'), sol * .22); cor = mx(cor, cor * 1.25, .5 * (n1 - .5) + .5 * (n2 - .5))
# onde o dedo passa o grão some e brilha: volume, 3, ejetar, sintonia
p3 = PC['memoria_3']; de = [(p3['x'] + 9.6, p3['y'] + 2.5, 6.5, 2.2, 0, 1.), (16.5, 28, 9.5, 9.5, 0, .75), (162, 8.2, 6, 2.4, .1, .8), (163.4, 25, 5.4, 3.2, .1, .7), (163, 36, 5, 3, 0, .45), (28.5, 35, 4., 7, .3, .45), (42, 46, 5.5, 1.8, 0, .4), (162, 46, 5, 1.7, 0, .3), (175, 25, 3.5, 11, 0, .25)]
dedo = np.zeros((H, W), f4)
for x, y, a, b, an, f in de: dedo = np.maximum(dedo, f * gz(x, y, a, b, an))
dedo = np.clip(dedo * (.75 + .5 * n2), 0, 1); amp = amp * (1 - .82 * dedo); rug = rug - .36 * dedo * (.7 + .6 * n3) + .06 * (n2 - .5) + .03 * fi * .3; cor = mx(cor, lin('0e0f10'), dedo * .35)
gord = ss(.58, .8, n2) * ss(.05, .4, dedo); rug += gord * .13      # a gordura não é lisa: borra
peg = borr * ss(.52, .75, fbm(3.5, 60)); rug -= peg * .16      # borracha que ficou pegajosa
# impressão
im = Image.open(S + 'impresso.png'); im = im.resize((round(178 * K), round(50 * K)), Image.LANCZOS); a = np.zeros((H, W, 4), f4); x0, y0 = round(5 * K), round(3 * K); q = np.asarray(im).astype(f4) / 255; a[y0:y0 + q.shape[0], x0:x0 + q.shape[1]] = q; pr = a[..., :3]; pr = np.where(pr <= .04045, pr / 12.92, ((pr + .055) / 1.055) ** 2.4); al = a[..., 3]; al = np.where(pr.max(-1) < .02, 0, al)
e3 = bot['memoria_3'] < 0; al = np.where(e3, np.clip(al * 2.6, 0, 1), al); gas = fbm(1.0, 80, 5); w3 = gz(p3['x'] + 9.6, p3['y'] + 2.6, 2.2, 1.7); al = np.where(e3, al * (1 - .66 * ss(.30, .62, gas * .55 + w3 * .52)), al)      # o 3 quase sumiu: é a rádio dela
liga = gz(16.5, 45.6, 5, 1.6); al = al * (1 - .55 * liga * ss(.45, .62, gas)); ind = (vol < 9) * 1.; al = al * (1 - ind * .5 * ss(.42, .6, gas)); al = al * (1 - .10 * ss(.6, .8, gas))
cor = mx(cor, pr * .86 * (.93 + .12 * n3)[..., None], al); alt += al * .010; rug = rug * (1 - al) + .50 * al; amp = amp * (1 - .6 * al)
# aro cromado do volume, com a cromagem saindo por baixo
ch = ss(.0, .06, vol - 8.15) * ss(.0, .06, 8.95 - vol); sai = ss(.50, .56, fbm(1.6, 90, 5) + .20 * gz(12, 33.5, 5, 4) + .10 * gz(22, 33, 3, 3) - .06); cb = ch * (1 - sai); cor = mx(cor, lin('c9ccca') * (.92 + .1 * n3)[..., None], cb); cor = mx(cor, lin('6f6a5c'), ch * sai * .8); met = cb; rug = np.where(ch > .5, np.where(sai > .5, .6, .12 + .12 * n2), rug); amp *= 1 - ch; alt += cb * .015
# fresta: pó claro que assentou, mais embaixo de cada botão e nos cantos
bordas = list(bot.values()) + [vol - 12.0, janela, visor]; d = np.full((H, W), 99., f4)
for b in bordas: d = np.minimum(d, np.where(b > -.02, b, 99))
den = np.full((H, W), 99., f4)
for b in list(bot.values()) + [tampa]: den = np.minimum(den, np.where(b < 0, -b, 99))
baixo = .25 + .75 * ss(-.3, .3, np.gradient(np.minimum(d, 3), axis=0) * K); po = np.exp(-(np.clip(d, 0, 99) / .20) ** 1.2) * (aro < 0) * baixo * ss(.28, .62, fbm(2.2, 100, 5)) * .9 + np.exp(-(den / .10)) * .22 * ss(.4, .7, n2); po = np.maximum(po, np.exp(-(np.abs(aro) / .20) ** 1.3) * ss(.35, .75, fbm(3, 110)) * .5); po = np.maximum(po, .16 * ss(.55, .85, fbm(9, 120)) * ss(8, 0, Y) * (aro < 0) * (~borr)); fib = np.zeros((H, W), np.uint8)
for _ in range(34):      # fiapo
    x, y = g.uniform(0, 178), g.uniform(0, 50); a_ = g.uniform(0, 6.3); P = [];
    if d[int(np.clip((y + 3) * K, 0, H - 1)), int(np.clip((x + 5) * K, 0, W - 1))] > 1.3: continue
    for k in range(14): x += .11 * np.cos(a_); y += .11 * np.sin(a_); a_ += g.normal(0, .35); P.append((int((x + 5) * K), int((y + 3) * K)))
    cv2.polylines(fib, [np.array(P)], False, 255, 1, cv2.LINE_AA)
fib = fib / 255. * .7; po = np.clip(np.maximum(po, fib), 0, 1).astype(f4); cor = mx(cor, lin('8f8573') * (.75 + .4 * n3)[..., None], po * .46); rug = rug * (1 - po) + .93 * po; alt += po * .02 + fib * .03; ao = 1 - .55 * np.exp(-(np.clip(d, 0, 99) / .25)) * (aro < 0)
# risco: chave de fenda de quem já tirou o aparelho; unha em volta do volume
ri = np.zeros((H, W), f4)
def risco(P, w, f): m = np.zeros((H, W), np.uint8); cv2.polylines(m, [np.array([((x + 5) * K, (y + 3) * K) for x, y in P]).round().astype(int)], False, 255, max(1, int(w * K)), cv2.LINE_AA); return m / 255. * f
for P, w, f in (([(179.2, 20.5), (180.7, 21.2), (182.6, 21.0)], .22, 1.), ([(178.8, 22.0), (180.6, 22.6), (182.9, 23.6)], .30, 1.), ([(178.4, 24.4), (181.0, 24.1)], .12, .8), ([(176.4, 21.6), (177.9, 21.9), (179.4, 21.4)], .10, .8), ([(-3.6, 30.2), (-1.4, 29.6), (-.3, 29.9)], .26, 1.), ([(-3.2, 31.8), (-.8, 31.2)], .12, .7), ([(60, 51.7), (64.5, 51.3)], .10, .5)): ri = np.maximum(ri, risco(P, w, f))
for k in range(22): r = g.uniform(12.4, 14.0); a0 = g.uniform(-2.4, 2.4); a = np.linspace(a0, a0 + g.uniform(.05, .35), 12); ri = np.maximum(ri, risco([(16.5 + (r + .1 * t) * np.sin(q), 28 - (r + .1 * t) * np.cos(q)) for t, q in enumerate(a)], .03, g.uniform(.2, .55)))
for k in range(46): x, y = g.uniform(0, 178), g.uniform(0, 50); a_ = g.uniform(-.5, .5); L = g.uniform(1, 7); ri = np.maximum(ri, risco([(x, y), (x + L * np.cos(a_), y + L * np.sin(a_))], .02, g.uniform(.1, .32)))
cor = mx(cor, lin('8b8a86'), ri * .55); rug = np.maximum(rug, ri * .7); alt -= ri * .05 + (ri > .9) * .06
gou = np.exp(-(((X - 178.9) / .9) ** 2 + ((Y - 22.0) / 1.5) ** 2) ** 1.5); alt -= gou * .18; cor = mx(cor, lin('5c5b57'), gou * .4)
# lado do volume (faixa Y 60 a 70) e a lombada da fita (Y 72 a 82)
lv = (Y > 57) & (Y < 70.5); cor[lv] = lin('232527') * (1 + .3 * (n2[lv] - .5))[:, None]; rug[lv] = .34 + .22 * n3[lv]; amp[lv] = .35; alt[lv] = 0; ao[lv] = 1; met[lv] = 0
lf = (Y > 71); cor[lf] = lin('3a3733'); rug[lf] = .33; amp[lf] = .15; alt[lf] = 0; ao[lf] = 1; met[lf] = 0; et = rr(6, 73.4, 88, 7.0, .6); pe = (et < 0) & lf; cor[pe] = lin('d8cba4') * (.86 + .2 * n2[pe] + .1 * n3[pe])[:, None]; rug[pe] = .84
t = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(t); fo = ImageFont.truetype(MA + 'letras/kalam-700-normal.ttf', int(3.5 * K)); dr.text(((9 + 5) * K, (78.1 + 3) * K), 'baile do clube, 1994', font=fo, fill=255, anchor='lm'); fo2 = ImageFont.truetype(MA + 'letras/kalam-700-normal.ttf', int(2.9 * K)); dr.text(((90 + 5) * K, (78.1 + 3) * K), 'NÃO APAGAR', font=fo2, fill=255, anchor='rm'); te = np.asarray(t).astype(f4) / 255 * (.75 + .3 * n3); cor = mx(cor, lin('26356e'), te * (.9))
alt += gr * .0085 * amp + .0012 * fi; alt = alt.astype(f4); gx, gy = cv2.Sobel(alt, cv2.CV_32F, 1, 0, ksize=3) / 8 * K, cv2.Sobel(alt, cv2.CV_32F, 0, 1, ksize=3) / 8 * K; z = 1 / np.sqrt(1 + gx * gx + gy * gy)
G = lambda a, n, q=93: cv2.imwrite(S + n, (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, q]); s2 = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, 1) ** (1 / 2.4) - .055)
G(s2(cor), 'T_radio_tq_cor.jpg'); G(np.stack([-gx * z, gy * z, z], -1) * .5 + .5, 'T_radio_tq_normal.jpg', 95); G(np.stack([ao, np.clip(rug, .08, .97), met], -1), 'T_radio_tq_orm.jpg')
# ---------------- luz de fundo: duas lâmpadas pequenas embaixo de um acrílico leitoso; a da direita está no fim
w, h = 1024, 200; y, x = (np.mgrid[0:h, 0:w].astype(f4) + .5); x, y = x / w * 118, y / h * 23.05; e = np.minimum(np.minimum(x, 118 - x), np.minimum(y, 23.05 - y)); q = lambda cx, cy, a, b: np.exp(-(((x - cx) / a) ** 2 + ((y - cy) / b) ** 2) ** .8); rn = cv2.GaussianBlur(np.random.default_rng(3).standard_normal((h, w)).astype(f4), (0, 0), 1.2); rn /= rn.std()
I = .26 + .62 * q(33, 21, 32, 19) + .26 * q(88, 21, 24, 16) + .30 * q(33, 25, 8, 6) - .10 * ss(80, 118, x) * ss(14, 0, y) + .10 * np.exp(-e / .5) - .10 * np.exp(-e / 2.2); I *= 1 + .010 * rn + .03 * np.sin(x * .9) * np.sin(y * 1.1)
for px, py, r_ in ((71, 6.2, .22), (101.5, 15.4, .16), (18, 4.1, .12)): I *= 1 - .45 * np.exp(-(((x - px) ** 2 + (y - py) ** 2) / r_ ** 2))
I = np.clip(I, 0, 1.25); ver = lin('5CFFB0'); quente = lin('9dffa0'); L = mx(np.broadcast_to(ver, (h, w, 3)), quente, q(33, 24, 16, 9) * .6) * I[..., None] / 1.25; G(s2(L), 'T_radio_tq_luz.jpg', 95)
# ---------------- vidro: dedo só onde se aponta, risco de pano, pó no canto; R aspereza, G pó, B risco
w, h = 2048, 448; y, x = (np.mgrid[0:h, 0:w].astype(f4) + .5); x, y = x / w * 122, y / h * 26.7; R = np.zeros((h, w), f4) + .035; ne = lambda mm, s: np.clip(cv2.resize(np.random.default_rng(s).random((int(26.7 / mm) + 3, int(122 / mm) + 3)).astype(f4), (w, h), interpolation=cv2.INTER_CUBIC), 0, 1)
for cx, cy, an, f in ((38, 15, .35, 1.), (41.5, 13.2, .3, .6), (103, 9, -.2, .7), (110, 18, .1, .5)): c, s = np.cos(an), np.sin(an); u, v = (x - cx) * c + (y - cy) * s, -(x - cx) * s + (y - cy) * c; m = ss(1.08, .78, np.hypot(u / 5.2, v / 7.4)) * ss(.25, .6, ne(2.5, int(cx))); cri = np.sin(np.hypot(u * 1.05, (v + 9) * .85) * 2 * np.pi / .46 + 2.2 * ne(3, 7)) * .5 + .5; R += f * m * (.05 + .20 * ss(.35, .75, cri))
R += .05 * ss(.5, .9, ne(30, 4)); Bz = np.zeros((h, w), f4)
for k in range(70): m = np.zeros((h, w), np.uint8); cx, cy, r0 = g.uniform(-60, 180), g.uniform(30, 120), g.uniform(30, 110); a0 = g.uniform(3.3, 6.); a = np.linspace(a0, a0 + g.uniform(.03, .22), 24); cv2.polylines(m, [np.stack([(cx + r0 * np.cos(a)) / 122 * w, (cy + r0 * np.sin(a)) / 26.7 * h], -1).round().astype(int)], False, 255, 1, cv2.LINE_AA); Bz = np.maximum(Bz, m / 255. * g.uniform(.12, .6))
e = np.minimum(np.minimum(x - 1.4, 120.6 - x), np.minimum(y - 1.2, 25.5 - y)); D = np.exp(-np.clip(e, 0, 9) / .7) * ss(.3, .9, ne(.8, 9)) * .22 * (1 + .8 * ss(13, 25, y)) + np.exp(-((x - 1.4) ** 2 + (25.5 - y) ** 2) / 9) * .35 + np.exp(-((120.6 - x) ** 2 + (25.5 - y) ** 2) / 6) * .30; D += (np.random.default_rng(8).random((h, w)) > .9985) * .5; D = cv2.GaussianBlur(D.astype(f4), (0, 0), .7); R = np.clip(R + Bz * .25 + D * .5, .03, .9); G(np.stack([0 * R + 1, R, 0 * R], -1), 'T_radio_tq_vidro_orm.jpg', 95); al = np.clip(.035 + D * .55 + Bz * .14, 0, .8); po_ = s2(lin('b9b09c') * np.ones((h, w, 3), f4)); cv2.imwrite(S + 'T_radio_tq_vidro_cor.png', (np.concatenate([po_[..., ::-1], al[..., None]], -1) * 255).astype(np.uint8))
for q_ in ('ligado', 'ligando', 'sem_memoria'):      # o cristal: preto; a opacidade é o desenho. R aceso, G apagado (para o jogo trocar)
    m = np.asarray(Image.open(S + f'mascara_{q_}.png').resize((2048, 400), Image.LANCZOS)).astype(f4) / 255; Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).save(S + f'M_radio_tq_{q_}.png'); a = np.clip(m[..., 0] * .95 + (m[..., 1] - m[..., 0]).clip(0) * .085, 0, 1); c = np.zeros((400, 2048, 4), np.uint8); c[..., :3] = (7, 12, 9); c[..., 3] = a * 255; Image.fromarray(c).save(S + f'T_radio_tq_cristal_{q_}.png')
v = np.concatenate([s2(cor)[:1220], (np.stack([ao, rug, met], -1))[:1220]]); cv2.imwrite('/tmp/r/d.jpg', cv2.resize((np.clip(v, 0, 1) * 255).astype(np.uint8)[..., ::-1], (1900, 1132), interpolation=cv2.INTER_AREA)); print('ok')
