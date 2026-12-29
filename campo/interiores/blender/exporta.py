# Grava tudo em glTF na origem (570, 0, 20) do jogo, com as texturas assadas, e o loja.json. python3 exporta.py
import sys, os, json, shutil; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy, numpy as np; from mathutils import Matrix, Vector
TMP = '/tmp/c/'; SAI = AQ + '/../../unreal/prontos/quitanda/'; os.makedirs(SAI, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=TMP + 'loja.blend'); S = bpy.context.scene; LG = json.load(open(TMP + 'lugares.json')); VE = json.load(open(AQ + '/../../unreal/exporta/loja/quitanda/loja.json'))
t = open(AQ + '/assa.py').read(); NM = {k: v['nome'] for k, v in LG['soltos'].items()}; [NM.setdefault(o.name, o.data['solto']) for o in S.objects if o.name.startswith('S_')]; exec(t[t.index('FR1 ='):t.index('RES =')], globals())
gi = -1.6; import math
F = next(l for l in json.load(open(AQ + '/../../unreal/exporta/obra/dados/quadra1-lojas.json'))['lojas'] if l['id'] == 'o2:2'); gi = F['giro']; ry = lambda a: np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); FO = np.array(F['origem']) - [570., 0, 20]; RL = ry(gi) @ ry(np.pi); LO = FO + ry(gi) @ np.array([3., 0, -.36])
CB = np.array([[-1., 0, 0], [0, 0, 1], [0, 1, 0]]); OB = np.array([5.85, 0, 8.70]); RB = RL @ CB; G0 = np.array([[1., 0, 0], [0, 0, 1], [0, -1, 0]])      # Blender -> mundo; Blender -> glTF da malha solta
mundo = lambda p: LO + RL @ (CB @ np.array(p, float) + OB); r4 = lambda v, k=4: [round(float(x), k) for x in v]; ue = lambda p: [round(float(v) * 100, 2) for v in (p[0], p[2], p[1])]
def quat(R): q = Matrix(R.tolist()).to_quaternion(); return [q.x, q.y, q.z, q.w]
TEX = lambda c: [f'T_qt_{c}_cor.jpg', f'T_qt_{c}_normal.jpg', f'T_qt_{c}_orm.jpg']
class Arq:
    def __init__(s, nome): s.nome = nome; s.b = []; s.o = 0; s.v = []; s.a = []; s.n = []; s.m = []; s.mt = []; s.im = []; s.tri = {}
    def poe(s, a, tp, ct, alvo, mm=False, norm=False):
        b = a.tobytes(); b += b'\0' * (-len(b) % 4); s.v.append({'buffer': 0, 'byteOffset': s.o, 'byteLength': len(b), 'target': alvo}); s.o += len(b); s.b.append(b); q = {'bufferView': len(s.v) - 1, 'componentType': ct, 'count': a.size if tp == 'SCALAR' else len(a), 'type': tp}; mm and q.update(min=a.min(0).tolist(), max=a.max(0).tolist()); norm and q.update(normalized=True); s.a.append(q); return len(s.a) - 1
    def img(s, n): n in s.im or s.im.append(n); os.path.exists(SAI + n) or shutil.copy(TMP + n, SAI + n); return {'index': s.im.index(n)}
    def mat(s, nome, conj=None, **x):
        for i, m in enumerate(s.mt):
            if m['name'] == nome: return i
        m = {'name': nome, 'doubleSided': True, 'pbrMetallicRoughness': {'metallicFactor': 1., 'roughnessFactor': 1.}}
        if conj: c, n, o = [s.img(k) for k in TEX(conj)]; m['pbrMetallicRoughness'].update(baseColorTexture=c, metallicRoughnessTexture=o); m.update(normalTexture=n, occlusionTexture=dict(o))
        for k, v in x.items(): (m['pbrMetallicRoughness'] if k in ('baseColorFactor', 'metallicFactor', 'roughnessFactor', 'baseColorTexture') else m)[k] = v
        s.mt.append(m); return len(s.mt) - 1
    def no(s, nome, me, conj, R, t, onde, uvn='Assado', mat_=None, cor=False):
        vd = [i for i, m in enumerate(me.materials) if m and m.name.startswith(('vidro', 'agua_garrafao'))]; me.calc_loop_triangles(); mt3 = np.zeros(len(me.loop_triangles), np.int32); me.loop_triangles.foreach_get('material_index', mt3); nl = len(me.loops); lt = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('loops', lt); li = np.zeros(nl, np.int32); me.loops.foreach_get('vertex_index', li); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); no = np.zeros(nl * 3, np.float32); me.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3)
        if uvn == 'Assado': uv = np.load(f'{TMP}uv_{nome_arq(nome)}.npy')
        else: uv = np.zeros(nl * 2, np.float32); me.uv_layers['UVMap'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
        k = np.concatenate([li[:, None], np.round(uv * 16384).astype(np.int32), np.round(no * 60).astype(np.int32)], 1); k = np.ascontiguousarray(k).view([('', np.int32)] * k.shape[1]).ravel(); _, pri, inv = np.unique(k, return_index=True, return_inverse=True); P = co[li[pri]] @ np.asarray(R).T + t; N = no[pri] @ np.asarray(R).T; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; U = uv[pri] * [1, -1] + [0, 1]; I = inv[lt].astype(np.uint32); T3 = P[I.reshape(-1, 3)]; ok = np.linalg.norm(np.cross(T3[:, 1] - T3[:, 0], T3[:, 2] - T3[:, 0]), axis=1) > 1e-12; I = I.reshape(-1, 3)[ok]; mt3 = mt3[ok]
        at = {'POSITION': s.poe(P.astype(np.float32), 'VEC3', 5126, 34962, True), 'NORMAL': s.poe(N.astype(np.float32), 'VEC3', 5126, 34962), 'TEXCOORD_0': s.poe(U.astype(np.float32), 'VEC2', 5126, 34962)}
        if cor: c = np.zeros(len(me.vertices) * 4, np.float32); me.attributes['Cob'].data.foreach_get('color', c); at['COLOR_0'] = s.poe((np.clip(c.reshape(-1, 4)[li[pri]], 0, 1) * 65535).astype(np.uint16), 'VEC4', 5123, 34962, norm=True)
        pr = []
        ev = np.isin(mt3, vd) if vd and mat_ is None else np.zeros(len(I), bool)
        if (~ev).any(): pr.append({'attributes': at, 'indices': s.poe(I[~ev].ravel(), 'SCALAR', 5125, 34963), 'material': s.mat('M_qt_' + conj, conj) if mat_ is None else mat_})
        if ev.any(): ag = any(me.materials[i].name.startswith('agua') for i in vd); pr.append({'attributes': at, 'indices': s.poe(I[ev].ravel(), 'SCALAR', 5125, 34963), 'material': s.mat('M_qt_garrafao', baseColorFactor=[.12, .34, .55, .45], metallicFactor=0., roughnessFactor=.08, alphaMode='BLEND') if ag else s.mat('M_qt_vidro', baseColorFactor=[.9, .95, .93, .10], metallicFactor=0., roughnessFactor=.03, alphaMode='BLEND')})
        s.m.append({'name': nome, 'primitives': pr}); s.n.append({'name': nome, 'mesh': len(s.m) - 1, 'translation': r4(onde, 5)}); s.tri[nome] = len(I); return len(I)
    def fim(s):
        j = {'asset': {'version': '2.0', 'generator': 'campo/interiores/blender/exporta.py'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(s.n)))}], 'nodes': s.n, 'meshes': s.m, 'materials': s.mt, 'accessors': s.a, 'bufferViews': s.v, 'buffers': [{'uri': s.nome + '.bin', 'byteLength': s.o}]}
        if s.im: j.update(textures=[{'source': i, 'sampler': 0} for i in range(len(s.im))], samplers=[{'wrapS': 10497, 'wrapT': 10497}], images=[{'uri': n} for n in s.im])
        json.dump(j, open(SAI + s.nome + '.gltf', 'w'), separators=(',', ':')); open(SAI + s.nome + '.bin', 'wb').write(b''.join(s.b)); print(s.nome, len(s.n), 'objetos', sum(s.tri.values()), 'triângulos', round(s.o / 1e6, 1), 'MB', flush=True)
