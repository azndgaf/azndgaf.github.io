# python campo/unreal/ferramentas/testes/fatia1_montagem.py     monta a Fatia 1 inteira numa Unreal de mentira, com os arquivos de verdade, e joga
# Prova a lógica. Não prova que a imagem fica certa nem que todo nome existe na 5.9: isso é no PC.
import sys, os, json, math, types, contextlib, shutil
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, '..'), os.path.join(D, '..', '..')]; sys.modules.pop('unreal', None)
import unreal_falso as U; sys.modules['unreal'] = U; sys.argv = ['x']; import montar_fatia1 as F; I, X = F.I, F.X
shutil.rmtree(U.SAVED, True); os.makedirs(U.SAVED); FALTOU = os.path.join(F.AQUI, 'FATIA1-FALTOU.md'); tinha = open(FALTOU, encoding='utf8').read() if os.path.exists(FALTOU) else None
n = bons = 0
def ok(q, c, v=''):
    global n, bons; n += 1; bons += bool(c); c or print('  FALHOU:', q, str(v)[:600])
# ---------- o que falta na Unreal de mentira. Severa: nome que não está aqui dá erro
E = lambda nome, v: U.enum(nome, *v.split())
for nome, v in dict(BlendMode='BLEND_TRANSLUCENT BLEND_MASKED', TranslucencyLightingMode='TLM_SURFACE_PER_PIXEL_LIGHTING', MaterialShadingModel='MSM_TWO_SIDED_FOLIAGE', MaterialSamplerType='SAMPLERTYPE_COLOR SAMPLERTYPE_NORMAL SAMPLERTYPE_MASKS', MaterialUsage='MATUSAGE_NANITE', MaterialProperty='MP_BASE_COLOR MP_ROUGHNESS MP_METALLIC MP_NORMAL MP_AMBIENT_OCCLUSION MP_OPACITY MP_OPACITY_MASK MP_SUBSURFACE_COLOR MP_EMISSIVE_COLOR', CollisionChannel='ECC_PAWN', CollisionResponseType='ECR_IGNORE ECR_BLOCK', AutoExposureMethod='AEM_HISTOGRAM').items(): setattr(U, nome, E(nome, v))
ENTRA = dict(Multiply='A B', Add='A B', Subtract='A B', Divide='A B', LinearInterpolate='A B Alpha', Power='Base Exp', AppendVector='A B', TextureSampleParameter2D='UVs', Saturate='', ComponentMask='', Normalize=''); SAI = dict(TextureSampleParameter2D=' RGB R G B A')
for t, pr in dict(Multiply={}, Add={}, Subtract={}, Divide={}, LinearInterpolate={}, Power={}, AppendVector={}, Saturate={}, Normalize={}, VertexColor={}, VertexNormalWS={}, PixelDepth={}, Constant=dict(r=0.), Constant3Vector=dict(constant=None), ComponentMask=dict(r=True, g=True, b=False, a=False), TextureCoordinate=dict(coordinate_index=0), ScalarParameter=dict(parameter_name='', default_value=0.), VectorParameter=dict(parameter_name='', default_value=None), CollectionParameter=dict(collection=None, parameter_name=''), TextureSampleParameter2D=dict(parameter_name='', texture=None, sampler_type='')).items(): setattr(U, 'MaterialExpression'+t, type('MaterialExpression'+t, (U.Obj,), dict(PROPS=pr)))
class Material(U.MaterialInterface):
    PROPS = dict(two_sided=False, blend_mode='', translucency_lighting_mode='', opacity_mask_clip_value=.33, shading_model='')
    def __init__(s, c): super().__init__(c); s.nos, s.ligas, s.saidas, s.pronto = [], [], {}, 0
