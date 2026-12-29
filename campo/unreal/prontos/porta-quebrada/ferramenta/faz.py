# python3 faz.py popular|apartamento|blindada   (PORTA_TMP = pasta de trabalho)
from racha import *; from ferragem import *; import trimesh, time
from tinta import *
SAI = TMP; os.makedirs(SAI, exist_ok=True); t0 = time.time(); INFO = {}; NOVO = '--so-malha' not in sys.argv
SEM = dict(popular=3, apartamento=40, blindada=70)[QUEM]; PELE = dict(popular=P.popular, apartamento=P.verniz, blindada=P.aco_pintado)[QUEM]; DENS = dict(popular=640, apartamento=560, blindada=7850)[QUEM]; ABRE = 58.
quebra = QUEM != 'blindada'
if quebra: g, S, S0, pe = globals()[QUEM](); gb, Sb, Sb0, pb = batente(); print('campo', round(time.time() - t0))
def amassa(x, z, fase):
    """fundura do amassado na chapa de aco, em metros"""
    X, Z = x * 1000, z * 1000; d = np.zeros_like(X); K = [(632, 770, 8.5, 34, 30), (640, 905, 3.6, 62, 88)] + ([(598, 652, 13.0, 40, 34), (612, 800, 7.0, 95, 120), (700, 800, 9.5, 30, 28)] if fase == 'castigada' else [])
    for cx, cz, a, rx, rz in K:   # chapa dobra em cone, com beirada marcada e vinco saindo da pancada
        r_ = np.hypot((X - cx) / (rx * 1.75), (Z - cz) / (rz * 1.75)); q = np.sqrt(np.maximum(1 - r_, 0) ** 2 + .0035) - .059; d += a * 1.15 * q - a * .10 * np.exp(-((r_ - 1.08) / .10) ** 2)
    for (x0, z0), (x1, z1), a, w in [((632, 770), (560, 905), 2.6, 15), ((632, 770), (712, 716), 2.4, 13)] + ([((598, 652), (520, 590), 4.2, 17), ((598, 652), (560, 905), 3.6, 17), ((700, 800), (742, 716), 3.4, 13), ((598, 652), (700, 800), 3.2, 14)] if fase == 'castigada' else []):
        u = np.clip(((X - x0) * (x1 - x0) + (Z - z0) * (z1 - z0)) / ((x1 - x0) ** 2 + (z1 - z0) ** 2), 0, 1); d += a * (1 - u) ** .7 * np.exp(-np.sqrt((X - x0 - u * (x1 - x0)) ** 2 + (Z - z0 - u * (z1 - z0)) ** 2 + 4) / w)
    om = np.exp(-(((X - 610) / 120) ** 2 + ((Z - 1400) / 80) ** 2) ** 1.3); d += (5.0 if fase == 'marcada' else 9.0) * om; b = np.clip(np.minimum(np.minimum(X - 440, 797 - X), np.minimum(Z - 452, 1548 - Z)) / 26, 0, 1); d *= b * b * (3 - 2 * b); q = np.maximum(np.abs(X - XF * 1000) - 28, np.abs(Z - 968) - 134); return d * sm(1, 18, q) / 1000
# ---------- texturas
if NOVO:
    F_ = P.campos(SEM); PELE('folha', F_, P.DOM, (2048, 1024), 'inteira')
    for f in FASES[1:]:
        d = mapa_racha(g, pe, 'frente', (4096, 2048)) if f in ('lascada', 'aberta') else None; PELE('fecho_' + f, F_, JAN, (4096, 2048), f, **(dict(fundo=lambda x, z, f=f: amassa(x, z, f)) if QUEM == 'blindada' else dict(dist=d)))
        if d is not None: PELE('fundo_' + f, F_, JAN, (2048, 1024), 'inteira', dist=mapa_racha(g, pe, 'tras', (2048, 1024)), sem=SEM + 5)
        if d is not None: PELE('batente_' + f, {k: v[:, ::-1] for k, v in F_.items()}, (.30, .40, UB[1], UB[2]), (2048, 256), 'inteira', dist=mapa_batente(gb, pb, (2048, 256)), sem=SEM + 9)
    if QUEM == 'popular': P.quebrada('miolo', (.80, .62, .40), (.50, .31, .16), 5)
    if QUEM == 'apartamento': P.quebrada('miolo', (.80, .62, .38), (.52, .34, .17), 5); P.quebrada('borda', (.62, .37, .20), (.33, .16, .08), 6); P.quebrada('chapa', (.50, .35, .21), (.31, .195, .105), 7)
    P.metal('latao', (.74, .47, .17), (.20, .105, .036), (.22, .50), 11, .5); P.metal('aco', (.56, .56, .55), (.33, .32, .31), (.24, .44), 12, .42, 1.); P.metal('preto', (.022, .022, .023), (.040, .038, .036), (.42, .56), 13, .5); print('texturas', round(time.time() - t0))
