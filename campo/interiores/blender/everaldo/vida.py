# O passe de vida do Cidadão: as coisas do Everaldo, 46 anos, 14 horas por dia ao volante. KTMP=/tmp/cv/ python3 vida.py foto SAIDA% LARG AM cams | monta
# Eixos do carro no Blender: frente -Y, motorista em +X, chão z = 0. Não toca em forma nem em pivô.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../farmacia'); os.environ.setdefault('KTMP', '/tmp/cv/'); from kit import *; import kit
MODO = sys.argv[1]; CP = os.path.dirname(os.path.abspath(__file__)) + '/../../../unreal/'; UP = json.load(open(TMP + 'papel.json')); ATP = m_atlas('papel')
def carro():
    a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CP + 'exporta/carros/cidadao-l0.glb'); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name in ('painel', 'volante', 'centro', 'quadro')]; bpy.ops.import_scene.gltf(filepath=CP + 'prontos/carros/cidadao/cidadao-interior.gltf'); 
    for m in bpy.data.materials:      # a pele do Everaldo no lugar da de fábrica
        for n in (m.node_tree.nodes if m.node_tree and 'LIMPO' not in os.environ else ()):
            f = TMP + os.path.basename(n.image.filepath or n.image.name).split('.')[0].replace('T_cid_', 'T_eve_') if n.type == 'TEX_IMAGE' and n.image else ''; f += '.png' if 'simbolo' in f else '.jpg'
            if f.startswith(TMP + 'T_eve') and os.path.exists(f): cs = n.image.colorspace_settings.name; n.image = bpy.data.images.load(f, check_existing=True); n.image.colorspace_settings.name = cs
    bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in a]
CAR = carro(); dg = bpy.context.evaluated_depsgraph_get()
def cai(x, y, z=.95, d=(0, 0, -1), nomes=None):      # onde a superfície está
    p = Vector((x, y, z)); d = Vector(d)
    for _ in range(12):
        ok, h, n, _i, o, _m = S.ray_cast(dg, p, d)
        if not ok: return None
        if nomes is None or o.name.startswith(nomes): return h, n
        p = h + d * .0005
def mt(nome, cor, rug, bump=.0003, **k): return cj(plano(nome, cor, rug, bump, **k), 'coisas')
NIQ = cj(metal('niquel_e', 'b4b2aa', .24, .06), 'coisas'); LAT = cj(metal('latao_e', '9f8450', .34), 'coisas'); PRT = mt('preto_e', '1b1b1d', .42); BOR = mt('borracha_e', '1f1f1e', .8, .0008); BRC = mt('branco_e', 'd2d0c6', .4)
def onde(nome, preso, massa, **k): INFO.setdefault('_' + nome, dict(preso=preso, massa_kg=massa, **k))
def peca(nome, kg, mat_, preso, fn, M0, nota='', filho=None): S_(nome, kg, mat_, fn, M0); onde(nome, preso, kg, nota=nota, filho_de=filho)
# ---------------- capa de bolinha de madeira no banco dele, com o fio aparecendo onde uma se perdeu
MADB = cj((lambda n: (lambda p: n.fim(n.mist(n.mist(lin('6f4a2c'), lin('a5794c'), n.acaso()), lin('3b2616'), n.mat('MULTIPLY', n.faixa(n.ruido(90, n.mapa(p, (.3, 1, 1)), 4), .45, .7), .5)), n.faixa(n.acaso(), 0, 1, .22, .46), n.relevo(n.ruido(160, p, 3), .0003, .5)))(n.por_peca()))(Nos('conta_de_madeira')), 'coisas'); FIO = mt('fio_capa', '2b2620', .8)
def capa(M_):
    CT = []
    for i in range(8): V, F, U = torno([(.0014, -.0054), (.0060, -.0040), (.0078, 0), (.0060, .0040), (.0014, .0054)], 7); CT.append(malha('conta', V, F, ATP, cola_uv(U / np.maximum(U.max(0), 1e-6), UP[f'conta{i}'])))
    r9 = rnd(46); passo = .0158; px = .0128
    for parte, ys in (('assento', np.arange(-.395, .035, passo)), ('encosto', np.arange(.60, 1.00, passo))):
        for j, q in enumerate(ys):
            L_ = []; falta = r9.random() < .10; onde_ = r9.integers(4, 24)
            for i in range(29):
                x = .345 + (i - 14 + (.5 if j % 2 else 0)) * px; h = cai(x, q, .95, nomes='banco_f_e') if parte == 'assento' else cai(x, -.30, q, (0, 1, 0), 'banco_f_e')
                if h is None: continue
                p, n = h; p = p + n * .0070; L_.append(p)
                if falta and abs(i - onde_) < 1 + (j % 3): continue      # onde o fio arrebentou e ele emendou
                qz = Vector((1, 0, 0)).cross(n).normalized(); R_ = Matrix(((qz.x, n.x, 1), (qz.y, n.y, 0), (qz.z, n.z, 0))); poe(CT[int(r9.integers(8))], M=Matrix.Translation(p) @ R_.to_4x4() @ T(rz=r9.uniform(0, 6)))
            len(L_) > 3 and tubo([tuple(p) for p in L_[::4] + [L_[-1]]], .0010, FIO, 1, 4)
