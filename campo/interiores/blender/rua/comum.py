# O que todos os trechos usam: casca do chão, pano de parede, cortina de aço, materiais e ferramentas. Roda dentro de monta.py
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ + '/..']
import bpy; from base import *; from pinta import z_rua, z_calc, TMP, UN, TR, X0, X1, ss as ss_; perto = lambda a, b: b > X0 and a < X1
from porta import curva, amassa, LP, HP, GO
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; g = rnd(5); CONJ = {}
t = open(AQ + '/../canto.py').read(); TRECHOS_ = [l for l in t.split('\n') if l.startswith(('def quina', 'def esmalte', '    n = Nos(nome); p = n.por_peca(); pin', 'def madeira', '    n = Nos(nome); p = n.por_peca(k=13); v', 'def metal', "    n = Nos(nome); q = n.faixa(n.ruido(26", 'def plano', 'def imagem', "def tubo("))]; exec('\n'.join(TRECHOS_), globals()); TMPC = '/tmp/c/'
CJ = 'ferro'; CAPT = None; MOLH = 0.      # tudo sai seco; o molhado é conta de material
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
DY = lambda x: np.where(np.asarray(x, float) > -17.1, -.0088 * np.maximum(0, -1.1 - np.asarray(x, float)), -np.interp(-np.asarray(x, float), [17.1, 19.5, 21.5, 24.5, 27.5, 30.5, 33.5], [.1408, .195, .245, .310, .352, .381, .400]))      # a guia velha abre 14 cm em 16 m
_vz = TMP.rstrip('/')[:-1] + '2/calcada.npz'; hv = None      # do -9,1 para a direita o chão é o do vizinho (trecho 2)
if TR == 3 and os.path.exists(_vz): CV_ = np.load(_vz, allow_pickle=True); hv = RG((CV_['s'], CV_['x']), CV_['h'], bounds_error=False, fill_value=None)
def zc(x, y): s = -9.03 - y; s = s + DY(x) * ss_(.3, 1.1, s); return float(z_calc(x, y) + (hv if hv is not None and x > -9.1 else hc)([[s, x]])[0])      # altura de verdade da calçada
def za(x, y): return float(z_rua(x, y) + ha([[-(y - DY(x)), x]])[0])
def zz(x, y): return zc(x, y) if y > -10.31 + DY(x) else za(x, y)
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
pf = np.array(pf); XX, _ = np.meshgrid(xv, sv); base_ = z_calc(XX, np.maximum(pf[:, :1], -10.31)); H = CA['h']; V = np.stack([XX, pf[:, :1] + H * pf[:, 2:3] + DY(XX) * ss_(.3, 1.1, sv)[:, None], base_ + pf[:, 1:2] + H * pf[:, 3:4]], -1); nx = len(xv); F = []; BL = (4.90, 5.66)
for j in range(ny - 1):
    for i in range(nx - 1):
        xm = (xv[i] + xv[i + 1]) / 2
        if TR == 1 and BL[0] < xm < BL[1] and 1.335 < (sv[j] + sv[j + 1]) / 2: continue      # boca de lobo
        F.append((j * nx + i, (j + 1) * nx + i, (j + 1) * nx + i + 1, j * nx + i + 1))
