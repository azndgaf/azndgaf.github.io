# python campo/unreal/fatia1/testes/fatia1.py      anda da cama até a esquina e volta, abrindo tudo, com as malhas de verdade
import sys, os, json, math, heapq, types
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '..', '..', 'ferramentas'); sys.path[:0] = [F, os.path.join(D, '..')]; import importlib.util as _u; _s = _u.spec_from_file_location('unreal_falso', os.path.join(F, 'testes', 'unreal_falso.py')); U = _u.module_from_spec(_s); _s.loader.exec_module(U); sys.modules['unreal'] = U; import importa_trecho as I, interacao as X
n = bons = 0
def ok(q, c, v=''):
    global n, bons; n += 1; bons += bool(c); c or print('  FALHOU:', q, v)
J = X.receita(); E = X.Espaco(J); casa = json.load(open(I.PRONTOS+'/palmeiral/casa.json', encoding='utf8')); S = J['sala']
# ---------- lugar
g = I.Gltf(I.PRONTOS+'/base/conjunto-rua-4/chao.gltf'); c = I.Gltf(os.path.join(D, '..', 'chao.gltf'))
def area(G, dentro):
    s = 0
    for no, o in G.nos.items():
        for x, y, z, ix in G.triangulos(no):
            for k in range(0, len(ix), 3): P = [X.mais((x[i], y[i], z[i]), o['t']) for i in ix[k:k+3]]; a = abs((P[1][0]-P[0][0])*(P[2][2]-P[0][2])-(P[2][0]-P[0][0])*(P[1][2]-P[0][2]))/2; m = E.local(tuple(sum(p[i] for p in P)/3 for i in range(3))); d = -7.83 < m[0] < 18.42 and 0 < m[2] < 6.6 or -7.83 < m[0] < -3.78 and -8.3 < m[2] < 0; s += a if d == dentro else 0
    return s
ok('o chão da base sai de baixo da fileira', area(c, True) < .01, area(c, True)); a0 = sum(area(g, k) for k in (True, False)); a1 = area(c, False); ok('e só dali: o resto da rua tem a mesma área', 180 < a0-a1 < 420, (a0, a1))
rua = [E.mundo((x, 0, 1.)) for x in (-3.8, 0, 3.6, 7.3, 11., 14.7, 18.4)]; ok('as seis casas ficam entre a Rua do Meio e o fim da fileira', all(107 < p[0] < 130 and -199 < p[2] < -192 for p in rua), rua); q = E.local(E.mundo((1, 2, 3))); ok('ida e volta do espaço', max(abs(a-b) for a, b in zip(q, (1, 2, 3))) < 1e-9)
# ---------- mundo para andar: caixas da casa e malhas de fora
B = [(tuple(a-m+s for a, m, s in zip(b['centro'], b['meio'], S)), tuple(a+m+s for a, m, s in zip(b['centro'], b['meio'], S))) for b in casa['colisao']]; solido = set(); C = .05
def risca(arq, nos, mundo=False, ig=()):
    G = I.Gltf(X.arquivo(arq))
    for no in (nos or G.nos):
        o = G.nos[no]; m = I.mat(o['q'], o['s'])
        for x, y, z, ix in G.triangulos(no):
            x, y, z = I.move(x, y, z, m, o['t'])
            for k in range(0, len(ix), 3):
                P = [(x[i], y[i], z[i]) for i in ix[k:k+3]]; P = [E.local(p) for p in P] if mundo else P
                if max(p[1] for p in P) < .33 or min(p[1] for p in P) > 1.7: continue
                L = max(math.dist(P[0], P[1]), math.dist(P[1], P[2]), math.dist(P[0], P[2])); N = max(1, int(L/C)+1)
                for a in range(N+1):
                    for b in range(N+1-a): u, v = a/N, b/N; w = tuple(P[0][i]+(P[1][i]-P[0][i])*u+(P[2][i]-P[0][i])*v for i in range(3)); .33 < w[1] < 1.7 and solido.add((math.floor(w[0]/C), math.floor(w[2]/C)))
