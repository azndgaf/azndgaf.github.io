import bpy,math,sys,bmesh,random
from mathutils import Vector,noise,Matrix
A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; RES=int(A[1]); SPP=int(A[2]); GIRO=float(A[3]) if len(A)>3 else 24
M='./campo/unreal/exporta/materiais/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; CO=sc.collection; D=bpy.data
# unidade: 1 = 10 cm. porta no plano XZ, frente = -Y
class T:
    def __init__(s,n): s.m=D.materials.new(n); s.m.use_nodes=True; s.nt=s.m.node_tree; s.b=s.nt.nodes['Principled BSDF']; s.p=None
    def N(s,t,**k):
        n=s.nt.nodes.new('ShaderNode'+t)
        for a,v in k.items(): setattr(n,a,v)
        return n
    def L(s,a,b): s.nt.links.new(a,b)
    def pos(s):
        if not s.p: s.p=s.N('NewGeometry').outputs['Position']
        return s.p
    def no(s,e,det=8,ru=.6,esc=(1,1,1),dist=0):
        mp=s.N('Mapping'); mp.inputs['Scale'].default_value=esc; s.L(s.pos(),mp.inputs[0]); n=s.N('TexNoise'); n.inputs['Scale'].default_value=e; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ru; n.inputs['Distortion'].default_value=dist; s.L(mp.outputs[0],n.inputs[0]); return n.outputs[0]
    def mr(s,v,a,b,c=0,d=1):
        n=s.N('MapRange',interpolation_type='SMOOTHSTEP'); s.L(v,n.inputs[0]); 
        for i,x in enumerate((a,b,c,d)): n.inputs[i+1].default_value=x
        return n.outputs[0]
    def mx(s,f,a,b):
        n=s.N('Mix',data_type='RGBA'); 
        if hasattr(f,'links') or not isinstance(f,(int,float)): s.L(f,n.inputs[0])
        else: n.inputs[0].default_value=f
        for i,v in((6,a),(7,b)):
            if isinstance(v,tuple): n.inputs[i].default_value=(*v,1)
            else: s.L(v,n.inputs[i])
        return n.outputs[2]
    def ma(s,op,a,b):
        n=s.N('Math',operation=op)
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: s.L(v,n.inputs[i])
        return n.outputs[0]
    def bump(s,h,f,d,base=None):
        n=s.N('Bump'); n.inputs['Strength'].default_value=f; n.inputs['Distance'].default_value=d; s.L(h,n.inputs['Height']); 
        if base: s.L(base,n.inputs['Normal'])
        return n.outputs[0]
# --- porta: madeira velha, massa, tinta verde em camadas, lascada
t=T('porta'); veio=t.no(3.2,10,.62,(1,1,.10),1.2); mad=t.mx(t.mr(veio,.35,.65),(.10,.045,.018),(.30,.155,.07))
las=t.no(1.9,12,.66,(1,1,.8)); borda=t.no(16,8,.7); q=t.ma('ADD',las,t.ma('MULTIPLY',borda,.10)); m1=t.mr(q,.632,.642); m2=t.mr(q,.672,.684)
suj=t.no(5,9,.7,(1,1,.5)); tinta=t.mx(t.mr(suj,.3,.7),(.020,.066,.050),(.040,.112,.086)); velha=t.mx(t.mr(suj,.4,.6),(.36,.30,.20),(.46,.40,.29))
c=t.mx(m1,tinta,velha); c=t.mx(m2,c,mad); t.L(c,t.b.inputs['Base Color'])
alt=t.ma('SUBTRACT',1,t.ma('ADD',t.ma('MULTIPLY',m1,.45),t.ma('MULTIPLY',m2,.55))); n=t.bump(alt,1,.018); pinc=t.no(26,6,.6,(1,1,.05)); n=t.bump(pinc,.30,.010,n); n=t.bump(t.no(60,5,.6),.12,.004,n); t.L(n,t.b.inputs['Normal'])
r=t.ma('ADD',t.mr(suj,.3,.75,.26,.46),t.ma('MULTIPLY',m1,.30)); t.L(r,t.b.inputs['Roughness']); PORTA=t.m
# --- latao gasto
def latao(n,claro=(.80,.50,.17),esc=(.19,.095,.030),risco=.5,pat=(.44,.60)):
    t=T(n); t.b.inputs['Metallic'].default_value=1; a=t.no(4.2,11,.68); ao=t.N('AmbientOcclusion'); ao.inputs['Distance'].default_value=.10; ao.samples=8; k=t.ma('MULTIPLY',t.mr(a,pat[1],pat[0]),t.mr(ao.outputs['AO'],.45,.95)); t.L(t.mx(k,esc,claro),t.b.inputs['Base Color'])
    r=t.no(9,8,.7); fr=t.no(3.2,4,.55,(30,1,2.2),2.2); fr2=t.no(2.6,4,.55,(1.6,1,34),2.8); rr=t.ma('ADD',t.mr(r,.3,.7,.17,.36),t.ma('MULTIPLY',t.ma('SUBTRACT',1,k),.22)); t.L(rr,t.b.inputs['Roughness'])
    nn=t.bump(t.ma('ADD',t.mr(fr,.69,.75),t.mr(fr2,.685,.75)),risco*.28,.0016); nn=t.bump(t.no(24,7,.65),.14,.006,nn); t.L(nn,t.b.inputs['Normal']); return t.m
