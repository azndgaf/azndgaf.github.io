# O alto do poste, que é a cara de São Paulo: média tensão na cruzeta, transformador, rede baixa na armação e o emaranhado de telefonia. Mesma origem do poste.py, encaixa em cima dele. Rua = -Y, fios correm em X.
# poste-alto.glb: tudo que é preso no poste. fio-vao.glb: os fios de um poste ao outro, 35 m, com a barriga certa; repete de poste em poste porque começa e acaba na mesma altura.
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); from ajuda import *
comeca(); random.seed(31); raio=lambda z:.165-.065*z/9.2; VAO=35.
FIO=mat('fio_preto',(.013,.013,.014),.42,0,.42,(.050,.045,.038),.35,0,.15); VEL=mat('fio_velho',(.036,.035,.034),.68,0,.6,(.085,.075,.060),.2,0,.5); BRA=mat('fio_branco',(.50,.48,.42),.5,0,.9,(.17,.14,.10),.3,0,.2); AZU=mat('fio_azul',(.030,.085,.20),.5,0,.7,(.08,.07,.055),.3); NU=mat('aluminio_nu',(.40,.41,.42),.42,1,.7,(.10,.09,.08),.4,0,.3,2); COB=mat('cobre_velho',(.17,.085,.045),.55,.8,.8,(.05,.13,.10),.2)
FITA=mat('fita_isolante',(.020,.019,.019),.52,0,.55,(.075,.067,.055),.2,0,.5,2); GAL=mat('galvanizado',(.40,.41,.42),.45,1,.8,(.16,.09,.05),.6,0,.2,1.4); FER=mat('ferrugem',(.105,.030,.010),.88,0,1.0,(.018,.009,.006),.2,0,1.3,9); TRA=mat('tinta_transformador',(.27,.30,.295),.46,0,.85,(.10,.075,.05),.6,0,.3,1.3); PRI=mat('fundo_tinta',(.33,.20,.13),.65,0,.7,(.16,.09,.05),.4,0,.2,3); POR=mat('porcelana',(.105,.030,.014),.19,0,.55,(.09,.075,.06),.9,.4); POL=mat('polimero',(.20,.205,.215),.62,0,.8,(.09,.08,.065),.5); MAD=mat('madeira_cruzeta',(.115,.088,.062),.86,0,.9,(.035,.028,.020),.2,0,1.7,2); PLA=mat('plastico_caixa',(.020,.021,.022),.48,0,.55,(.075,.067,.055),.8,0,.2); CIN=mat('plastico_cinza',(.26,.27,.265),.52,0,.9,(.11,.095,.07),.8,0,.2); TAG=mat('etiqueta_amarela',(.72,.50,.03),.5,0,.8,(.2,.16,.09),.4); PR=mat('tinta_preta',(.012,.012,.013),.55,0,.3); VDE=mat('conector_verde',(.03,.30,.10),.4,0,.4,gota=.3); NYL=mat('abracadeira',(.030,.030,.031),.45,0,.5,(.12,.1,.08),.3)
PIP=mat('pipa_papel',(.66,.035,.17),.75,0,.45,(.35,.12,.13),0); PI2=mat('pipa_papel_2',(.78,.52,.03),.75,0,.45,(.4,.3,.1),0); BAM=mat('bambu',(.40,.26,.11),.6,0,.5,gota=0); LIN=mat('linha',(.55,.54,.50),.7,0,.4,gota=0)
def cinta(z,ferros=True):   # cinta de aço em volta do concreto, com orelha e parafuso
    r=raio(z)+.003; n=64; vs=[];fs=[]
    for i in range(n):
        a=2*pi*i/n
        for e,h in((0,-.021),(.0055,-.021),(.0055,.021),(0,.021)): vs.append(V((math.cos(a)*(r+e),math.sin(a)*(r+e),z+h)))
    for i in range(n): fs+=[(i*4+k,((i+1)%n)*4+k,((i+1)%n)*4+k+1,i*4+k+1) for k in range(3)]
    obj('cinta',vs,fs,GAL)
    for s in(-1,1):
        for q in(-1,1): caixa((s*(r+.022),q*.012,z),(.040,.007,.042),GAL,.002)
        tubo([(s*(r+.024),-.045,z),(s*(r+.024),.050,z)],.0065,GAL,10); parafuso((s*(r+.024),-.016,z),(0,-1,0),.010,GAL); parafuso((s*(r+.024),.016,z),(0,1,0),.010,GAL)
def isol(perfil,c,eixo,m,n=26): return torno(perfil,c,eixo,m,n,'isolador')
def saia(n0,passo,r0,r1,ini=0,fim_=None):   # saia de isolador, uma embaixo da outra
    p=[(ini,0),(ini,r0)]
    for i in range(n0): z=ini+passo*(i+.25); p+=[(z,r0),(z+passo*.10,r1),(z+passo*.20,r1),(z+passo*.52,r0*1.12)]
    z=ini+passo*n0+passo*.3; return p+[(z,r0),(z,0)]
def cabo(P,r,m,n=7,k=8,torce=0): return tubo(curva(P,k),r,m,n)
def nyl(c,ax,r,m=NYL):   # abraçadeira de náilon com o rabo sobrando
    ax=V(ax).normalized(); u=ax.orthogonal().normalized(); w=ax.cross(u); q=2*pi*random.random(); P=[V(c)+(u*math.cos(a+q)+w*math.sin(a+q))*r for a in[2*pi*i/16 for i in range(17)]]; tubo(P,.0013,m,5); e=(P[0]-V(c)).normalized(); L=random.uniform(.02,.08); caixa(P[0]+e*.002,(.005,.005,.005),m,.001); tubo(curva([P[0],P[0]+e*L*.5+V((0,0,-.005)),P[0]+e*L+V((random.uniform(-.02,.02),0,-L*.5))],4),.0011,m,4)
