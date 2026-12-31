# A mão que vai ao furo. O braço inteiro é resolvido por conta (ombro, cotovelo e punho): o cotovelo aponta para onde a tabela da Direção manda (mao_na_ferida.json),
# três cápsulas do tamanho do corpo de cada um empurram o braço para fora do tronco, e dois guias de física levam punho e cotovelo até lá. Mão perto é aceitável; braço dentro do corpo não.
import json, math, os, random
import unreal as U
from arma_v9 import me, ve, pt, cr, tam, un, so
M = U.MathLibrary; V = lambda p: U.Vector(*p); ESPERA, LEVA = .24, .32      # segundos: ninguém reage antes; quanto a mão leva para chegar
sv = lambda t: 0. if t <= 0 else 1. if t >= 1 else t*t*(3-2*t); tp = lambda v: (v.x, v.y, v.z)
def normal(forma, o, p, d):                              # para fora da pele no ponto p do repouso, tirada do triângulo mais perto
    c, r, P, F = forma[o]; m = min(F, key=lambda t: sum((sum(P[i][k] for i in t)/3-p[k])**2 for k in range(3))); n = un(cr(me(P[m[1]], P[m[0]]), me(P[m[2]], P[m[0]]))); n = n if pt(n, d) < 0 else ve(n, -1); return un(so(n, ve(d, -.35)))
TAB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mao_na_ferida.json'), encoding='utf8'))
# onde fica cada linha da tabela no corpo da Direção: lado e altura em metros, 1 frente, 0 flanco, -1 costas
LUGAR = {'peito, lado esquerdo': (.07, 1.29, 1), 'peito, meio': (0, 1.24, 1), 'barriga, meio': (0, 1.03, 1), 'barriga, lado esquerdo': (.09, 1.05, 1), 'flanco esquerdo': (.16, 1.08, 0), 'ombro esquerdo': (.14, 1.385, 1), 'pescoço': (.03, 1.475, 1), 'quadril esquerdo': (.12, .93, 1), 'testa': (0, 1.64, 1), 'costas, lado esquerdo': (.09, 1.2, -1)}
PANO = dict(head=.2, neck_01=.2, lowerarm_l=.2, lowerarm_r=.2, hand_l=.2, hand_r=.2, pelvis=4.2, spine_01=3.4, spine_02=2.8, spine_03=1.8, thigh_l=1.6, thigh_r=1.6)      # quanto a roupa fica longe da pele em cada parte, em cm
MAX_DOB = .97; DBG = bool(os.environ.get('MAODBG')); RAPIDO = 360.                             # quanto o braço pode esticar; cm por segundo que o alvo anda, no máximo
def capsulas(forma):                                     # peito, barriga e bacia: um cilindro deitado em cada, medido na pele (85% dos pontos dentro)
    C = []
    for o, L in (('spine_04', ('spine_03', 'spine_04', 'spine_05')), ('spine_02', ('spine_01', 'spine_02')), ('pelvis', ('pelvis',))):
        P = [p for n in L if n in forma for p in forma[n][2]]; q = lambda v, k: sorted(v)[int(k*(len(v)-1))]; m = [p for p in P if abs(p[0]) < 9]; a, b = q([p[1] for p in m], .10), q([p[1] for p in m], .85); r = (b-a)/2*.95; w = max(1., q([abs(p[0]) for p in P], .90)-r); z = (q([p[2] for p in P], .1)+q([p[2] for p in P], .9))/2; C.append((o, (-w, (a+b)/2, z), (w, (a+b)/2, z), r, dict(spine_04=0., spine_02=.6, pelvis=3.)[o]))
    return C
def fora(C, p, rp, teto=99., rumo=None):                            # empurra um ponto para fora das cápsulas, com 1 cm de folga
    for A, B, r, roupa in C:
        r += roupa; e = me(B, A); k = max(0., min(1., pt(me(p, A), e)/pt(e, e))); d = me(p, so(A, ve(e, k))); t = tam(d); f = r+rp+1.-t
        if f > 0: p = so(p, ve(un(d) if rumo is None else un(so(un(d), ve(rumo, 1.5))), min(f, teto)))
    return p
