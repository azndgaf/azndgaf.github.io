# A parede do térreo, em camadas: massa, cal, azul antigo, ocre, barra de óleo contra pixo, umidade, remendo, lambe rasgado. python3 parede.py
from pinta import *
import sys; Z1 = 5.20; Z0 = -.46; JAN = {'faixa': (-1.1, 6.9, 2.78, 5.2, 4096, 1240, 0, 0), 'esq': (-1.1, -.08, -.46, 2.82, 1000, 2840, 0, 1256), 'dir': (5.75, 6.9, -.46, 2.82, 1120, 2840, 1016, 1256)}; QJ = sys.argv[1] if len(sys.argv) > 1 else None      # sem nome: a parede toda, para a malha; com nome: uma janela do atlas
if QJ: a_, b_, c_, d_, W_, H_, UX, UY = JAN[QJ]; T = Tela(W_, H_, 8., Z1 - Z0, (a_ + 1.1, Z1 - d_, b_ - a_, d_ - c_))
else: T = Tela(2800, 1981, 8., Z1 - Z0)
X = T.X - 1.1; Z = Z1 - T.Y; r = T.ru; MT = UN + 'exporta/materiais/'; IN = '/usr/share/fonts/opentype/inter/'
ch = np.interp(X[0], B['X'], _c := z_calc(B['X'], -9.09)).astype(f4)[None]; Zc = Z - ch      # altura acima da calçada
v1, v2, v3, v4 = r(1.7, 1, 4), r(.5, 2, 5), r(.13, 3, 5), r(.03, 4, 4); fio = r(.10, 5, 5, .55, .35, 3.2); esc = r(.16, 6, 5, .6, .28, 5.5)
gr = T.textura(MT + 'T_reboco_altura.jpg', 3., 'c')
Hh = (v1 - .5) * .010 + (v2 - .5) * .005 + (gr - .5) * .0038 + (v4 - .5) * .0010; rug = np.full_like(X, .82)
massa = lin('8a8172') * (.72 + .5 * v3[..., None]) * (.8 + .4 * gr[..., None]); cor = lin('b0703a') * (.80 + .36 * v2[..., None]) * (.9 + .2 * gr[..., None]); cor = mx(cor, lin('c48d58') * (.8 + .3 * v3[..., None]), ss(.5, .85, v1) * .45)      # ocre desbotado
def dentro(x0, x1, z0, z1, j=.008, sem=9): return np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Z - z0, z1 - Z)) + j * 2 * (r(.11, sem, 5) - .5)
pilar = (X < -.05) | (X > 5.75)
# --- tinta mais nova passada em cima de pixo: outro tom, e a letra fantasma por baixo
PX = np.asarray(Image.open(UN + 'exporta/rua/T_pixo_tinta.png').convert('RGB')).astype(f4) / 255
def pixo(c, l, x0, z0, w, alt):
    q = PX[l * 512:(l + 1) * 512, c * 1024:(c + 1) * 1024]; u, v = (X - x0) / w * 1023, (1 - (Z - z0) / alt) * 511; o = cv2.remap(q, u.astype(f4), v.astype(f4), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); return o
p1 = pixo(2, 4, 4.72, 3.98, 2.05, .92); p2 = pixo(1, 3, -1.02, 2.92, 1.75, .8); del PX
d = dentro(-1.3, .42, 2.86, 3.86, .02, 21); rl = ss(0, .02, d); cor = mx(cor, cor * .55 + p2[..., :1] * -.10 * cor, rl * 0); cor = mx(cor, lin('a88257') * (.86 + .2 * fio[..., None]), rl * .85); cor *= (1 - .22 * p2[..., 0] * rl)[..., None]; Hh += rl * .0004
# --- barra de tinta a óleo até 1,20 m, passada a mão, brilhante
top = 1.17 + .012 * (r(.35, 22, 4) - .5) - .055 * X * 0; bz = ss(-.003, .003, top + (ch * 0) - (Z + .06 * X) - .0) * pilar; ver = lin('1e4a33') * (.75 + .5 * r(.35, 23, 4, .6, 3., .35)[..., None]) * (.9 + .2 * v4[..., None]); cor = mx(cor, ver, bz); rug = rug * (1 - bz) + .34 * bz; Hh += bz * (.0005 + (r(.02, 24, 3, .6, 9., .6) - .5) * .0006)
q = dentro(5.98, 6.62, .42, .98, .02, 25); ro = ss(0, .012, q) * bz; cor = mx(cor, lin('2c5f46') * (.8 + .35 * v3[..., None]), ro * .9)
g = np.random.default_rng(4)
for _ in range(26):      # pingo que escorreu da barra e respingo no ocre
    x = g.choice([g.uniform(-1.08, -.2), g.uniform(5.9, 6.88)]); L = g.uniform(.02, .10); w = g.uniform(.0018, .0035); zt = 1.17 - .06 * x + .03 * 0; a = ss(w, w * .4, np.abs(X - x)) * ss(zt - L - .002, zt - L, Z) * ss(zt + .01, zt, Z) if 0 else 0
