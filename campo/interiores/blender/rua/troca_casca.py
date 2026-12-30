# Troca no arquivo já assado as cascas de parede refeitas (não precisa assar de novo). TR=3 python3 troca_casca.py
import bpy; from pinta import TMP
bpy.ops.wm.open_mainfile(filepath=TMP + 'rua_a.blend'); S = bpy.context.scene; LS = [o.name for o in S.objects if o.get('solto')]
with bpy.data.libraries.load(TMP + 'rua.blend') as (a, b): b.objects = [n for n in a.objects if n.startswith('parede_') or n in ('calcada_e_guia', 'asfalto') or n in LS]
L_ = b.objects
for o in L_:
    n = o.name.split('.')[0]; v = bpy.data.objects.get(n)
    if v is None or v is o: continue
    if v.get('solto'): v.matrix_world = o.matrix_basis.copy(); bpy.data.objects.remove(o); continue
    v.data = o.data; v.matrix_world = o.matrix_world; bpy.data.objects.remove(o); print('troca', n)
NV = [o for o in S.objects if o.get('conj') == 'papel']; TR_ = __import__('pinta').TR
if TR_ == 4: [bpy.data.objects.remove(o) for o in NV]; exec('with bpy.data.libraries.load(TMP + "rua.blend") as (a, b): b.objects = ["tabua_face"]\n[S.collection.objects.link(o) for o in b.objects]') if 'tabua_face' not in S.objects else None
bpy.ops.wm.save_as_mainfile(filepath=TMP + 'rua_a.blend')
