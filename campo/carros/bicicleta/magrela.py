# Bicicleta de cidade modelada peça por peça, em metros. Uso: python3 magrela.py SAIDA [png]
# Eixo: X = frente, Z = cima, Y = esquerda. Peças que mexem são objetos com pivô no lugar: roda_f, roda_t, garfo, pedivela, corrente_tranca
import bpy,sys,math,random
from mathutils import Vector as V, Matrix
S=sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(4); pi=math.pi
def mat(n,cor,r=.5,m=0,coat=0,rel=0,esc=300):
    a=bpy.data.materials.new(n); a.use_nodes=True; p=a.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*cor,1); p.inputs['Roughness'].default_value=r; p.inputs['Metallic'].default_value=m; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.08; return a
TINTA=mat('pintura',(.32,.075,.006),.33,.25,1); CROMO=mat('cromo',(.75,.76,.78),.12,1); ALU=mat('aluminio',(.55,.56,.57),.32,1); ACO=mat('aco_usado',(.22,.19,.165),.42,1); BOR=mat('borracha',(.016,.016,.017),.82); BEGE=mat('lateral_pneu',(.36,.22,.10),.75); PRETO=mat('plastico_preto',(.014,.014,.015),.5); COURO=mat('selim',(.055,.022,.010),.48); VERM=mat('refletor_vermelho',(.45,.004,.004),.12,0,1); AMB=mat('refletor_ambar',(.8,.20,.01),.12,0,1); BRAN=mat('refletor_branco',(.8,.8,.78),.1,0,1); LATAO=mat('latao',(.62,.42,.14),.3,1); TRAVA=mat('corrente_aco',(.30,.31,.33),.35,1); CAPA=mat('capa_corrente',(.02,.05,.16),.45)
G={}
def obj(n,vs,fs,m,g,liso=True,uv=None):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in vs],[],fs); me.update(); o=bpy.data.objects.new(n,me); me.materials.append(m); sc.collection.objects.link(o)
    if liso:
        for q in me.polygons: q.use_smooth=True
    G.setdefault(g,[]).append(o); return o
def tubo(pts,r,m,g,n=14,fecha=False,tampa=True):
    pts=[V(p) for p in pts]; R=r if hasattr(r,'__len__') else [r]*len(pts); vs=[];fs=[]; N=len(pts); up=None
    for i,p in enumerate(pts):
        a=pts[(i-1)%N] if fecha or i else p; b=pts[(i+1)%N] if fecha or i<N-1 else p; t=(b-a).normalized()
        if up is None: up=t.orthogonal().normalized()
        up=(up-t*up.dot(t)).normalized(); w=t.cross(up)
        for k in range(n): q=2*pi*k/n; vs.append(p+(up*math.cos(q)+w*math.sin(q))*R[i])
    for i in range(N if fecha else N-1):
        for k in range(n): a=i*n+k; b=i*n+(k+1)%n; c=((i+1)%N)*n+(k+1)%n; d=((i+1)%N)*n+k; fs.append((a,b,c,d))
    if not fecha and tampa: fs+= [tuple(range(n))[::-1],tuple(range((N-1)*n,N*n))]
    return obj('t',vs,fs,m,g)
def curva(p,n=10):   # Catmull-Rom pelos pontos
    p=[V(q) for q in p]; q=[p[0]*2-p[1]]+p+[p[-1]*2-p[-2]]; o=[]
    for i in range(1,len(q)-2):
        for k in range(n): t=k/n; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[p[-1]]
def torno(perfil,c,m,g,n=96):   # gira (y, raio) em volta do eixo Y no ponto c
    vs=[];fs=[]; k=len(perfil)
    for i in range(n):
        a=2*pi*i/n
        for y,r in perfil: vs.append(V(c)+V((math.cos(a)*r,y,math.sin(a)*r)))
    for i in range(n):
        for j in range(k-1): fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    return obj('r',vs,fs,m,g)