# --- camadas que descascam: azul velho, cal, massa
Zu = .52 + .30 * (r(1.3, 31, 4) - .5) * 2 + .10 * (X > 5) ; um = ss(Zu + .10, Zu - .22, Zc + .10 * (v3 - .5)); q = .42 * v2 + .30 * v3 + .22 * r(.05, 32, 4) + .26 * um * ss(.02, .4, Zc) + .16 * ss(4.6, 5.2, Z) + .10 * np.exp(-((X - 5.86) / .06) ** 2) * (Z < 2.8) + .10 * np.exp(-((X + .16) / .06) ** 2) * (Z < 2.8); lim = .665
def camada(t, c, b, ru_=.85):
    global cor, Hh, rug
    m = ss(t, t + .006, q); bd = np.exp(-((q - t + .010) / .010) ** 2); cor = mx(cor, c, m); Hh = Hh - m * b + bd * .0011; rug = rug * (1 - m) + ru_ * m; cor *= (1 - .35 * np.exp(-((q - t - .008) / .006) ** 2))[..., None]; return m
camada(lim, lin('667f84') * (.8 + .35 * v3[..., None]), .0009); camada(lim + .035, lin('c0b8a4') * (.75 + .4 * v3[..., None]), .0008); mm = camada(lim + .065, massa, .0016)
bo = ss(.56, .70, r(.030, 33, 3, .6)) * um * (1 - ss(lim - .02, lim, q)) * ss(0, .3, Zc); Hh += bo * .0035      # tinta empolada
# --- ferida até o tijolo na quina da direita, onde o carrinho bate, e outra na esquerda
def ferida(cx, cz, rx, rz, sem):
    global Hh, cor, rug
    e = 1 - np.sqrt(((X - cx) / rx) ** 2 + ((Z - cz) / rz) ** 2) + .55 * (r(.28, sem, 6, .6) - .5) * 2; a = ss(.05, .075, e); b = ss(.22, .245, e); bw, bh = .235, .072; l = np.floor(Z / bh); u = X / bw + (l % 2) * .5; i = np.floor(u); fu, fv = u - i, Z / bh - l; eb = np.minimum(np.minimum(fu, 1 - fu) * bw, np.minimum(fv, 1 - fv) * bh) + .006 * (v4 - .5); t = np.abs(np.sin(i * 12.9 + l * 78.2) * 43758.5) % 1; ti = ss(.005, .008, eb); tj = mx(np.broadcast_to(lin('6d6657'), cor.shape) * (.7 + .5 * v4[..., None]), mx(np.broadcast_to(lin('8a4128'), cor.shape), lin('a8603c'), t) * (.65 + .6 * v3[..., None]), ti)
    Hh = Hh * (1 - a) + a * (-.006 + (v4 - .5) * .003); cor = mx(cor, massa * .9, a); Hh = Hh * (1 - b) + b * (-.017 + ti * .006 + (v4 - .5) * .0035); cor = mx(cor, tj, b); cor *= (1 - .5 * np.exp(-((e - .235) / .02) ** 2) - .3 * np.exp(-((e - .06) / .015) ** 2))[..., None]; rug = np.where(a > .5, .9, rug); return a
fa = ferida(6.93, .10, .34, .62, 41); fb = ferida(-.12, 1.72, .15, .30, 42); fc = ferida(5.7, 4.75, .5, .20, 43)
# --- remendos de cimento: em volta do hidrômetro e o rasgo do eletroduto
a = ss(0, .006, dentro(-1.0, -.16, -.02, .72, .022, 51)); cz = lin('87837a') * (.62 + .45 * v2[..., None]) * (.85 + .3 * r(.05, 52, 3, .6, 3., .8)[..., None]); cor = mx(cor, cz, a); Hh = Hh * (1 - a * .8) + a * (.0035 + (r(.06, 53, 4, .6, 3., .7) - .5) * .004); rug = rug * (1 - a) + .88 * a
b = ss(0, .006, dentro(6.63, 6.77, 1.62, 5.4, .014, 54)); cor = mx(cor, cz * .88, b); Hh = Hh * (1 - b * .8) + b * (.0025 + (r(.05, 55, 4) - .5) * .005); rem = np.maximum(a, b)
del cz, ver, bz, gr
# --- lambe-lambe: colado um por cima do outro, molhado, rasgado
def lambe(txts, fundo, w, h, sem):
    im = Image.new('RGB', (w, h), fundo); d = ImageDraw.Draw(im)
    for t, f, tam, y, c in txts: d.text((w / 2, y * h), t, font=ImageFont.truetype(f if '/' in f else IN + f, int(tam * h)), fill=c, anchor='mm')
    return s2l(np.asarray(im).astype(f4) / 255)
