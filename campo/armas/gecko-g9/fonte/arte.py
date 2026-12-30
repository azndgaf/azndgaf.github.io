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
def gato(S=1200, esp=1.0): # gato de rua doido, a traço de quina viva: orelha rasgada, um olho arregalado e o outro cortado de cicatriz, sorriso torto com presa
    from shapely.geometry import Polygon, LineString, Point; from shapely.ops import unary_union
    w = 5.0 * esp; L = lambda *p, w=w: LineString(p).buffer(w / 2, join_style=2, cap_style=2, mitre_limit=2.6); g = []
    cara = Polygon([(25, 37), (15, 7), (40.5, 23), (50, 21.5), (59.5, 23), (85, 7), (81.6, 17.2), (74.4, 18.6), (79.6, 24.6), (75, 37), (81, 48), (95.5, 52.5), (83.5, 58), (92, 67), (78.5, 68.5), (70, 82), (58.5, 90.5), (50, 93), (41.5, 90.5), (30, 82), (21.5, 68.5), (8, 67), (16.5, 58), (4.5, 52.5), (19, 48)])
    g.append(cara.difference(cara.buffer(-w, join_style=2, mitre_limit=3)))
    c = Point(36.4, 50).buffer(12.4, 48); g += [c.difference(c.buffer(-3.9 * esp, 48)), Point(38.6, 47.8).buffer(3.6 * esp, 32)]
    o = Polygon([(55.5, 46.4), (76, 42.6), (73.6, 53.0), (66, 57.2), (58.4, 54.6)]); g += [o.difference(o.buffer(-3.3 * esp, join_style=2)), Point(65.6, 49.4).buffer(2.5 * esp, 24), L((62.6, 31.5), (65.2, 38.2), w=3.4 * esp), L((70.8, 60.4), (73.4, 66.6), w=3.4 * esp)]
    g.append(Polygon([(45.4, 63.2), (55, 63.2), (50.2, 69)]))
    b = Polygon([(31.5, 70.4), (40.5, 74.6), (50.2, 73.8), (60, 74.6), (69.6, 69), (64.6, 78), (56, 83.2), (44.4, 83.2), (36.6, 79)]); g += [b.difference(b.buffer(-2.6 * esp, join_style=2, mitre_limit=2)), L((44.8, 74), (44.8, 83), w=2.2 * esp), L((55.2, 74), (55.2, 83), w=2.2 * esp), Polygon([(58.6, 74.2), (65.8, 71), (62.6, 84.6)])]
    g = unary_union(g); Q = 4 if S < 700 else 2; im = Image.new('L', (S * Q, S * Q), 0); d = ImageDraw.Draw(im); k = S * Q / 100
    for p in getattr(g, 'geoms', [g]):
        d.polygon([(x * k, y * k) for x, y in p.exterior.coords], fill=255)
    for p in getattr(g, 'geoms', [g]):
        for r in p.interiors:
            d.polygon([(x * k, y * k) for x, y in r.coords], fill=0)
            for q in getattr(g, 'geoms', [g]):
                if q is not p and Polygon(r).contains(q): d.polygon([(x * k, y * k) for x, y in q.exterior.coords], fill=255); [d.polygon([(x * k, y * k) for x, y in s.coords], fill=0) for s in q.interiors]
    return im.resize((S, S), Image.LANCZOS)
def pata(S=900): # patinha do fundo do carregador
    im = Image.new('L', (S * 2, S * 2), 0); d = ImageDraw.Draw(im); k = S * 2 / 50
    p = curva([(25, 25.5), (31.5, 28), (36, 34.5), (34, 40.5), (28.5, 40.2), (25, 38.8), (21.5, 40.2), (16, 40.5), (14, 34.5), (18.5, 28), (25, 25.5)], 20); d.polygon([(x * k, y * k) for x, y in p], fill=255)
    for x, y, a in ((11, 24, -24), (20, 15.5, -8), (30, 15.5, 8), (39, 24, 24)):
        t = Image.new('L', (int(14 * k), int(14 * k)), 0); ImageDraw.Draw(t).ellipse([3.6 * k, 2 * k, 10.4 * k, 12 * k], fill=255); t = t.rotate(-a, resample=3); im.paste(255, (int((x - 7) * k), int((y - 7) * k)), t)
    return im.resize((S, S), Image.LANCZOS)