def fita(P,r,volta=9,solta=True):   # fita isolante velha: volta por cima de volta, ponta solta
    P=curva(P,6); L=[0]
    for a,b in zip(P,P[1:]): L.append(L[-1]+(b-a).length)
    tubo(P,[r*(1.10+.10*((l/L[-1]*volta)%1)+.05*noise.noise(p*90))*(.86 if i in(0,len(P)-1) else 1) for i,(l,p) in enumerate(zip(L,P))],FITA,12)
    if solta: q=P[-2]; d=V((random.uniform(-.4,.4),-.5,-1)).normalized(); vs=[]; l_=random.uniform(.03,.09)
    if solta:
        for i in range(9): t=i/8; c=q+V((0,-r,0))+d*l_*t+V((.012*math.sin(t*5),.008*math.sin(t*7),0)); u=V((math.cos(t*2.4),math.sin(t*2.4),.2)).normalized()*.0085; vs+=[c-u,c+u]
        obj('ponta',vs,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(8)],FITA)
# ---------- onde cada fio se apoia no poste (y, z, raio, flecha, matéria)
MT=[(-.42,8.735),(.38,8.735),(.85,8.735)]; BT=[(-.235,7.16-.20*i) for i in range(4)]; XM=.165
TEL=[]
for i in range(19): TEL.append((-raio(5.4)-.045-.012*(i%4)-random.uniform(0,.05),5.62-.036*i+random.uniform(-.018,.018),random.choice((.0042,.0055,.0065,.0085,.011)),random.uniform(.38,1.15),random.choice((FIO,FIO,FIO,VEL,VEL,BRA if i%5==0 else FIO,AZU if i==7 else VEL))))
def barriga(i,x):   # posição do fio de telefonia i a x metros do poste (qualquer lado)
    y,z,r,f,m=TEL[i]; t=(x%VAO)/VAO; o=noise.noise(V((t*9,i*3.1,0)))*.10*math.sin(pi*t); return V((x,y+o+.05*math.sin(t*pi*2+i)*math.sin(pi*t),z-4*f*t*(1-t)+.05*noise.noise(V((t*14,i*2.7,4)))*math.sin(pi*t)))
# ---------- média tensão: cruzeta de madeira, isolador de pino, amarração
ZC=8.50; r_=raio(ZC); caixa((r_+.055,0,ZC),(.090,1.98,.115),MAD,.006); cinta(ZC); parafuso((r_+.10,0,ZC),(1,0,0),.013,GAL); caixa((r_+.1005,0,ZC),(.004,.07,.07),GAL,.001)
for s in(-1,1): tubo([(r_+.105,s*.52,ZC-.02),(r_+.06,s*.10,ZC-.52)],.0,GAL,4); M=(V((r_+.108,s*.55,ZC)),V((raio(ZC-.5)+.012,s*.02,ZC-.50))); d=M[1]-M[0]; caixa((M[0]+M[1])/2,(.006,.038,d.length),GAL,.001,d.to_track_quat('Z','X').to_matrix()); parafuso(M[0]+V((.003,0,0)),(1,0,0),.010,GAL)
cinta(ZC-.50)
for y,z in MT:
    b=ZC+.0575; tubo([(XM,y,ZC-.09),(XM,y,b+.09)],.0095,GAL,12); torno([(0,.026),(.006,.026),(.006,.01)],(XM,y,b),(0,0,1),GAL,18); isol([(.045,.018),(.040,.052),(.046,.072),(.056,.074),(.078,.045),(.080,.058),(.090,.060),(.112,.036),(.128,.034),(.134,.040),(.142,.040),(.148,.030),(.158,.028),(.166,.034),(.176,.034),(.186,.024),(.190,0)],(XM,y,b),(0,0,1),POR,36)
    P=[V((XM+a,y,z-4*.36*(abs(a)/VAO)*(1-abs(a)/VAO))) for a in[-.16+.02*i for i in range(17)]]; tubo([p+V((0,math.cos(i*1.9)*.0068,math.sin(i*1.9)*.0068)) for i,p in enumerate([P[0].lerp(P[-1],k/60) for k in range(61)])],.0018,NU,5); tubo([(XM+.031*math.cos(a),y+.031*math.sin(a),z-.012) for a in[2*pi*i/20 for i in range(21)]],.0024,NU,6)
