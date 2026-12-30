"""Leva a Obra do forma.py para o Blender, fotografa e junta as fotos."""
import bpy,numpy as np,math
from mathutils import Vector
from forma import *
def limpa(): bpy.ops.wm.read_factory_settings(use_empty=True)
def objetos(o,mats):
    """um objeto por nó; vértice repetido vira um só onde a normal combina"""
    R={}
    for no,ps in o.junta().items():
        V=np.vstack([p['V'] for p in ps]); uv=np.vstack([p['uv'] for p in ps]); k=np.cumsum([0]+[len(p['V']) for p in ps[:-1]]); F=np.vstack([p['F']+a for p,a in zip(ps,k)]); nm=sorted({p['mat'] for p in ps}); mi=np.concatenate([np.full(len(p['F']),nm.index(p['mat'])) for p in ps])
        me=bpy.data.meshes.new(no); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(F)*3); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(len(F),dtype=np.int32)*3); me.polygons.foreach_set('material_index',mi.astype(np.int32)); me.update(calc_edges=True); u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',uv[F.ravel()].astype(np.float32).ravel()); [me.materials.append(mats[m]) for m in nm]
        me.polygons.foreach_set('use_smooth',[True]*len(F)); N=np.zeros((len(V),3)); 
        for p,a in zip(ps,k):
            g=np.cross(p['V'][p['F'][:,1]]-p['V'][p['F'][:,0]],p['V'][p['F'][:,2]]-p['V'][p['F'][:,0]]); n=np.zeros((len(p['V']),3)); [np.add.at(n,p['F'][:,i],g) for i in range(3)]; n=norm(n)
            if p['N'] is not None: q=norm(p['N']); b=(np.linalg.norm(p['N'],axis=1)>.5)&((q*n).sum(1)>.80); n[b]=q[b]
            N[a:a+len(n)]=n
        me.validate(clean_customdata=False); 
        if len(me.vertices)==len(V): me.normals_split_custom_set_from_vertices(N.astype(np.float32).tolist())
        ob=bpy.data.objects.new(no,me); bpy.context.scene.collection.objects.link(ob); R[no]=ob
    return R
def foto(S,nome,de,para,lente,saida):
    c=S.camera; c.data.lens=lente; c.location=de; c.rotation_euler=(Vector(para)-Vector(de)).to_track_quat('-Z','Y').to_euler(); S.render.filepath=saida; bpy.ops.render.render(write_still=True)
def junta_fotos(arqs,saida,col=2):
    import cv2; a=[cv2.imread(f) for f in arqs]; a+=[a[0]*0]*((-len(a))%col); cv2.imwrite(saida,np.vstack([np.hstack(a[i:i+col]) for i in range(0,len(a),col)]),[1,90])
