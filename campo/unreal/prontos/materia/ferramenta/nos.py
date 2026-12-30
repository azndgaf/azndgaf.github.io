# Nós do Blender escritos como conta, e a cena de prova com três luzes: rasante, frente e reflexo
import bpy,sys,os,math,numpy as np; from base import *; from mathutils import Vector
class K:      # nós escritos como conta
    def __init__(s,nome): s.m=bpy.data.materials.new(nome); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('ShaderNodeOutputMaterial'); s.b=s.n('ShaderNodeBsdfPrincipled'); s.l(s.b.outputs[0],s.o.inputs[0]); s.P=s.n('ShaderNodeNewGeometry').outputs['Position']
    def n(s,k,**p): x=s.t.nodes.new(k); [setattr(x,a,b) for a,b in p.items()]; return x
    def l(s,a,b): s.t.links.new(a,b)
    def p(s,k,v): s.l(v,k) if isinstance(v,bpy.types.NodeSocket) else setattr(k,'default_value',v)
    def M(s,op,*a): x=s.n('ShaderNodeMath',operation=op); [s.p(x.inputs[i],v) for i,v in enumerate(a)]; return x.outputs[0]
    def V(s,op,*a): x=s.n('ShaderNodeVectorMath',operation=op); [s.p(x.inputs[i],v) for i,v in enumerate(a)]; return x.outputs[0]
    def esc(s,v,k): x=s.n('ShaderNodeVectorMath',operation='SCALE'); s.p(x.inputs[0],v); s.p(x.inputs['Scale'],k); return x.outputs[0]
    ad=lambda s,*a:a[0] if len(a)==1 else s.M('ADD',a[0],s.ad(*a[1:])); mu=lambda s,*a:a[0] if len(a)==1 else s.M('MULTIPLY',a[0],s.mu(*a[1:])); su=lambda s,a,b:s.M('SUBTRACT',a,b); um=lambda s,a:s.M('SUBTRACT',1.,a)
    def mix(s,a,b,t): return s.V('ADD',s.esc(a,s.um(t)),s.esc(b,t))
    def mf(s,a,b,t): return s.ad(s.mu(a,s.um(t)),s.mu(b,t))
    def ss(s,a,b,x): r=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); s.p(r.inputs[0],x); s.p(r.inputs[1],a); s.p(r.inputs[2],b); return r.outputs[0]
    def img(s,f,uv,cor=False,ext='REPEAT',cub=False): x=s.n('ShaderNodeTexImage'); x.image=bpy.data.images.load(f,check_existing=True); x.image.colorspace_settings.name='sRGB' if cor else 'Non-Color'; x.extension=ext; x.interpolation='Cubic' if cub else 'Linear'; s.l(uv,x.inputs[0]); return x.outputs[0]
    def rot(s,v,g): x=s.n('ShaderNodeVectorRotate',rotation_type='Z_AXIS'); s.p(x.inputs[0],v); x.inputs['Angle'].default_value=math.radians(g); return x.outputs[0]
    def sep(s,v): x=s.n('ShaderNodeSeparateXYZ'); s.l(v,x.inputs[0]); return x.outputs
    def com(s,x,y,z=0.): c=s.n('ShaderNodeCombineXYZ'); [s.p(c.inputs[i],v) for i,v in enumerate((x,y,z))]; return c.outputs[0]
    dec=lambda s,x:s.V('SUBTRACT',s.esc(x,2.),(1,1,1))
    def var(s,m,c,d=(0,0)): return s.sep(s.img(MT+'M_variacao.png',s.V('ADD',s.esc(s.P,1/m),(*d,0))))[c]
    def duas_velha(s,arq,met,gira,desl,t,cor=False,sufs=('cor','normal','orm','altura')):      # duas leituras da mesma textura, trocadas por mancha
        A=s.esc(s.P,1/met); B=s.V('ADD',s.esc(s.rot(s.P,gira),1/met),(*desl,0)); I=lambda q,c=False:(s.img(f'{MT}T_{arq}_{q}.jpg',A,c),s.img(f'{MT}T_{arq}_{q}.jpg',B,c)); a,b=I('normal'); return s.mix(*I('cor',True),t),s.mix(s.dec(a),s.rot(s.dec(b),-gira),t),s.sep(s.mix(*I('orm'),t))[1],s.sep(s.mix(*I('altura'),t))[0]
