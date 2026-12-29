# Poste de concreto de rua: emenda de forma, bolha, lasca com ferro à mostra, cartaz lambe-lambe em camadas, fita de aço, conduíte, plaqueta. 9,2 m, conicidade real
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from base import *
comeca(); CON=mat('concreto',(.23,.222,.205),.78,0,.95,(.045,.041,.034),.45,0,1.3); FER=mat('ferrugem',(.105,.030,.010),.88,0,1.0,(.018,.009,.006),.3,0,1.3,9); INOX=mat('inox',(.52,.52,.53),.26,1,.45,(.12,.09,.07),1); PVC=mat('conduite',(.030,.031,.033),.45,0,.5,(.10,.09,.07),1.2,0,.1); TIN=mat('tinta_preta',(.012,.012,.013),.55,0,.3); FURO=mat('furo',(.035,.031,.026),.95,0,.2,gota=0); FIB=mat('papel_fibra',(.74,.72,.66),.8,0,.3,(.2,.16,.1),.5); COLA=mat('cola_velha',(.40,.37,.30),.55,0,.8,(.14,.11,.08),.8,0,.8); PLA=mat('plaqueta',(.62,.60,.52),.35,.2,.4,(.20,.09,.03),1); LED=mat('led_poste',(.9,.8,.6),.2,0,0,gota=0,luz=((1,.80,.55),6)); ALU=mat('aluminio',(.42,.43,.44),.40,.8,.4,gota=1)
PAP={k:mat('papel_'+k,c,.60,0,.55,(.17,.13,.09),.9,0,.25) for k,c in dict(branco=(.60,.58,.52),amarelo=(.72,.52,.05),rosa=(.70,.15,.28),verde=(.16,.42,.13),azul=(.05,.16,.40)).items()}
H=9.2; R0=.165; R1=.100; raio=lambda z:R0+(R1-R0)*z/H
LASCA=[(-1.75,1.02,.13,.021),(-.75,2.05,.08,.013),(-2.35,.46,.10,.015),(-1.2,.10,.12,.018)]
def pele(a,z,lasca=True):   # superfície do concreto: emenda de forma, degrau, bolha e lasca
    r=raio(z); r+=.0011*noise.noise(V((math.cos(a)*7,math.sin(a)*7,z*5)))+.0005*noise.noise(V((math.cos(a)*40,math.sin(a)*40,z*34)))
    for a0 in(-1.05,-1.05+pi): d=(a-a0+pi)%(2*pi)-pi; r+=.0032*math.exp(-(d/.012)**2)+(.0009 if 0<d<pi else 0)*math.exp(-abs(d)*3)
    for z0 in(1.38,2.76): r+=.0016*math.exp(-((z-z0)/.006)**2)
    for la,lz,lr,lf in LASCA if lasca else ():
        d=(a-la+pi)%(2*pi)-pi; q=math.hypot(d*r*(1.6),(z-lz)*.62)+.022*noise.noise(V((a*9,z*14,la)))+.010*noise.noise(V((a*31,z*44,la)))
        if q<lr*.55: k=min(1,(lr*.55-q)/.009); c=noise.voronoi(V((a*r*85,z*85,la)))[0][0]; r-=lf*k*(.80+.35*noise.noise(V((a*14,z*20,la))))+k*(.0030*noise.noise(V((a*38,z*52,2)))-.0050*max(0,.42-c))
    return r
def passo(a,b,f,g,perto):   # passo f perto do detalhe, g no resto
    o=[a]
    while o[-1]<b-1e-6: o.append(min(b,o[-1]+(f if perto(o[-1]) else g)))
    return o
Z=passo(0,3.2,.0029,.012,lambda z:any(abs(z-q[1])<q[2]*.95+.01 for q in LASCA)); A=passo(-pi,pi,.0029/.155,.05,lambda a:any(abs(a-q[0])<.52 for q in LASCA))[:-1]; na=len(A); nz=len(Z)-1; vs=[];fs=[]
for z in Z:
    for a in A: r=pele(a,z); vs.append(V((math.cos(a)*r,math.sin(a)*r,z)))
for i in range(nz):
    for k in range(na): fs.append((i*na+k,i*na+(k+1)%na,(i+1)*na+(k+1)%na,(i+1)*na+k))
obj('fuste',vs,fs,CON); tubo([(0,0,3.2),(0,0,H)],[raio(3.2),R1],CON,48)
random.seed(3)
for _ in range(240):   # bolha de ar: furinho escuro
    a=random.uniform(-2.9,-.1); z=random.uniform(.12,3.0); r=pele(a,z)+.0002; e=V((math.cos(a),math.sin(a),0)); q=random.choice((.0008,.0011,.0016,.0024)); torno([(0,0),(0,q)],e*r+V((0,0,z)),e,FURO,9)
