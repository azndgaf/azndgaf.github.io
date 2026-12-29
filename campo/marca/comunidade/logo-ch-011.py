import bpy,math,sys,bmesh,random
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; RES=int(A[1]); SPP=int(A[2])
B='/home/claude/campo-repo/campo/'; M=B+'unreal/exporta/materiais/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; CO=sc.collection; D=bpy.data
def mat(n,**k):
    m=D.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,b
def caixa(nt,f,e,cs):
    g=nt.nodes.new('ShaderNodeNewGeometry'); p=nt.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=(1/e,)*3; p.inputs['Location'].default_value=(.31,.17,.42); nt.links.new(g.outputs['Position'],p.inputs[0]); t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(f,check_existing=True); t.image.colorspace_settings.name=cs; t.projection='BOX'; t.projection_blend=.2; nt.links.new(p.outputs[0],t.inputs[0]); return t.outputs[0]
# concreto das letras
con,nt,b=mat('concreto',Roughness=.62); L=nt.links.new
h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=.35; h.inputs['Value'].default_value=1.15; bc=nt.nodes.new('ShaderNodeBrightContrast'); bc.inputs['Contrast'].default_value=.30
L(caixa(nt,M+'T_concreto_cor.jpg',1.5,'sRGB'),h.inputs['Color']); L(h.outputs[0],bc.inputs[0]); 
g0=nt.nodes.new('ShaderNodeNewGeometry'); mp0=nt.nodes.new('ShaderNodeMapping'); mp0.inputs['Scale'].default_value=(4.2,4.2,.55); L(g0.outputs['Position'],mp0.inputs[0]); n0=nt.nodes.new('ShaderNodeTexNoise'); n0.inputs['Scale'].default_value=1.5; n0.inputs['Detail'].default_value=9; n0.inputs['Roughness'].default_value=.62; L(mp0.outputs[0],n0.inputs[0])
r0=nt.nodes.new('ShaderNodeMapRange'); r0.inputs[1].default_value=.36; r0.inputs[2].default_value=.62; r0.inputs[3].default_value=.42; r0.inputs[4].default_value=1.0; L(n0.outputs[0],r0.inputs[0])
sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(g0.outputs['Position'],sx.inputs[0]); r1=nt.nodes.new('ShaderNodeMapRange'); r1.interpolation_type='SMOOTHSTEP'; r1.inputs[1].default_value=0; r1.inputs[2].default_value=.75; r1.inputs[3].default_value=.45; r1.inputs[4].default_value=1; L(sx.outputs[2],r1.inputs[0])
mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L(r0.outputs[0],mu.inputs[0]); L(r1.outputs[0],mu.inputs[1]); vs=nt.nodes.new('ShaderNodeVectorMath'); vs.operation='SCALE'; L(bc.outputs[0],vs.inputs[0]); L(mu.outputs[0],vs.inputs[3]); L(vs.outputs[0],b.inputs['Base Color'])
r2=nt.nodes.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.42; r2.inputs[2].default_value=1; r2.inputs[3].default_value=.30; r2.inputs[4].default_value=.72; L(r0.outputs[0],r2.inputs[0]); L(r2.outputs[0],b.inputs['Roughness'])
bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.45; bu.inputs['Distance'].default_value=.02; L(caixa(nt,M+'T_concreto_altura.jpg',1.5,'Non-Color'),bu.inputs['Height'])
no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=17; no.inputs['Detail'].default_value=10; no.inputs['Roughness'].default_value=.65; g=nt.nodes.new('ShaderNodeNewGeometry'); L(g.outputs['Position'],no.inputs[0]); b2=nt.nodes.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.55; b2.inputs['Distance'].default_value=.03; L(no.outputs[0],b2.inputs['Height']); L(bu.outputs[0],b2.inputs['Normal']); L(b2.outputs[0],b.inputs['Normal'])
# metal
def metal(n,c,r,ri):
    m,nt,b=mat(n,Base_Color=(*c,1),Metallic=1,Roughness=r); L=nt.links.new; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3,3,60); nn=nt.nodes.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=2.2; nn.inputs['Detail'].default_value=6; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],nn.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=r-ri; mr.inputs[4].default_value=r+ri; L(nn.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness']); return m
lat=metal('latao',(.86,.55,.17),.17,.06); cob=metal('cobre',(.80,.30,.13),.15,.05)
# letras: altura 2,0
H=1.78; Z0=1.62; fo=D.fonts.load(B+'previa/marca/letras/big-shoulders-display-900-normal.ttf')
def letra(c,esq=None,dir=None):
    cu=D.curves.new(c,'FONT'); cu.body=c; cu.font=fo; cu.size=1; o=D.objects.new(c,cu); CO.objects.link(o); bpy.context.view_layer.update(); hh=[v[1] for v in o.bound_box]; 
    if c=='C': pass
    k=H/ALT; cu.size=k; cu.extrude=.26; cu.bevel_depth=.028; cu.bevel_resolution=3; cu.resolution_u=24; cu.materials.append(con); o.rotation_euler=(math.pi/2,0,0); bpy.context.view_layer.update(); xs=[v[0] for v in o.bound_box]; ys=[v[1] for v in o.bound_box]
    o.location=((esq-min(xs)) if esq is not None else (dir-max(xs)),0,Z0+.012-min(ys)); return max(xs)-min(xs)
cu=D.curves.new('h','FONT'); cu.body='H'; cu.font=fo; cu.size=1; o=D.objects.new('h',cu); CO.objects.link(o); bpy.context.view_layer.update(); ALT=o.dimensions.y; D.objects.remove(o)
V=.075
wC=letra('C',dir=-V); wH=letra('H',esq=V); esc=1.56/56.25; R=5.67*esc*1.22; print('larg',wC,wH,'R',R)
# surra: marca de tiro e quina lascada
from mathutils import noise
def pedra(p,r,sd,ach=1):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1,location=(0,0,0)); o=bpy.context.object
    for v in o.data.vertices:
        d=v.co.normalized(); k=1+.34*noise.noise(d*1.7+Vector((sd,0,0)))+.20*noise.noise(d*4.3+Vector((0,sd,0)))+.08*noise.noise(d*11); v.co=Vector((d.x*r*k,d.y*r*k*ach,d.z*r*k))
    o.location=p; return o
