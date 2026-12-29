# Grava em glTF (metros, Y para cima; origem: canto esquerdo de quem entra, no chão) com as texturas assadas, e o casa.json. python3 exporta.py
import sys, os, json, shutil, math; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy, numpy as np; from mathutils import Matrix
P_ = '/tmp/p/'; SAI = AQ + '/../../unreal/prontos/palmeiral/'; os.makedirs(SAI, exist_ok=True); [os.remove(SAI + f) for f in os.listdir(SAI) if f.endswith(('.gltf', '.bin')) or f.startswith('T_pm')]
CF = json.load(open(P_ + 'confere.json')); assert all(not v['travessias'] and not v['flutuando'] and all(u['passa'] for u in v['uso'].values()) for v in CF.values()), 'confere.py não está zerado: não exporto'
bpy.ops.wm.open_mainfile(filepath=P_ + 'casa.blend'); L = json.load(open(P_ + 'lugares.json')); O = {o.name: o for o in bpy.data.objects if o.type == 'MESH'}; G0 = np.array([[1., 0, 0], [0, 0, 1], [0, -1, 0]])
r4 = lambda v, k=4: [round(float(x), k) for x in v]; ue = lambda p: [round(float(v) * 100, 2) for v in (p[0], p[2], p[1])]
def quat(R): q = Matrix(np.asarray(R).tolist()).to_quaternion(); return [q.x, q.y, q.z, q.w]
KEL = {'aceso_tv': None, 'aceso_bulbo': [1, .62, .30], 'aceso_tubo': [1, .93, .80], 'aceso_mini': [1, .55, .20], 'aceso_abajur': [1, .60, .28], 'aceso_led': [1, .1, .06], 'aceso_lampada_nova': [1, .64, .33]}
FORCA = {'aceso_tv': .36, 'aceso_bulbo': 34, 'aceso_tubo': 13, 'aceso_mini': 16, 'aceso_abajur': 5, 'aceso_led': 6, 'aceso_lampada_nova': 22}
class Arq:
    def __init__(s, nome): s.nome = nome; s.b = []; s.o = 0; s.v = []; s.a = []; s.n = []; s.m = []; s.mt = []; s.im = []; s.tri = 0
    def poe(s, a, tp, ct, alvo, mm=False):
        b = a.tobytes(); b += b'\0' * (-len(b) % 4); s.v.append({'buffer': 0, 'byteOffset': s.o, 'byteLength': len(b), 'target': alvo}); s.o += len(b); s.b.append(b); q = {'bufferView': len(s.v) - 1, 'componentType': ct, 'count': a.size if tp == 'SCALAR' else len(a), 'type': tp}; mm and q.update(min=a.min(0).tolist(), max=a.max(0).tolist()); s.a.append(q); return len(s.a) - 1
    def img(s, n): n in s.im or s.im.append(n); shutil.copy(P_ + n, SAI + n); return {'index': s.im.index(n)}
    def mat(s, nome, conj=None, **x):
        for i, m in enumerate(s.mt):
            if m['name'] == nome: return i
        pb = {'metallicFactor': 0., 'roughnessFactor': 1.}; m = {'name': nome, 'doubleSided': True, 'pbrMetallicRoughness': pb}
        if conj: c, n, o = [s.img(f'T_pm_{conj}_{k}.jpg') for k in ('cor', 'normal', 'orm')]; pb.update(baseColorTexture=c, metallicRoughnessTexture=o, metallicFactor=1.); m.update(normalTexture=n, occlusionTexture=dict(o))
        for k, v in x.items(): (pb if k in ('baseColorFactor', 'metallicFactor', 'roughnessFactor', 'baseColorTexture') else m)[k] = v
        s.mt.append(m); return len(s.mt) - 1
    def esp(s, n):      # vidro e o que brilha
        if n.startswith('vidro'): return s.mat('M_pm_' + n, baseColorFactor=[.86, .93, .90, .28] if 'canelado' in n else [.92, .97, .95, .10], roughnessFactor=.15 if 'canelado' in n else .03, alphaMode='BLEND')
        if n == 'aceso_tv': shutil.copy(P_ + 'tv.png', P_ + 'T_pm_tv.png'); return s.mat('M_pm_aceso_tv', baseColorFactor=[.004, .004, .004, 1], roughnessFactor=.10, emissiveTexture=s.img('T_pm_tv.png'), emissiveFactor=[1, 1, 1])
        return s.mat('M_pm_' + n, baseColorFactor=[.8, .8, .76, 1], roughnessFactor=.3, emissiveFactor=KEL[n])
    def no(s, nome, o, conj, R, t, onde, nm=None):
        me = o.data; me.calc_loop_triangles(); T = me.loop_triangles; nt, nl = len(T), len(me.loops); mt = np.zeros(nt, np.int32); T.foreach_get('material_index', mt); lt = np.zeros(nt * 3, np.int32); T.foreach_get('loops', lt); li = np.zeros(nl, np.int32); me.loops.foreach_get('vertex_index', li); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); no = np.zeros(nl * 3, np.float32); me.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3); u0 = np.zeros(nl * 2, np.float32); me.uv_layers['UVMap'].data.foreach_get('uv', u0); u0 = u0.reshape(-1, 2); uv = np.load(f'{P_}uv_{o.name}.npy') if conj else u0; esps = {i: m.name for i, m in enumerate(me.materials) if m.name.startswith(('vidro', 'aceso')) and m.name != 'vidro_fosco'}; pr = []; tot = 0
        for g in sorted(set(mt)):
            pass
        for chave in [None] + sorted(set(esps.values())):
            sel = ~np.isin(mt, list(esps)) if chave is None else np.isin(mt, [i for i, n in esps.items() if n == chave])
            if not sel.any(): continue
            U = uv if chave is None else u0; lo = lt.reshape(-1, 3)[sel].ravel(); k = np.concatenate([li[lo][:, None], np.round(U[lo] * 16384).astype(np.int32), np.round(no[lo] * 60).astype(np.int32)], 1); k = np.ascontiguousarray(k).view([('', np.int32)] * k.shape[1]).ravel(); _, pri, inv = np.unique(k, return_index=True, return_inverse=True); q = lo[pri]; P = co[li[q]] @ np.asarray(R).T + t; N = no[q] @ np.asarray(R).T; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; I = inv.astype(np.uint32).reshape(-1, 3); T3 = P[I]; I = I[np.linalg.norm(np.cross(T3[:, 1] - T3[:, 0], T3[:, 2] - T3[:, 0]), axis=1) > 1e-12]; tot += len(I)
            at = {'POSITION': s.poe(P.astype(np.float32), 'VEC3', 5126, 34962, True), 'NORMAL': s.poe(N.astype(np.float32), 'VEC3', 5126, 34962), 'TEXCOORD_0': s.poe((U[q] * [1, -1] + [0, 1]).astype(np.float32), 'VEC2', 5126, 34962)}; pr.append({'attributes': at, 'indices': s.poe(I.ravel(), 'SCALAR', 5125, 34963), 'material': s.mat(nm or 'M_pm_' + conj, conj) if chave is None else s.esp(chave)})
        s.m.append({'name': nome, 'primitives': pr}); s.n.append({'name': nome, 'mesh': len(s.m) - 1, 'translation': r4(onde, 5)}); s.tri += tot; return tot
    def fim(s):
        j = {'asset': {'version': '2.0', 'generator': 'campo/palmeiral/blender/exporta.py'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(s.n)))}], 'nodes': s.n, 'meshes': s.m, 'materials': s.mt, 'accessors': s.a, 'bufferViews': s.v, 'buffers': [{'uri': s.nome + '.bin', 'byteLength': s.o}]}
        if s.im: j.update(textures=[{'source': i, 'sampler': 0} for i in range(len(s.im))], samplers=[{'wrapS': 10497, 'wrapT': 10497}], images=[{'uri': n} for n in s.im])
        json.dump(j, open(SAI + s.nome + '.gltf', 'w'), separators=(',', ':')); open(SAI + s.nome + '.bin', 'wb').write(b''.join(s.b)); print(s.nome, len(s.n), 'objetos', s.tri, 'triângulos', round(s.o / 1e6, 1), 'MB', flush=True)