# ---------- chaves fusíveis e para-raios na segunda cruzeta
Z2=7.98; r2=raio(Z2); caixa((r2+.05,.12,Z2),(.080,1.50,.10),MAD,.006); cinta(Z2); CH=[(-.42,),(.30,),(.72,)]; cof=[]
for k,(y,) in enumerate(CH):
    x=r2+.115; e=V((.34,0,1)).normalized(); c=V((x+.045,y,Z2-.19)); caixa((x+.01,y,Z2+.0),(.07,.045,.012),GAL,.002); tubo([(x,y,Z2),(x+.05,y,Z2-.0),(x+.095,y,Z2+.005)],.008,GAL,8); isol(saia(6,.045,.022,.047),c,e,POR,28); top=c+e*.31; bas=c-e*.015
    caixa(top+V((.035,0,.0)),(.09,.032,.010),GAL,.002); caixa(bas+V((.045,0,-.005)),(.11,.032,.012),GAL,.002); tubo([bas+V((.095,0,.012)),top+V((.075,0,.020))],.0125,CIN,14); torno([(0,.017),(.03,.017),(.036,.011),(.036,0)],top+V((.075,0,.005)),(0,0,1),COB,16); tubo([top+V((.10+.014*math.cos(a),0,.028+.014*math.sin(a))) for a in[2*pi*i/14 for i in range(15)]],.0025,GAL,6); cof.append((top,bas+V((.09,0,-.01))))
    q=MT[k]; w=V((XM+.30,q[0],q[1]-.012)); cabo([w,w+V((.03,0,-.10)),V((w.x-.02,(w.y+top.y)/2,(w.z+top.z)/2+.02)),top+V((.05,0,.08)),top+V((.02,0,.01))],.0048,FIO,8); caixa(w+V((0,0,.004)),(.05,.024,.034),NU,.004); parafuso(w+V((0,-.012,0)),(0,-1,0),.006,GAL)
# ---------- transformador: tanque com aleta, tampa, bucha, olhal, placa, número
TX,TY,TZ=.0,.52,7.02; TW,TD,TH=.60,.36,.66
def tanque(e,z0,z1,m,r=.07,n=12,nome='tanque',nz=1):
    pr=[]
    for sx,sy,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)):
        for i in range(n+1): a=a0+pi/2*i/n; pr.append((sx*(TW/2-r)+(r+e)*math.cos(a),sy*(TD/2-r)+(r+e)*math.sin(a)))
    k=len(pr); vs=[V((TX+x*(1-0*q),TY+y,z0+(z1-z0)*q/nz)) for q in range(nz+1) for x,y in pr]; fs=[(q*k+i,q*k+(i+1)%k,(q+1)*k+(i+1)%k,(q+1)*k+i) for q in range(nz) for i in range(k)]+[tuple(range(k))[::-1],tuple(range(nz*k,nz*k+k))]; o=obj(nome,vs,fs,m); b=o.modifiers.new('b','BEVEL'); b.width=.004; b.segments=2; b.limit_method='ANGLE'; o.modifiers.new('w','WEIGHTED_NORMAL'); return o
tanque(0,TZ-TH/2,TZ+TH/2,TRA); tanque(.022,TZ+TH/2,TZ+TH/2+.010,TRA); tanque(.024,TZ+TH/2+.013,TZ+TH/2+.024,TRA); tanque(.018,TZ+TH/2+.009,TZ+TH/2+.014,PR); tanque(-.03,TZ-TH/2-.035,TZ-TH/2,TRA)
for i in range(18):   # parafuso da tampa
    a=2*pi*i/18; x,y=math.cos(a),math.sin(a); k=min((TW/2+.010)/max(abs(x),1e-6),(TD/2+.010)/max(abs(y),1e-6)); parafuso((TX+x*k*.985,TY+y*k*.985,TZ+TH/2+.024),(0,0,1),.0075,GAL)
def aleta(c,dx,dy,h,w):   # radiador: chapa ondulada soldada
    caixa(c,(w if dx else .010,w if dy else .010,h),TRA,.004,seg=2)
for s in(-1,1):
    for i in range(7): aleta((TX+s*(TW/2+.055),TY-.135+.045*i,TZ-.02),1,0,.50,.115)
    for z in(TZ+.20,TZ-.24): tubo([(TX+s*(TW/2+.06),TY-.15,z),(TX+s*(TW/2+.06),TY+.15,z)],.016,TRA,12)
for i in range(9): aleta((TX-.20+.05*i,TY+TD/2+.05,TZ-.02),0,1,.50,.105)
for s in(-1,1): caixa((TX+s*.23,TY-.02,TZ+TH/2-.02),(.010,.07,.10),TRA,.003); tubo([(TX+s*.262,TY-.02+.022*math.cos(a),TZ+TH/2+.045+.022*math.sin(a)) for a in[2*pi*i/16 for i in range(17)]],.007,TRA,8)
HV=[V((TX-.17+.17*i,TY+.07,TZ+TH/2+.024)) for i in range(3)]
for i,b in enumerate(HV):   # bucha de alta, espaçador e para-raio
    torno([(0,.046),(.008,.046),(.014,.034)],b,(0,0,1),GAL,24); isol(saia(4,.046,.023,.050,.010),b,(0,0,1),POR,30); tubo([b+V((0,0,.19)),b+V((0,0,.262))],.0065,COB,10); parafuso(b+V((0,0,.222)),(0,0,1),.011,COB); a=b+V((0,.155,-.03)); caixa(a+V((0,-.03,-.012)),(.035,.11,.006),GAL,.001); isol(saia(6,.030,.019,.041),a,(0,0,1),POL,24); tubo([a+V((0,0,.20)),a+V((0,0,.235))],.005,GAL,8)
    cabo([a+V((0,0,.225)),a+V((0,-.03,.27)),b+V((0,.05,.29)),b+V((0,0,.245))],.0035,NU,6); q=cof[i][1]; cabo([q,q+V((.03,.01,-.12)),q.lerp(b+V((0,0,.25)),.5)+V((.10,-.04,-.10)),b+V((.06,-.05,.32)),b+V((0,0,.25))],.0048,FIO,8); cabo([a+V((0,0,-.02)),a+V((.012,.03,-.05)),V((a.x+.02,TY+TD/2+.012,TZ+.275)),V((a.x+.02,TY+TD/2-.002,TZ+.262))],.003,COB,6)
