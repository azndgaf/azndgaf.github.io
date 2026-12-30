# O aparelho Maritaca do Tor Quintal, em camadas de verdade. Metros; x para a direita de quem olha, y para cima, z para o motorista; zero no centro da face. python3 aparelho.py
import os, sys, json; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../portaria'); import kit; from kit import *; RA = os.environ.get('RA', '/tmp/ra/'); SAI = os.environ.get('SAI', '/tmp/ra/sai/'); os.makedirs(SAI, exist_ok=True); PCS = {p['id']: p for p in json.load(open(AQ + '/../../../marca/radios/tor-quintal/medidas.json'))['pecas']}
mm = .001; X_ = lambda x: (x - 89) * mm; Y_ = lambda y: (25 - y) * mm; TAM.clear(); fr = 'frente'
def plana(P): return np.stack([(P[:, 0] / mm + 89 + 5) / 188, (25 - P[:, 1] / mm + 3) / 94], -1)
_p = kit.poe
def poe(mat, P, N, U, I, cor=None, M=None, suja=None, livre=False):
    if mat == fr and not livre: m = np.array((E.get('M') or Matrix()) @ (M or Matrix())); U = plana(np.asarray(P) @ m[:3, :3].T + m[:3, 3])
    _p(mat, P, N, U, I, cor, M, suja)
kit.poe = poe
def ret(x, y, w, h, r, n=5): return [(x + w / 2 + a, y + h / 2 + b) for a, b in retred(w, h, r, n)]
def cir(cx, cy, r, n=72): return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.arange(n) / n * TAU]
def chapa(mat, fora, furos, z0, z1, bev, M=None, seg=3):      # placa com furo e quina redonda, em mm
    d = bpy.data.curves.new('c', 'CURVE'); d.dimensions = '2D'; d.fill_mode = 'BOTH'; d.extrude = (z1 - z0) / 2 - bev; d.bevel_depth = bev; d.offset = -bev; d.bevel_resolution = seg
    for L in [fora] + furos: s = d.splines.new('POLY'); s.points.add(len(L) - 1); [setattr(p, 'co', (a - 89, 25 - b, 0, 1)) for p, (a, b) in zip(s.points, L)]; s.use_cyclic_u = True
    o = bpy.data.objects.new('c', d); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = np.array([v.co for v in me.vertices]); V[:, 2] += (z0 + z1) / 2; F = [tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o); solta(mat, V * mm, F, V[:, :2], None, M, 30)
def tecla(id_, sobe=1.5, bojo=.35, r=1.0):
    p = PCS[id_]; x, y, w, h = p['x'], p['y'], p['w'], p['h']; gg = rnd(int(x * 7 + y))
    with grupo(id_, Matrix.Translation((X_(x + w / 2), Y_(y + h / 2), 0)), aperta_m=[0, 0, -.0008], som='tecla'):
        E['M'] = PIV[id_] @ T(rx=gg.normal(0, .010), ry=gg.normal(0, .008), z=gg.normal(0, .00006)); chapa_ = [(a + 89, 25 - b) for a, b in retred(w - .12, h - .12, r, 6)]; V = []; k = len(chapa_); pf = [(0, -3.4), (0, sobe - .55), (.06, sobe - .28), (.20, sobe - .08), (.42, sobe)] + [(i, sobe) for i in np.linspace(.8, min(w, h) / 2 - .05, 6)]
        for i, z in pf: q = retred(w - .12 - 2 * i, h - .12 - 2 * i, max(r - i, .05), 6); zz = z + (bojo * (1 - np.clip(np.abs(q[:, 1]) / (h / 2), 0, 1) ** 2) * (1 - .5 * (np.abs(q[:, 0]) / (w / 2)) ** 4) if i > .3 else 0); V.append(np.stack([q[:, 0], q[:, 1], np.broadcast_to(zz, len(q))], -1))
        m = len(V); V = np.concatenate(V) * mm; F = [(j * k + a, j * k + (a + 1) % k, (j + 1) * k + (a + 1) % k, (j + 1) * k + a) for j in range(m - 1) for a in range(k)] + [tuple(range((m - 1) * k, m * k))]; solta(fr, V, F, V[:, :2], ang=50)