class ColPar(U.Obj): PROPS = dict(parameter_name='', default_value=0.)
class Colecao(U.Asset): PROPS = dict(scalar_parameters=[])
U.Material, U.CollectionScalarParameter, U.MaterialParameterCollection = Material, ColPar, Colecao
for f in 'MaterialFactoryNew MaterialParameterCollectionFactoryNew MaterialInstanceConstantFactoryNew'.split(): setattr(U, f, type(f, (), {}))
class Mel:
    @staticmethod
    def delete_all_material_expressions(m): m.nos.clear(); m.ligas.clear(); m.saidas.clear(); MATS[:] = [x for x in MATS if x is not m]+[m]
    create_material_expression = staticmethod(lambda m, c, x, y: (lambda e: (m.nos.append(e), e)[1])(c()))
    @staticmethod
    def connect_material_expressions(a, sa, b, eb):
        ta, tb = (type(x).__name__[18:] for x in (a, b)); r = sa in SAI.get(ta, '').split(' ') and eb in ENTRA[tb].split(' ') or sa == '' and eb in ENTRA[tb].split(' '); r and MATS[-1].ligas.append((a, b, eb)); return r
    connect_material_property = staticmethod(lambda e, sa, p: (MATS[-1].saidas.__setitem__(p, e), sa in SAI.get(type(e).__name__[18:], '').split(' ') or sa == '')[1])
    recompile_material = staticmethod(lambda m: setattr(m, 'pronto', m.pronto+1)); set_base_material_usage = staticmethod(lambda m, u, v=True: True); update_material_instance = staticmethod(lambda a: None)
    set_material_instance_parent = staticmethod(lambda a, p: setattr(a, 'pai', p))
    set_material_instance_scalar_parameter_value = staticmethod(lambda a, k, v: a.par.__setitem__(k, v) or tem_par(a, k)); set_material_instance_vector_parameter_value = set_material_instance_texture_parameter_value = set_material_instance_scalar_parameter_value
def tem_par(a, k):
    if not any(e.p.get('parameter_name') == k for e in a.pai.nos): SEM.add((a.get_name(), k))
    return True
SEM = set(); MATS = []; U.MaterialEditingLibrary = Mel; U.MaterialInstanceConstant.par = property(lambda s: s.__dict__.setdefault('_par', {}))
U.StaticMesh.get_material = lambda s, i: s.mats[i]; U.StaticMesh.set_material = lambda s, i, m: s.mats.__setitem__(i, m)
velho = U.Obj.get_editor_property; U.Obj.get_editor_property = lambda s, k: [types.SimpleNamespace(get_editor_property=lambda q, m=m: m) for m in s.slots] if k == 'static_materials' and isinstance(s, U.StaticMesh) else velho(s, k)
U.Texture2D.PROPS = dict(U.Texture2D.PROPS, virtual_texture_streaming=True); U.AssetImportTask.PROPS = dict(U.AssetImportTask.PROPS, destination_name='')
SO_MALHA = [False]; SEM_NOME = [False]; IMP = []
class Tools:
    def create_asset(s, nome, pasta, cls, fab): a = cls(pasta+'/'+nome); U.ASSETS[pasta+'/'+nome] = a; cls is Material and MATS.append(a); return a
    def import_asset_tasks(s, l):
        for t in l:
            f, d = t.p['filename'], t.p['destination_path']; assert os.path.exists(f) and t.p['automated'] and not t.p['async_'], f; IMP.append(f)
            if not f.endswith('.gltf'): c = d+'/'+t.p['destination_name']; U.ASSETS[c] = U.Texture2D(c); continue
            r = t.p['options'].l[0]; assert r.p['mesh_pipeline'].p['combine_static_meshes_behavior'] == 'ICB.DO_NOT_COMBINE' and not r.p['material_pipeline'].p['import_materials'] and r.p['common_meshes_properties'].p['vertex_color_import_option'] == 'IVC.IVCIO_REPLACE'
            g = json.load(open(f)); assert '../' not in json.dumps(g) and os.path.exists(os.path.join(os.path.dirname(f), g['buffers'][0]['uri']))
            for q in g['nodes']:
                nome = os.path.basename(f)[:-5] if SO_MALHA[0] and len(g['nodes']) == 1 else q['name']; m = U.poe_malha(d+'/'+nome, g, q)
                if SEM_NOME[0]: m.slots = ['MaterialSlot_%d' % i for i in range(len(m.slots))]