peca('capa_de_bolinha', 1.1, 'madeira', True, capa, Matrix(), 'presa no banco do motorista; se o banco andar, vai junto', 'banco_f_e')
# ---------------- almofadinha de lombar: crochê de casa, amassada para a direita
def _cro():
    n = Nos('croche'); u = n.coord('UV'); M2 = lambda *a: n.mat('MULTIPLY', *a); z = n.mat('ADD', M2(n.eixo(u, 1), 9.), M2(n.mat('PINGPONG', M2(n.eixo(u, 0), 9.), .5), 1.3)); fa = n.mat('FRACT', M2(z, .25)); pt = M2(n.mat('ABSOLUTE', n.mat('SINE', M2(n.eixo(u, 0), PI * 42))), n.mat('ABSOLUTE', n.mat('SINE', M2(z, PI * 2.)))); b = n.mist(lin('8f4a3e'), lin('c9b88f'), n.mat('GREATER_THAN', fa, .25)); b = n.mist(b, lin('4d6a5e'), n.mat('GREATER_THAN', fa, .5)); b = n.mist(b, lin('b98a3e'), n.mat('GREATER_THAN', fa, .75)); b = n.mist(b, lin('2e211a'), M2(n.faixa(pt, .0, .45, 1., 0.), .75)); b = n.mist(b, lin('5d4a3a'), M2(n.faixa(n.ruido(11, None, 5), .48, .7), .45)); return n.fim(b, .96, n.relevo(n.mat('ADD', pt, M2(n.ruido(700, None, 2), .3)), .0035, 1.))
CRO = cj(_cro(), 'coisas')
def lombar(M_):
    for sy in (-1, 1):
        def f(s, t, sy=sy): X, Z = s * 2 - 1, t * 2 - 1; e = np.clip((1 - np.abs(X) ** 2.6) * (1 - np.abs(Z) ** 2.6), 0, 1) ** .60; am = 1 - .30 * np.exp(-(((X + .25) / .5) ** 2 + (Z / .7) ** 2)) * (sy < 0); q = np.stack([X * 2, Z * 2, 0 * X + sy], -1); return X * .175 * (1 - .05 * Z ** 2), sy * .056 * e * am + .0035 * ondas(q, 3, 5) * e, Z * .115 * (1 - .06 * X ** 2)
        V, F, U = grade(40, 28, f); poe(malha('almofada', V, F if sy < 0 else [q[::-1] for q in F], CRO, U), M=M_)
    for sz in (-1, 1):
        for i in range(24): x = (i - 11.5) * .0148; V, F, U = bola(lambda u, v: (.0085 * np.sin(PI * v) * np.cos(u), .005 * np.sin(PI * v) * np.sin(u), .0085 * np.cos(PI * v)), 9, 6); poe(malha('bico', V, F, CRO, U), M=M_ @ T(x, 0, sz * (.115 * (1 - .06 * (x / .175) ** 2) + .003)))
h = cai(.345, -.3, .665, (0, 1, 0), 'banco_f_e')[0]; peca('almofada_de_lombar', .25, 'pano', False, lombar, T(.345, h.y - .058, .665, -.30, .02, 0), 'mole; escorrega para o assento quando ele desce')
# ---------------- marmita no pano de prato, com nó
XAD = cj((lambda n: (lambda u: (lambda a, b, f: n.fim(n.mist(n.mist(lin('cfc9b8'), lin('a8564c'), n.mat('MULTIPLY', a, .55)), lin('8f3f3a'), n.mat('MULTIPLY', b, .55)), .93, n.relevo(f, .0008, .8)))(n.faixa(n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), TAU * 11)), -.05, .05), n.faixa(n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 1), TAU * 9)), -.05, .05), n.ruido(300, n.coord(), 3)))(n.coord('UV')))(Nos('pano_de_prato')), 'coisas')
def marmita(M_):
    def f(u, v):
        t = PI * v; c, s = np.cos(u), np.sin(u); e = 3.4; k = (np.abs(c) ** e + np.abs(s) ** e) ** (-1 / e); R_ = np.sin(t) ** .42 * k; z = .050 * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .45; dob = (.0050 * np.sin(u * 9 + 1) + .003 * np.sin(u * 17)) * np.clip(np.cos(t), 0, 1) * np.sin(t); pux = .020 * np.clip(np.cos(t), 0, 1) ** 6; q = np.stack([c, s, np.cos(t)], -1); return .098 * R_ * c, .070 * R_ * s, .052 + z + dob + pux + .0014 * ondas(q, 6, 3)
    V, F, U = bola(f, 72, 32); poe(malha('trouxa', V, F, XAD, U), M=M_); giro([(0, -.016), (.013, -.012), (.018, 0), (.013, .012), (0, .016)], XAD, M_ @ T(0, 0, .124, 0, PI / 2, .4), 22)
    for i, (a, L, inc) in enumerate(((.4, .075, .5), (.4 + PI, .080, .6), (2.1, .055, .25), (5.3, .060, .3))): V, F, U = grade(12, 16, lambda s, t: (.008 + t * L, (s - .5) * (.012 + .055 * t ** .7) * (1 - .25 * ss(.8, 1, t)), .020 * math.sin(inc) * np.sin(PI * t) - .018 * t * t + .006 * np.sin(s * 9 + i) * t)); poe(malha('ponta', V, F, XAD, U), M=M_ @ T(0, 0, .124, 0, -inc * .8, a))
