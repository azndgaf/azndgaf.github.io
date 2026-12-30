# O fundo da Rua do Meio: ruas vizinhas, blocos, favelinha, mata e o chão até longe. Cada conjunto vira UMA malha; mata e árvores são cópias.
# 1) fora da Unreal: python fundo_rua.py [conjunto]      2) no console Python: import fundo_rua; fundo_rua.poe()
import array, json, math, os, struct, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); PR = os.path.join(AQUI, 'prontos'); JOGO = '/Game/Fatia1/Fundo'; CASA = (113., -190.)
SAIDA = os.path.normpath(os.path.join(AQUI, '..', '..', '..', 'CrimeHediondo', 'Saved', 'Fatia1', 'fundo'))
B = 'base/conjunto-'; C3 = ('chao', 'predios', 'rua')
CONJ = {'ruas_1_2': [(B+'rua-1', C3), (B+'rua-2', C3)], 'rua_3': [(B+'rua-3', C3)], 'rua_5': [(B+'rua-5', C3)], 'ruas_6_7': [(B+'rua-6', C3), (B+'rua-7', C3)],
        'blocos_a': [(B+'blocos-a', C3), ('base/blocos-a', ('predio', 'janelas'))], 'blocos_b': [(B+'blocos-b', C3), ('base/blocos-b', ('predio', 'janelas'))],
        'portas_a': [('base/blocos-a', ('portas', 'escadas', 'ferro'))], 'portas_b': [('base/blocos-b', ('portas', 'escadas', 'ferro', 'patio', 'vida'))],      # sem elas o térreo dos blocos ficava aberto e oco
        'favelinha': [('base/favelinha', ('chao', 'predios'))], 'entrada': [(B+'entrada', C3)], 'mata': [('base/mata-1', ('chao',)), ('base/mata-2', ('chao',)), ('base/campo', ('chao', 'rua'))]}
MATA = [B+'rua-3', B+'rua-5', B+'rua-7', B+'blocos-a', B+'blocos-b', 'base/mata-1', 'base/mata-2', 'base/favelinha', 'base/campo']; LONGE_MOITA = 170.; TROCA = {'M_conj_vidro': 'M_conj_vidro_longe'}
FMT = {5126: 'f', 5123: 'H', 5125: 'I'}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
class G:
    def __init__(s, pasta, arq):
        s.f = os.path.join(PR, *pasta.split('/'), arq+'.gltf'); s.j = json.load(open(s.f, encoding='utf8')); s.b = [open(os.path.join(os.path.dirname(s.f), b['uri']), 'rb').read() for b in s.j['buffers']]
    def le(s, i):
        a = s.j['accessors'][i]; v = s.j['bufferViews'][a['bufferView']]; n = NC[a['type']]; r = array.array(FMT[a['componentType']]); t = r.itemsize*n; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); st = v.get('byteStride') or t; b = s.b[v['buffer']]
        r.frombytes(b[o:o+t*a['count']] if st == t else b''.join(b[o+k*st:o+k*st+t] for k in range(a['count']))); return r
def matriz(n):
    x, y, z, w = n.get('rotation', (0, 0, 0, 1)); e = n.get('scale', (1, 1, 1)); k = math.sqrt(x*x+y*y+z*z+w*w) or 1; x, y, z, w = x/k, y/k, z/k, w/k
    return ((1-2*(y*y+z*z))*e[0], 2*(x*y-z*w)*e[1], 2*(x*z+y*w)*e[2], 2*(x*y+z*w)*e[0], (1-2*(x*x+z*z))*e[1], 2*(y*z-x*w)*e[2], 2*(x*z-y*w)*e[0], 2*(y*z+x*w)*e[1], (1-2*(x*x+y*y))*e[2])
