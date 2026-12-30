# Painel do Tor Quintal. x = esquerda (motorista em +.345), y = para tras, z = cima. Metros. Desenho nosso: tudo sai do octogono e dos dois riscos da marca.
from pecas import *
X = lambda p: (p[..., 0], p[..., 1], p[..., 2])
XV = .345
def topo(x, y): return .957 - .022 * (np.abs(x) / .66) ** 4 + .11 * np.maximum(-(y + .74), 0) - .10 * np.maximum(y + .70, 0) ** 1.2
def faceU(x): return -.601 - .050 * (np.abs(x) / .66) ** 4
def faceL(x, z): return faceU(x) - .010 - .62 * np.maximum(.843 - z, 0) ** 1.32 + .012 * sg(.845, .815, z)
ZS = .846
# ---- frames
FC = quadro((0, -.554, .768), (0, .985, .17)); FQ = quadro((XV, -.644, .957), (0, .93, .37)); H = (XV, -.402, .935); FV = quadro(H, (0, .9135, .4067))
VE = [quadro((.583, -.612, .893), (-.20, .97, .10)), quadro((-.583, -.612, .893), (.20, .97, .10)), FC @ T_(-.066, .112, .001), FC @ T_(.066, .112, .001)]
DA, DB = .043, .032
def pod(p):
    d = 9.
    for M in VE[:2]: q = em(p, M); d = np.minimum(d, ext(oct2(q[..., 0], q[..., 1], DA + .013, DB + .013, .030, .008), q[..., 2], -.09, .004, .006))
    return d
def furo_dif(p, quais, f=.0): 
    d = 9.
    for i in quais: q = em(p, VE[i]); d = np.minimum(d, ext(oct2(q[..., 0], q[..., 1], DA + f, DB + f, .024, .003), q[..., 2], -.055, .05))
    return d
def capuz(p, m=0.):
    q = em(p, FQ); u, v, w = X(q); return u, v, w
def corpoU(p):
    x, y, z = X(p); d = smax(z - topo(x, y), y - faceU(x), .050); d = rmax(d, ZS - z, .003); d = E_(d, np.abs(x) - .704 + .45 * np.maximum(z - .855, 0) + .40 * np.maximum(-(y + .80), 0), -y - .950)
    u, v, w = capuz(p); boca = .030 + .075 * sg(-.05, .075, v); fora = rmax(oct2(u, v, .171, .080, .085, .012), w - boca, .006); fora = E_(fora, -w - .20, .862 - z); d = smin(d, fora, .030); d = smin(d, pod(p), .014); d = np.maximum(d, ZS - z)
    d = np.maximum(d, -ext(oct2(u, v, .157, .066, .075, .010), w, -.012, .3)); d = np.maximum(d, -furo_dif(p, (0, 1), .0035))
    q = em(p, FC); d = np.maximum(d, -(pilha_(q) - .0012))
    # saida de ar do vidro e furo do alto-falante
    s = cx2(x, y + .868, .43, .013, .012); d = np.maximum(d, -np.maximum(s, .915 - z)); return d
def pilha_(q):
    u, v, w = X(q); hu = .101 + .024 * np.clip((v + .155) / .31, 0, 1); return ext(rmax(rmax(np.abs(u) - hu, np.abs(v) - .157, .020), (np.abs(u) + np.abs(v) - (hu + .157 - .045)) * .7071, .006), w + .35 * u * u, -.12, 0, .006)
CUB = lambda u, v, f=0.: oct2(u, v + .110, .078 + f, .030 + f, .022, .006)
def pilha(p):
    u, v, w = X(p); d = pilha_(p); d = np.maximum(d, -ext(cx2(u, v - .046, .0922, .0262, .002), w, -.064, .1)); d = np.maximum(d, -ext(oct2(u, v + .029, .097, .032, .020, .003), w, -.0042, .1))
    for s in (-1, 1): d = np.maximum(d, -ext(oct2(u - s * .066, v - .112, DA + .0028, DB + .0028, .026, .003), w, -.056, .1))
    d = np.maximum(d, -ext(cx2(u, v - .112, .0148, .0118, .002), w, -.02, .1)); c = ext(CUB(u, v), w, -.066, .1); d = smax(d, -c, .004); return d
# ---- porta-luvas
LX, LZ, LA, LB = -.385, .708, .218, .090
def rg(x, z, f=0.): return oct2(x - LX, z - LZ, LA + f, LB + f, .055, .010)
def corpoL_(p):
    x, y, z = X(p); d = rmax(y - faceL(x, z), z - (ZS - .0016), .003); d = smax(d, .585 - z - .02 * (np.abs(x) / .66) ** 2, .030); return E_(d, np.abs(x) - .704 + .40 * np.maximum(-(y + .80), 0), -y - .93)
