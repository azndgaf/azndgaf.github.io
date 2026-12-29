# O canto da Quitanda: python3 canto.py fisica | foto SAIDA largura amostras [barro] [camera]
import sys, os, json; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from frutas import *
TMP = '/tmp/c/'; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; M = mats(); g = rnd(11)
MODO = sys.argv[1]
# ======================================================= bancas e caixotes (posição usada também pela física)
CX = {'laranja': T(.63, -.80, .56, .33, 0, .02), 'limao': T(1.09, -.79, .565, .31, 0, -.03), 'tomate': T(1.55, -.80, .56, .34, 0, .015), 'maca': T(.64, -.345, .86, .30, 0, -.02), 'manga': T(1.10, -.34, .865, .32, 0, .03), 'goiaba': T(1.555, -.35, .86, .30, 0, -.015), 'mamao': T(.80, -1.30, .012, 0, 0, .22)}
CW, CD, CH = .445, .405, .135; SAC = {'batata': (.215, -.62, .185, .50), 'cebola': (.235, -1.09, .165, .40)}
QT = {'laranja': 102, 'limao': 235, 'tomate': 108, 'maca': 94, 'manga': 46, 'goiaba': 112, 'mamao': 17, 'batata': 50, 'cebola': 48}
def casco(me, k=2, n=70):      # pontos espalhados da casca, para a física
    m = me.get('n_casca', len(me.vertices)); V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3)[:m]; d = rnd(1).normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); return V[np.unique((V @ d.T).argmax(0))]
VAR = {t: 4 for t in QT}
if MODO == 'fisica':
    K = 10.; S.gravity = (0, 0, -9.81 * K); bpy.ops.rigidbody.world_add(); W = S.rigidbody_world; W.substeps_per_frame = 12; W.solver_iterations = 24; S.render.fps = 60; FR = 430; W.point_cache.frame_end = FR
    def corpo(o, ativo, forma, atr=.75, massa=.15):
        bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(type='ACTIVE' if ativo else 'PASSIVE'); r = o.rigid_body; r.collision_shape = forma; r.use_margin = True; r.collision_margin = .004 * (1 if ativo else 1); r.friction = atr; r.restitution = .02
        if ativo: r.mass = massa; r.linear_damping = .45; r.angular_damping = 1.0; r.use_deactivation = True; r.deactivate_linear_velocity = 1.1; r.deactivate_angular_velocity = 1.6
        o.select_set(False)
    esc = Matrix.Scale(K, 4)
    def bloco(M_, sx, sy, sz):
        c = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]) * (sx * K, sy * K, sz * K); me = malha('b', c, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], liso=False); q = M_.copy(); q.translation *= K; corpo(poe(me, M=q), False, 'BOX', .85)
    bloco(T(1, -1, -.25), 5, 5, .5); bloco(T(-.25, -1, 1), .5, 5, 3); bloco(T(1, .25, 1), 5, .5, 3); bloco(T(1.09, -.345, .40), 1.42, .36, .80); bloco(T(1.09, -.80, .25), 1.42, .40, .50); bloco(T(2.75, -1.08, .5), 1.5, .55, 1)
    for t, m in CX.items():
        bloco(m @ T(0, 0, -.022), CW, CD, .07)
        for sx in (-1, 1): bloco(m @ T(sx * (CW / 2 - .012), 0, CH / 2), .03, CD, CH)
        for sy in (-1, 1): bloco(m @ T(0, sy * (CD / 2 - .012), CH / 2), CW, .03, CH)
    for t, (x, y, r, h) in SAC.items():
        bloco(T(x, y, h * .39), r * 1.7, r * 1.7, h * .78)
        for i in range(12): a = i * TAU / 12; bloco(T(x + r * math.cos(a), y + r * math.sin(a), h / 2, 0, 0, a), .03, r * .62, h + .02)
    def guia(M_, sx, sy, sz):      # parede que segura o monte e depois sobe devagar, sem arrastar
        c = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]) * (sx * K, sy * K, sz * K); me = malha('g', c, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], liso=False); q = M_.copy(); q.translation *= K; o = poe(me, M=q); corpo(o, False, 'BOX', 0.); o.rigid_body.kinematic = True; z = o.location.z; o.keyframe_insert('location', frame=170); o.location = o.location + (q.to_3x3() @ Vector((0, 0, 1.2 * K))); o.keyframe_insert('location', frame=300)
    for t, m in CX.items():
        for q in (-1, 1): guia(m @ T(q * (CW / 2 + .010), 0, CH + .60), .05, CD, 1.2); guia(m @ T(0, q * (CD / 2 + .010), CH + .60), CW, .05, 1.2)
    for t, (x, y, r, h) in SAC.items():
        for i in range(12): a = i * TAU / 12; guia(T(x + r * .97 * math.cos(a), y + r * .97 * math.sin(a), h + .51, 0, 0, a), .03, r * .62, 1.)
    L = []
    for t, n in QT.items():
        ms = [casco(fruta(t, s)) for s in range(VAR[t])]; ms = [malha('p', v * K * 1.004, [], None) for v in ms]; tam = {'limao': .062, 'manga': .108, 'mamao': .155, 'maca': .082, 'goiaba': .078, 'batata': .098, 'cebola': .088}.get(t, .084)
        for m in ms:      # casco convexo de verdade
            import bmesh; b = bmesh.new(); b.from_mesh(m); q = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=[v for v in b.verts if not v.link_faces], context='VERTS'); b.to_mesh(m); b.free()
        if t in SAC: x, y, r, h = SAC[t]; w = d = r * 1.15; base = T(x, y, h * .80)
        else: w, d = CW - .09, CD - .10; base = CX[t] @ T(0, .015, .03)
        nx, ny = max(1, int(w / tam)), max(1, int(d / tam))
        for i in range(n):
            c, l = i % (nx * ny), i // (nx * ny); f = .94; p = base @ Vector((((c % nx + .5) / nx - .5) * w * f, ((c // nx + .5) / ny - .5) * d * f, 0)); p.z += tam * .55 + l * tam * 1.12; p.x += g.normal() * .002; p.y += g.normal() * .002; e = g.uniform(0, TAU, 3)
            q = T(p.x * K, p.y * K, p.z * K, *e); v = int(g.integers(VAR[t])); o = poe(ms[v], M=q); corpo(o, True, 'CONVEX_HULL', 1.); L.append((t, v, o))
    print(len(L), 'corpos', flush=True)
    onde = lambda: [o.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world.copy() for _, _, o in L]
    for f in range(1, FR + 1):
        S.frame_set(f)
        if f == FR - 6: antes = onde()
    fim_ = onde(); R = []; print('ainda andando:', sum((a.translation - b.translation).length > .02 * K * .3 for a, b in zip(antes, fim_)))
    for (t, v, o), m, a in zip(L, fim_, antes):
        if (m.translation - a.translation).length > .06: continue
        m = m.copy(); m.translation /= K; R.append((t, v, [round(x, 5) for r in m for x in r]))
    json.dump(R, open(TMP + 'frutas.json', 'w')); import collections; print(collections.Counter(t for t, _, m in R if m[11] < .1), max(m[11] for _, _, m in R)); sys.exit()
# ======================================================= materiais da sala
def quina(n, d=.007): q = n.n('AmbientOcclusion', samples=4, inside=True); q.inputs['Distance'].default_value = d; return n.faixa(q.outputs['AO'], .92, .55)
def esmalte(nome, cor, cor2, gasto=.5, sub='6b4a2c', rug=.38, v=None):      # tinta a óleo: pincelada, escorrido, lasca com a mão antiga e a madeira
    n = Nos(nome); p = n.por_peca(); pin = n.ruido(38, n.mapa(p, (.10, 1, 1)), 4); q = n.mat('ADD', n.ruido(9, p, 6, .62), n.mat('MULTIPLY', quina(n, .010), .24)); l = n.faixa(n.mat('ADD', q, n.mat('MULTIPLY', n.mat('SUBTRACT', 1, n.fresta(.012)), -.10)), .655 + .10 * (1 - gasto), .662 + .10 * (1 - gasto)); l2 = n.faixa(q, .668 + .10 * (1 - gasto), .676 + .10 * (1 - gasto)); c = n.mist(lin(cor), lin(cor2), n.ruido(5, p)); c = n.mist(c, (0, 0, 0, 1), n.mat('MULTIPLY', pin, .22)); c = n.mist(c, lin('c9bd98'), l); c = n.mist(c, lin(sub), l2); c = n.mist(c, lin('2a2014'), n.mat('MULTIPLY', n.faixa(n.fresta(.05), .75, .25), .7)); zz = n.eixo(n.geo('Position'), 2); c = n.mist(c, lin('1a140c'), n.mat('MULTIPLY', n.faixa(n.mat('ADD', zz, n.mat('MULTIPLY', n.ruido(5, n.geo('Position'), 6), .5)), .62, .22), .62)); c = n.mist(c, lin('120e09'), n.mat('MULTIPLY', n.faixa(n.ruido(3.5, n.mapa(n.geo('Position'), (6, 6, .7)), 5), .52, .72), .38)); h = n.mat('ADD', n.mat('MULTIPLY', pin, .35), n.mat('MULTIPLY', n.mat('ADD', l, l2), -.8)); return n.fim(c, n.mist(n.faixa(n.ruido(12, p), .3, .7, rug - .1, rug + .16), .8, l), n.relevo(h, .0011, .8))