def texto(linhas, w, h, esc=30): # linhas: (texto, fonte, altura mm, x, y do topo) em mm
    im = Image.new('L', (int(w * esc), int(h * esc)), 0); d = ImageDraw.Draw(im)
    for t, f, s, x, y in linhas: d.text((x * esc, y * esc), t, font=fonte(f, int(s * esc)), fill=255)
    return im
MARCA = 'chakra-petch-600'
def letreiro(): # lado esquerdo do ferrolho, a laser: gato de 6 mm, GATTOLOCCO, V9. Janela de 66 x 8 mm
    e = 64; im = Image.new('L', (66 * e, 8 * e), 0); d = ImageDraw.Draw(im); g = gato(int(6.8 * e), 1.12); im.paste(g, (int(.3 * e), int(.5 * e)), g); f = fonte(MARCA, int(5.2 * e)); x = 9.6 * e
    for c in 'GATTOLOCCO': d.text((x, 4.0 * e), c, font=f, fill=255, anchor='lm'); x += f.getlength(c) + .42 * e
    x += 7.2 * e
    for c in 'V9': d.text((x, 4.0 * e), c, font=f, fill=255, anchor='lm'); x += f.getlength(c) + .42 * e
    return im
def letreiro_dir(): e = 64; im = Image.new('L', (42 * e, 5 * e), 0); ImageDraw.Draw(im).text((21 * e, 2.5 * e), '9 mm  ·  FEITA PARA CORRER', font=fonte(MARCA, int(2.5 * e)), fill=255, anchor='mm'); return im
def placa(): e = 64; im = Image.new('L', (17 * e, 4.6.__trunc__() * e + 38), 0); d = ImageDraw.Draw(im); d.text((8.5 * e, 1.55 * e), 'GL  V9 · 040918', font=fonte(MARCA, int(1.75 * e)), fill=255, anchor='mm'); d.text((8.5 * e, 3.35 * e), 'SÃO PAULO  BRASIL', font=fonte(MARCA, int(1.0 * e)), fill=255, anchor='mm'); return im   # número de série
def provas(): # carimbos de fábrica no cano: patinha, círculo do gato, lote
    e = 64; im = Image.new('L', (13 * e, 3 * e), 0); d = ImageDraw.Draw(im); a = pata(int(2.3 * e)); im.paste(a, (int(.3 * e), int(.35 * e)), a); d.ellipse((3.3 * e, .4 * e, 5.5 * e, 2.6 * e), outline=255, width=9); d.text((4.4 * e, 1.5 * e), 'GL', font=fonte(MARCA, int(1.05 * e)), fill=255, anchor='mm'); d.text((9.5 * e, 1.5 * e), '9 mm  26', font=fonte(MARCA, int(1.5 * e)), fill=255, anchor='mm'); return im
def digital(S=512, seed=1): # presilha: crista de dedo
    rng = np.random.default_rng(seed); y, x = np.mgrid[-1:1:S*1j, -1:1:S*1j]; cx, cy = .12, .1
    a = np.arctan2(y - cy, x - cx); f = np.hypot((x - cx) * 1.25, (y - cy) * .92) + .10 * np.sin(a * 2 + .6) + .16 * np.exp(-((x + .45) ** 2 + (y - .6) ** 2) * 6)
    n = np.asarray(Image.fromarray((rng.random((9, 9)) * 255).astype('uint8')).resize((S, S), 3), np.float32) / 255
    r = .5 + .5 * np.cos((f + .05 * n) * 2 * np.pi * 13.5); m = np.clip((1 - np.hypot(x / .78, y / .98)) * 5, 0, 1); q = np.clip(n * 2.1 - .35, 0, 1); return (np.clip(r * 1.6 - .5, 0, 1) * m * q).astype(np.float32)
