# Muro e miúdos do kit. python3 miudos.py -> muro_*.gltf, miudos.gltf
from portoes import *; LET=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../marca/letras')+'/'
def muro(nome,x0,x1,z0,z1,y=0.,e=.14,topo=True,pe=True,passo=.15,mat='muro',bocas=()):   # face para a rua em y-e/2. bocas: (x,z) de onde escorre água
    p=P(nome,(0,0,0),mat); nx=max(1,round((x1-x0)/passo)); nz=max(1,round((z1-z0)/passo)); r=random.Random(int(x0*97)+nx)
    def cor(x,z):
        zp=z-(z0 if not pe else 0); on=.5+.5*math.sin(x*3.7+1.3)*math.sin(x*1.3+.4); ped=max(0,1-zp/(.35+.45*on)) if pe else 0; tp=max(0,1-(z1-z)/(.18+.30*on)) if topo else 0; bo=sum(math.exp(-((x-a)/.09)**2)*(z<b)*math.exp(-(b-z)/.7) for a,b in bocas); q=min(x-x0,x1-x); return(min(1,.12+.75*ped+.35*tp+.25*max(0,1-q/.05)),min(1,.95*ped+.65*tp+.5*bo),min(1,.02+1.*bo))
    for s,yy in((-1,y-e/2),(1,y+e/2)):
        v=[(x0+(x1-x0)*i/nx,yy+s*(0 if i in(0,nx) or j in(0,nz) else .0035*math.sin(i*passo*2.3+x0)*math.sin(j*passo*2.9+.6)),z0+(z1-z0)*j/nz) for i in range(nx+1) for j in range(nz+1)]; f=[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)]; f=f if s<0 else [t[::-1] for t in f]; p.add(v,f,lambda q:cor(q[0],q[2]),[(q[0]/M,q[2]/M) for q in v])
    for x,s in((x0,-1),(x1,1)): v=[(x,y+k*e/2,z0+(z1-z0)*j/nz) for k in(-1,1) for j in range(nz+1)]; f=[(j,nz+1+j,nz+2+j,j+1) for j in range(nz)]; p.add(v,f if s>0 else [t[::-1] for t in f],lambda q:cor(x,q[2]),[(q[1]/M+.3,q[2]/M) for q in v])
    p.add([(x0,y-e/2,z1),(x1,y-e/2,z1),(x1,y+e/2,z1),(x0,y+e/2,z1)],[(0,1,2,3)],(.6,.7,.3)); p.add([(x0,y-e/2,z0),(x1,y-e/2,z0),(x1,y+e/2,z0),(x0,y+e/2,z0)],[(3,2,1,0)],(.2,.3,.6)); return p
def remendo(nome,x,z,w,h,y,seed=1):   # massa por cima: contorno de colher, meio centímetro para fora
    r=random.Random(seed); p=P(nome,(0,0,0),'cimento'); n=16; q=[(x+w/2*math.cos(2*pi*i/n)*r.uniform(.8,1.15)*(1.12 if i%4==2 else 1),z+h/2*math.sin(2*pi*i/n)*r.uniform(.8,1.15)*(1.12 if i%4==2 else 1)) for i in range(n)]; v=[(a,y+.004,b) for a,b in q]+[(x+(a-x)*.93,y-.005,z+(b-z)*.93) for a,b in q]; p.add(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))],(.2,.25,.1)); return p
def pingadeira(nome,x0,x1,z,y=0.,e=.14):   # cimento com pingo, para a água não lamber o muro (e lambe)
    p=P(nome,(0,0,0),'cimento'); s=e/2+.03; pr=[(-s,-.004),(-s,.030),(0,.050),(s,.030),(s,-.004),(s-.02,.004),(-s+.02,.004)]; n=max(1,round((x1-x0)/.4)); v=[(x0+(x1-x0)*i/n,y+a,z+b+.003*math.sin(i*2.1)) for i in range(n+1) for a,b in pr]; p.add(v,[(i*7+k,(i+1)*7+k,(i+1)*7+(k+1)%7,i*7+(k+1)%7)[::-1] for i in range(n) for k in range(7)]+[tuple(range(7)),tuple(range(n*7,n*7+7))[::-1]],(.5,.75,.3)); return p