def madeira(nome, a, b, suja=.5, rug=.62, dist=.0009):
    n = Nos(nome); p = n.por_peca(k=13); v = n.ruido(6, n.mapa(p, (.35, 5, 5)), 5, .6, 1.2); f = n.ruido(60, n.mapa(p, (.06, 1, 1)), 4); an = n.mat('SINE', n.mat('MULTIPLY', v, 55)); c = n.mist(lin(a), lin(b), n.faixa(n.mat('ADD', n.mat('MULTIPLY', an, .22), n.mat('MULTIPLY', f, .8)), .15, .75)); c = n.mist(c, lin(a), n.mat('MULTIPLY', n.acaso(), .45)); c = n.mist(c, lin('1f140b'), n.mat('MULTIPLY', n.faixa(n.ruido(7, p, 6), .48, .72), suja)); c = n.mist(c, lin('170f08'), n.mat('MULTIPLY', n.faixa(n.fresta(.03), .8, .2), .75)); c = n.mist(c, lin('d9b483'), n.mat('MULTIPLY', quina(n, .004), .45)); return n.fim(c, n.faixa(f, .3, .7, rug - .08, rug + .16), n.relevo(n.mat('ADD', n.mat('MULTIPLY', an, .4), f), dist, .8))
MAD = madeira('caixote', 'a87a48', 'd0a671', .42); MAD2 = madeira('banca', '6a4322', '8f6238', .6, .5); VERDE = esmalte('verde', '1d5a3a', '2a6e49', .72); VERDE2 = esmalte('verde_balcao', '1f5c3c', '28694a', .55)
def metal(nome, cor, rug, fer=0, met=1.):
    n = Nos(nome); q = n.faixa(n.ruido(26, n.por_peca(), 7, .65), .62 - .22 * fer, .70 - .2 * fer); c = n.mist(lin(cor), lin('5a2e16'), q if fer else 0); return n.fim(c, n.mist(n.faixa(n.ruido(45, None, 5), .3, .7, max(.05, rug - .08), rug + .14), .85, q if fer else 0), n.relevo(n.ruido(180, None, 3), .0004, .4), Metallic=n.faixa(q, 0, 1, met, .1) if fer else met)
ACO = metal('aco', 'b9bab6', .24); FERRO = metal('ferro', '55524d', .5, .7); LATAO = metal('latao', 'b08a45', .28)
def plano(nome, cor, rug, bump=.0003, **k): n = Nos(nome); c = n.mist(lin(cor), (0, 0, 0, 1), n.mat('MULTIPLY', n.ruido(16, n.por_peca(), 6), .28)); return n.fim(c, n.faixa(n.ruido(40, None, 5), .3, .75, max(.03, rug - .06), rug + .14), n.relevo(n.ruido(120), bump, .5), **k)
VERM = plano('esmalte_vermelho', '9e1a14', .16, Coat_Weight=.6, Coat_Roughness=.06); PRETO = plano('baquelite', '17130f', .28); CREME = plano('plastico_creme', 'd9cba6', .34); BORR = plano('borracha', '14120f', .6)
def imagem(nome, arq, rug=.8, sss=0, suja=.25): n = Nos(nome); c = n.img(TMP + arq)[0]; c = n.mist(c, lin('6b5230'), n.mat('MULTIPLY', n.faixa(n.ruido(9, None, 6), .5, .75), suja)); return n.fim(c, rug, n.relevo(n.ruido(60), .0008, .4), Subsurface_Weight=sss, Subsurface_Scale=.003)
def vidro(nome, cor=(1, 1, 1, 1), rug=.02): n = Nos(nome); return n.fim(cor, rug, None, Transmission_Weight=1., IOR=1.47)
VID = vidro('vidro', (.93, .98, .95, 1)); n = Nos('corda'); w = n.mat('SINE', n.mat('ADD', n.mat('MULTIPLY', n.eixo(n.coord('UV'), 0), TAU * 3), n.mat('MULTIPLY', n.eixo(n.coord('UV'), 1), 520))); CORDA = n.fim(n.mist(lin('6f5330'), lin('b8955e'), n.faixa(w, -1, 1)), .85, n.relevo(w, .002, 1))
def pano(nome, a, b):      # juta trançada
    n = Nos(nome); u = n.coord('UV'); x, y = n.mat('MULTIPLY', n.eixo(u, 0), TAU * 170), n.mat('MULTIPLY', n.eixo(u, 1), TAU * 120); t = n.mat('MULTIPLY', n.mat('SINE', x), n.mat('SINE', y)); fi = n.ruido(3, n.mapa(u, (260, 5, 1)), 3); f2 = n.ruido(3, n.mapa(u, (5, 260, 1)), 3); f = n.mat('ADD', n.mat('MULTIPLY', t, .45), n.mat('ADD', fi, n.mat('SUBTRACT', f2, .5))); c = n.mist(lin(a), lin(b), n.faixa(f, .0, .9)); c = n.mist(c, lin('4a3520'), n.mat('MULTIPLY', n.faixa(n.ruido(5, None, 6), .5, .7), .6)); return n.fim(c, .92, n.relevo(f, .0022, 1.))
JUTA = pano('juta', '5f4727', 'a98852')
n = Nos('papel_roxo'); vv = n.vor(26, None, 'DISTANCE_TO_EDGE'); v3 = n.vor(70, None, 'DISTANCE_TO_EDGE'); am = n.mat('ADD', n.faixa(vv, 0, .45, liso=False), n.mat('MULTIPLY', n.faixa(v3, 0, .5, liso=False), .45)); PROXO = n.fim(n.mist(lin('6a4688'), lin('38194f'), n.faixa(am, .1, 1.1)), .58, n.relevo(am, .0085, .85), Subsurface_Weight=.3, Subsurface_Scale=.004); PROXO.use_backface_culling = False
# ======================================================= paredes, com o contorno da planta de canto redondo
def contorno(pts, r, passo=.02):      # polígono aberto com quina redonda -> pontos e normal para dentro da sala
    o = []; P = [np.array(p, float) for p in pts]
    for i, p in enumerate(P):
        if i in (0, len(P) - 1): o.append(p); continue
        a, b = P[i - 1] - p, P[i + 1] - p; a /= np.linalg.norm(a); b /= np.linalg.norm(b); q = [p + a * r * (1 - t) ** 2 + b * r * t * t for t in np.linspace(0, 1, 9)]; o += q
    o = np.array(o); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1))]); s = np.linspace(0, d[-1], int(d[-1] / passo)); s = np.unique(np.concatenate([s, d])); Q = np.stack([np.interp(s, d, o[:, k]) for k in (0, 1)], -1); t = np.gradient(Q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); return Q, np.stack([t[:, 1], -t[:, 0]], -1), s
PL = [(0, -3.6), (0, 0), (1.98, 0), (1.98, -.20), (2.36, -.20), (2.36, 0), (3.9, 0)]; Q, NQ, SQ = contorno(PL, .045); ZA = 1.53      # ZA = até onde vai o azulejo
def pano_parede(z0, z1, rec, amp, nz, mat_, nome):
    z = np.linspace(z0, z1, nz); V = np.zeros((nz, len(Q), 3)); V[..., :2] = Q[None]; V[..., 2] = z[:, None]; d = amp * (ondas(V, 2.3, 3) * .55 + ondas(V, 7, 5) * .28 + ondas(V, 24, 6) * .10) + rec; V[..., :2] += NQ[None] * d[..., None]; F = [(j * len(Q) + i, j * len(Q) + i + 1, (j + 1) * len(Q) + i + 1, (j + 1) * len(Q) + i) for j in range(nz - 1) for i in range(len(Q) - 1)]; me = malha(nome, V.reshape(-1, 3), F, mat_); return poe(me)
