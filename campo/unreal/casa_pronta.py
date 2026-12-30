# Põe uma casa pronta de prontos/<pasta> (com casa_NN.json) na Fatia 1. No editor, fora do Play: casa_pronta.poe('palmeiral-lado-b-1', '31', ['sobrado_094'])
# Forma: o desenho não segura ninguém; quem segura são as caixas de colisao.gltf. Porta trancada ganha a etiqueta F1_trancada, que o jogo lê.
import glob, json, os
import unreal as U
import montar_fatia1 as MF
I = MF.I; MOLE = ('chinelo', 'aviso', 'ferramentas', 'garrafa', 'vassoura', 'antena', 'cata_vento', 'mato', 'plantas', 'toalha', 'aceso')
def materiais(pasta, usa):                               # as mesmas receitas da fatia; textura repetida entra uma vez só
    est = MF.estado(); velha = list(MF.ORDEM); MF.ORDEM[:] = velha+([pasta] if pasta not in velha else [])
    try: mats, tex, _ = MF.materiais()
    finally: MF.ORDEM[:] = velha
    falta = sorted(set(usa)-set(mats)); usa = set(usa) & set(mats); E = U.EditorAssetLibrary; T = MF.traz_texturas(tex, {t for n in usa for t in mats[n]['T'].values()}, est, mats); col = MF.clima(est); MF.PRONTOS_MAT.clear(); MF.PRONTOS_MAT.update({k: x for k, x in est['arquivos'].items() if k.startswith('mat/') and E.does_asset_exist(MF.JOGO+'/Mat/'+k[4:])})
    MI = MF.instancias(mats, usa, T, col); est['arquivos'].update(MF.PRONTOS_MAT); MF.grava(est); return MI, falta
