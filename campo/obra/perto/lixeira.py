# Lixeira de poste, desenho nosso: corpo de plástico injetado com canelura, boca com lábio, tampa, trinco triangular, cano galvanizado, queimado de cigarro, lixo saindo
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from base import *
comeca(); VD=mat('plastico_verde',(.022,.105,.060),.40,0,.75,(.075,.085,.060),.9,0,.25,1.2); DEN=mat('plastico_dentro',(.012,.030,.020),.75,0,.9,(.03,.026,.018),0,0,.4); GAL=mat('galvanizado',(.44,.45,.46),.42,1,.65,(.16,.10,.06),1,0,.1,1.4); PR=mat('borracha',(.012,.012,.013),.6,0,.4,gota=.5); BR=mat('adesivo_branco',(.62,.61,.56),.45,0,.6,(.20,.17,.11),.8); QU=mat('queimado',(.006,.005,.004),.95,0,.3,gota=0); PAP=mat('papel_amassado',(.56,.52,.44),.75,0,.8,(.24,.17,.09),.4,0,.4); LAT=mat('lata',(.60,.05,.035),.24,.75,.3,gota=1); ALU=mat('aluminio',(.62,.63,.64),.28,1,.3); COP=mat('copo',(.70,.68,.62),.45,0,.3,gota=.8); CAN=mat('canudo',(.75,.10,.09),.4,0,.2); FIL=mat('filtro',(.55,.27,.08),.8,0,.5,gota=0); SEDA=mat('seda',(.62,.60,.55),.85,0,.4,gota=0); PAPEL=mat('papel_gato',(.66,.63,.55),.6,0,.5,(.2,.15,.09),.7,0,.2)
N=5.; Z0,Z1=.46,1.10
def meio(z): t=(z-Z0)/(Z1-Z0); return .158+.040*t,.122+.034*t     # meia largura, meia profundidade
def pt(t,z,e=0):
    a,b=meio(z); c,s=math.cos(t),math.sin(t); a+=e; b+=e; r=(abs(c)**N+abs(s)**N)**(-1/N); return V((a*c*r,b*s*r+.0,z))
def onda(p,z):   # canelura vertical, empeno do plástico e pancada
    x=p.x; k=0
    if p.y<-.08 and Z0+.05<z<.80 and abs(x)<.135: b=min(1,(z-Z0-.05)/.02)*min(1,(.80-z)/.02)*min(1,(.135-abs(x))/.01); k=.0038*b*(.5-.5*math.cos(x*2*pi/.030))
    return k-.0022*noise.noise(p*7)-.014*max(0,1-((p-V((-.13,-.15,.62))).length/.085)**2)**2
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
BX,BZ,BH,BR0=.135,.965,.072,.040   # boca
def boca(x,z): qx=max(0,abs(x)-BX+BR0); qz=max(0,abs(z-BZ)-BH+BR0); return math.hypot(qx,qz)-BR0
def casca(e,m,nome,n=300,k=170,fura=True):
    p=[(-pi+2*pi*i/n,Z0+(Z1-Z0)*j/k) for i in range(n+1) for j in range(k+1)]; g=lambda i,j:i*(k+1)+j; f=[]
    for i in range(n):
        for j in range(k): f+=[(g(i,j),g(i+1,j),g(i+1,j+1)),(g(i,j),g(i+1,j+1),g(i,j+1))]
    if fura: p,f=corta(p,f,lambda t,z:boca(pt(t,z).x,z) if math.sin(t)<0 else 1)
    def pos(t,z): q=pt(t,z,e); d=V((q.x,q.y,0)).normalized(); return q-d*onda(pt(t,z),z)
    obj(nome,[pos(t,z) for t,z in p],f,m)
