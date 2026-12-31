# A roupa do alfaiate (prontos/roupa-alfaiate) no corpo dele. No editor, fora do Play: roupa_dele.tudo(pasta). pasta: cópia de trabalho com os .glb, tex/ e veste_mh2.py (o de roupa-basica)
# Sai /Game/Moda/Alfaiate/SK_ele_veste2 (calça, camiseta, acabamento, tênis) e a pele sem o que a roupa cobre: SKM_Ele_corpo2. Na manga, na gola e na barra a pele continua 9 cm para dentro, para não haver buraco escuro.
import importlib, json, math, struct, sys
from collections import defaultdict
import unreal as X
E = X.EditorAssetLibrary; GL, GQ, BW, AU, GM, ED = X.GeometryScript_List, X.GeometryScript_MeshQueries, X.GeometryScript_BoneWeights, X.GeometryScript_AssetUtils, X.GeometryScript_Materials, X.GeometryScript_MeshEdits
D = '/Game/Moda/Alfaiate'; CORPO = '/Game/Protagonistas/Ele/Inteiro/Ele/Body/SKM_Ele_v2_BodyMesh'; TENIS = '/Game/Moda/Basica/ele_tenis'; MAT = D; VESTIDO = '/Game/Protagonistas/Ele/Vestido/SKM_Ele_corpo2'      # para vestir outra pessoa: troque D, CORPO e VESTIDO antes de chamar; MAT fica
acha = lambda r, T: next(z for z in (r if isinstance(r, tuple) else (r,)) if isinstance(z, T))
def pontos(d): return [v.to_tuple() for v in GL.convert_vector_list_to_array(acha(GQ.get_all_vertex_positions(d, False), X.GeometryScriptVectorList))]
def tris(d): return [(t.x, t.y, t.z) for t in GL.convert_triangle_list_to_array(acha(GQ.get_all_triangle_indices(d, False), X.GeometryScriptTriangleList))]
def le_sk(sk, l=0): d = X.DynamicMesh(); q = X.GeometryScriptMeshReadLOD(); q.set_editor_property('lod_index', l); AU.copy_mesh_from_skeletal_mesh(sk, d, X.GeometryScriptCopyMeshFromAssetOptions(), q); return d
def le_st(c): est = next(a for a in (E.load_asset(z) for z in E.list_assets(c)) if isinstance(a, X.StaticMesh)); d = X.DynamicMesh(); (getattr(AU, 'copy_mesh_from_static_mesh_v2', None) or AU.copy_mesh_from_static_mesh)(est, d, X.GeometryScriptCopyMeshFromAssetOptions(), X.GeometryScriptMeshReadLOD()); return d, est
def ids(d): (getattr(GM, 'enable_material_i_ds', None) or GM.enable_material_ids)(d)
def troca(d, a, b): (getattr(GM, 'remap_material_i_ds', None) or GM.remap_material_ids)(d, a, b)
def sem_forma(arq):                                      # o morph 'sentado' está nas contas do corpo de medida: sai daqui
    d = open(arq, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; g = json.loads(d[20:20+n]); b = d[20+n:]
    for m in g['meshes']: m.pop('weights', None); [p.pop('targets', None) for p in m['primitives']]
    j = json.dumps(g, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); open(arq, 'wb').write(struct.pack('<4sII', b'glTF', 2, 20+len(j)+len(b))+struct.pack('<I4s', len(j), b'JSON')+j+b)
def traz(pasta):
    if pasta not in sys.path: sys.path.insert(0, pasta)
    import veste_mh2 as V; importlib.reload(V); pele = le_sk(E.load_asset(CORPO)); inf = [x for x in BW.get_all_bones_info(pele) if isinstance(x, (list, X.Array))][0]; alvo = {str(i.name): i.world_transform.translation.to_tuple() for i in inf}; r = {}
    for p in ('ele_calca', 'ele_camiseta', 'ele_camiseta_molde'):
        a = V.leva('%s/%s.glb' % (pasta, p), alvo, '%s/_mh_%s.glb' % (pasta, p)); sem_forma(a); t = X.AssetImportTask(); t.filename = a; t.destination_path = D+'/'+p; t.automated = True; t.replace_existing = True; t.save = True; X.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]); d, est = le_st(D+'/'+p); r[p] = [len(pontos(d)), [str(s.material_slot_name) for s in est.static_materials]]
    return r
def folga(pele, dm, alvo, quais=None, eixo=None, fundo=5.):                  # afasta da pele o que encosta, empurrando a vizinhança junto
    MS = X.GeometryScript_MeshSpatial; V = [list(v) for v in pontos(dm)]; T = tris(dm); bvh = acha(MS.build_bvh_for_mesh(pele), X.GeometryScriptDynamicMeshBVH); op = X.GeometryScriptSpatialQueryOptions(); NN = {}; K = {}; ide = [K.setdefault(tuple(round(c, 2) for c in v), len(K)) for v in V]; P = [None]*len(K)
    for i, v in zip(ide, V): P[i] = v
    vale = {i for i, q in zip(ide, quais) if q} if quais else None
    viz = [set() for _ in P]
    for t in T:
        for a, b in ((0, 1), (1, 2), (2, 0)): viz[ide[t[a]]].add(ide[t[b]]); viz[ide[t[b]]].add(ide[t[a]])
    def falta(p):
        r = acha(MS.find_nearest_point_on_mesh(pele, bvh, X.Vector(*p), op), X.GeometryScriptTrianglePoint)
        if not r.valid: return None
        t = r.triangle_id; n = NN.get(t)
        if n is None: n = NN[t] = acha(GQ.get_triangle_face_normal(pele, t), X.Vector).to_tuple()
        q = r.position.to_tuple()
        if eixo and n[0]*(q[0]-eixo[0])+n[1]*(q[1]-eixo[1]) < 0: n = tuple(-x for x in n)      # avesso do cós: vale o lado de fora
        d = sum((p[k]-q[k])*n[k] for k in range(3)); return (alvo-d, n) if -fundo < d < alvo else None
    dentro = maior = 0
    for volta in range(3):
        S = [[0., 0., 0.] for _ in P]; c = 0
        for i, p in enumerate(P):
            f = falta(p) if vale is None or i in vale else None
            if f: S[i] = [f[0]*x for x in f[1]]; c += 1; maior = max(maior, f[0])
        if volta == 0: dentro = c
        for _ in range(10 if volta < 2 else 0):
            N = []
            for i, d in enumerate(S): m = [sum(S[j][k] for j in viz[i])/max(1, len(viz[i])) for k in range(3)]; N.append(m if sum(x*x for x in m) > sum(x*x for x in d) else d)
            S = N
        P = [[p[k]+d[k] for k in range(3)] for p, d in zip(P, S)]
    ED.set_all_mesh_vertex_positions(dm, GL.convert_array_to_vector_list([X.Vector(*P[i]) for i in ide])); return [len(P), dentro, round(maior, 2), c]
