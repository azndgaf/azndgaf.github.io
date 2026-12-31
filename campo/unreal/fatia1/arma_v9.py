# A V9 na mão dele, em primeira pessoa. Pegada: poses.json da Direção (juntas no espaço da arma), encaixada nos ossos do MetaHuman: a mão entra pelos nós, cada dedo mira a junta certa.
# Cotovelo: gira em volta da linha ombro-punho até o antebraço torcer pouco e o punho não quebrar. Coice: molas, cada tiro sai diferente. Nada de animação pronta.
# Conta em cm, eixos da Unreal (x frente, y direita, z cima na arma; no corpo: x esquerda dele, y frente, z cima).
import json, math, os, random
import unreal as U
from coice import Coice
DA = '/Game/Armas/V9/'; AQUI = os.path.dirname(os.path.abspath(__file__)); POSES = os.path.join(AQUI, '..', 'primeira-pessoa', 'poses.json')
DEDO = dict(polegar='thumb', indicador='index', medio='middle', anelar='ring', minimo='pinky')
# ---- conta miúda: vetor é tupla, giro é quatérnio (x, y, z, w)
def so(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def me(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def ve(a, k): return (a[0]*k, a[1]*k, a[2]*k)
def pt(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cr(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def tam(a): return math.sqrt(pt(a, a))
def un(a): l = tam(a) or 1.; return (a[0]/l, a[1]/l, a[2]/l)
def qm(a, b): return (a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1], a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0], a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3], a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2])
def qi(q): return (-q[0], -q[1], -q[2], q[3])
def qv(q, v): t = ve(cr(q, v), 2.); return so(so(v, ve(t, q[3])), cr(q, t))
def qe(e, g): s = math.sin(g/2); return (e[0]*s, e[1]*s, e[2]*s, math.cos(g/2))
def qn(q): l = math.sqrt(sum(x*x for x in q)) or 1.; return tuple(x/l for x in q)
def entre(a, b):                                         # menor giro de a até b (unitários)
    c = cr(a, b); w = 1+pt(a, b); return qn((c[0], c[1], c[2], w)) if w > 1e-6 else qe(un(cr(a, (.3, .5, .81))), math.pi)
def mistura(a, b, t):
    d = sum(x*y for x, y in zip(a, b)); s = -1. if d < 0 else 1.; return qn(tuple(x*(1-t)+y*s*t for x, y in zip(a, b)))
def base(x, y, z):                                       # quatérnio da base ortonormal
    m = ((x[0], y[0], z[0]), (x[1], y[1], z[1]), (x[2], y[2], z[2])); t = m[0][0]+m[1][1]+m[2][2]
    if t > 0: s = math.sqrt(t+1)*2; return ((m[2][1]-m[1][2])/s, (m[0][2]-m[2][0])/s, (m[1][0]-m[0][1])/s, s/4)
    i = max(range(3), key=lambda k: m[k][k]); j, k = (i+1) % 3, (i+2) % 3; s = math.sqrt(max(1e-9, 1+m[i][i]-m[j][j]-m[k][k]))*2; q = [0, 0, 0, (m[k][j]-m[j][k])/s]; q[i] = s/4; q[j] = (m[j][i]+m[i][j])/s; q[k] = (m[k][i]+m[i][k])/s; return tuple(q)
def quadro(d, h): y = un(me(h, ve(d, pt(h, d)))); return base(d, y, cr(d, y))
def encaixe(A, B, W):                                    # melhor giro e lugar que levam os pontos A aos pontos B
    s = sum(W); ca = ve((sum(w*a[0] for a, w in zip(A, W)), sum(w*a[1] for a, w in zip(A, W)), sum(w*a[2] for a, w in zip(A, W))), 1/s); cb = ve((sum(w*b[0] for b, w in zip(B, W)), sum(w*b[1] for b, w in zip(B, W)), sum(w*b[2] for b, w in zip(B, W))), 1/s)
    S = [[sum(w*(a[i]-ca[i])*(b[j]-cb[j]) for a, b, w in zip(A, B, W)) for j in range(3)] for i in range(3)]; (xx, xy, xz), (yx, yy, yz), (zx, zy, zz) = S
    N = [[xx+yy+zz, yz-zy, zx-xz, xy-yx], [yz-zy, xx-yy-zz, xy+yx, zx+xz], [zx-xz, xy+yx, yy-xx-zz, yz+zy], [xy-yx, zx+xz, yz+zy, zz-xx-yy]]; f = sum(abs(v) for l in N for v in l)+1e-9; q = [.5, .5, .4, .6]
    for _ in range(400): q = [sum((N[i][j]+(f if i == j else 0))*q[j] for j in range(4)) for i in range(4)]; l = math.sqrt(sum(v*v for v in q)); q = [v/l for v in q]
    g = (q[1], q[2], q[3], q[0]); return g, me(cb, qv(g, ca))
class Mola:
    def __init__(s, f, z, n=1): s.w = f*6.2832; s.z = z; s.x = [0.]*n; s.v = [0.]*n
    def passo(s, dt, alvo=None):
        n = max(1, math.ceil(dt/.004)); h = dt/n         # passo fino sempre: num engasgo o passo grande fazia a mola explodir e a câmera travava torta
        for i in range(len(s.x)):
            a = alvo[i] if alvo else 0.
            for _ in range(n): s.v[i] += (-s.w*s.w*(s.x[i]-a)-2*s.z*s.w*s.v[i])*h; s.x[i] += s.v[i]*h
    def chuta(s, *k):
        for i, q in enumerate(k): s.v[i] += q