# ------------------------------------------------ a face: furo para tudo, meio milímetro de folga
TE = [k for k in PCS if k not in ('volume', 'tampa_fita')]; f_ = .28
furos = [ret(PCS[k]['x'] - f_, PCS[k]['y'] - f_, PCS[k]['w'] + 2 * f_, PCS[k]['h'] + 2 * f_, 1.25) for k in TE] + [cir(16.5, 28, 11.65), ret(38, 4, 112, 12.6, 1.4), ret(32.4, 18, 119.2, 24.25, .9)]
chapa(fr, ret(0, 0, 178, 50, 1.6), furos, -1.9, 0, .32)
chapa(fr, ret(-4.4, -2.5, 186.8, 55, 1.8), [ret(-.5, -.5, 179, 51, 1.9)], -3.2, -.7, .4)      # moldura que cobre o buraco do painel
PR = np.array([.012, .012, .013]); fu = lambda x0, x1, y0, y1, z0, z1, m='preto', **k: caixa(m, X_(x0), X_(x1), Y_(y1), Y_(y0), z0 * mm, z1 * mm, .0002, .01, **k)
for q in ((-4, 182, -2.2, -.8), (-4, 182, 50.8, 52.2), (-4, -.8, -.8, 50.8), (178.8, 182, -.8, 50.8)): fu(*q, -9, -3.3)
fu(.5, 177.5, .5, 49.5, -9.6, -9.2); [fu(*q, -9.2, -1.95) for q in ((.5, 177.5, .4, 1.2), (.5, 177.5, 48.9, 49.6), (.4, 1.2, 1, 49), (176.8, 177.6, 1, 49))]
[tecla(k) for k in TE]
# ------------------------------------------------ volume: borracha estriada, prato côncavo, aro cromado, risco que acende
with grupo('volume', Matrix.Translation((X_(16.5), Y_(28), 0)), eixo=[0, 0, 1], gira_graus=[-135, 135], aperta_m=[0, 0, -.0008], som='volume'):
    E['M'] = PIV['volume'] @ T(ry=.012, rx=-.008); n = 44 * 10; a = np.arange(n + 1) / n * TAU; es = np.cos(a * 44); es = ss(-.2, .75, es); pf = [(11.0, -1.6, 0), (11.0, .4, .3), (10.95, 1.2, 1), (10.8, 7.6, 1), (10.62, 8.4, .8), (10.25, 9.0, .35), (9.7, 9.28, 0), (9.0, 9.35, 0)]; V, U = [], []
    s = 0
    for i, (r, z, e) in enumerate(pf): s += 0 if not i else math.hypot(r - pf[i - 1][0], z - pf[i - 1][1]); rr_ = r - .42 * e * (1 - es); V.append(np.stack([rr_ * np.cos(a), rr_ * np.sin(a), 0 * a + z], -1)); U.append(np.stack([(a / TAU * 69 + 6) / 188, 0 * a + (60.5 + s * .8 + 3) / 94], -1))
    V, U = np.concatenate(V) * mm, np.concatenate(U); w = n + 1; F = [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(len(pf) - 1) for i in range(n)]; cv = np.tile(.35 + .65 * es, len(pf)); cv = np.maximum(cv, np.repeat([.6, .4, .0, .0, .1, .5, 1, 1], w))[:, None]; _q = poe; kit.poe = lambda *A, **k: _p(*A, **k); solta(fr, V, F, U, cv * np.array([1, 1, 1.]), ang=50); kit.poe = _q
    P2 = [(9.0, 9.35), (8.95, 9.30), (8.75, 9.42), (8.35, 9.42), (8.15, 9.28), (8.05, 9.12), (6.8, 8.86), (5, 8.62), (3, 8.50), (1.2, 8.45), (.01, 8.44)]; b = np.arange(97) / 96 * TAU; V = np.concatenate([np.stack([r * np.cos(b), r * np.sin(b), 0 * b + z], -1) for r, z in P2]) * mm; F = [(j * 97 + i, j * 97 + i + 1, (j + 1) * 97 + i + 1, (j + 1) * 97 + i) for j in range(len(P2) - 1) for i in range(96)]; solta(fr, V, F, V[:, :2], ang=35)
