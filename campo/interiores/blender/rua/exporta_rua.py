# Grava a rua em glTF na origem (570, 0, 20) do jogo, o vizinho com o buraco recortado e o rua.json. python3 exporta_rua.py
import sys, os, json, shutil; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy, bmesh, numpy as np, math; from mathutils import Matrix, Vector; from pinta import UN, TMP, SAI
import glob; [os.remove(f) for f in glob.glob(SAI + '*.gltf') + glob.glob(SAI + '*.bin')]
F = next(l for l in json.load(open(UN + 'exporta/obra/dados/quadra1-lojas.json'))['lojas'] if l['id'] == 'o2:2'); gi = F['giro']; ry = lambda a: np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); RL = ry(gi) @ ry(np.pi); LO = np.array(F['origem']) - [570., 0, 20] + ry(gi) @ np.array([3., 0, -.36])
CB = np.array([[-1., 0, 0], [0, 0, 1], [0, 1, 0]]); OB = np.array([5.85, 0, 8.70]); RB = RL @ CB; G0 = np.array([[1., 0, 0], [0, 0, 1], [0, -1, 0]]); mundo = lambda p: LO + RL @ (CB @ np.array(p, float) + OB); r4 = lambda v, k=4: [round(float(x), k) for x in v]; ue = lambda p: [round(float(v) * 100, 2) for v in (p[0], p[2], p[1])]
def quat(R): q = Matrix(R.tolist()).to_quaternion(); return [q.x, q.y, q.z, q.w]
class Arq:
    def __init__(s, nome): s.nome = nome; s.b = []; s.o = 0; s.v = []; s.a = []; s.n = []; s.m = []; s.mt = []; s.im = []; s.tri = {}
    def poe(s, a, tp, ct, alvo, mm=False, norm=False):
        b = a.tobytes(); b += b'\0' * (-len(b) % 4); s.v.append({'buffer': 0, 'byteOffset': s.o, 'byteLength': len(b), 'target': alvo}); s.o += len(b); s.b.append(b); q = {'bufferView': len(s.v) - 1, 'componentType': ct, 'count': a.size if tp == 'SCALAR' else len(a), 'type': tp}; mm and q.update(min=a.min(0).tolist(), max=a.max(0).tolist()); norm and q.update(normalized=True); s.a.append(q); return len(s.a) - 1
    def img(s, n): n in s.im or s.im.append(n); (__import__('PIL.Image').Image.open(TMP + n).resize((2048, 2048), 1).save(SAI + n, quality=92) if n in ('T_rua_ferro_cor.jpg', 'T_rua_toldo_cor.jpg') else shutil.copy(TMP + n, SAI + n)); return {'index': s.im.index(n)}
    def mat(s, nome, base=None, **x):
        for i, m in enumerate(s.mt):
            if m['name'] == nome: return i
        m = {'name': nome, 'doubleSided': True, 'pbrMetallicRoughness': {'metallicFactor': 1., 'roughnessFactor': 1.}}
        if base:
            m['pbrMetallicRoughness'].update(baseColorTexture=s.img(base + '_cor.jpg'), metallicRoughnessTexture=s.img(base + '_orm.jpg')); m.update(occlusionTexture=dict(m['pbrMetallicRoughness']['metallicRoughnessTexture']))
            if os.path.exists(TMP + base + '_normal.jpg'): m['normalTexture'] = s.img(base + '_normal.jpg')
        for k, v in x.items(): (m['pbrMetallicRoughness'] if k in ('baseColorFactor', 'metallicFactor', 'roughnessFactor') else m)[k] = v
        s.mt.append(m); return len(s.mt) - 1
    def no(s, nome, me, uvn, mt, R, t, onde, M=None, cor=False):
        me.calc_loop_triangles(); nl = len(me.loops); lt = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('loops', lt); li = np.zeros(nl, np.int32); me.loops.foreach_get('vertex_index', li); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3).astype(float); no = np.zeros(nl * 3, np.float32); me.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3).astype(float)
        if M is not None: m = np.array(M); co = co @ m[:3, :3].T + m[:3, 3]; no = no @ np.linalg.inv(m[:3, :3])
        uv = np.zeros(nl * 2, np.float32); uvn and uvn in me.uv_layers and me.uv_layers[uvn].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); return s.cru(nome, [(co, no, uv, li, lt, me if cor else None)], mt, R, t, onde)
    def cru(s, nome, partes, mt, R, t, onde):
        Ps, Ns, Us, Is, Cs, k0 = [], [], [], [], [], 0
        for co, no, uv, li, lt, mc in partes:
            k = np.concatenate([li[:, None], np.round(uv * 16384).astype(np.int32), np.round(no * 60).astype(np.int32)], 1); k = np.ascontiguousarray(k).view([('', np.int32)] * k.shape[1]).ravel(); _, pri, inv = np.unique(k, return_index=True, return_inverse=True); P = co[li[pri]] @ np.asarray(R).T + t; N = no[pri] @ np.asarray(R).T; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; U = uv[pri] * [1, -1] + [0, 1]; I = inv.ravel()[lt].astype(np.uint32).reshape(-1, 3); T3 = P[I]; I = I[np.linalg.norm(np.cross(T3[:, 1] - T3[:, 0], T3[:, 2] - T3[:, 0]), axis=1) > 1e-12]; Ps.append(P); Ns.append(N); Us.append(U); Is.append(I + k0); k0 += len(P)
            if mc is not None: c = np.zeros(len(mc.vertices) * 4, np.float32); mc.color_attributes['Cor'].data.foreach_get('color', c); Cs.append(c.reshape(-1, 4)[li[pri]])
        at = {'POSITION': s.poe(np.concatenate(Ps).astype(np.float32), 'VEC3', 5126, 34962, True), 'NORMAL': s.poe(np.concatenate(Ns).astype(np.float32), 'VEC3', 5126, 34962), 'TEXCOORD_0': s.poe(np.concatenate(Us).astype(np.float32), 'VEC2', 5126, 34962)}
        if Cs: at['COLOR_0'] = s.poe((np.clip(np.concatenate(Cs), 0, 1) * 65535).astype(np.uint16), 'VEC4', 5123, 34962, norm=True)
        I = np.concatenate(Is); s.m.append({'name': nome, 'primitives': [{'attributes': at, 'indices': s.poe(I.ravel(), 'SCALAR', 5125, 34963), 'material': mt}]}); s.n.append({'name': nome, 'mesh': len(s.m) - 1, 'translation': r4(onde, 5)}); s.tri[nome] = len(I); return len(I)
    def fim(s):
        j = {'asset': {'version': '2.0', 'generator': 'campo/interiores/blender/rua/exporta_rua.py'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(s.n)))}], 'nodes': s.n, 'meshes': s.m, 'materials': s.mt, 'accessors': s.a, 'bufferViews': s.v, 'buffers': [{'uri': s.nome + '.bin', 'byteLength': s.o}]}
        if s.im: j.update(textures=[{'source': i, 'sampler': 0} for i in range(len(s.im))], samplers=[{'wrapS': 10497, 'wrapT': 10497}], images=[{'uri': n} for n in s.im])
        json.dump(j, open(SAI + s.nome + '.gltf', 'w'), separators=(',', ':')); open(SAI + s.nome + '.bin', 'wb').write(b''.join(s.b)); print(s.nome, len(s.n), 'objetos', sum(s.tri.values()), 'triângulos', round(s.o / 1e6, 1), 'MB', flush=True)