def suave(x): x = max(0., min(1., x)); return x*x*(3-2*x)
def mi(a, b, t): return a+(b-a)*t
class Mao:                                               # um braço: repouso lido do esqueleto dele, poses resolvidas uma vez na carga
    def __init__(s, po, l):
        s.po, s.l = po, l; R = U.RelativeTransformSpace.RTS_COMPONENT; s.R = {}
        for n in ['upperarm', 'lowerarm', 'hand', 'upperarm_twist_01', 'upperarm_twist_02', 'lowerarm_twist_01', 'lowerarm_twist_02']+[d+k for d in DEDO.values() for k in ('_01', '_02', '_03')]+[d+'_metacarpal' for d in ('index', 'middle', 'ring', 'pinky')]:
            t = po.get_socket_transform('%s_%s' % (n, l), R); q = t.rotation; s.R[n] = (t.translation.to_tuple(), (q.x, q.y, q.z, q.w))
        S, C, W = (s.R[n][0] for n in ('upperarm', 'lowerarm', 'hand')); s.dU, s.dF = un(me(C, S)), un(me(W, C)); s.L1, s.L2 = tam(me(C, S)), tam(me(W, C)); n0 = un(cr(s.dU, s.dF)); s.FU, s.FF = qi(quadro(s.dU, n0)), qi(quadro(s.dF, n0)); s.dH = un(me(s.R['middle_01'][0], W)); s.f = None; s.tw = None; s.pose = None; s.solto = False; s.gmax = 2.2; s.fe = s.ru = 0.
        tira = lambda v, *E: un(tuple(v[i]-sum(pt(v, e)*e[i] for e in E) for i in range(3))); s.rad = tira(me(s.R['index_01'][0], s.R['pinky_01'][0]), s.dF); palma = (0, 0, 0)      # para o polegar e para o dorso, no repouso
        for d in ('index', 'middle', 'ring', 'pinky'): palma = so(palma, me(s.R[d+'_03'][0], s.R[d+'_01'][0]))
        s.dor = un(cr(s.dF, s.rad)); s.dor = s.dor if pt(s.dor, palma) < 0 else ve(s.dor, -1)
        s.P = {}
    def resolve(s, nome, juntas):                        # juntas: nome da Direção -> ponto (cm, na arma). Devolve a mão na arma e o giro de cada dedo em relação à mão
        R = s.R; W0 = R['hand'][0]; A = [W0]+[R[d+'_01'][0] for d in ('index', 'middle', 'ring', 'pinky')]+[R['thumb_01'][0]]; B = [juntas['mao'][0]]+[juntas[k+'_a'][0] for k in ('indicador', 'medio', 'anelar', 'minimo')]+[juntas['polegar_a'][0]]
        g, t = encaixe(A, B, [.6, 1.4, 1.4, 1.2, 1., .3]); leva = lambda p: so(qv(g, p), t); err = max(tam(me(leva(a), b)) for a, b in zip(A, B)); F = {}
        for k, d in DEDO.items():
            G = g; p = leva(R[d+'_01'][0])
            for i, c in enumerate('abc'):
                o = '%s_0%d' % (d, i+1); alvo = juntas[k+'_'+c][1]; prox = R['%s_0%d' % (d, i+2)][0] if i < 2 else so(R[o][0], ve(un(me(R[o][0], R[d+'_02'][0])), 2.))
                v = me(prox, R[o][0]); u = qv(G, v)
                # a ponta mira a direção; as outras miram o ponto, com metade da diferença de tamanho engolida
                dr = un(me(alvo, juntas[k+'_'+c][0])); al = un(me(alvo, p)); dr = un(so(ve(dr, .6), ve(al, .4))) if tam(me(alvo, p)) > .8 else dr; G = qm(entre(un(u), dr), G); F[o] = qm(qi(g), qm(G, R[o][1])); p = so(p, qv(G, v))
        s.P[nome] = dict(g=g, w=leva(W0), F=F, erro=err); return err
    def dedos(s, F, gh):
        for o, r in F.items(): q = qm(gh, r); s.po.set_bone_rotation_by_name('%s_%s' % (o, s.l), U.Quat(*q).rotator(), U.BoneSpaces.COMPONENT_SPACE)
    def gira(s, n, d): s.po.set_bone_rotation_by_name('%s_%s' % (n, s.l), U.Quat(*qm(d, s.R[n][1])).rotator(), U.BoneSpaces.COMPONENT_SPACE)
    def braco(s, S, W, gh, polo, dt):                    # ombro, punho e giro da mão no corpo
        v = me(W, S); d = tam(v); a = un(v); L1, L2 = s.L1, s.L2; m = (L1+L2)*.985
        if d > m: S = me(W, ve(a, m)); d = m              # o ombro acompanha: osso não estica
        x = (d*d+L1*L1-L2*L2)/(2*d); h = math.sqrt(max(L1*L1-x*x, 0)); p0 = un(me(polo, ve(a, pt(polo, a)))); uh = qv(gh, s.dH)
        def olha(f):
            p = qv(qe(a, f), p0); C = so(so(S, ve(a, x)), ve(p, h)); n = un(cr(p, a)); e = un(me(W, C)); Rf = qm(quadro(e, n), s.FF); q = qm(qi(Rf), gh); t = 2*math.atan2(pt(q, s.dF), q[3]); t = (t+math.pi) % (2*math.pi)-math.pi; v = qv(qi(qm(Rf, qe(s.dF, t))), uh); return C, n, Rf, t, math.degrees(math.atan2(pt(v, s.dor), pt(v, s.dF))), math.degrees(math.asin(max(-1, min(1, pt(v, s.rad)))))      # o punho em dois números: para o dorso (+) e para o polegar (+)
        def nota(f):                                      # antebraço e dorso numa linha só; passou do conforto, custa caro
            r = olha(f); x_ = (r[4]-12)/(30 if r[4] > 12 else 45); y_ = (r[5]+2)/(14 if r[5] > -2 else 18); k = x_*x_+y_*y_
            return (.16 if s.solto else .30)*f*f+2.2*max(0, abs(r[3])-.85)**2+.8*k+1.5*max(0, math.sqrt(k)-1)**2+(0 if s.f is None else .12*(f-s.f)**2)
        L = [-2.2+.2*i for i in range(23)] if s.f is None else [s.f+k for k in (-.3, -.1, 0, .1, .3)]; bf = min(L, key=nota); s.vez = (getattr(s, 'vez', 0)+1) % 6; lon = min([-2.2+.2*s.vez+1.2*i for i in range(4) if -2.2+.2*s.vez+1.2*i < 2.3], key=nota); s.vai = lon if nota(lon) < nota(bf)-.12 else None if getattr(s, 'vai', None) is None or nota(s.vai) > nota(bf)-.12 else s.vai; bf = bf if s.vai is None else s.vai; bf = max(-s.gmax, min(s.gmax, bf)); s.f = bf if s.f is None else s.f+(bf-s.f)*(1-math.exp(-dt*13)); C, n, Rf, t, s.fe, s.ru = olha(s.f); s.tw = t if s.tw is None or abs(t-s.tw) > 2.6 else s.tw+(t-s.tw)*(1-math.exp(-dt*40))
        Ru = qm(quadro(un(me(C, S)), n), s.FU); eixo = s.dF; po, l = s.po, s.l; po.set_bone_location_by_name('upperarm_'+l, U.Vector(*S), U.BoneSpaces.COMPONENT_SPACE); s.gira('upperarm', Ru); s.gira('lowerarm', qm(Rf, qe(eixo, s.tw*.20))); s.gira('lowerarm_twist_02', qm(Rf, qe(eixo, s.tw*.62))); s.gira('lowerarm_twist_01', qm(Rf, qe(eixo, s.tw))); s.gira('hand', gh); s.C = C
