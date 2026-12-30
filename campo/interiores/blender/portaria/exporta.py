# Assa a oclusão nos vértices, põe a sujeira com causa e grava glTF na origem do conjunto. python3 exporta.py [semao]
import pickle, shutil, time; from kit import *
R, PIV, INFO, LAMP, X = pickle.load(open('/tmp/p/portaria.pkl', 'rb')); SAI = os.environ.get('SAI', '/tmp/p/sai/'); os.makedirs(SAI, exist_ok=True); from portaria_chao import RAIZ, solo
def lugar(g): P = PIV.get(g); return np.eye(4) if P is None or g.startswith('fixo') else P
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.samples = 20; W = bpy.data.worlds.new('w'); S.world = W; W.light_settings.distance = .55; O = {}; t0 = time.time()
for g, ms in R.items():
    for m, q in ms.items():      # a peça já está no lugar em R
        if m in ('vidro',) or m.startswith('luz'): continue
        me = bpy.data.meshes.new(g); me.from_pydata(q[0].tolist(), [], q[5].tolist()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); a = me.color_attributes.new('AO', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = a; o = bpy.data.objects.new(g + '|' + m, me); S.collection.objects.link(o); O[g, m] = o
ma = bpy.data.materials.new('m'); [o.data.materials.append(ma) for o in O.values()]; AO = {}
if 'semao' not in sys.argv:
    from portaria_chao import tampa; tampa(S); vis = {}
    for k, o in O.items():
        [x.select_set(False) for x in S.objects]; o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); a = np.zeros(len(o.data.vertices) * 4, np.float32); o.data.color_attributes['AO'].data.foreach_get('color', a); AO[k] = np.clip(a.reshape(-1, 4)[:, 0], 0, 1)
    print('oclusão', round(time.time() - t0), 's', flush=True)
def suja(m, P, N, C, s, ao):
    C = C * np.clip(.34 + .72 * ao ** 1.1, 0, 1.02)[:, None]; h = P[:, 2] - solo(P[:, 0], P[:, 1]); vert = 1 - np.clip(np.abs(N[:, 2]) * 1.4, 0, 1); n1 = ondas(P, 3.1, 71); n2 = ondas(P, 11, 72); fora = np.clip(s, 0, 1) * (s < 1.5); dent = (s > 1.5) * 1.
    along = np.where(np.abs(N[:, 0]) > np.abs(N[:, 1]), P[:, 1], P[:, 0]); q = np.stack([along * 7, 0 * along, P[:, 2] * .35], -1); es = ondas(q, 2.6, 73) * .5 + ondas(q, 7.5, 74) * .5
    pe = np.exp(-np.clip(h, 0, 9) / (.24 + .10 * n1)) * (h > -.05) * fora; lama = np.array([.46, .37, .27]); sec = {'azulejo': .45, 'ferro_verde': .5, 'ferro_branco': .4, 'folha': .3, 'placa': .4, 'plastico': .5, 'inox': .25, 'galvanizado': .5}.get(m, 1.)
    C = C * (1 - (.86 * pe * sec)[:, None] * (1 - lama)); esc = ss(.05, .75, es + .15 * n1) * vert * fora * (.46 if m in ('concreto', 'tinta_branca') else .40 if m.startswith('tinta') else .12); C = C * (1 - esc[:, None] * np.array([.75, .82, .95]))
    if m == 'concreto': topo = ss(.55, .95, N[:, 2]) * fora * ss(-.4, .5, n1 + n2 * .5) * (h > .6); C = C * (1 - .42 * topo[:, None] * np.array([.9, .85, 1.]))
    if m == 'tinta_branca': k = ss(.30, .8, n1 + .4 * n2) * (N[:, 2] < -.5) * fora; C = C * (1 - (.30 * k)[:, None] * np.array([.35, .6, 1.]))      # infiltração no forro
    if m.startswith('tinta_creme'): k = np.exp(-((h - 1.05) / .22) ** 2) * dent * ss(-.2, .6, n2 + n1); C = C * (1 - (.16 * k)[:, None] * np.array([.5, .7, 1.]))      # mão na altura do encosto
    return np.clip(C, 0, 1.6)
