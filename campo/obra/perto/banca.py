# Banca de jornal fechada, de noite: chapa pintada com friso e pancada, duas portas de enrolar (uma presa torta, luz fria na fresta), vitrine de revista na lateral atrás do plástico, adesivo, cadeado, maço de jornal na porta. 2,6 x 1,7 x 2,5 m
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); from base import *
comeca(); AZ=mat('chapa_azul',(.040,.098,.128),.40,.0,.80,(.10,.085,.062),.55,.0,.35,1.2); POR=mat('porta_enrolar',(.25,.27,.265),.44,.25,.95,(.075,.045,.025),.6,0,.25,1.1); GAL=mat('galvanizado',(.44,.45,.46),.42,1,.7,(.16,.10,.06),1,0,.1,1.4); FER=mat('ferrugem',(.105,.030,.010),.88,0,1.0,(.018,.009,.006),.3,0,1.3,9); PRI=mat('fundo_tinta',(.33,.31,.28),.6,0,.7,(.16,.09,.05),.6,0,.2,3); PR=mat('borracha',(.012,.012,.013),.6,0,.4,gota=.5); LAT=mat('latao',(.52,.36,.12),.30,1,.55,(.07,.05,.03),.7); INOX=mat('inox',(.55,.55,.56),.24,1,.4,(.12,.09,.07),1); BRA=mat('letra_branca',(.70,.68,.61),.45,0,.75,(.16,.14,.10),.8); FUNDO=mat('fundo_vitrine',(.21,.17,.12),.8,0,.6,gota=0); LUZ=mat('luz_fresta',(.8,.9,1),.3,0,0,gota=0,luz=((.72,.88,1),9)); DEN=mat('dentro',(.30,.31,.31),.6,0,.3,gota=0); BAR=mat('barbante',(.50,.40,.24),.9,0,.4,(.12,.09,.05),0,0,.5); PAP=mat('papel_jornal',(.50,.48,.42),.9,0,.35,(.25,.21,.15),0,0,.3); PLA=mat('plaqueta',(.62,.60,.52),.35,.2,.4,(.20,.09,.03),1); PVC=mat('conduite',(.16,.16,.155),.5,0,.8,(.05,.045,.035),1)
def impresso(n,r,coat=0,gota=0):
    a=mat(n,(1,1,1),r,0,0,gota=gota,coat=coat); t=a.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(AQ+'/arte/banca_impresso.jpg',check_existing=True); u=t.nodes.new('ShaderNodeUVMap'); u.uv_map='arte'; t.links.new(u.outputs[0],i.inputs[0]); t.links.new(i.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return a
REV=impresso('revista',.32,.35); JOR=impresso('jornal',.85); ADE=impresso('adesivo',.36,.25,.5)
PLS=bpy.data.materials.new('plastico_vitrine'); PLS.use_nodes=True; q=PLS.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(.86,.88,.84,1); q.inputs['Roughness'].default_value=.10; q.inputs['Alpha'].default_value=.065; q.inputs['Specular IOR Level'].default_value=.8; PLS.surface_render_method='BLENDED'
W2,D2=1.30,.85; Z1=2.42; L=lambda a,b,t:a+(b-a)*t; sua=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def cel(i): return ((i%4)*.25,1-(i//4+1)*700/2048,.25,700/2048)          # capa
JN=lambda i:(i*.25,0,.25,648/2048); AD=lambda i:(.5+(i%4)*.125,1-(1400+(i//4+1)*216)/2048,.125,216/2048)
def comuv(o,uvs):
    l=o.data.uv_layers.new(name='metros'); l=o.data.uv_layers.new(name='arte')
    for i,q in enumerate(o.data.loops): l.data[i].uv=uvs[q.vertex_index]
def corta(vs,fs,f):
    F=[f(*p) for p in vs]; nv=list(vs); nf=[]; me={}
    def m(i,j):
        k=(min(i,j),max(i,j))
        if k not in me: t=F[i]/(F[i]-F[j]); me[k]=len(nv); nv.append(tuple(a+(b-a)*t for a,b in zip(vs[i],vs[j])))
        return me[k]
    for q in fs:
        o=[]
        for i,j in zip(q,q[1:]+q[:1]):
            if F[i]>=0: o.append(i)
            if (F[i]>=0)!=(F[j]>=0): o.append(m(i,j))
        if len(o)>2: nf.append(tuple(o))
    return nv,nf
def grade(l,h,nx,ny,tri=True):
    p=[((i/nx-.5)*l,(j/ny-.5)*h) for i in range(nx+1) for j in range(ny+1)]; g=lambda i,j:i*(ny+1)+j; f=[]
    for i in range(nx):
        for j in range(ny): f+=[(g(i,j),g(i+1,j),g(i+1,j+1)),(g(i,j),g(i+1,j+1),g(i,j+1))] if tri else [(g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1))]
    return p,f
# chapa: friso prensado a cada 21 cm, pancada, ondinha de chapa fina
PANC=[(-1,-.42,.55,.17,.020),(-1,.52,.38,.12,.016),(1,.1,.8,.22,.024),(-1,.62,1.95,.10,.010),(0,-.2,1.1,.25,.022)]
def relevo(l,u,z):   # l: -1 lateral da vitrine, 1 a outra, 0 fundo
    t=(u/.21+.5)%1-.5; r=.0062*(1-sua((abs(t)-.055)/.045))*sua((z-.17)/.03)*sua((2.30-z)/.03); r+=.0022*noise.noise(V((u*2.3,z*2.1,l*5)))+.0007*noise.noise(V((u*11,z*9,l*5)))
    for s,a,b,q,f in PANC:
        if s==l: d=math.hypot(u-a,(z-b)*.8)/q; r-=f*max(0,1-d*d)**2*(1+.25*noise.noise(V((u*16,z*16,3))))
    return r
def S(l,u,z,e=0):
    r=relevo(l,u,z)+e; return V((-W2-r,-u,z)) if l==-1 else V((W2+r,u,z)) if l==1 else V((-u,D2+r,z))
NU=lambda l,c:int(c/(.0125 if l==-1 else .021))
def Sg(l,u,z,e=0):   # a mesma chapa como a malha a desenha: o que é colado não afunda no friso
    c=2*D2-.06 if l else 2*W2-.06; n=NU(l,c); a=max(0,min(n-1e-6,(u/c+.5)*n)); b=max(0,min(42-1e-6,(z-.12)/(Z1-.12)*42)); i,j=int(a),int(b); a-=i; b-=j; g=lambda i,j:relevo(l,(i/n-.5)*c,.12+(Z1-.12)*j/42); r=(g(i,j)*(1-a)+g(i+1,j)*a)*(1-b)+(g(i,j+1)*(1-a)+g(i+1,j+1)*a)*b+e+.0005; return V((-W2-r,-u,z)) if l==-1 else V((W2+r,u,z)) if l==1 else V((-u,D2+r,z))
def parede(l,c,fura=None):
    nu=NU(l,c); xs=[(i/nu-.5)*c for i in range(nu+1)]; zs=[.12+(Z1-.12)*j/42 for j in range(43)]; p=[(x,z) for x in xs for z in zs]; f=[]
    for i in range(nu):
        for j in range(42): a=i*43+j; f.append((a,a+43,a+44,a+1))
    obj('chapa',[S(l,*q) for q in p],f,AZ)
parede(-1,2*D2-.06); parede(1,2*D2-.06); parede(0,2*W2-.06)
for x in(-1,1):
    for y in(-1,1): caixa((x*(W2-.012),y*(D2-.012),(Z1+.06)/2),(.062,.062,Z1-.06),AZ,.006)
def cordao(a,b,r,m=AZ):   # solda: escama por escama
    a,b=V(a),V(b); n=int((b-a).length/.0045); tubo([a.lerp(b,i/n) for i in range(n+1)],[r*(1+.22*math.sin(i*2.1)+.25*noise.noise(V((i*.31,r*99,a.x)))) for i in range(n+1)],m,6)
for z in(.115,): 
    for l,c in((-1,2*D2),(1,2*D2),(0,2*W2)): caixa(S(l,0,z-.045,.004),(c+.03,.03,.10) if l==0 else (.03,c+.03,.10),AZ,.004)
[cordao((x*(W2+.018),y*(D2-.05),.17),(x*(W2+.018),y*(D2-.05),.62),.0032) for x in(-1,) for y in(-1,1)]
for l,c in((-1,D2),(1,D2)):   # rebite nas bordas da chapa
    for z in[.24+.19*i for i in range(12)]:
        for u in(-c+.062,c-.062): p=S(l,u,z); torno([(0,.0052),(.0012,.0050),(.0024,.0032),(.0028,0)],p,(l,0,0),GAL,10)
for x in(-1.2,1.2):
    for y in(-.74,.74): torno([(0,.055),(.008,.055),(.010,.02),(.065,.02)],(x,y,0),(0,0,1),GAL,24)
# telhado de chapa com aba e pingadeira
caixa((0,-.03,Z1+.035),(2*W2+.24,2*D2+.30,.028),AZ,.006); ab=[(-W2-.12,-D2-.18),(W2+.12,-D2-.18),(W2+.12,D2+.12),(-W2-.12,D2+.12)]
for i in range(4): a,b=ab[i],ab[(i+1)%4]; tubo([(a[0],a[1],Z1+.012),(b[0],b[1],Z1+.012)],.011,AZ,12)
# caixa da porta, com letreiro pintado direto na chapa
YF=-D2; CX0=2.045; caixa((0,YF+.05,(CX0+Z1)/2),(2*W2-.05,.24,Z1-CX0-.004),AZ,.008); caixa((0,YF-.072,CX0+.006),(2*W2-.05,.014,.020),GAL,.003); [parafuso((x,YF-.0705,z),(0,-1,0),.0048,GAL) for x in[-1.2+.3*i for i in range(9)] for z in(CX0+.032,Z1-.03)]
def pinta(tx,c,tam,m,P,larg,fonte=None,s0=3,gasto=.40,passo=.012,esp=1.0):   # letra pintada: falha de tinta e borda de pincel
    bpy.ops.object.text_add(); o=bpy.context.object; o.data.body=tx; o.data.size=tam; o.data.align_x='CENTER'; o.data.align_y='CENTER'; o.data.resolution_u=8; o.data.space_character=esp
    if fonte: o.data.font=bpy.data.fonts.load(fonte,check_existing=True)
    bpy.context.view_layer.update(); lg=o.dimensions.x; bpy.ops.object.convert(target='MESH'); o=bpy.context.object; k=min(1,larg/max(lg,1e-6)); bm=bmesh.new(); bm.from_mesh(o.data)
    for ex in(0,1):
        a=[v.co[ex] for v in bm.verts]; z=min(a)
        while z<max(a): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(z,0,0) if ex==0 else (0,z,0),plane_no=(1,0,0) if ex==0 else (0,1,0)); z+=passo/k
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update(); tv=[(v.co.x*k+c[0],v.co.y*k+c[1]) for v in bm.verts]; tf=[tuple(v.index for v in t.verts) for t in bm.faces]; bm.free(); bpy.data.objects.remove(o); q=1/max(passo,.004)*.16
    tv,tf=corta(tv,tf,lambda u,w:gasto+.72*noise.noise(V((u*q*1.6,w*q*1.6,s0)))+.42*noise.noise(V((u*q*6,w*q*6,s0)))); obj('letra',[P(u,w) for u,w in tv],tf,m)
FT=AQ+'/../../marca/letras/'; FT=FT if os.path.isdir(FT) else AQ+'/../../marca/fonte/'; ach=lambda n:next((os.path.join(r,f) for r,_,fs in os.walk(AQ+'/../../marca') for f in fs if f.startswith(n) and f.endswith('.ttf')),None)
CAB=lambda u,w,e=.0004:V((u,YF-.0702-e,w)); FAI=mat('faixa_amarela',(.62,.37,.030),.45,0,.7,(.14,.10,.05),.8)
p,f=grade(2.44,.215,170,15); p,f=corta(p,f,lambda u,w:.36+.7*noise.noise(V((u*7,w*7,1)))+.45*noise.noise(V((u*34,w*34,1)))+.25*noise.noise(V((u*90,w*90,1)))-max(0,.35-min(1.22-abs(u),.1075-abs(w))/.02)); obj('faixa',[CAB(u,w+2.235,.0003) for u,w in p],f,FAI); AZE=mat('letra_azul',(.018,.045,.085),.45,0,.5,(.10,.08,.05),.8); pinta('JORNAIS  REVISTAS',(0,2.236),.245,AZE,lambda u,w:CAB(u,w,.0007),2.22,ach('anton') or ach('oswald-700'),7,.56,.014,1.45)
# portas de enrolar
TI=2.04; Z0=.150
def lam(z): t=(z/.075)%1; return .013*math.sin(pi*min(1,t/.80))**.7 if t<.80 else -.006*math.sin(pi*(t-.80)/.20)
PP=[(-.72,.62,.26,.030),(-.35,1.35,.17,.012),(.80,.95,.22,.022),(.38,.42,.12,.014)]
def torta(x): return 0 if x<0 else .034+.050*sua((x-.1)/1.05)     # a da direita emperrou torta
def F(x,z,e=0):   # frente da porta
    r=lam(z-torta(x))+.0016*noise.noise(V((x*2.6,z*3,4)))
    for a,b,q,k in PP: d=math.hypot(x-a,(z-b)*.85)/q; r-=k*max(0,1-d*d)**2
    return V((x,YF+.052-r-e,z))
fases=[0,.12,.28,.46,.64,.80,.90]
for sx,x0,x1 in((-1,-1.205,-.045),(1,.045,1.205)):
    nx=34; Zs=[]; k=int((TI-Z0)/.075)+1
    for i in range(k):
        for t in fases: Zs.append((i+t)*.075)
    vs=[];fs=[]; ny=len(Zs)
    for i in range(nx+1):
        x=L(x0,x1,i/nx)
        for q in Zs: z=min(TI+.03,Z0+.045+torta(x)+q); vs.append(F(x,z))
    for v in vs: pass
    for i in range(nx):
        for j in range(ny-1): a=i*ny+j; fs.append((a,a+ny,a+ny+1,a+1))
    PORTA=obj('porta',vs,fs,POR)
    b=[(x,Z0+torta(x)) for x in(L(x0,x1,i/14) for i in range(15))]; pf=[(-.016,.046),(-.021,.043),(-.021,.004),(-.018,.0),(.016,0),(.020,.004),(.020,.043),(.016,.046)]; vs=[V((x,YF+.052+y,z+h)) for x,z in b for y,h in pf]; fs=[(i*8+k,(i+1)*8+k,(i+1)*8+(k+1)%8,i*8+(k+1)%8) for i in range(14) for k in range(8)]+[tuple(range(8)),tuple(range(14*8,15*8))[::-1]]; obj('soleira',vs,fs,GAL,False)
    tubo([V((x,YF+.052,z-.004+.0015*noise.noise(V((x*20,0,1))))) for x,z in b],.0085,PR,8)
    for q in(x0-.012,x1+.012): caixa((q,YF+.045,(Z0+TI)/2),(.034,.085,TI-Z0+.03),GAL,.003)
    xm=(x0+x1)/2; zm=Z0+torta(xm)+.024; M=Matrix.Rotation(-math.atan2(torta(xm+.1)-torta(xm-.1),.2),3,'Y'); y=YF+.052-.021; tubo(curva([(xm-.33,y,zm),(xm-.33,y-.028,zm),(xm-.315,y-.034,zm),(xm-.225,y-.034,zm),(xm-.21,y-.028,zm),(xm-.21,y,zm)],6),.0055,GAL,10)
caixa((0,YF-.012,(CX0+.12)/2),(.062,.05,CX0-.12),AZ,.005)
# soleira, piso e luz por dentro
caixa((0,YF+.04,.132),(2*W2-.05,.13,.024),GAL,.004); caixa((0,0,.10),(2*W2-.08,2*D2-.1,.03),DEN,.002); caixa((0,.10,.60),(2.40,.01,.90),DEN,.002); caixa((.62,.02,.42),(1.05,.05,.03),LUZ,.004); caixa((-.62,.02,.42),(1.05,.05,.03),LUZ,.004); caixa((.62,-.40,.20),(1.08,.02,.13),LUZ,.004); caixa((-.62,-.40,.20),(1.08,.02,.13),LUZ,.004)
# cadeado
def cadeado(c,esc=1,vira=0):
    c=V(c); R=Matrix.Rotation(vira,3,'Y'); P=lambda x,y,z:c+R@V((x,y,z))*esc; n=36; per=[]
    for i in range(n): a=2*pi*i/n; x,z=math.cos(a),math.sin(a); r=(abs(x)**5+abs(z)**5)**(-1/5); per.append((x*r*.024,z*r*.020))
    pr=[(-.0105,.90),(-.0118,.93),(-.0125,.965),(-.0125,.985),(-.0110,1),(.0110,1),(.0125,.985),(.0125,.95),(.0105,.90)]; vs=[P(x*k,y,z*k) for y,k in pr for x,z in per]; fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(8) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(8*n,9*n))]; obj('cadeado',vs,fs,LAT)
    tubo([P(*q) for q in curva([(-.0145,0,.012),(-.0145,0,.030),(-.0130,0,.041),(-.0075,0,.0485),(0,0,.0505),(.0075,0,.0485),(.0130,0,.041),(.0145,0,.030),(.0145,0,.012)],5)],.0042*esc,INOX,14); torno([(0,.0062),(.0006,.0062),(.0007,.0050),(-.002,.0048)],P(0,-.0125,-.006),(0,-1,0),INOX,24); caixa(P(0,-.0128,-.006),(.0016,.002,.0075),PR,.0002)
    pinta('PAU-A-PIQUE',(0,.0085),.0062,PR,lambda u,w:P(u,-.0127,w),.034,ach('oswald-700'),2,.55,.002)
xm=-.625; y=YF+.052-.021; caixa((xm,y-.004,Z0+.030),(.052,.006,.050),GAL,.002); caixa((xm,(y+YF-.062)/2,Z0+.004),(.046,y-YF+.062,.006),GAL,.002); [parafuso((xm+a,y-.007,Z0+.045),(0,-1,0),.004,GAL) for a in(-.017,.017)]
tubo([(xm+.016*math.cos(a),YF-.044,Z0+.006+.017*math.sin(a)) for a in[pi*i/14 for i in range(15)]],.0045,GAL,10); cadeado((xm+.002,YF-.046,Z0-.026),1.05,.10)
# descascado: a borda clara do fundo e a ferrugem no meio
def descasca(P,c,l,h,s,co=.0):
    nx,ny=max(6,int(l/.0045)),max(6,int(h/.0045)); nx,ny=min(nx,34),min(ny,34); f0=lambda u,w:.50-math.hypot(u/l,w/h)*1.35+.42*noise.noise(V((u*24,w*24,s)))+.24*noise.noise(V((u*70,w*70,s)))+.10*noise.noise(V((u*210,w*210,s))); p,f=grade(l,h,nx,ny)
    for m,k,e in((PRI,0,.00025),(FER,.10,.0005)):
        a,b=corta(p,f,lambda u,w:f0(u,w)-k); b and obj('lasca',[P(c[0]+u,c[1]+w,e) for u,w in a],b,m)
random.seed(12)
for _ in range(34):
    l=random.choice((-1,-1,1)); u=random.uniform(-.74,.74); z=.20+abs(random.gauss(0,.22)) if random.random()<.75 else random.uniform(.3,2.2)
    if l==-1 and abs(u)<.68 and z>.72: continue
    descasca(lambda a,b,e,l=l:Sg(l,a,b,e),(u,z),random.uniform(.03,.13),random.uniform(.03,.11),random.random()*90)
for u,z,l,h in((-.42,.55,.17,.13),(.52,.38,.11,.10),(.62,1.95,.07,.05)): descasca(lambda a,b,e:Sg(-1,a,b,e),(u,z),l,h,u*40)
for _ in range(14): descasca(CAB if 0 else (lambda a,b,e:CAB(a,b,e+.0006)),(random.uniform(-1.2,1.2),random.choice((2.075,2.09,2.38,2.36,2.2))),random.uniform(.02,.08),random.uniform(.015,.04),random.random()*90)
for _ in range(26):   # porta: raspão comprido na barriga da lâmina, onde a mão e a chave pegam
    x=random.choice((-1,1))*random.uniform(.12,1.12); k=random.randrange(1,24) if random.random()<.5 else random.randrange(1,7); z=Z0+.045+torta(x)+(k+random.uniform(.25,.55))*.075; descasca(lambda a,b,e:F(a,b,e+.0011),(x,min(1.98,z)),random.uniform(.04,.16),random.uniform(.012,.034),random.random()*90)
# vitrine de revista na lateral: caixa rasa, arame, revista, plástico com vinco
VU,VZ0,VZ1=.64,.76,1.80; XV=-W2-.012; T=.075
caixa((XV-.004,0,(VZ0+VZ1)/2),(.010,2*VU,VZ1-VZ0),FUNDO,.001)
for z in(VZ0,VZ1): caixa((XV-T/2,0,z),(T,2*VU+.05,.028),AZ,.003)
for y in(-VU-.011,VU+.011): caixa((XV-T/2,y,(VZ0+VZ1)/2),(T,.028,VZ1-VZ0+.028),AZ,.003)
def revista(k,y0,z0,l=.198,h=.271,ang=0,tomb=.14,esp=.0045,curl=.02,x0=0,s=0,mal=REV,cc=None):   # capa com barriga, orelha e lombada
    nx,ny=12,16; vs=[];uv=[];fs=[]; u0,v0,du,dv=cc or cel(k); R=Matrix.Rotation(ang,2)
    def P(a,b,e):   # a 0..1 (esquerda p/ direita de quem olha), b 0..1
        q=R@V(((a-.5)*l,b*h)); x=XV-.014-x0-e-(1-b)*h*tomb-.006*math.sin(a*pi)*(.4+.6*b)-curl*max(0,(a-.55)/.45)**2*max(0,(b-.45)/.55)**1.5-.0025*noise.noise(V((a*4,b*5,s))); return V((x,y0-q.x,z0+q.y))
    for i in range(nx+1):
        for j in range(ny+1): vs.append(P(i/nx,j/ny,esp)); uv.append((u0+du*i/nx*.998+du*.001,v0+dv*j/ny*.998+dv*.001))
    fs=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]; o=obj('revista',vs,fs,mal); comuv(o,uv)
    B=[(i/nx,0) for i in range(nx+1)]+[(1,j/ny) for j in range(1,ny+1)]+[(1-i/nx,1) for i in range(1,nx+1)]+[(0,1-j/ny) for j in range(1,ny)]; n=len(B); K=3; vs=[P(a,b,esp*(1-q/K)-.0004*(q%2)) for q in range(K+1) for a,b in B]; obj('miolo',vs,[(q*n+i,q*n+(i+1)%n,(q+1)*n+(i+1)%n,(q+1)*n+i) for q in range(K) for i in range(n)],PAP)
random.seed(6); ordem=[0,5,3,1,2, 6,4,7,2,0, 1,3,6,5,4]
for li,zz in enumerate((1.462,1.128,.794)):
    for co in range(5):
        k=ordem[li*5+co]; y=.50-co*.248+random.uniform(-.006,.006)
        if (li,co)==(2,3): continue       # lugar vazio, com a marca de sol atrás
        n=2 if random.random()<.55 else 1
        for q in range(n): revista(k if q==n-1 else random.randrange(8),y+q*.010,zz+q*.003,ang=random.uniform(-.035,.035)+(.10 if (li,co)==(1,1) else 0),x0=.004+q*.007,s=li*9+co+q,curl=random.uniform(.004,.026))
    zf=zz+.075; tubo([(XV-.066,VU,zf),(XV-.066,-VU,zf)],.0016,GAL,6); tubo([(XV-.060,VU,zz-.004),(XV-.060,-VU,zz-.004)],.0016,GAL,6)
    for y in[VU-.03-.31*i for i in range(5)]: tubo([(XV-.004,y,zz-.004),(XV-.060,y,zz-.004),(XV-.066,y,zz+.02),(XV-.066,y,zf)],.0015,GAL,6)
def plast(u,w):   # folha de plástico grampeada: barriga, vinco e puxão nos grampos
    b=min(VU-abs(u),(VZ1-VZ0)/2-abs(w))/.2; f=.010*sua(b)*(1+.5*noise.noise(V((u*2.4,w*2,2)))); f+=.0042*(1-abs(noise.noise(V((u*5+w*3,w*4-u*2,7)))))**5*sua(b*2)*1.5+.0016*math.sin((w+u*.3)*75)*max(0,1-b*1.4)*(noise.noise(V((u*4,w*4,1)))+.3); return V((XV-T-.003-f,-u,(VZ0+VZ1)/2+w))
p,f=grade(2*VU+.036,VZ1-VZ0+.016,84,62,False); rg=lambda u,w:(math.hypot((u-.52)*1.0,(w+.44)*1.5)-.075-.03*noise.noise(V((u*40,w*40,1)))) ; p2,f2=corta(p,f,rg); obj('plastico',[plast(u,w) for u,w in p2],f2,PLS)
for i in range(17):
    for s in(-1,1): a=(i/16-.5)*2*VU; q=plast(a,s*(VZ1-VZ0+.004)/2); tubo([q+V((.003,-.006,0)),q+V((-.0012,-.005,0)),q+V((-.0012,.005,0)),q+V((.003,.006,0))],.0006,INOX,5)
FITA=mat('fita_isolante',(.016,.016,.017),.42,0,.5,(.10,.09,.07),.8,0,.2)
def P3(u,w,e=0): return plast(u,w)+V((-.0006-e,0,0))
R=Matrix.Rotation(.75,2)
for c,g,ln in(((.50,-.36),.75,.24),((.41,-.45),-.55,.20)): R=Matrix.Rotation(g,2); p,f=grade(ln,.019,40,4); obj('remendo',[P3(*(R@V(q)+V(c)),.0004*(1+noise.noise(V((q[0]*60,q[1]*60,g))))) for q in p],f,FITA)
# adesivos
def adesivo(P,c,l,h,k,ang=0,s=0,rasga=0,fd=None):
    R=Matrix.Rotation(ang,2); nx,ny=max(12,int(l/.0092)),max(10,int(h/.0092)); u0,v0,du,dv=fd or AD(k); p,f=grade(l,h,nx,ny); te=lambda u,w:noise.noise(V((u*16,w*16,s)))+.35*noise.noise(V((u*95,w*95,s)))+.95-rasga-max(0,.6-min(l/2-abs(u),h/2-abs(w))/.016); br=lambda u,w:te(u,w)+.13
    def G(u,w,e): q=R@V((u,w)); b=max(0,1-min(l/2-abs(u),h/2-abs(w))/.022); return P(c[0]+q.x,c[1]+q.y,.0008+e+.0008*max(0,noise.noise(V((u*50,w*50,s))))+.010*b**2*max(0,noise.noise(V((u*18,w*18,s+5)))))
    a,b=corta(p,f,br); obj('cola',[G(u,w,-.0003) for u,w in a],b,PRI if rasga<.3 else mat('cola_velha',(.42,.40,.34),.6,0,.8,(.14,.11,.08),.8)); a,b=corta(p,f,te); o=obj('adesivo',[G(u,w,0) for u,w in a],b,ADE); comuv(o,[(u0+du*(u/l+.5),v0+dv*(w/h+.5)) for u,w in a])
SE=lambda u,z,e:Sg(-1,u,z,e); SD=lambda u,z,e:Sg(1,u,z,e)
for a in((SE,(-.34,.545),.17,.143,0,.06,1,.12),(SE,(-.13,.40),.13,.11,4,-.13,2,.05),(SE,(.10,.57),.15,.126,3,.03,3,.30),(SE,(.33,.44),.15,.126,9,-.05,4,.10),(SE,(-.02,2.02),.20,.168,1,.02,5,.16),(SE,(.44,2.05),.13,.11,10,.12,6,.0),(SD,(.2,1.3),.34,.287,0,.02,7,.15),(SD,(-.35,1.0),.2,.168,8,-.04,8,.2),(SD,(-.2,1.55),.18,.151,11,.06,9,.1),(SE,(-.66,1.18),.10,.084,5,.0,10,.2)): adesivo(*a)
PF=lambda u,z,e:V((u,YF+.052-.021-e,z)); PM=lambda u,z,e:V((u,YF-.0375-e,z)); adesivo(PM,(0,1.52),.056,.047,6,0,11,.0); adesivo(PM,(0,1.44),.056,.047,2,.05,12,.12)
PB=lambda u,z,e:F(u,z,e-.0002); adesivo(PB,(-1.02,1.62),.14,.118,7,.04,14,.2); adesivo(PB,(.27,1.70),.17,.143,4,-.06,15,.05)
# plaqueta, caixa de luz e conduíte na lateral
M=Matrix.Rotation(-pi/2,3,'Z'); c=S(-1,.62,.60)+V((-.006,0,0)); caixa(c,(.003,.15,.105),PLA,.004); [parafuso(c+V((-.0015,y,z)),(-1,0,0),.003,INOX) for y in(-.066,.066) for z in(-.044,.044)]
for tx,tm,dz in(('BANCA 218',.026,.024),('permissão de uso',.013,-.006),('SP 04 · 1.177',.015,-.029)): pinta(tx,(0,dz),tm,PR,lambda u,w,c=c:V((c.x-.0019,c.y-u,c.z+w)),.13,None,dz*99,.55,.004)
def tb(P,r=.011,m=PVC): tubo(P,r,m,14)
cx=S(-1,.755,1.02).x-.045; y=-.755; caixa((cx+.012,y,1.02),(.075,.12,.17),PVC,.007); caixa((cx-.028,y,1.02),(.006,.108,.158),PVC,.003); [parafuso((cx-.031,y+a,1.02+b),(-1,0,0),.0028,INOX) for a in(-.045,.045) for b in(-.07,.07)]; tb([(cx+.02,y,1.10),(cx+.02,y,2.30),(cx+.02,y,2.34)]); tb(curva([(cx+.02,y,.94),(cx+.02,y,.40),(cx+.02,y,.26),(cx+.045,y,.20),(cx+.10,y,.19)],6))
for z in(.55,1.45,2.05): tubo([(cx+.045,y-.024,z),(cx+.022,y-.0135,z),(cx+.008,y-.007,z),(cx+.0075,y,z),(cx+.008,y+.007,z),(cx+.022,y+.0135,z),(cx+.045,y+.024,z)],.0022,GAL,6)
# maço de jornal amarrado, esperando o jornaleiro
random.seed(3); MX,MY,LJ,HJ=.58,-1.20,.30,.365; AM=.16
def pj(a,b,z,k,q=0):
    x=(a-.5)*LJ+q; y=(b-.5)*HJ; z=z-.0055*(max(0,1-abs(a-.5)/.09)**2+max(0,1-abs(b-.5)/.09)**2)*(z/.20)**3; t=AM; return V((MX+x*math.cos(t)-y*math.sin(t),MY+x*math.sin(t)+y*math.cos(t),z+.0025*noise.noise(V((a*3,b*3,k)))))
z=.004
for k in range(17):
    e=random.uniform(.0095,.013); q=random.uniform(-.006,.006); nx=14; ny=16; pr=[]   # um caderno dobrado: a frente dobrada é redonda, o outro lado abre em folha
    B=[(i/nx,0) for i in range(nx+1)]+[(1,j/ny) for j in range(1,ny+1)]+[(1-i/nx,1) for i in range(1,nx+1)]+[(0,1-j/ny) for j in range(1,ny)]; n=len(B); vs=[]; K=7
    for h in range(K):
        t=h/(K-1); r=math.sin(pi*t)
        for a,b in B: ex=.0045*r if b<.02 else (.0022*((h*5+k)%3-1)); aa=a+(.004*((h*3+k)%3-1) if .02<b<.98 else 0); vs.append(pj(aa,b-(ex/HJ if b<.5 else -ex/HJ),z+e*t,k,q))
    obj('caderno',vs,[(h*n+i,h*n+(i+1)%n,(h+1)*n+(i+1)%n,(h+1)*n+i) for h in range(K-1) for i in range(n)],PAP)
    z+=e
vs=[];uv=[]; u0,v0,du,dv=JN(0); nx,ny=36,40
for i in range(nx+1):
    for j in range(ny+1): a,b=i/nx,j/ny; vs.append(pj(a,b,z+.0004+.010*max(0,a-.82)/.18*max(0,b-.75)/.25,16,q)); uv.append((u0+du*(.004+a*.992),v0+dv*(.004+b*.992)))
o=obj('capa_jornal',vs,[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)],JOR); comuv(o,uv)
def corda(P,r=.0021):   # barbante de dois fios
    P=[V(p) for p in P]; Q=[]
    for a,b in zip(P,P[1:]): n=max(1,int((b-a).length/.0062)); Q+=[a.lerp(b,i/n) for i in range(n)]
    for f0 in(0,pi): tubo([p+V((math.cos(i*1.35+f0),math.sin(i*1.35+f0),math.cos(i*1.35+f0+1)))*r*.42 for i,p in enumerate(Q)],r*.62,BAR,4)
