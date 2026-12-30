# O toca-fita da Dirce, de uma altura (182 x 52): era do marido, e a fita dele continua dentro. u = direita de quem olha, v = cima, w = para fora.
from pecas import *; import arte; from painel import FC, X
FR = FC @ T_(0, .046, .0035); VT = -.0035; TW, TH = .0940, .0940 * 200 / 1024; VF = .0157   # altura do visor e da boca da fita
KN = (-.0705, -.0020); BT = {**{f'radio_{j + 1}': (-.0390 + .0156 * j, -.0192, .0070, .0034) for j in range(6)}, 'radio_ejeta': (.0705, .0165, .0088, .0040), 'radio_busca': (.0705, .0045, .0156, .0046), 'radio_lado': (.0705, -.0079, .0156, .0034), 'radio_faixa': (.0622, -.0192, .0073, .0034), 'radio_mudo': (.0788, -.0192, .0073, .0034)}
def dec(n, M, w, h, prof=.004, **k): return dict(img=arte.D[n], M=M, w=w, h=h, prof=prof, **k)
def corpo(p):
    u, v, w = X(p); d = rmax(cx2(u, v, .0908, .0257, .0030), np.abs(w + .0075) - .0075 - .0010 * (1 - (u / .091) ** 2), .0012)
    fura = lambda d2, a, b=.1: ext(d2, w, a, b); mold = cx2(u, v - VT, TW / 2 + .0016, TH / 2 + .0013, .0018); d = smin(d, rmax(np.maximum(mold, -mold - .0022), np.abs(w) - .0018, .0006), .0009)
    d = np.maximum(d, -fura(cx2(u, v - VT, TW / 2 - .0004, TH / 2 - .0003, .0009), -.0030)); d = np.maximum(d, -fura(cx2(u, v - VT, TW / 2 + .0006, TH / 2 + .0006, .0005), -.0042, -.0021))
    boca = cx2(u, v - VF, .0522, .0066, .0012); d = np.maximum(d, -(rmax(boca, np.abs(w) - .1, .0001))); d = np.maximum(d, -(cx2(u, v - VF, .0522 + .0011, .0066 + .0011, .002) + np.maximum(0, -w) * .9 + .0003 * (w > 9)) * 1.) if False else d
    d = np.maximum(d, -ext(L_(u - KN[0], v - KN[1]) - .0173, w, -.0032, .1)); d = np.maximum(d, -ext(L_(u - KN[0], v - KN[1]) - .0034, w, -.1, .1))
    for a, b, l, h in BT.values(): d = np.maximum(d, -ext(cx2(u - a, v - b, l + .00045, h + .00045, .0012), w, -.0060, .1))
    for s in (-1, 1): d = np.maximum(d, -ext(cx2(u - s * .0887, v - .0145, .0007, .0040, .0005), w, -.02, .1))   # rasgo da chave que tira o aparelho
    return np.maximum(d, -rmax(np.abs(np.abs(v + .0022) - .0245) - .0003, np.abs(np.abs(u) - .0) - .2, .0001) + (w < -.0) * 0 - (w - .0) * 0 - .0003) if False else d
def tecla(l, h, fundo=.0006, bico=None):
    def f(p):
        u, v, w = X(p); topo = .0019 - fundo * np.exp(-((u / l) ** 2 + (v / h) ** 2) * .9)
        if bico == 'busca': topo = .0014 + .0009 * np.abs(u / l) ** 1.5
        d = rmax(cx2(u, v, l, h, .0010), np.maximum(w - topo, -.0050 - w), .0006)
        return d
    return f
def fita_(p):
    u, v, w = X(p); d = rmax(cx2(u, w + .0265, .0502, .0318, .0022), np.abs(v) - .0043, .0007); d = np.maximum(d, -(rmax(np.abs(v) - .00018, .0050 - w, .00005))); d = np.maximum(d, .0002 - .0 - L_(np.maximum(0, .0060 - np.abs(np.abs(u) - .0465)), 0) if False else d); return d
def caixa_(p):
    u, v, w = X(p); d = ext(cx2(u, v, .0885, .0242, .001), w, -.0600, -.0145, .0006); d = np.maximum(d, -ext(cx2(u, v - VF, .0520, .0070, .001), w, -.0592, .1)); return np.maximum(d, -ext(L_(u - KN[0], v - KN[1]) - .0034, w, -.02, .1))