LV=[V((TX-.21+.14*i,TY-TD/2,TZ+.20)) for i in range(4)]
for i,b in enumerate(LV):   # bucha de baixa e cabo grosso até a armação, com sobra
    e=V((0,-1,.25)).normalized(); torno([(0,.030),(.006,.030),(.010,.022)],b,e,GAL,20); isol(saia(2,.024,.017,.028,.008),b,e,POR,22); t=b+e*.09; caixa(t,(.030,.045,.008),COB,.002); parafuso(t+V((0,0,.004)),(0,0,1),.007,COB)
    y,z=BT[i]; s=-1 if i<2 else 1; wx=.42+.07*i; w=V((s*wx,y-.030,z-4*(.46+.035*i)*(wx/VAO)*(1-wx/VAO)-.010)); g=s*(raio(7)+.10+.035*i)
    cabo([t,t+V((s*.03,-.05,.03)),V((g*1.05,.10+.02*i,TZ+.02-.05*i)),V((g*1.2,-.06,TZ-.20-.06*i)),V((w.x-s*.17,-.17,z-.15)),V((w.x-s*.085,-.22,z-.23)),w+V((-s*.012,.01,-.12)),w],.0085,FIO,9); caixa(w+V((0,0,.010)),(.062,.030,.040),PLA,.005); [parafuso(w+V((a,0,.030)),(0,0,1),.0055,GAL) for a in(-.015,.015)]; i in(0,3) and fita([w+V((-s*.05,.02,-.09)),w+V((-s*.02,.01,-.05)),w+V((0,0,-.012))],.0105,7)
FR=lambda u,w,e=.0006:V((TX-u,TY+TD/2+.0-0+e,TZ+w))
SL=lambda u,w,e=.0008:V((TX+u,TY-TD/2-e,TZ+w))
pinta('75',(-.0,-.06),.15,PR,SL,.3,.62,4,.01,.002); pinta('13.8 kV',(0,-.185),.045,PR,SL,.3,.62,5,.008); caixa((TX+.20,TY-TD/2-.002,TZ-.02),(.085,.003,.11),NU,.001); [pinta(q,(.20,-.02+.036-.018*i),.0125,PR,lambda u,w:V((TX+u,TY-TD/2-.0042,TZ+w)),.075,.8,i,.004) for i,q in enumerate(('TRANSFORMADOR','75 kVA  60 Hz','220/127 V','óleo 95 L','3 fases'))]
torno([(0,.020),(.02,.020),(.022,.013),(.045,.013),(.047,.018),(.060,.018),(.062,0)],(TX+.24,TY-TD/2,TZ-TH/2+.06),(0,-1,0),COB,18)
for _ in range(16): descasca(SL,(random.uniform(-.24,.24),random.choice((random.uniform(-.32,-.24),random.uniform(-.3,.3)))),random.uniform(.03,.11),random.uniform(.03,.09),random.random()*90,PRI,FER)
for z in(TZ+.22,TZ-.22):   # suporte no poste
    cinta(z); r=raio(z); [caixa((s*.075,(r+TY-TD/2)/2-.02,z),(.010,TY-TD/2-r+.06,.075),GAL,.002) for s in(-1,1)]; caixa((0,r+.010,z),(.19,.010,.10),GAL,.002); caixa((0,TY-TD/2-.006,z),(.22,.010,.08),GAL,.002); [parafuso((s*.09,TY-TD/2-.011,z+q),(0,-1,0),.009,GAL) for s in(-1,1) for q in(-.022,.022)]
# ---------- rede baixa: armação com quatro roldanas
yb=-.235; caixa((0,-raio(6.9)-.012,6.86),(.046,.010,.80),GAL,.002); [cinta(z) for z in(7.20,6.50)]
for y,z in BT:
    for q in(-.045,.045): caixa((0,(y-raio(z))/2-.012,z+q),(.040,abs(y)-raio(z)+.035,.006),GAL,.001)
    tubo([(0,y,z-.062),(0,y,z+.066)],.007,GAL,10); torno([(0,.012),(.006,.012),(.007,.007)],(0,y,z+.062),(0,0,1),GAL,14); isol([(-.038,.012),(-.036,.036),(-.028,.040),(-.018,.036),(-.008,.025),(.008,.025),(.018,.036),(.028,.040),(.036,.036),(.038,.012)],(0,y,z),(0,0,1),POR,30); tubo([V((.032*math.cos(a),y+.032*math.sin(a),z+.004*math.sin(a*2))) for a in[pi+.9*0+2*pi*i/18 for i in range(19)]],.0022,NU,5)
# ---------- telefonia: cinta, gancho, rolo de sobra, caixa de emenda, fio que vai e volta
[cinta(z) for z in(5.66,5.34,5.02)]
for z,a in((5.66,-1.9),(5.66,-1.2),(5.34,-2.1),(5.34,-1.0),(5.02,-1.57)):
    r=raio(z)+.006; e=V((math.cos(a),math.sin(a),0)); c=e*r+V((0,0,z)); tubo(curva([c,c+e*.05,c+e*.085+V((0,0,.012)),c+e*.10+V((0,0,.045)),c+e*.075+V((0,0,.060))],5),.006,GAL,9)