h, n_ = cai(-.40, -.03, nomes='banco_f_d'); peca('marmita', .85, 'pano', False, marmita, T(-.40, -.03, h.z - .006, .20, 0, .25), 'solta no banco do lado: voa na batida')
# ---------------- caderno das contas, de espiral, aberto, com a caneta no meio
def caderno(M_):
    for s in (-1, 1):
        V, F, U = grade(14, 10, lambda u, t: (s * (.004 + u * .098), (t - .5) * .145, .0055 + .006 * np.sin(PI * np.clip(u, 0, 1) ** .6) + .012 * ss(.75, 1, u) * ss(.3, 0, t) * (s > 0) + .0006 * np.sin(t * 20))); U = U if s > 0 else np.stack([1 - U[:, 0], U[:, 1]], -1); poe(malha('pag', V, F if s > 0 else [q[::-1] for q in F], ATP, cola_uv(U, UP['caderno0' if s < 0 else 'caderno1'])), M=M_); bloco(.100, .147, .0045, .0008, mt('miolo_e', 'd0ccbc', .85), M_ @ T(s * .054, 0, .0012), s=2); bloco(.103, .151, .0014, .0005, mt('capa_caderno', '2f4a63', .45), M_ @ T(s * .054, 0, 0), s=2)
    a = np.linspace(0, TAU * 17, 17 * 14); tubo([tuple(M_ @ Vector((.0052 * math.cos(t), -.066 + .132 * t / (TAU * 17), .0052 + .0052 * math.sin(t)))) for t in a], .0006, NIQ, 1, 5)
    giro([(0, -.068), (.0012, -.067), (.0033, -.055), (.0036, .050), (.0042, .052), (.0042, .066), (0, .070)], mt('caneta_e', '27466e', .22), M_ @ T(.018, .004, .0165, PI / 2, 0, .22), 12, 0)
def assenta(x, y, hx, hy, gz, nomes):      # plano que apoia nos cantos sem afundar
    P = [cai(x + a * hx, y + b * hy, nomes=nomes)[0] for a in (-1, 0, 1) for b in (-1, 0, 1)]; A = np.array([(p.x, p.y, 1) for p in P]); k = np.linalg.lstsq(A, np.array([p.z for p in P]), rcond=None)[0]; sobe = max(p.z - (k[0] * p.x + k[1] * p.y + k[2]) for p in P); n = Vector((-k[0], -k[1], 1)).normalized(); return Matrix.Translation((x, y, k[0] * x + k[1] * y + k[2] + sobe + .001)) @ Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4() @ T(rz=gz)
