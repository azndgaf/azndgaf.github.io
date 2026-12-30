# Grava em glTF (metros, Y para cima; origem: canto esquerdo de quem entra, no chão) com as texturas assadas, e o casa.json. python3 exporta.py
from sobrado_med import ES
import sys, os, json, shutil, math; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy, numpy as np; from mathutils import Matrix
P_ = os.environ.get('CASA_DIR', '/tmp/p/'); SAI = AQ + '/../../unreal/prontos/' + os.environ.get('CASA_SAI', 'palmeiral') + '/'; os.makedirs(SAI, exist_ok=True); [os.remove(SAI + f) for f in os.listdir(SAI) if f.endswith(('.gltf', '.bin')) or f.startswith('T_pm')]
CF = json.load(open(os.environ.get('DE', P_) + 'confere.json')); assert all(not v['travessias'] and not v['flutuando'] and all(u['passa'] for u in v['uso'].values()) for v in CF.values()), 'confere.py não está zerado: não exporto'
DE, SEM = os.environ.get('DE', P_), tuple(x for x in os.environ.get('SEM', '').split(',') if x); bpy.ops.wm.open_mainfile(filepath=DE + 'casa.blend'); L = json.load(open(DE + 'lugares.json')); fica = lambda k, q: not (q.get('conj') or 'x').startswith(SEM or ('#',)) and not k.startswith(SEM or ('#',)); L['fixo'] = {k: q for k, q in L['fixo'].items() if fica(k, q)}; L['soltos'] = {k: q for k, q in L['soltos'].items() if fica(k, q)};      # SEM=banho,quintal: deixa de fora o cômodo que ainda não passou
if 1:
    O = {o.name: o for o in bpy.data.objects if o.type == 'MESH'}; G0 = np.array([[1., 0, 0], [0, 0, 1], [0, -1, 0]])