def carta(x,z,y): p=P('caixa_carta',(x,y,z)); q=y-.045; caixa(p,(x,q,z),(.24,.09,.15),(.3,.2,.4)); p.add([(x-.135,y,z+.075),(x+.135,y,z+.075),(x+.135,y-.10,z+.075),(x-.135,y-.10,z+.075),(x,y,z+.135),(x,y-.105,z+.135)],[(3,2,5),(0,4,1),(0,3,5,4),(1,4,5,2),(0,1,2,3)],(.5,.4,.7)); caixa(p,(x,q-.047,z+.035),(.17,.006,.022),(.95,.1,.9)); redondo(p,(x+.07,q-.045,z-.045),(x+.07,q-.052,z-.045),.010,8,(.8,0,.6)); return p
def relogio(x,z,y):
    p=P('relogio_de_luz',(x,y,z)); caixa(p,(x,y-.07,z),(.30,.14,.40),(.22,.25,.45)); caixa(p,(x,y-.145,z),(.27,.012,.37),(.35,.2,.5)); redondo(p,(x,y-.05,z+.20),(x,y-.05,z+1.25),.019,8,(.3,.3,.5)); redondo(p,(x+.11,y-.150,z-.10),(x+.11,y-.158,z-.10),.010,8,(.9,.1,.6)); v=P('visor_relogio',(x,y,z),'vidro'); caixa(v,(x-.015,y-.1545,z+.06),(.15,.006,.15)); return p,v
def interfone(x,z,y):
    p=P('campainha',(x,y,z),'plastico'); caixa(p,(x,y-.012,z),(.085,.024,.135),(.1,.35,.2)); [caixa(p,(x,y-.025,z+.045-.010*k),(.045,.003,.0035),(.1,1.,.2)) for k in range(4)]; redondo(p,(x,y-.024,z-.030),(x,y-.031,z-.030),.015,12,(.1,.9,.1)); return p
def luminaria(x,z,y):   # tartaruga de vidro com grade
    p=P('luminaria',(x,y,z)); redondo(p,(x,y,z),(x,y-.030,z),.105,16,(.4,.3,.7)); v=P('luminaria_vidro',(x,y,z),'aceso'); n=14; an=[(.092,-.030),(.085,-.060),(.055,-.085),(0,-.095)]; vs=[(x+r*math.cos(2*pi*i/n),y+d,z+r*math.sin(2*pi*i/n)) for r,d in an[:3] for i in range(n)]+[(x,y-.095,z)]; v.add(vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(2) for i in range(n)]+[(2*n+i,2*n+(i+1)%n,3*n) for i in range(n)],sm=True)
    for a in(0,pi/2): pt=[(x+r*math.cos(a),y+d-.008,z+r*math.sin(a)) for r,d in((-.098,-.022),(-.088,-.062),(-.055,-.090),(0,-.099),(.055,-.090),(.088,-.062),(.098,-.022))]; [redondo(p,a_,b_,.004,5,(.6,.2,.4),False) for a_,b_ in zip(pt,pt[1:])]
    return p,v
