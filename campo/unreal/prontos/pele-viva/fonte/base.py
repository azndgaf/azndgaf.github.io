import bpy,numpy as np,sys
bpy.ops.wm.open_mainfile(filepath='/home/claude/azndgaf.github.io/campo/personagem/base/base-realista.blend')
for o in bpy.data.objects: print(o.name,o.type,tuple(round(x,3) for x in o.dimensions),[ (m.name,m.type,getattr(m,'total_levels',None)) for m in o.modifiers], len(o.data.vertices) if o.type=='MESH' else '', [u.name for u in o.data.uv_layers] if o.type=='MESH' else '')
o=bpy.data.objects['GEO-body_male_realistic']; m=o.modifiers[0]; N=m.total_levels if m.type=='MULTIRES' else 3; m.levels=m.render_levels=N
e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; n=len(e.vertices); print('verts',n)
X=np.empty(n*3,'f4'); e.vertices.foreach_get('co',X); X=X.reshape(-1,3); W=np.array(o.matrix_world); X=X@W[:3,:3].T+W[:3,3]
print(X.min(0),X.max(0)); L=np.empty(len(e.loops),'i4'); e.loops.foreach_get('vertex_index',L); F=L.reshape(-1,4); u=np.empty(len(e.loops)*2,'f4'); e.uv_layers[0].data.foreach_get('uv',u); u=u.reshape(-1,4,2)
np.savez('/tmp/pv/corpo.npz',X=X,F=F,uv=u)