r4 = lambda v, k=4: [round(float(x), k) for x in v]; ue = lambda p: [round(float(v) * 100, 2) for v in (p[0], p[2], p[1])]
def quat(R): q = Matrix(np.asarray(R).tolist()).to_quaternion(); return [q.x, q.y, q.z, q.w]
MENOR = ('T_pm_solto_miudo_cor.jpg', 'T_pm_quintal_cor.jpg', 'T_pm_panos_soltos_cor.jpg')      # 4K que não se nota: vai em 2K
METADE = ('casinha_normal', 'quarto_coisas_normal', 'cima_normal', 'solto_miudo_orm', 'panos_soltos_orm', 'cozinha_orm', 'sala_orm', 'chao_orm')      # 2K que vai em 1K, para a casa caber em 260 MB
def MEIO(n): from PIL import Image; Image.open(P_ + n).resize((2048, 2048), Image.LANCZOS).save(SAI + n, quality=92)
def UM_K(n): from PIL import Image; Image.open(P_ + n).resize((1024, 1024), Image.LANCZOS).save(SAI + n, quality=92)
ROLO = ('parede',) if os.environ.get('CASA') == 'edicula' else ('parede', 'parede_fundo', 'cima', 'quarto_p1', 'quarto_p2')      # parede pintada: ganha a segunda UV, em metros / 0,32, para a casca do rolo
KEL = {'aceso_tv': None, 'aceso_bulbo': [1, .62, .30], 'aceso_tubo': [1, .93, .80], 'aceso_mini': [1, .55, .20], 'aceso_abajur': [1, .60, .28], 'aceso_led': [1, .1, .06], 'aceso_lampada_quarto': [.92, .96, 1], 'aceso_banho': [1, .93, .82], 'aceso_tartaruga': [1, .66, .36], 'aceso_lampada_nova': [1, .64, .33], 'aceso_chama': [1, .52, .16], 'aceso_anel': [1, .90, .78], 'aceso_uv': [.32, .22, 1.]}
FORCA = {'aceso_tv': .36, 'aceso_bulbo': 34, 'aceso_tubo': 13, 'aceso_mini': 16, 'aceso_abajur': 5, 'aceso_led': 6, 'aceso_lampada_quarto': 20, 'aceso_banho': 16, 'aceso_tartaruga': 9, 'aceso_lampada_nova': 22, 'aceso_chama': 30, 'aceso_anel': 12, 'aceso_uv': 7}
def UVD(o, conj):      # textura da peça: a dela, a da peça copiada, ou a de outra peça já assada, parte por parte
    q = (L['fixo'] if o.name[0] == 'F' else L['mexe'] if o.name[0] == 'X' else L['soltos'])[o.name[2:]]
    if q.get('copia'): return np.load(f'{P_}uv_{q["copia"]}.npy')
    if not q.get('reusa'): return np.load(f'{P_}uv_{o.name}.npy')
    def le(o):
        me = o.data; nl = len(me.loops); li = np.zeros(nl, np.int32); me.loops.foreach_get('vertex_index', li); nv = len(me.vertices); a = np.zeros(nv * 3, np.float32); me.attributes['Loc'].data.foreach_get('vector', a); b = np.zeros(nv, np.float32); me.attributes['Parte'].data.foreach_get('value', b); return li, a.reshape(-1, 3), np.round(b).astype(int)
    s = O['F_' + q['reusa']]; li, lo, pa = le(s); us = np.load(f'{P_}uv_{s.name}.npy'); F = {}; rg = np.random.default_rng(len(o.data.loops)); from collections import defaultdict; F = defaultdict(list)
    maior = {}
    for p in s.data.polygons:
        k = pa[li[p.loop_start]]
        if p.area > maior.get(k, (0,))[0]: maior[k] = (p.area, p)
    for k, (ar, p) in maior.items():
        ix = np.arange(p.loop_start, p.loop_start + p.loop_total); X = lo[li[ix]]; ei = [i for i in range(3) if i != np.ptp(X, 0).argmin()]; w = np.array([s.data.vertices[v].co for v in p.vertices]).mean(0)
        if q['reusa'] == 'chao' and ar < .2 and (ar < .106 or not (.95 < w[0] < 2.9 and .5 < w[1] < 3.6)): continue      # só peça inteira, no meio da sala, longe da sombra dos móveis
        A = np.linalg.lstsq(np.c_[X[:, ei], np.ones(len(X))], us[ix], rcond=None)[0]; KI = s.data.uv_layers['UVMap'].data; F[s.data.materials[p.material_index].name + (str(int(4 * np.mean([KI[int(i)].uv[0] for i in ix]))) if q['reusa'] == 'azulejo' else '')].append((ei, A, np.ptp(X, 0)[ei]))
    li, lo, pa = le(o); uv = np.zeros((len(li), 2), np.float32); mp = {}
    for p in o.data.polygons: mp.setdefault(pa[li[p.loop_start]], o.data.materials[p.material_index].name + (str(int(4 * o.data.uv_layers['UVMap'].data[p.loop_start].uv[0])) if q['reusa'] == 'azulejo' else ''))
    for k in range(pa.max() + 1): m = pa[li] == k; X = lo[li[m]]; c = F[mp[k]]; g_ = [z for z in c if (np.ptp(X, 0)[z[0]] <= z[2] + .012).all()] or c; ei, A, _ = g_[rg.integers(len(g_))]; uv[m] = np.c_[X[:, ei], np.ones(m.sum())] @ A
    return uv