def caixa(c,d,m,g,rot=None,ch=.0015):
    x,y,z=[q/2 for q in d]; M=(rot or Matrix.Identity(3)); vs=[V(c)+M@V((a*x,b*y,e*z)) for a in(-1,1) for b in(-1,1) for e in(-1,1)]; o=obj('c',vs,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,g,False); b=o.modifiers.new('b','BEVEL'); b.width=min(ch,min(d)*.3); b.segments=2; return o
RAIO=.336; T=V((-.435,0,RAIO)); F=V((.625,0,RAIO)); BB=V((0,0,.285)); ST=V((-.165,0,.80)); HT=V((.445,0,.845)); HB=V((.480,0,.735)); eixo=(HT-HB).normalized(); q='quadro'
# quadro: tubos com cachimbo e cordão de solda
def solda(p,d,r):
    d=V(d).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); tubo([V(p)+(u*math.cos(a)+w*math.sin(a))*(r+.0006) for a in [2*pi*i/28 for i in range(28)]],[.0022+.0006*math.sin(i*2.7) for i in range(28)],TINTA,q,6,True)
tubo([HB-eixo*.012,HT+eixo*.012],.0182,TINTA,q,22); 
for p in (HB-eixo*.012,HT+eixo*.012): tubo([p-eixo*.006,p+eixo*.006],.0212,CROMO,q,24)
a=HT-eixo*.022; b=HB+eixo*.014
tubo([ST-(ST-BB).normalized()*.03,a],.0143,TINTA,q,18); solda(a+(ST-a).normalized()*.019,ST-a,.0143); tubo([b,BB],.0160,TINTA,q,18); solda(b+(BB-b).normalized()*.021,BB-b,.016); tubo([BB,ST+(ST-BB).normalized()*.018],.0143,TINTA,q,18); solda(BB+(ST-BB).normalized()*.027,ST-BB,.0143)
tubo([BB+V((0,-.036,0)),BB+V((0,.036,0))],.0205,TINTA,q,24)
for s in(-1,1):
    tubo(curva([BB+V((-.018,s*.022,0)),BB+V((-.10,s*.034,.006)),T+V((.05,s*.062,-.002)),T+V((.012,s*.064,0))],8),[.0098]*17+[.009]*8,TINTA,q,12); tubo(curva([ST+V((-.006,s*.014,-.028)),ST+V((-.07,s*.040,-.13)),T+V((.03,s*.062,.06)),T+V((.004,s*.064,.012))],8),.0074,TINTA,q,12); caixa(T+V((.004,s*.064,.002)),(.042,.005,.030),TINTA,q)
tubo([V((-.10,-.036,.292)),V((-.10,.036,.292))],.006,TINTA,q,10)
# abraçadeira, canote e selim
u=(ST-BB).normalized(); tubo([ST+u*.006,ST+u*.022],.0172,CROMO,q,22); tubo([ST+u*.014+V((-.014,-.012,0)),ST+u*.014+V((-.014,.012,0))],.0035,ACO,q,8); tubo([ST,ST+u*.115],.0125,CROMO,q,18); sl=ST+u*.115; tubo([sl+V((0,-.024,.004)),sl+V((0,.024,.004))],.0095,ACO,q,12)
for s in(-1,1): tubo(curva([sl+V((-.10,s*.050,.045)),sl+V((-.07,s*.026,.012)),sl+V((.05,s*.022,.010)),sl+V((.135,s*.008,.040))],8),.0035,CROMO,q,8)
vs=[];fs=[]; NU,NV=30,18
for i in range(NU+1):
    t=i/NU; x=-.135+.275*t; w=.074*(1-t)**.75*(1-.25*math.exp(-t*30))+.0165+.006*math.sin(pi*t); w*=min(1,(math.sin(min(1,t*9)*pi/2)*.6+.4)) if t<.12 else 1; w*=math.sqrt(max(.0004,1-max(0,(t-.90)/.10)**2)) if t>.90 else 1; alt=.050+.012*(1-t)**2+.004*t
    for k in range(NV+1):
        a=pi*k/NV; y=math.cos(a)*w; ponta=max(0,(t-.90)/.10); z=alt+((math.sin(a)**.55)*.022-.034*(abs(math.cos(a))**5)*(1-.35*t))*(1-.75*ponta**2)-.010*ponta**2; vs.append(sl+V((x,y,z-.004*math.exp(-(y/.012)**2)*(.3<t<.9))))