def perto(i,x): return barriga(i,x)
def rolo(c,R,voltas,r,m,vira=0,tomba=0,i0=None,i1=None):   # sobra enrolada e pendurada: cada volta de um tamanho
    c=V(c); s=random.random()*50; u=V((math.cos(vira),math.sin(vira),0)); w=V((-math.sin(vira)*math.sin(tomba),math.cos(vira)*math.sin(tomba),math.cos(tomba))); f=u.cross(w); P=[]; n=int(voltas*40)
    NO=(1.45,3.6,5.6); mei=lambda a:c+u*math.cos(a)*R*.93+w*(math.sin(a)*R*1.06-.03*(1-math.sin(a)))
    for k in range(n+1):
        a=2*pi*k/40+1.2; v=k/40; sol=min(1,min(abs((a-t+pi)%(2*pi)-pi) for t in NO)/1.0); sol=sol*sol*(3-2*sol); j=int(v+.5); ap=r*1.05*math.sqrt(j); g=j*2.4; ra=u*math.cos(a)+w*math.sin(a)
        P.append(mei(a)+ra*(ap*math.cos(g)*(1-sol)+sol*R*(.17*noise.noise(V((v*.9,s,0)))+.05*noise.noise(V((a*1.3,s,3)))+.05*math.sin(v*2)))+f*(ap*math.sin(g)*(1-sol)+sol*(.045*noise.noise(V((v*1.3,s,7)))+.012*math.sin(a*2+s))))
    if i0 is not None: a=[perto(i0,x) for x in(-1.5,-1.0,-.6)]; P=[V(q) for q in curva(a+[a[-1].lerp(P[0],.55)+V((0,-.02,-.06)),P[0]],6)][:-1]+P
    if i1 is not None: b=[perto(i1,x) for x in(.55,1.0,1.5)]; P=P+[V(q) for q in curva([P[-1],P[-1].lerp(b[0],.5)+V((0,-.03,-.07))]+b,6)][1:]
    tubo(P,r,m,7)
    for a in NO:
        q=mei(a); t=(-u*math.sin(a)+w*math.cos(a)).normalized(); ra=u*math.cos(a)+w*math.sin(a); g=r*(1.05*math.sqrt(voltas)+1.0)+.0015; h=random.uniform(.022,.045)
        if random.random()<.6: fita([mei(a-h/R),q,mei(a+h/R)],g,random.randint(5,8))
        else: nyl(q,t,g)
YP=-raio(5.3)-.10
for z,a in((5.66,-1.9),(5.66,-1.2),(5.34,-2.1),(5.34,-1.0),(5.02,-1.57)):
    e=V((math.cos(a),math.sin(a),0)); h=e*(raio(z)+.006+.085)+V((0,0,z+.014)); i=min(range(19),key=lambda i:abs(perto(i,h.x).z-(z-.07))); q=perto(i,h.x); g=TEL[i][2]+.0025
    tubo(curva([h+V((-.010,0,.004)),h+V((0,-.004,.010)),h+V((.010,0,.0)),q+V((g,-.002,g)),q+V((g*.4,-g,-g*.6)),q+V((-g*.4,-g*.2,-g)),q+V((-g,.002,g)),h+V((-.010,0,.004))],5),.0021,NU,6)
    tubo([q+V((-.09+.18*k/80,math.cos(k*1.1)*(g+.001),math.sin(k*1.1)*(g+.001))) for k in range(81)],.0014,NU,5)
rolo((-.02,YP-.045,5.20),.215,7,.0055,FIO,.05,.10,2,5); rolo((.20,YP-.02,5.06),.165,6,.0042,VEL,-.35,.12,8,9); rolo((-.23,YP+.01,5.12),.185,5,.0065,FIO,.42,.08,11,None); rolo((.06,YP-.085,4.93),.140,8,.0032,BRA,-.1,.16,0,10); rolo((-.10,YP-.075,5.36),.120,5,.0042,AZU,.15,.05,7,7); rolo((.33,YP+.07,5.33),.200,4,.0085,FIO,-.75,.05,None,3)
def torpedo(c,ax,L,R,m=PLA):   # caixa de emenda: domo com nervura, abraçadeira, boca com quatro cabos
    ax=V(ax).normalized(); pr=[(0,0),(.0,R*.80),(.03,R*.92),(.035,R*1.10),(.060,R*1.10),(.064,R*.96)]+[(.064+(L-.11)*q/12,R*(.96-.10*q/12)) for q in range(1,13)]+[(L-.046+.046*math.sin(pi/2*q/7),R*.86*math.cos(pi/2*q/7)) for q in range(1,8)]; torno(pr,c,ax,m,36,'torpedo'); u=ax.orthogonal().normalized(); w=ax.cross(u)
    for k in range(10): a=k*.6283; e=u*math.cos(a)+w*math.sin(a); tubo([V(c)+ax*(.075+(L-.13)*t)+e*R*(.965-.10*t) for t in(0,.33,.66,1)],.0042,m,6)
    tubo([V(c)+ax*.048+(u*math.cos(a)+w*math.sin(a))*R*1.12 for a in[2*pi*i/36 for i in range(37)]],.0045,GAL,7); return V(c),ax,u,w
def boca(T,R,destinos):
    c,ax,u,w=T
    for k,(d,r,m) in enumerate(destinos): a=k*1.5708+.6; q=c+(u*math.cos(a)+w*math.sin(a))*R*.45; torno([(-.032,r*1.25),(-.030,r*1.7),(.002,r*1.9)],q,ax,m if k%2 else PLA,14); cabo([q+ax*.02,q-ax*.07,q-ax*.13+V((0,-.02,-.05))]+d,r,m,8,7)