nome_arq = lambda n: ORIG.get(n, n).replace(':', '_'); ORIG = {}
Rf = RB; tf = RL @ OB      # peça fixa: vértice já nos eixos do mundo, nó em LO
O = {o.name: o for o in S.objects if o.type == 'MESH'}; ARQS = {}; PESO = {}
def emissivo(a, n): 
    if 'letreiro' in n: shutil.copy(TMP + 'geladeira.png', SAI + 'T_qt_geladeira.png'); return a.mat('M_qt_letreiro', baseColorTexture=a.img('T_qt_geladeira.png'), emissiveTexture=a.img('T_qt_geladeira.png'), emissiveFactor=[1, 1, 1], metallicFactor=0., roughnessFactor=.3)
    q = n[6:]; frio = q in ('geladeira', 'tubo_da_estante', 'tubo_da_frente'); return a.mat('M_qt_aceso_' + q, baseColorFactor=[.9, .9, .85, 1], metallicFactor=0., roughnessFactor=.3, emissiveFactor=[.80, 1, .90] if frio else [1, .60, .26])
GR = {'reboco': 'casca_reboco', 'chao': 'casca_chao', 'massa_chao': 'casca_chao', 'azulejo': 'casca_azulejo', 'rejunte': 'casca_azulejo', 'estoque': 'casca_estoque'}
for n in sorted(O):
    if n.startswith(('S_', 'mexe:')): continue
    g = GR.get(n, 'moveis'); a = ARQS.setdefault(g, Arq(g)); me = O[n].data; c = qual(O[n])
    if n.startswith('aceso'): a.no(n, me, '', Rf, tf, LO, 'UVMap', emissivo(a, n))
    else: a.no(n, me, c, Rf, tf, LO, 'UVMap' if n == 'azulejo' else 'Assado', cor=n == 'azulejo')