FR=-.29
def fura(nome,pd):
    o=[x for x in CO.objects if x.name==nome][0]; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH')
    for q in pd:
        q=((q[0][0],q[0][1],Z0+q[0][2]*H/2.0),q[1]*.92)+tuple(q[2:]); t=pedra(*q); m=o.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.object=t; m.solver='EXACT'; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier=m.name); D.objects.remove(t)
    for p in o.data.polygons: p.use_smooth=False
xe=-V-wC; xd=V+wH
fura('C',[((xe+.20,FR,.62),.150,3,.55),((xe+.20,FR+.10,.62),.052,5,2.2),((xe+.03,FR,1.66),.12,8,1),((-V-.05,FR,1.20),.095,12,1),((xe+.62,FR,1.99),.085,15,1),((xe+.46,FR,.05),.09,19,1)])
fura('H',[((xd-.20,FR,1.46),.135,23,.55),((xd-.20,FR+.10,1.46),.048,25,2.2),((xd-.005,FR,.42),.12,28,1),((xd-.33,FR,2.0),.10,31,1),((V+.02,FR,1.88),.075,37,1),((V+.40,FR,.78),.07,41,1)])
rk=random.Random(11)
def lasca(p,r):
    bm=bmesh.new(); 
    for _ in range(9): bm.verts.new(Vector((rk.gauss(0,1),rk.gauss(0,.8),rk.gauss(0,.55))).normalized()*r*rk.uniform(.65,1.1))
    bmesh.ops.convex_hull(bm,input=bm.verts); me=D.meshes.new('l'); bm.to_mesh(me); bm.free(); o=D.objects.new('l',me); CO.objects.link(o); me.materials.append(con); o.rotation_euler=(rk.uniform(-.5,.5),rk.uniform(-.5,.5),rk.uniform(0,6)); zz=min((o.rotation_euler.to_matrix()@v.co).z for v in me.vertices); o.location=(p[0],p[1],(p[2])-zz)
for k in range(75):
    r=rk.choice([.012,.016,.02,.03]) if k>9 else rk.uniform(.045,.075); x=rk.choice([xe+.2,xe+.2,xd-.2,xd-.2,xe+.7])+rk.gauss(0,.24 if k>9 else .16); yy=-.31-abs(rk.gauss(0,.07)) if k%3 else -.75-abs(rk.gauss(0,.45)); lasca((x,yy,Z0 if k%3 else 0),r*(.8 if k%3 else 1))
