# Partida do atalho: o jogo aberto com -game, sem editor. Liga o F, as três luzes e o que mais for da Fatia 1.
import os, sys, traceback
import unreal
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
if AQUI not in sys.path: sys.path.insert(0, AQUI)
try:
    import montar_fatia1; montar_fatia1.jogar(); montar_fatia1.LUZ = 3; unreal.log('ATALHO: fatia 1 ligada')
except Exception: unreal.log_error('ATALHO: '+traceback.format_exc()[-900:])
# prova: com FATIA1_PROVA=pasta no ambiente, anda sozinho uns passos, mede e fecha
if os.environ.get('FATIA1_PROVA'):
    import json, time
    P = dict(t=0., q=[], r={}, i=0, dir=os.environ['FATIA1_PROVA']); CENAS = [('quarto', 25.), ('escada', 6.), ('rua', 8.), ('porta', 9.)]
    def prova(dt):
        import interacao as X
        s = X.PARTIDA
        if not s: return
        P['t'] += dt; P['q'].append(dt); n, d = CENAS[P['i']]
        if os.environ.get('FATIA1_CONTA') and P['t'] > d-3 and P.get('conta') != n: P['conta'] = n; unreal.log('CONTA '+n); [unreal.SystemLibrary.execute_console_command(s.w, c) for c in ('r.ProfileGPU.ShowUI 0', 'ProfileGPU')]      # quem gasta, em milissegundos: sai no log
        if P['t'] > d-.6 and not P.get('foto'): P['foto'] = 1; unreal.SystemLibrary.execute_console_command(s.w, 'Shot')
        if P['t'] < d: return
        z = sorted(P['q'][-120:]); pw = unreal.GameplayStatics.get_player_pawn(s.w, 0); l = pw.get_actor_location(); P['r'][n] = dict(fps=round(len(z)/sum(z), 1), pior=round(1/z[-3], 1), onde=[round(l.x), round(l.y), round(l.z)], portas=len(s.pecas), abertas=[m.id for m in s.g.moveis if m.alvo > .5], olho=round(s.corpo.cam.get_world_location().z-(l.z-s.corpo.cap.get_scaled_capsule_half_height())) if getattr(s, 'corpo', None) and s.corpo.ok else None, visao=dict(s.corpo.v) if getattr(s, 'corpo', None) else None); P['i'] += 1; open(os.path.join(P['dir'], 'cena.txt'), 'w').write(str(P['i'])); P['t'] = 0.; P['q'] = []; P['foto'] = 0
        if P['i'] == len(CENAS): json.dump(P['r'], open(os.path.join(P['dir'], 'jogo.json'), 'w')); unreal.unregister_slate_post_tick_callback(G_); unreal.SystemLibrary.quit_game(s.w, None, unreal.QuitPreference.QUIT, False); return
        _, FORA, DENTRO = montar_fatia1.planta(); L, a = ((DENTRO, (2.04, 2.7, -3.9)), (2.6, 1.8, -.8)) if P['i'] == 1 else ((FORA, (-2.5, 0, 4.2)), (8, 1.4, 4.6)) if P['i'] == 2 else ((DENTRO, (.70, 0, -1.1)), (.70, 1.1, 0)); I = montar_fatia1.I; D, q = L; p = D.p(q); v = unreal.Vector(*I.ue(p)); v.z += 100; b = unreal.Vector(*I.ue(D.p(a)))
        pw.set_actor_location(v, False, True); unreal.GameplayStatics.get_player_controller(s.w, 0).set_control_rotation(unreal.MathLibrary.find_look_at_rotation(unreal.Vector(v.x, v.y, v.z+60), b))
    G_ = unreal.register_slate_post_tick_callback(prova)
