# Monta os 8 m da rua: casca (chão, guia, parede, porta) com a textura pintada, e as peças modeladas. Grava /tmp/r/rua.blend. python3 monta.py
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ + '/..']
import bpy; from base import *; from pinta import z_rua, z_calc, TMP, UN, ss as ss_
from porta import curva, amassa, LP, HP, GO
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; g = rnd(5); CONJ = {}
t = open(AQ + '/../canto.py').read(); TR = [l for l in t.split('\n') if l.startswith(('def quina', 'def esmalte', '    n = Nos(nome); p = n.por_peca(); pin', 'def madeira', '    n = Nos(nome); p = n.por_peca(k=13); v', 'def metal', "    n = Nos(nome); q = n.faixa(n.ruido(26", 'def plano', 'def imagem', "def tubo("))]; exec('\n'.join(TR), globals()); TMPC = '/tmp/c/'
CJ = 'ferro'; CAPT = None
_poe = poe
def poe(me, nome=None, M=None, **k):
    o = _poe(me, nome, M); o['conj'] = CJ; CAPT is not None and CAPT.append(o); return o
def tubo(p, r, mat_, n_=6, k=12, nome='tubo', cur=True): V, F, U = varre(curvo(p, n_) if cur else np.asarray(p, float), circ(r, k)); return poe(malha(nome, V, F, mat_, U))
def bloco(w, d, h, r, mat_, M_, nome='bloco', s=4): V, F, U = almofada(w, d, h, r, s); return poe(malha(nome, V, F, mat_, U), M=M_)      # base em z=0
def chapa3(nome, f, nx, ny, mat_, M_=None, esp=0): V, F, U = grade(nx, ny, f); return poe(malha(nome, V, F, mat_, U), M=M_)
def lathe(perf, n, mat_, M_, nome='torno', c=6): q = torno(curvo(perf, c) if c else perf, n); return poe(malha(nome, q[0], q[1], mat_, q[2]), M=M_)
# ================================================================ casca
CA = np.load(TMP + 'calcada.npz', allow_pickle=True); AS = np.load(TMP + 'asfalto.npz'); PA = np.load(TMP + 'parede.npz')
from scipy.interpolate import RegularGridInterpolator as RG
hc = RG((CA['s'], CA['x']), CA['h'], bounds_error=False, fill_value=None); ha = RG((-AS['y'], AS['x']), AS['h'], bounds_error=False, fill_value=None); hp = RG((-PA['z'], PA['x']), PA['h'], bounds_error=False, fill_value=None)
def zc(x, y): return float(z_calc(x, y) + hc([[-9.03 - y, x]])[0])      # altura de verdade da calçada
def za(x, y): return float(z_rua(x, y) + ha([[-y, x]])[0])
def zz(x, y): return zc(x, y) if y > -10.31 else za(x, y)
def textu(nome, base, emi=None):      # material de textura pronta
    n = Nos(nome); i = n.img(TMP + base + '_cor.jpg'); o = n.img(TMP + base + '_orm.jpg'); o[0].node.image.colorspace_settings.name = 'Non-Color'; s = n.n('SeparateColor'); n.liga(o[0], s.inputs[0]); q = None
    if os.path.exists(TMP + base + '_normal.jpg'): N = n.img(TMP + base + '_normal.jpg'); N[0].node.image.colorspace_settings.name = 'Non-Color'; q = n.n('NormalMap'); n.liga(N[0], q.inputs[1]); q = q.outputs[0]
    if emi: n.liga(n.img(TMP + emi)[0], n.b.inputs['Emission Color']); n.b.inputs['Emission Strength'].default_value = 1.
    return n.fim(i[0], s.outputs[1], q, Metallic=s.outputs[2])
def casca(nome, V, F, UV, base, emi=None): me = malha(nome, V, F, textu('M_' + base[2:], base, emi), UV); o = _poe(me, nome); o['pronto'] = base; return o
# calçada e guia: a volta da parede até a cara da guia, com a quina redonda
sv, xv = CA['s'], CA['x']; ny = len(sv); R = .028; s0 = 1.28 - R * .43
pf = []      # (y, dz, ny, nz) em função de s
for s in sv:
    if s <= 1.255: pf.append((-9.03 - s, 0., 0., 1.))
    else:
        a = min((s - 1.255) / R, PI / 2 * .93); rest = max(0, s - 1.255 - R * PI / 2 * .93); y = -9.03 - 1.255 - R * math.sin(a) - rest * math.sin(.11); z = -R * (1 - math.cos(a)) - rest * math.cos(.11); pf.append((y, z, -math.sin(a), math.cos(a)))
pf = np.array(pf); XX, _ = np.meshgrid(xv, sv); base_ = z_calc(XX, np.maximum(pf[:, :1], -10.31)); H = CA['h']; V = np.stack([XX, pf[:, :1] + H * pf[:, 2:3], base_ + pf[:, 1:2] + H * pf[:, 3:4]], -1); nx = len(xv); F = []; BL = (4.90, 5.66)
for j in range(ny - 1):
    for i in range(nx - 1):
        xm = (xv[i] + xv[i + 1]) / 2
        if BL[0] < xm < BL[1] and 1.335 < (sv[j] + sv[j + 1]) / 2: continue      # boca de lobo
        F.append((j * nx + i, (j + 1) * nx + i, (j + 1) * nx + i + 1, j * nx + i + 1))
