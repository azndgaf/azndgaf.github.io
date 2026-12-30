import bpy,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.wm.alembic_import(filepath='ela_cabelo_prova.abc')
f=np.load('v4.npz')
for o in bpy.data.objects:
    if o.type in('CURVES','CURVE'):
        c=o.data;P=np.empty(len(c.points)*3,'f4');c.points.foreach_get('position',P);P=P.reshape(-1,3);print(o.name,o.type,'fios',len(c.curves),'pontos',len(P),'min',P.min(0).round(1),'max',P.max(0).round(1),'nan',np.isnan(P).any())
