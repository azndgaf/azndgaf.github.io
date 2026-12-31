# Partida do mapa pequeno "Teste de pancada": ELE 2 e ELE 3 vestidos, respirando, olhando e piscando. Abre com -game, sem editor.
# Tudo que é vínculo (roupa no corpo, movimento no rosto) se liga aqui: gravado no mapa ele se perde ao reabrir.
import json, math, os, traceback
import unreal as X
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
    for c in ('r.HairStrands.Visibility.MSAA.SamplePerPixel 8', 'r.HairStrands.Raytracing 0', 'r.Shadow.Virtual.SMRT.RayCountLocal 5', 'r.Lumen.TranslucencyVolume.GridPixelSize 64', 'r.LumenScene.DirectLighting.UpdateFactor 64', 'r.LumenScene.Radiosity.UpdateFactor 128', 'r.Lumen.Reflections.DownsampleFactor 2', 'r.TSR.History.ScreenPercentage 100', 'r.MotionBlurQuality 0', 'fov 50', 'DisableAllScreenMessages'): ex(c)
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
        k['fim'] = 1; z = sorted(k['q'][300:]); json.dump(dict(fps=round(len(z)/sum(z), 1), um_por_cento=round(1/z[-len(z)//100], 1), pior=round(1/z[-1], 1), travadas=sum(d > .05 for d in z), perto=round(k['perto'], 1), fora=k['fora']), open(os.path.join(S['prova'], 'passeio.json'), 'w')); X.log('PANCADA: passeio feito')
    return bool(k.get('fim'))
def passo(dt):
    try:
        w = S.get('w') or mundo()
        if not w: return
        S['w'] = w; S['hora'] = S.get('hora', 0.)+dt
        if S['ok']: cuida()
        if not S['ok']: liga(w); return
        if os.environ.get('PANCADA_ANDA'):
            if not passeio(w, dt): return
        elif S['prova']: prova(w, dt); return
        anda(w)
        if X.GameplayStatics.get_player_controller(w, 0).was_input_key_just_pressed(ESC): X.SystemLibrary.quit_game(w, None, X.QuitPreference.QUIT, False)
    except Exception: X.log_error('PANCADA: '+traceback.format_exc()[-900:]); X.unregister_slate_post_tick_callback(G_)
G_ = X.register_slate_post_tick_callback(passo)