# ------------------------------------------------ vão da fita: tampa com dobradiça em cima, a fita dele lá dentro
for q in ((37.6, 150.4, 3.6, 4.2, -14, -1.8), (37.6, 150.4, 16.4, 17., -14, -1.8), (37.4, 38., 4, 17, -14, -1.8), (150, 150.6, 4, 17, -14, -1.8), (38, 150, 4, 17, -14.4, -14)): fu(*q)
with grupo('tampa_fita', Matrix.Translation((X_(94), Y_(4.9), -.0011)), eixo=[1, 0, 0], abre_graus=[0, 70], som='tampa_fita'): caixa(fr, -54.8 * mm, 54.8 * mm, -6.0 * mm, .3 * mm, -.7 * mm, .7 * mm, .0003, .004); [tubo('metal', [(s * 54.6 * mm, 0, 0), (s * 55.6 * mm, 0, 0)], .0005) for s in (-1, 1)]
with grupo('fita', Matrix.Translation((X_(94), Y_(12.6), -.0072)), solto=True, kg=.045):
    w, h = 50.2 * mm, 4.35 * mm; Uf = lambda V: np.stack([(6 + (V[:, 0] / w * .5 + .5) * 88 + 5) / 188, (76.4 - V[:, 1] / mm + 3) / 94], -1); kit.poe = lambda m_, P, N, U, I, c=None, M=None, s=None: _p(m_, P, N, Uf(np.asarray(P)), I, c, M, s); caixa(fr, -w, w, -h, h, -.030, 0, .0006, .004); kit.poe = _q
# ------------------------------------------------ visor: moldura, acrílico, vão, cristal, vão, luz
for q in ((31.4, 152.4, 17., 18.15), (31.4, 152.4, 42.0, 43.), (31.4, 32.6, 17, 43), (151.2, 152.4, 17, 43)): fu(*q, -5.6, -1.95)
def folha(mat, x0, x1, y0, y1, z, n=1): V, F, U = grade(n, n, lambda s, t: (X_(x0 + (x1 - x0) * s), Y_(y1 + (y0 - y1) * t), 0 * s + z * mm)); solta(mat, V, F, np.stack([U[:, 0], 1 - U[:, 1]], -1))
V, F, U = grade(40, 10, lambda s, t: (X_(31 + 122 * s), Y_(16.8 + 26.7 * (1 - t)), (-1.95 + .05 * np.sin(PI * s) * np.sin(PI * t) + .012 * np.sin(s * 23) * np.sin(t * 9)) * mm)); solta('vidro', V, F, np.stack([U[:, 0], 1 - U[:, 1]], -1)); V2 = V - np.array([0, 0, 1.2 * mm]); solta('vidro', V2, [f[::-1] for f in F], np.stack([U[:, 0], 1 - U[:, 1]], -1))
folha('cristal', 33, 151, 18.6, 41.65, -4.0); folha('luz', 32.4, 151.6, 18.1, 42.1, -4.9)
R = fecha(); print({k: sum(len(q[5]) for q in v.values()) for k, v in R.items()})
# ------------------------------------------------ glTF: cor de vértice leva só a fresta do volume
sys.argv.append('semao'); G3 = np.eye(3); import shutil
MATS = dict(frente=dict(pbrMetallicRoughness=dict(baseColorTexture='T_radio_tq_cor.jpg', metallicRoughnessTexture='T_radio_tq_orm.jpg'), normalTexture='T_radio_tq_normal.jpg', occlusionTexture='T_radio_tq_orm.jpg'), preto=dict(pbrMetallicRoughness=dict(baseColorFactor=[.010, .010, .011, 1], metallicFactor=0., roughnessFactor=.7)), metal=dict(pbrMetallicRoughness=dict(baseColorFactor=[.5, .5, .48, 1], metallicFactor=1., roughnessFactor=.35)),
    vidro=dict(alphaMode='BLEND', pbrMetallicRoughness=dict(baseColorTexture='T_radio_tq_vidro_cor.png', metallicRoughnessTexture='T_radio_tq_vidro_orm.jpg', metallicFactor=0.)), cristal=dict(alphaMode='BLEND', pbrMetallicRoughness=dict(baseColorTexture='T_radio_tq_cristal_ligado.png', metallicFactor=0., roughnessFactor=.45)), luz=dict(pbrMetallicRoughness=dict(baseColorFactor=[.20, .27, .22, 1], metallicFactor=0., roughnessFactor=.6), emissiveTexture='T_radio_tq_luz.jpg', emissiveFactor=[1, 1, 1]))