# materiais: (textura, fator de cor, extra)
MT = dict(folha=('plastico', (1, 1, 1), dict(doubleSided=True, roughnessFactor=.75)), papelao=('plastico', (.50, .335, .195), dict(roughnessFactor=1.)), borracha=('plastico', (.55, .5, .45), dict(roughnessFactor=1.)), placa=('papel', (1, 1, 1), dict(roughnessFactor=.62)), papel=('papel', (1, 1, 1), dict(doubleSided=True)), pano=('pano', (1, 1, 1), dict(doubleSided=True)))
LUZ = dict(luz=([.95, .97, .92], [1., .93, .80]), luz_morta=([.55, .53, .48], None), luz_verde=([.1, .5, .15], [.15, 1., .25]), luz_vermelha=([.5, .05, .04], [.6, .03, .02]))
class Arq:
    def __init__(s, nome): s.nome = nome; s.b = []; s.o = 0; s.v = []; s.a = []; s.n = []; s.m = []; s.mt = []; s.im = []; s.tri = 0
    def buf(s, a, tp, ct, alvo, mm=False, norm=False):
        b = a.tobytes(); b += b'\0' * (-len(b) % 4); s.v.append(dict(buffer=0, byteOffset=s.o, byteLength=len(b), target=alvo)); s.o += len(b); s.b.append(b); q = dict(bufferView=len(s.v) - 1, componentType=ct, count=a.size if tp == 'SCALAR' else len(a), type=tp); mm and q.update(min=a.min(0).tolist(), max=a.max(0).tolist()); norm and q.update(normalized=True); s.a.append(q); return len(s.a) - 1
    def tex(s, n): n in s.im or s.im.append(n); os.path.exists(SAI + n) and os.path.getmtime(SAI + n) >= os.path.getmtime(TX + n) or shutil.copy(TX + n, SAI + n); return dict(index=s.im.index(n))
    def mat(s, m):
        for i, q in enumerate(s.mt):
            if q['name'] == 'M_port_' + m: return i
        q = dict(name='M_port_' + m)
        if m == 'vidro': q.update(alphaMode='BLEND', doubleSided=False, pbrMetallicRoughness=dict(baseColorFactor=[.80, .90, .87, .10], metallicFactor=0., roughnessFactor=.04))
        elif m in LUZ: b, e = LUZ[m]; q.update(pbrMetallicRoughness=dict(baseColorFactor=b + [1], metallicFactor=0., roughnessFactor=.35)); e and q.update(emissiveFactor=e)
        else:
            t, f, k = MT.get(m, (m, (1, 1, 1), {})); k = dict(k); b = t.split('_')[0] if t.startswith(('ferro', 'tinta')) else t; mr = s.tex(f'T_port_{b}_orm.jpg'); p = dict(baseColorTexture=s.tex(f'T_port_{t}_cor.jpg'), metallicRoughnessTexture=mr, metallicFactor=1., roughnessFactor=k.pop('roughnessFactor', 1.)); f != (1, 1, 1) and p.update(baseColorFactor=[*f, 1]); q.update(pbrMetallicRoughness=p, normalTexture=s.tex(f'T_port_{b}_normal.jpg'), occlusionTexture=dict(mr), **k)
        s.mt.append(q); return len(s.mt) - 1
    def no(s, nome, ms, piv=None, R0=None):      # ms: {material: (P, N, U, C, I)} no quadro local; piv 4x4 local
        A = RAIZ @ (np.eye(4) if piv is None else piv); inv = np.linalg.inv(np.eye(4) if piv is None else piv); G = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]]); pr = []
        for m, (P, N, U, C, I) in ms.items():
            p = (P @ inv[:3, :3].T + inv[:3, 3]) @ G.T; n = (N @ inv[:3, :3].T) @ G.T; n /= np.linalg.norm(n, axis=1, keepdims=True); at = dict(POSITION=s.buf(p.astype(np.float32), 'VEC3', 5126, 34962, True), NORMAL=s.buf(n.astype(np.float32), 'VEC3', 5126, 34962))
            if m != 'vidro' and m not in LUZ: at['TEXCOORD_0'] = s.buf(U.astype(np.float32), 'VEC2', 5126, 34962); at['COLOR_0'] = s.buf((np.clip(np.concatenate([C, np.ones((len(C), 1))], 1), 0, 1) * 65535).astype(np.uint16), 'VEC4', 5123, 34962, norm=True)
            pr.append(dict(attributes=at, indices=s.buf(I.astype(np.uint32).ravel(), 'SCALAR', 5125, 34963), material=s.mat(m))); s.tri += len(I)
        Rm = G @ A[:3, :3] @ G.T; q = Matrix(Rm.tolist()).to_quaternion(); t = G @ A[:3, 3]; s.m.append(dict(name=nome, primitives=pr)); s.n.append(dict(name=nome, mesh=len(s.m) - 1, translation=[round(float(v), 5) for v in t], rotation=[round(float(v), 6) for v in (q.x, q.y, q.z, q.w)])); return s.n[-1]
    def fim(s):
        j = dict(asset=dict(version='2.0', generator='campo/interiores/blender/portaria/exporta.py'), scene=0, scenes=[dict(nodes=list(range(len(s.n))))], nodes=s.n, meshes=s.m, materials=s.mt, accessors=s.a, bufferViews=s.v, buffers=[dict(uri=s.nome + '.bin', byteLength=s.o)])
        if s.im: j.update(textures=[dict(source=i, sampler=0) for i in range(len(s.im))], samplers=[dict(wrapS=10497, wrapT=10497)], images=[dict(uri=n) for n in s.im])
        json.dump(j, open(SAI + s.nome + '.gltf', 'w'), separators=(',', ':')); open(SAI + s.nome + '.bin', 'wb').write(b''.join(s.b)); print(s.nome, len(s.n), 'nós', s.tri, 'triângulos', round(s.o / 1e6, 1), 'MB', flush=True)
