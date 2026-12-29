import bpy,numpy as np,sys
A='/home/claude/jogo/campo/personagem/base/base-realista.blend'
bpy.ops.wm.open_mainfile(filepath=A)
for n,sx in(('ela','female'),('ele','male')):
    o=bpy.data.objects[f'GEO-body_{sx}_realistic'];m=o.modifiers[0];m.levels=1;W=np.array(o.matrix_world);c=np.load(f'/home/claude/tmp/base_{sx}.npz')['c'];e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    X=np.array([v.co for v in e.vertices])@W[:3,:3].T+W[:3,3];q=X-c;X=np.stack([q[:,0],q[:,2],-q[:,1]],1)*100;F=np.array([list(p.vertices) for p in e.polygons if len(p.vertices)==4]);print(n,X.shape,F.shape,X.min(0),X.max(0));np.savez(f'/home/claude/tmp/ret/corpo_{n}.npz',X=X,F=F)
    for y in(-20,-30,-40,-50,-60,-70): k=np.abs(X[:,1]-y)<1;print(y,X[k].min(0).round(1),X[k].max(0).round(1))
