# A interação da Fatia 1: porta, portão, geladeira, forno, luz da casa, da cama até a esquina. Guia: FATIA1.md
# Duas camadas. "Jogo" é a regra, sem Unreal, com teste. O resto é uma casca fina que roda DENTRO do editor (Play), sem Blueprint e sem compilador.
#   No fim de montar_fatia1.py (Dev):   import interacao; relatorio = interacao.liga()
#   Sozinho, no Output Log em Cmd:       py "D:/.../campo/unreal/fatia1/interacao.py"
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'ferramentas')); import importa_trecho as I
unreal = I.unreal; VISTA = dict(bolinha=2.5, opcao=1.0, larga=1.25, cone=.72); CORPO = .28; OLHO = 1.62; DESISTE = 1.0      # metros; cosseno do olhar; raio do corpo; segundos parado contra a folha até ela voltar

# ------------------------------------------------------------------ contas
def quat(eixo, graus): a = math.radians(graus)/2; n = math.sqrt(sum(x*x for x in eixo)) or 1; return tuple(x/n*math.sin(a) for x in eixo)+(math.cos(a),)
def gira(q, p): return I.aplica(I.mat(q), (0, 0, 0), p)
def mais(a, b): return tuple(x+y for x, y in zip(a, b))
def menos(a, b): return tuple(x-y for x, y in zip(a, b))
def perto_do_segmento(p, a, b):                          # no chão (x, z): distância e ponto
    dx, dz = b[0]-a[0], b[2]-a[2]; n = dx*dx+dz*dz; t = 0 if n < 1e-9 else max(0, min(1, ((p[0]-a[0])*dx+(p[2]-a[2])*dz)/n)); q = (a[0]+dx*t, p[1], a[2]+dz*t); return math.hypot(p[0]-q[0], p[2]-q[2]), q
def suave(t): return t*t*(3-2*t)

class Folha:
    def __init__(s, m, x): s.pivo, s.eixo, s.abre, s.mao, s.folha, s.pecas = tuple(x['pivo']), tuple(m['eixo']), x['abre'], tuple(x['mao']), tuple(x['folha']), x['pecas']
    def q(s, graus): return quat(s.eixo, graus)
    def ponta(s, graus): return mais(s.pivo, gira(s.q(graus), s.folha))
    def macaneta(s, graus): return mais(s.pivo, gira(s.q(graus), s.mao))
class Movel:
    def __init__(s, m):
        s.id, s.m, s.seg, s.passa = m['id'], m, m['seg'], m['passa']; s.folhas = [Folha(m, m)]+([Folha(m, m['par'])] if 'par' in m else []); s.k = m['comeca']/m['abre'] if m['abre'] else 0; s.alvo = s.k; s.de = s.k; s.t = 1; s.preso = 0
    def graus(s, f): return f.abre*s.k
    @property
    def aberto(s): return s.alvo > .5