# ---------- quanto cada camada afunda
def sobe(a, b, x): return sm(a, b, x)
c_z = lambda p: -1.
def ponte(z, a, b, c=zL): return np.where(z < c, sobe(a, c, z), sobe(b, c, z))
def dobra(V0, ponta, sx, sy, pot=1.8, gira=0.):
    L0 = abs(V0[:, 2] - ponta).max(); c0 = V0[:, :2].mean(0); return lambda V: dobra_(V, ponta, sx, sy, pot, gira, L0, c0)
def dobra_(V, ponta, sx, sy, pot, gira, L, c):
    """peca ainda presa: fixa em z=ponta, curva para fora conforme se afasta"""
    V = V.copy(); s = np.clip((V[:, 2] - ponta) * np.sign(c_z(ponta)) / L, 0, 1.6); a = math.radians(gira) * s ** 1.5; q = V[:, :2] - c; V[:, 0] = c[0] + q[:, 0] * np.cos(a) - q[:, 1] * np.sin(a) + sx * s ** pot; V[:, 1] = c[1] + q[:, 0] * np.sin(a) + q[:, 1] * np.cos(a) + sy * s ** pot; V[:, 2] += np.sign(ponta - V[:, 2]) * (sx ** 2 + sy ** 2) / L * .5 * s ** 2; return V
if QUEM == 'popular':
    RAMPA = lambda V: .72 + .28 * np.clip((V[:, 0] - W + .078) / .078, 0, 1)
    AFUNDA = {'presa_frente': (.0100, .84, 1.24, 0), 'ripa_1': (.0100, .84, 1.24, 0), 'ripa_2': (.0140, .93, 1.13, .0003), 'ripa_3': (.0140, .93, 1.13, .0003), 'presa_borda': (.0118, .92, 1.25, .0021), 'ripa_4': (.0118, .92, 1.25, .0021)}
    ABERTA = {'presa_frente': lambda V: dobra(V, V[:, 2].max(), -.004, -.024, 1.8, -14), 'presa_borda': lambda V: dobra(V, V[:, 2].max(), .040, -.012, 1.7, 16)}
elif QUEM == 'apartamento':
    RAMPA = lambda V: .72 + .28 * np.clip((V[:, 0] - W + .11) / .11, 0, 1)
    AFUNDA = {'presa_frente': (.0044, .70, 1.30, 0), 'chapa_1': (.0044, .70, 1.30, 0), 'chapa_2': (.0044, .70, 1.30, 0), 'presa_borda': (.0062, .73, 1.27, .0019), 'ripa_1': (.0062, .73, 1.27, .0019), 'ripa_2': (.0058, .90, 1.15, 0), 'ripa_3': (.0058, .98, 1.15, 0), 'ripa_4': (.0058, .98, 1.15, 0), 'presa_tras': (.0100, .70, 1.32, 0), 'chapa_3': (.0100, .70, 1.32, 0)}
    ABERTA = {'presa_frente': lambda V: dobra(V, V[:, 2].max(), -.004, -.040, 1.7, -18), 'presa_borda': lambda V: dobra(V, V[:, 2].max(), .036, .004, 1.7, 10), 'presa_tras': lambda V: dobra(V, V[:, 2].max(), .004, .055, 1.7, 15)}
BAT_AF = {'presa_batente': (.0104, .88, 1.20), 'lasca_batente_1': (.0104, .88, 1.20), 'lasca_batente_2': (.0104, .88, 1.20)}
ALVO = dict(folha=11400 if QUEM == 'popular' else 10000, presa_borda=1500)
# ---------- batente
def prisma(n, Pt, z0, z1, m, tampa=False):
    k = len(Pt); V = [(x, y, z) for z in (z0, z1) for x, y in Pt]; F = []; 
    for i in range(k): j = (i + 1) % k; F += [(i, j, j + k), (i, j + k, i + k)]
    return obj(n, V, F, [m])
