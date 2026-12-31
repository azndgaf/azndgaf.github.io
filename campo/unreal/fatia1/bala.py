# A bala da V9 em quem está na frente. O raio sai do cano; o corpo é a pele medida (corpo_forma.json), não a cápsula da física: o furo sai onde a bala passou.
# Pele e pano se desenham sozinhos a partir de 8 números por tiro (bala_mat.py). Aqui: onde entrou e saiu, a reação, a queda, o furo na parede e a poça.
# Bala fura, não arremessa: quem cai, cai porque a perna falha. Só adulto.
import json, math, os, random
import unreal as U
import bala_mat, soco, mao
from sangue import bate
from arma_v9 import so, me, ve, pt, cr, tam, un, qm, qi
M = U.MathLibrary; FORMA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'corpo_forma.json'))); AC, AS = U.AngularConstraintMotion, U.AttachmentRule; mao.Maos.FORMA = FORMA; BARRA = mao.Maos.BARRA = dict(ELE_2=78.7, ELE_3=73.6)      # altura da barra da camiseta em repouso, medida na malha
GRUPO = lambda o: 'cabeca' if o == 'head' else 'braco'+o[-2:] if o[:5] in ('upper', 'lower', 'hand_') else 'perna'+o[-2:] if o[:4] in ('thig', 'calf', 'foot') else 'tronco'
SAI = dict(cabeca=.75, braco=.95, perna=.80, tronco=.55); PESO = 2.6*2.0      # kg·m/s da 9 mm, duas vezes o real
V = lambda p: U.Vector(*p)
def repouso(c, o):                                       # onde o osso fica na pose de repouso, no espaço da peça
    T = U.Transform(); n, i = o, c.get_bone_index(o)
    while i >= 0: T = M.compose_transforms(T, c.get_ref_pose_transform(i)); n = str(c.get_parent_bone(n)); i = c.get_bone_index(n) if n not in ('None', '') else -1
    return T
def raio(P, F, o, d):                                    # todos os triângulos que a reta corta: (distância, entrou?)
    R = []
    for a, b, c in F:
        A = P[a]; e1, e2 = me(P[b], A), me(P[c], A); h = cr(d, e2); k = pt(e1, h)
        if -1e-7 < k < 1e-7: continue
        s = me(o, A); u = pt(s, h)/k
        if u < 0 or u > 1: continue
        q = cr(s, e1); v = pt(d, q)/k
        if v < 0 or u+v > 1: continue
        t = pt(e2, q)/k
        if t > 0: R.append(t)
    return R
