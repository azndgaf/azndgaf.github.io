# A rua da Fatia 1 com uso: chão gasto, haste de antena que não some, carros parados, lixo e folha. Rodar no editor, fora do Play: rua_vivida.chao(); rua_vivida.antenas(); rua_vivida.coisas()
import math, random
import unreal
MEL = unreal.MaterialEditingLibrary; J = '/Game/Fatia1/Mat/'; PAIS = ('M_F1_opaco_2_tinta_cor_n_orm_molha', 'M_F1_opaco_cor_n_orm_molha', 'M_F1_opaco_tinta_cor_n_orm_molha')
# por material: Gasto (mancha larga), Remendo, Oleo, Pe (sujeira no pé do muro)
USO = {'MI_pf_chao13': (.8, 0, .5, 1), 'MI_pf_chao14': (.8, 0, .5, 1), 'MI_pf_chao15': (.8, 0, .5, 1), 'MI_pf_chao16': (.8, 0, .5, 1), 'MI_pf_chao17': (.8, 0, .5, 1), 'MI_pf_chao18': (.8, 0, .5, 1), 'MI_pf_chaoc': (.8, 0, .5, 1),
       'MI_conj_asfalto_dentro': (1, 1, 1, 1), 'MI_conj_asfalto': (1, 1, 1, .8), 'MI_conj_cimento': (1, .6, .7, 1), 'MI_conj_calcada': (.9, .5, .3, 1), 'MI_conj_guia': (1, 0, .3, .8), 'MI_conj_grama': (0, 0, 0, 1, 1)}