SX, SY = np.meshgrid((xv + 1.1) / 8, 1 - sv / 1.46); casca('calcada_e_guia', V.reshape(-1, 3), F, np.stack([SX, SY], -1).reshape(-1, 2), 'T_rua_calcada')
ax, ay = AS['x'], AS['y']; XX, YY = np.meshgrid(ax, ay); Zr = z_rua(XX, np.minimum(YY, -10.5)) + (np.minimum(YY, -10.5) - YY) * -.03 + AS['h']; V = np.stack([XX, YY + np.where(np.arange(len(ay)) == 0, .03, 0)[:, None], Zr], -1); nx, ny = len(ax), len(ay); F = [(j * nx + i, (j + 1) * nx + i, (j + 1) * nx + i + 1, j * nx + i + 1) for j in range(ny - 1) for i in range(nx - 1)]; casca('asfalto', V.reshape(-1, 3), F, np.stack([(XX + 1.1) / 8, 1 + (YY + 10.31) / 5.12], -1).reshape(-1, 2), 'T_rua_asfalto')
_za = RG((-ay, ax), Zr, bounds_error=False, fill_value=None); za = lambda x, y: float(_za([[-y, x]])[0])
# parede: três pedaços do atlas, com volta de 6 cm no vão e na quina
FR = -9.092
def pano(nome, x0, x1, z0, z1, ux, uy, uw, uh, xa, xb, za_, zb, beiras, p=.016):
    nx, nz = int((x1 - x0) / p), int((z1 - z0) / p); x, z = np.linspace(x0, x1, nx + 1), np.linspace(z0, z1, nz + 1); X, Z = np.meshgrid(x, z); h = hp(np.stack([-Z, X], -1).reshape(-1, 2)).reshape(X.shape); Y = FR - h; bx = np.ones_like(X)
    if 'd' in beiras: Y = Y + .030 * (1 - ss(x1, x1 - .035, X)) ** 2
    if 'e' in beiras: Y = Y + .030 * (1 - ss(x0, x0 + .035, X)) ** 2
    if 't' in beiras: Y = Y + .028 * (1 - ss(z1, z1 - .035, Z)) ** 2
    if 'b' in beiras: Y = Y + .030 * (1 - ss(z0, z0 + .03, Z)) ** 2 * ss(-.2, -.05, X) * ss(5.88, 5.78, X)
    U = np.stack([(ux + (X - xa) / (xb - xa) * uw) / 4096, 1 - (uy + (zb - Z) / (zb - za_) * uh) / 4096], -1); V = np.stack([X, Y, Z], -1).reshape(-1, 3); UU = U.reshape(-1, 2); w = nx + 1; F = [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(nz) for i in range(nx)]; V = [V]; UL = [UU]; k = w * (nz + 1)
    for c, idx in (('d', [j * w + nx for j in range(nz + 1)]), ('e', [j * w for j in range(nz + 1)]), ('b', list(range(w))), ('t', [nz * w + i for i in range(w)])):      # volta até a parede velha
        if c not in beiras: continue
        q = V[0][idx].copy(); q[:, 1] = -9.0; V.append(q); UL.append(UU[idx] + ((-.004, 0) if c == 'd' else (.004, 0) if c == 'e' else (0, .004) if c == 'b' else (0, -.004))); n = len(idx)
        F += [(idx[i], idx[i + 1], k + i + 1, k + i) if c in 'et' else (idx[i + 1], idx[i], k + i, k + i + 1) for i in range(n - 1)]; k += n
    casca(nome, np.concatenate(V), F, np.concatenate(UL), 'T_rua_parede')
pano('parede_faixa', -1.1, 6.9, 2.80, 5.2, 0, 0, 4096, 1240, -1.1, 6.9, 2.78, 5.2, 'dtb'); pano('parede_esquerda', -1.1, -.105, -.14, 2.80, 0, 1256, 1000, 2840, -1.1, -.08, -.46, 2.82, 'd'); pano('parede_direita', 5.80, 6.9, -.46, 2.80, 1016, 1256, 1120, 2840, 5.75, 6.9, -.46, 2.82, 'ed')
# porta de aço: a cortina inteira, gomo por gomo; a mesma malha serve às três
def cortina(nome, x0, z0, z1, desce=0., y=-9.165):      # mostra a parte de baixo da cortina, da barra para cima
    nz = int(round((z1 - z0) / GO * 14)); nx = 150; x, z = np.linspace(0, LP, nx + 1), np.linspace(0, z1 - z0, nz + 1); X, Z = np.meshgrid(x, z); am = amassa(X, Z); lad = np.minimum(1, np.minimum(X, LP - X) / .05); Y = y - curva((Z / GO) % 1) - am * lad; V = np.stack([x0 + X, Y, z0 + Z], -1).reshape(-1, 3); w = nx + 1; casca(nome, V, [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(nz) for i in range(nx)], np.stack([X / LP, Z / HP], -1).reshape(-1, 2), 'T_rua_porta')