def le_poses():
    d = json.load(open(POSES, encoding='utf8')); N, H, T = d['ossos'], d['repouso_mm'], d['ponta_mm']; r = {}
    for nome, p in d['poses'].items():
        dire = nome.startswith('direita'); J = {}
        for i, n in enumerate(N):
            M = p['matrizes'][i]; f = lambda v: tuple(sum(M[k][c]*v[c] for c in range(3))+M[k][3] for k in range(3)); u = lambda v: (v[0]/10, v[1]/10*(1 if dire else -1), v[2]/10)      # a direita foi resolvida no espelho; y da Unreal é a direita
            J[n] = (u(f(H[i])), u(f(T[i])))
        r[nome] = J
    return r
# ---- a arma viva. Quem chama põe no mapa, com poe_no_mapa(), o braço e as peças; no jogo: a = Arma(w, pc); a.passo(dt, comandos)
ETQ = 'V9_mao'; PECAS = ('corpo', 'ferrolho', 'cano', 'gatilho', 'pente', 'estojo1', 'estojo2', 'estojo3', 'estojo4', 'pente_solto'); EIXO = (.375, 0, .927); CURSO, ABERTA, ABRE, FICA, FECHA, PENTE = 3.6, 2.6, .018, .027, .062, 15; TEIA = (-10., 0, -1.4)      # TEIA: o vão da mão, onde a carne amassa
OMBRO = ((-18., 5.5, 145.), (18., 5.5, 145.)); OLHO = (0., 9.5, 170.)                                   # onde fica o olho dele no corpo
ANC, PIV = (-7.5, 0, 1.76), (-11.6, 0, -4.7)             # alça de mira e ponto do punho em volta do qual o coice gira
LUZ = ((14., 12., 192.), float(os.environ.get('V9_LUZ', '.45')))      # em cima e à esquerda do olho; candelas
POS = dict(colado=((3.5, -21., 19.), (-1.0, .30, .12)), baixo=((7.5, -34., 30.), (-.75, .16, .10)), quadril=((5.5, -11.8, 44.5), (.012, .035, .02)), mira=((0, 0, 52.5), (0, 0, 0)), recarga=((3., -7.5, 42.), (.25, .40, -.10)))      # direita, cima, frente; bico para cima, para a esquerda, tomba
onda = lambda t: math.sin(t)+.5*math.sin(t*2.17+1.3)+.3*math.sin(t*3.71+4.1)
def giro(g): return qm(qe((0, 0, 1), -g[1]), qm(qe((0, 1, 0), -g[0]), qe((1, 0, 0), g[2])))
def malha(n): n = 'estojo' if n.startswith('estojo') else n.replace('_solto', ''); return DA+'SM_V9_%s/StaticMeshes/SM_V9_%s' % (n, n)
def poe_no_mapa(corpo='/Game/Protagonistas/Ele/Vestido/SKM_Ele_corpo2', pele='/Game/Protagonistas/Ele/Inteiro/Ele/Body/Materials/MI_Body_Baked_VT', roupa='/Game/Moda/Alfaiate/SK_ele_veste2'):
    EA = U.get_editor_subsystem(U.EditorActorSubsystem); L = U.load_asset
    for a in EA.get_all_level_actors():
        if a.actor_has_tag(ETQ): EA.destroy_actor(a)
    for n, k in (('braco', corpo), ('roupa', roupa)):
        a = EA.spawn_actor_from_class(U.SkeletalMeshActor, U.Vector(0, 0, -900)); a.set_actor_label('V9 '+n); a.tags = [ETQ, n]; c = a.skeletal_mesh_component; c.set_skeletal_mesh_asset(L(k)); a.set_actor_enable_collision(False); c.set_editor_property('cast_shadow', True)
        for i in range(c.get_num_materials()): c.set_material(i, L(pele) if n == 'braco' else L(('/Game/Moda/Alfaiate/MI_ele_jeans', '/Game/Moda/Alfaiate/MI_ele_camiseta2', '/Game/Moda/Alfaiate/MI_ele_acabamento', '/Game/Moda/Basica/Pano/MI_ele_tenis')[i]))
    for n in PECAS:
        a = EA.spawn_actor_from_class(U.StaticMeshActor, U.Vector(0, 0, -900)); a.set_actor_label('V9 '+n); a.tags = [ETQ, n]; c = a.static_mesh_component; c.set_mobility(U.ComponentMobility.MOVABLE); c.set_static_mesh(L(malha(n))); a.set_actor_enable_collision(False)
    a = EA.spawn_actor_from_class(U.StaticMeshActor, U.Vector(0, 0, -900)); a.set_actor_label('V9 fogo'); a.tags = [ETQ, 'fogo']; c = a.static_mesh_component; c.set_mobility(U.ComponentMobility.MOVABLE); c.set_static_mesh(L('/Engine/BasicShapes/Plane')); c.set_material(0, L(DA+'M_V9_fogo')); c.set_editor_property('cast_shadow', False); a.set_actor_enable_collision(False)
    a = EA.spawn_actor_from_class(U.PointLight, U.Vector(0, 0, -900)); a.set_actor_label('V9 clarao'); a.tags = [ETQ, 'clarao']; c = a.point_light_component; c.set_mobility(U.ComponentMobility.MOVABLE)
    for k, v in dict(intensity_units=U.LightUnits.CANDELAS, intensity=0., attenuation_radius=500., source_radius=2., light_color=U.Color(r=255, g=172, b=100), cast_shadows=False).items(): c.set_editor_property(k, v)