SX, SY = np.meshgrid((xv - X0) / 8, 1 - sv / 1.46); casca('calcada_e_guia', V.reshape(-1, 3), F, np.stack([SX, SY], -1).reshape(-1, 2), 'T_rua_calcada')
ax, ay = AS['x'], AS['y']; XX, YY = np.meshgrid(ax, ay); Zr = z_rua(XX, np.minimum(YY, -10.5)) + (np.minimum(YY, -10.5) - YY) * -.03 + AS['h']; V = np.stack([XX, YY + DY(XX) + np.where(np.arange(len(ay)) == 0, .03, 0)[:, None], Zr], -1); nx, ny = len(ax), len(ay); F = [(j * nx + i, (j + 1) * nx + i, (j + 1) * nx + i + 1, j * nx + i + 1) for j in range(ny - 1) for i in range(nx - 1)]; casca('asfalto', V.reshape(-1, 3), F, np.stack([(XX - X0) / 8, 1 + (YY + 10.31) / 5.12], -1).reshape(-1, 2), 'T_rua_asfalto')
_za = RG((-ay, ax), Zr, bounds_error=False, fill_value=None); za = lambda x, y: float(_za([[-(y - DY(x)), x]])[0])
# parede: três pedaços do atlas, com volta de 6 cm no vão e na quina
FR = -9.092; ATL = {1: (4096, 4096), 2: (2048, 1024), 3: (4096, 4096), 4: (4096, 2048), 5: (4096, 3456)}[TR]; VAO = {1: (-.11, 5.80), 2: (-6.02, -1.02), 3: (-12.21, -6.61), 4: (-99., 0.), 5: (-32.289, -27.689)}[TR]
def pano(nome, x0, x1, z0, z1, ux, uy, uw, uh, xa, xb, za_, zb, beiras, p=.016):
    nx, nz = int((x1 - x0) / p), int((z1 - z0) / p); x, z = np.linspace(x0, x1, nx + 1), np.linspace(z0, z1, nz + 1); X, Z = np.meshgrid(x, z); h = hp(np.stack([-Z, X], -1).reshape(-1, 2)).reshape(X.shape); Y = FR - h; bx = np.ones_like(X)
    if 'd' in beiras: Y = Y + .030 * (1 - ss(x1, x1 - .035, X)) ** 2
    if 'e' in beiras: Y = Y + .030 * (1 - ss(x0, x0 + .035, X)) ** 2
    if 't' in beiras: Y = Y + .028 * (1 - ss(z1, z1 - .035, Z)) ** 2
    if 'b' in beiras: Y = Y + .030 * (1 - ss(z0, z0 + .03, Z)) ** 2 * ss(VAO[0] - .09, VAO[0] + .06, X) * ss(VAO[1] + .08, VAO[1] - .02, X)
    U = np.stack([(ux + (X - xa) / (xb - xa) * uw) / ATL[0], 1 - (uy + (zb - Z) / (zb - za_) * uh) / ATL[1]], -1); V = np.stack([X, Y, Z], -1).reshape(-1, 3); UU = U.reshape(-1, 2); w = nx + 1; F = [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(nz) for i in range(nx)]; V = [V]; UL = [UU]; k = w * (nz + 1)
    for c, idx in (('d', [j * w + nx for j in range(nz + 1)]), ('e', [j * w for j in range(nz + 1)]), ('b', list(range(w))), ('t', [nz * w + i for i in range(w)])):      # volta até a parede velha
        if c not in beiras: continue
        q = V[0][idx].copy(); q[:, 1] = -9.0; V.append(q); UL.append(UU[idx] + ((-.004, 0) if c == 'd' else (.004, 0) if c == 'e' else (0, .004) if c == 'b' else (0, -.004))); n = len(idx)
        F += [(idx[i], idx[i + 1], k + i + 1, k + i) if c in 'et' else (idx[i + 1], idx[i], k + i, k + i + 1) for i in range(n - 1)]; k += n
    casca(nome, np.concatenate(V), F, np.concatenate(UL), 'T_rua_parede')
# porta de aço: a cortina inteira, gomo por gomo; a mesma malha serve às três
def cortina(nome, x0, z0, z1, desce=0., y=-9.165):      # mostra a parte de baixo da cortina, da barra para cima
    nz = int(round((z1 - z0) / GO * 14)); nx = 150; x, z = np.linspace(0, LP, nx + 1), np.linspace(0, z1 - z0, nz + 1); X, Z = np.meshgrid(x, z); am = amassa(X, Z); lad = np.minimum(1, np.minimum(X, LP - X) / .05); Y = y - curva((Z / GO) % 1) - am * lad; V = np.stack([x0 + X, Y, z0 + Z], -1).reshape(-1, 3); w = nx + 1; casca(nome, V, [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(nz) for i in range(nx)], np.stack([X / LP, Z / HP], -1).reshape(-1, 2), 'T_rua_porta')