class Escreve:
    def __init__(s): s.J = dict(asset={'version': '2.0', 'generator': 'fundo_rua.py'}, scene=0, scenes=[{'nodes': []}], nodes=[], meshes=[], materials=[], accessors=[], bufferViews=[], buffers=[]); s.B = bytearray(); s.m = {}
    def ac(s, r, tipo, alvo, pos=False):
        while len(s.B) % 4: s.B.append(0)
        b = r.tobytes(); n = NC[tipo]; s.J['bufferViews'].append({'buffer': 0, 'byteOffset': len(s.B), 'byteLength': len(b), 'target': alvo}); s.B.extend(b); a = {'bufferView': len(s.J['bufferViews'])-1, 'componentType': {'f': 5126, 'H': 5123, 'I': 5125}[r.typecode], 'count': len(r)//n, 'type': tipo}
        if pos: a['min'], a['max'] = [min(r[i::3]) for i in range(3)], [max(r[i::3]) for i in range(3)]
        if r.typecode == 'H': a['normalized'] = True
        s.J['accessors'].append(a); return len(s.J['accessors'])-1
    def malha(s, nome, partes):                          # partes: {material: (pos, nor, uv, cor, ix)}
        P = []
        for m, (p, n, u, c, ix) in partes.items():
            if m not in s.m: s.m[m] = len(s.m); s.J['materials'].append({'name': m})
            P.append({'attributes': {'POSITION': s.ac(p, 'VEC3', 34962, True), 'NORMAL': s.ac(n, 'VEC3', 34962), 'TEXCOORD_0': s.ac(u, 'VEC2', 34962), 'COLOR_0': s.ac(c, 'VEC4', 34962)}, 'indices': s.ac(ix, 'SCALAR', 34963), 'material': s.m[m]})
        s.J['meshes'].append({'name': nome, 'primitives': P}); s.J['nodes'].append({'name': nome, 'mesh': len(s.J['meshes'])-1}); s.J['scenes'][0]['nodes'].append(len(s.J['nodes'])-1)
    def grava(s, nome):
        os.makedirs(SAIDA, exist_ok=True); s.J['buffers'] = [{'uri': nome+'.bin', 'byteLength': len(s.B)}]; open(os.path.join(SAIDA, nome+'.bin'), 'wb').write(s.B); json.dump(s.J, open(os.path.join(SAIDA, nome+'.gltf'), 'w', encoding='utf8'))
def junta(D, g, no, longe=False, solto=False):
    n = g.j['nodes'][no]; m = (1, 0, 0, 0, 1, 0, 0, 0, 1) if solto else matriz(n); t = (0, 0, 0) if solto else n.get('translation', (0, 0, 0)); gira = 'rotation' in n or 'scale' in n
    for q in g.j['meshes'][n['mesh']]['primitives']:
        a = q['attributes']; mt = g.j['materials'][q['material']]['name']; mt = TROCA.get(mt, mt) if longe else mt; p, no_ = g.le(a['POSITION']), g.le(a['NORMAL']); d = D.setdefault(mt, (array.array('f'), array.array('f'), array.array('f'), array.array('H'), array.array('I'))); b = len(d[0])//3
        X, Y, Z = p[0::3], p[1::3], p[2::3]; k = len(X); r = array.array('f', bytes(12*k)); rn = no_
        r[0::3] = array.array('f', [m[0]*x+m[1]*y+m[2]*z+t[0] for x, y, z in zip(X, Y, Z)]); r[1::3] = array.array('f', [m[3]*x+m[4]*y+m[5]*z+t[1] for x, y, z in zip(X, Y, Z)]); r[2::3] = array.array('f', [m[6]*x+m[7]*y+m[8]*z+t[2] for x, y, z in zip(X, Y, Z)])
        if gira and not solto:
            rn = array.array('f'); 
            for x, y, z in zip(no_[0::3], no_[1::3], no_[2::3]):
                u, v, w = m[0]*x+m[1]*y+m[2]*z, m[3]*x+m[4]*y+m[5]*z, m[6]*x+m[7]*y+m[8]*z; l = math.sqrt(u*u+v*v+w*w) or 1; rn.extend((u/l, v/l, w/l))
        c = g.le(a['COLOR_0']) if 'COLOR_0' in a and g.j['accessors'][a['COLOR_0']]['type'] == 'VEC4' else array.array('H', [65535])*(4*k); d[0].extend(r); d[1].extend(rn); uv = g.le(a['TEXCOORD_0']); d[2].extend(uv if uv.typecode == 'f' else array.array('f', [v/65535 for v in uv])); d[3].extend(c if c.typecode == 'H' else array.array('H', [max(0, min(65535, round(v*65535))) for v in c])); d[4].extend(array.array('I', [i+b for i in g.le(q['indices'])]))
def prepara(quem):
    if quem != 'plantas':
        D = {}; n = 0
        for pasta, arqs in CONJ[quem]:
            for a in arqs:
                if not os.path.exists(os.path.join(PR, *pasta.split('/'), a+'.gltf')): continue
                g = G(pasta, a)
                for i, o in enumerate(g.j['nodes']):
                    if 'mesh' in o: junta(D, g, i, True); n += 1
        e = Escreve(); e.malha('FD_'+quem, D); e.grava(quem); print(quem, n, 'pecas', sum(len(d[4])//3 for d in D.values()), 'tri', len(D), 'materiais'); return
    e = Escreve(); feitas = {}; L = {}                   # mato: uma malha de cada, e a lista dos lugares
    for pasta in MATA:
        if not os.path.exists(os.path.join(PR, *pasta.split('/'), 'mata.gltf')): continue
        g = G(pasta, 'mata')
        for i, o in enumerate(g.j['nodes']):
            nm = g.j['meshes'][o['mesh']]['name']; t = o.get('translation', (0, 0, 0)); d = math.dist((t[0], t[2]), CASA)
            if nm.startswith('capim') and d > 60 or nm.startswith('moita') and d > LONGE_MOITA: continue
            if nm not in feitas: D = {}; junta(D, g, i, False, True); e.malha('FD_'+nm.replace('-', '_'), D); feitas[nm] = 1
            L.setdefault('FD_'+nm.replace('-', '_'), []).append((t, o.get('rotation', (0, 0, 0, 1)), o.get('scale', (1, 1, 1))))
    for porte in ('adulta', 'larga', 'nova'):
        for nivel, nos in (('l1', ('madeira', 'folhas_verao')), ('l2', ('longe_verao',))):
            g = G('arvores/sibipiruna', 'sibipiruna-%s-%s' % (porte, nivel)); D = {}
            for i, o in enumerate(g.j['nodes']):
                if o['name'] in nos: junta(D, g, i, False, True)
            e.malha('FD_sib_%s_%s' % (porte, nivel), D)
    for pasta in sorted({p for v in CONJ.values() for p, _ in v}):
        f = os.path.join(PR, *pasta.split('/'), 'bloco.json')
        for a in (json.load(open(f, encoding='utf8')).get('arvores') or []) if os.path.exists(f) else []:
            if isinstance(a, list) and a[0].startswith('sibipiruna'): d = math.dist((a[1], a[3]), CASA); r = math.radians(a[4])/2; L.setdefault('FD_sib_%s_%s' % (a[0].split('-')[1], 'l1' if d < 70 else 'l2'), []).append(((a[1], a[2], a[3]), (0, math.sin(r), 0, math.cos(r)), (a[5],)*3))
    e.grava('plantas'); json.dump(L, open(os.path.join(SAIDA, 'lugares.json'), 'w')); print('plantas', {k: len(v) for k, v in L.items()})
def poe(so=None):                                        # dentro da Unreal. so: lista de conjuntos; vazio é tudo
    import unreal as U, montar_fatia1 as MF
    I = MF.I; MF.R = I.R = I.Rel(); EAL = U.EditorAssetLibrary; EA = U.get_editor_subsystem(U.EditorActorSubsystem); est = MF.estado(); quais = so or list(CONJ)+['plantas']; sub = U.get_editor_subsystem(U.StaticMeshEditorSubsystem)
    if not MF.abre_mapa(): return 'mapa aberto com mudança'
    J = {q: json.load(open(os.path.join(SAIDA, q+'.gltf'), encoding='utf8')) for q in quais}; usa = {m['name'] for j in J.values() for m in j['materials']}
    velha = list(MF.ORDEM); MF.ORDEM[:] = velha+sorted({p for v in CONJ.values() for p, _ in v}-set(velha))+['arvores/sibipiruna']
    try: mats, tex, faltam = MF.materiais()
    finally: MF.ORDEM[:] = velha
    v = dict(mats['M_conj_vidro'], nome='M_conj_vidro_longe', tipo='opaco', cor=[.035, .045, .055, 1], rug=.12, met=0., T={}, tinta=False, molha=None, brilho=None, dois=True); mats['M_conj_vidro_longe'] = v
    falta = sorted(usa-set(mats)); usa &= set(mats)
    for n in usa:
        if mats[n]['T']: mats[n]['base'] = True
    T = MF.traz_texturas(tex, {t for n in usa for t in mats[n]['T'].values()}, est, mats); col = MF.clima(est); MF.PRONTOS_MAT.clear(); MF.PRONTOS_MAT.update({k: x for k, x in est['arquivos'].items() if k.startswith('mat/') and EAL.does_asset_exist(MF.JOGO+'/Mat/'+k[4:])})
    MI = MF.instancias(mats, usa, T, col); est['arquivos'].update(MF.PRONTOS_MAT); MF.grava(est); feitos = {}; meus = {a.get_actor_label(): a for a in EA.get_all_level_actors() if a.get_actor_label().startswith('fundo_')}
    for q in quais:
        d = JOGO+'/'+q; j = J[q]; I.importa(os.path.join(SAIDA, q+'.gltf'), d, I.pilha(True, False)); ms = {m.get_name(): m for m in I.assets(d, U.StaticMesh)}
        for ml in j['meshes']:
            m = ms.get(ml['name']) or (ms.get(q) if len(j['meshes']) == 1 else None)      # peça única entra com o nome do arquivo
            if not m: falta.append('malha '+ml['name']); continue
            sm = list(m.get_editor_property('static_materials')); nomes = [j['materials'][p['material']]['name'] for p in ml['primitives']]; novo = []
            for k, x in enumerate(sm):                   # todos de uma vez: um por um a Unreal reconstrói a malha a cada troca
                sl = str(x.get_editor_property('material_slot_name')); x.set_editor_property('material_interface', MI.get(sl if sl in MI else nomes[k] if len(sm) == len(nomes) else '') or x.get_editor_property('material_interface')); novo.append(x)
            m.set_editor_property('static_materials', novo); ns = m.get_editor_property('nanite_settings')
            if not ns.get_editor_property('enabled'): ns.set_editor_property('enabled', True); sub.set_nanite_settings(m, ns, True)
            feitos[ml['name']] = m
            if q == 'plantas': continue
            b = m.get_editor_property('body_setup')
            if b and not q.startswith('blocos'): b.set_editor_property('collision_trace_flag', U.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
            a = meus.get('fundo_'+q) or EA.spawn_actor_from_object(m, U.Vector(0, 0, 0)); a.set_actor_label('fundo_'+q); a.set_folder_path('Fatia1/fundo'); c = a.get_component_by_class(U.StaticMeshComponent); c.set_static_mesh(m); a.set_actor_enable_collision(not q.startswith('blocos'))
    if 'plantas' in quais:
        L = json.load(open(os.path.join(SAIDA, 'lugares.json')))
        if 'fundo_plantas' in meus: EA.destroy_actor(meus['fundo_plantas'])
        a = EA.spawn_actor_from_class(U.Actor, U.Vector(0, 0, 0)); a.set_actor_label('fundo_plantas'); a.set_folder_path('Fatia1/fundo'); S = U.get_engine_subsystem(U.SubobjectDataSubsystem); raiz = S.k2_gather_subobject_data_for_instance(a)[0]
        for nm, ls in L.items():
            m = feitos.get(nm)
            if not m: continue
            S.add_new_subobject(U.AddNewSubobjectParams(parent_handle=raiz, new_class=U.HierarchicalInstancedStaticMeshComponent, blueprint_context=None)); c = a.get_components_by_class(U.HierarchicalInstancedStaticMeshComponent)[-1]; c.set_static_mesh(m); c.set_collision_enabled(U.CollisionEnabled.NO_COLLISION)
            c.add_instances([U.Transform(U.Vector(*I.ue(t)), I.rot(r), U.Vector(e[0], e[2], e[1])) for t, r, e in ls], False, True)
            if '_l2' in nm or 'capim' in nm: c.set_cast_shadow(False)
    EAL.save_directory(JOGO, True, True); EAL.save_directory(MF.JOGO+'/Mat', True, True); EAL.save_directory(MF.JOGO+'/Tex', True, True); return dict(feitos=len(feitos), falta=falta+faltam, relatorio=[str(x)[:160] for x in (MF.R.faltou+MF.R.api)[:12]])
if __name__ == '__main__': [prepara(q) for q in (sys.argv[1:] or list(CONJ)+['plantas'])]