U.AssetToolsHelpers.get_asset_tools = staticmethod(lambda: Tools())
class Comp(U.LocalLightComponent):
    PROPS = dict(temperature=6500., use_temperature=False, outer_cone_angle=0., inner_cone_angle=0., atmosphere_sun_light=False, light_source_angle=0., cast_shadows=True, real_time_capture=False); vis = True
    def set_visibility(s, v, p=False): s.vis = v
    def is_visible(s): return s.vis
    def set_intensity(s, v): s.p['intensity'] = v
    def set_fog_density(s, v): s.nevoa = v
for c in 'DirectionalLightComponent SkyLightComponent ExponentialHeightFogComponent'.split(): setattr(U, c, type(c, (Comp,), {}))
class Pps(U.Obj): PROPS = {a+k: None for a in ('', 'override_') for k in 'auto_exposure_method auto_exposure_min_brightness auto_exposure_max_brightness auto_exposure_speed_up auto_exposure_speed_down motion_blur_amount'.split()}
ATOR = dict(DirectionalLight='DirectionalLightComponent', SkyLight='SkyLightComponent', ExponentialHeightFog='ExponentialHeightFogComponent')
for a in 'DirectionalLight SkyLight ExponentialHeightFog SkyAtmosphere PostProcessVolume PlayerStart'.split(): setattr(U, a, type(a, (U.Actor,), dict(PROPS=dict(unbound=False, settings=Pps) if a == 'PostProcessVolume' else {})))
U.EditorActorSubsystem.spawn_actor_from_class = lambda s, k, l: (lambda a: (setattr(a, 'loc', l), U.ATORES.append(a), a)[2])(k([getattr(U, ATOR[k.__name__])()] if k.__name__ in ATOR else [Comp()] if k.__name__ in ('PointLight', 'RectLight', 'SpotLight') else []))
class Rot(U.Rotator):
    def __init__(s, q=(0, 0, 0, 1), roll=0, pitch=0, yaw=0): super().__init__(q); s.pyr = (pitch, yaw, roll)
U.Rotator = Rot; U.Actor.get_name = lambda s: s.rot; U.Actor.set_actor_rotation = lambda s, r, t: setattr(s, 'r', r) if isinstance(r, U.Rotator) else None; U.Actor.set_actor_location = lambda s, l, a, b: setattr(s, 'loc', l); U.Actor.get_actor_quat = lambda s: types.SimpleNamespace(**dict(zip('xyzw', s.r.q)))
U.Actor.set_actor_location_and_rotation = lambda s, l, r, sw, tp: (setattr(s, 'loc', l), setattr(s, 'r', r) if isinstance(r, U.Rotator) else None) and None
U.StaticMeshComponent.set_collision_response_to_channel = lambda s, c, r: s.__dict__.setdefault('resp', {}).__setitem__(c, r)
class Mid:
    def __init__(s): s.v = {}
    def set_scalar_parameter_value(s, k, v): s.v[k] = v
U.StaticMeshComponent.create_dynamic_material_instance = lambda s, i: s.__dict__.setdefault('mid', {}).setdefault(i, Mid()); U.StaticMeshComponent.get_num_materials = lambda s: len(s.p['static_mesh'].slots)
MAPA = ['/Game/Esquina/EsquinaNoite', []]; W = types.SimpleNamespace(get_path_name=lambda: MAPA[0]+'.X', get_world_settings=lambda: WS); WS = type('WS', (U.Obj,), dict(PROPS=dict(default_game_mode=None)))(); JOGO = [None]
U.UnrealEditorSubsystem.get_editor_world = lambda s: W; U.UnrealEditorSubsystem.get_game_world = lambda s: JOGO[0]
class Les:
    def new_level(s, c): MAPA[0] = c; U.ASSETS[c] = U.Asset(c); return True
    def load_level(s, c): MAPA[0] = c; return True
    def save_current_level(s): return True