class Arq:
    def __init__(s, nome): s.nome = nome; s.b = []; s.o = 0; s.v = []; s.a = []; s.n = []; s.m = []; s.mt = []; s.im = []; s.tri = 0
    def poe(s, a, tp, ct, alvo, mm=False, norm=False):
        b = a.tobytes(); b += b'\0' * (-len(b) % 4); s.v.append({'buffer': 0, 'byteOffset': s.o, 'byteLength': len(b), 'target': alvo}); s.o += len(b); s.b.append(b); q = {'bufferView': len(s.v) - 1, 'componentType': ct, 'count': a.size if tp == 'SCALAR' else len(a), 'type': tp}; mm and q.update(min=a.min(0).tolist(), max=a.max(0).tolist()); norm and q.update(normalized=True); s.a.append(q); return len(s.a) - 1
    def img(s, n): n in s.im or s.im.append(n); os.path.exists(SAI + n) or (MEIO(n) if n in MENOR else UM_K(n) if not EDI and n[5:-4] in METADE else shutil.copy(P_ + n, SAI + n)); return {'index': s.im.index(n)}
    def mat(s, nome, conj=None, **x):
        for i, m in enumerate(s.mt):
            if m['name'] == nome: return i
        pb = {'metallicFactor': 0., 'roughnessFactor': 1.}; m = {'name': nome, 'doubleSided': True, 'pbrMetallicRoughness': pb}
        if conj: c, n, o = [s.img(f'T_pm_{conj}_{k}.jpg') for k in ('cor', 'normal', 'orm')]; pb.update(baseColorTexture=c, metallicRoughnessTexture=o, metallicFactor=1.); m.update(normalTexture=n, occlusionTexture=dict(o))
        for k, v in x.items(): (pb if k in ('baseColorFactor', 'metallicFactor', 'roughnessFactor', 'baseColorTexture') else m)[k] = v
        s.mt.append(m); return len(s.mt) - 1
    def esp(s, n):      # vidro, espelho e o que brilha
        n = n.split('.')[0]
        if n == 'espelho': return s.mat('M_pm_espelho', baseColorFactor=[.90, .92, .91, 1], metallicFactor=1., roughnessFactor=.035)
        if n.startswith('vidro'): return s.mat('M_pm_' + n, baseColorFactor=[.86, .93, .90, .28] if 'canelado' in n else [.92, .97, .95, .10], roughnessFactor=.15 if 'canelado' in n else .03, alphaMode='BLEND')
        if n == 'aceso_tv': shutil.copy(P_ + 'tv.png', P_ + 'T_pm_tv.png'); return s.mat('M_pm_aceso_tv', baseColorFactor=[.004, .004, .004, 1], roughnessFactor=.10, emissiveTexture=s.img('T_pm_tv.png'), emissiveFactor=[1, 1, 1])
        return s.mat('M_pm_' + n, baseColorFactor=[.8, .8, .76, 1], roughnessFactor=.3, emissiveFactor=KEL[n])
    def no(s, nome, o, conj, R, t, onde, nm=None):
        me = o.data; me.calc_loop_triangles(); T = me.loop_triangles; nt, nl = len(T), len(me.loops); mt = np.zeros(nt, np.int32); T.foreach_get('material_index', mt); lt = np.zeros(nt * 3, np.int32); T.foreach_get('loops', lt); li = np.zeros(nl, np.int32); me.loops.foreach_get('vertex_index', li); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); no = np.zeros(nl * 3, np.float32); me.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3); u0 = np.zeros(nl * 2, np.float32); me.uv_layers['UVMap'].data.foreach_get('uv', u0); u0 = u0.reshape(-1, 2); uv = UVD(o, conj) if conj else u0; esps = {i: m.name for i, m in enumerate(me.materials) if m.name.startswith(('vidro', 'aceso', 'espelho')) and m.name != 'vidro_fosco'}; pr = []; tot = 0
        for g in sorted(set(mt)):
            pass
        for chave in [None] + sorted(set(esps.values())):
            sel = ~np.isin(mt, list(esps)) if chave is None else np.isin(mt, [i for i, n in esps.items() if n == chave])
            if not sel.any(): continue
            U = uv if chave is None else u0; lo = lt.reshape(-1, 3)[sel].ravel(); k = np.concatenate([li[lo][:, None], np.round(U[lo] * 16384).astype(np.int32), np.round(no[lo] * 60).astype(np.int32)], 1); k = np.ascontiguousarray(k).view([('', np.int32)] * k.shape[1]).ravel(); _, pri, inv = np.unique(k, return_index=True, return_inverse=True); q = lo[pri]; P = co[li[q]] @ np.asarray(R).T + t; N = no[q] @ np.asarray(R).T; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; I = inv.astype(np.uint32).reshape(-1, 3); T3 = P[I]; I = I[np.linalg.norm(np.cross(T3[:, 1] - T3[:, 0], T3[:, 2] - T3[:, 0]), axis=1) > 1e-12]; tot += len(I)
            at = {'POSITION': s.poe(P.astype(np.float32), 'VEC3', 5126, 34962, True), 'NORMAL': s.poe(N.astype(np.float32), 'VEC3', 5126, 34962), 'TEXCOORD_0': s.poe((U[q] * [1, -1] + [0, 1]).astype(np.float32), 'VEC2', 5126, 34962)}; pz = me.attributes.get('Preso')
            if conj in ROLO and chave is None: ax = np.abs(N).argmax(1); at['TEXCOORD_1'] = s.poe(((np.where(ax == 0, P[:, 2], P[:, 0])[:, None] * [1, 0] + np.where(ax == 1, P[:, 2], -P[:, 1])[:, None] * [0, 1]) / .32).astype(np.float32), 'VEC2', 5126, 34962)
            if pz is not None: pv_ = np.zeros(len(me.vertices), np.float32); pz.data.foreach_get('value', pv_); at['COLOR_0'] = s.poe((np.c_[pv_[li[q]], np.zeros((len(q), 2)), np.ones(len(q))] * 65535).astype(np.uint16), 'VEC4', 5123, 34962, norm=True)
            pass; pr.append({'attributes': at, 'indices': s.poe(I.ravel(), 'SCALAR', 5125, 34963), 'material': s.mat(nm or 'M_pm_' + conj, conj) if chave is None else s.esp(chave)})
        s.m.append({'name': nome, 'primitives': pr}); s.n.append({'name': nome, 'mesh': len(s.m) - 1, 'translation': r4(onde, 5)}); s.tri += tot; return tot
    def fim(s):
        j = {'asset': {'version': '2.0', 'generator': 'campo/palmeiral/blender/exporta.py'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(s.n)))}], 'nodes': s.n, 'meshes': s.m, 'materials': s.mt, 'accessors': s.a, 'bufferViews': s.v, 'buffers': [{'uri': s.nome + '.bin', 'byteLength': s.o}]}
        if s.im: j.update(textures=[{'source': i, 'sampler': 0} for i in range(len(s.im))], samplers=[{'wrapS': 10497, 'wrapT': 10497}], images=[{'uri': n} for n in s.im])
        json.dump(j, open(SAI + s.nome + '.gltf', 'w'), separators=(',', ':')); open(SAI + s.nome + '.bin', 'wb').write(b''.join(s.b)); print(s.nome, len(s.n), 'objetos', s.tri, 'triângulos', round(s.o / 1e6, 1), 'MB', flush=True)