risca('palmeiral-frente/parede', None); risca('palmeiral-frente/pecas', [k for k in I.Gltf(X.arquivo('palmeiral-frente/pecas')).nos if k not in J['some']['palmeiral-frente']]); risca('palmeiral-fileira/casas', None); risca('palmeiral-fileira/grades', None); risca('palmeiral-fileira-2/casas', None); risca('base/conjunto-rua-4/rua', [k for k in I.Gltf(X.arquivo('base/conjunto-rua-4/rua')).nos if k != 'fios'], True)
R = .24
def segs(G):                                             # folhas das portas agora, com a altura
    return [(f.pivo, f.ponta(m.graus(f)), f.pivo[1]) for m in G.moveis if m.passa for f in m.folhas]
def chao(x, z, pe):
    t = None
    for lo, hi in B:
        if lo[0] <= x <= hi[0] and lo[2] <= z <= hi[2] and hi[1] <= pe+.45 and (t is None or hi[1] > t): t = hi[1]
    return 0. if t is None or t < 0 and z > 0 else t
def livre(x, z, pe, L):
    for lo, hi in B:
        if hi[1] > pe+.45 and lo[1] < pe+1.75 and math.hypot(max(lo[0]-x, 0, x-hi[0]), max(lo[2]-z, 0, z-hi[2])) < R: return False
    if pe < 1:
        r = int(R/C); i, k = math.floor(x/C), math.floor(z/C)
        if any((i+a, k+b) in solido for a in range(-r, r+1) for b in range(-r, r+1) if a*a+b*b <= r*r): return False
    return all(abs(y-pe) > 1.6 or X.perto_do_segmento((x, 0, z), a, b)[0] >= R+.02 for a, b, y in L)
def caminho(de, ate, L, teto=120000):                    # A* de 5 em 5 cm, com degrau de até 45 cm, o padrão da Unreal
    k0 = (round(de[0]/C), round(de[2]/C), round(de[1]*20)); fila = [(0, 0, k0, None, de[1])]; veio = {}
    while fila and len(veio) < teto:
        f, d, k, pai, pe = heapq.heappop(fila)
        if k in veio: continue
        veio[k] = (pai, pe); x, z = k[0]*C, k[1]*C
        if math.hypot(x-ate[0], z-ate[2]) < .12 and abs(pe-ate[1]) < .4:
            r = []
            while k: r.append((k[0]*C, veio[k][1], k[1]*C)); k = veio[k][0]
            return r[::-1]
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            nx, nz = (k[0]+a)*C, (k[1]+b)*C; np = chao(nx, nz, pe)
            if np is None or np < pe-.45 or not livre(nx, nz, np, L): continue
            nk = (k[0]+a, k[1]+b, round(np*20)); nk in veio or heapq.heappush(fila, (d+math.hypot(a, b)*C+math.hypot(nx-ate[0], nz-ate[2]), d+math.hypot(a, b)*C, nk, k, np))
G = X.Jogo(J); de = tuple(J['comeca']['pos']); esq = tuple(J['esquina'])
ok('ele começa de pé num lugar livre', livre(de[0], de[2], de[1], segs(G)), de); ok('fechado, não sai de casa', caminho(de, esq, segs(G)) is None)
def abre(G, id, pos):                                    # chega perto, olha para a maçaneta, aperta F e espera. Se a folha empurrar, ele anda para onde ela manda
    m = next(x for x in G.moveis if x.id == id); melhor = min((f.macaneta(m.graus(f)) for f in m.folhas), key=lambda p: math.dist(p, pos)); o = (melhor[0]-pos[0], melhor[1]-pos[1]-X.OLHO, melhor[2]-pos[2]); al = G.olhando(pos, o)
    if not al or al[1] != id or not al[3]: return None, 'não ofereceu: %s a %.2f' % (al, math.dist((pos[0], pos[2]), (melhor[0], melhor[2])))
    antes = m.aberto; G.usa(); t = 0; furou = 0
    while m.t < 1 and t < 8:
        e = G.passo(1/60, pos); t += 1/60; x, z = pos[0]+e[0]*1.2/60, pos[2]+e[1]*1.2/60
        if e != (0., 0.) and livre(x, z, pos[1], []): pos = (x, pos[1], z)
        furou += any(X.perto_do_segmento(pos, a, b)[0] < .2 for a, b, y in segs(G) if abs(y-pos[1]) < 1.6)
    return pos, None if m.aberto != antes and not furou else 'voltou ou atravessou (%d)' % furou