for la,lz,lr,lf in LASCA[:3]:   # ferro aparecendo no fundo da lasca
    for da in(-.10,.13):
        a=la+da; n=int(lr*2.3/.0022); vs=[];fs=[]; K=12
        for i in range(n+1):
            z=lz-lr*1.15+lr*2.3*i/n; b=a+.05*noise.noise(V((z*9,da,la))); e=raio(z)-lf*.86; c=V((math.cos(b)*e,math.sin(b)*e,z))
            for k in range(K):
                q=2*pi*k/K; w=(i*.0022/.0085+k/K*.9)%1; r=.0041+.0008*(w<.24)*(abs(math.sin(q))>.25)+.0007*noise.noise(V((q*2.2,z*260,a)))+.0004*noise.noise(V((q*6,z*700,a))); vs.append(c+V((math.cos(q)*r,math.sin(q)*r,0)))
        for i in range(n):
            for k in range(K): fs.append((i*K+k,i*K+(k+1)%K,(i+1)*K+(k+1)%K,(i+1)*K+k))
        obj('vergalhao',vs,fs,FER)
    tubo([V((math.cos(la+d)*(raio(lz)-lf*.60),math.sin(la+d)*(raio(lz)-lf*.60),lz+.012+.02*d)) for d in[-.34+.01*i for i in range(69)]],[.0022+.0005*noise.noise(V((i*.7,la,3))) for i in range(69)],FER,10)
# cartazes enrolados no fuste: camadas, rasgo, dobra e canto solto
def corta(vs,fs,f):   # recorta a malha na curva f=0, em vez de tirar quadradinho
    F=[f(*p) for p in vs]; nv=list(vs); nf=[]; meio={}
    def m(i,j):
        k=(min(i,j),max(i,j))
        if k not in meio: t=F[i]/(F[i]-F[j]); meio[k]=len(nv); nv.append((vs[i][0]+(vs[j][0]-vs[i][0])*t,vs[i][1]+(vs[j][1]-vs[i][1])*t))
        return meio[k]
    for q in fs:
        o=[]
        for i,j in zip(q,q[1:]+q[:1]):
            if F[i]>=0: o.append(i)
            if (F[i]>=0)!=(F[j]>=0): o.append(m(i,j))
        if len(o)>2: nf.append(tuple(o))
    return nv,nf
def lambe(a0,z0,l,h,m,linhas,cam=0,rasgo=.0,cor=TIN,solto=.0):
    nx,ny=int(l/.005),int(h/.005); s0=random.random()*60
    def P(u,w,e=0):
        z=z0+w; r=raio(z); a=a0+u/r; b=pele(a,z,False); q=V((a*r,z,0)); r=b+.0006+cam*.0007+.0016*max(0,noise.noise(q*24))+.0012*max(0,noise.noise(q*70))+.0009*max(0,1-abs(noise.noise(q*17+V((3,0,0))))/.05); c=max(0,1-(min(l/2-abs(u),h/2-abs(w)))/.05); r+=solto*c**2*max(0,noise.noise(V((u*13,w*13,s0)))+.25); return V((math.cos(a)*(r+e),math.sin(a)*(r+e),z))
    def tem(u,w):
        d=min(l/2-abs(u),h/2-abs(w)); fino=.05*noise.noise(V((u*150,w*150,s0)))+.022*noise.noise(V((u*420,w*420,s0)))
        return d/.05-.02+fino*.6 if rasgo<=0 else noise.noise(V((u*7,w*9,s0+9)))+.42*noise.noise(V((u*26,w*30,s0)))+fino*2.2-rasgo+.95*min(1,d/.05)
    p=[((i/nx-.5)*l,(j/ny-.5)*h) for i in range(nx+1) for j in range(ny+1)]; g=lambda i,j:i*(ny+1)+j; f=[]
    for i in range(nx):
        for j in range(ny): f+=[(g(i,j),g(i+1,j),g(i+1,j+1)),(g(i,j),g(i+1,j+1),g(i,j+1))]
    pv,pf=corta(p,f,tem); obj('cartaz',[P(*q) for q in pv],pf,m); y=h*.43
    if rasgo>0: bv,bf=corta(p,f,lambda u,w:tem(u,w)+.10); obj('fibra',[P(u,w,-.0003) for u,w in bv],bf,FIB)   # miolo branco do papel aparecendo na beira do rasgo
    for tx,tam in linhas:
        bpy.ops.object.text_add(); q=bpy.context.object; q.data.body=tx; q.data.size=tam; q.data.align_x='CENTER'; q.data.resolution_u=3; q.data.offset=tam*.012; bpy.context.view_layer.update(); lg=q.dimensions.x; bpy.ops.object.convert(target='MESH'); q=bpy.context.object; k=min(1,l*.88/max(lg,1e-6)); y-=tam*k*.80
        bm=bmesh.new(); bm.from_mesh(q.data)
        for eixo in(0,1):   # fatia o texto na mesma malha do papel, para dobrar junto
            c=[v.co[eixo] for v in bm.verts]; z=min(c)
            while z<max(c): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(z,0,0) if eixo==0 else (0,z,0),plane_no=(1,0,0) if eixo==0 else (0,1,0)); z+=.008/k
        bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update(); tv=[(v.co.x*k,y+v.co.y*k) for v in bm.verts]; tf=[tuple(v.index for v in q2.verts) for q2 in bm.faces]; bm.free(); bpy.data.objects.remove(q)
        tv,tf=corta(tv,tf,lambda u,w:min(tem(u,w),.62*noise.noise(V((u*60,w*60,s0+4)))+.34+.25*noise.noise(V((u*230,w*230,s0)))))   # tinta gasta
        obj('letra',[P(u,w,.00025) for u,w in tv],tf,cor); y-=tam*k*.38