n = Nos('reboco'); P = n.coord(); gr, me_ = n.ruido(3.1, P, 7, .6), n.ruido(16, P, 6, .6); z = n.eixo(P, 2); x = n.eixo(P, 0); y = n.eixo(P, 1)
def perto(c, r): q = n.n('VectorMath', operation='DISTANCE'); n.liga(P, q.inputs[0]); q.inputs[1].default_value = c; return n.faixa(q.outputs[1], r, 0)
infil = n.mat('MAXIMUM', perto((.10, -.05, 2.25), .75), n.mat('MULTIPLY', perto((1.75, 0, 2.2), .42), .8)); peel = n.mat('ADD', n.mat('MULTIPLY', infil, .20), n.mat('ADD', n.mat('MULTIPLY', gr, .42), n.mat('MULTIPLY', me_, .58))); cam1 = n.faixa(peel, .668, .674); cam2 = n.faixa(peel, .700, .706); pin = n.ruido(26, n.mapa(P, (1, 1, .16)), 4); base_ = n.mist(lin('cdbd90'), lin('ddcfa6'), n.faixa(gr, .35, .65)); base_ = n.mist(base_, lin('8a7446'), n.mat('MULTIPLY', n.faixa(n.mat('ADD', infil, n.mat('MULTIPLY', n.mat('SUBTRACT', gr, .5), 1.6)), .25, .75), .60)); anel = n.mat('SINE', n.mat('MULTIPLY', n.mat('ADD', infil, n.mat('MULTIPLY', gr, 1.5)), 26)); base_ = n.mist(base_, lin('6b4c22'), n.mat('MULTIPLY', n.mat('MULTIPLY', n.faixa(anel, .80, 1), infil), .75)); base_ = n.mist(base_, lin('5e4f34'), n.mat('MULTIPLY', n.faixa(z, 1.85, 1.50), n.mat('MULTIPLY', n.faixa(gr, .35, .7), .55))); base_ = n.mist(base_, lin('4a3a24'), n.mat('MULTIPLY', n.faixa(n.fresta(.07), .85, .35), .5)); ant = n.mist(lin('8ea08a'), lin('74887a'), me_); cru = n.mist(lin('8d8069'), lin('6e604a'), n.ruido(60, P, 5)); c = n.mist(n.mist(base_, ant, cam1), cru, cam2); bol = n.mat('MULTIPLY', n.faixa(n.ruido(34, P, 2), .52, .75), infil); h = n.mat('ADD', n.mat('MULTIPLY', n.mat('ADD', cam1, n.mat('MULTIPLY', cam2, 1.8)), -1), n.mat('ADD', n.mat('MULTIPLY', pin, .22), n.mat('MULTIPLY', bol, 1.8))); REB = n.fim(c, n.mist(n.faixa(pin, .3, .7, .48, .62), .92, cam1), n.relevo(h, .0022, .9, n.relevo(n.ruido(150, P, 3), .0006, .5)))
n = Nos('rejunte'); P = n.coord(); REJ = n.fim(n.mist(lin('75664e'), lin('3a2f20'), n.faixa(n.ruido(9, P, 6), .3, .65)), .95, n.relevo(n.ruido(110, P, 5), .0022, .9))
pano_parede(ZA - .01, 2.98, 0, .011, 74, REB, 'parede'); pano_parede(-.02, ZA + .02, -.006, .0008, 12, REJ, 'argamassa')
def filete(z, sec, mat_, nome, amp=.003): P3 = np.concatenate([Q, np.full((len(Q), 1), z)], 1); P3[:, 2] += amp * ondas(P3, 4, 8); V, F, U = varre(P3, sec, tampa=False); return poe(malha(nome, V, F, mat_, U))
# viga aparente e cordão de gesso, com gordura de tinta
VG = .24; zt = np.linspace(0, 1, 120); sec = retred(.24, .34, .035, 6); px = np.linspace(-.1, 4, 140); PV = np.stack([px, np.full(140, -.12), 2.47 + .006 * np.sin(px * 3)], -1); V, F, U = varre(PV, np.concatenate([sec]), tampa=False, cima=(0, 0, 1)); V += ondas(V, 9, 4)[:, None] * .004; poe(malha('viga', V, F, REB, U))
ce = np.array([(0, 0), (.050, 0), (.055, .006), (.046, .016), (.052, .028), (.036, .042), (.022, .050), (.016, .066), (0, .072)]) * (1, -1)
def cordao(z): W = Q + NQ * .0; P3 = np.concatenate([W, np.full((len(W), 1), z)], 1); L_ = len(ce); V = (P3[:, None] + np.concatenate([NQ[:, None] * ce[None, :, :1], np.tile(ce[None, :, 1:], (len(W), 1, 1))], -1)).reshape(-1, 3); V += ondas(V, 30, 2)[:, None] * .0008; F = [(j * L_ + i, (j + 1) * L_ + i, (j + 1) * L_ + i + 1, j * L_ + i + 1) for j in range(len(W) - 1) for i in range(L_ - 1)]; poe(malha('cordao', V, F, REB))
cordao(2.30)
# ---------- azulejo peça por peça
n = Nos('azulejo'); oc = n.n('ObjectInfo').outputs['Color']; u = n.coord(); r_ = n.por_peca(); ux, uy = n.mat('ABSOLUTE', n.eixo(u, 0)), n.mat('ABSOLUTE', n.eixo(u, 1)); bo = n.faixa(n.mat('ADD', n.mat('MAXIMUM', ux, uy), n.mat('MULTIPLY', n.ruido(40, r_, 5), .012)), .066, .079); c = n.mist(oc, (0, 0, 0, 1), n.mat('MULTIPLY', n.acaso(), .13)); c = n.mist(c, lin('9a8a5e'), n.mat('MULTIPLY', n.faixa(n.ruido(7, r_, 5), .45, .7), .30)); cr = n.vor(62, r_, 'DISTANCE_TO_EDGE'); c = n.mist(c, lin('5a4326'), n.mat('MULTIPLY', n.mat('MULTIPLY', n.faixa(cr, .022, .0), n.faixa(n.acaso(), .5, .62)), .45)); c = n.mist(c, lin('43331e'), n.mat('MULTIPLY', bo, .50)); AZU = n.fim(c, n.mist(n.faixa(n.ruido(18, r_, 6), .35, .7, .07, .30), .7, bo), n.relevo(n.ruido(11, r_, 2), .0011, .55), Coat_Weight=.4, Coat_Roughness=.05)
n = Nos('barro_do_azulejo'); BARRO = n.fim(n.mist(lin('a5674a'), lin('8a5a40'), n.ruido(60)), .9)
import bmesh
def peca(w=.1495, h=.1495, e=.009):      # almofadado: a beira cai em curva
    m = 14; q = np.sort(np.concatenate([np.linspace(-1, 1, m), [-.985, -.965, -.94, .94, .965, .985]])); X, Y = np.meshgrid(q * w / 2, q * h / 2); k = lambda t: 1 - np.clip((np.abs(t) - .90) / .10, 0, 1) ** 2.2; Z = e * (.30 + .70 * k(q)[None] * k(q)[:, None]); V = np.stack([X, Y, Z], -1).reshape(-1, 3); c = len(q); F = [(j * c + i, j * c + i + 1, (j + 1) * c + i + 1, (j + 1) * c + i) for j in range(c - 1) for i in range(c - 1)]; b = [i for i in range(c)] + [j * c + c - 1 for j in range(1, c)] + [(c - 1) * c + i for i in range(c - 2, -1, -1)] + [j * c for j in range(c - 2, 0, -1)]; k0 = len(V); V = np.concatenate([V, V[b] * (1, 1, 0) - (0, 0, .004)]); F += [(b[i], k0 + i, k0 + (i + 1) % len(b), b[(i + 1) % len(b)]) for i in range(len(b))]; return V, F
PC = malha('azulejo', *peca(), [AZU, BARRO])
def quebra(sem):      # racha a peça e abre a fresta
    r = rnd(sem); b = bmesh.new(); b.from_mesh(PC); o = []; co = Vector((r.uniform(-.03, .03), r.uniform(-.03, .03), 0)); a = r.uniform(0, PI); cortes = [(co, Vector((math.cos(a), math.sin(a), .05)))]
    for lado in (1, -1):
        q = b.copy(); bmesh.ops.bisect_plane(q, geom=q.verts[:] + q.edges[:] + q.faces[:], plane_co=co + cortes[0][1] * .0007 * lado, plane_no=cortes[0][1] * lado, clear_inner=True); ed = [e for e in q.edges if e.is_boundary and abs((e.verts[0].co - co) @ cortes[0][1]) < .003 and abs((e.verts[1].co - co) @ cortes[0][1]) < .003]; f = bmesh.ops.contextual_create(q, geom=ed)['faces'] if len(ed) > 2 else []
        for x in f: x.material_index = 1
        me = bpy.data.meshes.new('trinca'); q.to_mesh(me); q.free(); [me.materials.append(m) for m in (AZU, BARRO)]; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o.append(me)
    return o