def corpoL(p):
    x, y, z = X(p); d = corpoL_(p); g = rg(x, z); d = np.maximum(d, -E_(g, faceL(x, z) - .032 - y)); bin_ = caixa(p, (LX, -.775, LZ + .006), (LA - .016, .125, LB - .014), .012); d = np.maximum(d, -bin_)
    q = em(p, FC); d = np.maximum(d, -(pilha_(q) - .0012)); d = np.maximum(d, -(coluna_(em(p, FV)) - .004)); d = smax(d, -caixa(p, (XV, -.62, .60), (.20, .10, .055), .04), .03)
    q = em(p, FL); d = np.maximum(d, -ext(oct2(q[..., 0], q[..., 1], .062, .030, .018, .003), q[..., 2], -.012, .05)); 
    return np.maximum(d, -(console_(p) - .0015))
FL = quadro((.548, faceL(.548, .792) - .0005, .792), (0, .97, -.10))
def tampa(p):
    x, y, z = X(p); d = E_(rmax(y - faceL(x, z) - .0012, rg(x, z, -.0014), .0028), faceL(x, z) - .028 - y); d = np.maximum(d, -E_(rg(x, z, -.007), y - faceL(x, z) + .004)); a = E_(oct2(x - LX, z - (LZ + .058), .052, .017, .012, .003), faceL(x, z) - .013 - y); d = np.maximum(smax(d, -a, .003), -9.); return d
def trinco(p): u, v, w = X(p); return rmax(oct2(u, v, .049, .0125, .009, .002), np.abs(w - .0004 * 0 + 6 * (v + .004) ** 2) - .003, .0015)
def bandeja(p): x, y, z = X(p); g = E_(rg(x, z, -.0085), faceL(x, z) - .0312 - y, y - faceL(x, z) + .0285); return g
# ---- coluna, volante
def coluna_(q): u, v, w = X(q); k = np.clip((-w - .05) / .2, 0, 1); return ext(rmax(cx2(u, v + .012, .044 + .012 * k, .046 + .008 * k, .018), (np.abs(u) + np.abs(v + .012) - .078 - .012 * k) * .7071, .006), w, -.30, -.050, .006)
def coluna(q):
    u, v, w = X(q); d = coluna_(q); d = np.maximum(d, -(E_(np.abs(v + .004) - .0009, -d - .003))); 
    for s in (-1, 1): d = np.maximum(d, -ext(cx2(v - .010, w + .098, .013, .012, .003), s * u, .03, .1))
    d = np.maximum(d, -(cil(q, IG[:3, 3] - IG[:3, 2] * .03, IG[:3, 3] + IG[:3, 2] * .05, .0175))); return d
IG = quadro((.0530, -.020, -.158), (.86, .10, .50), (0, 1, 0))
RV = .185
def aro(p):
    u, v, w = X(p); R = L_(u, v) + 1e-6; a = np.degrees(np.arctan2(v, np.abs(u))); r = .0148 + .0026 * np.exp(-((a - 28) / 13) ** 2) + .0012 * np.exp(-((a + 25) / 30) ** 2)
    t = np.degrees(np.arctan2(w, R - RV)); gomo = .0011 * np.maximum(0, np.cos(np.radians(a * 9))) ** 6 * (np.abs(a - 8) < 60) * sg(20, 60, np.abs(t)); q = L_((R - RV) / 1.0, w * .94); d = q - r + gomo
    # raios: dois de lado e o par inclinado da marca embaixo
    au = np.abs(u); zr = -.022 + .022 * np.clip(R / RV, 0, 1) ** 2 - .004; largo = .0215 - .008 * np.clip((R - .06) / .09, 0, 1) ** .7 + .008 * sg(.145, .185, R); e1 = rmax(np.abs(v - .004 - .02 * (R - .06)) - largo, np.abs(w - zr) - .0078, .005); e1 = E_(e1, au - RV, .03 - au); e1 = np.maximum(e1, -E_(cx2(au - .112, v - .005, .026, .0055, .0055), zr - w + .0045)); d = smin(d, e1, .013)
    for s in (-1, 1): k = u - s * .0245 - .17 * (v + .10); e2 = rmax(np.abs(k) - .0115, np.abs(w - zr) - .0072, .004); e2 = E_(e2, v + .02, R - RV); d = smin(d, e2, .009)
    cub = rmax(oct2(u, v + .004, .079, .070, .052, .012), np.abs(w + .024) - .017, .010); return smin(d, cub, .010)