casca(0,VD,'corpo'); casca(-.004,DEN,'dentro',150,80)
def anel(z,e,r,m=VD): tubo([pt(2*pi*i/160,z,e) for i in range(160)],r,m,14,True)
anel(Z0+.004,-.002,.0065); anel(Z1-.012,.003,.007)
lab=[]
for sx,sz,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)):
    for i in range(13): a=a0+pi/2*i/12; x=sx*(BX-BR0)+BR0*math.cos(a); z=BZ+sz*(BH-BR0)+BR0*math.sin(a); A,B=meio(z); lab.append(V((x,-B*(1-abs(x/A)**N)**(1/N)-.001,z)))
tubo(lab,.0062,VD,14,True)
vs=[];fs=[];n=160;  # fundo e tampa
for z in(Z0+.006,): vs=[pt(2*pi*i/n,z,-.003) for i in range(n)]; fs=[tuple(range(n))]
obj('fundo',vs,fs,DEN)
def tampa():
    per=[(.000,-.004),(.011,-.004),(.0125,.0),(.0125,.020),(.010,.0245),(.002,.028),(-.010,.031)]+[(-.010-.150*q/14,.031+.030*math.sin(pi/2*q/14)) for q in range(1,15)]; vs=[];fs=[]
    for e,h in per:
        for i in range(n):
            t=2*pi*i/n; p=pt(t,Z1,max(e,-.0)); k=1+min(0,e)/.162; vs.append(V((p.x*k,p.y*k,Z1+h-.0018*noise.noise(V((p.x*k*9,p.y*k*9,3))))))
    for j in range(len(per)-1):
        for i in range(n): fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    fs.append(tuple((len(per)-1)*n+i for i in range(n))); obj('tampa',vs,fs,VD)
tampa(); yb=-meio(Z1)[1]-.0125; torno([(0,.0125),(.003,.0125),(.0045,.0105),(.0045,.0075),(.0015,.0070),(.0015,0)],(0,yb+.0005,Z1+.010),(0,-1,0),GAL,40)
obj('trinco',[V((.0052*math.cos(a)*(1),yb-(.0048 if k else .001),Z1+.010+.0052*math.sin(a))) for k in(0,1) for a in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)],[(0,1,4,3),(1,2,5,4),(2,0,3,5),(3,4,5)],GAL,False)
def frente(x,z,e=0): A,B=meio(z); y=-B*(1-min(.999,abs(x/A))**N)**(1/N); p=V((x,y,z)); return V((x,y+onda(p,z)-e,z))
def gruda(x0,z0,l,h,m,ang=0,linhas=(),tinta=PR,rasga=.0,fundo=True):
    R=Matrix.Rotation(ang,2); g=int(max(12,l/.004)); k=int(max(12,h/.004)); s=random.random()*50
    def P(u,w,e=0): q=R@V((u,w)); c=max(0,1-min(l/2-abs(u),h/2-abs(w))/.018); return frente(x0+q.x,z0+q.y,.0007+e+.0006*max(0,noise.noise(V((u*60,w*60,s))))+.007*c**2*max(0,noise.noise(V((u*22,w*22,s)))))
    te=lambda u,w:noise.noise(V((u*18,w*18,s)))+.35*noise.noise(V((u*110,w*110,s)))+.95-rasga-max(0,.6-min(l/2-abs(u),h/2-abs(w))/.02)
    p=[((i/g-.5)*l,(j/k-.5)*h) for i in range(g+1) for j in range(k+1)]; q=lambda i,j:i*(k+1)+j; f=[]
    for i in range(g):
        for j in range(k): f+=[(q(i,j),q(i+1,j),q(i+1,j+1)),(q(i,j),q(i+1,j+1),q(i,j+1))]
    if fundo: p,f=corta(p,f,te); obj('adesivo',[P(*a) for a in p],f,m)
    y=h*.44
    for tx,tam in linhas:
        bpy.ops.object.text_add(); o=bpy.context.object; o.data.body=tx; o.data.size=tam; o.data.align_x='CENTER'; o.data.resolution_u=14 if tam>.05 else 5; o.data.offset=tam*.014; bpy.context.view_layer.update(); lg=o.dimensions.x; bpy.ops.object.convert(target='MESH'); o=bpy.context.object; c=min(1,l*.9/max(lg,1e-6)); y-=tam*c*.78; bm=bmesh.new(); bm.from_mesh(o.data)
        for ex in(0,1):
            a=[v.co[ex] for v in bm.verts]; z=min(a)
            while z<max(a): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(z,0,0) if ex==0 else (0,z,0),plane_no=(1,0,0) if ex==0 else (0,1,0)); z+=.004/c
        bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update(); tv=[(v.co.x*c,y+v.co.y*c) for v in bm.verts]; tf=[tuple(v.index for v in t.verts) for t in bm.faces]; bm.free(); bpy.data.objects.remove(o)
        tv,tf=corta(tv,tf,lambda u,w:min(te(u,w) if fundo else 1,.40+.75*noise.noise(V((u*55,w*55,s+4)))+.35*noise.noise(V((u*260,w*260,s))))); obj('letra',[P(u,w,.0003) for u,w in tv],tf,tinta); y-=tam*c*.36
