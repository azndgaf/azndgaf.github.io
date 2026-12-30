# Prova de colisão da Fatia 1 (NIVEL-DA-LOJA, parte 3). Roda durante o Play, no editor. Parte da cama e acha todo lugar aonde a cápsula do jogador chega;
# em cada passo compara o que segura com o que se vê. Devolve: atravessa, parede invisível, flutua ou afunda, buraco. Meta: zero.
import collections, math, time
import unreal
SL, ND, TT = unreal.SystemLibrary, unreal.DrawDebugTrace.NONE, unreal.TraceTypeQuery.TRACE_TYPE_QUERY1; V3 = unreal.Vector
R, H, CEL, DEGRAU, QUEDA = 30., 90., 25., 24., 420.
MOLE = ('fio', 'planta', 'folha', 'roupa', 'cortin', 'manta', 'lencol', 'camiseta', 'calca', 'varal', 'rede', 'luz', 'aceso', 'pipa', 'toalha', 'pano', 'lona', 'bandeirinha', 'horta', 'mancha', 'papel', 'FD_moita', 'FD_capim', 'saia_chao')      # o corpo passa por dentro mesmo
def nome(c): return '%s | %s' % (c.get_owner().get_actor_label() if hasattr(c.get_owner(), 'get_actor_label') else c.get_owner().get_name(), c.static_mesh.get_name() if isinstance(c, unreal.StaticMeshComponent) and c.static_mesh else c.get_name())
def bate(h): t = h.to_tuple(); return dict(ini=t[1], t=t[2], d=t[3], p=t[5], n=t[7], c=next((x for x in t if isinstance(x, unreal.PrimitiveComponent)), None))
def mundo_pronto(w, p):                                  # o que se vê e não segura vira do tipo Vehicle, que só esta prova enxerga; vale só neste Play
    fant = []
    for a in unreal.GameplayStatics.get_all_actors_of_class(w, unreal.Actor):
        if a == p: continue
        for c in a.get_components_by_class(unreal.StaticMeshComponent):
            if c.static_mesh and c.is_visible() and not a.get_editor_property('hidden') and (not a.get_actor_enable_collision() or c.get_collision_enabled() == unreal.CollisionEnabled.NO_COLLISION or c.get_collision_response_to_channel(unreal.CollisionChannel.ECC_PAWN) != unreal.CollisionResponseType.ECR_BLOCK) and not isinstance(c, unreal.InstancedStaticMeshComponent):
                a.set_actor_enable_collision(True); c.set_collision_enabled(unreal.CollisionEnabled.QUERY_ONLY); c.set_collision_object_type(unreal.CollisionChannel.ECC_VEHICLE); c.set_collision_response_to_all_channels(unreal.CollisionResponseType.ECR_IGNORE); c.set_collision_response_to_channel(unreal.CollisionChannel.ECC_CAMERA, unreal.CollisionResponseType.ECR_BLOCK); fant.append(c)
    return fant
