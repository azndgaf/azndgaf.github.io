"""Junta a camiseta a colisao: o fio pousa no pano, nao no corpo debaixo dele."""
import bpy,bmesh,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='../../corpo-dos-dois/roupa/ela_camiseta.glb')
bm=bmesh.new()
for n in('ela_camiseta','ela_vies'):
    o=bpy.data.objects[n];m=o.data.copy();m.transform(o.matrix_world);bm.from_mesh(m)
b=BVHTree.FromBMesh(bm);g=np.load('sdf.npz');D=g['D'].copy();lo=g['lo'];h=float(g['h']);E=np.full(D.shape,9.,'f4');c=0
for i,j,k in np.argwhere((np.abs(D)<.03)):
    z=lo[2]+h*k
    if z>-.125: continue
    p=Vector(lo+h*np.array([i,j,k]));q,nn,_,d=b.find_nearest(p,.03)
    if q is not None: E[i,j,k]=d
# espessura do pano sobre o corpo: por ponto do pano, quanto ele sobe
pt=np.array([v.co for v in bm.verts]);from scipy.ndimage import map_coordinates as mc,gaussian_filter
e=mc(D,((pt-lo)/h).T,order=1);print('pano acima do corpo mm',np.percentile(e*1000,[5,50,95]).round(1))
alt=np.zeros(D.shape,'f4');pes=np.zeros(D.shape,'f4');ij=np.round((pt-lo)/h).astype(int);ok=((ij>=0)&(ij<np.array(D.shape))).all(1)&(e<.03);np.add.at(alt,tuple(ij[ok].T),np.clip(e[ok],0,.03));np.add.at(pes,tuple(ij[ok].T),1)
alt=gaussian_filter(alt,3);pes=gaussian_filter(pes,3);sobe=np.where(pes>1e-4,alt/np.maximum(pes,1e-6)+.0016,0);sobe=gaussian_filter(sobe,1.0);np.savez('sdf_roupa.npz',D=(D-sobe).astype('f4'),lo=lo,h=h)
