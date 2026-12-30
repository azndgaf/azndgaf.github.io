# Nada atravessa nada: cruza as malhas entregues entre si. python3 confere.py
import bpy,glob,os; from mathutils.bvhtree import BVHTree as B; import numpy as np
O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../unreal/prontos/farmacia')+'/'; bpy.ops.wm.read_factory_settings(use_empty=True); [bpy.ops.import_scene.gltf(filepath=g) for g in glob.glob(O+'*.gltf') if not os.path.basename(g).startswith(('solto','foto','casca_','moveis'))]; bpy.context.view_layer.update(); T={}
for o in bpy.data.objects:
    if o.type=='MESH': v=[o.matrix_world@q.co for q in o.data.vertices]; T[o.name]=(B.FromPolygons(v,[tuple(p.vertices) for p in o.data.polygons]),v,[tuple(p.vertices) for p in o.data.polygons])
k=sorted(T)
for i,a in enumerate(k):
    for b in k[i+1:]:
        q=T[a][0].overlap(T[b][0])
        if q: P=np.array([np.mean([T[a][1][j] for j in T[a][2][f]],0) for f,_ in q]); print(len(q),a,b,P.min(0).round(2),P.max(0).round(2))