peca('caderno_das_contas', .16, 'papel', False, caderno, assenta(-.335, -.265, .11, .085, -.22, 'banco_f_d'), 'solto no banco do lado')
# ---------------- chinelo para trocar no meio da tarde, um em cima do outro, ao lado da soleira
SOLA, TIRA = cj((lambda n: (lambda P: n.fim(n.mist(n.mist(lin('b8b2a2'), lin('8f8878'), n.faixa(n.ruido(30, P, 6), .4, .7)), lin('55483a'), n.mat('MULTIPLY', n.faixa(n.ruido(9, P, 5), .45, .65), .6)), .86, n.relevo(n.vor(230, P), .0010, .8)))(n.coord()))(Nos('sola_chinelo')), 'coisas'), mt('tira_chinelo', '2e5068', .55)
def chinelo(M_, e=1):
    pl = [(.0, -.135), (.030, -.128), (.043, -.10), (.046, -.055), (.038, -.005), (.032, .04), (.034, .09), (.031, .118), (.016, .134), (0, .137), (-.018, .133), (-.032, .115), (-.035, .08), (-.033, .03), (-.038, -.02), (-.043, -.06), (-.036, -.105), (-.018, -.130)]; P2 = curvo(np.array(pl + [pl[0]]) * (e, 1), 5)[:-1]; k = len(P2); an = lambda q, z: np.concatenate([P2 * q, np.full((k, 1), z)], 1); V = np.concatenate([an(.97, 0), an(1, .002), an(1, .016), an(.975, .018), an(.6, .0165), an(.25, .0160)]); V[:, 2] += .010 * ss(-.09, -.135, V[:, 1]) + .006 * ss(.05, .13, V[:, 1]); F = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(5) for i in range(k)] + [tuple(range(k))[::-1], tuple(range(5 * k, 6 * k))]; F = F if e > 0 else [q[::-1] for q in F]; poe(malha('sola', V, F, SOLA, V[:, :2] * 4), M=M_)
    for s in (-1, 1): V, F, U = varre(curvo([(e * .003, -.085, .022), (e * .004, -.080, .036), (s * .018, -.045, .043), (s * .034, .0, .036), (s * .036, .028, .016)], 6), retred(.013, .0055, .0022, 3), np.linspace(.6, 1.15, 25)); poe(malha('tira', V, F, TIRA, U), M=M_)
peca('chinelo_esquerdo', .12, 'borracha', False, lambda m: chinelo(m, 1), T(.605, -.56, .213, 0, 0, .12), 'chão, junto da soleira do motorista'); peca('chinelo_direito', .12, 'borracha', False, lambda m: chinelo(m, -1), T(.612, -.50, .2335, .10, .06, .42), 'em cima do outro')
# ---------------- tapete de borracha com o buraco do calcanhar, areia, folha, recibo pisado
def gasto_(n, P, a, b):
    m = n.mapa(P, (1, .74, 0), (-.300, .66 * .74, 0)); q = n.n('VectorMath', operation='LENGTH'); n.liga(m, q.inputs[0]); return n.faixa(n.mat('ADD', q.outputs['Value'], n.mat('MULTIPLY', n.mat('SUBTRACT', n.ruido(60, P, 5), .5), .03)), a, b, 1., 0.)
JUTA = cj((lambda n: (lambda P: (lambda w: n.fim(n.mist(n.mist(lin('6b5535'), lin('a58a5c'), w), lin('2a241d'), n.mat('MULTIPLY', n.faixa(n.ruido(45, P, 6), .42, .66), .8)), .96, n.relevo(w, .0016, 1.)))(n.mat('ABSOLUTE', n.mat('MULTIPLY', n.mat('SINE', n.mat('MULTIPLY', n.eixo(P, 0), 1500.)), n.mat('SINE', n.mat('MULTIPLY', n.eixo(P, 1), 1500.))))))(n.coord()))(Nos('juta')), 'coisas')
def juta(M_): V, F, U = grade(12, 16, lambda s, t: (CA[0] + (s - .5) * .11, CA[1] + (t - .5) * .14, .2064 + .0009 * np.abs(np.sin(s * 9) * np.sin(t * 7)))); poe(malha('juta', V, F, JUTA, U), M=M_)
BTP = cj((lambda n: (lambda P: n.fim(n.mist(n.mist(n.mist(lin('262624'), lin('3a3834'), n.faixa(n.ruido(12, P, 6), .4, .7)), lin('8a7860'), n.mat('MULTIPLY', n.faixa(n.mat('ADD', n.ruido(16, P, 7, .7), n.mat('MULTIPLY', n.ruido(240, P, 2), .3)), .70, .86), .7)), lin('77736a'), n.mat('MULTIPLY', gasto_(n, P, .034, .078), .8)), .82, n.relevo(n.ruido(160, P, 4), .0010, .7)))(n.coord()))(Nos('borracha_tapete')), 'coisas'); TX0, TX1, TY0, TY1 = .15, .555, -.90, -.47; CA = (.300, -.66)
def tapete(M_):
    nx, ny = 92, 98; xs, ys = np.meshgrid(np.linspace(TX0, TX1, nx), np.linspace(TY0, TY1, ny)); an = np.arctan2(ys - CA[1], xs - CA[0]); d = np.hypot((xs - CA[0]) / 1.0, (ys - CA[1]) / 1.35); r0 = .030 * (1 + .16 * np.sin(an * 3 + 1) + .09 * np.sin(an * 7) + .06 * np.sin(an * 11 + 2)); fr_ = ((np.floor((xs - TX0) / .0135) + np.floor((ys - TY0) / .0135)) % 1 == 0) * .0022 * (np.abs(((xs - TX0) / .0135) % 1 - .5) < .33); bei = np.minimum(np.minimum(xs - TX0, TX1 - xs), np.minimum(ys - TY0, TY1 - ys)); gas = np.clip((d - r0) / .05, 0, 1); z = .0048 * np.clip((d - r0) / .012, .12, 1) + fr_ * gas * (bei > .02) + .0055 * np.exp(-((bei - .008) / .005) ** 2) + .010 * np.exp(-((ys - TY0) / .05) ** 2) * (xs > .45); V = np.stack([xs, ys, .2055 + z], -1).reshape(-1, 3); ok = (d > r0); F = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1) if ok[j, i] and ok[j, i + 1] and ok[j + 1, i] and ok[j + 1, i + 1]]; us = np.unique(np.array(F)); mp = np.full(len(V), -1); mp[us] = np.arange(len(us)); poe(malha('tapete', V[us], [tuple(mp[list(q)]) for q in F], BTP, V[us][:, :2] * 3), M=M_)