# até onde cada junta de gente vai, em graus a partir do corpo em pé de repouso: (pai, dobra mínima, dobra máxima, para o lado, torção). Dobra é em volta do eixo que atravessa o corpo de lado a lado
GENTE = {'thigh*': ('pelvis', -14., 108., 24., 24.), 'calf*': ('thigh*', -138., 0., 3., 7.), 'foot*': ('calf*', -34., 16., 9., 8.), 'ball*': ('foot*', -8., 38., 4., 4.), 'spine_02': ('pelvis', -34., 12., 14., 9.), 'spine_04': ('spine_02', -26., 10., 12., 16.), 'neck_01': ('spine_04', -22., 20., 16., 20.), 'head': ('neck_01', -22., 20., 16., 26.), 'lowerarm*': ('upperarm*', -4., 132., 4., 60.)}
PONTA = {'thigh*': 'calf*', 'calf*': 'foot*', 'foot*': 'ball*', 'lowerarm*': 'hand*'}
# formas que já nascem encostadas no ombro, no quadril e no pescoço: essas não batem entre si. Todo o resto bate
JUNTINHO = [('thigh_l', 'spine_02'), ('thigh_r', 'spine_02'), ('upperarm_l', 'spine_04'), ('upperarm_r', 'spine_04'), ('clavicle_l', 'clavicle_r'), ('clavicle_l', 'neck_01'), ('clavicle_r', 'neck_01'), ('clavicle_l', 'spine_02'), ('clavicle_r', 'spine_02'), ('head', 'spine_04'), ('head', 'clavicle_l'), ('head', 'clavicle_r'), ('upperarm_l', 'neck_01'), ('upperarm_r', 'neck_01'), ('pelvis', 'spine_04'), ('ball_l', 'calf_l'), ('ball_r', 'calf_r')]
gq = lambda T: T.rotation
class Ferido:                                            # o que a bala fez nesta pessoa
    def __init__(s, z, roupa):
        s.z = z; s.marcas = [None]*bala_mat.N; s.n = 0; s.tronco = s.pernas = 0; s.bracos = set(); s.cai = None; s.caido = None; s.morto = False; s.vida = 1.; s.poca = None; s.t = 0.; s.pinga = []; s.rep = {}; s.vk = 1.; s.baixo = {}; s.onde = {}; s.normais = {}; s.frente = {}; s.maos = mao.Maos(z); s.liga(roupa)
    def liga(s, roupa):                                  # as peles e os panos que recebem os números
        s.roupa = roupa; s.mi = [(m, 'Pele ') for m in s.z.carne.mi]
        for c in (s.z.b, roupa): s.mi += [(c.create_dynamic_material_instance(i), 'Pele ' if c is s.z.b else '') for i in range(c.get_num_materials()) if c.get_material(i)]
        s.encolhe(4.5); j = roupa.get_material(0); j and [j.set_scalar_parameter_value(n, v) for n, v in (('Recua', 4.5), ('Barra', BARRA[s.z.q]))]      # a pele e o jeans que ficam debaixo da camiseta recuam: nada fura o pano
        [s.escreve(i) for i in range(bala_mat.N) if s.marcas[i]]
    def encolhe(s, cm):                                  # caído, o ombro torce mais que a roupa: a pele coberta recua para não furar a camiseta
        [m.set_scalar_parameter_value('Pele SobPano', cm) for m, n in s.mi if n]
    def deita(s, agora, i=None):                         # o sangue corre para o chão de verdade: depois da queda, cada furo recebe onde é "para baixo" no osso dele
        for j in ([i] if i is not None else range(bala_mat.N)):
            if s.marcas[j]: W, r = s.osso(s.onde[j]); g = M.transform_direction(r, M.inverse_transform_direction(W, V((0., 0., -1.)))); s.baixo[j] = (g.x, g.y, g.z, agora); s.escreve(j)
    def escreve(s, i):
        A, B = s.marcas[i] or ((0,)*4, (0,)*4)
        for m, n in s.mi: m.set_vector_parameter_value('%sBalaP%d' % (n, i), U.LinearColor(*A)); m.set_vector_parameter_value('%sBalaD%d' % (n, i), U.LinearColor(*B)); m.set_vector_parameter_value('%sBalaG%d' % (n, i), U.LinearColor(*(s.baixo.get(i) or (0,)*4)))
    def osso(s, o):
        c = s.z.f if o in ('head', 'neck_01') else s.z.b
        if o not in s.rep: s.rep[o] = repouso(c, o)
        return c.get_socket_transform(o), s.rep[o]
    def corta(s, O, D):                                  # por onde a reta passa: lista de (entrada cm, saída cm, osso, ponto e direção em repouso)
        G = {}
        for o, (c, r, P, F) in FORMA.get(s.z.q, {}).items():
            W, R = s.osso(o); C = M.transform_location(W, M.inverse_transform_location(R, V(c))); w = C-O; k = w.dot(D)
            if k < -r or w.dot(w)-k*k > r*r: continue
            p = M.transform_location(R, M.inverse_transform_location(W, O)).to_tuple(); d = un(M.transform_direction(R, M.inverse_transform_direction(W, D)).to_tuple()); L = raio(P, F, p, d)
            for t in L: G.setdefault(GRUPO(o), []).append((t, o, p, d))
        S = []
        for g, L in G.items():
            L.sort(key=lambda x: x[0]); t, o, p, d = L[0]; fim = L[-1][0]
            if fim-t < .4:                               # só uma face cortada: raspou na emenda de duas partes, ou a saída caiu na emenda
                if any(abs(t-x[-1][0]) < 9 or abs(t-x[0][0]) < 9 for h, x in G.items() if h != g and x[-1][0]-x[0][0] > .4): continue
                fim = t+dict(cabeca=17., braco=8.5, perna=13., tronco=21.)[g.split('_')[0]]
            S.append((t, min(fim, t+(45. if g == 'tronco' else 26.)), o, so(p, ve(d, t)), d, g))
        return sorted(S, key=lambda x: x[0])
