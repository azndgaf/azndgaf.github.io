# as peças da rua: python3 monta_rua.py -- exporta | foto <cena> <saida> <larg> <alt> <amostras> [noite]
import bpy,json,math,sys,os,random
from mathutils import Vector,Matrix
AQ=os.path.abspath('..')+'/';LE=os.path.abspath('../../letras')+'/';T={t['id']:t for t in json.load(open(AQ+'gera/tex.json'))}
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection;MT={}
def lin(h): return [((v/255+.055)/1.055)**2.4 if v>10 else v/255/12.92 for v in(int(h[i:i+2],16) for i in(1,3,5))]
def liso(n,h,r=.5,m=0,e=0):
    if n in MT: return MT[n]
    q=bpy.data.materials.new(n);q.use_nodes=True;b=q.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(h),1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if e: b.inputs['Emission Color'].default_value=(*lin(h),1);b.inputs['Emission Strength'].default_value=e
    MT[n]=q;return q
def arte(id):
    n='M_rc_'+id
    if n in MT: return MT[n]
    q=liso(n,'#ffffff');t=q.node_tree;b=t.nodes['Principled BSDF'];d=AQ+'texturas/T_rc_'+id+'_'
    def im(f,cs):
        i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(d+f,check_existing=True);i.image.colorspace_settings.name=cs;return i
    c=im('cor.'+('png' if T[id]['alfa'] else 'jpg'),'sRGB');t.links.new(c.outputs[0],b.inputs['Base Color'])
    if T[id]['alfa']: t.links.new(c.outputs[1],b.inputs['Alpha'])
    o=t.nodes.new('ShaderNodeSeparateColor');t.links.new(im('orm.jpg','Non-Color').outputs[0],o.inputs[0]);t.links.new(o.outputs[1],b.inputs['Roughness']);t.links.new(o.outputs[2],b.inputs['Metallic'])
    m=t.nodes.new('ShaderNodeNormalMap');t.links.new(im('normal.jpg','Non-Color').outputs[0],m.inputs['Color']);t.links.new(m.outputs[0],b.inputs['Normal'])
    if T[id]['acende']: t.links.new(im('luz.jpg','sRGB').outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=2.2
    return q
AL=lambda:liso('M_rc_aluminio','#A9ADAE',.38,1);GA=lambda:liso('M_rc_galvanizado','#8B9092',.55,1);PR=lambda:liso('M_rc_ferro','#23262A',.6);LAT=lambda:liso('M_rc_lateral','#D8D3C6',.5)
G={} # peça -> objetos
def reg(p,o): G.setdefault(p,[]).append(o);o.name=f'rc_{p}'+('' if len(G[p])==1 else f'_{len(G[p])}');return o
def malha(p,v,f,uv,ms,mi=None,liso_=False):
    me=bpy.data.meshes.new('m');me.from_pydata(v,[],f);u=me.uv_layers.new(name='UVMap')
    for pl in me.polygons:
        for k,l in zip(pl.vertices,pl.loop_indices): u.data[l].uv=uv[k]
        pl.material_index=mi[pl.index] if mi else 0;pl.use_smooth=liso_
    for m in ms: me.materials.append(m)
    me.update();o=bpy.data.objects.new('o',me);C.objects.link(o);return reg(p,o)
def bx(p,x,y,z,w,d,h,m,bev=.003):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(w,d,h);bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
    return reg(p,o)
def face(p,id,y,forma='ret',costas=False,raio=0):
    w,h=[q/1000 for q in T[id]['mm']];s=-1 if costas else 1
    if forma=='disco': P=[(w*.487*math.cos(a),w*.487*math.sin(a)) for a in[i*math.tau/64 for i in range(64)]]
    elif raio: P=[(sx*(w/2-raio)+raio*math.cos(a+k*math.pi/2),sz*(h/2-raio)+raio*math.sin(a+k*math.pi/2)) for k,(sx,sz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))) for a in[i*math.pi/16 for i in range(9)]]
    else: P=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
    return malha(p,[(s*x,y,z) for x,z in P],[tuple(range(len(P)))],[(x/w+.5,z/h+.5) for x,z in P],[arte(id)]),P