peca('tapete_do_motorista', 1.2, 'borracha', True, tapete, Matrix(), 'preso no carpete')
peca('carpete_furado', .01, 'pano', True, juta, Matrix(), 'a juta que aparece no buraco do calcanhar, sem colisão')
AR_ = mt('areia', 'a08a68', .95, .0006); r8 = rnd(14); GR_ = malha('grao', *bola(lambda u, v: (.0011 * np.sin(PI * v) * np.cos(u), .0009 * np.sin(PI * v) * np.sin(u), .0007 * np.cos(PI * v)), 6, 4)[:2], AR_)
def areia(M_):
    for i in range(190): x, y = CA[0] + r8.normal() * .075, CA[1] + r8.normal() * .09; TX0 + .02 < x < TX1 - .02 and TY0 + .02 < y < TY1 - .02 and math.hypot(x - CA[0], (y - CA[1]) / 1.35) > .04 and poe(GR_, M=M_ @ T(x, y, .2130, *r8.uniform(0, 6, 3), r8.uniform(.5, 1.5)))
peca('areia_do_tapete', .01, 'areia', True, areia, Matrix(), 'enfeite, sem colisão')
def papelzinho(k, w, h_, am): return lambda m: (lambda q: poe(malha('papel_solto', q[0], q[1], ATP, cola_uv(q[2], UP[k])), M=m))(grade(14, 18, lambda s, t: ((s - .5) * w, (t - .5) * h_, .0015 + am * np.abs(.5 * ondas(np.stack([s * 3, t * 4, 0 * s], -1), 2.2, 7) + .3 * ondas(np.stack([s * 3, t * 4, 0 * s], -1), 6, 3)))))
peca('recibo_pisado', .001, 'papel', False, papelzinho('nota', .057, .098, .006), T(.43, -.60, .2135, 0, 0, .7), 'nota do posto, pisada'); [peca(f'papel_de_bala_{i}', .001, 'papel', False, papelzinho(f'papel_bala{i}', .045, .034, .009), T(x, y, z, 0, 0, a), 'papel de bala') for i, (x, y, z, a) in enumerate(((.485, -.78, .2135, .3), (.40, -.52, .2135, 2.1), (-.30, -.70, .2065, 1.1)))]
# ---------------- chave na ignição, molho com o apito do tempo de porteiro
IG = Vector((.3155, -.596, .860))
def chaves(M_):
    p = lambda *a: tuple(M_ @ Vector(a)); bloco(.020, .0022, .008, .0008, NIQ, M_ @ T(-.004, 0, -.004), s=2); V, F, U = almofada(.030, .009, .024, .0040, 4); poe(malha('cabo_chave', V, F, PRT, U), M=M_ @ T(-.028, 0, -.012)); a = np.linspace(0, TAU, 25); tubo([p(-.046 + .0125 * math.cos(t), .002 * math.sin(2 * t), -.012 + .0125 * math.sin(t)) for t in a], .0009, NIQ, 1, 6)
    for i, (dx, dy, g_) in enumerate(((-.006, .005, .20), (.004, -.005, -.25), (.0, .009, .55))): q = M_ @ T(-.046 + dx, dy, -.026, .12 * (i - 1), g_, .5 * i); m_ = (LAT, NIQ, LAT)[i]; giro([(.0035, -.0008), (.0095, -.0008), (.0100, 0), (.0095, .0008), (.0035, .0008)], m_, q @ T(0, 0, -.004, PI / 2), 24, 0); bloco(.0065, .0016, .026, .0005, m_, q @ T(0, 0, -.040), s=2); [bloco(.0024, .0016, .0022, .0003, m_, q @ T(.0042, 0, -.038 + k * .0055), s=2) for k in range(4)]
    q = M_ @ T(-.050, -.004, -.058, .2, .5, .9); giro([(0, -.0085), (.0095, -.0085), (.0110, -.007), (.0110, .007), (.0095, .0085), (0, .0085)], NIQ, q @ T(rx=PI / 2), 32, 0); bloco(.026, .0125, .0070, .0015, NIQ, q @ T(.014, 0, .0035), s=3); bloco(.006, .0095, .0022, .0004, PRT, q @ T(.010, 0, .0095), s=2); tubo([tuple(q @ Vector(k)) for k in ((-.009, 0, .006), (-.014, 0, .014), (-.007, 0, .022), (-.002, 0, .030))], .0008, NIQ, 4, 6)
