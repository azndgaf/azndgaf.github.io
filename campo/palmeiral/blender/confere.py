# Nada atravessa nada e a casa se usa. Testa TODOS os pares (fixo, porta, móvel solto, miudeza, parede), nas duas versões. python3 confere.py
# Regra: se dois corpos se cruzam, tem de existir um empurrão de até 3 mm (6 mm se for pano) que os separe; senão é travessia. Corpo inteiro dentro de outro também reprova.
import sys, json, math, itertools, collections; import bpy, numpy as np; from mathutils import Matrix, Vector; from mathutils.bvhtree import BVHTree
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'); P_ = '/tmp/p/'; bpy.ops.wm.open_mainfile(filepath=P_ + 'casa.blend'); L = json.load(open(P_ + 'lugares.json'))
W, D, H = 3.40, 4.75, 2.58; PF, JF, JB, PQ, QX = (.30, 1.10, 2.10), (2.10, 3.10, 1.02, 2.06), (1.15, 2.25, 1.42, 2.04), (2.84, 3.70, 2.10), (3.52, 6.05, 2.0, 4.75)
def geo(o): me = o.data; v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); me.calc_loop_triangles(); t = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', t); return v.reshape(-1, 3).astype(float), t.reshape(-1, 3)
class C:
    def __init__(s, nome, v, t, M, tipo, mole=False): s.nome, s.t, s.tipo, s.mole = nome, t, tipo, mole; s.v0 = v; s.poe(M)
    def poe(s, M): M = np.array(M); s.v = s.v0 @ M[:3, :3].T + M[:3, 3]; s.a, s.b = s.v.min(0), s.v.max(0); s._ar = None; return s
    def arv(s, d=None):
        if d is not None: return BVHTree.FromPolygons((s.v + d).tolist(), s.t.tolist())
        if s._ar is None: s._ar = BVHTree.FromPolygons(s.v.tolist(), s.t.tolist())
        return s._ar
def caixa(nome, x0, x1, y0, y1, z0, z1): v = np.array(list(itertools.product((x0, x1), (y0, y1), (z0, z1)))); return C(nome, v, np.array([(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1), (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)]), np.eye(4), 'obra')
e = .0035      # o reboco ondula isso
OB = [caixa('chão', -.2, 6.2, -.2, 4.95, -.2, -.0014), caixa('teto', -.2, 6.2, -.2, 4.95, H + e, 2.8), caixa('parede esquerda', -.2, -e, -.2, 4.95, 0, H)]
def par_furo(n, eixo, a0, a1, p0, p1, fs):
    o = []; x = a0
    for f0, f1, z0, z1 in fs + [(a1, a1, 0, 0)]:
        q = [(x, f0, 0, H)] + ([(f0, f1, 0, z0), (f0, f1, z1, H)] if f1 > f0 else []); o += [caixa(n, *((a, b, p0, p1) if eixo == 'x' else (p0, p1, a, b)), c, d) for a, b, c, d in q if b > a and d > c]; x = f1
    return o
OB += par_furo('parede da pia', 'x', 0, 3.4, D + e, 4.9, [JB]) + par_furo('parede da rua', 'x', 0, 3.4, -.15, -e, [(PF[0], PF[1], 0, PF[2]), JF]) + par_furo('parede do quarto', 'y', 0, D, W + e, QX[0] - e, [(PQ[0], PQ[1], 0, PQ[2])]) + [caixa('quarto', QX[1] + e, 6.2, 2, D, 0, H), caixa('quarto', QX[0], QX[1], D + e, 4.95, 0, H), caixa('quarto', QX[0], QX[1], 1.8, QX[2] - e, 0, H)]
G = {o.name: geo(o) for o in bpy.data.objects if o.type == 'MESH'}
def giro(n, g): q = L['mexe'][n]; return np.array(q['M']) @ np.array(Matrix.Rotation(math.radians(g), 4, q['eixo']))
FORA = ('parede', 'quarto_parede', 'chao', 'quarto_chao', 'fora_muro', 'fora_rua')
def cena(v):
    o = list(OB) + [C(k, *G['F_' + k], np.eye(4), 'fixo') for k in L['fixo'] if k not in FORA] + [C(k, *G['X_' + k], giro(k, q['aberta']), 'mexe') for k, q in L['mexe'].items()]
    for k, q in L['soltos'].items(): o += [C(k + (f'#{i}' if len(q['un']) > 1 else ''), *G['S_' + k], m, 'solto', q['mole']) for i, (vs, m) in enumerate(q['un']) if v in vs]
    return o