CV = '/tmp/c/CaveatBrush-Regular.ttf'; L1 = lambe([('BAILE DA', 'Inter-Black.otf', .10, .13, (20, 18, 16)), ('SAUDADE', 'Inter-Black.otf', .135, .26, (170, 22, 20)), ('Orquestra Trovão', CV, .10, .43, (20, 18, 16)), ('SÁBADO 22H', 'Inter-Black.otf', .085, .60, (20, 18, 16)), ('Salão do Bixo', CV, .085, .73, (170, 22, 20)), ('DAMA NÃO PAGA', 'Inter-Bold.otf', .055, .89, (20, 18, 16))], (222, 186, 62), 420, 600, 1)
L2 = lambe([('PERDEU?', 'Inter-Black.otf', .15, .14, (235, 230, 215)), ('Mãe Odete', CV, .16, .36, (240, 214, 90)), ('ACHA', 'Inter-Black.otf', .19, .58, (235, 230, 215)), ('Rua Augusta, sobreloja', 'Inter-Bold.otf', .045, .76, (235, 230, 215)), ('0555-0142', 'Inter-Black.otf', .10, .89, (240, 214, 90))], (92, 28, 88), 420, 600, 2); L3 = lambe([('COMPRO', 'Inter-Black.otf', .15, .2, (20, 60, 130)), ('GELADEIRA', 'Inter-Black.otf', .11, .40, (200, 30, 30)), ('VELHA', 'Inter-Black.otf', .17, .60, (200, 30, 30)), ('0555-0177', 'Inter-Black.otf', .11, .84, (20, 60, 130))], (226, 224, 214), 420, 600, 3)
def cola(im, x0, z0, w, h, ang, sem, ras):
    global cor, Hh, rug
    c, s = np.cos(ang), np.sin(ang); dx, dz = X - x0 - w / 2, Z - z0 - h / 2; u, v = (dx * c + dz * s) / w + .5, .5 - (-dx * s + dz * c) / h; e = np.minimum(np.minimum(u, 1 - u) * w, np.minimum(v, 1 - v) * h); n = r(.22, sem, 6, .6); nb = ss(.18, -.02, e); t = n + .28 * nb - ras; m = ss(0, .003, e) * ss(.0, -.006, t); fb_ = ss(0, .003, e) * ss(.055 + .06 * v3, .02, t) * (1 - m); p = cv2.remap(im, (u * im.shape[1]).astype(f4), (v * im.shape[0]).astype(f4), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); p = p * (.62 + .45 * v2[..., None]); ru2 = r(.045, sem + 1, 4, .55, 1., 2.2); p *= (1 - .30 * ss(.55, .75, ru2))[..., None]
    cor = mx(cor, lin('b3a78f') * (.6 + .5 * v4[..., None]), fb_ * .9); cor = mx(cor, p, m); Hh = Hh + (m * .0010 + fb_ * .0004) + m * (ss(.55, .72, ru2) * .0022 + np.exp(-((t + .012) / .012) ** 2) * .0035); rug = rug * (1 - np.maximum(m, fb_)) + .55 * np.maximum(m, fb_); cor *= (1 - .45 * np.exp(-((t - .004) / .008) ** 2) * ss(0, .003, e))[..., None]
cola(L3, 6.02, 1.42, .48, .68, -.03, 61, .72); cola(L1, 5.90, 1.62, .54, .78, .02, 62, .74); cola(L2, 6.20, 1.28, .44, .62, -.045, 63, .68)
# --- pixo em cima de tudo, menos da ferrugem
pp = np.clip(p1[..., 0] * (1 - .55 * ss(.45, .7, v3)) + p1[..., 1] * .25, 0, 1) * (1 - .8 * fc); cor = mx(cor, np.array([.013, .013, .014], f4), pp * .92); rug = rug * (1 - pp) + .5 * pp
del p1, p2, pp
# --- parafusos com ferrugem escorrida, sujeira de cima, fuligem, rodapé
FE = []
for x, z in ((-.98, 1.35), (-.98, 2.75), (.30, 4.55), (1.0, 4.62), (4.72, 4.62), (5.55, 3.02), (6.05, 2.95), (5.9, 4.5), (-.55, 3.5), (6.5, 3.1)):
    d = np.hypot(X - x, Z - z); b = ss(.0085, .007, d); Hh += b * .004; ha = np.exp(-(d / .022) ** 2); L = .25 + .5 * ((x * 7.3) % 1); esk = np.exp(-((X - x - .010 * (r(.2, 71, 3) - .5)) / (.006 + .020 * np.clip((z - Z) / L, 0, 1))) ** 2) * ss(0, .01, z - Z) * ss(L, 0, z - Z); FE.append(np.clip(ha * .9 + esk * (.5 + .5 * fio), 0, 1)); cor = mx(cor, lin('3a2015'), b)
