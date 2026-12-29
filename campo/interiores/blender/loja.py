# A Quitanda inteira. python3 loja.py foto SAIDA LARGURA AMOSTRAS CAMERA [barro] | python3 loja.py monta  (grava /tmp/c/loja.blend e lugares.json, para assa.py)
import sys, os, json, re; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from mais import *; import mais, planta; from planta import *
MODO = sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; M = mats2(); g = rnd(11); CXL = {k: list(v) for k, v in planta.CX.items()}
# ---------------------------------------------------------------- tudo que se põe vira um item: peça fixa (pe), coisa solta (malha com 'solto') ou parte que mexe
class It:
    def __init__(s, me, M_): s.me = me; s.M = M_; s.color = (1, 1, 1, 1); s.pe = PE; s.visible_shadow = True
    data = property(lambda s: s.me)
ITENS, CAP, PE, PIV, LUZ, INFO = [], None, 'miudezas', {}, [], {}
def poe(me, nome=None, M=None, col=None, pai=None): q = It(me, (M or Matrix()).copy()); (CAP if CAP is not None and 'solto' not in me else ITENS).append(q); return q
def solta(me, nome, massa, mat_): me['solto'] = nome; INFO[nome] = {'massa_kg': massa, 'material': mat_}; return me
CA = {}
def arr(me):
    if me.name not in CA:
        n, l, p = len(me.vertices), len(me.loops), len(me.polygons); co = np.zeros(n * 3, np.float32); me.vertices.foreach_get('co', co); li = np.zeros(l, np.int32); me.loops.foreach_get('vertex_index', li); lt = np.zeros(p, np.int32); me.polygons.foreach_get('loop_total', lt); mi = np.zeros(p, np.int32); me.polygons.foreach_get('material_index', mi); sm = np.zeros(p, bool); me.polygons.foreach_get('use_smooth', sm); uv = np.zeros(l * 2, np.float32)
        if me.uv_layers: me.uv_layers[0].data.foreach_get('uv', uv)
        cor = np.ones(n * 4, np.float32); me.materials and me.materials[0] and me.materials[0].name == 'reboco' and cor.fill(0); 'Cor' in me.color_attributes and me.color_attributes['Cor'].data.foreach_get('color', cor); at = {}
        for k in ('Loc', 'Ac', 'Cob'):
            if k in me.attributes: a = me.attributes[k]; w = {'FLOAT_VECTOR': 3, 'FLOAT': 1, 'FLOAT_COLOR': 4}[a.data_type]; q = np.zeros(n * w, np.float32); a.data.foreach_get({3: 'vector', 1: 'value', 4: 'color'}[w], q); at[k] = q.reshape(n, w)
        c3 = co.reshape(-1, 3); ls = np.concatenate([[0], np.cumsum(lt)[:-1]]).astype(np.int64); pd = np.repeat(np.arange(p), lt); px = np.arange(l) + 1; fimp = np.zeros(l, bool); fimp[ls + lt - 1] = True; px[fimp] = ls; a_, b_ = li, li[px]      # sólido fechado com a face virada para dentro: desvira
        import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as ccs; nc, lab = ccs(sp.coo_matrix((np.ones(l), (a_, b_)), (n, n)), directed=False); ek = np.minimum(a_, b_).astype(np.int64) * n + np.maximum(a_, b_); _, ie, ct = np.unique(ek, return_inverse=True, return_counts=True); aberto = np.bincount(lab[a_], (ct[ie] == 1).astype(float), nc) > 0; cm = np.stack([np.bincount(lab[li], c3[li, k], nc) for k in range(3)], 1) / np.maximum(np.bincount(lab[li], minlength=nc), 1)[:, None]; q0 = c3[li[ls]][pd] - cm[lab[a_]]; vo = np.einsum('ij,ij->i', q0, np.cross(c3[a_] - cm[lab[a_]], c3[b_] - cm[lab[a_]])); vv = np.bincount(lab[a_], vo, nc); ext = np.array([np.ptp(c3, 0).max()]) ** 3; ruim = (vv < 0) & (~aberto | (np.abs(vv) > ext * .02)) & (me.name[:6] not in ('parede', 'teto', 'argama')); vp = ruim[lab[li[ls]]]
        if vp.any(): L_ = vp[pd]; ordem = np.arange(l); ordem[L_] = (2 * ls[pd] + lt[pd] - 1 - np.arange(l))[L_]; li = li[ordem]; uv = uv.reshape(-1, 2)[ordem].ravel()
        CA[me.name] = (co.reshape(-1, 3), li, lt, mi, sm, uv.reshape(-1, 2), cor.reshape(-1, 4), list(me.materials), at)
    return CA[me.name]
AR = rnd(77)
def funde(nome, its, inv=None):      # junta guardando, por vértice, o lugar e o acaso que o material usa
    Vs, Li, Lt, Mi, Sm, Uv, Co, Lo, Ac, Cb, ms, k = [], [], [], [], [], [], [], [], [], [], [], 0
    for t in its:
        co, li, lt, mi, sm, uv, cor, mm, at = arr(t.me); m = np.array((inv @ t.M) if inv else t.M); n = len(co); ix = [ms.index(x) if x in ms else (ms.append(x), len(ms) - 1)[1] for x in mm] or [0]; Vs.append(co @ m[:3, :3].T + m[:3, 3]); fl = np.linalg.det(m[:3, :3]) < 0
        Li.append(li + k); Lt.append(lt); Mi.append(np.array(ix)[np.clip(mi, 0, len(ix) - 1)]); Sm.append(sm); Uv.append(uv); Co.append(cor); Lo.append(at.get('Loc', co)); Ac.append(at['Ac'] if 'Ac' in at else np.full((n, 1), AR.random(), np.float32)); Cb.append(at['Cob'] if 'Cob' in at else np.tile(np.array(t.color, np.float32), (n, 1))); k += n
    V, Li, Lt = np.concatenate(Vs).astype(np.float32), np.concatenate(Li), np.concatenate(Lt); me = bpy.data.meshes.new(nome); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(Li)); me.loops.foreach_set('vertex_index', Li); me.polygons.add(len(Lt)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(Lt)[:-1]]).astype(np.int32)); me.polygons.foreach_set('loop_total', Lt); me.polygons.foreach_set('material_index', np.concatenate(Mi)); me.polygons.foreach_set('use_smooth', np.concatenate(Sm)); [me.materials.append(x) for x in ms]; me.update(calc_edges=True); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.concatenate(Uv).ravel())
    for nm, tp, ch, d in (('Cor', 'FLOAT_COLOR', 'color', Co), ('Loc', 'FLOAT_VECTOR', 'vector', Lo), ('Ac', 'FLOAT', 'value', Ac), ('Cob', 'FLOAT_COLOR', 'color', Cb)): me.attributes.new(nm, tp, 'POINT').data.foreach_set(ch, np.concatenate(d).astype(np.float32).ravel())
    return me
def S_(nome, massa, mat_, fn, M0, *a, **k):      # monta num lugar neutro e vira coisa solta
    global CAP; ant = CAP; CAP = []; fn(M0, *a, **k); me = solta(funde(nome, CAP, M0.inverted()), nome, massa, mat_); CAP = ant; return poe(me, M=M0)
def X_(nome, fn, M0, ang, *a, **k):      # parte que mexe: pivô em M0
    global PE; ant = PE; PE = 'mexe:' + nome; PIV[nome] = (M0.copy(), ang); fn(M0, *a, **k); PE = ant
ME = {}; FRC = {}; _fr = fruta
def fruta(t, s=0):
    if (t, s) not in FRC: FRC[(t, s)] = solta(_fr(t, s), t, MASSA.get(t, .15), 'fruta')
    return FRC[(t, s)]
def cache(fn, nome, kg, mt):
    c = {}
    def f(*a, **k):
        q = (a, tuple(k.items()))
        if q not in c: c[q] = solta(fn(*a, **k), nome, kg, mt)
        return c[q]
    return f
m_abacaxi = cache(m_abacaxi, 'abacaxi', 1.07, 'fruta'); m_uvas = cache(m_uvas, 'uva', .55, 'fruta'); m_penca = cache(m_penca, 'banana', 1.6, 'fruta'); m_cacho = cache(m_cacho, 'cacho_banana', 14., 'fruta'); _mel = m_melancia
MELC = {}
def m_melancia(s=0, meia=False):
    if (s, meia) not in MELC: MELC[(s, meia)] = solta(_mel(s, meia), 'meia_melancia' if meia else 'melancia', 4.3 if meia else 8.7, 'fruta')
    return MELC[(s, meia)]
TXT = open(AQ + '/canto.py').read(); PARTES = {}; cab = [(m.start(), m.group(1)) for m in re.finditer(r'^# =+ (.*)$', TXT, re.M)]
for i, (p, n) in enumerate(cab): PARTES[n[:12]] = TXT[p:cab[i + 1][0] if i + 1 < len(cab) else len(TXT)]
def trecho(nome, *tr):
    s = PARTES.get(nome) or next(v for k, v in PARTES.items() if k.startswith(nome[:12]))
    for a, b in tr: assert a in s, (nome, a[:60]); s = s.replace(a, b)
    exec(compile(s, 'canto:' + nome, 'exec'), globals())