MF = lambda k: np.array(O['F_' + k].matrix_world); A = {}      # um arquivo por andar: o de cima só carrega quando ele sobe
EDI = os.environ.get('CASA') == 'edicula'
def ANDAR(k, pre, m=None):
    if EDI: return ''
    o = O[pre + k]; m = np.array(m if m is not None else o.matrix_world); v = np.array([c[:] for c in o.bound_box]) @ m[:3, :3].T + m[:3, 3]; return 'quintal_' if k.startswith('quintal') or v[:, 1].min() > 8.10 else 'cima_' if v[:, 2].min() > 2.55 else ''
CONJ_CASCA = ('casca', 'fachada', 'parede', 'parede_fundo', 'azulejo', 'chao', 'cima', 'quarto_p1', 'quarto_p2', 'quarto_piso', 'quintal'); TR = {}
for k, q in sorted(L['fixo'].items()):
    if k.startswith('fora'): continue
    g = 'escada' if q['conj'] == 'escada' and k.startswith(('escada', 'corrimao', 'guarda')) else ANDAR(k, 'F_') + ('casca' if q['conj'] in CONJ_CASCA else 'moveis'); TR[k] = A.setdefault(g, Arq(g)).no(k, O['F_' + k], q['conj'], G0 @ MF(k)[:3, :3], np.zeros(3), G0 @ MF(k)[:3, 3], 'M_pm_voal' if (q.get('copia') or k).replace('F_', '') in ('cortina', 'cortina_2', 'cortina_barra', 'cortina_2_barra') else None)
