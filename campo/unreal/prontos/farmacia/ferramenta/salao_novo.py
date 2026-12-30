# Peça 1, o salão: ilha de degraus que o Seu Agenor fez e pintou, cestões, cestinhas, longarina virada para o balcão, filtro de barro, ventilador, cartaz e fio.
import json, numpy as np; from g import *; from base import ripa, almofada, varre, torno, circ, curvo, grade, retred, T, PI, TAU
A = json.load(open(AQ + '/atlas_salao.json'))['at'] if os.path.exists(AQ + '/atlas_salao.json') else json.load(open('/tmp/atlas_salao.json'))['at']; MT = 'M_fa_salao'; r = np.random.default_rng(83); K = Cena()
def cola(U, k, giro=0, frac=1., canto=None):      # encaixa a peça num retalho do atlas; cada peça pega um pedaço diferente
    U = np.asarray(U, float); U = U[:, ::-1] if giro else U; U = (U - U.min(0)) / (np.ptp(U, 0) + 1e-9); a = A[k]; w = np.array([a[2] - a[0], a[3] - a[1]]); f = np.broadcast_to(np.asarray(frac, float), 2); o = r.random(2) * (1 - f) if canto is None else np.asarray(canto); return np.array(a[:2]) + (U * f + o) * w
def caixa(n, w, d, h, M, k, rr=.002, s=1, frac=.5, C=1., eixo=(0, 1)):      # bloco de quina quebrada, base em z = 0; UV pela face
    V, F, _ = almofada(w, d, h, min(rr, h / 2.2, w / 2.2, d / 2.2), s + 1); V = np.asarray(V, float); I = tris(F); c = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]); e = np.abs(c).argmax(1); L = max(w, d, h); P = V[I].reshape(-1, 3); e = np.repeat(e, 3); u = np.where(e[:, None] == 0, P[:, [1, 2]], np.where(e[:, None] == 1, P[:, [0, 2]], P[:, [0, 1]])); u = (u - u.min(0)) / L; u = u[:, ::-1] if (d > w and d > h) or h > max(w, d) else u; a = A[k]; o = r.random(2) * (1 - frac); uv = np.array(a[:2]) + (o + np.clip(u, 0, 1) * frac) * [a[2] - a[0], a[3] - a[1]]; K.poe(n, P, np.arange(len(P)).reshape(-1, 3), uv, MT, C, M, 50)
def tubo(n, p, rr, k, lad=8, passo=5, C=1., M=None, tampa=True): p = curvo(p, passo) if passo else np.array(p, float); V, F, U = varre(p, circ(rr, lad), tampa=tampa); K.poe(n, V, F, cola(U, k, 0, (1, min(1., float(np.ptp(U[:, 1])) + .05))), MT, C, M, 60)
def giro(n, pf, k, M, lad=20, sua=3, C=1.): V, F, U = torno(curvo(pf, sua) if sua else pf, lad); K.poe(n, V, F, cola(U, k), MT, C, M, 50)
def papel(n, k, w, h, M, cur=.0, nx=2, ny=3, C=1.):      # frente para -y, com barriga; cur em metros
    V, F, U = grade(nx, ny, lambda s, t: ((s - .5) * w, -cur * (1 - (2 * s - 1) ** 2) * (.4 + .6 * (1 - t)) - .6 * cur * (1 - t) ** 3, (t - .5) * h)); a = A[k]; K.poe(n, V, F, np.array([a[0], a[3]]) + U * [a[2] - a[0], a[1] - a[3]], MT, C, M, 80)
# ---------- ilha de degraus: compensado e ripa, pintada duas vezes, azul por cima do creme. O degrau do meio cedeu
IX, IY0, IY1 = .95, 1.70, 3.56; DEG = [(.40, .24, .22), (.24, .12, .50), (.12, 0, .78)]; L = IY1 - IY0; ym = (IY0 + IY1) / 2
for y in (IY0 + .012, ym, IY1 - .012):      # três laterais em escada
    pts = [(.40, .03), (.40, .20), (.24, .20), (.24, .48), (.12, .48), (.12, .76)]; pts = pts + [(-a, b) for a, b in pts[::-1]]; V = np.array([(IX + a, y + s, b) for s in (-.009, .009) for a, b in pts]); m = len(pts); F = [(i, (i + 1) % m, (i + 1) % m + m, i + m) for i in range(m)]
    tp = [(0, 1, 2), (0, 2, 9), (2, 3, 4), (2, 4, 7), (4, 5, 6), (4, 6, 7), (2, 7, 9), (7, 8, 9), (9, 10, 11), (9, 11, 0)]; F += [t[::-1] for t in tp] + [tuple(i + m for i in t) for t in tp]; U = np.array([(b, a) for s in (0, 1) for a, b in pts]); K.poe('ilha', V, F, cola(U, 'petroleo_b', 1), MT, .92, None, 30)