def bruto(o, uvn):
    me = o.data; me.calc_loop_triangles(); nl = len(me.loops); lt = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('loops', lt); li = np.zeros(nl, np.int32); me.loops.foreach_get('vertex_index', li); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); no = np.zeros(nl * 3, np.float32); me.corner_normals.foreach_get('vector', no); m = np.array(o.matrix_world); uv = np.zeros(nl * 2, np.float32); uvn in me.uv_layers and me.uv_layers[uvn].data.foreach_get('uv', uv); return co.reshape(-1, 3).astype(float) @ m[:3, :3].T + m[:3, 3], no.reshape(-1, 3).astype(float) @ np.linalg.inv(m[:3, :3]), uv.reshape(-1, 2), li, lt, None
bpy.ops.wm.open_mainfile(filepath=TMP + 'rua_a.blend'); S = bpy.context.scene; [setattr(o, 'matrix_world', Matrix(json.load(open(TMP + 'lug.json'))[o['solto']])) for o in S.objects if o.get('solto')]; O = {o.name: o for o in S.objects if o.type == 'MESH'}; Rf, tf = RB, RL @ OB; A = {k: Arq(k) for k in ('chao', 'parede', 'porta', 'pecas', 'letreiro', 'vidro', 'solto')}
for n, a in (('calcada_e_guia', 'chao'), ('asfalto', 'chao'), ('parede_faixa', 'parede'), ('parede_esquerda', 'parede'), ('parede_direita', 'parede'), ('porta_direita_baixada', 'porta'), ('porta_esquerda_recolhida', 'porta')): o = O[n]; A[a].no(n, o.data, 'UVMap', A[a].mat('M_' + o['pronto'][2:], o['pronto']), Rf, tf, LO, o.matrix_world)
o = O['letreiro_face']; A['letreiro'].no('letreiro_face', o.data, 'UVMap', A['letreiro'].mat('M_rua_letreiro', 'T_rua_letreiro', emissiveTexture=A['letreiro'].img('T_rua_letreiro_brilho.jpg'), emissiveFactor=[1, 1, 1]), Rf, tf, LO, o.matrix_world)
for cj, tx, nm in (('pedra', 'pedra', 'degrau_toco_boca'), ('ferro', 'ferro', 'ferragem'), ('toldo', 'toldo', 'toldo'), ('papel', 'miudo', 'papeis'), ('verde', 'miudo', 'folhas_e_mato')): A['pecas'].cru(nm, [bruto(o, 'Assado') for o in O.values() if o.get('conj') == cj], A['pecas'].mat('M_rua_' + tx, 'T_rua_' + tx), Rf, tf, LO)
vd = A['vidro'].mat('M_rua_vidro', baseColorFactor=[.85, .92, .88, .18], metallicFactor=0., roughnessFactor=.05, alphaMode='BLEND'); o = next(o for o in O.values() if o.get('conj') == 'vidro' and not o.get('solto')); A['vidro'].cru('vidro_relogio', [bruto(o, 'UVMap')], vd, Rf, tf, LO)
SOL = []; SA = A['solto']
def unid(M, cen): m = np.array(M); R = m[:3, :3]; e = np.cbrt(np.linalg.det(R)); p = mundo(m[:3, :3] @ cen + m[:3, 3]); q = quat(RB @ (R / e) @ G0.T); return {'pos': r4(p), 'quat': r4(q, 5), 'esc': round(float(e), 3), 'unreal': {'pos_cm': ue(p), 'quat': r4([-q[0], -q[2], -q[1], q[3]], 5)}}
for n, o in sorted(O.items()):
    if not o.get('solto'): continue
    me = o.data; co = np.array([v.co for v in me.vertices]); bb = (co.min(0) + co.max(0)) / 2; cen = {'vassoura': [0, 0, .45], 'banquinho': [0, 0, .33], 'cavalete': [0, 0, .42], 'balde': [0, 0, .11], 'caixa_papelao': [0, 0, .10], 'coco': [0, 0, .083], 'copo': [0, 0, .042], 'gato': [0, 0, .08]}[n]; cen = np.array(cen); cj = o['conj']
    mt = vd2 if cj == 'vidro' and (vd2 := SA.mat('M_rua_vidro', baseColorFactor=[.85, .92, .88, .18], metallicFactor=0., roughnessFactor=.05, alphaMode='BLEND')) + 1 and 0 else SA.mat('M_rua_vidro', baseColorFactor=[.85, .92, .88, .18], metallicFactor=0., roughnessFactor=.05, alphaMode='BLEND') if cj == 'vidro' else SA.mat('M_rua_pelo', metallicFactor=0., roughnessFactor=.55) if cj == 'pelo' else SA.mat('M_rua_solto', 'T_rua_solto')
    nt = SA.no(n, me, 'Assado', mt, G0, -G0 @ cen, [0, 0, 0], None, cj == 'pelo'); SOL.append({'malha': n, 'arquivo': 'solto.gltf', 'massa_kg': o['kg'], 'material': o['mt'], 'triangulos': nt, 'unidades': [unid(o.matrix_world, cen)]})
