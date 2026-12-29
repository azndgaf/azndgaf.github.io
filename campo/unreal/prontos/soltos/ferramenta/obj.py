import bpy,bmesh,numpy as np,math,random
from mathutils import Vector,Matrix,noise
R=np.random.default_rng(5); random.seed(5)
# ---------- materiais (procedurais; o assa.py transforma em textura)
def M(nome,cor,rug=.5,met=0.,**k):
    m=bpy.data.materials.new(nome); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    b.inputs['Base Color'].default_value=(*cor,1); b.inputs['Roughness'].default_value=rug; b.inputs['Metallic'].default_value=met
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,nt,b,N,L
def ruido(nt,esc,det=8,rug=.6,alongar=None,obj=True):
    tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rug
    if alongar: mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=alongar; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs['Vector'])
    else: nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    return n.outputs[0]
def faixa(nt,x,a,b,c=0.,d=1.):
    n=nt.nodes.new('ShaderNodeMapRange'); n.inputs[1].default_value=a; n.inputs[2].default_value=b; n.inputs[3].default_value=c; n.inputs[4].default_value=d; nt.links.new(x,n.inputs[0]); return n.outputs[0]
def conta(nt,o,a,b):
    n=nt.nodes.new('ShaderNodeMath'); n.operation=o
    for i,v in enumerate((a,b)):
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        else: nt.links.new(v,n.inputs[i])
    return n.outputs[0]
def mistura(nt,f,a,b):
    n=nt.nodes.new('ShaderNodeMix'); n.data_type='RGBA'; nt.links.new(f,n.inputs[0])
    for i,v in ((6,a),(7,b)):
        if isinstance(v,tuple): n.inputs[i].default_value=(*v,1)
        else: nt.links.new(v,n.inputs[i])
    return n.outputs[2]
def relevo(nt,b,h,dist,forca=1.):
    p=nt.nodes.new('ShaderNodeBump'); p.inputs['Distance'].default_value=dist; p.inputs['Strength'].default_value=forca; nt.links.new(h,p.inputs['Height'])
    ant=b.inputs['Normal'].links
    if ant: nt.links.new(ant[0].from_socket,p.inputs['Normal'])
    nt.links.new(p.outputs[0],b.inputs['Normal'])
def quina(nt,raio=.004):
    # desgaste nas bordas: bevel contra normal
    bv=nt.nodes.new('ShaderNodeBevel'); bv.inputs['Radius'].default_value=raio; bv.samples=2; g=nt.nodes.new('ShaderNodeNewGeometry'); d=nt.nodes.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; nt.links.new(bv.outputs[0],d.inputs[0]); nt.links.new(g.outputs['Normal'],d.inputs[1]); return faixa(nt,d.outputs['Value'],.995,.80)
def eixo(nt,qual):
    tc=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],s.inputs[0]); return s.outputs[qual]
# ---------- malha
def ob(nome,v,f,mats=(),liso=True,ang=40):
    me=bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.validate(); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o)
    for m in mats: me.materials.append(m)
    if liso:
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(ang))
    return o
def torno(nome,perfil,n=64,mats=(),ang=40,fecha=False):
    P=np.array(perfil,float); k=len(P); t=np.arange(n)*2*np.pi/n; v=[(r*math.cos(a),r*math.sin(a),z) for a in t for r,z in P]; f=[]
    for i in range(n):
        j=(i+1)%n
        for q in range(k-1 if not fecha else k): f.append((i*k+q,j*k+q,j*k+(q+1)%k,i*k+(q+1)%k))
    o=ob(nome,v,f,mats,ang=ang); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def caixa(nome,l,mats=(),b=.002,seg=3,pos=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,0)); o=bpy.context.object; o.name=nome; o.scale=l; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if b: m=o.modifiers.new('b','BEVEL'); m.width=b; m.segments=seg; m.limit_method='ANGLE'; bpy.ops.object.modifier_apply(modifier='b')
    for x in mats: o.data.materials.append(x)
    for p in o.data.polygons: p.use_smooth=True
    o.data.set_sharp_from_angle(angle=math.radians(35)); o.location=pos; bpy.ops.object.transform_apply(location=True); return o
def junta(nome,L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=nome; return o
def mod(o,t,**k):
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); m=o.modifiers.new('m',t)
    for a,v in k.items(): setattr(m,a,v)
    bpy.ops.object.modifier_apply(modifier=m.name)