# ================================================================ materiais das peças
FERRO = metal('ferro_velho', '4a4744', .5, .9); GALV = metal('galvanizado', '9a9c9a', .38, .35); ACO2 = metal('aco2', 'a9aaa7', .28); PINT = esmalte('grade_pintada', '77837d', '8b958f', .75, '5a2a16', .42); CINZA = esmalte('caixa_luz', '8d9290', '7b817f', .62, '6b3a1c', .40); AZUL = plano('azul_hidro', '1f4f8a', .35); PRETO = plano('preto', '17140f', .32); PVC = plano('pvc', 'b9b3a2', .42, .0004); FIOP = plano('fio_preto', '141311', .34); FIOV = plano('fio_velho', '55504a', .6); BORR = plano('borracha2', '161412', .7); MADV = madeira('cabo', '7a6248', '9c8565', .7, .55); BRANCO = plano('plast_branco', 'cfcabd', .4); LATAO = metal('latao', 'a88240', .32); VERC = plano('verde_plast', '2a7a4a', .4)
n = Nos('concreto_velho'); P = n.coord('Generated') if 0 else n.geo('Position'); c = n.mist(lin('7d776b'), lin('57534a'), n.faixa(n.ruido(3, P, 7, .6), .35, .7)); c = n.mist(c, lin('1d1a14'), n.mat('MULTIPLY', n.faixa(n.fresta(.08), .85, .25), .8)); c = n.mist(c, lin('27331a'), n.mat('MULTIPLY', n.faixa(n.ruido(9, P, 6), .58, .72), .6)); CONC = n.fim(c, n.faixa(n.ruido(20, P, 4), .3, .7, .35, .75), n.relevo(n.ruido(120, P, 6, .7), .003, .8))
n = Nos('granilite'); P = n.geo('Position'); v = n.vor(95, P, 'F1', 'Color'); e = n.vor(95, P, 'DISTANCE_TO_EDGE'); pd = n.faixa(e, .06, .12); c = n.mist(lin('6e2b20'), n.mist(lin('b5a48c'), lin('4a3a34'), n.faixa(n.eixo(v, 0), .55, .6)), n.mat('MULTIPLY', pd, n.faixa(n.eixo(v, 1), .35, .4))); ga = n.faixa(n.ruido(2.5, P, 7, .6), .40, .66); c = n.mist(c, lin('6d665b'), n.mat('MULTIPLY', ga, .75)); c = n.mist(c, lin('191511'), n.mat('MULTIPLY', n.faixa(n.fresta(.06), .85, .3), .75)); GRAN = n.fim(n.mist(c, (0, 0, 0, 1), .30 * MOLH), n.mist(.22, .5, ga), n.relevo(n.ruido(90, P, 5), .0012, .6))
n = Nos('casca_toco'); P = n.coord(); u = n.coord('UV'); f = n.vor(26, n.mapa(P, (1, 1, .22)), 'DISTANCE_TO_EDGE'); c = n.mist(lin('1c140d'), lin('5e4c39'), n.faixa(f, .0, .22)); c = n.mist(c, lin('39451f'), n.mat('MULTIPLY', n.faixa(n.ruido(12, P, 6), .52, .66), .8)); CASC = n.fim(n.mist(c, (0, 0, 0, 1), .3 * MOLH), .55, n.relevo(n.mat('ADD', n.faixa(f, 0, .2), n.mat('MULTIPLY', n.ruido(90, P, 5), .3)), .010, 1.))
n = Nos('corte_toco'); P = n.coord(); q = n.n('VectorMath', operation='LENGTH'); n.liga(n.mapa(P, (1, 1, 0)), q.inputs[0]); an = n.mat('SINE', n.mat('ADD', n.mat('MULTIPLY', q.outputs[1], 620), n.mat('MULTIPLY', n.ruido(9, P, 3), 14))); c = n.mist(lin('8a6a42'), lin('5a4026'), n.faixa(an, -.6, .9)); c = n.mist(c, lin('2a2018'), n.faixa(n.ruido(8, P, 7), .45, .72, 0, .85)); COR_ = n.fim(n.mist(c, (0, 0, 0, 1), .35 * MOLH), .5, n.relevo(n.ruido(70, n.mapa(P, (1, .12, 1)), 5), .003, 1.))
def m_folha2(nome, a, b, rug=.28): n = Nos(nome); u = n.coord('UV'); m = n.mat('ABSOLUTE', n.mat('SUBTRACT', n.eixo(u, 0), .5)); p = n.por_peca(); c = n.mist(lin(a), lin(b), n.ruido(30, p, 5)); c = n.mist(c, lin('d6c48a'), n.mat('MULTIPLY', n.faixa(m, .05, .02), .5)); c = n.mist(c, lin('2b1a0c'), n.mat('MULTIPLY', n.faixa(n.ruido(60, p, 6), .56, .68), .8)); return n.fim(c, rug, n.relevo(m, .001, .6), Subsurface_Weight=.05, Subsurface_Scale=.002)
FO1 = m_folha2('folha_amarela', 'b8862a', '8a5a1c'); FO2 = m_folha2('folha_marrom', '5e3a1a', '3a2412'); FO3 = m_folha2('folha_verde2', '4d6b22', '6f8a30'); CAPIM = m_folha2('capim', '3a5a1a', '66802c', .35)
def trilho(x, z0, z1, lado):      # U de chapa: a cortina corre dentro
    s = [(-.022, -.036), (-.022, .020), (.022, .020), (.022, -.036), (.019, -.036), (.019, .017), (-.019, .017), (-.019, -.036)]; return poe(malha('trilho', *(lambda q: (q[0], q[1]))(varre([(x, -9.150, z) for z in np.linspace(z0, z1, 24)], [(a, b) for a, b in s], cima=(0, 1, 0))), PINT))