T1=torpedo((.52,YP-.035,5.40),(1,.04,.03),.44,.062); boca(T1,.062,[([V((.30,YP-.10,5.22)),V((-.05,YP-.12,5.28)),perto(6,-.7),perto(6,-1.3)],.0085,FIO),([V((.26,YP-.05,5.40)),V((.0,YP-.06,5.48)),perto(4,-.7),perto(4,-1.2)],.0065,VEL),([V((.28,YP-.11,5.10)),V((.45,YP-.10,4.98)),perto(12,.95),perto(12,1.5)],.0065,FIO),([V((.24,YP-.03,5.25)),V((.40,YP+.02,5.18)),perto(14,1.1),perto(14,1.6)],.0055,FIO)]); nyl((.66,YP-.035,5.408),(1,0,0),.072); nyl((.86,YP-.03,5.415),(1,0,0),.066)
T2=torpedo((-.50,YP-.02,5.02),(-.25,0,1),.36,.055,CIN); boca(T2,.055,[([V((-.40,YP-.05,4.72)),V((-.18,YP-.10,4.70)),V((-.02,YP-.08,4.95))],.0085,FIO),([V((-.60,YP-.03,4.75)),V((-.78,YP,4.95)),perto(15,-1.1),perto(15,-1.6)],.0065,FIO),([V((-.44,YP,4.66)),V((-.12,YP-.02,4.62)),V((.18,YP-.02,4.80)),perto(16,.8),perto(16,1.4)],.0055,VEL),([V((-.52,YP-.06,4.62)),V((-.30,YP-.05,4.52)),V((-.17,YP-.03,4.60)),V((.20,YP-.04,4.72)),perto(17,.75),perto(17,1.3)],.0045,BRA)])
for d in(.13,.27):
    c=T2[0]+T2[1]*d; i=min(range(19),key=lambda i:abs(perto(i,c.x).z-c.z)); q=perto(i,c.x); g=TEL[i][2]+.002; n=q-c; n.z=0; n=n.normalized() if n.length>.01 else V((0,1,0)); e=T2[1].cross(n).normalized(); R=.062; tubo(curva([q+n*g]+[c+(n*math.cos(a)+e*math.sin(a))*R for a in[.5+(2*pi-1)*k/14 for k in range(15)]]+[q+n*g],4),.0022,NU,6)
# caixa de atendimento com os conectores
CX=V((.155,-raio(4.55)-.075,4.50)); caixa(CX,(.235,.105,.30),CIN,.012); caixa(CX+V((0,-.056,0)),(.242,.014,.307),CIN,.006); caixa(CX+V((0,-.066,.02)),(.17,.004,.16),CIN,.002); [caixa(CX+V((s*.124,-.045,z)),(.014,.05,.034),PLA,.003) for s in(-1,) for z in(-.09,.09)]; caixa(CX+V((.122,-.050,0)),(.012,.030,.05),GAL,.002); cinta(4.62); cinta(4.40)
pinta('linha cruzada',(0,.045),.030,PR,lambda u,w:CX+V((u,-.0684,w)),.15,.72,3,.006); pinta('CX 0118 · 16 p',(0,-.005),.017,PR,lambda u,w:CX+V((u,-.0684,w)),.15,.8,3,.005)
for i in range(8):
    q=CX+V((-.096+.0274*i,-.022,-.150)); torno([(0,.0085),(-.016,.0085),(-.017,.0065),(-.034,.0060),(-.036,.004)],q,(0,0,1),VDE if i%3 else PLA,12)
    if i in(2,6): continue
    d=random.uniform(.05,.16); s=-1 if i<4 else 1; k=(9+i)%19; m=random.choice((FIO,FIO,BRA)); cabo([q+V((0,0,-.03)),q+V((0,-.005,-.08)),q+V((s*.03,-.03,-.08-d)),q+V((s*(.10+.02*i),-.05,-.03-d)),V((s*(.24+.02*i),YP-.04,4.62+.05*i)),V((s*.45,YP-.02,5.0+.02*i)),perto(k,s*.95),perto(k,s*1.5)],.0026,m,6,8)
# fio que cruza a frente do poste em curva mole
for k in range(17):
    i,j=random.randrange(19),random.randrange(19); d=random.choice((.05,.10,.16,.28,.45)); r=random.choice((.0028,.0035,.0045,.0060)); m=random.choice((FIO,FIO,VEL,VEL,BRA)); a=perto(i,-random.uniform(.8,1.2)); b=perto(j,random.uniform(.8,1.2)); y=YP-random.uniform(-.03,.09); z=min(a.z,b.z); cabo([perto(i,a.x-.5),a,V((-.42,y+.02,z-d*.6+random.uniform(-.04,.04))),V((-.12+random.uniform(-.1,.1),y-.03,z-d)),V((.20+random.uniform(-.1,.1),y-.01,z-d*.85)),V((.52,y+.02,z-d*.4)),b,perto(j,b.x+.5)],r,m,6,9)