A = {}; GR = {'parede': 'casca', 'chao': 'casca', 'quarto': 'quarto_provisorio'}; TR = {}
for k, q in sorted(L['fixo'].items()):
    if k.startswith('fora'): continue
    g = GR.get(q['conj'], 'moveis'); TR[k] = A.setdefault(g, Arq(g)).no(k, O['F_' + k], q['conj'], G0, np.zeros(3), [0, 0, 0], 'M_pm_voal' if k == 'cortina' else None)
PORTAS = []; NOTA = {'helice': 'ventilador'}
for k, q in sorted(L['mexe'].items()):
    m = np.array(q['M']); pv = G0 @ m[:3, 3]; TR[k] = A.setdefault('mexem', Arq('mexem')).no(k, O['X_' + k], q['conj'], G0 @ m[:3, :3], np.zeros(3), pv); ei = G0 @ m[:3, :3] @ {'Z': [0, 0, 1], 'X': [1, 0, 0]}[q['eixo']]
    PORTAS.append({'objeto': k, 'arquivo': 'mexem.gltf', 'tipo': q['tipo'], 'pivo': r4(pv), 'eixo': r4(ei), 'abre_graus': q['abre'], 'aberta_no_inicio_graus': q['aberta'], 'leva_junto': {'forno': ['pano_de_prato'], 'geladeira_porta_cima': ['desenho', 'ima_fruta (a de cima)'], 'geladeira_porta_baixo': ['conta_de_luz', 'lista', 'ima_fruta (a de baixo)'], 'porta_rua': ['cobrinha_da_porta (empurra)']}.get(k, []), **({'gira_rpm': 900} if q['tipo'] == 'ventilador' else {}), 'unreal': {'pivo_cm': ue(pv), 'eixo': r4([ei[0], ei[2], ei[1]])}})
