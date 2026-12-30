"""Desenhos chapados que viram gravação, adesivo e risco: lagartixa, letreiros, digital."""
import numpy as np, subprocess, io, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
R = Path(__file__).resolve().parents[4]; FT = R / 'campo/marca/letras'
def fonte(n, s): return ImageFont.truetype(str(next(FT.glob(n + '*'))), s)
def curva(p, n=40):
    p = [p[0]] + list(p) + [p[-1]]; o = []
    for i in range(1, len(p) - 2):
        a, b, c, d = map(np.array, p[i-1:i+3])
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2*b + (c-a)*t + (2*a-5*b+4*c-d)*t*t + (3*b-a-3*c+d)*t**3))
    return np.array(o + [p[-2]])
def lagartixa(S=1200): # vista de cima, corpo em S, dedo redondo, rabo enrolado
    im = Image.new('L', (S, S), 0); d = ImageDraw.Draw(im); k = S / 100
    def traco(p, w): 
        q = curva(p); W = np.interp(np.linspace(0, 1, len(q)), np.linspace(0, 1, len(w)), w)
        for (x, y), r in zip(q, W): d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=255)
    traco([(61, 14), (57, 26), (47, 38), (46, 50), (54, 61), (55, 70), (46, 80), (33, 84), (22, 78), (20, 67), (27, 60), (34, 63), (34, 69)], [5.4, 4.6, 6.6, 7.2, 6.8, 5.2, 3.8, 3.1, 2.6, 2.1, 1.7, 1.3, 1.0])
    d.polygon([(x * k, y * k) for x, y in curva([(55, 21), (53.5, 13), (57, 6.5), (63.5, 3.5), (69, 7.5), (69.5, 14), (65.5, 21), (60, 25), (55, 21)], 12)], fill=255)
    for p, m in (([(53, 31), (68, 30), (75, 38)], (75, 38, 60)), ([(48, 35), (34, 29), (27, 20)], (27, 20, 235)), ([(55, 57), (69, 60), (72, 71)], (72, 71, 75)), ([(47, 55), (33, 50), (25, 43)], (25, 43, 200))):
        traco(p, [3.4, 2.7, 2.1]); x, y, a = m
        for j in range(-2, 3):
            t = math.radians(a + j * 33); ex, ey = x + 7.4 * math.cos(t), y + 7.4 * math.sin(t); traco([(x, y), ((x + ex) / 2, (y + ey) / 2), (ex, ey)], [1.5, 1.0, 1.1]); r = 1.95; d.ellipse([(ex - r) * k, (ey - r) * k, (ex + r) * k, (ey + r) * k], fill=255)
    for x, y in ((57.3, 12), (66.2, 12.6)): d.ellipse([(x - 1.5) * k, (y - 1.5) * k, (x + 1.5) * k, (y + 1.5) * k], fill=0)
    return im
def texto(linhas, w, h, esc=30): # linhas: (texto, fonte, altura mm, x, y do topo) em mm
    im = Image.new('L', (int(w * esc), int(h * esc)), 0); d = ImageDraw.Draw(im)
    for t, f, s, x, y in linhas: d.text((x * esc, y * esc), t, font=fonte(f, int(s * esc)), fill=255)
    return im
def letreiro(): # gravação a laser, pequena: lagartixa, GECKO G9
    im = texto([('GECKO G9', 'goldman-700', 4.6, 8.6, .55)], 40, 7, 64); l = lagartixa(1200).rotate(38, resample=3).resize((448, 448), 3); im.paste(l, (0, 0), l); return im
def letreiro_dir(): return texto([('INDÚSTRIA PAULISTANA', 'barlow-condensed-700', 2.3, .3, .1), ('SÃO PAULO  BRASIL', 'barlow-condensed-700', 2.3, .3, 2.7)], 22, 6, 64)
def plaqueta(raspada=True):
    im = texto([('SP 40918 C', 'electrolize', 3.0, 1.6, -.1)], 21, 3.6, 60); a = np.asarray(im, np.float32) / 255; rng = random.Random(9); r = Image.new('L', im.size, 0); d = ImageDraw.Draw(r)
    for i in range(150): x = rng.gauss(780, 210); y = rng.uniform(-20, 240); L = rng.uniform(80, 420); t = rng.gauss(.10, .10) + (.5 if i % 9 == 0 else 0); d.line([(x - L/2 * math.cos(t), y - L/2 * math.sin(t)), (x + L/2 * math.cos(t), y + L/2 * math.sin(t))], fill=rng.randint(90, 255), width=rng.randint(1, 6))
    r = np.asarray(r.filter(ImageFilter.GaussianBlur(.7)), np.float32) / 255; return a * (1 - np.clip(np.asarray(Image.fromarray((r * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(9)), np.float32) / 255 * 1.9, 0, .93)) , r
def digital(S=512, seed=1): # presilha: crista de dedo
    rng = np.random.default_rng(seed); y, x = np.mgrid[-1:1:S*1j, -1:1:S*1j]; cx, cy = .12, .1
    a = np.arctan2(y - cy, x - cx); f = np.hypot((x - cx) * 1.25, (y - cy) * .92) + .10 * np.sin(a * 2 + .6) + .16 * np.exp(-((x + .45) ** 2 + (y - .6) ** 2) * 6)
    n = np.asarray(Image.fromarray((rng.random((9, 9)) * 255).astype('uint8')).resize((S, S), 3), np.float32) / 255
    r = .5 + .5 * np.cos((f + .05 * n) * 2 * np.pi * 13.5); m = np.clip((1 - np.hypot(x / .78, y / .98)) * 5, 0, 1); q = np.clip(n * 2.1 - .35, 0, 1); return (np.clip(r * 1.6 - .5, 0, 1) * m * q).astype(np.float32)
def svg(p, w): return Image.open(io.BytesIO(subprocess.run(['rsvg-convert', '-w', str(w), str(R / p)], capture_output=True, check=True).stdout)).convert('RGBA')
