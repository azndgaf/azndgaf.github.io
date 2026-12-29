import bpy,sys,numpy as np,math,bmesh
from mathutils import Vector
CASO=sys.argv[sys.argv.index('--')+1]; ANG=sys.argv[sys.argv.index('--')+2]; SAI=sys.argv[sys.argv.index('--')+3]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='campo/unreal/exporta/carros/tor-quintal-l0.glb')
obs=[o for o in bpy.data.objects if o.type=='MESH']
# mundo Blender: x=x, y=-Zgltf, z=Ygltf ; frente = -y
rng=np.random.default_rng(4)
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
# vinco: poucas dobras grandes, quase todas atravessadas (de um lado ao outro), e miudeza so na beirada
def dob(L,ax,az,f): d=np.array([ax,1.,az]); return d/np.linalg.norm(d),2*np.pi/L,f
dobras=[dob(.62,.30,.2,1.1),dob(.47,-.42,.1,2.9),dob(.36,.75,-.2,.6)]
miudas=[dob(.17,.9,.3,1.9),dob(.12,-.7,.5,4.0),dob(.085,.4,-.8,.2)]
def tri(u): return 2/np.pi*np.arcsin(np.sin(u)*.985)
def soma(p,ds,am):
    q=p+.05*np.sin(p[:,[1,2,0]]*5.3+1.3); r=np.zeros(len(p))
    for (d,k,f),a in zip(ds,am): r+=a*tri(q@d*k+f)
    return r
def vinco(p): return soma(p,dobras,(1,.75,.45))/1.5
def miudo(p): return soma(p,miudas,(1,.7,.45))/1.5
def amassa(p,n,nome):
    """p em metros (x lado, f frente positiva, z cima)"""
    x,f,z=p[:,0].copy(),-p[:,1].copy(),p[:,2].copy(); q=p.copy()
    F0,F1=.78,2.06   # do pe do para-brisa ate a placa
    if CASO=='leve':   D=.14; larg=np.exp(-((x-.55)/.55)**2); perto=1
    elif CASO=='medio':D=.32; larg=.72+.28*np.exp(-((x-.35)/.6)**2)
    elif CASO=='poste':D=.52; larg=.30+.70*np.exp(-(np.abs(x-.12)/.30)**2.2)
    u=np.clip((f-F0)/(F1-F0),0,1)                 # 0 no para-brisa, 1 na ponta
    ini={'leve':.55,'medio':.22,'poste':.08}[CASO]
    e=smooth(ini,1,u)*larg                        # quanto recua
    rec=D*e
    f2=f-rec
    # o que nao cabe mais sobe (capo) ou abre (paralama)
    alto=smooth(.70,.88,z); meio=np.clip((u-ini)/(1-ini),0,1)
    arco=np.where(meio<.55,meio/.55,(1-meio)/.45)  # V invertido
    if nome.startswith('capo'): z=z+D*.62*np.clip(arco,0,1)*larg**.5
    elif nome.startswith(('paralama','farol')): z=z+D*.10*np.clip(arco,0,1); x=x+np.sign(x)*D*.20*np.clip(arco,0,1)*larg
    elif nome.startswith('parachoque_f'): z=z-D*.18*smooth(.35,1,np.abs(x)/.8)*(x>0)
    # vinco proporcional ao esmagamento, na normal
    des=smooth(0,.5,meio)*larg*(1-.45*smooth(.93,1,meio))
    am=D*{'capo':.165,'para':.13,'grad':.07,'faro':.03}.get(nome[:4],.04)
    if nome.startswith('parachoque'): am=D*.05
    v=vinco(np.stack([x,f,z],1))*am*des
    v=v+miudo(np.stack([x,f,z],1))*D*.030*smooth(.72,1,meio)*larg*(0 if nome.startswith('parachoque') else 1)
    if nome[:4] in('carr',): v=v*(u>0)
    global forca; forca=np.clip(des*1.1+smooth(.6,1,meio)*larg*.35,0,1)*min(1,D/.3)
    q[:,0]=x+n[:,0]*v; q[:,1]=-(f2)+n[:,1]*v; q[:,2]=z+n[:,2]*v
    return q
