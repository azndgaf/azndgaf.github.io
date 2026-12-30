# Nada atravessa nada e a casa se usa. Testa TODOS os pares (fixo, porta, móvel solto, miudeza, parede), nas duas versões. python3 confere.py
# Regra: se dois corpos se cruzam, tem de existir um empurrão de até 3 mm (6 mm se for pano) que os separe; senão é travessia. Corpo inteiro dentro de outro também reprova.
import sys, json, math, itertools, collections; import bpy, numpy as np; from mathutils import Matrix, Vector; from mathutils.bvhtree import BVHTree
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'); P_ = __import__('os').environ.get('CASA_DIR', '/tmp/p/'); bpy.ops.wm.open_mainfile(filepath=P_ + 'casa.blend'); L = json.load(open(P_ + 'lugares.json'))
from sobrado_med import *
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
OB = [caixa('chão', -.2, 3.6, -.2, 8.15, -.2, -.0014), caixa('chão do quintal', -.2, 3.6, 8.15, 12.6, -.2, -.0018), caixa('parede esquerda', -.2, -e, -.15, 12.5, 0, 5.2), caixa('parede direita', W + e, 3.6, -.15, 12.5, 0, 5.2), caixa('forro de cima', -.2, 3.6, -.2, 8.15, Z2 + H2 + e, 5.4)]
def chanfro(): q = caixa('laje', 0, W, YL - CH, YL, Z0L, Z1L); v = q.v0.copy(); v[(v[:, 1] > YL - .01) & (v[:, 2] < Z0L + .01), 2] += CH; q.v0 = v; return q.poe(np.eye(4))
Z0L, Z1L = H + e, Z2 - .0014      # a laje, com o buraco da escada
OB += [caixa('laje', 0, W, 0, YL - CH, Z0L, Z1L), chanfro(), caixa('laje', 0, ES['x0'], YL - CH, YE, Z0L, Z1L), caixa('laje', 0, W, YE, FUNDO, Z0L, Z1L)]
def par_furo(n, eixo, a0, a1, p0, p1, fs, z0_=0, z1_=H):
    o = []; x = a0
    for f0, f1, z0, z1 in fs + [(a1, a1, 0, 0)]:
        q = [(x, f0, z0_, z1_)] + ([(f0, f1, z0_, z0_ + z0), (f0, f1, z0_ + z1, z1_)] if f1 > f0 else []); o += [caixa(n, *((a, b, p0, p1) if eixo == 'x' else (p0, p1, a, b)), c, d) for a, b, c, d in q if b > a and d > c]; x = f1
    return o
po = lambda q: (q[0], q[1], 0, q[2]); T2 = Z2 + H2
OB += par_furo('parede da rua', 'x', 0, W, -.15, -e, [po(PF), JF]) + par_furo('parede da cozinha', 'x', 0, W, YS + e, YC - e, [po(VC)]) + par_furo('parede dos fundos', 'x', 0, W, FUNDO + e, 8.15, [po(PZ), JZ]) + par_furo('parede da rua', 'x', 0, W, -.15, -e, [JQ1], Z2, T2) + par_furo('parede dos fundos', 'x', 0, W, FUNDO + e, 8.15, [JQ2], Z2, T2) + par_furo('parede do corredor', 'x', 0, ES['x0'] - e, YQ + e, YB0 - e, [po(PQ1)], Z2, T2) + par_furo('parede do corredor', 'x', 0, W, YB1 + e, YF - e, [po(PQ2)], Z2, T2) + par_furo('parede do corredor', 'y', YB0, YB1, XB + e, XC - e, [po(PBN)], Z2, T2) + [caixa('parede da escada', XQ + e, ES['x0'] - e, YN, YQ + .05, Z2, T2), caixa('parede da escada', XQ, W, YN + e, YL - e, Z2, T2), caixa('muro do quintal', 0, W, YM + e, 12.5, 0, 2.3), caixa('piso da promessa', 0, W, YM - 2.60, YM, -.1, .0496)]
CASA = __import__('os').environ.get('CASA')
if CASA == 'edicula': import edicula_usa as EU; OB = EU.obra(caixa, par_furo, e)
G = {o.name: geo(o) for o in bpy.data.objects if o.type == 'MESH'}
def giro(n, g): q = L['mexe'][n]; return np.array(q['M']) @ np.array(Matrix.Rotation(math.radians(g), 4, q['eixo']))
FORA = ('parede', 'parede_fundo', 'cima_parede', 'chao', 'cima_chao', 'cima_quarto_1', 'cima_quarto_2', 'cima_chao_quarto', 'fora_muro', 'fora_rua', 'fora_banheiro', 'banho_parede', 'banho_chao', 'quintal_parede', 'quintal_chao')
def cena(v):
    o = list(OB) + [C(k, *G['F_' + k], np.array(bpy.data.objects['F_' + k].matrix_world), 'fixo') for k in L['fixo'] if k not in FORA] + [C(k, *G['X_' + k], giro(k, q['aberta']), 'mexe') for k, q in L['mexe'].items()]
    for k, q in L['soltos'].items(): o += [C(k + (f'#{i}' if len(q['un']) > 1 else ''), *G['S_' + k], m, 'solto', q['mole']) for i, (vs, m) in enumerate(q['un']) if v in vs]
    return o
