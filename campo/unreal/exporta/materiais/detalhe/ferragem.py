# Ferragem de porta de aço de comércio, em metros. python3 ferragem.py exporta ferragem.gltf. Cada peça no seu zero.
# Vertex Color: R polido pela mão, G ferrugem em volta, B tipo do metal (0 aço, 0,5 latão, 1 cromado). UV: 1 = 10 cm
import bpy,bmesh,math,numpy as np,sys,os
FONTE='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; rg=np.random.default_rng(77); smo=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def novo(n,v,f): m=bpy.data.meshes.new(n); m.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); m.update(); o=bpy.data.objects.new(n,m); bpy.context.scene.collection.objects.link(o); return o
def bloco(n,d,loc=(0,0,0),bis=.0008,corte=0,seg=3):
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1.); bmesh.ops.scale(b,vec=d,verts=b.verts); 
    if bis: bmesh.ops.bevel(b,geom=list(b.edges),offset=bis,segments=seg,profile=.5,affect='EDGES')
    if corte: bmesh.ops.subdivide_edges(b,edges=[e for e in b.edges if e.calc_length()>corte],cuts=6,use_grid_fill=True)
    bmesh.ops.translate(b,vec=loc,verts=b.verts); m=bpy.data.meshes.new(n); b.to_mesh(m); o=bpy.data.objects.new(n,m); bpy.context.scene.collection.objects.link(o); return o
def tubo(n,C,r,M=20,tampa=True):      # tubo por uma linha; r número ou lista
    C=np.array(C,float); K=len(C); r=np.broadcast_to(r,(K,)); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); up=np.array([0,0,1.]) if abs(T[0][2])<.9 else np.array([0,1.,0]); V=[]
    N0=np.cross(up,T[0]); N0/=np.linalg.norm(N0)
    for k in range(K): N0=N0-T[k]*N0.dot(T[k]); N0/=np.linalg.norm(N0); B=np.cross(T[k],N0); V+=[C[k]+r[k]*(math.cos(a)*N0+math.sin(a)*B) for a in np.arange(M)/M*6.28319]
    F=[(k*M+i,k*M+(i+1)%M,(k+1)*M+(i+1)%M,(k+1)*M+i) for k in range(K-1) for i in range(M)]
    if tampa: F+=[tuple(range(M))[::-1],tuple(range((K-1)*M,K*M))]
    return novo(n,V,F)
def disco(n,pf,M=40,ex=1.,ez=1.):      # torno virado para -Y (para fora da porta); pf = [(raio, saliência)]
    V=[(R*math.cos(a)*ex,-s,R*math.sin(a)*ez) for R,s in pf for a in np.arange(M)/M*6.28319]; F=[(k*M+i,(k+1)*M+i,(k+1)*M+(i+1)%M,k*M+(i+1)%M) for k in range(len(pf)-1) for i in range(M)]; F.append(tuple(range((len(pf)-1)*M,len(pf)*M))); return novo(n,V,F)
def parafuso(n,x,z,y,R=.0042):      # cabeça redonda com fenda de verdade
    b=disco(n,[(R,0),(R*.97,R*.25),(R*.80,R*.50),(R*.50,R*.66),(R*.2,R*.72)],28); c=bloco('c',(R*2.4,R*.62,R*.30),(0,-R*.72,0),0); c.rotation_euler=(0,rg.random()*3.14,0); m=b.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.object=c; m.solver='EXACT'; aplica(b); bpy.data.objects.remove(c); b.location=(x,-y,z); fixa(b); return b