class Jogo:
    """pos: pés do jogador, no espaço da frente (metros). olha: para onde olha, no chão."""
    def __init__(s, J): s.J = J; s.moveis = [Movel(m) for m in J['abre']]; s.inter = J['interruptores']; s.luz = {l['nome']: J['versao'] in l['quando'] and l['nome'] not in J['nao_ligar'] for l in J['luzes']}; s.alvo = None; s.ev = []
    def pontos(s):
        for m in s.moveis:
            for f in m.folhas: yield ('abre', m, f.macaneta(m.graus(f)))
        for i in s.inter:
            if any(l['nome'] in i['luzes'] and s.J['versao'] in l['quando'] for l in s.J['luzes']): yield ('luz', i, tuple(i['pos']))
    def olhando(s, pos, olha):
        n = math.hypot(olha[0], olha[2]) or 1; melhor = None
        for tipo, o, p in s.pontos():
            if not -.2 < p[1]-pos[1] < 2.2: continue
            d = math.hypot(p[0]-pos[0], p[2]-pos[2]); c = 1 if d < .25 else ((p[0]-pos[0])*olha[0]+(p[2]-pos[2])*olha[2])/(d*n); id = o.id if tipo == 'abre' else o['id']; lim = VISTA['larga'] if s.alvo and s.alvo[1] == id else VISTA['opcao']
            if d < VISTA['bolinha'] and c > VISTA['cone']:
                r = (p[0]-pos[0], p[1]-pos[1]-OLHO, p[2]-pos[2]); m = math.sqrt(sum(v*v for v in r)) or 1; no = math.sqrt(sum(v*v for v in olha)) or 1; ang = math.acos(max(-1, min(1, sum(a*b for a, b in zip(r, olha))/(m*no)))); nota = ang+.12*d-(.10 if tipo == 'abre' else 0)      # manda a mira, com a altura; no empate, a porta
                if melhor is None or nota < melhor[0]: melhor = (nota, tipo, id, p, d < lim)
        s.alvo = None if not melhor else melhor[1:]; return s.alvo
    def usa(s):                                          # F, ou Y e triângulo
        if not s.alvo or not s.alvo[3]: return None
        tipo, id = s.alvo[0], s.alvo[1]
        if tipo == 'luz':
            i = next(x for x in s.inter if x['id'] == id); ns = [l['nome'] for l in s.J['luzes'] if l['nome'] in i['luzes'] and s.J['versao'] in l['quando']]; v = not any(s.luz[n] for n in ns)
            for n in ns: s.luz[n] = v
            s.ev.append(('clique', id, v)); return id
        m = next(x for x in s.moveis if x.id == id); s.vai(m, 0. if m.aberto else 1.); return id
    def vai(s, m, a): m.de, m.alvo, m.t, m.preso = m.k, a, 0, 0; s.ev.append(('abre' if a else 'fecha', m.id, None))
    def passo(s, dt, pos):                               # devolve o empurrão no jogador (x, z), de 0 a 1. A folha nunca atravessa o corpo: espera, e se não der, volta
        emp = [0., 0.]
        for m in s.moveis:
            if m.t >= 1: continue
            dist = abs(m.alvo-m.de) or 1; t = min(1, m.t+dt/(m.seg*max(.35, dist))); k = m.de+(m.alvo-m.de)*suave(t); bate = False
            if m.passa and abs(pos[1]-m.folhas[0].pivo[1]) < 1.6:
                for f in m.folhas:
                    for g0 in (f.abre*k,):
                        d, q = perto_do_segmento(pos, f.pivo, f.ponta(g0)); d0, _ = perto_do_segmento(pos, f.pivo, f.ponta(f.abre*m.k))
                        if d < CORPO and d <= d0: bate = True; n = max(d, .02); emp[0] += (pos[0]-q[0])/n; emp[1] += (pos[2]-q[2])/n
            if bate:
                m.preso += dt
                if m.preso > DESISTE: s.vai(m, 1. if m.alvo < .5 else 0.)
                continue
            m.t, m.k, m.preso = t, k, 0                  # só desiste se ficou parada; abrindo aos poucos enquanto ele recua, segue
            if t >= 1: m.k = m.alvo; s.ev.append(('encosta' if m.alvo else 'bate', m.id, None))
        n = math.hypot(*emp); return (emp[0]/n, emp[1]/n) if n > 1e-6 else (0., 0.)
    def le(s): e, s.ev = s.ev, []; return e

# ------------------------------------------------------------------ espaço: frente -> mundo da planta -> Unreal
class Espaco:
    def __init__(s, J): a = J['ancora']; g = math.radians(a['giro'])/2; s.q = (0, math.sin(g), 0, math.cos(g)); s.p = tuple(a['pos']); s.sala = tuple(J['sala'])
    def mundo(s, p): return mais(gira(s.q, p), s.p)
    def local(s, p): return gira((0, -s.q[1], 0, s.q[3]), menos(p, s.p))
    def ue(s, p): return I.ue(s.mundo(p))
    def de_ue(s, v): return s.local((v[0]/100, v[2]/100, v[1]/100))
    def no(s, pasta, o):                                 # nó de um arquivo, já no mundo
        t = mais(o['t'], s.sala) if pasta == 'palmeiral' else o['t']; return s.mundo(t), I.qmul(s.q, o['q'])
def receita(): return json.load(open(os.path.join(AQUI, 'fatia1.json'), encoding='utf8'))
def arquivo(a): return os.path.join(AQUI, a.split('/', 1)[1]+'.gltf') if a.startswith('fatia1/') else os.path.join(I.PRONTOS, a+'.gltf')

