# letreiro da Farmácia Anchieta: chapa, letra-caixa e selo. Origem no meio da chapa, costas em z=0, frente +Z
import bpy,math,sys
from mathutils import Vector
L='/home/claude/repo/campo/marca/letras/';D='/home/claude/repo/campo/marca/enxoval/farmacia/'
bpy.ops.wm.read_factory_settings(use_empty=True);C=bpy.context.scene.collection
def lin(h): return [((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(1,3,5)]
def mat(n,h,r=.4,m=0,e=0):
    q=bpy.data.materials.new('M_fa_'+n);q.use_nodes=True;b=q.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(h),1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if e: b.inputs['Emission Color'].default_value=(*lin(h),1);b.inputs['Emission Strength'].default_value=e
    return q
PE=mat('letreiro_chapa','#0B4F6C',.38);CO=mat('letreiro_coral','#F0694B',.35,0,.9);BR=mat('letreiro_acrilico','#F4FBFA',.3,0,2.2);AG=mat('letreiro_agua','#A9D6DB',.35,0,.8);AL=mat('letreiro_lateral','#D5D9DA',.35,1)
# no Blender: frente -Y
def caixa(n,x,y,z,w,p,h,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.name=n;o.scale=(w,p,h);bpy.ops.object.transform_apply(scale=True);b=o.modifiers.new('b','BEVEL');b.width=.004;b.segments=2;o.data.materials.append(m);return o
def letra(n,t,f,alt,x,z,y,fundo,m,al='LEFT'):
    c=bpy.data.curves.new(n,'FONT');c.body=t;c.font=bpy.data.fonts.load(L+f+'.ttf',check_existing=True);c.size=1;c.align_x=al;c.resolution_u=5;o=bpy.data.objects.new(n,c);C.objects.link(o);bpy.context.view_layer.update();k=alt/o.dimensions.y;c.size=k;c.extrude=fundo/2;c.bevel_depth=.0022;c.bevel_resolution=1;o.rotation_euler=(math.pi/2,0,0);o.location=(x,y-fundo/2,z);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));q=bpy.data.objects.new(n,me);q.matrix_world=o.matrix_world;C.objects.link(q);bpy.data.objects.remove(o);me.materials.clear();me.materials.append(m);me.materials.append(AL)
    for p in me.polygons: p.material_index=0 if p.normal.z>.9 else 1
    return q
def prisma(n,P,z0,z1,m,lat=None):
    v=[(x,-z0,y) for x,y in P]+[(x,-z1,y) for x,y in P];k=len(P);me=bpy.data.meshes.new(n);me.from_pydata(v,[],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]);me.update();me.materials.append(m);me.materials.append(lat or m)
    for p in me.polygons: p.material_index=0 if p.index<2 else 1
    o=bpy.data.objects.new(n,me);C.objects.link(o);bpy.context.view_layer.objects.active=o;return o
def selo(n,cx,cz,r,z):
    circ=lambda R:[(cx+R*math.cos(a),cz+R*math.sin(a)) for a in [i*2*math.pi/72 for i in range(72)]];s=r/40
    prisma(n+'_disco',circ(r),z,z+.06,CO,AL);A=[(-26.5,-24),(0,38),(26.5,-24),(13.5,-24),(0,11),(-13.5,-24)];prisma(n+'_a',[(cx+x*s*.93,cz+y*s*.93-1.5*s) for x,y in A],z+.06,z+.075,BR)
    g=math.radians(14);w,h=52*s,13*s;P=[(sx*(w/2-h/2)+h/2*math.cos(q),h/2*math.sin(q)) for sx,qs in((1,range(-9,10)),(-1,range(9,28))) for q in [k*math.pi/18 for k in qs]];prisma(n+'_curativo',[(cx+x*math.cos(g)-y*math.sin(g),cz-8.5*s+x*math.sin(g)+y*math.cos(g)) for x,y in P],z+.075,z+.092,AG)
caixa('letreiro_chapa',0,-.03,0,3.6,.06,.62,PE);caixa('letreiro_friso',0,-.063,-.285,3.6,.012,.05,CO)
selo('letreiro_selo',-1.47,.025,.235,.06);letra('letreiro_farmacia','Farmácia','barlow-condensed-700-normal',.155,-1.17,.145,-.06,.03,AG);letra('letreiro_anchieta','Anchieta','archivo-black-400-normal',.235,-1.18,-.155,-.06,.055,BR);letra('letreiro_doi_onde','Dói onde?','caveat-brush-400-normal',.215,1.68,-.05,-.06,.022,CO,'RIGHT')
# bandeira: placa de lado, vista por quem anda na calçada. pivô na parede
n0=set(bpy.data.objects);selo('bandeira',0,0,.30,.045)
for o in set(bpy.data.objects)-n0:
    k=o.copy();k.data=o.data.copy();C.objects.link(k);k.rotation_euler[2]=math.pi;k.name=o.name+'_costas';bpy.context.view_layer.update()
    for q in(o,k): q.matrix_world=__import__('mathutils').Matrix.Translation((2.6,-.42,0))@__import__('mathutils').Matrix.Rotation(math.pi/2,4,'Z')@q.matrix_world
caixa('bandeira_corpo',2.6,-.42,0,.09,.62,.62,PE).modifiers['b'].width=.05;caixa('bandeira_braco',2.6,-.055,0,.03,.12,.03,AL)
bpy.context.view_layer.update();print(sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'))
bpy.ops.export_scene.gltf(filepath=D+'letreiro_farmacia.gltf',export_format='GLTF_SEPARATE',export_apply=True,export_yup=True,use_selection=False)
S=bpy.context.scene;caixa('parede',0,.05,0,9,.1,5,mat('p','#8f8a80',.8))
def luz(l,a,e,s,c): q=bpy.data.lights.new('l','AREA');q.energy=e;q.size=s;q.color=c;o=bpy.data.objects.new('l',q);o.location=l;o.rotation_euler=(Vector(a)-Vector(l)).to_track_quat('-Z','Y').to_euler();C.objects.link(o)
luz((-3,-4,3),(0,0,0),190,2,(.75,.85,1));luz((3,-3,-2),(0,0,0),60,1.5,(1,.75,.5));w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=.15
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);C.objects.link(o);S.camera=o;o.location=(-2.2,-5.4,-1.1);o.rotation_euler=(Vector((.55,0,0))-o.location).to_track_quat('-Z','Y').to_euler();c.lens=38;S.render.engine='CYCLES';S.cycles.samples=24;S.cycles.use_denoising=True;S.render.resolution_x=1300;S.render.resolution_y=560;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.filepath='/tmp/x/letreiro.png';bpy.ops.render.render(write_still=True)