def materiais(pasta, medias):                            # trama de perto (some entre 1,5 e 3 m) e a mesma cor de longe
    ML = X.MaterialEditingLibrary; AT = X.AssetToolsHelpers.get_asset_tools(); L = []; T = {}; N = ['ele_camiseta_cor', 'ele_camiseta_normal', 'ele_camiseta_orm', 'camiseta_acabamento_cor', 'camiseta_acabamento_normal', 'camiseta_acabamento_orm', 'algodao_cor', 'algodao_normal', 'ele_jeans_cor', 'ele_jeans_normal', 'ele_jeans_orm', 'jeans_sarja_cor', 'jeans_sarja_normal']
    for n in N: t = X.AssetImportTask(); t.filename = '%s/tex/%s.jpg' % (pasta, n); t.destination_path = D+'/Tex'; t.destination_name = 'T_'+n; t.automated = True; t.replace_existing = True; t.save = False; L.append(t)
    AT.import_asset_tasks(L)
    for n in N:
        t = T[n] = E.load_asset(D+'/Tex/T_'+n)
        if n.endswith('normal'): t.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP); t.set_editor_property('srgb', False); t.set_editor_property('flip_green_channel', True)
        elif n.endswith('orm'): t.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_MASKS); t.set_editor_property('srgb', False)
        t.set_editor_property('max_texture_size', 2048); E.save_loaded_asset(t)
    c = D+'/M_PanoFino'; m = E.load_asset(c) if E.does_asset_exist(c) else AT.create_asset('M_PanoFino', D, X.Material, X.MaterialFactoryNew()); ML.delete_all_material_expressions(m); m.set_editor_property('two_sided', True); m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_CLOTH); ML.set_material_usage(m, X.MaterialUsage.MATUSAGE_SKELETAL_MESH); ML.set_material_usage(m, X.MaterialUsage.MATUSAGE_CLOTHING); ST, MP = X.MaterialSamplerType, X.MaterialProperty
    def tex(n, t, s, y, uv=0):
        e = ML.create_material_expression(m, X.MaterialExpressionTextureSampleParameter2D, -900, y); e.set_editor_property('parameter_name', n); e.set_editor_property('texture', t); e.set_editor_property('sampler_type', s)
        if uv: q = ML.create_material_expression(m, X.MaterialExpressionTextureCoordinate, -1150, y); q.set_editor_property('coordinate_index', uv); ML.connect_material_expressions(q, '', e, 'UVs')
        return e
    def num(n, v, y): e = ML.create_material_expression(m, X.MaterialExpressionScalarParameter, -900, y); e.set_editor_property('parameter_name', n); e.set_editor_property('default_value', v); return e
    def conta(cod, y, **k):
        h = ML.create_material_expression(m, X.MaterialExpressionCustom, -350, y); h.set_editor_property('output_type', X.CustomMaterialOutputType.CMOT_FLOAT3); I = []
        for a in k: z = X.CustomInput(); z.set_editor_property('input_name', a); I.append(z)
        h.set_editor_property('inputs', I); h.set_editor_property('code', cod); [ML.connect_material_expressions(e, s, h, a) for a, (e, s) in k.items()]; return h
    cor, orm, nor, fc, fn = tex('Cor', T['ele_camiseta_cor'], ST.SAMPLERTYPE_COLOR, -300), tex('ORM', T['ele_camiseta_orm'], ST.SAMPLERTYPE_MASKS, 0), tex('Relevo', T['ele_camiseta_normal'], ST.SAMPLERTYPE_NORMAL, 300), tex('FioCor', T['algodao_cor'], ST.SAMPLERTYPE_COLOR, 600, 1), tex('Fio', T['algodao_normal'], ST.SAMPLERTYPE_NORMAL, 900, 1)
    kf, kc, md = num('ForcaFio', .55, 1200), num('ForcaCor', 1., 1300), num('MediaFio', .216, 1400); z = ML.create_material_expression(m, X.MaterialExpressionPixelDepth, -900, 1500); esc = 'float s = 1-smoothstep(150, 300, Z); '
    ML.connect_material_property(conta(esc+'return C*lerp(1, F/M, s*K);', -300, C=(cor, 'RGB'), F=(fc, 'RGB'), M=(md, ''), K=(kc, ''), Z=(z, '')), '', MP.MP_BASE_COLOR); ML.connect_material_property(conta(esc+'return normalize(float3(N.xy+F.xy*K*s, N.z));', 300, N=(nor, 'RGB'), F=(fn, 'RGB'), K=(kf, ''), Z=(z, '')), '', MP.MP_NORMAL)
    ML.connect_material_property(orm, 'R', MP.MP_AMBIENT_OCCLUSION); ML.connect_material_property(orm, 'G', MP.MP_ROUGHNESS); ML.connect_material_property(orm, 'B', MP.MP_METALLIC)
    pel = ML.create_material_expression(m, X.MaterialExpressionMultiply, -350, -600); ML.connect_material_expressions(cor, 'RGB', pel, 'A'); pf = num('Penugem', .35, -600); ML.connect_material_expressions(pf, '', pel, 'B'); ML.connect_material_property(pel, '', MP.MP_SUBSURFACE_COLOR); clo = num('Pano', .6, -700); ML.connect_material_property(clo, '', MP.MP_CUSTOM_DATA0) if hasattr(MP, 'MP_CUSTOM_DATA0') else None; ML.recompile_material(m); E.save_loaded_asset(m); r = {}
    for n, (t, fio, md_, k1, k2) in dict(MI_ele_camiseta2=('ele_camiseta', 'algodao', medias[0], .55, 1.), MI_ele_acabamento=('camiseta_acabamento', 'algodao', medias[0], 0., 0.), MI_ele_jeans=('ele_jeans', 'jeans_sarja', medias[1], .55, 1.)).items():
        i = E.load_asset(D+'/'+n) if E.does_asset_exist(D+'/'+n) else AT.create_asset(n, D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i, m)
        for a, b in (('Cor', T[t+'_cor']), ('ORM', T[t+'_orm']), ('Relevo', T[t+'_normal']), ('FioCor', T[fio+'_cor']), ('Fio', T[fio+'_normal'])): ML.set_material_instance_texture_parameter_value(i, a, b)
        for a, b in (('ForcaFio', k1), ('ForcaCor', k2), ('MediaFio', md_)): ML.set_material_instance_scalar_parameter_value(i, a, b)
        ML.update_material_instance(i); r[n] = E.save_loaded_asset(i)
    return r
