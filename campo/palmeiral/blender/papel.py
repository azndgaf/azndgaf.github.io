# Tudo que tem desenho ou letra: conta, carnê, rótulo, tela da TV, tecido estampado, jeans. Desenhado por nós; letras OFL de campo/marca. Sai em /tmp/p.
import os, math, random, subprocess; import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); MK = AQ + '/../../marca/'; S = '/tmp/p/'; os.makedirs(S, exist_ok=True); g = np.random.default_rng(31); random.seed(31)
F = lambda n, t: ImageFont.truetype(f'{MK}letras/{n}-normal.ttf', t); BA, BB, CV, SR = 'barlow-400', 'barlow-600', 'caveat-brush-400', 'sriracha-400'
def ru(w, h, c, a): return np.asarray(Image.fromarray((g.random((max(2, int(c * h / max(w, h)) + 1), max(2, int(c * w / max(w, h)) + 1))) * 255).astype(np.uint8)).resize((w, h), 3)).astype(float) / 255 * a
def sv(a, n): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(S + n)
def svg(a, n, w): subprocess.run(['rsvg-convert', '-w', str(w), MK + a, '-o', S + n], check=True)
for a, n, w in (('embalagens/dental.svg', 'dental.png', 900), ('embalagens/xampu.svg', 'xampu.png', 500), ('embalagens/condicionador.svg', 'condicionador.png', 500), ('embalagens/detergente.svg', 'detergente.png', 500), ('embalagens/cafe-500.svg', 'cafe.png', 640), ('embalagens/carne.svg', 'carne.png', 900), ('embalagens/emblema-geada.svg', 'geada.png', 500), ('embalagens/disco-ventania.svg', 'ventania.png', 400), ('embalagens/controle-telinha.svg', 'controle.png', 300), ('embalagens/extrato.svg', 'extrato.png', 1200), ('embalagens/ovos.svg', 'ovos.png', 700), ('embalagens/margarina.svg', 'margarina.png', 400), ('embalagens/leite-po.svg', 'leitepo.png', 700), ('embalagens/acucar.svg', 'acucar.png', 500), ('times/camisa-cortinas-casa.svg', 'camisa.png', 1560), ('times/escudo-cortinas.svg', 'escudo.png', 400)): svg(a, n, w)
def papel(w, h, tom): a = np.ones((h, w, 3)) * tom; a += (ru(w, h, 6, 14) - 7 + (g.random((h, w)) - .5) * 5)[..., None]; return a
# ---------- conta de luz: a companhia é inventada
def conta():
    w, h = 1050, 1485; im = Image.fromarray(np.clip(papel(w, h, (240, 238, 230)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); az, lr = (22, 74, 110), (226, 132, 30)
    d.rectangle((0, 0, w, 150), fill=az); d.polygon([(70, 30), (120, 30), (96, 70), (130, 70), (66, 128), (84, 84), (54, 84)], fill=lr); d.text((150, 26), 'Clarão', font=F('fredoka-600', 84), fill=(250, 248, 240)); d.text((620, 40), 'Conta de energia', font=F(BB, 46), fill=(250, 248, 240)); d.text((620, 92), 'dezembro', font=F(BA, 38), fill=(220, 230, 236))
    d.text((54, 180), 'Residencial Palm Lame, casa 7', font=F(BB, 40), fill=(30, 30, 34)); d.text((54, 228), 'Grajaú, São Paulo', font=F(BA, 36), fill=(60, 60, 66))
    d.rounded_rectangle((54, 300, 996, 470), 18, outline=az, width=5); [d.text((x, 318), t, font=F(BA, 32), fill=(70, 74, 80)) for x, t in ((84, 'Vencimento'), (400, 'Consumo'), (690, 'Total a pagar'))]; [d.text((x, 368), t, font=F(BB, 66), fill=c) for x, t, c in ((84, '10/01', (30, 30, 34)), (400, '118 kWh', (30, 30, 34)), (690, 'R$ 124,60', (160, 34, 24)))]
    d.text((54, 520), 'Seu consumo nos últimos 12 meses', font=F(BB, 34), fill=az); q = [96, 92, 101, 88, 84, 90, 97, 95, 99, 104, 101, 118]
    for i, v in enumerate(q): x = 70 + i * 78; d.rectangle((x, 850 - (v - 50) * 3.6, x + 50, 850), fill=lr if i == 11 else (128, 160, 182)); d.text((x + 10, 858), 'JFMAMJJASOND'[i], font=F(BA, 30), fill=(70, 70, 76))
    for i in range(9): y = 940 + i * 36; d.text((54, y), ('Energia ativa', 'Uso da rede', 'Iluminação pública', 'Tributos', 'Bandeira', 'Ajuste', 'Crédito', 'Juros', 'Total')[i], font=F(BA, 30), fill=(50, 50, 56)); d.text((820, y), ('58,20', '39,10', '9,80', '15,40', '2,10', '0,00', '0,00', '0,00', '124,60')[i], font=F(BB, 30), fill=(50, 50, 56)); d.line((54, y + 35, 996, y + 35), fill=(206, 206, 200), width=2)
    x = 60
    while x < 980: k = random.choice((3, 3, 7)); d.rectangle((x, 1320, x + k, 1440), fill=(20, 20, 22)); x += k + random.choice((4, 4, 8))
    a = np.asarray(im).astype(float); [a.__setitem__(slice(y - 2, y + 3), a[y - 2:y + 3] * k) for y, k in ((495, .9), (990, .92))]; sv(a, 'conta.png')
conta()
# ---------- a TV: o Cortinas jogando de noite. Campo em perspectiva, gente pequena, placar nosso
def tv():
    W, H = 1600, 900; Y, X = np.mgrid[0:H, 0:W].astype(float); hz = 250; k = 520 / np.maximum(Y - hz + 60, 1); wx = (X - 640) / 520 * k * 24 + 6; wy = k * 20
    a = np.zeros((H, W, 3)); fx = np.floor((wx + 300) / 5.5) % 2; gr = np.array([38, 108, 44])[None, None] * (1 + .20 * (fx - .5)[..., None]) * (.72 + .5 * np.clip((Y - hz) / 650, 0, 1))[..., None] * (1 + .16 * (g.random((H, W)) - .5))[..., None]; a[:] = gr
    ln = lambda m: a.__setitem__(m, a[m] * .25 + np.array([210, 225, 205]) * .75); tk = .16 * k / 1.6
    ln((np.abs(wx) < tk) & (wy < 62)); ln((np.abs(np.hypot(wx, wy - 36) - 9.15) < tk * 1.3) & (Y > hz)); ln(np.abs(wy - 62) < tk * 3); ln((np.abs(wx - 34) < tk) & (np.abs(wy - 36) < 20)); ln((np.abs(np.abs(wy - 36) - 20) < tk * 2) & (wx > 34))
    top = Y < hz + 24; cr = g.random((90, 400, 3)) * np.array([54, 50, 52]) + 14; cr = np.asarray(Image.fromarray(cr.astype(np.uint8)).resize((W, hz + 24), 1)).astype(float); a[:hz + 24] = cr * (.35 + .5 * (Y[:hz + 24, :1] / hz))[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); q = 0
    while q < W: d.rectangle((q, hz - 6, q + 216, hz + 40), fill=[(150, 118, 40), (24, 34, 66), (120, 36, 32), (150, 150, 146)][(q // 220) % 4]); q += 220
    r = random.Random(8)
    for i in range(19):
        x, y = r.uniform(90, 1500), hz + 90 + r.random() ** 1.5 * 470; s = (y - hz + 60) / 520 * 1.25; t = i % 2; cm, cs = ((18, 18, 20), (240, 240, 236)) if t else ((243, 231, 196), (30, 107, 67)); pele = r.choice(((92, 60, 42), (150, 104, 74), (196, 150, 118), (70, 46, 34))); v = r.choice((-1, 1)); L = lambda p, c, w: d.line([(x + a_ * s * v, y - b_ * s) for a_, b_ in p], fill=c, width=max(2, int(w * s)), joint='curve')
        d.ellipse((x - 34 * s, y - 6 * s, x + 44 * s, y + 8 * s), fill=(24, 66, 30)); p = r.uniform(10, 24); L([(0, 46), (p, 26), (p - 8, 2)], pele, 9); L([(0, 46), (-p * .7, 24), (-p * 1.3, 10)], pele, 9); L([(p - 4, 16), (p - 8, 2)], cs, 9); L([(0, 56), (0, 40)], cs, 22); L([(3, 88), (0, 56)], cm, 24); L([(3, 86), (15, 70), (24, 74)], pele, 7); L([(3, 86), (-10, 68), (-16, 60)], pele, 7); d.ellipse((x + 4 * s * v - 9 * s, y - 112 * s, x + 4 * s * v + 9 * s, y - 91 * s), fill=pele)
    d.ellipse((772, 560, 788, 576), fill=(245, 245, 240)); im = im.filter(ImageFilter.GaussianBlur(2.1)); d = ImageDraw.Draw(im); d.rectangle((70, 52, 520, 112), fill=(16, 18, 24)); d.rectangle((70, 52, 80, 112), fill=(240, 240, 236)); d.rectangle((510, 52, 520, 112), fill=(30, 107, 67)); [d.text((x, 50), t, font=F(BB, 50), fill=c) for x, t, c in ((96, 'COR', (240, 240, 236)), (218, '1', (255, 210, 60)), (268, '0', (255, 210, 60)), (322, 'COQ', (240, 240, 236)))]; d.text((428, 58), "71'", font=F(BA, 40), fill=(170, 176, 186)); a = np.asarray(im).astype(float); mm = a.mean(-1, keepdims=True); a = (mm + (a - mm) * .78) * (1.06 - .42 * (((X / W - .5) * 1.5) ** 2 + ((Y / H - .55) * 1.4) ** 2))[..., None]; sv(a * (.92 + .08 * (np.arange(H) % 3 > 0))[:, None, None], 'tv.png')
# tv() virou jogo_tv.py, em 3D
# ---------- chita da cortininha da pia: flor nossa, repete sem emenda
def chita(n, fundo, ps, fo, W=1024):
    im = Image.new('RGB', (W, W), fundo); d = ImageDraw.Draw(im); r = random.Random(5); pt = []
    for _ in range(4000):
        x, y = r.uniform(0, W), r.uniform(0, W); t = r.choice((150, 105, 70, 44))
        if all(math.hypot((x - a + W / 2) % W - W / 2, (y - b + W / 2) % W - W / 2) > (t + c) * .80 for a, b, c in pt): pt.append((x, y, t))
    for x, y, t in pt:
        an, c, c2 = r.uniform(0, 6), *r.choice(ps)
        for ox in (-W, 0, W):
            for oy in (-W, 0, W):
                X, Y = x + ox, y + oy
                if not (-200 < X < W + 200 and -200 < Y < W + 200): continue
                for i in range(3): q = an + i * 2.1 + .5; p = [(X + t * (1.0 * math.cos(q) * u - .22 * math.sin(q) * v), Y + t * (1.0 * math.sin(q) * u + .22 * math.cos(q) * v)) for u, v in ((.4, 0), (.75, 1), (1.12, 0), (.75, -1))]; d.polygon(p, fill=fo); d.line([p[0], p[2]], fill=tuple(int(z * .7) for z in fo), width=3)
                for i in range(7): q = an + i * math.tau / 7; e = t * .36; d.ellipse((X + math.cos(q) * t * .42 - e, Y + math.sin(q) * t * .42 - e, X + math.cos(q) * t * .42 + e, Y + math.sin(q) * t * .42 + e), fill=c, outline=c2, width=max(2, int(t * .05)))
                d.ellipse((X - t * .26, Y - t * .26, X + t * .26, Y + t * .26), fill=c2); d.ellipse((X - t * .12, Y - t * .12, X + t * .12, Y + t * .12), fill=(232, 190, 90))
    sv(np.asarray(im).astype(float) + (ru(W, W, 300, 16) - 8)[..., None], n)
chita('chita.png', (170, 40, 36), [((232, 196, 170), (196, 96, 80)), ((238, 226, 204), (206, 150, 70)), ((214, 104, 84), (120, 24, 26))], (52, 92, 62)); chita('lencol.png', (222, 214, 198), [((176, 190, 196), (110, 134, 150)), ((206, 178, 160), (160, 116, 98))], (150, 164, 140))
# ---------- manta de crochê: quadrados da avó, cada um de um resto de lã
def manta():
    N, q = (10, 7), 190; W, H = N[0] * q, N[1] * q; a = np.zeros((H, W, 3)); h = np.zeros((H, W)); cs = [(178, 56, 40), (218, 158, 60), (52, 104, 110), (226, 206, 170), (126, 58, 74), (92, 118, 72), (206, 112, 58)]; Y, X = np.mgrid[0:q, 0:q] - q / 2 + .5; r = np.maximum(np.abs(X), np.abs(Y)); an = np.arctan2(Y, X)
    for j in range(N[1]):
        for i in range(N[0]):
            c = random.sample(cs, 3); an_ = np.digitize(r, [22, 42, 62, 80]); t = np.zeros((q, q, 3)); [t.__setitem__(an_ == k, v) for k, v in enumerate((c[0], c[1], c[2], c[1], (232, 220, 192)))]
            p = np.where(np.abs(X) > np.abs(Y), Y, X); pt = np.sin(p / 7.2 * np.pi + an_ * 1.5); an2 = np.sin((r - 2) / 20 * np.pi * 2 + np.pi / 2); hh = np.clip(.55 + .32 * pt - .38 * np.clip(an2, 0, 1), 0, 1); s = np.s_[j * q:(j + 1) * q, i * q:(i + 1) * q]; h[s] = hh; a[s] = t * (.55 + .5 * hh)[..., None]
    a *= (.90 + .2 * g.random((H, W)))[..., None]; sv(a, 'manta.png'); sv(np.repeat(h[..., None] * 255, 3, 2), 'manta_h.png')
manta()
# ---------- jaqueta jeans, frente aberta em molde: 1560 x 1500, fundo transparente
def jeans():
    W, H = 1560, 1560; m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); C = W / 2; e = [(C - 95, 60), (C - 330, 130), (C - 430, 230), (C - 650, 1130), (C - 640, 1190), (C - 480, 1230), (C - 455, 1190), (C - 335, 640), (C - 318, 1160), (C - 318, 1270)]; pol = e + [(2 * C - x, y) for x, y in e[::-1]]; d.polygon(pol, fill=255); m = m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: 255 if v > 127 else 0)
    Y, X = np.mgrid[0:H, 0:W]; b = np.ones((H, W, 3)) * [104, 134, 166]; fi = ((X + Y) % 7 < 3) * 12. + ru(W, H, 600, 26) - 13; lav = ru(W, H, 9, 60) - 24; b += (fi + lav)[..., None] * [1, 1, .95]; im = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); lin_ = (196, 132, 58)
    def cost(p, dup=1):
        for o in ((0, 9) if dup else (0,)): q = [(x + o, y + o * .6) for x, y in p]; d.line(q, fill=(44, 62, 88), width=5); [d.line([(x0 + (x1 - x0) * t / n, y0 + (y1 - y0) * t / n), (x0 + (x1 - x0) * (t + .6) / n, y0 + (y1 - y0) * (t + .6) / n)], fill=lin_, width=3) for (x0, y0), (x1, y1) in zip(q, q[1:]) for n in [max(1, int(math.hypot(x1 - x0, y1 - y0) / 13))] for t in range(n)]
    for s in (-1, 1): f = lambda p: [(C + s * x, y) for x, y in p]; cost(f([(330, 135), (322, 420), (335, 640)])); cost(f([(20, 430), (322, 430)])); cost(f([(150, 430), (110, 1160)])); cost(f([(255, 430), (190, 1160)])); cost(f([(0, 1165), (318, 1165)])); cost(f([(455, 1120), (650, 1080)])); d.polygon(f([(100, 430), (262, 430), (262, 505), (181, 545), (100, 505)]), fill=(116, 146, 178)); cost(f([(100, 430), (100, 505), (181, 545), (262, 505), (262, 430)]), 0); d.ellipse((C + s * 181 - 13, 500, C + s * 181 + 13, 526), fill=(176, 130, 78)); d.polygon(f([(0, 175), (95, 60), (190, 95), (120, 260)]), fill=(120, 150, 180)); cost(f([(0, 175), (120, 260), (190, 95)]), 0)
    cost([(C - 26, 200), (C - 26, 1270)], 0); cost([(C + 26, 200), (C + 26, 1270)], 0); [d.ellipse((C - 14, y - 14, C + 14, y + 14), fill=(184, 138, 84), outline=(96, 66, 36), width=3) for y in range(290, 1260, 170)]
    im.putalpha(m); im.save(S + 'jaqueta.png')
jeans()
# ---------- jornal que forra a mesa, régua, pano de prato, azulejo de sobra
def jornal():
    w, h = 1400, 1000; im = Image.fromarray(np.clip(papel(w, h, (206, 198, 178)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.text((60, 30), 'Diário do Extremo Sul', font=F('old-standard-tt-700', 92), fill=(40, 38, 36)); d.line((50, 150, 1350, 150), fill=(40, 38, 36), width=4); d.text((60, 165), 'Linha 9 ganha mais trens no domingo', font=F('old-standard-tt-700', 58), fill=(44, 42, 40))
    for c in range(5):
        for l in range(38):
            x, y = 60 + c * 262, 260 + l * 19
            if c in (1, 2) and l < 17: continue
            d.line((x, y, x + (236 if (l + c) % 7 else random.randint(60, 200)), y), fill=(110, 106, 98), width=6)
    d.rectangle((322, 256, 820, 566), fill=(140, 134, 122)); d.polygon([(322, 566), (322, 470), (480, 400), (640, 452), (820, 380), (820, 566)], fill=(92, 88, 80)); d.rectangle((420, 470, 700, 530), fill=(170, 164, 150)); a = np.asarray(im).astype(float); a[498:503] *= .84; a[:, 698:703] *= .86; sv(a, 'jornal.png')
jornal()
def regua():
    w, h = 1500, 160; im = Image.fromarray(np.clip(papel(w, h, (206, 160, 92)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for i in range(201): x = 45 + i * 7; d.line((x, 0, x, 52 if i % 10 == 0 else 38 if i % 5 == 0 else 24), fill=(40, 26, 14), width=2); i % 10 == 0 and d.text((x - 8, 56), str(i // 10), font=F(BB, 34), fill=(40, 26, 14))
    sv(np.asarray(im).astype(float), 'regua.png')
regua()
def prato():
    w, h = 900, 1300; a = papel(w, h, (232, 228, 214)); X = np.arange(w)[None]; Y = np.arange(h)[:, None]; m = lambda c, v: a.__setitem__(np.broadcast_to(c, (h, w)), np.array(v)); [m(np.abs(X - x) < k, (44, 92, 104)) for x, k in ((60, 14), (100, 5), (840, 14), (800, 5))]; [m(np.abs(Y - y) < k, (44, 92, 104)) for y, k in ((70, 14), (110, 5), (1230, 14), (1190, 5))]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); r = random.Random(3)
    for i in range(9): x, y = 450 + 170 * math.cos(i * .7), 960 + 90 * math.sin(i * .7); [d.ellipse((x + 20 * math.cos(q) - 13, y + 20 * math.sin(q) - 13, x + 20 * math.cos(q) + 13, y + 20 * math.sin(q) + 13), fill=(190, 60, 44)) for q in np.arange(5) * 1.257]; d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(226, 176, 60))
    sv(np.asarray(im).astype(float), 'prato.png')
prato()
def ladrilho():      # quatro lotes de azulejo que sobraram: branco, azul liso, estrela, folha
    q = 512; im = Image.new('RGB', (q * 4, q), (232, 228, 216)); d = ImageDraw.Draw(im); az, az2 = (44, 84, 124), (120, 154, 178); d.rectangle((q, 0, 2 * q, q), fill=(60, 104, 138))
    def est(cx, cy, r, n, k, c, a0=0): d.polygon([(cx + r * (1 if i % 2 == 0 else k) * math.cos(a0 + i * math.pi / n), cy + r * (1 if i % 2 == 0 else k) * math.sin(a0 + i * math.pi / n)) for i in range(2 * n)], fill=c)
    x = 2 * q; est(x + 256, 256, 210, 8, .55, az); est(x + 256, 256, 120, 8, .6, (232, 228, 216)); est(x + 256, 256, 70, 4, .5, az2); [d.pieslice((x + a - 110, b - 110, x + a + 110, b + 110), 0, 360, outline=az, width=14) for a in (0, q) for b in (0, q)]; x = 3 * q; d.rectangle((x, 0, x + q, q), fill=(232, 228, 216))
    for i in range(4): a = i * math.pi / 2 + math.pi / 4; [d.ellipse((x + 256 + r_ * math.cos(a) - w, 256 + r_ * math.sin(a) - w, x + 256 + r_ * math.cos(a) + w, 256 + r_ * math.sin(a) + w), fill=c) for r_, w, c in [(40 + t * 16, 34 * math.sin((t + 1) / 11 * math.pi) + 4, az2) for t in range(10)]]; d.line((x + 256 + 40 * math.cos(a), 256 + 40 * math.sin(a), x + 256 + 200 * math.cos(a), 256 + 200 * math.sin(a)), fill=az, width=8)
    d.ellipse((x + 226, 226, x + 286, 286), fill=az); sv(np.asarray(im.filter(ImageFilter.GaussianBlur(1.6))).astype(float) + (ru(q * 4, q, 40, 14) - 7)[..., None], 'ladrilho.png')
ladrilho()
def carnes():      # papelzinho do imã: a lista dele, e o desenho que ela faz depois
    im = Image.fromarray(np.clip(papel(500, 640, (238, 226, 170)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); [d.text((50, 30 + i * 92), t, font=F(SR, 66), fill=(30, 44, 110)) for i, t in enumerate(('gás', 'café', 'cola branca', 'palito 2 cx', 'lâmpada'))]; [d.line((40, 82 + i * 92, 300, 74 + i * 92), fill=(30, 44, 110), width=6) for i in (1, 4)]; im.save(S + 'lista.png')
    im = Image.fromarray(np.clip(papel(600, 460, (240, 238, 230)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); c = (150, 40, 44); d.line([(130, 380), (130, 210), (300, 90), (470, 210), (470, 380), (130, 380)], fill=c, width=9, joint='curve'); d.line([(100, 232), (300, 88), (500, 232)], fill=c, width=9); d.rectangle((170, 250, 240, 320), outline=c, width=8); d.line([(330, 380), (330, 270), (400, 270), (400, 380)], fill=c, width=8); [d.arc((x, 30, x + 60, 90), 180, 360, fill=(226, 160, 40), width=8) for x in (60, 480)]; d.line((40, 384, 560, 380), fill=(60, 120, 70), width=8); im.save(S + 'desenho.png')
carnes()
from glob import glob; print(len(glob(S + '*.png')), 'papéis')