# cartucho torneado (mm)
def torno(P,m,n=160,k=1.22):
    bm=bmesh.new(); an=[]
    for r,z in P: an.append([bm.verts.new((r*k*esc*math.cos(2*math.pi*i/n),r*k*esc*math.sin(2*math.pi*i/n),z*esc)) for i in range(n)])
    for a,c in zip(an,an[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],c[(i+1)%n],c[i]))
    me=D.meshes.new('t'); bm.to_mesh(me); bm.free(); o=D.objects.new('t',me); CO.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    o.location=(0,-.98,.012); mo=o.modifiers.new('e','EDGE_SPLIT'); mo.split_angle=math.radians(32); return o
torno([(0,0),(5.3,0),(5.6,.25),(5.67,.6),(5.67,1.3),(5.5,1.5),(4.85,1.6),(4.8,2.4),(5.1,2.9),(5.55,3.4),(5.6,4.2),(5.45,14),(5.22,25),(5.05,30.2),(4.95,31),(4.45,32.8),(4.34,33.4),(4.30,38.3),(4.22,38.7),(3.98,38.7)],lat)
og=[(3.97,38.0),(3.97,40.6)]+[(3.97*(1-(k/22)**2.05)+.42*(k/22)**6,40.6+15.6*k/22) for k in range(1,23)]+[(0,56.25)]; torno(og,cob)
# duas em pe: o 1 e o 1
par=[x for x in CO.objects if x.name.startswith('t')][-2:]; D0=.655; X0=-.47; X1=X0+D0+.13+R; X2=X1+2*R+.13
for q in par:
    c2=q.copy(); CO.objects.link(c2); c2.location=(X2,-.98,.012); c2.rotation_euler=(0,0,1.3); q.location=(X1,-.98,.012)
# a bundinha: o 0
kk=D0/5.67; ny=metal('espoleta',(.10,.085,.08),.30,.05); esc2=esc; esc=kk; 
def base(P,m): 
    o=torno(P,m,220,1); o.rotation_euler=(-math.pi/2,0,math.radians(-7)); o.location=(X0,-1.32,D0+.012); return o
base([(2.78,.42),(2.88,.04),(3.05,0),(5.15,0),(5.45,.12),(5.67,.42),(5.67,1.25),(5.45,1.5),(4.8,1.6),(4.75,2.5),(5.1,3.0),(5.5,3.5),(5.5,7.5)],lat)
esp=base([(0,.95),(.35,.90),(.62,.62),(.95,.36),(1.3,.28),(2.1,.28),(2.32,.42),(2.38,.75),(2.38,1.4)],ny); pr,_,pb=mat('vao',Base_Color=(.002,.002,.002,1),Roughness=.6); base([(2.3,1.2),(2.95,1.2)],pr)
# gravacao em volta
gr,_,_g=mat('gravado',Base_Color=(.05,.022,.006,1),Metallic=.6,Roughness=.5)
from mathutils import Matrix
Mb=Matrix.Translation((X0,-1.32,D0+.012))@Matrix.Rotation(math.radians(-7),4,'Z')
def anel(tx,ang0,passo,inv=False):
    for i,ch in enumerate(tx):
        a=math.radians(ang0+(i-(len(tx)-1)/2)*(-passo if not inv else passo)); cu=D.curves.new('g','FONT'); cu.body=ch; cu.font=fo; cu.size=.232; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.0015; cu.materials.append(gr); o=D.objects.new('g',cu); CO.objects.link(o); r=4.10*kk
        o.matrix_world=Mb@Matrix.Translation((r*math.cos(a),-.004,r*math.sin(a)))@Matrix.Rotation(-(a-math.pi/2+(math.pi if inv else 0)),4,'Y')@Matrix.Rotation(math.pi/2,4,'X')