def corpo(p,P,y0,y1,m):
    k=len(P);return malha(p,[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P],[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],[(0,0)]*2*k,[m])
def cano(p,A,B,r,m):
    A,B=Vector(A),Vector(B);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(B-A).length,location=(A+B)/2,vertices=20);o=bpy.context.object;o.rotation_euler=(B-A).to_track_quat('Z','Y').to_euler();bpy.ops.object.transform_apply(location=False,rotation=True);o.data.materials.append(m);bpy.ops.object.shade_smooth_by_angle();return reg(p,o)
def moldura(p,w,h,y0,y1,e,m):
    for x,z,a,b in((0,h/2+e/2,w+2*e,e),(0,-h/2-e/2,w+2*e,e),(-w/2-e/2,0,e,h),(w/2+e/2,0,e,h)): bx(p,x,(y0+y1)/2,z,a,abs(y1-y0),b,m,.002)
def tubo(p,L_,y,r,m,ox=0,oz=0):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;c.use_fill_caps=True
    for l in L_:
        s=c.splines.new('POLY');s.points.add(len(l)-1)
        for q,(a,b) in zip(s.points,l): q.co=(a/1000+ox,y,b/1000+oz,1)
    o=bpy.data.objects.new('t',c);C.objects.link(o);me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);me.materials.clear();me.materials.append(m);o=bpy.data.objects.new('t',me);C.objects.link(o)
    for q in me.polygons:q.use_smooth=True
    return reg(p,o)
def letra(p,t,f,alt,x,z,y,fundo,ms,al='LEFT'):
    c=bpy.data.curves.new('l','FONT');c.body=t;c.font=bpy.data.fonts.load(LE+f+'.ttf',check_existing=True);c.align_x=al;c.resolution_u=3;c.size=alt/.70;c.extrude=fundo/2;o=bpy.data.objects.new('l',c);C.objects.link(o);bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);me.materials.clear();[me.materials.append(m) for m in ms]
    for q in me.polygons:q.material_index=0 if q.normal.z>.9 else 1
    me.transform(Matrix.Translation((x,y-fundo/2,z))@Matrix.Rotation(math.pi/2,4,'X'));o=bpy.data.objects.new('l',me);C.objects.link(o);return reg(p,o)
D=lambda id:[q/1000 for q in T[id]['mm']]
# ---- peças. Costas na parede em y=0, frente para -y, pivô no meio da face
def esmalte():
    w,h=D('farmacia');nx,nz=33,9;v=[];uv=[]
    for j in range(nz):
        for i in range(nx): a,b=i/(nx-1),j/(nz-1);v.append((w*(a-.5),-.034-.008*(1-(2*a-1)**4)*(1-(2*b-1)**4),h*(b-.5)));uv.append((a,b))
    malha('farmacia',v,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)],uv,[arte('farmacia')],liso_=True)
    P=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)];corpo('farmacia',P,-.034,0,LAT())
    for s in(-1,0,1): # lâmpada de braço, de 1958 também
        x=s*1.1;cano('farmacia',(x,0,h/2+.10),(x,-.34,h/2+.20),.011,PR());bpy.ops.mesh.primitive_cone_add(radius1=.13,radius2=.035,depth=.12,location=(x,-.38,h/2+.17),vertices=32);o=bpy.context.object;o.rotation_euler=(-.35,0,0);bpy.ops.object.transform_apply(location=False,rotation=True);bpy.ops.object.shade_smooth_by_angle();o.data.materials.append(liso('M_rc_prato','#0B4F6C',.3));reg('farmacia',o)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,location=(x,-.36,h/2+.13),segments=16,ring_count=10);o=bpy.context.object;o.data.materials.append(liso('M_rc_lampada','#FFD9A0',.3,0,14));reg('farmacia',o)