TR = [quebra(3), quebra(8), quebra(21)]; PA = .1525; CREMES = ['e6dfca', 'e2dac2', 'e9e3d2', 'ddd5bc']; na = 0
def azulejos():
    global na; tr = {('E', 4, 8): 0, ('E', 2, 7): 1, ('F', 11, 9): 2}; falta = {('E', 3, 5), ('F', 0, 9)}; troca = {('E', 2, 0): '2f5d86', ('F', 1, 6): '9fc0c4', ('E', 6, 0): '7a2a1c', ('E', 1, 9): 'cfd8d2', ('F', 10, 9): 'c9d4c4'}
    faces = [('E', (0, -.012), (0, -1), (1, 0), 3.4), ('F', (.012, 0), (1, 0), (0, -1), 1.93), ('L', (1.98, -.022), (0, -1), (-1, 0), .155), ('C', (2.0, -.20), (1, 0), (0, -1), .34), ('G', (2.40, 0), (1, 0), (0, -1), 1.4)]
    for nm, o, d, nn, L in faces:
        nc = int(L // PA) + (1 if L % PA > .03 else 0)
        for i in range(nc):
            w = min(PA, L - i * PA); ex = (w - .003) / .1495
            for j in range(10):
                if (nm, i, j) in falta: continue
                s = i * PA + w / 2; p = Vector((o[0] + d[0] * s, o[1] + d[1] * s, PA / 2 + j * PA)); X = Vector((d[0], d[1], 0)); N_ = Vector((nn[0], nn[1], 0)); Z = Vector((0, 0, 1)); X = X if X.cross(Z).dot(N_) > 0 else -X; R = Matrix((X, Z, N_)).transposed().to_4x4(); e = .0045; m = Matrix.Translation(p - N_ * (.0035 + g.uniform(-.0006, .0006))) @ R @ T(g.uniform(-.0006, .0006), g.uniform(-.0006, .0006), 0, g.normal() * e, g.normal() * e, g.normal() * .0035) @ Matrix.Diagonal((ex, 1, 1, 1)); cor = troca.get((nm, i, j)) or ('1c4a34' if j == 0 else CREMES[int(g.integers(4))])
                for me in (TR[tr[(nm, i, j)]] if (nm, i, j) in tr else [PC]): q = poe(me, M=m @ (T(g.normal() * .0005, 0, g.uniform(0, .0012), g.normal() * .008, g.normal() * .008, 0) if me is not PC else Matrix())); q.color = lin(cor); na += 1
azulejos()
for M_ in (T(.0, -3.5 * PA - .012, 5.5 * PA, 0, PI / 2, 0) @ T(rz=PI / 2), T(.5 * PA + .012, 0, 9.5 * PA, PI / 2)): V, F, U = grade(60, 60, lambda a, b: ((a - .5) * .146, (b - .5) * .146, .0015 + .0022 * (np.sin((a + b * .15) * 62) > .1) * (1 + .5 * ondas(np.stack([a, b, a], -1), 20, 3)))); poe(malha('cola', V, F, REJ), M=M_)
LIS = malha('listelo', *varre(np.stack([np.linspace(-.0745, .0745, 8), np.zeros(8), np.zeros(8)], -1), np.array([(math.cos(a) * .013, math.sin(a) * .019) for a in np.linspace(0, TAU, 20)[:-1]]), [.90, .985, 1, 1, 1, 1, .985, .90])[:2], [AZU])
for nm, o, d, nn, L in (('E', (0, -.02), (0, -1), 0, 3.4), ('F', (.02, 0), (1, 0), 0, 1.94), ('C', (2.0, -.20), (1, 0), 0, .34), ('G', (2.40, 0), (1, 0), 0, 1.4), ('L', (1.98, -.02), (0, -1), 0, .16)):
    for i in range(int(L // PA) + 1): q = poe(LIS, M=T(o[0] + d[0] * (i + .5) * PA, o[1] + d[1] * (i + .5) * PA, 1.543 + g.normal() * .0008, 0, 0, math.atan2(d[1], d[0]) + g.normal() * .006)); q.color = lin('1f5239')
# ---------- chão de caquinho, gasto no caminho
from scipy.spatial import Voronoi
def caquinhos(x0, x1, y0, y1, d=.056):
    r = rnd(6); nx, ny = int((x1 - x0) / d), int((y1 - y0) / d); X, Y = np.meshgrid((np.arange(nx) + .5) * d + x0, (np.arange(ny) + .5) * d + y0); pt = np.stack([X, Y], -1).reshape(-1, 2) + r.uniform(-.44, .44, (nx * ny, 2)) * d; vo = Voronoi(pt); V, F, C = [], [], []; cs = [lin(c)[:3] for c in ('6a2416', '7c3220', '8a4128', '5c1e14', '74301f', 'a88350', '9a7444', '2a2423')]
    for i, re in enumerate(vo.point_region):
        q = vo.regions[re]
        if -1 in q or len(q) < 3: continue
        p = vo.vertices[q]; c = p.mean(0)
        if np.abs(p - c).max() > .09: continue
        a = np.arctan2(*(p - c).T[::-1]); p = p[np.argsort(a)]; R = np.linalg.norm(p - c, axis=1); bs = r.integers(0, 1 << 30); cor = np.array(cs[int(r.choice(8, p=[.2, .2, .16, .12, .12, .07, .05, .08]))]) * r.uniform(.72, 1.12); q2 = []
        for u, w in zip(p, np.roll(p, -1, 0)): L_ = np.linalg.norm(w - u); m = max(1, int(L_ / .016)); q2 += [u + (w - u) * t + r.normal(size=2) * .0007 for t in np.arange(m) / m]
        p = np.array(q2); n0 = len(p); h = r.uniform(-.0006, .0010); tl = r.normal(size=2) * .008; o = len(V)
        for f, z in ((.0020, -.004), (.0021, .0006), (.0027, .0019), (.0042, .0026), (.0075, .0029)): e = c + (p - c) * np.maximum(1 - f / np.maximum(np.linalg.norm(p - c, axis=1, keepdims=True), .004), .1); V += [(x, y, z + h + (x - c[0]) * tl[0] + (y - c[1]) * tl[1]) for x, y in e]
        F += [(o + j * n0 + i, o + j * n0 + (i + 1) % n0, o + (j + 1) * n0 + (i + 1) % n0, o + (j + 1) * n0 + i) for j in range(4) for i in range(n0)] + [tuple(range(o + 4 * n0, o + 5 * n0))]; C += [cor] * (5 * n0)
    return V, F, C
n = Nos('caquinho'); P = n.coord(); sj = n.ruido(2.2, P, 7, .6); c = n.mist(n.cor()['Color'], lin('8a7a62'), n.mat('MULTIPLY', n.faixa(n.ruido(30, P, 7, .7), .5, .75), .32)); c = n.mist(c, lin('1f1810'), n.mat('MULTIPLY', n.faixa(sj, .42, .68), .5)); c = n.mist(c, lin('140e08'), n.mat('MULTIPLY', n.faixa(n.fresta(.10), .85, .3), .65)); CHAO = n.fim(c, n.faixa(n.mat('ADD', sj, n.mat('MULTIPLY', n.ruido(24, P, 6), .4)), .5, .95, .12, .52), n.relevo(n.ruido(55, P, 5), .0007, .6)); vq = caquinhos(-.02, 3.0, -2.9, .02); poe(malha('caquinhos', vq[0], vq[1], CHAO, None, vq[2])); n = Nos('massa_chao'); P = n.coord(); MCH = n.fim(n.mist(lin('5a4e3e'), lin('2a231b'), n.ruido(4, P, 6)), .92, n.relevo(n.ruido(160, P, 4), .0016, .8))
poe(malha('chao', *grade(100, 100, lambda s, t: (s * 4.4 - .2, t * 5 - 4.9, -.0004 + .0004 * ondas(np.stack([s * 4, t * 5, 0 * s], -1), 9, 2)))[:2], MCH))
# ======================================================= banca
def tab(l, w, h, mat_, M_, sem, r=.0022, torto=.0015, n_=10): return poe(malha('ripa', *ripa(l, w, h, r, n_, sem, torto), None) if False else (lambda q: malha('ripa', q[0], q[1], mat_, q[2]))(ripa(l, w, h, r, n_, sem, torto)), M=M_)
sm = 100
PREGO = malha('prego', *torno([(0, .0011), (.0022, .0010), (.0032, .0002), (.0032, -.002)], 10)[:2], FERRO)
def caixote(M_, w=CW, d=CD, h=CH, sem=0, mat_=None):
    r = rnd(sem); mm = mat_ or MAD
    for i in range(5): tab(w, d / 5 - .009, .007, mm, M_ @ T(0, (i - 2) * d / 5, .010, 0, 0, r.normal() * .004), sem + i)
    for s in (-1, 1):
        for k in range(2):
            z = h * (.27 + k * .49); a = r.normal(size=4) * .006; tab(w + .004, h * .40, .0075, mm, M_ @ T(0, s * d / 2, z, PI / 2 + a[0], 0, a[1]) , sem + 10 + k + s * 3); tab(d - .012, h * .40, .0075, mm, M_ @ T(s * (w / 2 - .004), 0, z, 0, 0, PI / 2) @ T(rx=PI / 2 + a[2], rz=a[3]), sem + 20 + k + s * 3)
            for x in (-1, 1): [poe(PREGO, M=M_ @ T(x * (w / 2 - .013), s * (d / 2 + .0036), z + q * h * .1, -s * -PI / 2 if s < 0 else -PI / 2)) for q in (-1, 1)] if s < 0 else None
        for x in (-1, 1): tab(h, .022, .020, mm, M_ @ T(x * (w / 2 - .018), s * (d / 2 - .016), h / 2 + .004, 0, PI / 2, 0), sem + 40 + s + x * 5, .003)
for i, (t, m) in enumerate(CX.items()): caixote(m @ T(0, 0, -.006), sem=200 + i * 60)
def banca():
    for y, z, a in ((-.80, .555, .33), (-.345, .855, .31)):      # travessas onde o caixote apoia e a tábua da frente
        for dy in (-.17, .17): tab(1.46, .045, .038, MAD2, T(1.09, y + dy, z - .032 + math.sin(a) * dy), int(1000 * abs(dy + y)), .006, .003)
    tab(1.50, .125, .024, VERDE, T(1.09, -1.012, .455, PI / 2 - .06, 0, .004), 501, .005, .004, 18); tab(1.48, .085, .022, VERDE, T(1.09, -.545, .775, PI / 2 - .05), 502, .005, .003, 18)
    for x in (.385, 1.09, 1.795):
        for y, h in ((-.985, .49), (-.565, .80), (-.10, .90)): tab(h, .052, .052, MAD2, T(x, y, h / 2, 0, PI / 2, 0), int(x * 100 + h * 9), .008, .003)
        tab(.90, .06, .022, MAD2, T(x + .036, -.54, .20, 0, 0, PI / 2) @ T(rx=PI / 2), int(x * 77), .005)
        tab(.48, .05, .022, MAD2, T(x + .036, -.78, .435, 0, 0, PI / 2) @ T(ry=-.33, rx=PI / 2), int(x * 79), .005)
    for i in range(6): tab(1.42, .115, .016, MAD2, T(1.09, -.88 + i * .14, .235, 0, 0, .003 * g.normal()), 520 + i, .004, .003)
banca(); caixote(T(.80, -.62, .25, 0, 0, .1), sem=940); caixote(T(.82, -.60, .39, 0, 0, -.08), sem=960); caixote(T(1.42, -.60, .25, 0, 0, -.15), sem=980)
# papel de seda roxo forrando maçã e mamão
def forro(M_, w, d, h, sem, sobra=.075):
    def f(s, t):
        W, D = w + 2 * (h + sobra), d + 2 * (h + sobra); a, b = (s - .5) * W, (t - .5) * D; rx = np.maximum(np.abs(a) - w / 2, 0); ry_ = np.maximum(np.abs(b) - d / 2, 0); k = np.maximum(rx, ry_); up = np.minimum(k, h); fo = np.maximum(k - h, 0); P = np.stack([a, b, 0 * a], -1); q = ondas(P, 34, sem, 7); q2 = ondas(P, 95, sem + 1, 7); x = np.sign(a) * (np.minimum(np.abs(a), w / 2) + (rx >= ry_) * fo * .8); y = np.sign(b) * (np.minimum(np.abs(b), d / 2) + (ry_ > rx) * fo * .8); z = .012 + up * 1.02 + fo * .35 - fo ** 2 * 5; am = .003 + .012 * ss(h * .5, h + .05, k); return x + q * am, y + q2 * am * .7, z + (q * .8 + q2 * .5) * am * ss(0, h, k) + .001 * q2
    V, F, U = grade(110, 100, f); poe(malha('papel', V, F, PROXO, U), M=M_)
forro(CX['maca'], CW - .05, CD - .05, CH - .012, 5); forro(CX['mamao'], CW - .05, CD - .05, CH - .012, 9)
# ======================================================= frutas assentadas pela física
ME = {}; CONT = {}; TOPO = {}
for t, v, m in json.load(open(TMP + 'frutas.json')):
    m = Matrix([m[i * 4:i * 4 + 4] for i in range(4)]); p = m.translation
    if p.z < -.05 or p.x > 3 or p.y < -2.6 or p.x < 0: continue
    chao = p.z < .075 and t not in ('mamao',)
    if chao:
        CONT['chao_' + t] = CONT.get('chao_' + t, 0) + 1
        if CONT['chao_' + t] > {'laranja': 2, 'limao': 2, 'tomate': 1}.get(t, 0): continue
    if t not in SAC and any(math.hypot(p.x - a, p.y - b) < c + .04 and p.z < d + .3 for a, b, c, d in SAC.values()): continue
    if t == 'mamao' and (p.z > .5 or math.hypot(p.x - .8, p.y + 1.3) > .4): continue
    if t == 'manga' and (abs(p.x - 1.10) > .30 or p.y < -.55) or (-.69 < p.y < -.50 and p.z > .77): continue
    if p.x > 1.97 and (t != 'tomate' or p.y > -1.1 or CONT.setdefault('balcao', 0)): continue
    if p.x > 1.97: CONT['balcao'] = 1
    if (t, v) not in ME: ME[(t, v)] = fruta(t, v)
    poe(ME[(t, v)], t, m @ T(s=g.uniform(.965, 1.0))); CONT[t] = CONT.get(t, 0) + 1; chao or TOPO.setdefault(t, []).append(p.copy())
print(CONT, flush=True)
FO = [(lambda q: malha('folha', q[0], q[1], M['folha'], q[2]))(folha(g.uniform(.07, .105), g.uniform(.030, .042), i, g.uniform(.2, .9))) for i in range(6)]; FS = [(lambda q: malha('folhaseca', q[0], q[1], M['folhaseca'], q[2]))(folha(.08, .036, i + 9, 1.3, .007)) for i in range(3)]
RAMO = malha('ramo', *talo((0, 0, 0), (0, 0, 1), .035, .0016, sem=2)[:2], M['talo'])
def folhas_em(t, k, alt):      # nas de cima, galhinho com duas ou três folhas
    L = TOPO.get(t, []); L = [p for p in L if not any((q - p).length < alt * 2.6 and q.z > p.z + alt * .9 and math.hypot(q.x - p.x, q.y - p.y) < alt * 1.4 for q in L)]; g.shuffle(L) if False else None; ix = g.permutation(len(L))[:k]
    for i in ix:
        p = L[i]; a = g.uniform(0, TAU); d = Vector((math.cos(a) * .35, math.sin(a) * .35 - .25, 1)).normalized(); b = p + d * alt; poe(RAMO, M=Matrix.Translation(b) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        for q in range(int(g.integers(2, 4))): poe(FO[int(g.integers(6))], M=Matrix.Translation(b + d * (.008 + q * .010)) @ T(rz=a + q * 2.3 + g.normal() * .3, ry=-.35 - g.random() * .4, rx=g.normal() * .3))
folhas_em('laranja', 11, .036); folhas_em('limao', 7, .027); folhas_em('goiaba', 6, .035); folhas_em('manga', 3, .05)
for i in range(13): x, y = g.uniform(.45, 1.9), g.uniform(-1.75, -1.02); poe((FO + FS)[int(g.integers(9))], M=T(x, y, .008, g.normal() * .15, .10, g.uniform(0, TAU)))
# melancias, abacaxis
MI = m_melancia(1, True); poe(m_melancia(0), M=T(1.38, -1.21, .146, 1.35, .2, .5)); poe(MI, M=T(1.245, -1.475, .118, 1.05, 0, -.30))
AB = [m_abacaxi(i) for i in range(3)]; ca = T(1.72, -1.20, .012, 0, 0, -.18); caixote(ca, .34, .30, .19, 900)
for i, (x, y, a, b) in enumerate(((-.085, -.06, .16, .10), (.08, -.065, .20, -.12), (-.075, .07, -.10, .16), (.085, .065, -.06, -.14))): poe(AB[i % 3], M=ca @ T(x, y, .125, a, b, i * 1.9))
# ======================================================= sacos de juta
def saco(x, y, r, h, sem):
    G = rnd(sem); fa = G.uniform(0, TAU, 9); fw = G.uniform(.10, .22, 9)
    def f(u, v):
        e = [0, .05, .16, .34, .52, .70, .80, .86, .90, .95, 1]; q = np.stack([np.cos(u) * 2, np.sin(u) * 2, v * 5], -1); boca = 1 + .10 * ondas(q * (1, 1, 0), 1.1, sem + 7) * ss(.6, .9, v)
        R = np.interp(v, e, [.62, .98, 1.13, 1.16, 1.05, 1.10, 1.0, 1.03, 1.15, 1.22, 1.16]) * r; z = np.interp(v, e, [0, .006, .09, .28, .50, .72, .92, 1.03, 1.01, .90, .70]) * h * boca
        d = sum(-(np.exp(-(np.abs(np.angle(np.exp(1j * (u - a - .5 * np.sin(v * 5 + a))))) / w)) * ss(.05, .3, v)) * .075 for a, w in zip(fa, fw)) + .055 * ondas(q, 1.3, sem) + .03 * ondas(q * (1, 1, 1.6), 3.4, sem + 1) + .012 * ondas(q, 11, sem + 2)
        cinta = -.028 * np.exp(-((v - .52) / .035) ** 2) * (1 + ondas(q, 3, 2)); R = R * (1 + d + cinta); return R * np.cos(u), R * np.sin(u), np.maximum(z + .014 * ondas(q, 2.6, sem + 2) * ss(.1, .5, v) + .010 * ondas(q, 9, sem) * ss(.85, .95, v), .002)
    V, F, U = bola(f, 260, 150); poe(malha('saco', V, F, JUTA, U), M=T(x, y, 0))
for i, (x, y, r, h) in enumerate(SAC.values()): saco(x, y, r, h, i + 3)
# ======================================================= varão, ganchos, cacho, uva, réstia
def tubo(p, r, mat_, n_=6, k=12, nome='tubo'): V, F, U = varre(curvo(p, n_), circ(r, k)); return poe(malha(nome, V, F, mat_, U))
YR, ZR = -.42, 2.16; tubo([(.06, YR, ZR), (.6, YR, ZR - .004), (1.2, YR, ZR - .008), (1.93, YR, ZR + .002)], .0135, FERRO)
for x in (.62, 1.86): tubo([(x, YR, ZR), (x, YR + .002, 2.3), (x + .002, YR + .12, 2.42), (x, -.2, 2.46)], .006, FERRO)
def gancho(x, z0): tubo([(x, YR, ZR + .016), (x + .014, YR, ZR + .008), (x + .010, YR, ZR - .02), (x, YR, z0 + .05), (x - .001, YR, z0 + .012), (x + .012, YR, z0 - .012), (x + .026, YR, z0), (x + .026, YR, z0 + .014)], .0028, ACO, 6, 8)
def corda(p, r=.006): return tubo(p, r, CORDA, 8, 10, 'corda')
gancho(.40, 2.06); corda([(.412, YR, 2.05), (.409, YR, 1.99), (.405, YR, 1.94)]); corda([(.405 + .024 * math.cos(a), YR + .024 * math.sin(a), 1.935 - .004 * a) for a in np.linspace(0, 11, 22)], .0045); poe(m_cacho(1, 9), M=T(.405, YR, 1.86, .03, -.02, .9))
for i, (x, z0) in enumerate(((.86, 2.03), (.985, 1.99), (1.60, 2.02))): gancho(x, z0); poe(m_uvas(i), M=T(x + .012, YR, z0 - .02, g.normal() * .05, g.normal() * .05, i * 2.))
def restia(x, z, n_=11):
    ms = [fruta('alho', i) for i in range(3)]
    for i in range(n_): a = i * 2.4; r = .020 + .006 * (i % 3 == 0); poe(ms[i % 3], M=T(x + r * math.cos(a) * 1.2, YR + r * math.sin(a), z - .10 - i * .034, 0, 0, a) @ T(ry=1.0 + g.normal() * .15, s=1.12))
    for k in range(3): t = np.linspace(0, 1, 34); P = np.stack([x + .008 * np.sin(t * 34 + k * TAU / 3) , YR + .006 * np.sin(t * 68 + k * 2), z + .03 - t * (n_ * .034 + .12)], -1); V, F, U = varre(P, circ(.0052, 8)); poe(malha('trança', V, F, CORDA, U))
gancho(1.76, 2.06); restia(1.77, 2.03)
# ======================================================= luminária baixa em cima da fruta
LX, LY, LZ = 1.17, -.84, 1.74; n = Nos('esmalte_lampada'); fr = n.geo('Backfacing'); lz = n.faixa(n.ruido(30, None, 6), .62, .64); ESM = n.fim(n.mist(lin('1d5a3c'), lin('2b1a10'), n.mat('MULTIPLY', lz, .9)), .22, n.relevo(lz, .001, -.8), Coat_Weight=.5); n = Nos('esmalte_branco'); ESB = n.fim(lin('efe9da'), .3)
pf = curvo([(.018, .150), (.034, .148), (.040, .120), (.052, .098), (.100, .070), (.150, .034), (.178, .004), (.183, -.001), (.181, -.004)], 7); q = torno(pf, 72); poe(malha('cupula', q[0], q[1], ESM), M=T(LX, LY, LZ, .02, .015)); q = torno([(max(a - .0022, .001), b - .0016) for a, b in pf], 72); poe(malha('cupula_dentro', q[0], q[1], ESB), M=T(LX, LY, LZ, .02, .015))
q = torno([(0, .20), (.012, .198), (.020, .185), (.021, .150), (.017, .146), (.017, .085), (.014, .08)], 32); poe(malha('bocal', q[0], q[1], PRETO), M=T(LX, LY, LZ)); tubo([(LX, LY, LZ + .19), (LX + .004, LY, LZ + .5), (LX - .002, LY, 3.0)], .0034, PRETO)
n = Nos('bulbo'); n.b.inputs['Emission Color'].default_value = (1, .60, .26, 1); BUL = n.fim((1, .8, .5, 1), .3, Emission_Strength=26.); q = torno(curvo([(.0135, .085), (.015, .07), (.026, .045), (.031, .022), (.026, .002), (.012, -.008), (0, -.010)], 5), 32); lb = poe(malha('bulbo', q[0], q[1], BUL), 'bulbo', T(LX, LY, LZ + .032)); lb.visible_shadow = False
def luz(tp, nome, p, e, c, alvo=None, **k):
    l = bpy.data.lights.new(nome, tp); l.energy = e; l.color = c; [setattr(l, a, b) for a, b in k.items()]; o = bpy.data.objects.new(nome, l); S.collection.objects.link(o); o.location = p
    if alvo: o.rotation_euler = (Vector(alvo) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    return o
luz('POINT', 'lampada', (LX, LY, LZ + .052), 56, (1, .60, .29), shadow_soft_size=.024)
luz('AREA', 'rua', (.06, -2.65, 1.25), 135, (.29, .53, 1.), (1.3, -1.2, .45), shape='RECTANGLE', size=.95, size_y=2.0)
luz('AREA', 'tubo_velho', (2.9, -3.3, 2.75), 2.6, (.70, 1., .84), (1.8, -1.2, .8), shape='RECTANGLE', size=1.2, size_y=.06)
# ======================================================= balcão: almofada, tampo de pedra gasto
BX, BY0, BY1, BH = 1.98, -1.36, -.82, .985; bw = 1.7
def bloco(w, d, h, r, mat_, M_, nome='bloco', s=6): V, F, U = almofada(w, d, h, r, s); return poe(malha(nome, V, F, mat_, U), M=M_)
bloco(bw, BY1 - BY0 - .03, BH - .10, .010, VERDE2, T(BX + bw / 2 + .015, (BY0 + BY1) / 2, .08)); bloco(bw - .06, BY1 - BY0 - .09, .09, .006, PRETO, T(BX + bw / 2 + .04, (BY0 + BY1) / 2, 0))
def almofadada(M_, w, h, sem):      # quadro com montante, travessa e almofada saltada
    tab(h, .085, .020, VERDE2, M_ @ T(-w / 2 + .0425, 0, h / 2, 0, PI / 2, 0) @ T(rx=PI / 2), sem, .004, .0015); tab(h, .085, .020, VERDE2, M_ @ T(w / 2 - .0425, 0, h / 2, 0, PI / 2, 0) @ T(rx=PI / 2), sem + 1, .004, .0015)
    for z, a in ((.05, .10), (h * .60, .085), (h - .045, .09)): tab(w - .17, a, .019, VERDE2, M_ @ T(0, 0, z, PI / 2), sem + int(z * 100), .004, .0012)
    for z0, z1 in ((.10, h * .60 - .0425), (h * .60 + .0425, h - .09)):
        a, b = w - .17, z1 - z0; V, F = [], []; niv = [(0, 0), (.012, .0), (.020, .0045), (.050, .0125), (.054, .0145), (.060, .0145)]
        for i, k in niv: V += [(p, -k, q) for p, q in retred(a - 2 * i, b - 2 * i, .004, 3)]
        k = 16; F = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(5) for i in range(k)] + [tuple(range(5 * k, 6 * k))]; me = malha('almofada', V, F, VERDE2); poe(me, M=M_ @ T(0, .004, (z0 + z1) / 2))
almofadada(T(BX + .004, (BY0 + BY1) / 2, .085, 0, 0, -PI / 2), BY1 - BY0 - .02, BH - .115, 700); [almofadada(T(BX + .30 + i * .56, BY0 + .004, .085), .56, BH - .115, 720 + i * 9) for i in range(2)]
n = Nos('pedra'); P = n.coord(); v1 = n.ruido(260, P, 2); v2 = n.vor(150, P, 'F1', 'Color'); c = n.mist(lin('b9b0a0'), lin('8d8272'), n.faixa(v1, .4, .6)); c = n.mist(c, lin('3a332c'), n.faixa(n.eixo(v2, 0), .80, .84)); c = n.mist(c, lin('7a4a38'), n.faixa(n.eixo(v2, 1), .86, .9)); sj = n.ruido(6, P, 7, .62); c = n.mist(c, lin('5e4a30'), n.mat('MULTIPLY', n.faixa(sj, .45, .7), .55)); PED = n.fim(c, n.faixa(sj, .35, .7, .12, .42), n.relevo(n.ruido(13, P, 2), .0014, .4))
V, F, U = almofada(bw + .06, BY1 - BY0 + .06, .036, .015, 7); poe(malha('tampo', V, F, PED), M=T(BX + bw / 2 + .012, (BY0 + BY1) / 2, BH - .036)); Z0 = BH + .0005
# ---------- balança de prato
def balanca(M_):
    niv = [(.0, .27, .20), (.012, .285, .215), (.035, .28, .21), (.06, .24, .175), (.10, .19, .13), (.15, .165, .105), (.20, .17, .10), (.215, .15, .085), (.222, .10, .05)]; V, F = [], []; k = 40; nv = curvo(niv, 4)
    for z, w, d in nv: V += [(a, b, z) for a, b in retred(w, d, min(w, d) * .38, 9)]
    F = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(len(nv) - 1) for i in range(k)] + [tuple(range((len(nv) - 1) * k, len(nv) * k))]; poe(malha('corpo', V, F, VERM), M=M_)
    C = M_ @ T(0, .01, .325); q = torno(curvo([(0, -.045), (.10, -.045), (.128, -.036), (.136, 0), (.128, .036), (.121, .041), (.116, .037)], 5), 80); poe(malha('caixa', q[0], q[1], VERM), M=C @ T(rx=PI / 2)); q = torno(curvo([(.114, .030), (.116, .042), (.122, .046), (.127, .040), (.128, .030)], 5), 80); poe(malha('aro', q[0], q[1], ACO), M=C @ T(rx=PI / 2)); a = np.arange(64) / 64 * TAU; me = malha('mostrador', [(.117 * math.cos(b), .117 * math.sin(b), 0) for b in a], [tuple(range(64))], imagem('mostrador', 'mostrador.png', .5, 0, .35), [(.5 + .5 * math.cos(b), .5 + .5 * math.sin(b)) for b in a], liso=False); poe(me, M=C @ T(0, -.032, 0, PI / 2)); ang = math.radians(-225 + 2.35 * 18) * -1; V, F, U = varre([(-.02, 0, 0), (.05, 0, 0), (.098, 0, 0)], retred(.007, .001, .0003, 2), [1.3, .9, .25]); poe(malha('ponteiro', V, F, VERM), M=C @ T(0, -.035, 0, PI / 2) @ T(rz=ang)); q = torno([(0, .003), (.007, .002), (.008, -.002)], 20); poe(malha('pino', q[0], q[1], ACO), M=C @ T(0, -.0365, 0, PI / 2)); q = torno([(0, .009), (.06, .0075), (.114, 0)], 64); poe(malha('vidro', q[0], q[1], VID), M=C @ T(0, -.036, 0, PI / 2)).visible_shadow = False
    q = torno([(.012, 0), (.012, .035), (.03, .042)], 24); poe(malha('haste', q[0], q[1], ACO), M=M_ @ T(0, .01, .455)); q = torno(curvo([(0, 0), (.10, .001), (.135, .010), (.160, .032), (.166, .036), (.167, .033), (.160, .026), (.137, .004), (.10, -.004), (0, -.005)], 5), 80); poe(malha('prato', q[0], q[1], ACO), M=M_ @ T(0, .01, .500))
    for x, y, t, v in ((-.055, .02, 'tomate', 0), (.035, -.03, 'tomate', 1), (.03, .055, 'tomate', 2), (-.02, -.055, 'tomate', 3)): poe(ME.get((t, v)) or fruta(t, v), M=M_ @ T(x, y, .531, g.normal() * .3, g.normal() * .3, x * 90))
balanca(T(2.335, -1.03, Z0, 0, 0, -.22))
# ---------- caderno de fiado, caneta amarrada, calculadora, garrafa, baleiro, notas no espeto
def caderno(M_):
    for s, a in ((-1, 'caderno0.png'), (1, 'caderno1.png')):
        def f(u, t, s=s): x = s * u * .128; z = .012 * np.sin(PI * np.clip(u, 0, 1) ** .55) * (1 - .3 * u) + .003 + .0015 * np.sin(t * 5 + s) * u; return x, (t - .5) * .185, z + .012 * ss(.75, 1, u) * ss(.25, 0, t) * (s > 0)
        V, F, U = grade(26, 14, f); U = U if s > 0 else np.stack([1 - U[:, 0], U[:, 1]], -1); poe(malha('pagina', V, F if s > 0 else [q[::-1] for q in F], imagem('pag' + a, a, .8, .1, .2), U), M=M_); V[:, 2] = V[:, 2] * .55 + .0005; poe(malha('miolo', V * (1.012, 1.01, 1), F, plano('miolo', 'cdbf98', .9)), M=M_)
    bloco(.268, .196, .0035, .0015, plano('capa', '3a1a16', .6), M_, 'capa', 3)
MC = T(2.15, -1.245, Z0, 0, 0, .16); caderno(MC)
cz = Z0 + .021; V, F, U = varre([(-.072, 0, 0), (-.069, 0, 0), (-.02, 0, 0), (.05, 0, 0), (.054, 0, 0), (.064, 0, 0), (.071, 0, 0)], circ(.0040, 6), [.6, 1, 1, 1, .85, .7, .12]); poe(malha('caneta', V, F, plano('bic', '1c3a9a', .12), liso=False), M=T(2.205, -1.262, cz, 0, .05, .9)); corda([(2.160, -1.319, cz + .003), (2.13, -1.335, Z0 + .005), (2.06, -1.345, Z0 + .002), (2.01, -1.31, Z0 + .002), (1.995, -1.22, Z0 + .002), (1.985, -1.15, Z0 + .002)], .0011); poe(PREGO, M=T(1.988, -1.148, Z0 + .001, s=1.8))
def calculadora(M_):
    bloco(.098, .150, .020, .007, CREME, M_ @ T(rx=.05, z=.003)); T1 = M_ @ T(rx=.05, z=.003); bloco(.078, .026, .003, .0014, plano('visor', '5f6b4a', .12), T1 @ T(0, .050, .0190)); tk = plano('tecla', '3a352e', .35); tg = plano('tecla_gasta', '8d8570', .2); tv = plano('tecla_verm', '8a2a1c', .35)
    for i in range(4):
        for j in range(5): bloco(.0155, .0125, .006, .0028, tv if (i == 3 and j == 4) else tg if (i + j * 3) % 4 == 1 else tk, T1 @ T((i - 1.5) * .0205, .022 - j * .0205, .0185, g.normal() * .02, 0, g.normal() * .02), s=4)
calculadora(T(2.415, -1.265, Z0, 0, 0, -.30))
def baleiro(M_):
    pv = curvo([(.045, .006), (.062, .008), (.070, .022), (.071, .06), (.070, .12), (.064, .150), (.052, .166), (.050, .178)], 5); q = torno(np.concatenate([[(0, .006)], pv, (pv - (.0032, 0))[::-1], [(0, .0095)]]), 72); poe(malha('pote', q[0], q[1], VID), M=M_).visible_shadow = False; q = torno(curvo([(.054, .172), (.056, .178), (.055, .194), (.046, .202), (.014, .206), (.010, .212), (.013, .220), (.008, .227), (0, .228)], 4), 56); poe(malha('tampa', q[0], q[1], ACO), M=M_); r = rnd(5); cs = [plano('bala' + c, c, .22, .0004, Coat_Weight=.4) for c in ('c22a1c', 'e2a21c', '2f7a3a', 'd86a8a', 'e6ddc4', '3a5fa8')]
    def fb_(u, v): z = (v - .5) * 2; a = np.abs(z); R = np.where(a < .5, .0085 * np.sqrt(np.clip(1 - (a / .56) ** 2, 0, 1)) + .0012, .0022 + .0075 * ss(.55, 1, a) * (1 + .25 * np.cos(8 * u))); return R * np.cos(u), R * np.sin(u), z * .0165
    V, F, U = bola(fb_, 20, 18); MB = [malha('bala', V, F, m) for m in cs]
    for i in range(150): z = .016 + .106 * (i / 150); rr = .053 * math.sqrt(r.random()) if i % 3 else .055; a = r.uniform(0, TAU); poe(MB[int(r.integers(6))], M=M_ @ T(rr * math.cos(a), rr * math.sin(a), z, *r.uniform(0, TAU, 3)))
baleiro(T(2.095, -.915, Z0, 0, 0, .3))
def garrafa(M_): q = torno(curvo([(0, 0), (.048, 0), (.052, .006), (.052, .03), (.052, .20), (.050, .222), (.040, .238), (.036, .243)], 5), 64); poe(malha('garrafa', q[0], q[1], plano('termica', '1f4f6a', .22, Coat_Weight=.4)), M=M_); [poe(malha('aro', *torno(curvo([(.0515, z - .007), (.0545, z - .004), (.0545, z + .004), (.0515, z + .007)], 3), 64)[:2], ACO), M=M_) for z in (.028, .196)]; q = torno(curvo([(.040, .238), (.043, .242), (.041, .29), (.038, .306), (.030, .311), (0, .312)], 5), 56); poe(malha('copo', q[0], q[1], CREME), M=M_); V, F, U = varre(curvo([(.050, 0, .19), (.080, 0, .185), (.090, 0, .14), (.084, 0, .08), (.051, 0, .062)], 7), retred(.018, .008, .0035, 4)); poe(malha('alca', V, F, CREME), M=M_)
garrafa(T(2.52, -.915, Z0, 0, 0, 2.6))
# espeto de notas
MN = T(2.215, -.895, Z0); q = torno([(0, .010), (.02, .009), (.034, .004), (.035, 0)], 40); poe(malha('base', q[0], q[1], FERRO), M=MN); tubo([tuple(MN @ Vector((0, 0, z))) for z in (.005, .06, .115)], .0012, ACO, 3, 6); NT = imagem('nota', 'nota.png', .85, .1, .2)
for i in range(7): V, F, U = grade(10, 14, lambda s, t: ((s - .45) * .075, (t - .35) * .11, .010 * ((s - .45) ** 2 + (t - .35) ** 2) * 2.6 + .003 * np.sin(s * 5 + i) - .02 * ss(.4, 1, t) * (i % 2))); poe(malha('nota', V, F, NT, U), M=MN @ T(0, 0, .022 + i * .009, g.normal() * .10, g.normal() * .10, g.uniform(-.7, .9) + 2.8))
# ======================================================= na parede: calendário, retrato, rádio na prateleira, cano, quadro
def papel_parede(arq, w, h, M_, mm=None, cur=.012): V, F, U = grade(16, 22, lambda s, t: ((s - .5) * w, -.004 - cur * (1 - t) ** 3 * (.4 + .6 * s), (t - .5) * h)); poe(malha('papel', V, F, mm or imagem(arq, arq, .7, 0, .35), U), M=M_)
papel_parede('calendario.png', .235, .335, T(2.165, -.212, 1.80, 0, -.02, 0)); poe(PREGO, M=T(2.165, -.222, 1.955, PI / 2, s=1.6))
tab(.62, .19, .022, MAD2, T(2.72, -.10, 1.655), 811, .004, .003)
for x in (2.50, 2.95): tubo([(x, -.012, 1.50), (x, -.02, 1.56), (x, -.09, 1.63), (x, -.17, 1.642)], .006, FERRO)
def radio(M_):
    bloco(.27, .085, .165, .022, madeira('radio_mad', '4a2412', '74401f', .3, .25), M_, 'radio', 8); V, F, U = grade(1, 1, lambda s, t: ((s - .5) * .205, 0 * s, (t - .5) * .048)); poe(malha('dial', V, F, imagem('dial', 'radio.png', .3, 0, .2), U), M=M_ @ T(0, -.0435, .128)); n = Nos('tela_radio'); u = n.coord(); w = n.mat('MULTIPLY', n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), 1900)), n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 2), 1900))); tl = n.fim(n.mist(lin('5a4526'), lin('a88a52'), n.faixa(w, -.5, .8)), .9, n.relevo(w, .001, 1)); poe(malha('tela', V, F, tl), M=M_ @ T(-.028, -.0435, .062) @ Matrix.Diagonal((.72, 1, 1.35, 1)))
    for x, z in ((.088, .082), (.088, .040)): q = torno(curvo([(.018, 0), (.018, .010), (.015, .016), (0, .017)], 4), 40); poe(malha('botao', q[0], q[1], CREME), M=M_ @ T(x, -.042, z, PI / 2))
    tubo([tuple(M_ @ Vector(p)) for p in ((.11, .02, .155), (.16, .02, .30), (.21, .02, .45))], .0018, ACO, 4, 8)