lambe(-1.55,1.62,.34,.30,COLA,[],0,.10); lambe(-1.05,1.30,.26,.22,COLA,[],0,.16)
lambe(-1.62,1.63,.30,.40,PAP['branco'],[('FRETE',.095),('E CARRETO',.050),('Seu Almir',.040),('0555-0126',.062),('zona sul e ABC',.028)],1,.02)
lambe(-1.27,1.86,.21,.29,PAP['amarelo'],[('COMPRO',.052),('OURO',.075),('0555-0151',.040)],2,.05,TIN,.03)
lambe(-1.80,1.33,.21,.148,PAP['rosa'],[('AMARRAÇÃO',.032),('volta em 3 dias',.022),('0555-0172',.034)],2,.0)
lambe(-1.42,1.34,.21,.297,PAP['verde'],[('BAILE',.070),('SÁB  23h',.040),('quadra do',.024),('Palmeiral',.034)],3,.12,TIN,.02)
lambe(-2.10,1.98,.15,.21,PAP['azul'],[('ALUGA-SE',.032),('quarto',.030),('0555-0140',.026)],2,.10,PAP['branco'],.03)
# fita de aço, conduíte, plaqueta, luminária
def fita(z,h=.019):
    n=200; vs=[];fs=[]
    for i in range(n+1):
        a=2*pi*i/n; r=pele(a if a<pi else a-2*pi,z,False)+.0004
        for e,w in((.0010,0),(.0024,0),(.0024,h),(.0010,h)): vs.append(V((math.cos(a)*(r+e),math.sin(a)*(r+e),z+w)))
    for i in range(n):
        for k in range(3): fs.append((i*4+k,(i+1)*4+k,(i+1)*4+k+1,i*4+k+1))
    obj('fita',vs,fs,INOX,False)
CA=-.62; tubo([V((math.cos(CA)*(raio(z)+.021),math.sin(CA)*(raio(z)+.021),z)) for z in(0,1,2,3,4.5)],.0165,PVC,20); torno([(-.03,.0205),(.03,.0205)],V((math.cos(CA)*(raio(2.2)+.021),math.sin(CA)*(raio(2.2)+.021),2.2)),(0,0,1),PVC,24)
for z in(.55,1.13,2.42):
    fita(z); a=CA; pts=[V((math.cos(a)*(raio(z)+.021)+math.cos(a+q)*.0185,math.sin(a)*(raio(z)+.021)+math.sin(a+q)*.0185,z+.0095)) for q in[-1.7+.17*i for i in range(21)]]; tubo(pts,.0045,INOX,8); b=-1.36; r=pele(b,z)+.004; caixa((math.cos(b)*r,math.sin(b)*r,z+.0095),(.030,.010,.024),INOX,.002,Matrix.Rotation(b+pi/2,3,'Z'))