def caixa_luz(p,fd):
    w,h=D(p);face(p,p,-fd+.006);moldura(p,w,h,-fd,0,.035,AL());bx(p,0,-.004,0,w,.008,h,LAT(),0)
def bandeira(p,forma,fd=.09,raio=0):
    w,h=D(p);y=-fd/2
    _,P=face(p,p,-fd/2,forma,raio=raio);face(p,p,fd/2,forma,True,raio);corpo(p,P,-fd/2-.004,fd/2+.004,PR())
    for z in(h*.28,-h*.28): bx(p,-w/2-.10,0,z,.24,.03,.03,PR())
    bx(p,-w/2-.215,0,0,.012,.10,h*.75,PR())
def lona(p,semente):
    w,h=D(p);n=round(w/.52);nx,nz=n*8+1,17;v=[];uv=[];ps=w/n;rn=random.Random(semente);amp=[rn.uniform(.5,1.4) for _ in range(n+1)]
    for j in range(nz):
        for i in range(nx):
            a,b=i/(nx-1),j/(nz-1);k=a*n;sag=math.sin(math.pi*(k%1));am=amp[int(k)] if k<n else 1
            v.append((w*(a-.5)*(1-.004*math.sin(math.pi*b)),-.055-.030*math.sin(math.pi*b)*math.sin(math.pi*a)**.5-.010*math.sin(k*2.3+3*b),h*(b-.5)+(-.016*sag*am if b>.5 else .012*sag*am)*(2*abs(b-.5))**3));uv.append((a,b))
    malha(p,v,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)],uv,[arte(p)],liso_=True)
    moldura(p,w+.02,h+.02,-.06,-.03,.03,GA())
    for x in range(1,round(w/1.5)): bx(p,-w/2+x*w/round(w/1.5),-.045,0,.03,.03,h,GA())
    ab=liso('M_rc_abracadeira','#E9E6DC',.5)
    for i in range(n+1):
        for s in(-1,1):
            if (i*7+s+semente)%11==0: continue # a que arrebentou
            x=min(max(-w/2+i*ps,-w/2+.028),w/2-.028);bx(p,x,-.066,s*(h/2+.004),.006,.030,.075,ab,0)
def tabuas(p,nb,sem):
    w,h=D(p);rn=random.Random(sem);k=h/nb;m=liso('M_rc_topo_madeira','#5b4029',.8)
    for i in range(nb):
        z0=-h/2+i*k+.002;z1=z0+k-.004;a,b=-w/2+rn.uniform(0,.04),w/2-rn.uniform(0,.05);t=rn.uniform(-.004,.004);y=-.045-rn.uniform(0,.006)
        v=[(a,y,z0-t),(b,y,z0+t),(b,y,z1+t),(a,y,z1-t)];malha(p,v,[(0,1,2,3)],[(q[0]/w+.5,(q[2])/h+.5) for q in v],[arte(p)]);corpo(p,[(q[0],q[2]) for q in v],y,y+.024,m)
        for x in(-w*.36,w*.36): cano(p,(x,y-.002,(z0+z1)/2),(x,y+.01,(z0+z1)/2),.006,PR())
    for x in(-w*.36,w*.36): bx(p,x,-.011,0,.06,.022,h*.96,m)
def salao():
    w,h=D('salao');face('salao','salao',-.03);corpo('salao',[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],-.03,0,liso('M_rc_acm_lado','#C49186',.4));ms=[liso('M_rc_vinho','#5A1F2B',.32),liso('M_rc_dourado','#C9A24E',.32,1)]
    x=-.88
    for t,a,g in(('Kelly',.27,0),('&',.27,0),('M',.27,0),('ã',.27,0),('e',.27,-.13)):
        o=letra('salao',t,'playfair-display-700-italic',a,0,0,0,.03,ms);l=[q.co.x for q in o.data.vertices];o.data.transform(Matrix.Translation((x-min(l),-.042,-.03)))
        if g: c=Vector((x,-.05,.16));o.data.transform(Matrix.Translation(c)@Matrix.Rotation(-g,4,'Y')@Matrix.Translation(-c)) # o parafuso de baixo do "e" caiu
        x+=max(l)-min(l)+(.10 if t in('Kelly','&') else .016)
    print('salao',round(x,2))
