#!/usr/bin/env python3
"""Desenha a ficha dos prédios que mais aparecem, de dia e de noite, para conferir com o olho. Escreve ../dados/planta-masp-predios.jpg"""
import json, random
from PIL import Image, ImageDraw, ImageFont
D = json.load(open('../dados/masp-predios.json')); S = 9; ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
hx = lambda c, k=1: tuple(max(0, min(255, round(int(c[i:i+2], 16)*k))) for i in (1, 3, 5)); mx = lambda a, b, t: tuple(round(x+(y-x)*t) for x, y in zip(a, b))
def fachada(p, noite):
    f = max(p['faces'], key=lambda f: (f['frente'], f['larg'])); H = p['altura_oficial'] if p['lista'] == 'novo' else p['altura_obra']; W = f['larg']; im = Image.new('RGB', (int(W*S)+20, int((H+9)*S)), '#171b2c' if noite else '#b9cfe2'); d = ImageDraw.Draw(im); R = random.Random(1); k0 = .24 if noite else 1
    X = lambda u: 10+u*S; Y = lambda y: im.height-y*S
    def q(u0, y0, u1, y1, c): 
        a = [X(min(u0, u1)), Y(max(y0, y1)), X(max(u0, u1)), Y(min(y0, y1))]; d.rectangle(a, fill=c)
    base = hx(p['cor']); q(0, 0, W, H, hx(p['cor'], k0*.98)); q(0, .2, W, p['terreo']-.5, (hx('#ffd9a0', .8) if noite else hx('#3a3d40'))); [q(u, .2, u+.5, p['terreo']-.5, hx(p['cor'], k0*.8)) for u in range(0, int(W), 5)]
    for t in p['topo']:
        if t['t'] == 'casa_de_maquinas': a = t['tam']; q(W/2-a[0]/2, H, W/2+a[0]/2, H+a[1], hx(p['cor'], .85*k0)); top = H+a[1]
        if t['t'] == 'caixa_dagua': a = t['tam']; q(W/2-a[0]/2, top, W/2+a[0]/2, top+a[1], hx(p['cor'], .72*k0)); d.line([X(W/2), Y(top+a[1]), X(W/2), Y(top+a[1]+3)], fill='#333333')
        if t['t'] == 'antena_coletiva': d.line([X(W*.2), Y(H), X(W*.2), Y(H+t['alt'])], fill='#333333')
    for a, (jan, luz) in enumerate(zip(f['janelas'], f['luz'])):
        y = p['terreo']+a*p['piso_a_piso']; k = 1+p['desvio_andar'][a]; q(0, y, W, y+p['piso_a_piso'], hx(p['cor'], k*k0)); lj = {'mais clara': 1.14, 'igual': .93, 'mais escura': .78}[p['cor_faixa']]; q(0, y-.12, W, y+.16, hx(p['cor'], k*k0*lj)); u = 0
        for c, fn, w, l in zip(jan, f['func'], f['col'], luz):
            vw, vh, pe = D['vaos'][fn]; 
            if c != 'x' and vw:
                vw = min(vw, w-.12); a0 = u+(w-vw)/2; y0 = y+pe; g = {'0': (15, 18, 26) if noite else (52, 62, 72), '1': (255, 205, 130), '2': (215, 232, 245), '3': (110, 140, 215)}[luz and l if noite else '0']
                if c in 'vmrt': q(a0, y0, a0+vw, y0+vh, mx(g, (0, 0, 0), .35 if not noite else .1))
                else: q(a0, y0, a0+vw, y0+vh, g)
                cl = lambda c_: mx(hx(c_, .3), g, .6) if noite and l != '0' else mx(hx(c_, .28 if noite else 1), g, .42)
                if c in 'ck': q(a0+.05, y0+.05, a0+vw*(.45 if a % 2 else .9), y0+vh-.05, cl('#d6d0c2' if c == 'c' else R.choice(['#b4886a', '#7f8f8a', '#a9a27c'])))
                if c in 'pP': q(a0, y0+(vh*.5 if c == 'p' else 0), a0+vw, y0+vh, cl('#cfcabd'))
                if c == 'a': q(a0+vw*.5, y0, a0+vw, y0+vh, (8, 9, 11))
                if c == 'j': q(a0, y0, a0+vw, y0+vh, cl('#b9b7a9'))
                if c == 'o': q(a0, y0, a0+vw, y0+vh, hx('#5b5f60', k0))
                if c == 'g': q(a0+.1, y0-.42, a0+.8, y0+.02, hx('#d9d8d2', k0))
                if c == 'e': q(a0+.2, y0-.7, a0+1.0, y0-.12, hx('#e0dfda', k0)); q(a0+.55, y, a0+.6, y0-.7, hx(p['cor'], k0*.75))
                if c == 'E': d.line([X(a0+vw/3), Y(y0), X(a0+vw/3), Y(y0+vh)], fill=hx('#c9c9c5', k0)); d.line([X(a0+vw*2/3), Y(y0), X(a0+vw*2/3), Y(y0+vh)], fill=hx('#c9c9c5', k0))
                if fn == 'V': q(a0-.05, y+.05, a0+vw+.05, y+1.05, hx(p['cor'], k*k0*1.07)) if p['decada'] < 1995 else q(a0-.05, y+.05, a0+vw+.05, y+1.05, mx(g, hx('#9fb6bb', k0), .6))
                if c == 'm': q(a0+.2, y+1.0, a0+1, y+1.7, hx('#4b6b3c', k0))
                if c == 'r': [q(a0+.3+i*.5, y+1.1, a0+.7+i*.5, y+1.8, hx(R.choice(['#e8e4da', '#4d6fa0', '#b04a3c', '#d6b84a']), k0)) for i in range(4)]
                if c == 'b': q(a0, y0+.27, a0+vw, y0+.3, hx('#bbbbbb', k0))
            u += w
    d.text((12, 6), f"{p['ordem']}  {p.get('id', p.get('i'))}  {p['tipo']}  {p['decada']}", fill='#fff' if noite else '#111', font=ft); return im
L = sorted((p for p in D['predios'] if p['altura_obra'] > 20), key=lambda p: p['ordem'])[:18]; A = [[fachada(p, n) for p in L] for n in (0, 1)]
fil = []; 
for lote in (A[0][:9], A[0][9:], A[1][:9]): 
    w, h = sum(i.width+14 for i in lote), max(i.height for i in lote); t = Image.new('RGB', (w, h), '#e9e6df'); x = 0
    for i in lote: t.paste(i, (x, h-i.height)); x += i.width+14
    fil.append(t.resize((2600, round(h*2600/w)), 3))
o = Image.new('RGB', (2600, sum(f.height+16 for f in fil)+34), '#e9e6df'); y = 0
for f in fil: o.paste(f, (0, y)); y += f.height+16
ImageDraw.Draw(o).text((12, y+4), 'Desenho de conferência da ficha, face principal. Altura: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0, e © colaboradores do OpenStreetMap, ODbL. Fachada: criação nossa.', fill='#222', font=ft); o.save('../dados/planta-masp-predios.jpg', quality=86); print(o.size)