def liso(nome,cor,r=.6,m=0,em=0):
    k=K(nome); k.b.inputs['Base Color'].default_value=(*cor,1); k.b.inputs['Roughness'].default_value=r; k.b.inputs['Metallic'].default_value=m
    if em: k.b.inputs['Emission Color'].default_value=(*cor,1); k.b.inputs['Emission Strength'].default_value=em
    return k.m
def faz(nome,V,F,mat,uv=None,N=None):      # V já no Blender
    m=bpy.data.meshes.new(nome); V=np.asarray(V,f4); F=np.asarray(F,np.int32); q=F.shape[1]; m.vertices.add(len(V)); m.vertices.foreach_set('co',V.ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel()); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,q,dtype=np.int32)); m.update(calc_edges=True); m.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    if uv is not None: u=m.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.asarray(uv,f4)[F.ravel()].ravel())
    if mat: m.materials.append(mat)
    o=bpy.data.objects.new(nome,m); bpy.context.scene.collection.objects.link(o); return o

def uvn(k,nome): x=k.n('ShaderNodeUVMap'); x.uv_map=nome; return x.outputs[0]
def fecha(k,c,r,n=None,H=None,met=None,esp=None):
    if n is not None: v=k.n('ShaderNodeNormalMap'); v.uv_map=k.uvn; k.l(k.V('ADD',k.esc(k.V('NORMALIZE',n),.5),(.5,.5,.5)),v.inputs['Color']); n=v.outputs[0]
    if H is not None:
        b=k.n('ShaderNodeBump'); b.inputs['Distance'].default_value=1.; k.l(H,b.inputs['Height']); 
        if n is not None: k.l(n,b.inputs['Normal'])
        n=b.outputs[0]
    if n is not None: k.l(n,k.b.inputs['Normal'])
    k.p(k.b.inputs['Base Color'],c); k.p(k.b.inputs['Roughness'],r)
    if met is not None: k.p(k.b.inputs['Metallic'],met)
    return k.m