gruda(0,.846,.25,.060,BR,0,[('LIXO',.062)],BR,0,False); gruda(.055,.655,.118,.155,PAPEL,-.07,[('PROCURA-SE',.020),('gato preto',.018),('atende por Pastel',.012),('0555-0118',.022)],PR,.10); gruda(-.060,.735,.085,.055,mat('adesivo_amarelo',(.75,.50,.03),.4,0,.4),.16,[('VENDO',.017),('moto 0555-0163',.011)],PR,.12)
random.seed(5)   # cigarro apagado na borda de baixo e por cima da tampa
for _ in range(9): x=random.uniform(-.11,.11); z=BZ-BH-.012-random.random()*.012; p=frente(x,z,.0003); torno([(0,random.uniform(.003,.0052)),(.0001,0)],p,(0,-1,0),QU,14)
# cano e abraçadeira
YC=.222; tubo([(0,YC,0),(0,YC,.6),(0,YC,1.20),(0,YC,1.214)],.0302,GAL,40); torno([(0,.0330),(.012,.0330),(.017,.026),(.018,0)],(0,YC,1.215),(0,0,1),PR,40); torno([(0,.062),(.005,.062),(.007,.055),(.007,.036),(.016,.0315)],(0,YC,0),(0,0,1),GAL,40)
for z in(.60,.98):
    b=meio(z)[1]; caixa((0,(b+YC-.03)/2+.004,z),(.070,YC-.03-b+.014,.032),GAL,.003); tubo([(.036*math.cos(a),YC+.036*math.sin(a),z) for a in[-.6+(pi+1.2)*i/30 for i in range(31)]],.0032,GAL,10); [caixa((sx*.034,YC-.022,z),(.014,.03,.030),GAL,.003) for sx in(-1,1)]; [parafuso((sx*.040,YC-.024,z),(sx,0,0),.0052,GAL) for sx in(-1,1)]
# lixo
def bola(c,r,m,s,ach=1):   # papel amassado: faces planas, quina viva e vinco fundo
    rd=random.Random(int(s*100)); PL=[]
    for _ in range(46):
        n=V((rd.gauss(0,1),rd.gauss(0,1),rd.gauss(0,1))).normalized(); PL.append((n,rd.uniform(.66,1.0)))
    S=[V((rd.gauss(0,1),rd.gauss(0,1),rd.gauss(0,1))).normalized() for _ in range(26)]; al=[rd.uniform(-.10,.13) for _ in S]; inc=[V((rd.uniform(-1,1),rd.uniform(-1,1),rd.uniform(-1,1)))*.55 for _ in S]
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); vs=[]
    for v in bm.verts:
        p=v.co.normalized(); d=min([h/p.dot(n) for n,h in PL if p.dot(n)>.05]+[1.15]); o=sorted((( p-q).length,i) for i,q in enumerate(S)); (d1,i1),(d2,i2)=o[:2]; d+=al[i1]+(p-S[i1]).dot(inc[i1]); d-=.20*max(0,1-(d2-d1)/.10)*(((i1*7+i2*7)%3)==0); d+=.012*noise.noise(p*9+V((s,0,0))); d=max(.42,min(1.12,d)); vs.append(V(c)+V((p.x,p.y,p.z*ach))*r*d)
    obj('papel',vs,[tuple(v.index for v in f.verts) for f in bm.faces],m,False); bm.free()
