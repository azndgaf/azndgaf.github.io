# Soco em primeira pessoa, mão nua. Golpe portado de gelatina/src/soco.js: sai da guarda, recua um tico, acelera, encosta, para no corpo e volta.
# Quem apanha: física nos ossos de cima com músculo puxando para a pose viva (Physical Animation). Nada de animação pronta.
# Conta em cm. Câmera: (frente, direita, cima). Corpo: x esquerda dele, y frente, z cima.
import math, random
import unreal as U
import arma_v9 as A
from arma_v9 import so, me, ve, pt, cr, tam, un, qm, qi, qv, qe, quadro, mistura, entre, suave, base
OMBRO, OLHO = A.OMBRO, A.OLHO
GUARDA = {-1: ((33., -11.5, -17.5), (.60, .30, .74), (.50, -.80, -.10)), 1: ((26., 12.5, -18.5), (.52, -.30, .80), (.45, .82, -.10))}      # punho, para onde o nó aponta, para onde o dorso olha
BAIXO = {-1: ((20., -20., -58.), (.8, .1, -.5), (.2, -.9, 0)), 1: ((18., 20., -58.), (.8, -.1, -.5), (.2, .9, 0))}
TEMPO = dict(jab=.095, direto=.125, cruzado=.165); MASSA = dict(jab=1.7, direto=2.9, cruzado=3.1); VOLTA = dict(jab=.22, direto=.30, cruzado=.30); ALCANCE = 88.
# massa de cada parte, kg (corpo de 76), e músculo: (força, freio) da junta. O pescoço amolece no golpe e volta
KG = dict(head=5.2, neck_02=.9, neck_01=1.1, spine_05=7., spine_04=7., spine_03=6., spine_02=5., spine_01=5., pelvis=9., upperarm_l=2.1, upperarm_r=2.1, lowerarm_l=1.3, lowerarm_r=1.3, hand_l=.45, hand_r=.45, clavicle_l=1.2, clavicle_r=1.2, thigh_l=7.6, thigh_r=7.6, calf_l=3.3, calf_r=3.3, foot_l=1., foot_r=1.)
MUSCULO = dict(spine=(950., 48.), neck=(560., 34.), head=(440., 28.), upperarm=(300., 20.), lowerarm=(260., 18.), hand=(300., 20.), clavicle=(700., 34.))
SOM = {k: ['/Game/Gente/Som/S_soco_%s%d' % (k, i+1) for i in range(n)] for k, n in (('carne', 3), ('osso', 2))}                                                 # nome -> caminho do som, quando existir
def punho_fechado(M):                                    # cada dedo dobra na junta certa; o polegar deita por cima do indicador e do médio
    R = M.R; f = un(M.dH); n = un(me(M.dor, ve(f, pt(M.dor, f)))); eixo = un(cr(f, ve(n, -1))); rad = un(me(M.rad, so(ve(f, pt(M.rad, f)), ve(n, pt(M.rad, n))))); F = {}
    for d, T in dict(index=(82, 186, 256), middle=(86, 190, 260), ring=(88, 192, 262), pinky=(86, 188, 256)).items():
        for i in range(3):
            o = '%s_0%d' % (d, i+1); p = R[o][0]; q = R['%s_0%d' % (d, i+2)][0] if i < 2 else so(p, me(p, R[d+'_02'][0])); u = un(me(q, p)); a = math.atan2(-pt(u, n), pt(u, f)); lado = pt(u, rad)
            g = qe(eixo, math.radians(T[i])-a); F[o] = qm(qm(qe(un(cr(rad, qv(g, u))), math.asin(max(-1, min(1, lado)))*.7), g), R[o][1])
    for i, v in enumerate(((.80, -.42, .30), (.52, -.62, -.52), (.02, -.25, -.95))):
        o = 'thumb_0%d' % (i+1); p = R[o][0]; q = R['thumb_0%d' % (i+2)][0] if i < 2 else so(p, me(p, R['thumb_02'][0])); u = un(me(q, p)); alvo = un(so(so(ve(f, v[0]), ve(n, v[1])), ve(rad, v[2]))); F[o] = qm(entre(u, alvo), R[o][1])
    M.punho = F; M.QH = qi(quadro(f, n)); M.no = tam(me(R['middle_01'][0], R['hand'][0]))+1.6
