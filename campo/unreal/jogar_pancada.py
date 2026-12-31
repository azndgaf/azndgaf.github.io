# Partida do mapa pequeno "Teste de pancada": ELE 2 e ELE 3 vestidos, respirando, olhando e piscando. Abre com -game, sem editor.
# Tudo que é vínculo (roupa no corpo, movimento no rosto) se liga aqui: gravado no mapa ele se perde ao reabrir.
import ctypes, json, math, os, sys, traceback
import unreal as X
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fatia1')); import arma_v9, bala, soco
QUEM = ('ELE_2', 'ELE_3'); ANIMA = '/Game/Gente/Anima/AS_%s_%s'; ROUPA = '/Game/Gente/Roupa/%s/SK_ele_veste2'
OLHO = 165.; PERTO = 34.; ESC = X.Key(); ESC.import_text('Escape'); SALA = (-170., 170., -40., 260.)          # altura dos olhos, o mais perto que se chega de alguém, até onde se anda
S = dict(t=0., ok=False, gente={}, prova=os.environ.get('PANCADA_PROVA'), i=0, q=[], r={}, foto=0)
def mundo():
    for w in X.ObjectIterator(X.World):
        try:
            if X.GameplayStatics.get_player_pawn(w, 0): return w
        except Exception: pass
def peca(a, n): return [c for c in a.get_components_by_class(X.SkeletalMeshComponent) if c.get_name() == n][0]
def veste(q, a, r, t):                                   # movimento no corpo e no rosto, roupa presa no corpo
    b, f = peca(a, 'Body'), peca(a, 'Face'); f.set_leader_pose_component(None)
    for c, s in ((b, 'corpo'), (f, 'rosto')): c.play_animation(X.load_asset(ANIMA % (q, 'solto' if s == 'corpo' and (q == 'ELE_3' or getattr(S.get('apanha', {}).get(q), 'solto', False)) else s)), True); c.set_position(t % 10., False)
    r.set_actor_transform(b.get_world_transform(), False, True); c = r.skeletal_mesh_component; c.set_leader_pose_component(None); c.set_leader_pose_component(b); S['gente'][q] = (a, b, f); S.setdefault('pano', {})[q] = (r, t-S.get('hora', 0.))
def liga(w):
    ex = lambda c: X.SystemLibrary.execute_console_command(w, c)
    for c in ('r.HairStrands.Visibility.MSAA.SamplePerPixel 8', 'r.HairStrands.Raytracing 0', 'r.Shadow.Virtual.SMRT.RayCountLocal 5', 'r.Lumen.TranslucencyVolume.GridPixelSize 64', 'r.LumenScene.DirectLighting.UpdateFactor 64', 'r.LumenScene.Radiosity.UpdateFactor 128', 'r.Lumen.Reflections.DownsampleFactor 2', 'r.TSR.History.ScreenPercentage 100', 'r.MotionBlurQuality 0', 'fov 50', 'DisableAllScreenMessages')+tuple(x for x in os.environ.get('PANCADA_CVAR', '').split(';') if x): ex(c)
    por = {str(t): a for a in X.GameplayStatics.get_all_actors_of_class(w, X.Actor) for t in a.tags if str(t) in QUEM}
    panos = [a for a in X.GameplayStatics.get_all_actors_with_tag(w, 'roupa')]
    for q in QUEM:
        a = por[q]; r = min(panos, key=lambda z: (z.get_actor_location()-a.get_actor_location()).length()); r.skeletal_mesh_component.set_skeletal_mesh_asset(X.load_asset(ROUPA % q)); veste(q, a, r, 0. if q == 'ELE_2' else 3.7)
    ex('obj gc')                                         # a faxina de memória troca a peça do corpo uma vez: que seja agora, na carga
    for v in X.GameplayStatics.get_all_actors_of_class(w, X.PostProcessVolume):       # a mesma exposição da câmera das fotos
        s = v.get_editor_property('settings'); s.set_editor_property('override_depth_of_field_fstop', True); s.set_editor_property('depth_of_field_fstop', 5.6); v.set_editor_property('settings', s)
    p = X.GameplayStatics.get_player_pawn(w, 0); m = p.get_component_by_class(X.FloatingPawnMovement)
    if m: m.set_editor_property('max_speed', 130.); m.set_editor_property('acceleration', 500.); m.set_editor_property('deceleration', 700.)
    olha(w, (0., 215.), (0., 158.)); S['ok'] = True; X.log('PANCADA: ligada')
def saiu(w):                                             # Esc, perguntado ao jogo e ao Windows (só com a janela do jogo na frente)
    u = ctypes.windll.user32; n = ctypes.c_ulong(0); u.GetWindowThreadProcessId(ctypes.c_void_p(u.GetForegroundWindow()), ctypes.byref(n)); t = u.GetAsyncKeyState(0x1B)
    v = X.GameplayStatics.get_player_controller(w, 0).was_input_key_just_pressed(ESC); r = v or (n.value == os.getpid() and bool(t & 0x8001))
    if r: X.log('PANCADA: Esc (jogo %s, windows %s)' % (v, hex(t & 0xffff)))
    return r
def cuida():                                             # a cada quadro: o motor trocou a peça do corpo? religa tudo no mesmo instante do movimento
    for q in QUEM:
        a, b, _ = S['gente'][q]; r, ini = S['pano'][q]
        try: igual = r.skeletal_mesh_component.get_editor_property('leader_pose_component') == peca(a, 'Body') and b.get_owner() == a
        except Exception: igual = False
        if not igual: X.log('PANCADA: religou %s aos %.1f s' % (q, S.get('hora', 0.))); veste(q, a, r, S.get('hora', 0.)+ini)
def olha(w, onde, alvo, z=OLHO, para=0.):
    p = X.GameplayStatics.get_player_pawn(w, 0); v = X.Vector(onde[0], onde[1], z); p.set_actor_location(v, False, True)
    X.GameplayStatics.get_player_controller(w, 0).set_control_rotation(X.MathLibrary.find_look_at_rotation(v, X.Vector(alvo[0], para, alvo[1])))
def anda(w):                                             # a pé, na altura dos olhos, sem entrar em ninguém nem sair da sala
    p = X.GameplayStatics.get_player_pawn(w, 0); l = p.get_actor_location(); x = min(max(l.x, SALA[0]), SALA[1]); y = min(max(l.y, SALA[2]), SALA[3])
    for a, _, _ in S['gente'].values():
        z = next((v for v in S.get('apanha', {}).values() if v.a == a and v.ferido and v.ferido.caido is not None), None)
        for o, raio in ([(z.b.get_socket_location(n), 26.) for n in ('pelvis', 'spine_04', 'head', 'calf_l', 'calf_r', 'foot_l', 'foot_r')] if z else [(a.get_actor_location(), PERTO)]):      # caído, desvia do corpo inteiro no chão
            dx, dy = x-o.x, y-o.y; d = math.hypot(dx, dy)
            if d < raio: x, y = (o.x+dx/d*raio, o.y+dy/d*raio) if d > .1 else (o.x, o.y+raio)
    if abs(l.x-x)+abs(l.y-y)+abs(l.z-OLHO) > .05: p.set_actor_location(X.Vector(x, y, OLHO), False, True)
# prova: quatro lugares, quadros medidos em cada um, e a piscada parada em seis instantes
CENAS = [('os dois', (0., 215.), (0., 158.), 30.), ('ELE 2', (62., 78.), (62., 165.), 6.), ('ELE 3', (-62., 78.), (-62., 160.), 6.), ('corpo inteiro', (62., 250.), (62., 100.), 6.)]
PISCA = [.95, 1.05, 1.10, 1.15, 1.22, 1.35]
def prova(w, dt):
    S['t'] += dt; S['q'].append(dt)
    if S['i'] < len(CENAS):
        n, o, a, d = CENAS[S['i']]
        if S['t'] < .2 or S['foto'] == 0: olha(w, o, a); S['foto'] = 1
        if os.environ.get('PANCADA_CONTA') and S['t'] > d-3 and S.get('conta') != n: S['conta'] = n; X.log('CONTA '+n); [X.SystemLibrary.execute_console_command(w, c) for c in ('r.ProfileGPU.ShowUI 0', 'ProfileGPU')]
        if S['t'] > d-.5 and S['foto'] == 1: S['foto'] = 2; X.SystemLibrary.execute_console_command(w, 'Shot')
        if S['t'] < d: return
        z = sorted(S['q'][-120:-35] or S['q']); S['r'][n] = dict(fps=round(len(z)/sum(z), 1), pior=round(1/z[-3], 1))
    elif S['i'] < len(CENAS)+len(PISCA):
        t = PISCA[S['i']-len(CENAS)]
        for c in S['gente']['ELE_2'][1:]: c.set_play_rate(.001); c.set_position(t, False)
        if S['foto'] == 0: olha(w, (62., 52.), (62., 170.), 170.); S['foto'] = 1
        if S['t'] > 1.2 and S['foto'] == 1: S['foto'] = 2; X.SystemLibrary.execute_console_command(w, 'Shot')
        if S['t'] < 1.7: return
    else:
        json.dump(S['r'], open(os.path.join(S['prova'], 'pancada.json'), 'w')); X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    S.update(t=0., q=[], foto=0, i=S['i']+1)