U.LevelEditorSubsystem = Les; U.EditorLoadingAndSavingUtils = types.SimpleNamespace(get_dirty_map_packages=lambda: MAPA[1]); U.log_error = lambda s: U.LOG.append('!! '+s); U.Paths.project_content_dir = staticmethod(lambda: U.SAVED+'/Content')
@contextlib.contextmanager
def Barra(n, t): yield types.SimpleNamespace(make_dialog=lambda v: None, should_cancel=lambda: False, enter_progress_frame=lambda q, t: None)
U.ScopedSlowTask = Barra
class Reg:
    def get_assets_by_class(s, c, sub): return [types.SimpleNamespace(package_name='/Game/Esquina/BP_ModoEsquina', get_tag_value=lambda k: "Class'/Script/Engine.GameModeBase'"), types.SimpleNamespace(package_name='/Game/X/BP_Porta', get_tag_value=lambda k: "Class'/Script/Engine.Actor'")] if c[1] == 'Blueprint' else [U._Dado(a) for a in U.ASSETS.values() if isinstance(a, U.StaticMesh)]
U.AssetRegistryHelpers.get_asset_registry = staticmethod(lambda: Reg()); U.EditorAssetLibrary.load_blueprint_class = staticmethod(lambda c: c+'_C')
MPC = {}; U.MaterialLibrary = types.SimpleNamespace(set_scalar_parameter_value=lambda w, c, k, v: MPC.__setitem__(k, v)); G0 = []; U.register_slate_post_tick_callback = lambda f: (G0.append(f), f)[1]; U.unregister_slate_post_tick_callback = lambda h: G0.remove(h)
class Capsula(U.Comp):
    r = 42.
    def get_unscaled_capsule_radius(s): return s.r
    def set_capsule_radius(s, v): s.r = v
    def get_scaled_capsule_half_height(s): return 90