JUNTAS = {'spine_02': ('pelvis', (22., 22., 12.)), 'spine_04': ('spine_02', (18., 18., 25.)), 'neck_01': ('spine_04', (30., 30., 35.)), 'head': ('neck_01', (34., 34., 45.)), 'clavicle*': ('spine_04', (14., 14., 10.)), 'upperarm*': ('clavicle*', (85., 85., 60.)), 'lowerarm*': ('upperarm*', (65., 65., 50.)), 'hand*': ('lowerarm*', (50., 50., 30.)), 'thigh*': ('pelvis', (70., 70., 35.)), 'calf*': ('thigh*', (70., 70., 15.)), 'foot*': ('calf*', (30., 30., 20.)), 'ball*': ('foot*', (25., 25., 10.))}      # osso: (pai, graus de balanço, balanço e torção em volta da pose viva)
# onde o rosto machuca, de gelatina/src/rosto.js, nas medidas do ELE 2 (corpo em repouso, cm): sempre em cima do osso, nunca ao acaso. (lugar, alcance, quanto incha em cm)
ZONA = dict(nariz=((0, 12.3, 167.4), 2.7, .05), supE=((2.7, 10.4, 173.9), 2.5, .12), supD=((-2.7, 10.4, 173.9), 2.5, .12), macaE=((4.6, 8.6, 168.9), 2.6, .30), macaD=((-4.6, 8.6, 168.9), 2.6, .30), boca=((0, 11.4, 164.3), 2.6, .22), queixo=((0, 10.4, 161.), 2.4, .08), mandE=((5.6, 5.6, 162.8), 3., .28), mandD=((-5.6, 5.6, 162.8), 3., .28), testa=((0, 10.8, 177.), 3.6, .14))
class Carne:                                             # marca e balanço do rosto: o material só desenha, a conta é aqui
    def __init__(s, rosto):
        s.f = rosto; s.mi = [rosto.create_dynamic_material_instance(i) for i in range(rosto.get_num_materials()) if rosto.get_material(i) and 'Face_Skin' in rosto.get_material(i).get_name()]; s.E = {}; s.v = [None]*3; s.t = s.nasce = 0.; s.afunda = None; s.mole = A.Mola(8.5, .17, 3); s.dorme = True
        T = U.Transform(); i = rosto.get_bone_index('head'); n = 'head'
        while i >= 0: T = U.MathLibrary.compose_transforms(T, rosto.get_ref_pose_transform(i)); n = str(rosto.get_parent_bone(n)); i = rosto.get_bone_index(n) if n not in ('None', '') else -1
        s.rep = T; U.log('SOCO: rosto com %d peles, cabeca em repouso %s' % (len(s.mi), [round(x, 1) for x in T.translation.to_tuple()]))
    def local(s, P): return U.MathLibrary.transform_location(s.rep, U.MathLibrary.inverse_transform_location(s.f.get_socket_transform('head'), P)).to_tuple()
    def leva(s, P, D, J, E):
        p = s.local(P); w = sorted(((math.exp(-(tam(me(p, c))/(3.2+r*.35))**2), n) for n, (c, r, _) in ZONA.items()), reverse=True); soma = max(1., sum(x for x, _ in w[:3])); s.dorme = False
        for x, n in w[:2]:
            if x < .12: continue
            s.E[n] = s.E.get(n, 0.)+E*x/soma; k = next((q for q in s.v if q and q['n'] == n), None)
            if not k: k = dict(n=n, f=0., i=0., p=tuple(a+random.uniform(-.35, .35) for a in ZONA[n][0]), t=s.t); j = next((i for i, q in enumerate(s.v) if q is None), min(range(3), key=lambda i: (s.v[i] or dict(t=0))['t'])); s.v[j] = k
            k['t'] = s.t
        s.nasce = s.nasce or s.t; F = min(1.2, J/14.); z = ZONA[w[0][1]][0] if w[0][0] > .12 else p; s.afunda = (s.t, D*(1.5*F), z); s.mole.chuta(*(x*70*F for x in D.to_tuple())); s.mole.v[2] += 9*F; return w[0][1] if w[0][0] > .12 else 'cranio'      # nuca e lado da cabeça: balança, mas não marca o rosto
    def passo(s, dt):
        if s.dorme: return
        s.t += dt; n = max(1, math.ceil(dt/.004)); [s.mole.passo(dt/n) for _ in range(n)]; vet = {}; FF, II = [0.]*3, [0.]*3; V = lambda t: U.LinearColor(t[0], t[1], t[2], 0)
        for i, k in enumerate(s.v):
            if not k: continue
            e = s.E[k['n']]; k['f'] += (min(1., e/55.)-k['f'])*(1-math.exp(-dt*2.2)); k['i'] += (min(1., e/110.)*ZONA[k['n']][2]-k['i'])*(1-math.exp(-dt/9.)); FF[i], II[i] = k['f'], k['i']; vet['Golpe'+'ABC'[i]] = V(k['p'])
        a = 0.
        if s.afunda: t0, d, z = s.afunda; u = s.t-t0; a = (1-math.exp(-u/.007))*math.exp(-u/.055); vet['SocaP'] = V(z); vet['SocaD'] = V((d*a).to_tuple())
        if a < .004 and s.afunda and s.t-s.afunda[0] > .3: s.afunda = None; vet['SocaD'] = V((0, 0, 0))
        vet['Mole'] = V(tuple(max(-1.1, min(1.1, x)) for x in s.mole.x)); vet['GolpeF'], vet['GolpeI'] = V(FF), V(II); rx = max(0., min(1., (s.t-s.nasce-6)/30.))
        for m in s.mi:
            for k, v in vet.items(): m.set_vector_parameter_value('Pele '+k, v)
            m.set_scalar_parameter_value('Pele Roxo', rx)
