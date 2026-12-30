# As casas em que não se entra, vivas: porta trancada que responde, ventilador, cata-vento e luz de noite. O jogo chama Casas(mundo).passo(dt, controle, tecla_apertada, noite)
import math, random
import unreal
ND, TT, SL, G = unreal.DrawDebugTrace.NONE, unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, unreal.SystemLibrary, unreal.GameplayStatics; SOM = '/Game/Esquina/Dirigir/Som/Material/mt_'
def giro(eixo, graus): a = math.radians(graus)/2; return unreal.Quat(eixo[0]*math.sin(a), eixo[1]*math.sin(a), eixo[2]*math.sin(a), math.cos(a))
class Casas:
    def __init__(s, w):
        s.w, s.f, s.t, s.antes, s.bate = w, False, 0., None, None; s.pecas, s.luz, s.perto = [], [], []; s.som = {k: [x for x in (unreal.load_asset(SOM+n) for n in l) if x] for k, l in dict(trinco=('ferro_toca_1_1', 'ferro_toca_1_2', 'ferro_toca_1_3'), folha=('chapa_toca_3_1', 'chapa_toca_3_2', 'chapa_toca_3_3'), grade=('ferro_toca_3_1', 'ferro_toca_3_2', 'ferro_toca_3_3')).items()}
        for a in G.get_all_actors_of_class(w, unreal.Actor):
            tg = list(map(str, a.tags)); gr = next((x[9:] for x in tg if x.startswith('F1_grupo:')), ''); k = next((x[12:] for x in tg if x.startswith('F1_trancada:')), None) or ('helice' if 'F1_casa_helice' in tg else 'cata' if 'F1_no:cata_vento_31' in tg else None)
            if k: s.pecas.append((k, a, a.get_actor_location(), a.get_actor_transform().rotation, gr, a.get_actor_bounds(False)[0]))
            if 'F1_liga:noite' in tg: s.luz.append(a.get_component_by_class(unreal.LocalLightComponent))
            if 'F1_liga:perto' in tg: s.perto.append([a.get_component_by_class(unreal.LocalLightComponent), a.get_actor_location(), 0.])
        s.vel, s.g, s.gv = 1., 0., 0.
    def toca(s, k, p, v=1.):
        if s.som[k]: G.play_sound_at_location(s.w, random.choice(s.som[k]), p, unreal.Rotator(), v, random.uniform(.92, 1.06))
    def tenta(s):                                        # apertou: olhou para uma folha trancada, ou para porta de apartamento, a menos de 1,6 m
        cm = G.get_player_camera_manager(s.w, 0); e = cm.get_camera_location(); f = unreal.MathLibrary.get_forward_vector(cm.get_camera_rotation()); l = G.get_player_pawn(s.w, 0).get_actor_location()
        for k, a, p, q, gr, m in s.pecas:
            if k not in ('macaneta', 'portao'): continue
            d = m-l
            if math.hypot(d.x, d.y) < (160 if k == 'macaneta' else 210) and abs(d.z) < 160:
                v = m-e; n = v.length() or 1
                if (v.x*f.x+v.y*f.y+v.z*f.z)/n > .75:
                    s.bate = [0., gr]
                    if k == 'portao': s.toca('grade', m); s.toca('trinco', m, .8); return 'portão no cadeado'
                    s.toca('trinco', m); s.toca('folha', m, .5); return 'porta de casa'
        h = SL.line_trace_single(s.w, e, e+f*320, TT, True, [G.get_player_pawn(s.w, 0)], ND, True)
        if not h: return None
        t = h.to_tuple(); c = next((c for c in t if isinstance(c, unreal.PrimitiveComponent)), None)
        if not isinstance(c, unreal.StaticMeshComponent) or 'portas_' not in c.static_mesh.get_name() or abs(t[7].z) > .3 or (t[5]-l).length() > 190: return None
        m = c.get_material_from_collision_face_index(t[-3]); m = m[0] if isinstance(m, tuple) else m
        if m and any(k in m.get_name() for k in ('aluminio', 'plastico', 'pintura')): s.toca('trinco', t[5]); s.toca('folha', t[5], .8); return 'porta de apartamento'
    def passo(s, dt, pc, f, noite):
        if G.is_game_paused(s.w): return None
        r = s.tenta() if f and not s.f else None; s.f = f; dt = min(dt, .05); s.t += dt
        if noite != s.antes: s.antes = noite; [c.set_visibility(noite) for c in s.luz]; [q[0].set_visibility(False) for q in s.perto]
        for q in s.perto:                                # sensor de presença: alguém a 5 m, acende 40 s
            if noite and (q[1]-G.get_player_pawn(s.w, 0).get_actor_location()).length() < 500:
                if q[2] <= 0: q[0].set_visibility(True)
                q[2] = 40.
            elif q[2] > 0:
                q[2] -= dt
                if q[2] <= 0: q[0].set_visibility(False)
        gr = s.bate[1] if s.bate else None; b = s.bate[0] if s.bate else 9.; desce = math.sin(min(b/.45, 1.)*math.pi) if b < .45 else 0.; treme = math.sin(b*95)*math.exp(-b*9) if .12 < b < .9 else 0.; bal = math.sin(b*38)*math.exp(-b*5) if b < 1. else 0.
        if s.bate: s.bate[0] += dt; s.bate = s.bate if s.bate[0] < 2.6 else None
        s.vel += ((0. if gr == '31_porta' and .3 < b < 1.5 else 1.)-s.vel)*min(1, dt*3.5); s.g = (s.g+s.vel*9*360*dt) % 360; s.gv = (s.gv+360*dt*(.9+.7*math.sin(s.t*.37)+.4*math.sin(s.t*1.3))) % 360
        for k, a, p, q, g, m in s.pecas:
            if k == 'helice': a.set_actor_rotation((q*giro((0, 1, 0), s.g)).rotator(), True)
            elif k == 'cata': a.set_actor_rotation((q*giro((0, 1, 0), s.gv)).rotator(), True)
            elif gr == g and b < 1.1:
                n = unreal.MathLibrary.get_right_vector(q.rotator()); a.set_actor_location(p+n*((.3*treme) if 'porta' in g and 'portao' not in g else .8*bal), False, True)
                if k == 'macaneta': a.set_actor_rotation((q*giro((0, 1, 0), 35*desce)).rotator(), True)
                if k == 'cadeado': a.set_actor_rotation((q*giro((0, 1, 0), 22*bal)).rotator(), True)
        return r
