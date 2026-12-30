"""python3 foto.py fios.npz pasta vistas amostras largura"""
import bpy,numpy as np,sys,math,time,os
from mathutils import Vector
fios,pasta,vistas,AM,W=sys.argv[1:6];AM,W=int(AM),int(W);os.makedirs(pasta,exist_ok=True);CINZA=os.environ.get('CINZA')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='../../corpo-dos-dois/roupa/ela_camiseta.glb')
S=bpy.context.scene
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.name.startswith('ela_camiseta') and '.00' not in o.name and 'ponto' not in o.name:
        M=bpy.data.materials.new('algodao');M.use_nodes=True;pp=M.node_tree.nodes['Principled BSDF'];pp.inputs['Base Color'].default_value=(.20,.225,.25,1);pp.inputs['Roughness'].default_value=.95;pp.inputs['Sheen Weight'].default_value=.25;nn=M.node_tree.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=900;tt=M.node_tree.nodes.new('ShaderNodeTexCoord');M.node_tree.links.new(tt.outputs['Object'],nn.inputs['Vector']);bb=M.node_tree.nodes.new('ShaderNodeBump');bb.inputs['Strength'].default_value=.35;bb.inputs['Distance'].default_value=.0004;M.node_tree.links.new(nn.outputs[0],bb.inputs['Height']);M.node_tree.links.new(bb.outputs[0],pp.inputs['Normal']);o.data.materials.clear();o.data.materials.append(M)
    if o.type=='MESH' and ('Ico' in o.name or '.00' in o.name or 'etiq' in o.name): bpy.data.objects.remove(o)
def no(M): t=M.node_tree;return t,t.nodes['Principled BSDF']
def novo(n): M=bpy.data.materials.new(n);M.use_nodes=True;return M
c=np.load('cabeca.npz');me=bpy.data.meshes.new('pele');me.from_pydata(c['V'].tolist(),[],c['T'].tolist());me.update();me.shade_smooth()
a=me.attributes.new('couro','FLOAT','POINT');a.data.foreach_set('value',np.load('couro.npy'));o=bpy.data.objects.new('pele',me);S.collection.objects.link(o);sb=o.modifiers.new('s','SUBSURF');sb.levels=sb.render_levels=0
M=novo('pele');t,p=no(M);N=t.nodes;lk=t.links.new
at=N.new('ShaderNodeAttribute');at.attribute_name='couro';tc=N.new('ShaderNodeTexCoord')
def ru(e,d=6,r=.6): x=N.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=e;x.inputs['Detail'].default_value=d;x.inputs['Roughness'].default_value=r;lk(tc.outputs['Object'],x.inputs['Vector']);return x.outputs[0]
def mix(f,a,b):
    m=N.new('ShaderNodeMix');m.data_type='RGBA'
    for s,v in((m.inputs[0],f),(m.inputs[6],a),(m.inputs[7],b)):
        if isinstance(v,(tuple,float)): s.default_value=v if isinstance(v,float) else (*v,1)
        else: lk(v,s)
    return m.outputs[2]
def rampa(f,a,b,x=0,y=1): r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=a;r.inputs[2].default_value=b;r.inputs[3].default_value=x;r.inputs[4].default_value=y;lk(f,r.inputs[0]);return r.outputs[0]
def vezes(a,b): m=N.new('ShaderNodeMath');m.operation='MULTIPLY';lk(a,m.inputs[0]);(lk(b,m.inputs[1]) if not isinstance(b,float) else setattr(m.inputs[1],'default_value',b));return m.outputs[0]
pele=mix(rampa(ru(28),.35,.7),(.50,.285,.19),(.43,.215,.14));pele=mix(rampa(ru(420,3),.52,.75,0,.35),pele,(.30,.14,.09))
vo=N.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=750;lk(tc.outputs['Object'],vo.inputs['Vector']);pont=rampa(vo.outputs['Distance'],.42,.12)
cor=mix(vezes(at.outputs['Fac'],.72),pele,(.115,.066,.048));cor=mix(vezes(at.outputs['Fac'],vezes(pont,.6)),cor,(.05,.03,.022));lk(cor,p.inputs['Base Color'])
p.inputs['Roughness'].default_value=.46;p.inputs['Subsurface Weight'].default_value=.35;p.inputs['Subsurface Radius'].default_value=(1,.35,.18);p.inputs['Subsurface Scale'].default_value=.004;p.inputs['Specular IOR Level'].default_value=.42
v2=N.new('ShaderNodeTexVoronoi');v2.inputs['Scale'].default_value=950;lk(tc.outputs['Object'],v2.inputs['Vector']);bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.28;bu.inputs['Distance'].default_value=.0002;lk(v2.outputs['Distance'],bu.inputs['Height']);lk(bu.outputs[0],p.inputs['Normal']);me.materials.append(M)
bpy.ops.import_scene.gltf(filepath='../../corpo-dos-dois/ela_corpo.glb')
for o in list(bpy.data.objects):
    if 'Ico' in o.name: bpy.data.objects.remove(o)
    elif o.name=='ela_corpo':
        import bmesh;b=bmesh.new();b.from_mesh(o.data);mw=o.matrix_world;bmesh.ops.delete(b,geom=[v for v in b.verts if abs((mw@v.co).x)<.20 or (mw@v.co).z>-.25],context='VERTS');b.to_mesh(o.data);o.data.materials.clear();o.data.materials.append(M)
