# Fotos de prova com as pecas de campo/unreal/prontos/fechadura e a mao lida do JSON. python3 fotos.py quadros.json textura_do_corpo.webp saida.jpg indice camera largura amostras [luz]
import sys,json,math,os,bpy,bmesh; from mathutils import Vector,Matrix
K,TEX,OUT,I,CAM,W,S=sys.argv[1:8]; I=int(I); W=int(W); S=int(S); LUZ=sys.argv[8] if len(sys.argv)>8 else 'quente'
AQ=os.path.dirname(os.path.abspath(__file__)); FE=AQ+'/../../fechadura/'; D_=json.load(open(K)); F=D_['F'][I]; n=F['tipo']; SEAT=dict(comum=.0069,reforcada=.0139,multiponto=.0107)[n]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=bpy.data; CO=sc.collection
p=lambda q:Vector((q[1],q[0],q[2]))      # x entra na porta, y direita, z cima -> Blender
def poe(f): a=set(D.objects); bpy.ops.import_scene.gltf(filepath=FE+f); return {o.name:o for o in set(D.objects)-a}
Q=poe(f'fechadura-{n}.glb'); Q['porta']=list(poe(f'porta-{n}.glb').values())[0]; bpy.context.view_layer.update(); HZ=Q['macaneta'].location.z
if F['maca']: Q['macaneta'].matrix_world=Matrix.Translation((0,0,HZ))@Matrix.Rotation(-math.radians(F['maca']),4,'Y')@Matrix.Translation((0,0,-HZ))@Q['macaneta'].matrix_world
# mixa: a ponta fica no angulo, o cabo no angulo dele, e o que esta na mao segue a mao
R=F['mat']; O,X,Y,Z=[Vector(v) for v in R]; T=lambda q:O+(X-O)*q[0]+(Y-O)*q[1]+(Z-O)*q[2]; M=poe('mixa.glb'); livre=F['id'] in('procurar','forcar','abrir'); dx=SEAT-.0069 if livre else 0
for k,o in M.items():
    if (k=='mixa_inteira')==F['toco']: D.objects.remove(o); continue
    if k=='mixa_partida_toco': o.location=Vector((0,-SEAT,-.0008))+o.location+Vector((.001,-.004,-.5*9.8*F['t']**2)); continue
    me=o.data; mw=o.matrix_world.copy()
    if hasattr(me,'normals_split_custom_set'): pass
    for v in me.vertices:
        c=mw@v.co; q=(c.y-.0069,c.x,c.z-.0008); g=F['cb']+((F['a']-F['cb'])*max(0,1-max(0,-c.y)/.052) if livre else 0); g=math.radians(g); q=(q[0],q[1]*math.cos(g)-q[2]*math.sin(g),q[1]*math.sin(g)+q[2]*math.cos(g)); q=T(q); q=Vector((q.x-dx,q.y,q.z)); v.co=mw.inverted()@p(q)
    if me.has_custom_normals:
        bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.mesh.customdata_custom_splitnormals_clear()
    for f in me.polygons: f.use_smooth=True
if F['porta']:
    A=Matrix.Translation((-.74,0,0))@Matrix.Rotation(math.radians(F['porta']),4,'Z')@Matrix.Translation((.74,0,0))
    for k in('espelho','miolo','macaneta','porta'): Q[k].matrix_world=A@Q[k].matrix_world
    for o in M.values():
        try: o.matrix_world=o.matrix_world
        except ReferenceError: pass
else: A=Matrix.Identity(4)
def mat(nm,cor,ru,cor2=None,e=6,bp=.25):
    m=D.materials.new(nm); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=ru; c=t.nodes.new('ShaderNodeTexCoord'); no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=e; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.68; t.links.new(c.outputs['Object'],no.inputs[0]); x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*cor,1); x.inputs[7].default_value=(*(cor2 or cor),1); r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.35; r.inputs[2].default_value=.68; t.links.new(no.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],x.inputs[0]); t.links.new(x.outputs[2],b.inputs['Base Color']); u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bp; u.inputs['Distance'].default_value=.003; t.links.new(no.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal']); return m
def bloco(x0,x1,y0,y1,z0,z1,m,G=Matrix.Identity(4)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,0)); o=bpy.context.object; me=o.data
    for v in me.vertices: v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
    me.materials.append(m); o.matrix_world=G; return o
