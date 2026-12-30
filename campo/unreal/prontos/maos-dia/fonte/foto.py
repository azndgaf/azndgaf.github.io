"""python3 foto.py cena.npz saida.jpg lado largura amostras -- mão já posta, peça de verdade, luz de loja"""
import sys,bpy,numpy as np,json,math,os; from mathutils import Vector,Matrix
E,OUT,W,S=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); z=np.load(E,allow_pickle=True); I=json.loads(str(z['info'])); P='/home/claude/repo/campo/unreal/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=bpy.data; CO=sc.collection
B=lambda q:Vector((q[0],-q[2],q[1]))
for k,(g,nos,mats) in enumerate(I['pecas']):
    a=set(D.objects); bpy.ops.import_scene.gltf(filepath=P+g); novo=set(D.objects)-a
    bpy.context.view_layer.update()
    for o in novo:
        nm=o.name.split('.')[0]
        if o.type!='MESH' or nm not in nos: continue
        M=Matrix(mats); 
        C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))); o.parent=None; o.matrix_world=C@M@C.inverted()@(Matrix.Identity(4) if I.get('pivo',1) else o.matrix_world); o['fica']=1
    for o in novo:
        if not o.get('fica'): D.objects.remove(o)
for m in D.materials:     # vidro das peças
    if not m.use_nodes: continue
    b=m.node_tree.nodes.get('Principled BSDF')
    if b and ('garrafa' in m.name.lower() or 'long' in m.name.lower() or I.get('ambar')) and b.inputs['Transmission Weight'].default_value>.1: b.inputs['Base Color'].default_value=(.50,.20,.03,1); b.inputs['IOR'].default_value=1.5; b.inputs['Roughness'].default_value=.04
    elif b and 'vidro' in m.name.lower(): 
        for l in list(b.inputs['Alpha'].links)+list(b.inputs['Base Color'].links): m.node_tree.links.remove(l)
        b.inputs['Base Color'].default_value=(.9,.95,.93,1); b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.03; b.inputs['Alpha'].default_value=1; b.inputs['IOR'].default_value=1.02
def pele(tom):
    m=D.materials.new('pele'); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; b=N['Principled BSDF']; at=lambda n:(lambda a:(setattr(a,'attribute_name',n),a)[1])(N.new('ShaderNodeAttribute'))
    cor=at('cor'); L.new(cor.outputs['Color'],b.inputs['Base Color']); ms=at('mascara'); sp=N.new('ShaderNodeSeparateColor'); L.new(ms.outputs['Color'],sp.inputs[0]); pos=at('repouso'); pr=None   # máscara: R unha, G ruga, B palma
    def noise(e,d,r=.6): n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=e; n.inputs['Detail'].default_value=d; n.inputs['Roughness'].default_value=r; L.new(pos.outputs['Vector'],n.inputs[0]); return n
    def mult(a,b_): x=N.new('ShaderNodeMath'); x.operation='MULTIPLY'; L.new(a,x.inputs[0]); (L.new(b_,x.inputs[1]) if not isinstance(b_,float) else setattr(x.inputs[1],'default_value',b_)); return x.outputs[0]
    inv=N.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; L.new(sp.outputs[0],inv.inputs[1]); semunha=inv.outputs[0]
    vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=900; L.new(pos.outputs['Vector'],vo.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[2].default_value=.22; L.new(vo.outputs[0],mr.inputs[0])
    rg=at('ruga'); 
    for h,f,d in((mr.outputs[0],.30,.00016),(noise(260,4).outputs[0],.25,.0009),(rg.outputs['Fac'],.75,.0011)):
        u=N.new('ShaderNodeBump'); u.inputs['Distance'].default_value=d; L.new(mult(semunha,f),u.inputs['Strength']); L.new(h,u.inputs['Height']); pr and L.new(pr,u.inputs['Normal']); pr=u.outputs[0]
    L.new(pr,b.inputs['Normal']); ro=N.new('ShaderNodeMapRange'); ro.inputs[3].default_value=.40; ro.inputs[4].default_value=.60; L.new(noise(420,3).outputs[0],ro.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='FLOAT'; L.new(sp.outputs[0],mx.inputs[0]); L.new(ro.outputs[0],mx.inputs[2]); mx.inputs[3].default_value=.24; L.new(mx.outputs[0],b.inputs['Roughness'])
    b.inputs['Subsurface Weight'].default_value=.22; b.inputs['Subsurface Radius'].default_value=(.0060,.0022,.0011); b.inputs['Subsurface Scale'].default_value=.5; return m
for k in range(int(z['maos'])):
    V,F=z[f'V{k}'],z[f'F{k}']; me=D.meshes.new('mao'); me.from_pydata([B(v) for v in V],[],F.tolist()); me.update(); 
    for n in('cor','mascara'): a=me.color_attributes.new(n,'FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([z[f'{n}{k}'],np.ones((len(V),1))],1).astype(np.float32).ravel())
    a=me.attributes.new('repouso','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',z[f'repouso{k}'].astype(np.float32).ravel()); a=me.attributes.new('ruga','FLOAT','POINT'); a.data.foreach_set('value',z[f'ruga{k}'].astype(np.float32))
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth=True
    o=D.objects.new('mao',me); CO.objects.link(o); me.materials.append(pele(0))
def bloco(a,b,cor,ru):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; a,b=np.array(a),np.array(b); c=(a+b)/2; s=abs(b-a); o.location=B(c); o.scale=(s[0],s[2],s[1]); m=D.materials.new('b'); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*cor,1); p.inputs['Roughness'].default_value=ru; o.data.materials.append(m)
for x in I.get('blocos',[]): bloco(*x)
def area(q,a,w,h,en,c): l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=en; l.color=c; o=D.objects.new('a',l); o.location=q; o.rotation_euler=(Vector(a)-Vector(q)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(o); o.visible_camera=False
c=B(I['centro']); cm=B(I['camera']); fr=(c-cm).normalized(); up=Vector(B(I.get('cima',[0,1,0]))); di=fr.cross(up).normalized(); up=di.cross(fr)
area(c-fr*.35-di*.45+up*.55,c,.35,.35,5.2,(1,.90,.78)); area(c-fr*.5+di*.7+up*.1,c,.5,.5,2.4,(.72,.84,1)); area(c+fr*.35+di*.25+up*.6,c,.25,.25,3.2,(1,.82,.62))
w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); bg.inputs[0].default_value=(.20,.21,.23,1); bg.inputs[1].default_value=.55
ca=D.cameras.new('c'); o=D.objects.new('c',ca); CO.objects.link(o); sc.camera=o; o.location=cm; o.rotation_euler=Matrix((di,up,-fr)).transposed().to_euler(); ca.lens=I.get('lente',38); ca.clip_start=.01; ca.dof.use_dof=True; ca.dof.focus_distance=(c-cm).length*.93; ca.dof.aperture_fstop=13
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; sc.cycles.sample_clamp_indirect=3; r.resolution_x=W; r.resolution_y=W*5//6; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35; r.image_settings.file_format='JPEG'; r.image_settings.quality=93; r.filepath=os.path.abspath(OUT); bpy.ops.render.render(write_still=True)
