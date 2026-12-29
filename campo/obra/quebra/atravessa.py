# Nada atravessa nada: cruza as malhas finais das peças grandes duas a duas e com o chão
import sys; from estado import *; from mathutils.bvhtree import BVHTree as B
for caso in('rachado','livre','carro'):
    D,po,car=monta(caso); T={}
    for n in['toco','tronco','ponta','g_trafo','g_luminaria','g_cruzeta_alta','g_cruzeta_chaves','g_caixa']+[o.name for o in bpy.data.objects if o.name.startswith('caco_')]:
        o=bpy.data.objects[n]; v=[o.matrix_world@x.co for x in o.data.vertices]; T[n]=(B.FromPolygons(v,[tuple(p.vertices) for p in o.data.polygons]),min(x.z for x in v),v)
    ks=list(T); r=[]
    for i,a in enumerate(ks):
        for b in ks[i+1:]:
            k=len(T[a][0].overlap(T[b][0])); k>0 and r.append((a,b,k))
    print(caso,'cruzam:',sorted(r,key=lambda q:-q[2])[:14],len(r),'| abaixo do chão >1 cm:',[(k,round(t[1],3)) for k,t in T.items() if t[1]<-.01 and k!='toco'][:12])
