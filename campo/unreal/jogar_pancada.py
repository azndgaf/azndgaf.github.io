# Partida do mapa pequeno "Teste de pancada": ELE 2 e ELE 3 vestidos, respirando, olhando e piscando. Abre com -game, sem editor.
# Tudo que é vínculo (roupa no corpo, movimento no rosto) se liga aqui: gravado no mapa ele se perde ao reabrir.
import ctypes, json, math, os, sys, traceback
import unreal as X
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fatia1')); import arma_v9, soco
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
        o = a.get_actor_location(); dx, dy = x-o.x, y-o.y; d = math.hypot(dx, dy)
        if d < PERTO: x, y = (o.x+dx/d*PERTO, o.y+dy/d*PERTO) if d > .1 else (o.x, o.y+PERTO)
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
TEC = {n: tecla(n) for n in ('G', 'R', 'E', 'LeftMouseButton', 'RightMouseButton')}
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
def luta(w, dt, esq=None, dir_=None, tipo=None):
    a = S.get('v9'); pc = X.GameplayStatics.get_player_controller(w, 0)
    k = S.get('soco')
    if not a or a.on or a.saque >= .02:                  # arma na mão: o tombo da câmera zera, o golpe armado se perde, e quem apanhou continua sangrando e voltando
        if k:
            if not S.get('larguei'): c = k.posto; r = pc.get_control_rotation(); k.larga(); pc.set_control_rotation(X.Rotator(roll=0, pitch=r.pitch-c[0], yaw=r.yaw-c[1])); S['larguei'] = True; k.ar.luz.set_intensity(0.)
            for z in S['apanha'].values(): z.passo(min(dt, .05))
        return
    S['larguei'] = False
    if not k:
        k = S['soco'] = soco.Soco(w, pc, a); S['apanha'] = {}
    for q in QUEM:
        g = S['gente'][q]
        if q in S['apanha'] and S['apanha'][q].b == g[1]: continue
        velho = S['apanha'].get(q); S['apanha'][q] = soco.Alvo(w, *g, q); velho and S['apanha'][q].herda(velho); S['apanha'][q].carne.anima = ANIMA % (q, 'rosto')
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
            dict(nuca=prova_nuca, reage=prova_reage, lugar=prova_lugar, musculo=prova_musculo, ferida=prova_ferida).get(os.environ['PANCADA_SOCO'], prova_soco)(w, dt); return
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
