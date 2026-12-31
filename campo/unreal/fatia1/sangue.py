# Sangue que sai do corpo: gota que pinga do queixo, respingo curto no soco, mancha no chão, na parede e na camiseta. Números de SANGUE.md. Conta em cm.
import math, random
import unreal as U
D = '/Game/Gente/Ferida/'; MAXIMO = 64                    # as manchas mais velhas somem primeiro
FORA = []                                                # paredes invisíveis do mapa: nem bala nem gota param nelas
def bate(w, P, Q, fino=False):                           # o que está de verdade no caminho: devolve (ponto, normal)
    for _ in range(8):
        h = U.SystemLibrary.line_trace_single(w, P, Q, U.TraceTypeQuery.TRACE_TYPE_QUERY1, fino, FORA, U.DrawDebugTrace.NONE, True); h = h.to_tuple() if h else None
        if not h or not h[0]: return None
        a = next((x for x in h if isinstance(x, U.Actor)), None); c = next((x for x in h if isinstance(x, U.PrimitiveComponent)), None)
        if a and (a.get_editor_property('hidden') or not c or not c.is_visible()) and a not in FORA: FORA.append(a); U.log('SANGUE: parede invisivel fora da conta: %s' % a.get_name()); continue
        return h[5], h[7]
    return None
class Sangue:
    def __init__(s, w, ator, corpo):
        s.w, s.b = w, corpo; s.livres, s.voa, s.manchas, s.peito = [], [], [], []; s.onde = {}; s.mg, s.mm, s.mp = (U.load_asset(D+n) for n in ('M_sangue_gota', 'M_sangue_mancha', 'M_sangue_pano')); bola = U.load_asset('/Engine/BasicShapes/Sphere')
        for _ in range(14):
            c = ator.call_method('AddComponentByClass', args=(U.StaticMeshComponent, True, U.Transform(), False)); c.set_mobility(U.ComponentMobility.MOVABLE); c.set_static_mesh(bola); c.set_material(0, s.mg); c.set_collision_enabled(U.CollisionEnabled.NO_COLLISION); c.set_cast_shadow(False); c.set_visibility(False, False); s.livres.append(c)
    def herda(s, v):                                     # o motor trocou a peça do corpo: as manchas do peito passam para a nova
        s.manchas = v.manchas
        for a in v.peito:
            try: a.attach_to_component(s.b, 'spine_04', U.AttachmentRule.KEEP_RELATIVE, U.AttachmentRule.KEEP_RELATIVE, U.AttachmentRule.KEEP_WORLD, False); a.set_relative_transform(v.onde[a], False, True); s.peito.append(a); s.onde[a] = v.onde[a]
            except Exception as e: U.log('SOCO: mancha do peito nao passou: %s' % e)
        for g in v.voa: g[0].set_visibility(False, False)
    def gota(s, P, V, d=.4):                             # d: diâmetro
        if not s.livres: return
        c = s.livres.pop(); s.voa.append([c, P, V, d, 0.]); c.set_world_location(P, False, True); c.set_world_scale3d(U.Vector(d/100, d/100, d/100)); c.set_visibility(True, False)
    def mancha(s, P, N, V, d):                           # largura sobre comprimento = seno do ângulo em que bateu
        v = V.length(); seno = max(.28, min(1., abs(V.dot(N))/max(v, 1.))); l = d*(2.2+.0045*v)*.5; tang = V-N*V.dot(N); eixo = tang if tang.length() > 1 else U.Vector(random.random()-.5, random.random()-.5, 0.)
        if abs(N.z) < .5 and tang.length() <= 1: eixo = U.Vector(0, 0, -1)
        r = U.MathLibrary.make_rot_from_xz(N*-1., eixo.normal()); a = U.GameplayStatics.spawn_decal_at_location(s.w, s.mm, U.Vector(2., l, l/seno), P, r, 0.)
        if a: a.set_fade_screen_size(.0004); m = a.create_dynamic_material_instance(); m.set_scalar_parameter_value('Semente', random.random()*50); s.manchas.append(a)
        if len(s.manchas) > MAXIMO: s.manchas.pop(0).destroy_component(None) if hasattr(s.manchas[0], 'destroy_component') else s.manchas.pop(0)
    def pano(s, P, frente):                              # pingo que a camiseta bebe: abre, perde o brilho e fica preso no peito
        if len(s.peito) >= 12: k = random.choice(s.peito); z = k.get_editor_property('decal_size'); k.set_editor_property('decal_size', U.Vector(z.x, min(3.2, z.y*1.12), min(5., z.z*1.16))); return
        l = .55+random.random()*.6; a = U.GameplayStatics.spawn_decal_at_location(s.w, s.mp, U.Vector(7., l, l*(1.1+random.random()*.8)), P, U.MathLibrary.make_rot_from_xz(frente*-1., U.Vector(0, 0, 1)), 0.)
        # a mancha é do mundo e só anda com o peito: se fosse do boneco, quando o motor troca o corpo ela virava a raiz dele e ele caía no chão
        K = U.AttachmentRule.KEEP_WORLD; a and a.attach_to_component(s.b, 'spine_04', K, K, K, False)
        if a: a.set_fade_screen_size(.0004); m = a.create_dynamic_material_instance(); m.set_scalar_parameter_value('Semente', random.random()*50); s.peito.append(a); s.onde[a] = a.get_relative_transform()
    def respingo(s, P, dire, J):                         # leque curto, para o lado do golpe
        for _ in range(3+int(min(7, J/3))): q = lambda k: (random.random()*2-1)*k; s.gota(P+U.Vector(q(1), q(1), q(1)), dire*(90+random.random()*190)+U.Vector(q(70), q(70), 30+q(70)), .12+random.random()*.16)
    def passo(s, dt):
        fica = []
        for g in s.voa:
            c, P, V, d, t = g; V = V+U.Vector(0, 0, -981*dt); Q = P+V*dt; h = bate(s.w, P, Q)
            if h: s.mancha(h[0], h[1], V, d); c.set_visibility(False, False); s.livres.append(c); continue
            if t > 2.5: c.set_visibility(False, False); s.livres.append(c); continue
            c.set_world_location(Q, False, True); fica.append([c, Q, V, d, t+dt])
        s.voa = fica