PAR = ('Gasto', 'Remendo', 'Oleo', 'Pe', 'Grama')
HLSL = '''
float2 p = WP.xy*0.01;
struct F {
 float h(float2 q){ q=frac(q*float2(123.34,456.21)); q+=dot(q,q+45.32); return frac(q.x*q.y); }
 float n(float2 q){ float2 i=floor(q), f=frac(q); f=f*f*(3-2*f); return lerp(lerp(h(i),h(i+float2(1,0)),f.x),lerp(h(i+float2(0,1)),h(i+float2(1,1)),f.x),f.y); }
 float fb(float2 q){ return n(q)*.5+n(q*2.13+7.1)*.3+n(q*4.7+3.3)*.2; }
} f;
float a = f.fb(p*0.31), b = f.fb(p*1.7+11.0), fino = f.fb(p*9.0);
float3 c = lerp(1.0, lerp(float3(.44,.42,.39), float3(1.0,.98,.95), smoothstep(.30,.60,a*.65+b*.35)), Gasto);
float r = 0;
// remendo: retângulo de outra massa, com a emenda escura
float2 g = p/float2(5.2,3.7), id = floor(g), u = (frac(g)-.5)*float2(5.2,3.7); float s = f.h(id+3.7);
float2 t = float2(.45+f.h(id+9.1)*1.1, .35+f.h(id+5.3)*.7); u -= (float2(f.h(id+1.1),f.h(id+2.2))-.5)*1.6; float2 e = abs(u)-t; float d = max(e.x,e.y)+(b-.5)*.10;
float dentro = step(s,.42)*Remendo; c *= lerp(1, (s<.28?.52:1.12), dentro*smoothstep(.02,-.02,d)); c *= 1-.45*dentro*smoothstep(.035,.0,abs(d));
// óleo: pingos juntos, escuros e mais lisos
g = p/2.9; id = floor(g); u = (frac(g)-.5)*2.9-(float2(f.h(id+21.0),f.h(id+31.0))-.5)*1.5; s = f.h(id+17.0);
float o = step(s,.34)*smoothstep(.0,-.16,length(u)-.18-s*1.0+(fino-.5)*.35)*Oleo; c *= lerp(1,.42,o); r -= .28*o;
// pé do muro: terra e limo onde a água para
float w = (1-smoothstep(4.0, 20.0+34.0*b, Dist))*Pe; c *= lerp(float3(1,1,1), float3(.50,.47,.41)*(.75+.5*fino), w*.85); r += .12*w;
// grama: manchas secas e verdes, trilha de terra pisada, e mais escura e alta junto da parede
if (Grama > .5) {
 float m = f.fb(p*.16+4.0), k = f.fb(p*.75+9.0);
 float3 g3 = lerp(float3(1.30,1.02,.62), float3(.62,.80,.60), smoothstep(.34,.66,m*.7+k*.3)); g3 *= .80+.4*fino;
 float tr_ = abs(f.fb(p*.11+21.0)-.5)+(b-.5)*.035; float pis = (1-smoothstep(.010,.034,tr_))*smoothstep(.30,.55,k+.12);
 g3 = lerp(g3, float3(1.12,.80,.86)*(.75+.5*fino), saturate(pis*1.1)); g3 *= lerp(1,.62,w*.7);
 return float4(g3, r+.1*pis);
}
return float4(c, r);
'''
def chao():
    out = {}
    for n in PAIS:
        M = unreal.load_asset(J+n)
        if 'Gasto' in [str(x) for x in MEL.get_scalar_parameter_names(M)]:      # já tem: só troca a conta
            X = [e for e in unreal.ObjectIterator(unreal.MaterialExpression) if e.get_outer() == M]; cu = next(e for e in X if isinstance(e, unreal.MaterialExpressionCustom) and str(e.get_editor_property('description')) == 'gasto'); S = {str(e.get_editor_property('parameter_name')): e for e in X if isinstance(e, unreal.MaterialExpressionScalarParameter)}
            if 'Grama' not in S: s = MEL.create_material_expression(M, unreal.MaterialExpressionScalarParameter, -700, 2080); s.set_editor_property('parameter_name', 'Grama'); s.set_editor_property('group', 'Uso'); S['Grama'] = s
            ins = []
            for k in ('WP', 'Dist')+PAR: i = unreal.CustomInput(); i.set_editor_property('input_name', k); ins.append(i)
            cu.set_editor_property('inputs', ins); cu.set_editor_property('code', HLSL); out[n] = 'conta nova'; MEL.connect_material_expressions(next(e for e in X if isinstance(e, unreal.MaterialExpressionWorldPosition) and abs(e.get_editor_property('material_expression_editor_y')-1500) < 5), '', cu, 'WP'); MEL.connect_material_expressions(next(e for e in X if isinstance(e, unreal.MaterialExpressionDistanceToNearestSurface)), '', cu, 'Dist'); [MEL.connect_material_expressions(S[k], '', cu, k) for k in PAR]
            MEL.recompile_material(M); unreal.EditorAssetLibrary.save_loaded_asset(M, False); continue
        P = unreal.MaterialProperty; cor, rug = MEL.get_material_property_input_node(M, P.MP_BASE_COLOR), MEL.get_material_property_input_node(M, P.MP_ROUGHNESS); sc, sr = (str(MEL.get_material_property_input_node_output_name(M, k)) for k in (P.MP_BASE_COLOR, P.MP_ROUGHNESS))
        N = lambda c, x, y: MEL.create_material_expression(M, c, x, y); wp = N(unreal.MaterialExpressionWorldPosition, -900, 1500); al = N(unreal.MaterialExpressionConstant3Vector, -900, 1600); al.set_editor_property('constant', unreal.LinearColor(0, 0, 55, 0)); so = N(unreal.MaterialExpressionAdd, -700, 1580); MEL.connect_material_expressions(wp, '', so, 'A'); MEL.connect_material_expressions(al, '', so, 'B')
        df = N(unreal.MaterialExpressionDistanceToNearestSurface, -520, 1580); MEL.connect_material_expressions(so, '', df, 'Position'); cu = N(unreal.MaterialExpressionCustom, -300, 1500); cu.set_editor_property('description', 'gasto'); cu.set_editor_property('output_type', unreal.CustomMaterialOutputType.CMOT_FLOAT4)
        ins = []
        for k in ('WP', 'Dist')+PAR: i = unreal.CustomInput(); i.set_editor_property('input_name', k); ins.append(i)
        cu.set_editor_property('inputs', ins); cu.set_editor_property('code', HLSL); MEL.connect_material_expressions(wp, '', cu, 'WP'); MEL.connect_material_expressions(df, '', cu, 'Dist')
        for q, k in enumerate(PAR): s = N(unreal.MaterialExpressionScalarParameter, -700, 1700+q*90); s.set_editor_property('parameter_name', k); s.set_editor_property('default_value', 0.); s.set_editor_property('group', 'Uso'); MEL.connect_material_expressions(s, '', cu, k)
        m1 = N(unreal.MaterialExpressionComponentMask, -80, 1480); [m1.set_editor_property(k, k != 'a') for k in 'rgba']; m2 = N(unreal.MaterialExpressionComponentMask, -80, 1600); [m2.set_editor_property(k, k == 'a') for k in 'rgba']; [MEL.connect_material_expressions(cu, '', m, '') for m in (m1, m2)]
        mu = N(unreal.MaterialExpressionMultiply, 80, 1400); MEL.connect_material_expressions(cor, sc, mu, 'A'); MEL.connect_material_expressions(m1, '', mu, 'B'); MEL.connect_material_property(mu, '', P.MP_BASE_COLOR)
        ad = N(unreal.MaterialExpressionAdd, 80, 1600); MEL.connect_material_expressions(rug, sr, ad, 'A'); MEL.connect_material_expressions(m2, '', ad, 'B'); sa = N(unreal.MaterialExpressionSaturate, 200, 1600); MEL.connect_material_expressions(ad, '', sa, ''); MEL.connect_material_property(sa, '', P.MP_ROUGHNESS)
        MEL.recompile_material(M); unreal.EditorAssetLibrary.save_loaded_asset(M, False); out[n] = 'feito'
    for n, v in USO.items():
        i = unreal.load_asset(J+n)
        if not i: out[n] = 'nao achei'; continue
        [MEL.set_material_instance_scalar_parameter_value(i, k, float(x)) for k, x in zip(PAR, v)]; MEL.update_material_instance(i); unreal.EditorAssetLibrary.save_loaded_asset(i, False)
    return out
