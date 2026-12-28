# Escreve as quatro lousas de cavalete nas casas 28 a 31 de tex/miudos_*.webp (texto e desenho nossos; letra Bebas Neue, OFL). Uso: python3 lousa.py bebas.ttf
import os, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = os.path.dirname(os.path.abspath(__file__)) + '/../tex/'; cor = Image.open(T + 'miudos_cor.webp').convert('RGB'); alfa = Image.open(T + 'miudos_alfa.webp').convert('L'); assert cor.width == 2048 and cor.height >= 256, cor.size
L = [[('PRATO', '#f0ead8'), ('FEITO', '#f0ead8'), ('R$ 24', '#f2c14e'), ('COM SUCO', '#c8d8c0')], [('HOJE', '#f2c14e'), ('FEIJOADA', '#f0ead8'), ('E CAIPIRINHA', '#c8d8c0'), ('ATÉ 16H', '#e08a6a')], [('CAFÉ', '#f0ead8'), ('+ PÃO NA', '#c8d8c0'), ('CHAPA', '#c8d8c0'), ('R$ 11', '#f2c14e')], [('LITRÃO', '#f2c14e'), ('GELADO', '#f0ead8'), ('FIADO SÓ', '#e08a6a'), ('AMANHÃ', '#e08a6a')]]
for i, ls in enumerate(L):
    random.seed(i); S = 4; im = Image.new('RGB', (128 * S, 128 * S), (30, 38, 34)); g = ImageDraw.Draw(im)
    for _ in range(60): x, y = random.randrange(512), random.randrange(512); g.line([(x, y), (x + random.randrange(-160, 160), y + random.randrange(-30, 30))], fill=tuple([34 + random.randrange(10)] * 3), width=random.randrange(3, 18))
    im = im.filter(ImageFilter.GaussianBlur(5)); g = ImageDraw.Draw(im); y = 26
    for t, c in ls:
        k = 118
        while True:
            f = ImageFont.truetype(sys.argv[1], k); b = g.textbbox((0, 0), t, font=f)
            if b[2] - b[0] < 448: break
            k -= 4
        g.text((256 - (b[2] - b[0]) / 2 + random.randrange(-8, 8), y - b[1]), t, font=f, fill=c); y += b[3] - b[1] + 24
    p = im.load()
    for _ in range(9000): x, y2 = random.randrange(512), random.randrange(512); p[x, y2] = tuple(int(v * .6) for v in p[x, y2])
    x0, y0 = (28 + i) % 16 * 128, (28 + i) // 16 * 128; cor.paste(im.resize((128, 128), Image.LANCZOS), (x0, y0)); alfa.paste(255, (x0, y0, x0 + 128, y0 + 128))
cor.save(T + 'miudos_cor.webp', quality=90); alfa.save(T + 'miudos_alfa.webp', lossless=True)