for k in range(9): x=random.choice((-1,1))*random.uniform(.55,1.45); i=random.randrange(3,15); p=(perto(i,x)+perto(i+1,x))/2; g=(perto(i,x)-p).length+max(TEL[i][2],TEL[i+1][2])+.001; nyl(p,(1,0,0),g) if k%2 else fita([perto(i,x-.07),perto(i,x),perto(i,x+.08)],TEL[i][2]+.0035,14)
for i,x in((3,-.95),(6,.80),(10,-1.25),(13,1.15)): p=perto(i,x); caixa(p+V((0,-.004,-.045)),(.075,.0018,.050),TAG,.0005,Matrix.Rotation(random.uniform(-.3,.3),3,'Y')); nyl(p,(1,0,0),TEL[i][2]+.002); pinta('0555-01%02d'%random.randint(10,99),(0,0),.012,PR,lambda u,w,p=p:p+V((u,-.0052,-.045+w)),.06,.8,i,.005)
# ponta cortada, pendurada, com o miolo aparecendo
for x,y,z0,z1,r,m in((-.30,YP-.07,5.0,3.62,.0065,FIO),(.08,YP-.10,4.9,4.05,.0045,VEL),(.40,YP-.03,5.15,4.22,.0055,FIO)):
    i=min(range(19),key=lambda i:abs(perto(i,x).z-z0-.06)); w=perto(i,x); g=TEL[i][2]+r; nyl(perto(i,x-.13),(1,0,0),g+.001); P=[perto(i,x-.16)+V((0,-g,0)),perto(i,x-.08)+V((0,0,g)),w+V((-.02,g,0)),w+V((0,-g*.6,-g)),V((x+.01,w.y-.02,w.z-.10)),V((x+.03,y-.02,(z0+z1)/2+.1)),V((x-.02,y-.01,(z0+z1)/2-.15)),V((x+.015,y-.02,z1+.1)),V((x+.05,y-.03,z1))]; cabo(P,r,m,8,13)
    for k in range(5): a=k*1.2566; e=V((math.cos(a),math.sin(a),0)); q=P[-1]; cabo([q-V((0,0,.004))*0+e*r*.3,q+V((.012,-.006,-.018))+e*r*.8,q+V((.02,-.01,-.035-.006*k))+e*.009],.0007,COB if k%2 else BRA,4,3)
# fio terra descendo o poste
A0=1.0; parafuso((.13,TY-TD/2,TZ-TH/2+.045),(0,-1,0),.010,COB); tubo(curva([V((.13,TY-TD/2-.008,TZ-TH/2+.045)),V((.135,TY-TD/2-.030,TZ-TH/2+.01)),V((.125,TY-TD/2-.07,TZ-TH/2-.09))]+[V((math.cos(A0)*(raio(z)+.005),math.sin(A0)*(raio(z)+.005),z)) for z in(6.3,5.6,4.8,4.0,3.2)],8),.0035,COB,7)
# pipa enroscada no fio de telefonia, com a rabiola
pc=perto(1,1.75)+V((.02,-.05,-.12)); Rm=(Matrix.Rotation(.35,3,'Z')@Matrix.Rotation(.5,3,'Y')@Matrix.Rotation(-.25,3,'X')); ab=lambda u,w:abs(u)/.21+(w/.20 if w>0 else -w/.27); p,f=grade(.44,.50,34,38); PQ=lambda u,w,e=0:pc+Rm@V((u,-.012*(1-ab(u,w))-.006*noise.noise(V((u*14,w*14,2)))-e,w-.02)); rs=lambda u,w:min(1-ab(u,w),noise.noise(V((u*8,w*8,5)))+.30*noise.noise(V((u*40,w*40,5)))+.36)
for m,g in((PIP,lambda u,w:min(rs(u,w),-u*1.0-.0)),(PI2,lambda u,w:min(rs(u,w),u))): a,b=corta(p,f,g); obj('pipa',[PQ(u,w) for u,w in a],b,m)
tubo([PQ(0,.21,-.003),PQ(0,0,-.003),PQ(0,-.27,-.003)],.0022,BAM,5); tubo(curva([PQ(-.21,0,-.003),PQ(-.11,.035,-.003),PQ(0,.045,-.003),PQ(.11,.035,-.003),PQ(.21,0,-.003)],4),.0016,BAM,5); L=[PQ(0,-.27)]; [L.append(L[-1]+V((.03*math.sin(i*.8)+.012,.015*math.cos(i*1.1),-.052))) for i in range(22)]; L=curva(L,3); tubo(L,.0008,LIN,4); cabo([PQ(0,.05),PQ(.0,.10)+V((-.05,-.06,.10)),perto(1,1.55)+V((0,-.01,.012)),perto(3,1.35)+V((0,-.012,-.01)),perto(6,1.42)+V((0,-.02,-.25))],.0007,LIN,4)
for i in range(3,len(L)-1,3):
    for s in(-1,1): c=L[i]; d=V((s,random.uniform(-.4,.4),-.5)).normalized(); w=V((0,0,.008)); q=[c+d*.045*t+V((0,.006*math.sin(t*5+i),-.012*t*t)) for t in(0,.33,.66,1)]; obj('fitinha',[a+z for a in q for z in(-w,w)],[(k*2,k*2+1,k*2+3,k*2+2) for k in range(3)],PIP if i%2 else PI2)
from collections import Counter
CT=Counter()
for q in G:
    for f in q.data.polygons: CT[q.name.split('.')[0]]+=len(f.vertices)-2
print(CT.most_common(14)); alto=fim('poste_alto','/tmp/p/x.glb')
def suja(o):   # poeira de cima e fuligem embaixo, em vez da sujeira de pé
    me=o.data; c=[]
    for n,q in[(v.normal.z,v.co.copy()) for v in me.vertices]: s=max(.45,min(1,.80+.20*n+.10*noise.noise(q*11))); c+=[s,s*.99,s*.965,1]
    me.color_attributes['uso'].data.foreach_set('color',c)
