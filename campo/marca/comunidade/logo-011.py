import bpy,math,sys,bmesh,random
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; DD=float(A[3]); HB=float(A[4]); ZM=float(A[5]); OUT=A[0]; RES=int(A[1]); SPP=int(A[2])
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
esc=HB/56.25; R=5.67*esc*1.04; xe,xd=-1.6,1.6; Z0=0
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
rk=random.Random(11)
def lasca(p,r):
    bm=bmesh.new(); 
    for _ in range(9): bm.verts.new(Vector((rk.gauss(0,1),rk.gauss(0,.8),rk.gauss(0,.55))).normalized()*r*rk.uniform(.65,1.1))
    bmesh.ops.convex_hull(bm,input=bm.verts); me=D.meshes.new('l'); bm.to_mesh(me); bm.free(); o=D.objects.new('l',me); CO.objects.link(o); me.materials.append(con); o.rotation_euler=(rk.uniform(-.5,.5),rk.uniform(-.5,.5),rk.uniform(0,6)); zz=min((o.rotation_euler.to_matrix()@v.co).z for v in me.vertices); o.location=(p[0],p[1],(p[2])-zz)
# cartucho torneado (mm)
def torno(P,m,n=160,k=1.04):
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
par=[x for x in CO.objects if x.name.startswith('t')][-2:]; D0=DD/2; G1=.15; G2=.14; TOT=2*D0+G1+2*R+G2+2*R; X0=-TOT/2+D0; X1=X0+D0+G1+R; X2=X1+2*R+G2
for q in par:
    c2=q.copy(); CO.objects.link(c2); c2.location=(X2,-.98,.012); c2.rotation_euler=(0,0,1.3); q.location=(X1,-.98,.012)
# a bundinha: o 0
kk=D0/5.67; ny=metal('espoleta',(.035,.028,.026),.36,.04); esc2=esc; esc=kk; 
def base(P,m): 
    o=torno(P,m,220,1); o.rotation_euler=(-math.pi/2,0,math.radians(-9)); o.location=(X0,-1.05,D0+.012); return o

def disco_mat(n,c,r,suj):
    m,nt,b=mat(n,Base_Color=(*c,1),Metallic=1,Roughness=r); L=nt.links.new; N=nt.nodes.new
    tc=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); cb=N('ShaderNodeCombineXYZ'); L(sx.outputs[0],cb.inputs[0]); L(sx.outputs[1],cb.inputs[1]); le=N('ShaderNodeVectorMath'); le.operation='LENGTH'; L(cb.outputs[0],le.inputs[0])
    # risco de torno, em circulo
    n1=N('ShaderNodeTexNoise'); n1.noise_dimensions='1D'; n1.inputs['Scale'].default_value=75; n1.inputs['Detail'].default_value=5; L(le.outputs['Value'],n1.inputs['W'])
    bv=N('ShaderNodeBevel'); bv.samples=8; bv.inputs[0].default_value=.007
    bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.10; bu.inputs['Distance'].default_value=.01; L(n1.outputs[0],bu.inputs['Height']); L(bv.outputs[0],bu.inputs['Normal']); L(bu.outputs[0],b.inputs['Normal'])
    # sujeira velha no fundo e nos cantos
    ao=N('ShaderNodeAmbientOcclusion'); ao.samples=12; ao.inputs['Distance'].default_value=.05; mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=.30; mr.inputs[2].default_value=.92; mr.inputs[3].default_value=suj; mr.inputs[4].default_value=1; L(ao.outputs['AO'],mr.inputs[0]); sc_=N('ShaderNodeVectorMath'); sc_.operation='SCALE'; sc_.inputs[0].default_value=c; L(mr.outputs[0],sc_.inputs[3]); L(sc_.outputs[0],b.inputs['Base Color'])
    ta=N('ShaderNodeTangent'); ta.direction_type='RADIAL'; ta.axis='Z'; L(ta.outputs[0],b.inputs['Tangent']); b.inputs['Anisotropic'].default_value=.78 if suj>.2 else 0
    no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.6; no.inputs['Detail'].default_value=7; L(tc.outputs['Object'],no.inputs[0]); m2=N('ShaderNodeMapRange'); m2.inputs[1].default_value=.35; m2.inputs[2].default_value=.7; m2.inputs[3].default_value=r-.03; m2.inputs[4].default_value=r+.05; L(no.outputs[0],m2.inputs[0]); L(m2.outputs[0],b.inputs['Roughness']); return m