fe = np.max(FE, 0); del FE; cor = mx(cor, cor * np.array([.62, .33, .17], f4) + lin('4a2410') * .22, fe * .85)
es = ss(.48, .74, esc) * (ss(3.2, 5.2, Z) * .75 + .22) ; cor *= (1 - .62 * es)[..., None]; cor = mx(cor, lin('2a2a1c'), ss(.45, .8, v2) * ss(4.5, 5.15, Z) * .55); ro = np.clip(ss(.40, .0, Zc + .22 * (v3 - .5)) * .75, 0, 1); cor = mx(cor, lin('231c14') * (.7 + .6 * v3[..., None]), ro * .8)
sal = np.exp(-((Zc - Zu - .03 * (v3 - .5)) / .035) ** 2) * ss(.4, .65, v3) * (1 - a * .3); cor = mx(cor, lin('b5b2a8'), sal * .5); cor *= (1 - .38 * um)[..., None]; mu = ss(.5, .72, v3) * ss(.16, .0, Zc); cor = mx(cor, lin('27361a'), mu * .7)
cor = cor.astype(f4); jt = np.clip(T.borra(Hh, .010) - Hh, 0, .01); cor *= (1 - .6 * ss(.0005, .005, jt))[..., None]
# --- chuva: escorre em filetes onde não tem toldo
seco = ss(-.3, .0, X) * ss(3.75, 3.5, X) * ss(2.88, 2.80, Z); fl = ss(.60, .72, r(.045, 81, 4, .6, .5, 11.)) * (1 - seco); mo = np.clip(.45 + .35 * ss(.3, .7, esc) + .35 * ss(1.2, .1, Zc) + .5 * fl, 0, 1) * (1 - seco * .85); cor *= (1 - .36 * mo)[..., None]; rug = rug * (1 - .55 * mo); rug = rug * (1 - .75 * fl) + .12 * fl * .75; met = np.zeros_like(X); oc = np.clip(1 - .8 * ss(0, .007, jt), .2, 1)
if __name__ == '__main__':
    ps = 1 / .016; nx, nz = int(8 * ps), int((Z1 - Z0) * ps); gx, gz = np.linspace(0, 8, nx + 1), np.linspace(0, Z1 - Z0, nz + 1)
    if not QJ: G = cv2.remap(T.borra(Hh, .007), np.tile((gx * T.px - .5).astype(f4), (nz + 1, 1)), np.tile((gz * T.py - .5).astype(f4)[:, None], (1, nx + 1)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); np.savez(TMP + 'parede.npz', x=gx - 1.1, z=Z1 - gz, h=G); salva(l2s(cor * 1.7), 'olha_par.jpg', (2000, 1415))
    else:
        G = np.load(TMP + 'parede.npz')['h']; volta = cv2.remap(G.astype(f4), (T.X / 8 * nx).astype(f4), (T.Y / (Z1 - Z0) * nz).astype(f4), cv2.INTER_LINEAR); N = T.normal(Hh - volta, 1.15); np.savez(TMP + f'par_{QJ}.npz', n=N.astype(np.float16), c=l2s(cor).astype(np.float16), o=np.stack([oc, rug, met], -1).astype(np.float16))
        if QJ == 'dir':      # a última junta o atlas de 4096
            for k, nm in (('n', 'normal'), ('c', 'cor'), ('o', 'orm')):
                O = np.zeros((4096, 4096, 3), f4); O[...] = (0, 0, 1) if k == 'n' else .3
                for q, j in JAN.items(): v = np.load(TMP + f'par_{q}.npz')[k].astype(f4); O[j[7]:j[7] + j[5], j[6]:j[6] + j[4]] = v
                salva_n(O, 'T_rua_parede_normal.jpg', None, 91) if k == 'n' else salva(O, f'T_rua_parede_{nm}.jpg', None if k == 'c' else (2048, 2048), 91)
    print('ok', QJ)