cortina('porta_direita_baixada', 3.440, .085, 2.52); cortina('porta_esquerda_recolhida', -.075, 2.20, 2.52); PORTAX = (3.440, -.075)
# letreiro: caixa com um tubo morto
LX0, LX1, LZ0, LZ1, LY = 1.09, 4.61, 2.885, 3.625, -9.300; casca('letreiro_face', *grade(24, 6, lambda s, t: (LX0 + .02 + (LX1 - LX0 - .04) * s, LY + .004 - .006 * np.sin(PI * s) * np.sin(PI * t), LZ0 + .02 + (LZ1 - LZ0 - .04) * t)), 'T_rua_letreiro', 'T_rua_letreiro_brilho.jpg')
# ================================================================ materiais das peças
FERRO = metal('ferro_velho', '4a4744', .5, .9); GALV = metal('galvanizado', '9a9c9a', .38, .35); ACO2 = metal('aco2', 'a9aaa7', .28); PINT = esmalte('grade_pintada', '77837d', '8b958f', .75, '5a2a16', .42); CINZA = esmalte('caixa_luz', '8d9290', '7b817f', .62, '6b3a1c', .40); AZUL = plano('azul_hidro', '1f4f8a', .35); PRETO = plano('preto', '17140f', .32); PVC = plano('pvc', 'b9b3a2', .42, .0004); FIOP = plano('fio_preto', '141311', .34); FIOV = plano('fio_velho', '55504a', .6); BORR = plano('borracha2', '161412', .7); MADV = madeira('cabo', '7a6248', '9c8565', .7, .55); BRANCO = plano('plast_branco', 'cfcabd', .4); LATAO = metal('latao', 'a88240', .32); VERC = plano('verde_plast', '2a7a4a', .4)
n = Nos('concreto_velho'); P = n.coord('Generated') if 0 else n.geo('Position'); c = n.mist(lin('7d776b'), lin('57534a'), n.faixa(n.ruido(3, P, 7, .6), .35, .7)); c = n.mist(c, lin('1d1a14'), n.mat('MULTIPLY', n.faixa(n.fresta(.08), .85, .25), .8)); c = n.mist(c, lin('27331a'), n.mat('MULTIPLY', n.faixa(n.ruido(9, P, 6), .58, .72), .6)); CONC = n.fim(c, n.faixa(n.ruido(20, P, 4), .3, .7, .35, .75), n.relevo(n.ruido(120, P, 6, .7), .003, .8))
n = Nos('granilite'); P = n.geo('Position'); v = n.vor(95, P, 'F1', 'Color'); e = n.vor(95, P, 'DISTANCE_TO_EDGE'); pd = n.faixa(e, .06, .12); c = n.mist(lin('6e2b20'), n.mist(lin('b5a48c'), lin('4a3a34'), n.faixa(n.eixo(v, 0), .55, .6)), n.mat('MULTIPLY', pd, n.faixa(n.eixo(v, 1), .35, .4))); ga = n.faixa(n.ruido(2.5, P, 7, .6), .40, .66); c = n.mist(c, lin('6d665b'), n.mat('MULTIPLY', ga, .75)); c = n.mist(c, lin('191511'), n.mat('MULTIPLY', n.faixa(n.fresta(.06), .85, .3), .75)); GRAN = n.fim(n.mist(c, (0, 0, 0, 1), .30), n.mist(.22, .5, ga), n.relevo(n.ruido(90, P, 5), .0012, .6))
n = Nos('casca_toco'); P = n.coord(); u = n.coord('UV'); f = n.vor(26, n.mapa(P, (1, 1, .22)), 'DISTANCE_TO_EDGE'); c = n.mist(lin('1c140d'), lin('5e4c39'), n.faixa(f, .0, .22)); c = n.mist(c, lin('39451f'), n.mat('MULTIPLY', n.faixa(n.ruido(12, P, 6), .52, .66), .8)); CASC = n.fim(n.mist(c, (0, 0, 0, 1), .3), .55, n.relevo(n.mat('ADD', n.faixa(f, 0, .2), n.mat('MULTIPLY', n.ruido(90, P, 5), .3)), .010, 1.))
n = Nos('corte_toco'); P = n.coord(); q = n.n('VectorMath', operation='LENGTH'); n.liga(n.mapa(P, (1, 1, 0)), q.inputs[0]); an = n.mat('SINE', n.mat('ADD', n.mat('MULTIPLY', q.outputs[1], 620), n.mat('MULTIPLY', n.ruido(9, P, 3), 14))); c = n.mist(lin('8a6a42'), lin('5a4026'), n.faixa(an, -.6, .9)); c = n.mist(c, lin('2a2018'), n.faixa(n.ruido(8, P, 7), .45, .72, 0, .85)); COR_ = n.fim(n.mist(c, (0, 0, 0, 1), .35), .5, n.relevo(n.ruido(70, n.mapa(P, (1, .12, 1)), 5), .003, 1.))
def m_folha2(nome, a, b, rug=.28): n = Nos(nome); u = n.coord('UV'); m = n.mat('ABSOLUTE', n.mat('SUBTRACT', n.eixo(u, 0), .5)); p = n.por_peca(); c = n.mist(lin(a), lin(b), n.ruido(30, p, 5)); c = n.mist(c, lin('d6c48a'), n.mat('MULTIPLY', n.faixa(m, .05, .02), .5)); c = n.mist(c, lin('2b1a0c'), n.mat('MULTIPLY', n.faixa(n.ruido(60, p, 6), .56, .68), .8)); return n.fim(c, rug, n.relevo(m, .001, .6), Subsurface_Weight=.05, Subsurface_Scale=.002)
FO1 = m_folha2('folha_amarela', 'b8862a', '8a5a1c'); FO2 = m_folha2('folha_marrom', '5e3a1a', '3a2412'); FO3 = m_folha2('folha_verde2', '4d6b22', '6f8a30'); CAPIM = m_folha2('capim', '3a5a1a', '66802c', .35)
# ================================================================ degrau, porta, toldo
CJ = 'pedra'; DX0, DX1 = -.105, 5.80
def degrau(s, t):      # t dá a volta: do fundo, tampo, quina gasta, cara, até a calçada
    x = DX0 + (DX1 - DX0) * s; pe = np.interp(x, np.linspace(DX0, DX1, 60), [zc(q, -9.27) - .03 for q in np.linspace(DX0, DX1, 60)]); ga = .012 * np.exp(-((x - 2.87) / .33) ** 2) + .003 * ondas(np.stack([x * 3, t * 4, 0 * x], -1), 2, 3); k = np.clip(t / .55, 0, 1); y = -9.02 - .24 * k; z = .062 - .004 * k - ga * ss(.4, 1, k); r = .014 + ga * .9; a = np.clip((t - .55) / .15, 0, 1) * PI / 2; y = np.where(t > .55, -9.26 - r * np.sin(a) + .0, y); z = np.where(t > .55, .058 - ga - r * (1 - np.cos(a)), z); b = np.clip((t - .70) / .30, 0, 1); z0 = .058 - ga - r; z = np.where(t > .70, z0 + (pe - z0) * b, z); y = np.where(t > .70, -9.26 - r + .004 * ondas(np.stack([x * 5, b * 2, 0 * x], -1), 3, 5), y); return x, y, z
V, F, U = grade(420, 40, degrau); poe(malha('degrau', V, [f[::-1] for f in F], GRAN, U)); DG = .058
for x in (DX0, DX1): q = np.array(degrau(np.full(41, 0. if x == DX0 else 1.), np.linspace(0, 1, 41))).T; q = np.concatenate([q, [[x, -9.02, q[-1, 2]]]]); poe(malha('topo_degrau', q, [tuple(range(len(q)))[::1 if x == DX0 else -1]], GRAN, q[:, 1:]))
CJ = 'ferro'
def trilho(x, z0, z1, lado):      # U de chapa: a cortina corre dentro
    s = [(-.022, -.036), (-.022, .020), (.022, .020), (.022, -.036), (.019, -.036), (.019, .017), (-.019, .017), (-.019, -.036)]; return poe(malha('trilho', *(lambda q: (q[0], q[1]))(varre([(x, -9.150, z) for z in np.linspace(z0, z1, 24)], [(a, b) for a, b in s], cima=(0, 1, 0))), PINT))
