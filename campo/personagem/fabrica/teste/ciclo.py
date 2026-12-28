"""A mesma pessoa, na mesma pose e câmera do jogo, no Cycles: python3 ciclo.py marina rosto|meio|corpo dia saida.png
Lê o que junto.js despeja (prova.despeja) em /home/claude/tmp/par/<nome>-<corte>.json"""
import bpy,json,sys,os,math
from mathutils import Matrix,Vector
nome,corte,luz,saida=sys.argv[-4:];A=os.path.dirname(os.path.abspath(__file__));pasta=os.path.join(A,'../../pessoas',nome)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;d=json.load(open(f'/home/claude/tmp/par/{nome}-{corte}.json'))
Z=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
def img(n,cor):
    im=bpy.data.images.load(os.path.abspath(f'{pasta}/{nome}_{n}.webp'));im.colorspace_settings.name='sRGB' if cor else 'Non-Color';return im
def mat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=next(x for x in N if x.type=='BSDF_PRINCIPLED');uv=N.new('ShaderNodeUVMap')
    c=N.new('ShaderNodeTexImage');c.image=img(n+'_cor',1);t=N.new('ShaderNodeTexImage');t.image=img(n+'_det',0);L.new(uv.outputs[0],c.inputs[0]);L.new(uv.outputs[0],t.inputs[0]);sp=N.new('ShaderNodeSeparateColor');L.new(t.outputs[0],sp.inputs[0])
    if n!='cabelo':
        L.new(c.outputs[0],b.inputs['Base Color']);L.new(sp.outputs[2],b.inputs['Roughness'])
        nm=N.new('ShaderNodeNormalMap');inv=[]
        # relevo x,y -> normal de tangente
        co=N.new('ShaderNodeCombineColor');
        for k in(0,1):
            q=N.new('ShaderNodeMath');q.operation='SUBTRACT';q.inputs[0].default_value=1.;L.new(sp.outputs[k],q.inputs[1]);L.new((q if k==0 else q).outputs[0],co.inputs[k])
        co.inputs[2].default_value=1.;L.new(co.outputs[0],nm.inputs['Color']);nm.inputs['Strength'].default_value=1.;L.new(nm.outputs[0],b.inputs['Normal'])
    if n in('cabeca','corpo'):
        b.inputs['Subsurface Weight'].default_value=1.;b.inputs['Subsurface Radius'].default_value=(1.,.32,.16);b.inputs['Subsurface Scale'].default_value=.006;b.inputs['Coat Weight'].default_value=.12;b.inputs['Coat Roughness'].default_value=.28
    if n=='roupa': b.inputs['Sheen Weight'].default_value=.25;b.inputs['Specular IOR Level'].default_value=.25
    if n=='cabelo':
        h=N.new('ShaderNodeBsdfHairPrincipled') if False else None
        an=b;L.new(c.outputs[0],an.inputs['Base Color']);an.inputs['Roughness'].default_value=.42;an.inputs['Specular IOR Level'].default_value=.4;an.inputs['Anisotropic'].default_value=.8;L.new(c.outputs[1],an.inputs['Alpha'])
    return m
for o in d['o']:
    n=o['nome'];p=o['p'];v=[(p[i],-p[i+2],p[i+1]) for i in range(0,len(p),3)];f=[tuple(o['i'][i:i+3]) for i in range(0,len(o['i']),3)];me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);u=me.uv_layers.new(name='UVMap');uv=o['uv']
    for l in me.loops:u.data[l.index].uv=(uv[l.vertex_index*2],1-uv[l.vertex_index*2+1])
    me.shade_smooth();ob=bpy.data.objects.new(n,me);me.materials.append(mat(n));S.collection.objects.link(ob)
bpy.ops.mesh.primitive_plane_add(size=60);pl=bpy.context.object;m=bpy.data.materials.new('chao');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.26,.245,.22,1);pl.data.materials.append(m)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;M=d['cam'];co.matrix_world=Z@Matrix([[M[r+4*k] for k in range(4)] for r in range(4)]);c.sensor_fit='VERTICAL';c.angle=math.radians(d['fov']);c.clip_start=.02
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(.42,.52,.63,1);bg.inputs[1].default_value=1.05
def sol(p,cor,f,ang=1.5):
    l=bpy.data.lights.new('s','SUN');l.energy=f;l.color=cor;l.angle=math.radians(ang);o=bpy.data.objects.new('s',l);S.collection.objects.link(o);o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((p[0],-p[2],p[1])).to_track_quat('Z','Y')
sol((1.4,2.2,1.5),(1,.87,.70),4.2)
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=int(os.environ.get('AM','96'));S.cycles.use_denoising=True;S.cycles.transparent_max_bounces=24;S.render.resolution_x=S.render.resolution_y=int(os.environ.get('LADO','700'));S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.25;S.render.filepath=saida;bpy.ops.render.render(write_still=True)
