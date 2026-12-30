import sys,os,importlib.util,math; R=os.path.abspath(os.path.dirname(__file__)+'/..'); sys.path[:0]=[R+'/barros',R+'/gecko-g9/fonte']
from cena import *; import numpy as np
from mathutils import Vector
mod,vistas,W,N=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),int(sys.argv[4]); esc=float(sys.argv[5]) if len(sys.argv)>5 else 1.4
sp=importlib.util.spec_from_file_location('f',mod); f=importlib.util.module_from_spec(sp); sp.loader.exec_module(f)
bpy.ops.wm.read_factory_settings(use_empty=True)
def base(nome): M=bpy.data.materials.new(nome); nt=M.node_tree; return M,nt,nt.nodes['Principled BSDF'],nt.nodes.new('ShaderNodeTexCoord')
def ruido(nt,tc,e,d,sx=(1,1,1)):
    m=nt.nodes.new('ShaderNodeMapping'); m.inputs['Scale'].default_value=sx; nt.links.new(tc.outputs['Object'],m.inputs[0]); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=e; n.inputs['Detail'].default_value=d; nt.links.new(m.outputs[0],n.inputs['Vector']); return n
def faixa(nt,s,a,b,c,d): r=nt.nodes.new('ShaderNodeMapRange'); [setattr(r.inputs[i+1],'default_value',v) for i,v in enumerate((a,b,c,d))]; nt.links.new(s,r.inputs[0]); return r.outputs[0]
def quina(nt,forca): # desgaste claro só onde a quina é viva, comido por ruído
    g=nt.nodes.new('ShaderNodeNewGeometry'); return faixa(nt,g.outputs['Pointiness'],.53,.60,0,forca)
def metal(c,r,m,gasto=.35):
    M,nt,b,tc=base('metal'); n=ruido(nt,tc,45,6); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*c,1); mx.inputs[7].default_value=(.26,.255,.25,1)
    q=nt.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; nt.links.new(quina(nt,gasto),q.inputs[0]); nt.links.new(faixa(nt,n.outputs[0],.42,.62,0,1),q.inputs[1]); nt.links.new(q.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color']); b.inputs['Metallic'].default_value=m
    nt.links.new(faixa(nt,n.outputs[0],.3,.7,r-.07,r+.10),b.inputs['Roughness']); g=ruido(nt,tc,1500,2); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs[0].default_value=.12; bu.inputs['Distance'].default_value=.00015; nt.links.new(g.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal']); return M
def madeira(ca,cb,r,ve=0):
    M,nt,b,tc=base('madeira'); v=ruido(nt,tc,11,9,(16,16,2.2) if ve else (1,16,16)); p=ruido(nt,tc,420,3,(1,1,.03) if ve else (.03,1,1)); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.34; cr.color_ramp.elements[1].position=.66; cr.color_ramp.elements[0].color=(*ca,1); cr.color_ramp.elements[1].color=(*cb,1); nt.links.new(v.outputs[0],cr.inputs[0])
    mu=nt.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=.3; nt.links.new(cr.outputs[0],mu.inputs[6]); g=nt.nodes.new('ShaderNodeCombineColor'); o=faixa(nt,p.outputs[0],.36,.6,.35,1); [nt.links.new(o,g.inputs[i]) for i in range(3)]; nt.links.new(g.outputs[0],mu.inputs[7]); nt.links.new(mu.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=r; b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.22; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs[0].default_value=.25; bu.inputs['Distance'].default_value=.0002; nt.links.new(p.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal']); return M
MT={'aco':metal((.030,.031,.034),.40,.9),'claro':metal((.16,.16,.165),.30,1,.2),'mad':madeira((.075,.014,.004),(.185,.040,.009),.36),'cinza':metal((.060,.066,.072),.42,.85,.25),'bak':metal((.020,.020,.021),.50,0,0),'bake':metal((.125,.026,.008),.30,0,0),'cromo':metal((.52,.52,.53),.16,1,0),'latao':metal((.62,.40,.13),.24,1,0),'nog':madeira((.034,.010,.004),(.120,.038,.013),.46),'nogv':madeira((.030,.009,.004),(.115,.036,.013),.50,1),'verm':metal((.42,.012,.010),.34,0,0),'borr':metal((.022,.012,.010),.75,0,0)}
MAPA=getattr(f,'MAT',{}); V=[]
for n in f.S:
    v,t=f.malha(n,True); v=v*.001; V.append(v); m=bpy.data.meshes.new(n); m.vertices.add(len(v)); m.vertices.foreach_set('co',v.ravel()); m.loops.add(t.size); m.loops.foreach_set('vertex_index',t.ravel()); m.polygons.add(len(t)); m.polygons.foreach_set('loop_start',np.arange(0,t.size,3)); m.polygons.foreach_set('loop_total',np.full(len(t),3)); m.update(); m.shade_smooth()
    o=bpy.data.objects.new(n,m); bpy.context.collection.objects.link(o); m.materials.append(MT[MAPA.get(n,'aco')])
V=np.concatenate(V); lo,hi=V.min(0),V.max(0); C=Vector([float(x) for x in (lo+hi)/2]); L=float(hi[0]-lo[0]); H=float(hi[2]-lo[2]); K=L/.2; print('mm',(hi-lo)*1000)
mundo(.35,(.9,.95,1)); nt=bpy.context.scene.world.node_tree; lp=nt.nodes.new('ShaderNodeLightPath'); mx=nt.nodes.new('ShaderNodeMixShader'); b2=nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(.42,.43,.44,1); nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(nt.nodes['Background'].outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
D={'esq':(0,1,0),'dir':(0,-1,0),'tqd':(.55,-.78,.30),'tqe':(.55,.78,.30)}; bpy.context.scene.cycles.device='CPU'
for k in vistas:
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    d=Vector(D[k]).normalized(); s=d.cross(Vector((0,0,1))).normalized(); u=s.cross(d); q=.6*K**.8; e=K**1.6
    area(C+q*(d*.45+u*1.0-s*.25),C,15*e,.9*K*.6,.18*K*.7); area(C+q*(d*.95+s*.9+u*.1),C,5*e,.35*K,.4*K); area(C+q*(-d*.6-s*.8+u*.6),C,11*e,.15*K,.5*K); area(C+q*(d*.8-s*.6-u*.5),C,2*e,.5*K,.4*K)
    A=int(W*max(H/L*1.22,.3)) if k in('esq','dir') else int(W*max(.52,H/L*1.12)); vis=L*1.06 if k in('esq','dir') else L*1.0; dist=L*2.6+.3; o=camera(C+d*dist,C,50,64); o.data.sensor_fit='HORIZONTAL'; o.data.lens=36*dist/vis; o.data.dof.use_dof=False; render(f'/tmp/g/a_{k}.png',W,A,N)
