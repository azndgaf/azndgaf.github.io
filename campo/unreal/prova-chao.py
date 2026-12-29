import bpy,math,sys
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; modo=A[0]; out=A[1]; spp=int(A[2]); EXP=float(A[3])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R='/home/claude/campo-repo/campo/unreal/exporta/materiais/'
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def plano(n,x0,x1,y0,y1,z,m):
    me=bpy.data.meshes.new(n); me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m); return o
def parede(n,x,y0,y1,z0,z1,m):
    me=bpy.data.meshes.new(n); me.from_pydata([(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)],[],[(0,1,2,3)]); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m); return o
def emi(n,c,f):
    m,nt,b=mat(n); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=f; return m
def chao(tex,esc,cx,rx,nf,poca):
    m,nt,b=mat(tex); N=nt.nodes.new; L=nt.links.new
    g=N('ShaderNodeNewGeometry'); 
    def t(f,e,cs='Non-Color',rot=0):
        mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/e,)*3; mp.inputs['Rotation'].default_value=(0,0,rot); L(g.outputs['Position'],mp.inputs[0]); i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(R+f,check_existing=True); i.image.colorspace_settings.name=cs; L(mp.outputs[0],i.inputs[0]); return i.outputs[0]
    def mm(op,a,c,d=None):
        n=N('ShaderNodeMath'); n.operation=op
        for k,v in enumerate((a,c)+((d,) if d is not None else ())):
            if isinstance(v,(int,float)): n.inputs[k].default_value=v
            else: L(v,n.inputs[k])
        return n.outputs[0]
    def mr(v,a,c,d=0,e=1):
        n=N('ShaderNodeMapRange'); n.interpolation_type='SMOOTHSTEP'; L(v,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=c; n.inputs[3].default_value=d; n.inputs[4].default_value=e; return n.outputs[0]
    cor=t(f'T_{tex}_cor.jpg',esc,'sRGB'); orm=N('ShaderNodeSeparateColor'); L(t(f'T_{tex}_orm.jpg',esc),orm.inputs[0]); h=t(f'T_{tex}_altura.jpg',esc)
    p=mm('ADD',mm('MULTIPLY',mm('ADD',t('M_poca.jpg',12),mm('SUBTRACT',t('M_poca.jpg',17.3,rot=.65),1)),.72),.5); fundo=mm('ADD',p,mm('MULTIPLY',mm('SUBTRACT',.5,h),.12)); a=mr(fundo,1-poca-(.10 if modo.startswith('grao') else 0),1-poca+(.22 if modo.startswith('grao') else .07)) if poca>0 else None
    v=N('ShaderNodeVectorMath'); v.operation='SCALE'; L(cor,v.inputs[0]); v.inputs[3].default_value=cx
    L(v.outputs[0],b.inputs['Base Color']); r=mm('MULTIPLY',orm.outputs[1],rx)
    n=N('ShaderNodeNormalMap'); n.inputs[0].default_value=nf; L(t(f'T_{tex}_normal.jpg',esc),n.inputs[1])
    if tex=='asfalto_velho':
        n2=N('ShaderNodeNormalMap'); n2.inputs[0].default_value=nf; L(t('T_brita_detalhe_normal.jpg',.6),n2.inputs[1]); ad=N('ShaderNodeVectorMath'); ad.operation='ADD'; L(n.outputs[0],ad.inputs[0]); L(n2.outputs[0],ad.inputs[1]); no=N('ShaderNodeVectorMath'); no.operation='NORMALIZE'; L(ad.outputs[0],no.inputs[0]); nn=no.outputs[0]
    else: nn=n.outputs[0]
    if a is not None:
        x=N('ShaderNodeMix'); L(a,x.inputs[0]); L(r,x.inputs[2]); x.inputs[3].default_value=.04; r=x.outputs[0]
        y=N('ShaderNodeMix'); y.data_type='VECTOR'; L(mm('MULTIPLY',a,.96),y.inputs[0]); L(nn,y.inputs[4]); 
        if modo.startswith('grao'):
            vo=N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=9; L(g.outputs['Position'],vo.inputs['Vector']); w=mm('SINE',mm('MULTIPLY',vo.outputs['Distance'],150),0); at=mr(vo.outputs['Distance'],.0,.055,1,0); bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.5; bu.inputs['Distance'].default_value=.0016; L(mm('MULTIPLY',w,at),bu.inputs['Height']); L(bu.outputs[0],y.inputs[5])
        else: L(g.outputs['Normal'],y.inputs[5]); nn=y.outputs[1]
    L(r,b.inputs['Roughness']); L(nn,b.inputs['Normal']); return m
P={'grao':(.5,.15,2.6,.12),'grao2':(.45,.12,4.0,.12),'seco':(1,1,1,0),'hoje':(.55,.95,.5,.30),'receita':(.55,.34,1,.30),'forte':(.5,.40,1.6,.34)}[modo]
plano('rua',-4.5,4.5,-6,140,0,chao('asfalto_velho',3,*P)); 
for s in (-1,1): plano('calc',s*4.5,s*8,-6,140,.15,chao('cimento_gasto',3,P[0],P[1]*1.15,P[2],P[3]*.6))
pm,_,pb=mat('par'); pb.inputs['Base Color'].default_value=(.10,.085,.075,1); pb.inputs['Roughness'].default_value=.7
for s in (-1,1): parede('p',s*8,-6,140,0,16,pm)
fx,_,fb=mat('fx'); fb.inputs['Base Color'].default_value=(.55,.54,.5,1); fb.inputs['Roughness'].default_value=.45
for k in range(12): plano('f',-.06,.06,2+k*8,6+k*8,.004,fx)
def K(t): 
    return {4000:(1,.80,.61),2700:(1,.62,.32),6500:(1,.98,1),}[t]
def spot(p,alvo,e,c,ang,r,bl=.6):
    l=bpy.data.lights.new('s','SPOT'); l.energy=e; l.color=c; l.spot_size=math.radians(ang); l.spot_blend=bl; l.shadow_soft_size=r; o=bpy.data.objects.new('s',l); o.location=p; o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
def rect(p,alvo,w,h,e,c):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=e; l.color=c; o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
for k in range(5):
    s=1 if k%2 else -1; y=10+k*25; spot((s*4.2,y,8.5),(s*2.0,y,0),1500,K(4000) if k!=2 else K(2700),150,.12)
for (s,y,w,h,z,c,e) in [(-1,9,4,2.4,1.5,(1,.82,.6),230),(-1,24,5,2.6,1.6,(.8,.92,1),330),(1,17,3,.8,3.4,(1,.08,.06),120),(1,33,4,2.4,1.5,(1,.7,.42),260),(-1,40,3,1,3.6,(.2,.4,1),150),(1,52,5,2.5,1.6,(.9,.95,1),320)]:
    rect((s*7.95,y,z),(0,y,z-.2),w,h,e,c)
spot((3.9,30,3.2),(1,8,0),160,(.05,1,.45),120,.1); spot((-2.6,46,.68),(-2.3,20,0),900,K(6500),38,.05); spot((-1.4,46,.68),(-1.6,20,0),900,K(6500),38,.05)
for x in (1.5,2.7): 
    l=bpy.data.lights.new('r','POINT'); l.energy=14; l.color=(1,.03,.02); l.shadow_soft_size=.08; o=bpy.data.objects.new('r',l); o.location=(x,20,.8); sc.collection.objects.link(o)
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.030,.030,.029,1); W.node_tree.nodes['Background'].inputs[1].default_value=1
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; o.location=(.9,-4,1.65); o.rotation_euler=(math.radians(84),0,math.radians(3)); c.lens=24
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=False; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; sc.cycles.max_bounces=4; sc.cycles.sample_clamp_indirect=6; sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=EXP; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
from PIL import Image; import numpy as np
a=np.asarray(Image.open(out).convert('RGB')).astype(float); h=a.shape[0]
for n,x in (('ceu',a[:h//4]),('chao',a[int(h*.6):])): L=x@[.21,.72,.07]; print('MED',modo,n,'RB %.2f'%(x[...,0].mean()/x[...,2].mean()),[int(q) for q in np.percentile(L,[10,50,90,99])],flush=True)
