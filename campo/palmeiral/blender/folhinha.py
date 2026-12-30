# A folhinha da cozinha: paisagem nossa, sem nome de loja nem ano. No depois, um dia tem um círculo vermelho e os sete seguintes um risco: é a única pista do dia em que ela chegou.
from papel import *; import math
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