buf, vi, ac, no, me, im, mt = [], [], [], [], [], [], []; o_ = 0
def pb(a, tp, ct, al, **k):
    global o_; b = a.tobytes(); b += b'\0' * (-len(b) % 4); vi.append(dict(buffer=0, byteOffset=o_, byteLength=len(b), target=al)); o_ += len(b); buf.append(b); ac.append(dict(bufferView=len(vi) - 1, componentType=ct, count=a.size if tp == 'SCALAR' else len(a), type=tp, **k)); return len(ac) - 1
def tx(d): return {k: tx(v) if isinstance(v, dict) else (im.append(v) if v not in im else None, dict(index=im.index(v)))[1] if isinstance(v, str) and v.startswith('T_') else v for k, v in d.items()}
nm = list(MATS); mt = [dict(name='M_radio_tq_' + k, **tx(v)) for k, v in MATS.items()]; MX = []
for gr, ms in R.items():
    M = np.array(PIV[gr]) if gr in PIV else np.eye(4); iv = np.linalg.inv(M); pr = []
    for m, (P, N, U, C, s_, I) in ms.items():
        p = (P @ iv[:3, :3].T + iv[:3, 3]).astype(np.float32); at = dict(POSITION=pb(p, 'VEC3', 5126, 34962, min=p.min(0).tolist(), max=p.max(0).tolist()), NORMAL=pb((N @ iv[:3, :3].T).astype(np.float32), 'VEC3', 5126, 34962), TEXCOORD_0=pb(U.astype(np.float32), 'VEC2', 5126, 34962))
        if m == fr and gr == 'volume': at['COLOR_0'] = pb((np.clip(np.concatenate([C, C[:, :1] * 0 + 1], 1), 0, 1) * 65535).astype(np.uint16), 'VEC4', 5123, 34962, normalized=True)
        pr.append(dict(attributes=at, indices=pb(I.astype(np.uint32).ravel(), 'SCALAR', 5125, 34963), material=nm.index(m)))
    me.append(dict(name=gr, primitives=pr)); t = M[:3, 3]; no.append(dict(name=gr, mesh=len(me) - 1, translation=[round(float(v), 6) for v in t])); gr != 'fixo' and MX.append(dict(no=gr, pos=no[-1]['translation'], **INFO.get(gr, {})))
no.append(dict(name='radio_tor_quintal', children=list(range(len(no))))); json.dump(dict(asset=dict(version='2.0', generator='campo/interiores/blender/radio/aparelho.py'), scene=0, scenes=[dict(nodes=[len(no) - 1])], nodes=no, meshes=me, materials=mt, accessors=ac, bufferViews=vi, buffers=[dict(uri='radio-tor-quintal.bin', byteLength=o_)], textures=[dict(source=i, sampler=0) for i in range(len(im))], samplers=[dict(wrapS=33071, wrapT=33071)], images=[dict(uri=i) for i in im]), open(SAI + 'radio-tor-quintal.gltf', 'w'), separators=(',', ':')); open(SAI + 'radio-tor-quintal.bin', 'wb').write(b''.join(buf)); [shutil.copy(RA + f, SAI + f) for f in os.listdir(RA) if f.startswith(('T_radio_tq', 'M_radio_tq'))]
json.dump(dict(aparelho='Maritaca, Tor Quintal', tamanho_mm=dict(face=[178, 50], moldura=[186.8, 55], buraco=[188, 56], fundo=14.4), camadas_z_mm=dict(face=0, moldura=-.7, vidro_frente=-1.9, vidro_fundo=-3.1, cristal=-4.0, luz=-4.9), visor_uv='0 a 1 em cristal e luz, igual à máscara da Marca', mexe=MX), open(SAI + 'radio.json', 'w'), ensure_ascii=False, indent=1); print(sum(len(q[5]) for v in R.values() for q in v.values()), 'triângulos', round(o_ / 1e6, 2), 'MB')