H=z; corda([pj(.5,-.012,.004,0),pj(.5,-.026,H*.5,0),pj(.5,-.006,H,0)]+[pj(.5,b/12,H+.0022,0) for b in range(1,12)]+[pj(.5,1.006,H,0),pj(.5,1.012,H*.5,0),pj(.5,1.01,.004,0)]); corda([pj(-.012,.5,.004,0),pj(-.014,.5,H*.5,0),pj(-.006,.5,H,0)]+[pj(a/12,.5,H+.0026,0) for a in range(1,12)]+[pj(1.006,.5,H,0),pj(1.014,.5,H*.5,0),pj(1.012,.5,.004,0)])
c=pj(.5,.5,H+.006,0); [corda([c+V(q) for q in curva(v,8)],.0021) for v in([(0,0,0),(.030,.012,.010),(.052,-.004,.004),(.030,-.014,.004),(0,0,.003)],[(0,0,0),(-.028,.016,.012),(-.050,.004,.005),(-.030,-.012,.003),(0,0,.003)],[(0,0,.002),(.018,-.030,.004),(.012,-.062,.0),(.030,-.090,-.003)],[(0,0,.002),(-.012,-.028,.005),(-.034,-.050,.0),(-.030,-.082,-.003)])]; tubo([c+V((.006*math.cos(a),.005*math.sin(a),.003+.0008*math.sin(3*a))) for a in[.5*i for i in range(13)]],.0021,BAR,6)
# fim: UV da arte em separado, sujeira por vértice
for o in G:
    if not o.data.uv_layers: o.data.uv_layers.new(name='metros'); o.data.uv_layers.new(name='arte').data.foreach_set('uv',[0.]*(2*len(o.data.loops)))