class Bala:
    def __init__(s, w):
        s.w = w; s.F = {}; s.furos = []; s.lascas = []; s.mf = U.load_asset('/Game/Gente/Ferida/M_furo_parede'); s.mp = U.load_asset('/Game/Gente/Ferida/M_sangue_poca'); s.ev = []
    agora = lambda s: U.GameplayStatics.get_time_seconds(s.w)
    def cuida(s, q, z, roupa):                           # a pessoa nova, ou a mesma com a peça trocada pelo motor
        f = s.F.get(q)
        if f is None: f = s.F[q] = Ferido(z, roupa); s.juntas(f, 'lowerarm*')
        elif f.z is not z: f.z = z; f.rep = {}; f.__dict__.pop('livres', None); s.juntas(f, 'lowerarm*'); f.liga(roupa); z.ferido = f; f.maos.zera(z); f.caido is not None and s.derruba(f, f.morto)
        z.ferido = f
    def parede(s, O, D, ate=2500.):
        for fino in (False, True):                       # parede sem colisão simples: vale a forma dela mesma
            h = bate(s.w, O, O+D*ate, fino)
            if h: return h[0], h[1], (h[0]-O).length()
    def atira(s, O, D):                                  # O: boca do cano; D: para onde ele aponta
        D = D.normal(); W = s.parede(O, D); fim = W[2] if W else 2500.; T = sorted(((c, q) for q, f in s.F.items() for c in f.corta(O, D) if c[0] < fim), key=lambda x: x[0][0]); parou = False; U.log('BALA: %s' % ([(q, c[2], round(c[0], 1), round(c[1]-c[0], 1)) for c, q in T] or 'ninguem'))
        for c, q in T:
            saiu = bool(os.environ.get('PANCADA_SOCO')) or random.random() < SAI[c[5].split('_')[0]]; s.fura(s.F[q], c, O, D, saiu); s.ev.append(dict(q=q, osso=c[2], saiu=saiu))
            if not saiu: parou = True; break
        U.log('BALA parede: %s, parou %s' % (W and [round(v) for v in W[0].to_tuple()+W[1].to_tuple()], parou))
        if W and not parou: s.furo(W[0], W[1], D)
        return T
    def furo(s, P, N, D):                                # cratera rasa e lasca que voa de volta
        cima = V((0, 0, 1)) if abs(N.z) < .9 else V((0, 1, 0)); g = M.make_rot_from_xz(N*-1., (cima*math.cos(random.random()*6)+N.cross(cima)*math.sin(random.random()*6)).normal()); a = U.GameplayStatics.spawn_decal_at_location(s.w, s.mf, U.Vector(4., 3.2, 3.2), P, g, 0.)
        if a: a.set_fade_screen_size(.0003); a.create_dynamic_material_instance().set_scalar_parameter_value('Semente', random.random()*50); s.furos.append(a)
        if len(s.furos) > 40: s.furos.pop(0).destroy_component(None)
        z = next(iter(s.F.values()), None)
        if z: r = lambda k: random.uniform(-k, k); [s.lascas.append([P+N*.6, N*random.uniform(60, 190)+U.Vector(r(75), r(75), r(60)+30), 0., random.uniform(.18, .5)]) for _ in range(6)]; s.mostra()
    def mostra(s):                                       # as lascas: seis bolinhas tortas de reboco, criadas uma vez só
        if hasattr(s, 'pecas'): return
        ator = next(iter(s.F.values())).z.a; s.pecas = []; bola = U.load_asset('/Engine/BasicShapes/Cube'); mat = U.load_asset('/Game/GenteTeste/MI_cinza')
        for _ in range(12): c = ator.call_method('AddComponentByClass', args=(U.StaticMeshComponent, True, U.Transform(), False)); c.set_mobility(U.ComponentMobility.MOVABLE); c.set_static_mesh(bola); mat and c.set_material(0, mat); c.set_collision_enabled(U.CollisionEnabled.NO_COLLISION); c.set_cast_shadow(False); c.set_visibility(False, False); s.pecas.append(c)
    def fura(s, f, c, O, D, saiu):
        z, (t0, t1, o, p, d, g) = f.z, c; i = f.n % bala_mat.N; f.n += 1; f.baixo.pop(i, None); f.onde[i] = o; f.normais[i] = mao.normal(FORMA[z.q], o, p, d); f.frente[i] = False; f.marcas[i] = ((*p, s.agora()), (*ve(d, t1-t0), (1. if saiu else 0.)+random.uniform(.05, .85))); f.caido is not None and f.caido > 1.3 and f.deita(s.agora(), i); f.escreve(i); E, X = O+D*t0, O+D*t1; r = lambda k: random.uniform(-k, k)
        # respingo: pouco para trás, leque fino e curto para o lado da saída
        for _ in range(2): z.sg.gota(E-D*1., D*-random.uniform(40, 120)+U.Vector(r(45), r(45), r(40)+15), random.uniform(.10, .18))
        if saiu:
            for _ in range(9): z.sg.gota(X+D*1., D*random.uniform(160, 620)+U.Vector(r(110), r(110), r(90)+20), random.uniform(.10, .30))
        k = soco.SOM['carne']; som = U.load_asset(random.choice(k)); som and U.GameplayStatics.play_sound2d(s.w, som, .55, random.uniform(.72, .82))
        f.t = 0.; f.pinga.append([o, M.inverse_transform_location(z.b.get_socket_transform(o) if o not in ('head', 'neck_01') else z.f.get_socket_transform(o), E), .6, 0]); z.levou += PESO; g != 'cabeca' and z.doi(1e6)
        if f.caido is not None: z.b.add_impulse_at_location(D*(PESO*100.), E, o if o in z.ossos else 'spine_04'); s.fim(f, g, o); return
        z.acorda(); alvo = o if o in z.ossos and o[:5] not in ('thigh', 'calf_', 'foot_', 'pelvi') else 'spine_01'; z.b.add_impulse_at_location(D*(PESO*100.*(.55 if g == 'cabeca' else 1.)), E, alvo); s.fim(f, g, o)
    def fim(s, f, g, o):                                 # o que cada lugar faz com a pessoa. Regra de jogo, não medicina
        z = f.z; l = g[-2:]; R = random.uniform
        if g == 'cabeca': f.morto = True; f.cai = 0. if f.caido is None else None; f.caido is not None and s.apaga(f); return
        if f.caido is not None:
            if g == 'tronco': f.tronco += 1; f.fica = min(f.fica, R(1.5, 5.))
            return
        antes = f.cai
        if o == 'neck_01': f.tronco += 2; f.modo = 'n'; f.cai = R(2.5, 5.)
        elif g == 'tronco':
            f.tronco += 1; f.modo = 'b' if o in ('pelvis', 'spine_01', 'spine_02') else 'c'; f.cai = R(9., 15.) if f.tronco == 1 else R(2.2, 4.5) if f.tronco == 2 else .25
        elif g[:5] == 'perna': f.pernas += 1; f.modo = 'p'+l[1]; f.cai = R(12., 21.) if f.pernas == 1 else .12
        else: f.bracos.add(l); z.fraco = set(f.bracos); f.modo = 'a'+l[1]; f.cai = None if len(f.bracos) < 2 and antes is None else R(9., 18.)
        if antes is not None: f.cai = min(antes, f.cai if f.cai is not None else antes)
        z.vai = (.22, f.modo); f.tonto = 0.; f.maos.escolhe((f.n-1) % bala_mat.N); z.nuca = 1.; z.musculo(f.vk, 1.)
    def derruba(s, f, morto):                            # o corpo inteiro vira física: a perna falha e ele cai do jeito dele
        z = f.z; b = z.b; f.caido = 0.; f.fica = random.uniform(25., 60.) if not morto else 0.; U.log('BALA: %s cai %s' % (z.q, 'morto' if morto else 'vivo')); z.vai = None
        b.set_collision_response_to_channel(U.CollisionChannel.ECC_WORLD_DYNAMIC, U.CollisionResponseType.ECR_BLOCK)
        z.solta_braco(False); f.encolhe(4.5); [(c.set_angular_swing1_limit(AC.ACM_LIMITED, 8.), c.set_angular_swing2_limit(AC.ACM_LIMITED, 8.), c.set_angular_twist_limit(AC.ACM_LIMITED, 6.)) for c in (z.J['clavicle_l'], z.J['clavicle_r'])]; s.juntas(f); b.set_collision_response_to_channel(U.CollisionChannel.ECC_PHYSICS_BODY, U.CollisionResponseType.ECR_BLOCK); b.set_all_bodies_below_simulate_physics('pelvis', True, True); b.set_all_bodies_below_physics_blend_weight('pelvis', 1., False, True); b.set_enable_gravity(True); z.peso = 1.; r = f.roupa.get_owner(); r.set_actor_transform(b.get_world_transform(), False, True); r.attach_to_component(b, 'None', AS.KEEP_WORLD, AS.KEEP_WORLD, AS.KEEP_WORLD, False)      # a roupa desce junto: a peça do corpo anda com o quadril
        for i in range(bala_mat.N): f.marcas[i] and (f.baixo.__setitem__(i, (0., 0., 0., s.agora()+1.3)), f.escreve(i))      # caindo: o fio de pé para onde está
        f.vk = 0. if morto else .40; z.musculo(f.vk, 1.); [b.set_all_physics_linear_velocity(U.Vector(0, 0, -8), True)]
    def eixos(s, f, o):                                  # comprimento do osso, lado e eixo da dobra, no corpo em repouso
        l = o[-2:] if o[-2:] in ('_l', '_r') else ''; k = o.replace(l, '*') if l else o; pai, a, b, lado, torce = GENTE[k]; pai = pai.replace('*', l); P = lambda n: f.osso(n)[1].translation.to_tuple(); p = P(o)
        d = un(me(P(PONTA[k].replace('*', l)), p)) if k in PONTA else un(me(p, P(pai))) if k != 'ball*' else (0., 1., 0.); h = (1., 0., 0.); r0 = 0.
        if k == 'foot*': d = (0., 0., -1.)
        if k == 'lowerarm*': u = un(me(p, P(pai))); h = un(cr(u, d)); r0 = math.degrees(math.acos(max(-1, min(1, pt(u, d)))))      # o cotovelo já nasce um pouco dobrado
        h = un(me(h, ve(d, pt(h, d)))); return pai, d, cr(h, d), h, a-r0*(k == 'lowerarm*'), b-r0*(k == 'lowerarm*'), lado, torce
    def juntas(s, f, so=None):
        z = f.z; F1, F2 = U.ConstraintFrame.FRAME1, U.ConstraintFrame.FRAME2; K = AC.ACM_LIMITED
        for o, c in z.J.items():
            k = o.replace('_l', '*').replace('_r', '*') if o[-2:] in ('_l', '_r') else o
            if k in GENTE and (so is None or k == so):
                pai, d, y, h, a, b, lado, torce = s.eixos(f, o); meio = (a+b)/2; g = lambda v: M.rotate_angle_axis(V(v), meio, V(h)); I = lambda n, v: M.inverse_transform_direction(f.osso(n)[1], v)
                c.set_constraint_reference_orientation(F1, I(o, V(d)), I(o, V(y))); c.set_constraint_reference_orientation(F2, I(pai, g(d)), I(pai, g(y))); c.set_angular_swing1_limit(K, (b-a)/2); c.set_angular_swing2_limit(K, lado); c.set_angular_twist_limit(K, torce)
        if so is None and not hasattr(f, 'livres'):
            f.livres = []
            for a, b in JUNTINHO:
                c = z.a.call_method('AddComponentByClass', args=(U.PhysicsConstraintComponent, True, U.Transform(location=z.b.get_socket_location(a)), False)); LF = U.LinearConstraintMotion.LCM_FREE; c.set_linear_x_limit(LF, 0.); c.set_linear_y_limit(LF, 0.); c.set_linear_z_limit(LF, 0.); c.set_angular_swing1_limit(AC.ACM_FREE, 0.); c.set_angular_swing2_limit(AC.ACM_FREE, 0.); c.set_angular_twist_limit(AC.ACM_FREE, 0.); c.set_disable_collision(True); c.set_constrained_components(z.b, a, z.b, b); f.livres.append(c)
    def angulos(s, f):                                   # quanto cada junta está dobrada agora: (dobra, lado, torção), e quanto passou do limite humano
        R = {}; Q = lambda t: (lambda q: (q.x, q.y, q.z, q.w))(t.rotation)
        for o in f.z.J:
            k = o.replace('_l', '*').replace('_r', '*') if o[-2:] in ('_l', '_r') else o
            if k not in GENTE: continue
            pai, d, y, h, a, b, lado, torce = s.eixos(f, o); D = [qm(Q(W), qi(Q(r))) for W, r in (f.osso(pai), f.osso(o))]; q = qm(qi(D[0]), D[1]); c = pt(q[:3], d); n = math.hypot(c, q[3]) or 1.; tw = tuple(ve(d, c/n))+(q[3]/n,); gt = (math.degrees(2*math.atan2(c, q[3]))+180) % 360-180; q = qm(q, qi(tw)); q = q if q[3] >= 0 else tuple(-x for x in q); n = math.sqrt(sum(x*x for x in q[:3])); g = math.degrees(2*math.atan2(n, q[3])); e = ve(q[:3], g/n) if n > 1e-6 else (0., 0., 0.); m = (pt(e, h), pt(e, y), gt);      # primeiro separa o giro em volta do osso, como a junta faz
            R[o] = (m, max(a-m[0], m[0]-b, abs(m[1])-lado, abs(m[2])-torce))
        return R
    def apaga(s, f): f.maos.larga(); f.morto = True; f.vk = 0.; f.z.musculo(0., 1.); f.z.b.set_play_rate(0.); f.z.f.play_animation(soco.pega('/Game/Gente/Anima/AS_%s_apagado' % f.z.q), True)      # quem morreu não pisca nem respira: olho meio aberto, queixo solto
    def passo(s, dt):
        for q, f in s.F.items():
            z = f.z; f.t += dt; f.maos.passo(dt)
            for x in f.pinga:                            # goteja da ferida: rápido no começo, depois rareia
                x[2] -= dt
                if x[2] <= 0 and x[3] < 26:
                    x[3] += 1; x[2] = (.35+x[3]*.11)*random.uniform(.6, 1.5); c = z.f if x[0] in ('head', 'neck_01') else z.b; P = M.transform_location(c.get_socket_transform(x[0]), x[1])
                    if f.caido is None and (GRUPO(x[0]) != 'tronco' or x[3] > 8): z.sg.gota(P+U.Vector(random.uniform(-1, 1), random.uniform(-1, 1), -2.), U.Vector(random.uniform(-9, 9), random.uniform(-9, 9), 0), random.uniform(.30, .45))
            if f.cai is not None and f.caido is None:
                f.cai -= dt
                if f.cai <= 0: s.derruba(f, f.morto)
                elif f.cai < 3.:                          # tonto: perde a força e balança antes de cair
                    f.tonto = getattr(f, 'tonto', 0.)-dt
                    if f.tonto <= 0: f.tonto = .5; f.vk = max(.45, .45+.18*f.cai); z.acorda(); z.musculo(f.vk, 1.); a = f.cai*2.4; z.b.add_impulse(U.Vector(math.cos(a), .6*math.sin(a), 0)*140., 'spine_04', False)
            if f.caido is not None:
                antes_ = f.caido; f.caido += dt; z.peso = 1.
                if antes_ < 1.3 <= f.caido: f.deita(s.agora())
                if not f.morto:
                    k = .40*max(.18, 1-f.caido/2.2)
                    if abs(k-f.vk) > .05: f.vk = k; z.musculo(k, 1.)
                    f.fica -= dt
                    if f.fica <= 0: U.log('BALA: %s apagou' % q); s.apaga(f)
                elif f.vk > 0: s.apaga(f)
                s.empoca(f, dt)
                if os.environ.get('PANCADA_SOCO') and f.caido < 6:      # prova: a pior dobra de cada junta na queda inteira
                    for o, (m, p) in s.angulos(f).items():
                        v = f.__dict__.setdefault('pior', {}); p > v.get(o, (-99,))[0] and v.__setitem__(o, (round(p, 1), round(f.caido, 2), [round(x) for x in m]))
                    f.vel = max(getattr(f, 'vel', 0.), max(z.b.get_physics_linear_velocity(n).length() for n in ('pelvis', 'head', 'foot_l', 'foot_r', 'hand_l', 'hand_r')))
        for l in s.lascas: l[2] += dt; l[1] = l[1]+U.Vector(0, 0, -981*dt); l[0] = l[0]+l[1]*dt
        s.lascas = [l for l in s.lascas if l[2] < 1.2 and l[0].z > .3][-12:]
        for i, c in enumerate(getattr(s, 'pecas', [])):
            if i < len(s.lascas): l = s.lascas[i]; k = l[3]/100; c.set_world_transform(U.Transform(location=l[0], rotation=U.Rotator(l[2]*900, l[2]*700, 0), scale=U.Vector(k, k*.7, k*.5)), False, True); c.set_visibility(True, False)
            elif c.is_visible(): c.set_visibility(False, False)
    def empoca(s, f, dt):                                # a poça nasce embaixo da ferida e cresce por um minuto
        if f.caido < 1.6: return
        if f.poca is None:
            x = f.pinga[-1]; z = f.z; c = z.f if x[0] in ('head', 'neck_01') else z.b; P = M.transform_location(c.get_socket_transform(x[0]), x[1]); h = s.parede(P+U.Vector(0, 0, 3), U.Vector(0, 0, -1), 200.)
            if not h: f.caido = 0.; return
            a = U.GameplayStatics.spawn_decal_at_location(s.w, s.mp, U.Vector(3., 2., 2.), h[0], M.make_rot_from_xz(U.Vector(0, 0, -1), U.Vector(math.cos(f.n), math.sin(f.n), 0)), 0.); a.set_fade_screen_size(.0003); a.create_dynamic_material_instance().set_scalar_parameter_value('Semente', random.random()*50); f.poca = [a, 0., 0.]
        a = f.poca; a[1] += dt; a[2] -= dt
        if a[2] <= 0 and a[1] < 70: a[2] = .1; r = 2.+(24. if f.morto or f.tronco else 13.)*(1-math.exp(-a[1]/15.)); a[0].set_editor_property('decal_size', U.Vector(3., r, r*1.22))
    def limpa(s):
        for a in s.furos: a.destroy_component(None)
        for f in s.F.values(): f.maos.fim(); f.z.guia = set(); f.poca and f.poca[0].destroy_component(None)
        s.furos = []; s.F = {}