def aplica(o): dg=bpy.context.evaluated_depsgraph_get(); m=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=m
def fixa(o): bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world.identity()
def solda(n,p0,p1,R=.0030):      # cordão: escama em cima de escama
    p0,p1=np.array(p0,float),np.array(p1,float); L=np.linalg.norm(p1-p0); K=max(4,int(L/(R*.62))); O=[]
    for k in range(K):
        b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=12,v_segments=8,radius=R*rg.uniform(.85,1.15)); m=bpy.data.meshes.new('s'); b.to_mesh(m); o=bpy.data.objects.new('s',m); bpy.context.scene.collection.objects.link(o); d=(p1-p0)/L; o.scale=(.62,.80,1.) if abs(d[0])>.5 else (1.,.80,.62); o.rotation_euler=(rg.normal(0,.15),rg.normal(.25,.15),0); o.location=p0+d*(k+.5)*L/K+rg.normal(0,R*.09,3); fixa(o); O.append(o)
    return une(n,O)
def une(n,O):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in O]; bpy.context.view_layer.objects.active=O[0]; bpy.ops.object.join() if len(O)>1 else None; o=bpy.context.view_layer.objects.active; o.name=o.data.name=n; return o
def pinta(o,f):      # f(P) -> (n,3) polido, ferrugem, tipo
    m=o.data; P=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',P); P=P.reshape(-1,3); c=np.clip(np.concatenate([np.stack(np.broadcast_arrays(np.zeros(len(P)),*f(P))[1:],1),np.ones((len(P),1))],1),0,1); a=m.color_attributes.get('Col') or m.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',c.astype(np.float32).ravel()); return o
def acaba(o,ang=35):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.uv.cube_project(cube_size=.1); bpy.ops.object.mode_set(mode='OBJECT'); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); o.data.set_sharp_from_angle(angle=math.radians(ang)); return o
nz=lambda P,f,s:.5*(np.sin(P[:,0]*f+s)*np.cos(P[:,2]*f*1.3+s*2)+np.sin((P[:,0]+P[:,1]*2+P[:,2])*f*.7+s*3))
def puxador(L=.145,t=.0028):      # chapa dobrada: aba soldada, prateleira, beiço virado onde entram os dedos
    q=[(0,.024),(0,.004),(.0015,.0008),(.005,0),(.030,0),(.0345,.0010),(.0372,.0040),(.0380,.0080),(.0380,.0175),(.0368,.0212),(.0338,.0226),(.0308,.0212),(.0300,.0180)]
    from scipy.interpolate import interp1d; q=np.array(q); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; S=np.unique(np.r_[s,np.linspace(0,s[-1],44)]); Q=interp1d(s,q,axis=0)(S); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); Nn=np.stack([-T[:,1],T[:,0]],1); anel=np.r_[Q+Nn*t/2,(Q-Nn*t/2)[::-1]]; prof=np.r_[Q[:,0],Q[::-1,0]]; M=len(anel); nx=49; V=[]
    for x in np.linspace(-1,1,nx):
        ab=(1-smo(.0,.034,prof)*0); xx=x*(L/2-.010*smo(.012,.038,prof)); am=.0009*math.sin(x*4.+1)+.0005*math.sin(x*11); V+=[(xx[i],-(anel[i,0]+t/2+am*smo(.01,.038,prof[i])),anel[i,1]+am*.6*smo(.01,.03,prof[i])) for i in range(M)]
    F=[(k*M+i,k*M+(i+1)%M,(k+1)*M+(i+1)%M,(k+1)*M+i) for k in range(nx-1) for i in range(M)]+[tuple(range(M)),tuple(range((nx-1)*M,nx*M))[::-1]]; o=novo('puxador',V,F); y=lambda P:-P[:,1]
    pinta(o,lambda P:(smo(.012,.030,y(P))*smo(.072,.050,np.abs(P[:,0])+.004*nz(P,160,1)),smo(.020,.004,y(P)+.004*nz(P,210,2)),0.)); so=une('so',[solda('a',(a,-.0036,.0250),(b,-.0036,.0250)) for a,b in((-.070,-.040),(-.014,.016),(.042,.070))]); pinta(so,lambda P:(0.,.30+.35*nz(P,300,5),0.)); return acaba(une('puxador',[o,so]))