def degrau(sx, i, a, b, z):      # v = 0 do retalho, onde a tinta lascou, fica na beira
    w = a - b if b else 2 * a; V, F, U = ripa(L, w, .018, .003, 6, 40 + i * 3 + int(sx), .002, 1); V = np.asarray(V); V[:, 2] -= (.006 if i == 1 and sx < 0 else 0) * (1 - (V[:, 0] / L * 2) ** 2) ; k = ('petroleo', 'petroleo_b')[(i + (sx > 0)) % 2]; e = A[k]; v = np.clip(.02 + (w / 2 - V[:, 1]) / w * .8 + (-V[:, 2]) * 3, .0, 1); u = V[:, 0] / L + .5; uv = np.stack([e[0] + u * (e[2] - e[0]), e[1] + v * (e[3] - e[1])], -1); K.poe('ilha', V, F, uv, MT, 1., T(IX + sx * (a + b) / 2 if b else IX, ym, z - .009, 0, 0, -PI / 2 if sx > 0 else PI / 2), 35)
for i, (a, b, z) in enumerate(DEG): [degrau(sx, i, a, b, z) for sx in ((-1, 1) if b else (1,))]
for sx in (-1, 1):      # espelho de cada degrau e filete que não deixa o frasco cair
    for a, z0, z1 in ((.396, .03, .20), (.236, .24, .48), (.116, .52, .76)): caixa('ilha', .010, L - .03, z1 - z0, T(IX + sx * a, ym, z0), 'petroleo_b', .001, 1, .9, .80)
    for a, z in ((.394, .22), (.234, .50), (.114, .78)): caixa('ilha', .010, L, .022, T(IX + sx * a, ym, z), 'pinho', .002, 1, .9, .9)
[caixa('ilha', .74, .05, .03, T(IX, y, 0), 'pinho', .003, 1, .8, .7) for y in (IY0 + .1, ym, IY1 - .1)]
caixa('ilha', .02, .02, .62, T(IX, IY0 + .03, .76), 'pinho', .002); papel('ilha', 'fulo', .30, .42, T(IX, IY0 + .017, 1.18, .02), .006)
# ---------- cestão de arame, ferro redondo soldado
CEST = [(2.42, 1.12, .06, 'fulo'), (-1.35, 1.10, -.05, 'ponta')]; CW, CD, CZ0, CZ1 = .62, .44, .40, .80
def cestao(x, y, a, nm, cart):
    M = np.array(T(x, y, 0, 0, 0, a)); hw, hd = CW / 2, CD / 2
    def arame(p, rr=.0017, lad=4): V, F, U = varre(np.array(p, float), circ(rr, lad), tampa=False); K.poe(nm, V, F, cola(U, 'arame', 0, (1, .8)), MT, .9 + .1 * r.random(), M, 70)
    for z, rr in ((CZ1, .0045), (CZ0, .004), (.10, .004)): q = [(-hw, -hd, z), (hw, -hd, z), (hw, hd, z), (-hw, hd, z), (-hw, -hd, z)]; [arame([q[i], q[i + 1]], rr, 6) for i in range(4)]
    [arame([(sx * hw, sy * hd, 0.012), (sx * hw, sy * hd, CZ1)], .006, 6) for sx in (-1, 1) for sy in (-1, 1)]; [caixa(nm, .022, .022, .014, M @ np.array(T(sx * hw, sy * hd, 0)), 'borracha', .003) for sx in (-1, 1) for sy in (-1, 1)]
    for t in np.linspace(-hw, hw, 13)[1:-1]: arame([(t, -hd, CZ1), (t, -hd, CZ0), (t, hd, CZ0), (t, hd, CZ1)])
    for t in np.linspace(-hd, hd, 9)[1:-1]: arame([(-hw, t, CZ1), (-hw, t, CZ0), (hw, t, CZ0), (hw, t, CZ1)])
    for z in (.50, .60, .70): q = [(-hw, -hd, z), (hw, -hd, z), (hw, hd, z), (-hw, hd, z), (-hw, -hd, z)]; [arame([q[i], q[i + 1]]) for i in range(4)]
    if cart == 'ponta': papel(nm, 'ponta', .42, .26, M @ np.array(T(0, -hd - .008, .62, 0)), .004)
    else: arame([(hw - .03, hd, CZ1), (hw - .03, hd, 1.36)], .005, 6); papel(nm, 'fulo', .24, .336, M @ np.array(T(hw - .15, hd - .007, 1.20, .0, .03)), .004)
