# A folhinha da cozinha: paisagem nossa, sem nome de loja nem ano. No depois, um dia tem um círculo vermelho e os sete seguintes um risco: é a única pista do dia em que ela chegou.
from papel import *; import math; from PIL import ImageFilter
def folhinha(dep):
    W_, H_ = 620, 900; im = Image.fromarray(np.clip(papel(W_, H_, (238, 233, 218)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); r = np.random.default_rng(5)
    for y in range(30, 440): t = (y - 30) / 410; c = [int(a + (b - a) * min(1, t * 1.5)) for a, b in zip((86, 132, 158), (240, 196, 142))]; d.line((30, y, 590, y), fill=tuple(c))
    d.ellipse((380, 190, 450, 260), fill=(252, 226, 170))
    for k, (cor, base, amp) in enumerate((((118, 128, 138), 290, 34), ((74, 104, 98), 330, 26), ((52, 84, 62), 372, 16))): d.polygon([(30, 440)] + [(x, base + amp * math.sin(x * .011 * (k + 1) + k * 2) + amp * .4 * math.sin(x * .037 + k)) for x in range(30, 591, 6)] + [(590, 440)], fill=cor)
    for x, h in ((110, 190), (150, 150), (505, 210)):
        d.line([(x, 432), (x + 4, 432 - h * .5), (x + 2, 432 - h)], fill=(58, 44, 34), width=7)
        for a in np.linspace(-.3, math.pi + .3, 9): p = [(x + 2 + math.cos(a) * s * 62, 432 - h - math.sin(a) * s * 40 + s * s * 34) for s in np.linspace(0, 1, 9)]; d.line(p, fill=(38, 66, 46), width=7)
    f = F(BB, 34); g_ = F(BA, 40); cx_ = lambda i: 78 + i * 77; [d.text((cx_(i), 492), s, font=f, fill=(150, 48, 40) if i == 0 else (70, 66, 60), anchor='mm') for i, s in enumerate('DSTQQSS')]; d.line((40, 520, 580, 520), fill=(120, 112, 98), width=2)
    for n in range(1, 31):
        i = (n + 2) % 7; l = (n + 2) // 7; x, y = cx_(i), 560 + l * 58; d.text((x, y), str(n), font=g_, fill=(150, 48, 40) if i == 0 else (52, 50, 48), anchor='mm')
        if dep and n == 12: d.line([(x + 34 * math.cos(a) * (1 + .03 * a), y + 26 * math.sin(a) * (1 + .02 * a)) for a in np.linspace(-1.2, 5.6, 40)], fill=(186, 34, 30), width=6, joint='curve')
        if dep and 12 < n <= 19: d.line((x - 22, y + 18 + r.normal(0, 3), x + 22, y - 18 + r.normal(0, 3)), fill=(44, 62, 120), width=4)
    im.save(S + f'folhinha_{"d" if dep else "a"}.png')
folhinha(0); folhinha(1)
def xadrez():      # cobertor de lã, de loja de bairro, sem dono e sem marca
    n = 1024; r = np.random.default_rng(3); a = np.ones((n, n, 3)) * (118, 42, 44); f = lambda u, cs: [(int(c * n), int(w * n), k) for c, w, k in cs]; bs = f(0, ((.04, .16, 0), (.26, .025, 1), (.33, .10, 2), (.47, .012, 1), (.54, .16, 0), (.76, .025, 1), (.83, .10, 2), (.97, .012, 1))); cor = np.array([(58, 40, 44), (222, 200, 160), (156, 92, 62)], float)
    X = np.zeros((n, 3)); m = np.zeros(n)
    for c, w, k in bs: X[c:c + w] = cor[k]; m[c:c + w] = .5
    a = a * (1 - m[:, None, None]) + X[:, None] * m[:, None, None]; a = a * (1 - m[None, :, None]) + X[None] * m[None, :, None]; ii = np.add.outer(np.arange(n), np.arange(n)); a *= .90 + .10 * ((ii // 3) % 2)[..., None]; a += r.normal(0, 7, (n, n, 1)); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(S + 'cobertor.png')
def desenhos():      # os desenhos dela, a lápis de cor: o varal, a bicicleta, a janela, a árvore. Nenhum rosto
    r = np.random.default_rng(8)
    def folha(n, faz, tom=(243, 240, 230)):
        im = Image.fromarray(np.clip(papel(560, 780, tom), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
        def l(p, c, w=6):
            for k in range(2): d.line([(x + r.normal(0, 1.8), y + r.normal(0, 1.8)) for x, y in p], fill=c, width=w, joint='curve')
        def pinta(x0, x1, y0, y1, c, p=13): [l([(x0, y + r.uniform(0, p)), (x1, y - p * .8)], c, 4) for y in np.arange(y0 + p, y1, p)]
        faz(l, pinta, d); im.save(S + n)
    arco = lambda x, y, rr, a=0, b=2 * math.pi, k=30: [(x + rr * math.cos(t), y + rr * math.sin(t)) for t in np.linspace(a, b, k)]
    def varal(l, p, d):
        l([(40, 190), (280, 230), (520, 180)], (70, 70, 74), 4)
        for x, y, c in ((100, 206, (196, 74, 58)), (300, 232, (70, 104, 150)), (420, 210, (222, 164, 66))): l([(x - 50, y + 30), (x - 26, y), (x + 26, y), (x + 50, y + 30), (x + 28, y + 52), (x + 26, y + 150), (x - 26, y + 150), (x - 28, y + 52), (x - 50, y + 30)], c, 6); p(x - 24, x + 24, y + 14, y + 146, c)
        l([(30, 640), (530, 632)], (86, 120, 80), 6); [l([(x, 640), (x + 6, 596)], (86, 140, 80), 5) for x in range(50, 520, 34)]
    def bici(l, p, d):
        for x in (170, 400): l(arco(x, 520, 92), (54, 52, 56), 7); l(arco(x, 520, 80), (120, 118, 116), 3)
        v = (150, 44, 40); l([(170, 520), (250, 520), (360, 390), (230, 390), (250, 520)], v, 9); l([(170, 520), (230, 390)], v, 8); l([(400, 520), (356, 350), (320, 340)], v, 9); l([(206, 372), (262, 372)], (50, 40, 36), 14); l([(120, 412), (206, 412)], (70, 66, 64), 8); p(124, 204, 386, 408, (214, 120, 60), 7)
    def janela(l, p, d):
        l([(110, 130), (450, 130), (450, 520), (110, 520), (110, 130)], (120, 84, 50), 11); l([(280, 130), (280, 520)], (120, 84, 50), 8); p(120, 272, 140, 512, (150, 184, 208)); p(288, 442, 140, 512, (150, 184, 208)); l(arco(380, 220, 40), (228, 170, 60), 9); p(350, 410, 196, 250, (236, 190, 90), 9)
        for x, c in ((180, (190, 86, 52)), (370, (168, 70, 46))): l([(x - 34, 530), (x + 34, 530), (x + 24, 600), (x - 24, 600), (x - 34, 530)], c, 8); [l([(x, 526), (x + a, 440 - abs(a) * .4)], (70, 124, 66), 7) for a in (-44, -20, 6, 30, 50)]
    def arvore(l, p, d):
        l([(268, 690), (262, 470), (240, 380)], (110, 74, 48), 14); l([(262, 480), (320, 392)], (110, 74, 48), 10)
        for x, y, q in ((230, 330, 92), (330, 330, 84), (280, 250, 90)): l(arco(x, y, q), (78, 130, 70), 6); p(x - q * .7, x + q * .7, y - q * .7, y + q * .7, (104, 158, 86), 11)
        [l(arco(x, y, 13), (222, 180, 50), 9) for x, y in ((210, 300), (300, 230), (350, 340), (256, 370), (322, 290))]; l([(90, 700), (470, 694)], (120, 100, 70), 7)
    folha('d_varal.png', varal); folha('d_bici.png', bici, (238, 226, 204)); folha('d_janela.png', janela); folha('d_arvore.png', arvore, (232, 236, 238))
xadrez(); desenhos()
def papeis_do_quarto():      # o cartaz do baile e a escala do serviço, com as folgas marcadas de caneta
    r = np.random.default_rng(12); W_, H_ = 840, 1200; im = Image.new('RGB', (W_, H_), (228, 178, 64)); d = ImageDraw.Draw(im); [d.pieslice((W_ / 2 - 1100, 700 - 1100, W_ / 2 + 1100, 700 + 1100), a, a + 9, fill=(214, 92, 48)) for a in range(180, 360, 18)]; d.rectangle((0, 700, W_, H_), fill=(28, 34, 52))
    for i, (x, h) in enumerate(((120, 250), (300, 330), (560, 330), (720, 250))): d.rounded_rectangle((x - 80, 700 - h, x + 80, 720), 10, fill=(28, 34, 52)); [d.ellipse((x - k, 700 - h * f - k, x + k, 700 - h * f + k), fill=(228, 178, 64)) or d.ellipse((x - k * .45, 700 - h * f - k * .45, x + k * .45, 700 - h * f + k * .45), fill=(28, 34, 52)) for f, k in ((.72, 56), (.28, 62))]
    d.text((W_ / 2, 800), 'BAILE DA', font=ImageFont.truetype(MK + 'letras/anton-400-normal.ttf', 130), fill=(240, 232, 208), anchor='mm'); d.text((W_ / 2, 955), 'REPRESA', font=ImageFont.truetype(MK + 'letras/anton-400-normal.ttf', 190), fill=(228, 178, 64), anchor='mm'); d.text((W_ / 2, 1100), 'sábado, até o gelo acabar', font=F(BB, 48), fill=(240, 232, 208), anchor='mm'); a = np.asarray(im).astype(float); a += r.normal(0, 6, a.shape[:2])[..., None]; a[:, 418:423] *= .86; a[598:603] *= .88; Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(S + 'baile.png')
    im = Image.fromarray(np.clip(papel(860, 620, (240, 238, 230)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.text((30, 20), 'ESCALA', font=F(BB, 46), fill=(40, 40, 44)); [d.line((30 + i * 100, 90, 30 + i * 100, 580), fill=(120, 120, 124), width=2) for i in range(9)]; [d.line((30, 90 + j * 98, 830, 90 + j * 98), fill=(120, 120, 124), width=2) for j in range(6)]
    for i, t in enumerate(('', 'S', 'T', 'Q', 'Q', 'S', 'S', 'D')): d.text((80 + i * 100, 139), t, font=F(BB, 40), fill=(40, 40, 44), anchor='mm')
    fo = {(3, 0), (6, 1), (2, 2), (7, 2), (4, 3)}
    for j in range(4):
        d.text((80, 237 + j * 98), f'{j + 1}ª', font=F(BA, 36), fill=(40, 40, 44), anchor='mm')
        for i in range(1, 8): f = (i, j) in fo; d.text((80 + i * 100, 237 + j * 98), 'F' if f else '22/6' if (i + j) % 5 else '14/22', font=F(BB if f else BA, 40 if f else 28), fill=(170, 40, 40) if f else (70, 70, 76), anchor='mm'); f and d.line([(80 + i * 100 + 40 * math.cos(t), 237 + j * 98 + 34 * math.sin(t)) for t in np.linspace(-1, 5.7, 30)], fill=(30, 60, 150), width=5, joint='curve')
    im.save(S + 'escala.png')
def mascaras_do_quintal():      # chão: R pegada de gato e emenda da forma, G mancha, B pingo de tinta. muro do fundo: R cal do gol, G marca de bola
    r = np.random.default_rng(21); from PIL import ImageFilter; W_, H_ = 1700, 2100; k = 500; hd = lambda: Image.new('L', (W_, H_), 0); R_, G_, B_ = hd(), hd(), hd(); d = ImageDraw.Draw(R_); el = lambda dd, x, y, a, b=None, c=255: dd.ellipse(((x - a) * k, (y - (b or a)) * k, (x + a) * k, (y + (b or a)) * k), fill=c)
    p = [(.35, 3.55), (.75, 3.35), (1.2, 3.20), (1.75, 3.22), (2.3, 3.05), (2.75, 2.65), (3.15, 2.15)]; q = np.array(p); t = np.linspace(0, len(p) - 1, 27); X = np.interp(t, range(len(p)), q[:, 0]); Y = np.interp(t, range(len(p)), q[:, 1])
    for i in range(26):
        v = np.array([X[i + 1] - X[i], Y[i + 1] - Y[i]]); v /= np.linalg.norm(v); n = np.array([-v[1], v[0]]); c = np.array([X[i], Y[i]]) + n * .022 * (-1) ** i; el(d, *c, .0105); [el(d, *(c + v * .0165 * math.cos(a) + n * .0165 * math.sin(a)), .0048) for a in (-.85, -.28, .28, .85)]
    e = ImageDraw.Draw(G_); [el(e, r.uniform(1.5, 2.9), r.uniform(.5, 1.4), r.uniform(.02, .10), None, int(r.uniform(60, 150))) for _ in range(16)]; [e.arc(((2.86 - .105) * k, (.62 - .105) * k, (2.86 + .105) * k, (.62 + .105) * k), 0, 360, fill=220, width=7)]; [el(e, r.uniform(.2, 3.2), r.uniform(1.7, 4.1), r.uniform(.03, .16), None, int(r.uniform(30, 90))) for _ in range(22)]; e.line([(x * k, y * k) for x, y in ((.62, .05), (.70, .6), (.95, 1.2), (1.35, 1.75), (1.6, 2.4))], fill=70, width=12)
    b = ImageDraw.Draw(B_); [el(b, 2.0 + r.normal(0, .28), 2.62 + r.normal(0, .22), abs(r.normal(0, .0045)) + .0018, None, int(r.choice([90, 170, 250]))) for _ in range(230)]; b.rectangle((1.62 * k, 2.36 * k, 1.64 * k, 2.78 * k), fill=170); b.rectangle((1.62 * k, 2.36 * k, 1.95 * k, 2.375 * k), fill=170)
    Image.merge('RGB', [m.filter(ImageFilter.GaussianBlur(s)) for m, s in ((R_, 1.6), (G_, 9), (B_, .8))]).transpose(1).save(S + 'chao_quintal.png')
    W_, H_ = 1700, 1150; R_, G_ = Image.new('L', (W_, H_), 0), Image.new('L', (W_, H_), 0); d = ImageDraw.Draw(R_); y = lambda z: (2.3 - z) * k; [d.line([(x0 * k + r.normal(0, 3), y(z0)), (x1 * k + r.normal(0, 3), y(z1))], fill=255, width=34) for x0, z0, x1, z1 in ((.62, .02, .60, 1.78), (.59, 1.77, 2.78, 1.80), (2.78, 1.82, 2.80, .02))]; e = ImageDraw.Draw(G_)
    for _ in range(26): x, z, a = r.uniform(.3, 3.1), r.uniform(.3, 2.1), .105; e.ellipse(((x - a) * k, y(z + a), (x + a) * k, y(z - a)), fill=int(r.uniform(50, 130)))
    Image.merge('RGB', [m.filter(ImageFilter.GaussianBlur(s)) for m, s in ((R_, 2), (G_, 7), (Image.new('L', (W_, H_), 0), 1))]).save(S + 'muro_fundo.png')
papeis_do_quarto(); mascaras_do_quintal()
def planta_no_chao():      # a casa que ele vai fazer, riscada no piso em tamanho de verdade: parede, porta, janela, cama
    r = np.random.default_rng(5); k = 500; im = Image.new('L', (1700, 2100), 0); d = ImageDraw.Draw(im); L = lambda *p: d.line([(x * k + r.normal(0, 1.6), y * k + r.normal(0, 1.6)) for x, y in p], fill=255, width=9)
    L((.22, 1.72), (.95, 1.72)); L((1.75, 1.72), (3.22, 1.72)); L((3.22, 1.70), (3.22, 4.05)); L((.22, 1.70), (.22, 4.05)); L((.10, 4.04), (3.30, 4.04)); a = np.linspace(0, math.pi / 2, 24); d.line([((.95 + .8 * math.cos(t)) * k, (1.72 + .8 * math.sin(t)) * k) for t in a], fill=200, width=4); L((.95, 1.72), (.95, 2.52))
    L((1.92, 2.75), (3.22, 2.75)); L((1.92, 2.75), (1.92, 3.25)); L((.36, 2.62), (1.70, 2.62), (1.70, 3.98), (.36, 3.98), (.36, 2.62)); L((.44, 3.62), (.98, 3.62), (.98, 3.92), (.44, 3.92), (.44, 3.62)); L((1.08, 3.62), (1.62, 3.62), (1.62, 3.92), (1.08, 3.92), (1.08, 3.62))
    f = F(CV, 92)
    for t, x, y in (('cama', 1.02, 3.10), ('banho', 2.62, 3.30), ('cozinha', 2.45, 2.20)):
        q = Image.new('L', (700, 170), 0); ImageDraw.Draw(q).text((350, 85), t, font=f, fill=235, anchor='mm'); q = q.transpose(1); im.paste(255, (int(x * k - 350), int(y * k - 85)), q)
    im.transpose(1).filter(ImageFilter.GaussianBlur(1.1)).save(S + 'planta_chao.png')
def etiqueta_e_calca():      # a fita crepe da caixa que ele nunca abriu; e o molde da calça
    r = np.random.default_rng(9); im = Image.new('RGB', (900, 170), (206, 184, 134)); d = ImageDraw.Draw(im); [d.line((x, 0, x + r.normal(0, 4), 170), fill=tuple(int(v + r.normal(0, 7)) for v in (206, 184, 134)), width=2) for x in range(0, 900, 5)]; d.text((450, 84), 'ABRIR DEPOIS', font=F(CV, 128), fill=(34, 32, 40), anchor='mm'); im.filter(ImageFilter.GaussianBlur(.8)).save(S + 'abrir.png')
    im = Image.new('RGBA', (620, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.polygon([(110, 10), (510, 10), (560, 300), (590, 985), (365, 985), (330, 380), (290, 380), (255, 985), (30, 985), (60, 300)], fill=(60, 80, 110, 255)); im.save(S + 'calca.png')
planta_no_chao(); etiqueta_e_calca()
def pote_e_relogio():
    r = np.random.default_rng(4); im = Image.new('RGB', (760, 270), (214, 194, 146)); d = ImageDraw.Draw(im); [d.line((x, 0, x + r.normal(0, 3), 270), fill=tuple(int(v + r.normal(0, 7)) for v in (214, 194, 146)), width=2) for x in range(0, 760, 5)]; d.text((380, 134), 'TIJOLO', font=F(CV, 210), fill=(38, 58, 120), anchor='mm'); im.save(S + 'tijolo_pote.png')
    im = Image.new('RGB', (600, 600), (236, 232, 216)); d = ImageDraw.Draw(im); d.ellipse((14, 14, 586, 586), outline=(40, 40, 42), width=8)
    for h in range(60): a = h / 60 * 2 * math.pi; d.line([(300 + k * math.sin(a), 300 - k * math.cos(a)) for k in (268, 246 if h % 5 else 228)], fill=(40, 40, 42), width=4 if h % 5 else 9)
    for h in range(1, 13): a = h / 12 * 2 * math.pi; d.text((300 + 188 * math.sin(a), 300 - 188 * math.cos(a)), str(h), font=F(BB, 62), fill=(36, 36, 40), anchor='mm')
    for v, l, w, c in ((2.62, 120, 18, (30, 30, 34)), (37 / 5, 200, 12, (30, 30, 34)), (4.5, 150, 6, (190, 50, 40))): a = v / 12 * 2 * math.pi; d.line([(300 - 24 * math.sin(a), 300 + 24 * math.cos(a)), (300 + l * math.sin(a), 300 - l * math.cos(a))], fill=c, width=w)
    d.ellipse((284, 284, 316, 316), fill=(30, 30, 34)); im.save(S + 'mostrador.png')
pote_e_relogio()