def tubo(nome,pts,r,mats=(),res=10,cic=False):
    c=bpy.data.curves.new(nome,'CURVE'); c.dimensions='3D'; s=c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True; s.order_u=4; s.use_cyclic_u=cic; c.bevel_depth=r; c.bevel_resolution=res//2; c.resolution_u=8; c.use_fill_caps=True; o=bpy.data.objects.new(nome,c); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.convert(target='MESH'); o=bpy.context.object
    for x in mats: o.data.materials.append(x)
    for p in o.data.polygons: p.use_smooth=True
    return o
# ---------- 1. garrafas
def garrafa(nome,h,r,rb,cheia=True,cor=(.32,.10,.012)):
    # perfil de fora: base com recuo, corpo, ombro, gargalo, anel e boca
    c=r; zo=h*.52; zg=h*.76
    fora=[(0,.006),(r*.55,.005),(r*.80,.0012),(r*.90,0),(r*.97,.002),(c,.007),(c,.02)]
    fora+=[(c,z) for z in np.linspace(.03,zo,6)]
    for t in np.linspace(0,1,14)[1:]:
        s=t*t*(3-2*t); fora.append((c+(rb-c)*s,zo+(zg-zo)*t))
    fora+=[(rb*.985,zg+(h-zg)*.4),(rb*.96,h-.030),(rb*.98,h-.0265),(rb*1.10,h-.0255),(rb*1.13,h-.022),(rb*1.10,h-.0185),(rb*.99,h-.0175),(rb*.99,h-.0125),(rb*1.06,h-.0115),(rb*1.06,h-.004),(rb*1.0,h-.0008),(rb*.90,h)]
    e=.0028; dentro=[(rb*.72,h-.001),(rb*.70,h-.006),(rb*.70,zg)]
    for t in np.linspace(1,0,14)[1:]:
        s=t*t*(3-2*t); dentro.append((c-e+(rb*.70-c+e)*s,zo+(zg-zo)*t))
    dentro+=[(c-e,.03),(c-e,.014),(c*.82,.0085),(0,.0105)]
    m,nt,b,N,L=M(nome+'_vidro',cor,.04,0,Transmission_Weight=1.,IOR=1.51); n=ruido(nt,60,3); relevo(nt,b,n,.00012); L(faixa(nt,ruido(nt,9,9,.7),.52,.72,.035,.22),b.inputs['Roughness'])
    g=torno(nome,fora+dentro,80,(m,),ang=50); L_=[g]
    if cheia:
        nivel=h*.80; li=[(0,.0112),(c*.82-.0004,.0092),(c-e-.0004,.0145),(c-e-.0004,.03),(c-e-.0004,zo)]
        for t in np.linspace(0,1,12)[1:]:
            s=t*t*(3-2*t); li.append((c-e-.0004+(rb*.70-c+e)*s,zo+(zg-zo)*t))
        li+=[(rb*.70-.0004,nivel),(0,nivel-.0006)]
        q,_,_,_,_=M(nome+'_cerveja',(.75,.36,.04),.0,0,Transmission_Weight=1.,IOR=1.34); L_.append(torno('liq',li,48,(q,)))
        # tampinha de 21 dentes
        n=21*8; v=[];f=[]; an=[(0,h+.0022),(rb*.55,h+.0022),(rb*.93,h+.0018),(rb*1.12,h+.0002),(rb*1.2,h-.0025),(rb*1.27,h-.0052),(rb*1.32,h-.0062)]
        for i in range(n):
            a=i*2*np.pi/n; d=.5+.5*math.cos(21*a)
            for k_,(rr,zz) in enumerate(an): am=(0,0,0,.3,.9,1.,1.)[k_]; v.append(((rr+am*.0011*(d-.5)*2)*math.cos(a),(rr+am*.0011*(d-.5)*2)*math.sin(a),zz+(am*.0006*d if k_>4 else 0)))
        K=len(an)
        for i in range(n):
            for k_ in range(K-1): f.append((i*K+k_,i*K+k_+1,((i+1)%n)*K+k_+1,((i+1)%n)*K+k_))
        t,nt,b,N,L=M(nome+'_tampinha',(.62,.50,.22),.28,.9); w=quina(nt,.0008); L(mistura(nt,faixa(nt,ruido(nt,300,6),.55,.62),(.62,.48,.19),(.45,.36,.18)),b.inputs['Base Color'])
        o=ob('tp',v,f,(t,),ang=60); mod(o,'SOLIDIFY',thickness=.00025,offset=-1); L_.append(o)
    # rotulo: papel com margem levantada, marca inventada
    return junta(nome,L_)