SOL = []; VS = {'a': ['antes'], 'd': ['depois'], 'ad': ['antes', 'depois']}
for k, q in sorted(L['soltos'].items()):
    o = O['S_' + k]; me = o.data; me.calc_loop_triangles(); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3).astype(float); tr = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', tr); T3 = co[tr.reshape(-1, 3)]; vol = np.einsum('ij,ij->i', T3[:, 0], np.cross(T3[:, 1], T3[:, 2])) / 6; bb = (co.min(0) + co.max(0)) / 2; cen = (T3.sum(1) / 4 * vol[:, None]).sum(0) / vol.sum() if abs(vol.sum()) > 1e-9 else bb; cen = cen if (np.abs(cen - bb) < np.ptp(co, 0) * .35 + 1e-4).all() else bb
    g = 'solto_casinha' if q['conj'] == 'casinha' else 'solto_panos' if q['conj'] == 'panos_soltos' else 'solto_coisas'; nome = 'P_' + k; nt = A.setdefault(g, Arq(g)).no(nome, o, q['conj'], G0, -G0 @ cen, [0, 0, 0]); un = []
    for vs, m in q['un']: m = np.array(m); R = m[:3, :3]; e = np.cbrt(np.linalg.det(R)); p = G0 @ (R @ cen + m[:3, 3]); w = quat(G0 @ (R / e) @ G0.T); un.append({'quando': VS[vs], 'pos': r4(p), 'quat': r4(w, 5), 'esc': round(float(e), 3), 'unreal': {'pos_cm': ue(p), 'quat': r4([-w[0], -w[2], -w[1], w[3]], 5)}})
    SOL.append({'malha': nome, 'arquivo': g + '.gltf', 'id': k, 'massa_kg': q['massa'], 'material': q['material'], 'pano': q['mole'], 'dorme_ate_tocar': q['pend'], 'medida_m': r4(np.abs(G0 @ np.ptp(co, 0)), 3), 'triangulos': nt, 'unidades': un})