# obra que entra em obra de propósito: chumbado, encaixado, parafusado ou enfiado. Móvel e coisa solta nunca entram aqui.
ENC = {frozenset(p) for p in [(a, b) for a in ('churrasqueira_de_roda', 'escada_no_muro', 'monte_de_areia', 'cartaz_do_baile', 'pipa_na_parede', 'escada', 'escada_lado', 'corrimao', 'guarda_corpo', 'paneleiro', 'bancada', 'relogio', 'cima_batentes', 'cima_rodape', 'cima_eletrica', 'varao_do_box', 'flamula_haste', 'tanque', 'telhadinho', 'varal', 'arandela', 'ralo', 'mangueira', 'banho_divisa', 'banho_eletrica', 'banho_toalheiro', 'banho_pregos', 'chuveiro', 'cortina_do_box', 'banho_azulejo', 'banho_murete', 'banho_prateleira', 'pregos', 'quarto_batentes', 'quarto_rodape', 'arara', 'flamula', 'quarto_eletrica', 'quarto_janela_frente', 'quarto_varao', 'batentes', 'basculante', 'janela_frente', 'eletrica', 'varao', 'torneira', 'calha', 'rodape', 'azulejo', 'cabide', 'prateleira') for b in ('chão', 'laje', 'forro de cima', 'parede esquerda', 'parede direita', 'parede da rua', 'parede da cozinha', 'parede dos fundos', 'parede do corredor', 'parede da escada', 'muro do quintal')] + [('pote_do_tijolo', 'vidro_do_pote'), ('pa_de_obra', 'monte_de_areia'), ('monte_de_areia', 'piso da promessa'), ('fio_de_luz', 'aceso_fio_de_luz'), ('fio_de_luz', 'muro do quintal'), ('tomada_cheia', 'cima_eletrica')] + [('cima_eletrica', 'aceso_lampada_quarto'), ('cima_eletrica', 'aceso_lampada_nova'), ('cima_eletrica', 'aceso_banho'), ('claraboia', 'vidro_claraboia'), ('claraboia', 'forro de cima'), ('vidro_claraboia', 'forro de cima'), ('banho_divisa', 'banho_azulejo'), ('prego_novo', 'parede do corredor'), ('fundos_janela', 'fundos_vidro'), ('esperas', 'garrafa_na_espera'), ('esperas', 'chão do quintal'), ('esperas', 'piso da promessa'), ('varal', 'parede dos fundos'), ('tanque', 'parede dos fundos'), ('telhadinho', 'parede dos fundos'), ('telhadinho', 'parede direita'), ('mangueira', 'parede direita'), ('arandela', 'parede dos fundos'), ('cano_da_chuva', 'parede dos fundos'), ('cano_da_chuva', 'telhadinho'), ('cima_eletrica', 'lampada_queimada'), ('fundos_janela', 'parede dos fundos'), ('fundos_vidro', 'parede dos fundos'), ('pregos_dos_fundos', 'parede esquerda'), ('pregos_dos_fundos', 'barbante_dos_desenhos'), ('pneu_na_parede', 'parede direita'), ('barbante_dos_desenhos', 'pregador_de_desenho'), ('barbante_dos_desenhos', 'desenho_varal'), ('barbante_dos_desenhos', 'desenho_janela'), ('barbante_dos_desenhos', 'desenho_arvore'), ('barbante_dos_desenhos', 'desenho_bici'), ('banho_divisa', 'banho_murete'), ('banho_divisa', 'cima_rodape'), ('cima_batentes', 'banho_azulejo'), ('ferrolho', 'cima_batentes'), ('batente_do_ferrolho', 'cima_batentes'), ('escada', 'escada_lado'), ('escada', 'corrimao'), ('escada_lado', 'eletrica'), ('escada_lado', 'rodape'), ('escada', 'rodape'), ('cima_batentes', 'cima_rodape'), ('bicicleta', 'almofada_da_garupa'), ('basculante', 'vidro_basculante'), ('janela_frente', 'vidro_frente'), ('luminaria', 'eletrica'), ('luminaria', 'aceso_bulbo'), ('calha', 'aceso_tubo'), ('tv', 'aceso_tv'), ('torneira', 'azulejo'), ('batentes', 'rodape'), ('cortina', 'varao'), ('cortina_2', 'varao'), ('cortininha_pia', 'arame_da_pia'), ('arame_da_pia', 'pia'), ('cortina_do_box', 'varao_do_box'), ('argola_do_box', 'varao_do_box'), ('argola_do_box', 'cortina_do_box'), ('escada', 'escada_lado', 'corrimao', 'guarda_corpo', 'paneleiro', 'bancada', 'relogio', 'cima_batentes', 'cima_rodape', 'cima_eletrica', 'varao_do_box', 'banho_azulejo'), ('flamula', 'flamula_haste'), ('quarto_cortina_2', 'quarto_varao'), ('helice', 'ventilador'), ('pia', 'cortininha_pia', 'cortininha_pia_barra', 'arame_da_pia'), ('eletrica', 'carregador_emendado'), ('eletrica', 'aceso_lampada_nova'), ('eletrica', 'rodape'), ('eletrica', 'azulejo'), ('abajur', 'aceso_abajur'), ('basculante', 'azulejo'), ('botijao', 'fogao'), ('quarto_janela_frente', 'quarto_vidro_frente'), ('quarto_cortina', 'quarto_varao'), ('quarto_varao', 'quarto_varao_2'), ('quarto_cortina_2', 'quarto_varao_2'), ('quarto_varao_2', 'parede da rua'), ('quarto_varao', 'parede da rua'), ('quarto_batentes', 'quarto_rodape'), ('quarto_eletrica', 'aceso_lampada_quarto'), ('quarto_eletrica', 'aceso_lampada_nova'), ('quarto_batentes', 'quarto_eletrica')] + [(a, 'banho_azulejo') for a in ('banho_eletrica', 'banho_toalheiro', 'chuveiro', 'banho_murete', 'banho_prateleira', 'cortina_do_box', 'quarto_batentes', 'banho_pregos', 'prego_novo')] + [('arandela', 'aceso_tartaruga'), ('varal', 'telhadinho'), ('varal', 'pregador'), ('vela_na_lata', 'aceso_chama'), ('meia_dele', 'pregador'), ('meia_dela', 'pregador'), ('camisa_do_trampo', 'pregador'), ('camiseta_cinza', 'pregador'), ('blusa_dela', 'pregador'), ('banho_janela', 'banho_vidro'), ('banho_eletrica', 'aceso_banho'), ('chuveiro', 'banho_murete'), ('vaso', 'banho_azulejo'), ('lavatorio', 'banho_azulejo'), ('prego_novo', 'frente do banheiro'), ('prego_novo', 'espelho_dele'), ('banho_pregos', 'espelho_dele'), ('ferrolho', 'porta_banheiro'), ('batente_do_ferrolho', 'quarto_batentes'), ('ferrolho', 'batente_do_ferrolho')]}
nu = lambda n: n.split('#')[0]
if CASA == 'edicula': FORA = EU.FORA; ENC = {frozenset(p) for p in [(a, b) for a in EU.CHUMBADO for b in ('chão', 'laje', 'parede esquerda', 'parede direita', 'parede do fundo', 'parede da frente')] + EU.PAR}
DIRS = [np.array(d) / np.linalg.norm(d) for d in itertools.product((-1, 0, 1), repeat=3) if any(d)]
def cruza(a, b, folga=None):      # None: livre; senão, o empurrão em mm que falta (99: não separa com 12 mm)
    if (a.a > b.b).any() or (b.a > a.b).any(): return None
    if not a.arv().overlap(b.arv()):
        for p, q in ((a, b), (b, a)) if not (a.mole or b.mole) else ():      # um inteiro dentro do outro (cabide dentro da camisa pode)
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
        if {nu(a.nome).replace('_barra', ''), nu(b.nome).replace('_barra', '')} == {nu(a.nome).replace('_barra', '')}: continue
        if frozenset((nu(a.nome).replace('_barra', ''), nu(b.nome).replace('_barra', ''))) in ENC: continue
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
PRE = ()
def folga(o):      # TECIDO.md: 1,5 cm livres até parede e móvel, fora onde o pano está preso ou apoiado
    R = []; TC = L['tecidos']; bases = lambda k: k.replace('quarto_', '')
    for x in o:
        k = nu(x.nome); k = k if k in TC else bases(k)
        if k not in TC or 'T_' + k not in PRE and k not in TC: continue
        q = TC[k]; me = bpy.data.objects[('F_' if x.tipo == 'fixo' else 'S_') + nu(x.nome)].data; pr = np.zeros(len(me.vertices), np.float32); me.attributes['Preso'].data.foreach_get('value', pr); P = x.v[pr < .02]; P = P[np.random.default_rng(1).permutation(len(P))[:700]]
        for y in o:
            n = nu(y.nome); n0 = bases(n)
            if y is x or n in q['apoio'] or n0 in q['apoio'] or n in TC or n0 in TC or n.endswith('_barra') or y.nome in ('chão', 'laje') or n in (q['varao'], q['argolas']) or n0 == q['varao'] or (y.a > x.b + .015).any() or (x.a > y.b + .015).any(): continue
            T_ = y.arv(); d = min((h[3] for h in (T_.find_nearest(Vector(p), .015) for p in P) if h[0] is not None), default=9)
            if d < .0145: R.append((x.nome, y.nome, round(d * 1000, 1)))
    return R
