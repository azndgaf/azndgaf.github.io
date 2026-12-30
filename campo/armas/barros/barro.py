"""seis vistas em barro: barro.py modulo saida.png [largura] — luz lateral, sem cor"""
import sys; from cena import *; import importlib.util, subprocess
mod,saida=sys.argv[1:3]; W=int(sys.argv[3]) if len(sys.argv)>3 else 640; fora=set(sys.argv[4].split(',')) if len(sys.argv)>4 else set()
sp=importlib.util.spec_from_file_location('f',mod); f=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(mod)); sp.loader.exec_module(f)
bpy.ops.wm.read_factory_settings(use_empty=True); allv=[]
def barro(c,r=.5):
    m=bpy.data.materials.new('b'); b=m.node_tree.nodes['Principled BSDF']; b.inputs[0].default_value=(c,c,c*.985,1); b.inputs['Roughness'].default_value=r; return m
TOM=getattr(f,'TOM',{'corpo':.17,'gatilho':.17,'trava_gatilho':.22,'cano':.42,'carregador':.2}); cache={}
for n in f.S:
    if n in fora: continue
    v,t=f.malha(n,True); allv.append(v); m=bpy.data.meshes.new(n); m.vertices.add(len(v)); m.vertices.foreach_set('co',(v*.001).ravel()); m.loops.add(t.size); m.loops.foreach_set('vertex_index',t.ravel()); m.polygons.add(len(t)); m.polygons.foreach_set('loop_start',np.arange(0,t.size,3)); m.polygons.foreach_set('loop_total',np.full(len(t),3)); m.update(); m.shade_smooth()
    o=bpy.data.objects.new(n,m); bpy.context.collection.objects.link(o); c=TOM.get(n,.30); cache.setdefault(c,barro(c)); m.materials.append(cache[c])
V=np.concatenate(allv); lo,hi=V.min(0)*.001,V.max(0)*.001; C=(lo+hi)/2; L=hi[0]-lo[0]; print('mm',(hi-lo)*1000)
mundo(.32,(.92,.95,1)); nt=bpy.context.scene.world.node_tree; lp=nt.nodes.new('ShaderNodeLightPath'); mx=nt.nodes.new('ShaderNodeMixShader'); b2=nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(.052,.055,.060,1); nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(nt.nodes['Background'].outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
L=float(L); K=max(L,.2)/.2; lo=[float(x) for x in lo]; hi=[float(x) for x in hi]; C=[float(x) for x in C]; H=hi[2]-lo[2]; LG=hi[1]-lo[1]
longa=L>.45
def luzes(d,cima):
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    s=d.cross(Vector((0,0,1))) if not cima else Vector((1,0,0)); u=Vector((0,0,1)) if not cima else Vector((0,1,0)); c=Vector(C); r=.55*K
    area(c+r*(d*.45+s*-.55+u*.85),c,6.5*K*K,.25*K,.25*K); area(c+r*(d*.8+s*.9-u*.1),c,1.3*K*K,.6*K,.6*K); area(c+r*(-d*.7+s*.6+u*.7),c,6*K*K,.2*K,.5*K)
def foto(k,d,W,A,folga=1.10):
    if longa and k in('frente','tras'): folga=1.28
    d=Vector(d).normalized(); luzes(d,k=='cima'); cc=Vector(C); f=85; D=1.6*K*.55+.5
    larg={'esq':L,'dir':L,'cima':L,'frente':LG,'tras':LG,'tq':L*.74+LG*.6}[k]; alt={'cima':LG}.get(k,H*(1.0 if k!='tq' else .95)+(.17*L if k=='tq' else 0)); vis=max(larg,alt*W/A)*folga
    o=camera(cc+d*D,cc,50,64); o.data.sensor_fit='HORIZONTAL'; o.data.lens=36*D/vis
    o.data.dof.use_dof=False
    if k=='cima': o.rotation_euler=(0,0,math.pi)
    fs.append(f'/tmp/b_{k}.png'); render(fs[-1],W,A,40)
fs=[]; bpy.context.scene.cycles.device='CPU'
Q=int(W*2); 
if longa:
    foto('esq',(0,1,0),Q,int(Q*max(.30,H/L*1.18))); foto('dir',(0,-1,0),Q,int(Q*max(.30,H/L*1.18))); foto('cima',(0,0,1),Q,int(Q*.13)); foto('tq',(.70,.66,.30),int(Q*.62),int(Q*.40)); foto('frente',(1,0,0),int(Q*.185),int(Q*.40)); foto('tras',(-1,0,0),int(Q*.185),int(Q*.40))
    subprocess.run(['convert',*fs[3:],'+append','-resize',f'{Q}x','/tmp/b_l.png']); subprocess.run(['convert',*fs[:3],'/tmp/b_l.png','-append',saida])
else:
    A=int(W*.72); foto('esq',(0,1,0),W,A); foto('dir',(0,-1,0),W,A); foto('tq',(.72,.62,.33),W,A); foto('cima',(0,0,1),W,int(A*.4)); foto('frente',(1,0,0),W//2,A-int(A*.4)); foto('tras',(-1,0,0),W//2,A-int(A*.4))
    subprocess.run(['convert',fs[0],fs[1],'+append','/tmp/b_1.png']); subprocess.run(['convert',fs[4],fs[5],'+append','/tmp/b_2.png']); subprocess.run(['convert',fs[3],'/tmp/b_2.png','-append','/tmp/b_3.png']); subprocess.run(['convert',fs[2],'/tmp/b_3.png','+append','/tmp/b_4.png']); subprocess.run(['convert','/tmp/b_1.png','/tmp/b_4.png','-append',saida])