def antenas(grosso=5., destino='/Game/Fatia1/Fundo/antenas_hastes'):      # a haste de 3 cm some com a distância; esta tem 5
    EA = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); E = unreal.EditorAssetLibrary; AU, GD, GQ, GP = unreal.GeometryScript_AssetUtils, unreal.GeometryScript_MeshDecomposition, unreal.GeometryScript_MeshQueries, unreal.GeometryScript_Primitives; ML = unreal.MathLibrary; A = {a.get_actor_label(): a for a in EA.get_all_level_actors()}
    if 'antenas_hastes' in A: EA.destroy_actor(A['antenas_hastes'])
    pos = {}
    for l, a in A.items():
        if not (l.startswith('sobrado_') or l.startswith('fundo_rua')): continue
        c = a.get_component_by_class(unreal.StaticMeshComponent); d = unreal.DynamicMesh(); AU.copy_mesh_from_static_mesh(c.static_mesh, d, unreal.GeometryScriptCopyMeshFromAssetOptions(), unreal.GeometryScriptMeshReadLOD()); r = GD.split_mesh_by_components(d, unreal.DynamicMeshPool()); ps = next(x for x in r if isinstance(x, unreal.Array)) if isinstance(r, tuple) else r; T = a.get_actor_transform()
        for q in ps:
            b = GQ.get_mesh_bounding_box(q); s = b.max-b.min
            if 185 < s.z < 195 and max(s.x, s.y) < 3.2 and min(s.x, s.y) < 1.2:      # só haste de antena: 1,90 m por 3 cm
                p = ML.transform_location(T, (b.min+b.max)*.5); pos[round(p.x/12), round(p.y/12)] = (p, s.z)
    m = unreal.DynamicMesh()
    for p, h in pos.values(): GP.append_box(m, unreal.GeometryScriptPrimitiveOptions(), unreal.Transform(unreal.Vector(p.x, p.y, p.z), unreal.Rotator(), unreal.Vector(1, 1, 1)), grosso, grosso, h, 0, 0, 0, unreal.GeometryScriptPrimitiveOriginMode.CENTER)
    if not pos: return 0
    if E.does_asset_exist(destino): E.delete_asset(destino)
    r = unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(m, destino, unreal.GeometryScriptCreateNewStaticMeshAssetOptions()); sm = r[0] if isinstance(r, tuple) else r; sm.set_material(0, unreal.load_asset(J+'MI_pf_zinco') or unreal.load_asset(J+'MI_conj_guia')); E.save_loaded_asset(sm, False)
    a = EA.spawn_actor_from_object(sm, unreal.Vector()); a.set_actor_label('antenas_hastes'); a.set_folder_path('Fatia1/fundo'); a.tags = ['F1_vivida']; a.set_actor_enable_collision(False); return len(pos)