[trilho(x, DG + .001, 2.50, 0) for x in (-.080, 2.278, 3.425, 5.780)]
for x0, z in ((3.440, .058), (-.075, 2.172)):      # barra de baixo com puxador
    V, F, U = ripa(LP - .05, .052, .030, .004, 30, 3, .001); poe(malha('barra', V, F, PINT, U), M=T(x0 + LP / 2, -9.165, z + .016, 0, 0, 0))
    [tubo([(x0 + LP * k - .06, -9.19, z + .024), (x0 + LP * k - .055, -9.222, z + .026), (x0 + LP * k + .055, -9.222, z + .026), (x0 + LP * k + .06, -9.19, z + .024)], .006, FERRO) for k in (.25, .75)]
V, F, U = grade(60, 14, lambda s, t: (DX0 + .01 + (DX1 - DX0 - .02) * s, np.interp(t, [0, .06, .12, .55, .60, 1], [-9.10, -9.10, -9.315, -9.318, -9.31, -9.10]) - .006 * np.exp(-((s - .71) / .03) ** 2) * -1, np.interp(t, [0, .06, .12, .55, .60, 1], [2.52, 2.505, 2.500, 2.690, 2.700, 2.790]) + .004 * ondas(np.stack([s * 20, t * 3, 0 * s], -1), 1, 2))); poe(malha('caixa_da_porta', V, F, PINT, U))
CX_ = T(4.61, -9.215, .012 + .058); tubo([(4.585, -9.215, .072), (4.585, -9.215, .112), (4.594, -9.215, .124), (4.606, -9.215, .124), (4.615, -9.215, .112), (4.615, -9.215, .072)], .0042, ACO2, 5, 10); bloco(.050, .024, .040, .005, LATAO, T(4.60, -9.215, .0585)); tubo([(4.60, -9.19, .0585), (4.60, -9.19, .090), (4.60, -9.202, .100)], .006, FERRO)
# toldo
CJ = 'toldo'; TX0, TX1, TB = -.17, 3.44, -10.02; BA = [-.15, 1.09, 2.33, 3.42]; ZT, ZF = 2.835, 2.435
def lona(s, t):
    x = TX0 + (TX1 - TX0) * s; y = -9.112 + (TB + 9.112) * t; z = ZT + (ZF - ZT) * t; i = np.clip(np.searchsorted(BA, x.ravel()).reshape(x.shape) - 1, 0, 2); a, b = np.array(BA)[i], np.array(BA)[i + 1]; u = np.clip((x - a) / (b - a), 0, 1); q = np.sin(PI * u) ** .8; bar = np.array([.030, .125, .040])[i]; z = z - q * np.sin(PI * np.clip(t, 0, 1) ** 1.35) * bar; P = np.stack([x * 1.2, t * .5, 0 * x], -1)
    ru = np.sin(np.arctan2(t - .62, (u - .5) * 1.3) * 11 + 3 * ondas(P, 3, 4)) * np.exp(-((np.hypot((u - .5) * 1.2, t - .62) - .42) / .16) ** 2); z = z + .0045 * ru * (i == 1) + .003 * ondas(P * (3, 1, 1), 5, 8) * np.sin(PI * t); return x, y, np.maximum(z, np.interp(y, [-9.33, -9.10], [2.715, 2.80]) if 0 else z)
