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
