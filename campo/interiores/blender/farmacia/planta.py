# Desenha a planta com as medidas de medidas.py. python3 planta.py SAIDA.png
import sys, os; from PIL import Image, ImageDraw, ImageFont; from medidas import *
AQ = os.path.dirname(os.path.abspath(__file__)); K = 118; MX, MY = 90, 150; F = lambda n, t: ImageFont.truetype(f'{AQ}/../../../marca/letras/{n}.ttf', t); W = int((X1 - X0) * K + 2 * MX + 640); H = int((YE + 1.2) * K + MY + 70); im = Image.new('RGB', (W, H), (240, 237, 228)); d = ImageDraw.Draw(im)
P = lambda x, y: (MX + (x - X0) * K, H - 90 - (y + .3) * K); INK, AZ, VM, CZ, MD, NV = (38, 42, 50), (58, 98, 120), (160, 74, 56), (196, 192, 180), (150, 104, 66), (118, 122, 126)
def ret(x0, x1, y0, y1, c, o=INK, w=2): a, b = P(x0, y1), P(x1, y0); d.rectangle((*a, *b), fill=c, outline=o, width=w)
def tx(x, y, t, s=24, c=INK, f='barlow-600-normal', a='mm'): d.text(P(x, y), t, font=F(f, s), fill=c, anchor=a)
ret(X0, X1, Y0, YF, (214, 178, 164), None); ret(LADR[0], X1, LADR[1], YF, (216, 220, 218), None); ret(X0, X1, YF + .12, YE, (228, 224, 212), None)
for a, b, c, e in ((X0 - .15, X0, Y0 - .25, YE + .15), (X1, X1 + .15, Y0 - .25, YE + .15), (X0 - .15, X1 + .15, YE, YE + .15), (-1.78, -1.64, YF, YE), (-1.64, X1, 10.75, 10.87)): ret(a, b, c, e, INK)
cs = [X0 - .15, PORTA_ESTOQUE[0], PORTA_ESTOQUE[1], PORTA_SALA[0], PORTA_SALA[1], X1 + .15]; [ret(a, b, YF, YF + .12, INK) for a, b in zip(cs[::2], cs[1::2])]; cs = [X0 - .15] + [q for v in VAOS for q in v] + [X1 + .15]; [ret(a, b, Y0 - .25, Y0, INK) for a, b in zip(cs[::2], cs[1::2])]
for a, b in VAOS: d.line([P(a, YG), P(b, YG)], fill=AZ, width=6)
ret(X1, X1 + .15, FUGA[0], FUGA[1], (240, 237, 228)); ret(.1, .95, 10.75, 10.87, (240, 237, 228), None)
for x, y, r, t0 in ((PORTA_ESTOQUE[0], YF, .84, -90), (PORTA_SALA[0], YF, .80, -90)): a, b = P(x - r, y + r), P(x + r, y - r); d.arc((*a, *b), 270, 360, fill=INK, width=2); d.line([P(x, y), P(x, y + r)], fill=INK, width=3)
B0, B1, BY0, BY1, _ = BALCAO; ret(B0, B1, BY0, BY1, (236, 236, 232)); ret(*PASSA, BY0, BY1, MD); ret(ARM[0], ARM[1], YF - .5, YF, MD); GX, GY, GW, GD, _ = GEL; ret(GX - GW / 2, GX + GW / 2, GY - GD, GY, (176, 208, 222)); ret(BAL[0] - .27, BAL[0] + .23, BAL[1] - .18, BAL[1] + .18, AZ); ret(X0, X0 + .345, *EST, CZ); [ret(x - .375, x + .375, a, b, CZ) for x, a, b in GONDOLAS]; ret(X1 - .42, X1 - .06, 1.72, 2.98, MD); ret(X1 - .5, X1 - .06, 4.1, 4.6, VM); ret(X1 - .06, X1, 1.84, 2.86, MD); ret(X1 - .05, X1, TABUA - .08, TABUA + .08, MD)
for g_ in GLOBOS: a = P(*g_); d.ellipse((a[0] - 15, a[1] - 15, a[0] + 15, a[1] + 15), outline=VM, width=4)
for x, y in CALHAS: ret(x - .08, x + .08, y - .62, y + .62, (250, 248, 236), VM, 2)
f = lambda x0, x1, y0, y1, c: ret(x0, x1, y0, y1, c, NV, 2)      # fundos: planejado
f(-5.9, -5.45, 9.2, 13.0, CZ); f(-4.55, -3.65, 10.0, 13.0, CZ); f(-2.25, -1.8, 9.9, 13.0, CZ); f(1.3, 2.0, 9.05, 10.6, (188, 204, 206)); f(2.55, 3.55, 9.0, 9.55, MD); f(-1.55, -.75, 9.95, 10.7, (188, 204, 206)); f(2.85, 3.55, 11.0, 11.6, (120, 124, 128)); f(-.9, .7, 12.4, 13.1, MD); f(-1.6, -1.1, 11.0, 11.8, CZ)
L = [('1', 1.15, 6.78, 'Balcão: mármore, vitrine com o vidro 3 trincado'), ('2', .55, 7.62, 'Lúcia atende aqui; caixa na ponta esquerda'), ('3', 1.38, 8.54, 'Armário de 1938; última baia trancada'), ('4', GX, 8.48, 'Geladeira das canetas, com corrente'), ('5', 3.28, 5.28, 'Balança: pese-se de graça'), ('6', 3.36, 5.86, 'Tábua da altura da rua, desde 1983'), ('7', -2.55, 3.4, 'Gôndolas'), ('8', -5.4, 4.2, 'Estante da esquerda'), ('9', 3.28, 2.4, 'Banco e quadro de avisos do bairro'), ('10', -1.02, .55, 'Grade da noite com janelinha do plantão'), ('11', -3.1, 11.4, 'Estoque*'), ('12', .55, 9.9, 'Sala do farmacêutico*: pressão, curativo'), ('13', 3.2, 11.95, 'Cofre*'), ('14', -.1, 11.95, 'Escritório*: fiado antigo, rádio, café'), ('15', 3.2, 12.55, 'Saída* para a viela de serviço')]
for n, x, y, t in L: a = P(x, y); d.ellipse((a[0] - 21, a[1] - 21, a[0] + 21, a[1] + 21), fill=INK); d.text(a, n, font=F('archivo-800-normal', 22), fill=(240, 237, 228), anchor='mm')
xl = MX + (X1 - X0) * K + 70; d.text((MX, 34), 'Farmácia Anchieta', font=F('dm-serif-display-400-normal', 66), fill=INK); d.text((MX, 108), 'Rua do Conjunto, lado norte. Em metros.', font=F('barlow-600-normal', 28), fill=INK); y = 190
for n, _, _, t in L:
    d.text((xl, y), n, font=F('archivo-800-normal', 25), fill=VM); ps = []; q = ''
    for w in t.split():
        if F('barlow-600-normal', 25).getlength(q + ' ' + w) > 470: ps.append(q); q = w
        else: q = (q + ' ' + w).strip()
    for p in ps + [q]: d.text((xl + 48, y - 2), p, font=F('barlow-600-normal', 25), fill=INK); y += 33
    y += 15
d.text((xl, y + 10), '* planejado, ainda não modelado', font=F('barlow-600-normal', 24), fill=VM); d.text((xl, y + 54), 'azul claro: ladrilho do armário velho', font=F('barlow-600-normal', 22), fill=INK); d.text((xl, y + 84), 'vermelho: vermelhão encerado', font=F('barlow-600-normal', 22), fill=INK)
yb = P(0, -.12)[1] + 26; d.line([(P(X0 - .15, 0)[0], yb), (P(X1 + .15, 0)[0], yb)], fill=INK, width=2); d.text(((P(X0, 0)[0] + P(X1, 0)[0]) / 2, yb + 20), 'frente 9,90', font=F('archivo-800-normal', 24), fill=INK, anchor='mm'); xb = MX - 46; d.line([(xb, P(0, Y0 - .25)[1]), (xb, P(0, YE + .15)[1])], fill=INK, width=2); q = Image.new('RGB', (180, 34), (240, 237, 228)); ImageDraw.Draw(q).text((90, 17), 'fundo 13,24', font=F('archivo-800-normal', 24), fill=INK, anchor='mm'); im.paste(q.rotate(90, expand=True), (xb - 40, int(P(0, 6.4)[1])))
im.save(sys.argv[1])