QUAL = lambda m: 'vidro' if m == 'vidro' else 'luz' if m.startswith('luz') else 'azulejo' if m == 'azulejo' else 'estrutura' if m.startswith(('concreto', 'tinta', 'granilite')) else 'ferragem' if m.startswith(('ferro', 'galv', 'inox')) else 'miudo'
A = {}; SOL, MEX = [], []; arq = lambda n: A.setdefault(n, Arq(n))
def pronto(g, m): P, N, U, C, s, I = R[g][m]; return P, N, U, (suja(m, P, N, C, s, AO.get((g, m), np.ones(len(P)))) if (g, m) in O else C), I
for g in R:
    if g.startswith('fixo'):
        for m in R[g]: q = QUAL(m); arq(q).no(m if q != 'vidro' else 'vidros', {m: pronto(g, m)})
        continue
    d = {m: pronto(g, m) for m in R[g]}; P0 = PIV[g]; k = INFO[g]
    if k.get('solto'):
        V = np.concatenate([q[0] for q in d.values()]); inv = np.linalg.inv(P0); L = V @ inv[:3, :3].T + inv[:3, 3]; bb = (L.min(0) + L.max(0)) / 2; piv = P0.copy(); piv[:3, 3] = P0[:3, :3] @ bb + P0[:3, 3]; n = arq('solto').no(g, d, piv); SOL.append(dict(malha=g, massa_kg=k['kg'], material=k['mt'], pos=n['translation'], quat=n['rotation'], medida_m=[round(float(v), 3) for v in (L.max(0) - L.min(0))[[0, 2, 1]]], triangulos=sum(len(q[4]) for q in d.values())))
    else: n = arq('mexe').no(g, d, P0); MEX.append(dict(no=g, pos=n['translation'], quat=n['rotation'], **{a: b for a, b in k.items() if a not in ('mostra',)}))
[a.fim() for a in A.values()]; w = lambda p: [round(float(v), 3) for v in (lambda q: (q[0], q[2], -q[1]))((RAIZ @ np.array([*p, 1.]))[:3])]
LZ = [dict(nome=f'marquise_{i + 1}', pos=w((x, y, X['ZS'] - .03)), lumens=0 if i == 1 else 900, kelvin=4000, tipo='PointLight', raio_m=.12, nota='queimada' if i == 1 else '') for i, (x, y) in enumerate(LAMP)] + [dict(nome='guarita_carros', pos=w((-3.2, 0, X['zf'] + 2.36)), lumens=1500, kelvin=5000, tipo='RectLight', tamanho_m=[1.2, .05]), dict(nome='guarita_pedestre', pos=w((-3.25, 8.31, X['zp'] + 2.36)), lumens=1100, kelvin=5000, tipo='RectLight', tamanho_m=[.9, .05])] + [dict(nome=f'letreiro_{i}', pos=w((-5.09, v, X['ZS'] + .50)), lumens=700, kelvin=4300, tipo='RectLight', tamanho_m=[1.2, .05], nota='aponta para cima, para as letras') for i, v in ((1, -2.6), (2, 2.6))]
json.dump(dict(esconderijo=dict(onde='atrás do azulejo bege que não combina, na altura do peito, no painel da palmeira', pos=w(X['ESC']), medida_m=[.12, .12, .07], abre='solto/azulejo_solto', nota='cabe uma chave ou um papel dobrado; sem carta'), nome='Portaria principal do Residencial Palm Lame', origem='a de campo/palmeiral/planta/conjunto.json, igual aos blocos da base; os nós já estão no lugar', triangulos={k: a.tri for k, a in A.items()}, mexe=MEX, soltos=SOL, luzes=LZ), open(SAI + 'portaria.json', 'w'), ensure_ascii=False, indent=1); print(len(SOL), 'soltos', len(MEX), 'que mexem', round(time.time() - t0), 's')