[cestao(*c[:3], f'cestao_{i + 1}', c[3]) for i, c in enumerate(CEST)]
# ---------- cestinha de plástico, solta: pilha na entrada e uma largada
def cestinha(n):
    a, b = np.array([.205, .140]), np.array([.165, .105]); H = .205; q = lambda s, z: s[None] * [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    def faixa(z0, z1, e): t0, t1 = z0 / H, z1 / H; A0, A1 = q(b + (a - b) * t0 + e, 0), q(b + (a - b) * t1 + e, 0); V = np.r_[np.c_[A0, np.full(4, z0)], np.c_[A1, np.full(4, z1)]]; return V
    V = faixa(0, .030, 0); K.poe(n, V, [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)] + [(3, 2, 1, 0)], cola(V[:, [0, 2]], 'plastico'), MT, .85)
    for z0, z1, e in ((.165, .205, .001), (.197, .207, .009)): V = faixa(z0, z1, e); K.poe(n, V, [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)], cola(V[:, [0, 2]], 'plastico', 0, (1, .3)), MT)
    V = np.r_[faixa(.205, .205, .001)[4:], faixa(.207, .207, .009)[4:]]; K.poe(n, V, [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)], cola(V[:, :2], 'plastico', 0, .3), MT, 1.)
    for lado, m in ((0, 11), (1, 8), (2, 11), (3, 8)):
        for j in range(m):
            for k_, t in enumerate(((j + .22) / m, (j + .78) / m)): pass
            c0, c1 = (lambda z, t: (lambda Q: Q[lado] + (Q[(lado + 1) % 4] - Q[lado]) * t)(q(b + (a - b) * z / H, 0))), None; V = np.array([[*c0(.028, (j + .24) / m), .028], [*c0(.028, (j + .76) / m), .028], [*c0(.168, (j + .76) / m), .168], [*c0(.168, (j + .24) / m), .168]]); K.poe(n, V, [(0, 1, 2, 3)], cola(np.array([(0, 0), (1, 0), (1, 1), (0, 1)]), 'plastico', 0, (.08, .8)), MT, .93)
    for s in (-1, 1): tubo(n, [(-.150, s * .148, .200), (-.146, s * .152, .245 if s > 0 else .150), (0, s * .156, .262 if s > 0 else .128), (.146, s * .152, .245 if s > 0 else .150), (.150, s * .148, .200)], .0045, 'ferro', 5, 2)