peca('chaves_com_apito', .09, 'metal', True, chaves, Matrix.Translation(IG), 'na ignição; balança com a curva', 'coluna')
# ---------------- sapatinho de crochê no retrovisor, já encardido: a dona tem 19 anos
LA_ = cj((lambda n: (lambda u: (lambda w: n.fim(n.mist(n.mist(lin('b9a894'), lin('d2c4ae'), n.faixa(w, -.5, .8)), lin('8d7a62'), n.mat('MULTIPLY', n.faixa(n.ruido(30, None, 5), .45, .7), .6)), .96, n.relevo(w, .0011, 1.)))(n.mat('MULTIPLY', n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), TAU * 20)), n.mat('ABSOLUTE', n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 1), TAU * 9))))))(n.coord('UV')))(Nos('croche_bebe')), 'coisas'); FITA = mt('fita_cetim', 'a87f86', .40)
def sapatinho(M_):
    #     z,    bico,   calcanhar, meia largura
    L = np.array([(.0000, -.0300, .0150, .0115), (.0012, -.0335, .0172, .0138), (.0040, -.0345, .0176, .0146), (.0052, -.0332, .0168, .0138), (.0100, -.0330, .0168, .0142), (.0150, -.0300, .0165, .0140), (.0190, -.0235, .0160, .0132), (.0215, -.0150, .0156, .0124), (.0240, -.0110, .0152, .0118), (.0290, -.0095, .0150, .0114), (.0370, -.0105, .0156, .0120), (.0415, -.0118, .0164, .0128), (.0425, -.0134, .0178, .0142), (.0395, -.0146, .0188, .0152), (.0335, -.0142, .0184, .0148)]); L = curvo(L, 3); m = 44; a = np.linspace(0, TAU, m + 1); V = []; U = []
    for i, (z, b, c, w) in enumerate(L): k = 1 + .035 * np.cos(a * 11) * ss(.8, 1, i / len(L)); q = i / (len(L) - 1); cx = (b + c) / 2; V.append(np.stack([cx + (c - b) / 2 * np.cos(a) * k, w * np.sin(a) * k * (1 + .10 * np.cos(a) * (z < .02)), z + .0012 * np.cos(a * 11) * ss(.85, 1, q) + 0 * a], 1)); U.append(np.stack([a / TAU, 0 * a + q], 1))
    n = len(L); F = [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for i in range(n - 1) for j in range(m)] + [tuple(range(m))[::-1]]; poe(malha('sapato', np.concatenate(V), F, LA_, np.concatenate(U)), M=M_); a = np.linspace(0, TAU, 25); p = lambda *k: tuple(M_ @ Vector(k)); tubo([p(.0026 + .0134 * math.cos(t), .0122 * math.sin(t), .0265) for t in a], .0011, FITA, 1, 6)
    for s in (-1, 1): tubo([p(*q) for q in ((-.0108, 0, .0268), (-.0160, s * .0085, .0305), (-.0150, s * .0118, .0245), (-.0112, s * .001, .0262))], .0010, FITA, 6, 6); tubo([p(*q) for q in ((-.0108, 0, .0262), (-.0165, s * .0050, .0200), (-.0215, s * .0085, .0185))], .0009, FITA, 4, 6); tubo([p(.0045, s * .0118, .036), p(.0040, s * .0075, .066), p(.0010, s * .0008, .100), p(0, s * .0004, .1155)], .0006, FITA, 4, 5)