n = Nos('lona'); u = n.coord('UV'); fx = n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), TAU * 7.5)); li = n.faixa(fx, -.04, .04); so = n.ruido(3.2, None, 7, .6); c = n.mist(lin('1f5a3a'), lin('b7ab8b'), li); c = n.mist(c, n.mist(lin('3d6b4d'), lin('a79c80'), li), n.faixa(so, .4, .7)); es = n.ruido(26, n.mapa(None, (1.6, .10, .4)), 5); c = n.mist(c, lin('2c2618'), n.mat('MULTIPLY', n.faixa(es, .52, .74), .7)); q = n.n('Attribute', attribute_name='Cor'); mf = n.faixa(n.ruido(34, None, 6, .7), .55, .66); c = n.mist(c, lin('1d1c12'), n.mat('MULTIPLY', mf, .75)); c = n.mist(c, lin('241d12'), n.mat('MULTIPLY', n.eixo(q.outputs['Color'], 0), .75)); tr = n.mat('MULTIPLY', n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), 5200)), n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 1), 1400))); LONA = n.fim(n.mist(c, (0, 0, 0, 1), .22), n.mist(.30, .06, n.eixo(q.outputs['Color'], 1)), n.relevo(tr, .0006, .5))
V, F, U = grade(320, 90, lona); d = np.hypot((V[:, 0] - 1.71) / .50, (V[:, 1] + 9.70) / .26); co = np.stack([np.clip(np.exp(-((d - 1.0) / .22) ** 2) * .8 + np.exp(-(d / .8) ** 2) * .45 + .5 * np.exp(-((U[:, 1] - 1) / .06) ** 2), 0, 1), np.clip(1.25 - d, 0, 1) ** .5, 0 * d], -1); poe(malha('lona', V, F, LONA, U, co))
wv = .148      # bandô de meia-lua, com barra
def bando(s, t): x = TX0 + (TX1 - TX0) * s; k = np.abs(np.sin(PI * (x - TX0) / wv / 1.62)) ** .55; h = .085 + .065 * k; return x, TB - .022 - .012 * np.sin(x * 21 + t * 2) * t - .018 * np.sin(x * 4.3) * t, ZF - .004 - h * t
V, F, U = grade(480, 10, bando); poe(malha('bando', V, F, LONA, np.stack([U[:, 0], 1 + U[:, 1] * .15], -1), np.stack([.25 + .6 * U[:, 1] ** 2, 0 * U[:, 0], 0 * U[:, 0]], -1)))
CJ = 'ferro'; tubo([(TX0 - .02, TB, ZF - .006), (1.6, TB + .002, ZF - .010), (TX1 + .02, TB, ZF - .005)], .016, GALV, 12, 16); tubo([(TX0 - .01, -9.115, ZT - .022), (TX1, -9.115, ZT - .022)], .012, GALV, 4, 10)
for x in BA: tubo([(x, -9.095, 2.13), (x, -9.18, 2.155), (x, -9.6, 2.285), (x, TB + .02, ZF - .035), (x, TB + .003, ZF - .022)], .0095, FERRO, 5, 10); bloco(.05, .10, .006, .002, FERRO, T(x, -9.088, 2.13, PI / 2)); [lathe([(0, .006), (.007, .005), (.0085, 0)], 8, ACO2, T(x, -9.095, 2.13 + k, PI / 2), c=0) for k in (-.035, .035)]
FITA = plano('fita_prata', '9a9a98', .25); CJ = 'toldo'; V, F, U = grade(20, 6, lambda s, t: (2.62 + .30 * s + .03 * t, -9.62 - .055 * t - .10 * s, 0 * s)); bx = np.linspace(0, 1, 2); LS = RG((np.linspace(0, 1, 91), np.linspace(0, 1, 321)), grade(320, 90, lona)[0][:, 2].reshape(91, 321)); V = np.array(V); V[:, 2] = LS(np.stack([(V[:, 1] + 9.112) / (TB + 9.112), (V[:, 0] - TX0) / (TX1 - TX0)], -1)) + .0022; poe(malha('fita', V, F, FITA, U))
# caixa do letreiro
CJ = 'ferro'; ALU = metal('aluminio', '8f918f', .36, .15)
for a, b in (((LX0, LZ0), (LX1, LZ0)), ((LX0, LZ1), (LX1, LZ1)), ((LX0, LZ0), (LX0, LZ1)), ((LX1, LZ0), (LX1, LZ1))): vert = a[0] == b[0]; L = abs(b[0] - a[0]) + abs(b[1] - a[1]) + .03; V, F, U = ripa(L, .215, .030, .004, 12, 2, .0008); poe(malha('moldura', V, F, ALU, U), M=T((a[0] + b[0]) / 2, -9.200, (a[1] + b[1]) / 2, 0, PI / 2 if vert else 0))
for z in (LZ0 + .012, LZ1 - .012): V, F, U = ripa(LX1 - LX0, .010, .034, .003, 12, 2, .0004); poe(malha('fecho', V, F, ALU, U), M=T((LX0 + LX1) / 2, -9.305, z))
for x in (LX0 + .012, LX1 - .012): V, F, U = ripa(LZ1 - LZ0, .010, .034, .003, 12, 2, .0004); poe(malha('fecho', V, F, ALU, U), M=T(x, -9.305, (LZ0 + LZ1) / 2, 0, PI / 2))
# ================================================================ na parede: cano, luz, água, fio
CJ = 'ferro'; YP = -9.158; IRON = esmalte('ferro_fundido', '2a5a42', '1f4634', .8, '4a2412', .45); q = [(-1.0 + .002 * math.sin(z * 3), YP, z) for z in np.linspace(5.2, 1.36, 14)]; tubo(q, .050, PVC, 3, 24); q = [(-1.0, YP, 1.40), (-1.0, YP, .9), (-1.0, YP, .36), (-.998, YP - .006, .28), (-.99, YP - .05, .215), (-.98, YP - .10, .185)]; tubo(q, .055, IRON, 8, 24)
for z in (3.35, 1.38, .92): V, F, U = varre([(-1.0, YP, z - .045), (-1.0, YP, z - .035), (-1.0, YP, z + .03), (-1.0, YP, z + .04)], circ(.064, 28), [.86, 1, 1, .9]); poe(malha('luva', V, F, PVC if z > 1.4 else IRON, U))
for z in (4.3, 2.55, 1.75, .62): r = .060 if z < 1.4 else .055; tubo([(-1.0 - r - .03, -9.10, z), (-1.0 - r, -9.108, z), (-1.0 - r, YP, z)] + [(-1.0 - r * math.cos(a), YP - r * math.sin(a), z) for a in np.linspace(.3, PI - .3, 7)] + [(-1.0 + r, YP, z), (-1.0 + r, -9.108, z), (-1.0 + r + .03, -9.10, z)], .006, FERRO, 3, 8)
# caixa de luz com o vidro do relógio
KX, KZ = -.58, 1.44; bloco(.30, .44, .15, .012, CINZA, T(KX, -9.09, KZ + .22, PI / 2), 'caixa_luz', 6); bloco(.275, .13, .012, .005, CINZA, T(KX, -9.24, KZ + .36, PI / 2)); lathe([(.098, 0), (.102, .012), (.092, .022), (.086, .022)], 40, GALV, T(KX, -9.238, KZ + .165, PI / 2)); n = Nos('mostrador'); P = n.coord('UV'); MOST = plano('mostrador', 'c9c6b4', .3); lathe([(0, .004), (.086, .004)], 40, MOST, T(KX, -9.238, KZ + .165, PI / 2), c=0); bloco(.062, .018, .002, .0005, PRETO, T(KX, -9.243, KZ + .185, PI / 2)); [bloco(.007, .011, .001, .0003, BRANCO, T(KX - .024 + k * .012, -9.2455, KZ + .185, PI / 2)) for k in range(5)]; lathe([(0, .0015), (.035, .0015), (.035, 0)], 32, ACO2, T(KX, -9.243, KZ + .135, PI / 2), c=0)
VIDC = 'vidro_relogio'; n = Nos(VIDC); VR = n.fim((.8, .85, .8, 1), .06, None, Alpha=.16); CJ = 'vidro'; lathe([(.086, 0), (.082, .030), (.060, .056), (.03, .068), (0, .071)], 40, VR, T(KX, -9.258, KZ + .165, PI / 2)); CJ = 'ferro'; tubo([(KX + .13, -9.246, KZ + .30), (KX + .136, -9.256, KZ + .285), (KX + .13, -9.250, KZ + .265)], .0018, ACO2, 5, 6); bloco(.012, .012, .006, .002, AZUL, T(KX + .131, -9.25, KZ + .26, PI / 2)); tubo([(KX - .05, -9.15, KZ + .43), (KX - .05, -9.145, KZ + .6), (KX - .055, -9.125, 2.6), (KX - .05, -9.125, 4.1), (KX - .045, -9.13, 4.22)], .0125, GALV, 6, 14); [tubo([(KX - .05 - .025, -9.1, z), (KX - .05 - .015, -9.128, z), (KX - .05, -9.142, z), (KX - .035, -9.128, z), (KX - .025, -9.1, z)], .003, FERRO, 4, 6) for z in (2.3, 3.2, 3.95)]
# relógio de água, num abrigo com a porta torta
WX, WZ = -.56, .20; CJ = 'pedra'
for a, b, c_, d_ in ((-.24, -.20, .02, .40), (.20, .24, .02, .40), (-.24, .24, .36, .41), (-.24, .24, .0, .04)): bloco(b - a, d_ - c_, .13, .008, CONC, T(WX + (a + b) / 2, -9.085, WZ + (c_ + d_) / 2, PI / 2), s=3)
chapa3('fundo_abrigo', lambda s, t: (WX - .2 + .4 * s, -9.125 + 0 * s, WZ + .04 + .33 * t), 2, 2, CONC); CJ = 'ferro'; tubo([(WX - .15, -9.17, WZ + .03), (WX - .15, -9.17, WZ + .13), (WX - .10, -9.17, WZ + .16), (WX + .10, -9.17, WZ + .16), (WX + .15, -9.17, WZ + .13), (WX + .15, -9.17, WZ + .03)], .011, GALV, 6, 12); lathe([(0, -.03), (.035, -.03), (.043, -.02), (.043, .018), (.036, .026), (0, .028)], 28, AZUL, T(WX, -9.175, WZ + .165, PI / 2 - .5)); lathe([(0, .030), (.032, .030)], 24, MOST, T(WX, -9.175, WZ + .165, PI / 2 - .5), c=0)
Mp = T(WX - .198, -9.222, WZ + .04, 0, 0, -.42); f = lambda s, t: (.39 * s, -.006 * np.sin(PI * t) * np.sin(3 * s) - .004 * ondas(np.stack([s * 3, t * 3, 0 * s], -1), 2, 1), .315 * t); chapa3('portinha', f, 30, 24, CINZA, Mp); [bloco(.20, .006, .006, .002, PRETO, Mp @ T(.195, -.006, .20 + k * .022, PI / 2)) for k in range(4)]; [tubo([tuple(Mp @ Vector(p)) for p in a], .004, CINZA, 2, 8) for a in ([(0, 0, 0), (.39, 0, 0)], [(0, 0, .315), (.39, 0, .315)], [(.39, 0, 0), (.39, 0, .315)], [(0, 0, -.01), (0, 0, .325)])]
# fiação grampeada e emaranhada
def fio(p, r=.0045, m=None): return tubo(p, r, m or FIOP, 6, 8, 'fio')
for k in range(6):
    z0 = 4.20 + k * .016 + g.normal() * .008; P = []; xs = np.arange(-1.1, 6.95, .5)
    for i, x in enumerate(xs): P.append((x, -9.125 - .006 * (k % 3) - (.02 if i % 2 else 0) * g.random(), z0 + .012 * math.sin(i * 1.7 + k) - (.028 if i % 2 else 0) * (1 + g.random())))
    fio(P, .0035 + .0012 * (k % 3), FIOV if k == 2 else FIOP)