par=mat('parede',(.30,.27,.22),.85,(.44,.40,.33),9); por=mat('resto',*dict(comum=((.018,.075,.055),.5,(.03,.10,.075)),reforcada=((.10,.04,.015),.5,(.17,.075,.03)),multiponto=((.40,.35,.29),.5,(.46,.40,.34)))[n],14,.12)
esp=.035; yb=.0012
for a in((-.74,-.2052,-.918,1.12),(-.2048,.06,.1852,1.12),(-.2048,.06,-.918,-.1802)): bloco(a[0],a[1],yb,esp,a[2],a[3],por,A)
bloco(.064,2.5,-.012,.13,-.918,2.4,par); bloco(-3,-.744,-.012,.13,-.918,2.4,par); bloco(-.744,.064,-.012,.13,1.125,2.4,par); bloco(-4,4,-5,5,-.93,-.918,par); bloco(-4,4,3,3.1,-1,2.4,par)
# corpo
for ord_,(g,L) in enumerate(zip(D_['base'],F['malhas'])):
    me=D.meshes.new('corpo'); V=[(L[i],L[i+1],L[i+2]) for i in range(0,len(L),3)]; Ts=[t for t in (tuple(g['idx'][i:i+3]) for i in range(0,len(g['idx']),3)) if len(set(t))==3]; me.from_pydata(V,[],Ts); uv=me.uv_layers.new(name='u')
    for pl in me.polygons:
        for li in pl.loop_indices: v=me.loops[li].vertex_index; uv.data[li].uv=(g['uv'][v*2],1-g['uv'][v*2+1])
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00015); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=D.objects.new('corpo',me); CO.objects.link(o)
    for x in me.polygons: x.use_smooth=True
    m=o.modifiers.new('s','SUBSURF'); m.levels=0; m.render_levels=3; nm='body' if ord_==0 else 'head' if ord_==1 else 'opacity'
    mt=D.materials.new('pele'); mt.use_nodes=True; t=mt.node_tree; b=t.nodes['Principled BSDF']; im=t.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(TEX.replace('_body','_'+nm)); im.interpolation='Cubic'; t.links.new(im.outputs[0],b.inputs['Base Color'])
    if nm=='opacity': t.links.new(im.outputs[1],b.inputs['Alpha'])
    b.inputs['Subsurface Weight'].default_value=.10; b.inputs['Subsurface Radius'].default_value=(.010,.0035,.0018); b.inputs['Subsurface Scale'].default_value=.35; pos=t.nodes.new('ShaderNodeNewGeometry'); pr=None
    for e,f_,d in((380,.22,.0012),(1500,.18,.0004)):
        no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=e; no.inputs['Detail'].default_value=5; t.links.new(pos.outputs['Position'],no.inputs[0]); u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=f_; u.inputs['Distance'].default_value=d; t.links.new(no.outputs[0],u.inputs['Height']); pr and t.links.new(pr.outputs[0],u.inputs['Normal']); pr=u
    r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.40; r.inputs[4].default_value=.56; t.links.new(no.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Roughness']); t.links.new(pr.outputs[0],b.inputs['Normal']); me.materials.append(mt)
def area(q,a,w,h,en,c):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=en; l.color=c; o=D.objects.new('a',l); o.location=q; o.rotation_euler=(Vector(a)-Vector(q)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(o); o.visible_camera=False
W_=D.worlds.new('w'); sc.world=W_; W_.use_nodes=True; nt=W_.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); e=nt.nodes.new('ShaderNodeTexEnvironment'); hd=FE+'../../../carros/visor/hdri/rua-noite.hdr'
if os.path.exists(hd): e.image=D.images.load(hd); nt.links.new(e.outputs[0],bg.inputs[0])
if LUZ=='quente': bg.inputs[1].default_value=.35; area((-.42,-.40,.52),(0,0,.02),.07,.07,2.6,(1,.60,.29)); area((-.25,-1.3,.75),(0,0,0),.6,.4,7.5,(1,.74,.48)); area((.70,-.42,.10),(0,0,0),.10,.55,.9,(.50,.68,1)); area((-.12,-.42,-.38),(0,-.08,-.05),.22,.16,.5,(1,.76,.54))
else: bg.inputs[1].default_value=.42; area((.50,-.62,1.00),(0,0,0),.12,.05,3.6,(.80,.90,1)); area((-.9,-.7,.25),(0,0,0),.5,.10,.65,(1,.33,.10)); area((-.2,-1.5,.5),(0,0,0),.5,.5,3.0,(.55,.70,1)); area((-.12,-.42,-.38),(0,-.08,-.05),.22,.16,.4,(.6,.74,1))
if CAM=='corpo': area((-1.6,-2.4,1.3),(0,0,0),1,1,60,(1,.72,.45)); area((1.4,-2.0,1.0),(0,0,.1),.5,1.2,30,(.5,.68,1))
cams={'jogo':((-.235,-.055,.080),(-.02,.004,-.026),26,5.6,(-.02,0,0)),'perto':((-.32,-.25,.03),(-.085,.012,-.050),44,5.6,(-.075,0,-.06)),'maca':((-.29,-.41,.165),(-.085,-.045,.050),34,7,(-.06,-.06,HZ)),'corpo':((-1.95,.85,.55),(-.02,-.24,.02),34,8,(0,-.25,.1))}
P,Al,LE,FS,FO=cams[CAM]; c=D.cameras.new('c'); o=D.objects.new('c',c); CO.objects.link(o); sc.camera=o; o.location=p(P); o.rotation_euler=(p(Al)-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=LE; c.clip_start=.01; c.dof.use_dof=True; c.dof.focus_distance=(p(FO)-o.location).length; c.dof.aperture_fstop=FS; c.dof.aperture_blades=7
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; sc.cycles.sample_clamp_indirect=3; r.resolution_x=W; r.resolution_y=W*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.95; r.image_settings.file_format='JPEG'; r.image_settings.quality=92; r.filepath=os.path.abspath(OUT); bpy.ops.render.render(write_still=True)