# obra que entra em obra de propósito: chumbado, encaixado, parafusado ou enfiado. Móvel e coisa solta nunca entram aqui.
ENC = {frozenset(p) for p in [(a, b) for a in ('batentes', 'basculante', 'janela_frente', 'eletrica', 'varao', 'torneira', 'calha', 'rodape', 'azulejo', 'cabide', 'prateleira') for b in ('chão', 'teto', 'parede esquerda', 'parede da pia', 'parede da rua', 'parede do quarto', 'quarto')] + [('basculante', 'vidro_basculante'), ('janela_frente', 'vidro_frente'), ('luminaria', 'eletrica'), ('luminaria', 'aceso_bulbo'), ('calha', 'aceso_tubo'), ('tv', 'aceso_tv'), ('torneira', 'azulejo'), ('batentes', 'rodape'), ('cortina', 'varao'), ('helice', 'ventilador'), ('pia', 'cortininha_pia'), ('eletrica', 'carregador_emendado'), ('eletrica', 'aceso_lampada_nova'), ('eletrica', 'rodape'), ('eletrica', 'azulejo'), ('abajur', 'aceso_abajur'), ('basculante', 'azulejo'), ('botijao', 'fogao')]}
nu = lambda n: n.split('#')[0]
DIRS = [np.array(d) / np.linalg.norm(d) for d in itertools.product((-1, 0, 1), repeat=3) if any(d)]
def cruza(a, b, folga=None):      # None: livre; senão, o empurrão em mm que falta (99: não separa com 12 mm)
    if (a.a > b.b).any() or (b.a > a.b).any(): return None
    if not a.arv().overlap(b.arv()):
        for p, q in ((a, b), (b, a)):      # um inteiro dentro do outro
            c = p.v[0]; n = 0
            if (c < q.a).any() or (c > q.b).any(): continue
            for d in (Vector((1, .013, .007)), Vector((-.011, -1, .005)), Vector((.017, .009, 1))):
                d = d.normalized(); o = Vector(c); k = 0
                while k < 40:
                    h = q.arv().ray_cast(o, d, 9.)
                    if h[0] is None: break
                    k += 1; o = h[0] + d * 1e-5
                n += k % 2
            if n == 3: return 99
        return None
    pq, gr = (a, b) if len(a.t) < len(b.t) else (b, a); T_ = gr.arv()
    for mm in (1, 3, 6, 12):
        if any(not pq.arv(d * mm / 1000).overlap(T_) for d in DIRS): return mm
    return 99