f=np.load(fios);HB={}
for g in ('massa','penugem','solto'):
    P=f[g+'_P'];n,k,_=P.shape;cu=bpy.data.hair_curves.new(g);cu.add_curves([k]*n);cu.points.foreach_set('position',P.ravel());tt=np.linspace(0,1,k)[None]
    r=f[g+'_r'][:,None]*(.88+.12*np.minimum(1,tt*8))*(1-.62*np.clip((tt-.35)/.65,0,1)**1.4);'radius' in cu.attributes or cu.attributes.new('radius','FLOAT','POINT');cu.attributes['radius'].data.foreach_set('value',r.astype('f4').ravel())
    ponta=f[g+'_t'][:,None]+(.13 if g!='penugem' else .05)*tt**2.2;a=cu.attributes.new('claro','FLOAT','POINT');a.data.foreach_set('value',np.broadcast_to(ponta,(n,k)).astype('f4').ravel())
    M=novo('fio_'+g);t=M.node_tree;hb=t.nodes.new('ShaderNodeBsdfHairPrincipled');hb.model='CHIANG';hb.parametrization='MELANIN';e=t.nodes.new('ShaderNodeAttribute');e.attribute_name='claro';m=t.nodes.new('ShaderNodeMath');m.operation='SUBTRACT';m.use_clamp=True;m.inputs[0].default_value=.885;t.links.new(e.outputs['Fac'],m.inputs[1]);t.links.new(m.outputs[0],hb.inputs['Melanin']);hb.inputs['Melanin Redness'].default_value=.42;hb.inputs['Roughness'].default_value=.30;hb.inputs['Radial Roughness'].default_value=.42;hb.inputs['Random Roughness'].default_value=.35;hb.inputs['Coat'].default_value=0;hb.inputs['IOR'].default_value=1.55;hb.inputs['Offset'].default_value=math.radians(2.5)
    t.links.new(hb.outputs[0],t.nodes['Material Output'].inputs[0]);cu.materials.append(M);S.collection.objects.link(bpy.data.objects.new(g,cu))
fu=bpy.data.meshes.new('f');fu.from_pydata([(-6,0,-4),(6,0,-4),(6,0,5),(-6,0,5)],[],[(0,1,2,3)]);fo=bpy.data.objects.new('f',fu);S.collection.objects.link(fo);M=novo('fundo');t,p=no(M);p.inputs['Base Color'].default_value=(.23,.215,.20,1);p.inputs['Roughness'].default_value=1;fu.materials.append(M)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
def luz(p,al,en,t,cor=(1,1,1),t2=None):
    l=bpy.data.lights.new('l','AREA');l.energy=en;l.shape='RECTANGLE';l.size=t;l.size_y=t2 or t;l.color=cor;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
# CAMERAS FIXAS: nao mexer entre as voltas. (onde, alvo, lente, luz)
VS=dict(frente=((-.12,-1.62,.0),(0,.05,-.065),85,'janela'),lado=((1.55,-.42,.02),(0,.06,-.065),85,'janela'),costas=((-.45,1.68,.04),(0,.08,-.075),85,'costas'),testa=((.045,-.235,.150),(.018,.006,.0705),50,'rasante'),
 perto=((-.46,-.30,.05),(-.035,.06,-.045),50,'janela'),contra=((-1.05,-1.25,.02),(0,.06,-.07),85,'contra'))
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.sensor_width=24;c.sensor_fit='HORIZONTAL';c.clip_start=.01
r=S.render;r.engine='CYCLES';C=S.cycles;C.samples=AM;C.use_denoising=False;C.use_adaptive_sampling=True;C.adaptive_threshold=.02;C.max_bounces=14;C.transmission_bounces=12;C.glossy_bounces=8;C.sample_clamp_indirect=6;C.pixel_filter_type='BLACKMAN_HARRIS';C.filter_width=1.5;S.cycles_curves.shape='RIBBONS';S.cycles_curves.subdivisions=2
r.resolution_x=W;r.resolution_y=int(W*1.2);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast' if 'AgX - Medium High Contrast' in [i.name for i in type(S.view_settings).bl_rna.properties['look'].enum_items] or True else 'None';r.image_settings.file_format='PNG';r.film_transparent=False;L=[]
for v in vistas.split(','):
    p,al,mm,lz=VS[v];co.location=p;co.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=mm
    dd=(Vector(al)-Vector(p));dd.z=0;dd.normalize();fo.location=Vector(al)+dd*2.6;fo.rotation_euler=(0,0,math.atan2(-dd.x,dd.y))
    for o in L: bpy.data.objects.remove(o)
    bg.inputs[0].default_value=(.75,.85,1,1);q=Vector((dd.y,-dd.x,0));A=Vector((0,.07,-.03))
    if lz in('janela','costas'): bg.inputs[1].default_value=.38;L=[luz(A-dd*1.15+q*.95+Vector((0,0,1.0)),A,62,.55,(1,.95,.88),.9),luz(A+dd*1.1-q*.9+Vector((0,0,.8)),A,13,.35,(.9,.95,1),.9),luz(A+dd*1.5+q*1.2+Vector((0,0,.3)),A+dd*2.4,18,1.2,(1,.86,.7))]
    elif lz=='rasante': bg.inputs[1].default_value=.25;L=[luz(A+Vector((-1.1,-.35,.30)),A+Vector((0,-.05,.08)),13,.30,(1,.94,.86)),luz(A+Vector((.6,-1.2,.9)),A,9,1.0,(.9,.95,1))]
    else: bg.inputs[1].default_value=.13;L=[luz(A+dd*1.5+q*.5+Vector((0,0,.75)),A,75,.45,(1,.90,.76)),luz(A+dd*1.2-q*1.1+Vector((0,0,.2)),A,16,.4,(1,.92,.8)),luz(A-dd*1.4-q*.9+Vector((0,0,.4)),A,7,1.2,(.8,.9,1))]
    t0=time.time();r.filepath=f'{pasta}/{v}.png';bpy.ops.render.render(write_still=True);print('FOTO',v,round(time.time()-t0),'s',flush=True)