LAT=latao('latao'); LAT2=latao('latao2',(.86,.57,.22),(.24,.125,.045),.8,(.36,.52))
t=T('aco'); t.b.inputs['Metallic'].default_value=1; k=t.no(12,9,.7); t.L(t.mx(t.mr(k,.5,.66),(.52,.53,.54),(.20,.12,.075)),t.b.inputs['Base Color']); t.L(t.mr(k,.35,.7,.16,.5),t.b.inputs['Roughness']); t.L(t.bump(t.no(6,4,.6,(1,1,30)),.25,.002),t.b.inputs['Normal']); ACO=t.m
t=T('fita'); f=t.no(30,6,.6,(1,1,1)); t.L(t.mx(t.mr(f,.35,.7),(.012,.012,.013),(.045,.043,.040)),t.b.inputs['Base Color']); t.b.inputs['Roughness'].default_value=.55; t.L(t.bump(t.no(90,4,.6),.35,.004),t.b.inputs['Normal']); FITA=t.m
t=T('vao'); t.b.inputs['Base Color'].default_value=(.0015,.0012,.001,1); t.b.inputs['Roughness'].default_value=.6; VAO=t.m
def obj(n,me,m,suave=True,ang=32):
    o=D.objects.new(n,me); CO.objects.link(o); me.materials.clear(); me.materials.append(m)
    for p in me.polygons: p.use_smooth=suave
    if suave: e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(ang)
    return o
def chapa(n,w,h,raio,esp,bis,m,x=0,z=0,y=0,seg=20,furos=()):
    cu=D.curves.new(n,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    def laco(P):
        s=cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for k,(a,b) in enumerate(P): s.points[k].co=(a,b,0,1)
    P=[]
    for cx,cz,a0 in((w/2-raio,h/2-raio,0),(-w/2+raio,h/2-raio,90),(-w/2+raio,-h/2+raio,180),(w/2-raio,-h/2+raio,270)):
        for k in range(seg+1): a=math.radians(a0+90*k/seg); P.append((cx+raio*math.cos(a),cz+raio*math.sin(a)))
    laco(P); [laco(f) for f in furos]; cu.extrude=esp/2; cu.bevel_depth=bis; cu.bevel_resolution=5; cu.offset=-bis; o=D.objects.new(n,cu); CO.objects.link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); o=obj(n,me,m); o.rotation_euler=(math.pi/2,0,0); o.location=(x,y,z); return o
