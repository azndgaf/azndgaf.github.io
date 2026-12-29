"""Reabre a entrega: GLB contra a malha da cabeça publicada, casaco contra camiseta, e o Alembic lido de volta. python3 confere.py pasta gltf_das_cabecas saida.png"""
import bpy,sys,numpy as np,math
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
def topo(o): return topo(o.parent) if o.parent else o
E,G,out=sys.argv[1:4];bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
for j,n in enumerate(('ela','ele')):
    an=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{G}/{n}_cabeca.gltf');bpy.ops.import_scene.gltf(filepath=f'{E}/{n}_roupa.glb')
    for a in(('cabelo','sobrancelha_cilio')+(('barba',) if n=='ele' else ())): bpy.ops.wm.alembic_import(filepath=f'{E}/{n}_{a}.abc',as_background_job=False,scale=.01)
    nv=[o for o in bpy.data.objects if o not in an];bpy.context.view_layer.update();ob={o.name.split('.')[0]:o for o in nv};g=lambda k:ob[f'{n}_{k}']
    def bv(o): m=o.data;return BVHTree.FromPolygons([o.matrix_world@v.co for v in m.vertices],[p.vertices[:] for p in m.polygons])
    for a,c in(('casaco','camiseta'),('casaco','ribana'),('casaco','cabeca'),('camiseta','cabeca'),('ribana','cabeca')):
        t=bv(g(c))
        print(n,a,'x',c,'cruza faces',len(bv(g(a)).overlap(t)))
    # o Alembic está nos eixos da Unreal (x igual, y frente, z alto); aqui volta para os do Blender
    M=Matrix(((1,0,0,0),(0,0,-1,0),(0,-1,0,0),(0,0,0,1)));ab=[o for o in nv if o.type=='CURVES'];tp={topo(o) for o in ab}
    for o in tp: o.matrix_world=M@o.matrix_world
    bpy.context.view_layer.update();print('  controle: casaco x ponto cruza',len(bv(g('casaco')).overlap(bv(g('ponto_casaco')))))
    cu=[o for o in nv if o.type in('CURVES','CURVE')];
    for o in cu:
        q=np.array([o.matrix_world@Vector(c) for c in o.bound_box]);print('  abc',o.name,o.type,'caixa',q.min(0).round(3),q.max(0).round(3))
    for o in [q for q in nv if q.parent is None]: o.location.x+=(-.26 if n=='ela' else .26)
    print('  cabeca',np.array([g('cabeca').matrix_world@Vector(c) for c in g('cabeca').bound_box]).min(0).round(3),np.array([g('cabeca').matrix_world@Vector(c) for c in g('cabeca').bound_box]).max(0).round(3))
for o in bpy.data.objects:
    if o.type=='CURVES':
        m=bpy.data.materials.new('p');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.03,.018,.012,1);b.inputs['Roughness'].default_value=.4;o.data.materials.clear();o.data.materials.append(m)
def luz(p,e,t): l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=t;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector((0,0,-.1))-Vector(p)).to_track_quat('-Z','Y').to_euler()
luz((-1.3,-1.6,.9),38,.6);luz((1.6,-.6,.3),12,.8);luz((.3,1.4,1.),25,.5);w=bpy.data.worlds.new('w');S.world=w;w.color=(.05,.05,.055)
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;c.lens=60;o.location=(0,-1.75,.0);o.rotation_euler=(Vector((0,0,-.12))-o.location).to_track_quat('-Z','Y').to_euler();r=S.render;r.resolution_x=1400;r.resolution_y=1000;r.engine='CYCLES';S.cycles.samples=40;S.cycles.use_denoising=True;S.cycles_curves.shape='RIBBONS';r.filepath=out;r.image_settings.file_format='JPEG' if out.endswith('jpg') else 'PNG';bpy.ops.render.render(write_still=True)
