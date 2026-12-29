"""Raio de fora para dentro, em volta do corpo: a primeira coisa que ele acerta tem de ser a jaqueta onde ha jaqueta. python3 confere_roupa.py pasta ela|ele"""
import bpy,sys,numpy as np,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P,n=sys.argv[1:3];bpy.ops.wm.read_factory_settings(use_empty=True)
def abre(f):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{P}/{f}');return [o for o in bpy.data.objects if o not in a and o.type=='MESH']
def bv(L):
    V=[];F=[]
    for o in L: k=len(V);V+=[o.matrix_world@v.co for v in o.data.vertices];F+=[[i+k for i in p.vertices] for p in o.data.polygons]
    return BVHTree.FromPolygons(V,F)
J=abre(f'{n}_jaqueta.glb');j=[o for o in J if o.name.endswith('_jaqueta')];D=dict(corpo=bv(abre(f'{n}_corpo_de_medida.glb')))
if n=='ela': D['camiseta']=bv([o for o in abre('ela_camiseta.glb') if o.name.endswith(('_camiseta','_vies'))])
B=bv(j);ruim={k:0 for k in D};tot=0;lug={k:[] for k in D}
for z in np.arange(-.15,-(.565 if n=='ela' else .665),-.004):
    for a in np.arange(0,2*math.pi,.03):
        c=Vector((0,.10,z));d=Vector((math.cos(a),math.sin(a),0));o=c+d*.9;h=B.ray_cast(o,-d,.9)
        if h[0] is None: continue
        h2=B.ray_cast(h[0]-d*.004,-d,.9);tot+=1
        for k,t in D.items():
            q=t.ray_cast(o,-d,.9)
            if q[0] is not None and q[3]<h[3]-.0005 and (q[0]-c).dot(d)>0: ruim[k]+=1;lug[k].append((round(math.degrees(a)),round(z*100)))
print(n,'raios',tot,'por cima da jaqueta:',ruim,{k:v[:12] for k,v in lug.items()});print(n,'cruzamento de faces',{k:len(B.overlap(t)) for k,t in D.items()},'camiseta x corpo',len(D['camiseta'].overlap(D['corpo'])) if n=='ela' else '-')