# ---------- 2. tijolo macico
def tijolo():
    m,nt,b,N,L=M('barro',(.36,.12,.055),.92); a=ruido(nt,14,10,.72); g=ruido(nt,130,6,.7); p=ruido(nt,420,3)
    c1=mistura(nt,faixa(nt,a,.38,.64),(.30,.085,.035),(.47,.19,.085)); c2=mistura(nt,faixa(nt,g,.60,.66),c1,(.60,.36,.22)); c3=mistura(nt,faixa(nt,ruido(nt,22,9,.75),.61,.67),c2,(.50,.47,.42)); esc=mistura(nt,faixa(nt,ruido(nt,7,5),.60,.72,0,.8),c3,(.13,.055,.04)); L(esc,b.inputs['Base Color'])
    relevo(nt,b,a,.0016); relevo(nt,b,g,.0009); relevo(nt,b,p,.0004)
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.name='tijolo'; o.scale=(.2,.1,.06); bpy.ops.object.transform_apply(scale=True); mod(o,'BEVEL',width=.0035,segments=2); mod(o,'REMESH',mode='VOXEL',voxel_size=.0021)
    for v in o.data.vertices:
        c=v.co; bor=sorted([.1-abs(c.x),.05-abs(c.y),.03-abs(c.z)])[1]; w=max(0,1-bor/.013); n=noise.fractal(c*38+Vector((3,1,7)),1.,2.1,4); q=noise.noise(c*17+Vector((9,2,2)))
        lasca=max(0,q*1.7-.22)*w*.016; d=v.normal*(n*.0011*(1+1.2*w)-lasca); v.co=c+d-Vector((c.x*.012,c.y*.02,0))*noise.noise(Vector((c.z*9,1,1)))
    o.data.materials.append(m); 
    for p_ in o.data.polygons: p_.use_smooth=True
    return o