for x in np.arange(-1.1, 6.9, 1.0): bloco(.016, .12, .010, .003, FERRO, T(x + .02, -9.118, 4.235, PI / 2)) if x > -1.05 else None
fio([(5.05, -9.13, 4.21), (5.10, -9.15, 4.05), (5.02, -9.16, 3.92), (5.16, -9.17, 3.86), (5.25, -9.16, 3.98), (5.14, -9.165, 4.07), (5.04, -9.16, 3.97), (5.12, -9.17, 3.83), (5.24, -9.16, 3.92), (5.22, -9.15, 4.10), (5.35, -9.135, 4.21)], .004); fio([(4.60, -9.13, 4.2), (4.64, -9.13, 3.9), (4.645, -9.12, 3.66), (4.63, -9.15, 3.60)], .0045); fio([(2.9, -9.13, 4.2), (2.93, -9.14, 4.05), (2.90, -9.15, 3.93), (2.96, -9.17, 3.88)], .003, FIOV); fio([(-.62, -9.13, 4.2), (-.625, -9.135, 4.15), (-.625, -9.13, 4.1)], .006)
CJ = 'ferro'; tubo([(6.70, -9.118, 5.2), (6.702, -9.116, 3.4), (6.70, -9.118, 1.66)], .0135, GALV, 5, 14); bloco(.115, .115, .045, .006, CINZA, T(6.70, -9.088, 1.60, PI / 2)); Mt = T(6.645, -9.137, 1.655, 0, .35, 0); bloco(.11, .11, .003, .001, CINZA, Mt @ T(.055, 0, -.055, PI / 2)); fio([(6.68, -9.13, 1.62), (6.67, -9.16, 1.58), (6.69, -9.17, 1.53), (6.675, -9.16, 1.49)], .0025, VERC)
CJ = 'papel'; NUM = imagem('numero', '../r/numero.png', .22, 0, .3) if 0 else None
def im_(nome, arq, rug): n = Nos(nome); c = n.img(TMP + arq)[0]; c = n.mist(c, lin('5a4a30'), n.mat('MULTIPLY', n.faixa(n.ruido(7, None, 6), .5, .75), .4)); c = n.mist(c, lin('4a2412'), n.mat('MULTIPLY', n.faixa(n.ruido(30, None, 7, .7), .62, .70), .8 if rug < .4 else 0)); return n.fim(c, rug, n.relevo(n.ruido(60), .0006, .4))
chapa3('numero', lambda s, t: ((s - .5) * .24, -.004 * np.sin(PI * s) * np.sin(PI * t), (t - .5) * .12), 16, 8, im_('esmaltada', 'numero.png', .2), T(-.52, -9.112, 2.16, 0, .02))
# ================================================================ boca de lobo, poste da placa
CJ = 'pedra'; zt = lambda x: float(z_calc(x, -10.30)) - .062
def garg(s, t):      # vão atrás da guia: teto, fundo, piso
    x = BL[0] + (BL[1] - BL[0]) * s; k = t * 3; y = np.where(k < 1, -10.300 + .34 * k, np.where(k < 2, -9.96, -9.96 - .40 * (k - 2))); top = np.interp(x, [4.9, 5.66], [zt(4.9), zt(5.66)]); ba = np.interp(x, [4.9, 5.66], [za(4.9, -10.33) - .16, za(5.66, -10.33) - .16]); z = np.where(k < 1, top, np.where(k < 2, top + (ba - top) * (k - 1), ba + (.10 * (k - 2)) ** 1.0)); return x, y, z