def dentro(C, p):                                        # quanto o osso está para dentro da pele, em cm
    return max(r+2.-tam(me(p, so(A, ve(me(B, A), max(0., min(1., pt(me(p, A), me(B, A))/pt(me(B, A), me(B, A)))))))) for A, B, r, _ in C)
class Maos:
    def __init__(s, z): s.z = z; s.zera(z)
    def zera(s, z): s.z = z; s.g = {}; s.vai = {}; s.al = {}; s.incl = 0.; s.caps = None; s.tb = {}
    def palma(s, l):                                     # centro da palma, para onde os dedos apontam, para onde a palma olha: medidos na mão de verdade
        b = s.z.b; q = lambda n: tp(b.get_socket_location(n+l)); h, m = q('hand'), q('middle_01'); f = un(me(m, h)); lado = me(q('index_01'), q('pinky_01')); n = cr(f, lado); n = un(ve(n, -1 if l == '_l' else 1)); return so(ve(so(h, m), .5), ve(n, 1.3)), f, n
    def ferida(s, i):                                    # onde o furo está agora, e a normal da pele ali
        f = s.z.ferido; W, R = f.osso(f.onde[i]); m = f.marcas[i]; p, d = m[0][:3], m[1][:3]; n = f.normais[i]
        if f.frente.get(i): p = so(p, d)                 # entrou por trás: a mão aperta a saída
        elif f.onde[i][:5] in ('spine', 'pelvi') and n[1] < -.35: x = 1. if p[0] >= 0 else -1.; p = (x*15., 0., p[2]); n = (x, 0., 0.)      # ficou nas costas: a mão para no lado, sem forçar
        elif f.onde[i][:5] in ('thigh', 'pelvi'): n = un(so(n, ve(un(d), -1.6)))      # no quadril e na coxa a mão chega pelo lado do tiro, nunca por trás
        lv = lambda v, g: g(W, (M.inverse_transform_location if g == M.transform_location else M.inverse_transform_direction)(R, V(v))); return tp(lv(p, M.transform_location)), un(tp(lv(n, M.transform_direction)))
    def mundo(s, o):                                     # do corpo em repouso para o mundo de agora, pelo osso o
        W, R = s.z.ferido.osso(o); return (lambda v: tp(M.transform_location(W, M.inverse_transform_location(R, V(v))))), (lambda v: tp(M.transform_direction(W, M.inverse_transform_direction(R, V(v))))), (lambda v: tp(M.transform_location(R, M.inverse_transform_location(W, V(v)))))
    def linhas(s, P, N):                                 # as linhas da tabela, da mais perto do furo para a mais longe: (distância, mão, direções)
        f = s.z.ferido; _, _, volta = s.mundo('spine_04'); p = volta(P); A = f.osso('pelvis')[1].translation.z; B = f.osso('neck_01')[1].translation.z; W, R = f.osso('spine_04'); n = tp(M.transform_direction(R, M.inverse_transform_direction(W, V(N)))); L = []
        for t in TAB:
            if t['onde'] not in LUGAR: continue
            x, y, fr = LUGAR[t['onde']]; y = A+(B-A)*(y-.949)/.495
            for m in (1, -1): L.append((math.hypot(p[0]-x*100*m, p[2]-y)+11*abs(fr-max(-1, min(1, n[1]*1.3))), '_l' if (t['mao'] == 'esquerda') == (m > 0) else '_r', t))
        return sorted(L, key=lambda x: x[0])
    def escolhe(s, i):                                   # uma mão por ferida: a da linha mais perto que esteja livre
        f = s.z.ferido; o = f.onde[i]; P, N = s.ferida(i)
        for l in list(s.vai):
            if l in f.bracos: s.larga(l)
        if any(tam(me(P, s.ferida(v['i'])[0])) < 22. for v in s.vai.values()): return      # a mesma mão já cobre
        pode = [l for l in ('_l', '_r') if l not in f.bracos and not (o[:5] in ('upper', 'lower', 'hand_', 'clavi') and o[-2:] == l)]
        if not pode: return
        if o[:5] in ('thigh', 'calf_', 'foot_') and o[-2:] in pode: pode.sort(key=lambda l: l != o[-2:]); ordem = pode
        else: ordem = [l for d, l, t in s.linhas(P, N) if l in pode]
        grave = lambda k: dict(spin=3, pelv=3, neck=4, thig=2, calf=2, foot=1).get(f.onde[k][:4], 1); livre = [l for l in ordem if l not in s.vai]; a = livre[0] if livre else min(pode, key=lambda l: grave(s.vai[l]['i']))
        if not livre and grave(s.vai[a]['i']) > grave(i): return      # sem mão livre, larga o menos grave
        s.vai[a] = dict(i=i, t=random.uniform(-.06, .06), por=0)
    def larga(s, l=None):
        for k in ([l, 'c'+l] if l else list(s.g)):
            g = s.g.pop(k, None); s.al.pop(k, None)
            if g:
                try: g.release_component(); g.call_method('K2_DestroyComponent', args=(s.z.a,))
                except Exception: pass
        if l: s.vai.pop(l, None)
        else: s.vai = {}; s.incl = 0.
        if s.z.guia: s.z.guia = set(s.g); f = s.z.ferido; f and f.caido is None and s.z.musculo(f.vk, 1.)
    def fim(s):
        s.larga(); [a.destroy_component(None) for L in getattr(s, 'sujas', {}).values() for a in L]; s.sujas = {}
    def guia(s, k, osso, lin, ang=None):
        b = s.z.b; g = s.z.a.call_method('AddComponentByClass', args=(U.PhysicsHandleComponent, False, U.Transform(), False)); T = b.get_socket_transform(osso); g.set_linear_stiffness(lin); g.set_linear_damping(lin**.5*4.6); g.set_interpolation_speed(60.); s.g[k] = g; s.al[k] = tp(T.translation)
        if ang: g.set_angular_stiffness(ang); g.set_angular_damping(ang**.5*5.); g.grab_component_at_location_with_rotation(b, osso, T.translation, T.rotation.rotator())
        else: g.grab_component_at_location(b, osso, T.translation)
        return g
    def pega(s, l):                                      # ombro, antebraço e punho de gente: quem torce é o antebraço, não o punho
        K = U.AngularConstraintMotion.ACM_LIMITED; J = s.z.J
        for o, a, c, t in (('clavicle', 22., 20., None), ('upperarm', 125., 110., 95.), ('lowerarm', None, None, 95.), ('hand', 62., 50., 24.)):
            j = J[o+l]; a and j.set_angular_swing1_limit(K, a); c and j.set_angular_swing2_limit(K, c); t and j.set_angular_twist_limit(K, t)
        s.guia(l, 'hand'+l, 9000., 3500.); s.guia('c'+l, 'lowerarm'+l, 5200.); s.z.guia = set(s.g) | s.z.ferido.bracos; s.z.musculo(s.z.ferido.vk, 1.)
    def poe(s, k, alvo, dt, giro=None):                  # o alvo nunca pula
        d = me(alvo, s.al[k]); t = tam(d); p = s.al[k] = so(s.al[k], ve(d, min(1., RAPIDO*dt/max(t, 1e-3)))); s.g[k].set_target_location_and_rotation(V(p), giro) if giro is not None else s.g[k].set_target_location(V(p))
    def suja(s, l, P, N, D):                             # sangue na palma: fica na mão mesmo depois que ela solta
        s.sujas = getattr(s, 'sujas', {})
        if l in s.sujas: return
        for k, (dd, r) in enumerate(((0., 4.6), (6.5, 3.4))):
            a = U.GameplayStatics.spawn_decal_at_location(s.z.w, U.load_asset('/Game/Gente/Ferida/M_sangue_pano'), U.Vector(2.6, r, r*1.15), P+D*dd, M.make_rot_from_xz(N*-1., D), 0.); K = U.AttachmentRule.KEEP_WORLD; a.attach_to_component(s.z.b, 'hand'+l, K, K, K, False); a.set_fade_screen_size(.0004); a.create_dynamic_material_instance().set_scalar_parameter_value('Semente', random.random()*50); s.sujas.setdefault(l, []).append(a)
    def passo(s, dt):
        z = s.z; f = z.ferido
        if not (s.vai or f.bracos) or f.morto or f.caido is not None: s.g and s.larga(); return
        if s.caps is None: s.caps = capsulas(s.FORMA[z.q])
        b = z.b; C = []; so_ = lambda n: tp(b.get_socket_location(n)); falta = None
        for o, A, B, r, ro in s.caps: lo = s.mundo(o)[0]; C.append((lo(A), lo(B), r, ro))
        for l in f.bracos:                               # o braço ferido pende na frente do quadril, por fora do corpo
            s.tb[l] = s.tb.get(l, 0.)+dt
            if s.tb[l] < .15: continue
            dirw = lambda v: tp(M.transform_direction(z.a.get_actor_transform(), V(v))); la = 1. if l == '_l' else -1.; S = so_('upperarm'+l); a_ = tam(me(so_('lowerarm'+l), S)); W = fora(C, so(S, dirw((la*8., 15., -46.))), 5., 99., dirw((la*.5, 1., 0.)))
            if any(f.onde.get(i, '')[:5] in ('lower', 'hand_') and f.onde[i][-2:] == l for i in f.onde): W = fora(C, so(ve(so(C[1][0], C[1][1]), .5), dirw((la*4., 34., 4.))), 5., 99., dirw((0., 1., 0.)))      # ferido no antebraço: ele traz o braço para a frente da barriga, onde a outra mão alcança
            E = fora(C, so(S, dirw((la*a_*.26, a_*.05, -a_*.96))), 5.5)
            if 'p'+l not in s.g: s.guia('p'+l, 'hand'+l, 1400.); s.guia('q'+l, 'lowerarm'+l, 2600.); z.guia = set(s.g) | {l}; z.musculo(f.vk, 1.)
            s.poe('p'+l, W, dt*.25); s.poe('q'+l, E, dt*.25)
        for l, v in list(s.vai.items()):
            v['t'] += dt
            if v['t'] < ESPERA: continue
            P, N = s.ferida(v['i']); o = f.onde[v['i']]; perna = o[:4] in ('calf', 'foot', 'thig'); pano = PANO.get(o, 1.2) if not perna or f.marcas[v['i']][0][2] < s.BARRA[z.q]-2 else 5.; Q = so(P, ve(N, pano)); c, d, n = s.palma(l)
            if 'tab' not in v: v['tab'] = ([x for x in s.linhas(P, N) if x[1] == l and (o[:5] not in ('lower', 'hand_') or x[2]['onde'] == 'barriga, meio')]*2)[:2]
            (d1, _, t1), (d2, _, t2) = v['tab']; k2 = d1/max(d1+d2, 1e-3); dirw = s.mundo('spine_04')[1]; la = 1. if l == '_l' else -1.; D = lambda nome: dirw(un([(t1[nome][i]*(1-k2)+t2[nome][i]*k2)*(la if i == 0 else 1.) for i in (0, 2, 1)]))
            polo, dd, pal = D('cotovelo_para'), D('dedos_para'), D('palma_contra')
            pal = un(so(ve(N, -1.), ve(pal, .5))) if o[:5] in ('spine', 'pelvi') else ve(N, -1.)
            if perna or o[:5] in ('lower', 'hand_'): el = so_('lowerarm'+l); dd = me(Q, el)
            dd = un(me(dd, ve(pal, pt(dd, pal))))
            if 'de' not in v: v['de'] = M.make_relative_transform(b.get_socket_transform('hand'+l), b.get_socket_transform('spine_04')); l in s.g or s.pega(l)
            H = b.get_socket_transform('hand'+l); T = M.compose_transforms(M.make_relative_transform(H, U.Transform(location=V(c), rotation=M.make_rot_from_xz(V(d), V(n)))), U.Transform(location=V(Q), rotation=M.make_rot_from_xz(V(dd), V(pal))))
            k = sv((v['t']-ESPERA)/LEVA)
            if k < 1.: T = M.t_lerp(M.compose_transforms(v['de'], b.get_socket_transform('spine_04')), T, k); T.translation = T.translation+V(ve(N, 9.*math.sin(math.pi*k)))
            else:                                        # aperta, treme de 2 a 4 mm, e sai suja
                t_ = v['t']; T.translation = T.translation+V((.16*math.sin(t_*61), .14*math.sin(t_*53+1), .15*math.sin(t_*47+2)))+V(ve(N, -.25*max(0., math.sin(t_*2.6))))
                if t_ > 1.3 and v.get('erro', 9) < 4.: s.suja(l, V(c), V(n), V(d))
            S, E0, W0 = so_('upperarm'+l), so_('lowerarm'+l), so_('hand'+l); a, c_ = tam(me(E0, S)), tam(me(W0, E0)); W = (fora(C, tp(T.translation), 2.4, 2.5) if o[:5] not in ('thigh', 'pelvi') else fora(C+[(so(C[1][0], (0., 0., -h_)), so(C[1][1], (0., 0., -h_)), C[1][2], 1.5) for h_ in (9., 18.)], tp(T.translation), 3., 99., N)); e = me(W, S); L = tam(e)
            if L > (a+c_)*MAX_DOB: falta = (un(e), L-(a+c_)*MAX_DOB) if k >= 1. and L-(a+c_)*MAX_DOB > 1.5 else falta; W = fora(C, so(S, ve(un(e), (a+c_)*MAX_DOB)), 3.5, 99., N); W = so(S, ve(un(me(W, S)), min(tam(me(W, S)), (a+c_)*MAX_DOB)))      # não alcança: o tronco inclina, e a mão para no caminho
            def dobra(polo):
                e = me(W, S); L = max(1., tam(e)); e = un(e); x = (a*a-c_*c_+L*L)/(2*L); p = un(me(polo, ve(e, pt(polo, e)))); return so(so(S, ve(e, x)), ve(p, math.sqrt(max(0., a*a-x*x))))
            E = dobra(polo); m = ve(so(E, W), .5); E1 = fora(C, E, 4.7); E1 = so(E1, ve(me(fora(C, m, 4.0), m), 2.)); E = dobra(me(E1, ve(so(S, W), .5))) if tam(me(E1, E)) > .05 else E
            if DBG: loc = lambda p: [round(x) for x in tp(M.inverse_transform_location(z.a.get_actor_transform(), V(p)))]; v['dbg'] = 'furo %s N %s palma %s alvo %s punho %s ombro %s cot %s real %s est %.2f' % (loc(P), [round(x, 1) for x in N], loc(c), loc(W), loc(W0), loc(S), loc(E), loc(E0), L/(a+c_))
            s.poe(l, W, dt, T.rotation.rotator()); s.poe('c'+l, so(ve(E0, 1.-k), ve(E, k)), dt); v['erro'] = tam(me(c, Q)); v['na_pele'] = tam(me(me(c, P), ve(N, pt(me(c, P), N)))); v['dentro'] = max(dentro(C, E0), dentro(C, ve(so(E0, W0), .5))); v['cot'] = tam(me(E, E0))
        s.inclina(falta, dt)
    def inclina(s, falta, dt):                           # até 16 cm no peito, perto de 25 graus
        alvo = min(12., falta[1]*1.2+s.incl) if falta else s.incl if any(v.get('erro', 0) > 3. for v in s.vai.values()) else max(0., s.incl-6*dt); s.incl += max(-20*dt, min(30*dt, alvo-s.incl)); p = tp(s.z.b.get_socket_location('spine_04'))
        if falta and s.incl > .5 and 'tr' not in s.g: s.base = p; s.guia('tr', 'spine_04', 2600.)
        if 'tr' in s.g:
            if falta: s.rumo = falta[0]
            s.poe('tr', so(s.base, ve(s.rumo, s.incl)), dt)