def acai(): w,h=D('acai');face('acai','acai',-.03);corpo('acai',[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],-.03,0,liso('M_rc_acai_lado','#3b0d47',.4))
def tabac():
    w,h=3.6,.9;pt=liso('M_rc_ripa','#15161A',.62)
    for i in range(12): bx('tabacaria',0,-.014,-h/2+(i+.5)*h/12,w,.028,h/12-.010,pt,.003)
    bx('tabacaria',0,-.002,0,w,.004,h,PR(),0);L=json.load(open(AQ+'tubos_tabacaria.json'));cx=.23;lilas=liso('M_rc_led_lilas','#A98BFF',.3,0,7);mor=liso('M_rc_led_morto','#8d8a99',.45);ag=liso('M_rc_led_agua','#BFF3FF',.3,0,6)
    x=[i for i,l in enumerate(L['letra']) if .74<sum(q[0] for q in l)/len(l)/1000<.90]
    for i,l in enumerate(L['letra']): tubo('tabacaria',[l],-.052,.0065,mor if i in x[:1] else lilas,cx,0)
    tubo('tabacaria',L['nuvem'],-.052,.0065,ag,cx,0)
    letra('tabacaria','TABACARIA','barlow-condensed-700-normal',.085,cx+.15,-.33,-.028,.012,[liso('M_rc_pvc','#F6F1EA',.35)]*2,'CENTER');cano('tabacaria',(1.7,-.03,-.45),(1.7,-.03,-.62),.004,PR())
def pneu(p='pneu',z=0,arte_=True):
    b=liso('M_rc_borracha','#1b1b1c',.82);R=[(.205,-.085),(.23,-.105),(.30,-.112),(.36,-.105),(.392,-.085),(.402,-.05),(.402,.05),(.392,.085),(.36,.105),(.30,.112),(.23,.105),(.205,.085)];n=72;k=len(R);v=[]
    for i in range(n):
        a=i*math.tau/n
        for r,y in R: v.append((r*math.cos(a),y-.112,r*math.sin(a)))
    f=[(i*k+j,i*k+(j+1)%k,((i+1)%n)*k+(j+1)%k,((i+1)%n)*k+j) for i in range(n) for j in range(k)];o=malha(p,v,f,[(0,0)]*len(v),[b],liso_=True)
    for j in range(3): # sulcos
        bpy.ops.mesh.primitive_torus_add(major_radius=.4025,minor_radius=.004,major_segments=72,minor_segments=6,location=(0,-.112+(j-1)*.03,0),rotation=(math.pi/2,0,0));o=bpy.context.object;bpy.ops.object.transform_apply(location=False,rotation=True);o.data.materials.append(PR());reg(p,o)
    # a tinta segue a barriga do pneu
    w=.8;v=[];uv=[];rs=[.225,.25,.275,.30,.325,.35,.378];pf=lambda r:-.2255+ .11*((r-.30)/.1)**2*.13
    for i in range(n+1):
        a=i*math.tau/n
        for r in rs: x,zz=r*math.cos(a),r*math.sin(a);v.append((x,pf(r),zz));uv.append((x/w+.5,zz/w+.5))
    m=len(rs);malha(p,v,[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n) for j in range(m-1)],uv,[arte('pneu')],liso_=True)