class Alvo:                                              # quem apanha
    def __init__(s, w, a, corpo, rosto):
        s.w, s.a, s.b, s.f = w, a, corpo, rosto; s.t = 9.; s.peso = 0.; s.no_chao = None; s.levou = 0.; b = corpo
        b.set_collision_enabled(U.CollisionEnabled.QUERY_AND_PHYSICS); b.set_collision_object_type(U.CollisionChannel.ECC_PHYSICS_BODY); b.set_collision_response_to_all_channels(U.CollisionResponseType.ECR_IGNORE); b.set_collision_response_to_channel(U.CollisionChannel.ECC_WORLD_STATIC, U.CollisionResponseType.ECR_BLOCK)
        n = [str(b.get_bone_name(i)) for i in range(b.get_num_bones())]; s.ossos = [o for o in KG if o in n]
        for o in s.ossos: b.set_mass_override_in_kg(o, KG[o], True)
        s.pa = a.call_method('AddComponentByClass', args=(U.PhysicalAnimationComponent, False, U.Transform(), False)); s.pa.set_skeletal_mesh_component(b); s.musculo(1., 1.)
        s.juntas(); rosto.set_tick_group(U.TickingGroup.TG_POST_PHYSICS); rosto.add_tick_prerequisite_component(b); s.carne = Carne(rosto); s.aquece = .5; s.nuca = 1.; b.set_enable_gravity(False); b.set_all_bodies_below_simulate_physics('spine_01', True, True); b.set_all_bodies_below_physics_blend_weight('spine_01', 0., False, True)      # o rosto copia o pescoço depois da física, no mesmo quadro
    def juntas(s):                                       # o esqueleto de física veio de outro corpo (braço de 23,8 cm): solta as juntas dele e faz uma nova em cada osso, no lugar certo
        I = U.ConstraintInstanceBlueprintLibrary; L, F, LF = U.AngularConstraintMotion.ACM_LIMITED, U.AngularConstraintMotion.ACM_FREE, U.LinearConstraintMotion.LCM_FREE; s.J = {}
        for c in s.b.get_constraints(True): I.set_orientation_drive_slerp(c, False); I.set_angular_velocity_drive_slerp(c, False); I.set_linear_limits(c, LF, LF, LF, 0.); I.set_angular_limits(c, F, 0., F, 0., F, 0.)
        for o, (pai, g) in JUNTAS.items():
            for l in (('_l', '_r') if '*' in o else ('',)):
                a, p = o.replace('*', l), pai.replace('*', l); c = s.a.call_method('AddComponentByClass', args=(U.PhysicsConstraintComponent, True, U.Transform(location=s.b.get_socket_location(a), rotation=s.b.get_socket_rotation(a)), False)); c.set_world_location(s.b.get_socket_location(a), False, True)
                c.set_disable_collision(True); c.set_angular_swing1_limit(L, g[0]); c.set_angular_swing2_limit(L, g[1]); c.set_angular_twist_limit(L, g[2]); c.set_constrained_components(s.b, a, s.b, p); s.J[a] = c
    def musculo(s, k, nuca, local=True):
        for o in s.ossos:
            p = [v for c, v in MUSCULO.items() if o.startswith(c)]
            if not p: continue
            g = k*(nuca if o in ('head', 'neck_01', 'neck_02') else 1); d = U.PhysicalAnimationData()
            for c, v in dict(is_local_simulation=local, orientation_strength=p[0][0]*g, angular_velocity_strength=p[0][1]*max(.35, math.sqrt(g)) if g > 0 else 0., position_strength=0., velocity_strength=0., max_linear_force=0., max_angular_force=0.).items(): d.set_editor_property(c, v)
            s.pa.apply_physical_animation_settings(o, d)
    def acorda(s):
        if s.aquece > 0: s.aquece = 0.
        elif s.peso <= 0: s.b.set_enable_gravity(False); s.b.set_all_bodies_below_simulate_physics('spine_01', True, True)
        s.peso = 1.; s.t = 0.; s.b.set_all_bodies_below_physics_blend_weight('spine_01', 1., False, True)
    def mira(s, o, v):                                   # raio do olho no corpo; devolve ponto, normal, osso
        r = s.b.line_trace_component(o, o+v*140., False, False, False)
        return (r[0], r[1], str(r[2])) if r else None
    def leva(s, P, D, osso, J, E, tipo):                    # J em kg·m/s, D unitário
        s.acorda(); cab = osso in ('head', 'neck_01', 'neck_02'); s.nuca = .28 if cab else 1.; s.musculo(1., s.nuca); s.levou += J
        if cab: s.b.set_physics_max_angular_velocity_in_degrees(1700., False, 'head'); s.b.add_impulse_at_location(D*(J*100.*.34), P, 'head'); s.b.add_impulse(D*(J*100.*.44), 'head', False); s.b.add_impulse(D*(J*100.*.22), 'spine_04', False)
        else: s.b.add_impulse_at_location(D*(J*100.*.9), P, osso)
        s.onde = s.carne.leva(P, D, J, E) if cab else osso      # o tronco vai um pouco atrás da cabeça
        return cab
    def passo(s, dt):
        s.carne.passo(dt)
        if s.aquece > 0:                                 # a primeira vez o músculo demora a pegar: acorda sem ninguém ver
            s.aquece -= dt
            if s.aquece <= 0: s.b.set_all_bodies_below_simulate_physics('spine_01', False, True)
        if s.peso <= 0: return
        s.t += dt
        if s.nuca < 1 and s.t > .10:
            n = min(1., .28+(s.t-.10)/.7)
            if n-s.nuca > .06 or n == 1: s.nuca = n; s.musculo(1., n)
        if s.t > 2.2:
            s.peso = max(0., 1-(s.t-2.2)/.8); s.b.set_all_bodies_below_physics_blend_weight('spine_01', suave(s.peso), False, True)
            if s.peso <= 0: s.b.set_all_bodies_below_simulate_physics('spine_01', False, True)