a = ARQS['mexem'] = Arq('mexem'); shutil.copy(TMP + 'frio.png', SAI + 'T_qt_vidro_frio.png'); shutil.copy(TMP + 'frio.png', TMP + 'T_qt_vidro_frio.png'); shutil.copy(TMP + 'geladeira.png', TMP + 'T_qt_geladeira.png'); PORTAS = []
for n in sorted(O):
    if not n.startswith('mexe:'): continue
    q = n[5:]; m, ang = LG['piv'][q]; m = np.array(m).reshape(4, 4); pv = mundo(m[:3, 3]); ORIG[q] = n; R = RB @ m[:3, :3]
    if 'vidro' in q: a.no(q, O[n].data, '', R, np.zeros(3), pv, 'UVMap', a.mat('M_qt_vidro_frio', baseColorTexture=a.img('T_qt_vidro_frio.png'), alphaMode='BLEND', metallicFactor=0., roughnessFactor=.08, doubleSided=True))
    else: a.no(q, O[n].data, qual(O[n]), R, np.zeros(3), pv)
    PORTAS.append({'objeto': q, 'arquivo': 'mexem.gltf', 'tipo': 'ventilador' if q == 'ventilador' else 'vidro' if 'vidro' in q else 'porta', 'pivo': r4(pv), 'eixo': [0, 1, 0], 'abre_graus': ang if q != 'ventilador' else None, **({'gira_rpm': 70} if q == 'ventilador' else {}), **({'preso_em': q.replace('vidro_', ''), 'espessura': .005} if 'vidro' in q else {}), **({'aberta_no_inicio_graus': 24} if q == 'porta_fundos' else {}), 'unreal': {'pivo_cm': ue(pv), 'yaw_aberta': -ang}})
SOL = []; nun = 0
for k, v in sorted(LG['soltos'].items()):
    me = O[k].data; g = {'fruta1': 'solto_fruta_1', 'fruta2': 'solto_fruta_2', 'mercearia': 'solto_mercearia'}.get(qual(O[k]), 'solto_coisas'); a = ARQS.setdefault(g, Arq(g)); me.calc_loop_triangles(); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3).astype(float); tr = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', tr); T3 = co[tr.reshape(-1, 3)]
    nc = me.get('n_casca', 0); T4 = T3[(tr.reshape(-1, 3) < nc).all(1)] if nc else T3; vol = np.einsum('ij,ij->i', T4[:, 0], np.cross(T4[:, 1], T4[:, 2])) / 6; bb = (co.min(0) + co.max(0)) / 2; cen = (T4.sum(1) / 4 * vol[:, None]).sum(0) / vol.sum() if vol.sum() > 1e-7 else bb; cen = cen if (np.abs(cen - bb) < np.ptp(co, 0) * .3 + 1e-4).all() else bb      # pivô no centro de massa
    nome = k[2:]; nome = (nome if nome.startswith('P_') else 'Q_' + nome).rstrip('_').replace('.', '_'); ORIG[nome] = k; nt = a.no(nome, me, qual(O[k]), G0, -G0 @ cen, [0, 0, 0]); info = LG['info'][v['nome']]; un = []
    for m in v['M']: m = np.array(m).reshape(4, 4); R = m[:3, :3]; e = np.cbrt(np.linalg.det(R)); p = mundo(m[:3, :3] @ cen + m[:3, 3]); q = quat(RB @ (R / e) @ G0.T); un.append({'pos': r4(p), 'quat': r4(q, 5), 'esc': round(float(e), 3), 'unreal': {'pos_cm': ue(p), 'quat': r4([-q[0], -q[2], -q[1], q[3]], 5)}})
    SOL.append({'malha': nome, 'arquivo': g + '.gltf', 'id': v['nome'], 'massa_kg': info['massa_kg'], 'material': info['material'], 'medida_m': r4(G0 @ np.ptp(co, 0) * [1, 1, -1], 3), 'triangulos': nt, 'unidades': un}); nun += len(un)
