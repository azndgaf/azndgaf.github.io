# Azulejo de padaria antiga, 15 x 15: creme, barra bordô e uma fiada de flor. Pano liso com tudo na normal. TR=4 python3 azulejo.py
from pinta import *
PC = {'esq': (-24.59, -24.186, .85, 4.06, 0, 0), 'dir': (-19.786, -19.385, .70, 4.06, 340, 0), 'mureta': (-24.186, -22.30, 1.34, 2.17, 700, 0), 'fundo': (-24.186, -21.6, 1.34, 4.06, 700, 640)}      # x0, x1, z0, z1, lugar no atlas
PM = 740; AW, AH = 4096, 2816; L_ = .15; ZB = 1.36      # px por metro; a fiada começa no piso da loja
def flor(u, v):      # flor da casa: oito pétalas e miolo, desenho nosso
    x, y = u - .5, v - .5; d = np.hypot(x, y); a = np.arctan2(y, x); pet = ss(.015, -.015, d - .33 * (.55 + .45 * np.abs(np.cos(a * 4)))); mi = ss(.095, .080, d); can = ss(.015, -.015, np.hypot(np.abs(x) - .5, np.abs(y) - .5) - .16); return pet, mi, can
def azulejo(x0, x1, z0, z1, sem, limpo=.0):
    W, H = int((x1 - x0) * PM), int((z1 - z0) * PM); T = Tela(W, H, x1 - x0, z1 - z0); X, Z = T.X + x0, z1 - T.Y; r = T.ru; v1, v2, v3, v4 = r(.9, sem, 4), r(.30, sem + 1, 5), r(.08, sem + 2, 5), r(.02, sem + 3, 3)
    i, j = np.floor((X + 24.186) / L_).astype(int), np.floor((Z - ZB) / L_).astype(int); u, v = (X + 24.186) / L_ - i, (Z - ZB) / L_ - j; k = ((i + 60) * 131 + (j + 60) * 17) % 4096; q = np.random.default_rng(sem).random((7, 4096)).astype(f4); e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * L_
    fl = j == 5; bar = (j < 5) | (j == 17); cor = mx(np.broadcast_to(lin('d3bf8d'), X.shape + (3,)), lin('ddd0a8'), q[0][k]); cor = mx(cor, mx(np.broadcast_to(lin('5a1712'), cor.shape), lin('6e2219'), q[0][k]), bar.astype(f4)); pe, mi, ca = flor(u, v); c = mx(np.broadcast_to(lin('ded2ac'), cor.shape), lin('7a2318'), pe); c = mx(c, lin('c08a2c'), mi); c = mx(c, lin('2f5a3c'), ca); cor = np.where(fl[..., None], c, cor)
    troca = (q[1][k] > .984) & ~fl; cor = np.where(troca[..., None], lin('cfd3d0'), cor); cor = cor * (.86 + .22 * q[2][k])[..., None]; rug = np.full_like(X, .13) + .10 * v3
    Hh = ((u - .5) * (q[3][k] - .5) + (v - .5) * (q[4][k] - .5)) * .0024 + (q[5][k] - .5) * .0010 - .0009 * np.exp(-(e / .004) ** 2) + (r(.05, sem + 5, 2) - .5) * .00025
    cra = r(.018, sem + 6, 3, .6); cr = np.exp(-((cra - .5) / .012) ** 2) * ss(.35, .6, v2) * .5; cor *= (1 - .30 * cr)[..., None]      # craquelado do esmalte
    ju = ss(.0024, .0012, e + .0006 * (v4 - .5)); cor = mx(cor, lin('8a8270') * (.35 + .8 * v2[..., None]), ju); Hh -= ju * .0014; rug = rug * (1 - ju) + .85 * ju
    lasc = (1 - .9 * limpo) * ss(.66, .72, v3 + .30 * np.exp(-(e / .010) ** 2) * (q[6][k] > .86) - .06); lasc *= (q[6][k] > .86); cor = mx(cor, lin('a8785a') * (.7 + .5 * v4[..., None]), lasc); Hh -= lasc * .0010; rug = rug * (1 - lasc) + .85 * lasc      # lascado mostra o barro
    ca_ = (q[1][k] < .014) & (limpo < .5); mt = lin('8b8272') * (.55 + .5 * v3[..., None]); st = np.sin(v * 2 * np.pi * 6 + 3 * (v2 - .5)); dentro = ca_ * ss(.0005, .003, e); cor = np.where((dentro > .5)[..., None], mt * (1 - .25 * (st > .3))[..., None], cor); Hh = np.where(dentro > .5, -.008 + st * .0012, Hh); rug = np.where(dentro > .5, .92, rug)      # peça que caiu: massa com o pente
    baixo = ss(.55, .0, Z - z0) if z0 < 1.3 else ss(.20, .0, Z - z0) * .6; suj = np.clip(baixo * (.35 + .9 * v2) + ss(.5, .8, r(.10, sem + 7, 5, .6, .35, 6.)) * .28 * (1 - limpo), 0, .85); cor = mx(cor, lin('2c241a'), suj * .55); rug = rug * (1 - suj * .5) + .55 * suj * .5
    fl_ = ss(.58, .74, r(.03, sem + 8, 4, .6, .5, 10.)) * (1 - limpo); return T.normal(Hh, 1.), l2s(cor), np.stack([1 - .5 * ju, np.clip(rug, .06, .95), 0 * X], -1), np.stack([np.full_like(X, 1 - limpo), fl_, 0 * X], -1)
if __name__ == '__main__':
    O = [np.zeros((AH, AW, 3), f4) for _ in range(4)]; O[0][..., 2] = 1; O[1][...] = .5
    for n, (x0, x1, z0, z1, ux, uy) in PC.items():
        for o, a in zip(O, azulejo(x0, x1, z0, z1, 100, 1. if n == 'fundo' else 0.)): o[uy:uy + a.shape[0], ux:ux + a.shape[1]] = a
    salva_n(O[0], 'T_rua_azulejo_normal.jpg', None, 91); salva(O[1], 'T_rua_azulejo_cor.jpg', None, 91); salva(O[2], 'T_rua_azulejo_orm.jpg', (AW // 2, AH // 2), 91); salva(O[3], 'M_rua_molhado_azulejo.png', (AW // 4, AH // 4)); print('ok')