# ------------------------------------------------------------------ no editor: liga
MV, LU, CX, BO, IN = 'F1_move:', 'F1_luz:', 'F1_caixa:', 'F1_bolinha', 'F1_inicio'
def acha(idx, E, arq, no):                               # pela etiqueta que o importador põe, ou pelo nome da malha e o lugar
    for a, tg, _, _ in idx:
        if 'F1_no:%s/%s' % (arq, no) in tg: return a
    g = I.Gltf(arquivo(arq)); o = g.nos[no]; t, q = E.no(arq.split('/')[0], o); cx = I.caixa_ue(g, no, t, q, o['s']); return next((a for a, _, m, l in idx if m and I.limpa(no) in m.get_name() and I.longe(l, cx) < 6), None)
def por(tag, idx): return next((a for a, tg, _, _ in idx if tag in tg), None)
def liga(J=None):
    J = J or receita(); E = Espaco(J); R = dict(ligou=[], faltou=[]); sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); idx = []
    for a in I.atores(): c, m = I.malha_unica(a); idx.append((a, I.tags(a), m, I.limites(a) if m else None))
    def marca(a, t): l = I.tags(a); t in l or I.grava_tags(a, l+[t])
    def nasce(tag, faz, cm, nome):
        a = por(tag, idx)
        if not a: a = faz(cm); a.set_actor_label(nome); a.set_folder_path('Fatia1/Interacao'); marca(a, tag)
        else: a.set_actor_location(unreal.Vector(*cm), False, True)
        return a
    with unreal.ScopedEditorTransaction('Fatia 1: interação'):
        for m in J['abre']:                              # cada folha guarda de quem é; o pivô é conta, não depende de como a malha foi importada
            for n, x in enumerate([m]+([m['par']] if 'par' in m else [])):
                for arq, no in x['pecas']:
                    a = acha(idx, E, arq, no)
                    if not a: R['faltou'].append('%s: não achei a peça %s de %s no mapa' % (m['id'], no, arq)); continue
                    marca(a, MV+m['id']+':%d' % n); c, _ = I.malha_unica(a); c.set_mobility(unreal.ComponentMobility.MOVABLE); R['ligou'].append('%s: %s' % (m['id'], no))
            for lj in m['leva_junto']:
                l = sorted(((a.get_actor_location().z, a) for a, tg, ms, _ in idx if ms and lj['id'] in ms.get_name() and 'barra' not in ms.get_name()), key=lambda t: t[0])
                if not l: R['faltou'].append('%s leva %s junto, e não está no mapa' % (m['id'], lj['id'])); continue
                for _, a in ([l[0]] if lj['qual'] == 'baixo' else [l[-1]] if lj['qual'] == 'cima' else l): marca(a, MV+m['id']+':0'); I.malha_unica(a)[0].set_mobility(unreal.ComponentMobility.MOVABLE)
        for l in J['luzes']:                             # as duas versões entram; a que não vale fica apagada
            if l['nome'] in J['nao_ligar']: continue
            k = l['tipo']; a = nasce(LU+l['nome'], lambda cm, k=k: sub.spawn_actor_from_class(getattr(unreal, k), unreal.Vector(*cm)), E.ue(l['pos']), 'luz_'+l['nome']); c = a.get_component_by_class(unreal.LocalLightComponent); vale = J['versao'] in l['quando']; c.set_visibility(vale, False)
            if 'F1_feita' in I.tags(a): continue         # o PC já acertou no olho: não volto atrás
            c.set_mobility(unreal.ComponentMobility.MOVABLE); I.poe(c, 'intensity_units', unreal.LightUnits.LUMENS); I.poe(c, 'intensity', float(l['lumens'])); I.poe(c, 'use_temperature', True); I.poe(c, 'temperature', float(l['kelvin'])); I.poe(c, 'attenuation_radius', 700.)
            if k == 'RectLight': I.poe(c, 'source_width', l['tamanho_m'][0]*100); I.poe(c, 'source_height', l['tamanho_m'][1]*100); d = I.ue(gira(E.q, l['aponta'])); a.set_actor_rotation(unreal.MathLibrary.make_rot_from_x(unreal.Vector(*d)), True)
            else: I.poe(c, 'source_radius', l.get('raio_fonte_m', .02)*100)
            marca(a, 'F1_feita'); R['ligou'].append('luz %s%s' % (l['nome'], '' if vale else ' (apagada: é da outra versão)'))
        cubo = unreal.EditorAssetLibrary.load_asset('/Engine/BasicShapes/Cube'); q = unreal.Quat(*I.ue_quat(E.q)).rotator()
        for n, b in enumerate(json.load(open(os.path.join(I.PRONTOS, 'palmeiral', 'casa.json'), encoding='utf8'))['colisao']):
            a = nasce(CX+str(n), lambda cm: sub.spawn_actor_from_object(cubo, unreal.Vector(*cm)), E.ue(mais(b['centro'], E.sala)), 'caixa_%02d_%s' % (n, b['nome'])); a.set_actor_rotation(q, True); a.set_actor_scale3d(unreal.Vector(b['meio'][0]*2, b['meio'][2]*2, b['meio'][1]*2)); a.set_actor_hidden_in_game(True); a.set_actor_enable_collision(True); a.set_is_temporarily_hidden_in_editor(True)
        R['ligou'].append('73 caixas de colisão da casa, com a escada')
        bola = nasce(BO, lambda cm: sub.spawn_actor_from_object(unreal.EditorAssetLibrary.load_asset('/Engine/BasicShapes/Sphere'), unreal.Vector(*cm)), E.ue((0, -3, 0)), 'bolinha'); bola.set_actor_scale3d(unreal.Vector(.022, .022, .022)); bola.set_actor_enable_collision(False); I.malha_unica(bola)[0].set_mobility(unreal.ComponentMobility.MOVABLE)
        ini = nasce(IN, lambda cm: sub.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(*cm)), mais(E.ue(J['comeca']['pos']), (0, 0, 96)), 'comeca_na_cama'); d = I.ue(gira(E.q, J['comeca']['olha'])); ini.set_actor_rotation(unreal.MathLibrary.make_rot_from_x(unreal.Vector(*d)), True)
        for a, tg, _, _ in idx:
            if isinstance(a, unreal.PlayerStart) and IN not in tg: R['faltou'].append('há outro PlayerStart no mapa (%s): apague, senão ele pode começar lá' % a.get_actor_label())
    unreal.log('FATIA 1, INTERAÇÃO: %d ligados, %d faltando' % (len(R['ligou']), len(R['faltou']))); [unreal.log_warning('  '+x) for x in R['faltou']]; ao_jogar(); return R