async def anda(w, p, dormir, limite=150000, tempo=400, ignora=(), partidas=(), raio=7000.):
    fora = [p]+list(ignora); VE = [unreal.ObjectTypeQuery.OBJECT_TYPE_QUERY5]; CAM = unreal.TraceTypeQuery.TRACE_TYPE_QUERY2
    def perfil(a, b, cx, r=R, h=H): x = SL.capsule_trace_single_by_profile(w, a, b, r, h, 'Pawn', cx, fora, ND, True); return bate(x) if x else None
    def visto(a, b, r=R-4, h=H-6): x = SL.capsule_trace_single_for_objects(w, a, b, r, h, VE, True, fora, ND, True); return bate(x) if x else None
    l = p.get_actor_location(); c0 = p.get_components_by_class(unreal.CapsuleComponent)[0].get_scaled_capsule_half_height(); g = perfil(V3(l.x, l.y, l.z+5), V3(l.x, l.y, l.z-80), False)
    z0 = l.z+5-(g['d'] if g else 5)-H; ini = (round(l.x/CEL), round(l.y/CEL)); fila = collections.deque([(ini[0], ini[1], z0)]); vi = {(ini[0], ini[1], round(z0/50)): z0}
    out = dict(atravessa={}, invisivel={}, chao={}, buraco=[], bloqueia=collections.Counter()); t0 = time.time(); n = 0; fugiu = []; pai = {}
    for q in partidas:                                   # pontos do caminho de verdade (x, y, z do pé): o vão da porta é mais justo que a grade
        i = (round(q[0]/CEL), round(q[1]/CEL)); g = perfil(V3(q[0], q[1], q[2]+H+30), V3(q[0], q[1], q[2]-60), False)
        if g and not g['ini']: zq = q[2]+30-g['d']; fila.append((i[0], i[1], zq)); vi[(i[0], i[1], round(zq/50))] = zq
    def poe(d, c, x, y, z, v): k = nome(c) if c else '?'; e = d.setdefault(k, [0, 0, None]); e[0] += 1; (abs(v) > abs(e[1])) and e.__setitem__(1, round(v, 1)); e[2] = e[2] or [round(x), round(y), round(z)]
    while fila and n < limite and time.time()-t0 < tempo:
        ix, iy, z = fila.popleft(); n += 1; x, y = ix*CEL, iy*CEL
        if n % 400 == 0: await dormir(.01)
        if math.hypot(x-l.x, y-l.y) > raio: fugiu.append([round(x), round(y), round(z)]); continue
        # chão: o que segura o pé contra o que se vê debaixo dele
        a, b = V3(x, y, z+60), V3(x, y, z-60); s = SL.line_trace_single_by_profile(w, a, b, 'Pawn', False, fora, ND, True); v = SL.line_trace_single_by_profile(w, a, b, 'Pawn', True, fora, ND, True); f = SL.line_trace_single_for_objects(w, a, b, VE, True, fora, ND, True)
        s, v, f = (bate(k) if k else None for k in (s, v, f))
        if s and v and abs(s['p'].z-v['p'].z) > 3: poe(out['chao'], s['c'], x, y, z, s['p'].z-v['p'].z)
        if s and f and f['p'].z-s['p'].z > 4 and not any(m in nome(f['c']) for m in MOLE): poe(out['atravessa'], f['c'], x, y, z, f['p'].z-s['p'].z)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            X_, Y_ = (ix+dx)*CEL, (iy+dy)*CEL; A, B = V3(x, y, z+H+DEGRAU), V3(X_, Y_, z+H+DEGRAU); k = perfil(A, B, False)
            if k:
                if k['c']: out['bloqueia'][nome(k['c'])] += 1
                q = perfil(A, V3(x+dx*(CEL+12), y+dy*(CEL+12), A.z), True, R-1)
                if not q and k['c'] and not visto(A, V3(x+dx*(CEL+12), y+dy*(CEL+12), A.z), R, H): poe(out['invisivel'], k['c'], X_, Y_, z, 12)
                continue
            q = perfil(A, B, True, R-6, H-4)
            if q and q['c']: poe(out['atravessa'], q['c'], X_, Y_, z, 0)
            q = visto(A, B)
            if q and q['c'] and not any(m in nome(q['c']) for m in MOLE): poe(out['atravessa'], q['c'], X_, Y_, z, 0)
            g = perfil(B, V3(X_, Y_, z+H-QUEDA), False)
            if not g:
                if not out['buraco']:                    # por onde ele chegou até o primeiro buraco
                    k = (ix, iy, round(z/50)); tr = []
                    while k in pai and len(tr) < 400: tr.append([k[0]*CEL, k[1]*CEL, round(vi[k])]); k = pai[k]
                    out['trilha do buraco'] = tr[:40:2]
                out['buraco'].append([round(X_), round(Y_), round(z)]); continue
            zn = B.z-g['d']-H; ch = (ix+dx, iy+dy, round(zn/50))
            if ch in vi or (ix+dx, iy+dy, ch[2]+1) in vi and abs(vi[(ix+dx, iy+dy, ch[2]+1)]-zn) < 30 or (ix+dx, iy+dy, ch[2]-1) in vi and abs(vi[(ix+dx, iy+dy, ch[2]-1)]-zn) < 30: continue
            vi[ch] = zn; pai[ch] = next((q for q in ((ix, iy, round(z/50)), (ix, iy, round(z/50)+1), (ix, iy, round(z/50)-1)) if q in vi), None); fila.append((ix+dx, iy+dy, zn))
    out['celulas'] = n; out['saiu do raio'] = [len(fugiu)]+fugiu[::max(1, len(fugiu)//8)][:8]; vi_ = vi; out['acabou'] = not fila; out['s'] = round(time.time()-t0); P = [(k[0]*CEL, k[1]*CEL, z) for k, z in vi.items()]; out['alcance'] = [[round(min(q[i] for q in P)), round(max(q[i] for q in P))] for i in range(3)]; out['buracos'] = len(out['buraco']); out['buraco_todos'] = out['buraco']; out['buraco'] = out['buraco'][:12]; out['fugiu_todos'] = fugiu; out['pontos'] = P
    return out
SOLIDO = ('fundo_blocos_a', 'fundo_blocos_b', 'cadeira_de_fio', 'placa_horta'); TRONCO = {'sib_adulta': 24, 'sib_larga': 26, 'sib_nova': 9, 'embauba': 12, 'jeriva': 14, 'bananeira': 12}
def conserta():                                          # no editor, fora do Play. Pode rodar de novo quantas vezes quiser
    r = dict(solido=[], tronco=[]); E = unreal.EditorAssetLibrary; ES = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem); feito = set()
    for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
        n = a.get_actor_label()
        if n in SOLIDO:
            for c in a.get_components_by_class(unreal.StaticMeshComponent):
                m = c.static_mesh
                if not m: continue
                if m.get_path_name() not in feito: feito.add(m.get_path_name()); m.get_editor_property('body_setup').set_editor_property('collision_trace_flag', unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE); E.save_loaded_asset(m, False)
                a.set_actor_enable_collision(True); c.set_collision_profile_name('BlockAll'); r['solido'].append(n)
        if n == 'fundo_plantas':
            for c in a.get_components_by_class(unreal.InstancedStaticMeshComponent):
                m = c.static_mesh; k = next((v for q, v in TRONCO.items() if q in m.get_name()), None)
                if not k: c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); continue
                b = m.get_editor_property('body_setup'); s = unreal.KSphylElem(); s.set_editor_property('center', unreal.Vector(0, 0, 110)); s.set_editor_property('radius', float(k)); s.set_editor_property('length', 220.-2*k)
                g = b.get_editor_property('agg_geom'); [g.set_editor_property(q, []) for q in ('box_elems', 'convex_elems', 'sphere_elems')]; g.set_editor_property('sphyl_elems', [s]); b.set_editor_property('agg_geom', g); b.set_editor_property('collision_trace_flag', unreal.CollisionTraceFlag.CTF_USE_DEFAULT); E.save_loaded_asset(m, False)
                a.set_actor_enable_collision(True); c.set_collision_profile_name('BlockAll'); r['tronco'].append([m.get_name(), c.get_instance_count()])
    return r
