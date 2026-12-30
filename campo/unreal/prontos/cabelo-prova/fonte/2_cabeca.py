"""Refaz a cabeca de prova numa malha so, com o rosto apagado (fechamento + alisamento no campo de distancia)."""
import bpy,bmesh,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter
from skimage.measure import marching_cubes
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='../../corpo-dos-dois/ela_corpo.glb')
o=bpy.data.objects['ela_corpo'];bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);b=BVHTree.FromBMesh(bm)
h=.002;lo=np.array([-.25,-.09,-.34]);n=np.array([251,166,236]);D=np.zeros(n,'f4')
for i in range(n[0]):
    for j in range(n[1]):
        for k in range(n[2]):
            p=Vector(lo+h*np.array([i,j,k]));c,nn,_,d=b.find_nearest(p);D[i,j,k]=d if (p-c).dot(nn)>=0 else -d
G=np.stack(np.meshgrid(*[lo[a]+h*np.arange(n[a]) for a in range(3)],indexing='ij'),-1)
ys=lo[1]+h*np.arange(n[1]);sol=D<0;rosto=(ys<.055)[None,:,None]&(lo[2]+h*np.arange(n[2])>-.090)[None,None,:]&(np.abs(lo[0]+h*np.arange(n[0]))<.075)[:,None,None]
sol=sol|(np.maximum.accumulate(sol,1)&rosto)      # atras da primeira pele, tudo e' cheio: some olho e boca por dentro
r=.012;g_=edt(~sol)*h;cheio=~(edt(g_<r)*h>r)==False;F=np.where(cheio,-edt(cheio)*h,edt(~cheio)*h);F=gaussian_filter(F,.0075/h)
x,y,z=G[...,0],G[...,1],G[...,2]
w=sm(.050,.018,y)*sm(-.098,-.080,z)*sm(.050,.026,z)*sm(.085,.070,np.abs(x));D2=D*(1-w)+F*w;D2=gaussian_filter(D2,.45)
D2[0]=D2[-1]=.01;D2[:,0]=D2[:,-1]=.01
V,T,_,_=marching_cubes(D2,0);V=V*h+lo
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
A=coo_matrix((np.ones(len(T)*2),(np.r_[T[:,0],T[:,1]],np.r_[T[:,1],T[:,2]])),shape=(len(V),)*2);_,l=connected_components(A,False);m=np.bincount(l).argmax();ok=l==m;ix=np.cumsum(ok)-1;T=ix[T[ok[T].all(1)]];V=V[ok]
cc=V[T];nn=np.cross(cc[:,1]-cc[:,0],cc[:,2]-cc[:,0]);
if ((nn*(cc.mean(1)-[0,.08,-.1])).sum(1)).mean()<0: T=T[:,::-1]
np.savez('cabeca.npz',V=V,T=T);print(len(V),len(T))