def saia(p): u, v, w = X(p); o = oct2(u, v, .0164, .0164, .0096, .002); d = rmax(o + .14 * np.maximum(w, 0), np.maximum(w - .0024, -.0024 - w), .0007); d = np.maximum(d, .0036 - L_(u, v)); return np.maximum(d, -rmax(np.maximum(np.abs(u) - .0006, .0148 - v), .0008 - w, .0002))
def volume(p):
    u, v, w = X(p); r = L_(u, v); a = np.arctan2(v, u); H = .0118; d = rmax(r - .0138 + .0008 * np.maximum(0, np.cos(a * 30)) ** 3 * sg(.0022, .0032, w) + .10 * w, np.maximum(-w, w - H + .0012 * np.exp(-(r / .0085) ** 4)), .0011)
    d = np.maximum(d, -rmax(np.abs(u) - .0007, np.maximum(.0088 - v, H - .0011 - w), .0002)); return np.maximum(d, -ext(r - .0033, w, -.1, .0095))
def plano(l, h, z): V = A((-l, -h, z), (l, -h, z), (l, h, z), (-l, h, z)); F = np.array([(0, 1, 2), (0, 2, 3)], 'i4'); N = np.tile(A(0, 0, 1), (4, 1)); return V, F, N, A((0, 0), (1, 0), (1, 1), (0, 1))
def faz():
    L = dict(brilho=1, luz=(.15, .52, .32)); face = lambda a=0, b=0, g=(): [dec('radio', T_(-a, -b, 0), .182, .052, .0065, gasta=list(g), **L)]
    peca('radio', corpo, (-.093, -.028, -.018), (.093, .028, .004), .0005, 2650 / .42, 'radio', 'radio', M=FR, tira=lambda c: c[:, 2] < -.0142, decal=face(0, 0, [(-.0705, -.021, .008), (.0705, .0225, .004)]))
    for n, (a, b, l, h) in BT.items():
        peca(n, tecla(l, h, bico='busca' if n == 'radio_busca' else None), (-l - .001, -h - .001, -.006), (l + .001, h + .001, .003), .00035, 118 / FATOR if l < .012 else 170 / FATOR, 'radio_tecla', 'radio', M=T_(a, b, 0), pai='radio', decal=face(a, b, [(a, b, .0052)] if False else {'radio_6': [(-.0002, 0, .0040)], 'radio_1': [(.0008, .0005, .0030)], 'radio_ejeta': [(.002, 0, .0030)]}.get(n, [])))
    peca('radio_grave', saia, (-.018, -.018, -.004), (.018, .018, .004), .0005, 300 / FATOR, 'radio_tecla', 'radio', M=T_(*KN, -.0004), pai='radio'); peca('radio_volume', volume, (-.0155, -.0155, -.001), (.0155, .0155, .0135), .00045, 760 / FATOR, 'radio_borracha', 'radio', M=T_(*KN, .0024) @ R_('z', 42), pai='radio')
    reg('radio_eixo', torno([(1e-8, .0100), (.0026, .0100), (.0030, .0096), (.0030, -.0130), (1e-8, -.0130)], 14), 'aco', 'radio', M=T_(*KN, .0012), pai='radio')
    peca('radio_caixa', caixa_, (-.090, -.026, -.0615), (.090, .026, -.012), .0010, 330 / FATOR, 'aco', 'radio', M=I4, pai='radio')
    peca('radio_fita', fita_, (-.052, -.006, -.060), (.052, .006, .007), .0006, 460 / FATOR, 'fita_velha', 'radio', M=T_(0, VF - .0014, 0), pai='radio', decal=[dec('fita_marido', T_(0, 0, .0053), .0800, .0076, .002, gasta=[(.036, 0, .006)])])
    peca('radio_porta_fita', lambda p: rmax(cx2(p[..., 0], p[..., 1] + .0058, .0516, .0058, .0008), np.abs(p[..., 2]) - .0005, .0003), (-.053, -.013, -.002), (.053, .001, .002), .0005, 70 / FATOR, 'radio', 'radio', M=T_(0, VF + .0058, -.0022) @ R_('x', 86), pai='radio')
    for n, z, at in (('radio_tela', -.0029, 'radio_tela'), ('radio_vidro', -.0007, 'radio_vidro')): V, F, N, U = plano(TW / 2 if 'tela' in n else TW / 2 - .0004, TH / 2 if 'tela' in n else TH / 2 - .0003, z * 0); reg(n, (V, F, N), at, at, M=T_(0, VT, z), pai='radio', Vu=V, Nu=N, Fu=F, UV=U)