def sai(o,arq): uv_leve(o); suja(o); [q.select_set(False) for q in bpy.context.selected_objects]; o.select_set(True); bpy.ops.export_scene.gltf(filepath=arq,export_format='GLB',export_yup=True,use_selection=True); compacta(arq)
sai(alto,'poste-alto.glb')
# ---------- o vão: do poste até o próximo, na mesma altura
G.clear(); K=110
def vao(f,r,m,n=6): tubo([f(VAO*(i/K)) for i in range(K+1)],r,m,n)
par=lambda x0,y,z,f,s:(lambda x:V((x0+x,y+.03*noise.noise(V((x*.15,s,0)))*math.sin(pi*x/VAO),z-4*f*(x/VAO)*(1-x/VAO))))
for i,(y,z) in enumerate(MT): vao(par(XM,y,z,.36+.02*i,i),.0062,NU,8)
for i,(y,z) in enumerate(BT): vao(par(0,y-.030,z,.46+.035*i,9+i),.0075,[FIO,FIO,FIO,NU][i],8)
for i,(y,z,r,f,m) in enumerate(TEL): vao(lambda x,i=i:perto(i,x) if x<VAO else V((VAO,*perto(i,0)[1:])),r,m,6)
for k in range(5):   # fio fino enrolado num mais grosso
    i=(2,5,9,12,16)[k]; q=[]; n=420
    for a in range(n+1): x=VAO*a/n; c=perto(i,x) if a<n else V((VAO,*perto(i,0)[1:])); t=x*2*pi/(1.1+.35*k); g=(TEL[i][2]+.0045)*(1+1.8*max(0,noise.noise(V((x*.7,k,0)))))*(1 if 0<a<n else 1); q.append(c+V((0,math.cos(t),math.sin(t)))*g)
    tubo(q,.0032,VEL if k%2 else FIO,5)
for x in(4.2,9.7,16.5,22.8,29.4): i=random.randrange(2,14); p=(perto(i,x)+perto(i+1,x))/2; g=(perto(i,x)-p).length+.010; nyl(p,(1,0,0),min(.05,g))
p=perto(4,12.0); q=perto(4,12.55); T=torpedo(p+V((0,0,-.050)),(q-p),.40,.045); nyl(p.lerp(q,.35)+V((0,0,-.03)),(1,0,0),.055); nyl(p.lerp(q,.7)+V((0,0,-.03)),(1,0,0),.052); cabo([p+V((.01,0,-.05)),p+V((-.10,-.01,-.09)),perto(4,11.6)+V((0,0,-.03)),perto(4,11.2)],.006,FIO,7); p=perto(2,20.2); fita([p-V((.10,0,0)),p,perto(2,20.32)],.011,12)
v1=fim('fio_vao','/tmp/p/x.glb'); sai(v1,'fio-vao.glb')
if len(sys.argv)>1:
    s=bpy.context.scene; q=bpy.data.objects.new('v2',v1.data); q.location=(-VAO,0,0); s.collection.objects.link(q); bpy.ops.import_scene.gltf(filepath=AQ+'/../../unreal/exporta/rua/poste.glb')
    CON=mat('concreto_f',(.23,.222,.205),.78,0,.95,(.045,.041,.034),.45,0,1.3)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.name not in(alto.name,v1.name,'v2'):
            for l in o.material_slots:
                if l.material and l.material.name.split('.')[0]=='concreto': l.material=CON
    def luz(p,e,c,t,al): d=bpy.data.lights.new('k','AREA'); d.energy=e; d.color=c; d.size=t; o=bpy.data.objects.new('k',d); o.location=p; o.rotation_euler=(V(al)-V(p)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(o)
    luz((-2.2,-3.2,4.4),75,(1,.78,.52),.6,(0,0,5.6)); luz((2.6,-2.6,7.6),85,(1,.80,.56),.5,(0,.2,6.6)); luz((2.2,2.6,5.0),60,(.5,.72,1),1.2,(0,0,6.2)); luz((-1.6,2.4,8.6),60,(.55,.74,1),1.0,(0,.3,7.2))
    CA=[((-1.7,-3.3,2.6),(.10,.0,6.55),34,0),((-.62,-1.02,4.86),(.0,-.16,5.18),30,0),((.95,-.78,6.55),(.0,.25,7.15),30,0),((.52,-.95,4.30),(.13,-.18,4.62),32,0)]; qs=[int(i) for i in sys.argv[3]] if len(sys.argv)>3 else range(4)
    for o in list(bpy.data.objects):
        if o.name.startswith('muro'): bpy.data.objects.remove(o)
    foto([],sys.argv[1]); wd=s.world.node_tree.nodes['Background']; wd.inputs[0].default_value=(.05,.065,.105,1); wd.inputs[1].default_value=.55
    for o in list(bpy.data.objects):
        if o.name.startswith('muro'): bpy.data.objects.remove(o)
    c=s.camera; s.cycles.samples=int(sys.argv[2]) if len(sys.argv)>2 else 24; s.render.resolution_x=900; s.render.resolution_y=1100
    for i in qs: P0,A,l,_=CA[i]; P0=V(P0); A=V(A); c.location=P0; c.rotation_euler=(A-P0).to_track_quat('-Z','Y').to_euler(); c.data.lens=l; c.data.dof.use_dof=False; s.render.filepath=f'{sys.argv[1]}{i}.png'; bpy.ops.render.render(write_still=True)
