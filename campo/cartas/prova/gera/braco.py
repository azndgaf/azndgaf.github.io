# antebraço com o palhaço: mesmo método de prontos/estilo/prova-braco.py (a tinta só muda a cor de dentro), pele e músculo refeitos
import bpy,math,random,sys
import numpy as np
from mathutils import Vector
OUT,RES,SPP=sys.argv[-3],int(sys.argv[-2]),int(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;CO=sc.collection;D=bpy.data
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(max((x-a)/(b-a),0),1))
def raio(u): return .305+.165*(1-ss(-.55,1.25,u))-.03*ss(-1.0,-1.9,u) # punho em cima, cotovelo embaixo
def forma(u,a):
    """a=0 olha para a câmera; +a vai para a direita"""
    r=raio(u);k=1-ss(-.4,1.2,u);ach=1-.13*ss(.2,1.4,u)*abs(math.cos(a))**2
    r*=1+.055*k*math.exp(-((a-.95)/.42)**2)+.045*k*math.exp(-((a+.75)/.40)**2)-.030*k*math.exp(-((a-.18)/.20)**2)
    r+=.006*ss(.4,1.5,u)*(math.exp(-((a-.12)/.15)**2)+.8*math.exp(-((a+.26)/.14)**2))
    for f0,am,ph,w,al in((.62,.13,.4,.050,.0085),(-.55,.17,2.1,.046,.0075)): r+=al*math.exp(-((a-(f0+am*math.sin(u*2.3+ph)))/w)**2)*(.6+.4*math.sin(u*3+ph))
    return r*1.07,r*ach
def pos(u,a): rx,ry=forma(u,a);return (rx*math.sin(a),-ry*math.cos(a),u)
def pele():
    m=D.materials.new('p');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];L=nt.links.new
    def N(t,**k):
        n=nt.nodes.new('ShaderNode'+t);[setattr(n,a,v) for a,v in k.items()];return n
    co=N('TexCoord').outputs['Object']
    def no(e,det=6,esc=(1,1,1)): mp=N('Mapping');mp.inputs['Scale'].default_value=esc;L(co,mp.inputs[0]);n=N('TexNoise');n.inputs['Scale'].default_value=e;n.inputs['Detail'].default_value=min(det,4);L(mp.outputs[0],n.inputs[0]);return n.outputs[0]
    def mr(v,a,c,x=0,y=1): n=N('MapRange');L(v,n.inputs[0]);[setattr(n.inputs[i+1],'default_value',q) for i,q in enumerate((a,c,x,y))];return n.outputs[0]
    def mx(f,a,c,op='MIX'):
        n=N('Mix',data_type='RGBA',blend_type=op);L(f,n.inputs[0]) if not isinstance(f,float) else setattr(n.inputs[0],'default_value',f)
        for i,v in((6,a),(7,c)): (setattr(n.inputs[i],'default_value',(*v,1)) if isinstance(v,tuple) else L(v,n.inputs[i]))
        return n.outputs[2]
    c=mx(mr(no(2.4,8),.36,.66),(.43,.225,.140),(.56,.325,.220));c=mx(mr(no(11,5),.52,.74,0,.34),c,(.50,.17,.105));c=mx(mr(no(38,3),.55,.75,0,.16),c,(.62,.40,.30));c=mx(mr(no(46,2),.715,.755,0,.62),c,(.19,.080,.045));c=mx(mr(no(90,2),.72,.76,0,.30),c,(.46,.12,.08))
    ve=N('Attribute',attribute_name='veia').outputs['Fac'];q=N('Math',operation='MULTIPLY');L(ve,q.inputs[0]);q.inputs[1].default_value=.20;c=mx(q.outputs[0],c,(.25,.23,.20))
    # poro, malha fina da pele e ondinha
    def vor(e,esc,k):
        v=N('TexVoronoi',feature='DISTANCE_TO_EDGE');mp=N('Mapping');mp.inputs['Scale'].default_value=esc;mp.inputs['Rotation'].default_value=(0,k,.3);L(co,mp.inputs[0]);dd=N('VectorMath',operation='ADD');L(mp.outputs[0],dd.inputs[0]);nn=N('TexNoise');nn.inputs['Scale'].default_value=24;L(co,nn.inputs[0]);s=N('VectorMath',operation='SCALE');L(nn.outputs[1],s.inputs[0]);s.inputs['Scale'].default_value=.03;L(s.outputs[0],dd.inputs[1]);L(dd.outputs[0],v.inputs['Vector']);v.inputs['Scale'].default_value=e;return mr(v.outputs['Distance'],0,.22)
    def bu(h,f,d,ant=None):
        x=N('Bump');x.inputs['Strength'].default_value=f;x.inputs['Distance'].default_value=d;L(h,x.inputs['Height'])
        if ant: L(ant,x.inputs['Normal'])
        return x.outputs[0]
    nr=bu(vor(150,(.8,.8,1.1),.0),.30,.0016,bu(vor(64,(1,1,.62),.5),.13,.0026,bu(no(9,5),.22,.014)));po=N('TexVoronoi');po.inputs['Scale'].default_value=52;L(co,po.inputs['Vector']);nr=bu(mr(po.outputs['Distance'],0,.16),.22,.0024,nr)
    im=N('TexImage',extension='CLIP',interpolation='Cubic');im.image=D.images.load('/tmp/g/tinta.png');im.image.colorspace_settings.name='Non-Color';L(N('UVMap').outputs[0],im.inputs[0]);f=N('Math',operation='MULTIPLY');L(im.outputs[0],f.inputs[0]);f.inputs[1].default_value=.93
    c=mx(f.outputs[0],c,(.030,.044,.050));L(c,b.inputs['Base Color']);L(mr(no(8,6),.3,.7,.44,.60),b.inputs['Roughness']);L(nr,b.inputs['Normal']);b.inputs['Subsurface Weight'].default_value=1;b.inputs['Subsurface Radius'].default_value=(1,.34,.16);b.inputs['Subsurface Scale'].default_value=.010;b.inputs['Specular IOR Level'].default_value=.34;return m