radio(T(2.60, -.10, 1.667, 0, 0, .10)); PF = T(2.86, -.085, 1.668, -.16, 0, -.18); V, F, U = grade(1, 1, lambda s, t: ((s - .5) * .15, 0 * s, t * .112)); poe(malha('retrato', V, F, imagem('retrato', 'retrato.png', .25, 0, .2), U), M=PF @ T(0, -.008, .014))
for l, m in ((.182, T(0, 0, .007, PI / 2)), (.182, T(0, 0, .133, PI / 2)), (.14, T(-.083, 0, .07, 0, PI / 2, 0) @ T(rx=PI / 2)), (.14, T(.083, 0, .07, 0, PI / 2, 0) @ T(rx=PI / 2))): tab(l, .018, .014, MAD2, PF @ m, int(l * 1000), .003, 0)
CAN = esmalte('cano', 'd2c498', 'dccfa8', .5, '5a4a38', .5); tubo([(1.86, -.028, 2.30), (1.86, -.026, 1.9), (1.86, -.027, 1.70), (1.86, -.027, 1.64)], .0125, CAN, 8, 14); tubo([(.030, -1.75, 2.12), (.030, -1.2, 2.122), (.030, -.5, 2.118), (.030, -.16, 2.12), (.034, -.075, 2.118), (.060, -.034, 2.105), (.066, -.030, 2.04), (.066, -.030, 1.8), (.066, -.032, 1.2), (.066, -.030, .5)], .0145, CAN, 10, 14)
for x, y, z, a in ((1.86, -.026, 2.14, 0), (1.86, -.026, 1.78, 0), (.066, -.03, 1.9, 0), (.066, -.03, 1.36, 0), (.066, -.03, .9, 0)): V, F, U = varre([(-.030, .010, 0), (-.019, .004, 0), (-.0155, -.008, 0), (0, -.0165, 0), (.0155, -.008, 0), (.019, .004, 0), (.030, .010, 0)], retred(.002, .016, .0008, 2), cima=(0, 0, 1)); poe(malha('abraçadeira', V, F, CAN), M=T(x, y, z))
MQ = T(1.86, 0, 1.585); bloco(.10, .125, .038, .010, PRETO, MQ @ T(0, -.004, 0, PI / 2)); q = torno(curvo([(.026, 0), (.026, .006), (.018, .012), (0, .013)], 4), 36); poe(malha('rosca', q[0], q[1], LATAO), M=MQ @ T(0, -.040, 0, PI / 2)); tubo([tuple(MQ @ Vector(p)) for p in ((0, -.05, 0), (0, -.064, .010), (0, -.074, .024))], .0042, LATAO, 4, 10)
# chapéu de palha no prego
n = Nos('palha'); u = n.coord('UV'); w = n.mat('MULTIPLY', n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), TAU * 90)), n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 1), TAU * 95))); PAL = n.fim(n.mist(lin('a07a3c'), lin('d8b878'), n.faixa(n.mat('ADD', w, n.ruido(40)), -.2, 1.3)), .7, n.relevo(w, .0018, .9)); q = curvo([(0, .118), (.045, .116), (.075, .100), (.088, .06), (.092, .012), (.110, .001), (.150, -.006), (.190, .004), (.193, .007)], 8)
V, F, U = torno(q, 120); an = np.arctan2(V[:, 1], V[:, 0]); R_ = np.hypot(V[:, 0], V[:, 1]); V[:, 2] += .016 * np.sin(2 * an + .6) * ss(.10, .19, R_) + .004 * np.sin(7 * an) * ss(.15, .19, R_) - .022 * np.exp(-(V[:, 1] / .022) ** 2) * ss(.09, .02, R_); poe(malha('chapeu', V, F, PAL, U), M=T(.045, -1.02, 1.78, 0, PI / 2 - .10, 0) @ T(rz=.5)); q2 = torno([(.0905, .018), (.0935, .020), (.0915, .040), (.0885, .042)], 100); poe(malha('fita', q2[0], q2[1], plano('fita', '5a1712', .6)), M=T(.045, -1.02, 1.78, 0, PI / 2 - .10, 0))
# ======================================================= cartazes de papelão fincados e pregados
n = Nos('onda'); PAPQ = n.fim(n.mist(lin('6e4a28'), lin('b98a56'), n.faixa(n.mat('SINE', n.mat('MULTIPLY', n.eixo(n.coord(), 0), 900)), -.6, .6)), .95)
def cartaz(i, M_, w=.20, h=.137, vara=True):
    r = rnd(i + 40); a, b = r.uniform(-.014, .014, 2); f = lambda s, t: ((s - .5) * w + .0015 * np.sin(t * 9 + i), a * 4 * (s - .5) ** 2 + b * (t - .5) + .003 * ondas(np.stack([s * w, t * h, 0 * s], -1), 30, i), (t - .5) * h + .0015 * np.sin(s * 11 + i)); V, F, U = grade(24, 16, f); poe(malha('cartaz', V, F, imagem(f'cartaz{i}', f'cartaz{i}.png', .92, 0, .15), U), M=M_); V2 = np.concatenate([V, V + (0, .0042, 0)]); c = 25; bd = list(range(25)) + [j * c + 24 for j in range(1, 17)] + [16 * c + k for k in range(23, -1, -1)] + [j * c for j in range(15, 0, -1)]; F2 = [(bd[k], bd[(k + 1) % len(bd)], bd[(k + 1) % len(bd)] + len(V), bd[k] + len(V)) for k in range(len(bd))] + [tuple(x + len(V) for x in q[::-1]) for q in F]; poe(malha('papelao', V2 + (0, .0004, 0), F2, PAPQ, liso=False), M=M_)
    if vara: q = tab(.30, .012, .006, MAD, M_ @ T(.02, .010, -.09, 0, PI / 2, 0) @ T(rx=PI / 2), i + 60, .002)
    else: poe(PREGO, M=M_ @ T(0, -.004, h * .38, PI / 2, s=1.7))