def remenda(raio=95., passo=100., destino='/Game/Fatia1/Fundo/remendo_grama', vira=False):      # onde não há chão nenhum em volta da casa, põe grama na altura dos vizinhos. É visível e sólida
    EA = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); E = unreal.EditorAssetLibrary; A = {a.get_actor_label(): a for a in EA.get_all_level_actors()}
    if 'fundo_remendo' in A: EA.destroy_actor(A.pop('fundo_remendo'))
    c = A['chao'].get_actor_location(); o, _ = A['chao'].get_actor_bounds(False); N = int(raio*100/passo); Z = {}; CH = ('grama', 'chao', 'rua', 'mata', 'blocos', 'piso', 'calcada', 'laje', 'quintal')
    fora = [a for n, a in A.items() if n == 'fundo_plantas']
    for i in range(-N, N+1):
        for j in range(-N, N+1):
            x, y = o.x+i*passo, o.y+j*passo; h = SL.line_trace_single(w, V3(x, y, 6000), V3(x, y, -4000), TT, True, fora, ND, True); h = bate(h) if h else None; Z[i, j] = h['p'].z if h else None
    falta = {k for k, z in Z.items() if z is None}; so = {k for k in Z if k not in falta}
    # telhado não serve de vizinho: a altura vem de baixo, do chão mais perto que tenha chão em toda a volta
    baixo = {}
    for (i, j) in falta:
        for a in range(-2, 3):
            for b in range(-2, 3):
                k = (i+a, j+b)
                if k in so and k not in baixo:
                    x, y, zt, zs = o.x+k[0]*passo, o.y+k[1]*passo, 6000., []
                    while len(zs) < 30:                  # desce furando laje por laje: vale a mais baixa
                        q = SL.line_trace_single(w, V3(x, y, zt), V3(x, y, -4000), TT, True, fora, ND, True); q = bate(q) if q else None
                        if not q: break
                        zs.append(q['p'].z); zt = q['p'].z-3
                    baixo[k] = min(zs)
    med = sorted(baixo.values()); baixo = {k: z for k, z in baixo.items() if z < sorted(q for p_, q in baixo.items() if abs(p_[0]-k[0]) < 800/passo and abs(p_[1]-k[1]) < 800/passo)[0]+250}; F = dict(baixo); at = [(k, z) for k, z in baixo.items()]
    H_ = {k: None for k in falta}; borda = set(baixo); 
    for k in falta:
        v = sorted((((k[0]-q[0])**2+(k[1]-q[1])**2), z) for q, z in at if abs(k[0]-q[0]) < 1400/passo and abs(k[1]-q[1]) < 1400/passo)[:6]
        if v: s = sum(1/d for d, _ in v); H_[k] = sum(z/d for d, z in v)/s
    F.update({k: z for k, z in H_.items() if z is not None}); quad = [(i, j) for (i, j) in F if all(q in F for q in ((i+1, j), (i, j+1), (i+1, j+1))) and any(H_.get(q) is not None for q in ((i, j), (i+1, j), (i, j+1), (i+1, j+1)))]
    P = sorted({q for (i, j) in quad for q in ((i, j), (i+1, j), (i, j+1), (i+1, j+1))}); ix = {k: n for n, k in enumerate(P)}
    vs = [V3(k[0]*passo, k[1]*passo, F[k]-o.z-(8 if k in baixo else 0)) for k in P]; ts = []      # na emenda desce 8 cm, para não brigar com o chão que já existe
    for (i, j) in quad: a, b, c_, d = ix[i, j], ix[i+1, j], ix[i, j+1], ix[i+1, j+1]; ts += [unreal.IntVector(a, c_, b), unreal.IntVector(b, c_, d)] if vira else [unreal.IntVector(a, b, c_), unreal.IntVector(b, d, c_)]
    if not quad: return dict(falta=len(falta), quad=0)
    G, Li = unreal.GeometryScript_MeshEdits, unreal.GeometryScript_List; m = unreal.DynamicMesh(); G.add_vertices_to_mesh(m, Li.convert_array_to_vector_list(vs)); G.add_triangles_to_mesh(m, Li.convert_array_to_triangle_list(ts)); unreal.GeometryScript_Normals.recompute_normals(m, unreal.GeometryScriptCalculateNormalsOptions())
    unreal.GeometryScript_UVs.set_mesh_u_vs_from_planar_projection(m, 0, unreal.Transform(scale=V3(300, 300, 300)), unreal.GeometryScriptMeshSelection())
    if E.does_asset_exist(destino): E.delete_asset(destino)
    r = unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(m, destino, unreal.GeometryScriptCreateNewStaticMeshAssetOptions()); sm = r[0] if isinstance(r, tuple) else r
    mats = [k for k in A['fundo_blocos_b'].get_component_by_class(unreal.StaticMeshComponent).get_materials() if k and 'grama' in k.get_name().lower()] or [k for a in A.values() for q in a.get_components_by_class(unreal.StaticMeshComponent) for k in q.get_materials() if k and 'grama' in k.get_name().lower()][:1]
    sm.set_material(0, mats[0]); sm.get_editor_property('body_setup').set_editor_property('collision_trace_flag', unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE); E.save_loaded_asset(sm, False)
    a = EA.spawn_actor_from_object(sm, o); a.set_actor_label('fundo_remendo'); a.set_folder_path('Fatia1/fundo'); a.get_component_by_class(unreal.StaticMeshComponent).set_collision_profile_name('BlockAll'); a.tags = ['F1_fundo']; pega = 0; meio = [q for q in quad if H_.get(q) is not None][::max(1, len(quad)//60)]
    for (i, j) in meio: x, y = o.x+(i+.4)*passo, o.y+(j+.4)*passo; h = SL.line_trace_single(w, V3(x, y, 6000), V3(x, y, -4000), TT, True, fora, ND, True); pega += bool(h)
    if pega < len(meio)*.7 and not vira: return remenda(raio, passo, destino, True)
    return dict(vira=vira, pega=[pega, len(meio)], falta=len(falta), quadrados=len(quad), material=mats[0].get_name(), z=[round(med[0]), round(med[-1])])
async def corre(w, p, pontos, dormir, centro, perto=4500., quantos=260):      # o boneco de verdade corre contra a beirada de tudo que barra e volta. Devolve onde atravessou, prendeu ou caiu
    m = p.get_components_by_class(unreal.CharacterMovementComponent)[0]; C = {}; [C.setdefault((round(x/CEL), round(y/CEL)), []).append(z) for x, y, z in pontos]
    ha = lambda x, y, z, f=2: any(abs(q-z) < 60 for a in range(-f, f+1) for b in range(-f, f+1) for q in C.get((round(x/CEL)+a, round(y/CEL)+b), []))
    B = []
    for x, y, z in pontos:
        if math.hypot(x-centro.x, y-centro.y) > perto: continue
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if not ha(x+dx*CEL*2, y+dy*CEL*2, z, 0) and not ha(x+dx*CEL, y+dy*CEL, z, 0): B.append((x, y, z, dx, dy))
    B.sort(key=lambda b: (round(b[2]/250), round(b[0]/200), b[1])); B = B[::max(1, len(B)//quantos)]; r = dict(beiradas=len(B), atravessou=[], prendeu=[], esbarra=[], caiu=[]); est = dict(d=None)
    h = unreal.register_slate_post_tick_callback(lambda dt: est['d'] and p.add_movement_input(V3(est['d'][0], est['d'][1], 0), 1., True)); m.max_walk_speed = 330.
    try:
        for x, y, z, dx, dy in B:
            est['d'] = None; m.stop_movement_immediately(); p.set_actor_location(V3(x-dx*0, y-dy*0, z+H+4), False, True); await dormir(.12); a = p.get_actor_location(); est['d'] = (dx, dy); await dormir(.55); b = p.get_actor_location(); est['d'] = (-dx, -dy); await dormir(.5); c = p.get_actor_location(); est['d'] = None
            ob = SL.capsule_trace_single_by_profile(w, V3(x, y, z+H+DEGRAU), V3(x+dx*60, y+dy*60, z+H+DEGRAU), R, H, 'Pawn', False, [p], ND, True); q = nome(bate(ob)['c']) if ob and bate(ob)['c'] else '?'; i = [round(x), round(y), round(z), dx, dy, q[:50]]
            if b.z < z-200: r['caiu'].append(i)
            elif not ha(b.x, b.y, b.z-H): r['atravessou'].append(i+[round(math.hypot(b.x-a.x, b.y-a.y))])
            elif math.hypot(c.x-b.x, c.y-b.y) < 12:      # preso mesmo é quem não sai para lado nenhum
                sai = 0
                for k in range(8):
                    t = math.radians(45*k); est['d'] = (math.cos(t), math.sin(t)); await dormir(.4); e = p.get_actor_location(); sai = max(sai, math.hypot(e.x-c.x, e.y-c.y))
                    if sai > 40: break
                est['d'] = None
                r['prendeu' if sai < 40 else 'esbarra'].append(i+[round(sai)])
    finally: unreal.unregister_slate_post_tick_callback(h)
    return r