dis=disco_mat('disco',(.85,.53,.125),.24,.25); fun=disco_mat('fundo_letra',(.050,.024,.008),.55,.30); chf=metal('chanfro',(.62,.36,.09),.24,.01)
DISCO=base([(.0008,1.75),(2.42,1.75),(2.42,.42),(2.50,.04),(2.64,0),(5.12,0),(5.40,.10),(5.60,.30),(5.67,.60),(5.67,1.25),(5.45,1.5),(4.8,1.6),(4.75,2.5),(5.1,3.0),(5.5,3.5),(5.5,7.5),(.0008,7.5)],dis)
esp=base([(0,1.05),(.32,1.0),(.58,.80),(.88,.58),(1.2,.50),(1.75,.50),(1.95,.62),(2.02,.95),(2.02,1.6)],ny); pr,_,pb=mat('vao',Base_Color=(.002,.002,.002,1),Roughness=.6); base([(1.95,1.3),(2.6,1.3)],pr)
# gravacao em volta
gr,_,_g=mat('gravado',Base_Color=(.05,.022,.006,1),Metallic=.6,Roughness=.5)
from mathutils import Matrix
Mb=Matrix.Translation((X0,-1.05,D0+.012))@Matrix.Rotation(math.radians(-9),4,'Z')
FU=.050; FRESA=[]
def anel(tx,centro,tam,folga,inv=False):
    L_=[]
    for ch in tx:
        if ch==' ': L_.append((None,.42*tam)); continue
        cu=D.curves.new('g','FONT'); cu.body=ch; cu.font=fo; cu.size=tam; cu.align_x='CENTER'; cu.align_y='BOTTOM_BASELINE'; cu.extrude=FU-.013; cu.offset=-.0105; cu.bevel_depth=.0120; cu.bevel_resolution=0; cu.resolution_u=10; cu.materials.append(fun); o=D.objects.new('g',cu); FRESA.append(o); CO.objects.link(o); bpy.context.view_layer.update(); o['ac']=1 if ch=='Ã' else 0; L_.append((o,o.dimensions.x))
    r=3.90*kk; alt=.80*tam; tot=sum(w for _,w in L_)+folga*(len(L_)-1); u=-tot/2
    for o,w in L_:
        c_=u+w/2; u+=w+folga
        if not o: continue
        a=math.radians(centro)+(c_/r if inv else -c_/r)
        o.matrix_world=Mb@Matrix.Translation((r*math.cos(a),0,r*math.sin(a)))@Matrix.Rotation(-(a-math.pi/2+(math.pi if inv else 0)),4,'Y')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Translation((0,-alt/2,0))@Matrix.Diagonal((1,.80 if o['ac'] else 1,1,1))
    print('arco graus',math.degrees(tot/r))
anel('CR1ME HED1ONDO',90,2.12*kk,.25*kk); anel('SÃO PAULO',270,1.98*kk,.27*kk,True); PONTOS=(-18,198)
for a_ in PONTOS:
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=20); o=bpy.context.object; o.data.materials.append(fun); a=math.radians(a_); o.matrix_world=Mb@Matrix.Translation((3.9*kk*math.cos(a),0,3.9*kk*math.sin(a)))@Matrix.Diagonal((.24*kk,.055,.24*kk,1)); FRESA.append(o)
bpy.context.view_layer.update()
m0=DISCO.modifiers[0]; DISCO.modifiers.remove(m0); bpy.ops.object.select_all(action='DESELECT')
bm=bmesh.new(); bm.from_mesh(DISCO.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(DISCO.data); bm.free()
if len(DISCO.data.materials)<2: DISCO.data.materials.append(fun)
CORTES=[]
for o in FRESA:
    dg=bpy.context.evaluated_depsgraph_get(); me=D.meshes.new_from_object(o.evaluated_get(dg)); mw=o.matrix_world.copy(); D.objects.remove(o)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.verts.ensure_lookup_table(); vis=set(); ilhas=[]
    for v in bm.verts:
        if v in vis: continue
        p=[v]; il=set()
        while p:
            x=p.pop()
            if x in il: continue
            il.add(x); p+=[e.other_vert(x) for e in x.link_edges]
        vis|=il; ilhas.append({x.index for x in il})
    bm.free()
    for il in ilhas:
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in il],context='VERTS'); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); m2=me.copy(); bm.to_mesh(m2); bm.free(); CORTES.append((m2,mw))
for me,mw in CORTES:
    q=D.objects.new('fz',me); CO.objects.link(q); q.matrix_world=mw; bpy.context.view_layer.update()
    ok=False; base0=q.matrix_world.copy(); antes=DISCO.data.copy(); n0=len(antes.polygons)
    for tenta in range(10):
        q.matrix_world=base0@Matrix.Translation((.0004*tenta,.0003*tenta,.0007*tenta))@Matrix.Scale(1+.0013*tenta,4); bpy.context.view_layer.update()
        mo=DISCO.modifiers.new('b','BOOLEAN'); mo.operation='DIFFERENCE'; mo.object=q; mo.solver='EXACT' if tenta<7 else 'FLOAT'; bpy.context.view_layer.objects.active=DISCO; bpy.ops.object.modifier_apply(modifier=mo.name)
        fu_=sum(1 for p in DISCO.data.polygons if p.material_index==1); fa=sum(1 for p in antes.polygons if p.material_index==1); bb=max(v.co.length for v in DISCO.data.vertices)
        if fu_>fa+3 and len(DISCO.data.polygons)>n0*.9: ok=True; break
        DISCO.data=antes.copy()
    print('corte',ok,tenta); D.objects.remove(q)