peca('sapatinho_de_bebe', .02, 'pano', True, sapatinho, T(0, -.334, 1.0985, 0, 0, -.6), 'pêndulo preso no retrovisor, 11 cm de fio', 'teto_int')
# ---------------- para quem vai atrás: pote de bala e carregador de três pontas
VID = m_vidro('acrilico', (.93, .95, .95, 1), .10, .05)
def pote(M_):
    giro([(0, .002), (.044, 0), (.050, .005), (.052, .055), (.054, .058), (.050, .058), (.048, .054), (.046, .008), (0, .006)], VID, M_, 44); V, F, U = bola(lambda u, v: ((np.where(np.abs(v - .5) < .27, .0080 * np.sqrt(np.clip(1 - ((v - .5) / .29) ** 2, 0, 1)) + .0012, .0018 + .0075 * ss(.27, .5, np.abs(v - .5)) * (1 + .22 * np.cos(7 * u)))) * np.cos(u), (np.where(np.abs(v - .5) < .27, .0080 * np.sqrt(np.clip(1 - ((v - .5) / .29) ** 2, 0, 1)) + .0012, .0018 + .0075 * ss(.27, .5, np.abs(v - .5)) * (1 + .22 * np.cos(7 * u)))) * np.sin(u), (v - .5) * .034), 14, 16); r9 = rnd(3); BS = [malha('bala_e', V, F, mt('bala_e_' + c, c, .24, .0002), U) for c in ('8a3340', '3a7060', 'b8853a', 'c9c2ae')]
    for z, n, R_ in ((.016, 7, .029), (.030, 7, .030), (.044, 6, .026), (.056, 3, .013)): [poe(BS[int(r9.integers(4))], M=M_ @ T(R_ * math.cos(i * TAU / n + z * 90), R_ * math.sin(i * TAU / n + z * 90), z, PI / 2 + r9.normal() * .25, r9.normal() * .3, r9.uniform(0, 6))) for i in range(n)]
    rotulo('pegue', .0525, .012, .046, 1.7, M_, UP, ATP, PI / 2)
h, n_ = cai(0, .085, nomes='console'); peca('pote_de_bala', .22, 'plastico', True, pote, T(0, .085, h.z + .0008), 'colado no console com fita dupla-face, virado para trás', 'console')
def carregador(M_):
    P0 = (.055, -.02, .38); bloco(.030, .022, .014, .004, BRC, M_ @ T(.0, .172, .345), s=4); tubo([tuple(M_ @ Vector(p)) for p in ((.0, .163, .352), (.012, .10, .405), (.066, .02, .405), (.075, -.10, .385), (.070, -.22, .335))], .0021, BRC, 8, 8)
    for i, (x, y, z, c) in enumerate(((-.030, .290, .262, 'c9c6bb'), (.004, .305, .245, '3a3a3c'), (.036, .285, .270, '7a4a42'))): m_ = mt('ponta_' + c, c, .4); tubo([tuple(M_ @ Vector(p)) for p in ((x * .3, .182, .350), (x * .6, .215, .345), (x, .262 + i * .004, .315), (x, y, z + .02))], .0016, m_, 7, 8); bloco(.0115, .0065, .022, .0022, m_, M_ @ T(x, y, z), s=3); bloco((.008, .0065, .0085)[i], .0024, .007, .0008, NIQ, M_ @ T(x, y, z - .007), s=2)
peca('carregador_tres_pontas', .06, 'plastico', True, carregador, Matrix(), 'preso atrás do console', 'console')
# ---------------- celular no suporte, à direita da torre, abaixo da linha do vidro
TELA = m_atlas('papel'); TELA.name = 'tela_celular'; b_ = next(q for q in TELA.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); im_ = next(q for q in TELA.node_tree.nodes if q.type == 'TEX_IMAGE' and '_cor' in q.image.name); TELA.node_tree.links.new(im_.outputs[0], b_.inputs['Emission Color']); b_.inputs['Emission Strength'].default_value = 1.8; TELA['tela'] = 1
MC = T(-.170, -.628, .905, -.24, 0, .38)      # olha para +Y (para trás) e um pouco para o motorista
def celular(M_):
    q = M_ @ T(rz=PI); bloco(.0755, .0090, .160, .0042, PRT, q @ T(0, 0, -.080), s=5); folha('celular', .0700, .1492, q @ T(0, -.0040, 0), UP, TELA, 0, .0007, 'tela_celular', nx=1, ny=1); [bloco(.012, .024, .030, .004, BOR, q @ T(s * .042, .004, -.015), s=3) for s in (-1, 1)]; bloco(.086, .010, .040, .004, PRT, q @ T(0, .0105, -.020), s=3); [bloco(.012, .024, .012, .003, BOR, q @ T(s * .018, .002, -.0915), s=3) for s in (-1, 1)]
    V, F, U = bola(lambda u, v: (.011 * np.sin(PI * v) * np.cos(u), .011 * np.sin(PI * v) * np.sin(u), .011 * np.cos(PI * v)), 20, 14); poe(malha('bola_suporte', V, F, NIQ, U), M=q @ T(0, .021, 0)); a = q @ Vector((0, .024, 0)); tubo([tuple(a), (-.150, -.668, .880), (-.108, -.688, .862), (-.062, -.690, .853)], .0055, PRT, 6, 12); [bloco(.016, .020, .004, .001, PRT, T(-.052, -.694, z), s=2) for z in (.846, .857)]
    tubo([tuple(q @ Vector(p)) for p in ((0, 0, -.082), (0, -.004, -.098), (.004, -.006, -.125))] + [(-.140, -.560, .70), (-.112, -.52, .60), (-.108, -.46, .47), (-.085, -.33, .345), (-.02, -.22, .385), (.05, -.23, .345)], .0019, BRC, 7, 8); bloco(.0075, .0055, .016, .0016, BRC, q @ T(0, 0, -.098), s=3)