def almofada(p): u, v, w = X(p); R2 = (u / .078) ** 2 + (v / .072) ** 2; return rmax(oct2(u, v + .004, .0735, .0645, .050, .012), np.abs(w - .004) - .0165 + .0095 * R2, .006)
EMB = lambda q, a, e=.0016: OU(casca_oct(q, a), *[E_(np.abs((q[..., 0] - s * a * .27) - .32 * q[..., 1]) - a * .125, np.abs(q[..., 1]) - a * .50, np.abs(q[..., 2] - .0012) - e) for s in (-1, 1)])
def casca_oct(q, a, e=.0016): o = oct2(q[..., 0], q[..., 1], a, a, a * .586, a * .03); return rmax(np.maximum(o, -(o + a * .16)), np.abs(q[..., 2]) - e, e * .6)
def haste(p): u, v, w = X(p); return smin(cap(p, (0, 0, -.02), (0, 0, .055), .0052, .0058), ext(cx2(u, v, .0085 + .003 * sg(.06, .10, w), .0052, .0045), w, .055, .118, .003), .006)
# ---- console
def zc(y): return .404 + .030 * sg(-.30, .02, y) + .205 * sg(-.455, -.572, y) + .010 * sg(-.15, -.05, y)
def console_(p): x, y, z = X(p); hw = .078 + .024 * sg(-.42, -.58, y) + .020 * np.clip((.40 - z) / .2, 0, 1); d = smax(np.abs(x) - hw, z - zc(y), .024); return E_(smax(d, y - .315, .03), -y - .74, .205 - z)
COP = [(-.0, -.148), (.0, -.062)]; YG = -.352
def console(p):
    x, y, z = X(p); d = console_(p); q = em(p, FC); d = np.maximum(d, -(pilha_(q) - .0015)); d = np.maximum(d, -ext(oct2(x, y - YG, .056, .070, .034, .004), z, .386, .6)); d = smax(d, -cil(p, (0, -.150, .372), (0, -.150, .5), .0370), .003); d = smax(d, -ext(oct2(x, y + .055, .050, .040, .020, .004), z, .398, .6), .004)
    d = np.maximum(d, -ext(cx2(x, y - .135, .021, .115, .012), z, .395, .6)); s = em(p, F12); d = np.maximum(d, -E_(L_(s[..., 0], s[..., 1]) - .0142, -s[..., 2] - .05)); return d
F12 = quadro((-.038, -.488, .498), (0, .80, .60))
def coifa(p):
    x, y, z = X(p); t = np.clip(z / .080, 0, 1); a = np.arctan2(y, x); R = L_(x, y / 1.22); r = .0475 * (1 - t) ** .62 + .0095; dobra = .0030 * np.sin(a * 9 + 1.2 * np.sin(z * 90)) * (1 - t) * sg(0, .3, t) + .0032 * np.sin(z * 235 + .8 * np.sin(a * 2)) * sg(.05, .3, t) * sg(1.05, .7, t); d = (R - r - dobra) * .62; return E_(d, z - .083, -z)
def moldura(p): x, y, z = X(p); o = oct2(x, y, .0550, .0690, .034, .004); return rmax(np.maximum(o, -oct2(x, y, .0465, .0590, .030, .004)), np.abs(z - .001) - .0045, .002)
def pomo(p): x, y, z = X(p); r = L_(x, y); o = oct2(x, y, .0245, .0245, .0143, .003); k = sg(-.030, .012, z); return rmax(o + .0085 * (1 - k) ** 1.5 + .003 * sg(.008, .022, z), np.abs(z + .008) - .029 + 5. * r * r * (z > 0), .006)
def alavanca(p):   # freio de mao, eixo em y, aponta para -y (frente)
    x, y, z = X(p); d = ext(cx2(x, z, .0125, .0145, .008), -y, -.02, .235, .005); d = d + .0012 * np.maximum(0, np.sin(-y * 520)) ** 2 * ((-y > .125) & (-y < .222)); d = smax(d, (.10 + y) * 9., .001) if False else d; return d
def base_freio(p): x, y, z = X(p); return ext(cx2(x, z, .0060, .0120, .003), -y, -.03, .13, .002)
# ---- pedais
def sapata(lx, ly):
    def f(p): x, y, z = X(p); b = rmax(cx2(x, y, lx, ly, .008), np.abs(z - 4 * (y ** 2)) - .0055, .003); r = .0016 * (np.abs(((y / .0088) % 1) - .5) < .22) * (np.abs(x) < lx - .006) * (z > 0); return b - r + .0008
    return f