for i in range(NU):
    for k in range(NV): a=i*(NV+1)+k; fs.append((a,a+1,a+NV+2,a+NV+1))
o=obj('selim',vs,fs,COURO,q); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.004
for s in(-1,1): tubo([sl+V((-.120,s*.038,.058)),sl+V((-.120,s*.038,.066))],.0045,LATAO,q,10)
# rodas: pneu com cravo, aro, cubo, 36 raios cruzados com niple, catraca, ventil
def roda(c,g,tras):
    r=RAIO; P=[(-.0125,.3115),(-.0165,.318),(-.0170,.324),(-.0145,.3305),(-.009,.3350),(0,.3366),(.009,.3350),(.0145,.3305),(.0170,.324),(.0165,.318),(.0125,.3115)]; torno(P[2:9],c,BOR,g,140); torno(P[:3],c,BEGE,g,140); torno(P[8:],c,BEGE,g,140)
    vs=[];fs=[]; n=150   # cravos em espinha
    for i in range(n):
        for s in(-1,1):
            a=2*pi*(i+(.5 if s>0 else 0))/n; da=.0092; y0,y1=s*.0015,s*.0105; b=len(vs)
            for (y,dd) in ((y0,0),(y1,.010)):
                for e in(-1,1):
                    for h in (0,.0013): rr=.3367-(y/.0125)**2*.0036+h-.0004; q2=a+(e*da/2+dd)/1.0*.55; vs.append(V(c)+V((math.cos(q2)*rr,y,math.sin(q2)*rr)))
            fs+= [(b+1,b+3,b+7,b+5),(b,b+1,b+5,b+4),(b+2,b+6,b+7,b+3),(b,b+2,b+3,b+1),(b+4,b+5,b+7,b+6)]
    obj('cravo',vs,fs,BOR,g,False)
    torno([(-.0118,.3135),(-.0128,.3100),(-.0128,.2990),(-.0100,.2950),(0,.2925),(.0100,.2950),(.0128,.2990),(.0128,.3100),(.0118,.3135),(.0100,.3080),(0,.3060),(-.0100,.3080),(-.0118,.3135)],c,ALU,g,120)
    L=.034 if not tras else .036; torno([(-L-.004,.004),(-L-.004,.021),(-L,.022),(-L+.003,.021),(-L+.006,.011),(0,.0095),(L-.006,.011),(L-.003,.021),(L,.022),(L+.004,.021),(L+.004,.004)],c,CROMO,g,40); W=.062 if tras else .050; tubo([V(c)+V((0,-W-.016,0)),V(c)+V((0,W+.016,0))],.0046,ACO,g,12)
    for s in(-1,1): h=[V(c)+V((math.cos(pi/3*i)*.0088,s*(W+.004),math.sin(pi/3*i)*.0088)) for i in range(6)]; h2=[p+V((0,s*.008,0)) for p in h]; obj('porca',h+h2,[tuple(range(6)),tuple(range(6,12))]+[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)],CROMO,g,False)
    for i in range(36):
        s=1 if i%2 else -1; k=i//2; cr=1 if k%2 else -1; af=2*pi*i/36; ah=af+cr*math.radians(68); A=V(c)+V((math.cos(ah)*.0195,s*(L+.001*cr),math.sin(ah)*.0195)); Bp=V(c)+V((math.cos(af)*.2935,s*.0028,math.sin(af)*.2935)); tubo([A,Bp],.00095,CROMO,g,5); d=(Bp-A).normalized(); tubo([Bp-d*.012,Bp],.0019,LATAO,g,6)
    a=.35; tubo([V(c)+V((math.cos(a)*x,0,math.sin(a)*x)) for x in(.293,.262)],[.0032,.0026],ACO,g,8); tubo([V(c)+V((math.cos(a)*x,0,math.sin(a)*x)) for x in(.266,.252)],.0042,PRETO,g,10)
    for a in(1.9,1.9+pi): p=V(c)+V((math.cos(a)*.17,0,math.sin(a)*.17)); caixa(p,(.052,.010,.022),AMB,g,Matrix.Rotation(-a+pi/2,3,'Y'))