DISCO.data.materials.append(chf)
for p in DISCO.data.polygons:
    rr_=math.hypot(p.center.x,p.center.y)
    if 2.7*kk<rr_<5.05*kk and p.center.z<.09 and (p.center.z>.001 or p.material_index==1): p.material_index=2 if abs(p.normal.z)<.93 else 1
for p in DISCO.data.polygons:
    if p.material_index>=1 or abs(p.normal.z)>.999: p.use_smooth=False
print('disco faces',len(DISCO.data.polygons),[m.name for m in DISCO.data.materials])
mo=DISCO.modifiers.new('e','EDGE_SPLIT'); mo.split_angle=math.radians(28)
# chao molhado
chao,nt,b=mat('chao',Base_Color=(.004,.004,.004,1),Roughness=.1); L=nt.links.new
al=caixa(nt,M+'T_asfalto_velho_altura.jpg',5,'Non-Color'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.75; mr.inputs[3].default_value=.02; mr.inputs[4].default_value=.13; L(al,mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness']); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.12; bu.inputs['Distance'].default_value=.03; L(al,bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,0)); bpy.context.object.data.materials.append(chao)
# fundo: clarao vermelho atras da bala
fu,nt,b=mat('fundo'); nt.nodes.clear(); L=nt.links.new; ge=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeVectorMath'); sp.operation='DISTANCE'; sp.inputs[1].default_value=(.2,9,2.2); L(ge.outputs['Position'],sp.inputs[0]); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation='EASE'; mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[2].default_value=5.2; L(sp.outputs['Value'],mr.inputs[0]); L(mr.outputs[0],cr.inputs[0]); e=cr.color_ramp.elements; e[0].color=(.85,.030,.014,1); e[1].color=(.006,.0008,.001,1); q=cr.color_ramp.elements.new(.30); q.color=(.26,.006,.007,1); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value=.62; L(cr.outputs[0],em.inputs[0]); ou=nt.nodes.new('ShaderNodeOutputMaterial'); L(em.outputs[0],ou.inputs[0])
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
area((.6,-13.2,5.6),(X0,-1.05,D0),1.5,.8,42,(1,.89,.64)); area((-4.4,-9,1.6),(X0,-1.05,D0),.7,2.6,75,(1,.86,.60))
area((X0-3.4,-2.6,D0+3.6),(X0,-1.05,D0),.6,1.8,330,(1,.88,.66)); area((X0+1.0,-2.3,D0-1.0),(X0,-1.05,D0),.5,.2,5,(1,.25,.12))
area((-1.4,-6.4,3.0),(X1,-1,1.4),.5,4.4,95,(1,.86,.66)); area((3.4,-5.2,2.0),(X2,-1,1.4),.4,3.8,70,(.80,.88,1))
area((-4.4,1.6,2.2),(0,-1,1.2),1.2,3.4,430,(1,.06,.03)); area((4.4,1.6,2.2),(0,-1,1.2),1.2,3.4,620,(1,.06,.03)); area((0,1.8,5.4),(0,-1,2),3.4,.8,420,(1,.14,.06))
c=D.cameras.new('c'); o=D.objects.new('c',c); CO.objects.link(o); sc.camera=o; o.location=(0,-14,1.75); alvo=Vector((0,-1,HB*.47)); o.rotation_euler=(alvo-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=36/(ZM/13)/1.0; c.sensor_width=36; c.dof.use_dof=False
W=D.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[1].default_value=0
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.render.resolution_x=sc.render.resolution_y=RES; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.55; sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)