cestinha('cestinha')
# ---------- longarina: três lugares de costas para a gôndola, olhando o balcão
LX, LY = -1.47, 5.02
for x in (-.62, .62): caixa('longarina', .045, .46, .028, T(LX + x, LY + .02, .012), 'ferro', .006, 2); caixa('longarina', .04, .06, .34, T(LX + x, LY, .035), 'ferro', .004); [giro('longarina', [(0, 0), (.018, .001), (.016, .014), (0, .014)], 'borracha', T(LX + x, LY + .02 + s * .20, 0), 10, 0) for s in (-1, 1)]
caixa('longarina', 1.52, .05, .035, T(LX, LY, .365), 'ferro', .004, 1, .9)
for i, x in enumerate((-.50, 0, .50)):
    pn = 'courvin_fita' if i == 1 else 'courvin'; af = (.010, .022, .006)[i]
    def lug(s, t, af=af): X = (s - .5) * .44; y = (t - .5) * .42; e = np.clip(np.minimum(np.minimum(s, 1 - s), np.minimum(t, 1 - t)) / .10, 0, 1); return X, y, .428 + .030 * np.sqrt(1 - (1 - e) ** 2) - af * np.exp(-(X / .13) ** 2 - ((y + .02) / .12) ** 2) - .018 * np.clip((t - .82) / .18, 0, 1) ** 2
    V, F, U = grade(12, 12, lug); K.poe('longarina', V, F, cola(U, pn, 0, .96, (.02, .02)), MT, .97, T(LX + x, LY + .03, 0, 0, 0, 0), 70)
    def enc(s, t): X = (s - .5) * .43; z = t * .34; e = np.clip(np.minimum(np.minimum(s, 1 - s), np.minimum(t, 1 - t)) / .10, 0, 1); return X, -.215 - .10 * t + .05 * (2 * s - 1) ** 2 * .6 + .026 * np.sqrt(1 - (1 - e) ** 2) - .006 * np.exp(-(X / .12) ** 2 - ((z - .2) / .10) ** 2), .50 + z
    V, F, U = grade(10, 10, enc); K.poe('longarina', V, [f[::-1] for f in F], cola(U, 'courvin', 0, .8), MT, 1., T(LX + x, LY + .03, 0), 70)
    V, F, U = grade(6, 3, lambda s, t: ((s - .5) * .43, -.219 - .10 * t + .03 * (2 * s - 1) ** 2, .50 + t * .34)); K.poe('longarina', V, F, cola(U, 'ferro', 0, .8), MT, .9, T(LX + x, LY + .03, 0), 70); caixa('longarina', .40, .38, .012, T(LX + x, LY + .02, .412), 'ferro', .003, 1, .7); tubo('longarina', [(LX + x, LY - .10, .40), (LX + x, LY - .20, .44), (LX + x, LY - .235, .56), (LX + x, LY - .262, .70)], .011, 'ferro', 6, 2)
# ---------- filtro de barro na banqueta, junto da parede direita
FX, FY = 3.36, 3.34; fz = .46
for sx in (-1, 1):
    for sy in (-1, 1): tubo('banqueta', [(sx * .15, sy * .15, 0), (sx * .115, sy * .115, .435)], .014, 'verde', 6, 0)
    caixa('banqueta', .25, .016, .028, T(0, sx * .133, .17), 'verde'); caixa('banqueta', .016, .25, .028, T(sx * .133, 0, .22), 'verde')
giro('banqueta', [(0, .432), (.155, .432), (.165, .438), (.166, .452), (.158, .4585), (0, .459)], 'pinho', T(), 20, 0)
def filtro(n): giro(n, [(0, .002), (.095, .001), (.108, .010), (.118, .06), (.120, .13), (.113, .185), (.106, .195), (.111, .200), (.118, .206), (.121, .27), (.117, .345), (.105, .375), (.098, .380)], 'barro', T(), 22, 2); giro(n, [(.106, .380), (.110, .386), (.100, .396), (.05, .412), (.018, .416), (.014, .424), (.021, .434), (.018, .446), (0, .450)], 'barro', T(), 22, 2, .92); tubo(n, [(0, -.112, .055), (0, -.150, .055)], .008, 'branco', 8, 0); tubo(n, [(0, -.142, .058), (0, -.150, .040), (0, -.151, .026)], .0065, 'branco', 8, 2); caixa(n, .030, .008, .010, T(0, -.142, .063), 'ferro', .002)
filtro('filtro_de_barro')
def copos(n):
    for i in range(7): giro(n, [(.0225, i * .009), (.0325, i * .009 + .074), (.034, i * .009 + .075)], 'branco', T(.0006 * (i % 2), 0, 0), 12, 0)