# ---------- 3. teclado
def teclado():
    cp,nt,b,N,L=M('tec_corpo',(.022,.023,.025),.48); g=ruido(nt,900,2); relevo(nt,b,g,.00012); L(faixa(nt,ruido(nt,7,8,.7),.4,.7,.38,.6),b.inputs['Roughness'])
    tk,nt,b,N,L=M('tec_tecla',(.028,.029,.032),.42); relevo(nt,b,ruido(nt,1200,2),.00008); L(faixa(nt,ruido(nt,23,8,.7),.42,.66,.22,.5),b.inputs['Roughness'])
    lt,_,_,_,_=M('tec_letra',(.72,.74,.74),.5)
    # corpo em cunha
    W,D=.44,.14; h0,h1=.012,.021; v=[(-W/2,-D/2,0),(W/2,-D/2,0),(W/2,D/2,0),(-W/2,D/2,0),(-W/2,-D/2,h0),(W/2,-D/2,h0),(W/2,D/2,h1),(-W/2,D/2,h1)]
    c=ob('corpo',v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],(cp,),liso=False); mod(c,'BEVEL',width=.0032,segments=4)
    for p in c.data.polygons: p.use_smooth=True
    U=.0190; z=lambda y:h0+(h1-h0)*(y+D/2)/D; L_=[c]
    F=[("Esc:1 _:1 F1:1 F2:1 F3:1 F4:1 _:.5 F5:1 F6:1 F7:1 F8:1 _:.5 F9:1 F10:1 F11:1 F12:1",.0535),("':1 1:1 2:1 3:1 4:1 5:1 6:1 7:1 8:1 9:1 0:1 -:1 =:1 ←:2",.0300),("Tab:1.5 Q:1 W:1 E:1 R:1 T:1 Y:1 U:1 I:1 O:1 P:1 ´:1 [:1 Ent:1.5",.0110),("Fixa:1.75 A:1 S:1 D:1 F:1 G:1 H:1 J:1 K:1 L:1 Ç:1 ~:1 ]:1 ↵:1.25",-.0080),("⇧:1.25 \\:1 Z:1 X:1 C:1 V:1 B:1 N:1 M:1 ,:1 .:1 ;:1 /:1 ⇧:1.75",-.0270),("Ctrl:1.25 Fn:1 Alt:1.25 :6.25 AltGr:1.25 Menu:1 Ctrl:2",-.0460)]
    nav=[("Ins:1 Home:1 PgUp:1",.0300),("Del:1 Fim:1 PgDn:1",.0110),("_:1 ↑:1 _:1",-.0270),("←:1 ↓:1 →:1",-.0460)]
    num=[("Num:1 /:1 *:1 -:1",.0300),("7:1 8:1 9:1 +:1",.0110),("4:1 5:1 6:1 .:1",-.0080),("1:1 2:1 3:1 =:1",-.0270),("0:2 ,:1 ↵:1",-.0460)]
    inc=math.atan((h1-h0)/D); fonte=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    def linha(txt,y,x0):
        x=x0
        for it in txt.split(' '):
            nm,w=it.rsplit(':',1); w=float(w)
            if nm!='_':
                lx=w*U-.0026; ly=U-.0026; hz=.0078 if y<.05 else .0068; k=.0021
                P=[]; 
                for zz,s,rr in ((0,0,.0016),(hz*.55,k*.45,.0018),(hz*.9,k*.85,.0022),(hz,k*1.05,.0024),(hz+.00012,k*1.05+.0007,.0022)):
                    a,b_=lx/2-s,ly/2-s; an=[]
                    for qx,qy,t0 in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
                        for t in np.linspace(0,90,5): t_=math.radians(t0+t); an.append((qx*(a-rr)+rr*math.cos(t_),qy*(b_-rr)+rr*math.sin(t_)+zz*.09,zz))
                    P.append(an)
                n=len(P[0]); v=[p for an in P for p in an]; f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(4) for j in range(n)]; cz=len(v); v.append((0,(hz)*.09,hz-.00045)); f+=[(4*n+j,4*n+(j+1)%n,cz) for j in range(n)]
                o=ob('t',v,f,(tk,),ang=50); zb=z(y)-.0012+R.normal()*.00012; o.matrix_world=Matrix.Translation((x+w*U/2,y,zb))@Matrix.Rotation(inc+R.normal()*.006,4,'X')@Matrix.Rotation(R.normal()*.006,4,'Y'); L_.append(o)
                if nm:
                    cu=bpy.data.curves.new('l','FONT'); cu.body=nm; cu.font=fonte; cu.size=.0072 if len(nm)==1 else .0042; cu.resolution_u=2; cu.extrude=.00004; to=bpy.data.objects.new('l',cu); bpy.context.scene.collection.objects.link(to); to.matrix_world=o.matrix_world@Matrix.Translation((-lx/2+.0036,(.0002 if len(nm)==1 else .0012),hz+.00008)); bpy.ops.object.select_all(action='DESELECT'); to.select_set(True); bpy.context.view_layer.objects.active=to; bpy.ops.object.convert(target='MESH'); to=bpy.context.object; to.data.materials.append(lt); L_.append(to)
            x+=w*U
    for t,y in F: linha(t,y,-W/2+.0085)
    for t,y in nav: linha(t,y,.0800)
    for t,y in num: linha(t,y,.1405)
    # cabo que sai de tras e enrola solto
    L_.append(tubo('cabo',[(-.05,.068,.012),(-.05,.085,.011),(-.045,.105,.0022),(-.01,.128,.0022),(.05,.13,.0022),(.085,.108,.0022),(.06,.088,.0050),(.015,.095,.0060),(.01,.125,.0055),(.05,.155,.0022),(.10,.16,.0022)],.0021,(cp,)))
    L_.append(caixa('usb',(.030,.0145,.0075),(cp,),.0015,3,(.114,.16,.0042))); aco,_,_,_,_=M('tec_aco',(.55,.55,.56),.25,1.); L_.append(caixa('usbm',(.012,.012,.0045),(aco,),.0004,2,(.134,.16,.0042)))
    return junta('teclado',L_)