for a in A.values(): a.fim()
sys.argv = ['x']; src = open(AQ + '/confere.py').read(); ns = {}; exec(src[src.index('W, D, H ='):src.index('def geo(')] + 'import itertools\nclass C: pass\ndef caixa(n, *a): return {"nome": n, "c": a}\n' + src[src.index('e = .0035'):src.index("G = {o.name")], ns)
def cxj(n, x0, x1, y0, y1, z0, z1): c = [(x0 + x1) / 2, (z0 + z1) / 2, -(y0 + y1) / 2]; h = [(x1 - x0) / 2, (z1 - z0) / 2, (y1 - y0) / 2]; return {'nome': n, 'centro': r4(c), 'meio': r4(h), 'unreal': {'centro_cm': ue(c), 'meio_cm': [round(v * 100, 1) for v in (h[0], h[2], h[1])]}}
COL = [cxj(b['nome'], *b['c']) for b in ns['OB']]
for k in ('fogao', 'botijao', 'pia', 'geladeira', 'rack', 'tv', 'prateleira', 'ventilador', 'assentos', 'encostos'): o = O['F_' + k]; v = np.array([c[:] for c in o.bound_box]); a, b = v.min(0), v.max(0); COL.append(cxj(k, a[0], b[0], a[1], b[1], a[2], b[2]))
COL += [cxj('braco do sofa', .068, .86, y - .038, y + .038, 0, .60) for y in (1.53 - .615, 1.53 + .615)]
LU = [{'nome': l['nome'], 'quando': VS[l['v']], 'pos': r4(G0 @ l['p']), 'kelvin': l['k'], 'lumens': l['lm'], 'tipo': l['tipo'], **({'raio_fonte_m': l['raio']} if l['tipo'] == 'PointLight' else {'tamanho_m': l['tam'], 'aponta': r4(G0 @ np.array(l['dire']) / np.linalg.norm(l['dire']))}), 'material_que_acende': l['mat'] and 'M_pm_' + l['mat'], 'nota': l['nota'], 'unreal': {'pos_cm': ue(G0 @ l['p'])}} for l in L['luz']]
fx = sum(a.tri for n, a in A.items() if not n.startswith('solto')); tela = {v: sum(s['triangulos'] for s in SOL for u in s['unidades'] if v in u['quando']) for v in ('antes', 'depois')}
json.dump({'lugar': 'Conjunto Palmeiral, casa 7: sala com cozinha', 'etapa': 1, 'origem': 'chão, canto esquerdo de quem entra pela porta da rua; X para a direita, Y para cima, -Z para dentro da casa', 'versoes': {'antes': 'antes dela chegar', 'depois': 'uma semana depois'}, 'regra_da_versao': 'fixo, porta e parede são os mesmos; só muda o que está em soltos e em luzes, pelo campo quando', 'acende': {'M_pm_aceso_tv': {'antes': 1, 'depois': 0}}, 'forca_do_emissivo_na_foto': {'M_pm_' + k: v for k, v in FORCA.items()}, 'portas': PORTAS, 'luzes': LU, 'colisao': COL, 'triangulos': {'fixo': fx, 'solto_guardado': sum(s['triangulos'] for s in SOL), 'solto_na_tela': tela}, 'conferencia': CF, 'soltos': SOL}, open(SAI + 'casa.json', 'w'), ensure_ascii=False, separators=(',', ':')); print('fixo', fx, 'na tela', tela)