def poe(pasta, n, some=()):                              # n: número da casa, '31'
    MF.R = I.R = I.Rel(); EA = U.get_editor_subsystem(U.EditorActorSubsystem); sub = U.get_editor_subsystem(U.StaticMeshEditorSubsystem); d0 = os.path.join(MF.PRONTOS, *pasta.split('/')); ficha = json.load(open(os.path.join(d0, 'casa_%s.json' % n), encoding='utf8')); tag = 'F1_casa:'+n; L = MF.Lugar(ficha['onde']['pos'], MF.qy(ficha['onde']['giro'])); D = '/Game/Fatia1/Casas/casa_'+n; r = dict(casa=n, sumiu=[], pecas=0, caixas=0)
    for a in EA.get_all_level_actors():
        l = a.get_actor_label()
        if tag in [str(t) for t in a.tags]: EA.destroy_actor(a)
        elif any(l == s or l.startswith('caixa_'+s) for s in some): a.set_actor_hidden_in_game(True); [c.set_visibility(False) for c in a.get_components_by_class(U.PrimitiveComponent)]; a.set_actor_enable_collision(False); [c.set_collision_enabled(U.CollisionEnabled.NO_COLLISION) for c in a.get_components_by_class(U.PrimitiveComponent)]; r['sumiu'].append(l)
    G = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf8')) for f in glob.glob(os.path.join(d0, '*_%s.gltf' % n))}; col = G.pop('colisao_'+n, None) or json.load(open(os.path.join(d0, 'colisao.gltf'), encoding='utf8')); MI, r['falta'] = materiais(pasta, {m['name'] for j in G.values() for m in j.get('materials', [])}); ob = {p['no']: p for p in ficha['pecas']}
    def mundo(no): t = no.get('translation', (0, 0, 0)); q = no.get('rotation', (0, 0, 0, 1)); w = L*MF.Lugar(t, q); return U.Vector(*I.ue(w.t)), I.rot(w.q)
    for arq, j in G.items():
        dst = D+'/'+arq; I.importa(os.path.join(d0, arq+'.gltf'), dst, I.pilha(arq in ('fixo_'+n, 'mexe_'+n), False)); ms = {m.get_name(): m for m in I.assets(dst, U.StaticMesh)}
        for no in j['nodes']:
            ml = j['meshes'][no['mesh']]; m = ms.get(ml['name']) or ms.get(no['name']) or (ms.get(arq) or next(iter(ms.values()), None) if len(j['meshes']) == 1 else None)
            if not m: r.setdefault('sem malha', []).append(ml['name']); continue
            sm = list(m.get_editor_property('static_materials')); nomes = [j['materials'][p['material']]['name'] for p in ml['primitives']]; novo = []
            for k, x in enumerate(sm): sl = str(x.get_editor_property('material_slot_name')); x.set_editor_property('material_interface', MI.get(sl) or (MI.get(nomes[k]) if len(sm) == len(nomes) else None) or x.get_editor_property('material_interface')); novo.append(x)
            m.set_editor_property('static_materials', novo); ns = m.get_editor_property('nanite_settings'); quer = arq in ('fixo_'+n, 'mexe_'+n)
            if ns.get_editor_property('enabled') != quer: ns.set_editor_property('enabled', quer); sub.set_nanite_settings(m, ns, True)
            p, q = mundo(no); a = EA.spawn_actor_from_object(m, p, q); a.set_actor_label(no['name']); a.set_folder_path('Fatia1/casa '+n); c = a.static_mesh_component; mexe = ob.get(no['name'], {}).get('tipo') == 'mexe' and arq.startswith('mexe'); c.set_mobility(U.ComponentMobility.MOVABLE if mexe else U.ComponentMobility.STATIC); c.set_collision_profile_name('NoCollision'); a.set_actor_enable_collision(False); tg = [tag, 'F1_no:'+no['name']]
            R_ = ob.get(no['name'], {}).get('responde', '')
            if no['name'].startswith('porta_') and 'macaneta' not in no['name']: tg += ['F1_trancada:folha', 'F1_grupo:%s_porta' % n]
            if 'macaneta' in no['name']: tg += ['F1_trancada:macaneta', 'F1_grupo:%s_porta' % n]
            if 'cadeado' in R_ or no['name'].startswith('cadeado'): tg += ['F1_trancada:'+('cadeado' if no['name'].startswith('cadeado') else 'portao'), 'F1_grupo:%s_portao' % n]
            if 'helice' in no['name']: tg.append('F1_casa_helice')
            a.tags = tg; r['pecas'] += 1
    cubo = U.load_asset('/Engine/BasicShapes/Cube'); grade = {c['no'] for c in ficha.get('colisao', []) if c.get('grade')}
    for no in col['nodes'] if col else ():
        if any(k in no['name'] for k in ('chinelo', 'garrafa', 'vassoura')): continue
        ac = col['accessors'][col['meshes'][no['mesh']]['primitives'][0]['attributes']['POSITION']]; lo, hi = ac['min'], ac['max']; e = no.get('scale', (1, 1, 1)); w = L*MF.Lugar(no.get('translation', (0, 0, 0)), no.get('rotation', (0, 0, 0, 1))); p = w.p([(a+b)/2*k for a, b, k in zip(lo, hi, e)]); s = [(b-a)*k for a, b, k in zip(lo, hi, e)]
        a = EA.spawn_actor_from_object(cubo, U.Vector(*I.ue(p)), I.rot(w.q)); a.set_actor_scale3d(U.Vector(s[0], s[2], s[1])); a.set_actor_label('caixa_'+no['name'][4:]); a.set_folder_path('Fatia1/casa %s/caixas' % n); a.tags = [tag]; c = a.static_mesh_component; c.set_collision_profile_name('BlockAll'); a.set_actor_hidden_in_game(True); c.set_visibility(False); r['caixas'] += 1
        if no['name'] in grade: c.set_collision_response_to_channel(U.CollisionChannel.ECC_VISIBILITY, U.CollisionResponseType.ECR_IGNORE)
    for l in ficha.get('luzes', []):
        a = EA.spawn_actor_from_class(U.PointLight, U.Vector(*I.ue(L.p(l['pos'])))); a.set_actor_label(l['nome']); a.set_folder_path('Fatia1/casa '+n); a.tags = [tag, 'F1_liga:perto' if l.get('acende') else 'F1_liga:noite']; c = a.get_component_by_class(U.PointLightComponent); c.set_mobility(U.ComponentMobility.MOVABLE); c.set_intensity_units(U.LightUnits.LUMENS); c.set_intensity(l['lumens']); c.set_light_color(U.LinearColor(*l['cor'], 1)); c.set_source_radius(l['raio_m']*100); c.set_attenuation_radius(450.); c.set_cast_shadows(l['nome'].startswith(('bulbo', 'tubo'))); c.set_visibility(MF.LUZ == 1 and not l.get('acende'))
    U.EditorAssetLibrary.save_directory(D, True, True); r['avisos'] = [str(x)[:120] for x in (MF.R.faltou+MF.R.api)[:8]]; return r