# prova andando: empurra o jogador contra as pessoas e as paredes pelo mesmo caminho do teclado, e guarda o mais perto que chegou
PONTOS = [(62., 0.), (0., 150.), (-62., 0.), (-400., 100.), (62., 60.), (0., 0.), (400., 100.), (-62., 60.), (0., 600.), (62., -10.), (0., -300.)]
def passeio(w, dt):
    anda(w); p = X.GameplayStatics.get_player_pawn(w, 0); l = p.get_actor_location(); k = S.setdefault('k', dict(t=0., foto=0, perto=999., q=[], fora=0)); k['t'] += dt; k['q'].append(dt)
    x, y = PONTOS[int(k['t']/6.) % len(PONTOS)]; v = X.Vector(x-l.x, y-l.y, 0.)
    if v.length() > 5: p.add_movement_input(v.normal(), 1., False)
    q = QUEM[int(k['t'] > 110)] if os.environ.get('PANCADA_BRIGA') else QUEM[int(k['t']/12.) % 2]; c = S['gente'][q][2].get_socket_location('head'); X.GameplayStatics.get_player_controller(w, 0).set_control_rotation(X.MathLibrary.find_look_at_rotation(l, c))
    k['perto'] = min([k['perto']]+[math.hypot(l.x-a.get_actor_location().x, l.y-a.get_actor_location().y) for a, _, _ in S['gente'].values()]); k['fora'] += l.x < SALA[0]-9 or l.x > SALA[1]+9 or l.y < SALA[2]-9 or l.y > SALA[3]+9
    if k['t'] > 10+k['foto']*15: k['foto'] += 1; X.SystemLibrary.execute_console_command(w, 'Shot')
    if k['t'] > float(os.environ['PANCADA_ANDA']) and not k.get('fim'):
        k['fim'] = 1; z = sorted(k['q'][300:]); json.dump(dict(fps=round(len(z)/sum(z), 1), um_por_cento=round(1/z[-len(z)//100], 1), pior=round(1/z[-1], 1), travadas=sum(d > .05 for d in z), perto=round(k['perto'], 1), fora=k['fora']), open(os.path.join(S['prova'], 'passeio.json'), 'w')); X.log('PANCADA: passeio feito'); X.SystemLibrary.execute_console_command(w, 'rhi.DumpResourceMemory summary'); X.SystemLibrary.execute_console_command(w, 'rhi.DumpResourceMemory 60')
    return bool(k.get('fim'))
# a V9: G puxa e guarda, botão esquerdo atira, direito mira, R troca o pente
def tecla(n): k = X.Key(); k.import_text(n); return k
TEC = {n: tecla(n) for n in ('G', 'R', 'E', 'N', 'LeftMouseButton', 'RightMouseButton')}
def livre(w):                                            # quanto falta até o corpo de alguém ou a parede, na direção do olhar
    l = X.GameplayStatics.get_player_pawn(w, 0).get_actor_location(); y = math.radians(X.GameplayStatics.get_player_controller(w, 0).get_control_rotation().yaw); fx, fy = math.cos(y), math.sin(y); m = 999.
    for a, _, _ in S['gente'].values():
        o = a.get_actor_location(); dx, dy = o.x-l.x, o.y-l.y; f = dx*fx+dy*fy; r = abs(dx*fy-dy*fx)
        if f > 0 and r < 46: m = min(m, f-math.sqrt(max(0., 1-(r/46)**2))*15)
    for c, d, k in ((l.x, fx, (-340., 340.)), (l.y, fy, (-205., 430.))):
        if abs(d) > .01: m = min(m, ((k[1] if d > 0 else k[0])-c)/d)
    return m
def aperto(pc, n): r = S.get('robo'); return n in r['just'] if r else pc.was_input_key_just_pressed(TEC[n])
def segura(pc, n): r = S.get('robo'); return n in r['baixo'] if r else pc.is_input_key_down(TEC[n])
def v9(w, dt, atira=None, mira=None):
    pc = X.GameplayStatics.get_player_controller(w, 0); a = S.get('v9')
    if not a:
        if not X.GameplayStatics.get_all_actors_with_tag(w, arma_v9.ETQ): return
        a = S['v9'] = arma_v9.Arma(w, pc); S['fov'] = 50.
    j = lambda n: aperto(pc, n)
    if j('G'): a.liga(not a.on)
    if j('R') and a.on: a.recarrega()
    if j('E') and a.on: a.engatilha()
    if not a.on and a.saque < .02: a.a['braco'].set_actor_hidden_in_game(True); f = 50.
    else: f = 78.-20.*a.mira; a.passo(dt, j('LeftMouseButton') if atira is None else atira, segura(pc, 'RightMouseButton') if mira is None else mira, X.GameplayStatics.get_player_camera_manager(w, 0).get_camera_location(), pc.get_control_rotation(), livre(w))
    n = S['fov']+(f-S['fov'])*min(1, dt*9)
    if abs(n-S['fov']) > .01: S['fov'] = n; pc.fov(n) if hasattr(pc, 'fov') else X.SystemLibrary.execute_console_command(w, 'fov %.2f' % n)
# prova da V9: a mesma conta do jogo, parada em instantes escolhidos
ROTEIRO = [('quadril', 0), ('mira', 0), ('tiro 0,02 s', .02), ('tiro 0,05 s', .046), ('pente sai', .33), ('pente vem', .80), ('pente entra', 1.05), ('puxa', 1.66), ('volta', 3.)]
if os.environ.get('PANCADA_V9') == 'puxa': ROTEIRO = [('quadril', 0), ('mao vai', 1.52), ('puxa', 1.80), ('volta', 1.6)]
if os.environ.get('PANCADA_V9') == 'lados': ROTEIRO = [('quadril', 0), ('pente entra', 1.14), ('puxa', 1.66)]          # a pegada vista por fora: esquerda, direita, frente e baixo
LADOS = [(0, -34, 3), (0, 34, 3), (30, -14, 10), (4, -8, -32)]
def prova_v9(w, dt):
    S['t'] += dt; a = S.get('v9'); i = S['i']; n, q = ROTEIRO[i] if i < len(ROTEIRO) else (None, 0)
    if not a: olha(w, (0., 215.), (0., 158.)); v9(w, dt, False, False); return
    if n is None: json.dump(S['r'], open(os.path.join(S['prova'], 'v9.json'), 'w')); X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    if not a.on: a.liga(True)
    para = S.get('para', 0)
    if para and os.environ['PANCADA_V9'] == 'lados':
        S['para'] += dt; k = int(S['para']/1.6)
        if k >= len(LADOS): S['para'] = 0; S['lado'] = None; S['i'] += 1; S['t'] = 0.; olha(w, (0., 215.), (0., 158.)); return
        if S.get('lado') != k: S['lado'] = k; S['bateu'] = False; T = a.a['corpo'].get_actor_transform(); T.scale3d = X.Vector(1, 1, 1); m = X.MathLibrary.transform_location(T, X.Vector(-4, 0, -4)); o = X.MathLibrary.transform_location(T, X.Vector(-4+LADOS[k][0], LADOS[k][1], -4+LADOS[k][2])); X.GameplayStatics.get_player_pawn(w, 0).set_actor_location(o, False, True); X.GameplayStatics.get_player_controller(w, 0).set_control_rotation(X.MathLibrary.find_look_at_rotation(o, m)); X.SystemLibrary.execute_console_command(w, 'fov 50')
        if S['para']-k*1.6 > 1.2 and not S['bateu']: S['bateu'] = True; X.SystemLibrary.execute_console_command(w, 'Shot')
        return
    if para:                                             # congelado: só espera a imagem assentar
        S['para'] += dt
        if para < 1.1 <= S['para']: X.SystemLibrary.execute_console_command(w, 'Shot')
        if S['para'] > 1.6: S['para'] = 0; S['i'] += 1; S['t'] = 0.
        return
    at = False
    if n.startswith('tiro') and not S.get('deu') == i and S['t'] > .8: S['deu'] = i; at = True; S['t0'] = None
    if n in ('pente sai', 'pente entra') and a.tRec is None and S.get('deu') is None or n == 'pente sai' and S.get('deu') != i and S['t'] > .8: S['deu'] = i; a.balas = 0; a.camara = False; a.sFixo = arma_v9.ABERTA; a.recarrega()
    if n == 'mao vai' and S.get('deu') != i and S['t'] > .8: S['deu'] = i; at = True      # o primeiro clique puxa o ferrolho
    v9(w, min(dt, .01) if n.startswith('tiro') and S.get('deu') == i else dt, at, n == 'mira' or n.startswith('tiro'))
    if n.startswith('tiro'): ok = a.tFer is not None and a.t-a.tFer >= q
    elif n in ('quadril', 'mira'): ok = S['t'] > (12. if i == 0 else 2.)
    elif n == 'volta': ok = a.tRec is None and S['t'] > .8
    else: ok = a.tRec is not None and a.t-a.tRec >= q
    if i == 0: S['q'].append(dt)
    if ok: S['para'] = .001; z = sorted(S['q'][-200:]); S['r'][n] = dict(fps=round(len(z)/sum(z), 1), punho=[round(x, 2) for x in (a.d.tw, a.d.fe, a.d.ru, a.e.tw, a.e.fe, a.e.ru)], s=round(a.s, 2))
# mão vazia: botão esquerdo é a mão da frente, direito a de trás; virando o olhar rápido (ou mirando o lado da cabeça) sai cruzado
def prepara(w, pc, a):                                   # o soco, a bala e quem apanha: existe com a mão vazia ou armada
    k = S.get('soco')
    if not k: k = S['soco'] = soco.Soco(w, pc, a); S['apanha'] = {}; S['bala'] = bala.Bala(w); a.bala = lambda: S['bala'].atira(*a.cano())
    for q in QUEM:
        g = S['gente'][q]
        if q in S['apanha'] and S['apanha'][q].b == g[1]: continue
        velho = S['apanha'].get(q); S['apanha'][q] = soco.Alvo(w, *g, q); velho and S['apanha'][q].herda(velho); S['apanha'][q].carne.anima = ANIMA % (q, 'rosto'); S['bala'].cuida(q, S['apanha'][q], S['pano'][q][0].skeletal_mesh_component)
    if S.get('chao0') is None: S['chao0'] = {q: S['gente'][q][1].get_relative_transform() for q in QUEM}
    if aperto(pc, 'N'): novos(w)
    return k
def novos(w):                                            # N: os dois de pé e limpos outra vez
    X.log('PANCADA: novos'); S['bala'].limpa()
    for q, z in list(S['apanha'].items()):
        a, b, f = S['gente'][q]; KW = X.DetachmentRule.KEEP_WORLD; S['pano'][q][0].detach_from_actor(KW, KW, KW); b.set_all_bodies_below_simulate_physics('pelvis', False, True); b.set_enable_gravity(False); K = X.AttachmentRule.KEEP_RELATIVE; b.get_attach_parent() is None and a.root_component != b and b.attach_to_component(a.root_component, 'None', K, K, K, False); b.set_relative_transform(S['chao0'][q], False, True)
        for c in list(z.J.values())+[z.pa]+getattr(z.ferido, 'livres', []): c.call_method('K2_DestroyComponent', args=(a,))
        b.set_collision_response_to_channel(X.CollisionChannel.ECC_PHYSICS_BODY, X.CollisionResponseType.ECR_IGNORE)
        for d in z.sg.manchas+z.sg.peito: d.destroy_component(None)
        for g in z.sg.voa: g[0].set_visibility(False, False)
        for m in z.carne.mi: [m.set_vector_parameter_value('Pele '+n, X.LinearColor(0, 0, 0, 0)) for n in soco.ZERA]
        b.set_play_rate(1.); veste(q, a, S['pano'][q][0], S.get('hora', 0.)+S['pano'][q][1])
        z.ferido.encolhe(3.)
        for m, p in z.ferido.mi: [m.set_vector_parameter_value(p+n, X.LinearColor(0, 0, 0, 0)) for n in bala.bala_mat.NOMES]
    S['apanha'] = {}
def luta(w, dt, esq=None, dir_=None, tipo=None):
    a = S.get('v9'); pc = X.GameplayStatics.get_player_controller(w, 0)
    k = S.get('soco')
    if a: k = prepara(w, pc, a)
    if not a or a.on or a.saque >= .02:                  # arma na mão: o tombo da câmera zera, o golpe armado se perde, e quem apanhou continua sangrando e voltando
        if k:
            if not S.get('larguei'): c = k.posto; r = pc.get_control_rotation(); k.larga(); pc.set_control_rotation(X.Rotator(roll=0, pitch=r.pitch-c[0], yaw=r.yaw-c[1])); S['larguei'] = True; k.ar.luz.set_intensity(0.)
            for z in S['apanha'].values(): z.passo(min(dt, .05))
            S['bala'].passo(min(dt, .05))
        return
    S['larguei'] = False
    S['bala'].passo(min(dt, .05))
    r = pc.get_control_rotation(); r = X.Rotator(roll=0, pitch=r.pitch-k.posto[0], yaw=r.yaw-k.posto[1]); vy = 0. if k.yaw is None else ((r.yaw-k.yaw+180) % 360-180)/max(dt, .004); k.vy += (vy-k.vy)*min(1, dt*18); k.yaw = r.yaw; k.vira_ = max(abs(k.vy), getattr(k, 'vira_', 0.)*math.exp(-dt*7)); gira = k.vira_ > 75      # virou o olhar no golpe: cruzado
    ce, cd = bool(esq), bool(dir_)
    if esq is None:                                      # apertou: arma o braço; soltou: bate com a força que juntou
        for l, n in ((-1, 'LeftMouseButton'), (1, 'RightMouseButton')):
            if aperto(pc, n) and not k.segura: k.segura[l] = k.real; k.ult = k.t      # os dois juntos: vale o primeiro
            if l in k.segura:
                k.ult = k.t
                if not segura(pc, n): f = k.carga(l); tp = 'cruzado' if gira else 'jab' if l < 0 else 'direto'; X.log('PANCADA: botao %s, carga %.2f' % ('esquerdo' if l < 0 else 'direito', f)); k.solta(l, tp)
    if ce or cd: k.ult = k.t; k.da(-1 if ce else 1, tipo or ('cruzado' if gira else 'jab' if ce else 'direto'), None, S.get('carga', .75))
    k.passo(dt, X.GameplayStatics.get_player_camera_manager(w, 0).get_camera_location(), r, list(S['apanha'].values()), livre(w) < 95 or k.t-getattr(k, 'ult', -9.) < 4)
    c = k.camera(); k.posto = c; pc.set_control_rotation(X.Rotator(roll=c[2], pitch=r.pitch+c[0], yaw=r.yaw+c[1])); f = 50.+30.*k.sobe; S['fov'] = S.get('fov', 50.)
    if abs(f-S['fov']) > .05: S['fov'] = f; pc.fov(f) if hasattr(pc, 'fov') else X.SystemLibrary.execute_console_command(w, 'fov %.2f' % f)
# prova do soco: (nome, mão, tipo, onde mira em relação à cabeça, instantes depois do clique)
GOLPES = [('jab', -1, 'jab', (0, 0, 0), (.05, .085, .13, .20, .32)), ('direto', 1, 'direto', (0, 0, 0), (.07, .12, .17, .25, .45)), ('cruzado', -1, 'cruzado', (0, 0, -2), (.08, .16, .21, .30, .50)), ('barriga', 1, 'direto', (0, 0, -48), (.13, .22)), ('jab de novo', -1, 'jab', (0, 0, 0), (.13, .30))]
if os.environ.get('PANCADA_SOCO') == 'mede': GOLPES = [('%s %d' % (t, i), m, t, (0, 0, 0), ()) for t, m in (('jab', -1), ('direto', 1), ('cruzado', -1)) for i in range(3)]+[('barriga', 1, 'direto', (0, 0, -48), ())]      # sem foto: a pausa da foto não pode mexer na física
CARGA = dict(toque=0., medio=.434, cheio=1.)
if os.environ.get('PANCADA_SOCO') == 'carga': GOLPES = [(n, 1, 'direto', (0, 0, 0), tuple(x+.06*(n == 'toque') for x in (.075, .125, .16))) for n in CARGA]
def prova_soco(w, dt):
    k = S.get('soco'); X.GameplayStatics.get_player_controller(w, 0); S['t'] += dt; i = S['i']; g = S['gente']['ELE_2']; cab = g[2].get_socket_location('head'); cb = g[1].get_socket_location('head')
    if S['foto'] == 0: S['cab'] = cab; S['foto'] = 1; S['clicou'] = False; S['j'] = 0; S['para'] = 0; S['tc'] = 0.; S['mx'] = [0., 0., 0.]
    if i >= len(GOLPES) and GOLPES[0][0] == 'toque':     # cem toques no mesmo lugar não podem abrir nada
        c = S['apanha']['ELE_3'].carne; P = c.mundo((0, 12.5, c.Z['nariz'][0][2])); [c.leva(P, X.Vector(0, -1, 0), 1.7, k.ev[0]['E']) for _ in range(100)]; S['r']['cem_toques'] = dict(somou=c.E, abriu=str(c.abriu))
    if i >= len(GOLPES): S['r']['golpes'] = k.ev; json.dump(S['r'], open(os.path.join(S['prova'], 'soco.json'), 'w')); X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    n, mao, tipo, d, inst = GOLPES[i]; S['carga'] = CARGA.get(n, .75)
    if S['para']:
        S['para'] += dt
        if S['para'] > 1.1 and not S['bateu']: S['bateu'] = True; X.SystemLibrary.execute_console_command(w, 'Shot')
        if S['para'] > 1.5: S['para'] = 0; S['j'] += 1
        return
    esp = 11. if i == 0 else 4.; cl = S['t'] > esp and not S['clicou']
    if not cl and not S['clicou']: c = S['cab']; olha(w, (c.x+2, c.y+66.), (c.x+d[0], c.z+4+d[2]), OLHO, c.y); (k and setattr(k, 'posto', (0., 0., 0.)))
    dt2 = min(dt, .012) if S['clicou'] else dt; luta(w, dt2, cl and mao < 0, cl and mao > 0, tipo); S['clicou'] = S['clicou'] or cl
    if S['clicou']:
        S['tc'] += 0. if cl else dt2; S['mx'][0] = max(S['mx'][0], (cab-S['cab']).length()); S['mx'][1] = max(S['mx'][1], (cab-cb).length()); S['r'].setdefault(n, []).append([round(S['tc'], 3)]+[round(x, 1) for x in (cab-S['cab']).to_tuple()]+[round((cab-cb).length(), 2)])
        while n in CARGA and S['j']+1 < len(inst) and S['tc'] >= inst[S['j']+1]: S['j'] += 1
        if n in CARGA and S['j'] < len(inst) and S['tc'] >= inst[S['j']]: S['j'] += 1; X.SystemLibrary.execute_console_command(w, 'Shot')      # sem pausa: ela mexe na física
        elif S['j'] < len(inst) and S['tc'] >= inst[S['j']]: S['para'] = .001; S['bateu'] = False; X.GameplayStatics.set_global_time_dilation(w, .0001)
        elif S['j'] >= len(inst) and S['tc'] > 3.4: S['r'][n+'_max'] = [round(x, 2) for x in S['mx']]; S.update(t=0., i=i+1, foto=0)
# prova da ferida: soma as pancadas nas partes certas, corre o tempo da carne e fotografa de perto, de frente e de lado
FERE = [('poucos', [('nariz', 32.)], 5.), ('meio', [('nariz', 30.), ('boca', 62.), ('supE', 80.), ('macaE', 40.)], 14.), ('quebrado', [('nariz', 45.), ('boca', 40.), ('supE', 45.), ('macaE', 60.)], 45.)]
def prova_ferida(w, dt):
    S['t'] += dt; luta(w, dt, False, False); a = S['apanha'].get('ELE_2') if 'apanha' in S else None; i = S['i']
    if not a or S['t'] < (10. if i == 0 and not S.get('fv') else 0): return
    if len(FERE)*2 <= i < len(FERE)*2+2:                 # quinze segundos pingando: camiseta e chão
        if S.get('fv') != i: S['fv'] = i; S['t'] = 0.; S['foto'] = 0; S['esp'] = 15. if i == len(FERE)*2 else 2.; X.SystemLibrary.execute_console_command(w, 'obj gc')
        olha(w, ((62., 105.), (62., 95.))[i % 2], ((62., 148.), (62., 0.))[i % 2], 160., (0., 22.)[i % 2]); X.SystemLibrary.execute_console_command(w, 'fov 42')
        if S['t'] > S['esp'] and not S['foto']: S['foto'] = 1; X.SystemLibrary.execute_console_command(w, 'Shot')
        if S['t'] > S['esp']+.6: S['i'] += 1
        return
    if i >= len(FERE)*2+2: X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    c = a.carne; n, L, seg = FERE[i//2]
    if S.get('fv') != i:
        S['fv'] = i; S['t'] = 0.; S['foto'] = 0
        if i % 2 == 0:
            h = c.f.get_socket_transform('head'); M = X.MathLibrary; mundo_ = lambda p: M.transform_location(h, M.inverse_transform_location(c.rep, X.Vector(*p))); D = M.transform_direction(h, M.inverse_transform_direction(c.rep, X.Vector(-.7, -.7, 0)))
            for z, e in L: c.leva(mundo_(soco.ZONA[z][0]), D, 4., e)
            for _ in range(int(seg*20)): c.passo(.05)
    olha(w, (62.+(0., 34.)[i % 2], (56., 44.)[i % 2]), (62., 166.5), 168.)
    X.SystemLibrary.execute_console_command(w, 'fov 34')
    if S['t'] > 2.2 and not S['foto']: S['foto'] = 1; X.SystemLibrary.execute_console_command(w, 'Shot')
    if S['t'] > 2.8: S['i'] += 1
# prova do lugar: cada golpe pelo caminho dele, no lugar mirado, e a cara fotografada. (quem, limpa antes, golpes (tipo, lado, mira em cm, energia), segundos depois, câmera)
LUGAR = [('ELE_2', 1, [('direto', 1, (3.5, 169.), 75.)], .6, 26), ('ELE_2', 0, [('cruzado', -1, (3., 168.), 90.)]*2, 9., 30), ('ELE_2', 1, [('jab', -1, (-2.4, 173.8), 30.)]*3+[('direto', 1, (-2.4, 173.8), 75.)], 9., -26),
         ('ELE_3', 1, [('direto', 1, (3.5, 163.), 75.)], .6, 26), ('ELE_3', 0, [('cruzado', -1, (3., 162.), 90.)]*2, 9., 30), ('ELE_3', 1, [('direto', 1, (0., 161.5), 75.), ('direto', 1, (.5, 157.), 75.), ('cruzado', 1, (-3., 162.), 90.)], 14., -14)]
def prova_lugar(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']
    if 'apanha' not in S or S['t'] < (10. if 'lg' not in S else 0): return
    if i >= len(LUGAR): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    q, novo, L, seg, cam = LUGAR[i]; a = S['apanha'][q]; c = a.carne; x0 = S['gente'][q][0].get_actor_location().x; cab = S['gente'][q][2].get_socket_location('head')
    if S.get('lg') != i:
        import random; random.seed(3+i); S['lg'] = i; S['t'] = 0.; S['foto'] = 0; h = c.f.get_socket_transform('head'); M = X.MathLibrary; W = lambda v: M.transform_direction(h, M.inverse_transform_direction(c.rep, X.Vector(*v)))
        if novo:
            n = soco.Carne(c.f, q); n.anima = c.anima; a.carne = c = n
        for tipo, l, (mx, mz), E in L:
            d = {'cruzado': (-.84 if l < 0 else .84, -.54, .03)}.get(tipo, (.10*l, -.99, .05)); F = W((0, -1, 0)); D = W(d); P = c.encosta(c.mundo((mx, 9.5, mz)), D, F, tipo == 'cruzado')
            X.log('LUGAR %s %s mirou %s pegou %s em %s' % (q, tipo, (mx, mz), [round(v, 1) for v in c.local(P)] if P else None, P and c.leva(P, D, math.sqrt(2*E*2.), E, tipo))); [c.passo(.02) for _ in range(20)]
        for _ in range(int(seg*20)): c.passo(.05)
    an = math.radians(cam); olha(w, (cab.x+46*math.sin(an), cab.y+46*math.cos(an)+4), (cab.x, cab.z+3), cab.z+4, cab.y+4); X.SystemLibrary.execute_console_command(w, 'fov 34')
    if S['t'] > 1.6 and not S['foto']: S['foto'] = 1; X.SystemLibrary.execute_console_command(w, 'Shot')
    if S['t'] > 2.1: S['i'] += 1
# prova da reação: um golpe e a pessoa inteira em seis instantes, de frente e de lado
NUCA = [(q, an) for q in ('ELE_3', 'ELE_2') for an in (180, 130, 230)]
def prova_nuca(w, dt):                                  # a cabeça por trás
    S['t'] += dt; i = S['i']
    if i >= len(NUCA): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    q, g = NUCA[i]; h = S['gente'][q][2].get_socket_location('head'); an = math.radians(g); olha(w, (h.x+50*math.sin(an), h.y+50*math.cos(an)), (h.x, h.z+7), h.z+22, h.y); X.SystemLibrary.execute_console_command(w, 'fov 40')
    if S['t'] > (6. if i == 0 else 1.6) and not S['foto']: S['foto'] = 1; X.SystemLibrary.execute_console_command(w, 'Shot')
    if S['t'] > (6.5 if i == 0 else 2.1): S.update(t=0., i=i+1, foto=0)
# prova do tiro: raio escolhido, a pessoa inteira e a ferida de perto. (quem, osso, desvio em cm, instantes, distância da câmera, giro da câmera)
TIRO = [('ELE_2', 'spine_04', (4, 2), (.06, .5, 2., 8.), 120, 12), ('ELE_2', None, (0, 0), (.5,), 42, 10), ('ELE_3', 'thigh_l', (0, -12), (.3, 2.), 150, 25), ('ELE_3', 'calf_r', (0, -10), (.35, .8, 4.), 190, 35), ('ELE_3', None, (0, 0), (.5,), 45, 20), (None,)*2+((0, 0), (), 0, 0), ('ELE_2', 'upperarm_r', (0, -8), (.4, 2.), 120, -20), ('ELE_2', None, (0, 0), (.5,), 42, -30), ('ELE_3', 'head', (1.5, 9), (.05, .35, .8, 3.), 190, 30), ('ELE_3', None, (0, 0), (.5,), 45, 10)]
def prova_tiro(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']; cv = lambda c: X.SystemLibrary.execute_console_command(w, c)
    if 'apanha' not in S or (S['t'] < 8. and 'lg' not in S): return
    if i >= len(TIRO): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    q, o, (dx, dz), inst, dist, giro = TIRO[i]; nova = S.get('lg') != i
    if nova: S['lg'] = i; S['t'] = 0.; S['foto'] = 0; S['bateu'] = False
    if q is None:                                        # tecla N: os dois de volta
        if nova: novos(w)
        if S['t'] > 1.5: S['i'] += 1
        return
    z = S['apanha'][q]; an = math.radians(giro)
    if o: S['mirei'] = o; g = S['gente'][q][0].get_actor_location(); olha(w, (g.x+dist*math.sin(an), g.y+dist*math.cos(an)), (g.x, 105. if dist > 130 else 128.), 150., g.y); cv('fov 60')
    else:
        x = z.ferido.pinga[-1]; c = z.f if x[0] in ('head', 'neck_01') else z.b; P = X.MathLibrary.transform_location(c.get_socket_transform(x[0]), x[1]); alto = z.ferido.caido is not None; olha(w, (P.x+dist*math.sin(an)*(.4 if alto else 1), P.y+dist*math.cos(an)*(.4 if alto else 1)), (P.x, P.z), P.z+(dist if alto else 4), P.y); cv('fov 34')
    if S['t'] > (.8 if o else 0) and not S['bateu']:
        S['bateu'] = True
        if o: p = (z.f if o == 'head' else z.b).get_socket_location(o)+X.Vector(dx, 0, dz); O = X.Vector(p.x+3, 150., 150.); S['bala'].atira(O, p-O)
    t = S['t']-(.8 if o else 0)
    if S['foto'] < len(inst) and t > inst[S['foto']]: S['foto'] += 1; cv('Shot'); X.log('TIRO %s %s %.2f: caido %s, cai %s, modo %s, pelve %s' % (q, o, t, z.ferido.caido, z.ferido.cai, z.rg, [round(v) for v in z.b.get_socket_location('pelvis').to_tuple()]))
    if S['foto'] >= len(inst) and t > inst[-1]+.5: S['i'] += 1
# prova do cano: a V9 na mão, pelo mesmo caminho do jogo. (quem, osso, altura, mirando?, distância); foto do olho dele e, no fim, parede, costas, calça e poça
CANO = [('ELE_2', 'spine_04', 0, 1, 150), ('ELE_2', 'thigh_l', -14, 1, 150), ('ELE_3', 'head', 8, 0, 90), (None, 'parede', 0, 1, 0), (None, 'parede', 0, 1, 0)]
VISTAS = [('costas', 'ELE_2'), ('calca', 'ELE_2'), ('parede', None), ('parede2', None), ('poca', 'ELE_3'), ('poca', 'ELE_2'), ('geral', None)]
def prova_cano(w, dt):
    S['t'] += dt; i = S['i']; a = S.get('v9'); cv = lambda c: X.SystemLibrary.execute_console_command(w, c); nova = S.get('lg') != i
    if i < len(CANO):
        q, o, dz, mira, dist = CANO[i]
        if not a or 'bala' not in S: v9(w, dt, False, False); luta(w, dt, False, False); return
        if not a.on: a.liga(True)
        if nova: S['lg'] = i; S['t'] = 0.; S['foto'] = 0; S['ti'] = False; S['alvo'] = None
        if not S['ti']:
            A = (S['apanha'][q].f if o == 'head' else S['apanha'][q].b).get_socket_location(o)+X.Vector(0, 6, dz) if q else X.Vector(-12.+24*(i % 2), -205., 150.); S['alvo'] = A; olha(w, (A.x+(10 if q else 0), A.y+dist if q else 60.), (A.x, A.z), OLHO, A.y)
        at = S['t'] > (3. if i == 0 else 1.4) and not S['ti']; v9(w, dt, at, bool(mira)); luta(w, dt, False, False)
        if at:
            S['ti'] = True; S['t0'] = S['t']; O, D = a.cano(); v = S['alvo']-O; X.log('CANO %s %s: errou %.1f cm' % (q, o, (v-D*v.dot(D)).length()))
            if not a.camara and a.tRec is not None: S['ti'] = False; S['t'] = 0.
        for k, z in enumerate((.03, .5)):
            if S['ti'] and S['foto'] == k and S['t']-S['t0'] > z: S['foto'] += 1; cv('Shot')
        if S['ti'] and S['t']-S['t0'] > 1.: S['i'] += 1
        return
    j = i-len(CANO)
    if j >= len(VISTAS): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    if a.on: a.liga(False)
    v9(w, dt, False, False); luta(w, dt, False, False); n, q = VISTAS[j]; f = 34
    if nova: S['lg'] = i; S['t'] = 0.; S['foto'] = 0
    z = S['apanha'].get(q); P = X.Vector(0, 0, 60)
    if z: x = z.ferido.pinga[-1 if n != 'costas' else 0]; P = X.MathLibrary.transform_location((z.f if x[0] == 'head' else z.b).get_socket_transform(x[0]), x[1])
    if n == 'costas': olha(w, (P.x+22, P.y-85.), (P.x, P.z), P.z+8, P.y-20)
    elif n == 'calca': olha(w, (P.x+15, P.y+46.), (P.x, P.z), P.z+8, P.y)
    elif n == 'parede': p = S['bala'].furos[-1].get_world_location(); olha(w, (p.x+30, p.y+95.), (p.x+10, p.z), p.z+3, p.y)
    elif n == 'parede2': p = S['bala'].furos[-1].get_world_location() if S['bala'].furos else X.Vector(0, -205, 150); olha(w, (p.x+9, p.y+24.), (p.x, p.z), p.z+3, p.y)
    elif n == 'poca': olha(w, (P.x+45., P.y+75.), (P.x, 8.), 120., P.y); f = 55
    else: olha(w, (0., 330.), (0., 75.), 150.); f = 62
    cv('fov %d' % f)
    if S['t'] > (8. if n == 'poca' else 1.2) and not S['foto']: S['foto'] = 1; cv('Shot')
    if S['foto'] and S['t'] > (8.5 if n == 'poca' else 1.7): S['i'] += 1
# prova da queda: dobra de cada junta medida contra o limite de gente, fotos de lado e a cara na hora. (quem, tiros (osso, de onde vem), instantes, câmera)
QUEDA = [('ELE_2', [('spine_04', 0)], (.12, .45, 1.6, 2.6), 'cara'), ('ELE_2', [('thigh_l', 0), ('calf_r', 0)], (.4, .8, 1.3, 4.), 'corpo'), ('ELE_3', [('head', 0)], (.3, .7, 1.2, 4.), 'corpo'), ('ELE_3', [], (.3,), 'cara'), None, ('ELE_3', [('spine_04', 0), ('spine_02', 60), ('spine_04', 180)], (.45, .8, 1.3, 4.), 'corpo'), ('ELE_3', [], (.3,), 'cara'), ('ELE_2', [('calf_l', 180), ('thigh_r', 90)], (.4, .8, 1.3, 4.), 'corpo')]
def prova_queda(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']; cv = lambda c: X.SystemLibrary.execute_console_command(w, c)
    if 'apanha' not in S or (S['t'] < 7. and 'lg' not in S): return
    if i >= len(QUEDA): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    nova = S.get('lg') != i
    if nova: S['lg'] = i; S['t'] = 0.; S['foto'] = 0; S['bateu'] = False
    if QUEDA[i] is None:
        if nova: novos(w)
        if S['t'] > 1.: S['i'] += 1
        return
    q, tiros, inst, cam = QUEDA[i]; z = S['apanha'][q]; P = z.b.get_socket_location('pelvis'); h = z.f.get_socket_location('head')
    if cam == 'cara':
        d = X.MathLibrary.transform_direction(z.f.get_socket_transform('head'), X.MathLibrary.inverse_transform_direction(z.carne.rep, X.Vector(.35, 1, 0))); o = h+X.Vector(0, 0, 5)+d*46.; o.z = max(o.z, 14.); X.GameplayStatics.get_player_pawn(w, 0).set_actor_location(o, False, True); X.GameplayStatics.get_player_controller(w, 0).set_control_rotation(X.MathLibrary.find_look_at_rotation(o, h+X.Vector(0, 0, 4)+d*4.)); cv('fov 34')
    else: x = S['gente'][q][0].get_actor_location().x; olha(w, (P.x+(80 if x > 0 else -80), min(P.y+175., 190.)), (P.x, max(18., P.z*.8)), 125., P.y+8.); cv('fov 66')
    if S['t'] > .5 and not S['bateu']:
        S['bateu'] = True
        for o, g in tiros: p = (z.f if o == 'head' else z.b).get_socket_location(o)+X.Vector(1.5, 0, 9 if o == 'head' else -8 if o[:5] in ('thigh', 'calf_') else 0); D = X.Vector(-math.sin(math.radians(g)), -math.cos(math.radians(g)), -.04); S['bala'].atira(p-D*120., D)
    t = S['t']-.5
    if S['foto'] < len(inst) and t > inst[S['foto']]: S['foto'] += 1; cv('Shot')
    if S['foto'] >= len(inst) and t > inst[-1]+(2.2 if cam == 'corpo' else .4):
        f = z.ferido
        if cam == 'corpo': X.log('QUEDA %s: caido %s, vel max %.0f cm/s, passou do limite: %s' % (q, f.caido and round(f.caido, 1), getattr(f, 'vel', 0), sorted(((o, v) for o, v in getattr(f, 'pior', {}).items()), key=lambda y: -y[1][0])[:9]))
        S['i'] += 1
# prova da fundura: o mesmo furo de frente, a 45 e a 70 graus, a 25 cm. (quem, osso, desvio, idade do furo na primeira foto)
FUNDO = [('ELE_3', 'head', (2.6, 10.), 1.2), ('ELE_2', 'lowerarm_l', (0., 0.), 1.2), ('ELE_2', 'spine_04', (2., -6., -1), 5.), ('ELE_2', 'spine_04', (2., -6., -1), 18.)]
def prova_fundo(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']; cv = lambda c: X.SystemLibrary.execute_console_command(w, c)
    if 'apanha' not in S or (S['t'] < 7. and 'lg' not in S): return
    if i >= len(FUNDO): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    q, o, (dx, dz, *tras), idade = FUNDO[i]; z = S['apanha'][q]; f = z.ferido; repete = i and FUNDO[i-1][:2] == (q, o); t = S['t']
    if S.get('lg') != i:
        S['lg'] = i; S['foto'] = 0
        if not repete: t = S['t'] = 0.; p = (z.f if o == 'head' else z.b).get_socket_location(o)+X.Vector(dx, 0, dz); O = X.Vector(p.x, p.y+(-100. if tras else 120.), p.z); S['bala'].atira(O, p-O); S['marca'] = (f.n-1) % 6
    f.cai = None; f.morto = False                        # só na prova: fica de pé para a foto
    W, r = f.osso(f.onde[S['marca']]); m = f.marcas[S['marca']]; V_ = lambda v: X.Vector(*v[:3]); P = X.MathLibrary.transform_location(W, X.MathLibrary.inverse_transform_location(r, V_(m[0]))); D = X.MathLibrary.transform_direction(W, X.MathLibrary.inverse_transform_direction(r, V_(m[1]))).normal()*-1.
    k = min(int(max(0., t-idade)/.6), 2); g = math.radians((0, 45, 70)[k]); L = D.cross(X.Vector(0, 0, 1)).normal(); O = P+(D*math.cos(g)+L*math.sin(g))*25.; X.GameplayStatics.get_player_pawn(w, 0).set_actor_location(O, False, True); X.GameplayStatics.get_player_controller(w, 0).set_control_rotation(X.MathLibrary.find_look_at_rotation(O, P)); cv('fov 32')
    if S['foto'] == k and t > idade+.6*k+.45: S['foto'] += 1; cv('Shot')
    if S['foto'] > 2 and t > idade+2.: S['i'] += 1
# prova do custo: seis furos em cada um, os dois na tela; mede com e sem os furos, três vezes, na mesma câmera
def prova_custo(w, dt):
    S['t'] += dt; luta(w, dt, False, False); c = S.setdefault('custo', dict(p=-1, m={0: [], 1: []}))
    if 'apanha' not in S or S['t'] < 8.: return
    if c['p'] < 0:
        c['p'] = 0; S['t'] = 8.
        for q, z in S['apanha'].items():
            for o, dx, dz in (('head', 2, 9), ('spine_04', 5, 0), ('spine_04', -6, -5), ('spine_02', 0, 0), ('thigh_l', 0, -12), ('thigh_r', 0, -12)): p = (z.f if o == 'head' else z.b).get_socket_location(o)+X.Vector(dx, 0, dz); O = X.Vector(p.x, p.y+110., p.z); S['bala'].atira(O, p-O)
    for z in S['apanha'].values(): z.ferido.cai = None; z.ferido.morto = False
    olha(w, (0., 95.), (0., 125.), 150., 5.); X.SystemLibrary.execute_console_command(w, 'fov 90'); n = int((S['t']-10.)/3.) if S['t'] > 10. else -1; u = (S['t']-10.) % 3.
    if n >= 6:
        md = lambda k: 1000.*sum(c['m'][k])/len(c['m'][k]); X.log('CUSTO: com furos %.2f ms, sem %.2f ms, diferenca %.2f ms' % (md(1), md(0), md(1)-md(0))); X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    if n >= 0 and c.get('n') != n:
        c['n'] = n
        for z in S['apanha'].values():
            f = z.ferido; f.guarda = getattr(f, 'guarda', None) or list(f.marcas); f.marcas = list(f.guarda) if n % 2 == 0 else [None]*len(f.marcas); [f.escreve(i) for i in range(len(f.marcas))]
        if n == 0: X.SystemLibrary.execute_console_command(w, 'Shot')
    if n >= 0 and u > .8: c['m'][int(n % 2 == 0)].append(dt)
# prova da mão: cada tiro num lugar, mede a palma até o furo. (quem, osso, lado, altura, de onde vem em graus)
MAO = [('ELE_2', 'spine_04', 9, 4, 0), ('ELE_3', 'spine_02', -9, 0, 0), None, ('ELE_2', 'thigh_l', 1, -14, 0), ('ELE_3', 'upperarm_r', 0, -8, 0), None, ('ELE_2', 'spine_02', -4, -6, 0), ('ELE_3', 'calf_r', 0, -12, 0), None, ('ELE_2', 'spine_04', -7, -4, 180), ('ELE_3', 'spine_04', 0, 8, 0)]
def prova_mao(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']; cv = lambda c: X.SystemLibrary.execute_console_command(w, c)
    if 'apanha' not in S or (S['t'] < 7. and 'lg' not in S): return
    if i >= len(MAO): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    nova = S.get('lg') != i
    if nova: S['lg'] = i; S['t'] = 0.; S['foto'] = 0
    if MAO[i] is None:
        if nova: novos(w)
        if S['t'] > 1.: S['i'] += 1
        return
    q, o, dx, dz, g = MAO[i]; z = S['apanha'][q]; x = S['gente'][q][0].get_actor_location().x
    if nova: p = z.b.get_socket_location(o)+X.Vector(dx, 0, dz); D = X.Vector(-math.sin(math.radians(g)), -math.cos(math.radians(g)), 0); S['bala'].atira(p-D*110., D)
    olha(w, (x+30, 135.), (x, 112. if o[:4] not in ('thig', 'calf') else 88.), 135., 5.); cv('fov 60')
    for n, a in enumerate((.10, .30, 2.2)):
        if S['foto'] == n and S['t'] > a: S['foto'] += 1; cv('Shot')
    if S['foto'] > 2 and S['t'] > 2.7: X.log('MAO %s %s: %s' % (q, o, {l: (v['i'], v['por'], round(v.get('na_pele', -1), 1), round(v.get('erro', -1), 1)) for l, v in z.ferido.maos.vai.items()})); S['i'] += 1
# prova do miolo: vários tiros no mesmo lugar, pela frente e pelas costas, e a câmera a dois palmos
# prova curta da Direção: cinco rodadas, um tiro em cada pessoa, uma foto de corpo inteiro. (osso, lado, altura) no ELE 2 e no ELE 3
CINCO = [(('spine_04', 8, 3), ('spine_02', -5, 0)), (('upperarm_l', 0, -9), ('spine_04', -8, 3)), (('spine_02', 7, -3), ('upperarm_r', 0, -9)), (('pelvis', 10, 2), ('lowerarm_l', 0, -8)), (('thigh_r', 0, -12), ('pelvis', -9, 2))]
def prova_cinco(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']; cv = lambda c: X.SystemLibrary.execute_console_command(w, c)
    if 'apanha' not in S or (S['t'] < 7. and 'lg' not in S): return
    if S.get('lg') != i:
        S['lg'] = i; S['t'] = 0.; S['foto'] = 0; S['pior'] = {}; i and novos(w)
        if i >= len(CINCO): X.log('CINCO FIM'); X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False)
        return
    olha(w, (0., 255.), (0., 84.), 112., -20.); cv('fov 62')
    if S['foto'] == 0 and S['t'] > .9:
        S['foto'] = 1
        for q, (o, dx, dz) in zip(('ELE_2', 'ELE_3'), CINCO[i]): z = S['apanha'][q]; p = z.b.get_socket_location(o)+X.Vector(dx, 0, dz); S['bala'].atira(p+X.Vector(0, 100, 0), X.Vector(0, -1, 0))
    for q in ('ELE_2', 'ELE_3'):
        for l, v in S['apanha'][q].ferido.maos.vai.items():
            if S['t'] > 1.6: S['pior'][q+l] = max(S['pior'].get(q+l, -99), v.get('dentro', -99))
    if S['foto'] == 1 and S['t'] > 3.3: S['foto'] = 2; cv('Shot')
    if S['t'] > 3.5:
        for q in ('ELE_2', 'ELE_3'): f = S['apanha'][q].ferido; X.log('CINCO %s %s de_pe=%s mao=%s dentro=%s incl=%.1f' % (q, f.onde.get(0), f.caido is None, {l: (round(v.get('erro', -1), 1), 'cot %.1f' % v.get('cot', -1)) for l, v in f.maos.vai.items()}, {k: round(x, 1) for k, x in S['pior'].items() if k[:5] == q}, f.maos.incl)); [X.log('CINCO DBG %s %s' % (l, v['dbg'])) for l, v in f.maos.vai.items() if 'dbg' in v]
        S['i'] += 1
MIOLO = [('ELE_2', 'spine_04', -8, -2, 1, 0), ('ELE_3', 'spine_02', 3, 0, 1, 0), None, ('ELE_2', 'spine_04', 7, 2, 1, 1), ('ELE_3', 'spine_02', -5, 2, 4, 1), None, ('ELE_2', 'spine_04', -8, -2, 4, 0), ('ELE_3', 'lowerarm_l', 0, -5, 2, 0), None, ('ELE_2', 'thigh_l', 0, -14, 3, 0), ('ELE_3', 'spine_02', 3, 0, 4, 0)]
def prova_miolo(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']; cv = lambda c: X.SystemLibrary.execute_console_command(w, c)
    if 'apanha' not in S or (S['t'] < 7. and 'lg' not in S): return
    if i >= len(MIOLO): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    nova = S.get('lg') != i
    if nova: S['lg'] = i; S['t'] = 0.; S['foto'] = 0
    if MIOLO[i] is None:
        if nova: novos(w)
        if S['t'] > .8: S['i'] += 1
        return
    q, o, dx, dz, n, tras = MIOLO[i]; z = S['apanha'][q]; f = z.ferido
    if nova:
        p = z.b.get_socket_location(o)+X.Vector(dx, 0, dz)
        for k in range(n): c = X.Vector(p.x+(0, 1.3, -.6, .5)[k], p.y+110., p.z+(0, .5, 1.2, -1.1)[k]); S['bala'].atira(c, X.Vector(0, -1, 0))
        f.maos.vai = {}; f.maos.larga()
    f.cai = None; f.morto = False; f.maos.vai = {}
    W, r = f.osso(f.onde[0]); m = f.marcas[0]; V_ = lambda v: X.Vector(*v[:3]); lv = lambda v: X.MathLibrary.transform_location(W, X.MathLibrary.inverse_transform_location(r, v)); a, b = lv(V_(m[0])), lv(V_(m[0])+V_(m[1])); P = b if tras else a; D = (b-a).normal()*(1. if tras else -1.); L = D.cross(X.Vector(0, 0, 1)).normal(); k = 0 if S['t'] < 1.1 else 1; g = math.radians((8, 42)[k])
    O = P+(D*math.cos(g)+L*math.sin(g))*24.; X.GameplayStatics.get_player_pawn(w, 0).set_actor_location(O, False, True); X.GameplayStatics.get_player_controller(w, 0).set_control_rotation(X.MathLibrary.find_look_at_rotation(O, P)); cv('fov 32')
    if S['foto'] == k and S['t'] > (.9, 1.7)[k]: S['foto'] += 1; cv('Shot')
    if S['foto'] > 1 and S['t'] > 2.: S['i'] += 1
# vinte tiros sorteados, um em cada pessoa por rodada: palma até o furo e quanto o osso andou
def prova_vinte(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']; cv = lambda c: X.SystemLibrary.execute_console_command(w, c)
    if 'apanha' not in S or (S['t'] < 7. and 'lg' not in S): return
    import random as rd
    if S.get('lg') != i:
        if i == 0: rd.seed(int(os.environ.get('SORTE', 7)))
        S['lg'] = i; S['t'] = 0.; S['foto'] = 0; i and novos(w)
        if i >= 10: X.log('VINTE FIM'); X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False)
        return
    olha(w, (0., 200.), (0., 105.), 128., -20.); cv('fov 72')
    if S['foto'] == 0 and S['t'] > .9:
        S['foto'] = 1; S['v'] = []
        for q in ('ELE_2', 'ELE_3'):
            z = S['apanha'][q]; o = rd.choice(['spine_04', 'spine_04', 'spine_02', 'spine_02', 'pelvis', 'thigh_l', 'thigh_r', 'upperarm_l', 'upperarm_r', 'lowerarm_l', 'calf_r']); n = z.ferido.n; g = math.radians(rd.choice((0, 0, 20, -25, 180))); D = X.Vector(-math.sin(g), -math.cos(g), 0); b = o[:4] in ('spin', 'pelv'); p = z.b.get_socket_location(o)+X.Vector(rd.uniform(-9, 9) if b else 0, 0, rd.uniform(-5, 5) if b else -9); S['bala'].atira(p-D*100., D); S['v'].append((q, o, round(math.degrees(g)), z.ferido.n > n))
    if S['foto'] == 1 and S['t'] > 3.3: S['foto'] = 2; cv('Shot')
    if S['t'] > 3.5:
        for q, o, g, foi in S['v']:
            f = S['apanha'][q].ferido; M_ = f.maos; r = [(l, round(v.get('erro', -1), 1), v['por'], round(v.get('dentro', -99), 1)) for l, v in M_.vai.items()]; X.log('VINTE %s %s %d acertou=%s caiu=%s andou=%.1f %s' % (q, f.onde.get(0, o), g, foi, f.caido is not None, getattr(f, 'andou', -1), r))
        if os.environ.get('MAODBG'):
            z = S['apanha']['ELE_2']; f = z.ferido
            for l in f.maos.vai:
                c, d, n = f.maos.palma(l); v = f.maos.vai[l]; P, N = f.maos.ferida(v['i']); X.log('DBG %s alvo-palma=%s cot=%s ombro=%s comp=%s guia=%s rg=%s' % (l, [round(a-b, 1) for a, b in zip(P, c)], [round(x) for x in S['bala'].angulos(f)['lowerarm'+l][0]], [round(z.J[o+l].get_current_swing1()) if 0 else 0 for o in ('upperarm',)], [round(x, 1) for x in f.maos.ombro(l)[0]]+[round(f.maos.ombro(l)[1], 1)], z.guia, z.rg)); X.log('DBG lim '+str([(o, [round(x) for x in (z.J[o+l].get_current_swing1(), z.J[o+l].get_current_swing2(), z.J[o+l].get_current_twist())]) for o in ('clavicle', 'upperarm', 'lowerarm', 'hand')]))
        S['i'] += 1
IMPACTO = [('ELE_2', 'spine_04', 5, 0, 0), ('ELE_3', 'spine_02', 4, 0, 0), None, ('ELE_2', 'thigh_r', 0, -10, 0), ('ELE_3', 'upperarm_l', 0, -6, 0)]
def prova_impacto(w, dt):
    S['t'] += dt; luta(w, dt*(.12 if S.get('lento') else 1.), False, False); i = S['i']; cv = lambda c: X.SystemLibrary.execute_console_command(w, c)
    if 'apanha' not in S or (S['t'] < 7. and 'lg' not in S): return
    if i >= len(IMPACTO): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    nova = S.get('lg') != i
    if nova: S['lg'] = i; S['t'] = 0.; S['foto'] = -1
    if IMPACTO[i] is None:
        if nova: novos(w)
        if S['t'] > 1.: S['i'] += 1
        return
    q, o, dx, dz, g = IMPACTO[i]; z = S['apanha'][q]; x = S['gente'][q][0].get_actor_location().x; olha(w, (x+(150 if x > 0 else 175), 95.), (x+12, 118.), 135., -45.); cv('fov 72')
    if S['foto'] < 0:
        if S['t'] < .5: return
        S['foto'] = 0; S['t'] = 0.; p = z.b.get_socket_location(o)+X.Vector(dx, 0, dz); D = X.Vector(-.25, -1, 0).normal(); S['bala'].atira(p-D*110., D); X.GameplayStatics.set_global_time_dilation(w, .12); S['lento'] = 1; return
    for n, a in enumerate((.03, .09, .18, .40, 1.0, 4.)):
        if S['foto'] == n and S['t'] > (a/.12 if n < 4 else .40/.12+a-.40): S['foto'] += 1; cv('Shot'); n == 3 and (X.GameplayStatics.set_global_time_dilation(w, 1.), S.pop('lento', 0))
    if S['foto'] > 5 and S['t'] > 7.3: S['i'] += 1
REAGE = [('ELE_2', (0., 166.), 'direto', 1, 0), ('ELE_3', (3.5, 162.), 'cruzado', -1, 35), ('ELE_2', None, 'direto', 1, 40)]; QUANDO = (.12, .30, .60, 1.6, 4.4, 8.0)
def prova_reage(w, dt):
    S['t'] += dt; luta(w, dt, False, False); i = S['i']
    if 'apanha' not in S or (S['t'] < 10. and 'lg' not in S): return
    if i >= len(REAGE): X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    q, mira, tipo, l, cam = REAGE[i]; a = S['apanha'][q]; c = a.carne; o = S['gente'][q][0].get_actor_location(); an = math.radians(cam); olha(w, (o.x+125*math.sin(an), o.y+8+125*math.cos(an)), (o.x, 140.), 150., o.y+8); X.SystemLibrary.execute_console_command(w, 'fov 58')
    if S.get('lg') != i: S['lg'] = i; S['t'] = 0.; S['foto'] = 0; S['bateu'] = False; return
    if S['t'] > 1. and not S['bateu']:
        S['bateu'] = True; h = c.f.get_socket_transform('head'); M = X.MathLibrary; W = lambda v: M.transform_direction(h, M.inverse_transform_direction(c.rep, X.Vector(*v))); d = {'cruzado': (-.84 if l < 0 else .84, -.54, .03)}.get(tipo, (.10*l, -.99, .05)); D = W(d)
        if mira: P = c.encosta(c.mundo((mira[0], 9.5, mira[1])), D, W((0, -1, 0)), tipo == 'cruzado'); a.leva(P, D, 'head', 13., 60., tipo)
        else: P = a.b.get_socket_location('spine_03')+X.Vector(0, 12, 0); a.leva(P, X.Vector(0, -1, 0), 'spine_03', 16., 60., tipo)
    if S['bateu'] and S['foto'] < len(QUANDO) and S['t'] > 1.+QUANDO[S['foto']]: S['foto'] += 1; X.SystemLibrary.execute_console_command(w, 'Shot'); X.log('REAGE %s %.2f s: %s, maos %s %s, cabeca %s' % (q, S['t']-1., a.rg, *[[round(v) for v in (a.b.get_socket_location(n)-o).to_tuple()] for n in ('hand_l', 'hand_r', 'head')]))
    if S['t'] > 10.: S['i'] += 1
# prova do músculo: só acorda a física, sem soco, e mede quanto cada osso sai do lugar
VARIA = ['solto', 'local', 'local fraco', 'mundo']
def prova_musculo(w, dt):
    g = S['gente']['ELE_2']; b = g[1]; i = S['i']; S['t'] += dt
    if 'al' not in S:
        if S['t'] < 6: return
        S['al'] = soco.Alvo(w, *g); S['t'] = 0.; S['r']['massa'] = {o: round(b.get_mass_scale(o), 2) for o in S['al'].ossos}; S['r']['pose'] = str(b.get_play_rate())
    al = S['al']
    if i >= len(VARIA): json.dump(S['r'], open(os.path.join(S['prova'], 'soco.json'), 'w')); X.unregister_slate_post_tick_callback(G_); X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False); return
    n = VARIA[i]; O = ('spine_01', 'spine_03', 'spine_05', 'clavicle_l', 'upperarm_l', 'lowerarm_l', 'hand_l', 'neck_01', 'head')
    if S['foto'] == 0:
        S['foto'] = 1; S['t'] = 0.; S['p0'] = {o: b.get_socket_location(o) for o in O}; b.set_enable_gravity(False)
        if n == 'solto': al.musculo(0., 1.)
        elif n in ('local', 'local fraco', 'sem massa'): al.musculo(1. if n != 'local fraco' else .2, 1.)
        elif n == 'mundo': al.musculo(1., 1., False)
        if n == 'sem massa': [b.set_mass_override_in_kg(o, 0, False) for o in al.ossos]
        if n != 'nada': b.set_all_bodies_below_simulate_physics('spine_01', True, True); b.set_all_bodies_below_physics_blend_weight('spine_01', 1., False, True)
        S['ms'] = [0., .02, .05, .1, .3, .8, 1.6]
    if S['ms'] and S['t'] >= S['ms'][0]: S['r'].setdefault(n, []).append([round(S['t'], 3)]+['%s %s' % (o, [round(x, 1) for x in (b.get_socket_location(o)-S['p0'][o]).to_tuple()]) for o in O]); S['ms'].pop(0)
    if S['t'] > 2.: b.set_all_bodies_below_simulate_physics('spine_01', False, True)
    if S['t'] > 2.6: S.update(i=i+1, foto=0, t=0.)
# prova maluca: mouse solto e rápido, golpe no vento, na barriga, na nuca, os dois botões, troca de alvo e G no meio do golpe, parede, e engasgo de propósito
def doido(w, dt):
    import random as rd
    if S.get('dfim'): return
    if S['hora'] < 9: return
    d = S.get('d') or S.setdefault('d', dict(t=0., acao=0., olha=0., modo='cabeca', q='ELE_2', giro=(0., 0.), vai=(0., 0.), solta={}, fila=[], foto=0, roll=0., rollv9=0., fora=0, z=0., nan=0, n=0, g=0, fps=0, R=rd.Random(7)))
    S['robo'] = r = S.get('robo') or dict(just=set(), baixo=set()); r['just'] = set(); R = d['R']; d['t'] += dt; t = d['t']; pc = X.GameplayStatics.get_player_controller(w, 0); p = X.GameplayStatics.get_player_pawn(w, 0); l = p.get_actor_location(); a = S.get('v9'); c = pc.get_control_rotation(); k = S.get('soco')
    def baixa(n, h): r['just'].add(n); r['baixo'].add(n); d['solta'][n] = t+h
    for n, q in list(d['solta'].items()):
        if t >= q: r['baixo'].discard(n); del d['solta'][n]
    rolo = abs((c.roll+180) % 360-180); d['nan'] += not all(math.isfinite(v) and abs(v) < 1e6 for v in (c.pitch, c.yaw, c.roll)); d['roll'] = max(d['roll'], rolo); d['rollv9'] = max(d['rollv9'], rolo if a and a.on and a.saque > .3 else 0.); d['z'] = max(d['z'], abs(l.z-OLHO)); d['fora'] += l.x < SALA[0]-15 or l.x > SALA[1]+15 or l.y < SALA[2]-15 or l.y > SALA[3]+15
    if t > d['fps']: d['fps'] = t+7; X.SystemLibrary.execute_console_command(w, 't.MaxFPS %d' % R.choice((0, 0, 0, 30, 18, 8)))
    if t > d['olha']: d['olha'] = t+R.uniform(.4, 2.2); d['modo'] = R.choice(('cabeca', 'cabeca', 'barriga', 'gira', 'gira', 'vento')); d['q'] = R.choice(QUEM); d['giro'] = (R.uniform(-900, 900), R.uniform(-160, 160)); o = S['gente'][d['q']][0].get_actor_location(); g = R.uniform(0, 6.28); d['vai'] = (o.x+55*math.cos(g), o.y+55*math.sin(g)) if R.random() < .75 else (R.uniform(-600, 600), R.uniform(-600, 700))
    v = X.Vector(d['vai'][0]-l.x, d['vai'][1]-l.y, 0.); v.length() > 5 and p.add_movement_input(v.normal(), 1., False)
    if d['modo'] in ('gira', 'vento'): h = min(dt, .05); pc.set_control_rotation(X.Rotator(roll=c.roll, pitch=max(-70, min(70, (c.pitch+180) % 360-180+d['giro'][1]*h)), yaw=c.yaw+d['giro'][0]*h*(1 if d['modo'] == 'gira' else .1)))
    else: o = S['gente'][d['q']][2].get_socket_location('head')-X.Vector(0, 0, 0 if d['modo'] == 'cabeca' else 50); z = X.MathLibrary.find_look_at_rotation(l, o); m = min(1, dt*14); pc.set_control_rotation(X.Rotator(roll=c.roll, pitch=(c.pitch+180) % 360-180+(z.pitch-(c.pitch+180) % 360+180)*m, yaw=c.yaw+((z.yaw-c.yaw+180) % 360-180)*m))
    for z in [z for z in d['fila'] if z[0] <= t]: d['fila'].remove(z); baixa(z[1], z[2])
    if t > d['acao']:
        d['n'] += 1; e = R.random(); b = R.choice(('LeftMouseButton', 'RightMouseButton')); d['acao'] = t+R.uniform(.15, 1.1)
        if e < .35: baixa(b, .05)
        elif e < .62: baixa(b, R.uniform(.2, 2.2)); d['acao'] += .4
        elif e < .72: baixa('LeftMouseButton', .4); baixa('RightMouseButton', .5)
        elif e < .82: d['fila'] += [(t+i*.1, b, .04) for i in range(20)]; d['acao'] = t+2.4
        elif e < .95 or (a and a.on): baixa(b, .3); d['fila'].append((t+R.uniform(.02, .5), 'G', .05)); d['g'] += 1; d['acao'] += .8
        else: baixa('R', .05); baixa('E', .05)
    if t > 12+d['foto']*24: d['foto'] += 1; X.SystemLibrary.execute_console_command(w, 'Shot')
    if t > float(os.environ['PANCADA_DOIDO']):
        L = k.lanc if k else []; J = max([sum(1 for y in L if x <= y < x+2) for x in L] or [0]); al = S['apanha']; X.SystemLibrary.execute_console_command(w, 't.MaxFPS 0'); S['dfim'] = True; S['robo'] = None
        json.dump(dict(segundos=round(t), erros=S.get('erros', 0), acoes=d['n'], arma_no_meio=d['g'], golpes=len(L), max_em_2s=J, acertos=len(k.ev), onde=sorted({str(x['onde']) for x in k.ev}), tombo=round(d['roll'], 2), tombo_com_arma=round(d['rollv9'], 2), altura=round(d['z'], 1), fora=d['fora'], nan=d['nan']), open(os.path.join(S['prova'], 'passeio.json'), 'w'))
def passo(dt):
    try:
        w = S.get('w') or mundo()
        if not w: return
        S['w'] = w; S['hora'] = S.get('hora', 0.)+dt
        if S['ok']: cuida()
        if not S['ok']: liga(w); return
        if os.environ.get('PANCADA_ANDA'):
            fim = passeio(w, dt); a = S.get('v9'); h = S['hora']
            if os.environ.get('PANCADA_BRIGA'):
                import time; t_ = time.perf_counter()    # três minutos de mão vazia: um golpe a cada 0,7 s, trocando mão e tipo
                n = int(h/.7); bate = h > 9 and n != S.get('nb', 0); S['nb'] = n
                if not a: v9(w, dt, False, False)
                elif not fim: luta(w, dt, bate and n % 2 == 0, bate and n % 2 == 1, ('jab', 'direto', 'cruzado', 'direto', 'jab', 'cruzado')[n % 6])
                if a and S.get('soco'):                    # conta de quadros: em reação ou parado, e quanto o meu código pesa
                    import time; ra = 'reage' if any(z.rg for z in S['apanha'].values()) else 'fisica' if any(z.peso > 0 for z in S['apanha'].values()) else 'parado'; S.setdefault('mede', {}).setdefault(ra, []).append((dt, time.perf_counter()-t_))
                if fim and not S.get('medi'): S['medi'] = 1; X.log('MEDE '+str({n: dict(q=len(v), fps=round(len(v)/sum(x for x, _ in v), 1), engasgo=sum(x > .05 for x, _ in v), meu_ms=round(1000*sum(y for _, y in v)/len(v), 2), meu_pior=round(1000*max(y for _, y in v), 1)) for n, v in S['mede'].items()}))
                if fim: json.dump(S['soco'].ev, open(os.path.join(S['prova'], 'briga.json'), 'w'))
                if not fim: return
                anda(w); luta(w, dt)
                if saiu(w): X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False)
                return
            if a and h > 8 and not a.on: a.liga(True)
            if a and a.balas < 1 and not a.camara and a.tRec is None and a.t-a.ult > .5: a.recarrega(); S['rec'] = S.get('rec', 0)+1
            v9(w, dt, bool(a) and h % 1.1 < dt, h % 14 > 7)
            if not fim: return
        elif os.environ.get('PANCADA_V9'): prova_v9(w, dt); return
        elif os.environ.get('PANCADA_SOCO'):
            if not S.get('v9'): olha(w, (0., 215.), (0., 158.)); v9(w, dt, False, False); return
            dict(cinco=prova_cinco, vinte=prova_vinte, miolo=prova_miolo, impacto=prova_impacto, mao=prova_mao, custo=prova_custo, fundo=prova_fundo, queda=prova_queda, cano=prova_cano, tiro=prova_tiro, nuca=prova_nuca, reage=prova_reage, lugar=prova_lugar, musculo=prova_musculo, ferida=prova_ferida).get(os.environ['PANCADA_SOCO'], prova_soco)(w, dt); return
        elif S['prova'] and not os.environ.get('PANCADA_DOIDO'): prova(w, dt); return
        if os.environ.get('PANCADA_DOIDO'): parte('robo', lambda: doido(w, dt))
        parte('saiu', lambda: saiu(w) and X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False))
        parte('anda', lambda: anda(w)); parte('v9', lambda: v9(w, dt)); parte('luta', lambda: luta(w, dt))
    except Exception: errou('passo')
def errou(n):                                            # um erro num quadro não derruba o jogo: anota uma vez, endireita a câmera, volta o tempo e segue. Contador acima de zero reprova a prova
    S['erros'] = S.get('erros', 0)+1; e = traceback.format_exc()[-900:]; ult = e.strip().splitlines()[-1]
    if ult not in S.setdefault('ja', set()) and len(S['ja']) < 20: S['ja'].add(ult); X.log_error('PANCADA: erro %d em %s: %s' % (S['erros'], n, e))
    try:
        k = S.get('soco'); k and k.larga(); w = S['w']; X.GameplayStatics.set_global_time_dilation(w, 1.); pc = X.GameplayStatics.get_player_controller(w, 0); r = pc.get_control_rotation(); ok = abs(r.yaw) < 1e5 and abs(r.pitch) < 1e4
        pc.set_control_rotation(X.Rotator(roll=0, pitch=r.pitch if ok else 0., yaw=r.yaw if ok else -90.))
    except Exception: pass
def parte(n, f):
    try: return f()
    except Exception: errou(n)
G_ = X.register_slate_post_tick_callback(passo)