# ================================================================ materiais e paredes
trecho('materiais da'); LARG, FUNDO, PD = 5.7, 8.7, 2.98
PARTES['so paredes'] = PARTES['paredes, com'][:PARTES['paredes, com'].index('# ---------- azulejo')]; trecho('so paredes', ("PL = [(0, -3.6), (0, 0), (1.98, 0), (1.98, -.20), (2.36, -.20), (2.36, 0), (3.9, 0)]; Q, NQ, SQ = contorno(PL, .045)", "PE = 'reboco'; PA1 = [(0, -8.72), (0, 0), (1.98, 0), (1.98, -.20), (2.36, -.20), (2.36, 0), (4.165, 0), (4.165, .16)]; PA2 = [(5.135, .16), (5.135, 0), (5.7, 0), (5.7, -8.72)]; Q, NQ, SQ = contorno(PA1, .045)"),
    ("infil = n.mat('MAXIMUM', perto((.10, -.05, 2.25), .75)", "infil = n.mat('MAXIMUM', n.mat('MAXIMUM', n.mat('MAXIMUM', perto((.05, -5.2, 2.6), 1.0), perto((5.7, -7.3, 2.5), .95)), n.mat('MAXIMUM', perto((5.6, -.3, 2.4), .7), perto((2.9, -3.2, 2.98), 1.2))), perto((.10, -.05, 2.25), .75)"),
    ("h = n.mat('ADD', n.mat('MULTIPLY', n.mat('ADD', cam1,", FER := """br = n.n('TexBrick'); br.inputs['Scale'].default_value = 1.; br.inputs['Brick Width'].default_value = .20; br.inputs['Row Height'].default_value = .072; br.inputs['Mortar Size'].default_value = .009; br.inputs['Mortar Smooth'].default_value = .5; br.inputs['Color1'].default_value = lin('8a3f24'); br.inputs['Color2'].default_value = lin('b0603a'); br.inputs['Mortar'].default_value = lin('8d8270'); cb = n.n('CombineXYZ'); n.liga(n.mat('ADD', x, y), cb.inputs[0]); n.liga(z, cb.inputs[1]); n.liga(cb.outputs[0], br.inputs[0]); fo_ = n.eixo(n.n('Attribute', attribute_name='Cor').outputs['Vector'], 1); fd = n.faixa(n.mat('ADD', fo_, n.mat('MULTIPLY', n.mat('SUBTRACT', n.ruido(17, P, 7, .68), .5), 1.5)), .44, .50); c = n.mist(c, n.mist(br.outputs[0], lin('5a4a3a'), n.mat('MULTIPLY', me_, .6)), fd); """ + "anl = n.mat('MULTIPLY', n.faixa(n.mat('ADD', fo_, n.mat('MULTIPLY', me_, .2)), .16, .30), n.mat('SUBTRACT', 1, fd)); c = n.mist(c, lin('b3a68a'), n.mat('MULTIPLY', anl, .85)); h = n.mat('ADD', n.mat('MULTIPLY', n.mat('ADD', cam1,"), ("REB = n.fim(c,", "h = n.mat('SUBTRACT', h, n.mat('MULTIPLY', fd, n.mat('ADD', n.mat('MULTIPLY', br.outputs[1], 3.5), n.mat('MULTIPLY', n.ruido(45, P, 6), 3.5)))); REB = n.fim(c,"),
    ("perto((1.75, 0, 2.2), .42), .8)", "n.mat('MAXIMUM', perto((1.75, 0, 2.2), .42), perto((.98, 0, 1.78), .40)), .95)"), ("perto((1.75, 0, 2.2), .42)", "perto((1.75, 0, 2.2), .42)"),
    ("cam1 = n.faixa(peel, .668, .674); cam2 = n.faixa(peel, .700, .706)", "cam1 = n.faixa(peel, .650, .656); cam2 = n.faixa(peel, .690, .696)"),
    ("    z = np.linspace(z0, z1, nz); V = np.zeros", "    z = np.linspace(z0, z1, nz); return parede2(z, rec, amp, mat_, nome)\n    V = np.zeros"), ("pano_parede(ZA - .01, 2.98, 0, .011, 74, REB, 'parede'); pano_parede(-.02, ZA + .02, -.006, .0008, 12, REJ, 'argamassa')", "pass"),
    ("px = np.linspace(-.1, 4, 140)", "px = np.linspace(-.1, 5.8, 170)"), ("np.full(140, -.12)", "np.full(170, -.12)"), ("cordao(2.30)", "pass"))
FERIDAS = [('back', .70, 1.70, .15, .10), ('back', 1.62, 1.74, .13, .12), ('esq', -5.35, 2.05, .34, .22), ('dir', -7.35, 1.95, .28, .24)]
def parede2(z, rec, amp, mat_, nome):      # reboco com ferida de verdade: onde caiu, a malha afunda 14 mm e mostra o tijolo
    if nome != 'argamassa': s0 = SQ; ex = [np.arange(c - r - .06, c + r + .06, .019) for c, r in FS_]; s1 = np.unique(np.round(np.concatenate([s0] + ex), 4)); z = np.unique(np.round(np.concatenate([z] + [np.arange(cz - rz - .05, cz + rz + .05, .020) for cz, rz in FZ_]), 4))
    else: s1 = SQ[::3]
    q = np.stack([np.interp(s1, SQ, Q[:, k]) for k in (0, 1)], -1); nq = np.stack([np.interp(s1, SQ, NQ[:, k]) for k in (0, 1)], -1); V = np.zeros((len(z), len(q), 3)); V[..., :2] = q[None]; V[..., 2] = z[:, None]; d = amp * (ondas(V, 2.3, 3) * .55 + ondas(V, 7, 5) * .28 + ondas(V, 24, 6) * .10) + rec; fe = np.zeros(V.shape[:2])
    if nome != 'argamassa':
        for pl, c, cz, rx, rz in FERIDAS: a = V[..., 0] if pl == 'back' else V[..., 1]; na = {'back': np.abs(V[..., 1]) < .03, 'esq': V[..., 0] < .03, 'dir': V[..., 0] > 5.67}[pl]; k = np.sqrt(((a - c) / rx) ** 2 + ((V[..., 2] - cz) / rz) ** 2) + .42 * ondas(V, 23, 5) + .15 * ondas(V, 55, 8); fe = np.maximum(fe, na * ss(1.04, .80, k))
        d = d - .014 * fe + .002 * fe * ondas(V, 60, 3)
    V[..., :2] += nq[None] * d[..., None]; w = len(q); F = [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(len(z) - 1) for i in range(w - 1)]; f = fe.ravel(); poe(malha(nome, V.reshape(-1, 3), F, mat_, None, np.stack([f, f, f], -1)))
def acha(pl, c): i = {'back': np.where(np.abs(Q[:, 1]) < .03)[0], 'esq': np.where(Q[:, 0] < .03)[0], 'dir': np.where(Q[:, 0] > 5.67)[0]}[pl]; k = 0 if pl == 'back' else 1; return SQ[i[np.argmin(np.abs(Q[i, k] - c))]]
CONT = []
for pa, qs in ((PA1, ('back', 'esq')), (PA2, ('dir',))):
    Q, NQ, SQ = contorno(pa, .045, .024); fr = [f for f in FERIDAS if f[0] in qs]; FS_ = [(acha(f[0], f[1]), f[3]) for f in fr]; FZ_ = [(f[2], f[4]) for f in fr]; PE = 'reboco'; pano_parede(ZA - .01, PD, 0, .011, 46, REB, 'parede'); cordao(2.30); PE = 'rejunte'; pano_parede(-.02, ZA + .02, -.006, .0008, 9, REJ, 'argamassa'); CONT.append((Q, NQ, SQ))
PE = 'reboco'; V, F, U = grade(8, 6, lambda s, t: (4.13 + s * 1.04, .004 * np.sin(s * 5) + 0 * t, 2.12 + t * (PD - 2.12))); poe(malha('sobreporta', V, [q for q in F], REB, U))
V, F, U = grade(110, 160, lambda s, t: (s * 5.8 - .05, -8.95 + t * 9., PD - .012 + .010 * ondas(np.stack([s * 6, t * 9, 0 * s], -1), 1.7, 4))); poe(malha('teto', V, [q[::-1] for q in F], REB, U))
for yv in (-2.95, -5.9): x = np.linspace(-.1, 5.8, 150); V, F, U = varre(np.stack([x, np.full(150, yv), 2.86 + .005 * np.sin(x * 2)], -1), retred(.20, .30, .035, 6), tampa=False); V += ondas(V, 9, 7)[:, None] * .004; poe(malha('viga', V, F, REB, U))
V, F, U = varre(np.stack([np.linspace(-.1, 5.8, 130), np.full(130, -8.78), np.full(130, 2.87)], -1), retred(.20, .26, .02, 5), tampa=False); poe(malha('verga', V + ondas(V, 9, 2)[:, None] * .003, F, REB, U))      # verga em cima da vitrine
# ================================================================ azulejo: peça a peça, 16 variantes num atlas só
PE = 'azulejo'
exec(compile(PARTES['paredes, com'][PARTES['paredes, com'].index('# ---------- azulejo'):PARTES['paredes, com'].index('def azulejos')].replace('m = 14; q = np.sort(np.concatenate([np.linspace(-1, 1, m), [-.985, -.965, -.94, .94, .965, .985]]))', 'q = np.array([-1, -.985, -.955, -.90, -.3, .3, .90, .955, .985, 1])'), 'canto:azulejo', 'exec'), globals())
VAZ = 16; AZV = []
def com_celula(me0, v):      # mesma peça, cada variante lendo a sua casa do atlas
    me = me0.copy(); c, l = v % 4, v // 4; co = arr(me0)[0]; li = arr(me0)[1]; uv = np.stack([(c + .5 + co[li, 0] / .1545 * .97) / 4, (l + .5 + co[li, 1] / .1545 * .97) / 4], -1); (me.uv_layers[0] if me.uv_layers else me.uv_layers.new(name='UVMap')).data.foreach_set('uv', uv.astype(np.float32).ravel()); return me
