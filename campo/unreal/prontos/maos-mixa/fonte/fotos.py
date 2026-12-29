# Fotos de prova no cenario e na luz do alvo-mixa.py, com a mao lida do JSON. python3 fotos.py quadros.json textura_corpo.webp pele saida.jpg indice camera largura amostras
import sys,json,math,os
K,TEX,QUEM,OUT,I,CAM,W,S=sys.argv[1:9]; I=int(I); W=int(W); S=int(S)
AQ=os.path.dirname(os.path.abspath(__file__)); src=open(AQ+'/../../fechadura/alvo-mixa.py').read(); a=src.index('# mixa: arame de aco dobrado'); b=src.index('# luz: lampada quente'); c=src.index("c=D.cameras.new('c')")
defs=src[a:b]; defs=defs[:defs.index("e=D.objects.new('eixo',None)")]
sys.argv=['x','--','x','64','1','0']; D_=json.load(open(K)); F=D_['F'][I]; ab=F['id']=='abrir'
G_=dict(__name__='alvo'); s1=src[:a]
exec(compile(s1+defs,'alvo','exec'),G_)
import bpy; from mathutils import Vector,Matrix; D=bpy.data; CO=bpy.context.scene.collection
# a macaneta gira com o eixo; a porta gira na dobradica
if F['maca']:
    for o in list(CO.objects):
        if o.name.startswith('mac') or (o.name.startswith('Sphere')): 
            M=Matrix.Translation((0,0,.5))@Matrix.Rotation(-math.radians(F['maca']),4,'Y')@Matrix.Translation((0,0,-.5)); bpy.context.view_layer.update(); o.matrix_world=M@o.matrix_world
if ab:
    for o in CO.objects:
        if o.name.startswith('Plane') and o.scale.x>10: o.scale=(8,20.5,1); o.location=(-3.4,0,1.0)
    M=Matrix.Translation((-7.4,0,0))@Matrix.Rotation(math.radians(F['porta']),4,'Z')@Matrix.Translation((7.4,0,0)); bpy.context.view_layer.update()
    for o in list(CO.objects): o.matrix_world=M@o.matrix_world
    t=G_['T']('parede'); t.L(t.mx(t.mr(t.no(.6,9,.65),.35,.68),(.30,.27,.22),(.46,.42,.35)),t.b.inputs['Base Color']); t.b.inputs['Roughness'].default_value=.8; t.L(t.bump(t.no(5,9,.7),.35,.03),t.b.inputs['Normal'])
    for x0,x1,z0,z1 in((-40,-7.5,-10,20),(.75,30,-10,20),(-7.5,.75,11.4,20)):
        bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,.6,(z0+z1)/2)); o=bpy.context.object; o.scale=(x1-x0,1.2,z1-z0); o.data.materials.append(t.m)
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,-9.7)); bpy.context.object.data.materials.append(t.m)
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,30,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(G_['VAO'])
p=lambda q:(q[1]*10,q[0]*10,q[2]*10-.52)
G_['arame']([p(q) for q in F['arame']],.0075,G_['ACO']); G_['arame']([p(q) for q in F['cabo']],.036,G_['FITA'])
Q=[Vector(p(q)) for q in F['cabo']]
for k in range(9):
    u=k/8*2.72; i=int(min(2,u)); f_=u-i; q=Q[i].lerp(Q[i+1],f_); d=(Q[i+1]-Q[i]).normalized(); bpy.ops.mesh.primitive_torus_add(major_radius=.0355,minor_radius=.0032,location=q,major_segments=40,minor_segments=8); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(d+Vector((.10,0,.06))).to_track_quat('Z','Y'); o.data.materials.append(G_['FITA']); [setattr(x,'use_smooth',True) for x in o.data.polygons]
if F.get('toco'):   # a ponta que partiu, caindo
    z=.5*9.8*F['t']**2*10
    if z<3: G_['arame']([(.0,.0-.02,-.50-z),(.004,-.09,-.505-z),(.012,-.17,-.53-z)],.0075,G_['ACO'])
# corpo
import bmesh
def corpo():
    for ord_,(g,L) in enumerate(zip(D_['base'],F['malhas'])):
        me=D.meshes.new('corpo'); V=[(L[i],L[i+1],L[i+2]) for i in range(0,len(L),3)]; V=[(x*10,y*10,z*10-.52) for x,y,z in V]; T=[tuple(g['idx'][i:i+3]) for i in range(0,len(g['idx']),3)]; T=[t for t in T if len(set(t))==3]; me.from_pydata(V,[],T); uv=me.uv_layers.new(name='u')
        for pl in me.polygons:
            for li in pl.loop_indices: v=me.loops[li].vertex_index; uv.data[li].uv=(g['uv'][v*2],1-g['uv'][v*2+1])
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0015); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=D.objects.new('corpo',me); CO.objects.link(o); [setattr(x,'use_smooth',True) for x in me.polygons]
        n='body' if ord_==0 else 'head' if ord_==1 else 'opacity'
        m=o.modifiers.new('s','SUBSURF'); m.levels=0; m.render_levels=3; m.boundary_smooth='PRESERVE_CORNERS'
        t=G_['T']('pele'); im=t.N('TexImage'); im.image=D.images.load(TEX if 'body' in n else TEX.replace('_body','_'+n)); im.interpolation='Cubic'; b_=t.b; t.L(im.outputs[0],b_.inputs['Base Color']); n=='opacity' and t.L(im.outputs[1],b_.inputs['Alpha']); b_.inputs['Subsurface Weight'].default_value=.10; b_.inputs['Subsurface Radius'].default_value=(.10,.035,.018); b_.inputs['Subsurface Scale'].default_value=.35; po=t.no(150,3,.6); ru=t.no(38,6,.65); r=t.mr(po,.3,.7,.40,.56); t.L(r,b_.inputs['Roughness']); nn=t.bump(ru,.22,.012); nn=t.bump(po,.18,.004,nn); t.L(nn,b_.inputs['Normal']); me.materials.append(t.m)
corpo()
G_['GIRO']=0; exec(compile(src[b:c],'luz','exec'),G_)
cams={'jogo':((-.215,-.05,.075),(-.02,0,-.022),26,2.8,(-.02,0,0)),'perto':((-.30,-.24,.03),(-.085,.012,-.045),46,3.2,(-.075,0,-.05)),'maca':((-.27,-.40,.20),(-.075,-.045,.085),34,4,(-.06,-.06,.09)),'corpo':((-1.95,.85,.55),(-.02,-.24,.02),34,8,(0,-.25,.1))}
P,A,LE,FS,FO=cams[CAM]; c=D.cameras.new('c'); o=D.objects.new('c',c); CO.objects.link(o); sc=bpy.context.scene; sc.camera=o; o.location=p(P); o.rotation_euler=(Vector(p(A))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=LE; c.dof.use_dof=True; c.dof.focus_distance=(Vector(p(FO))-o.location).length; c.dof.aperture_fstop=FS; c.dof.aperture_blades=7
# a camera ficou mais aberta que a do alvo: mais luz de rebatida na mao
G_['area']((-1.6,-4.5,-3.2),(0,-1,-1),2.4,1.6,120,(1,.74,.50)); G_['area']((2.6,-4.2,3.0),(0,-1,-.6),1.6,1.6,90,(.80,.88,1))
if CAM in('maca','corpo'): G_['area']((-6,-14,12),(0,-2,0),8,8,2600,(1,.80,.56)); G_['area']((9,-10,4),(0,-2,0),5,8,1300,(.55,.72,1))
sc.render.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.render.resolution_x=W; sc.render.resolution_y=W*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.55; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=92; sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)
