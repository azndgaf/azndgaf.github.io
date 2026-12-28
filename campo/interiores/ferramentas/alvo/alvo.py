# Alvo da luz de lâmpada no Cycles: só luz e cor lisa. Uso: python3 alvo.py PASTA cameras.json raios
import bpy, sys, json, numpy as np, math
from mathutils import Matrix, Vector
O,cams,n=sys.argv[1],json.load(open(sys.argv[2])),int(sys.argv[3]); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
V=np.fromfile(O+'/v.f32',np.float32).reshape(-1,3); K=np.fromfile(O+'/k.f32',np.float32).reshape(-1,3); V=np.stack([V[:,0],-V[:,2],V[:,1]],1)
m=bpy.data.meshes.new('casa'); nt=len(K); m.vertices.add(nt*3); m.vertices.foreach_set('co',V.ravel()); m.loops.add(nt*3); m.loops.foreach_set('vertex_index',np.arange(nt*3)); m.polygons.add(nt); m.polygons.foreach_set('loop_start',np.arange(nt)*3); m.update(calc_edges=True)
a=m.color_attributes.new('cor','FLOAT_COLOR','CORNER'); c=np.ones((nt*3,4),np.float32); c[:,:3]=np.repeat(np.clip(K,.004,.85),3,0); a.data.foreach_set('color',c.ravel())
mt=bpy.data.materials.new('m'); mt.use_nodes=True; N=mt.node_tree; N.nodes.clear(); o=N.nodes.new('ShaderNodeOutputMaterial'); d=N.nodes.new('ShaderNodeBsdfDiffuse'); t=N.nodes.new('ShaderNodeAttribute'); t.attribute_name='cor'; N.links.new(t.outputs['Color'],d.inputs['Color']); N.links.new(d.outputs[0],o.inputs[0]); m.materials.append(mt); S.collection.objects.link(bpy.data.objects.new('casa',m))
for l in json.load(open(O+'/luzes.json')):
    q=bpy.data.lights.new(l['nome'],'POINT'); q.energy=4*math.pi*l['forca']; q.color=l['cor']; q.shadow_soft_size=.05; b=bpy.data.objects.new(l['nome'],q); b.location=(l['p'][0],-l['p'][2],l['p'][1]); S.collection.objects.link(b)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.016,.014,1)
S.render.engine='CYCLES'; S.cycles.samples=n; S.cycles.use_denoising=True; S.cycles.max_bounces=6; S.cycles.diffuse_bounces=6; S.cycles.sample_clamp_indirect=0; S.render.resolution_x=640; S.render.resolution_y=268; S.view_settings.view_transform='Raw'; S.render.image_settings.file_format='OPEN_EXR'; S.render.image_settings.color_depth='32'
cd=bpy.data.cameras.new('c'); cd.sensor_fit='VERTICAL'; cd.angle_y=math.radians(66); cd.clip_start=.04; cm=bpy.data.objects.new('c',cd); S.collection.objects.link(cm); S.camera=cm
for k,(x,z,tx,tz) in cams.items():
    p=Vector((x,-z,1.62)); q=Vector((tx,-tz,1.25)); cm.location=p; cm.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'{O}/{k}.exr'; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(f'{O}/{k}.exr'); i.colorspace_settings.name='Non-Color'; a=np.empty(len(i.pixels),np.float32); i.pixels.foreach_get(a); np.save(f'{O}/{k}.npy',a.reshape(268,640,-1)[::-1,:,:3][...,::-1]); print('ok',k,flush=True)
