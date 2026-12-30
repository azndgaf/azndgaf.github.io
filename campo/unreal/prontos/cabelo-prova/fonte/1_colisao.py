"""Corpo de medida dela -> cabeca de prova sem rosto + distancia assinada ao corpo. Metros; x lado, -y frente, z alto; origem entre os olhos."""
import bpy,bmesh,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R='../../corpo-dos-dois/'
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=R+'ela_corpo.glb')
o=bpy.data.objects['ela_corpo'];bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.48 or abs(v.co.x)>.27],context='VERTS')
bf=[e for e in bm.edges if e.is_boundary and e.verts[0].co.z>-.12];print('borda no rosto',len(bf))
if bf: r=bmesh.ops.holes_fill(bm,edges=bf,sides=0);bmesh.ops.triangulate(bm,faces=r['faces'])
bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
fv=[v for v in bm.verts if v.co.y<.03 and -.085<v.co.z<.035 and abs(v.co.x)<.062]
nb={v.index:[e.other_vert(v) for e in v.link_edges] for v in fv}
bm.verts.index_update()
w={v:float(sm(.03,.0,np.array(v.co.y))*sm(-.088,-.072,np.array(v.co.z))*sm(.037,.02,np.array(v.co.z))*sm(.064,.05,np.array(abs(v.co.x)))) for v in fv}
for it in range(900):      # apaga o rosto: vira manequim
    N={v:sum((e.other_vert(v).co for e in v.link_edges),Vector())/len(v.link_edges) for v in fv}
    for v in fv: v.co=v.co.lerp(N[v],w[v])
bm.normal_update()
me=bpy.data.meshes.new('cabeca');bm.to_mesh(me)
V=np.array([v.co for v in bm.verts]);F=[[v.index for v in f.verts] for f in bm.faces];bm.verts.index_update()
T=np.array([t for f in F for t in ([f] if len(f)==3 else [[f[0],f[k],f[k+1]] for k in range(1,len(f)-1)])])
np.savez('cabeca.npz',V=V,T=T)
b=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(t) for t in T])
# grade de 3 mm; perto do couro vale a distancia exata
h=.003;lo=np.array([-.26,-.16,-.46]);n=np.array([174,154,206])
D=np.zeros(n,'f4')
for i in range(n[0]):
    for j in range(n[1]):
        for k in range(n[2]):
            p=Vector(lo+h*np.array([i,j,k]));c,nn,_,d=b.find_nearest(p)
            D[i,j,k]=d if (p-c).dot(nn)>=0 else -d
np.savez('sdf.npz',D=D,lo=lo,h=h);print('sdf',D.min(),D.max(),len(V),len(T))