AZV = [com_celula(PC, v) for v in range(VAZ)]; na = 0
def azulejos(faces, tr, falta, troca):
    global na
    for nm, o, d, nn, L, nl in faces:
        nc = int(L // PA) + (1 if L % PA > .03 else 0)
        for i in range(nc):
            w = min(PA, L - i * PA); ex = (w - .003) / .1495
            for j in range(nl):
                if (nm, i, j) in falta: continue
                s = i * PA + w / 2; p = Vector((o[0] + d[0] * s, o[1] + d[1] * s, PA / 2 + j * PA)); X = Vector((d[0], d[1], 0)); N_ = Vector((nn[0], nn[1], 0)); Z = Vector((0, 0, 1)); X = X if X.cross(Z).dot(N_) > 0 else -X; R = Matrix((X, Z, N_)).transposed().to_4x4(); e = .0045; v = int(g.integers(VAZ)); m = Matrix.Translation(p - N_ * (.0035 + g.uniform(-.0006, .0006))) @ R @ T(g.uniform(-.0006, .0006), g.uniform(-.0006, .0006), 0, g.normal() * e, g.normal() * e, g.normal() * .0035) @ Matrix.Diagonal((ex, 1, 1, 1)); cor = troca.get((nm, i, j)) or ('1c4a34' if j == 0 else CREMES[int(g.integers(4))])
                for me in ([com_celula(q, v) for q in TR[tr[(nm, i, j)]]] if (nm, i, j) in tr else [AZV[v]]): q = poe(me, M=m @ (T(g.normal() * .0005, 0, g.uniform(0, .0012), g.normal() * .008, g.normal() * .008, 0) if me not in AZV else Matrix())); q.color = tuple(np.array(lin(cor)) * [*(3 * [g.uniform(.90, 1.04)]), 1]); na += 1
r_ = rnd(3); fal = {('E', 3, 5), ('F', 0, 9), ('E', 30, 2), ('D', 22, 6), ('D', 23, 6), ('E', 47, 8)}; tro = {('E', 2, 0): '2f5d86', ('F', 1, 6): '9fc0c4', ('E', 6, 0): '7a2a1c', ('E', 1, 9): 'cfd8d2', ('F', 10, 9): 'c9d4c4'}
for k in range(34): tro.setdefault((('E', 'D')[k % 2], int(r_.integers(8, 56)), int(r_.integers(0, 10))), ('9fc0c4', 'c9d4c4', 'd8c79a', '2f5d86', 'b7c9b0')[int(r_.integers(5))])
trs = {('E', 4, 8): 0, ('E', 2, 7): 1, ('F', 11, 9): 2}; [trs.setdefault((('E', 'D', 'G')[k % 3], int(r_.integers(6, 50)), int(r_.integers(1, 10))), k % 3) for k in range(16)]
FA = [('E', (0, -.012), (0, -1), (1, 0), 8.68, 10), ('F', (.012, 0), (1, 0), (0, -1), 1.93, 10), ('L', (1.98, -.022), (0, -1), (-1, 0), .155, 10), ('C', (2.0, -.20), (1, 0), (0, -1), .34, 10), ('G', (2.40, 0), (1, 0), (0, -1), 1.73, 10), ('H', (5.18, 0), (1, 0), (0, -1), .50, 10), ('D', (5.7, -.012), (0, -1), (-1, 0), 8.68, 10), ('M', (.02, -8.72), (1, 0), (0, 1), 2.26, 3), ('N', (3.42, -8.72), (1, 0), (0, 1), 2.26, 3)]
azulejos(FA, trs, fal, tro); LIS = malha('listelo', *varre(np.stack([np.linspace(-.0745, .0745, 6), np.zeros(6), np.zeros(6)], -1), np.array([(math.cos(a) * .013, math.sin(a) * .019) for a in np.linspace(0, TAU, 13)[:-1]]), [.90, .985, 1, 1, .985, .90])[:2], [AZU]); LIV = []
for v in range(4): q = com_celula(LIS, v); LIV.append(q)
for nm, o, d, nn, L, nl in FA:
    if nl < 10: continue
    for i in range(int(L // PA) + (L % PA > .05)): q = poe(LIV[i % 4], M=T(o[0] + d[0] * (i + .5) * PA, o[1] + d[1] * (i + .5) * PA, 1.543 + g.normal() * .0008, 0, 0, math.atan2(d[1], d[0]) + g.normal() * .006)); q.color = lin('1f5239')
for M_ in (T(.0, -3.5 * PA - .012, 5.5 * PA, 0, PI / 2, 0) @ T(rz=PI / 2), T(.5 * PA + .012, 0, 9.5 * PA, PI / 2), T(0, -30.5 * PA - .012, 2.5 * PA, 0, PI / 2, 0) @ T(rz=PI / 2)): PE = 'rejunte'; V, F, U = grade(44, 44, lambda a, b: ((a - .5) * .146, (b - .5) * .146, .0015 + .0022 * (np.sin((a + b * .15) * 62) > .1) * (1 + .5 * ondas(np.stack([a, b, a], -1), 20, 3)))); poe(malha('cola', V, F, REJ), M=M_)
# mureta da vitrine por dentro e peitoril de pedra
PE = 'rejunte'
for x0 in (0, 3.40): V, F, U = grade(2, 2, lambda s, t: (x0 + s * 2.3, -8.727 + 0 * s, t * .46)); poe(malha('mureta', V, [q[::-1] for q in F], REJ, U))
for xm in (2.284, 3.416): V, F, U = almofada(.081, .29, .462, .004, 3); poe(malha('topo_da_mureta', V, F, REJ), M=T(xm, -8.835, 0))
# ================================================================ chão, caco por caco
cq = PARTES['paredes, com']; cq = cq[cq.index('from scipy.spatial'):]; cq = cq[:cq.index('poe(malha(\'chao\'')]
cq = cq.replace("m = max(1, int(L_ / .016))", "m = max(1, int(L_ / .030))").replace("((.0020, -.004), (.0021, .0006), (.0027, .0019), (.0042, .0026), (.0075, .0029))", "((.0020, -.002), (.0024, .0014), (.0040, .0025), (.0072, .0029))").replace("range(4) for i in range(n0)] + [tuple(range(o + 4 * n0, o + 5 * n0))]; C += [cor] * (5 * n0)", "range(3) for i in range(n0)] + [tuple(range(o + 3 * n0, o + 4 * n0))]; C += [cor] * (4 * n0)")
cq = cq.replace("vq = caquinhos(-.02, 3.0, -2.9, .02)", "PE = 'chao'; vq = caquinhos(-.04, 5.74, -8.86, .14)").replace("cor = np.array(cs[", "gas = 1 - .18 * math.exp(-((c[0] - 2.85) / .55) ** 2) * (c[1] < -5.2); cor = gas * np.array(cs[")
exec(compile(cq, 'canto:chao', 'exec'), globals()); PE = 'massa_chao'; V, F, U = grade(60, 90, lambda s, t: (s * 6.2 - .25, t * 11.1 - 8.95, -.0004 + .0004 * ondas(np.stack([s * 6, t * 11, 0 * s], -1), 9, 2))); poe(malha('massa_chao', V, F, MCH, U))
# ================================================================ bancas
CX = {t: m for t, m, n in CXL['canto']}
trecho('banca', ('for i, (t, m) in enumerate(CX.items()): caixote(m @ T(0, 0, -.006), sem=200 + i * 60)', ''), ("banca(); caixote(T(.80, -.62, .25, 0, 0, .1), sem=940); caixote(T(.82, -.60, .39, 0, 0, -.08), sem=960); caixote(T(1.42, -.60, .25, 0, 0, -.15), sem=980)", ''), ("forro(CX['maca'], CW - .05, CD - .05, CH - .012, 5); forro(CX['mamao'], CW - .05, CD - .05, CH - .012, 9)", ''))
_cx = caixote; KX = {}
def caixote(M_, w=CW, d=CD, h=CH, sem=0, papel=0):
    global CAP; k = (w, d, h, sem % 4, papel)
    if k not in KX: ant = CAP; CAP = []; _cx(Matrix(), w, d, h, 200 + sem % 4 * 60); papel and forro(T(0, 0, .006), w - .05, d - .05, h - .012, papel); KX[k] = solta(funde('caixote', CAP), 'caixote_forrado' if papel else 'caixote' if w == CW else 'caixote_alto', 2.8, 'madeira'); CAP = ant
    return poe(KX[k], M=M_)
def banca2(M0, n, alta=True, sem=0):
    L = n * .46 + .08; x0 = .36; xc = x0 + L / 2; q = lambda *a: M0 @ T(*a); s = lambda v: sem * 97 + int(v)
    for y, z, a in ((-.80, .555, .33), (-.345, .855, .31))[:2 if alta else 1]:
        for dy in (-.17, .17): tab(L, .045, .038, MAD2, q(xc, y + dy, z - .0205 + math.tan(a) * (dy - .0225)), s(1000 * abs(dy + y)), .006, .003)
    tab(L + .04, .125, .024, VERDE, q(xc, -1.025, .455, PI / 2 - .06, 0, .004), s(501), .005, .004, 14); alta and tab(L + .02, .085, .022, VERDE, q(xc, -.558, .775, PI / 2 - .05), s(502), .005, .003, 14)
    for i in range(3 if n < 4 else 4):
        x = x0 + .025 + i * (L - .05) / (2 if n < 4 else 3)
        for y, h in ((-.985, .49), (-.565, .80 if alta else .52), (-.10, .90))[:3 if alta else 2]: tab(h, .052, .052, MAD2, q(x, y, h / 2, 0, PI / 2, 0), s(x * 100 + h * 9), .008, .003, 6)
        alta and tab(.90, .06, .022, MAD2, q(x + .036, -.54, .20, 0, 0, PI / 2) @ T(rx=PI / 2), s(x * 77), .005, .0015, 6); tab(.48, .05, .022, MAD2, q(x + .036, -.78, .435, 0, 0, PI / 2) @ T(ry=-.33, rx=PI / 2), s(x * 79), .005, .0015, 6)
    if alta: [tab(L - .04, .115, .016, MAD2, q(xc, -.88 + i * .14, .235, 0, 0, .003 * g.normal()), s(520 + i), .004, .003) for i in range(6)]
for i, (m, n, a) in enumerate(((B1, 3, True), (B2, 3, True), (IA, 4, True), (IB, 4, True), (VI, 3, False))): PE = f'banca_{i + 1}'; banca2(m, n, a, i)
PE = 'banca_3'; tab(1.95, .17, .022, MAD2, T(2.88, -4.05, 1.045), 871, .005, .004, 14); [tab(.19, .045, .045, MAD2, T(x, -4.05, .95, 0, PI / 2, 0), 875 + i, .006) for i, x in enumerate((2.02, 2.88, 3.74))]
k = 0
for z, L in CXL.items():
    for t, m, n in L: caixote(m @ T(0, 0, -.006), sem=k, papel=5 if t in ('maca', 'mamao', 'pera') and z != 'vitrine' else 0); k += 1
for m in (T(.80, -.62, .2375, 0, 0, .1), T(1.42, -.60, .2375, 0, 0, -.15), IA @ T(.9, -.6, .2375, 0, 0, .06), IA @ T(1.5, -.62, .2375, 0, 0, -.1), IB @ T(1.2, -.6, .2375, 0, 0, .1), B2 @ T(.75, -.6, .2375, 0, 0, .05), B2 @ T(1.4, -.6, .2375, 0, 0, -.06)): caixote(m, sem=k); k += 1
def pilha(x, y, n, rz=0, s=0):      # caixotes vazios, um em cima do outro
    for i in range(n): caixote(T(x + g.normal() * .006, y + g.normal() * .006, .006 - .010 + i * (CH - .002), 0, 0, rz + g.normal() * .05), sem=s + i)
pilha(.30, -6.72, 6, PI / 2, 1); pilha(.27, -2.62, 5, PI / 2 + .04, 2); pilha(.28, -2.08, 3, PI / 2 - .05, 3)
# ================================================================ mercadoria assentada pela física
TOPO, TPZ, CONT_ = {}, {}, {}; CHAO_OK = {'laranja': 2, 'limao': 2, 'tomate': 1, 'maca': 1, 'cebola': 1, 'batata': 1, 'mexerica': 1}
CASA = {t: [] for t in TAM}; [CASA.setdefault(t, []).append(m.translation) for L in CXL.values() for t, m, n in L]; [CASA.setdefault(t, []).append(Vector((x, y, h))) for x, y, r, h, t, n in SAC.values()]
def dentro(m, p): q = m.inverted() @ p; return abs(q.x) < CW / 2 + .05 and -CD / 2 - .16 < q.y < CD / 2 + .04 and q.z > 0
TODOS = [(t, m) for L in CXL.values() for t, m, n in L]
for zona in list(CXL):
    f = f'{TMP}solta_{zona}.json'
    if not os.path.exists(f): print('falta', zona); continue
    for t, v, m in json.load(open(f)):
        m = Matrix([m[i * 4:i * 4 + 4] for i in range(4)]); p = m.translation.copy()
        if p.z < -.05 or not (0 < p.x < 5.7 and -8.68 < p.y < 0): continue
        if p.z < .09 and t not in ('mamao', 'melancia', 'abobora'):
            CONT_[t] = CONT_.get(t, 0) + 1
            if CONT_[t] > CHAO_OK.get(t, 0): continue
        elif zona == 'monte' or zona == 'sacos':
            if zona == 'sacos' and min(math.hypot(p.x - x, p.y - y) for x, y, r, h, a, n in SAC.values()) > .27: continue
        else:
            lo = [mm.inverted() @ p for mm in planta.b1b + planta.b2b + planta.iab + planta.ibb + planta.vib]; hi = [mm.inverted() @ p for mm in planta.b1a + planta.b2a + planta.iaa + planta.iba]
            if any(abs(q.x) < CW / 2 + .06 and CD / 2 - .045 < q.y < CD / 2 + .20 and q.z > .06 for q in lo) and not any(abs(q.x) < CW / 2 + .02 and q.y > -CD / 2 + .012 and q.z > -.02 for q in hi): continue      # caiu entre um degrau e outro
            em = [a for a, mm in TODOS if dentro(mm, p)]
            if not em or (t not in em and (t in ('mamao', 'manga', 'abacate', 'berinjela', 'cenoura', 'pepino', 'repolho', 'alface', 'couve', 'cheiro', 'doce', 'pera') or rnd(int(abs(p.x * 1e5))).random() < .5)): continue
        if t in ('cenoura', 'pepino', 'berinjela') and (abs((m.to_3x3() @ Vector((0, 0, 1))).normalized().z) > (.42 if t == 'cenoura' else .70) or (t == 'cenoura' and p.z > .74)): continue
        if t == 'repolho' and p.z > .80: continue
        me = m_melancia(v) if t == 'melancia' else fruta(t, v); q = poe(me, M=m @ T(s=.976)); TOPO.setdefault(t, []).append(p); TPZ.setdefault((zona, t), []).append(q)
for j, (x, y) in enumerate(((.12, .085), (.125, -.075), (-.02, .11))): q = poe(fruta('repolho', j), M=CXL['esquerda'][0][1] @ T(x, y, .098, .1 - j * .12, .08 * j - .1, j * 2.)); TPZ.setdefault(('esquerda', 'repolho'), []).append(q)
print({f'{z}:{t}': len(q) for (z, t), q in TPZ.items()}, flush=True)
# folha presa na própria fruta: se o jogador pega a laranja, a folha vai junto
FO = [(lambda q: malha('folha', q[0], q[1], M['folha'], q[2]))(folha(g.uniform(.07, .105), g.uniform(.030, .042), i, g.uniform(.2, .9), nx=8, ny=12)) for i in range(6)]; FS = [(lambda q: malha('folhaseca', q[0], q[1], M['folhaseca'], q[2]))(folha(.08, .036, i + 9, 1.3, .007, nx=8, ny=12)) for i in range(3)]; RAMO = malha('ramo', *talo((0, 0, 0), (0, 0, 1), .035, .0016, sem=2)[:2], M['talo']); FC_ = {}
def com_folha(t, v, alt):
    global CAP
    if (t, v) not in FC_:
        r = rnd(v + 5); b = It(fruta(t, v), Matrix()); L = [b, It(RAMO, T(0, 0, alt - .003))]; L += [It(FO[int(r.integers(6))], T(0, 0, alt + .006 + q * .010, r.normal() * .3, -.35 - r.random() * .4, q * 2.3 + r.normal() * .3)) for q in range(3)]; me = funde(f'{t}_folha_{v}', L); me['n_casca'] = b.me.get('n_casca', 0); FC_[(t, v)] = solta(me, t, MASSA.get(t, .15), 'fruta')
    return FC_[(t, v)]
for (z, t), L in TPZ.items():
    if t not in ('laranja', 'limao', 'goiaba', 'manga', 'mexerica', 'siciliano', 'maca', 'pera'): continue
    alt = {'limao': .028, 'siciliano': .032, 'manga': .056, 'mexerica': .026, 'pera': .05}.get(t, .034); h = sorted(L, key=lambda q: -q.M.translation.z)[:max(8, len(L) // 3)]; h = [q for q in h if (q.M.to_3x3() @ Vector((0, 0, 1))).z > .45][:9]
    for i, q in enumerate(h): q.me = com_folha(t, i % 4, alt)
def sinal(i, zona, t, dx, dz, a, dy=.125):
    if (zona, t) not in TPZ: return
    m = next(m for tt, m, n in CXL[zona] if tt == t); z = np.percentile([q.M.translation.z for q in TPZ[(zona, t)]], 88); r = m.to_euler().z; SG.append((i, T(m.translation.x, m.translation.y, z + dz, 0, 0, r) @ T(dx, dy, 0, -.16, a * .8, a)))
SG = []
for i, z, t, dx, a in ((0, 'canto', 'laranja', .07, .10), (1, 'canto', 'limao', -.10, -.10), (2, 'canto', 'tomate', .05, .07), (3, 'canto', 'maca', .10, -.09), (4, 'canto', 'manga', -.09, .08), (5, 'canto', 'goiaba', .06, -.07), (10, 'ilha_frente', 'pim_verm', .05, .09), (11, 'ilha_frente', 'cenoura', -.06, -.06), (12, 'ilha_frente', 'berinjela', .07, .1), (10, 'ilha_frente', 'pim_amar', -.04, -.08), (13, 'ilha_frente', 'mexerica', .06, .07), (14, 'ilha_frente', 'siciliano', -.07, -.1), (15, 'ilha_frente', 'pera', .05, .05), (16, 'ilha_frente', 'maracuja', -.05, -.07), (17, 'ilha_fundo', 'chuchu', .05, .09), (18, 'ilha_fundo', 'beterraba', -.06, -.06), (19, 'ilha_fundo', 'pepino', .07, .1), (20, 'ilha_fundo', 'abacate', -.04, -.08), (21, 'ilha_fundo', 'roxa', .06, .07), (22, 'ilha_fundo', 'batata', -.05, .06), (23, 'ilha_fundo', 'doce', -.07, -.1), (24, 'esquerda', 'repolho', .05, .09), (25, 'esquerda', 'alface', -.05, -.07), (26, 'esquerda', 'couve', .06, .07), (27, 'esquerda', 'cheiro', -.06, -.08)): sinal(i, z, t, dx, .115, a)
# chão: folha, casca, melancia, abacaxi
PE = 'folhas_no_chao'
for i in range(46): x, y = g.uniform(.45, 5.2), g.uniform(-8.2, -.95); y > -1.4 and x > 1.9 or (1.95 < x < 3.85 and -5.05 < y < -3.0) or poe((FO + FS)[int(g.integers(9))], M=T(x, y, .008, g.normal() * .15, .10, g.uniform(0, TAU)))
poe(m_melancia(0), M=T(1.38, -1.21, .146, 1.35, .2, .5)); poe(m_melancia(1, True), M=T(1.245, -1.475, .118, 1.05, 0, -.30)); AB = [m_abacaxi(i) for i in range(3)]; ca = T(1.72, -1.20, .012, 0, 0, -.18); caixote(ca, .34, .30, .19, 900)
for i, (x, y, a, b) in enumerate(((-.085, -.06, .16, .10), (.08, -.065, .20, -.12), (-.075, .07, -.10, .16), (.085, .065, -.06, -.14))): poe(AB[i % 3], M=ca @ T(x, y, .1035, a, b, i * 1.9))
for i, x in enumerate((2.10, 2.30, 3.22, 3.44, 3.66)): poe(AB[i % 3], M=T(x, -4.05 + g.normal() * .008, 1.1405, g.normal() * .03, g.normal() * .03, i * 1.3))
SAC = {k: v[:4] for k, v in SAC.items()}; PE = 'sacos'; trecho('sacos de jut', ('bola(f, 260, 150)', 'bola(f, 128, 76)')); PE = 'varao'; trecho('varão, gancho', ('pass', 'pass') if False else ("poe(m_cacho(1, 9)", "poe(m_cacho(1, 9)")); poe(m_cacho(2, 8), M=T(.52, -5.88, 2.36, .03, .04, 2.2)); corda([(.52, -5.88, 2.45), (.52, -5.88, 2.58), (.53, -5.90, 2.74)], .006)
# ================================================================ luz: uma estrela quente, o resto fraco
PE = 'luminaria'; trecho('luminária ba', ("luz('POINT', 'lampada'", "0 and luz('POINT', 'lampada'"), ("luz('AREA', 'rua'", "0 and luz('AREA', 'rua'"), ("luz('AREA', 'tubo_velho'", "0 and luz('AREA', 'tubo_velho'"))
LUZ.append(dict(nome='banca_quente', tipo='PointLight', p=(LX, LY, LZ + .052), lm=1150, k=2700, cor=(1, .70, .42), raio=.024, mat='luminaria', nota='a estrela'))
def cupula(x, y, z, lm, k, cor, nome):
    global LX, LY, LZ, PE; PE = nome; LX, LY, LZ = x, y, z; m = T(x, y, z, .02, -.015); q = torno(pf, 60); poe(malha('cupula', q[0], q[1], ESM), M=m); q = torno([(max(a - .0022, .001), b - .0016) for a, b in pf], 60); poe(malha('cupula_dentro', q[0], q[1], ESB), M=m); q = torno([(0, .20), (.012, .198), (.020, .185), (.021, .150), (.017, .146), (.017, .085), (.014, .08)], 28); poe(malha('bocal', q[0], q[1], PRETO), M=T(x, y, z)); tubo([(x, y, z + .19), (x + .004, y, (z + PD) / 2), (x - .002, y, PD)], .0034, PRETO); q = torno(curvo([(.0135, .085), (.015, .07), (.026, .045), (.031, .022), (.026, .002), (.012, -.008), (0, -.010)], 5), 28); poe(malha('bulbo', q[0], q[1], BUL), M=T(x, y, z + .032)).pe = 'aceso_' + nome; LUZ.append(dict(nome=nome, tipo='PointLight', p=(x, y, z + .052), lm=lm, k=k, cor=cor, raio=.024, mat=nome, nota=''))
for q in ITENS: q.pe = 'aceso_banca' if q.me.name.startswith('bulbo') else q.pe
cupula(2.95, -4.05, 2.02, 1500, 2700, (1, .70, .42), 'ilha'); cupula(4.72, -7.78, 1.98, 800, 2400, (1, .64, .34), 'vitrine')
def calha(x, y, lm, k, cor, nome, acesa=1):
    global PE; PE = 'calhas'; L = 1.22; V, F, U = varre([(x, y - L / 2, PD - .10), (x, y - L / 2 + .02, PD - .10), (x, y + L / 2 - .02, PD - .10), (x, y + L / 2, PD - .10)], np.array([(-.05, .012), (-.045, .03), (.045, .03), (.05, .012), (.047, .010), (.04, .024), (-.04, .024), (-.047, .010)]) * (1, -1), [.97, 1, 1, .97]); poe(malha('calha', V, F, ESB, U)); [tubo([(x, y + s * .45, PD - .07), (x, y + s * .45, PD)], .003, FERRO, 2, 6) for s in (-1, 1)]
    for s in (-1, 1): PE = f'aceso_{nome}' if acesa == 1 or (acesa == .5 and s < 0) else 'calhas'; tubo([(x + s * .022, y - L / 2 + .03, PD - .102), (x + s * .022, y, PD - .102), (x + s * .022, y + L / 2 - .03, PD - .102)], .0125, TUBO if PE != 'calhas' else ESB, 2, 14)
    acesa and LUZ.append(dict(nome=nome, tipo='RectLight', p=(x, y, PD - .125), lm=lm, k=k, cor=cor, tam=(.08, 1.15), mat=nome, nota='tubo velho'))
n = Nos('tubo_aceso'); n.b.inputs['Emission Color'].default_value = (.80, 1, .90, 1); TUBO = n.fim((.9, .95, .9, 1), .3, Emission_Strength=14.)
calha(4.35, -3.75, 950, 4100, (.84, 1., .90), 'tubo_da_estante', .5); calha(1.35, -6.9, 300, 4100, (.78, 1., .88), 'tubo_da_frente', .5)
# ================================================================ balcão e o que vive em cima
PE = 'balcao'; trecho('balcão: almof', ("balanca(T(2.335, -1.03, Z0, 0, 0, -.22))", "S_('balanca', 9.5, 'metal', balanca, T(2.335, -1.03, Z0, 0, 0, -.22))"), ("caderno(MC)", "S_('caderno', .25, 'papel', caderno, MC)"), ("calculadora(T(2.415, -1.265, Z0, 0, 0, -.30))", "S_('calculadora', .12, 'plastico', calculadora, T(2.415, -1.265, Z0, 0, 0, -.30))"), ("baleiro(T(2.095, -.915, Z0, 0, 0, .3))", "S_('baleiro', 1.3, 'vidro', baleiro, T(2.076, -1.03, Z0, 0, 0, .3))"), ("garrafa(T(2.52, -.915, Z0, 0, 0, 2.6))", "S_('garrafa_termica', .9, 'metal', garrafa_t, T(2.52, -.915, Z0, 0, 0, 2.6))"), ("def garrafa(M_)", "def garrafa_t(M_)"))
for x0 in (-.03, 3.37): V, F, U = almofada(2.36, .20, .026, .009, 5); poe(malha('peitoril', V, F, PED), M=T(x0 + 1.18, -8.795, .4515))
CHAPA = metal('chapa', '8f9088', .42, .35); PE = 'balcao'
def rodape(x0, x1, y): V, F, U = grade(90, 14, lambda s, t: (x0 + (x1 - x0) * s, y - .003 - .004 * np.abs(ondas(np.stack([s * 9, t * 2, 0 * s], -1), 3.2, 4)) - .010 * np.exp(-((s - .33) / .05) ** 2 - ((t - .5) / .35) ** 2) * -1, .012 + t * .17)); poe(malha('chapa', V, F, CHAPA, U))
rodape(1.99, 3.70, BY0 - .010); [poe(PREGO, M=T(2.02 + i * .165, BY0 - .015, z, PI / 2, s=1.5)) for i in range(11) for z in (.03, .165)]
def arame(M_):      # expositor de salgadinho pendurado na frente do balcão
    f = lambda *p: tuple(M_ @ Vector(p))
    for z in (0, .30, .60): tubo([f(-.30, -.13, z + .05), f(0, -.135, z + .05), f(.30, -.13, z + .05)], .0028, ACO, 2, 6); tubo([f(-.30, -.13, z), f(0, -.13, z), f(.30, -.13, z)], .0028, ACO, 2, 6); [tubo([f(x, -.004, z), f(x, -.13, z), f(x, -.131, z + .05)], .0018, ACO, 2, 5) for x in np.linspace(-.30, .30, 9)]
    for x in (-.30, .30): tubo([f(x, 0, -.02), f(x, 0, .4), f(x, 0, .74)], .004, ACO, 2, 7)
AM = T(3.20, BY0 - .022, .12); arame(AM); FP = {}
def prod(id_, v=0):
    if (id_, v) not in FP: n_, kg, fz = PROD[id_]; FP[(id_, v)] = solta(fz(f'P_{id_}_{v}', v), id_, kg, {'saco': 'saco'}.get(id_, 'embalagem'))
    return FP[(id_, v)]
for z in (0, .30, .60): [poe(prod('salgadinho', int(g.integers(2))), M=AM @ T(-.195 + i * .195, -.036 - k * .058, z + .0035, -.06 + g.normal() * .03, g.normal() * .05, g.normal() * .06)) for i in range(3) for k in range(2) if g.random() > .16]
def maquininha(M_): bloco(.078, .165, .030, .010, PRETO, M_ @ T(rx=.12, z=.012)); m = M_ @ T(rx=.12, z=.012); bloco(.058, .042, .002, .0009, plano('tela_maq', '9fc4b0', .10), m @ T(0, .042, .0295)); [bloco(.0135, .0095, .004, .0018, CREME if j < 3 else plano('tecla_v', '2f8a4a', .3) if i == 2 else VERM, m @ T((i - 1) * .019, .004 - j * .0145, .0285), s=3) for i in range(3) for j in range(4)]; V, F, U = grade(8, 10, lambda s, t: ((s - .5) * .055, .085 + .055 * t - .018 * t * t, .034 + .05 * t - .04 * t * t)); poe(malha('cupom', V, F, imagem('nota', 'nota.png', .85, .1, .2), U), M=m)
S_('maquininha', .38, 'plastico', maquininha, T(2.72, -1.20, Z0, 0, 0, .25))
def monitor(M_): bloco(.20, .15, .012, .005, PRETO, M_); tubo([tuple(M_ @ Vector(p)) for p in ((0, .02, .01), (0, .03, .07), (0, .02, .13))], .014, PRETO, 4, 14); m = M_ @ T(0, 0, .235, -PI / 2 + .12); bloco(.40, .265, .030, .010, PRETO, m @ T(z=-.015)); bloco(.372, .232, .0022, .001, plano('tela_mon', '1a2a30', .08), m @ T(0, .004, .0142)); bloco(.17, .13, .03, .012, PRETO, m @ T(z=-.040))
S_('monitor', 3.1, 'eletronico', monitor, T(3.12, -.98, Z0, 0, 0, PI + .16))
BARRO_V = plano('ceramica', '8a4a2a', .7, .0010); TERRA = plano('terra', '2a1c12', .95, .003); n = Nos('espada'); u = n.coord('UV'); w = n.faixa(n.mat('SINE', n.mat('ADD', n.mat('MULTIPLY', n.eixo(u, 1), 60), n.mat('MULTIPLY', n.ruido(20, n.por_peca()), 7))), -.2, .5); bd = n.faixa(n.mat('ABSOLUTE', n.mat('SUBTRACT', n.eixo(u, 0), .5)), .40, .44); ESPADA = n.fim(n.mist(n.mist(lin('17331c'), lin('5f7a4a'), w), lin('b8b04a'), bd), .32, None)
def vaso(M_, r=.10, h=.17, tipo=0, sem=0):
    G = rnd(sem + 3); q = torno(curvo([(0, .001), (r * .66, 0), (r * .70, .006), (r * .92, h * .80), (r * 1.0, h * .81), (r * 1.03, h * .86), (r * 1.03, h * .98), (r * .98, h), (r * .92, h * .97), (r * .90, h * .84)], 4), 56); poe(malha('vaso', q[0], q[1], BARRO_V, q[2]), M=M_); V, F, U = grade(20, 20, lambda s, t: (r * .91 * np.sqrt(s) * np.cos(t * TAU), r * .91 * np.sqrt(s) * np.sin(t * TAU), h * .86 + .004 * ondas(np.stack([s * np.cos(t * TAU), s * np.sin(t * TAU), 0 * s], -1), 14, sem))); poe(malha('terra', V, F, TERRA, U), M=M_)
    if tipo == 0:
        for i in range(13): l = G.uniform(.28, .52) * r / .12; V, F, U = folha(l, .055 * r / .12, i, G.uniform(-.25, .25), .002, .35, 6, 16); a = G.uniform(0, TAU); d = G.uniform(0, r * .55); poe(malha('espada', V, F, ESPADA, U), M=M_ @ T(d * math.cos(a), d * math.sin(a), h * .84, 0, -PI / 2 + G.uniform(.02, .22), a))
    else:
        for i in range(11):
            a = G.uniform(0, TAU); inc = G.uniform(.1, .7); H = G.uniform(.10, .22) * r / .10; t = np.linspace(0, 1, 7)[:, None]; P = np.array([.2 * r * math.cos(a), .2 * r * math.sin(a), h * .84]) + np.array([math.cos(a) * inc, math.sin(a) * inc, 1]) * H * t; V, F, U = varre(P, circ(.0018, 6)); poe(malha('galho', V, F, M['talo'], U, np.tile((.16, .28, .08), (len(V), 1))), M=M_)
            for q in range(2, 7):
                for s in (0, PI): poe(FH[int(G.integers(3))], M=M_ @ Matrix.Translation(P[q]) @ T(0, 0, 0, G.normal() * .3, -.25 + G.normal() * .3, q * 1.6 + s + G.normal() * .3))
            if tipo == 2 and i % 2: poe(PIMM, M=M_ @ Matrix.Translation(P[4]) @ T(0, 0, 0, 0, 1.3, G.uniform(0, 6), .55))
FH = [(lambda q: malha('manjericao', q[0], q[1], M['cheiro'], q[2]))(folha(.042, .026, i, .7, .002, .4, 6, 8)) for i in range(3)]; PIMM = _fr('pimenta', 1)
S_('vaso_pimenta', 1.4, 'ceramica', vaso, T(3.52, -1.08, Z0, 0, 0, .3), .075, .125, 2, 4)
for i, (x, y, z, r, h, tp) in enumerate(((2.62, -4.05, 1.056, .085, .14, 1), (2.90, -4.05, 1.056, .085, .14, 2), (1.72, -6.52, .004, .16, .27, 0), (1.40, -6.98, .004, .135, .22, 1), (3.80, -5.82, .004, .15, .25, 0), (5.30, -8.79, .478, .082, .14, 0), (2.05, -8.79, .478, .075, .125, 1), (3.70, -8.79, .478, .075, .125, 2))): S_(f'vaso_{i + 1}', round(2.2 * (r / .1) ** 3, 1), 'ceramica', vaso, T(x, y, z, 0, 0, i * 1.1), r, h, tp, i)
# ================================================================ parede e cartaz
PE = 'miudezas'; trecho('na parede: ca', ("radio(T(2.60, -.10, 1.667, 0, 0, .10)); PF", "S_('radio', 2.4, 'madeira', radio, T(2.60, -.10, 1.667, 0, 0, .10)); PF"))
i = PARTES['cartazes de '].index("cartaz(6,"); PARTES['cartazes de '] = PARTES['cartazes de '].replace("for i, t, dx, dz, a in", "for i, t, dx, dz, a in () and").replace("grade(24, 16, f)", "grade(16, 12, f)").replace("c = 25; bd = list(range(25)) + [j * c + 24 for j in range(1, 17)] + [16 * c + k for k in range(23, -1, -1)] + [j * c for j in range(15, 0, -1)]", "c = 17; bd = list(range(17)) + [j * c + 16 for j in range(1, 13)] + [12 * c + k for k in range(15, -1, -1)] + [j * c for j in range(11, 0, -1)]")
trecho('cartazes de ', ("cartaz(6, CX['mamao'] @ T(.08, -.228, .072, -.02, .05), .16, .110, False)", "0"), ("for i in range(16): a = rnd(i)", "PE = 'folhas_no_chao'\nfor i in range(16): a = rnd(i)"), ("corda([(1.02, -1.62", "0 and corda([(1.02, -1.62"), ("poe(malha('teto'", "0 and poe(malha('teto'"), ("poe(malha('lado'", "0 and poe(malha('lado'"), ("poe(malha('tras'", "0 and poe(malha('tras'"))
def cz(i, M0, **k): S_(f'cartaz_{len(CZ) + 1}', .03, 'papelao', lambda m: cartaz(i, m, **k), M0); CZ.append(i)
CZ = []; [cz(i, m) for i, m in SG]; cz(6, CX['mamao'] @ T(.08, -.228, .072, -.02, .05), w=.16, h=.110, vara=False); cz(28, T(4.40, -7.40, .40, -.12, .04, PI - .12), w=.26, h=.178, vara=False); cz(29, T(.46, -4.50, .36, -.12, .05, PI / 2), w=.17, h=.117, vara=False)
# ================================================================ estante da mercearia
MW = T(5.695, -1.86, 0, 0, 0, -PI / 2); ET = json.load(open(TMP + 'etiquetas.json')); YN = [.10, .50, .88, 1.24, 1.58]; PE = 'estante'; LE = 4.10; DE = .40
for i in range(5): tab(2.06, DE, .024, MAD2, MW @ T(i * 1.025 + (.012 if i == 0 else -.012 if i == 4 else 0), -DE / 2, 1.03, 0, PI / 2, 0) @ T(rz=0), 1200 + i, .004, .002, 8)
for z in YN + [2.02]: [tab(1.0, DE - .01, .020, MAD2, MW @ T(.5125 + i * 1.025, -DE / 2, z - .011, g.normal() * .004, g.normal() * .003), int(1300 + z * 100 + i), .003, .004, 8) for i in range(4)]
[tab(4.10, .15, .012, MAD2, MW @ T(2.05, -.010, .10 + i * .155, PI / 2), 1400 + i, .002, .002, 12) for i in range(13)]; tab(4.14, .07, .018, VERDE, MW @ T(2.05, -DE - .006, 2.03, PI / 2), 1450, .005, .003, 16); tab(4.12, .09, .018, VERDE, MW @ T(2.05, -DE + .01, .045, PI / 2), 1451, .005, .003, 16)
SEC = [['arroz_5kg:3:1', 'acucar_5kg:4:1', 'refrigerante_2l:8:1', 'papel_higienico:3:1:1'], ['feijao_kg:7:1:4', 'farinha_trigo_kg:8:2', 'sabao_po_kg:5:1:4', 'agua_sanitaria:10:1:3'], ['cafe_po_500:8:1:4', 'macarrao_500:9:1:4', 'detergente:13:1:3', 'amaciante_2l:7:1:2'], ['extrato_tomate:12:2:3', 'oleo_900:11:1:3', 'sabao_barra:4:5', 'multiuso:12:1:3'], ['biscoito_maisena:5:6:3', 'biscoito_recheado:4:6:3', 'pao_de_forma:3:3:2', 'ovos_duzia:3:5']]; NET = 0; n = Nos('etiqueta'); ETM = n.fim(n.img(TMP + 'etiquetas.png')[0], .5, None)
def etiq(id_, M_, w=.075): a = ET[id_]; V, F, U = grade(4, 3, lambda s, t: ((s - .5) * w, -.0035 * np.sin(PI * t) - .0008, (t - .5) * .034)); poe(malha('etiqueta', V, F, ETM, U * (a[2] - a[0], a[3] - a[1]) + (a[0], a[1])), M=M_)
for l, linha in enumerate(SEC):
    for c, q in enumerate(linha):
        q = q.split(':'); id_, nf, pi_ = q[0], int(q[1]), int(q[2]); fl = int(q[3]) if len(q) > 3 else 2; mv = arr(prod(id_, 0))[0]; w_, d_, h_ = np.ptp(mv[:, 0]), np.ptp(mv[:, 1]), np.ptp(mv[:, 2]); fl = min(fl, int((DE - .03) / (d_ + .008))); lu = .96; nf = min(nf, int(lu / (w_ + .002))); st = lu / nf; vn = 2 if id_ in ('refrigerante_2l',) else 2 if id_ in ('feijao_kg', 'arroz_5kg', 'acucar_5kg', 'papel_higienico', 'pao_de_forma') else 1; PE = 'etiquetas'; etiq(id_, MW @ T(c * 1.025 + .16, -DE - .004, YN[l] - .016, .10, 0, g.normal() * .03))
        for i in range(nf):
            tira = g.random(); prof = 1 if tira < .16 else 0; topo = pi_ - (int(g.integers(1, 3)) if pi_ > 1 and g.random() < .4 else 0)
            for a in range(prof, fl):
                for b in range(max(1, topo) if a == prof else pi_): fo = max(0, st - w_); m = MW @ T(c * 1.025 + .5125 + (i - (nf - 1) / 2) * st + g.uniform(-.25, .25) * min(fo, .02), -DE + .012 + d_ / 2 + a * (d_ + .008) + g.uniform(0, .006), YN[l] + b * (h_ + .0006), 0, 0, g.uniform(-1, 1) * min(.085, .6 * fo / d_ + .012)); poe(prod(id_, int(g.integers(vn))), M=m)
for i in range(5): poe(prod('papel_higienico', i % 2), M=MW @ T(.25 + i * .33, -.22, 2.022, 0, 0, g.normal() * .08))
for i in range(4): poe(prod('sabao_po_kg', 0), M=MW @ T(2.35 + i * .20, -.20, 2.022, 0, 0, g.normal() * .06))
[poe(prod('papel_higienico', i % 2), M=MW @ T(3.45 + i * .33, -.22, 2.022, 0, 0, g.normal() * .08)) for i in range(2)]
# ================================================================ geladeira de bebida: chapa amassada, borracha, vidro suado
MG = T(.012, -3.62, 0, 0, 0, PI / 2); PE = 'geladeira'; GW, GD, GH = 1.28, .64, 1.98; CREG = esmalte('esmalte_geladeira', 'd6ceb2', 'c8be9e', .30, '6b3a1c', .26); BRA = plano('forro_branco', 'dfe3df', .35); LETG = imagem('letreiro_geladeira', 'geladeira.png', .3, 0, .3); n = Nos('letreiro_aceso'); c = n.img(TMP + 'geladeira.png')[0]; LETG = n.fim(c, .3, None, Emission_Color=c, Emission_Strength=1.2)
def chapa(w, d, h, r, M_, sem=0, mt=None):      # caixa de chapa com amassado
    V, F, U = almofada(w, d, h, r, 5); me = bpy.data.meshes.new('t'); me.from_pydata([tuple(v) for v in V], [], F); b = bmesh.new(); b.from_mesh(me); bmesh.ops.subdivide_edges(b, edges=[e for e in b.edges if e.calc_length() > .12], cuts=7, use_grid_fill=True); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4]); b.to_mesh(me); b.free(); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); co += (ondas(co, 5, sem) * .0022)[:, None] * np.sign(co - co.mean(0)) * (np.abs(co - co.mean(0)) > np.array([w, d, h]) * .45); me.vertices.foreach_set('co', co.ravel()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(mt or CREG); return poe(me, M=M_)
import bmesh
chapa(.05, GD, GH - .16, .014, MG @ T(-GW / 2 + .025, -GD / 2, .16), 1); chapa(.05, GD, GH - .16, .014, MG @ T(GW / 2 - .025, -GD / 2, .16), 2); chapa(GW, GD + .02, .27, .030, MG @ T(0, -GD / 2 - .01, GH - .27), 3); chapa(GW, GD, .18, .016, MG @ T(0, -GD / 2, .03), 4); [bloco(.06, .06, .03, .006, PRETO, MG @ T(sx * (GW / 2 - .06), y, 0)) for sx in (-1, 1) for y in (-.08, -GD + .08)]
bloco(GW - .09, .03, GH - .42, .006, BRA, MG @ T(0, -.03, .20)); bloco(GW - .09, GD - .08, .012, .004, BRA, MG @ T(0, -GD / 2 + .02, .205)); [bloco(.012, GD - .08, GH - .46, .004, BRA, MG @ T(s * (GW / 2 - .056), -GD / 2 + .02, .21)) for s in (-1, 1)]; [tab(GW - .16, .013, .010, PRETO, MG @ T(0, -GD - .004, .055 + i * .018, .5), 1500 + i, .003, .0008, 6) for i in range(7)]
V, F, U = grade(20, 4, lambda s, t: ((s - .5) * (GW - .10), -.006 * np.sin(PI * s) - .002, (t - .5) * .185)); PE = 'aceso_letreiro'; poe(malha('letreiro', V, F, LETG, U), M=MG @ T(0, -GD - .022, GH - .135)); PE = 'geladeira'; bloco(GW - .06, .010, .215, .004, PRETO, MG @ T(0, -GD - .018, GH - .243))
NG = [.225, .60, .95, 1.27]; FG = [['agua_500', 'agua_500'], ['cerveja_lata', 'refrigerante_lata'], ['refrigerante_lata', 'cerveja_600'], ['leite_litro', 'margarina_250']]
for z in NG[1:]: [tubo([tuple(MG @ Vector((x, -.05, z))), tuple(MG @ Vector((x, -.3, z))), tuple(MG @ Vector((x, -GD + .085, z)))], .0022, ACO, 2, 6) for x in np.linspace(-GW / 2 + .07, GW / 2 - .07, 30)]; [tubo([tuple(MG @ Vector((-GW / 2 + .06, y, z - .004))), tuple(MG @ Vector((0, y, z - .004))), tuple(MG @ Vector((GW / 2 - .06, y, z - .004)))], .0032, ACO, 2, 6) for y in (-.09, -.30, -GD + .09)]
for z, par in zip(NG, FG):
    for lado, id_ in enumerate(par):
        mv = arr(prod(id_, 0))[0]; w_, d_, h_ = np.ptp(mv[:, 0]), np.ptp(mv[:, 1]), np.ptp(mv[:, 2]); nf = int(.55 / (w_ + .005)); fl = int((GD - .17) / (d_ + .006)); pi_ = max(1, min(3, int((.31 if z < 1.2 else .37) / (h_ + .001)))) if h_ < .14 else 1; PE = 'etiquetas'; etiq(id_, MG @ T((lado - .5) * .59 - .16, -GD + .074, z - .012 if z > .3 else z + .02, 0, 0, 0))
        for i in range(nf):
            pr_ = int(g.random() < .22) + int(g.random() < .06)
            for a in range(pr_, fl): [poe(prod(id_, int(g.integers(2)) if id_ == 'refrigerante_lata' else 0), M=MG @ T((lado - .5) * .59 + (i - (nf - 1) / 2) * (.56 / nf) + g.normal() * .0008, -GD + .10 + d_ / 2 + a * (d_ + .006), z + (.0028 if z > .3 else -.0072) + b * (h_ + .0006), 0, 0, g.normal() * (.35 if abs(w_ - d_) < .004 and h_ < .14 else .03))) for b in range(pi_ if g.random() > .25 or pi_ == 1 or a > pr_ else pi_ - 1)]
VF = Nos('vidro_frio'); q = VF.img(TMP + 'frio.png'); VF.b.inputs['Alpha'].default_value = .2; VF.liga(q[1], VF.b.inputs['Alpha']); VFR = VF.fim(q[0], .08)
def porta_g(M_, s):      # moldura com pivô na beira de fora; s = +1 abre para a direita
    w, h = GW / 2 - .012, GH - .27 - .215; f = lambda x, z: M_ @ T(s * x, 0, z)
    for x, z, l, a in ((.022, h / 2, h, PI / 2), (w - .022, h / 2, h, PI / 2), (w / 2, .022, w, 0), (w / 2, h - .022, w, 0)): tab(l, .044, .034, PRETO, f(x, z) @ T(ry=a) @ T(rx=PI / 2), int(900 + x * 100 + z * 10), .007, 0, 6); tab(l - .02, .018, .012, BORR, f(x, z) @ T(0, .021, 0) @ T(ry=a) @ T(rx=PI / 2), 950, .004, .0004, 6)
    tubo([tuple(f(w - .022, z) @ Vector((0, y, 0))) for z, y in ((h * .36, -.018), (h * .37, -.045), (h * .5, -.050), (h * .63, -.045), (h * .64, -.018))], .008, ACO, 6, 12)
def vidro_g(M_, s): w, h = GW / 2 - .012, GH - .27 - .215; V, F, U = almofada(w - .07, h - .07, .005, .001, 3); poe(malha('vidro', V, F, VFR, V[:, :2] / (w, h) + .5), M=M_ @ T(s * w / 2, 0, h / 2, PI / 2) @ T(z=-.0025))
for i, s in ((1, 1), (2, -1)): m0 = MG @ T(-s * (GW / 2 - .004), -GD - .020, .213); X_(f'porta_geladeira_{i}', porta_g, m0, -88 * s, s); X_(f'vidro_porta_geladeira_{i}', vidro_g, m0, -88 * s, s)
LUZ.append(dict(nome='geladeira', tipo='RectLight', p=tuple(MG @ Vector((0, -GD + .13, GH - .30))), lm=3000, k=6500, cor=(.66, .84, 1.), tam=(1.1, .05), mat='geladeira', nota='para baixo, dentro da geladeira'))
PE = 'aceso_geladeira'; tubo([tuple(MG @ Vector((x, -GD + .075, GH - .285))) for x in (-.55, 0, .55)], .010, TUBO, 2, 12)
# ================================================================ porta dos fundos: almofada, tinta velha, maçaneta gasta
PE = 'batente'; [tab(2.12, .20, .035, VERDE, T(x, .06, 1.06, 0, PI / 2, 0), 1600 + int(x), .006, .002, 10) for x in (4.182, 5.118)]; tab(.97, .20, .035, VERDE, T(4.65, .06, 2.122), 1604, .006, .002); [tab(2.16, .07, .016, VERDE, T(x, -.012, 1.08, 0, PI / 2, 0) @ T(rx=PI / 2), 1610 + int(x), .005, .0015, 10) for x in (4.150, 5.150)]; tab(1.08, .07, .016, VERDE, T(4.65, -.012, 2.165, PI / 2), 1613, .005, .001)
def folha_porta(M_):
    w, h = .90, 2.085; bloco(w, .020, h, .004, VERDE, M_ @ T(w / 2, 0, .008))
    for s, m in ((-1, M_ @ T(w / 2, -.010, .008)), (1, M_ @ T(w / 2, .010, .008, 0, 0, PI))): almofadada(m, w - .004, h, 760 + s)
    for s in (-1, 1): q = torno(curvo([(0, 0), (.026, 0), (.027, .004), (.012, .008), (.010, .030), (.022, .040), (.029, .055), (.024, .070), (0, .076)], 5), 40); poe(malha('macaneta', q[0], q[1], LATAO), M=M_ @ T(w - .055, s * .020, 1.02, PI / 2 if s < 0 else -PI / 2)); bloco(.045, .20, .003, .0012, LATAO, M_ @ T(w - .055, s * .0195, 1.0, PI / 2 if s < 0 else -PI / 2), s=3)
X_('porta_fundos', folha_porta, T(4.202, .10, 0), 92, ); PE = 'estoque'
V, F, U = [], [], None
cf, nf_, sf = contorno([(4.15, .16), (0, .16), (0, 1.98), (5.7, 1.98), (5.7, .16), (5.15, .16)][::-1], .03, .06); z = np.linspace(0, PD, 26); V = np.zeros((26, len(cf), 3)); V[..., :2] = cf[None]; V[..., 2] = z[:, None]; d = .010 * ondas(V, 2.6, 9); V[..., :2] -= nf_[None] * d[..., None]; w = len(cf); poe(malha('parede_estoque', V.reshape(-1, 3), [(j * w + i + 1, j * w + i, (j + 1) * w + i, (j + 1) * w + i + 1) for j in range(25) for i in range(w - 1)], REB)); V, F, U = grade(20, 8, lambda s, t: (s * 5.8 - .05, .1 + t * 1.95, PD - .01 + 0 * s)); poe(malha('teto_estoque', V, [q[::-1] for q in F], REB, U)); V, F, U = grade(40, 14, lambda s, t: (s * 5.8 - .05, .14 + t * 1.9, .002 + .003 * ondas(np.stack([s * 6, t * 2, 0 * s], -1), 3, 3))); poe(malha('piso_estoque', V, F, plano('cimento_queimado', '7d766a', .6, .002), U))
for x, n_ in ((1.0, 9), (1.55, 7), (2.10, 8), (2.68, 5)): pilha(x, 1.68, n_, .02, int(x * 9))
SAC = {'e1': (3.4, 1.62, .20, .52), 'e2': (3.86, 1.66, .19, .48)}; [saco(x, y, r, h, 40 + int(x * 7)) for x, y, r, h in SAC.values()]
for i in range(16): t = fruta('batata', i % 4); x, y, r, h = SAC['e1' if i % 2 else 'e2']; a = i * 2.4; poe(t, M=T(x + r * .5 * math.cos(a) * (i > 3), y + r * .5 * math.sin(a) * (i > 3), h * .985 + (.05 if i < 4 else .01), a, a * 2, a))
cupula(4.55, 1.05, 2.30, 500, 2400, (1, .64, .34), 'estoque_lampada')
# ================================================================ engradado, garrafão, carrinho, estrado, ventilador, cestos
ENG = plano('engradado', '6a1c18', .45, .0008)
def engradado(M_):
    w, d, h = .39, .30, .27
    for z, a in ((.03, .06), (.115, .035), (h - .035, .07)): [tab(w, a, .010, ENG, M_ @ T(0, s * (d / 2 - .005), z, PI / 2), 1700, .004, 0, 4) for s in (-1, 1)]; [tab(d - .01, a, .010, ENG, M_ @ T(s * (w / 2 - .005), 0, z, 0, 0, PI / 2) @ T(rx=PI / 2), 1701, .004, 0, 4) for s in (-1, 1)]
    [tab(h, .035, .014, ENG, M_ @ T(sx * (w / 2 - .02), sy * (d / 2 - .009), h / 2, 0, PI / 2, 0) @ T(rx=PI / 2), 1702, .005, 0, 4) for sx in (-1, 1) for sy in (-1, 1)]; [tab(w - .01, .018, .008, ENG, M_ @ T(0, y, .008), 1703, .003, 0, 3) for y in np.linspace(-.12, .12, 7)]; [tab(w - .02, .05, .004, ENG, M_ @ T(0, y, .10, PI / 2), 1704, .001, 0, 3) for y in (-.05, .05)]; [tab(d - .02, .05, .004, ENG, M_ @ T(x, 0, .10, 0, 0, PI / 2) @ T(rx=PI / 2), 1705, .001, 0, 3) for x in (-.095, 0, .095)]
S_('engradado', 1.6, 'plastico', engradado, T(5.42, -6.42, .002, 0, 0, PI / 2 + .03)); EGM = ITENS[-1].me
for x, y, z, a in ((5.42, -6.42, .275, -.03), (5.43, -6.41, .548, .05), (5.42, -6.86, .002, .02), (5.42, -6.87, .275, -.04)): poe(EGM, M=T(x, y, z, 0, 0, PI / 2 + a))
for (x, y, z, a, k) in ((5.43, -6.41, .548, .05, 10), (5.42, -6.87, .275, -.04, 9)):
    for i in range(12):
        if i in (3, 7, 8)[:12 - k]: continue
        poe(prod('cerveja_600', 0), M=T(x, y, z + .010, 0, 0, PI / 2 + a) @ T((i % 4 - 1.5) * .094, (i // 4 - 1) * .094, .003, 0, 0, i * 1.7))
AGUA = Nos('agua_garrafao'); AGUAM = AGUA.fim(lin('5f9fc4'), .10, None, Alpha=.42)
def garrafao(M_): q = torno(curvo([(0, .012), (.11, .004), (.130, .012), (.135, .04), (.128, .05), (.135, .06), (.135, .13), (.128, .14), (.135, .15), (.135, .24), (.128, .25), (.135, .26), (.134, .31), (.115, .355), (.060, .392), (.030, .405), (.029, .435)], 4), 56); poe(malha('garrafao', q[0], q[1], AGUAM, q[2]), M=M_); q = torno([(.031, .415), (.033, .418), (.033, .445), (.030, .449), (0, .449)], 30); poe(malha('tampa', q[0], q[1], plano('tampa_azul', '1c4a8a', .4)), M=M_)
S_('garrafao', 20.4, 'plastico', garrafao, T(5.46, -.30, .002)); GRM = ITENS[-1].me; [poe(GRM, M=T(x, y, .002, 0, 0, a)) for x, y, a in ((5.47, -.64, 1.), (5.45, -.98, 2.2))]
def carrinho(M_):
    f = lambda *p: tuple(M_ @ Vector(p))
    for s in (-1, 1): tubo([f(s * .19, 0, .04), f(s * .19, 0, .60), f(s * .19, .01, 1.12), f(s * .17, .06, 1.22), f(s * .12, .14, 1.26), f(s * .05, .15, 1.265)], .0125, FERRO, 5, 12); q = torno(curvo([(.045, -.018), (.085, -.022), (.105, -.018), (.110, 0), (.105, .018), (.085, .022), (.045, .018)], 4), 40); poe(malha('roda', q[0], q[1], BORR), M=M_ @ T(s * .235, .075, .11, 0, PI / 2, 0)); q = torno([(0, -.022), (.045, -.022), (.047, 0), (.045, .022), (0, .022)], 24); poe(malha('cubo', q[0], q[1], FERRO), M=M_ @ T(s * .235, .075, .11, 0, PI / 2, 0))
    [tubo([f(-.19, 0, z), f(0, -.004, z), f(.19, 0, z)], .009, FERRO, 2, 10) for z in (.30, .60, .90, 1.10)]; tubo([f(-.24, .075, .11), f(0, .075, .11), f(.24, .075, .11)], .008, FERRO, 2, 10); bloco(.40, .20, .006, .002, FERRO, M_ @ T(0, -.10, .012)); [tubo([f(s * .19, 0, .30), f(s * .19, .05, .18), f(s * .19, .075, .11)], .007, FERRO, 2, 8) for s in (-1, 1)]
S_('carrinho', 9., 'metal', carrinho, T(4.86, -6.66, .002, -.05, 0, -.9)); PE = 'estrado'; x, y, w, d, h = MONTE
for i in range(8): tab(w, .095, .020, MAD, T(x, y - d / 2 + .05 + i * (d - .1) / 7, h - .010, 0, 0, g.normal() * .006), 1800 + i, .003, .003)
[tab(d, .08, .10, MAD2, T(x + s * (w / 2 - .06), y, h - .075, 0, 0, PI / 2), 1810 + int(s), .005, .002) for s in (-1, 0, 1)]; [tab(d, .075, .016, MAD, T(x + s * (w / 2 - .06), y, .010, 0, 0, PI / 2), 1815 + int(s), .003, .002) for s in (-1, 0, 1)]
VX, VY, VZ = 2.88, -6.55, 2.50; PE = 'ventilador_haste'; tubo([(VX, VY, PD), (VX, VY, 2.8), (VX, VY, VZ + .06)], .012, ESB, 2, 12); q = torno([(0, 0), (.06, -.004), (.065, -.03), (.03, -.06), (.012, -.062)], 36); poe(malha('canopla', q[0], q[1], ESB), M=T(VX, VY, PD))
def helice(M_):
    q = torno(curvo([(0, -.065), (.05, -.062), (.095, -.035), (.105, 0), (.095, .035), (.045, .058), (.012, .062)], 5), 56); poe(malha('motor', q[0], q[1], ESB), M=M_)
    for i in range(3): m = M_ @ T(rz=i * TAU / 3); V, F, U = ripa(.46, .125, .010, .004, 12, 1850 + i, .003, 4); V[:, 2] += .004 * np.cos(V[:, 1] / .125 * 6) - .02 * ((V[:, 0] + .23) / .46) ** 2; poe(malha('pa', V, F, MAD2, U), M=m @ T(.40, 0, -.012, .20)); tab(.12, .035, .005, LATAO, m @ T(.145, 0, -.008, .1), 1860 + i, .002, 0, 3)
X_('ventilador', helice, T(VX, VY, VZ), 360); n = Nos('vime'); u = n.coord('UV'); w = n.mat('MULTIPLY', n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 0), TAU * 26)), n.mat('SINE', n.mat('MULTIPLY', n.eixo(u, 1), 420))); VIME = n.fim(n.mist(lin('5a3c1c'), lin('b08850'), n.faixa(n.mat('ADD', w, n.ruido(30)), -.3, 1.3)), .7, n.relevo(w, .004, 1))
def cesto(M_, r=.15): q = torno(curvo([(0, .004), (r * .72, 0), (r * .80, .012), (r * .97, r * .8), (r * 1.02, r * .86), (r * .98, r * .88), (r * .92, r * .80), (r * .74, .018), (0, .012)], 6), 72); V = q[0].copy(); V *= 1 + .012 * np.sin(np.arctan2(V[:, 1], V[:, 0]) * 26)[:, None] * [1, 1, 0]; poe(malha('cesto', V, q[1], VIME, q[2]), M=M_); a = np.linspace(0, PI, 24); V, F, U = varre(np.stack([r * .98 * np.cos(a), 0 * a, r * .84 + r * 1.05 * np.sin(a)], -1), circ(.006, 8)); poe(malha('alca', V, F, VIME, U), M=M_)
S_('cesto', .4, 'palha', cesto, T(1.62, -2.95, 2.36, 0, 0, .4)); CEM = ITENS[-1].me; poe(CEM, M=T(2.12, -2.95, 2.31, 0, 0, 1.6)); PE = 'varao'
for x, z in ((1.62, 2.36), (2.12, 2.31)): tubo([(x, -2.95, PD - .27), (x + .004, -2.95, (z + .285 + PD - .27) / 2), (x, -2.95, z + .290), (x + .008, -2.95, z + .280), (x + .016, -2.95, z + .292)], .0025, ACO, 4, 7)
PE = 'miudezas'; [papel_parede(a, w, h, m) for a, w, h, m in (('cartaz8.png', .24, .165, T(5.685, -1.55, 1.80, 0, .03, -PI / 2)),)]
# ================================================================ fechamento
PT = {}; [PT.setdefault(q.pe, []).append(q) for q in ITENS if 'solto' not in q.me]; SO = {}; [SO.setdefault(q.me.name, []).append(q) for q in ITENS if 'solto' in q.me]
TRI = lambda me: len(me.loops) - 2 * len(me.polygons); nt = {k: sum(TRI(q.me) for q in v) for k, v in PT.items()}; su = sum(TRI(v[0].me) for v in SO.values()); si = sum(TRI(v[0].me) * len(v) for v in SO.values()); print(sorted([(TRI(q.me), q.me.name) for q in PT['reboco']], reverse=True)[:6]); print('fixo', sum(nt.values()), sorted(nt.items(), key=lambda x: -x[1])[:14]); print('solto: malhas', len(SO), 'unidades', sum(map(len, SO.values())), 'guardados', su, 'na tela', si, 'azulejos', na, flush=True)
def objeto(nome, me, M_): o = bpy.data.objects.new(nome, me); S.collection.objects.link(o); o.matrix_world = M_; return o
FIX = {k: funde(k, v, PIV[k[5:]][0].inverted() if k.startswith('mexe:') else None) for k, v in PT.items()}
for v in SO.values():
    if 'Loc' not in v[0].me.attributes: me = v[0].me; f = funde(me.name + '_', [It(me, Matrix())]); [f.__setitem__(k, me[k]) for k in me.keys()]; [setattr(q, 'me', f) for q in v]
for m in bpy.data.materials:      # o material passa a ler o lugar e o acaso guardados no vértice
    t = m.node_tree
    for nd in list(t.nodes):
        for sai, at, qual in (([('Object', 'Loc', 'Vector'), ('UV', 'UVMap', 'Vector')] if nd.type == 'TEX_COORD' else [('Random', 'Ac', 'Fac'), ('Color', 'Cob', 'Color')] if nd.type == 'OBJECT_INFO' else [])):
            L = list(nd.outputs[sai].links)
            if L: a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = at; [t.links.new(a.outputs[qual], l.to_socket) for l in L]
for k, me in FIX.items(): o = objeto(k, me, PIV[k[5:]][0] if k.startswith('mexe:') else Matrix()); o['pe'] = k
if MODO == 'monta':
    LG = {}
    for nm, v in SO.items(): me = v[0].me; o = objeto('S_' + nm, me, T(0, 0, -50)); LG['S_' + nm] = {'nome': me['solto'], 'M': [[round(x, 5) for r in q.M for x in r] for q in v]}
    json.dump({'soltos': LG, 'info': INFO, 'piv': {k: ([round(x, 5) for r in m for x in r], a) for k, (m, a) in PIV.items()}, 'luz': LUZ}, open(TMP + 'lugares.json', 'w')); bpy.ops.wm.save_as_mainfile(filepath=TMP + 'loja.blend'); print('gravado'); sys.exit()
for v in SO.values(): [objeto(q.me['solto'], q.me, q.M) for q in v]
SA, LG_, AMO, CAMN = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; barro = 'barro' in sys.argv; from camera import camera, luzes, ajusta
luzes(S, LUZ, .052); [setattr(o, 'visible_shadow', False) for o in bpy.data.objects if o.name.startswith(('aceso', 'mexe:vidro'))]
objeto('noite', malha('noite', *grade(1, 1, lambda s, t: (s * 9 - 1.6, -9.1 + 0 * s, t * 3.2))[:2], (lambda n: n.fim((.004, .005, .008, 1), .15))(Nos('noite'))), Matrix())
if barro:
    n = Nos('barro'); B = n.fim((.42, .41, .39, 1), .75)
    for me in bpy.data.meshes: [me.materials.__setitem__(i, B) for i in range(len(me.materials)) if not (me.materials[i] and me.materials[i].name.startswith(('bulbo', 'tubo_aceso', 'vidro_frio')))]
for i, q in enumerate(CAMN.split(',')): camera(S, q); ajusta(S, SA.replace('%', q), LG_, AMO, barro); bpy.ops.render.render(write_still=True)
