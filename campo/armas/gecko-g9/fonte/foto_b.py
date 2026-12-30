import sys,os; R=os.path.abspath(os.path.dirname(__file__)+'/../..'); sys.path[:0]=[R+'/gecko-g9/fonte',R+'/barros']
from cena import *; import numpy as np, g9b as f, math
from mathutils import Vector
LETRA=os.environ.get('LETRA','')
vistas=sys.argv[1].split(','); W=int(sys.argv[2]); N=int(sys.argv[3]); H=float(sys.argv[4]) if len(sys.argv)>4 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(c,r,m,gr,esc):
    M=bpy.data.materials.new('m'); nt=M.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=m
    tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=3; nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=gr; bu.inputs['Distance'].default_value=.00012; nt.links.new(n.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal'])
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=38; n2.inputs['Detail'].default_value=6; nt.links.new(tc.outputs['Object'],n2.inputs['Vector']); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=r-.06; mr.inputs[4].default_value=r+.08; nt.links.new(n2.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness']); return M
aco=mat((.052,.053,.057),.40,.9,.14,2600); pol=mat((.017,.017,.018),.55,0,.75,1300); cano=mat((.09,.09,.095),.28,1,.05,2600); pt=mat((.022,.022,.024),.42,.6,.1,2600)
MM={'ferrolho':aco,'corpo':pol,'carregador':pol,'gatilho':pol,'cano':cano,'haste':cano}
for n in f.S:
    v,t=f.malha(n,True,H); v=v*.001; m=bpy.data.meshes.new(n); m.vertices.add(len(v)); m.vertices.foreach_set('co',v.ravel()); m.loops.add(t.size); m.loops.foreach_set('vertex_index',t.ravel()); m.polygons.add(len(t)); m.polygons.foreach_set('loop_start',np.arange(0,t.size,3)); m.polygons.foreach_set('loop_total',np.full(len(t),3)); m.update(); m.shade_smooth()
    o=bpy.data.objects.new(n,m); bpy.context.collection.objects.link(o); m.materials.append(MM.get(n,pt))

def grava(t,x,z,h,lado,esp=1.12):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=h; c.space_character=esp; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load(FT); o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o)
    o.rotation_euler=(math.pi/2,0,math.pi if lado>0 else 0); o.location=(x,lado*.012775,z); c.materials.append(lz)
FT=R+'/../marca/letras/'+LETRA
lz=mat((.17,.17,.175),.6,.6,.1,2600)
if LETRA: grava('GATTOLOCCO',.066,.0046,.0058,1); grava('V9',.040,.0046,.0058,1); grava('9 mm  ·  FEITA PARA CORRER',.056,.0046,.0030,-1)
C=Vector((.006,0,-.044)); mundo(.35,(.9,.95,1)); nt=bpy.context.scene.world.node_tree; lp=nt.nodes.new('ShaderNodeLightPath'); mx=nt.nodes.new('ShaderNodeMixShader'); b2=nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(.42,.43,.44,1); nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(nt.nodes['Background'].outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
D={'esq':(0,1,0),'dir':(0,-1,0),'tq':(.62,.74,.30),'tq2':(-.62,.70,.36),'cima':(-.30,.50,.95)}
bpy.context.scene.cycles.device='CPU'
for k in vistas:
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    d=Vector(D[k]).normalized(); s=d.cross(Vector((0,0,1))).normalized(); u=s.cross(d)
    area(C+.6*(d*.35+u*1.0-s*.25),C,15,.5,.18); area(C+.6*(d*.9+s*1.0+u*.15),C,4.5,.35,.5); area(C+.6*(-d*.6-s*.9+u*.6),C,11,.15,.5); area(C+.7*(d*.8-s*.6-u*.5),C,1.6,.5,.4)
    A=int(W*.70); o=camera(C+d*.75,C,50,64); o.data.sensor_fit='HORIZONTAL'; o.data.lens=36*.75/.215; o.data.dof.use_dof=False; render(f'/tmp/g/{k}.png',W,A,N)