class Key(U.Obj): PROPS = dict(key_name='None')
U.CapsuleComponent, U.Key = Capsula, Key
for nm in ('Cube', 'Sphere'): b = U.StaticMesh('/Engine/BasicShapes/'+nm); b.lo, b.hi, b.slots, b.mats = [-50]*3, [50]*3, [], []; U.ASSETS['/Engine/BasicShapes/'+nm] = b
# ---------- 1. não perde trabalho de ninguém
MAPA[1] = [types.SimpleNamespace(get_name=lambda: '/Game/Esquina/EsquinaNoite')]; r = F.monta(); ok('mapa aberto com mudança não salva: não mexe em nada', r is None and not U.ATORES and MAPA[0].endswith('EsquinaNoite')); MAPA[1] = []
# ---------- 2. monta, com o primeiro defeito que o PC achou ligado (arquivo de uma malha só ganha o nome do arquivo)
SO_MALHA[0] = True; r = F.monta(); L = F.lista(); ok('todas as peças no lugar', r['feitas'] == r['total'] == len(L), (r['feitas'], r['total'], r['faltou'][:6])); ok('nada deu errado', not r['faltou'], r['faltou'][:8]); ok('a Unreal não recusou nada', not r['api'], r['api'][:8]); ok('no mapa certo', MAPA[0] == F.MAPA and WS.p['default_game_mode'] == '/Game/Esquina/BP_ModoEsquina_C')
nm = len(U.ATORES); por = {I.tag(a, I.K): a for a in U.ATORES if I.tag(a, I.K)}; malhas = [a for a in U.ASSETS.values() if isinstance(a, U.StaticMesh) and a.cam.startswith(F.JOGO)]
ok('todo material vestido', all(None not in m.mats for m in malhas), [m.get_name() for m in malhas if None in m.mats][:5]); ok('todo material fechado, com cor, brilho e metal', MATS and all(m.pronto == 1 and {'MaterialProperty.MP_BASE_COLOR', 'MaterialProperty.MP_ROUGHNESS', 'MaterialProperty.MP_METALLIC'} <= set(m.saidas) for m in MATS)); ok('nenhum parâmetro sem nó', not SEM, list(SEM)[:6]); print('  %d atores, %d malhas, %d materiais-mãe, %d instâncias' % (nm, len(malhas), len(MATS), sum(type(a) is U.MaterialInstanceConstant for a in U.ASSETS.values())))
tx = {c.split('/')[-1]: a for c, a in U.ASSETS.items() if isinstance(a, U.Texture2D)}; ok('normal vira DirectX, orm sem sRGB, cor com sRGB', all((a.p['flip_green_channel'] and not a.p['srgb']) if 'normal' in k.lower() else not a.p['srgb'] if k.endswith('_orm') else a.p['srgb'] or 'mascara' in k for k, a in tx.items()))
usa = lambda q: next(m for m in MATS if m.get_name() == q.pai.get_name()); vc = lambda n: any('VertexColor' in type(e).__name__ for e in usa(U.ASSETS[F.JOGO+'/Mat/'+n]).nos); ok('cor do vértice só onde é tinta', vc('MI_pf_parede') if F.JOGO+'/Mat/MI_pf_parede' in U.ASSETS else True); ok('no pano da casa o vermelho é o quanto está preso: não pinta', not any(vc(c.split('/')[-1]) for c in U.ASSETS if '/MI_pm_' in c))
# ---------- 3. escala, lugar e gente
P, FORA, DENTRO = F.planta(); J = X.receita(); g = I.Gltf(F.arq_de('palmeiral', 'casca')); no = next(iter(g.nos)); a = por['palmeiral/casca/'+no]; cx = I.limites(a); lo, hi = g.caixa(no); o = DENTRO*F.Lugar(g.nos[no]['t'], g.nos[no]['q']); m = [I.ue(o.p(p)) for p in I.cantos(lo, hi)]; ok('a casca da casa está em centímetros no lugar da planta', I.longe(cx, I.caixa(m)) < .5, (cx, I.caixa(m)))
b = I.limites(por['fatia1/portao/portao_esq']); ok('folha do portão: 1,1 m de altura mais ou menos, na frente da casa', .7 < (b[1][2]-b[0][2])/100 < 1.6 and abs(FORA.inv().p((b[0][0]/100, 0, b[0][1]/100))[2]-2.58) < .4, b)
ruim, alt = F.anda(); ok('da cama à esquina sem travar', not ruim and alt[0] > alt[-1]+2.5, ruim[:3]); ok('a cápsula padrão da Unreal, de 42, não passaria', F.anda(raio=.42)[0]); e = F.anda([c for c in F.caixas_da_casa()+F.caixas() if 'escada' not in c[0]])[0]; ok('controle: sem escada o teste reprova', e)
s = [a for k, a in por.items() if a.c and getattr(a.c[0], 'simula', False)]; ok('coisas soltas com peso, dormindo', len(s) > 120 and all(a.c[0].kg > 0 and not a.c[0].p['body_instance'].p['start_awake'] for a in s), len(s)); ok('ímã da geladeira não cai da porta', all(not a.c[0].simula for a in U.ATORES if any(t.startswith(X.MV) for t in I.tags(a))))
d = {l: next(a for a in U.ATORES if X.LU+l in I.tags(a)) for l in ('tv', 'quarto')}; ok('poste e luz da frente', sum(k.startswith('luz/') for k in por) == len(F.luzes()))
# ---------- 4. de novo: não duplica, não importa, não desfaz o olho do PC, e tira o que saiu
IMP.clear(); a = por['luz/poste_0']; a.c[0].p['intensity'] = 1234.; r = F.monta(); ok('rodar de novo não duplica', len(U.ATORES) == nm, (nm, len(U.ATORES))); ok('nem importa outra vez', not IMP, IMP[:3]); ok('luz acertada no olho fica', a.c[0].p['intensity'] == 1234.); ok('um relógio só', len(G0) == 1, len(G0)); ok('sem erro na segunda', not r['faltou'] and not r['api'], (r['faltou'][:4], r['api'][:4]))
sol = por['ceu/sol']; e = F.estado(); k = next(k for k in e['arquivos'] if k.startswith('mat/')); e['arquivos'].pop(k); F.grava(e); m = U.ASSETS[F.JOGO+'/Mat/'+k[4:]]; q = len(m.nos); m.nos.pop(); F.monta(); ok('material que ficou pela metade é refeito', len(m.nos) == q and m.pronto == 2, (len(m.nos), q, m.pronto))
for k, lux, chuva in ((2, True, .85), (3, True, 0), (1, False, .75)): F.troca('luz', k); c = {str(p.p['parameter_name']): p.p['default_value'] for p in U.ASSETS[F.JOGO+'/Mat/MPC_Fatia1'].p['scalar_parameters']}; ok('luz %d' % k, sol.c[0].vis == lux and abs(c['Molhado']-chuva) < 1e-6 and por['luz/poste_1'].c[0].vis == (k == 1), (sol.c[0].vis, c))
# ---------- 5. joga: F na porta da rua, no portão, luz da sala, 1 2 3
cap = Capsula(); pawn = types.SimpleNamespace(l=None, get_actor_location=lambda: pawn.l, get_components_by_class=lambda c: [cap], add_movement_input=lambda *a: None); ap = set(); yaw = [0, 0]; ctl = types.SimpleNamespace(get_control_rotation=lambda: types.SimpleNamespace(yaw=yaw[0], pitch=yaw[1]), is_input_key_down=lambda k: k.p['key_name'] in ap); Ep = X.Espaco(J)
U.GameplayStatics = types.SimpleNamespace(get_player_pawn=lambda w, i: pawn, get_player_controller=lambda w, i: ctl, get_all_actors_of_class=lambda w, c: list(U.ATORES)); JOGO[0] = types.SimpleNamespace(nome='jogo')
def vai(pos, alvo): v = Ep.ue(pos); pawn.l = U.Vector(v[0], v[1], v[2]+90); d = X.gira(Ep.q, X.menos(alvo, pos)); yaw[:] = [math.degrees(math.atan2(d[2], d[0])), math.degrees(math.atan2(d[1]-X.OLHO, math.hypot(d[0], d[2])))]
def tique(k=1): [G0[0](1/60) for _ in range(k)]
def tecla(q, k=200): ap.add(q); tique(k); ap.discard(q); tique()
mv = {m['id']: m for m in J['abre']}; pz = X.Folha(mv['porta_rua'], mv['porta_rua']); h = pz.macaneta(0); vai((h[0]+.1, .1, h[2]-.75), h); tique(3); pr = por['palmeiral/mexem/porta_rua']; fo = por['palmeiral-frente/porta/porta_por_fora']; c0 = I.limites(pr)
ok('corpo de 30 cm no Play', cap.r == 30. and X.ERROS == 0, (cap.r, X.ERROS, U.LOG[-3:])); ok('fechada, a porta segura', pr.c[0].resp['CollisionChannel.ECC_PAWN'].endswith('BLOCK')); tecla('F'); ok('F abre a porta da rua, com a folha de fora', I.longe(I.limites(pr), c0) > 50 and I.longe(I.limites(fo), I.limites(pr)) < 40 and X.ERROS == 0, (X.ERROS, U.LOG[-3:])); ok('aberta, deixa passar', pr.c[0].resp['CollisionChannel.ECC_PAWN'].endswith('IGNORE') and fo.c[0].resp['CollisionChannel.ECC_PAWN'].endswith('IGNORE'))
ge = X.Folha(mv['portao'], mv['portao']); h = ge.macaneta(0); pe = por['fatia1/portao/portao_esq']; pd = por['fatia1/portao/portao_dir']; z0 = [I.limites(x) for x in (pe, pd)]; vai((h[0], 0., h[2]-.9), h); tique(2); tecla('F', 300); ok('F abre as duas folhas do portão', all(I.longe(I.limites(x), z) > 40 for x, z in zip((pe, pd), z0)) and X.ERROS == 0, U.LOG[-3:])
br = [a for a in U.ATORES if I.tag(a, 'F1_brilho:')]; ok('todas as lâmpadas de casa apagam com a luz', {I.tag(a, 'F1_brilho:') for a in br} == {'tv', 'mesa', 'pia', 'quarto', 'corredor', 'banheiro', 'quintal'}, [(I.tag(a, 'F1_brilho:'), a.rot) for a in br]); i = next(x for x in J['interruptores'] if x['id'] == 'sala'); p = i['pos']; vai((p[0], .1, p[2]-.5), p); tique(2); tecla('F', 5); me = [a for a in br if I.tag(a, 'F1_brilho:') in ('mesa', 'meio')]; ok('interruptor da sala apaga a luz e o vidro da lâmpada', me and all(m.v['Acende'] == 0 for a in me for m in a.c[0].mid.values()) and not next(a for a in U.ATORES if X.LU+'mesa' in I.tags(a)).c[0].vis, (len(me), X.ERROS))
q0 = por['palmeiral/mexem/helice'].r.q; tique(3); ok('ventilador gira', por['palmeiral/mexem/helice'].r.q != q0); tecla('Two', 2); ok('2 no Play: sol depois da chuva', sol.c[0].vis and MPC.get('Molhado') == .85); tecla('Three', 2); ok('3: manhã seca', MPC['Molhado'] == 0); JOGO[0] = None; tique(); ok('fim do Play, sem erro', X.ERROS == 0 and X.PARTIDA is None, U.LOG[-3:])
# ---------- 6. a casa depois, os nomes de gaveta perdidos, o que falta aparece, e desfaz
k = sum(X.LU+'abajur' in I.tags(a) and a.c[0].vis for a in U.ATORES); r = F.troca('versao', 'depois'); ok('versão depois dela', r['feitas'] == len(F.lista('depois')) and not r['faltou'] and not k and next(a for a in U.ATORES if X.LU+'abajur' in I.tags(a)).c[0].vis, (r['feitas'], r['faltou'][:4])); F.troca('versao', 'antes'); ok('e volta', len(U.ATORES) == nm, (len(U.ATORES), nm))
a = {k: v for k, v in U.ASSETS.items()}; [U.ASSETS.pop(k) for k in list(U.ASSETS) if k.startswith(F.JOGO+'/Malhas/palmeiral_frente')]; SEM_NOME[0] = True; r = F.monta(); v = [m for c, m in U.ASSETS.items() if c.startswith(F.JOGO+'/Malhas/palmeiral_frente')]; ok('sem nome de gaveta, veste pela ordem', v and all(None not in m.mats for m in v) and not r['faltou'] and any('pela ordem' in x for x in r['aviso']), r['faltou'][:3]); SEM_NOME[0] = False
U.ASSETS.pop(next(k for k in U.ASSETS if '/Malhas/palmeiral/casca/' in k)); vi = I.importa; I.importa = lambda f, *a: None if 'casca' in f else vi(f, *a); r = F.monta(); I.importa = vi; ok('malha que não entra é dita, e o resto continua', any('casca' in x for x in r['faltou']) and r['feitas'] > 400 and 'casca' in r['texto'], r['faltou'][:3])
F.sempre(); t = open(U.SAVED+'/Content/Python/init_unreal.py').read(); F.sempre(); ok('ligar sempre: uma vez só, e desliga limpo', t == open(U.SAVED+'/Content/Python/init_unreal.py').read() and t.count(F.INI) == 1 and compile(t, 'x', 'exec')); F.sempre(False); ok('desligou', F.INI not in open(U.SAVED+'/Content/Python/init_unreal.py').read())
alheio = U.EditorActorSubsystem().spawn_actor_from_object(U.ASSETS['/Engine/BasicShapes/Cube'], U.Vector()); F.desfaz(); ok('desfaz tira tudo o que é meu e só o que é meu', U.ATORES == [alheio] and not G0, len(U.ATORES))
if tinha is None: os.path.exists(FALTOU) and os.remove(FALTOU)
else: open(FALTOU, 'w', encoding='utf8').write(tinha)
shutil.rmtree(U.SAVED, True); print('%d de %d passaram' % (bons, n)); sys.exit(bons != n)
