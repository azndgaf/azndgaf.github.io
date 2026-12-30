"""Fio contra roupa: tira o fio que atravessa o pano. python3 cruza.py fios.npz roupa.glb"""
import bpy,numpy as np,sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
ar,g=sys.argv[1:3];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=g);V=[];F=[];k=0
for o in bpy.data.objects:
    if o.type!='MESH' or 'botao' in o.name or 'ponto' in o.name: continue
    v=[o.matrix_world@q.co for q in o.data.vertices];F+=[[i+k for i in p.vertices] for p in o.data.polygons];V+=v;k+=len(v)
T=BVHTree.FromPolygons(V,F);f=dict(np.load(ar));ymax=max(q.z for q in V)+.01
for n in [k[:-2] for k in f if k.endswith('_P')]:
    P=f[n+'_P'];W=np.stack([P[...,0],-P[...,2],P[...,1]],-1)/100;ruim=np.zeros(len(P),bool)
    for i in np.nonzero(W[...,2].min(1)<ymax)[0]:
        w=W[i]
        for a,b in zip(w[:-1],w[1:]):
            if min(a[2],b[2])>ymax: continue
            d=Vector(b-a);l=d.length
            if l>1e-7 and T.ray_cast(Vector(a),d/l,l)[0] is not None: ruim[i]=True;break
    print(ar.split('/')[-1],n,'fios que atravessam:',ruim.sum(),'de',len(P))
    if ruim.any():
        for k in list(f):
            if k.startswith(n+'_'): f[k]=f[k][~ruim]
np.savez(ar,**f)
