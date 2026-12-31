# Partida do mapa pequeno "Teste de pancada": ELE 2 e ELE 3 vestidos, respirando, olhando e piscando. Abre com -game, sem editor.
# Tudo que é vínculo (roupa no corpo, movimento no rosto) se liga aqui: gravado no mapa ele se perde ao reabrir.
import json, math, os, sys, traceback
import unreal as X
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fatia1')); import arma_v9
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
    for c, s in ((b, 'corpo'), (f, 'rosto')): c.play_animation(X.load_asset(ANIMA % (q, s)), True); c.set_position(t % 10., False)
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
    q = QUEM[int(k['t']/12.) % 2]; c = S['gente'][q][2].get_socket_location('head'); X.GameplayStatics.get_player_controller(w, 0).set_control_rotation(X.MathLibrary.find_look_at_rotation(l, c))
    k['perto'] = min([k['perto']]+[math.hypot(l.x-a.get_actor_location().x, l.y-a.get_actor_location().y) for a, _, _ in S['gente'].values()]); k['fora'] += l.x < SALA[0]-9 or l.x > SALA[1]+9 or l.y < SALA[2]-9 or l.y > SALA[3]+9
    if k['t'] > 10+k['foto']*15: k['foto'] += 1; X.SystemLibrary.execute_console_command(w, 'Shot')
    if k['t'] > float(os.environ['PANCADA_ANDA']) and not k.get('fim'):
        k['fim'] = 1; z = sorted(k['q'][300:]); json.dump(dict(fps=round(len(z)/sum(z), 1), um_por_cento=round(1/z[-len(z)//100], 1), pior=round(1/z[-1], 1), travadas=sum(d > .05 for d in z), perto=round(k['perto'], 1), fora=k['fora']), open(os.path.join(S['prova'], 'passeio.json'), 'w')); X.log('PANCADA: passeio feito'); X.SystemLibrary.execute_console_command(w, 'rhi.DumpResourceMemory summary'); X.SystemLibrary.execute_console_command(w, 'rhi.DumpResourceMemory 60')
    return bool(k.get('fim'))
# a V9: G puxa e guarda, botão esquerdo atira, direito mira, R troca o pente
def tecla(n): k = X.Key(); k.import_text(n); return k
TEC = {n: tecla(n) for n in ('G', 'R', 'LeftMouseButton', 'RightMouseButton')}
def livre(w):                                            # quanto falta até o corpo de alguém ou a parede, na direção do olhar
    l = X.GameplayStatics.get_player_pawn(w, 0).get_actor_location(); y = math.radians(X.GameplayStatics.get_player_controller(w, 0).get_control_rotation().yaw); fx, fy = math.cos(y), math.sin(y); m = 999.
    for a, _, _ in S['gente'].values():
        o = a.get_actor_location(); dx, dy = o.x-l.x, o.y-l.y; f = dx*fx+dy*fy; r = abs(dx*fy-dy*fx)
        if f > 0 and r < 46: m = min(m, f-math.sqrt(max(0., 1-(r/46)**2))*15)
    for c, d, k in ((l.x, fx, (-340., 340.)), (l.y, fy, (-205., 430.))):
        if abs(d) > .01: m = min(m, ((k[1] if d > 0 else k[0])-c)/d)
    return m
def v9(w, dt, atira=None, mira=None):
    pc = X.GameplayStatics.get_player_controller(w, 0); a = S.get('v9')
    if not a:
        if not X.GameplayStatics.get_all_actors_with_tag(w, arma_v9.ETQ): return
        a = S['v9'] = arma_v9.Arma(w, pc); S['fov'] = 50.
    j = lambda n: pc.was_input_key_just_pressed(TEC[n])
    if j('G'): a.liga(not a.on)
    if j('R') and a.on: a.recarrega()
    if not a.on and a.saque < .02: a.a['braco'].set_actor_hidden_in_game(True); f = 50.
    else: f = 78.-20.*a.mira; a.passo(dt, j('LeftMouseButton') if atira is None else atira, pc.is_input_key_down(TEC['RightMouseButton']) if mira is None else mira, X.GameplayStatics.get_player_camera_manager(w, 0).get_camera_location(), pc.get_control_rotation(), livre(w))
    n = S['fov']+(f-S['fov'])*min(1, dt*9)
    if abs(n-S['fov']) > .01: S['fov'] = n; pc.fov(n) if hasattr(pc, 'fov') else X.SystemLibrary.execute_console_command(w, 'fov %.2f' % n)
# prova da V9: a mesma conta do jogo, parada em instantes escolhidos
ROTEIRO = [('quadril', 0), ('mira', 0), ('tiro 0,02 s', .02), ('tiro 0,05 s', .046), ('pente sai', .33), ('pente vem', .80), ('pente entra', 1.05), ('puxa', 1.66), ('volta', 3.)]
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
    v9(w, min(dt, .01) if n.startswith('tiro') and S.get('deu') == i else dt, at, n == 'mira' or n.startswith('tiro'))
    if n.startswith('tiro'): ok = a.tFer is not None and a.t-a.tFer >= q
    elif n in ('quadril', 'mira'): ok = S['t'] > (12. if i == 0 else 2.)
    elif n == 'volta': ok = a.tRec is None and S['t'] > .8
    else: ok = a.tRec is not None and a.t-a.tRec >= q
    if i == 0: S['q'].append(dt)
    if ok: S['para'] = .001; z = sorted(S['q'][-200:]); S['r'][n] = dict(fps=round(len(z)/sum(z), 1), punho=[round(x, 2) for x in (a.d.tw, a.d.fe, a.d.ru, a.e.tw, a.e.fe, a.e.ru)], s=round(a.s, 2))
def passo(dt):
    try:
        w = S.get('w') or mundo()
        if not w: return
        S['w'] = w; S['hora'] = S.get('hora', 0.)+dt
        if S['ok']: cuida()
        if not S['ok']: liga(w); return
        if os.environ.get('PANCADA_ANDA'):
            fim = passeio(w, dt); a = S.get('v9'); h = S['hora']
            if a and h > 8 and not a.on: a.liga(True)
            if a and a.balas < 1 and not a.camara and a.tRec is None and a.t-a.ult > .5: a.recarrega(); S['rec'] = S.get('rec', 0)+1
            v9(w, dt, bool(a) and h % 1.1 < dt, h % 14 > 7)
            if not fim: return
        elif os.environ.get('PANCADA_V9'): prova_v9(w, dt); return
        elif S['prova']: prova(w, dt); return
        anda(w); v9(w, dt)
        if X.GameplayStatics.get_player_controller(w, 0).was_input_key_just_pressed(ESC): X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False)
    except Exception: X.log_error('PANCADA: '+traceback.format_exc()[-900:]); X.unregister_slate_post_tick_callback(G_)
G_ = X.register_slate_post_tick_callback(passo)