copos('copos'); papel('cartazes', 'agua', .26, .15, T(3.612, FY, 1.13, 0, .03, -PI / 2), .004)
# ---------- ventilador de teto, na mancha do eletroduto velho
VX, VY, VZ = -1.35, 3.95, 2.98
giro('ventilador_de_teto', [(0, 3.40), (.060, 3.40), (.055, 3.365), (.016, 3.352), (.0125, 3.34), (.0125, 3.09), (.02, 3.085), (.075, 3.07), (.095, 3.045), (.095, 3.005), (.070, 2.99), (0, 2.985)], 'branco', T(VX, VY, 0), 20, 0); tubo('ventilador_de_teto', [(VX + .07, VY, 3.0), (VX + .071, VY, 2.86), (VX + .069, VY + .002, 2.62)], .0011, 'arame', 4, 3); giro('ventilador_de_teto', [(0, 0), (.006, .004), (.007, .014), (.003, .022), (0, .023)], 'pinho', T(VX + .069, VY + .002, 2.60), 8, 0)
giro('pas_do_ventilador', [(0, VZ - .035), (.05, VZ - .030), (.062, VZ - .01), (.060, VZ + .004), (0, VZ + .005)], 'branco', T(VX, VY, 0), 18, 0)
for i in range(4): M = T(VX, VY, VZ, 0, 0, i * PI / 2 + .35); caixa('pas_do_ventilador', .15, .028, .004, M @ T(.12, 0, -.004), 'arame', .001); V, F, U = grade(5, 2, lambda s, t: (.16 + .46 * s, (t - .5) * (.105 + .035 * s), .010 * (t - .5) * 2 - (.006, .006, .013, .006)[i] * s * s)); V2 = V - [0, 0, .006]; n_ = len(V); B = [0, 1, 2, 3, 4, 5, 11, 17, 16, 15, 14, 13, 12, 6]; K.poe('pas_do_ventilador', np.r_[V, V2], F + [tuple(n_ + k for k in f[::-1]) for f in F] + [(B[k], B[(k + 1) % 14] , n_ + B[(k + 1) % 14], n_ + B[k]) for k in range(14)], np.r_[cola(U, 'aco', 0, .9), cola(U, 'aco', 0, .9)], MT, .93, M, 40)
# ---------- cartaz no fio de nylon, dos dois lados, e placa de setor em corrente
def pend(k, x, y, z, w, h, rz, cur=.010, fio=True):
    M = T(x, y, z, 0, .02 * r.normal(), rz); [papel('cartazes', k, w, h, M @ (T(0, -.0015) if s else T(0, .0015, 0, 0, 0, PI)), 0 if not fio else .0) for s in (0, 1)]; caixa('cartazes', w + .01, .006, .012, M @ T(0, 0, h / 2 - .006), 'branco', .001)
    for s in (-1, 1): p = M @ T(s * w * .42, 0, h / 2).translation if 0 else np.array(M @ T(s * w * .42, 0, h / 2))[:3, 3]; tubo('cartazes', [p, (p[0] + .02 * s, p[1], 3.397)], .0010, 'arame', 3, 0, tampa=False)
pend('gen', -2.50, 3.62, 2.52, .34, .476, .10); pend('sol', -.12, 2.85, 2.50, .36, .504, -.14); pend('fralda', 2.15, 2.05, 2.50, .36, .504, .22); pend('higiene', -2.52, 1.62, 2.60, .84, .22, 0); pend('bebe', -4.85, 2.7, 2.60, .84, .22, .02); pend('remedio', -4.80, 5.62, 2.60, .84, .22, -.02); pend('xampu', -.35, 4.95, 2.55, .32, .448, .35)
papel('cartazes', 'xampu', .40, .56, T(-3.75, 1.744, .98, 0, .012), .003); papel('cartazes', 'fralda', .40, .56, T(-3.75, 4.757, .92, 0, -.02, PI), .004); papel('cartazes', 'fila', .30, .18, T(-.30, 6.462, .74, 0, .03), .004)
# ---------- expositor de papelão na ponta da ilha, de frente para o balcão; bandeja de cima quase no fim
EX, EY = .95, 3.765; EZ = (.12, .42, .72)
for sx in (-1, 1): caixa('expositor', .006, .30, .90, T(EX + sx * .21, EY, 0), 'papelao', .001, 1, .9)
caixa('expositor', .42, .006, .90, T(EX, EY - .15, 0), 'papelao', .001, 1, .9)
for z in EZ: caixa('expositor', .414, .29, .006, T(EX, EY, z - .006), 'papelao', .001, 1, .9); caixa('expositor', .426, .005, .055, T(EX, EY + .150, z - .010, .06), 'papelao', .001, 1, .9, .9)
papel('expositor', 'maruim', .42, .238, T(EX, EY - .1455, 1.018, -.03, 0, PI), 0); papel('expositor', 'maruim', .42, .238, T(EX, EY - .1475, 1.018, .03), 0)
# ---------- muleta e bengala que o Seu Agenor empresta, no canto da porta
def muleta(n):
    [tubo(n, [(sx * .012, 0, .05), (sx * .02, 0, .50), (sx * .062, 0, .74), (sx * .066, 0, 1.22)], .0095, 'arame', 6, 3) for sx in (-1, 1)]; tubo(n, [(0, 0, .02), (0, 0, .46)], .010, 'arame', 6, 0); giro(n, [(0, 0), (.019, .001), (.017, .03), (.011, .045)], 'borracha', T(), 10, 0); tubo(n, [(-.064, 0, .80), (.064, 0, .80)], .014, 'borracha', 8, 0); V, F, U = almofada(.17, .036, .045, .016, 3); K.poe(n, V, F, cola(U, 'borracha'), MT, 1., T(0, 0, 1.205), 60)