def estac():
    w,h=D('estacao');face('estacao','estacao',-.22);corpo('estacao',[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],-.22,0,liso('M_rc_grafite','#23272B',.45));
    bx('estacao',0,-.30,h/2+.03,w,.62,.05,liso('M_rc_grafite','#23272B',.45));bx('estacao',0,-.50,h/2,w-.3,.04,.018,liso('M_rc_led_branco','#F2F6FF',.3,0,9),0)
    for id in('estacao-plataforma','estacao-saida'):
        w,h=D(id);P=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)];face(id,id,-.05);face(id,id,.05,costas=True);corpo(id,P,-.05,.05,liso('M_rc_grafite','#23272B',.45));[cano(id,(s*w*.36,0,h/2),(s*w*.36,0,h/2+.9),.016,GA()) for s in(-1,1)]
esmalte();caixa_luz('padaria',.24);face('barbearia','barbearia',-.0015);bandeira('barbearia-placa','disco');salao();acai();face('acai-vidro','acai-vidro',-.0015);lona('mercadinho',3);bandeira('mercadinho-caixa','ret',.12,.03);tabac();face('tabacaria-aviso','tabacaria-aviso',-.002);tabuas('tatuagem',4,2);lona('bazar',8);face('bar','bar',-.0015);face('bar-porta','bar-porta',-.0015);tabuas('borracharia',3,5);pneu();estac()
bpy.context.view_layer.update()
A=sys.argv[sys.argv.index('--')+1:]
if A[0]=='exporta':
    J=[]
    for p,os_ in G.items():
        bpy.ops.object.select_all(action='DESELECT')
        for o in os_:
            bpy.context.view_layer.objects.active=o
            for m in list(o.modifiers): bpy.ops.object.modifier_apply({'object':o},modifier=m.name) if False else bpy.ops.object.modifier_apply(modifier=m.name)
        for o in os_: o.select_set(True)
        bpy.context.view_layer.objects.active=os_[0]
        if len(os_)>1: bpy.ops.object.join()
        o=bpy.context.view_layer.objects.active;o.name=o.data.name='rc_'+p;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);b=[Vector(q) for q in o.bound_box];mn=[min(q[i] for q in b) for i in range(3)];mx=[max(q[i] for q in b) for i in range(3)]
        J.append(dict(malha=o.name,medida_m=[round(mx[0]-mn[0],3),round(mx[2]-mn[2],3),round(mx[1]-mn[1],3)],tris=sum(len(q.vertices)-2 for q in o.data.polygons)))
    bpy.ops.export_scene.gltf(filepath=AQ+'rua_do_conjunto.gltf',export_format='GLTF_SEPARATE',export_image_format='NONE',export_yup=True,export_lights=False,export_cameras=False)
    g=json.load(open(AQ+'rua_do_conjunto.gltf'));g['images']=[];g['textures']=[];g['samplers']=[{'magFilter':9729,'minFilter':9987,'wrapS':33071,'wrapT':33071}]
    def tx(u): g['images'].append({'uri':'texturas/'+u});g['textures'].append({'source':len(g['images'])-1,'sampler':0});return {'index':len(g['textures'])-1}
    for m in g['materials']:
        i=m['name'][5:]
        if i in T:
            b=f'T_rc_{i}_';o=tx(b+'orm.jpg');m.update(pbrMetallicRoughness=dict(baseColorTexture=tx(b+'cor.'+('png' if T[i]['alfa'] else 'jpg')),metallicRoughnessTexture=o),occlusionTexture=o,normalTexture=tx(b+'normal.jpg'));m.pop('emissiveFactor',None);m.pop('extensions',None)
            if T[i]['alfa']: m['alphaMode']='BLEND'
            else: m.pop('alphaMode',None)
            if T[i]['acende']: m.update(emissiveTexture=tx(b+'luz.jpg'),emissiveFactor=[1,1,1],extensions={'KHR_materials_emissive_strength':{'emissiveStrength':2.2}})
    json.dump(g,open(AQ+'rua_do_conjunto.gltf','w'),ensure_ascii=False,separators=(',',':'));json.dump(J,open('malhas.json','w'));print(len(J),sum(j['tris'] for j in J),[(j['malha'],j['medida_m'],j['tris']) for j in J]);sys.exit()
exec(open('fachadas.py').read())