def coroa(c,y,r,n,m,g,esp=.0028,furo=0):
    vs=[]; fs=[]; k=n*4
    for lado in(-1,1):
        for i in range(k): a=2*pi*i/k; rr=r+(.0042 if i%4 in(1,2) else -.0018); vs.append(V(c)+V((math.cos(a)*rr,y+lado*esp/2,math.sin(a)*rr)))
        for i in range(k): a=2*pi*i/k; vs.append(V(c)+V((math.cos(a)*furo,y+lado*esp/2,math.sin(a)*furo)))
    for i in range(k): j=(i+1)%k; fs+=[(i,j,k+j,k+i),(2*k+j,2*k+i,3*k+i,3*k+j),(j,i,2*k+i,2*k+j),(k+i,k+j,3*k+j,3*k+i)]
    obj('coroa',vs,fs,m,g,False)
roda(F,'roda_f',0); roda(T,'roda_t',1); YC=-.042
coroa(T,YC,.0365,18,ACO,'roda_t',.003,.012)
# pedivela: coroa 44 com aranha, braço e pedal
p='pedivela'; coroa(BB,YC,.0893,44,CROMO,p,.003,.070); 
for i in range(5): a=2*pi*i/5+.3; tubo([BB+V((math.cos(a)*x,YC,math.sin(a)*x)) for x in(.012,.074)],[.008,.005],CROMO,p,8)
tubo([BB+V((0,-.062,0)),BB+V((0,.056,0))],.0085,ACO,p,16); torno([(YC-.002,.0),(YC-.002,.088),(YC-.004,.088),(YC-.004,.0)],BB,PRETO,'nada',8)
AM=math.radians(-28)
for s,am in((-1,AM),(1,AM+pi)):
    d=V((math.cos(am),0,math.sin(am))); A=BB+V((0,s*.060,0)); Bq=A+d*.170+V((0,s*.010,0)); tubo([A-d*.012,A+d*.03,A+d*.12+V((0,s*.006,0)),Bq,Bq+d*.010],[.0115,.0105,.0080,.0098,.006],CROMO,p,12); C=Bq+V((0,s*.055,0)); tubo([Bq,Bq+V((0,s*.100,0))],.0048,ACO,p,10)
    for x in(-.034,.034): caixa(C+V((x,0,0)),(.014,.088,.022),BOR,p); [caixa(C+V((x+math.copysign(.0075,x),-.036+.012*i,0)),(.003,.005,.019),BOR,p) for i in range(7)]
    for y in(-.046,.046): caixa(C+V((0,y,0)),(.080,.005,.018),ACO,p)
    for x in(-.0425,.0425): caixa(C+V((x,0,0)),(.002,.032,.011),AMB,p)
# corrente: elo por elo, na tangente das duas coroas
Rg,Rp=.0893,.0365; dx=T-BB; D=math.hypot(dx.x,dx.z); th=math.atan2(dx.z,dx.x); be=math.acos((Rg-Rp)/D); c2=lambda c,r,a:V((c.x+math.cos(a)*r,YC,c.z+math.sin(a)*r)); cam=[]; P1,P2=c2(BB,Rg,th-be),c2(T,Rp,th-be); Q1,Q2=c2(T,Rp,th+be),c2(BB,Rg,th+be)
def reta(a,b): n=80; return [a.lerp(b,i/n)-V((0,0,.004*math.sin(pi*i/n))) for i in range(n)]
def arco(c,r,a0,a1): n=90; return [c2(c,r,a0+(a1-a0)*i/n) for i in range(n)]
cam=reta(P1,P2)+arco(T,Rp,th-be,th+be)+reta(Q1,Q2)+arco(BB,Rg,th+be,th-be+2*pi); s=[0]
for i in range(len(cam)): s.append(s[-1]+(cam[(i+1)%len(cam)]-cam[i]).length)
n=int(s[-1]/.0127/2)*2; pas=s[-1]/n
def em(x):
    x%=s[-1]; import bisect; i=min(bisect.bisect_right(s,x)-1,len(cam)-1); f=(x-s[i])/max(1e-9,s[i+1]-s[i]); return cam[i].lerp(cam[(i+1)%len(cam)],f)