# ------------------------------------------------------------------ carros parados, lixo e folha. (x, z) em metros na conta do lote 14: x corre pela rua, z atravessa
CARROS = (('cidadao', 6.5, 7.55, 0, 1.), ('grisalho', 11.6, 7.5, 180, -1.2), ('48x', 19.6, 7.55, 0, .8))      # o muro de lá está em z 8,6
SACOS = ((9.3, 2.98, 20, 1.), (9.8, 2.95, 130, .86), (9.55, 3.38, 250, .74), (15.6, 8.3, 70, 1.), (16.05, 8.28, 200, .8), (-1.0, 2.95, 10, .9))
MIUDO = (('latinha', 8.9, 2.5), ('papel', 7.5, 2.6), ('copo', 9.3, 3.3), ('caixinha', 7.9, 2.7), ('casca', 8.6, 2.45), ('papel', 13.4, 3.25), ('latinha', 2.2, 3.2), ('garrafinha', -2.6, 3.1), ('papel', 16.2, 9.0), ('copo', 17.6, 9.1), ('garrafinha', 5.6, 9.9), ('papel', -5.0, 6.7), ('latinha', 14.2, 6.9))
def limpa(m, quanto=.3):      # a poeira do carro de dirigir é de estrada de terra; parado na rua leva um terço
    if not isinstance(m, unreal.MaterialInstanceConstant) or 'Sujeira' not in [str(x) for x in MEL.get_scalar_parameter_names(m.get_base_material())]: return m
    d = '/Game/Fatia1/Rua/Mat/%s_%d' % (m.get_name(), abs(hash_(m.get_path_name())) % 99999); E = unreal.EditorAssetLibrary; n = unreal.load_asset(d) if E.does_asset_exist(d) else E.duplicate_asset(m.get_path_name().split('.')[0], d)
    MEL.set_material_instance_scalar_parameter_value(n, 'Sujeira', quanto); MEL.update_material_instance(n); E.save_loaded_asset(n, False); return n