def espelho():      # oval pequeno, miolo e dois parafusos
    M=56; pl=disco('e',[(1.,0),(1.,.0011),(.965,.0020),(.90,.0024),(.42,.0024)],M,.0140,.0250); pinta(pl,lambda P:(smo(.021,.008,np.hypot(P[:,0]*1.4,P[:,2])),smo(.0195,.0262,np.hypot(P[:,0]*1.75,P[:,2])+.0025*nz(P,500,3))*.85,1.))
    ci=disco('m',[(.0086,.002),(.0086,.0052),(.0081,.0058),(.0066,.0059),(.0063,.0055),(.0060,.0055),(.001,.0055)],40); c=[bloco('c',(.0017,.006,.0078),(0,-.0055,-.0002),0),bloco('c',(.0040,.006,.0019),(.0007,-.0055,.0026),0),bloco('c',(.0030,.006,.0015),(-.0006,-.0055,-.0022),0)]
    for q in c: m=ci.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.object=q; m.solver='EXACT'; aplica(ci)
    [bpy.data.objects.remove(q) for q in c]; ris=lambda P:(smo(.0085,.004,np.hypot(P[:,0],P[:,2])),0.,.5); pinta(ci,ris); fu=bloco('f',(.0078,.0012,.0092),(0,-.0022,0),0); pinta(fu,lambda P:(0.,1.,0.)); pp=[pinta(parafuso('p',0,s*.0185,.0022,.0030),lambda P:(.35,.12,1.)) for s in(-1,1)]; return acaba(une('miolo_espelho',[pl,ci,fu]+pp),30)
def ferrolho():      # base fixa e barra que corre em X; furo do cadeado em (0,0,0) da base
    b=bloco('b',(.120,.0028,.040),(0,-.0014,0),.0007,.012); O=[pinta(b,lambda P:(.10,smo(.0100,.0215,np.maximum(np.abs(P[:,2])+.0,np.abs(P[:,0])-.040)+.004*nz(P,190,4))*.9,0.))]
    for x in(-.042,.012,.046): a=np.linspace(0,np.pi,22); C=[(x,-.0028,-.0112)]+[(x,-.0086-.0092*math.sin(q),-.0095*math.cos(q)) for q in a]+[(x,-.0028,.0112)]; k=tubo('g',C,.0021,12); k.data.transform(__import__('mathutils').Matrix.Translation((x,0,0))@__import__('mathutils').Matrix.Diagonal((3.0,1,1,1))@__import__('mathutils').Matrix.Translation((-x,0,0))); pinta(k,lambda P:(smo(.010,.017,-P[:,1])*.7,smo(.010,.003,-P[:,1])*.8,0.)); O.append(k)
    O+=[pinta(parafuso('p',x,z,.0028,.0040),lambda P:(.2,.35,0.)) for x in(-.053,.054) for z in(-.0135,.0135)]; O+=[pinta(solda('s',(-.050,-.0018,s*.0212),(-.022,-.0018,s*.0212),.0026),lambda P:(0.,.45,0.)) for s in(-1,1)]
    al=tubo('al',[(-.016,-.0028-.024*math.sin(q),-.0125-.0065*math.cos(q)) for q in np.linspace(0,np.pi,18)],.0024,12); pinta(al,lambda P:(.6,smo(.010,.004,-P[:,1]),0.)); base=acaba(une('ferrolho_base',O+[al]))
    r=tubo('h',[(-.105,-.0100,0),(-.1035,-.0100,0)]+[(x,-.0100,0) for x in np.linspace(-.100,.108,60)]+[(.1100,-.0100,0),(.1120,-.0100,0)],[.0040,.0058]+[.0062]*60+[.0055,.0035],24); pinta(r,lambda P:(smo(.25,.6,.75+.5*nz(P,60,1)),smo(.090,.108,np.abs(P[:,0]))*.35,1.)); ab=bloco('ab',(.0032,.030,.017),(-.0665,-.0270,0),.0011,.006); pinta(ab,lambda P:(smo(.016,.026,-P[:,1]),smo(.020,.012,-P[:,1])*.6,0.)); s=solda('s',(-.0635,-.0165,-.006),(-.0635,-.0165,.006),.0022); pinta(s,lambda P:(0.,.4,0.)); return base,acaba(une('ferrolho_barra',[r,ab,s]))