class Soco:
    def __init__(s, w, pc, arma):
        s.w, s.pc, s.ar = w, pc, arma; s.on = False; s.sobe = 0.; s.t = 0.; s.vez = 0; s.fila = None; s.para = 0.; s.esc = 1.; s.tranco = A.Mola(5.2, .5, 3); s.giro = A.Mola(6., .75, 1); s.posto = (0., 0., 0.); s.anda = s.pas = 0.; s.yaw = None; s.vy = 0.; s.ev = []
        s.m = {}
        for l, M in ((-1, arma.e), (1, arma.d)): punho_fechado(M); s.m[l] = dict(l=l, M=M, fase=0, t=0., p=BAIXO[l][0], q=s.vira(BAIXO[l][1], BAIXO[l][2]), avanco=0., cot=0.)
    vira = staticmethod(lambda f, n: quadro(un(f), un(n)))      # giro do punho no espaço da câmera
    def da(s, lado, tipo, alvo):
        m = s.m[lado]
        if s.sobe < .6 or m['fase'] in (1, 2) or (m['fase'] == 3 and m['t'] < .13) or any(o['fase'] == 1 for o in s.m.values()): s.fila = (lado, tipo, s.t); return False
        m.update(fase=1, t=0., tipo=tipo, alvo=alvo, vel=0., T=TEMPO[tipo], p0=m['p'], q0=m['q']); s.fila = None; s.giro.chuta(lado*(-1.1 if tipo == 'jab' else -2.6)); s.som('vento', .25); return True
    def som(s, n, v, tom=1.):
        L = s.__dict__.setdefault('sons', {}); c = random.choice(SOM[n]) if n in SOM else None
        if c and c not in L: L[c] = U.load_asset(c)
        if c and L[c]: U.GameplayStatics.play_sound2d(s.w, L[c], v, tom*(.94+random.random()*.12))
    def passo(s, dtr, olho, vista, alvos, quer):         # dtr: tempo real; quer: guarda alta
        s.para -= dtr; s.esc += ((.10 if s.para > 0 else 1.)-s.esc)*(1. if s.para > 0 else min(1, dtr*22)); dt = min(dtr, .05)*max(s.esc, .35); U.GameplayStatics.set_global_time_dilation(s.w, max(.05, s.esc)); s.t += dt; s.on = quer
        s.sobe += ((1. if quer else 0.)-s.sobe)*(1-math.exp(-dt*11)); vis = s.sobe > .03; s.ar.luz.set_intensity(A.LUZ[1]*1.4*s.sobe)
        for n in ('braco', 'roupa'): s.ar.a[n].set_actor_hidden_in_game(not vis)
        for a in alvos: a.passo(dt)
        if not vis: return
        if s.fila and s.t-s.fila[2] < .38 and s.sobe >= .6: s.da(s.fila[0], s.fila[1], None)
        rot = U.Rotator(roll=0, pitch=vista.pitch, yaw=vista.yaw); F, Rr, C_ = (f(rot) for f in (U.MathLibrary.get_forward_vector, U.MathLibrary.get_right_vector, U.MathLibrary.get_up_vector)); mundo = lambda p: olho+F*p[0]+Rr*p[1]+C_*p[2]; cam = lambda P: ((P-olho).dot(F), (P-olho).dot(Rr), (P-olho).dot(C_))
        s.tranco.passo(dt); s.giro.passo(dt); v = U.GameplayStatics.get_player_pawn(s.w, 0).get_velocity().length(); s.pas += v*dt/74*math.pi; s.anda += (min(1, v/130)-s.anda)*(1-math.exp(-dt*7))
        for l, m in s.m.items():
            g = GUARDA[l]; b = BAIXO[l]; k = suave(s.sobe); re = math.sin(s.t*1.9+l)*.35; G = so(tuple(A.mi(x, y, k) for x, y in zip(b[0], g[0])), (re*.6, math.cos(s.pas)*.8*s.anda, re+abs(math.sin(s.pas))*1.*s.anda)); Q = mistura(s.vira(b[1], b[2]), s.vira(g[1], g[2]), k); o = s.m[-l]
            if o['fase'] == 1: G = so(G, (-5.5, -l*1.5, 4.5))      # a outra mão protege o queixo
            alv, cot = 0., 0.
            if m['fase'] == 0: w = min(1, dt*14); m['p'] = so(ve(m['p'], 1-w), ve(G, w)); m['q'] = mistura(m['q'], Q, w)
            else:
                m['t'] += dt; tp = m['tipo']; gan = tp == 'cruzado'
                if m['fase'] == 1:
                    u = min(1, m['t']/m['T']); h = None; quem = None
                    for a in alvos:
                        r = a.mira(olho, F)
                        if r and (h is None or (r[0]-olho).length() < (h[0]-olho).length()): h, quem = r, a
                    perto = h and (h[0]-olho).length() < ALCANCE; P = cam(h[0]) if perto else (ALCANCE-8, 0., 0.); d = un(me(P, (-10., l*20., -13.)))
                    if gan: d = un((.54, -l*.84, .03)); P = so(P, (3.5, l*5.5, 0)) if perto else P
                    fim = me(P, ve(d, m['M'].no-.6)); e = -.10*math.sin(u/.16*math.pi) if u < .16 else ((u-.16)/.84)**2.2; pos = so(ve(m['p0'], 1-max(e, 0)), ve(fim, max(e, 0)))
                    if e < 0: pos = so(pos, (e*30, 0, 0))
                    if gan: pos = so(pos, ve((-2., l*20., 3.), math.sin(max(e, 0)*math.pi)))
                    q1 = s.vira(d, (.1, l*.75, .65) if gan else (0, l*.60, .80)); m['vel'] = max(m['vel']*.5, tam(me(pos, m['p']))/max(dt, .001)/100) if u < 1 else m['vel']; m['p'] = pos; m['q'] = mistura(m['q0'], q1, suave(min(1, u*1.15))); m['d'] = d; alv = suave(max(e, 0)); cot = alv if gan else .35*alv
                    if u >= 1:
                        m.update(fase=2, t=0., pf=pos, pegou=bool(perto)); vel = max(3., min(9., m['vel'] or 5.))
                        if perto:
                            mf = MASSA[tp]; cab = h[2] in ('head', 'neck_01', 'neck_02'); mt = 6.4 if cab else 32.; J = mf*vel*mt/(mf+mt); D = F*d[0]+Rr*d[1]+C_*d[2]; quem.leva(h[0], D, h[2], J, .5*mf*mt/(mf+mt)*vel*vel, tp); s.para = .035+.03*min(1, J/12); s.tranco.chuta(-7*d[0], 6*d[1], -4.); s.som('carne', min(1, .45+J/25), 1.18-.012*J if cab else .72); J > 14 and cab and s.som('osso', .35); s.ev.append(dict(onde=quem.onde, t=round(s.t, 3), tipo=tp, osso=h[2], vel=round(vel, 1), J=round(J, 1), ponto=[round(x, 1) for x in h[0].to_tuple()]))
                            U.log('SOCO: %s em %s, %.1f m/s, %.1f kg.m/s' % (tp, h[2], vel, J))
                        else: s.giro.chuta(-l*1.2)
                elif m['fase'] == 2:
                    a = .045 if m['pegou'] else .02; m['p'] = so(m['pf'], ve(m['d'], ((6. if m['tipo'] == 'cruzado' else 3.) if m['pegou'] else 4.5)*math.sin(min(1, m['t']/a)*1.57))); alv = 1.; cot = 1. if gan else .35
                    if m['t'] > a: m.update(fase=3, t=0., pf=m['p'], qf=m['q'])
                else:
                    u = min(1, m['t']/VOLTA[tp]); e = suave(u); m['p'] = so(so(ve(m['pf'], 1-e), ve(G, e)), (0, 0, -3.5*math.sin(u*math.pi))); m['q'] = mistura(m['qf'], Q, e); alv = 1-e; cot = (1. if gan else .35)*(1-e)
                    if u >= 1: m['fase'] = 0
            m['avanco'], m['cot'] = alv, cot
        # corpo: tomba um terço do olhar; o ombro de quem bate vai junto e o outro recua
        pitch = (vista.pitch+180) % 360-180; tomba = pitch*.35; Qc = U.MathLibrary.compose_rotators(U.Rotator(0, 0, -90), U.Rotator(pitch=tomba, yaw=vista.yaw, roll=0)); T = U.Transform(location=U.Vector(0, 0, 0), rotation=Qc); T.translation = olho-U.MathLibrary.transform_direction(T, U.Vector(*OLHO))
        for n in ('braco', 'roupa'): s.ar.a[n].set_actor_transform(T, False, True)
        a = math.radians(pitch-tomba); C = base((0, math.cos(a), math.sin(a)), (-1, 0, 0), (0, -math.sin(a), math.cos(a))); tr = s.tranco.x
        for l, m in s.m.items():
            M = m['M']; W = so(OLHO, qv(C, so(m['p'], (tr[0]*.12, tr[1]*.12, tr[2]*.12)))); gh = qm(qm(C, m['q']), M.QH); S = OMBRO[0 if l > 0 else 1]; x = 10.*m['avanco']-4.5*s.m[-l]['avanco']; S = so(S, (S[0]*(-.18)*m['avanco'], x, 3.*m['avanco'])); c = m['cot']
            M.solto = m['fase'] != 0; M.gmax = .45; M.braco(S, W, gh, (-l*(.35+1.1*c), -.15, -1.+.95*c), dt); M.gmax = 2.2; M.dedos(M.punho, gh)
    def camera(s): return (s.tranco.x[2]*.35, s.giro.x[0]*7.+s.tranco.x[1]*.25, s.tranco.x[1]*.5)      # graus: cima, lado, tomba