moles=('capo','paralama','parachoque_f','grade','farol','placa_f','emblema_f','radiador','cofre','motor','bateria','carroceria','chassi','centro','churrasqueira','limpador')
for o in obs:
    if not o.name.startswith(moles): continue
    me=o.data; bpy.context.view_layer.objects.active=o
    for s in bpy.data.objects: s.select_set(s==o)
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if o.name.startswith(('capo','paralama','parachoque_f','carroceria','grade')):
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
        for alvo in (.09,.05,.03):
            ed=[e for e in bm.edges if e.calc_length()>alvo and min(-e.verts[0].co.y,-e.verts[1].co.y)>.6]
            if ed: bmesh.ops.subdivide_edges(bm,edges=ed,cuts=1,use_grid_fill=False); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
        bm.normal_update(); bm.to_mesh(me); bm.free()
    p=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',p); p=p.reshape(-1,3); n=np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal',n); n=n.reshape(-1,3)
    q=amassa(p,n,o.name); me.vertices.foreach_set('co',q.ravel()); at=me.attributes.new('dano','FLOAT','POINT'); at.data.foreach_set('value',forca.astype('f4')); 
    if me.attributes.get('custom_normal'): me.attributes.remove(me.attributes['custom_normal'])
    me.update()
    if o.name.startswith(('capo','paralama','parachoque_f','carroceria')): 
        for pl in me.polygons: pl.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(38))
def mat(nm,**k):
    m=bpy.data.materials.get(nm); 
    if not m: return
    b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    for a,v in k.items():
        i=b.inputs[a.replace('_',' ')]
        for l in list(i.links): m.node_tree.links.remove(l)
        i.default_value=v