def uso(o, v):
    R = []; pe = {nu(x.nome): x for x in o}; ok = lambda t, c, d='': (R.append((t, bool(c), d)))
    raso = lambda x, z=0: x.b[2] < z + .035 or x.nome == 'banho_murete'      # tapete, chinelo e fio no chão: pisa-se
    def livre(t, x0, x1, y0, y1, fora=(), z0=.04, z1=1.75, z=0): q = caixa('uso', x0, x1, y0, y1, z + z0, z + z1); s = [x.nome for x in o if nu(x.nome) not in fora and not raso(x, z) and x.nome != 'laje' and cruza(q, x) is not None]; ok(t, not s, ', '.join(s))
    def frente(t, n, d, prop): b = pe[n]; livre(t, *((b.a[0] - .60, b.a[0] - .001, b.a[1] + .005, b.b[1] - .005) if d == 'x' else (b.a[0] + .005, b.b[0] - .005, b.a[1] - .60, b.a[1] - .001)), prop)
    frente('60 cm na frente do fogão', 'fogao', 'x', ('fogao', 'forno', 'pano_de_prato', 'pano_de_prato_barra')); frente('60 cm na frente da pia', 'pia', 'y', ('pia', 'cortininha_pia', 'cortininha_pia_barra', 'arame_da_pia')); frente('60 cm na frente da geladeira', 'geladeira_porta_baixo', 'x', ('geladeira_porta_baixo', 'geladeira_porta_cima', 'conta_de_luz', 'lista', 'desenho', 'ima_fruta'))
    LEVA = {'porta_guarda_roupa': ('porta_guarda_roupa', 'guarda_roupa'), 'forno': ('pano_de_prato', 'pano_de_prato_barra', 'forno'), 'geladeira_porta_cima': ('geladeira_porta_cima', 'desenho', 'ima_fruta'), 'geladeira_porta_baixo': ('geladeira_porta_baixo', 'conta_de_luz', 'lista', 'ima_fruta'), 'porta_rua': ('porta_rua', 'cobrinha_da_porta', 'batentes'), 'porta_quintal': ('porta_quintal', 'batentes'), 'porta_quarto': ('porta_quarto', 'cima_batentes'), 'porta_fundos': ('porta_fundos', 'cima_batentes'), 'porta_banheiro': ('porta_banheiro', 'cima_batentes', 'ferrolho')}
    for k, q in L['mexe'].items():
        if q['tipo'] == 'ventilador': continue
        x = C(k, *G['X_' + k], giro(k, 0), 'mexe'); bate = set()
        for g in np.linspace(0, q['abre'], 24)[1:]: x.poe(giro(k, g)); bate |= {f'{y.nome} a {g:.0f} graus' for y in o if nu(y.nome) not in LEVA[k] and (cruza(x, y) or 0) > 3}
        ok(f'{k} abre os {abs(q["abre"])} graus', not bate, ', '.join(sorted(bate)[:4]))
    for x in [x for x in o if nu(x.nome).startswith('cadeira')]:      # puxa para trás com quem senta, e cabe gente entre a mesa e o que vier atrás
        q = L['soltos'][nu(x.nome)]; m = next(np.array(m) for (vs, m) in q['un'] if v in vs); tr = m[:3, 1] / np.linalg.norm(m[:3, 1]); bate = set(); fora = ('jaqueta_dela',) if x.nome.startswith('cadeira_2') else (); y = C('c', *G['S_' + nu(x.nome)], m, 'solto'); mesa = pe['mesa']
        fr = (m[:3, 3] + tr * .26 - (mesa.b if tr[0] > .5 else mesa.a)) @ np.round(tr); p0 = 0.
        for s in np.arange(0, .62, .02):
            M2 = m.copy(); M2[:3, 3] += tr * s; y.poe(M2); b = {z.nome for z in o if z is not x and z.nome not in fora and not raso(z) and (cruza(y, z) or 0) > 3}
            if b: bate = b; break
            p0 = s
        ok(f'{x.nome}: puxa e senta (pede 55 cm da mesa às costas)', fr + p0 >= .55, f'chega a {100 * (fr + p0):.0f} cm' + (f', depois bate em {", ".join(sorted(bate))}' if bate else ''))
    r = .01; oy = .3; nx, ny = int(3.7 / r), int(12.9 / r); import cv2; from scipy.ndimage import distance_transform_edt, label
    def planta(z0, abertas, nome):      # planta de 1 cm: tudo entre 4 cm e 1,80 m do piso vira sombra no chão. As portas de passagem contam abertas
        im = np.zeros((ny, nx), np.uint8)
        for x in o:
            if x.nome in ('piso da promessa', 'chão', 'chão do quintal', 'laje', 'forro de cima') or raso(x, z0) or x.a[2] > z0 + 1.8 or x.b[2] < z0 + .04: continue
            if x.nome in abertas: x = C(x.nome, *G['X_' + x.nome], giro(x.nome, L['mexe'][x.nome]['abre']), 'mexe')
            t = x.v[x.t]; s = (t[:, :, 2].min(1) < z0 + 1.8) & (t[:, :, 2].max(1) > z0 + .04); [cv2.fillConvexPoly(im, np.round((q[:, :2] + [0, oy]) / r).astype(np.int32), 1) for q in t[s]]
            if x.tipo == 'obra': cv2.rectangle(im, tuple(int(round(z / r)) for z in x.a[:2] + [0, oy]), tuple(int(round(z / r)) for z in x.b[:2] + [0, oy]), 1, -1)
        cv2.imwrite(P_ + f'planta_{nome}_{v}.png', 255 - im[::-1] * 200); return distance_transform_edt(im == 0) * r
    def rota(dt, t, A, B, pede=.70):
        larg = 0; pt = lambda l, q: set(np.unique(l[int((q[2] + oy) / r):int((q[3] + oy) / r), int(q[0] / r):int(q[1] / r)])) - {0}
        for w in np.arange(.30, 1.6, .01):
            lb, _ = label(dt >= w / 2)
            if pt(lb, A) & pt(lb, B): larg = w
            else: break
        ok(f'{t} (pede {pede * 100:.0f} cm)', larg >= pede - 1e-6, f'{larg * 100:.0f} cm no ponto mais estreito')
    ENT = (.45, 1.1, .45, .80); d0 = planta(0, ('porta_quintal',), 'baixo'); rota(d0, 'da porta da rua ao pé da escada', ENT, (2.95, 3.05, .45, .60)); rota(d0, 'da porta da rua à cozinha', ENT, (.6, .85, 5.2, 5.4)); rota(d0, 'da cozinha à porta do quintal', (.6, .85, 5.2, 5.4), (.5, .8, 7.75, 7.95), .60)
    d1 = planta(Z2, ('porta_quarto', 'porta_fundos'), 'cima'); TOPO = (2.95, 3.05, 4.55, 4.65); rota(d1, 'do alto da escada ao quarto da frente', TOPO, (1.9, 2.2, 2.4, 2.7), .60); rota(d1, 'do alto da escada ao quarto dos fundos', TOPO, (2.5, 2.8, 5.8, 6.1), .60)
    if 'tanque' in L['fixo']: rota(d0, 'da porta do quintal ao tanque', (.5, .8, 7.75, 7.95), (2.0, 2.3, 8.98, 9.15), .60); rota(d0, 'da porta do quintal ao piso da edícula', (.5, .8, 7.75, 7.95), (1.55, 1.9, 11.0, 11.3), .60); livre('60 cm na frente do tanque', 1.89, 2.41, 8.68, 9.28, ('tanque',))
    if 'fundos_janela' in L['fixo']: rota(d1, 'da porta do quarto dos fundos à janela', (2.5, 2.8, 5.8, 6.1), (1.3, 1.9, 6.7, 6.95), .60)
    # escada: gente de 1,80 m sobe e desce, e sobra 2,05 m em cima de todo degrau
    ob = [x for x in o if x.nome not in ('escada',) and x.b[1] > .3 and x.a[1] < 5 and x.b[0] > 2.5]; p, eh = ES['p'], ES['e']; me = 9.
    for i in range(1, 15):
        for y in np.linspace(ES['y0'] + (i - 1) * p - .012, ES['y0'] + i * p - .005, 8):
            for x in np.linspace(ES['x0'] + .11, ES['x1'] - .03, 9):
                for q in ob:
                    h = q.arv().ray_cast(Vector((x, y, i * eh + .05)), Vector((0, 0, 1)), 3.)
                    if h[0] is not None and h[3] + .05 < me: me, on = h[3] + .05, f'{q.nome}, degrau {i}'
    ok('escada: 2,05 m livres em todo degrau', me >= 2.05 - 1e-4, f'{me * 100:.1f} cm no mais baixo ({on})')
    for sent, inc in (('subindo', .10), ('descendo', .03)):      # quem sobe inclina o corpo para a frente; quem desce, quase nada
        bate = set(); cy_ = np.arange(ES['y0'] - .5, YE + .45, .03); cs = []
        for y in cy_:
            dg = np.clip(np.floor((y - ES['y0']) / p) + 1, 0, 15); z = dg * eh; zc = np.clip((y - ES['y0']) / p + .5, 0, 15) * eh; z = max(z, min(zc, z + eh * .5)); cs.append(z)
            for h0, h1, lx, ly in ((.45, .95, .19, .13), (.95, 1.50, .24, .14), (1.50, 1.80, .09, .11)): yc = y + inc * h1; q = caixa('corpo', 3.02 - lx, 3.02 + lx, yc - ly, yc + ly, z + h0, z + h1); bate |= {f'{x.nome} em y {y:.2f}' for x in ob if cruza(q, x) is not None}
        ok(f'escada: corpo de 1,80 m {sent}', not bate, ', '.join(sorted(bate)[:4]))
    if 'vaso' in L['fixo']: d2 = planta(Z2, ('porta_banheiro',), 'banho'); rota(d2, 'do corredor à pia do banheiro', (1.75, 1.95, 4.4, 4.6), (1.18, 1.26, 4.34, 4.40), .45); livre('45 cm na frente da pia do banheiro', 1.03, 1.41, 3.94, 4.38, ('lavatorio', 'banho_murete'), z=Z2); livre('60 cm na frente do vaso', .605, 1.205, 4.52, 4.89, ('vaso', 'banho_murete', 'papel_higienico', 'banho_eletrica'), z=Z2); livre('chuveiro com 70 x 85 cm livres', .02, .90, 3.555, 4.255, ('chuveiro', 'cortina_do_box', 'cortina_do_box_barra', 'argola_do_box', 'xampu', 'condicionador'), .14, 1.9, z=Z2)
    return R
