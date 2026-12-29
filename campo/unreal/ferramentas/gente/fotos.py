"""Fotos do .gltf exportado, luz neutra: python3 fotos.py ela|ele cor|cinza saida lado amostras"""
import bpy,sys,os,math
from mathutils import Vector
n,modo,sai,W,AM=sys.argv[1:4]+[int(x) for x in sys.argv[4:6]];A=os.path.dirname(os.path.abspath(__file__))+'/../../exporta/gente/';bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=A+n+'_cabeca.gltf');S=bpy.context.scene
for m in bpy.data.materials:
    b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if modo=='cinza':
        for s in('Base Color','Roughness','Metallic'):
            for l in list(b.inputs[s].links): m.node_tree.links.remove(l)
        b.inputs['Base Color'].default_value=(.36,.36,.36,1);b.inputs['Roughness'].default_value=.55;b.inputs['Metallic'].default_value=0
    elif 'pele' in m.name: b.inputs['Subsurface Weight'].default_value=.22;b.inputs['Subsurface Radius'].default_value=(1,.4,.25);b.inputs['Subsurface Scale'].default_value=.004
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.42,.42,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
def luz(p,e,t):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=t;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector((0,.03,-.03))-Vector(p)).to_track_quat('-Z','Y').to_euler()
luz((-.7,-1.0,.65),13,.45);luz((.9,-.8,.1),4.5,.7);luz((.5,.9,.6),6,.4)
S.render.engine='CYCLES';S.cycles.samples=AM;S.cycles.use_denoising=True;S.view_settings.view_transform='Standard';S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=92;S.render.use_persistent_data=True
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.sensor_fit='VERTICAL';c.angle=math.radians(15.5);S.render.resolution_x=W;S.render.resolution_y=int(W*1.25)
for v,p in dict(frente=(0,-1.25,-.03),tres_quartos=(-.86,-.90,-.02),perfil=(-1.25,.06,-.03)).items():
    a=Vector((0,.045 if v!='perfil' else .06,-.035));co.location=p;co.rotation_euler=(a-Vector(p)).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'{sai}/{n}_{v}{"_cinza" if modo=="cinza" else ""}.jpg';bpy.ops.render.render(write_still=True)