def fio(p, r=.0045, m=None): return tubo(p, r, m or FIOP, 6, 8, 'fio')
def im_(nome, arq, rug): n = Nos(nome); c = n.img(TMP + arq)[0]; c = n.mist(c, lin('5a4a30'), n.mat('MULTIPLY', n.faixa(n.ruido(7, None, 6), .5, .75), .4)); c = n.mist(c, lin('4a2412'), n.mat('MULTIPLY', n.faixa(n.ruido(30, None, 7, .7), .62, .70), .8 if rug < .4 else 0)); return n.fim(c, rug, n.relevo(n.ruido(60), .0006, .4))
def folha_(M_, l, w, mt, cur=.3, sem=0): V, F, U = grade(4, 7, lambda s, t: ((s - .5) * w * np.sin(PI * np.clip(t * .96 + .03, 0, 1)) ** .75, l * t, cur * l * (t - t * t) * 1.4 + abs(1) * np.abs(s - .5) * w * .5 + .06 * l * np.sin(t * 7 + sem))); return poe(malha('folha', V, F, mt, U), M=M_)
def moita(x, y, n_, h, z=None):
    Vs = []; z = zz(x, y) if z is None else z
    for _ in range(n_):
        a, L, w, c_ = g.uniform(0, TAU), h * g.uniform(.5, 1.15), g.uniform(.0018, .0034), g.uniform(.25, 1.0); t = np.linspace(0, 1, 6); r = c_ * L * t ** 1.8 * .8; zz_ = L * t * (1 - .35 * c_ * t); px, py = x + g.normal() * .012 + r * math.cos(a), y + g.normal() * .012 + r * math.sin(a); nx_, ny_ = -math.sin(a), math.cos(a); ww = w * (1 - t ** 2) + .0002; V = np.concatenate([np.stack([px - nx_ * ww, py - ny_ * ww, z - .004 + zz_], -1), np.stack([px, py, z - .004 + zz_ - ww * .6], -1), np.stack([px + nx_ * ww, py + ny_ * ww, z - .004 + zz_], -1)]); F = [(i, i + 1, i + 7, i + 6) for i in range(5)] + [(i + 6, i + 7, i + 13, i + 12) for i in range(5)]; Vs.append((V, F, np.stack([np.repeat([0, .5, 1], 6), np.tile(t, 3)], -1)))
    V, F, U, _ = junta(Vs, 'm'); poe(malha('mato', V, F, CAPIM, U))
