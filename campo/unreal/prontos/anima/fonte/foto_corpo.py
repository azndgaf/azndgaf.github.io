import sys,bpy,numpy as np,json,os,math; from mathutils import Vector,Matrix
E,OUT,W,H,S=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); z=np.load(E,allow_pickle=True); I=json.loads(str(z['info']))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=bpy.data; CO=sc.collection
COR=dict(pele=(.44,.25,.165),calca=(.030,.042,.070),blusa=(.17,.165,.155),sapato=(.55,.53,.50),cabelo=(.018,.012,.009),olho=(.62,.60,.57),iris=(.025,.015,.010),fone=(.02,.02,.022),tela=(.5,.62,.8),parede=(.33,.31,.28),jaqueta=(.10,.055,.032)); COR.update({k:tuple(v) for k,v in I.get('cor',{}).items()})
mats={}
def mat(n):
    if n in mats: return mats[n]
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*COR.get(n,(.5,.5,.5)),1); b.inputs['Roughness'].default_value=dict(pele=.5,olho=.15,iris=.1,cabelo=.75,fone=.15).get(n,.85)
    if n=='pele': b.inputs['Subsurface Weight'].default_value=.15; b.inputs['Subsurface Radius'].default_value=(.01,.004,.002); b.inputs['Subsurface Scale'].default_value=.6
    if n in('calca','blusa','jaqueta'):
        c=t.nodes.new('ShaderNodeTexCoord'); no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=9 if n=='calca' else 7; no.inputs['Detail'].default_value=3; no.inputs['Distortion'].default_value=1.2; t.links.new(c.outputs['Object'],no.inputs[0]); u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.5; u.inputs['Distance'].default_value=.02; t.links.new(no.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal'])
    mats[n]=m; return m
B=lambda V:np.stack([V[:,0],-V[:,2],V[:,1]],1)
for k in range(int(z['total'])):
    n=str(z[f'n{k}']); V=B(z[f'v{k}']); F=z[f'f{k}']; me=D.meshes.new(n); me.from_pydata(V.tolist(),[],[list(dict.fromkeys(f)) for f in F.tolist()]); me.update(); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth=n not in('fone','parede','tela')
    o=D.objects.new(n,me); CO.objects.link(o); me.materials.append(mat(n))
    if n in('calca','blusa','jaqueta'): q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.003; q.offset=-1
    if n in('pele','calca','blusa','sapato','cabelo','jaqueta'): q=o.modifiers.new('u','SUBSURF'); q.levels=0; q.render_levels=1
    if n=='pele' and 'olhos' in I: pass
bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.017)); m=D.materials.new('chao'); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(.30,.30,.31,1); p.inputs['Roughness'].default_value=.7; bpy.context.object.data.materials.append(m)
def area(q,a,w,h,en,c): l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=en; l.color=c; o=D.objects.new('a',l); o.location=q; o.rotation_euler=(Vector(a)-Vector(q)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(o); o.visible_camera=False
cx=I['centro']; c=Vector((cx[0],-cx[2],cx[1])); la=I.get('largo',3.)
area(c+Vector((-la*.7,-3.2,2.3)),c,1.6,1.6,190*la/3,(1,.93,.84)); area(c+Vector((la*.8,-2.6,.6)),c,1.5,2,60*la/3,(.75,.86,1)); area(c+Vector((la*.3,3.2,2.6)),c,2.5,1,150*la/3,(1,.88,.74))
w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); bg.inputs[0].default_value=(.30,.31,.33,1); bg.inputs[1].default_value=.5
ca=D.cameras.new('c'); o=D.objects.new('c',ca); CO.objects.link(o); sc.camera=o; cm=I['camera']; o.location=(cm[0],-cm[2],cm[1]); o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler(); ca.lens=I.get('lente',85); ca.sensor_fit='VERTICAL'; ca.sensor_height=24; ca.clip_start=.01
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; r.resolution_x=W; r.resolution_y=H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.3; r.image_settings.file_format='JPEG'; r.image_settings.quality=93; r.filepath=os.path.abspath(OUT); bpy.ops.render.render(write_still=True)