for i in range(n):
    a,b=em(i*pas),em((i+1)*pas); d=(b-a).normalized(); up=V((-d.z,0,d.x)); w=.0040 if i%2 else .0026
    for y in(-w,w):
        c=[(-.35,0),(-.2,.0040),(0,.0044),(.25,.0034),(.5,.0028),(.75,.0034),(1,.0044),(1.2,.0040),(1.35,0),(1.2,-.0040),(1,-.0044),(.75,-.0034),(.5,-.0028),(.25,-.0034),(0,-.0044),(-.2,-.0040)]; v0=[a+(b-a)*t+up*h+V((0,y-.0005,0)) for t,h in c]; v1=[v+V((0,.001,0)) for v in v0]; k=len(c); obj('elo',v0+v1,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(j,k+j,k+(j+1)%k,(j+1)%k) for j in range(k)],ACO,'corrente',False)
    tubo([a+V((0,-.0042,0)),a+V((0,.0042,0))],.0036 if 0 else .0030,ACO,'corrente',8)
# garfo, avanço, guidão, freio, campainha
g='garfo'; cr=HB-eixo*.030; tubo([HB-eixo*.02,HT+eixo*.045],.0127,CROMO,g,18); tubo([cr+V((0,-.046,0)),cr+V((0,.046,0))],.0125,TINTA,g,16)
for s in(-1,1): tubo(curva([cr+V((0,s*.046,.010)),cr+V((.02,s*.050,-.10)),cr+V((.055,s*.051,-.24)),F+V((-.022,s*.052,.045)),F+V((0,s*.052,.004))],8),[.0125]*9+[.0118]*8+[.0100]*8+[.0084]*8,TINTA,g,14); caixa(F+V((0,s*.052,.0)),(.022,.005,.028),TINTA,g)
to=HT+eixo*.085; tubo([HT+eixo*.028,to],.0125,CROMO,g,18); av=to+V((.062,0,.012)); tubo([to,av],.0118,CROMO,g,16); tubo([to-eixo*.012,to+eixo*.014],.0150,CROMO,g,18); tubo([av+V((0,-.022,0)),av+V((0,.022,0))],.0175,CROMO,g,20)
gp=curva([av,av+V((.004,.10,.012)),av+V((-.004,.185,.055)),av+V((-.075,.265,.070)),av+V((-.19,.295,.058))],8); tubo(gp,.0111,CROMO,g,16); tubo([V((v.x,-v.y,v.z)) for v in gp],.0111,CROMO,g,16)
for s in(-1,1):
    e=[V((v.x,s*v.y,v.z)) for v in gp][-9:]; tubo(e,[.0165+(.0011 if i%2 else 0) for i in range(len(e))],PRETO,g,18); f=e[0]; dd=(e[0]-e[1]).normalized(); tubo([f+dd*.010,f+dd*.030],.0165,ALU,g,16); tubo(curva([f+dd*.02+V((.012,0,-.012)),f+V((.022,s*.004,-.030)),f-dd*.05+V((.012,s*.006,-.044)),f-dd*.095+V((.004,s*.006,-.046))],7),[.0050]*21+[.0062],ALU,g,10)
    alvo=F+(cr-F).normalized()*.374 if s>0 else T+(ST+V((-.07,0,-.13))-T).normalized()*.374; mm=f+dd*.05+V((.075,-s*.02,.012)); tubo(curva([f+dd*.030+V((.012,0,-.010)),mm,HT+V((.055,s*.030,-.01)),alvo] if s>0 else [f+dd*.030+V((.012,0,-.010)),mm,HT+V((.040,-.030,-.02)),(HT+ST)/2+V((0,-.008,-.024)),alvo],12),.0026,PRETO,g,8)