def ate(G, pos, alvo, folga=.0):
    c = caminho(pos, alvo, segs(G)); return c
def viagem(G, pos, alvo, portas):                        # anda até onde dá; se travou, abre a próxima porta da lista
    andou = 0; usou = []
    for id in portas+[None]:
        c = caminho(pos, alvo, segs(G))
        if c: return c[-1], andou+len(c)*C, usou, None
        if id is None: return pos, andou, usou, 'sem caminho'
        m = next(x for x in G.moveis if x.id == id)
        if m.aberto: continue
        h = [f.macaneta(m.graus(f)) for f in m.folhas]; h = min(h, key=lambda p: math.dist(p, pos)); achou = None
        erro = 'não chega na '+id
        for r in (.7, .85, .55):
            for a in range(0, 360, 20):
                p = (h[0]+r*math.cos(math.radians(a)), m.folhas[0].pivo[1], h[2]+r*math.sin(math.radians(a))); p = (p[0], chao(p[0], p[2], p[1]+.1), p[2])
                c = caminho(pos, p, segs(G), 60000) if livre(p[0], p[2], p[1], segs(G)) else None
                if not c: continue
                q, erro = abre(G, id, c[-1]); andou += len(c)*C; pos = q or c[-1]
                if not erro: break
                if q: G.moveis and [G.passo(.05, (0, -9, 0)) for _ in range(60)]      # espera a folha voltar
            if not erro: break
        if erro: return pos, andou, usou, erro
        usou.append(id)
p, m, us, er = viagem(G, de, esq, ['porta_quarto', 'porta_rua', 'portao']); print('  da cama à esquina: %.0f m, abrindo %s' % (m, us)); ok('da cama até a esquina', er is None, er)
p2, m2, u2, er = viagem(G, p, de, []) if er is None else (0, 0, 0, er); ok('e volta para a cama, com tudo aberto', er is None, er)
H = X.Jogo(J); _, _, us, er = viagem(H, de, (1.7+S[0], .1, -11+S[2]), ['porta_quarto', 'porta_quintal']); print('  da cama ao quintal, abrindo %s' % us); ok('até o quintal', er is None, er)
deg = sorted({round(b['centro'][1]+b['meio'][1], 3) for b in casa['colisao'] if b['nome'] == 'escada'}); ok('escada: 14 degraus de 18 cm, sem salto', all(abs(b-a-.18) < .002 for a, b in zip(deg, deg[1:])) and abs(2.7-deg[-1]) < .19 and len(deg) == 14, deg)
# ---------- cada porta, dos dois lados, abre e fecha sem furar ninguém
for m in J['abre']:
    if not m['passa']: continue
    K = X.Jogo(J); M = next(x for x in K.moveis if x.id == m['id']); ruim = []; testes = 0
    for a in range(0, 360, 30):
        for r in (.45, .75):
            f = M.folhas[0]; h = f.macaneta(M.graus(f)); p = (h[0]+r*math.cos(math.radians(a)), f.pivo[1], h[2]+r*math.sin(math.radians(a)))
            if not livre(p[0], p[2], p[1], segs(K)): continue
            K2 = X.Jogo(J); q, e = abre(K2, m['id'], p); testes += 1
            if e and not e.startswith('não ofereceu') and 'voltou ou atravessou (0)' not in e: ruim.append((a, r, e))
    ok('%s nunca atravessa o corpo' % m['id'], not ruim and testes, (testes, ruim[:3]))