random.seed(9); Y=-.05
for i in range(13): bola((random.uniform(-.12,.12),random.uniform(-.09,.08),.872+random.random()*.030),random.uniform(.032,.047),random.choice((PAP,PAP,SEDA,PAPEL)),i*3.1,.85)
def lata(c,eixo,am=0):
    R=.0265; pr=[(0,0),(.001,.018),(0,.020),(-.002,.022),(.004,.0245),(.010,R),(.098,R),(.106,.0235),(.109,.0222),(.111,.0226),(.1115,.0215),(.108,.0205),(.107,0)]; e=V(eixo).normalized(); a=torno([(h,r) for h,r in pr[4:7]],c,e,LAT,72,'lata'); b=torno(pr[:5],c,e,ALU,48); d=torno(pr[6:],c,e,ALU,48)
    for o in(a,b,d):
        for v in o.data.vertices:
            w=v.co-V(c); h=w.dot(e); q=w-e*h; v.co-=q*am*math.exp(-((h-.055)/.022)**2)*(.6+.5*noise.noise(v.co*40))
def fina(c,eixo,am):   # corpo da lata com anel suficiente para amassar
    R=.0265; torno([(.010+.088*i/40,R) for i in range(41)],c,eixo,LAT,72,'lata'); e=V(eixo).normalized(); o=G[-1]
    for v in o.data.vertices: w=v.co-V(c); h=w.dot(e); q=w-e*h; v.co-=q*am*math.exp(-((h-.055)/.022)**2)*(.6+.8*noise.noise(v.co*45))
    torno([(0,0),(.001,.018),(0,.020),(-.002,.022),(.004,.0245),(.010,R)],c,e,ALU,48); torno([(.098,R),(.106,.0235),(.109,.0222),(.111,.0226),(.1115,.0215),(.108,.0205),(.107,0)],c,e,ALU,48); u=e.orthogonal().normalized(); torno([(.1085,.0078),(.1096,.0078),(.1096,.0045),(.1085,.0045)],V(c)+u*.006,e,ALU,24)
fina((-.052,-.050,.925),(-.35,-.62,.40),.35)
c=V((.055,-.035,.900)); e=V((.42,-.50,.80)).normalized(); torno([(0,0),(0,.026),(.090,.037),(.0935,.0385),(.0945,.0372),(.092,.0358),(.004,.0250),(.004,0)],c,e,COP,64,'copo'); torno([(.0935,.0392),(.097,.0392),(.098,.036),(.098,0)],c,e,mat('tampa_copo',(.6,.6,.6),.15,0,.1,trans=.6),64); tubo([c+e*h+V((x,0,z)) for h,x,z in((.03,.0,0),(.10,.004,0),(.135,.006,0),(.145,.014,-.002),(.165,.040,-.006))],.0031,CAN,14)
fina((.20,-.24,.0268),(.9,.35,0),.62)
for i in range(6):
    x,y=random.uniform(-.24,.24),random.uniform(-.34,-.10); a=random.random()*6; d=V((math.cos(a),math.sin(a),.0)); p=V((x,y,.0042)); torno([(0,0),(0,.0040),(.026,.0040),(.026,0)],p,d,FIL,14); torno([(.026,.0040),(.036+.01*random.random(),.0038),(.044,.0030),(.044,0)],p,d,SEDA,14)
bola((-.19,-.27,.022),.028,PAP,77,.75)
o=fim('lixeira','lixeira.glb')
if len(sys.argv)>1: foto([((-.62,-1.55,1.35),(0,0,.70),40,0),((.10,-.62,1.17),(0,-.12,.94),42,5.6)],sys.argv[1],36,900,1100)