def cai(x, y, l, mt, k):      # folha molhada: deita no chão, ponto por ponto, e só a pontinha levanta
    V, F, U = grade(4, 7, lambda s, t: ((s - .5) * l * W_ * np.sin(PI * np.clip(t * .96 + .03, 0, 1)) ** .75, l * (t - .5), .0006 + l * .05 * np.clip(t - .72, 0, 1) ** 1.5 * 3 * C_ + np.abs(s - .5) * l * .035 * C_)) if [globals().update(W_=g.uniform(.42, .60), C_=g.random() ** 2)] else 0; a = g.uniform(0, TAU); c, s = math.cos(a), math.sin(a); V = np.array(V); x_, y_ = x + V[:, 0] * c - V[:, 1] * s, y + V[:, 0] * s + V[:, 1] * c; z = np.array([zz(p, q) for p, q in zip(x_, y_)]); m = np.median(z); z = np.clip(z, m - .004, m + .010); V = np.stack([x_, y_, z + V[:, 2]], -1); poe(malha('folha', V, F, mt, U))
CJ = 'papel'; BIT = plano('bituca', 'c9c3b4', .8); FILT = plano('filtro', 'b06a28', .8)
def papel_(x, y, w, h, rz, mt, am=.004, sem=1): chapa3('papel', lambda s, t: ((s - .5) * w, (t - .5) * h, 0 * s), 26, 34, mt, T(x, y, 0, 0, 0, rz)); o = CAPT[-1] if CAPT else bpy.context.scene.collection.objects[-1]; me = o.data; M_ = o.matrix_world.copy(); V = np.array([M_ @ v.co for v in me.vertices]); V[:, 2] = [zz(a, b) for a, b in V[:, :2]]; V[:, 2] += .0014 + am * np.clip(ondas(V * (1, 1, 0), 34, sem) + .25 * ondas(V * (1, 1, 0), 90, sem + 1), 0, 1); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); o.matrix_world = Matrix(); me.update()
# As coisas soltas da calçada. Cada uma vira uma malha só, com a base no zero. (roda dentro de monta.py)
def SOLTO(nome, kg, mt, M_, fn, conj='solto', *a):
    global CJ, CAPT
    CJ = conj; CAPT = []; fn(*a); L = CAPT; CAPT = None; [x.select_set(False) for x in S.objects]; [x.select_set(True) for x in L]; bpy.context.view_layer.update(); bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True) if 0 else None
    o = L[0]
    for x in L: x.data = x.data.copy() if x.data.users > 1 else x.data; x.data.transform(x.matrix_world); x.matrix_world = Matrix()
    if len(L) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = nome; o.data.name = nome; o['solto'] = nome; o['kg'] = kg; o['mt'] = mt; o['conj'] = conj; o.matrix_world = M_; return o
def chao(x, y, rz=0, d=.12):      # assenta na calçada inclinada
    e = d; a, b = (zz(x + e, y) - zz(x - e, y)) / (2 * e), (zz(x, y + .06) - zz(x, y - .06)) / .12; z = max(zz(x + i * e * .8, y + j * e * .5) - a * i * e * .8 - b * j * e * .5 for i in (-1, 0, 1) for j in (-1, 0, 1)); m = Matrix.Translation((x, y, z)) @ Matrix.Rotation(-math.atan(a), 4, 'Y') @ Matrix.Rotation(math.atan(b), 4, 'X') @ Matrix.Rotation(rz, 4, 'Z'); return m