def hash_(s): import zlib; return zlib.crc32(s.encode())
def coisas():
    import os, montar_fatia1 as MF
    EA = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); E = unreal.EditorAssetLibrary; w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); _, FORA, _ = MF.planta(); V = unreal.Vector; out = {}
    for a in EA.get_all_level_actors():
        if 'F1_rua_viva' in [str(t) for t in a.tags]: EA.destroy_actor(a)
    pasta = '/Game/Fatia1/Rua/Miudo'; aqui = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prontos', 'saco'); fazer = []
    for n in sorted({m[0] for m in MIUDO}):
        if any(n in p for p in (E.list_assets(pasta, True) if E.does_directory_exist(pasta) else [])): continue
        t = unreal.AssetImportTask(); [t.set_editor_property(k, v) for k, v in dict(filename=os.path.join(aqui, 'coisa_%s.glb' % n), destination_path=pasta+'/'+n, automated=True, save=True, replace_existing=True).items()]; fazer.append(t)
    if fazer: unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(fazer)
    malha = {}
    for p in E.list_assets(pasta, True):
        o = unreal.load_asset(p.split('.')[0])
        if isinstance(o, unreal.StaticMesh): malha[p.split('/')[5]] = o
    out['miudo'] = sorted(malha); chaos = lambda l: l.startswith(('chao', 'guias', 'desniveis', 'fundo_'))
    def pe(x, y):      # o chão, pulando telhado, fio e planta
        fora = []
        for _ in range(12):
            h = unreal.SystemLibrary.line_trace_single(w, V(x, y, 2200), V(x, y, 700), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, fora, unreal.DrawDebugTrace.NONE, True)
            if not h: return None
            t = h.to_tuple(); a = next(c for c in t if isinstance(c, unreal.PrimitiveComponent)).get_owner()
            if chaos(a.get_actor_label()): return t[5].z
            fora.append(a)
    xy = lambda x, z: (lambda q: (q[0]*100, q[2]*100))(FORA.p((x, 0, z))); a0, a1 = xy(0, 0), xy(1, 0); rumo = math.degrees(math.atan2(a1[1]-a0[1], a1[0]-a0[0]))
    def poe(sm, p, r, nome, esc=V(1, 1, 1), bate=True):
        a = EA.spawn_actor_from_object(sm, p, r); a.set_actor_label(nome); a.set_folder_path('Fatia1/rua viva'); a.tags = ['F1_rua_viva']; a.set_actor_scale3d(esc); c = a.static_mesh_component; c.set_collision_profile_name('BlockAll' if bate else 'NoCollision'); a.set_actor_enable_collision(bate); return a, c
    out['carros'] = []; cubo = unreal.load_asset('/Engine/BasicShapes/Cube')
    for n, x, z, vira, torto in CARROS:
        X, Y = xy(x, z); g = rumo+vira+torto; f = V(math.cos(math.radians(g)), math.sin(math.radians(g)), 0); d = V(-f.y, f.x, 0); alt = [[pe(X+f.x*s*135+d.x*l*75, Y+f.y*s*135+d.y*l*75) for l in (-1, 1)] for s in (-1, 1)]
        if any(v is None for q in alt for v in q): out['carros'].append([n, 'sem chao', alt]); continue
        tras, frente = sum(alt[0])/2, sum(alt[1])/2; R = unreal.Rotator(roll=-math.degrees(math.atan2((alt[0][1]+alt[1][1]-alt[0][0]-alt[1][0])/2, 150)), pitch=math.degrees(math.atan2(frente-tras, 270)), yaw=g)
        b = EA.spawn_actor_from_class(E.load_blueprint_class('/Game/Esquina/Dirigir/Logica/BP_Dirige_'+n), V(X, Y, (tras+frente)/2), R); k = 0; T = b.get_actor_transform(); cx = {}
        for c in b.get_components_by_class(unreal.StaticMeshComponent):
            if not c.static_mesh or not c.is_visible() or c.get_editor_property('hidden_in_game') or c.static_mesh.get_name() == 'MatineeCam_SM': continue
            m = c.static_mesh.get_bounding_box(); t = c.get_world_transform(); u = [unreal.MathLibrary.inverse_transform_location(T, unreal.MathLibrary.transform_location(t, V(i.x, j.y, l.z))) for i in (m.min, m.max) for j in (m.min, m.max) for l in (m.min, m.max)]; nm = c.static_mesh.get_name(); g_ = nm if 'retrovisor' in nm else 'baixo'
            cx.setdefault(g_, []).extend(u)
            q, _ = poe(c.static_mesh, c.get_world_location(), c.get_world_rotation(), 'parado_%s_%s' % (n, c.get_name()), c.get_world_scale(), False); q.static_mesh_component.set_editor_property('override_materials', [limpa(m) for m in c.get_materials()]); q.set_folder_path('Fatia1/rua viva/'+n); k += 1
        EA.destroy_actor(b); formas = []
        for g_, u in cx.items():
            lo, hi = [min(getattr(v, e) for v in u) for e in 'xyz'], [max(getattr(v, e) for v in u) for e in 'xyz']
            if g_ == 'baixo': lo[2], hi[2] = 16., 96.
            formas.append((g_, V(*[(p+q)/2 for p, q in zip(lo, hi)]), V(*[(q-p)/100 for p, q in zip(lo, hi)])))
        for nome, ce, ta in formas+[('cabine', V(-45, 0, 118), V(2.3, 1.36, .5))]:
            q, c = poe(cubo, unreal.MathLibrary.transform_location(T, ce), R, 'parado_%s_corpo_%s' % (n, nome), ta); q.set_actor_hidden_in_game(True); c.set_visibility(False)
        out['carros'].append([n, k, [round(X), round(Y), round((tras+frente)/2)], round(frente-tras, 1)])
    saco = unreal.load_asset('/Game/Esquina/RuaQuitanda/saco/saco_de_lixo/StaticMeshes/saco_de_lixo'); bb = saco.get_bounding_box(); out['saco'] = [round(v) for v in (bb.max-bb.min).to_tuple()]
    for i, (x, z, g, e) in enumerate(SACOS): X, Y = xy(x, z); h = pe(X, Y); h is not None and poe(saco, V(X, Y, h-bb.min.z*e-1), unreal.Rotator(roll=0, pitch=0, yaw=g), 'saco_%d' % i, V(e, e, e*(.92+.1*(i % 3)/2)))
    random.seed(14)
    for i, (n, x, z) in enumerate(MIUDO):
        if n not in malha: continue
        X, Y = xy(x, z); h = pe(X, Y); b = malha[n].get_bounding_box(); deita = n in ('latinha', 'copo', 'garrafinha')
        if h is not None: poe(malha[n], V(X, Y, h+(min(b.max.x-b.min.x, b.max.y-b.min.y)/2 if deita else -b.min.z)), unreal.Rotator(roll=90 if deita else 0, pitch=0, yaw=random.uniform(0, 360)), 'miudo_%d_%s' % (i, n), bate=False)
    fo = unreal.load_asset('/Game/Fatia1/Malhas/palmeiral_frente/plantas/palmeiral_frente__plantas/StaticMeshes/F1_pm_frente_plantas_folhas_caidas'); m = fo.get_bounding_box(); c0 = (m.min+m.max)*.5
    for i, (x, z, g) in enumerate(((12.5, 3.2, 60), (-3.5, 8.0, 150), (6.5, 8.6, 200))):
        X, Y = xy(x, z); h = pe(X, Y)
        if h is None: continue
        r = unreal.Rotator(roll=0, pitch=0, yaw=g); d = unreal.MathLibrary.greater_greater_vector_rotator(c0, r) if hasattr(unreal.MathLibrary, 'greater_greater_vector_rotator') else r.transform_vector(c0) if hasattr(r, 'transform_vector') else c0
        poe(fo, V(X-d.x, Y-d.y, h-m.min.z), r, 'folhas_rua_%d' % i, bate=False)
    return out