def alto(t): L = TOPO[t]; return max(L, key=lambda p: p.z + .25 * p.y)
for i, t, dx, dz, a in ((0, 'laranja', .07, .15, .10), (1, 'limao', -.10, .15, -.10), (2, 'tomate', .05, .15, .07), (3, 'maca', .10, .15, -.09), (4, 'manga', -.09, .16, .08), (5, 'goiaba', .06, .15, -.07)): c = CX[t].translation; z = np.percentile([p.z for p in TOPO[t]], 88); cartaz(i, T(c.x + dx, c.y + .125, z + dz * .82, -.16, a * .8, a))
cartaz(6, CX['mamao'] @ T(.08, -.228, .072, -.02, .05), .16, .110, False); cartaz(7, T(.60, YR - .13, 1.72, 0, .06, .10), .19, .13, False); cartaz(8, T(2.30, -1.392, .755, .02, .035, 0), .19, .13, False); corda([(.60, YR - .132, 1.785), (.60, YR - .06, 1.96), (.60, YR, ZR + .012)], .0014)
# chão vivo: papel, casca de cebola, um pedaço de barbante
for i in range(16): a = rnd(i); V, F, U = grade(6, 6, lambda s, t: ((s - .5) * .03, (t - .5) * .024, .004 + .008 * ((s - .5) ** 2 * 4) + .002 * np.sin(t * 6 + i))); poe(malha('casca_solta', V, F, M['cebola'], U * .15), M=T(a.uniform(.30, .72), a.uniform(-1.62, -1.10), .004, 0, 0, a.uniform(0, 6)))
corda([(1.02, -1.62, .008), (1.08, -1.66, .007), (1.16, -1.62, .008), (1.13, -1.56, .010), (1.06, -1.60, .012), (1.10, -1.70, .007), (1.24, -1.72, .007)], .0016)
# resto da sala, só para refletir: teto e fundo escuros
n = Nos('fundo'); FUN = n.fim(lin('8d8468'), .8); poe(malha('teto', *grade(1, 1, lambda s, t: (s * 6 - 1, -4.9 + t * 5, 2.98 + 0 * s))[:2], FUN)); poe(malha('lado', *grade(1, 1, lambda s, t: (4 + 0 * s, -4.9 + s * 5, t * 3))[:2], FUN)); poe(malha('tras', *grade(1, 1, lambda s, t: (-1 + s * 6, -4.9 + 0 * s, t * 3))[:2], FUN))
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[1].default_value = 0
# ======================================================= foto
SA, LG, AM = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); OPC = sys.argv[5:]; barro = 'barro' in OPC
CAM = {'capa': ((1.40, -3.28, 1.34), (1.18, -.45, .835), 28.0, 1.2, 4.5), 'laranja': ((.72, -1.36, .98), (.66, -.92, .70), 35, 1.25, 8), 'azulejo': ((.42, -.62, 1.42), (.03, -.40, 1.22), 35, 1, 8), 'balcao': ((1.92, -1.72, 1.36), (2.18, -1.22, 1.03), 35, 1.25, 8), 'uva': ((.70, -.84, 1.80), (.90, -.42, 1.89), 35, 1.25, 8), 'saco': ((.52, -1.55, .78), (.26, -1.08, .40), 35, 1.25, 8), 'reboco': ((.50, -.70, 2.02), (.10, -.02, 1.92), 35, 1.25, 8)}
q = next((o for o in OPC if o in CAM), 'capa'); p, a, mm, prop, ab = CAM[q]; c = bpy.data.cameras.new(q); c.lens = mm; c.clip_start = .03; c.dof.use_dof = True; c.dof.aperture_fstop = ab; c.dof.focus_distance = (Vector((1.0, -.95, .75)) - Vector(p)).length if q == 'capa' else (Vector(a) - Vector(p)).length; o = bpy.data.objects.new(q, c); S.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(a) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); S.camera = o
if barro:
    n = Nos('barro'); n.fim((.42, .41, .39, 1), .75); B = n.m
    for me in bpy.data.meshes:
        if me.name.startswith('bulbo'): continue
        for i in range(len(me.materials)): me.materials[i] = B
    for l in bpy.data.lights: l.color = [1 - (1 - x) * .22 for x in l.color]
    BUL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1, .9, .78, 1)