def cadeado():      # zero no alto do arco. Marca nossa
    a=np.linspace(0,np.pi,30); R=.0105; C=[(-R,0,-.040),(-R,0,-.020)]+[(-R*math.cos(q),0,-.0135+R*math.sin(q)) for q in a]+[(R,0,-.020),(R,0,-.040)]; h=tubo('h',C,.0032,20); pinta(h,lambda P:(.9,smo(-.0235,-.0290,P[:,2])*.35,1.)); h.name=h.data.name='cadeado_haste'; acaba(h)
    c=bloco('c',(.0400,.0135,.0330),(0,0,-.0455),.0022,.006,4); pinta(c,lambda P:(np.clip(.62+.30*nz(P,120,2),0,1),smo(.0145,.0168,np.abs(P[:,2]+.0455))*.22,.5)); O=[c]
    for s in(-1,1): O.append(pinta(disco_em((s*R,0,-.0290),.0046,.0010),lambda P:(.2,.25,.5)))
    for tx,z,t in(('ASEN',-.0452,.0118),('40 mm',-.0545,.0056)):
        cu=bpy.data.curves.new('t','FONT'); cu.body=tx; cu.font=bpy.data.fonts.load(FONTE,check_existing=True); cu.size=t; cu.align_x='CENTER'; cu.extrude=.00040; cu.bevel_depth=.00006; q=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(q); bpy.context.view_layer.update(); m=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(q); q=bpy.data.objects.new('t',m); bpy.context.scene.collection.objects.link(q); q.rotation_euler=(math.radians(90),0,0); q.location=(0,-.00682,z); fixa(q); O.append(pinta(q,lambda P:(0.,.12,.5)))
    return acaba(une('cadeado_corpo',O),32),h
def disco_em(p,R,s): o=disco('d',[(R,0),(R,s),(R*.7,s*1.3)],24); o.rotation_euler=(math.radians(-90),0,0); o.location=p; fixa(o); return o
def soleira(L=1.,H=.110):      # perfil de baixo: chapa com dobra em cima, pé para dentro
    q=np.array([(.012,H+.006),(.0050,H+.0052),(.0018,H+.0030),(0,H-.001),(0,.012),(.0010,.0085),(.0045,.0070),(.020,.0070)]); V=[(x*L,-(.0205-a),b) for x in np.linspace(0,1,41) for a,b in q]; M=len(q); o=novo('soleira',V,[(k*M+i,k*M+i+1,(k+1)*M+i+1,(k+1)*M+i) for k in range(40) for i in range(M-1)]); u=o.data.uv_layers.new(name='UVMap'); [setattr(u.data[l.index],'uv',(V[l.vertex_index][0],V[l.vertex_index][2])) for l in o.data.loops]; o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); o.data.set_sharp_from_angle(angle=math.radians(50)); return o
if __name__=='__main__' and len(sys.argv)>2 and sys.argv[1]=='exporta':
    bpy.ops.wm.read_factory_settings(use_empty=True); O=[puxador(),espelho(),*ferrolho(),*cadeado(),soleira()]; m=bpy.data.materials.new('metal_mao'); [o.data.materials.append(m) for o in O[:-1]]; p=bpy.data.materials.new('porta_tinta'); O[-1].data.materials.append(p)
    for o in O: o.data.calc_loop_triangles(); print(o.name,len(o.data.loop_triangles),'tri',[round(x*100,1) for x in o.dimensions],'cm')
    bpy.ops.export_scene.gltf(filepath=os.path.abspath(sys.argv[2]),export_format='GLTF_SEPARATE',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_active_vertex_color_when_no_material=True); print('ok')