def quadro(fase, meio):
    """batente e guarnicoes; meio = deixa vazio o trecho que racha"""
    m = mat('folha', 'folha') if quebra else mat('folha', 'folha'); a, b, L = .003, .038, []; yb = -.100; q = .0012; topo = H + a
    if quebra:
        C = [(W + b, BY), (W + a + q, BY), (W + a, BY - q), (W + a, -.002), (W - .010 + q, -.002), (W - .010, -.002 - q), (W - .010, yb + q), (W - .010 + q, yb), (W + b, yb)]; lip = [(W + b, -.002)] + C[4:]
    else: C = [(W + .045, BY), (W + a + q, BY), (W + a, BY - q), (W + a, -.002), (W - .016 + q, -.002), (W - .016, -.002 - q), (W - .016, yb + q), (W - .016 + q, yb), (W + .045, yb)]
    esp = lambda C: [(W - x, y) for x, y in C][::-1]
    def poe_uv(o, deitado=False):
        V = verts(o); F = tris(o); N = normais(V, F); s = np.where((np.abs(N[:, 0 if not deitado else 2]) > .6)[:, None], .18 - V[F][..., 1], .33 + (V[F][..., 0 if not deitado else 2] % .35 if deitado else np.where(V[F][..., 0].mean(1)[:, None] > .4, V[F][..., 0] - .75, V[F][..., 0] + .2))); z = V[F][..., 2] if not deitado else V[F][..., 0] + .6
        uv = np.stack([s / P.DOM[1], z / H], -1); nm = o.name; mi = np.zeros(len(F), 'i4'); M = [m]
        n = obj(nm, V, F, M, mi, uv.reshape(-1, 2)); bpy.data.objects.remove(o); n.name = nm; quinas(n, 30); return n
    zz = [(0, JZ[0]), (JZ[1], topo)] if meio else [(0, topo)]
    for z0, z1 in zz: L.append(poe_uv(prisma('b', C, z0, z1, m)))
    if not meio: L[-1] = cava(L[-1], [((W + .002, T / 2 - .0105, zL - .070), (W + .021, T / 2 + .0105, zL + .070)), ((W + .002, T / 2 - .0128, zL - .0865), (W + .0052, T / 2 + .0128, zL + .0865))])
    if meio: L.append(poe_uv(prisma('b', lip, JZ[0], JZ[1], m)))
    L.append(poe_uv(prisma('b', esp(C), 0, topo, m))); e = .010 if quebra else .016; f = .038 if quebra else .045
    V_ = prisma('v', [(W + f, BY), (W + f, yb), (-f, yb), (-f, BY)], 0, 1, m); bpy.data.objects.remove(V_)
    pv = [(BY, topo + f - a), (BY, topo + q), (BY - q, topo), (-.002, topo), (-.002, topo - a - e + q), (-.002 - q, topo - a - e), (yb + q, topo - a - e), (yb, topo - a - e + q), (yb, topo + f - a)]; k = len(pv); x0, x1 = -f, W + f
    # a verga assenta sobre os montantes: parte baixa entre eles, parte alta de fora a fora
    V = [(x, y, z) for x in (x0, x1) for y, z in pv]; V = [((-a if x < 0 else W + a) if (z < topo - 1e-6 and y > -.0025) else ((e if x < 0 else W - e) if z < topo - 1e-6 else x), y, z) for x, y, z in V]; F = []
    for i in range(k): j = (i + 1) % k; F += [(i, j + k, j), (i, i + k, j + k)]
    L.append(poe_uv(obj('v', V, F, [m]), True))
    G_ = .058 if quebra else .070; ge = .011
    for y0, y1, lado in ((yb - ge - .0003, yb - .0003, 'f'), (BY + .0004, BY + .0004 + ge, 't')):
        gi = -.002 if lado == 'f' else .009; xs_ = W + gi if lado == 't' else W - e + .006
        for x_a, x_b, z0, z1, n in ((xs_, xs_ + G_, 0, topo + G_ + .004, 'ge'), (-(xs_ - W) - G_, -(xs_ - W), 0, topo + G_ + .004, 'gd'), (-(xs_ - W), xs_, topo + (xs_ - W) - a, topo + G_ + .004, 'gc')):
            if quebra or lado == 'f' or True:
                if n == 'ge' and lado == 't' and meio: continue
                o = caixa(n, (x_a, y0, z0), (x_b, y1, z1), m, .0022, 1); L.append(poe_uv(o, n == 'gc'))
    o = junta(fase + '_batente', L); return o