mat('pintura',Base_Color=(.42,.012,.016,1),Roughness=.32,Metallic=.0,Coat_Weight=1.,Coat_Roughness=.05)
def risca():
    m=bpy.data.materials['pintura']; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); N=nt.nodes.new; L=nt.links.new
    at=N('ShaderNodeAttribute'); at.attribute_name='dano'; tc=N('ShaderNodeTexCoord')
    mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3,38,30); L(tc.outputs['Object'],mp.inputs[0]); r=N('ShaderNodeTexNoise'); r.inputs['Scale'].default_value=1.6; r.inputs['Detail'].default_value=9; r.inputs['Roughness'].default_value=.72; L(mp.outputs[0],r.inputs['Vector'])
    r2=N('ShaderNodeTexNoise'); r2.inputs['Scale'].default_value=9; r2.inputs['Detail'].default_value=8; L(tc.outputs['Object'],r2.inputs['Vector'])
    def op(o,a,b):
        n=N('ShaderNodeMath'); n.operation=o
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: L(v,n.inputs[i])
        return n.outputs[0]
    f=op('ADD',op('MULTIPLY',at.outputs['Fac'],.27),op('ADD',op('MULTIPLY',r.outputs[0],.5),op('MULTIPLY',r2.outputs[0],.5)))
    def rampa(x,a,c): n=N('ShaderNodeMapRange'); n.inputs[1].default_value=a; n.inputs[2].default_value=c; L(x,n.inputs[0]); return n.outputs[0]
    prim=rampa(f,.835,.845); aco=rampa(f,.865,.875)
    m1=N('ShaderNodeMix'); m1.data_type='RGBA'; m1.inputs[6].default_value=(.42,.012,.016,1); m1.inputs[7].default_value=(.20,.20,.19,1); L(prim,m1.inputs[0]); m2=N('ShaderNodeMix'); m2.data_type='RGBA'; m2.inputs[7].default_value=(.34,.33,.32,1); L(m1.outputs[2],m2.inputs[6]); L(aco,m2.inputs[0]); L(m2.outputs[2],b.inputs['Base Color'])
    L(aco,b.inputs['Metallic']); co=op('SUBTRACT',1.0,prim); L(co,b.inputs['Coat Weight']); ro=N('ShaderNodeMapRange'); ro.inputs[3].default_value=.32; ro.inputs[4].default_value=.62; L(prim,ro.inputs[0]); L(ro.outputs[0],b.inputs['Roughness'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.0006; bp.invert=True; L(prim,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
risca()
def quebra(nm,lim):
    o=bpy.data.objects[nm]; ix={i for i,m in enumerate(o.data.materials) if m and m.name=='lente'}; bm=bmesh.new(); bm.from_mesh(o.data); r=np.random.default_rng(2); C=[f for f in bm.faces if f.material_index in ix]
    if C:
        P=np.array([f.calc_center_median() for f in C]); S=P[r.integers(0,len(P),26)]; k=np.argmin(((P[:,None]-S[None])**2).sum(2),1); fora=r.random(26)<lim
        bmesh.ops.delete(bm,geom=[f for f,j in zip(C,k) if fora[j]],context='FACES'); bm.to_mesh(o.data)
    bm.free()
if CASO!='leve': quebra('farol_e',.7)
if CASO=='poste': quebra('farol_d',.45)
mat('vidro',Base_Color=(.9,.95,.93,1),Roughness=.02,Transmission_Weight=1.)
mat('lente',Transmission_Weight=1.,Roughness=.03)
sc=bpy.context.scene; W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; bg=W.node_tree.nodes['Background']; bg.inputs[0].default_value=(.55,.62,.72,1); bg.inputs[1].default_value=.35
def area(l,r,s,e,c=(1,1,1)):
    d=bpy.data.lights.new('a','AREA'); d.size=s; d.size_y=s*.35; d.shape='RECTANGLE'; d.energy=e; d.color=c; o=bpy.data.objects.new('a',d); o.location=l; o.rotation_euler=(Vector(r)-Vector(l)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
area((-3.5,-6,4.2),(0,-1.2,.5),4,520); area((4.5,-3,2.6),(0,-1,.6),3,260,(1,.86,.7)); area((0,2,5),(0,0,.8),5,300,(.8,.9,1))
bpy.ops.mesh.primitive_plane_add(size=40); g=bpy.context.object; m=bpy.data.materials.new('chao'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.035,.036,.04,1); b.inputs['Roughness'].default_value=.38
nz=m.node_tree.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=140; bp=m.node_tree.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.006; m.node_tree.links.new(nz.outputs[0],bp.inputs['Height']); m.node_tree.links.new(bp.outputs[0],b.inputs['Normal']); g.data.materials.append(m)
if CASO=='poste':
    bpy.ops.mesh.primitive_cylinder_add(radius=.13,depth=6,location=(.12,-2.06+.52-.14,3),vertices=64); c=bpy.context.object; bpy.ops.object.shade_smooth(); mm=bpy.data.materials.new('conc'); mm.use_nodes=True; mm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.3,.29,.27,1); mm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.9; c.data.materials.append(mm)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
P={'34':((3.0,-4.3,1.55),(.15,-1.15,.62),42),'34e':((-2.9,-4.2,1.6),(0,-1.1,.62),42),'perto':((1.7,-3.2,1.25),(.25,-1.45,.72),48)}[ANG]
co.location=P[0]; co.rotation_euler=(Vector(P[1])-Vector(P[0])).to_track_quat('-Z','Y').to_euler(); cam.lens=P[2]
sc.render.engine='CYCLES'; sc.cycles.samples=48; sc.cycles.use_denoising=True; sc.render.resolution_x=1100; sc.render.resolution_y=700; sc.view_settings.view_transform='AgX'; sc.render.filepath=SAI; sc.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
