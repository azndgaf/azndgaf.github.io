#!/usr/bin/env python3
"""Assa a quarta folha do atlas: tex/marcas_cor.webp e marcas_alfa.webp, 2048 x 2048. Em cima, 32 lugares de letreiro (512 x 128); embaixo, as peças das casas e os cartazes do cinema.
Uso: python3 marcas.py PASTA_APOIO (com @fontsource). Arte do Marca: campo/marca/pronto-augusta.txt, casas/, cinema/. Escreve também js/pecas-casas.js, com o lugar de cada peça."""
import sys, os, json, glob, io, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont
A = os.path.dirname(os.path.abspath(__file__)) + '/../'; M = A + '../marca/'; AP = sys.argv[1]
ARQ = dict(lobster='lobster', alfa='alfa-slab-one', shrikhand='shrikhand', monoton='monoton', bungee='bungee', bebas='bebas-neue', abril='abril-fatface', righteous='righteous', anton='anton', limelight='limelight'); TT = {}
def fonte(n, k):
    if n not in TT:
        P = {}
        for parte in ('latin', 'latin-ext'):
            q = [f for f in glob.glob(f'{AP}/node_modules/@fontsource/{ARQ[n]}/files/*-{parte}-400-normal.woff2')]
            if q: f = TTFont(q[0]); f.flavor = None; b = io.BytesIO(); f.save(b); P[parte] = b.getvalue()
        TT[n] = P['latin']
    return ImageFont.truetype(io.BytesIO(TT[n]), k)