nu,nv=640,420;vs=[];fs=[];ve=[]
for i in range(nu+1):
    u=-2.1+4.2*i/nu
    for j in range(nv):
        a=-math.pi+2*math.pi*j/nv;vs.append(pos(u,a));ve.append(max(math.exp(-((a-(f0+am*math.sin(u*2.3+ph)))/w)**2) for f0,am,ph,w in((.62,.13,.4,.075),(-.55,.17,2.1,.07))))
for i in range(nu):
    for j in range(nv): fs.append((i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j))
me=D.meshes.new('b');me.from_pydata(vs,[],fs);me.shade_smooth();me.attributes.new('veia','FLOAT','POINT').data.foreach_set('value',ve);uv=me.uv_layers.new();TH=1.42;TW=TH*1606/2400;UC=-.10
for p in me.polygons:
    for li in p.loop_indices:
        k=me.loops[li].vertex_index;i,j=divmod(k,nv);u=-2.1+4.2*i/nu;a=-math.pi+2*math.pi*j/nv;uv.data[li].uv=((a+.02)*raio(-.10)*1.02/TW+.5,(u-UC)/TH+.5)
o=D.objects.new('b',me);CO.objects.link(o);me.materials.append(pele())
PE=D.materials.new('pelo');PE.use_nodes=True;q=PE.node_tree.nodes['Principled BSDF'];q.inputs['Base Color'].default_value=(.050,.026,.014,1);q.inputs['Roughness'].default_value=.38
r=random.Random(8);cu=D.curves.new('pelos','CURVE');cu.dimensions='3D';cu.bevel_depth=.00044;cu.bevel_resolution=1;cu.materials.append(PE)
for _ in range(1500):
    u=r.uniform(-1.6,1.6);a=r.choice([r.gauss(1.15,.38),r.gauss(-1.2,.36),r.gauss(.1,.9)])
    if abs(a)>1.75 or (abs(a)<.55 and r.random()<.55): continue
    L_=r.uniform(.05,.125);s=cu.splines.new('POLY');s.points.add(6);da=r.gauss(.55,.4)*(1 if a>0 else -1);lv=r.uniform(.10,.26);cv=r.gauss(0,.5)
    for k in range(7):
        t=k/6;p=Vector(pos(u+L_*t,a+(da*t+cv*t*t)*L_/.42));n=Vector((p.x,p.y,0)).normalized();p+=n*(L_*lv*math.sin(t*2.0)-.001);s.points[k].co=(*p,1);s.points[k].radius=1-.8*t
h=D.objects.new('pelos',cu);CO.objects.link(h)
# maca de vinil preto atrás
M=D.materials.new('v');M.use_nodes=True;nt=M.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.010,.011,.013,1);b.inputs['Roughness'].default_value=.42;nz=nt.nodes.new('ShaderNodeTexVoronoi');nz.inputs['Scale'].default_value=70;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.25;bp.inputs['Distance'].default_value=.004;nt.links.new(nz.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
g=80;pv=[((i/g-.5)*7,.40+.10*math.exp(-(((i/g-.5)*7)/.55)**2)-.03*math.sin((i/g)*9)*math.cos(j/g*6),(j/g-.5)*7) for j in range(g+1) for i in range(g+1)];pf=[(j*(g+1)+i,j*(g+1)+i+1,(j+1)*(g+1)+i+1,(j+1)*(g+1)+i) for j in range(g) for i in range(g)];mv=D.meshes.new('v');mv.from_pydata(pv,[],pf);mv.shade_smooth();mv.materials.append(M);CO.objects.link(D.objects.new('v',mv))
def area(p,a,w,h,e,c):
    l=D.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=c;o=D.objects.new('a',l);o.location=p;o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler();CO.objects.link(o)
area((-2.7,-3.0,1.7),(0,0,0),.9,1.5,175,(1,.92,.83));area((2.9,-1.1,.3),(0,0,0),.6,2.8,48,(.74,.85,1));area((.4,-4.6,-2.0),(0,0,0),2.6,1.6,17,(1,.95,.9));area((1.6,-.2,2.8),(0,0,.4),1.6,.5,26,(1,.84,.68))
W=D.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.016,.017,.020,1)
c=D.cameras.new('c');o=D.objects.new('c',c);CO.objects.link(o);sc.camera=o;o.location=(.55,-5.6,-.25);o.rotation_euler=(Vector((.02,0,-.06))-o.location).to_track_quat('-Z','Y').to_euler();o.rotation_euler.rotate_axis('Z',math.radians(-8));c.lens=103;c.dof.use_dof=True;c.dof.focus_distance=5.22;c.dof.aperture_fstop=1.1
sc.render.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.04;sc.cycles.max_bounces=5;sc.render.resolution_x=RES;sc.render.resolution_y=int(RES*1.25);sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.30;sc.render.filepath=OUT;bpy.ops.render.render(write_still=True)