def pesos(pasta, p):                                     # o peso que veio no arquivo da peça, por posição
    import veste_mh2 as V; g, b = V._le('%s/%s.glb' % (pasta, p)); g2, b2 = V._le('%s/_mh_%s.glb' % (pasta, p)); nomes = [g['nodes'][i]['name'] for i in g['skins'][0]['joints']]; W = {}
    for m, m2 in zip(g['meshes'], g2['meshes']):
        for q, q2 in zip(m['primitives'], m2['primitives']):
            for v, i, w in zip(V._pega(g2, b2, q2['attributes']['POSITION']), V._pega(g, b, q['attributes']['JOINTS_0']), V._pega(g, b, q['attributes']['WEIGHTS_0'])): W[round(v[0]*100, 1), round(v[2]*100, 1), round(v[1]*100, 1)] = {nomes[j]: x for j, x in zip(i, w) if x > .002}
    return W
def casa_pesos(W, V):                                    # cada ponto da malha acha o seu no arquivo, com folga de 1 mm
    r = []; perdeu = 0
    for v in V:
        k = [round(c, 1) for c in v]; w = W.get(tuple(k)) or next((W[q] for a in (-.1, 0, .1) for b in (-.1, 0, .1) for c in (-.1, 0, .1) for q in [(round(k[0]+a, 1), round(k[1]+b, 1), round(k[2]+c, 1))] if q in W), None); perdeu += w is None; r.append(w)
    return r, perdeu
def tira(d, fora): ED.delete_triangles_from_mesh(d, GL.convert_array_to_index_list(fora, X.GeometryScriptIndexType.TRIANGLE), False); (getattr(ED, 'compact_mesh', None) or X.GeometryScript_MeshRepair.compact_mesh)(d); return d
def so(corpo, braco):                                    # só o braço, ou só o resto do corpo
    d = le_sk(corpo); inf = {i.index: str(i.name) for i in acha(BW.get_all_bones_info(d), X.Array)}; e = [inf.get(acha(BW.get_largest_vertex_bone_weight(d, i), X.GeometryScriptBoneWeight).bone_index, '').startswith(('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb')) for i in range(len(pontos(d)))]; return tira(d, [i for i, t in enumerate(tris(d)) if any(e[q] != braco for q in t)])
def so_perna(calca): d = X.DynamicMesh(); ED.append_mesh(d, calca, X.Transform()); P = pontos(d); return tira(d, [i for i, t in enumerate(tris(d)) if any(P[q][2] > 104 for q in t)])
def do_arquivo(arq, com_peso=False):                    # pontos (cm, eixos da Unreal), triângulos e pesos, soldando a costura de UV
    import veste_mh2 as V; g, b = V._le(arq); K, P, T, W, cru = {}, [], [], [], []; nomes = [g['nodes'][i]['name'] for i in g['skins'][0]['joints']] if com_peso else None
    for m in g['meshes']:
        for q in m['primitives']:
            A = q['attributes']; X_ = V._pega(g, b, A['POSITION']); L = []; J, G = (V._pega(g, b, A['JOINTS_0']), V._pega(g, b, A['WEIGHTS_0'])) if com_peso else (None, None)
            for k, v in enumerate(X_):
                p = (v[0]*100, v[2]*100, v[1]*100); c = tuple(round(x, 2) for x in p); cru.append(p)
                if c not in K: K[c] = len(P); P.append(p); W.append({nomes[a]: x for a, x in zip(J[k], G[k]) if x > .002} if com_peso else None)
                L.append(K[c])
            I = [x[0] for x in V._pega(g, b, q['indices'])]; T += [(L[I[k]], L[I[k+1]], L[I[k+2]]) for k in range(0, len(I), 3)]
    return P, T, W, cru
def alisa(D, viz, n, s=.6):
    for _ in range(n): D = [[(1-s)*d[k]+s*sum(D[z][k] for z in viz[q])/max(1, len(viz[q])) for k in range(3)] for q, d in enumerate(D)]
    return D
