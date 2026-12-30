# Monta a casa. python3 casa.py foto SAIDA% LARGURA AMOSTRAS antes|depois CAMERA,CAMERA [barro]   |   python3 casa.py monta   (grava /tmp/p/casa.blend e lugares.json)
import sys, os, json, time; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from tecidos import *; import fixas; from camera import *; S = bpy.context.scene; M = materiais(); 
if os.environ.get('CASA') == 'edicula': import edicula; edicula.tudo(M); fixas.ESCONDE = edicula.ESCONDE
else: fixas.tudo(M); import soltas, quarto; soltas.tudo(M); quarto.tudo(M); import sobrado; sobrado.tudo(M)
def gir(v): return Matrix.Rotation(math.radians(v['aberta']), 4, v['eixo'])
if sys.argv[1] == 'foto':
    SA, LG, AM, VE, CS = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6].split(','); v = VE[0]
    for k, q in FIXO.items(): poe(q['me'], k, q['M'])
    for k, q in MEXE.items(): poe(q['me'], k, q['M'] @ gir(q))
    for k, q in SOLTO.items(): [poe(q['me'], k, m) for vs, m in q['un'] if v in vs]
    luzes(S, LUZ, v); [setattr(o, 'visible_shadow', False) for o in S.objects if o.name.startswith(('aceso', 'vidro'))]
    if v == 'd': M['tv_acesa'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0
    if 'barro' in sys.argv:
        n = Nos('barro'); B = n.fim((.42, .41, .39, 1), .75); [me.materials.__setitem__(i, B) for me in bpy.data.meshes for i in range(len(me.materials)) if me.materials[i].name[:5] not in ('aceso', 'vidro')]
    for q in CS: t = time.time(); camera(S, q); ajusta(S, SA.replace('%', q), LG, AM, 'barro' in sys.argv); bpy.ops.render.render(write_still=True); print(q, round(time.time() - t), 's', flush=True)
else:
    col = {}; L = {'soltos': {}, 'mexe': {}, 'fixo': {}, 'luz': LUZ, 'tecidos': TEC, 'esconderijos': fixas.ESCONDE}; mat = lambda m: [list(r) for r in m]
    for k, q in FIXO.items(): poe(q['me'], 'F_' + k, q['M']); L['fixo'][k] = dict(conj=q['conj'], dens=q['dens'], copia=q.get('copia'), reusa=q.get('reusa'))
    for k, q in MEXE.items(): poe(q['me'], 'X_' + k, q['M']); L['mexe'][k] = dict(copia=q.get('copia'), conj=q['conj'], dens=q['dens'], M=mat(q['M']), tipo=q['tipo'], abre=q['abre'], aberta=q['aberta'], eixo=q['eixo'])
    for k, q in SOLTO.items(): poe(q['me'], 'S_' + k, T(0, 0, -30)); L['soltos'][k] = dict(conj=q['conj'], dens=q['dens'], massa=q['massa'], material=q['material'], mole=q['mole'], pend=q['pend'], un=[[v, mat(m)] for v, m in q['un']])
    [bpy.data.materials[m.name] for m in M.values()]; json.dump(L, open(P_ + 'lugares.json', 'w')); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=P_ + 'casa.blend')
    def tri(m): m.calc_loop_triangles(); return len(m.loop_triangles)
    print('fixo', sum(tri(q['me']) for q in {**FIXO, **MEXE}.values()), 'solto', sum(tri(q['me']) for q in SOLTO.values()), 'malhas soltas', len(SOLTO), 'unidades', sum(len(q['un']) for q in SOLTO.values()))