def disco(P,m,n=128):
    bm=bmesh.new(); an=[[bm.verts.new((r*math.cos(2*math.pi*i/n),-y,r*math.sin(2*math.pi*i/n))) for i in range(n)] for r,y in P]
    for a,c in zip(an,an[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],c[(i+1)%n],c[i]))
    bm.faces.new(an[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new('d'); bm.to_mesh(me); bm.free(); return obj('d',me,m)
# porta com moldura
bpy.ops.mesh.primitive_plane_add(size=1,rotation=(math.pi/2,0,0)); o=bpy.context.object; o.scale=(14,14,1); o.data.materials.append(PORTA)
chapa('almofada',5.2,3.4,.05,.12,.05,PORTA,-3.55,2.9,-.02); chapa('mold',5.7,3.9,.10,.05,.024,PORTA,-3.55,2.9,-.01); chapa('almofada',5.2,3.4,.05,.12,.05,PORTA,-3.55,-2.9,-.02); chapa('mold',5.7,3.9,.10,.05,.024,PORTA,-3.55,-2.9,-.01)
# espelho, com furo para o cilindro (perfil europeu simples, so por fora)
def furo(fol):
    P=[]; R=.088+fol; w=.052+fol; h=.17+fol
    for k in range(33):
        a=math.radians(-54+288*k/32); P.append((R*math.cos(a),R*math.sin(a)))
    P+=[(-w,-h+w)]+[(w*math.cos(math.radians(a)),-h+w+w*math.sin(math.radians(a))) for a in range(190,360,14)]+[(w,-h+w)]; return P
ZC=-.52
esp=chapa('espelho',.44,2.05,.20,.018,.017,LAT,0,0,-.030,24,[[(x,z+ZC) for x,z in furo(.010)]])
# maçaneta
disco([(.165,.03),(.165,.075),(.150,.092),(.118,.100),(.112,.165),(.120,.172)],LAT2).location=(0,0,.50)
cu=D.curves.new('mac','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.082; cu.bevel_resolution=10; cu.resolution_u=24; s=cu.splines.new('BEZIER'); pts=[((0,-.16,.50),1.05),((-.03,-.43,.50),1.05),((-.55,-.50,.485),1.0),((-1.10,-.46,.50),.94)]; s.bezier_points.add(3)
for p,(c_,r_) in zip(s.bezier_points,pts): p.co=c_; p.radius=r_; p.handle_left_type=p.handle_right_type='AUTO'
cu.use_fill_caps=True; o=D.objects.new('mac',cu); CO.objects.link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); obj('mac',me,LAT2,True,50)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.077,location=(-1.10,-.46,.50),segments=48,ring_count=24); bpy.context.object.data.materials.append(LAT2); [setattr(p,'use_smooth',True) for p in bpy.context.object.data.polygons]
# parafusos do espelho
for z,g in((.86,25),(-.90,-50)):
    o=disco([(.062,.045),(.062,.052),(.050,.064),(.0,.069)][:3]+[(.02,.068)],LAT2,48); o.location=(0,0,z)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-.066,z),rotation=(0,math.radians(g),0)); q=bpy.context.object; q.scale=(.094,.012,.011); q.data.materials.append(VAO)
# cilindro
def liso(P,esp_,bis,m,y,nm):
    cu=D.curves.new(nm,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    for Q in P:
        s=cu.splines.new('POLY'); s.points.add(len(Q)-1); s.use_cyclic_u=True
        for k,(a,b) in enumerate(Q): s.points[k].co=(a,b,0,1)
    cu.extrude=esp_; cu.bevel_depth=bis; cu.offset=-bis; cu.bevel_resolution=3; o=D.objects.new(nm,cu); CO.objects.link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); o=obj(nm,me,m); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,ZC); return o