from collections import Counter
CT=Counter()
for q in G:
    for f in q.data.polygons: CT[q.name.split('.')[0]]+=len(f.vertices)-2
print(CT.most_common(22))
o=fim('banca','banca.glb'); me=o.data; ul=me.uv_layers['metros'].data   # UV pela normal do vértice: não parte a malha em cada face, o arquivo cai pela metade
for l in me.loops: v=me.vertices[l.vertex_index]; n=v.normal; a=max(range(3),key=lambda i:abs(n[i])); i,j=[(1,2),(0,2),(0,1)][a]; ul[l.index].uv=(v.co[i],v.co[j])
ca=me.color_attributes['uso']; nm=[m.name for m in me.materials]; de=[None]*len(me.vertices)
for q in me.polygons:
    for i in q.vertices: de[i]=nm[q.material_index]
for v in me.vertices:   # ferrugem que sobe do pé e escorre do rebite; fuligem no alto
    p=v.co; n=de[v.index]; c=V(ca.data[v.index].color[:3])
    if n in('chapa_azul','porta_enrolar'):
        a=p.x if n=='porta_enrolar' or abs(p.y)>.84 else p.y; f=max(0,1-(p.z-.10)/(.16+.14*noise.noise(V((a*9,1,2)))))*.75; f=max(f,.55*max(0,noise.noise(V((a*13,p.z*1.2,4)))-.16)*sua((1.3-p.z)/1.2)); s=1-.26*max(0,noise.noise(V((a*17,p.z*.9,9)))+.12)
        if n=='porta_enrolar': t=((p.z-Z0-.045-torta(p.x))/.075)%1; s*=.52 if t>.78 else 1; f=max(f,.16*max(0,noise.noise(V((p.x*12,p.z*2,1)))-.05))
        f=min(1,f); c=(c*s)*(1-f)+V((c.x*1.5,c.y*.42,c.z*.17))*f
    if n=='fundo_vitrine' and abs(p.z-.93)<.14: pass
    if n in('revista','adesivo','jornal'): c=c*.96
    ca.data[v.index].color=(*[min(1,max(0,q)) for q in c],1)
