# O corpo dele na Fatia 1, em primeira pessoa (V troca para a terceira). No editor, uma vez: corpo_dele.poe(). No jogo quem chama é o montar_fatia1 (Partida.passo).
# Olhar para baixo mostra peito, perna e tênis; a mão vai à maçaneta de verdade. O esqueleto anda pelo movimento misturado (parado, andar, corridinha), na velocidade da cápsula, para o pé não escorregar.
import json, math, os
import unreal
D = '/Game/Fatia1/Corpo'; ETIQUETA = 'F1_corpo_dele'; AN = '/Game/Protagonistas/Anima/'; V_ANDA, V_CORRE = 125., 262.; PASSO, CORRE = 150., 330.; OLHO = 165.; SOLA = 2.2; ALCANCE = 125.; ESPERA = .24
C = unreal.BoneSpaces.COMPONENT_SPACE if hasattr(unreal, 'BoneSpaces') else None; ML = unreal.MathLibrary; V3 = unreal.Vector
def tecla(n): k = unreal.Key(); k.import_text(n); return k
def movimento():
    E = unreal.EditorAssetLibrary; r = []
    for n, v in (('A_Ele_parado_bolsos', 0.), ('A_Ele_andar', V_ANDA), ('A_Ele_corridinha', V_CORRE)):
        c = '%s/%s_preso' % (D, n); a = E.load_asset(c) if E.does_asset_exist(c) else E.duplicate_asset(AN+n, c); a.set_editor_property('force_root_lock', True); E.save_loaded_asset(a, False); r.append((a, v))      # cópia com a raiz presa: quem anda é a cápsula
    c = D+'/BS_Ele_passo'
    if E.does_asset_exist(c): b = E.load_asset(c)
    else: f = unreal.BlendSpaceFactory1D(); f.set_editor_property('target_skeleton', r[0][0].get_editor_property('skeleton')); b = unreal.AssetToolsHelpers.get_asset_tools().create_asset('BS_Ele_passo', D, unreal.BlendSpace1D, f)
    p = list(b.get_editor_property('blend_parameters')); p[0].set_editor_property('display_name', 'Velocidade'); p[0].set_editor_property('min', 0.); p[0].set_editor_property('max', V_CORRE); p[0].set_editor_property('grid_num', 4); b.set_editor_property('blend_parameters', p); L = []
    for a, v in r: s = unreal.BlendSample(); s.set_editor_property('animation', a); s.set_editor_property('sample_value', V3(v, 0, 0)); s.set_editor_property('rate_scale', 1.); L.append(s)
    b.set_editor_property('sample_data', L); E.save_loaded_asset(b, False); return b
def poe():
    E = unreal.EditorAssetLibrary; EA = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); b = movimento()
    for a in EA.get_all_level_actors():
        if a.actor_has_tag(ETIQUETA): EA.destroy_actor(a)
    a = EA.spawn_actor_from_object(E.load_asset('/Game/Protagonistas/Ele/Alta/Ele/BP_Ele'), V3(0, 0, -3000)); a.tags = [ETIQUETA]; a.set_actor_label('Corpo dele'); a.set_folder_path('Fatia1/corpo'); a.set_actor_enable_collision(False)
    for c in a.get_components_by_class(unreal.SceneComponent):
        n = c.get_name()
        if n == 'Body': c.set_skeletal_mesh_asset(E.load_asset('/Game/Protagonistas/Ele/Vestido/SKM_Ele_corpo2')); m = E.load_asset('/Game/Protagonistas/Ele/Inteiro/Ele/Body/Materials/MI_Body_Baked_VT'); [c.set_material(i, m) for i in range(c.get_num_materials())]
        elif n == 'SkeletalMesh': c.set_skeletal_mesh_asset(E.load_asset('/Game/Moda/Alfaiate/SK_ele_veste2_pano')); [c.set_material(i, E.load_asset(k)) for i, k in enumerate(('/Game/Moda/Alfaiate/MI_ele_jeans', '/Game/Moda/Alfaiate/MI_ele_camiseta2', '/Game/Moda/Alfaiate/MI_ele_acabamento', '/Game/Moda/Basica/Pano/MI_ele_tenis'))]      # roupa do alfaiate: fatia1/roupa_dele.py
        elif n == 'Hair': g = E.load_asset('/Game/Protagonistas/Cabelo7/B_Ele_S_Clean'); c.set_groom_asset(g.get_editor_property('groom')); c.set_binding_asset(g); m = E.load_asset('/Game/Protagonistas/Cabelo7/MI_Ele'); [c.set_material(i, m) for i in range(max(1, c.get_num_materials()))]
        if hasattr(c, 'set_mobility'): c.set_mobility(unreal.ComponentMobility.MOVABLE)
    return dict(amostras=[[str(x.get_editor_property('animation').get_name()), x.get_editor_property('sample_value').x] for x in b.get_editor_property('sample_data')], pecas=[[c.get_name(), c.get_skeletal_mesh_asset() and c.get_skeletal_mesh_asset().get_name()] for c in a.get_components_by_class(unreal.SkeletalMeshComponent)])
