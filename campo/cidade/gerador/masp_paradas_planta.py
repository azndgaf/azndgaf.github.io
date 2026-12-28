# desenha dados/planta-masp-paradas.png: quarta 12h30, quarta 18h e domingo 14h
import json, sys
from PIL import Image, ImageDraw, ImageFont
D = '../dados/' if not __import__('os').path.isdir('dados') else 'dados/'; J = json.load(open(D+'masp-paradas.json')); M = json.load(open(D+'masp-mobiliario.json')); A = json.load(open(D+'masp-arvores.json'))['arvores']
K = 12; X0, X1, Z0, Z1 = -112, 75, -27, 52; W, H = (X1-X0)*K, (Z1-Z0)*K; F = lambda n, b=0: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), n)
COR = {'sinal': '#d9a400', 'ponto_de_onibus': '#1f6fd1', 'fila': '#c2185b', 'camelo': '#e2641b', 'banca': '#8a4fd0', 'banco': '#0f8f6a', 'mureta': '#0f8f6a', 'roda': '#30343b', 'encostado': '#8b5a2b', 'servico': '#103a8c', 'turistas': '#d1366f', 'porta_de_escritorio': '#4c5a6b', 'porta_de_cafe': '#4c5a6b', 'entregadores': '#b8860b', 'artista_de_rua': '#a3123a'}
NOME = {'sinal': 'sinal (máximo)', 'ponto_de_onibus': 'ônibus', 'fila': 'fila do museu', 'camelo': 'camelô', 'banca': 'banca', 'banco': 'sentado', 'roda': 'roda', 'encostado': 'encostado', 'servico': 'em serviço', 'turistas': 'foto', 'porta_de_escritorio': 'porta', 'entregadores': 'entregador', 'artista_de_rua': 'artista'}
im = Image.new('RGB', (W, (H+70)*3+50), 'white'); d = ImageDraw.Draw(im)
for i, (t, dia, h) in enumerate([('Quarta, 12h', 'quarta', 12), ('Quarta, 18h', 'quarta', 18), ('Domingo, 14h, avenida aberta', 'domingo', 14)]):
    oy = i*(H+70)+60; p = lambda x, z: ((x-X0)*K, oy+(z-Z0)*K); R = lambda a, b, c, e, cor, **k: d.rectangle([*p(a, b), *p(c, e)], fill=cor, **k)
    R(X0, Z0, X1, Z1, '#ece9e2'); R(X0, -13.8, X1, 13.8, '#cfd1d4' if dia != 'domingo' else '#e3dccb'); R(X0, -1.9, X1, 1.9, '#d98f7f'); R(-45, Z0, X1, -24.6, '#b9d3a6'); R(-41, 24, 39, 51.5, '#dcd5c8')
    R(-59, 13.8, -46, Z1, '#e0dfda'); R(39, 13.8, 51, Z1, '#cfd1d4')
    for f in M['faixas']:
        for q in range(-13, 14, 2): R(f['x']-2, q-.45, f['x']+2, q+.45, '#ffffff')
    for x in (-37, 37): R(x-1.98, 24.32, x+1.98, 38.68, '#9fc0c4')
    for x in (-26, -10, 8, 24): R(x-1.5, 25.4, x+1.5, 25.95, '#a79f91')
    for a in A:
        if abs(a['z']) < 24.5: x, y = p(a['x'], a['z']); d.ellipse([x-5, y-5, x+5, y+5], fill='#5b8a45')
    for m in M['pecas']:
        if m['tipo'] in ('banca', 'ponto', 'base_policia'): R(m['x']-1.6, m['z']-.8, m['x']+1.6, m['z']+.8, '#a9adb3')
    n = 0
    for q in J['paradas']:
        k = q['por_hora'][dia][h]; n += k if q.get('cria', True) else 0
        for x, z, ux, uz, c in q['vagas'][:k]:
            X, Y = p(x, z); r = 5; cor = COR[q['tipo']]; d.line([X, Y, X+ux*12, Y+uz*12], fill=cor, width=2); (d.rectangle if c.startswith('sentado') else d.ellipse)([X-r, Y-r, X+r, Y+r], fill=cor)
    d.text((14, oy-48), f'{t}: {n} pessoas paradas, fora quem espera o sinal', font=F(30, 1), fill='#222')
    d.text((14, oy+8), 'Trianon', font=F(20), fill='#46603a')
x = 14; y = (H+70)*3+12
for k, v in NOME.items(): d.ellipse([x, y+4, x+14, y+18], fill=COR[k]); d.text((x+20, y), v, font=F(19), fill='#222'); x += 36+d.textlength(v, font=F(19))
im.save(D+'planta-masp-paradas.png'); print(im.size)