[a.fim() for a in A.values()]
# ------------------------------------------------ peças que já existem: sacos, caixotes, fruta caída, bicicleta
from scipy.interpolate import RegularGridInterpolator as RG; from pinta import z_calc
def altura(x, y): h = [S.ray_cast(bpy.context.evaluated_depsgraph_get(), (x, y, 1.2), (0, 0, -1))]; return h[0][1].z
esc = {'calcada_e_guia', 'asfalto'}; [o.hide_set(o.name not in esc) for o in S.objects]; bpy.context.view_layer.update()
def chao(x, y, rz=0, d=.15, up=0.): a, b = (altura(x + d, y) - altura(x - d, y)) / (2 * d), (altura(x, y + d * .6) - altura(x, y - d * .6)) / (1.2 * d); z = max(altura(x + i * d, y + j * d * .8) - a * i * d - b * j * d * .8 for i in (-1, 0, 1) for j in (-1, 0, 1)); return Matrix.Translation((x, y, z)) @ Matrix.Rotation(-math.atan(a), 4, 'Y') @ Matrix.Rotation(math.atan(b), 4, 'X') @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Translation((0, 0, up))
QT = json.load(open(UN + 'prontos/quitanda/loja.json')); QM = {s['malha']: s for s in QT['soltos']}; ID = {}; [ID.setdefault(s['id'], []).append(s) for s in QT['soltos']]; EX = []
def ext(malha, arq, kg, mt, M): EX.append({'malha': malha, 'arquivo': arq, 'massa_kg': kg, 'material': mt, 'unidades': [unid(m, np.zeros(3)) for m in M]})
RX = lambda a, e: Matrix.Rotation(a, 4, e)
ext('saco_de_lixo', '../soltos/saco_de_lixo.glb', 6., 'plastico', [chao(.04, -9.99, .6, .12, .226), chao(.51, -10.02, 2.4, .12, .222), chao(.28, -9.84, 4.1, .12, .602) @ RX(.5, 'X')])
cx = [s for s in ID['caixote'] if s['medida_m'][1] < .15][:3]; h = cx[0]['medida_m'][1]
for i, (s, a) in enumerate(zip(cx, (.05, -.06, .16))): ext(s['malha'], '../quitanda/' + s['arquivo'], s['massa_kg'], s['material'], [chao(1.575, -9.98, .06, .20, h / 2 + i * (h + .002)) @ RX(a, 'Z')])
def fruta(i, M, k=0): s = ID[i][k]; ext(s['malha'], '../quitanda/' + s['arquivo'], s['massa_kg'], s['material'], M); return s
r_ = lambda i, k=0: min(ID[i][k]['medida_m']) / 2 * .97
fruta('laranja', [chao(2.62, -10.39, .3, .02, r_('laranja')), chao(2.21, -10.02, .3, .02, r_('laranja'))]); fruta('tomate', [chao(2.30, -9.90, 1, .02, r_('tomate'))])
bx = O['caixa_papelao'].matrix_world
for i, k, x, y, z, a in (('alface', 0, -.09, .0, .13, .4), ('banana', 0, .02, -.05, .23, 1.2), ('mamao', 0, .10, .01, .12, .9), ('tomate', 1, .0, -.10, .20, .2)):
    if i in ID: fruta(i, [bx @ Matrix.Translation((x, y, z)) @ RX(a, 'Z')], min(k, len(ID[i]) - 1))