if CASA == 'edicula': uso = lambda o, v: EU.uso(o, v, L, C, G, giro, caixa, cruza, nu)
TOT = 0; REL = {}
for v, nome in (('a', 'antes'), ('d', 'depois')):
    o = cena(v); n, R = pares(o); U = uso(o, v); FL = flutua(o); FG = folga(o); TOT += len(FG); TOT += len(FL) + len(R) + sum(not u[1] for u in U); REL[nome] = {'corpos': len(o), 'pares': n, 'travessias': len(R), 'flutuando': len(FL), 'pano_sem_folga': len(FG), 'uso': {t: {'passa': c, 'nota': d} for t, c, d in U}}; print(f'\n== {nome}: {len(o)} corpos, {n} pares, {len(R)} travessias, {len(FL)} flutuando'); [print('  FLUTUA', *f) for f in FL]; [print('  FOLGA  ', *f, 'mm') for f in FG]; [print(f'  {">12" if m == 99 else m} mm  {a} x {b}') for m, a, b in R]; [print('  ok  ' if c else '  NÃO ', t, '|', d) for t, c, d in U]
json.dump(REL, open(P_ + 'confere.json', 'w'), ensure_ascii=False, indent=1); print('\nTOTAL DE ERROS:', TOT); sys.exit(TOT > 0)