# ---------- 4. monitor
def monitor():
    pl,nt,b,N,L=M('mon_plastico',(.018,.018,.02),.42); relevo(nt,b,ruido(nt,700,2),.00012); L(faixa(nt,ruido(nt,6,9,.7),.42,.68,.3,.58),b.inputs['Roughness'])
    te,nt,b,N,L=M('mon_tela',(.006,.007,.009),.16); d=ruido(nt,5,10,.75); L(faixa(nt,d,.46,.70,.10,.38),b.inputs['Roughness'])
    W,H=.54,.325; L_=[]
    L_.append(caixa('mold',(W,.018,H),(pl,),.0025,3,(0,0,.105+H/2)))
    L_.append(caixa('tela',(W-.016,.0012,H-.026),(te,),.0,1,(0,-.0092,.105+H/2+.004)))
    for a,b_ in (((W,.0035,.017),(0,-.0095,.105+.0085)),): L_.append(caixa('queixo',a,(pl,),.0008,2,b_))
    # costas abauladas
    n,mm=28,18; v=[];f=[]
    for i in range(mm+1):
        for j in range(n+1):
            x=(j/n-.5)*(W-.03); z=(i/mm-.5)*(H-.03); e=max(0,1-(abs(x)/(W*.44))**4)*max(0,1-(abs(z+.03)/(H*.46))**4); v.append((x,.0088+.030*e**.55,z+.105+H/2))
    for i in range(mm):
        for j in range(n): a=i*(n+1)+j; f.append((a,a+n+1,a+n+2,a+1))
    L_.append(ob('costas',v,f,(pl,)))
    for i in range(13): L_.append(caixa('v',(.004,.004,.045),(te,),.0008,2,(-.096+i*.016,.0385,.105+H*.72)))
    # pe
    L_.append(caixa('haste',(.055,.014,.20),(pl,),.004,4,(0,.050,.115))); L_.append(caixa('gola',(.09,.03,.05),(pl,),.006,4,(0,.035,.20)))
    v=[];f=[]; n=48
    for zz,s in ((0,1),(.006,1.0),(.0105,.965),(.012,.90)):
        for i in range(n): a=i*2*np.pi/n; sx=np.sign(math.cos(a))*abs(math.cos(a))**.62; sy=np.sign(math.sin(a))*abs(math.sin(a))**.62; v.append((.125*s*sx,.035+.088*s*sy,zz))
    for k in range(3):
        for i in range(n): f.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    f+=[tuple(range(3*n,4*n)),tuple(range(n-1,-1,-1))]; L_.append(ob('base',v,f,(pl,),ang=30))
    led,_,b,_,_=M('mon_led',(.1,.5,.9),.3); b.inputs['Emission Color'].default_value=(.15,.5,1,1); b.inputs['Emission Strength'].default_value=0; L_.append(caixa('led',(.004,.001,.0016),(led,),0,1,(W*.44,-.0115,.1125)))
    L_.append(tubo('cabo',[(-.03,.03,.17),(-.03,.055,.15),(-.032,.075,.06),(-.04,.13,.004),(-.09,.18,.0035),(-.17,.17,.0035),(-.19,.11,.0035)],.0034,(pl,)))
    return junta('monitor',L_)
