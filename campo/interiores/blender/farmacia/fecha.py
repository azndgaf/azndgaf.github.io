# Fechamento: junta por peça e por conjunto de textura; grava a cena para assar e exportar, ou tira foto.
PT = {}; [PT.setdefault(q.pe, []).append(q) for q in ITENS if 'solto' not in q.me]; SO = {}; [SO.setdefault(q.me.name, []).append(q) for q in ITENS if 'solto' in q.me]
TRI = lambda me: len(me.loops) - 2 * len(me.polygons); nt = {k: sum(TRI(q.me) for q in v) for k, v in PT.items()}; print('fixo', sum(nt.values()), sorted(nt.items(), key=lambda x: -x[1])); print('solto: malhas', len(SO), 'unidades', sum(map(len, SO.values())), 'guardados', sum(TRI(v[0].me) for v in SO.values()), 'na tela', sum(TRI(v[0].me) * len(v) for v in SO.values()), flush=True)
def objeto(nome, me, M_): o = bpy.data.objects.new(nome, me); S.collection.objects.link(o); o.matrix_world = M_; return o
FIX = {k: funde(k, v, PIV[k[5:]][0].inverted() if k.startswith('mexe:') else None) for k, v in PT.items()}
for v in SO.values():
    if 'Loc' not in v[0].me.attributes: me = v[0].me; f = funde(me.name + '_', [It(me, Matrix())]); [f.__setitem__(k, me[k]) for k in me.keys()]; [setattr(q, 'me', f) for q in v]
for m in bpy.data.materials:
    t = m.node_tree
    for nd in list(t.nodes) if t else ():
        for sai, at, ql in ([('Object', 'Loc', 'Vector'), ('UV', 'UVMap', 'Vector')] if nd.type == 'TEX_COORD' else [('Random', 'Ac', 'Fac'), ('Color', 'Cob', 'Color')] if nd.type == 'OBJECT_INFO' else []):
            L = list(nd.outputs[sai].links)
            if L: a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = at; [t.links.new(a.outputs[ql], l.to_socket) for l in L]
for k, me in FIX.items(): objeto(k, me, PIV[k[5:]][0] if k.startswith('mexe:') else Matrix())
if MODO == 'monta':
    LG = {}
    for nm, v in SO.items(): me = v[0].me; objeto('S_' + nm, me, T(0, 0, -50)); LG['S_' + nm] = {'nome': me['solto'], 'M': [[round(x, 5) for r in q.M for x in r] for q in v]}
    json.dump({'soltos': LG, 'info': INFO, 'piv': {k: ([round(x, 5) for r in m for x in r], a) for k, (m, a) in PIV.items()}, 'luz': LUZ}, open(TMP + 'lugares.json', 'w')); bpy.ops.wm.save_as_mainfile(filepath=TMP + 'loja.blend'); print('gravado'); sys.exit()
for v in SO.values(): [objeto(q.me['solto'], q.me, q.M) for q in v]
[bpy.data.objects.remove(o) for o in list(S.objects) if 'ABERTA' in os.environ and o.name.startswith(('mexe:grade_', 'mexe:porta_de_aco'))]; import camera_f; camera_f.foto(S, LUZ, sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(','), 'barro' in sys.argv)