for m in(AZ,POR,PAP,FAI,BRA,GAL):   # a cor do vértice também na foto, e grão fino
    nt=m.node_tree; P=nt.nodes['Principled BSDF']; e=P.inputs['Base Color'].links[0].from_socket; at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='uso'; mm=nt.nodes.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs[0].default_value=1; nt.links.new(e,mm.inputs[6]); nt.links.new(at.outputs[0],mm.inputs[7]); nt.links.new(mm.outputs[2],P.inputs['Base Color'])
bpy.ops.export_scene.gltf(filepath='banca.glb',export_format='GLB',export_yup=True,use_selection=True,export_image_format='JPEG',export_jpeg_quality=88); from compacta import compacta; compacta('banca.glb',{'revista','jornal','adesivo'})
# pixo: tinta projetada na porta, só na foto; no jogo é decalque (banca-pixo.json)
import json; PX=[((3,2),(-1.16,.96,1.10)),((3,7),(.10,1.02,1.08)),((2,7),(-1.0,.34,.90))]
json.dump([dict(celula=list(c),x=round(x,3),y=round(z,3),largura=l,altura=l/2,z=.80) for c,(x,z,l) in PX],open('banca-pixo.json','w'))
def pixo():
    import numpy as np; from PIL import Image; Image.MAX_IMAGE_PIXELS=None; at=Image.open(AQ+'/../../unreal/exporta/rua/T_pixo_tinta.png'); W,H=2600,2100; B=np.zeros((H,W,3),'f4')
    for (c,l),(x,z,g) in PX: k=np.asarray(at.crop((c*1024,l*512,c*1024+1024,l*512+512)).resize((int(g*1000),int(g*500)),Image.LANCZOS)).astype('f4')/255; px,py=int((x+1.3)*1000),H-int(z*1000)-k.shape[0]; B[py:py+k.shape[0],px:px+k.shape[1]]=np.maximum(B[py:py+k.shape[0],px:px+k.shape[1]],k)
    z=(H-1-np.arange(H))/1000; X=np.arange(W)/1000-1.3; tt=np.array([torta(x) for x in X]); t=((z[:,None]-Z0-.045-tt[None])/.075)%1; pega=np.where(t<.80,1-.14*np.exp(-((t-.42)/.16)**2),.40); from scipy.ndimage import gaussian_filter as gf; r=np.random.default_rng(2); g=gf(r.standard_normal((H,W)),(1.1,14)); g/=g.std(); ris=np.clip(g-1.7,0,1)*np.exp(-((t-.42)/.2)**2); Image.fromarray((np.clip(B[...,0]*pega-ris*.9+B[...,1]*.5*pega,0,1)*255).astype('u1')).save('/tmp/p/tinta.png')
    n=POR.node_tree; N,L2=n.nodes,n.links; P=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.vector_type='POINT'; cb=N.new('ShaderNodeCombineXYZ'); sp=N.new('ShaderNodeSeparateXYZ'); L2.new(tc.outputs['Object'],sp.inputs[0])
    def conta(o,a,k,ad): q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; L2.new(a,q.inputs[0]); q.inputs[1].default_value=k; q.inputs[2].default_value=ad; return q.outputs[0]
    L2.new(conta(0,sp.outputs[0],1/2.6,.5),cb.inputs[0]); L2.new(conta(0,sp.outputs[2],1/2.1,0),cb.inputs[1]); i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load('/tmp/p/tinta.png'); i.image.colorspace_settings.name='Non-Color'; L2.new(cb.outputs[0],i.inputs[0])
    for s,v,tp in(('Base Color',(.012,.012,.014,1),'RGBA'),('Roughness',.5,'FLOAT'),('Metallic',0.,'FLOAT')):
        e=P.inputs[s]; m=N.new('ShaderNodeMix'); m.data_type=tp; k=(6,7,2) if tp=='RGBA' else (2,3,0); L2.new(i.outputs[0],m.inputs[0]); (L2.new(e.links[0].from_socket,m.inputs[k[0]]) if e.links else setattr(m.inputs[k[0]],'default_value',e.default_value)); m.inputs[k[1]].default_value=v; L2.new(m.outputs[k[2]],e)