b=-1.50; r=raio(2.32)+.003; M=Matrix.Rotation(b+pi/2,3,'Z'); c=V((math.cos(b)*r,math.sin(b)*r,2.32)); caixa(c,(.085,.0025,.13),PLA,.004,M); [parafuso(c+M@V((x,-.0015,z)),M@V((0,-1,0)),.003,INOX) for x in(-.034,.034) for z in(-.056,.056)]
for tx,tam,dz in(('4 0 7 1',.026,.026),('2 2 9',.026,-.012),('LC',.018,-.046)):
    bpy.ops.object.text_add(); q=bpy.context.object; q.data.body=tx; q.data.size=tam; q.data.align_x='CENTER'; q.data.extrude=.0005; bpy.ops.object.convert(target='MESH'); q=bpy.context.object
    for v in q.data.vertices: v.co=c+M@V((v.co.x,-.0018-v.co.z,v.co.y+dz))
    q.data.materials.clear(); q.data.materials.append(TIN); G.append(q)
tubo(curva([(0,-.10,8.5),(0,-.35,8.85),(0,-1.1,9.02),(0,-1.9,9.05)],10),.030,ALU,20); caixa((0,-2.2,9.03),(.26,.62,.07),ALU,.02); caixa((0,-2.22,8.993),(.20,.46,.006),LED,.002); [caixa((0,-1.98-.07*i,9.075),(.20,.012,.03),ALU,.003) for i in range(7)]
o=fim('poste','poste.glb'); ca=o.data.color_attributes['uso']   # ferrugem escorrida e pó escuro no pé, por vértice
nomes=[q.name for q in o.data.materials]; doc=set()
for q in o.data.polygons:
    if nomes[q.material_index]=='concreto': doc.update(q.vertices)
for i in doc:
    p=o.data.vertices[i].co
    if p.z>3.3: continue
    a=math.atan2(p.y,p.x); c=V(ca.data[i].color[:3]); r=p.xy.length; f=0; fundo=raio(p.z)-r
    for la,lz,lr,lf in LASCA:
        d=abs(a-la)*.15; w=lz-p.z
        if fundo>.006 and abs(w)<lr*1.3 and d<.09: f=max(f,.45*max(0,noise.noise(p*70)+.45))
        if w>0: f=max(f,max(0,1-d/(.030+.016*noise.noise(V((p.z*7,la,0)))))*max(0,1-w/.62)*min(1,w/(lr*.5))*(.55+.6*max(0,noise.noise(V((a*38,p.z*1.6,la)))+.25)))
    for z in(.55,1.13,2.42):
        w=z-p.z
        if 0<w<.35: f=max(f,.38*(1-w/.35)*max(0,noise.noise(V((a*24,z,5)))+.05)*2)
    f=min(1,f); c=c*(1-f)+V((c.x*.62,c.y*.27,c.z*.10))*f; ca.data[i].color=(*c,1)
nt=bpy.data.materials['concreto'].node_tree; P=nt.nodes['Principled BSDF']; e=P.inputs['Base Color'].links[0].from_socket; at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='uso'; mm=nt.nodes.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs[0].default_value=1; nt.links.new(e,mm.inputs[6]); nt.links.new(at.outputs[0],mm.inputs[7]); gr=[]
for esc,mi,ma in((420,.62,1.30),(1300,.74,1.22)):
    x=nt.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=esc; x.inputs['Detail'].default_value=2; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],x.inputs['Vector']); q=nt.nodes.new('ShaderNodeMapRange'); q.inputs[1].default_value=.33; q.inputs[2].default_value=.67; q.inputs[3].default_value=mi; q.inputs[4].default_value=ma; nt.links.new(x.outputs[0],q.inputs[0]); gr.append(q.outputs[0])
g1=nt.nodes.new('ShaderNodeMath'); g1.operation='MULTIPLY'; nt.links.new(gr[0],g1.inputs[0]); nt.links.new(gr[1],g1.inputs[1]); mv=nt.nodes.new('ShaderNodeVectorMath'); mv.operation='SCALE'; nt.links.new(mm.outputs[2],mv.inputs[0]); nt.links.new(g1.outputs[0],mv.inputs['Scale']); nt.links.new(mv.outputs[0],P.inputs['Base Color'])
nb=nt.nodes.new('ShaderNodeBump'); nb.inputs['Strength'].default_value=.55; nb.inputs['Distance'].default_value=.0009; nt.links.new(gr[0],nb.inputs['Height']); v=P.inputs['Normal'].links[0].from_socket; nt.links.new(v,nb.inputs['Normal']); nt.links.new(nb.outputs[0],P.inputs['Normal'])
bpy.ops.export_scene.gltf(filepath='poste.glb',export_format='GLB',export_yup=True,use_selection=True)
if len(sys.argv)>1: foto([((-.95,-1.45,1.70),(-.02,0,1.58),46,0),((-.60,-.60,1.10),(-.05,-.10,1.00),45,6)],sys.argv[1],36,900,1100)