def guarnicao_quebrada(fase):
    """a guarnicao de dentro, do lado da fechadura, estoura junto: fica em cima, embaixo e um pedaco solto"""
    x0, x1 = W + .009, W + .067; m = mat('folha', 'folha'); gg = Grade((x0 - .0027, BY - .0027, .60), (x1 + .0027, BY + .0137, 1.45), (.0010, .0010, .0021)); x, y, z = gg.x, gg.y, gg.z; q = E_(x0 - x, x - x1, BY + .0004 - y, y - BY - .0114); ag = gg.r(.0018, .002, .5, 3); ag2 = gg.r(.006, .006, .5, 4); inc = (x - x0) / .058
    e1 = (z - (1.215 + .05 * inc + .028 * (.7 * ag + .7 * ag2))) * .06; e2 = (z - (.835 - .06 * inc + .028 * (.7 * ag2 - .7 * ag))) * .06; R = []
    for n, f in (('cima', E_(q, -e1 + .0004)), ('meio', E_(q, e1 + .0004, -e2 + .0004)), ('baixo', E_(q, e2 + .0004))):
        o = obj(n, *gg.malha(f)); limpa(o); dizima(o, 1500 if n == 'meio' else 900); V = verts(o); F = tris(o); N = normais(V, F); C_ = V[F]; fora = np.abs(campo_em(gg, q, C_.reshape(-1, 3)).reshape(-1, 3)).max(1) < .0006
        uv = uv_cru(C_, N, (.3, .2)); s = np.where((np.abs(N[:, 0]) > .6)[:, None], .18 - C_[..., 1], .33 + C_[..., 0] - .75); uv[fora] = np.stack([s / P.DOM[1], C_[..., 2] / H], -1)[fora]; k = obj(f'{fase}_guarnicao_{n}', V, F, [m, mat('miolo', 'miolo')], (~fora).astype('i4'), uv.reshape(-1, 2)); bpy.data.objects.remove(o); quinas(k, 45); R.append(k)
    c, b, a = R[0], R[2], None; ex = [caixa('x', (x0, BY + .0004, 1.45), (x1, BY + .0114, H + .003 + .062), m, .0022), caixa('x', (x0, BY + .0004, 0), (x1, BY + .0114, .60), m, .0022)]
    for o in ex:
        V = verts(o); F = tris(o); N = normais(V, F); C_ = V[F]; s = np.where((np.abs(N[:, 0]) > .6)[:, None], .18 - C_[..., 1], .33 + C_[..., 0] - .75); n = obj('x', V, F, [m, mat('miolo', 'miolo')], np.zeros(len(F), 'i4'), np.stack([s / P.DOM[1], C_[..., 2] / H], -1).reshape(-1, 2)); quinas(n, 30); R[0 if o is ex[0] else 2] = junta(R[0 if o is ex[0] else 2].name, [R[0 if o is ex[0] else 2], n])
    for o in ex: bpy.data.objects.remove(o)
    return dict(cima=R[0], meio=R[1], baixo=R[2])
# ---------- caixinha de contas
def tmesh(o): bpy.context.view_layer.update(); M = np.array(o.matrix_world); return trimesh.Trimesh(verts(o) @ M[:3, :3].T + M[:3, 3], tris(o), process=False)
def no_chao(ob, feitos, r, area):
    """deita a peca na face em que ela para sozinha e procura um lugar livre"""
    h = trimesh.Trimesh(verts(ob), tris(ob), process=False).convex_hull; f = h.facets_normal; c = h.center_mass; best = []
    for n, o_ in zip(h.face_normals, h.triangles_center): best.append(((o_ - c) @ n, tuple(n)))
    n = np.array(min(best)[1]); R0 = Vector(n.tolist()).rotation_difference(Vector((0, 0, -1))).to_matrix(); M = trimesh.collision.CollisionManager(); [M.add_object(str(i), t) for i, t in enumerate(feitos)]
    for k in range(400):
        R = Matrix.Rotation(r.uniform(0, 6.283), 3, 'Z') @ R0; ob.rotation_mode = 'QUATERNION'; ob.rotation_quaternion = R.to_quaternion(); x, y = r.uniform(area[0], area[1]), r.uniform(area[2], area[3]); Q = verts(ob) @ np.array(R).T; ob.location = (x, y, -Q[:, 2].min() + .0003); t = tmesh(ob); tt = t.convex_hull; tt.apply_translation([0, 0, .0004])
        if not M.in_collision_single(tt): feitos.append(tt); return
    print('sem lugar no chao', ob.name)