class Arma:
    bala = None                                          # quem cuida da bala: chamado no instante do tiro, antes do coice
    def cano(s): G, g = s.gun; L = U.MathLibrary; return L.transform_location(s.T, U.Vector(*so(G, qv(g, (11.2, 0, .34))))), L.transform_direction(s.T, U.Vector(*qv(g, (1, 0, 0))))      # boca do cano e para onde ele aponta, no mundo
    def __init__(s, w, pc):
        s.w, s.pc = w, pc; s.a = {}
        for a in U.GameplayStatics.get_all_actors_with_tag(w, ETQ):
            n = [str(t) for t in a.tags if str(t) != ETQ][0]; s.a[n] = a; a.set_actor_hidden_in_game(True)
        SN = U.AttachmentRule.SNAP_TO_TARGET; b = s.a['braco'].skeletal_mesh_component; po = s.a['braco'].call_method('AddComponentByClass', args=(U.PoseableMeshComponent, False, U.Transform(), False)); po.attach_to_component(b, 'None', SN, SN, SN, False); po.set_skinned_asset_and_update(b.get_skeletal_mesh_asset(), True)
        for i in range(b.get_num_materials()): po.set_material(i, b.get_material(i))
        s.pele = [po.create_dynamic_material_instance(i) for i in range(po.get_num_materials()) if 'Body' in po.get_material(i).get_name()]; s.tend = [[0.]*4, [0.]*4]
        b.set_visibility(False, False); s.po = po; s.a['roupa'].skeletal_mesh_component.set_leader_pose_component(po); s.a['roupa'].skeletal_mesh_component.set_bounds_scale(4.); po.set_bounds_scale(4.)
        L = s.a['braco'].call_method('AddComponentByClass', args=(U.PointLightComponent, False, U.Transform(location=U.Vector(*LUZ[0])), False)); L.set_mobility(U.ComponentMobility.MOVABLE); L.set_intensity_units(U.LightUnits.CANDELAS); L.set_cast_shadows(False); L.set_attenuation_radius(160.); L.set_source_radius(14.); L.set_light_color(U.LinearColor(1., .95, .88)); L.set_intensity(0.); s.luz = L      # luz fraca que só o braço e a manga recebem
        L.set_lighting_channels(False, True, False); [c.set_lighting_channels(True, True, False) for c in (po, s.a['roupa'].skeletal_mesh_component)]
        J = le_poses(); s.d, s.e = Mao(po, 'r'), Mao(po, 'l')
        for n, j in J.items(): (s.d if n.startswith('direita') else s.e).resolve(n.split('_')[1], j)
        s.zera(); s.on = False; [s.toca(n, 0.) for n in ('tiro1', 'tiro2', 'tiro3', 'tiro4', 'tiro5', 'corre', 'seco', 'sai', 'entra', 'tranca', 'pente_cai1', 'capsula1', 'capsula2', 'capsula3', 'capsula4')]
    def zera(s):
        s.t = 0.; s.fila = []; s.co, s.lado, s.cab, s.arr = Coice('v9'), Mola(4.6, .6, 2), Mola(4.4, .55, 3), Mola(3.1, .62, 3); s.balas, s.camara = PENTE, bool(os.environ.get('PANCADA_PROVA')) and os.environ.get('PANCADA_V9') != 'puxa'; s.tEng = None; s.tFer = s.tRec = s.solto = None; s.gat = -9.; s.sFixo = s.s = 0.; s.saque = s.cola = 0.; s.mira = s.dedo = s.rec = s.pux = s.calor = s.carne = s.fogo = 0.; s.ult = -9.; s.em = dict(de=None, alvo='apoio', t=9., d=.3, arco=(0, 0, 0), agora=None); s.qp = None; s.pente_visivel = True; s.caidos = {}; s.nest = 0; s.fD = None; s.yaw = s.pit = None; s.recFim = 9.; s.anda = s.pas = 0.; s.puxou = None
    def liga(s, k):
        U.log('V9: %s' % ('na mao' if k else 'guardada')); s.on = k; s.luz.set_intensity(LUZ[1] if k else 0.); s.toca('corre', .25, .8); [a.set_actor_hidden_in_game(not k) for n, a in s.a.items() if n not in ('estojo1', 'estojo2', 'estojo3', 'estojo4', 'pente_solto', 'fogo')]
    def toca(s, n, v=1., tom=None):
        k = s.sons.setdefault(n, U.load_asset(DA+'Som/S_V9_'+n)) if hasattr(s, 'sons') else setattr(s, 'sons', {}) or s.sons.setdefault(n, U.load_asset(DA+'Som/S_V9_'+n))
        if k: U.GameplayStatics.play_sound2d(s.w, k, v*.8, tom or .97+random.random()*.06)
    def empurra(s, giro, tras, cima): s.co.om += giro; s.co.v += tras; s.co.vy += cima      # tapa do pente e do ferrolho na mesma conta do coice
    def depois(s, d, f): s.fila.append((s.t+d, f))
    # ---- botões
    def aperta(s):
        if s.tRec is not None or s.saque < .8 or s.cola > .4 or (s.tFer is not None and s.t-s.tFer < .13): return
        s.ult = s.t; s.gat = s.t
        if not s.camara:                                 # guardada ela vem sem bala na agulha: o primeiro clique puxa o ferrolho
            if not s.engatilha(): s.toca('seco', .5)
            return
        s.depois(.055 if s.dedo < .75 else .010, s.explode)
    def explode(s):
        if not s.camara: return
        U.log('V9: tiro, sobram %d' % s.balas); r = lambda: random.random()*2-1; s.camara = False; s.tFer = s.t; s.fogo = 1.; s.bala and s.bala(); s.calor = min(1, s.calor+.26); s.co.tiro(2); s.lado.chuta(.10+.34*r(), .25+.5*r()); s.cab.chuta(.16, .06*r(), .10*r()); s.carne = 1.; s.toca('tiro%d' % random.randint(1, 5)); s.depois(.014, s.joga)
    def joga(s):                                         # cápsula pela janela: direita, para cima e um pouco para trás
        n = 'estojo%d' % (s.nest % 4+1); s.nest += 1; G, g = s.gun; r = random.random; v = qv(g, (-40-60*r(), 190+70*r(), 150+60*r())); s.caidos[n] = [so(G, qv(g, (-1.2, .9, .9))), v, g, (r()*20-10, r()*30-15, 25+r()*20), s.po.get_world_transform(), .5]; s.a[n].set_actor_hidden_in_game(False)
    def recarrega(s):
        if s.tRec is not None or s.tFer is not None or (s.balas == PENTE and s.camara): return
        U.log('V9: recarga'); s.tRec = s.t; ab = s.sFixo > 2; s.recFim = 9.
        def cai():
            G, g = s.gun; s.pente_visivel = False; s.caidos['pente_solto'] = [G, qv(g, (12, 6, -130)), g, (.4, -2.2, .8), s.po.get_world_transform(), 1.2]; s.a['pente_solto'].set_actor_hidden_in_game(False)
        s.depois(.20, lambda: s.toca('sai', .9)); s.depois(.305, cai)
        def entrou(): s.balas = PENTE; s.toca('entra'); s.empurra(.35, 0, .09)
        s.depois(1.10, entrou)
        if ab: s.depois(1.46, lambda: s.arma('vazia'))
        else: s.recFim = 1.74; s.depois(1.74, lambda: setattr(s, 'tRec', None))
    def engatilha(s):                                    # E, ou o primeiro clique: se já tinha bala na agulha, ela pula fora e some da conta
        if s.tRec is not None or s.tFer is not None or s.balas < 1 or s.sFixo > 2 or s.saque < .8: return False
        U.log('V9: engatilha, sobram %d' % (s.balas-1)); s.tRec = s.t-1.30; s.tEng = s.t; s.recFim = 9.; s.depois(.27, lambda: s.arma('vazia'))
        if s.camara: s.depois(.45, lambda: (setattr(s, 'camara', False), s.joga()))
        return True
    def arma(s, q):
        s.puxou = [s.t, None]; s.toca('corre', .8); s.empurra(0, .14, 0)
        def solta(): s.puxou[1] = s.t; s.toca('tranca'); s.empurra(-.57, -.22, 0); s.balas -= 1; s.camara = True; s.sFixo = 0.; s.recFim = s.t-s.tRec+.58; s.depois(.60, lambda: (setattr(s, 'tRec', None), setattr(s, 'puxou', None), setattr(s, 'tEng', None)))
        s.depois(.30, solta)
    # ---- mão esquerda: onde ela gruda em cada hora. Tudo no espaço da arma
    def vai(s, alvo, d, arco=(-2.5, 0, 2.5)):
        e = s.em
        if e['alvo'] != alvo: e.update(de=e['agora'], alvo=alvo, t=0., d=d, arco=arco)
    def corpo_para(s, p): G, g = s.gun; return qv(qi(g), me(p, G))
    def esquerda(s, dt):
        P, e = s.e.P, s.em; s.qp = None; u = s.t-s.tRec if s.tRec is not None else 0.; cinto = s.corpo_para((13., 16., 112.))
        if s.tRec is not None:
            if u < .10: s.vai('apoio', .2)
            elif u < .50: s.vai('cinto', .34, (-2, 3, -4))
            elif u < 1.20:
                c = me(cinto, P['pente']['w'])
                if u < .92: a = suave((u-.5)/.42); al = ve(EIXO, -11.2); k = math.sin(math.pi*a); s.qp = (so(so(ve(c, 1-a), ve(al, a)), ve((-1.4, -3.4, -3.6), k)), qe(un((.25, -.2, 1)), -.62*(1-a)))
                else: w = min(1, (u-.92)/.18); pp = mi(11.2, 2., suave(w/.72)) if w < .72 else mi(2., 0., ((w-.72)/.28)**2); s.qp = (ve(EIXO, -pp), (0, 0, 0, 1))
                s.vai('pente', .12)
            elif s.puxou:
                if s.puxou[1] is None: s.vai('puxa', .26, (-2.6, -3.4, 2.2))
                elif s.t-s.puxou[1] < .11: s.vai('larga', .10, (0, 0, 0))
                else: s.vai('apoio', .34, (-1, -3.8, 1.6))
            elif s.sFixo > 2 or s.tEng is not None: s.vai('puxa', .25, (-2.6, -4, 2))
            else: s.vai('apoio', .30, (0, -2.2, -.8))
        else: s.vai('apoio', .32, (0, -3.4, -1.4))
        q = s.qp or ((0, 0, 0), (0, 0, 0, 1)); al = e['alvo']; m = lambda A, B, t: {k: mistura(A[k], B[k], t) for k in A}
        if al == 'apoio': p = P['apoio']; r = (p['w'], p['g'], p['F'])
        elif al == 'pente': p = P['pente']; r = (so(q[0], qv(q[1], p['w'])), qm(q[1], p['g']), p['F'])
        elif al == 'cinto': p = P['pente']; r = (cinto, qm(qe((0, 0, 1), -.75), p['g']), m(P['solta']['F'], p['F'], .55))
        elif al == 'puxa': p = P['puxa']; r = (so(p['w'], (-s.s, 0, 0)), p['g'], p['F'])
        else: p = P['puxa']; r = (so(p['w'], (-7.8, -2.6, 2.2)), qm(qe((1, 0, 0), .22), p['g']), m(p['F'], P['solta']['F'], .55))
        e['t'] += dt; d = e['de']
        if d and e['t'] < e['d']: w = suave(e['t']/e['d']); r = (so(so(ve(d[0], 1-w), ve(r[0], w)), ve(e['arco'], math.sin(math.pi*w))), mistura(d[1], r[1], w), m(m(d[2], r[2], w), P['solta']['F'], .25*math.sin(math.pi*w)))
        e['agora'] = r; return r
    def passo(s, dt, atira=False, mira=False, olho=None, vista=None, livre=999.):    # olho: câmera (Vector); vista: Rotator; livre: cm até o que está na frente
        dt = min(dt, .05); s.t += dt; t = s.t; prontos = [f for q, f in s.fila if q <= t]; s.fila = [z for z in s.fila if z[0] > t]
        for f in prontos: f()
        if atira: s.aperta()
        s.saque += ((1. if s.on else 0.)-s.saque)*(1-math.exp(-dt*8)); s.cola += (suave((78.-livre)/16.)-s.cola)*(1-math.exp(-dt*12)); s.mira += ((1. if mira and s.tRec is None and s.cola < .3 else 0.)-s.mira)*(1-math.exp(-dt*11)); m = suave(s.mira); s.calor *= math.exp(-dt*1.5); s.carne *= math.exp(-dt*13)
        # ferrolho: no fundo em 18 ms, fechado em 62
        x = s.sFixo
        if s.tFer is not None:
            u = t-s.tFer; f = min(1, u/ABRE); x = CURSO*(1-(1-f)**2)
            if u >= FICA:
                w = (u-FICA)/(FECHA-FICA)
                if s.balas < 1:
                    x = mi(CURSO, ABERTA, suave(w*1.6))
                    if w > .63: s.tFer = None; s.sFixo = ABERTA
                else:
                    x = CURSO*(1-min(1, w)**2)
                    if w >= 1: s.tFer = None; s.sFixo = 0.; x = 0.; s.balas -= 1; s.camara = True
        if s.puxou: a, b = s.puxou; x = mi(s.sFixo, CURSO, suave((t-a)/.22)) if b is None else CURSO*(1-min(1, (t-b)/.06)**2)
        s.s = x
        # molas
        pitch, yaw = vista.pitch, vista.yaw; pitch = (pitch+180) % 360-180; dy = 0. if s.yaw is None else (yaw-s.yaw+180) % 360-180; dp = 0. if s.pit is None else pitch-s.pit; s.yaw, s.pit = yaw, pitch; k = 1/max(dt, .004)/60; lim = lambda v, a: max(-a, min(a, v)); A = [lim(math.radians(dy)*k*.55, .09), lim(-math.radians(dp)*k*.5, .07), lim(-math.radians(dy)*k*.5, .1)]
        n = max(1, math.ceil(dt/.003)); h = dt/n; ap = max(0, min(1, (.45 if s.tRec is not None else mi(.30, .66, suave(s.dedo))+.12*s.mira)+.16*s.calor))      # o aperto vem antes do tiro
        for _ in range(n): s.co.passo(h, ap); s.lado.passo(h); s.cab.passo(h); s.arr.passo(h, A)
        co = s.co; naMao = (qe((0, 1, 0), co.fo), co.fx*100)
        re = suave((t-s.tRec)/.22)*(1-suave((t-s.tRec-s.recFim+.34)/.34)) if s.tRec is not None else 0.; s.rec += (re-s.rec)*(1-math.exp(-dt*12)); s.pux += ((1. if s.em['alvo'] == 'puxa' else 0.)-s.pux)*(1-math.exp(-dt*11)); L = lambda a, b, k: tuple(mi(x, y, k) for x, y in zip(a, b))
        p, g = L(POS['quadril'][0], POS['mira'][0], m), L(POS['quadril'][1], POS['mira'][1], m); p, g = L(p, POS['recarga'][0], s.rec), L(g, POS['recarga'][1], s.rec); p = so(p, ve((1.2, -5.5, 2.), s.pux)); g = so(g, ve((-.10, .22, .16), s.pux)); p, g = L(p, POS['colado'][0], s.cola), L(g, POS['colado'][1], s.cola); q = suave(s.saque); p, g = L(POS['baixo'][0], p, q), L(POS['baixo'][1], g, q)
        v = s.w and U.GameplayStatics.get_player_pawn(s.w, 0).get_velocity().length() or 0.; s.pas += v*dt/74*math.pi; s.anda += (min(1, v/140)-s.anda)*(1-math.exp(-dt*7)); bob = s.anda*(1-.6*m); resp = math.sin(t*1.55); tr = (1+1.4*s.calor)*mi(1, .62, m); tx = .0011*tr*onda(t*7.3)+.0022*onda(t*.9)*mi(1, .5, m)+.0012*resp; ty = .0011*tr*onda(t*6.7+9)+.0024*onda(t*.75+5)*mi(1, .5, m)
        p = (p[0]+.16*onda(t*.8+2)*(1-m)+s.arr.x[0]*10+bob*math.cos(s.pas), p[1]-.25*resp*(1-.6*m)+s.arr.x[1]*8-.9*bob*abs(math.sin(s.pas))+co.y*100, p[2]-co.x*100)
        Rd = giro(g); s.T = None; Rc = giro((g[0]+tx+co.giro+s.arr.x[1]*.5, g[1]+ty+s.lado.x[0]+s.arr.x[0]*.6, g[2]+s.lado.x[1]+s.arr.x[2]*.5+.012*bob*math.sin(s.pas)))
        # corpo: tomba um terço do olhar, o resto é do braço
        tomba = pitch*.35; Q = U.MathLibrary.compose_rotators(U.Rotator(0, 0, -90), U.Rotator(pitch=tomba, yaw=yaw, roll=0)); T = U.Transform(location=U.Vector(0, 0, 0), rotation=Q); o = U.MathLibrary.transform_direction(T, U.Vector(*OLHO)); T.translation = olho-o; s.T = T; s.a['braco'].set_actor_transform(T, False, True); s.a['roupa'].set_actor_transform(T, False, True)
        a = math.radians(pitch-tomba); C = base((0, math.cos(a), math.sin(a)), (-1, 0, 0), (0, -math.sin(a), math.cos(a))); pv = so((p[2], p[0], p[1]), qv(Rd, me(PIV, ANC))); g = qm(C, Rc); G = so(OLHO, qv(C, me(pv, qv(Rc, PIV)))); s.gun = (G, g)
        # direita: dedo fora do gatilho quando está de boa
        quer = 1. if (m > .3 or t-s.ult < 1.6) and s.tRec is None else 0.; s.dedo += (quer-s.dedo)*(1-math.exp(-dt*14)); u = t-s.gat; ga = 0. if u > .2 else u/.02 if u < .02 else 1-suave((u-.09)/.11); P = s.d.P; F = {k: mistura(mistura(P['fora']['F'][k], P['dentro']['F'][k], suave(s.dedo)), P['aperta']['F'][k], ga) for k in P['dentro']['F']}; pd = P['dentro']
        for M, W, gh, F, S, pol in ((s.d, pd['w'], pd['g'], F, OMBRO[0], (-1., -.1, -1)),)+((lambda r: (s.e, r[0], r[1], r[2], OMBRO[1], (1., -.1, -1)))(s.esquerda(dt)),):
            k = 1. if M is s.d else .7*suave(s.em['t']/s.em['d']) if s.em['alvo'] == 'apoio' else 0.; r = mistura((0, 0, 0, 1), naMao[0], k); W = so(so(TEIA, (naMao[1]*k, 0, 0)), qv(r, me(W, TEIA))); gh = qm(g, qm(r, gh)); S = so(S, (0, -co.tr*100*(1 if M is s.d else .8), 0))      # primeiro a arma anda na mão, depois a mão anda
            M.solto = M is s.e and (s.em['alvo'] != 'apoio' or s.em['t'] < s.em['d']); M.braco(S, so(G, qv(g, W)), gh, pol, dt); M.dedos(F, gh)
        # o que salta na pele: tendão do indicador, dos outros dedos, do punho, e músculo. Sobe em 18 ms, desce em 90
        gg = suave((co.aperto-.22)/.62); mu, es = co.musc, co.estica; al = s.em['alvo']; tre = 1+.05*math.sin(t*57)*gg
        VD = (mi(.80, .42, s.dedo)*(1-.55*ga)+.35*mu, .16+.46*gg+.50*mu, .10+.42*gg+.45*es+.35*mu, .10+.48*gg+.55*mu); VE = dict(puxa=(.75, .85, 1, 1), pente=(.35, .35, .45, .5), larga=(.8, .7, .3, .4)).get(al, (.25, .22, .15, .1))
        if al == 'apoio': VE = (.22+.42*gg+.40*mu, .20+.44*gg+.45*mu, .12+.48*gg+.5*es/max(mu, .3)*mu, .10+.52*gg+.55*mu)
        for k, V, nome in ((s.tend[0], VD, 'D'), (s.tend[1], VE, 'E')):
            for i in range(4): k[i] += (min(1, V[i])-k[i])*(1-math.exp(-dt*(55 if V[i] > k[i] else 11)))
            for m_ in s.pele: m_.set_vector_parameter_value('Pele Tendao'+nome, U.LinearColor(min(1, k[0]*tre), min(1, k[1]*tre), min(1, k[2]*tre), 1)); m_.set_scalar_parameter_value('Pele Musculo'+nome, k[3])
        # peças
        c = min(1, x/.5); ap = .20*ga; peca = {'corpo': ((0, 0, 0), (0, 0, 0, 1)), 'ferrolho': ((-x, 0, 0), (0, 0, 0, 1)), 'cano': ((-.16*c, 0, -.09*c), qe((0, 1, 0), -.012*c)), 'gatilho': ((.4, 0, -2.), qe((0, 1, 0), ap))}
        if s.qp: peca['pente'] = s.qp
        elif s.tRec is not None and .2 < t-s.tRec < .305: d = t-s.tRec-.2; peca['pente'] = (ve(EIXO, -(30*d+620*d*d)), (0, 0, 0, 1))
        elif s.tRec is None or not .305 <= t-s.tRec < .5: peca['pente'] = ((0, 0, 0), (0, 0, 0, 1))
        s.a['pente'].set_actor_hidden_in_game('pente' not in peca or not s.on)
        for n, (b, r) in peca.items(): s.a[n].set_actor_transform(s.mundo(so(G, qv(g, b)), qm(g, r), T), False, True)
        l = s.a['clarao']; s.fogo *= math.exp(-dt*75); l.point_light_component.set_intensity(60*s.fogo if s.fogo > .02 else 0.); l.set_actor_location(U.MathLibrary.transform_location(T, U.Vector(*so(G, qv(g, (13., 0, 1.))))), False, True)
        f = s.a.get('fogo')
        if f:                                            # labareda: uma folha virada para o olho, cada tiro com outro giro e tamanho, some em 30 ms
            f.set_actor_hidden_in_game(s.fogo < .12)
            if s.fogo >= .12: M = U.MathLibrary.transform_location(T, U.Vector(*so(G, qv(g, (11.2, 0, .34))))); R = U.MathLibrary.make_rot_from_zx(olho-M, U.MathLibrary.get_up_vector(vista)); f.set_actor_transform(U.Transform(location=M, rotation=R, scale=U.Vector(1, 1, 1)*(.10+.07*s.fogo)), False, True)
        for n, z in list(s.caidos.items()):              # o que caiu: gravidade, quica no chão e para
            z[1] = so(z[1], (0, 0, -981*dt)); z[0] = so(z[0], ve(z[1], dt)); z[2] = qn(qm(qe(un(z[3]), tam(z[3])*dt), z[2])); tr = s.mundo(z[0], z[2], z[4]); y = tr.translation.z
            if y < z[5] and z[1][2] < 0:
                if z[1][2] < -90: s.toca('pente_cai%d' % random.randint(1, 2) if n == 'pente_solto' else 'capsula%d' % random.randint(1, 6), min(1, -z[1][2]/400)*.6)
                z[0] = (z[0][0], z[0][1], z[0][2]+z[5]-y); z[1] = (z[1][0]*.5, z[1][1]*.5, -z[1][2]*(.32 if n != 'pente_solto' else .15)); z[3] = ve(z[3], .5); tr = s.mundo(z[0], z[2], z[4])
            s.a[n].set_actor_transform(tr, False, True)
            if tam(z[1]) < 14 and y < z[5]+.3: del s.caidos[n]
        return dict(pitch=math.degrees(s.cab.x[0]*.22), yaw=-math.degrees(s.cab.x[1]*.3))
    def mundo(s, p, q, T): return U.MathLibrary.compose_transforms(U.Transform(location=U.Vector(*p), rotation=U.Quat(*q).rotator()), T)