PORTAS = []; NOTA = {'helice': 'ventilador'}
for k, q in sorted(L['mexe'].items()):
    m = np.array(q['M']); pv = G0 @ m[:3, 3]; TR[k] = A.setdefault(ANDAR(k, 'X_', m) + 'mexem', Arq(ANDAR(k, 'X_', m) + 'mexem')).no(k, O['X_' + k], q['conj'], G0 @ m[:3, :3], np.zeros(3), pv); ei = G0 @ m[:3, :3] @ {'Z': [0, 0, 1], 'X': [1, 0, 0]}[q['eixo']]
    PORTAS.append({'objeto': k, 'arquivo': ANDAR(k, 'X_', m) + 'mexem.gltf', 'tipo': q['tipo'], 'pivo': r4(pv), 'eixo': r4(ei), 'abre_graus': q['abre'], 'aberta_no_inicio_graus': q['aberta'], 'leva_junto': {'forno': ['pano_de_prato'], 'geladeira_porta_cima': ['desenho', 'ima_fruta (a de cima)'], 'geladeira_porta_baixo': ['conta_de_luz', 'lista', 'ima_fruta (a de baixo)'], 'porta_rua': ['cobrinha_da_porta (empurra)']}.get(k, []), **({'gira_rpm': 900} if q['tipo'] == 'ventilador' else {}), 'unreal': {'pivo_cm': ue(pv), 'eixo': r4([ei[0], ei[2], ei[1]])}})
SOL = []; VS = {'a': ['antes'], 'd': ['depois'], 'ad': ['antes', 'depois']}
for k, q in sorted(L['soltos'].items()):
    o = O['S_' + k]; me = o.data; me.calc_loop_triangles(); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3).astype(float); tr = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', tr); T3 = co[tr.reshape(-1, 3)]; vol = np.einsum('ij,ij->i', T3[:, 0], np.cross(T3[:, 1], T3[:, 2])) / 6; bb = (co.min(0) + co.max(0)) / 2; cen = (T3.sum(1) / 4 * vol[:, None]).sum(0) / vol.sum() if abs(vol.sum()) > 1e-9 else bb; cen = cen if (np.abs(cen - bb) < np.ptp(co, 0) * .35 + 1e-4).all() else bb
    g = 'solto_casinha' if q['conj'] == 'casinha' else 'solto_panos' if q['conj'] == 'panos_soltos' else 'solto_coisas'; an_ = {ANDAR(k, 'S_', m) for _, m in q['un']}; g = f'{an_.pop()}solto' if len(an_) == 1 and '' not in an_ else g; nome = 'P_' + k; nt = A.setdefault(g, Arq(g)).no(nome, o, q['conj'], G0, -G0 @ cen, [0, 0, 0]); un = []
    for vs, m in q['un']: m = np.array(m); R = m[:3, :3]; e = np.cbrt(np.linalg.det(R)); p = G0 @ (R @ cen + m[:3, 3]); w = quat(G0 @ (R / e) @ G0.T); un.append({'quando': VS[vs], 'pos': r4(p), 'quat': r4(w, 5), 'esc': round(float(e), 3), 'unreal': {'pos_cm': ue(p), 'quat': r4([-w[0], -w[2], -w[1], w[3]], 5)}})
    SOL.append({'malha': nome, 'arquivo': g + '.gltf', 'id': k, 'massa_kg': q['massa'], 'material': q['material'], 'pano': q['mole'], 'dorme_ate_tocar': q['pend'], 'medida_m': r4(np.abs(G0 @ np.ptp(co, 0)), 3), 'triangulos': nt, 'unidades': un})