# No jogo, nunca set_editor_property em componente: o editor recria as peças do ator e tudo que foi guardado morre. Aqui é atribuição direta.
class Corpo:
    def __init__(s, w, p, pc):
        s.w, s.p, s.pc = w, p, pc; s.ok = False; a = unreal.GameplayStatics.get_all_actors_with_tag(w, ETIQUETA)
        if not a: return
        s.a = a[0]; SK = {c.get_name(): c for c in s.a.get_components_by_class(unreal.SkinnedMeshComponent)}; s.b = SK['Body']; s.cap = p.get_components_by_class(unreal.CapsuleComponent)[0]; s.mov = p.get_components_by_class(unreal.CharacterMovementComponent)[0]; s.cam = p.get_components_by_class(unreal.CameraComponent)[0]
        for c in p.get_components_by_class(unreal.SkeletalMeshComponent): c.set_visibility(False, False); c.set_cast_shadow(False)
        SN, KR = unreal.AttachmentRule.SNAP_TO_TARGET, unreal.AttachmentRule.KEEP_RELATIVE; s.a.set_owner(p); s.a.attach_to_component(s.cap, 'None', SN, SN, unreal.AttachmentRule.KEEP_WORLD, False)
        s.cam.attach_to_component(s.cap, 'None', SN, SN, SN, False); s.cam.use_pawn_control_rotation = True; s.cam.constrain_aspect_ratio = False
        s.b.visibility_based_anim_tick_option = unreal.VisibilityBasedAnimTickOption.ALWAYS_TICK_POSE_AND_REFRESH_BONES; s.bs = unreal.load_asset(D+'/BS_Ele_passo'); s.b.play_animation(s.bs, True)
        po = s.a.call_method('AddComponentByClass', args=(unreal.PoseableMeshComponent, False, unreal.Transform(), False)); po.attach_to_component(s.b, 'None', SN, SN, SN, False); po.set_skinned_asset_and_update(s.b.get_skeletal_mesh_asset(), True); po.copy_pose_from_skeletal_component(s.b); [po.set_material(i, s.b.get_material(i)) for i in range(s.b.get_num_materials())]; s.po = po
        for n, c in SK.items():
            if n != 'Body': c.set_leader_pose_component(po)
        s.b.set_visibility(False, False); po.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); s.cabeca = [c for n, c in SK.items() if n == 'Face']+list(s.a.get_components_by_class(unreal.GroomComponent))
        try: s.arq = os.path.join(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()), 'Fatia1', 'visao.json'); s.v = json.load(open(s.arq))
        except Exception: s.v = {}
        s.v.setdefault('fov', 80.); s.v.setdefault('terceira', False); s.k = {n: tecla(n) for n in ('V', 'Hyphen', 'Equals', 'LeftShift')}; s.antes = set(); s.vel = 0.; s.giro = p.get_actor_rotation().yaw; s.mao = 0.; s.alvo = None; s.t = 0.; s.abriu = {}; s.sobe = 0.; s.dist = 0.
        m = s.mov; m.max_walk_speed = PASSO; m.max_acceleration = 380.; m.braking_deceleration_walking = 420.; m.ground_friction = 5.; m.max_step_height = 45.
        unreal.SystemLibrary.execute_console_command(w, 'r.SetNearClipPlane 3'); s.visao(); s.ok = True
    def visao(s):
        t = s.v['terceira']; s.cam.set_field_of_view(float(s.v['fov']))
        for c in s.cabeca:                               # em primeira pessoa a cabeça some para ele e para de trabalhar (custava 6 ms); a sombra continua inteira. Pelo só em terceira
            c.set_component_tick_enabled(t)
            if isinstance(c, unreal.GroomComponent): c.set_visibility(t, False)
            else: c.set_owner_no_see(not t); c.set_cast_hidden_shadow(True); c.set_forced_lod(0 if t else 5)
        try: json.dump(s.v, open(s.arq, 'w'))
        except Exception: pass
    def osso(s, b): return s.po.get_bone_location_by_name(b, C)
    def aponta(s, b, f, alvo):
        u, v = ML.normal(s.osso(f)-s.osso(b)), ML.normal(alvo-s.osso(b)); e = u.cross(v); g = math.degrees(math.atan2(e.length(), u.dot(v)))
        if g > .05: s.po.set_bone_rotation_by_name(b, ML.compose_rotators(s.po.get_bone_rotation_by_name(b, C), ML.rotator_from_axis_and_angle(ML.normal(e), g)), C)
    def braco(s, alvo, k, l='r'):                       # ombro e cotovelo até o ponto; o osso não estica
        o, el, ha = s.osso('upperarm_'+l), s.osso('lowerarm_'+l), s.osso('hand_'+l); t = ha+(alvo-ha)*k; A, B = (el-o).length(), (ha-el).length(); d = t-o; m = max(abs(A-B)+1, min(d.length(), (A+B)*.985)); n = ML.normal(d); ca = max(-1, min(1, (A*A+m*m-B*B)/(2*A*m))); q = V3(.45 if o.x > 0 else -.45, 0, -1); p = ML.normal(q-n*q.dot(n))
        s.aponta('upperarm_'+l, 'lowerarm_'+l, o+n*(A*ca)+p*(A*math.sqrt(1-ca*ca))); s.aponta('lowerarm_'+l, 'hand_'+l, o+n*m)
    def passo(s, dt, partida):
        if not s.ok: return
        dt = min(dt, .05); s.t += dt; pc, p = s.pc, s.p
        for n in ('V', 'Hyphen', 'Equals'):
            d = pc.is_input_key_down(s.k[n])
            if d and n not in s.antes: s.v['terceira'] = (not s.v['terceira']) if n == 'V' else s.v['terceira']; s.v['fov'] = max(60., min(110., s.v['fov']+{'V': 0, 'Hyphen': -5, 'Equals': 5}[n])); s.visao()
            (s.antes.add if d else s.antes.discard)(n)
        # rede: caiu do mundo, volta para o último chão firme
        l = p.get_actor_location()
        if not s.mov.is_falling(): s.firme = l
        elif hasattr(s, 'firme') and l.z < s.firme.z-1500: s.mov.stop_movement_immediately(); p.set_actor_location(s.firme, False, True); unreal.log_warning('fatia1: caiu do mundo em %d, %d; voltou' % (l.x, l.y))
        s.mov.max_walk_speed = CORRE if pc.is_input_key_down(s.k['LeftShift']) else PASSO
        ve = p.get_velocity(); v = math.hypot(ve.x, ve.y); s.vel += (v-s.vel)*min(1, dt*9); yaw = pc.get_control_rotation().yaw; dif = lambda a, b: (a-b+180) % 360-180
        # corpo: parado, o pé fica no chão até o olhar virar 55 graus; andando, vai com o passo; de costas o passo roda ao contrário
        tras = 1.; alvo = s.giro
        if v > 12:
            r = dif(math.degrees(math.atan2(ve.y, ve.x)), yaw)
            if abs(r) > 100: tras = -1.; r = dif(r+180, 0)
            alvo = yaw+max(-50, min(50, r))
        elif abs(dif(yaw, s.giro)) > 55: alvo = yaw
        s.giro += dif(alvo, s.giro)*min(1, dt*(8 if v > 12 else 5)); x = dif(s.giro, yaw)
        if abs(x) > 80: s.giro = yaw+math.copysign(80, x); x = dif(s.giro, yaw)
        s.a.set_actor_rotation(unreal.Rotator(0, 0, s.giro-90), False); f = V3(math.cos(math.radians(s.giro)), math.sin(math.radians(s.giro)), 0); L = s.cap.get_world_location(); L.z += SOLA-s.cap.get_scaled_capsule_half_height()-2; s.a.set_actor_location(L-f*8, False, False)
        i = s.b.get_anim_instance()
        if not isinstance(i, unreal.AnimSingleNodeInstance): s.b.play_animation(s.bs, True); i = s.b.get_anim_instance()      # o MetaHuman solta o tocador ao nascer
        if i: i.set_blend_space_position(V3(min(s.vel, V_CORRE), 0, 0)); ritmo = 1. if s.vel < 8 else max(.55, min(1.5, s.vel/V_ANDA if s.vel < V_ANDA else s.vel/min(s.vel, V_CORRE))); s.b.set_play_rate(ritmo*tras)
        s.po.copy_pose_from_skeletal_component(s.b)
        # mão na maçaneta: a mão chega primeiro, a porta espera por ela, o tronco inclina junto, e só depois solta
        for m in partida.g.moveis:
            u = s.abriu.get(m.id); s.abriu[m.id] = m.alvo
            if u is not None and u != m.alvo and m.passa: s.alvo = [m, 0., None]
        s.inclina = V3(0, 0, 0)
        if s.alvo:
            m, t, l = s.alvo; t += dt; G = [V3(*partida.E.ue(h.macaneta(m.graus(h)))) for h in m.folhas]; T = s.po.get_world_transform(); al = min(G, key=lambda h: (h-L).length()); a = ML.inverse_transform_location(T, al)
            if l is None: l = min('rl', key=lambda k: (a-s.osso('upperarm_'+k)).length()-(12 if k == 'r' else 0))
            far = (a-s.osso('upperarm_'+l)).length(); s.alvo = [m, t, l]
            if t < ESPERA and far < ALCANCE: m.t, m.k = 0, m.de
            if t > 1.35 or far > ALCANCE+25: s.alvo = None; s.mao = 0.
            else:
                x = min(1, t/ESPERA)*max(0, min(1, (1.35-t)/.4)); s.mao = x*x*(3-2*x); falta = max(0., far-58)*s.mao; d = a-s.osso('neck_01'); d.z = 0; d = ML.normal(d)
                s.aponta('spine_01', 'neck_01', s.osso('neck_01')+d*min(26, falta*.75)); w = ML.transform_direction(T, d); s.inclina = w*min(12, falta*.3)
                s.braco(a-ML.normal(a-s.osso('upperarm_'+l))*8+V3(0, 0, 2), s.mao, l)
        # câmera: olho a 1,65 m, com um resto do balanço da cabeça; olhando para baixo, vai um pouco à frente para mostrar o peito e não o pescoço
        pit = dif(pc.get_control_rotation().pitch, 0); hz = s.osso('head').z; s.media = getattr(s, 'media', hz); s.media += (hz-s.media)*min(1, dt*1.5); s.sobe += ((hz-s.media)*.45-s.sobe)*min(1, dt*14); z = OLHO+SOLA-s.cap.get_scaled_capsule_half_height()
        yr = math.radians(dif(yaw, s.cap.get_world_rotation().yaw)); fr = 5.+max(0, -pit)/90*12
        if not s.v['terceira']: s.cam.set_relative_location(V3(math.cos(yr)*fr, math.sin(yr)*fr, z+s.sobe), False, True); s.cam.add_world_offset(s.inclina, False, True)
        else:
            R = pc.get_control_rotation(); o = s.cap.get_world_location()+V3(0, 0, z-10); lado = ML.get_right_vector(R)*32; fim = o+lado-ML.get_forward_vector(R)*230; h = unreal.SystemLibrary.sphere_trace_single(s.w, o, fim, 14., unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [p, s.a], unreal.DrawDebugTrace.NONE, True); k = h.to_tuple()[2] if h else 1.; k = h.to_tuple()[3]/max(1., (fim-o).length()) if h else 1.; s.dist += (k-s.dist)*min(1, dt*(20 if k < s.dist else 4)); s.cam.set_world_location(o+(fim-o)*max(.08, s.dist), False, True)
