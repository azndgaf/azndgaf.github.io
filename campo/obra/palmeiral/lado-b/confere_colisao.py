# O que se vê até 1,9 m de altura está dentro (ou a menos de 6 cm) de alguma caixa? E a caixa sobra quanto do que se vê? python3 confere_colisao.py
import bpy,glob,os,sys,numpy as np; Q=sys.argv[1]   # 31 ou 29
O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../unreal/prontos/palmeiral-lado-b-1')+'/'; bpy.ops.wm.read_factory_settings(use_empty=True); [bpy.ops.import_scene.gltf(filepath=g,import_pack_images=False) for g in glob.glob(O+f'*_{Q}.gltf')+([O+'colisao.gltf'] if Q=='31' else [])]; bpy.context.view_layer.update(); U=[];Vz=[]
for o in bpy.data.objects:
    if o.type!='MESH': continue
    if o.name.startswith('UCX'): lo=np.array([q.co for q in o.data.vertices]); U.append((o.name,np.linalg.inv(np.array(o.matrix_world)),lo.min(0),lo.max(0)))
    else: Vz.append((o.name,np.array([o.matrix_world@q.co for q in o.data.vertices])))
for n,v in Vz:
    k=v[(v[:,2]>.10)&(v[:,2]<1.9)&(v[:,1]<.0)]
    if not len(k): continue
    m=np.full(len(k),9.)
    for _,I,a,b in U: l=(np.c_[k,np.ones(len(k))]@I.T)[:,:3]; m=np.minimum(m,np.linalg.norm(np.maximum(0,np.maximum(a-l,l-b)),axis=1))
    if m.max()>.06: j=m.argmax(); print(n,'fora ate',m.max().round(2),'m em',k[j].round(2),'fracao',(m>.06).mean().round(3))
print(len(U),'caixas')

from mathutils.bvhtree import BVHTree as B   # nada atravessa nada: só o que cruza de verdade, sem o que é encaixe
T={o.name:B.FromPolygons([o.matrix_world@q.co for q in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]) for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('UCX')}; k=sorted(T)
for i,a in enumerate(k):
    for b in k[i+1:]:
        n=len(T[a].overlap(T[b])); n>25 and print('cruza',n,a,b)