def lixeira(x,y,z=0.):   # cesto de vergalhão num cano chumbado na calçada
    p=P('lixeira',(x,y,z)); redondo(p,(x,y,z),(x,y,z+1.02),.021,8,(.75,.5,.4)); h0,h1=z+1.0,z+1.27; Q=lambda k,h:[(x+a*k,y+b*k*.7,h) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; A,B=Q(.15,h0),Q(.27,h1)
    for R in(A,B): [redondo(p,R[i],R[(i+1)%4],.006,5,(.7,.2,.6),False) for i in range(4)]
    for i in range(4):
        for t in np.linspace(0,1,6)[:-1]: a=[A[i][q]*(1-t)+A[(i+1)%4][q]*t for q in range(3)]; b=[B[i][q]*(1-t)+B[(i+1)%4][q]*t for q in range(3)]; redondo(p,a,b,.004,4,(.5,.2,.5),False)
    [redondo(p,(A[0][0]*(1-t)+A[1][0]*t,A[0][1],h0),(A[3][0]*(1-t)+A[2][0]*t,A[3][1],h0),.004,4,(.6,.4,.5),False) for t in(.2,.4,.6,.8)]; return p
def numero(txt,x,z,y,h=.13,giros=(0,4,-7),fonte='archivo-black-400-normal'):   # algarismo solto, parafusado um a um: nunca fica reto
    p=P('numero',(x,y,z),'cromado'); f=next(q for q in sorted(os.listdir(LET)) if q.startswith(fonte)); F=bpy.data.fonts.load(LET+f,check_existing=True); cx_=x
    for i,ch in enumerate(txt):
        cu=bpy.data.curves.new('n','FONT'); cu.body=ch; cu.font=F; cu.size=h/.70; cu.extrude=.004; cu.resolution_u=2; o=bpy.data.objects.new('n',cu); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=o.evaluated_get(dg).to_mesh(); a=math.radians(giros[i%len(giros)]); vs=[]; larg=max(v.co.x for v in me.vertices)
        for v in me.vertices: u,w=v.co.x-larg/2,v.co.y-h/2; vs.append((cx_+larg/2+u*math.cos(a)-w*math.sin(a),y-.008-v.co.z,z+u*math.sin(a)+w*math.cos(a)))
        p.add(vs,[tuple(t.vertices) for t in me.polygons],(.3,.3,.3)); o.evaluated_get(dg).to_mesh_clear(); bpy.data.objects.remove(o); cx_+=larg+.022
    return p
FIXO.update(vidro=dict(cor='#20262a',velha='#20262a',idade=0.,metal=0.,limo=.3,lustro=.10),cimento=dict(cor='#98917f',velha='#98917f',idade=.0,metal=0.,limo=1.,lustro=.86)); SUPM=dict(muro='reboco',cimento='concreto',vidro='vidro_comum',aceso='vidro_comum',ferro='chapa_fina',cromado='aco',plastico='plastico')
def faz(p):
    me=bpy.data.meshes.new(p.n); me.from_pydata([tuple(q-p.piv) for q in p.v],[],p.f); u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',[x for t in p.uv for q in t for x in q]); c=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c.data.foreach_set('color',[x for q in p.c for x in(*q,1.)]); me.polygons.foreach_set('use_smooth',p.sm); me.update(); o=bpy.data.objects.new(p.n,me); bpy.context.scene.collection.objects.link(o); o.location=p.piv; o['mat']=p.mat; o['superficie']=SUPM[p.mat]; return o
def mat_muro(nome,cor,velha,idade,limo=.8,camada=.03,base='reboco',cru=False):   # o mesmo mestre do ferro: a "ferrugem" vira o reboco nu, a normal vira a do muro
    m=material(nome,cor,velha,idade,0.,limo,.82,camada,False); T=m.node_tree
    for n in T.nodes:
        if n.type=='TEX_IMAGE' and 'ferrugem' in n.image.name: n.image=bpy.data.images.load(O+f'T_kit_muro_{base}.jpg',check_existing=True); n.image.colorspace_settings.name='sRGB'
        elif n.type=='TEX_IMAGE' and '_normal' in n.image.name: n.image=bpy.data.images.load(O+f'T_kit_muro_{base}_normal.jpg',check_existing=True); n.image.colorspace_settings.name='Non-Color'
        elif n.type=='BUMP': n.inputs['Distance'].default_value=.0016
    if cru: q=[n for n in T.nodes if n.type=='MAP_RANGE'][0]; q.inputs[1].default_value=-5; q.inputs[2].default_value=-4   # sem tinta: a parede é a própria textura
    return m
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); J=json.load(open(O+'portoes.json')); J['muro']={}; J['miudos']={}
    def sai(arq,ps,box):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; t={}
        for p in ps:
            o=faz(p); m=bpy.data.materials.new('MI_kit_'+p.mat); m.use_nodes=True; o.data.materials.append(m); t[p.n]=sum(len(f)-2 for f in p.f)
            if p.n in box: v=np.array([q.co for q in o.data.vertices]); a,c=v.min(0),v.max(0); me=bpy.data.meshes.new('u'); me.from_pydata([tuple(float((a,c)[(j>>s)&1][s]) for s in range(3)) for j in range(8)],[],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]); u=bpy.data.objects.new('UCX_'+p.n+'_00',me); bpy.context.scene.collection.objects.link(u); u.location=o.location; u['superficie']=o['superficie']
        bpy.ops.export_scene.gltf(filepath=O+arq+'.gltf',export_format='GLTF_SEPARATE',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_extras=True,export_animations=False); return t
    J['muro']['pilar']=dict(medida='0,55 x 2,60',tri=sai('pilar',[muro('pilar',0,.55,0,2.6)],('pilar',))); J['muro']['muro_1m50']=dict(medida='1,50 x 2,10 com pingadeira',tri=sai('muro_1m50',[muro('muro',0,1.5,0,2.1),pingadeira('pingadeira',0,1.5,2.1)],('muro',))); J['muro']['verga']=dict(medida='3,15 x 0,60, vai em cima do vão',tri=sai('verga',[muro('verga',0,3.15,0,.6,pe=False)],('verga',)))
    J['miudos']=sai('miudos',[carta(0,0,0),*relogio(.6,0,0),interfone(1.1,0,0),*luminaria(1.5,0,0),lixeira(2.2,-.4,-1.),numero('47',2.8,0,0)],('caixa_carta','relogio_de_luz','lixeira')); json.dump(J,open(O+'portoes.json','w'),indent=1,ensure_ascii=False); print(J['muro'],J['miudos'])