for a in A.values(): a.fim()
[shutil.copy(P_ + f'T_pm_rolo_{k}.jpg', SAI) for k in ('normal', 'mascara')]
sys.argv = ['x']; src = open(AQ + '/confere.py').read(); ns = {}; exec('from sobrado_med import *\nimport itertools\nclass C: pass\ndef caixa(n, *a): return {"nome": n, "c": a}\n' + src[src.index('e = .0035'):src.index("G = {o.name")].replace('chanfro(), ', "caixa('laje', 0, W, YL - CH, YL, Z0L + CH, Z1L), "), ns)
def cxj(n, x0, x1, y0, y1, z0, z1): c = [(x0 + x1) / 2, (z0 + z1) / 2, -(y0 + y1) / 2]; h = [(x1 - x0) / 2, (z1 - z0) / 2, (y1 - y0) / 2]; return {'nome': n, 'centro': r4(c), 'meio': r4(h), 'unreal': {'centro_cm': ue(c), 'meio_cm': [round(v * 100, 1) for v in (h[0], h[2], h[1])]}}
COL = [cxj(b['nome'], *b['c']) for b in ns['OB']]
for k in ('mesa_de_unha', 'bancada', 'estrado', 'estante_de_esmalte') if EDI else ('fogao', 'botijao', 'pia', 'geladeira', 'rack', 'tv', 'prateleira', 'ventilador', 'bancada', 'paneleiro', 'assentos', 'encostos'): o = O['F_' + k]; v = np.array([c[:] for c in o.bound_box]); M4 = np.array(o.matrix_world); v = v @ M4[:3, :3].T + M4[:3, 3]; a, b = v.min(0), v.max(0); COL.append(cxj(k, a[0], b[0], a[1], b[1], a[2], b[2]))
COL += [] if EDI else [cxj('braco do sofa', 2.585 - .86, 2.585 - .068, y - .038, y + .038, 0, .60) for y in (3.39 - 1.53 - .615, 3.39 - 1.53 + .615)] + [cxj('escada', ES['x0'], ES['x1'], ES['y0'] + i * ES['p'], ES['y0'] + (i + 1) * ES['p'], max(0, (i + 1) * ES['e'] - .30) if i > 6 else 0, (i + 1) * ES['e']) for i in range(14)]
LU = [{'nome': l['nome'], 'quando': VS[l['v']], 'pos': r4(G0 @ l['p']), 'kelvin': l['k'], 'lumens': l['lm'], 'tipo': l['tipo'], **({'raio_fonte_m': l['raio']} if l['tipo'] == 'PointLight' else {'tamanho_m': l['tam'], 'aponta': r4(G0 @ np.array(l['dire']) / np.linalg.norm(l['dire']))}), 'material_que_acende': l['mat'] and 'M_pm_' + l['mat'], 'nota': l['nota'], 'unreal': {'pos_cm': ue(G0 @ l['p'])}} for l in L['luz']]
TECJ = []      # campo/unreal/TECIDO.md
onde_ = {**{k: ('fixo', k) for k in L['fixo']}, **{k: ('solto', 'P_' + k) for k in L['soltos']}}
for k in onde_:
    b = k.replace('quarto_', '') if k not in L['tecidos'] else k; q = L['tecidos'].get(k) or (L['fixo'].get(k, {}).get('copia') and L['tecidos'].get(L['fixo'][k]['copia'][2:]))
    if not q: continue
    pre = 'quarto_' if k != b else ''; TECJ.append({'malha': onde_[k][1], 'solto': onde_[k][0] == 'solto', 'tipo': q['tipo'], 'g_m2': q['gsm'], 'vertices': q['vertices'], 'preso': {'onde': 'cor de vértice vermelha, 1 = preso', 'vertices_presos': q['presos']}, 'corre_no_varao': q['corre'], 'varao': q['varao'] and pre + q['varao'], 'argolas': q['argolas'] and 'P_' + q['argolas'], 'sai_na_mao': q['mao'], 'bate_em': [(pre + z if pre + z in onde_ else z) for z in q['bate'] if pre + z in onde_ or z in onde_ or z in L['mexe']] + ['jogador'], 'bainha': q['barra'] and (('P_' if onde_[k][0] == 'solto' else '') + pre + q['barra']), 'nota': q['nota']})