sn=[V((v.x,v.y,v.z)) for v in gp][-14]; torno([(0,.0),(.0,.024),(.006,.026),(.014,.021),(.018,.010),(.019,0)],(0,0,0),CROMO,g,28); o=G[g][-1]; o.data.transform(Matrix.Translation(sn+V((0,0,.012)))@Matrix.Rotation(pi/2,4,'X'))
# freio de sapata, para-lamas, refletor, bagageiro, descanso
def freio(c,d,g,m):
    a0=math.atan2(d.z,d.x); 
    for s in(-1,1): tubo(curva([V(c)+d*.372+V((0,s*.004,0)),V(c)+d*.360+V((0,s*.032,0)),V(c)+d*.330+V((0,s*.036,0)),V(c)+d*.303+V((0,s*.026,0))],7),.0052,ALU,g,10); caixa(V(c)+d*.303+V((0,s*.018,0)),(.050,.009,.010),BOR,g,Matrix.Rotation(-a0+pi/2,3,'Y'))
    tubo([V(c)+d*.372+V((-.016,0,0)),V(c)+d*.372+V((.020,0,0))],.0045,ACO,g,8)
freio(F,(cr-F).normalized(),g,0); freio(T,(ST+V((-.07,0,-.13))-T).normalized(),q,0)
def lama(c,a0,a1,g):
    n=44; vs=[]; fs=[]; pr=[(-.0245,-.012),(-.0235,-.003),(-.015,.004),(0,.0065),(.015,.004),(.0235,-.003),(.0245,-.012)]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for y,h in pr: r=.352+h; vs.append(V(c)+V((math.cos(a)*r,y,math.sin(a)*r)))
    for i in range(n):
        for k in range(6): a=i*7+k; fs.append((a,a+1,a+8,a+7))
    o=obj('lama',vs,fs,TINTA,g); o.modifiers.new('s','SOLIDIFY').thickness=.0011
    e=a0+(a1-a0)*(.12 if g=='garfo' else .88)
    for s in(-1,1): tubo([V(c)+V((0,s*.056,0)),V(c)+V((math.cos(e)*.342,s*.0245,math.sin(e)*.342))],.0020,CROMO,g,7)
lama(F,math.radians(205),math.radians(28),g); lama(T,math.radians(200),math.radians(-2) if 0 else math.radians(28),q)
a=math.radians(186); rp=T+V((math.cos(a)*.362,0,math.sin(a)*.362)); a=math.radians(172); rp=T+V((math.cos(a)*.372,0,math.sin(a)*.372)); caixa(rp,(.010,.052,.036),VERM,q,None,.004); caixa(HT+V((.042,0,.005)),(.010,.050,.032),BRAN,g,None,.004)
zb=.735
for s in(-1,1):
    tubo(curva([ST+V((-.03,s*.018,-.045)),V((-.27,s*.055,zb)),V((-.40,s*.062,zb)),V((-.555,s*.055,zb))],7),.0048,ACO,q,9); tubo([T+V((-.004,s*.070,.016)),V((-.45,s*.062,zb))],.0044,ACO,q,9)