anel('SÃO PAULO',90,15.5); anel('ASEN',270,15.5,True)
# degrau
de,nt,b=mat('degrau',Roughness=.55); L=nt.links.new; hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.3; hs.inputs['Value'].default_value=.028; L(caixa(nt,M+'T_concreto_cor.jpg',3.1,'sRGB'),hs.inputs['Color']); L(hs.outputs[0],b.inputs['Base Color']); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.8; bu.inputs['Distance'].default_value=.02; L(caixa(nt,M+'T_concreto_altura.jpg',3.1,'Non-Color'),bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,.95,Z0/2)); o=bpy.context.object; o.scale=(14,2.75,Z0); bpy.ops.object.transform_apply(scale=True); mo=o.modifiers.new('b','BEVEL'); mo.width=.025; mo.segments=3; o.data.materials.append(de)
# chao molhado
chao,nt,b=mat('chao',Base_Color=(.004,.004,.004,1),Roughness=.1); L=nt.links.new
al=caixa(nt,M+'T_asfalto_velho_altura.jpg',5,'Non-Color'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.75; mr.inputs[3].default_value=.02; mr.inputs[4].default_value=.13; L(al,mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness']); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.12; bu.inputs['Distance'].default_value=.03; L(al,bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,0)); bpy.context.object.data.materials.append(chao)
# fundo: clarao vermelho atras da bala
fu,nt,b=mat('fundo'); nt.nodes.clear(); L=nt.links.new; ge=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeVectorMath'); sp.operation='DISTANCE'; sp.inputs[1].default_value=(0,9,3.0); L(ge.outputs['Position'],sp.inputs[0]); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation='EASE'; mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[2].default_value=5.2; L(sp.outputs['Value'],mr.inputs[0]); L(mr.outputs[0],cr.inputs[0]); e=cr.color_ramp.elements; e[0].color=(.85,.030,.014,1); e[1].color=(.006,.0008,.001,1); q=cr.color_ramp.elements.new(.30); q.color=(.26,.006,.007,1); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value=.62; L(cr.outputs[0],em.inputs[0]); ou=nt.nodes.new('ShaderNodeOutputMaterial'); L(em.outputs[0],ou.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,9,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(fu)
def emi(c,f):
    m=D.materials.new('e'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); x=n.nodes.new('ShaderNodeEmission'); x.inputs[0].default_value=(*c,1); x.inputs[1].default_value=f; y=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(x.outputs[0],y.inputs[0]); return m
# chuva
rr=random.Random(8); bm=bmesh.new()
for _ in range(170):
    x,y,z=rr.uniform(-4,4),rr.uniform(.6,6),rr.uniform(0,6.5); l=rr.uniform(.12,.42); w=rr.uniform(.0016,.0034); v=[bm.verts.new(p) for p in((x-w,y,z),(x+w,y,z),(x+w+l*.10,y,z+l),(x-w+l*.10,y,z+l))]; bm.faces.new(v)
me=D.meshes.new('ch'); bm.to_mesh(me); bm.free(); o=D.objects.new('ch',me); CO.objects.link(o); o.data.materials.append(emi((1,.72,.66),.16)); o.visible_glossy=False; o.visible_diffuse=False
def area(p,a,w,hh,e,c):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=hh; l.energy=e; l.color=c; o=D.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(o); o.visible_camera=False
area((-4.6,-4.2,5.6),(0,0,2.3),1.1,2.6,265,(1,.90,.78))
area((-1.6,-6.0,2.6),(.3,-1,.8),.5,3.6,70,(1,.86,.66)); area((2.6,-5.0,1.6),(.4,-1,.8),.35,3.0,42,(.80,.88,1)); area((1.0,-12.4,4.3),(-.47,-1.3,.6),3.2,1.3,300,(1,.90,.74)); area((-3.6,-9,1.2),(-.47,-1.3,.6),1.0,2.4,95,(1,.80,.55))
area((-4.2,2.2,3.4),(0,0,2.5),1.2,3.0,330,(1,.06,.03)); area((4.2,2.2,3.4),(0,0,2.5),1.2,3.0,460,(1,.06,.03)); area((0,2.6,5.6),(0,0,3),2.8,.8,260,(1,.14,.06))
area((-3.2,-.9,.7),(0,-.9,.7),.5,1.2,26,(1,.05,.03)); area((3.2,-.9,.7),(0,-.9,.7),.5,1.2,40,(1,.05,.03))
c=D.cameras.new('c'); o=D.objects.new('c',c); CO.objects.link(o); sc.camera=o; o.location=(0,-13,2.15); alvo=Vector((0.02,0,1.66)); o.rotation_euler=(alvo-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=36/(4.50/13)/1.0; c.sensor_width=36; c.dof.use_dof=False
W=D.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[1].default_value=0
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.render.resolution_x=sc.render.resolution_y=RES; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.55; sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)