V, F, U = grade(40, 60, garg); poe(malha('garganta', V, F, CONC, U))
for x in BL: chapa3('lado_garganta', lambda s, t, x=x: (x + 0 * s, -9.955 - .36 * s, za(x, -10.33) - .17 + (zt(x) - za(x, -10.33) + .18) * t), 8, 8, CONC)
CJ = 'ferro'; tubo([(5.28, -10.303, zt(5.28) + .01), (5.282, -10.300, zt(5.28) - .08), (5.276, -10.305, za(5.28, -10.33) - .03)], .011, FERRO, 4, 10); tubo([(5.085, -10.303, zt(5.08) + .01), (5.100, -10.318, zt(5.08) - .07), (5.078, -10.304, za(5.08, -10.33) - .03)], .011, FERRO, 4, 10)
PX_, PY_ = 4.70, -10.075; pz = zc(PX_, PY_); tubo([(PX_, PY_, pz - .05), (PX_ + .004, PY_, pz + .8), (PX_ + .016, PY_ + .004, pz + 1.7), (PX_ + .034, PY_ + .006, pz + 2.62)], .025, GALV, 10, 20); lathe([(.025, .0), (.026, .008), (0, .012)], 20, GALV, T(PX_ + .034, PY_ + .006, pz + 2.62)); CJ = 'pedra'; lathe([(.026, .026), (.05, .022), (.085, .008), (.10, -.012)], 28, CONC, T(PX_, PY_, pz)); CJ = 'papel'
MPL = T(PX_ + .002, PY_ + .004, pz + 2.28, .02, 0, -PI / 2 + .10); DIS = 240; q = [(0, 0)] ; V, F, U = grade(24, 24, lambda s, t: ((2 * s - 1) * np.sqrt(1 - (2 * t - 1) ** 2 / 2) * .25, 0 * s, (2 * t - 1) * np.sqrt(1 - (2 * s - 1) ** 2 / 2) * .25)); V = np.array(V); uv = V[:, [0, 2]] / .5 + .5; V[:, 1] += .012 * np.exp(-((V[:, 0] - .2) / .07) ** 2) - .006 * V[:, 2]; poe(malha('placa', V, F, im_('placa_e', 'placa.png', .30), uv), M=MPL @ T(0, -.034)); CJ = 'ferro'; V2 = V.copy(); V2[:, 1] += .0025; poe(malha('placa_verso', V2, [f[::-1] for f in F], GALV, uv), M=MPL @ T(0, -.034)); [bloco(.09, .02, .012, .002, GALV, MPL @ T(0, -.030, z, -PI / 2)) for z in (-.1, .1)]
CJ = 'papel'; ad = im_('panfleto', 'panfleto.png', .6); chapa3('adesivo', lambda s, t: (PX_ + .008 + .0268 * np.sin((s - .5) * 3.6 - 1.4), PY_ + .002 - .0268 * np.cos((s - .5) * 3.6 - 1.4), pz + 1.28 + .13 * t), 14, 4, ad)
# ================================================================ toco e raiz
CJ = 'pedra'; TX_, TY_ = 6.42, -9.945; tz = zc(TX_ + .24, TY_ + .1) - .02
def toco(u, v): h = .27 + .035 * np.cos(u - 1.0) ; w = 1 + .055 * np.sin(5 * u + 1) + .04 * np.sin(3 * u) + .03 * np.sin(11 * u + 2 * v); r = np.interp(v, [0, .12, .22, .7, .9, 1], [.0, .148, .152, .162, .205, .265]) * w; r = r * (1 + .25 * ss(.8, 1, v) * np.sin(4 * u + .6)); r = np.where(v < .12, np.interp(v, [0, .12], [0, .148]) * w, r); h = .27 + (h - .27) * np.clip(v / .12, 0, 1); z = np.interp(v, [0, .12, .22, 1], [1, 1, .97, -.10]) * h + .006 * ondas(np.stack([r * np.cos(u) * 40, r * np.sin(u) * 9, 0 * u], -1), 1, 4) * (v < .13); return r * np.cos(u), r * np.sin(u), z
V, F, U = bola(toco, 120, 60); me = malha('toco', V, F, [CASC, COR_], U); vv = np.array([np.mean([U[i][1] for i in f]) for f in F]); me.polygons.foreach_set('material_index', (vv < .13).astype(int).tolist()); poe(me, M=T(TX_, TY_, tz))
RA = CA['raiz']
for p, r0 in zip(RA, (.050, .042, .032, .030)):
    p = np.asarray(p, float); q = []; L = np.linspace(0, 1, len(p)); rr = r0 * (1 - .72 * L) * (1 + .10 * np.sin(L * 23)); xs, ys = p[:, 0] - 1.1, -9.03 - p[:, 1]; oc = .5 + .9 * ss(.18, .30, L) * ss(1, .5, L) if 0 else None
    for k, (x, y) in enumerate(zip(xs, ys)):
        if x > 6.88 or y > -9.12: break
        q.append((x, y, zc(x, y) - rr[k] * (.30 + .9 * ss(.35, .75, L[k]) + .5 * abs(math.sin(L[k] * 9)) ** 2)))
    V, F, U = varre(np.array(q), circ(1, 14), rr[:len(q)]); poe(malha('raiz', V + ondas(V, 22, 3)[:, None] * .004, F, CASC, U))
# broto no toco
CJ = 'verde'
def folha_(M_, l, w, mt, cur=.3, sem=0): V, F, U = grade(4, 7, lambda s, t: ((s - .5) * w * np.sin(PI * np.clip(t * .96 + .03, 0, 1)) ** .75, l * t, cur * l * (t - t * t) * 1.4 + abs(1) * np.abs(s - .5) * w * .5 + .06 * l * np.sin(t * 7 + sem))); return poe(malha('folha', V, F, mt, U), M=M_)
for k in range(7):
    a = g.uniform(0, TAU); h = g.uniform(.12, .30); b = Vector((TX_ + .15 * math.cos(a), TY_ + .15 * math.sin(a), tz + .15 + g.random() * .08)); e = b + Vector((.10 * math.cos(a), .10 * math.sin(a), h)); tubo([tuple(b), tuple(b.lerp(e, .5) + Vector((.02 * math.cos(a), .02 * math.sin(a), 0))), tuple(e)], .0022, CAPIM, 4, 5)
    for i in range(9): f = b.lerp(e, .3 + .08 * i); folha_(T(*f, g.uniform(-.1, .5), 0, g.uniform(0, TAU)), g.uniform(.035, .06), .022, FO3, .3, i)