def braco(p): return smin(cap(p, (0, 0, 0), (0, .012, .07), .0062), cap(p, (0, .012, .07), (0, -.075, .30), .0068), .01)
# ---- difusor
def d_aro(p): u, v, w = X(p); o = oct2(u, v, DA + .0022, DB + .0022, .0255, .003); return rmax(np.maximum(o, -oct2(u, v, DA - .0032, DB - .0032, .0225, .003)), np.abs(w + .003) - .0068, .0018)
def d_fundo(p): u, v, w = X(p); o = oct2(u, v, DA + .0012, DB + .0012, .024, .002); c = E_(o, w + .009, -w - .052); return np.maximum(c, -E_(o + .0014, -w - .049))
def d_lam(L):
    def f(p): u, v, w = X(p); return rmax(np.abs(u) - L, E_(np.abs(v) - .0012 + .0006 * (w / .009) ** 2, np.abs(w) - .009), .0007)
    return f
def d_aba(p): return caixa(p, (0, 0, .0105), (.0060, .0035, .0045), .0012)
def d_vert(p): u, v, w = X(p); return OU(*[E_(np.abs(u - k * .0145) - .0009, np.abs(w) - .008, np.abs(v) - (DB - .0045 - max(0, abs(k) * .0145 - (DA - .0225 - .003)))) for k in range(-2, 3)])
def d_roda(p): u, v, w = X(p); R = L_(u, v); a = np.arctan2(v, u); return rmax(R - .0125 - .0004 * np.sign(np.sin(a * 30)), np.abs(w) - .0026, .0006)
def faz():
    pecas_ = [];
    peca('painel_cima', corpoU, (-.72, -.96, .83), (.72, -.52, 1.06), .0020, 15000, 'plastico_cima', 'painel', tira=lambda c: (c[:, 1] < -.940) | ((c[:, 2] < ZS + .001) & (c[:, 1] < -.66)) | ((np.abs(c[:, 0]) > .7036)))
    peca('painel_baixo', corpoL, (-.72, -.94, .555), (.72, -.52, .86), .0020, 15000, 'plastico_baixo', 'painel', tira=lambda c: (c[:, 1] < -.905) | ((c[:, 2] > ZS - .003) & (c[:, 1] < -.66)) | (np.abs(c[:, 0]) > .7032) | ((c[:, 2] < .62) & (c[:, 1] < -.80)))
    peca('pilha', pilha, (-.135, -.165, -.13), (.135, .165, .008), .0013, 9000, 'plastico_prata', 'painel', M=FC, tira=lambda c: c[:, 2] < -.09)
    Mt = T_(LX, faceL(LX, .620) - .012, .622); f = lambda p: tampa(p + A(*Mt[:3, 3])); peca('porta_luvas_tampa', f, (-.23, -.05, -.02), (.23, .16, .19), .0014, 7000, 'plastico_baixo', 'painel', M=Mt)
    f = lambda p: bandeja(p + A(*Mt[:3, 3])); peca('porta_luvas_dentro', f, (-.23, -.06, -.02), (.23, .16, .19), .002, 900, 'plastico_dentro', 'painel', M=I4, pai='porta_luvas_tampa')
    q = quadro((LX, faceL(LX, LZ + .058) - .004, LZ + .058), (0, .96, -.20)); peca('porta_luvas_trinco', trinco, (-.055, -.017, -.012), (.055, .017, .009), .0007, 900, 'plastico_miudo', 'miudo', M=np.linalg.inv(Mt) @ q, pai='porta_luvas_tampa')
    peca('coluna', coluna, (-.07, -.08, -.31), (.07, .055, -.04), .0013, 5000, 'plastico_cima2', 'miudo', M=FV, tira=lambda c: c[:, 2] < -.27)
    peca('volante', aro, (-.21, -.21, -.05), (.21, .21, .03), .0014, 13000, 'volante', 'miudo', M=FV)
    peca('volante_almofada', almofada, (-.08, -.075, -.02), (.08, .075, .03), .0010, 2600, 'plastico_pad', 'miudo', M=I4, pai='volante')
    peca('volante_emblema', lambda p: OU(EMB(p, .0165, .0020), rmax(oct2(p[..., 0], p[..., 1], .0160, .0160, .0094, .001), np.abs(p[..., 2] + .0012) - .0008, .0004)), (-.018, -.018, -.003), (.018, .018, .0035), .0004, 1500, 'emblema', 'miudo', M=T_(0, -.002, .0214), pai='volante')
    peca('haste_seta', haste, (-.014, -.014, -.022), (.014, .014, .121), .0008, 1500, 'plastico_miudo', 'miudo', M=FV @ quadro((-.050, .010, -.098), (-1, .10, .10)))
    peca('haste_limpador', haste, (-.014, -.014, -.022), (.014, .014, .121), .0008, 1500, 'plastico_miudo', 'miudo', M=FV @ quadro((.050, .010, -.098), (1, .06, .10)))
    peca('console', console, (-.135, -.60, .20), (.135, .33, .63), .0018, 11000, 'plastico_baixo', 'painel', tira=lambda c: (c[:, 2] < .213) | (c[:, 1] < -.59))
    G = T_(0, YG, .399); peca('cambio_coifa', coifa, (-.062, -.075, -.002), (.062, .075, .086), .0011, 6500, 'courino', 'miudo', M=G); peca('cambio_moldura', moldura, (-.06, -.074, -.006), (.06, .074, .008), .0009, 1700, 'plastico_miudo', 'miudo', M=G)
    reg('cambio_haste', tubo([(0, 0, .070), (0, -.006, .110), (0, -.014, .150)], .0056, 12), 'cromo_gasto', 'miudo', M=G); peca('cambio_pomo', pomo, (-.03, -.03, -.042), (.03, .03, .026), .0008, 2600, 'pomo', 'miudo', M=G @ T_(0, -.017, .186) @ R_('x', 7))
    B = T_(0, .205, .425) @ R_('x', -13); peca('freio_mao', alavanca, (-.018, -.24, -.02), (.018, .025, .02), .0009, 4200, 'pega', 'miudo', M=B); reg('freio_mao_botao', torno([(0, 0), (.0068, 0), (.0068, .007), (.0055, .0095), (0, .0105)], 20), 'cromo_gasto', 'miudo', M=T_(0, -.234, 0) @ R_('x', 90), pai='freio_mao')
    for n, x, lx, ly, y, z, g in (('embreagem', .446, .027, .030, -.785, .375, 62), ('freio', .345, .034, .028, -.785, .375, 62), ('acelerador', .238, .020, .058, -.815, .335, 58)):
        M = T_(x, y, z) @ R_('x', -g); peca('pedal_' + n, sapata(lx, ly), (-lx - .004, -ly - .004, -.008), (lx + .004, ly + .004, .026), .0009, 2600, 'borracha_pedal', 'miudo', M=M)
        reg('pedal_' + n + '_braco', tubo([(0, 0, -.004), (0, .004, -.02), (0, -.06, -.045), (0, -.17, -.040), (0, -.27, .0)] if n != 'acelerador' else [(0, -.03, -.003), (0, -.05, -.02), (0, -.13, -.035), (0, -.24, -.015)], .0062, 8, chato=(.7, 1.3)), 'aco_preto', 'miudo', M=I4, pai='pedal_' + n)
    # difusores: aro, caixa, laminas soltas com o pivo no proprio eixo
    peca('difusor_aro', d_aro, (-.05, -.04, -.012), (.05, .04, .006), .0008, 1700, 'plastico_miudo', 'miudo', inst=VE); peca('difusor_caixa', d_fundo, (-.05, -.04, -.054), (.05, .04, -.006), .0012, 700, 'preto_fundo', 'miudo', inst=VE)
    vs = [-.0195, -.0065, .0065, .0195]; g = [(-14, -14, -14, -14), (9, 9, 9, 9), (4, 4, 22, 4), (-8, -8, -8, -8)]
    for nm, L, ids in (('larga', DA - .0068, (1, 2)), ('curta', DA - .0152, (0, 3))): peca('difusor_lamina_' + nm, d_lam(L), (-L - .002, -.003, -.011), (L + .002, .003, .011), .0006, 420, 'plastico_miudo', 'miudo', inst=[VE[k] @ T_(0, vs[i], -.0085) @ R_('x', g[k][i]) for k in range(4) for i in ids])
    peca('difusor_aba', d_aba, (-.008, -.005, .005), (.008, .005, .017), .0005, 300, 'plastico_miudo', 'miudo', inst=[VE[k] @ T_(0, vs[1], -.0085) @ R_('x', g[k][1]) for k in range(4)])
    peca('difusor_vertical', d_vert, (-.035, -.032, -.010), (.035, .032, .010), .0007, 900, 'preto_fundo', 'miudo', inst=[M @ T_(0, 0, -.030) @ R_('y', 12 * (1 if k in (0, 3) else -1)) for k, M in enumerate(VE)])
if __name__ == '__main__':
    faz(); print(sum(len(q['F']) * len(q['inst'] or [1]) for q in P))