class Obstaculo:
    def __init__(s, malha, eixo=None): s.m = malha; s.S = X.GeometryScript_MeshSpatial; s.b = acha(s.S.build_bvh_for_mesh(malha), X.GeometryScriptDynamicMeshBVH); s.o = X.GeometryScriptSpatialQueryOptions(); s.e = eixo; s.n = {}
    def falta(s, p, alvo, fundo=4.):
        r = acha(s.S.find_nearest_point_on_mesh(s.m, s.b, X.Vector(*p), s.o), X.GeometryScriptTrianglePoint)
        if not r.valid: return None
        t = r.triangle_id; n = s.n.get(t) or s.n.setdefault(t, acha(GQ.get_triangle_face_normal(s.m, t), X.Vector).to_tuple()); q = r.position.to_tuple()
        if s.e and n[0]*(q[0]-s.e[0])+n[1]*(q[1]-s.e[1]) < 0: n = tuple(-x for x in n)
        d = sum((p[k]-q[k])*n[k] for k in range(3)); return [(alvo-d)*x for x in n] if -fundo < d < alvo else None
GOLA = None                                              # (aperto no lado, aperto na frente e atrás): fecha a gola em volta do pescoço. None = como veio
BEIRA = []                                               # pontos da gola já no corpo, para o peso dela seguir a pele de baixo
SAIDA = None                                             # arquivo .json: guarda ali o que a simulação da queda precisa (queda.cs) e para antes de gravar
QUEDA = None                                             # (pontos, normais) da camiseta já caída no corpo parado, na pose de repouso do esqueleto
ROSTO = None                                             # a malha do rosto: no MetaHuman o pescoço e o alto do peito são dela, não do corpo
def fecha_gola(R, D, T, viz, corpo, O):
    inf = {str(i.name): i.world_transform.translation.to_tuple() for i in acha(BW.get_all_bones_info(le_sk(corpo)), X.Array)}; px, py, pz = inf['neck_01']; A = defaultdict(int)
    for t in T:
        for a, c in ((0, 1), (1, 2), (2, 0)): A[tuple(sorted((t[a], t[c])))] += 1
    P = [[a+d for a, d in zip(p, e)] for p, e in zip(R, D)]; b = {q for e, n in A.items() if n == 1 for q in e if P[q][2] > pz-12 and abs(P[q][0]-px) < 17}; M = [[0., 0., 0.] for _ in R]; alvo = {}
    for q in b:
        x, y, z = P[q]; v = [px+(x-px)*GOLA[0], py+(y-py)*GOLA[1], z]
        for _ in range(12):                              # desce ou sobe até assentar a 8 mm da pele
            r = acha(O.S.find_nearest_point_on_mesh(O.m, O.b, X.Vector(*v), O.o), X.GeometryScriptTrianglePoint); n = acha(GQ.get_triangle_face_normal(O.m, r.triangle_id), X.Vector).to_tuple(); c = r.position.to_tuple(); d = sum((v[k]-c[k])*n[k] for k in range(3)); v = [v[k]+n[k]*(.8-d)*(.7 if k == 2 else .25) for k in range(3)]
        alvo[q] = [v[k]-P[q][k] for k in range(3)]
    fixo = {q: M[q] for q in range(len(R)) if min((math.dist(P[q], P[k]) for k in b), default=99) > 11}
    for _ in range(160):
        N = [[sum(M[z][k] for z in viz[q])/max(1, len(viz[q])) for k in range(3)] for q in range(len(R))]
        for q, d in alvo.items(): N[q] = d
        for q in fixo: N[q] = [0., 0., 0.]
        M = N
    F = [[a+c for a, c in zip(d, m)] for d, m in zip(D, M)]; BEIRA[:] = [[a+c for a, c in zip(R[q], F[q])] for q in b]; return F, len(b)
def veste(pasta, calca, alvo=.7):                        # leva a camiseta do corpo de medida para o dele por um campo suave, calculado no molde. A peça bonita segue o molde: gola, bainha e costura ficam como o alfaiate fez
    corpo = E.load_asset(CORPO); R, T, W, _ = do_arquivo('%s/ele_camiseta_molde.glb' % pasta, True); _, _, _, c1 = do_arquivo('%s/ele_camiseta_molde.glb' % pasta); _, _, _, c2 = do_arquivo('%s/_mh_ele_camiseta_molde.glb' % pasta); ir = {}; [ir.setdefault(tuple(round(x, 2) for x in a), b) for a, b in zip(c1, c2)]
    D = [[y-x for x, y in zip(p, ir[tuple(round(c, 2) for c in p)])] for p in R]; viz = [set() for _ in R]; r = {}
    for t in T:
        for a, c in ((0, 1), (1, 2), (2, 0)): viz[t[a]].add(t[c]); viz[t[c]].add(t[a])
    manga = [sum(x for n, x in w.items() if n.startswith(('upperarm', 'lowerarm'))) > .5 for w in W]; D = alisa(D, viz, 14); O = (Obstaculo(so(corpo, False)), Obstaculo(so(corpo, True)), Obstaculo(so_perna(calca), (0., 0.))); r['dentro'] = []
    for volta in range(24):
        S = [[0., 0., 0.] for _ in R]; c = 0
        for q, p in enumerate(R):
            v = [a+d for a, d in zip(p, D[q])]; f = O[1 if manga[q] else 0].falta(v, alvo) or (None if manga[q] or v[2] > 100 else O[2].falta(v, alvo))
            if f: S[q] = f; c += 1
        r['dentro'].append(c)
        if not c: break
        A = alisa(S, viz, 3 if volta < 16 else 1); D = [[d[k]+(s[k]*.6+a[k]*.8 if volta < 20 else s[k]) for k in range(3)] for d, s, a in zip(D, S, A)]
        if volta < 18: D = alisa(D, viz, 1, .3)
    if GOLA:
        ap = so(corpo, False)
        if ROSTO: fc = le_sk(E.load_asset(ROSTO)); z = [p[2] for p in pontos(fc)]; tira(fc, [i for i, t in enumerate(tris(fc)) if any(z[q] > min(z)+16 for q in t)]); ED.append_mesh(ap, fc, X.Transform())
        D, r['gola'] = fecha_gola(R, D, T, viz, corpo, OA := Obstaculo(ap))
        for volta in range(8):                           # por último, porque alisar de novo abre a gola. Só tira de dentro da pele, sem mexer na beira
            S = [[0., 0., 0.] for _ in R]
            for q, p in enumerate(R): f = None if manga[q] else OA.falta([a+d for a, d in zip(p, D[q])], .5 if volta else .7); S[q] = f or S[q]
            A = alisa(S, viz, 2); D = [[d[k]+(s[k]*.6+a[k]*.7 if volta < 6 else s[k]) for k in range(3)] for d, s, a in zip(D, S, A)]
    r['dentro'] = r['dentro'][::4]+r['dentro'][-1:]; return R, T, W, D, viz, manga, r