for a in ARQS.values(): a.fim()
def cx(n, x0, x1, y0, y1, z0, z1): c = mundo([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]); h = [(x1 - x0) / 2, (z1 - z0) / 2, (y1 - y0) / 2]; rumo = float(np.degrees(gi)) % 360; return {'nome': n, 'centro': r4(c), 'meio': r4(h), 'giro_graus': round(rumo, 2), 'unreal': {'centro_cm': ue(c), 'meio_cm': [round(h[0] * 100, 1), round(h[2] * 100, 1), round(h[1] * 100, 1)], 'yaw': round(-rumo, 2)}}
COL = [cx('piso', -.1, 5.8, -8.9, 2.1, -.2, .0), cx('teto', -.1, 5.8, -8.9, 2.1, 2.97, 3.2), cx('parede esquerda', -.2, 0, -8.9, 2.1, 0, 3), cx('parede direita', 5.7, 5.9, -8.9, 2.1, 0, 3), cx('fundo A', 0, 4.17, 0, .16, 0, 3), cx('fundo B', 5.13, 5.7, 0, .16, 0, 3), cx('em cima da porta', 4.17, 5.13, 0, .16, 2.12, 3), cx('coluna', 1.98, 2.36, -.2, 0, 0, 3), cx('fundo do estoque', 0, 5.7, 1.98, 2.1, 0, 3), cx('viga do fundo', 0, 5.7, -.24, 0, 2.3, 2.64), cx('viga', 0, 5.7, -3.05, -2.85, 2.71, 3), cx('viga da frente', 0, 5.7, -6., -5.8, 2.71, 3), cx('mureta A', 0, 2.30, -8.9, -8.70, 0, .46), cx('mureta B', 3.40, 5.7, -8.9, -8.70, 0, .46), cx('balcao', 1.98, 3.72, -1.39, -.79, 0, .985), cx('geladeira esquerda', .01, .65, -4.26, -4.21, 0, 1.98), cx('geladeira direita', .01, .65, -3.03, -2.98, 0, 1.98), cx('geladeira pe', .01, .65, -4.26, -2.98, 0, .21), cx('geladeira tampa', .01, .67, -4.26, -2.98, 1.71, 1.98), cx('geladeira fundo', .01, .06, -4.26, -2.98, 0, 1.98), cx('estrado', 4.07, 5.37, -8.29, -7.43, 0, .15)]
COL += [cx(f'geladeira prateleira {i}', .06, .57, -4.21, -3.03, z - .01, z) for i, z in enumerate((.60, .95, 1.27))]
COL += [cx(f'estante tabua {i}', 5.295, 5.69, -5.97, -1.85, z - .02, z) for i, z in enumerate((.10, .50, .88, 1.24, 1.58, 2.02))] + [cx(f'estante montante {i}', 5.29, 5.695, -1.86 - i * 1.025 - .012 - (.012 if i == 0 else 0), -1.86 - i * 1.025 + .012, 0, 2.06) for i in range(5)]
import planta
def banca(n, M0, k, alta):
    L = k * .46 + .08; o = []
    for y0, y1, z in ((-1.0, -.60, .44), (-.53, -.10, .74))[:2 if alta else 1]:
        a = M0 @ Vector((.36, y0, 0)); b = M0 @ Vector((.36 + L, y1, 0)); o.append(cx(f'{n} {"alta" if z > .5 else "baixa"}', min(a.x, b.x), max(a.x, b.x), min(a.y, b.y), max(a.y, b.y), 0, z))
    return o