# ------------------------------------------------------------------ no editor: joga. Um relógio que só trabalha com o Play ligado
POUPA = True
class Partida:
    def __init__(s, mundo, J): s.w, s.J, s.E, s.g, s.f, s.sala = mundo, J, Espaco(J), Jogo(J), False, None; G = unreal.GameplayStatics; s.pecas = []; s.luzes = {}; s.bola = None
    def acha(s):
        for a in unreal.GameplayStatics.get_all_actors_of_class(s.w, unreal.Actor):
            for t in I.tags(a):
                if t.startswith(MV): id, n = t[len(MV):].split(':'); m = next(x for x in s.g.moveis if x.id == id); l = a.get_actor_location(); q = a.get_actor_transform().rotation; s.pecas.append((a, m, m.folhas[int(n)], (l.x, l.y, l.z), (q.x, q.y, q.z, q.w)))
                elif t.startswith(LU): s.luzes[t[len(LU):]] = a.get_component_by_class(unreal.LocalLightComponent)
                elif t == BO: s.bola = a
        s.poe_tudo(True); return s
    def poe_tudo(s, tudo=False):
        for a, m, f, p0, q0 in s.pecas:
            if m.t >= 1 and not tudo and getattr(m, 'parado', False): continue
            qw = I.qmul(I.qmul(s.E.q, f.q(m.graus(f))), (0, -s.E.q[1], 0, s.E.q[3])); w = s.E.mundo(f.pivo); p = menos((p0[0]/100, p0[2]/100, p0[1]/100), w); n = mais(gira(qw, p), w); q = I.qmul(I.ue_quat(qw), q0); a.set_actor_location_and_rotation(unreal.Vector(*I.ue(n)), unreal.Quat(*q).rotator(), False, True)
        for m in s.g.moveis: m.parado = m.t >= 1
        for n, c in s.luzes.items():
            v = bool(s.g.luz.get(n, False)) and s.conta(n, c)
            if c.is_visible() != v: c.set_visibility(v, False)
    def conta(s, n, c):                                  # de dia, a sombra da lâmpada de outro andar ou longe custa 4 ms e não aparece. De noite todas valem
        import sys
        if not POUPA or getattr(sys.modules.get('montar_fatia1'), 'LUZ', 1) == 1: return True
        cm = unreal.GameplayStatics.get_player_camera_manager(s.w, 0)
        if not cm: return True
        e, l = cm.get_camera_location(), c.get_world_location(); k = 1.15 if c.is_visible() else 1.; return math.dist((e.x, e.y, e.z), (l.x, l.y, l.z)) < 750*k and abs(l.z-e.z) < 195*k
    def passo(s, dt):
        G = unreal.GameplayStatics; p = G.get_player_pawn(s.w, 0); pc = G.get_player_controller(s.w, 0)
        if not p or not pc: return
        l = p.get_actor_location(); h = p.get_components_by_class(unreal.CapsuleComponent); meia = h[0].get_scaled_capsule_half_height() if h else 90; pos = s.E.de_ue((l.x, l.y, l.z-meia)); r = pc.get_control_rotation(); y, k = math.radians(r.yaw), math.radians(r.pitch); d = gira((0, -s.E.q[1], 0, s.E.q[3]), (math.cos(y)*math.cos(k), math.sin(k), math.sin(y)*math.cos(k))); al = s.g.olhando(pos, d)
        ap = any(pc.is_input_key_down(k) for k in TECLAS); al and ap and not s.f and s.g.usa(); s.f = ap; e = s.g.passo(min(dt, .05), pos); s.poe_tudo()
        if e != (0., 0.): v = I.ue(gira(s.E.q, (e[0], 0, e[1]))); p.add_movement_input(unreal.Vector(*v), .6, True)
        if s.bola: s.bola.set_actor_hidden_in_game(not al); al and s.bola.set_actor_location(unreal.Vector(*s.E.ue(al[2])), False, True)
        for ev in s.g.le(): unreal.log('fatia1: %s %s' % (ev[0], ev[1]))