peca('celular_no_suporte', .24, 'plastico', True, celular, MC, 'garra na grade do ar; em batida forte solta', 'painel')
# ---------------- água no chão do passageiro, flanela no console
PET = m_vidro('pet_e', (.86, .93, .95, 1), .16, .06)
def garrafa(M_): pf = [(0, .010), (.022, .003), (.031, .010), (.032, .06), (.0305, .07), (.032, .08), (.032, .14), (.026, .172), (.013, .196), (.012, .204)]; giro(pf, PET, M_, 32); rotulo('agua', 0, .085, .135, TAU * .98, M_, UP, ATP, n=24, pf=pf); giro([(.0135, .199), (.0142, .202), (.0142, .214), (0, .216)], mt('tampa_e', '2f5f92', .35), M_, 20, 0)
peca('garrafa_de_agua', .30, 'plastico', False, garrafa, T(-.18, -.60, .2385, PI / 2, .0, 1.9), 'pela metade, rola no chão do passageiro')
FLA = cj((lambda n: n.fim(n.mist(n.mist(lin('b8743a'), lin('9a5a2a'), n.faixa(n.ruido(8, None, 5), .3, .7)), lin('4f3a28'), n.mat('MULTIPLY', n.faixa(n.ruido(12, None, 6), .52, .72), .6)), .97, n.relevo(n.ruido(260, None, 4), .0014, .8)))(Nos('flanela')), 'coisas')
def flanela(M_):
    for k in range(3):
        def f(s, t): return (-.038 + s * .076 + .004 * np.sin(t * 5 + k), -.165 + t * .135 + .003 * np.sin(s * 7 + k), 0 * s)
        V, F, U = grade(20, 30, f); 
        for v in V: h_ = cai(float(v[0]), float(v[1]), nomes='console'); v[2] = (h_[0].z if h_ else .40)
        V[:, 2] = np.maximum(V[:, 2], V[:, 2].max() - .06) + .0025 + k * .0042 + .0016 * ondas(V * 9, 3, k); poe(malha('flanela', V, F, FLA, U), M=M_)
peca('flanela_laranja', .05, 'pano', False, flanela, Matrix(), 'dobrada no console: o banco de trás é impecável por causa dela')
def pelicula():
    nx, ny = 40, 22; V, U = [], []; ok = {}
    for j in range(ny):
        for i in range(nx):
            u, v = i / (nx - 1), j / (ny - 1); y = -1.045 + v * .70; x = (u - .5) * 2 * (.585 - .10 * v); h = cai(x, y, 1.0 - .06 * (1 - v), (0, 0, 1), 'parabrisa')
            if h and h[0].z < 1.40: n_ = h[1] if h[1].z < 0 else -h[1]; ok[(i, j)] = len(V); V.append(tuple(h[0] + n_ * .0015)); U.append((u, v))
    F = [(ok[a], ok[b], ok[c], ok[d]) for j in range(ny - 1) for i in range(nx - 1) for a, b, c, d in [((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))] if a in ok and b in ok and c in ok and d in ok]; print('película', len(V), 'de', nx * ny, 'pontos'); return np.array(V), F, np.array(U)
mb = bpy.data.materials.new('bafo'); mb.use_nodes = True; b_ = mb.node_tree.nodes['Principled BSDF']; ib = mb.node_tree.nodes.new('ShaderNodeTexImage'); ib.image = bpy.data.images.load(TMP + 'T_eve_bafo_cor.png'); mb.node_tree.links.new(ib.outputs[0], b_.inputs['Base Color']); mb.node_tree.links.new(ib.outputs[1], b_.inputs['Alpha']); b_.inputs['Roughness'].default_value = .55; mb['cj'] = 'bafo'
V, F, U = pelicula(); poe(malha('vidro_por_dentro', V, F, mb, U), M=Matrix()); ITENS[-1].pe = 'vidro_por_dentro'
if MODO == 'monta': [bpy.data.objects.remove(o) for o in CAR]
else: VC = CAR
exec(compile(open(AQ + '/fecha.py').read().replace('import camera_f; camera_f.foto', 'import foto_e; foto_e.foto'), 'fecha', 'exec'), globals())