def bici(x, y, rz): a = (altura(x + .5, y) - altura(x - .5, y)); z = max(altura(x + .48, y) - a * .48, altura(x - .435, y) + a * .435); return Matrix.Translation((x, y, z)) @ Matrix.Rotation(-math.atan(a), 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(.05, 4, 'X')
EX.append({'malha': '*', 'arquivo': '../../exporta/bicicleta/magrela.glb', 'massa_kg': 15., 'material': 'metal', 'nota': 'corrente_tranca visível: presa no poste da placa', 'unidades': [unid(bici(5.32, -9.90, .03), np.zeros(3))]})
# ------------------------------------------------ o vizinho: o chão e a pintura velhos com o buraco dos 8 m
def recorta(arq, nos, caixas, sai):
    j = json.load(open(UN + arq + '.gltf')); b = open(UN + arq + '.bin', 'rb').read(); a = Arq(sai); pasta = '../../' + os.path.dirname(arq) + '/'; T_ = {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5121: np.uint8}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
    def acc(i): q = j['accessors'][i]; v = j['bufferViews'][q['bufferView']]; t = T_[q['componentType']]; n = NC[q['type']]; f = np.frombuffer(b, t, n * q['count'], v.get('byteOffset', 0) + q.get('byteOffset', 0)).reshape(-1, n); return f.astype(float) / (np.iinfo(t).max if q.get('normalized') else 1)
    usados = []
    for nd in j['nodes']:
        if nd.get('name') not in nos: continue
        tr = np.array(nd.get('translation', [0, 0, 0]), float); pr = []; tot = 0
        for p in j['meshes'][nd['mesh']]['primitives']:
            at = {k: acc(v) for k, v in p['attributes'].items()}; I = acc(p['indices']).astype(int).reshape(-1, 3); K = list(at); Vx = np.concatenate([at[k] for k in K], 1); W = [at[k].shape[1] for k in K]; loc = lambda P: ((P + tr - LO) @ RL - OB) @ CB
            for x0, x1, y0, y1 in caixas:      # corta triângulo por triângulo nos quatro lados e joga fora o miolo
                L = loc(Vx[:, :3]); t = L[I]; fora = (t[:, :, 0].max(1) <= x0) | (t[:, :, 0].min(1) >= x1) | (t[:, :, 1].max(1) <= y0) | (t[:, :, 1].min(1) >= y1); fica = [I[fora]]; novo = []; base = len(Vx)
                for tri in I[~fora]:
                    pol = [Vx[k] for k in tri]
                    for ei, val, sg in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):      # a parte de fora sai inteira; a de dentro segue
                        if not pol: break
                        d = [sg * (loc(q[None, :3])[0][ei] - val) for q in pol]; de, fo = [], []
                        for q, r, dq, dr in zip(pol, pol[1:] + pol[:1], d, d[1:] + d[:1]):
                            (de if dq >= 0 else fo).append(q)
                            if (dq >= 0) != (dr >= 0): m = q + (r - q) * (dq / (dq - dr)); de.append(m); fo.append(m)
                        if len(fo) > 2: k0 = base + len(novo); novo += fo; fica.append(np.array([(k0, k0 + i, k0 + i + 1) for i in range(1, len(fo) - 1)]))
                        pol = de if len(de) > 2 else []
                Vx = np.concatenate([Vx, np.array(novo)]) if novo else Vx; I = np.concatenate(fica) if fica else I[:0]
            if not len(I): continue
            u, inv = np.unique(I, return_inverse=True); Vx = Vx[u]; I = inv.reshape(-1, 3); q = {}; c = 0
            for k, w in zip(K, W): v = Vx[:, c:c + w]; c += w; q[k] = a.poe((np.clip(v, 0, 1) * 65535).astype(np.uint16), f'VEC{w}', 5123, 34962, norm=True) if k.startswith('COLOR') else a.poe(v.astype(np.float32), f'VEC{w}', 5126, 34962, k == 'POSITION')
            if p['material'] not in usados: usados.append(p['material'])
            pr.append({'attributes': q, 'indices': a.poe(I.astype(np.uint32).ravel(), 'SCALAR', 5125, 34963), 'material': usados.index(p['material'])}); tot += len(I)
        a.m.append({'name': nd['name'], 'primitives': pr}); a.n.append({**{k: v for k, v in nd.items() if k != 'mesh'}, 'mesh': len(a.m) - 1}); a.tri[nd['name']] = tot
    a.mt = [j['materials'][i] for i in usados]; a.fim(); g = json.load(open(SAI + sai + '.gltf')); [g.__setitem__(k, j[k]) for k in ('textures', 'samplers') if k in j]
    if 'images' in j: g['images'] = [{**i, 'uri': pasta + i['uri']} for i in j['images']]
    json.dump(g, open(SAI + sai + '.gltf', 'w'), separators=(',', ':'))