# ---------- 5. cadeira de plastico (monobloco, desenho nosso)
def cadeira():
    m,nt,b,N,L=M('cad_plastico',(.80,.79,.75),.42,0,Subsurface_Weight=.12,Subsurface_Radius=(.01,.009,.007),Subsurface_Scale=1.)
    s=ruido(nt,4.5,10,.75); r=ruido(nt,3,9,.75,(26,26,2.2)); z=eixo(nt,2); suj=conta(nt,'ADD',faixa(nt,z,.24,0,.10,.95),faixa(nt,s,.44,.62,0,.75)); suj=conta(nt,'MULTIPLY',suj,faixa(nt,ruido(nt,38,10,.8),.30,.60)); suj=conta(nt,'MINIMUM',suj,.9); c=mistura(nt,suj,(.76,.75,.70),(.24,.195,.145)); risc=ruido(nt,2.2,8,.8,(90,9,60)); c=mistura(nt,faixa(nt,risc,.62,.66,0,.7),c,(.42,.40,.36)); L(c,b.inputs['Base Color']); L(faixa(nt,s,.4,.66,.32,.62),b.inputs['Roughness']); relevo(nt,b,ruido(nt,260,3),.00012); relevo(nt,b,risc,.00025)
    L_=[]; e=.0042
    def folha(fn,nu,nv,furos=None,esp=e):
        v=[fn(i/nu,j/nv) for i in range(nu+1) for j in range(nv+1)]; f=[]
        for i in range(nu):
            for j in range(nv):
                if furos and furos((i+.5)/nu,(j+.5)/nv): continue
                a=i*(nv+1)+j; f.append((a,a+1,a+nv+2,a+nv+1))
        o=ob('fl',v,f,(m,)); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.delete(bm,geom=[q for q in bm.verts if not q.link_faces],context='VERTS'); bm.to_mesh(o.data); bm.free()
        mod(o,'SUBSURF',levels=1,render_levels=1); mod(o,'SOLIDIFY',thickness=esp,offset=0); mod(o,'BEVEL',width=.0011,segments=2,limit_method='ANGLE',angle_limit=math.radians(50)); return o
    S=lambda a,b_,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b_-a))))
    # assento + encosto numa folha so: u de lado, v da frente ate o topo
    def corpo(u,v):
        x=u*2-1
        if v<.46:
            t=v/.46; y=-.215+.40*t; zz=.432-.022*math.sin(math.pi*min(1,t*1.05))*(1-abs(x)**3)-.030*(1-S(0,.13,t))**2-.014*t
            w=.225-.012*t
        else:
            t=(v-.46)/.54; cv=S(0,.20,t); y=.185+.040*cv+.115*t; zz=.418-.012*(1-cv)+.43*t**.94; w=.213+.012*math.sin(math.pi*t)-.055*S(.72,1,t)
            zz-=.035*abs(x)**2.6*S(.75,1,t)
        y-=(.045*abs(x)**2.2)*S(.46,.62,v); borda=S(.86,1,abs(x)); zz-=borda*.020*(1-S(.44,.56,v)); y+=borda*.018*S(.50,.62,v)
        return (x*w,y,zz)
    def furo(u,v):
        x=u*2-1
        if .600<v<.905 and abs(x)<.74: return ((u*44)%4)>=2.6-.0 if False else (int(u*66)%6) in (4,5)
        if .15<v<.36 and abs(x)<.45: return int(u*66)%6 in(4,5) and int(v*60)%5 in(1,2,3)
        return False
    L_.append(folha(corpo,66,60,furo))
    # pernas: canal em L que abre para fora
    for sx in(1,-1):
        for tr in(0,1):
            def perna(u,v,sx=sx,tr=tr):
                a=(u-.5)*math.radians(168); q=.036*(1-.30*v)+.010*(1-S(0,.2,v)); zz=.418*(1-v); cx=sx*(.196+.034*v); cy=(-.186-.030*v) if not tr else (.176+.060*v); ox=sx*math.cos(a)*q; oy=math.sin(a)*q
                k=math.radians(-42 if not tr else 42)*sx; return (cx+ox*math.cos(k)-oy*math.sin(k),cy+ox*math.sin(k)+oy*math.cos(k),zz)
            L_.append(folha(perna,14,18,esp=.0046))
        # braco: sai do encosto, vem para a frente e desce na perna
        def braco(u,v,sx=sx):
            t=v; a=(u-.5); y=.225-.43*S(0,.80,t)-.012*S(.8,1,t); zz=.655-.018*S(0,.5,t)-.225*S(.72,1,t)**1.25; x=.215+.036*math.sin(math.pi*min(1,t*1.12))-.004*S(.8,1,t); larg=.052-.012*S(.72,1,t); cai=abs(a*2)**3*.010
            nx,nz=(1,0); return (sx*(x+a*larg*(1-.25*S(.75,1,t))),y+ (a*0),zz-cai)
        L_.append(folha(braco,10,34,esp=.0052))
    o=junta('cadeira',L_); return o