# mato nas juntas
def moita(x, y, n_, h, z=None):
    Vs = []; z = zz(x, y) if z is None else z
    for _ in range(n_):
        a, L, w, c_ = g.uniform(0, TAU), h * g.uniform(.5, 1.15), g.uniform(.0018, .0034), g.uniform(.25, 1.0); t = np.linspace(0, 1, 6); r = c_ * L * t ** 1.8 * .8; zz_ = L * t * (1 - .35 * c_ * t); px, py = x + g.normal() * .012 + r * math.cos(a), y + g.normal() * .012 + r * math.sin(a); nx_, ny_ = -math.sin(a), math.cos(a); ww = w * (1 - t ** 2) + .0002; V = np.concatenate([np.stack([px - nx_ * ww, py - ny_ * ww, z - .004 + zz_], -1), np.stack([px, py, z - .004 + zz_ - ww * .6], -1), np.stack([px + nx_ * ww, py + ny_ * ww, z - .004 + zz_], -1)]); F = [(i, i + 1, i + 7, i + 6) for i in range(5)] + [(i + 6, i + 7, i + 13, i + 12) for i in range(5)]; Vs.append((V, F, np.stack([np.repeat([0, .5, 1], 6), np.tile(t, 3)], -1)))
    V, F, U, _ = junta(Vs, 'm'); poe(malha('mato', V, F, CAPIM, U))
for x, y, n_, h in [(-.13, -9.13, 26, .10), (5.86, -9.13, 30, .13), (6.5, -9.12, 14, .06), (-.98, -9.15, 18, .07), (.45, -10.15, 12, .045), (1.33, -10.155, 16, .06), (2.62, -10.155, 9, .04), (4.80, -10.08, 22, .10), (4.63, -10.10, 14, .08), (5.88, -10.14, 16, .07), (6.22, -9.80, 34, .14), (6.62, -9.80, 26, .11), (6.60, -10.10, 24, .12), (6.24, -10.10, 20, .10), (6.42, -9.74, 22, .10), (3.60, -9.53, 10, .035), (3.72, -9.57, 8, .03), (-.90, -9.95, 8, .035), (.62, -9.62, 7, .03), (6.88, -9.6, 16, .08), (5.79, -9.75, 10, .045), (2.18, -10.05, 8, .035)]: moita(x, y, n_, h)
# folha caída, bituca, papel
CJ = 'verde'; FL = []
def cai(x, y, l, mt, k): z = zz(x, y); e = .05; gx = (zz(x + e, y) - zz(x - e, y)) / .1; gy = 0 if abs(y + 10.31) < .07 else (zz(x, y + .03) - zz(x, y - .03)) / .06; folha_(T(x, y, z + .0025, math.atan(np.clip(gy, -.5, .5)), -math.atan(np.clip(gx, -.5, .5))) @ T(rz=g.uniform(0, TAU)), l, l * g.uniform(.42, .60), mt, g.uniform(.02, .22), k)
for k in range(260):
    w = g.random(); x, y = (4.88 - g.exponential(.45), -10.31 - abs(g.normal()) * .085 - .02) if w < .24 else (g.uniform(-1, 6.8), -10.34 - g.exponential(.10)) if w < .50 else (TX_ + g.normal() * .55, -10.0 + g.normal() * .38) if w < .72 else (g.uniform(-1, 6.8), g.uniform(-10.12, -9.35)) if w < .84 else (g.uniform(-1, 6.8), -10.6 - g.exponential(1.1))
    if not (-1.05 < x < 6.85 and -15.3 < y < -9.32): continue
    if -.1 < x < 3.4 and y > -9.95 and g.random() < .7: continue
    if y > -10.31 and math.hypot(x - TX_, y - TY_) < .24: continue
    cai(x, y, g.uniform(.022, .034) if g.random() < .55 else g.uniform(.05, .085), [FO1, FO2, FO1, FO3][int(g.integers(4))], k)
CJ = 'papel'; BIT = plano('bituca', 'c9c3b4', .8); FILT = plano('filtro', 'b06a28', .8)
for k in range(46): x, y = (2.15 + g.normal() * .35, -9.50 + g.normal() * .15) if k < 14 else (g.uniform(-1, 6.8), g.choice([-10.14, -10.36, -9.6]) + g.normal() * .05); y = min(y, -9.32); z = zz(x, y); a = g.uniform(0, TAU); d = Vector((math.cos(a), math.sin(a), 0)); p = Vector((x, y, z + .0034)); L = g.uniform(.006, .02); [poe(malha('bituca', *varre([tuple(p + d * u), tuple(p + d * (u + (v - u) / 2) + Vector((0, 0, .0004))), tuple(p + d * v)], circ(.0036, 8))[:2], m)) for u, v, m in ((0, .021, FILT), (.0205, .0205 + L, BIT))]
def papel_(x, y, w, h, rz, mt, am=.004, sem=1): chapa3('papel', lambda s, t: ((s - .5) * w, (t - .5) * h, 0 * s), 26, 34, mt, T(x, y, 0, 0, 0, rz)); o = CAPT[-1] if CAPT else bpy.context.scene.collection.objects[-1]; me = o.data; M_ = o.matrix_world.copy(); V = np.array([M_ @ v.co for v in me.vertices]); V[:, 2] = [zz(a, b) for a, b in V[:, :2]]; V[:, 2] += .0014 + am * np.clip(ondas(V * (1, 1, 0), 34, sem) + .25 * ondas(V * (1, 1, 0), 90, sem + 1), 0, 1); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); o.matrix_world = Matrix(); me.update()
papel_(1.72, -9.86, .105, .15, .6, ad, .004, 3); papel_(3.35, -10.47, .10, .14, 2.2, ad, .005, 4); papel_(5.5, -11.3, .105, .15, -.4, ad, .003, 5)
exec(open(AQ + '/vida.py').read()) if os.path.exists(AQ + '/vida.py') else None
bpy.ops.wm.save_as_mainfile(filepath=TMP + 'rua.blend'); c = {}
for o in S.objects: k = o.get('conj', 'pronto'); a = c.setdefault(k, [0, 0]); a[0] += 1; a[1] += sum(len(p.vertices) - 2 for p in o.data.polygons)
print(c)
import json; json.dump({o['solto']: [list(r) for r in o.matrix_world] for o in S.objects if o.get('solto')}, open(TMP + 'lug.json', 'w'))