BUR = [(-1.1, 6.9, -9.06, -9.0), (-1.1, 6.9, -15.43, -9.06)]; recorta('exporta/obra/40_chao', ['chao_039'], [(-1.1, 6.9, -15.43, -9.04)], 'vizinho_chao'); recorta('exporta/obra/40_pintura', ['faixas'], [(-1.1, 6.9, -15.43, -9.04)], 'vizinho_pintura'); recorta('exporta/obra/40_rua', ['recortes_000'], [(-1.1, 6.9, -15.43, -9.04)], 'vizinho_recortes')
[shutil.copy(TMP + n, SAI + n) for n in ('M_rua_agua_asfalto.png', 'M_rua_agua_calcada.png')]
f = r4(RB @ [0, -1, 0]); TB = -10.054; dr = [mundo((x, TB, 2.31)) for x in (-.17, 3.44)]
def lz(nome, p, tp, lm, k, tam, nota): q = mundo(p); return {'nome': nome, 'pos': r4(q), 'aponta': f, 'lumens': lm, 'kelvin': k, 'nota': nota, 'unreal': {'pos_cm': ue(q), 'tipo': tp, 'tamanho_cm': tam}}
tri = {k: sum(a.tri.values()) for k, a in A.items()}
json.dump({'trecho': 'frente da Quitanda do Nélson, 8 m', 'versao': '29/12', 'origem_no_jogo': [570, 0, 20], 'troca': {'some': {'40_chao.gltf': ['chao_039'], '40_pintura.gltf': ['faixas'], '40_rua.gltf': ['recortes_000', 'peca_026', 'peca_028'], 'loja/quitanda/fachada.gltf': ['porta_de_aco', 'placa_quitanda']}, 'entra': ['vizinho_chao', 'vizinho_pintura', 'vizinho_recortes', 'chao', 'parede', 'porta', 'pecas', 'letreiro', 'vidro', 'solto']}, 'soltos': SOL, 'de_fora': EX,
  'luzes': [lz('letreiro', (2.85, -9.36, 3.25), 'RectLight', 1550, 4300, [340, 66], 'cor amarelada do acrílico (1; 0,82; 0,42); o tubo do meio, em cima, está morto; a ponta de baixo da direita pisca')],
  'pingos': {'linha': [r4(p) for p in dr], 'unreal_cm': [ue(p) for p in dr], 'cada_m': .24, 'nota': 'pingo caindo de cada bico do bandô, 1 a 3 por segundo; bate na calçada onde a máscara M_rua_agua_calcada tem G'},
  'agua_corre': {'de': r4(mundo((-1.1, -10.4, 0))), 'para': r4(mundo((5.28, -10.36, 0))), 'nota': 'onde M_rua_agua_asfalto tem G: arraste a normal a 0,5 m/s nesse rumo'}, 'boca_de_lobo': r4(mundo((5.28, -10.31, -.42))), 'porta': {'gomo_m': .09, 'fechar_a_esquerda': {'objeto': 'porta_direita_baixada', 'desloca_m': r4(RB @ [-3.515, 0, 0])}}, 'triangulos': tri}, open(SAI + 'rua.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(tri, sum(tri.values()))