def segue(R, V, n=4):                                    # cada ponto da peça bonita e os pontos do molde que mandam nele
    g = defaultdict(list); [g[tuple(int(c//4) for c in p)].append(q) for q, p in enumerate(R)]; S = []
    for v in V:
        k = [int(c//4) for c in v]; L = []; e = 1
        while len(L) < n: L = [q for a in range(-e, e+1) for b in range(-e, e+1) for c in range(-e, e+1) for q in g.get((k[0]+a, k[1]+b, k[2]+c), ())]; e += 1
        z = sorted((sum((v[i]-R[q][i])**2 for i in range(3)), q) for q in L)[:n]; z = [(1/(d+.05), q) for d, q in z]; t = sum(a for a, _ in z); S.append([(a/t, q) for a, q in z])
    return S
def solda(P, T):                                         # vizinhos de cada ponto, contando como um só os pontos repetidos na costura de UV
    K = defaultdict(list); [K[tuple(round(c, 1) for c in p)].append(i) for i, p in enumerate(P)]; dono = {i: L[0] for L in K.values() for i in L}; v = defaultdict(set)
    for t in T:
        for a, c in ((0, 1), (1, 2), (2, 0)): x, y = dono[t[a]], dono[t[c]]; x != y and (v[x].add(y), v[y].add(x))
    return [v[dono[i]] for i in range(len(P))]
def poe_pesos(d, n0, lista, ix):
    for k, w in enumerate(lista):
        w = sorted(w.items(), key=lambda z: -z[1])[:8]; t = sum(x for _, x in w); L = []
        for n, x in w: q = X.GeometryScriptBoneWeight(); q.set_editor_property('bone_index', ix[n]); q.set_editor_property('weight', x/t); L.append(q)
        BW.set_vertex_bone_weights(d, n0+k, L)
def le_pesos(d, nome): return [{nome[q.bone_index]: q.weight for q in acha(BW.get_vertex_bone_weights(d, i), X.Array)} for i in range(len(pontos(d)))]
def grava(d, corpo, c, M):
    op = X.GeometryScriptCreateNewSkeletalMeshAssetOptions(); op.set_editor_property('use_mesh_bone_proportions', True); op.set_editor_property('materials', {a: E.load_asset(b) for a, b in M})
    if E.does_asset_exist(c): E.delete_asset(c)
    sk = acha(X.GeometryScript_NewAssetUtils.create_new_skeletal_mesh_asset_from_mesh(d, corpo.skeleton, c, op), X.SkeletalMesh); sk.set_editor_property('materials', [X.SkeletalMaterial(material_interface=E.load_asset(b), material_slot_name=a) for a, b in M]); sk.set_editor_property('never_stream', True); return E.save_loaded_asset(sk), sk
def junta(pasta):
    corpo = E.load_asset(CORPO); pl = le_sk(corpo); r = {}; calca, _ = le_st(D+'/ele_calca'); r['folga calca'] = folga(pl, calca, .35); R, T, W, De, viz, manga, r['veste'] = veste(pasta, calca)
    mo, _ = le_st(D+'/ele_camiseta_molde'); cam, _ = le_st(D+'/ele_camiseta'); ten, _ = le_st(TENIS)
    def cru(p):                                          # a malha trazida está na posição do leva: acha a posição original de cada ponto
        _, _, _, a = do_arquivo('%s/%s.glb' % (pasta, p)); _, _, _, b_ = do_arquivo('%s/_mh_%s.glb' % (pasta, p)); W_ = {}; [W_.setdefault(tuple(round(c, 1) for c in y), x) for x, y in zip(a, b_)]; return W_
    def veio(d, p): L, f = casa_pesos(cru(p), pontos(d)); r['sem par '+p] = f; return L
    lm, lc = veio(mo, 'ele_camiseta_molde'), veio(cam, 'ele_camiseta'); sm, sc = segue(R, lm), segue(R, lc); anda = lambda L, S: GL.convert_array_to_vector_list([X.Vector(*[p[k]+sum(a*De[q][k] for a, q in s) for k in range(3)]) for p, s in zip(L, S)]); ED.set_all_mesh_vertex_positions(mo, anda(lm, sm)); lig = solda(lc, tris(cam)); dc = alisa([[sum(a*De[q][k] for a, q in s) for k in range(3)] for s in sc], lig, 12, .5); ED.set_all_mesh_vertex_positions(cam, GL.convert_array_to_vector_list([X.Vector(*[p[k]+d[k] for k in range(3)]) for p, d in zip(lc, dc)])); N_ = X.GeometryScript_Normals; [N_.recompute_normals(d, X.GeometryScriptCalculateNormalsOptions()) for d in (mo,)]
    # peso no molde: o do corpo, mas no tronco o braço só puxa o quanto o alfaiate deixou; alisado
    BW.transfer_bone_weights_from_mesh(pl, mo, X.GeometryScriptTransferBoneWeightsOptions()); im = {str(i.name): i.index for i in acha(BW.get_all_bones_info(mo), X.Array)}; nm = {v: k for k, v in im.items()}; braco = lambda n: n.startswith(('upperarm', 'lowerarm', 'hand')); bruto = le_pesos(mo, nm); vm = {}; [vm.setdefault(max(s)[1], k) for k, s in enumerate(sm)]; P_ = []
    for q, w in enumerate(W):
        c = bruto[vm[q]] if q in vm else bruto[0]; a, A = sum(x for n, x in w.items() if braco(n)), sum(x for n, x in c.items() if braco(n)); lim = A if a > .5 else min(A, a*1.6); N = {n: x for n, x in c.items() if not braco(n)} or {n: x for n, x in w.items() if not braco(n)} or {'spine_05': 1.}; B_ = {n: x for n, x in c.items() if braco(n)}; sn, sb = sum(N.values()) or 1, sum(B_.values()) or 1; d = {n: x/sn*(1-lim) for n, x in N.items()}; [d.__setitem__(n, d.get(n, 0)+x/sb*lim) for n, x in B_.items()]; P_.append(d)
    if GOLA and ROSTO:                                   # com o braço descendo o ombro baixa: a gola desce junto, pelo peso da pele logo embaixo (que é da malha do rosto)
        fc = le_sk(E.load_asset(ROSTO)); z = [p[2] for p in pontos(fc)]; tira(fc, [i for i, t in enumerate(tris(fc)) if any(z[q] > min(z)+18 for q in t)]); cp = X.DynamicMesh(); ED.append_mesh(cp, mo, X.Transform()); BW.transfer_bone_weights_from_mesh(fc, cp, X.GeometryScriptTransferBoneWeightsOptions()); lf = le_pesos(cp, {i.index: str(i.name) for i in acha(BW.get_all_bones_info(cp), X.Array)}); mex = 0
        for q in range(len(P_)):
            p = [R[q][k]+De[q][k] for k in range(3)]; h = min(math.dist(p, c) for c in BEIRA); u = max(0., min(1., (13-h)/9)); u = u*u*(3-2*u); w = {n: x for n, x in lf[vm[q]].items() if n in im} if q in vm else {}; s = sum(w.values())
            if u <= 0 or s <= 0: continue
            mex += 1; e = {n: x*(1-u) for n, x in P_[q].items()}; [e.__setitem__(n, e.get(n, 0)+u*x/s) for n, x in w.items()]; P_[q] = e
        r['peso da gola'] = mex
    for _ in range(5):
        N = []
        for q, d in enumerate(P_): e = {n: x*.5 for n, x in d.items()}; m = .5/max(1, len(viz[q])); [e.__setitem__(n, e.get(n, 0)+x*m) for z in viz[q] for n, x in P_[z].items()]; N.append(e)
        P_ = N
    def mistura(S):
        L = []
        for s in S: e = {}; [e.__setitem__(n, e.get(n, 0)+a*x) for a, q in s for n, x in P_[q].items()]; L.append(e)
        return L
    wc = mistura(sc)                                     # na peça bonita o peso também é alisado: copiar só do ponto mais perto do molde fazia degrau, e a sombra na axila virava dentinho
    for _ in range(12):
        N = []
        for q, d in enumerate(wc): e = {n: x*.5 for n, x in d.items()}; m = .5/max(1, len(lig[q])); [e.__setitem__(n, e.get(n, 0)+x*m) for z in lig[q] for n, x in wc[z].items()]; N.append({n: x for n, x in e.items() if x > .001})
        wc = N
    if SAIDA:                                            # corpo, pescoço e calça são no que o pano bate
        lim = lambda L: [{n: round(x, 4) for n, x in w.items() if x > .004} for w in L]; bn = lambda d: {str(i.name): (i.world_transform.translation.to_tuple(), (lambda q: (q.x, q.y, q.z, q.w))(i.world_transform.rotation)) for i in acha(BW.get_all_bones_info(d), X.Array)}; nm_ = lambda d: {i.index: str(i.name) for i in acha(BW.get_all_bones_info(d), X.Array)}
        jc = X.DynamicMesh(); ED.append_mesh(jc, calca, X.Transform()); BW.transfer_bone_weights_from_mesh(pl, jc, X.GeometryScriptTransferBoneWeightsOptions()); fc = le_sk(E.load_asset(ROSTO)); z = [p[2] for p in pontos(fc)]; tira(fc, [i for i, t in enumerate(tris(fc)) if any(z[q] > min(z)+20 for q in t)])
        json.dump(dict(ossos=bn(pl), ossos_rosto=bn(fc), batem=[dict(nome=n, P=pontos(d), T=tris(d), W=lim(le_pesos(d, nm_(d)))) for n, d in (('corpo', pl), ('rosto', fc), ('calca', jc))], molde=dict(R=R, P=[[a+c for a, c in zip(p, d)] for p, d in zip(R, De)], T=T, W=lim(P_), braco=[sum(x for n, x in w.items() if braco(n)) for w in W]), fina=dict(R=lc, P=[[p[k]+d[k] for k in range(3)] for p, d in zip(lc, dc)], T=tris(cam), W=lim(wc))), open(SAIDA, 'w')); r['saida'] = SAIDA; return r
    if QUEDA: ED.set_all_mesh_vertex_positions(cam, GL.convert_array_to_vector_list([X.Vector(*p) for p in QUEDA[0]])); N_.set_mesh_per_vertex_normals(cam, GL.convert_array_to_vector_list([X.Vector(*p) for p in QUEDA[1]]))
    poe_pesos(mo, 0, mistura(sm), im); r['molde'] = grava(mo, corpo, D+'/SK_camiseta_molde', [('camiseta', MAT+'/MI_ele_camiseta2')])[0]
    # para o Chaos Cloth: o molde em 4 faixas de soltura (vermelho 1 = preso) e a camiseta sozinha
    import veste_mh2 as V; g, b_ = V._le('%s/ele_camiseta_molde.glb' % pasta); q_ = g['meshes'][0]['primitives'][0]['attributes']; cor = V._pega(g, b_, q_['COLOR_0']); mx = max(x[0] for x in cor) or 1; ver = {}; [ver.setdefault(tuple(round(x*100, 1) for x in (v[0], v[2], v[1])), k[0]/mx) for v, k in zip(V._pega(g, b_, q_['POSITION']), cor)]
    red = [w if w is not None else 0. for w in casa_pesos(ver, lm)[0]]; fx = X.DynamicMesh(); ED.append_mesh(fx, mo, X.Transform()); BW.transfer_bone_weights_from_mesh(pl, fx, X.GeometryScriptTransferBoneWeightsOptions()); ids(fx); Pm = pontos(fx); cont = [0]*4; por = getattr(GM, 'set_triangle_material_id', None) or GM.set_triangle_material_i_d
    # manga, axila e peito presos (solta, a axila amassava em volta do braço); da barriga para baixo vai soltando até a barra
    for i, t in enumerate(tris(fx)): s_ = max(red[q] for q in t); c_ = [sum(Pm[q][e] for q in t)/3 for e in range(3)]; mg = any(manga[max(sm[q])[1]] for q in t); k = 0 if mg or s_ > .3 or c_[2] > 117 else 1 if c_[2] > 110 else 2 if c_[2] > 101 else 3; por(fx, i, k, True); cont[k] += 1
    r['faixas'] = [cont, round(mx, 2), grava(fx, corpo, D+'/SK_camiseta_faixas2', [('faixa%d' % k, MAT+'/MI_ele_camiseta2') for k in range(4)])[0]]; vi = X.DynamicMesh(); ids(cam); ED.append_mesh(vi, cam, X.Transform()); BW.transfer_bone_weights_from_mesh(pl, vi, X.GeometryScriptTransferBoneWeightsOptions()); poe_pesos(vi, 0, wc, {str(i.name): i.index for i in acha(BW.get_all_bones_info(vi), X.Array)}); r['vista'] = grava(vi, corpo, D+'/SK_camiseta_vista2', [('camiseta', MAT+'/MI_ele_camiseta2'), ('acabamento', MAT+'/MI_ele_acabamento')])[0]
    barra = min(p[2] for p in pontos(cam)); Vc = pontos(calca); li = [i for i, t in enumerate(tris(calca)) if all(Vc[q][2] > barra+16 for q in t)]; tira(calca, li); r['barra e escondidos'] = [round(barra, 1), round(max(v[2] for v in Vc), 1), len(li)]; soma = X.DynamicMesh()
    ids(calca); ids(cam); ids(ten); troca(cam, 1, 2); troca(cam, 0, 1); troca(ten, 0, 3); [ED.append_mesh(soma, d, X.Transform()) for d in (calca, cam, ten)]; BW.transfer_bone_weights_from_mesh(pl, soma, X.GeometryScriptTransferBoneWeightsOptions()); ix = {str(i.name): i.index for i in acha(BW.get_all_bones_info(soma), X.Array)}; poe_pesos(soma, len(pontos(calca)), wc, ix)
    r['salvo'], sk = grava(soma, corpo, D+'/SK_ele_veste2', [('jeans', MAT+'/MI_ele_jeans'), ('camiseta', MAT+'/MI_ele_camiseta2'), ('acabamento', MAT+'/MI_ele_acabamento'), ('tenis', '/Game/Moda/Basica/Pano/MI_ele_tenis')]); r['partes'] = X.get_editor_subsystem(X.SkeletalMeshEditorSubsystem).get_num_sections(sk, 0); return r
def grade(P, s):
    g = defaultdict(list); [g[tuple(int(c//s) for c in p)].append(p) for p in P]; return g
def longe(g, p, s):
    k = [int(c//s) for c in p]; m = None
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for c in (-1, 0, 1):
                for q in g.get((k[0]+a, k[1]+b, k[2]+c), ()):
                    d = (p[0]-q[0])**2+(p[1]-q[1])**2+(p[2]-q[2])**2
                    if d < s*s and (m is None or d < m[0]): m = (d, q)
    return m and m[1]
def pele(margem=9., na_gola=None):                                     # tira a pele coberta, menos a margem para dentro de cada abertura
    corpo = E.load_asset(CORPO); mo, _ = le_st(D+'/ele_camiseta_molde'); V = pontos(mo); K = [tuple(round(c, 2) for c in v) for v in V]; A = defaultdict(int)
    for t in tris(mo):
        for a, b in ((0, 1), (1, 2), (2, 0)): A[tuple(sorted((K[t[a]], K[t[b]])))] += 1
    beira = [p for e, n in A.items() if n == 1 for p in e if p[2] > 105]; ng = na_gola or margem; bg = [p for p in beira if abs(p[0]) < 17]; gb = grade([p for p in beira if abs(p[0]) >= 17], margem); gn = grade(bg, ng); gp = grade(V, 9.); c = VESTIDO; nk = E.load_asset(c) if E.does_asset_exist(c) else E.duplicate_asset(CORPO, c); nk.set_editor_property('materials', corpo.materials); S = X.get_editor_subsystem(X.SkeletalMeshEditorSubsystem); r = dict(beira=len(beira), lods=[])
    for l in range(S.get_lod_count(corpo)):
        d = le_sk(corpo, l); P, T = pontos(d), tris(d); inf = {i.index: str(i.name) for i in acha(BW.get_all_bones_info(d), X.Array)}; some = []
        for i, v in enumerate(P):
            w = acha(BW.get_largest_vertex_bone_weight(d, i), X.GeometryScriptBoneWeight); n = inf.get(w.bone_index, '')
            if n.startswith(('thigh', 'calf', 'foot', 'ball', 'pelvis', 'bigtoe', 'indextoe', 'middletoe', 'ringtoe', 'littletoe', 'spine_01', 'spine_02', 'ankle')): some.append(True)
            elif n.startswith(('spine', 'clavicle', 'upperarm')): some.append(bool(longe(gp, v, 9.)) and not longe(gb, v, margem) and not longe(gn, v, ng))
            else: some.append(False)
        li = [i for i, t in enumerate(T) if some[t[0]] and some[t[1]] and some[t[2]]]; ED.delete_triangles_from_mesh(d, GL.convert_array_to_index_list(li, X.GeometryScriptIndexType.TRIANGLE), False); wl = X.GeometryScriptMeshWriteLOD(); wl.set_editor_property('lod_index', l); AU.copy_mesh_to_skeletal_mesh(d, nk, X.GeometryScriptCopyMeshToAssetOptions(), wl); r['lods'].append([l, len(T), len(li)])
    nk.set_editor_property('never_stream', True); r['salvo'] = E.save_loaded_asset(nk); return r
def pano(nome):                                         # liga o Chaos Cloth: molde novo no grafo que já funcionou (cópia dele), e prende na roupa. nome: sempre um novo, a Unreal não aceita repetir
    N = D+'/'; S = X.get_editor_subsystem(X.SkeletalMeshEditorSubsystem); F = X.get_engine_subsystem(X.DataflowScriptingSubsystem) if issubclass(X.DataflowScriptingSubsystem, X.EngineSubsystem) else X.get_editor_subsystem(X.DataflowScriptingSubsystem); r = {}; c = N+'CA_ele_camiseta2'
    ca = E.load_asset(c) if E.does_asset_exist(c) else E.duplicate_asset('/Game/Moda/Pano/CA_ele_camiseta', c); g = F.get_dataflow_from_asset(ca); prop = lambda n, **k: F.set_node_properties(g, n, {a: str(b) for a, b in k.items()}); r['grafo'] = g.get_path_name()[-40:]; m = lambda n: E.load_asset(N+n).get_path_name()
    prop('SkeletalMesh_SIM', SkeletalMesh=m('SK_camiseta_molde')); prop('SkeletalMesh_RENDER', SkeletalMesh=m('SK_camiseta_vista2')); [prop('Fx%d' % k, SkeletalMesh=m('SK_camiseta_faixas2')) for k in range(4)]; [prop('FxM%d' % k, UnselectedValue=v, SelectedValue=v) for k, v in enumerate((0., .15, .5, 1.))]
    prop('SimulationMaxDistanceConfig', MaxDistance='(Low=0.000000,High=4.500000,WeightMap="MaxDistance")'); prop('SimulationCollisionConfig', CollisionThicknessImported='(ImportedValue=1.000000)', FrictionCoefficientWeighted='(Low=0.350000,High=0.350000,WeightMap="FrictionCoefficient")'); prop('SimulationCollisionConfig', bEnableSimpleColliders=False, bEnableComplexColliders=False, bEnableSkinnedTriangleMeshCollisions=False); prop('SimulationAerodynamicsConfig', WindVelocity='(X=1.500000,Y=2.000000,Z=0.000000)', Drag='(Low=0.120000,High=0.120000,WeightMap="Drag")', Lift='(Low=0.070000,High=0.070000,WeightMap="Lift")'); prop('SimulationMassConfig', DensityWeighted='(Low=0.170000,High=0.170000,WeightMap="Density")'); prop('Amarra', bActive=False)      # a amarra do grafo velho não casa com este molde e o pano ficava parado; sem ela a Unreal calcula a ligação sozinha
    if not any(str(n.get_editor_property('path')) == 'Recuo' for n in F.get_graph_info(g, '').get_editor_property('nodes')):      # limite que o pano não passa para dentro: a posição vestida, por uma esfera grande (pequena, o pano escorregava pelo lado). É o que segura a calça de furar a camiseta
        t = 'FChaosClothAssetSimulationBackstopConfigNode'; F.add_node(g, '', t, 'Recuo', X.Vector2D(3300, 700)); a, z = 'SimulationMaxDistanceConfig.Collection', 'SimulationLongRangeAttachmentConfig.Collection'; F.remove_link(g, a, z); F.add_link(g, a, 'Recuo.Collection'); F.add_link(g, 'Recuo.Collection', z); r['recuo'] = t
    prop('Recuo', BackstopDistance='(Low=-0.150000,High=-0.150000,WeightMap="BackstopDistance")', BackstopRadius='(Low=80.000000,High=80.000000,WeightMap="BackstopRadius")')
    r['passa'] = str(F.execute_node_function(g, 'WeightMap_MaxDistance', 'Transfer')); return ca, r
def prende(ca, nome):
    S = X.get_editor_subsystem(X.SkeletalMeshEditorSubsystem); c = D+'/SK_ele_veste2_pano'; r = dict(refaz=str(X.DataflowBlueprintLibrary.regenerate_asset_from_dataflow(ca))); E.save_loaded_asset(ca, False)
    if E.does_asset_exist(c): E.delete_asset(c)
    sk = E.duplicate_asset(D+'/SK_ele_veste2', c); cd = acha(X.ChaosClothAssetToolsBlueprintLibrary.create_chaos_clothing_data(sk, ca, nome), X.ClothingAssetBase); r['mais'] = str(S.add_clothing_data(sk, cd, nome)); r['prende'] = [str(S.bind_clothing_data_to_section(sk, nome, 0, k, 0)) for k in (1, 2)]; sk.set_editor_property('never_stream', True); r['salvo'] = E.save_loaded_asset(sk, False); return r