def massa(o, dens=None): v, c = volume(o); return v * (dens or DENS), c
def monta(fase):
    E = bpy.data.objects.new(f'{QUEM}_{fase}', None); CO.objects.link(E); OB = {}; soltas = []; cat = {}
    junto = lambda n, L: junta(f'{fase}_{n}', L); afunda = None
    if QUEM == 'blindada' and fase != 'inteira':
        afunda = lambda x, z: amassa(x, z, fase)
    rach = fase in ('lascada', 'aberta'); V, F, L = folha_base(fase, rach, afunda); o = obj('fb', V, F); M = [mat(*x) for x in nomes_mat(fase)[:3 if rach else 2 if fase != 'inteira' else 1]]; mi, uv = veste_folha(o, L, fase, rach); b = obj('base', V, F, M, mi, uv.reshape(-1, 2)); bpy.data.objects.remove(o); quinas(b, 28)
    if not rach: b = cava(b, [((W - .080, T / 2 - .0085, zL - .0835), (W + .01, T / 2 + .0085, zL + .0835)), ((W - .0036, T / 2 - .0122, zL - .1185), (W + .01, T / 2 + .0122, zL + .1185)), ((XF, 0, ZC + MZ), None, .0105), ((XF, 0, ZC), None, .0145), ((XF - .0066, -.01, ZC - .0270), (XF + .0066, T + .01, ZC))])
    if QUEM == 'blindada' and fase != 'inteira': dizima(b, 26000); quinas(b, 30)
    partes = [b]
    if rach:
        CP, S_P = CAMPOS[fase]
        for n, f in CP.items():
            o = peca(n, g, f, S_P.get(n, S0), ALVO.get(n, 1400 if n.startswith('presa') else 950), 'folha', fase); cat[n] = o; V = verts(o)
            if n == 'folha': partes += [o]; continue
            if fase == 'aberta' and n in ABERTA:
                poe(o, DOBRAS[n](V))
            if n.startswith('presa'): OB[n] = o
            else: soltas.append((n, o))
    fo = junto('folha', partes); OB['folha'] = fo
    # ferragem
    y3 = T / 2; olho = olho_magico('olho') if QUEM != 'popular' else None; ef, et, cx, ct = espelho('ef'), espelho('et', True), caixa_trinco('cx'), contratesta('ct'); df, db = dobradica('df', 'folha'), dobradica('db', 'batente'); pos = lambda o, p, r=(0, 0, 0): (setattr(o, 'location', Vector(p)), setattr(o, 'rotation_euler', Euler([math.radians(v) for v in r], 'XYZ')))
    pos(ef, (XF, -.0002, ZC)); pos(et, (XF, T + .0002, ZC)); pos(cx, (XF, y3, zL)); pos(ct, (W + .003 + .0019, y3, zL))
    if rach: cx.matrix_world = P_CX[fase]
    if fase == 'lascada':
        pos(ef, (XF, .0030, ZC), (-1.2, 2.0, 3.0)); pos(et, (XF, T + .0110, ZC), (1.0, -2.0, 2.5)); pos(ct, (W + .003 + .0021, y3 + .0104, zL)); LV = [fo] + [OB[n] for n in OB if n.startswith('presa')] + [o for _, o in soltas]; livra(ef, LV, (0, -1, 0)); livra(et, LV, (0, 1, 0))
    if fase == 'aberta': POSE_ABERTA(pos, ef, et, cx, ct); LV = [fo, cx] + [OB[n] for n in OB if n.startswith('presa')]; livra(ef, LV, (0, -1, 0)); livra(et, LV, (0, 1, 0))
    for n, o in dict(fechadura_fora=ef, fechadura_dentro=et, caixa_trinco=cx, contratesta=ct, dobradicas_folha=df, dobradicas_batente=db, olho_magico=olho).items():
        if o: OB[n] = o
    # batente
    ba = quadro(fase, rach)
    if rach:
        L = [ba]
        for n, f in CAMPOS[fase + '_b'][0].items():
            o = peca(n, gb, f, CAMPOS[fase + '_b'][1].get(n, Sb0), 3300 if n == 'batente' else 1000 if n == 'presa_batente' else 520, 'batente', fase); V = verts(o)
            if n == 'batente': L += [o]; continue
            if fase == 'aberta' and n == 'presa_batente': poe(o, DOBRAS[n](V))
            if n.startswith('presa'): OB[n] = o
            else: soltas.append((n, o))
        ba = junto('batente', L); G3 = guarnicao_quebrada(fase); OB['guarnicao_cima'], OB['guarnicao_baixo'] = G3['cima'], G3['baixo']; soltas.append(('guarnicao_meio', G3['meio']))
        if fase == 'lascada':   # a guarnicao descola 5 a 6 mm, no pedaco que o batente empurra
            for o in G3.values(): V = verts(o); V[:, 1] += .0112 * np.where(V[:, 2] < zL, sobe(.45, .86, V[:, 2]), sobe(1.75, 1.18, V[:, 2])); poe(o, V)
    OB['batente'] = ba
    if rach:   # ultima conferencia entre as madeiras e so depois os fiapos
        MD = [(n, OB[n]) for n in OB if n == 'folha' or n.startswith(('presa', 'batente', 'guarnicao'))] + (soltas if fase == 'lascada' else []); dl = lambda n: n in ('folha', 'presa_frente', 'presa_borda', 'presa_tras', 'fechadura_fora', 'fechadura_dentro', 'caixa_trinco', 'dobradicas_folha', 'olho_magico')
        if fase == 'lascada': acerta(MD, [ef, et, cx, ct, df, db])
        else: acerta([q for q in MD if dl(q[0])], [ef, et, cx, df]); acerta([q for q in MD if not dl(q[0])], [ct, db])   # aberta: folha e batente ja estao longe um do outro
        for n, q, pe_, cp in (('folha', 70, 22, (.012, .060)), ('presa_frente', 14, 0, (.012, .05)), ('presa_borda', 14, 0, (.012, .06)), ('presa_tras', 12, 0, (.012, .06)), ('batente', 26, 0, (.010, .040)), ('presa_batente', 10, 0, (.010, .040))):
            if n not in OB: continue
            if fase == 'lascada': q, pe_ = q // 3, pe_ * 3 // 4
            M_ = trimesh.collision.CollisionManager(); [M_.add_object(str(i), tmesh(o)) for i, o in enumerate([o for k_, o in list(OB.items()) + (soltas if fase == 'lascada' else []) if k_ != n and (fase == 'lascada' or dl(k_) == dl(n))])]; ff = farpas(OB[n], q, 5 + len(n), cp, em_pe=pe_, evita=M_)
            if ff: OB[n] = junta(OB[n].name, [OB[n], ff])
    # pivos e parentes. tudo que e da folha gira na dobradica
    giro = bpy.data.objects.new(f'{fase}_giro', None); CO.objects.link(giro); giro.location = Vector(EIXO); giro.parent = E; dafolha = {'folha', 'presa_frente', 'presa_borda', 'presa_tras', 'fechadura_fora', 'fechadura_dentro', 'caixa_trinco', 'dobradicas_folha', 'olho_magico'}; r = np.random.default_rng(11); sol = {}
    if fase == 'aberta':
        for i in range(16):   # lascas pequenas, avulsas
            n = 7; L_ = r.uniform(.035, .13); w, t = r.uniform(.003, .010), r.uniform(.0012, .0040); VV = []
            for k in range(n): u = k / (n - 1); e = max(.02, min(1, 5 * u, 2.2 * (1 - u) ** .8)) * r.uniform(.75, 1.15); cx_ = r.normal(0, .12) * w; VV += [(cx_ + e * w / 2 * a_, e * t / 2 * b_ + .12 * L_ * u * u * .25, u * L_) for a_, b_ in ((-1, -1), (1, -.6), (.8, 1), (-.9, .7))]
            VV = np.array(VV); FF = [q for k in range(n - 1) for j in range(4) for q in ((k * 4 + j, k * 4 + (j + 1) % 4, (k + 1) * 4 + (j + 1) % 4), (k * 4 + j, (k + 1) * 4 + (j + 1) % 4, (k + 1) * 4 + j))] + [(0, 2, 1), (0, 3, 2), (n * 4 - 4, n * 4 - 3, n * 4 - 2), (n * 4 - 4, n * 4 - 2, n * 4 - 1)]; FF = np.array(FF); Nn = normais(VV, FF); pin = np.zeros(len(FF), 'i4')
            uv = uv_cru(VV[FF], Nn, (r.random(), r.random())); 
            if i % 3 == 0: k = Nn[:, 1] < -.6; pin[k] = 1; uv[k] = np.stack([(.2 + VV[FF][k][..., 0]) / .85, (.9 + VV[FF][k][..., 2]) / H], -1)
            o = obj(f'lasca_{i + 1:02d}', VV, FF, [mat(CRUS[-1] if i % 4 == 1 and QUEM == 'apartamento' else 'miolo', CRUS[-1] if i % 4 == 1 and QUEM == 'apartamento' else 'miolo'), mat('folha', 'folha')], pin, uv.reshape(-1, 2)); quinas(o, 50); soltas.append((o.name, o))
    for n, o in list(OB.items()) + soltas:
        o.name = f'{fase}_{n}'; o.data.name = o.name
        if n in OB and n in dafolha:
            if n.startswith(('folha', 'presa', 'dobradicas')): pivo(o, EIXO)
            o.location = o.location - Vector(EIXO); o.parent = giro
        else: o.parent = E
    for n, o in soltas:
        kg, c = massa(o); de = [round(float(v), 4) for v in c]; pivo(o, c); sol[n] = dict(massa_kg=round(max(kg, .0004), 4), sai_de=de if not n.startswith('lasca_0') and not n.startswith('lasca_1') else None)
    if fase == 'aberta':
        giro.rotation_euler = (0, 0, math.radians(ABRE)); bpy.context.view_layer.update(); feitos = [tmesh(o) for n, o in OB.items() if n in ('folha', 'batente', 'guarnicao_baixo')]
        for n, o in sorted(soltas, key=lambda q: -len(q[1].data.vertices)): p = n.startswith('lasca_') and 'bat' not in n; no_chao(o, feitos, r, (.22, .98, -.05, .95) if not p else (.05, 1.05, -.45, 1.15)); q = o.rotation_quaternion; sol[n]['no_chao'] = dict(pos=[round(v, 4) for v in o.location], quat_wxyz=[round(v, 5) for v in q])
    bpy.context.view_layer.update(); INFO[fase] = dict(triangulos=sum(len(tris(o)) for o in E.children_recursive if o.type == 'MESH'), folha_graus=ABRE if fase == 'aberta' else 0, soltas=sol, pecas=sorted(o.name for o in E.children_recursive if o.type == 'MESH')); print(fase, INFO[fase]['triangulos'], round(time.time() - t0), {n: len(tris(o)) for n, o in list(OB.items()) + soltas if len(tris(o)) > 700}); return E