def bengala(n): tubo(n, [(0, 0, .02), (.002, 0, .45), (0, 0, .82), (.004, 0, .87), (.035, 0, .905), (.075, 0, .895), (.092, 0, .855)], .0095, 'pinho', 7, 3); giro(n, [(0, 0), (.015, .001), (.013, .03), (0, .03)], 'borracha', T(), 10, 0)
muleta('muleta'); bengala('bengala')
# ---------- fita da fila, gasta no meio, onde pisam
for j, (x0, x1, y, a) in enumerate(((-.42, .16, 5.62, .010), (.19, .52, 5.625, .013), (-.42, .10, 4.98, -.015), (.24, .50, 4.985, .03))):
    m = 8; X = np.linspace(x0, x1, m + 1); b = lambda q: y + q * .024 + r.normal(0, .0007, m + 1) + a * (X - x0); lo, hi = b(-1), b(1); X0, X1 = X.copy(), X.copy(); X0[0] += r.uniform(0, .02); X1[0] += r.uniform(0, .02); X0[-1] -= r.uniform(0, .03); X1[-1] -= r.uniform(0, .02); V = np.r_[np.c_[X0, lo, np.full(m + 1, .0032)], np.c_[X1, hi, np.full(m + 1, .0032)]]; K.poe('fita_da_fila', V, [(i, i + 1, i + 1 + m + 1, i + m + 1) for i in range(m)], cola(V[:, :2], 'fita', 0, ((x1 - x0) / .6, 1)), MT, .95)
# ---------- fio: extensão que desce da tomada, corre pelo rodapé e liga o carregador na cadeira do Agenor
px = 3.612; tubo('fio', [(px - .025, 3.95, 1.275), (px - .035, 3.955, 1.15), (px - .02, 3.99, .8), (px - .012, 4.0, .45), (px - .03, 4.02, .12), (px - .05, 4.10, .012), (px - .16, 4.22, .006), (px - .10, 4.42, .006), (px - .07, 4.62, .006), (px - .055, 4.80, .008)], .0035, 'branco', 6, 5, .9); caixa('fio', .045, .20, .028, T(px - .06, 4.90, .0, 0, 0, .06), 'branco', .005, 2, .6, .85); [caixa('fio', .026, .030, .024, T(px - .061, 4.85 + i * .055, .0275), 'ferro', .003) for i in (0, 1)]; tubo('fio', [(px - .061, 4.85, .05), (px - .10, 4.80, .09), (px - .22, 4.72, .02), (px - .30, 4.62, .006), (px - .26, 4.52, .004), (px - .18, 4.45, .22), (px - .22, 4.40, .455)], .0018, 'ferro', 5, 5)
tubo('fio', [(-3.45, 3.0, 3.385), (-3.36, 3.3, 3.31), (-3.1, 3.55, 3.30), (-2.85, 3.80, 3.36), (-2.7, 3.94, 3.385)], .003, 'ferro', 5, 4); caixa('fio', .075, .075, .035, T(-3.45, 2.98, 3.355), 'branco', .004, 2); caixa('fio', .07, .07, .03, T(-2.7, 3.95, 3.362), 'branco', .004, 2)
# ---------- escada de três degraus, encostada onde falta repor
def escada(n):
    for sx in (-1, 1): tubo(n, [(sx * .19, -.28, .01), (sx * .17, -.02, .72), (sx * .10, .0, 1.02), (0, .005, 1.05)], .011, 'arame', 6, 2); tubo(n, [(sx * .185, .26, .01), (sx * .165, .02, .70)], .010, 'arame', 6, 0)
    for z, y in ((.235, -.197), (.47, -.111), (.70, -.03)): caixa(n, .36, .13, .022, T(0, y + .02, z), 'borracha', .004, 1, .8); caixa(n, .37, .012, .030, T(0, y - .048, z - .006), 'aco', .003, 1, .6)
    [tubo(n, [(sx * .183, -.12, .44), (sx * .177, .13, .40)], .004, 'ferro', 4, 0) for sx in (-1, 1)]
