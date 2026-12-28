#!/usr/bin/env python3
"""Desenha ../dados/planta-masp-mobiliario.jpg, para conferir com o olho."""
import json, math
from PIL import Image, ImageDraw, ImageFont
M = json.load(open('../dados/masp-mobiliario.json')); A = json.load(open('../dados/masp-arvores.json')); O = json.load(open('../../obra/dados/masp.json'))
S = 10; X0, X1, Z0, Z1 = -114, 120, -62, 62; W, H = (X1-X0)*S, (Z1-Z0)*S+150
im = Image.new('RGB', (W, H), '#d9d5ca'); d = ImageDraw.Draw(im, 'RGBA'); f = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n)
p = lambda x, z: ((x-X0)*S, (z-Z0)*S); q = lambda a, b, c, e, k: d.rectangle([*p(a, c), *p(b, e)], fill=k)
q(X0, X1, -13.8, 13.8, '#8b8b8d'); [q(a, b, c, e, '#8b8b8d') for a, b, c, e in ((-59, -46, Z0, Z1), (39, 51, 0, Z1), (120.5, 133, Z0, Z1))]; q(-45, 118, Z0, -24.6, '#a9b996'); q(-66+66-114, 120, -1.2, 1.2, '#b5493c')
for a, b in ((-66, -39),): q(a, b, -1.2, 1.2, '#8b8b8d')
for F in M['faixas']: [q(F['x']-2, F['x']+2, z, z+.5, '#fff') for z in [i*1.0-13.5 for i in range(28)]]
for l in O['lotes']:
    if l['id'] in ('masp', 'trianon') or l['frente'][0][0] > 119 and l['frente'][1][0] > 119: continue
    x0, x1 = sorted(v[0] for v in l['frente']); z = l['frente'][0][1]; z1 = z+(l['fundo'] if z > 0 else -l['fundo']); q(max(x0, X0), min(x1, X1), max(min(z, z1), Z0), min(max(z, z1), Z1), '#8f9bab'); d.text(p(x0+1, z+(2 if z > 0 else -4)), l['id'][1:], fill='#111', font=f(20))
q(-35, 35, 17, 47, '#c7a19a'); d.text(p(-6, 30), 'MASP', fill='#111', font=f(30))
for t in A['arvores']:
    r = t['copa_m']/2; x, z = p(t['x'], t['z']); k = dict(jequitiba='#1f5c2a55', sapopemba='#2b6d3155', jatoba='#3a7a3355', cedro='#5a7f2f55', canela='#4c8f4666', seafortia='#8fae3a88', jussara='#7aa03a88', jeriva='#c2a02aaa', arbusto='#24482a77').get(t['especie'], '#2f9a4499'); d.ellipse([x-r*S, z-r*S, x+r*S, z+r*S], fill=k, outline='#1d3d22aa'); d.ellipse([x-2, z-2, x+2, z+2], fill='#3a2412')
COR = dict(mastro='#ff8c00', poste='#ffe600', poste_parque='#ffb', totem_semaforo='#e00000', totem_rua='#000', placa='#fff', lixeira='#0057d9', banca='#7a00a8', ponto='#00a7c7', camera='#ff00c8', estatua='#666', base_policia='#003a8c', bicicleta='#00a060')
for c in M['pecas']:
    x, z = p(c['x'], c['z']); k = COR.get(c['tipo'], '#964b00'); r = dict(mastro=11, poste=7, totem_semaforo=6, totem_rua=7).get(c['tipo'], 5)
    if 'tam' in c: a, b = c['tam'][0]*S/2, c['tam'][1]*S/2; d.rectangle([x-a, z-b, x+a, z+b], fill=k, outline='#000')
    else: d.ellipse([x-r, z-r, x+r, z+r], fill=k, outline='#000')
for g in M['portoes_do_parque']['itens']: q(g['x']-3, g['x']+3, g['z']-.3, g['z']+.3, '#ff3b00')
x = 20
for n, k in {**COR, 'outras': '#964b00'}.items(): d.ellipse([x, H-118, x+20, H-98], fill=k, outline='#000'); d.text((x+26, H-121), n, fill='#111', font=f(20)); x += 48+len(n)*12
d.text((20, H-70), 'Paulista 1480 a 1640. Direita = Consolação (x+), baixo = Bela Vista (z+). 10 px = 1 m. GeoSampa/Prefeitura de SP, CC BY-SA 4.0; © colaboradores do OpenStreetMap, ODbL.', fill='#111', font=f(22))
im.save('../dados/planta-masp-mobiliario.jpg', quality=88)