def capim(pontos, raio=5200., semente=7):                # pontos: por onde o robô de colisão andou. Tufo na beira da parede, na emenda com a calçada e em moita no meio
    EA = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); A = {a.get_actor_label(): a for a in EA.get_all_level_actors()}; c0 = A['chao'].get_actor_bounds(False)[0]; V = unreal.Vector; random.seed(semente); C = {}
    if 'capim_rua' in A: EA.destroy_actor(A['capim_rua'])
    for x, y, z in pontos:
        if z < 1300 and math.hypot(x-c0.x, y-c0.y) < raio: C[round(x/25), round(y/25)] = z
    def mat(k):
        h = unreal.SystemLibrary.line_trace_single(w, V(k[0]*25, k[1]*25, C[k]+60), V(k[0]*25, k[1]*25, C[k]-60), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [], unreal.DrawDebugTrace.NONE, True)
        if not h: return None, 0
        t = h.to_tuple(); c = next((c for c in t if isinstance(c, unreal.PrimitiveComponent)), None); m = c.get_material_from_collision_face_index(t[-3]) if c else None; m = m[0] if isinstance(m, tuple) else m; return (m.get_name() if m else ''), t[5].z
    M = {k: mat(k) for k in C}; G = {k for k, (m, _) in M.items() if m and 'grama' in m}; L = []; n = dict(parede=0, calcada=0, moita=0); viz = ((1, 0), (-1, 0), (0, 1), (0, -1)); ru = lambda x, y: (math.sin(x*.21+1.3)*math.cos(y*.17+.4)+math.sin(x*.07-y*.09))*.5
    for k in G:
        q = [(k[0]+a, k[1]+b) for a, b in viz]; par = [p for p in q if p not in C]; cal = [p for p in q if p in C and p not in G]; r = random.random(); em = None
        if par and r < .75: em = par[0], .62, 'parede'
        elif cal and r < .55: em = cal[0], .30, 'calcada'
        elif ru(*k) > .55 and r < .30: em = None, 0, 'moita'
        if not em: continue
        n[em[2]] += 1; f = em[1]; d = ((em[0][0]-k[0])*25*f, (em[0][1]-k[1])*25*f) if em[0] else (0, 0); e = random.uniform(.55, 1.0) if em[2] == 'parede' else random.uniform(.30, .55) if em[2] == 'calcada' else random.uniform(.4, .8)
        L.append((random.randrange(6), unreal.Transform(V(k[0]*25+d[0]+random.uniform(-9, 9), k[1]*25+d[1]+random.uniform(-9, 9), M[k][1]-1), unreal.Rotator(roll=random.uniform(-6, 6), pitch=random.uniform(-6, 6), yaw=random.uniform(0, 360)), V(e, e, e*random.uniform(.8, 1.2)))))
    a = EA.spawn_actor_from_class(unreal.Actor, V(0, 0, 0)); a.set_actor_label('capim_rua'); a.set_folder_path('Fatia1/rua viva'); a.tags = ['F1_vivida']; S = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); raiz = S.k2_gather_subobject_data_for_instance(a)[0]; tri = {}
    for i in range(6):
        m = unreal.load_asset('/Game/Fatia1/Fundo/plantas/plantas/StaticMeshes/FD_capim_%d' % i); t = [t for j, t in L if j == i]
        if not m or not t: continue
        S.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=raiz, new_class=unreal.HierarchicalInstancedStaticMeshComponent, blueprint_context=None)); c = a.get_components_by_class(unreal.HierarchicalInstancedStaticMeshComponent)[-1]; c.set_static_mesh(m); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); c.add_instances(t, False, True); c.set_cast_shadow(False); c.set_editor_property('instance_end_cull_distance', 4500); c.set_editor_property('instance_start_cull_distance', 3500); b = m.get_bounding_box(); tri[m.get_name()] = [m.get_num_triangles(0), len(t), round(b.max.z-b.min.z)]
    return dict(n, grama=len(G), total=len(L), tri=tri)