# ---------- 6. botijao 13 kg
def botijao():
    m,nt,b,N,L=M('bot_tinta',(.10,.19,.33),.42,0,Coat_Weight=.15); q=quina(nt,.006); a=ruido(nt,6,11,.78); f=ruido(nt,40,8,.75); r=ruido(nt,3,9,.8,(40,40,5)); z=eixo(nt,2)
    perda=conta(nt,'ADD',conta(nt,'MULTIPLY',q,.55),conta(nt,'ADD',conta(nt,'MULTIPLY',a,.62),conta(nt,'MULTIPLY',f,.38))); perda=conta(nt,'ADD',perda,faixa(nt,z,.10,0,0,.13)); risc=faixa(nt,r,.67,.70)
    fer=conta(nt,'MAXIMUM',faixa(nt,perda,.605,.622),conta(nt,'MULTIPLY',risc,.8)); prim=faixa(nt,perda,.578,.592)
    az=mistura(nt,faixa(nt,ruido(nt,2.2,8),.35,.7),(.075,.15,.27),(.13,.23,.37)); az=mistura(nt,prim,az,(.24,.10,.07)); ferr=mistura(nt,faixa(nt,f,.42,.6),(.075,.028,.014),(.26,.095,.032)); L(mistura(nt,fer,az,ferr),b.inputs['Base Color']); L(mistura(nt,fer,(.40,.40,.40),(.88,.88,.88)),b.inputs['Roughness']); L(faixa(nt,conta(nt,'SUBTRACT',1.,prim),0,1,0,.15),b.inputs['Coat Weight']); relevo(nt,b,prim,.0006,-1. if False else 1.); relevo(nt,b,conta(nt,'MULTIPLY',fer,f),.0011); relevo(nt,b,ruido(nt,180,3),.00015)
    r_,zb=.180,.030; h=.365; P=[]; ns=.105
    for t in np.linspace(-math.pi/2,0,18): P.append((r_*math.cos(t)**.80 if math.cos(t)>1e-6 else 0,zb+ns+ns*math.sin(t)))
    P+=[(r_,zb+ns+.05),(r_,zb+h/2-.016),(r_*1.0,zb+h/2-.007),(r_*1.018,zb+h/2-.005),(r_*1.024,zb+h/2),(r_*1.018,zb+h/2+.005),(r_,zb+h/2+.007),(r_,zb+h/2+.016),(r_,zb+h-ns-.05)]
    for t in np.linspace(0,math.pi/2,18): P.append((r_*max(0,math.cos(t))**.80,zb+h-ns+ns*math.sin(t)))
    L_=[torno('casco',P,96,(m,),ang=60)]
    # pe e gola, chapa curva de 3 mm com aberturas e borda enrolada
    pe=torno('pe',[(.128,.0),(.134,.0),(.134,.004),(.131,.006),(.131,.056),(.128,.056)],96,(m,),fecha=True); L_.append(pe)
    n,k=160,26; v=[];fa=[]; z0,z1=zb+h-.024,zb+h+.105
    for i in range(n+1):
        a_=math.radians(28)+i/n*math.radians(304)
        for j in range(k+1): t=j/k; rr=.104-.004*t; v.append((rr*math.cos(a_),rr*math.sin(a_),z0+(z1-z0)*t))
    def ab(i,j):
        a_=28+(i+.5)/n*304; t=(j+.5)/k
        for c,w,t0,t1 in ((90,31,.52,.84),(270,31,.52,.84),(180,17,.52,.80)):
            dx=(a_-c)/w; dy=(t-(t0+t1)/2)/((t1-t0)/2)
            if abs(dx)**3.2+abs(dy)**3.2<1: return True
        return False
    for i in range(n):
        for j in range(k):
            if not ab(i,j): p=i*(k+1)+j; fa.append((p,p+k+1,p+k+2,p+1))
    g=ob('gola',v,fa,(m,)); bm=bmesh.new(); bm.from_mesh(g.data); bmesh.ops.delete(bm,geom=[q_ for q_ in bm.verts if not q_.link_faces],context='VERTS')
    for _ in range(3): bmesh.ops.smooth_vert(bm,verts=[q_ for q_ in bm.verts if q_.is_boundary and z0+.02<q_.co.z<z1-.004],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.to_mesh(g.data); bm.free(); mod(g,'SOLIDIFY',thickness=.003,offset=0); mod(g,'BEVEL',width=.0007,segments=2,limit_method='ANGLE'); L_.append(g)
    L_.append(tubo('aro',[(.100*math.cos(a_),.100*math.sin(a_),z1) for a_ in np.linspace(math.radians(28),math.radians(332),40)],.0052,(m,)))
    # solda da gola
    L_.append(tubo('sol',[((.1055+.0012*math.sin(i*2.7))*math.cos(a_),(.1055+.0012*math.sin(i*2.7))*math.sin(a_),z0+.0170+.0008*math.sin(i*1.9)) for i,a_ in enumerate(np.linspace(math.radians(30),math.radians(330),90))],.0028,(m,),6))
    lat,nt,b,N,L=M('bot_latao',(.60,.42,.16),.34,1.); L(mistura(nt,faixa(nt,ruido(nt,60,8,.7),.45,.65),(.62,.43,.16),(.24,.15,.06)),b.inputs['Base Color']); relevo(nt,b,ruido(nt,200,4),.0002)
    zt=zb+h; L_.append(torno('val',[(0,zt-.004),(.021,zt-.004),(.021,zt+.008),(.0155,zt+.010),(.0155,zt+.024),(.0175,zt+.025),(.0175,zt+.028),(.0145,zt+.029),(.0145,zt+.046),(.0125,zt+.048),(.0,zt+.048)],48,(lat,),ang=30))
    lac,nt,b,_,_=M('bot_lacre',(.55,.03,.03),.38,0,Subsurface_Weight=.1); L_.append(torno('lac',[(.0152,zt+.030),(.0172,zt+.030),(.0176,zt+.034),(.0176,zt+.050),(.0165,zt+.0525),(0,zt+.0530)],48,(lac,),ang=35)); L_.append(tubo('aba',[(.017,0,zt+.036),(.026,.002,zt+.036),(.036,.003,zt+.033)],.0016,(lac,),6))
    return junta('botijao',L_)
# ---------- 7. saco de lixo cheio, amarrado
def saco():
    m,nt,b,N,L=M('saco_preto',(.010,.0105,.012),.30,0); a=ruido(nt,7,9,.7); L(faixa(nt,a,.38,.68,.16,.46),b.inputs['Roughness']); v1=ruido(nt,9,7,.62,(1.5,1.5,.42)); relevo(nt,b,v1,.0075,.55); relevo(nt,b,ruido(nt,48,6,.7,(1.4,1.4,.5)),.0011,.7); relevo(nt,b,ruido(nt,400,2),.0001)
    n,k=360,240; v=[];f=[]; H=.50
    off=[(R.uniform(0,6.28),R.integers(9,26),R.uniform(.5,1)) for _ in range(7)]
    cheio=[(Vector((R.normal(),R.normal(),R.normal()*.7)).normalized(),R.uniform(.20,.46),R.uniform(.012,.040)) for _ in range(26)]
    for j in range(k+1):
        t=j/k
        for i in range(n):
            a_=i*2*np.pi/n; 
            if t<.80: s=t/.80; ph=-math.pi/2+s*math.pi*.965; rr=.205*max(0,math.cos(ph))**.74; zz=.17+.185*math.sin(ph)*(1 if ph>0 else .92)
            else: s=(t-.80)/.20; base=.205*math.cos(-math.pi/2+math.pi*.965)**.74; rr=base*(1-.62*min(1,s*3.2))+(.075*max(0,s-.30)**1.15/.7**1.15); zz=.17+.185*math.sin(-math.pi/2+math.pi*.965)+.105*s
            d=Vector((math.cos(a_)*math.cos(ph) if t<.8 else 0,math.sin(a_)*math.cos(ph) if t<.8 else 0,math.sin(ph) if t<.8 else 1)); bol=0
            if t<.8:
                for c,w,h in cheio: bol+=h*math.exp(-((d-c).length/w)**2)
                bol*=max(0,1-(max(0,s-.80)/.2)**1.5)
            up=max(0,(t-.30)/.50) if t<.8 else 1.4; pr=0
            for fo,q,w in off: pr+=w*(abs(math.sin(a_*q/2+fo+1.4*noise.noise(Vector((math.cos(a_),math.sin(a_),t*3+fo)))))-.55)
            rr2=rr+bol+pr*.0046*min(1.4,up)**1.5*(1 if t<.8 else .8+2.6*max(0,s-.3)); rr2+=.010*noise.fractal(Vector((math.cos(a_)*1.6,math.sin(a_)*1.6,zz*7)),1.,2.,3)*(1 if .03<t<.8 else 0)
            zz2=zz+bol*.35*(d.z if t<.8 else 0)+(.012*math.sin(a_*5+2)*max(0,s-.6) if t>=.8 else 0); v.append((max(.0004,rr2)*math.cos(a_)*1.02,max(.0004,rr2)*math.sin(a_)*.95,max(.0015+.002*noise.noise(Vector((math.cos(a_)*4,math.sin(a_)*4,1))),zz2)))
    for j in range(k):
        for i in range(n): p=j*n+i; q=j*n+(i+1)%n; f.append((p,q,q+n,p+n))
    o=ob('saco',v,f,(m,),ang=180); zt=.17+.185*math.sin(-math.pi/2+math.pi*.965)+.030
    am=tubo('no',[(.021*math.cos(a_)*(1+.12*math.sin(3*a_)),.021*math.sin(a_),zt+.004*math.sin(a_*2)) for a_ in np.linspace(0,2*np.pi*2.1,40)],.0052,(m,),8); return junta('saco_de_lixo',[o,am])
TODOS=dict(garrafa_600=lambda:garrafa('garrafa_600',.289,.0365,.0132),garrafa_600_vazia=lambda:garrafa('garrafa_600_vazia',.289,.0365,.0132,False),long_neck=lambda:garrafa('long_neck',.230,.0305,.0130),tijolo=tijolo,teclado=teclado,monitor=monitor,cadeira=cadeira,botijao=botijao,saco_de_lixo=saco)