circ=lambda r,n=64:[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n)) for k in range(n)]
liso([furo(0),circ(.066)],.05,.005,LAT2,-.045,'corpo')
# miolo que gira, com o rasgo
G=math.radians(GIRO*.35); fenda=[(-.0085,-.050),(.0085,-.050),(.0085,-.012),(.0150,-.006),(.0085,.002),(.0085,.050),(-.0085,.050),(-.0085,.022),(-.0145,.016),(-.0085,.010)]
mi=liso([circ(.0635),fenda],.05,.0035,LAT2,-.050,'miolo'); mi.rotation_euler=(math.pi/2,-G,0)
bpy.ops.mesh.primitive_plane_add(size=.3,location=(0,-.012,ZC),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(VAO)
# riscos de quem ja tentou
rk=random.Random(4)
for k in range(16):
    a=rk.uniform(0,6.28); r0=rk.uniform(.10,.17); L_=rk.uniform(.03,.11); an=a+rk.gauss(0,.5); bpy.ops.mesh.primitive_cube_add(size=1,location=(r0*math.cos(a),-.0480,ZC+r0*math.sin(a)*1.1),rotation=(0,-an,0)); o=bpy.context.object; o.scale=(L_,.0012,.0016); m_=LAT2; o.data.materials.append(m_)
# mixa: arame de aco dobrado, cabo de fita isolante. Entra no rasgo e desce para fora
def arame(P,r,m,n=30):
    cu=D.curves.new('ar','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=6; cu.resolution_u=n; s=cu.splines.new('BEZIER'); s.bezier_points.add(len(P)-1)
    for p,c_ in zip(s.bezier_points,P): p.co=c_; p.handle_left_type=p.handle_right_type='AUTO'
    cu.use_fill_caps=True; o=D.objects.new('ar',cu); CO.objects.link(o); cu.materials.append(m); return o
e=D.objects.new('eixo',None); CO.objects.link(e); e.location=(0,0,ZC); e.rotation_euler=(0,math.radians(GIRO),0)
P=[(.0,.02,.016),(.0,-.09,.016),(.006,-.20,.012),(.030,-.33,-.035),(.075,-.47,-.17),(.115,-.60,-.36),(.150,-.70,-.55)]
a1=arame(P,.0075,ACO); a1.parent=e
Q=[(.120,-.615,-.385),(.150,-.70,-.55),(.185,-.80,-.74),(.225,-.90,-.95)]; a2=arame(Q,.036,FITA); a2.parent=e
import numpy as np
cam_=[Vector(p) for p in Q]
for k in range(9):   # voltas da fita
    u=k/8*2.72; i=int(min(2,u)); f_=u-i; p=cam_[i].lerp(cam_[i+1],f_); d=(cam_[i+1]-cam_[i]).normalized(); bpy.ops.mesh.primitive_torus_add(major_radius=.0355,minor_radius=.0032,location=p,major_segments=40,minor_segments=8); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(d+Vector((.10,0,.06))).to_track_quat('Z','Y'); o.data.materials.append(FITA); o.parent=e; [setattr(q_,'use_smooth',True) for q_ in o.data.polygons]
# luz: lampada quente do corredor, rua fria por tras, brilho vermelho de lanterna
def area(p,a,w,h,en,c):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=en; l.color=c; o=D.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(o); o.visible_camera=False
area((-3.4,-2.6,4.2),(0,0,-.2),.9,.9,420,(1,.66,.34)); area((4.2,-2.2,.6),(0,0,-.4),.7,2.6,150,(.45,.66,1)); area((1.4,-6.5,-2.6),(0,0,-.5),1.6,.5,16,(1,.10,.05)); area((-.6,-7,1.0),(0,0,-.5),2.2,2.2,95,(1,.85,.68))
W=D.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.02,.025,.035,1); W.node_tree.nodes['Background'].inputs[1].default_value=.5
c=D.cameras.new('c'); o=D.objects.new('c',c); CO.objects.link(o); sc.camera=o; o.location=(.70,-1.98,-.27); al=Vector((.0,-.10,-.625)); o.rotation_euler=(al-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=62; c.dof.use_dof=True; c.dof.focus_distance=(Vector((.01,-.12,ZC))-o.location).length; c.dof.aperture_fstop=1.1; c.dof.aperture_blades=7
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.render.resolution_x=RES; sc.render.resolution_y=RES*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.55; sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)