def quadro(nome,cx,cy,cz,l,h,eixo,mat):      # retângulo; eixo = para onde olha
    import mathutils; m=bpy.data.meshes.new(nome); m.from_pydata([(-l/2,-h/2,0),(l/2,-h/2,0),(l/2,h/2,0),(-l/2,h/2,0)],[],[(0,1,2,3)]); u=m.uv_layers.new(name='UVMap'); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; m.materials.append(mat); o=bpy.data.objects.new(nome,m); o.location=(cx,cy,cz); o.rotation_euler=Vector(eixo).to_track_quat('Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def tijolo(nome,a,b,mat): c=[(x,y,z) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])]; m=bpy.data.meshes.new(nome); m.from_pydata(c,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); m.materials.append(mat); o=bpy.data.objects.new(nome,m); bpy.context.scene.collection.objects.link(o)
def sala():      # parede de prova em y = 0, olhando para -y. Janela com grade no fundo (x = 3), lâmpada no teto
    bpy.ops.wm.read_factory_settings(use_empty=True)
def monta(luz,alvo=(1.2,1.1)):
    sc=bpy.context.scene; ax,az=alvo; tin=liso('sala',(.42,.38,.31),.7); esc=liso('esc',(.05,.05,.055),.4)
    quadro('fundo',1.2,-2.4,1.2,7,2.7,(0,1,0),tin); quadro('teto',1.2,-1.2,2.55,7,2.6,(0,0,-1),liso('teto',(.6,.58,.54),.8)); quadro('piso',1.2,-1.2,0,7,2.6,(0,0,1),liso('piso',(.16,.08,.05),.35)); quadro('esq',-2.2,-1.2,1.2,2.6,2.8,(1,0,0),tin)
    for a,b in(((3.4,-2.4,0),(3.42,0,.80)),((3.4,-2.4,2.05),(3.42,0,2.6)),((3.4,-.18,.80),(3.42,0,2.05)),((3.4,-2.4,.80),(3.42,-1.38,2.05))): tijolo('p',a,b,tin)
    for i in range(6): y=-.18-.24*i*1.; tijolo('g',(3.36,y-.008,.80),(3.376,y+.008,2.05),esc) if i<6 else 0
    for z in(.8,1.21,1.63,2.04): tijolo('g',(3.355,-1.38,z-.012),(3.38,-.18,z+.012),esc)
    k=K('ceu'); k.t.nodes.remove(k.b); e=k.n('ShaderNodeEmission'); g=k.sep(k.P)[2]; ceu=k.mix((.30,.33,.30),(.62,.80,1.),k.ss(1.12,1.22,g)); ceu=k.mix(ceu,(1.,.97,.92),k.ss(1.5,2.1,g)); k.l(ceu,e.inputs[0]); e.inputs[1].default_value={'rasante':.25,'frente':1.2,'reflexo':5.}[luz]; k.l(e.outputs[0],k.o.inputs[0]); quadro('ceu',3.9,-.8,1.4,2.6,2.2,(-1,0,0),k.m)
    def area(p,a,w,h,en,c): l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=en; l.color=c; o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
    if luz=='rasante': area((ax-.55,-.075,min(az+.42,2.34)),(ax,0,az),.04,.04,7.5,(1,.82,.60))
    if luz=='frente': area((ax-.5,-1.1,min(az+.7,2.25)),(ax,0,az),.35,.35,14,(1,.93,.84))
    if luz=='reflexo': area((3.3,-.8,1.4),(1,-.3,1.1),1.1,1.2,26,(.82,.91,1))
    b=liso('bulbo',(1,.78,.5),.5,0,40 if luz!='rasante' else 4); bpy.ops.mesh.primitive_uv_sphere_add(radius=.032,location=(1.9,-.9,1.95)); bpy.context.object.data.materials.append(b)
    sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; (sc.world.node_tree.nodes.get('Background') or sc.world.node_tree.nodes.new('ShaderNodeBackground')).inputs[1].default_value=0.
def foto(arq,luz,alvo=(1.2,1.1),dist=.20,foco=None):
    sc=bpy.context.scene; ax,az=alvo; de={'rasante':(ax+.05,-dist,az-.05),'frente':(ax,-dist,az),'reflexo':(ax-.33,-dist*.62,az-.02)}[luz]; pa={'rasante':(ax-.01,0,az),'frente':(ax,0,az),'reflexo':(ax+.02,0,az)}[luz]
    c=bpy.data.cameras.new('c'); c.lens={'reflexo':26}.get(luz,24); c.clip_start=.005; o=bpy.data.objects.new('c',c); o.location=de; o.rotation_euler=(Vector(pa)-Vector(de)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o; c.dof.use_dof=True; c.dof.focus_distance=(Vector(pa)-Vector(de)).length; c.dof.aperture_fstop=11 if luz!='reflexo' else 16
    R=sc.render; R.engine='CYCLES'; sc.cycles.samples=int(os.environ.get('AM','64')); sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.cycles.sample_clamp_indirect=4; R.resolution_x,R.resolution_y=[int(v) for v in os.environ.get('RES','1200x900').split('x')]; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(os.environ.get('EV','0')); R.image_settings.file_format='JPEG'; R.image_settings.quality=93; R.filepath=os.path.abspath(arq); bpy.ops.render.render(write_still=True)
MT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../exporta/materiais')+'/'
def var_(s,m,c,d=(0,0)):      # variação no plano da parede: x e altura
    if not hasattr(s,'W'): q=s.sep(s.P); s.W=s.com(q[0],q[2])
    return s.sep(s.img(MT+'M_variacao.png',s.V('ADD',s.esc(s.W,1/m),(*d,0))))[c]
K.var=var_