def onde(a, b):
    q = a.arv().overlap(b.arv())
    if not q: return '  (inteiro dentro)'
    p = a.v[a.t[[i for i, _ in q]]].mean(1); return '  em ' + ' '.join(f'{v:.3f}' for v in p.mean(0)) + '  caixa ' + ' '.join(f'{v:.3f}' for v in np.ptp(p, 0)) + f'  ({len(q)}) detalhe ' + ' | '.join(' '.join(f'{v:.2f}' for v in z) for z in p[:: max(1, len(p) // 6)][:6])
def pares(o, so=None):
    R = []; n = 0
    for a, b in (itertools.combinations(o, 2) if so is None else ((so, x) for x in o if x is not so)):
        if (a.tipo == b.tipo == 'obra') or frozenset((nu(a.nome), nu(b.nome))) in ENC: continue
        n += 1; m = cruza(a, b)
        if m and m > (6 if a.mole or b.mole or {nu(a.nome), nu(b.nome)} & {'assentos', 'encostos'} else 3): R.append((m, a.nome, b.nome + onde(a, b)))
    return n, sorted(R, reverse=True)
def flutua(o):      # toda coisa solta que não pende tem de ter apoio, e o peso tem de cair dentro dele
    from scipy.spatial import ConvexHull, Delaunay; R = []
    for x in o:
        if x.tipo != 'solto' or L['soltos'][nu(x.nome)]['pend']: continue
        tr = x.v[x.t]; pt = tr.mean(1); ar = np.linalg.norm(np.cross(tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]), axis=1); ba = np.r_[x.v, pt]; z0 = ba[:, 2].min(); viz = [y for y in o if y is not x and not (y.a[:2] > x.b[:2]).any() and not (x.a[:2] > y.b[:2]).any()]; rg = np.random.default_rng(1); ba = ba if x.mole or x.b[2] - z0 < .06 else ba[ba[:, 2] < z0 + .003]; ba = ba[rg.permutation(len(ba))[:400 if x.mole else 2500]]
        ap = np.array([p[:2] for p in ba if any(y.arv().ray_cast(Vector(p + [0, 0, .003]), Vector((0, 0, -1)), .033 if x.mole else .006)[0] is not None for y in viz)])
        if x.mole: len(ap) < .12 * len(ba) and R.append((x.nome, f'{len(ap)} de {len(ba)} pontos apoiados')); continue
        if len(ap) < 3 or np.ptp(ap, 0).min() < 1e-4: R.append((x.nome, f'{len(ap)} de {len(ba)} pontos apoiados, folga acima de 3 mm')); continue
        if nu(x.nome).startswith('planta'): ar = ar * (pt[:, 2] < z0 + .11)      # quem pesa é o vaso
        c = (pt * ar[:, None]).sum(0)[:2] / ar.sum()
        if Delaunay(ap).find_simplex(c) < 0: R.append((x.nome, 'o peso cai fora do apoio'))
    return R
def uso(o, v):
    R = []; pe = {nu(x.nome): x for x in o}; ok = lambda t, c, d='': (R.append((t, bool(c), d)))
    raso = lambda x: x.b[2] < .035      # tapete, chinelo e fio no chão: pisa-se
    def livre(t, x0, x1, y0, y1, fora=(), z0=.04, z1=1.75): q = caixa('uso', x0, x1, y0, y1, z0, z1); s = [x.nome for x in o if x.tipo != 'obra' and nu(x.nome) not in fora and not raso(x) and cruza(q, x) is not None]; ok(t, not s, ', '.join(s))
    for t, n, prop in (('60 cm na frente do fogão', 'fogao', ('fogao', 'forno', 'pano_de_prato')), ('60 cm na frente da pia', 'pia', ('pia', 'cortininha_pia')), ('60 cm na frente da geladeira', 'geladeira_porta_baixo', ('geladeira_porta_baixo', 'geladeira_porta_cima', 'conta_de_luz', 'lista', 'desenho', 'ima_fruta'))): b = pe[n]; livre(t, b.a[0] + .005, b.b[0] - .005, b.a[1] - .60, b.a[1] - .001, prop)
    LEVA = {'forno': ('pano_de_prato', 'forno'), 'geladeira_porta_cima': ('geladeira_porta_cima', 'desenho', 'ima_fruta'), 'geladeira_porta_baixo': ('geladeira_porta_baixo', 'conta_de_luz', 'lista', 'ima_fruta'), 'porta_rua': ('porta_rua', 'cobrinha_da_porta', 'batentes'), 'porta_quarto': ('porta_quarto', 'batentes')}
    for k, q in L['mexe'].items():
        if q['tipo'] == 'ventilador': continue
        x = C(k, *G['X_' + k], giro(k, 0), 'mexe'); bate = set()
        for g in np.linspace(0, q['abre'], 24)[1:]: x.poe(giro(k, g)); bate |= {f'{y.nome} a {g:.0f} graus' for y in o if nu(y.nome) not in LEVA[k] and (cruza(x, y) or 0) > 3}
        ok(f'{k} abre os {abs(q["abre"])} graus', not bate, ', '.join(sorted(bate)[:4]))
    for x in [x for x in o if nu(x.nome).startswith('cadeira')]:      # puxa 35 cm para trás com quem senta, e cabe gente entre a mesa e o que vier atrás
        q = L['soltos'][nu(x.nome)]; m = next(np.array(m) for (vs, m) in q['un'] if v in vs); tr = m[:3, 1] / np.linalg.norm(m[:3, 1]); bate = set(); fora = ('jaqueta_dela',) if x.nome.startswith('cadeira_2') else (); y = C('c', *G['S_' + nu(x.nome)], m, 'solto'); mesa = pe['mesa']
        fr = (m[:3, 3] + tr * .26 - (mesa.b if tr[0] > .5 else mesa.a)) @ np.round(tr); p0 = 0.
        for s in np.arange(0, .62, .02):
            M2 = m.copy(); M2[:3, 3] += tr * s; y.poe(M2); b = {z.nome for z in o if z is not x and z.nome not in fora and not raso(z) and (cruza(y, z) or 0) > 3}
            if b: bate = b; break
            p0 = s
        ok(f'{x.nome}: puxa e senta (pede 55 cm da mesa às costas)', fr + p0 >= .55, f'chega a {100 * (fr + p0):.0f} cm' + (f', depois bate em {", ".join(sorted(bate))}' if bate else ''))
    r = .01; nx, ny = int(4.3 / r), int(4.75 / r); g = np.ones((ny, nx), bool)      # planta de 1 cm: tudo entre 4 cm e 1,80 m vira sombra no chão
    import cv2; from scipy.ndimage import distance_transform_edt, label; im = np.zeros((ny, nx), np.uint8)
    for x in o:
        if x.nome in ('chão', 'teto') or raso(x): continue
        t = x.v[x.t]; s = (t[:, :, 2].min(1) < 1.8) & (t[:, :, 2].max(1) > .04); [cv2.fillConvexPoly(im, np.round(q[:, :2] / r).astype(np.int32), 1) for q in t[s]]
        if x.tipo == 'obra' and x.a[2] < 1.8 and x.b[2] > .04: cv2.rectangle(im, tuple(int(round(z / r)) for z in x.a[:2]), tuple(int(round(z / r)) for z in x.b[:2]), 1, -1)
    dt = distance_transform_edt(im == 0) * r; larg = 0
    for w in np.arange(.30, 1.6, .01):
        lb, _ = label(dt >= w / 2); a = set(np.unique(lb[int(.45 / r):int(.80 / r), int(.45 / r):int(1.1 / r)])) - {0}; b = set(np.unique(lb[int(3.0 / r):int(3.6 / r), int(3.62 / r):int(3.95 / r)])) - {0}
        if a & b: larg = w
        else: break
    cv2.imwrite(P_ + f'planta_{v}.png', 255 - im[::-1] * 200); ok('passagem da porta da rua ao quarto (pede 70 cm)', larg >= .70, f'{larg * 100:.0f} cm no ponto mais estreito'); return R
TOT = 0; REL = {}
for v, nome in (('a', 'antes'), ('d', 'depois')):
    o = cena(v); n, R = pares(o); U = uso(o, v); FL = flutua(o); TOT += len(FL) + len(R) + sum(not u[1] for u in U); REL[nome] = {'corpos': len(o), 'pares': n, 'travessias': len(R), 'flutuando': len(FL), 'uso': {t: {'passa': c, 'nota': d} for t, c, d in U}}; print(f'\n== {nome}: {len(o)} corpos, {n} pares, {len(R)} travessias, {len(FL)} flutuando'); [print('  FLUTUA', *f) for f in FL]; [print(f'  {">12" if m == 99 else m} mm  {a} x {b}') for m, a, b in R]; [print('  ok  ' if c else '  NÃO ', t, '|', d) for t, c, d in U]
json.dump(REL, open(P_ + 'confere.json', 'w'), ensure_ascii=False, indent=1); print('\nTOTAL DE ERROS:', TOT); sys.exit(TOT > 0)