def entra(A, B):
    d = []
    for X, Y in ((A, B), (B, A)): nn = np.cross(Y[1] - Y[0], Y[2] - Y[0]); nn = nn / (np.linalg.norm(nn) + 1e-15); s = (X - Y[0]) @ nn; d.append(min(max(s.max(), 0), max(-s.min(), 0)))
    return min(d)
def acerta(MD, ferro, passo=.0002, voltas=30):
    """onde a simplificacao da malha deixou uma peca entrar na outra, a mais leve encolhe um fio, so ali"""
    Q = {n: o for n, o in MD}; Tm = {n: tmesh(o) for n, o in MD}; M = trimesh.collision.CollisionManager(); Fe = {'ferro%d' % i: tmesh(o) for i, o in enumerate(ferro)}; [M.add_object(n, t) for n, t in Fe.items()]; [M.add_object(n, t) for n, t in Tm.items()]; prio = lambda n: -1 if n.startswith('ferro') else 0 if n in ('folha', 'batente') else 1 + list(Q).index(n)
    for v in range(voltas):
        _, C = M.in_collision_internal(return_data=True); mexe = {}; mexe_nomes = {}
        for c in C:
            a, b = sorted(c.names, key=prio); 
            if b.startswith('ferro') or (a in ('folha', 'batente') and b in ('folha', 'batente') and False): continue
            ta, tb = Tm.get(a), Tm.get(b); ta = Fe[a] if ta is None else ta
            if entra(ta.triangles[c.index(a)], tb.triangles[c.index(b)]) < .00008: continue
            mexe_nomes[(a, b)] = mexe_nomes.get((a, b), 0) + 1; mexe.setdefault(b, {})[c.index(b)] = (a, c.index(a))
        nx = sum(map(len, mexe.values())); 
        if v == 0 or nx < melhor[0]: melhor = (nx, dict(Tm))
        if not mexe: break
        for n, I in mexe.items():
            t = Tm[n]; V = t.vertices.copy()
            if v < 11: I = np.unique(t.faces[sorted(I)]); V[I] -= t.vertex_normals[I] * passo
            else:   # ponta fina demais para encolher: sai pelo lado de fora da outra
                for fb, (a, fa) in I.items():
                    if a.startswith('ferro'): continue
                    q = t.faces[fb]; na = Tm[a].face_normals[fa]; h = (V[q] - Tm[a].triangles[fa][0]) @ na; k = h < .0002; V[q[k]] += na * np.minimum(.0004, .0003 - h[k])[:, None]
            Tm[n] = trimesh.Trimesh(V, t.faces, process=False); M.remove_object(n); M.add_object(n, Tm[n])
    Tm = melhor[1]
    for n, o in Q.items(): R = np.array(o.matrix_world); poe(o, (Tm[n].vertices - R[:3, 3]) @ R[:3, :3])
    if melhor[0]: print('    resto', {k: v_ for k, v_ in mexe_nomes.items()})
    print('    acerto fino:', v, 'voltas, sobraram', melhor[0], {n: len(i) for n, i in mexe.items()})