def tecla(n): k = unreal.Key(); k.import_text(n); return k      # set_editor_property('key_name') só funciona dentro do editor
TECLAS = []; PARTIDA = None; GANCHO = None; ERROS = 0
def mundo_do_jogo():                                     # no editor, o mundo do Play; no jogo aberto pelo atalho (-game) não há editor: procura o mundo que tem jogador
    try: return unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
    except Exception: pass
    if PARTIDA is not None:
        try:
            if unreal.GameplayStatics.get_player_pawn(PARTIDA.w, 0): return PARTIDA.w
        except Exception: pass
    for w in unreal.ObjectIterator(unreal.World):
        try:
            if unreal.GameplayStatics.get_player_pawn(w, 0): return w
        except Exception: pass
def tique(dt):
    global PARTIDA, ERROS
    try:
        w = mundo_do_jogo()
        if not w: PARTIDA = None; return
        if PARTIDA is None or PARTIDA.w != w:
            if not unreal.GameplayStatics.get_player_pawn(w, 0): return
            PARTIDA = Partida(w, receita()).acha()
            if not PARTIDA.pecas: unreal.log_warning('fatia1: nenhuma porta ligada neste mapa. Rode liga()')
        PARTIDA.passo(dt)
    except Exception as e:                               # nunca derruba o editor: avisa cinco vezes e para
        ERROS += 1; unreal.log_warning('fatia1: %s' % e)
        if ERROS >= 5: para()
def ao_jogar():
    global GANCHO, TECLAS, ERROS
    para(); ERROS = 0; TECLAS = [tecla('F'), tecla('Gamepad_FaceButton_Top')]; GANCHO = unreal.register_slate_post_tick_callback(tique); unreal.log('fatia1: ligada. Aperte Play')
def para():
    global GANCHO, PARTIDA
    if GANCHO: unreal.unregister_slate_post_tick_callback(GANCHO)
    GANCHO = PARTIDA = None
if __name__ == '__main__': liga() if unreal else print('Fora da Unreal: python testes/fatia1.py')
