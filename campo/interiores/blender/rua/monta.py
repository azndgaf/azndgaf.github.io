# Monta um trecho de 8 m: casca com a textura pintada e as peças modeladas. Grava TMP/rua.blend. TR=1|2|3 python3 monta.py
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ + '/..']
exec(open(AQ + '/comum.py').read()); exec(open(AQ + f'/trecho{TR}.py').read())
bpy.ops.wm.save_as_mainfile(filepath=TMP + 'rua.blend'); c = {}; import json; json.dump({o['solto']: [list(r) for r in o.matrix_world] for o in S.objects if o.get('solto')}, open(TMP + 'lug.json', 'w'))
for o in S.objects: k = o.get('conj', 'pronto'); a = c.setdefault(k, [0, 0]); a[0] += 1; a[1] += sum(len(p.vertices) - 2 for p in o.data.polygons)
print(c)