# ---------- luz, geladeira e portão
K = X.Jogo(J); luz = lambda i: next(x for x in J['interruptores'] if x['id'] == i)
def toca(K, i): p = luz(i)['pos']; pe = 2.8 if p[1] > 2.8 else .1; q = (p[0]+.5, pe, p[2]+.1) if i in ('tv', 'abajur') else (p[0]-.5, pe, p[2]) if i == 'quarto' else (p[0], pe, p[2]+(.5 if i in ('cozinha',) else .5)*(1 if i in ('corredor', 'quintal') else -1)); al = K.olhando(q, X.menos(p, X.mais(q, (0, X.OLHO, 0)))); return al and al[1] == i and K.usa()
antes = dict(K.luz); ok('começa na versão de antes: TV e lâmpada fria acesas, nada da outra', K.luz['tv'] and K.luz['quarto'] and not K.luz['abajur'] and not K.luz['quarto_quente'] and not K.luz['poste_da_rua'])
for i in ('sala', 'cozinha', 'quintal', 'quarto', 'corredor', 'fundos', 'tv'): r = toca(K, i); i == 'fundos' or ok('interruptor: '+i, r == i, r)
ok('interruptor apaga', not any(K.luz[k] for k in ('mesa', 'pia', 'quintal', 'quarto', 'corredor', 'banheiro', 'tv'))); toca(K, 'quarto'); ok('e acende só o que é desta versão', K.luz['quarto'] and not K.luz['quarto_quente']); ok('na versão de antes o quarto dos fundos não tem lâmpada: o interruptor não se oferece', not any(o['id'] == 'fundos' for t, o, _ in K.pontos() if t == 'luz'))
f = [x for x in K.moveis if x.id == 'portao'][0]; a, b = (x.ponta(0) for x in f.folhas); print('  vão entre as folhas do portão fechado: %.0f cm' % (abs(a[0]-b[0])*100)); ok('portão: duas folhas, abrem para dentro', all(x.ponta(x.abre)[2] < x.pivo[2]-.6 for x in f.folhas)); z = [x for x in K.moveis if x.id == 'porta_rua'][0]; ok('porta da rua abre para dentro', z.folhas[0].ponta(88)[2] < z.folhas[0].pivo[2]-.6); ok('a folha de fora anda com a de dentro', ['palmeiral-frente/porta', 'porta_por_fora'] in z.folhas[0].pecas)
# ---------- a casca, com a Unreal de mentira
U.Actor.get_actor_quat = lambda s: types.SimpleNamespace(**dict(zip('xyzw', s.r.q))); U.Actor.set_actor_rotation = lambda s, r, t: setattr(s, 'r', r) if isinstance(r, U.Rotator) else None; U.Actor.set_actor_location = lambda s, l, a, b: setattr(s, 'loc', l); U.LocalLightComponent.set_visibility = lambda s, v, p: setattr(s, 'vis', v); U.LocalLightComponent.is_visible = lambda s: getattr(s, 'vis', True)
class PlayerStart(U.Actor): pass
class Cap(U.Comp): get_scaled_capsule_half_height = lambda s: 90
U.PlayerStart, U.CapsuleComponent = PlayerStart, Cap
class Key(U.Obj): PROPS = dict(key_name='None')
U.Key = Key; vel = U.EditorActorSubsystem.spawn_actor_from_class; U.EditorActorSubsystem.spawn_actor_from_class = lambda s, k, l: vel(s, k, l) if k is not PlayerStart else (lambda a: (setattr(a, 'loc', l), U.ATORES.append(a), a)[2])(PlayerStart([])); G0 = []; U.register_slate_post_tick_callback = lambda f: (G0.append(f), 7)[1]; U.unregister_slate_post_tick_callback = lambda h: G0.clear()
for nm in ('Cube', 'Sphere'): b = U.StaticMesh('/Engine/BasicShapes/'+nm); b.lo, b.hi, b.slots, b.mats = [-50]*3, [50]*3, [], []; U.ASSETS['/Engine/BasicShapes/'+nm] = b
def poe(arq, assa=False):
    j = json.load(open(X.arquivo(arq)))
    for no in j['nodes']:
        if 'mesh' not in no: continue
        m = U.poe_malha('/Game/F/%s_%s' % (arq.replace('/', '_'), no['name']), j, no, assa); t, q = E.no(arq.split('/')[0], dict(t=(0, 0, 0) if assa else no.get('translation', (0, 0, 0)), q=(0, 0, 0, 1))); a = U.EditorActorSubsystem().spawn_actor_from_object(m, U.Vector(*I.ue(t))); a.r = U.Rotator(I.ue_quat(q))