S.render.engine = 'CYCLES'; y = S.cycles; y.samples = AM; y.use_adaptive_sampling = True; y.adaptive_threshold = .015; y.use_denoising = True; y.denoising_prefilter = 'ACCURATE'; y.max_bounces = 8; y.diffuse_bounces = 4; y.transmission_bounces = 8; y.sample_clamp_indirect = 3; y.caustics_reflective = y.caustics_refractive = False; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast' if barro else 'AgX - Punchy'; S.view_settings.exposure = float(os.environ.get('EXP', .10 if barro else .74)); S.render.resolution_x = LG; S.render.resolution_y = int(LG / (prop if q == 'capa' else 1.25)); S.render.image_settings.file_format = 'PNG'; S.render.filepath = SA; S.render.use_persistent_data = True
dg = bpy.context.evaluated_depsgraph_get(); un = sum(sum(len(p.vertices) - 2 for p in me.polygons) for me in bpy.data.meshes if me.users); tri = {me.name: sum(len(p.vertices) - 2 for p in me.polygons) for me in bpy.data.meshes}; print('triângulos na cena', sum(tri[o.data.name] for o in S.objects if o.type == 'MESH'), 'guardados', un, 'objetos', len(S.objects), 'azulejos', na, flush=True)
bpy.ops.render.render(write_still=True)