for x in(-.30,-.37,-.44,-.51,-.555): tubo([V((x,-.058,zb)),V((x,.058,zb))],.0040,ACO,q,8)
tubo([V((-.55,0,zb+.001)),V((-.28,0,zb+.001))],.0040,ACO,q,8)
tubo(curva([V((-.085,.045,.292)),V((-.10,.075,.18)),V((-.115,.135,.022)),V((-.135,.150,.010))],8),.0062,ALU,q,10); caixa(V((-.088,.036,.292)),(.040,.030,.012),ALU,q)
# garrafa de água no quadro
dt=(HB-BB).normalized(); nn=V((-dt.z,0,dt.x)); g0=BB+dt*.17+nn*.055; tubo([g0+dt*x for x in(0,.004,.12,.128,.150,.158)],[.030,.0355,.0355,.030,.030,.022],mat('garrafa',(.05,.20,.36),.35),q,28); tubo([g0+dt*.158,g0+dt*.182],[.012,.009],PRETO,q,14)
for x in(.02,.075): tubo([g0+dt*x+(nn*math.cos(a)+V((0,1,0))*math.sin(a))*.0375 for a in[2*pi*i/24 for i in range(24)]],.0022,ALU,q,7,True)
# a corrente com cadeado, que decide se dá para levar: abraça roda de trás, quadro e o paraciclo
ct=V((-.235,0,.43)); aa=[]; 
for i in range(46): a=2*pi*i/46; aa.append(ct+V((math.cos(a)*.105+.02*math.sin(3*a),math.sin(a)*.082,.045*math.cos(a)-.030*math.sin(2*a))))
tubo(curva(aa+[aa[0]],3)[:-1],.0085,CAPA,'corrente_tranca',12,True); caixa(ct+V((-.02,.088,-.02)),(.040,.022,.048),TRAVA,'corrente_tranca',None,.004); caixa(ct+V((-.02,.0995,-.026)),(.010,.001,.014),PRETO,'corrente_tranca')
for o in G.pop('nada',[]): bpy.data.objects.remove(o)
PIV={'roda_f':F,'roda_t':T,'pedivela':BB,'garfo':HB}; tot=0; dep=bpy.context.evaluated_depsgraph_get()
for nome,l in G.items():
    for o in bpy.context.selected_objects: o.select_set(False)
    bpy.context.view_layer.update(); dep=bpy.context.evaluated_depsgraph_get()
    for o in l:
        if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dep)); o.modifiers.clear(); o.data=me
    for o in l: o.select_set(True)
    bpy.context.view_layer.objects.active=l[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=nome; o.data.name=nome; pv=PIV.get(nome)
    if pv is not None: o.data.transform(Matrix.Translation(-pv)); o.location=pv
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); o.data.calc_loop_triangles(); print(nome,len(o.data.loop_triangles)); tot+=len(o.data.loop_triangles); G[nome]=o
for nome,o in G.items():
    me=o.data; ca=me.color_attributes.new('uso','BYTE_COLOR','POINT'); mw=o.matrix_world
    for v in me.vertices:
        w=mw@v.co; h=max(0,min(1,(.42-w.z)/.42)); n=.5+.5*math.sin(w.x*61+math.sin(w.z*47)*2.1)*math.cos(w.y*83+w.z*29); s=1-(.10+.34*h)*(.35+.65*n); ca.data[v.index].color=(s,s*(1-.05*h),s*(1-.12*h),1)
for a in bpy.data.materials:
    if not a.use_nodes or a.name in('chao','ch'): continue
    nt=a.node_tree; p=nt.nodes['Principled BSDF']; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='uso'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[6].default_value=p.inputs['Base Color'].default_value; nt.links.new(vc.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],p.inputs['Base Color'])
G['roda_f'].parent=G['garfo']; G['roda_f'].matrix_parent_inverse=G['garfo'].matrix_world.inverted(); print('TRIANGULOS',tot)
bpy.ops.export_scene.gltf(filepath=S+'/magrela.glb',export_format='GLB',export_yup=True)
if len(sys.argv)>2:
    G['corrente_tranca'].hide_render='solta' in sys.argv; gr=obj('ch',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],mat('chao',(.16,.155,.15),.7),'ch'); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; sky=nt.nodes.new('ShaderNodeTexSky'); 
    try: sky.sky_type='MULTIPLE_SCATTERING'
    except Exception: pass
    sky.sun_elevation=math.radians(32); sky.sun_rotation=math.radians(215); nt.links.new(sky.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=.055
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; sc.render.engine='CYCLES'; sc.cycles.samples=40; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.resolution_x=1300; sc.render.resolution_y=860
    for i,(P,A,l) in enumerate([((.95,-2.35,1.05),(.09,0,.50),50),((.12,-.85,.52),(-.12,0,.33),50)]):
        cam.location=P; cam.rotation_euler=(V(A)-V(P)).to_track_quat('-Z','Y').to_euler(); cam.data.lens=l; cam.data.dof.use_dof=i==1; cam.data.dof.focus_distance=.8; cam.data.dof.aperture_fstop=5.6; sc.render.filepath=f'{sys.argv[2]}{i}.png'; bpy.ops.render.render(write_still=True)