LIN = [l.split('|') for l in open(A + 'js/letreiros.js').read().split('const L2 = `')[1].split('`')[0].strip().split('\n')]; assert len(LIN) <= 32, len(LIN)
cor = Image.new('RGB', (2048, 2048)); alfa = Image.new('L', (2048, 2048), 0); S = 2
for i, (ramo, nome, fundo, tinta, f, d) in enumerate(LIN):
    d = int(d); random.seed(nome); W, H = 512 * S, 128 * S; im = Image.new('RGB', (W, H), fundo); g = ImageDraw.Draw(im); t = lambda *q: [v * S for v in q]
    if d == 1: g.rectangle(t(0, 106, 512, 113), fill=tinta); g.rectangle(t(0, 15, 512, 22), fill=tinta)
    if d == 2: g.rectangle(t(10, 10, 502, 118), outline=tinta, width=4 * S); g.rectangle(t(17, 17, 495, 111), outline=tinta, width=3)
    if d == 3: g.polygon(t(0, 0, 92, 0, 56, 128, 0, 128), fill=tinta)
    x0, larg = (100, 396) if d == 3 else (30, 452); maxH = 74 if d == 1 else 88
    def mede(s, k): return g.textbbox((0, 0), s, font=fonte(f, k))
    def cabe(s, h): b = mede(s, 200); return int(200 * min(h * S / (b[3] - b[1]), larg * S / (b[2] - b[0])))
    linhas = [nome]
    if ' ' in nome and (lambda b: larg / (b[2] - b[0]) * (b[3] - b[1]))(mede(nome, 200)) < 46:
        p = nome.split(' '); c = min(range(1, len(p)), key=lambda q: abs(len(' '.join(p[:q])) - len(' '.join(p[q:])))); linhas = [' '.join(p[:c]), ' '.join(p[c:])]
    n = len(linhas)
    for j, s in enumerate(linhas):
        k = cabe(s, (maxH - (8 if n > 1 else 6)) / n); b = mede(s, k); cy = 64 + (0 if n == 1 else (1 if j else -1) * maxH / 4); x = (x0 + larg / 2) * S - (b[0] + b[2]) / 2; y = cy * S - (b[1] + b[3]) / 2
        if d == 4: h = Image.new('RGB', (W, H)); ImageDraw.Draw(h).text((x, y), s, font=fonte(f, k), fill=tinta); h = h.filter(ImageFilter.GaussianBlur(12)); im = Image.blend(im, Image.composite(Image.new('RGB', (W, H), tinta), im, h.convert('L').point(lambda v: min(255, v * 2))), .8); g = ImageDraw.Draw(im)
        g.text((x, y), s, font=fonte(f, k), fill=tinta)
    u = Image.new('L', (W, H)); q = ImageDraw.Draw(u)
    for _ in range(26): x, y = random.randrange(W), random.randrange(H); q.rectangle((x, y, x + random.randrange(20, 120), y + random.randrange(1, 5)), fill=18)
    for _ in range(9): x = random.randrange(W); q.rectangle((x, 0, x + random.randrange(5, 22), random.randrange(80, 230)), fill=22)
    im = Image.composite(Image.new('RGB', (W, H)), im, u.filter(ImageFilter.GaussianBlur(3))).resize((512, 128), Image.LANCZOS); cor.paste(im, (i % 4 * 512, i // 4 * 128)); alfa.paste(255, (i % 4 * 512, i // 4 * 128, i % 4 * 512 + 512, i // 4 * 128 + 128))
# peças: cada uma na sua medida, no máximo 0,54 ponto por milímetro
J = json.load(open(M + 'casas/casas.json')); FO = {k: Image.open(M + v['cor']).convert('RGBA') for k, v in J['atlas'].items()}; L = []
for p in J['pecas']:
    if p['id'] in ('faixa-cida', 'faixa-junina'): continue
    im = FO[p['atlas']]; w, h = im.size; u0, v0, u1, v1 = p['uv']; c = im.crop((round(u0 * w), round((1 - v1) * h), round(u1 * w), round((1 - v0) * h))); k = .16 if p["mm"][0] > 2000 else .27 if max(p["mm"]) >= 700 else .54; L.append((p['id'], c, p['mm'], k, p))
for i in range(1, 6): L.append((f'cartaz-{i}', Image.open(M + f'cinema/cartaz-{i}.webp').convert('RGBA'), [700, 1000], .24, dict(casa='cinema', onde='quadro do cinema', altura_do_centro_m=1.6, materia='papel')))
L.sort(key=lambda q: -q[2][1] * q[3]); x, y, fila, sai = 4, 1028, 0, {}
for id_, c, mm, k, p in L:
    w, h = max(8, round(mm[0] * k)), max(8, round(mm[1] * k))
    if x + w + 4 > 2048: x = 4; y += fila + 6; fila = 0
    assert y + h < 2046, 'não cabe ' + id_
    r = c.resize((w, h), Image.LANCZOS); fundo = Image.new('RGBA', (w, h)); a = r.getchannel('A')
    # cor escorrida para fora do recorte: sem isso a borda da peça sai com fio escuro ao longe
    b = Image.new('RGB', (w, h)); b.paste(r.convert('RGB'), mask=a); m2 = a
    for _ in range(4): v = b.filter(ImageFilter.MaxFilter(3)); mv = m2.filter(ImageFilter.MaxFilter(3)); b = Image.composite(b, v, m2.point(lambda q: 255 if q > 40 else 0)); m2 = mv
    cor.paste(b, (x, y)); alfa.paste(a, (x, y)); sai[id_] = dict(uv=[round(x / 2048, 5), round(1 - (y + h) / 2048, 5), round((x + w) / 2048, 5), round(1 - y / 2048, 5)], mm=mm, casa=p['casa'], onde=p['onde'], y=p['altura_do_centro_m'], materia=p['materia']); x += w + 6; fila = max(fila, h)
cor.save(A + 'tex/marcas_cor.webp', quality=88); alfa.save(A + 'tex/marcas_alfa.webp', quality=85)
open(A + 'js/pecas-casas.js', 'w').write('// Gerado por ferramentas/marcas.py: onde está cada peça do Marca na folha 3 do atlas. uv: u0, v0, u1, v1; mm: largura e altura. Arte: campo/marca/casas e campo/marca/cinema\nexport const PECAS = ' + json.dumps(sai, ensure_ascii=False, separators=(',', ':')) + ';\n'); print(len(LIN), 'letreiros,', len(sai), 'peças, até a linha', y + fila)