if len(sys.argv)>1:
    pixo(); s=bpy.context.scene
    for x in(-.6,.6): d=bpy.data.lights.new('f','AREA'); d.energy=55; d.color=(.72,.88,1); d.size=.9; d.shape='RECTANGLE'; d.size_y=.06; q=bpy.data.objects.new('f',d); q.location=(x,-.15,.34); q.rotation_euler=(math.radians(-66),0,0); s.collection.objects.link(q)
    d=bpy.data.lights.new('lat','AREA'); d.energy=120; d.color=(1,.78,.52); d.size=.5; q=bpy.data.objects.new('lat',d); q.location=(-3.6,-1.4,3.8); q.rotation_euler=(V((-1.3,0,1.2))-q.location).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(q)
    CA=[((-2.55,-3.35,1.65),(-.12,-.30,1.16),30,0),((-1.86,-.46,1.42),(-1.36,.10,1.34),30,0),((.22,-1.66,.62),(.44,-.95,.24),30,0),((-.96,-1.30,.50),(-.62,-.88,.20),40,0),((-2.05,.28,.66),(-1.33,.16,.55),32,0)]
    qs=[int(i) for i in sys.argv[3]] if len(sys.argv)>3 else range(5); foto([CA[i] for i in qs],sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 24,1000,1000)
