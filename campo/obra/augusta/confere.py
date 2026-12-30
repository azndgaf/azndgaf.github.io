# Nada atravessa nada, nada flutua, e a emenda fecha. T=1 python3 confere.py
import bpy,os,sys,glob,json,numpy as np; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); from base import *; from entregas import ENT; from mathutils.bvhtree import BVHTree as B; TN=int(os.environ.get('T','1')); O=UN+'prontos/'+ENT[TN]['pasta']+'/'; bpy.ops.wm.read_factory_settings(use_empty=True); [bpy.ops.import_scene.gltf(filepath=f) for f in glob.glob(O+'*.gltf')]; T={}
for o in bpy.data.objects:
    if o.type=='MESH' and 'aceso' not in o.name: T[o.name]=(B.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]),o)
k=sorted(T); print('CRUZAM',sorted([(len(T[a][0].overlap(T[b][0])),a,b) for i,a in enumerate(k) for b in k[i+1:] if T[a][0].overlap(T[b][0])],reverse=True))