def POSE_ABERTA(pos, ef, et, cx, ct):
    # pendurada pelo parafuso de cima: gira em volta dele, a ponta de baixo solta do pano da porta
    h = dict(popular=.1130, apartamento=.1270)[QUEM]; a, inc = math.radians(-21), math.radians(5.5); top = Vector((XF, -.0004, ZC + h)); R = Euler((-inc, a, 0), 'XYZ').to_matrix(); ef.rotation_euler = R.to_euler(); ef.location = top - R @ Vector((0, 0, h))
    R = Euler((math.radians(16), math.radians(9), math.radians(4)), 'XYZ').to_matrix(); et.rotation_euler = R.to_euler(); et.location = Vector((XF - .004, T + .0006, ZC + h)) - R @ Vector((0, 0, h))
    # a contratesta vai embora com a ripa em que esta parafusada
    q = verts(ct); q = q[q[:, 2] > .055] + [W + .0049, T / 2, zL]; d = DOBRAS['presa_batente'](q); a_, b_ = q.mean(0), d.mean(0); U, _, Vt = np.linalg.svd((q - a_).T @ (d - b_)); R = Vt.T @ np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))]) @ U.T; ct.rotation_euler = Matrix(R.tolist()).to_euler(); ct.location = Vector((R @ (np.array([W + .0049, T / 2, zL]) - a_) + b_).tolist())
def y_c(): return T / 2
# ---------- as pecas andam e nenhuma ocupa o lugar da outra
def pose(p, r=(0, 0, 0)): return Matrix.Translation(Vector(p)) @ Euler([math.radians(v) for v in r], 'XYZ').to_matrix().to_4x4()
def reparte_(g, base, L, ocup, folga=.0011):
    """em ordem: quem vem depois perde o que invadir"""
    R = {}
    for n, f in [('*', base)] + L: f = E_(f, folga - ocup); R[n] = f; ocup = OU(ocup, f)
    return R