escada('escadinha')
# ---------- caixa aberta no corredor, da reposição que parou no meio
def aberta(n):
    w, d, h = .44, .32, .26
    for s in (-1, 1): caixa(n, w, .005, h, T(0, s * d / 2, 0), 'papelao', .001, 1, .8); caixa(n, .005, d, h, T(s * w / 2, 0, 0), 'papelao', .001, 1, .7, .94); caixa(n, w - .01, .004, d * .48, T(0, s * d / 2, h - .002, -s * 2.2), 'papelao', .001, 1, .7, 1.05); caixa(n, .004, d - .01, .15, T(s * w / 2, 0, h - .002, 0, s * (2.05 if s > 0 else 2.6)), 'papelao', .001, 1, .6, .97)
    caixa(n, w, d, .006, T(), 'papelao', .001, 1, .9, .8)
aberta('caixa_aberta')
SOLTAS = ('cestinha', 'banqueta', 'filtro_de_barro', 'copos', 'escadinha', 'caixa_aberta', 'muleta', 'bengala'); INFO = dict(cestinha=(.45, 'plastico'), banqueta=(2.2, 'madeira'), filtro_de_barro=(5.5, 'ceramica'), copos=(.03, 'plastico'), escadinha=(4.2, 'metal'), caixa_aberta=(.4, 'papelao'), muleta=(.9, 'metal'), bengala=(.4, 'madeira'))
# onde: x, y, z do pé, giro, tomba, deita
OND = {'cestinha': [(.98, 1.20 + .003 * i * (-1) ** i, .0005 + .062 * i, .04 * np.sin(i * 2.3) + PI / 2 * 0, 0, 0) for i in range(6)] + [(.42, 6.18, .0005, .5, 0, 0)], 'banqueta': [(FX, FY, .0005, .2, 0, 0)], 'filtro_de_barro': [(FX + .02, FY + .01, .460, -PI / 2 + .1, 0, 0)], 'copos': [(FX - .07, FY - .118, .4597, 0, 0, 0)], 'escadinha': [(-5.18, 6.72, .0005, 1.35, 0, 0)], 'caixa_aberta': [(-4.95, 6.12, .0005, .28, 0, 0)], 'muleta': [(3.50, 1.30, .0005, -PI / 2 + .1, 0, .12), (3.485, 1.44, .0005, -PI / 2 - .15, 0, .14)], 'bengala': [(3.52, 1.10, .0005, 2.9, .10, 0)]}
PAPELAO = [('caixa_papelao_44', -5.62, 7.72, 0, .03), ('caixa_papelao_44', -5.64, 8.13, 0, -.05), ('caixa_papelao_34', -5.60, 7.74, 1, .12), ('caixa_papelao_30', -5.70, 8.50, 0, .02), ('caixa_papelao_30', -5.66, 8.12, 1, .2), ('caixa_papelao_34', -5.12, 8.52, 0, -.08), ('caixa_papelao_34', -5.79, 1.55, 9, PI / 2 + .04), ('caixa_papelao_30', -5.78, 2.05, 9, PI / 2 - .05), ('caixa_papelao_30', -5.79, 3.62, 9, PI / 2 + .02), ('caixa_papelao_34', -5.80, 5.3, 9, PI / 2 - .03), ('caixa_papelao_30', -5.79, 6.6, 9, PI / 2 + .06)]