for n, m, k, al in (('banca do canto', planta.B1, 3, 1), ('banca da esquerda', planta.B2, 3, 1), ('ilha frente', planta.IA, 4, 1), ('ilha fundo', planta.IB, 4, 1), ('banca da vitrine', planta.VI, 3, 0)): COL += banca(n, m, k, al)
for k, (x, y, r, h, *_) in planta.SAC.items(): COL.append(cx('saco ' + k, x - r * .85, x + r * .85, y - r * .85, y + r * .85, 0, h * .78))
at, cl, mq = [2.95, -.42, 0], [2.60, -1.95, 0], [2.72, -1.20, 1.0]; frente = r4(RB @ [0, -1, 0]); PR = {p['id']: p['preco'] for p in VE['produtos']}; PR.update(tomate=19.9, batata=8.2, cebola=8.2, alho=31.9, laranja=5.9, limao=6.5, maca=9.9, manga=7.9, goiaba=8.5, mamao=6.9, cacho_banana=12.8, pim_verm=11.9, pim_amar=11.9, pim_verde=11.9, cenoura=5.4, berinjela=7.2, mexerica=6.9, siciliano=14.9, pera=12.9, maracuja=13.5, chuchu=3.9, beterraba=5.8, pepino=4.9, abacate=8.9, roxa=9.4, doce=6.2, repolho=6.5, alface=4., couve=4.5, cheiro=3.5, melancia=2.9, meia_melancia=2.9, coco=9., salgadinho=4.5, cerveja_600=11.5)
UNI = {'repolho': 'unidade', 'alface': 'unidade', 'couve': 'maço', 'cheiro': 'maço', 'coco': 'unidade', 'cacho_banana': 'dúzia'}; LUZ = []
for l in LG['luz']: p = mundo(l['p']); LUZ.append({'nome': l['nome'], 'pos': r4(p), 'kelvin': l['k'], 'lumens': l['lm'], 'material_que_acende': 'M_qt_aceso_' + {'banca_quente': 'banca'}.get(l['nome'], l['nome']), 'nota': l['nota'], 'unreal': {'pos_cm': ue(p), 'tipo': l['tipo'], **({'raio_fonte_cm': 2.4} if 'raio' in l else {'tamanho_cm': [round(x * 100, 1) for x in l['tam']], 'aponta': 'para baixo (pitch -90)', 'lado_comprido': 'ao longo da profundidade da loja'})}})
tot = {k: sum(a.tri.values()) for k, a in ARQS.items()}; tela = sum(q['triangulos'] * len(q['unidades']) for q in SOL)
json.dump({'loja': 'Quitanda do Nélson', 'id': 'o2:2', 'versao': 'inteira, 29/12', 'origem_no_jogo': [570, 0, 20], 'medida': VE['medida'], 'troca': {'sai': ['comodo.gltf', 'moveis_que_mexem.gltf', 'mercadoria.gltf'], 'fica': 'exporta/loja/quitanda/fachada.gltf inteira: lote_004_aberto, porta_rua, os seis vidro_*, placa e porta_de_aco'}, 'esconder': VE['esconder'], 'portas': [p for p in VE['portas'] if p['objeto'] == 'porta_rua'] + PORTAS, 'vidros': VE['vidros'], 'horario': VE['horario'], 'luzes': LUZ, 'colisao': COL, 'atendente': {'nome': 'Nélson', 'pos': r4(mundo(at)), 'olha_para': frente, 'unreal': {'pos_cm': ue(mundo(at)), 'olha_para': r4([frente[0], frente[2], frente[1]])}}, 'caixa': {'cliente_para_em': r4(mundo(cl)), 'maquina': r4(mundo(mq)), 'unreal': {'cliente_cm': ue(mundo(cl)), 'maquina_cm': ue(mundo(mq))}}, 'precos': {k: {'preco': v, 'por': UNI.get(k, 'embalagem' if 'P_' + k + '_0' in {q['malha'] for q in SOL} else 'kg')} for k, v in PR.items() if k in {q['id'] for q in SOL}}, 'triangulos': {'fixo': sum(v for k, v in tot.items() if not k.startswith('solto')), 'solto_guardado': sum(v for k, v in tot.items() if k.startswith('solto')), 'solto_na_tela': tela}, 'soltos': SOL}, open(SAI + 'loja.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('fixo', sum(v for k, v in tot.items() if not k.startswith('solto')), 'solto na tela', tela, 'malhas soltas', len(SOL), 'unidades', nun)