ESC = [dict(z, pos=r4(G0 @ z['pos']), unreal={'pos_cm': ue(G0 @ z['pos'])}) for z in L.get('esconderijos', []) if not z['comodo'].startswith(SEM or ('#',))]
fx = sum(a.tri for n, a in A.items() if not n.startswith('solto')); tela = {v: sum(s['triangulos'] for s in SOL for u in s['unidades'] if v in u['quando']) for v in ('antes', 'depois')}
json.dump({'lugar': 'Conjunto Palmeiral, casa 16: a edícula da Nair' if EDI else 'Conjunto Palmeiral, casa 14: o sobrado dele', 'etapa': 2, 'origem': 'chão, canto esquerdo de quem entra; X para a direita, Y para cima, -Z para dentro', 'versoes': {'antes': 'uma só', 'depois': 'igual ao antes'} if EDI else {'antes': 'antes dela chegar', 'depois': 'uma semana depois'}, 'regra_da_versao': 'fixo, porta e parede são os mesmos; só muda o que está em soltos e em luzes, pelo campo quando', 'acende': {'M_pm_aceso_tv': {'antes': 1, 'depois': 0}}, 'forca_do_emissivo_na_foto': {'M_pm_' + k: v for k, v in FORCA.items()}, 'portas': PORTAS, 'luzes': LU, 'colisao': COL, 'triangulos': {'fixo': fx, 'solto_guardado': sum(s['triangulos'] for s in SOL), 'solto_na_tela': tela}, 'conferencia': CF, 'tecidos': TECJ, 'esconderijos': ESC, 'detalhe': {'o_que_e': 'casca do rolo, 0,2 mm de altura, repete a cada 32 cm', 'materiais': ['M_pm_' + k for k in ROLO], 'uv': 'TEXCOORD_1, ja em repeticoes', 'normal': 'T_pm_rolo_normal.jpg', 'mascara': 'T_pm_rolo_mascara.jpg', 'canais': 'R altura, G rugosidade (0,5 = nao muda; soma G - 0,5), B vazio', 'some_a_partir_de_m': 4}, 'soltos': SOL}, open(SAI + 'casa.json', 'w'), ensure_ascii=False, separators=(',', ':')); print('fixo', fx, 'na tela', tela)

if EDI:      # nomes próprios, para não trocar com os do sobrado 14; só a casca do rolo é a mesma
    for f in list(os.listdir(SAI)):
        if f.startswith('T_pm_') and 'rolo' not in f: os.replace(SAI + f, SAI + f.replace('T_pm_', 'T_pn_'))
        elif f.endswith(('.gltf', '.json')): t = open(SAI + f).read().replace('T_pm_rolo', 'T_@@').replace('T_pm_', 'T_pn_').replace('M_pm_', 'M_pn_').replace('T_@@', 'T_pm_rolo'); open(SAI + f, 'w').write(t)