for assa in (False, True):
    U.ATORES.clear(); [poe(a, assa) for a in ('palmeiral/mexem', 'palmeiral/cima_mexem', 'palmeiral-frente/porta', 'fatia1/portao')]; r = X.liga(J); k = len(U.ATORES); so = [x for x in r['faltou'] if 'leva' not in x]; ok('acha as onze peças%s' % (' com o lugar assado na malha' if assa else ''), not so, so); X.liga(J); ok('rodar de novo não duplica', len(U.ATORES) == k)
    pawn = types.SimpleNamespace(l=None, get_actor_location=lambda: pawn.l, get_components_by_class=lambda c: [Cap()], add_movement_input=lambda *a: None); ap = [False]; ctl = types.SimpleNamespace(get_control_rotation=lambda: types.SimpleNamespace(yaw=yaw[0], pitch=yaw[1]), is_input_key_down=lambda k: ap[0] and k.p['key_name'] == 'F'); yaw = [0, 0]
    U.GameplayStatics = types.SimpleNamespace(get_player_pawn=lambda w, i: pawn, get_player_controller=lambda w, i: ctl, get_all_actors_of_class=lambda w, c: list(U.ATORES)); U.UnrealEditorSubsystem.get_game_world = lambda s: 'jogo'
    pr = next(a for a in U.ATORES if X.MV+'porta_rua:0' in I.tags(a) and I.malha_unica(a)[1].get_name().endswith('porta_rua')); fo = next(a for a in U.ATORES if I.malha_unica(a)[1] and I.malha_unica(a)[1].get_name().endswith('por_fora')); c0 = I.limites(pr); M = X.Jogo(J); h = next(x for x in M.moveis if x.id == 'porta_rua').folhas[0]; p = X.mais(h.macaneta(0), (.1, 0, -.75)); p = (p[0], .1, p[2]); v = E.ue(p); pawn.l = U.Vector(v[0], v[1], v[2]+90); d = X.gira(E.q, X.menos(h.macaneta(0), p)); yaw[:] = [math.degrees(math.atan2(d[2], d[0])), math.degrees(math.atan2(d[1]-X.OLHO, math.hypot(d[0], d[2])))]
    for i in range(3): X.tique(1/60)
    ap[0] = True; [X.tique(1/60) for i in range(200)]; ap[0] = False; X.tique(1/60); c1 = I.limites(pr); b = I.Gltf(X.arquivo('palmeiral/mexem')); esp = []; o = b.nos['porta_rua']; lo, hi = b.caixa('porta_rua'); g88 = X.quat((0, 1, 0), 88); esp = I.caixa([I.ue(E.mundo(X.mais(h.pivo, X.gira(g88, q)))) for q in I.cantos(lo, hi)])
    ok('F abre a porta da rua no lugar certo%s' % (', assado' if assa else ''), X.ERROS == 0 and I.longe(c1, c0) > 50 and all(abs((c1[0][i]+c1[1][i])-(esp[0][i]+esp[1][i])) < 1 for i in range(3)), (X.ERROS, c1, esp, U.LOG[-3:])); cf = I.limites(fo); ok('a folha de fora foi junto', math.dist([sum(x)/2 for x in zip(*cf)], [sum(x)/2 for x in zip(*c1)]) < 6)
    lz = next(a for a in U.ATORES if X.LU+'tv' in I.tags(a)); ok('luz da TV acesa e a do abajur não', lz.c[0].is_visible() and not next(a for a in U.ATORES if X.LU+'abajur' in I.tags(a)).c[0].is_visible())
print('%d de %d passaram' % (bons, n)); sys.exit(bons != n)
