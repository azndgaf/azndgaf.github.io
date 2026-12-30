import bpy,numpy as np,sys; from mathutils import Vector
z=np.load('/tmp/pv/corpo.npz'); X=z['X'].astype(float); F=z['F']; uv=z['uv']; cx=(X[:,0].min()+X[:,0].max())/2
k=X[:,0]>cx+.17; f=k[F].all(1); Fk=F[f]; us=np.unique(Fk); nv=-np.ones(len(X),int); nv[us]=np.arange(len(us)); Y=X[us]; Fk=nv[Fk]; uvk=uv[f]
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
e=np.r_[Fk[:,[0,1]],Fk[:,[1,2]],Fk[:,[2,3]]]; n,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(Y),)*2)); t=Y[:,0].argmax()
g=l==l[t]; print(n,g.sum()); fg=g[Fk].all(1); Fk=Fk[fg]; uvk=uvk[fg]; us=np.nonzero(g)[0]; nv=-np.ones(len(Y),int); nv[us]=np.arange(len(us)); Y=Y[us]; Fk=nv[Fk]
np.savez('/tmp/pv/braco0.npz',X=Y,F=Fk,uv=uvk); print(Y.min(0),Y.max(0),len(Y),'uv',uvk.reshape(-1,2).min(0),uvk.reshape(-1,2).max(0))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=bpy.data
me=D.meshes.new('b'); me.from_pydata(Y.tolist(),[],Fk.tolist()); me.shade_smooth(); o=D.objects.new('b',me); sc.collection.objects.link(o)
m=D.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.45,.42,.4,1); b.inputs['Roughness'].default_value=.45; me.materials.append(m)
c=Vector((Y.min(0)+Y.max(0))/2); tip=Vector(Y[Y[:,0].argmax()])
w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); ou=w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0],ou.inputs[0]); bg.inputs[0].default_value=(.3,.3,.3,1)
L=D.lights.new('l','AREA'); L.size=.3; L.energy=9; lo=D.objects.new('l',L); sc.collection.objects.link(lo)
ca=D.cameras.new('c'); co=D.objects.new('c',ca); sc.collection.objects.link(co); sc.camera=co; ca.clip_start=.01
sc.render.engine='CYCLES'; sc.cycles.samples=32; sc.cycles.use_denoising=True; sc.render.resolution_x=1100; sc.render.resolution_y=700; sc.view_settings.view_transform='AgX'
hc=tip+Vector((-.09,0,.04))
for i,(a,d,ln) in enumerate(((c,Vector((.1,-1,.15)),45),(hc,Vector((.3,-1,.3)),60),(hc,Vector((.2,1,.3)),60),(hc,Vector((.4,-.1,1)),60),(hc,Vector((.9,-.5,.0)),60))):
    d.normalize(); p=a+d*(.9 if i==0 else .5); co.location=p; co.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler(); ca.lens=ln; lo.location=a+d*.45+Vector((.3,0,.35)); lo.rotation_euler=(a-lo.location).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'/tmp/pv/a{i}.png'; bpy.ops.render.render(write_still=True)