CX_A, CX_B = (W - .077 - XF, -.0072, -.080), (W - XF - .0032, .0072, .080); TS_A, TS_B = (W - XF - .0032, -.0110, -.117), (W - XF - .0002, .0110, .117); LG_A, LG_B = (W - XF - .001, -.0060, -.065), (W - XF + .0156, .0060, .063); CT_A, CT_B = (-.0018, -.0119, -.0853), (.0002, .0119, .0853)
CAMPOS = {}; DOBRAS = {}
if quebra:
    P_CX = dict(lascada=pose((XF + .0002, T / 2 + .0098, zL), (0, 0, .6)), aberta=pose((XF + .004, T / 2 + .002, zL - .004), (2, 3.5, 3))); 
    for fase in ('lascada', 'aberta'):
        cxs = OU(bloco(g, CX_A, CX_B, P_CX[fase]), bloco(g, TS_A, TS_B, P_CX[fase])); SP = {}; L = []
        for n, f in pe.items():
            if n == 'folha': continue
            if fase == 'lascada': a, z0, z1, dx = AFUNDA[n]; ida = lambda Q, a=a, z0=z0, z1=z1, dx=dx: Q + np.stack([dx * ponte(Q[:, 2], z0, z1), a * ponte(Q[:, 2], z0, z1) * RAMPA(Q), 0 * Q[:, 0]], -1); L.append((n, leva(g, f, ida))); SP[n] = leva(g, S0, ida)
            elif n in ABERTA: V = g.malha(f)[0]; DOBRAS[n] = ABERTA[n](V); f = pe[n] = E_(f, .0018 - bloco(g, CX_A, CX_B, P_CX[fase], DOBRAS[n]), .0018 - bloco(g, TS_A, TS_B, P_CX[fase], DOBRAS[n]), .0018 - bloco(g, LG_A, LG_B, P_CX[fase], DOBRAS[n])) if fase == 'aberta' else f; L.append((n, leva(g, f, DOBRAS[n])))
        if fase == 'lascada': R = reparte_(g, pe['folha'], L, cxs); R['folha'] = R.pop('*'); CAMPOS[fase] = (R, SP)
        else:
            oc = cxs
            for n, f in L: oc = OU(oc, f)
            CAMPOS[fase] = ({**pe, 'folha': E_(pe['folha'], .0010 - oc)}, {})
        P_CT = pose((W + .003 + .0019 + (.0002 if fase == 'lascada' else 0), T / 2 + (.0104 if fase == 'lascada' else 0), zL), (0, 0, 0)); SP = {}; L = []; lg = bloco(gb, LG_A, LG_B, P_CX[fase])
        if fase == 'lascada':
            for n, f in pb.items():
                if n != 'batente': a, z0, z1 = BAT_AF[n]; ida = lambda Q, a=a, z0=z0, z1=z1: Q + np.stack([0 * Q[:, 0], a * ponte(Q[:, 2], z0, z1), 0 * Q[:, 0]], -1); L.append((n, leva(gb, f, ida))); SP[n] = leva(gb, Sb0, ida)
            R = reparte_(gb, pb['batente'], L, OU(lg, bloco(gb, CT_A, CT_B, P_CT))); R['batente'] = R.pop('*'); CAMPOS[fase + '_b'] = (R, SP)
        else: V = gb.malha(pb['presa_batente'])[0]; DOBRAS['presa_batente'] = dobra(V, V[:, 2].max(), -.030, .050, 1.7, 12); CAMPOS[fase + '_b'] = ({**pb, 'batente': E_(pb['batente'], .0010 - leva(gb, pb['presa_batente'], DOBRAS['presa_batente']))}, {})
    print('pecas no lugar', round(time.time() - t0))
def livra(o, contra, dir_, passo=.0004, ate=.03):
    """afasta a ferragem na direcao dada ate nao tocar em nada"""
    M = trimesh.collision.CollisionManager(); [M.add_object(str(i), tmesh(c)) for i, c in enumerate(contra)]; k = 0; d = Vector(dir_)
    while M.in_collision_single(tmesh(o)) and k * passo < ate: o.location = o.location + d * passo; k += 1
    if k: print('   ', o.name, 'afastou', round(k * passo * 1000, 1), 'mm')
for i, f in enumerate(FASES): monta(f)
if '--blend' in sys.argv or True: bpy.ops.wm.save_as_mainfile(filepath=f'{SAI}/{QUEM}.blend')
json.dump(INFO, open(f'{SAI}/porta-{QUEM}.json', 'w'), indent=1)
bpy.ops.export_scene.gltf(filepath=f'{SAI}/porta-{QUEM}.glb', export_format='GLB', export_yup=True, export_animations=False, export_image_format='AUTO', export_jpeg_quality=90, export_apply=False); print('MB', round(os.path.getsize(f'{SAI}/porta-{QUEM}.glb') / 1e6, 1), round(time.time() - t0))
