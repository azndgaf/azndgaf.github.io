# Fileira, trecho 2: casa 13 (dona Zulmira, a ponta, com a empena e a horta da esquina) e casa 18 (os feirantes da banana). python3 monta2.py
from kit import *; import hashlib; sys.path.append(AF+'/../frente'); from roupa import pregador
bpy.ops.wm.read_factory_settings(use_empty=True); L=3.7; EZ,EF=-3.775,14.725; r=random.Random(1318); ESC.update(avental_a=1,avental_b=1); GC={k:np.load(S+f'alt_{k}.npy').astype('f4') for k in('chao13','chao18','chaoc')}; TEC={}
def am(G,x,y,x0,lx,ytop,ly): h,w=G.shape; return float(G[int(np.clip(round((ytop-y)/ly*(h-1)),0,h-1)),int(np.clip(round((x-x0)/lx*(w-1)),0,w-1))])
def HZ(x,y): return am(GC['chaoc'],x,y,-7.83,4.055,8.3,14.9) if x<EZ else am(GC['chao13'],x,y,EZ,L,0,6.6) if x<5 else am(GC['chao18'],x,y,EF,L,0,6.6)
def piso(nome,mat,x0,lx,ytop,ly): G=GC[mat]; h,w=G.shape; c=Peca(nome); xs=np.linspace(x0,x0+lx,w); ys=np.linspace(ytop,ytop-ly,h); vs=np.stack([np.repeat(xs,h),np.tile(ys,w),G.T.ravel()],-1); q=lambda i,j:i*h+j; c.add(vs,[(q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)) for i in range(w-1) for j in range(h-1)],mat,'#ffffff',[[(a/(w-1),1-b/(h-1)) for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j))] for i in range(w-1) for j in range(h-1)],True,0)
piso('chao_13','chao13',EZ,L,0,6.6); piso('chao_18','chao18',EF,L,0,6.6); piso('chao_canto','chaoc',-7.83,4.055,8.3,14.9)
def cai(nome,ini,fs,pin,obst=(),quadros=70,massa_=.3,dobra=.3,**k):
    ch=S+'q_'+nome+hashlib.md5(repr((np.round(ini,3).tolist(),sorted(pin),quadros,massa_,dobra,len(obst))).encode()).hexdigest()[:8]+'.npy'
    if os.path.exists(ch): return np.load(ch)
    q=simula(ini,fs,pin,obst,quadros,massa_,dobra,**k); np.save(ch,q); print('caiu',nome,flush=True); return q
gradef=lambda nu,nv:[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
def degrau(p,x,l,cor,h=.10,f=.32): gr(p,lambda u,v:(x-.10+(l+.20)*u,)+(lambda q:(q[0]*(1+.012*dn((u*9,q[1]*20,x))),q[1]-(.008*math.exp(-((u-.5)/.22)**2) if v>.25 else 0)+.0025*dn((u*7,q[0]*9,x))))([(0,-.03),(0,h-.004),(-.02,h),(-f+.02,h-.003),(-f,h-.014),(-f,-.04)][int(round(v*5))]),40,5,'cimento',cor); [gr(p,lambda u,v:(x+s_,-f*u,-.04+(h+.036)*v),5,3,'cimento',cor) for s_ in(-.10,l+.10)]
def lampada(p,al,x,y,z): tor(al,[(0,.013),(.012,.015),(.030,.027),(.052,.031),(.072,.026),(.084,.012),(.087,0)],(x,y,z),(0,0,-1),'aceso_b','#ffffff',22,suja=0); tor(p,[(0,.018),(.006,.021),(.045,.022),(.048,.016)],(x,y,z+.046),(0,0,-1),'casca','#1a1a1c',20)
vd=Peca('vidros_2'); J=Peca('janelas_2'); QF=Peca('quartos_2'); AC=Peca('aceso_2'); PLN=Peca('plantas_2'); fi=Peca('fios_2'); NU=Peca('numeros_2')
# ============================================================ 13: dona Zulmira, desde a entrega das chaves
e=EZ; AZ='#4b6f94'; H=Peca('casa_13'); parede(H,'13t',e,2.75,0,[(.35,1.15,0,2.20),(2.0,2.9,1.02,2.06)],cor_vao='#cfcabb'); testa_laje(H,e,e+L,'#aba698',13); peitoril(H,e+2.0,.9,1.02,0,'#b0a99b'); degrau(H,e+.35,.80,'#7d3527'); C=Peca('casa_13_cima'); parede(C,'13c',e,2.66,ZL,[(1.0,2.3,1.0,2.10)],cor_vao='#cfcabb'); peitoril(C,e+1.0,1.3,3.80,0,'#b0a99b')
EM=Peca('empena_13'); s0,s1,z0,z1=5.2,5.8,3.95,4.55; Xe=eixo(0,8.3,[s0,s1],.03); Ze=eixo(-.05,5.45,[z0,z1],.03); lamina(EM,'13e',8.3,5.5,Xe,Ze,lambda x,z,a:(e-a,8.3-x,z),lambda x,z:s0<x<s1 and z0<z<z1)
ti=math.tan(math.radians(20)); yb,zb=-.42,5.40; cum=4.15; tel=lambda y:zb+(y-yb if y<cum else 2*cum-yb-y)*ti
for x_,s in((e,-1),(e+L,1)): gr(EM,lambda u,v:(lambda y:(x_+s*.001+.004*s*dn((y*3,v*3,2)),y,5.44+(tel(y)-5.50)*v))(8.3*(1-u) if s<0 else 8.3*u),80,8,'reboco','#cbc6b8')
bx(EM,(e-.02,8.3-(s0+s1)/2,z0-.02),(.12,.76,.04),'cimento','#b0a99b',.006); [bx(EM,(e+.05,8.3-(s0+s1)/2,z0+.06+.12*k_),(.10,.56,.008),'vidro_canelado','#ffffff',.001,Ry(.7)) for k_ in range(5)]; [bx(EM,(e+.05,8.3-q,(z0+z1)/2),(.05,.03,.60),'ferro','#c9c6bb',.002) for q in(s0+.015,s1-.015)]; bx(EM,(e+.35,8.3-(s0+s1)/2,(z0+z1)/2),(.01,.9,.9),'casca','#1a1816',.001,suja=0)
TL=Peca('telhado_13'); y1=cum; telha(TL,e-.10,e+L-.02,(yb,zb),(cum,zb+(cum-yb)*ti),'#a9806a',13,((1,3),(4,11),(9,6))); telha(TL,e-.10,e+L-.02,(2*cum-yb,zb),(cum,zb+(cum-yb)*ti),'#a27a66',14,((3,8),)); cumeeira(TL,e-.10,e+L-.02,cum,zb+(cum-yb)*ti+.045,'#a9806a',3); ripas(TL,e-.08,e+L-.04,(yb+.02,zb-.005),(cum,zb+(cum-yb)*ti-.005),'#6f8297'); ripas(TL,e-.08,e+L-.04,(2*cum-yb-.02,zb-.005),(cum,zb+(cum-yb)*ti-.005),'#6f8297'); bx(TL,(e+L/2-.05,yb+.045,zb-.055),(L+.05,.022,.13),'madeira','#7d97ad',.003)
for a,b in((yb,cum),(2*cum-yb,cum)): A_,B_=np.array([e-.115,a,zb-.03]),np.array([e-.115,b,zb+(cum-yb)*ti-.03]); d=B_-A_; bx(TL,(A_+B_)/2,(.022,np.linalg.norm(d),.14),'madeira','#7d97ad',.003,Rx(math.atan2(d[2],d[1]) if d[1]>0 else math.atan2(-d[2],-d[1])))
# porta de madeira com almofada, óleo azul por cima de óleo azul
P=Peca('porta_13'); az=lin('#ffffff')*.96; [bx(P,(e+.75+s*.385,.07,1.15),(.035,.12,2.10),'oleo_azul',az*.9,.004) for s in(-1,1)]; bx(P,(e+.75,.07,2.185),(.80,.12,.035),'oleo_azul',az*.9,.004); bx(P,(e+.75,.085,1.135),(.735,.018,2.05),'oleo_azul',az*.86,.002)
for z,a in((.19,.17),(.98,.13),(1.62,.09),(2.10,.12)): bx(P,(e+.75,.075,z),(.732,.034,a),'oleo_azul',az,.005)
for u in(-.325,0,.325): bx(P,(e+.75+u,.075,1.135),(.085,.0335,2.05),'oleo_azul',az,.005)
for s in(-1,1):
    for a,b in((.275,.915),(1.045,1.575),(1.665,2.04)): bx(P,(e+.75+s*.1625,.074,(a+b)/2),(.20,.020,b-a-.035),'oleo_azul',az*1.06,.009)
bx(P,(e+1.07,.054,1.10),(.045,.006,.17),'zinco','#b59a55',.003); tor(P,[(0,.012),(.018,.011),(.030,.022),(.046,.027),(.058,.020),(.062,0)],(e+1.07,.052,1.13),(0,-1,0),'zinco','#c2a55c',24); bx(P,(e+.75,.056,1.45),(.052,.004,.095),'zinco','#c2a55c',.002); tb(P,[(e+.75+.024*math.sin(a),.046-.004*math.cos(a),1.435+.030*math.cos(a)) for a in np.linspace(0,2*pi,30)[:-1]],.0042,'zinco','#c2a55c',9,True); tor(P,[(0,.011),(.006,.010),(.010,.004),(.010,0)],(e+.75,.055,1.466),(0,-1,0),'zinco','#c2a55c',18)
bx(QF,(e+.75,.165,1.12),(.90,.01,2.24),'casca','#14110f',.001,suja=0); bx(QF,(e+.75,.075,.082),(.80,.15,.055),'cimento','#7d3527',.004)
# janela com veneziana de madeira aberta e cortina de crochê
def veneziana(p,x,z,w,h,s,ang,seed,cor):
    q=random.Random(seed); Ra=Rz(-s*ang); W=lambda u,zz,y=0.:np.array([x,-.020,0])+Ra@np.array([s*u,y-.018,0])+np.array([0,0,zz])
    for u in(.03,w-.03): bx(p,W(u,z+h/2),(.055,.030,h),'oleo_azul',cor,.004,Ra)
    for zz in(z+.035,z+h*.52,z+h-.035): bx(p,W(w/2,zz),(w-.10,.030,.065),'oleo_azul',cor,.004,Ra)
    for a,b in((z+.075,z+h*.52-.035),(z+h*.52+.035,z+h-.07)):
        n=int((b-a)/.034)
        for i in range(n):
            if q.random()<.03: continue
            bx(p,W(w/2,a+(i+.5)*(b-a)/n),(w-.105,.007,.042),'oleo_azul',cor*q.uniform(.82,1.08),.0015,Ra@Rx(.72+q.gauss(0,.05)))
    [tb(p,[np.array([x,-.022,zz-.035]),np.array([x,-.022,zz+.035])],.008,'ferro','#3a4148',8) for zz in(z+.14,z+h-.14)]
for x,w,z,h,sd in((e+2.0,.9,1.02,1.04,1),(e+1.0,1.3,3.80,1.10,5)):
    janela(J,vd,x,w,z,h,'#c9c5b8',()); fundo(QF,x,x+w,z,z+h,'#b3a98f',ab=.72,n=7); [veneziana(J,x-.012 if s<0 else x+w+.012,z-.015,w/2-.02,h+.02,s,.22+.10*(sd+s),sd+s,az*(.95+.04*s)) for s in(-1,1)]
    k0=len(QF.b); gr(QF,lambda u,v:(x+.03+(w-.06)*u,.135+.010*math.sin(u*34)*(.4+.6*v),z+h*.56-(h*.52)*v-.012*abs(math.sin(u*pi*7))*(v>.95)),80,20,'renda','#ffffff',lambda u,v:(u*w/.5,1-v*h*.52/.5),suja=0); tb(QF,[(x+.02,.135,z+h*.56),(x+w-.02,.135,z+h*.56)],.005,'zinco','#c2a55c',8)
# mureta de cobogó do projeto original e o portãozinho
MU=Peca('cobogo_13'); cb='#b9b2a2'
def cobogo(p,x,y,z,l=.195,f=.085,sd=0):
    c=lin(cb)*random.Random(sd).uniform(.82,1.08); [bx(p,(x+s*(l/2-.012),y,z),(.024,f,l),'cimento',c,.004) for s in(-1,1)]; [bx(p,(x,y,z+s*(l/2-.012)),(l-.046,f,.024),'cimento',c,.004) for s in(-1,1)]; n=26
    for s in(-1,1): gr(p,lambda u,v:(lambda a,q:(x+q[0]*math.cos(a),y+q[1],z+q[0]*math.sin(a)))(2*pi*u,[(.086,-f/2+.004),(.066,-f/2+.004),(.060,-f/2+.012),(.060,f/2-.012),(.066,f/2-.004),(.086,f/2-.004)][int(round(v*5))]),n,5,'cimento',c) if s>0 else None
    [bx(p,(x+.030*math.cos(a),y,z+.030*math.sin(a)),(.062,f-.03,.014),'cimento',c,.003,Ry(-a)) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
bs=max(HZ(e+x,YM) for x in np.linspace(.2,3.5,12)); 
for a,b in((.20,.36+.0),(1.52,3.50)):
    n=int(round((b-a)/.200)); [cobogo(MU,e+a+.1+.2*i,YM,bs+.16+.2*j,sd=i*7+j) for i in range(n) for j in range(3) if n>1]; n>1 and(bx(MU,(e+(a+b)/2,YM,bs+.02),(b-a+.02,.13,.12),'cimento','#a59f90',.008),bx(MU,(e+(a+b)/2,YM,bs+.685),(b-a+.04,.15,.045),'cimento','#a59f90',.012))
for x in(.11,.46,1.42,3.59): pilar(MU,e+x,YM,.98,.15,'reboco','#cbc6b8')
bx(MU,(e+.285,YM,.42),(.20,.09,.92),'reboco','#cbc6b8',.01); W=grade_losango(MU,(e+.54,YM+.01,0),1.05,.80,.09,.92,'#5f7f9c',7); [tb(MU,[(e+.515,YM,z),(e+.55,YM+.01,z)],.011,'ferro','#5f7f9c',9) for z in(.22,.78)]
# muro com a 14 é da frente aprovada; aqui, a jiboia que passa por cima dele, com raiz no tanque velho
LT=Peca('latas_13'); xm=-.30
for k_,(y,cor,fx) in enumerate(((-.42,'#c9c2ae','#8a4a35'),(-.86,'#5f7f9c','#cfc9ba'),(-1.32,'#b98a35',None),(-1.80,'#a5aaa2','#4d6076'))):
    z=HZ(xm,y); [bloco(LT,(xm+.0,y+s*.11,z+.095),Rz(pi/2+r.gauss(0,.05)),lin('#b58a72')*r.uniform(.75,1.05),True) for s in(-1,1)]; bx(LT,(xm,y,z+.207),(.24,.40,.026),'madeira','#a5916f',.003); zt=lata(LT,(xm,y,z+.222),.115,.25,cor,60+k_,fx)
    if k_==0: samambaia(PLN,(xm,y),zt,26,.48,31)
    elif k_==2: espada(PLN,(xm,y),zt,11,.56,33)
    else: jiboia(PLN,(xm,y),zt,[[(xm,y,zt-.01),(xm+.05,y+a*.3,zt+.34),(xm+.12,y+a*.7,1.50),(xm+.17,y+a,1.64),(xm+.10,y+a*1.4,1.55-b),(xm+.13,y+a*1.5,1.30-b)] for a,b in((-.16,.0),(.10,.18),(.24,.05),(-.05,.30),(-.28,.12))]+[[(xm,y,zt),(xm-.09,y+.05*a,zt+.05),(xm-.16,y+.09*a,zt-.12),(xm-.15,y+.1*a,zt-.30)] for a in(-1,.4,1.3)],70+k_)
lamina(LT,'m13',2.8,1.75,eixo(.0,2.52),eixo(-.05,1.56),lambda x,z,a:(-.134-a,-x,z))
# banco, almofada, pote dos gatos, caixa com toalha, vassoura; oratório aceso
BA=Peca('banco_13'); x,y=e+1.98,-.27; z=max(HZ(x+a,y+b) for a in(-.4,.4) for b in(-.12,.12)); [bx(BA,(x,y-.075+.15*k_/1,z+.43),(1.0,.135,.030),'oleo_azul',az*(.9+.12*k_),.005) for k_ in(0,1)]; [bx(BA,(x+s*.40,y,z+.21),(.045,.26,.42),'oleo_azul',az*.8,.006) for s in(-1,1)]; bx(BA,(x,y,z+.17),(.78,.03,.07),'oleo_azul',az*.8,.004)
k0=len(BA.b); gr(BA,lambda u,v:(lambda a,q:(x-.24+(.185*q)*math.copysign(abs(math.cos(a))**.5,math.cos(a)),y+.12*q*math.copysign(abs(math.sin(a))**.5,math.sin(a)),z+.448+.062*(1-q**4)+.004*dn((q*9,a*3,1))))(2*pi*u,v),60,14,'pano','#8a4a45',suja=0)
for k_ in range(3): gr(BA,lambda u,v:(lambda a,q:(x-.24+q*math.cos(a)*1.25,y+q*.85*math.sin(a),z+.514-.0*k_+.002-(q/.13)**4*.018))(2*pi*u,.025+.034*k_+.018*v),48,2,'pano',['#d3c9b8','#5f7f9c','#c2a55c'][k_],suja=0)
GA=Peca('gatos_13'); x,y=e+1.56,-.62
for k_,(dx,c_) in enumerate(((0,'#b9b6aa'),(.19,'#a5596a'))): z=HZ(x+dx,y); tor(GA,[(0,.0),(0,.062),(.006,.066),(.040,.078),(.044,.080),(.044,.074),(.012,.060),(.010,0)],(x+dx,y-.02*k_,z),(0,0,1),'casca',c_,32); k_==0 and tor(GA,[(.0,.066),(.001,0)],(x,y,z+.028),(0,0,1),'agua','#ffffff',30,suja=0)
q0=random.Random(4); [bx(GA,(x+.19+q0.gauss(0,.022),y-.02+q0.gauss(0,.022),HZ(x+.19,y)+.014+q0.uniform(0,.010)),(.009,.009,.005),'casca',lin('#8a5a34')*q0.uniform(.7,1.2),.002,Rz(q0.uniform(0,3))) for _ in range(110)]
x,y=e+3.05,-.30; z=HZ(x,y); pp='#a88a62'
for c_,s_,ro in(((x,y+.155,z+.10),(.44,.005,.20),None),((x-.22,y,z+.10),(.005,.31,.20),None),((x+.22,y,z+.10),(.005,.31,.20),None),((x-.12,y-.155,z+.075),(.20,.005,.15),None),((x+.15,y-.155,z+.085),(.14,.005,.17),None),((x,y,z+.006),(.44,.31,.005),None)): bx(GA,c_,s_,'casca',pp,.001,ro)
letra(GA,'MACARRÃO',(0,0),.045,lambda u,w:(x+.05+u*.62,y-.1585,z+.055+w),'casca','#5a3a28','archivo-black-400-normal',gasto=.8,larg=.40) if 0 else None
gr(GA,lambda u,v:(x-.200+.40*u,y-.138+.276*v,z+.030+.050*(max(abs(2*u-1),abs(2*v-1))**4)+.020*dn((u*4,v*4,8))+.009*dn((u*11,v*9,3))),40,30,'felpa_c','#ffffff',lambda u,v:(u*.9,v*.6),suja=0)
VS=Peca('vassoura_13'); a_,b_=np.array([e+.13,-.22,HZ(e+.13,-.2)+.20]),np.array([e+.07,-.045,1.42]); tb(VS,[a_,b_],.0115,'madeira','#b59a6a',12); q0=random.Random(2); [tb(VS,[a_+np.array([.03*math.cos(t)*w,.02*math.sin(t)*w,.05]),a_+np.array([.075*math.cos(t)*w,.05*math.sin(t)*w,-.09]),a_+np.array([.10*math.cos(t)*w+q0.gauss(0,.004),.065*math.sin(t)*w,-.19+q0.uniform(-.004,.012)])],.0013,'casca',['#5a3a24','#6e4a2c','#4a3020'][k_%3],3) for k_ in range(170) for t,w in((q0.uniform(0,6.28),q0.random()**.5),)]; tb(VS,[a_+np.array([.034*math.cos(t),.024*math.sin(t),.03+.002*t]) for t in np.linspace(0,19,60)],.0016,'zinco','#ffffff',4)
OR=Peca('oratorio_13'); x,z=e+1.36,1.62; bx(OR,(x,-.012,z),(.25,.012,.34),'oleo',az,.003); [bx(OR,(x+s*.119,-.06,z-.02),(.012,.10,.30),'oleo',az,.003) for s in(-1,1)]; bx(OR,(x,-.065,z-.165),(.27,.13,.014),'oleo',az,.003); [bx(OR,(x+s*.070,-.066,z+.185),(.185,.13,.012),'oleo',az*.8,.002,Ry(s*.62)) for s in(-1,1)]
# santa de barro comprada em romaria: corpo inteiro numa malha só, manto que cai em prega, rosto de barro escuro, mãos juntas
def santa(u,v):
    a=2*pi*u; hh=.182*v; q=np.interp(v,[0,.02,.06,.30,.52,.62,.68,.71,.74,.80,.88,.95,.985,1],[.030,.036,.0355,.0305,.0265,.0245,.0195,.0135,.0125,.0160,.0168,.0135,.0070,.0001]); f=math.cos(a+pi/2)*0+math.cos(a-3*pi/2); saia=max(0,1-v/.62); pr=.0016*saia*math.sin(a*11+v*5)*(1-max(0,f)*.5)+.0007*saia*math.sin(a*23+2); mao=.0125*math.exp(-((v-.545)/.050)**2)*math.exp(-((math.acos(max(-1,min(1,f))))/.30)**2); face=.0012*math.exp(-((v-.835)/.05)**2)*max(0,f)**6; R_=q+pr+mao+face; return np.array([x+R_*math.cos(a),-.055+R_*math.sin(a)*.86,z-.158+hh])
nu_,nv_=96,90; vs=[santa(i/nu_,j/nv_) for i in range(nu_+1) for j in range(nv_+1)]; cs=[]
for i in range(nu_+1):
    for j in range(nv_+1):
        v=j/nv_; an=math.acos(max(-1,min(1,math.cos(2*pi*i/nu_-3*pi/2)))); ab=.42+.42*max(0,1-v/.60); c=lin('#46658f')*(.9+.2*dn((i*.2,j*.2,1)))
        if v<.66 and an<ab: c=lin('#cfc6b2')
        if v<.66 and abs(an-ab)<.07: c=lin('#b8954a')
        if .49<v<.60 and an<.30: c=lin('#6b4632')
        if .775<v<.905 and an<.80*math.sqrt(max(0,1-((v-.84)/.066)**2)): c=lin('#6b4632')
        if v<.045: c=lin('#8a7a5c')
        if .845<v<.856 and .16<an<.34: c=lin('#2a1a14')
        if .803<v<.810 and an<.13: c=lin('#4a241c')
        k_=max(0,dn((i*.23,j*.31,7))-.42)*3; cs.append(c*(1-k_)+lin('#b9a68c')*k_)
g=lambda i,j:i*(nv_+1)+j; OR.add(vs,[(g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)) for i in range(nu_) for j in range(nv_)],'casca',np.clip(cs,0,1),suja=.3)
def rosinha(p,c,R0,cor,sd):   # flor de pano, pétala por pétala
    q=random.Random(sd)
    for an_ in range(3):
        for k_ in range(5+an_): a=k_*2*pi/(5+an_)+an_*.5; ab=(.25,.65,1.05)[an_]; d=np.array([math.cos(a)*math.sin(ab),math.sin(a)*math.sin(ab),math.cos(ab)]); s=np.array([-math.sin(a),math.cos(a),0]); up=np.cross(d,s); gr(p,lambda u,v:np.array(c)+d*R0*v+s*(u-.5)*R0*1.15*math.sin(pi*min(1,v*.8+.12))+up*(R0*.35*((2*u-1)**2)*v-R0*.25*v*v),6,6,'pano',lin(cor)*q.uniform(.75,1.15),suja=0)
for s in(-1,1):
    vx=x+s*.076; tor(OR,[(0,0),(0,.010),(.003,.012),(.012,.0125),(.030,.0165),(.036,.0185),(.038,.0180),(.036,.0165),(.012,.0110),(.010,0)],(vx,-.068,z-.158),(0,0,1),'casca','#cfc9ba',36)
    for k_,(da,al) in enumerate(((.2,.058),(2.3,.066),(4.3,.050))): tp=(vx+.013*math.cos(da),-.070+.011*math.sin(da),z-.158+al); tb(OR,curva([(vx,-.068,z-.147),(vx+.004*math.cos(da),-.069,z-.125),tp],6),.0011,'folha','#5f7a42',6,suja=0); rosinha(OR,tp,.0135,['#a5404a','#b9707a','#c9b9a0'][(k_+(s>0))%3],k_*3+int(s)); folhaj(OR,(vx+.006*math.cos(da+1),-.069,z-.122),(math.cos(da+1),math.sin(da+1),.9),.020,.010,.6,0,k_+9,ny=8,nx=4)
tor(AC,[(0,.006),(.012,.007),(.024,.004),(.028,0)],(x+.04,-.10,z-.150),(0,0,1),'aceso_a','#ffffff',12,suja=0); tor(OR,[(0,.012),(.010,.013),(.010,.010)],(x+.04,-.10,z-.158),(0,0,1),'zinco','#c2a55c',16)
tor(NU,[(0,.085),(.004,.084),(.007,.076),(.007,0)],(e+1.36,-.008,2.12),(0,-1,0),'casca','#2f4c74',40); letra(NU,'13',(0,0),.105,lambda u,w:(e+1.36+u,-.0162,2.12+w),'casca','#d6d3c6','abril-fatface-400-normal'); letra(H,'entregue em 1979',(0,0),.034,lambda u,w:(e+2.75+u,-.0102,.60+w),'casca','#8f9aa0','barlow-600-normal',gasto=.45,s=2,passo=.008) if 0 else None
lx=e+.75; tor(fi,[(0,.055),(.006,.056),(.016,.04),(.020,0)],(lx,-.0,2.46),(0,-1,0),'casca','#cfc9ba',24); tb(fi,curva([(lx,-.015,2.46),(lx,-.09,2.52),(lx,-.17,2.50),(lx,-.19,2.44)],6),.008,'ferro','#3a4148',10); gr(fi,lambda u,v:(lx+(.025+.085*v**.8)*math.cos(2*pi*u),-.19+(.025+.085*v**.8)*math.sin(2*pi*u),2.445-.055*v),36,8,'casca','#4b6f94'); lampada(fi,AC,lx,-.19,2.41)
# ---------- a horta da esquina: pneu pintado, couve, tomate no tutor, bananeira, bombona, cerca baixa
HO=Peca('horta'); q0=random.Random(13)
def couve(x,y,z,n,L_,sd):
    q=random.Random(sd); tb(PLN,curva([(x,y,z-.02),(x+.01,y,z+.10),(x,y+.01,z+.20)],5),.013,'folha','#8f9a6c',9,suja=0)
    for k_ in range(n): a=k_*2.399+q.uniform(-.2,.2); t=k_/n; b=np.array([x,y,z+.06+.15*t]); d=np.array([math.cos(a),math.sin(a),.55+1.2*t]); d/=np.linalg.norm(d); c_=b+d*.09; tb(PLN,[b,(b+c_)/2+np.array([0,0,.006]),c_],[.0055,.0048,.0035],'folha','#b3bda0',7,suja=0); l=L_*(1.1-.45*t)*q.uniform(.85,1.1); folhaj(PLN,c_,d,l,l*.92,1.1-.5*t,3,sd*31+k_,q.uniform(-.3,.3),tint=q.uniform(.8,1.),onda=.10,fecha_=.45,furo=q.random()<.55)
def pneu(x,y,cor,R0=.30,h=.17,sd=1):
    z=min(HZ(x+a,y+b) for a in(-.2,.2) for b in(-.2,.2))-.01; c0=lin(cor); k0=len(HO.b); tor(HO,[(0,R0*.62),(0,R0*.90),(.012,R0*.97),(.03,R0),(h-.03,R0),(h-.012,R0*.97),(h,R0*.90),(h,R0*.62),(h-.015,R0*.60),(.02,R0*.60)],(x,y,z),(.03*math.sin(sd),.03*math.cos(sd),1),'casca',cor,64); v,f,m,cs,*rs=HO.b[k0]; cs=np.array([c0*(1-t)+lin('#26262a')*t for t in(min(1,max(0,(1.6*dn((q[0]*9,q[1]*9,q[2]*14+sd))+.15+.6*(abs(math.hypot(q[0]-x,q[1]-y)-R0)<.004)*(math.sin(math.atan2(q[1]-y,q[0]-x)*36)>.6)))) for q in v)]); HO.b[k0]=(v,f,m,cs,*rs); terra(HO,(x,y),R0*.66,z+h*.82); return z+h*.82
px=-4.36; [couve(px+a,y+b,z,11,.21,40+int(10*y)+k_) for y,cor in((1.05,'#d3cdbd'),(2.55,'#4b6f94')) for z in(pneu(px,y,cor,.33,.18,int(y*3)),) for k_,(a,b) in enumerate(((-.07,.05),(.09,-.06)))]
z=pneu(px+.05,1.80,'#b98a35',.30,.17,9); [folha(PLN,(px+.05+q0.gauss(0,.07),1.80+q0.gauss(0,.07),z-.01),(q0.gauss(0,.12),q0.gauss(0,.12),1),q0.uniform(.22,.38),.0065,q0.uniform(.05,.5),lin('#5f8a4a')*q0.uniform(.75,1.15),q0.uniform(-1,1),9,'fita',.9) for _ in range(90)]   # cebolinha
z=pneu(px-.02,3.35,'#a5404a',.33,.18,12)   # tomate com tutor e tira de meia
for k_,(a,b) in enumerate(((-.10,.0),(.10,.05))):
    x,y=px-.02+a,3.35+b; tb(HO,[(x+.02,y+.02,z-.05),(x+.03,y+.03,z+1.25)],.009,'madeira','#a5916f',8); T_=curva([(x,y,z-.02),(x+.02,y-.01,z+.35),(x-.01,y+.02,z+.75),(x+.03,y,z+1.12)],7); tb(PLN,T_,.0055,'folha','#7d8a4a',7,suja=0); [tb(HO,[np.array([x+.025,y+.025,z+h])+.018*np.array([math.cos(t),math.sin(t),.1*t/6]) for t in np.linspace(0,6.2,12)],.0035,'pano','#b9b6aa',5) for h in(.38,.78)]
    for i in range(3,len(T_)):
        for s in(0,1): a_=i*2.1+s*pi; d=np.array([math.cos(a_),math.sin(a_),.35]); P_=T_[i]; Q=curva([P_,P_+d*.08,P_+d*.17-np.array([0,0,.05])],5); tb(PLN,Q,.0018,'folha','#7d8a4a',5,suja=0); [folhaj(PLN,Q[j],(d[0]*.4+s2*-d[1],d[1]*.4+s2*d[0],-.1),q0.uniform(.045,.07),q0.uniform(.022,.034),.7,0,i*50+j*3+int(s2),tint=.86,ny=10,nx=4) for j in range(2,len(Q),2) for s2 in(-1,1)]
        if i%2: c_=T_[i]+np.array([.04*math.cos(i*3),.04*math.sin(i*3),-.05]); ma=lin(['#a8321f','#b0451f','#8a9a4a'][(i//2+k_)%3]); gr(PLN,lambda u,v:c_+.026*np.array([math.cos(2*pi*u)*math.sin(pi*v)*(1+.05*math.cos(10*pi*u)),math.sin(2*pi*u)*math.sin(pi*v)*(1+.05*math.cos(10*pi*u)),.86*math.cos(pi*v)]),24,12,'cromo_t' if 0 else 'casca',ma,suja=0); tb(PLN,[T_[i],c_+np.array([0,0,.022])],.0015,'folha','#7d8a4a',5,suja=0)
def bananeira(x,y,hz,H_,n,sd):   # tronco de bainha, folha rasgada pelo vento
    q=random.Random(sd); T_=curva([(x,y,hz-.05),(x+.03,y+.01,hz+H_*.5),(x+.06,y-.02,hz+H_)],10); k0=len(PLN.b); tb(PLN,T_,[.105-.045*i/(len(T_)-1) for i in range(len(T_))],'folha','#8a8a58',22,suja=0); v,f,m,cs,*rs=PLN.b[k0]; cs=np.array([lin('#7d8450')*(1-t)+lin('#6b4a30')*t for t in(min(1,max(0,.35+1.3*dn((math.atan2(p_[1]-y,p_[0]-x)*2,p_[2]*1.2,sd))+.3*(1-(p_[2]-hz)/H_))) for p_ in v)]); PLN.b[k0]=(v,f,m,cs,*rs)
    for k_ in range(9): a=k_*2.4; b0=hz+.1+H_*.09*k_; tb(PLN,curva([(x+.10*math.cos(a),y+.10*math.sin(a),b0),(x+.115*math.cos(a+.1),y+.115*math.sin(a+.1),b0+.25),(x+.10*math.cos(a+.2),y+.10*math.sin(a+.2),b0+.5)],5),[.030*math.sin(pi*(i+.5)/11)+.004 for i in range(11)],'folha','#8f7a4a',7,suja=0)
    for k_ in range(n):
        a=k_*2.399+q.uniform(-.3,.3); velha=k_<2; d=np.array([math.cos(a),math.sin(a),.35 if velha else 1.5+.6*k_/n]); d/=np.linalg.norm(d); l=q.uniform(1.15,1.65); w=q.uniform(.34,.44); P_=[T_[-1]+d*.05]; N=46
        for i in range(N): d=d+np.array([0,0,-(.075 if not velha else .10)*(.5+1.2*i/N)]); d/=np.linalg.norm(d); P_.append(P_[-1]+d*l/N)
        P_=np.array(P_); tb(PLN,P_,[.016*(1-.85*i/N) for i in range(N+1)],'folha','#a5ab6c' if not velha else '#8a6a3e',8,suja=0); s=np.array([-math.sin(a),math.cos(a),0])
        for lado in(-1,1):   # cada tira entre dois rasgos cai sozinha
            i=7
            while i<N:
                j=min(N,i+q.choice((2,3,3,5,8))); cai_=q.uniform(.05,.45); vs=[];cs=[]; M=7
                for m in range(i,j+1):
                    t=(m-7)/(N-7); W_=w/2*max(.05,math.sin(pi*min(1,t*.92+.06)))**.55; tg=P_[min(N,m+1)]-P_[m-1]; tg/=np.linalg.norm(tg); mm=m-(.18 if m==j and j<N else 0)
                    for b in range(M+1): u=b/M; vs.append(P_[m]-tg*(l/N)*(.18 if(m==j and j<N) else 0)*min(1,u*3)+s*lado*W_*u+tg*W_*.25*u+np.array([0,0,.05*math.sin(pi*u*.6)-cai_*W_*u**1.8*1.6])+np.array([0,0,.003*math.sin(m*2.2)*u])); sec=min(1,max(0,(u-.86)/.14*1.4+1.2*dn((m*.4,u*4,sd+k_))-.45))+(.75 if velha else 0); sec=min(1,sec); cs.append((lin('#5f8038')*(.8+.25*u)*(1+.10*math.sin(m*3.1+u*2)))*(1-sec)+lin('#8a6a3a')*(.7+.4*dn((m,b,2)))*sec)
                g=lambda a_,b_:a_*(M+1)+b_; PLN.add(vs,[(g(a_,b_),g(a_+1,b_),g(a_+1,b_+1),g(a_,b_+1)) for a_ in range(j-i) for b_ in range(M)],'folha',np.clip(cs,0,1),[[(x_*.12,y_*.06) for x_,y_ in((b_,a_),(b_,a_+1),(b_+1,a_+1),(b_+1,a_))] for a_ in range(j-i) for b_ in range(M)],True,0); i=j
bananeira(-5.05,5.35,HZ(-5.05,5.35),2.25,9,7); bananeira(-5.45,6.15,HZ(-5.45,6.15),1.25,6,8)
bo=(-4.10,.36); z=HZ(*bo); tor(HO,[(0,.0),(0,.26),(.02,.28),(.25,.285),(.27,.292),(.30,.285),(.58,.285),(.60,.292),(.63,.285),(.86,.27),(.885,.25),(.89,.235),(.86,.235),(.83,.25)],(bo[0],bo[1],z),(0,0,1),'casca','#2f5a8a',44); tor(HO,[(0,.248),(.001,0)],(bo[0],bo[1],z+.74),(0,0,1),'agua','#ffffff',40,suja=0)
CA=Peca('calhas_2'); zc=zb-.055; yc=yb-.075; [gr(CA,lambda u,v:(e-.12+(L+.03)*u,yc-R_*math.cos(pi*v),zc-.014*(1-u)-R_*math.sin(pi*v)),60,10,'casca','#a9b0b2',suja=.5) for R_ in(.055,.052)]; xq=e-.075; PC=curva([(xq,yc,zc-.075),(xq,yc,zc-.18),(xq,-.20,zc-.40),(xq,.14,zc-.62)],5)+[(xq,.16,h) for h in np.linspace(zc-.85,1.35,14)]+[(xq-.02,.18,1.22),(xq-.12,.24,1.08),(xq-.20,.28,.98)]; tb(CA,PC,.034,'casca','#a9b0b2',16)
for y_ in(.16,): [tb(CA,[(e+.0,y_-.05,h),(xq+.02,y_-.04,h),(xq-.038,y_,h),(xq+.02,y_+.04,h),(e+.0,y_+.05,h)],.0035,'zinco','#ffffff',5) for h in(1.9,3.1,4.2)]
yc0=[(-6.40,y) for y in np.linspace(-1.05,7.9,56)]   # cerca de ripa de tudo quanto é obra, em L, com uma porteirinha de cabeceira de cama
for k_,(x,y) in enumerate(yc0):
    if 1.35<y<2.15: continue
    h=q0.uniform(.52,.70); z=HZ(x,y); bx(HO,(x+q0.gauss(0,.006),y,z+h/2-.05),(.016,q0.uniform(.055,.10),h+.10),'oleo',lin(['#9a8c74','#8b9294','#8a7460','#b5ab96','#7f8b84'][q0.randrange(5)])*q0.uniform(.75,1.1),.003,Rx(q0.gauss(0,.03))@Ry(q0.gauss(0,.02)))
for a,b in((-1.1,1.36),(2.14,7.95)): [bx(HO,(-6.375,(a+b)/2,HZ(-6.37,(a+b)/2)+h),(.028,b-a,.045),'oleo','#9a8a6c',.003) for h in(.16,.46)]
for k_ in range(15): x=-6.33+.17*k_; h=q0.uniform(.50,.68); x<-3.95 and bx(HO,(x,-1.12+q0.gauss(0,.006),HZ(x,-1.12)+h/2-.05),(q0.uniform(.055,.10),.016,h+.10),'oleo',lin(['#9a8c74','#8b9294','#8a7460','#b5ab96'][q0.randrange(4)])*q0.uniform(.75,1.1),.003,Ry(q0.gauss(0,.03)))
[bx(HO,(-5.16,-1.095,HZ(-5.1,-1.1)+h),(2.42,.028,.045),'oleo','#9a8a6c',.003) for h in(.16,.46)]
z=HZ(-6.4,1.75); [tb(HO,q_,.011,'zinco','#c2a55c',10) for q_ in(curva([(-6.40,1.42,z+.03),(-6.40,1.42,z+.62),(-6.40,1.52,z+.78),(-6.40,1.98,z+.78),(-6.40,2.08,z+.62),(-6.40,2.08,z+.03)],6),[(-6.40,1.43,z+.20),(-6.40,2.07,z+.20)])]; [tb(HO,[(-6.40,y,z+.20),(-6.40,y,z+.775)],.006,'zinco','#c2a55c',7) for y in np.linspace(1.52,1.98,6)]
PL=Peca('placa_horta'); x,y=-6.445,.35; z=HZ(-6.4,y); bx(PL,(x,y,z+.44),(.014,.74,.34),'oleo','#cfc4a8',.003,Rx(.03)); [letra(PL,t,(0,0),tm,lambda u,w:(x-.0085,y-u,z+.44+dz+w+.03*u*-1),'casca',c_,'caveat-brush-400-normal',gasto=.85,s=3,passo=.012,larg=.68) for t,tm,dz,c_ in(('horta de todo mundo',.095,.075,'#2f4c74'),('pega o que for comer',.075,-.02,'#4a3a2c'),('e rega antes de ir',.065,-.105,'#4a3a2c'))]
RG=Peca('regador'); x,y=-4.85,.75; z=HZ(x,y); tor(RG,[(0,0),(0,.098),(.004,.10),(.20,.092),(.205,.086)],(x,y,z),(0,0,1),'zinco','#c9cbc8',34); tb(RG,[(x-.08,y,z+.05),(x-.22,y+.01,z+.20),(x-.30,y+.015,z+.27)],[.018,.013,.011],'zinco','#c9cbc8',12); tor(RG,[(0,.012),(.035,.042),(.040,.042),(.042,0)],(x-.30,y+.015,z+.27),(-.65,.03,.6),'zinco','#c9cbc8',22); tb(RG,curva([(x+.09,y,z+.05),(x+.17,y,z+.12),(x+.12,y,z+.24),(x-.02,y,z+.29),(x-.07,y,z+.20)],6),.008,'zinco','#c9cbc8',9)
for _ in range(60): x,y=q0.uniform(-6.3,-3.85),q0.uniform(-.9,8.0); abs(x+6.05-.0)>.25 and capim(PLN,(x,y,HZ(x,y)),q0.randint(6,18),q0.uniform(.05,.16),200+_,'#7f8a4a')
for y in np.linspace(-1.0,8.0,26): capim(PLN,(-6.60+q0.gauss(0,.02),y,HZ(-6.6,y)),q0.randint(5,14),q0.uniform(.04,.13),300+int(y*9),'#7f8a4a')
# ============================================================ 18: os feirantes. A casa é o depósito da barraca
e=EF; H=Peca('casa_18'); parede(H,'18t',e,2.75,0,[(.45,1.65,1.02,2.06),(2.45,3.25,0,2.20)],cor_vao='#7a886d'); testa_laje(H,e,e+L,'#8f8b7e',18); peitoril(H,e+.45,1.2,1.02); degrau(H,e+2.45,.80,'#8a857a'); C=Peca('casa_18_cima'); parede(C,'18c',e,2.66,ZL,[(1.3,2.7,1.0,2.10)],cor_vao='#7a886d'); peitoril(C,e+1.3,1.4,3.80)
janela(J,vd,e+.45,1.2,1.02,1.04,'#8a8f88',(1,2)); fundo(QF,e+.45,e+1.65,1.02,2.06,'#a5916f',ab=.35,n=8); com_vao(CS.grade_reta,e+.45,1.2,1.02,1.04,H,'B','#6d7470'); janela(J,vd,e+1.3,1.4,3.80,1.10,'#8a8f88',(0,3)); fundo(QF,e+1.3,e+2.7,3.80,4.90,'#7d8a96',ab=.30,n=9)
P=Peca('porta_18'); x=e+2.85; ca='#c2c0b6'; [bx(P,(x+s*.385,.07,1.15),(.03,.09,2.10),'casca',ca,.003) for s in(-1,1)]; bx(P,(x,.07,2.185),(.80,.09,.03),'casca',ca,.003); [bx(P,(x-.345+.0985*i,.080,1.135),(.093,.016,2.03),'casca',lin(ca)*(.94+.05*(i%2)),.004) for i in range(8)]; [bx(P,(x,.074,z),(.735,.026,.05),'casca',ca,.003) for z in(.14,2.135)]; bx(P,(x-.31,.060,1.08),(.036,.006,.19),'cromo','#ffffff',.002); tb(P,curva([(x-.31,.058,1.11),(x-.31,.015,1.11),(x-.29,.009,1.11),(x-.20,.011,1.108)],5),.0085,'cromo','#ffffff',10); bx(QF,(x,.165,1.12),(.90,.01,2.24),'casca','#14110f',.001,suja=0); bx(QF,(x,.075,.082),(.80,.15,.055),'cimento','#77736a',.004)
te=Peca('telhado_18'); telha(te,e+.01,e+L-.01,(yb,zb+.01),(1.1,zb+.01+(1.1-yb)*ti),'#b58a70',18,((1,6),(2,2))); ripas(te,e+.03,e+L-.03,(yb+.02,zb+.005),(1.1,zb+.005+(1.1-yb)*ti),'#8f8a72'); bx(te,(e+L/2,yb+.045,zb-.045),(L-.02,.022,.12),'madeira','#7a886d',.003); bx(te,(e+L/2,.075,5.48),(L-.01,.145,.12),'cimento','#8f8b7e',.004); M=Peca('muro_17_18'); lamina(M,'m18',2.8,1.75,eixo(.0,2.51),eixo(-.05,1.70),lambda x,z,a:(e+.065+a,-2.51+x,z)); lamina(M,'m18',2.8,1.75,eixo(.0,2.51),eixo(-.05,1.70),lambda x,z,a:(e-.065-a,-x,z)); capa_muro(M,e,0,-2.51,1.70,.19,'#8d8675'); gr(M,lambda u,v:(e-.065+.13*u,-2.51,-.05+1.75*v),2,8,'cimento','#8d8675')
# cobertura do quintal: ferro e telha de fibra verde; a luz do dia chega verde no chão
CO=Peca('cobertura_18'); fe='#5f6a62'; y0,y1=-2.72,-.03; z0,z1=2.36,2.60; za=lambda y:z0+(z1-z0)*(y-y0)/(y1-y0); FB=Peca('telha_fibra'); ondulada(FB,e+.03,e+L+.05,(y0,z0),(y1,z1),'#ffffff',18,'fibra')
for x in(.12,3.60): bx(CO,(e+x,YM,1.13),(.07,.07,2.32),'ferro',fe,.003); bx(CO,(e+x,(YM+0)/2,za(YM/2)-.055),(.04,2.60,.06),'ferro',fe,.002,Rx(math.atan2(z1-z0,y1-y0)))
for y in(YM,-1.75,-.90,-.06): bx(CO,(e+1.86,y,za(y)-.012 if y!=YM else za(y)-.03),(3.52,.04,.035 if y!=YM else .07),'ferro',fe,.002)
# portão pantográfico recolhido de um lado
PG=Peca('pantografico_18'); bx(PG,(e+1.86,YM,.012+HZ(e+1.8,YM)),(3.42,.035,.024),'ferro','#4a4d4a',.003); g0=e+.20; n=11; pa=.075
for i in range(n): x=g0+pa*i; [bx(PG,(x,YM+s*.012,1.10),(.018,.004,2.10),'ferro',fe,.001) for s in(-1,1)]
for i in range(n-1):
    for k_ in range(6): z=.20+.34*k_; x=g0+pa*i; [barra(PG,(x,YM+.004*s,z if s>0 else z+.30),(x+pa,YM+.004*s,z+.30 if s>0 else z),.014,.0035,'ferro',fe,.0006) for s in(-1,1)]; tor(PG,[(-.018,.0055),(-.015,.007),(.015,.007),(.018,.0055)],(x+pa/2,YM,z+.15),(0,1,0),'zinco','#9a9a94',8)
# a banana
def dedo(p,a,d,cai_,l,rf,ma,sd):   # fruta de cinco quinas, cabo e ponta preta
    d=np.array(d,float); d/=np.linalg.norm(d); P_=[np.array(a,float)]; N=18
    for i in range(N): d=d+np.array(cai_)*1./N; d/=np.linalg.norm(d); P_.append(P_[-1]+d*l/N)
    P_=np.array(P_); T_=np.gradient(P_,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; u=np.cross(T_[0],(.3,.5,.8)); u/=np.linalg.norm(u); vs=[];cs=[]; m=20; q=random.Random(sd); f0=q.uniform(0,6)
    for i in range(N+1):
        u=u-T_[i]*(u@T_[i]); u/=np.linalg.norm(u); w=np.cross(T_[i],u); t=i/N; R_=rf*({0:.34,1:.42,2:.72}.get(i,1.) if i<3 else(1. if i<N-2 else {N-2:.86,N-1:.52,N:.20}[i]))
        for k_ in range(m): b=2*pi*k_/m; vs.append(P_[i]+(u*math.cos(b)+w*math.sin(b))*R_*(1+.055*math.cos(5*b+f0))); qn=max(0,math.cos(5*b+f0)-.75)*2.2; pin=(max(0,dn((i*1.9+sd,k_*1.7,sd*.7))-.34)*3.4+max(0,dn((t*4,b,sd*1.3))-.35)*1.2)*ma; pt=1 if i>=N-1 else 0; vd_=max(0,1-t/.22)*.8+max(0,(t-.86)/.14)*.4*(1-pt); c=lin('#c99a2c')*(1-(1-ma)*.75)+lin('#6f8a34')*(1-ma)*.75; c=c*(1-vd_*.7)+lin('#7d8a3c')*vd_*.7; c=c*(1-min(.8,qn*.55*ma))+lin('#6b4a22')*min(.8,qn*.55*ma); c=c*(1-min(.85,pin))+lin('#4a3018')*min(.85,pin); cs.append(c*(1-pt)+lin('#241a12')*pt)
    p.add(vs,[(i*m+k_,i*m+(k_+1)%m,(i+1)*m+(k_+1)%m,(i+1)*m+k_) for i in range(N) for k_ in range(m)]+[tuple(range(N*m,(N+1)*m))],'casca',np.clip(cs,0,1),None,True,0)
def penca(p,c,ax,ang,n,l,ma,sd,sobe=1.):   # duas fileiras na mesma almofada
    q=random.Random(sd); ax=np.array(ax,float); ax/=np.linalg.norm(ax); a0=np.cross(ax,(.1,.9,.2)); a0/=np.linalg.norm(a0); b0=np.cross(ax,a0)
    for i in range(n): fl=i%2; t=(i/(n-1)-.5)*1.9+ang; o=a0*math.cos(t)+b0*math.sin(t); dedo(p,np.array(c)+o*(.030+.010*fl)-ax*.014*fl,o+ax*(-.15-.35*fl),(ax*1.0*sobe+o*-.15)*1.55,l*q.uniform(.88,1.08),.0175*q.uniform(.92,1.06),min(1,max(0,ma+q.gauss(0,.08))),sd*17+i)
    gr(p,lambda u,v:(lambda t:np.array(c)+(a0*math.cos(t)+b0*math.sin(t))*(.026+.020*math.sin(pi*v))+ax*(-.030+.045*v))(ang-1.0+2.0*u),14,5,'folha','#8a8a4a',suja=0)
def cacho(p,c,n,ma,sd,l=.175):
    q=random.Random(sd); x,y,z=c; tb(p,curva([(x,y,z),(x+.004,y,z-.25),(x-.004,y+.01,z-.09*n-.10),(x+.02,y,z-.09*n-.30)],7),[.021-.0005*i for i in range(22)],'folha','#7d8450',12,suja=0)
    for k_ in range(n): penca(p,(x+.0,y,z-.13-.088*k_),(0,0,1),k_*2.75+q.uniform(-.2,.2),17,l*(1-.05*k_),ma+(k_*.035 if ma<.9 else 0),sd*5+k_)
FR=Peca('bananas'); GN=Peca('ganchos_18')
for k_,(x,y,n,ma) in enumerate(((1.02,-1.72,9,.92),(1.62,-1.72,7,.62),(2.20,-1.72,9,.30))): zt=za(y)-.03; tb(GN,curva([(e+x,y,zt),(e+x,y,zt-.05),(e+x+.025,y,zt-.09),(e+x,y,zt-.12),(e+x-.018,y,zt-.10)],5),.005,'ferro','#3a3a38',8); tb(GN,[(e+x,y,zt-.115),(e+x+.006,y+.006,zt-.17),(e+x,y,zt-.20)],.004,'pano','#a5916f',6); cacho(FR,(e+x,y,zt-.19),n,ma,41+k_)
CX=Peca('caixotes')
def caixote(c,rot,sd,l=.50,w=.34,h=.26):
    q=random.Random(sd); Ra=Rz(rot); W=lambda x,y,z:np.array(c)+Ra@np.array([x,y,z]); ma=lin('#d9c29a')*q.uniform(1.7,2.5)
    for sx in(-1,1): 
        [bx(CX,W(sx*(l/2-.011),0,.012+z_),(.012,w,.072),'madeira',ma*q.uniform(.8,1.1),.002,Ra@Rx(q.gauss(0,.012))) for z_ in(.036,.122,.208)]
        [bx(CX,W(sx*(l/2-.030),sy*(w/2-.022),h/2),(.026,.026,h),'madeira',ma*.9,.002,Ra) for sy in(-1,1)]
    for sy in(-1,1): [bx(CX,W(0,sy*(w/2+.005),.012+z_+q.gauss(0,.002)),(l,.008,.070),'madeira',ma*q.uniform(.78,1.12),.0015,Ra@Ry(q.gauss(0,.008))) for z_ in(.036,.122,.208) if q.random()>.05]
    [bx(CX,W(0,-w/2+.045+.062*i,.006),(l-.03,.052,.008),'madeira',ma*q.uniform(.8,1.1),.001,Ra) for i in range(int((w-.04)/.062))]; letra(CX,['SÍTIO BOA VISTA','VALE DO RIBEIRA','NANICA'][sd%3],(0,0),.046,lambda u,z_:tuple(W(u,-w/2-.0098,.135+z_)),'casca','#5a2a20' if sd%2 else '#2a4a34','archivo-black-400-normal',gasto=.55,s=sd,passo=.010,larg=.42); return W
def forra(W,sd,ma):   # jornal, e a penca deitada por cima
    q=random.Random(sd); gr(CX,lambda u,v:W(-.225+.45*u,-.15+.30*v,.115+.05*abs(2*v-1)**3+.014*dn((u*6,v*6,sd))),30,20,'pano','#b9b6a8',suja=0); [penca(FR,W(-.13+.26*i,.02*(-1)**i,.200),tuple(W(0,.35*(-1)**i,1)-W(0,0,0)),q.uniform(-.4,.4)+i*pi,9,.165,ma+.06*i,sd*3+i,.75) for i in(0,1)]
base=lambda x,y:max(HZ(e+x+a,y+b) for a in(-.22,.22) for b in(-.15,.15)); PX=(.42,-.36); b0=base(*PX)
for k_,(dx,dy,z,rt) in enumerate(((0,0,0,.03),(.01,-.01,.262,-.05),(-.01,.0,.524,.04))): W=caixote((e+PX[0]+dx,PX[1]+dy,b0+z),rt,k_+1)
b1=base(.98,-.37); W=caixote((e+.98,-.37,b1),-.06,4); W=caixote((e+.99,-.38,b1+.262),.05,5); forra(W,5,.95)
b2=base(.42,-.98); W=caixote((e+.42,-.98,b2),pi/2+.05,6); forra(W,6,.55); b3=base(1.72,-.34); W=caixote((e+1.72,-.34,b3),.10,7); forra(W,7,.80)
# cartela de preço na parafina, no arame; barraca desmontada, lona, balança, chapéu, carrinho
CT=Peca('cartelas')
for (x,y,z),l1,l2,c_ in(((1.42,-2.44,1.98),'PRATA','8 a dúzia','#a8321f'),((1.98,-2.44,2.02),'NANICA','6 a dúzia','#2f4c74'),((2.56,-2.44,1.96),'DA TERRA','só hoje (todo dia)','#2a4a34')): x+=e; Ra=Rz(.0+.1*math.sin(x*7)); W=lambda u,w,q=0.:np.array([x,y,z])+Ra@np.array([u,q,w]); bx(CT,(x,y,z),(.25,.003,.17),'casca','#cfc8ae',.0008,Ra); letra(CT,l1,(0,0),.062,lambda u,w:tuple(W(u,.030+w,-.0024)),'casca',c_,'caveat-brush-400-normal',larg=.225); letra(CT,l2,(0,0),.044,lambda u,w:tuple(W(u,-.038+w,-.0024)),'casca','#2a2523','caveat-brush-400-normal',larg=.225); [tb(CT,[W(s*.11,.08),(x+s*.09,y-.005,za(y)-.06-.0*z),(x+s*.09,y+.01,za(y)-.05)],.0009,'zinco','#ffffff',4) for s in(-1,1)]
BR=Peca('barraca_18'); q0=random.Random(6)
for k_ in range(7): a_=np.array([e+3.40+.035*(k_%4),-.22-.05*(k_//2),HZ(e+3.35,-.3)+.004]); b_=np.array([e+3.49+.025*(k_%4)+.02*q0.random(),-.055-.022*(k_%3),2.05+.12*q0.random()]); tb(BR,[a_,b_],.0165,'madeira' if k_%3 else 'zinco',['#8f9a9c','#a5916f','#b3a07e'][k_%3],10)
P_=[np.array([e+3.36,-.60,HZ(e+3.36,-.6)+.095]),np.array([e+3.34,-1.95,HZ(e+3.34,-1.95)+.095])]
def rolo(u,v): a=2*pi*u*3.2; R_=.040+.052*u; d=P_[1]-P_[0]; q=P_[0]+d*v; return q+np.array([R_*math.cos(a),0,R_*math.sin(a)*.92])*(1+.05*dn((v*9,u*4,1)))+np.array([.012*math.sin(v*5),0,0])
k0=len(BR.b); gr(BR,rolo,96,44,'capa','#ffffff',suja=0); v,f,m,cs,uv,li,su=BR.b[k0]; cs=np.array([(lin('#c9a23a') if int(((q[1]+.6)*-6.2)%2) else lin('#cfcabb'))*1.5 for q in v]); BR.b[k0]=(v,f,m,np.clip(cs,0,1),uv,li,su); [tb(BR,[P_[0]+(P_[1]-P_[0])*t+.100*np.array([math.cos(a),0,math.sin(a)*.95]) for a in np.linspace(0,2*pi,24)[:-1]],.005,'pano','#a5916f',6,True) for t in(.22,.76)]
BL=Peca('balanca'); x,y,z=e+2.98,-1.75,za(-1.75)-.05; tb(BL,curva([(x,y,z+.02),(x,y,z-.04),(x+.02,y,z-.075),(x,y,z-.10)],5),.005,'zinco','#ffffff',8); tor(BL,[(-.030,.0),(-.030,.105),(-.022,.112),(.022,.112),(.030,.105),(.030,.0)],(x,y,z-.21),(0,-1,0),'casca','#a8321f',40); tor(BL,[(.0305,.098),(.032,.098),(.032,0)],(x,y,z-.21),(0,-1,0),'casca','#d6d3c6',40); [bx(BL,(x+.082*math.sin(a),y-.0330,z-.21+.082*math.cos(a)),(.0022 if k_%5 else .004,.001,.012 if k_%5 else .018),'casca','#1c1d1f',.0002,Ry(a)) for k_ in range(40) for a in(2*pi*k_/40,)]; [letra(BL,str(k_*2),(0,0),.022,lambda u,w:(x+.058*math.sin(a)+u,y-.0332,z-.21+.058*math.cos(a)+w),'casca','#1c1d1f','barlow-600-normal') for k_ in range(8) for a in(2*pi*k_/8,)]; bx(BL,(x+.012,y-.035,z-.185),(.005,.0015,.078),'casca','#a8321f',.0005,Ry(.42)); tb(BL,[(x,y,z-.32),(x,y,z-.40)],.006,'zinco','#ffffff',8)
gr(BL,lambda u,v:(x+.15*v*math.cos(2*pi*u),y+.15*v*math.sin(2*pi*u),z-.80+.045*v**2.5),44,10,'zinco','#d3d5d2'); [tb(BL,[(x,y,z-.40),(x+.148*math.cos(a),y+.148*math.sin(a),z-.756)],.0016,'zinco','#ffffff',4) for a in(.5,2.6,4.7)]; penca(FR,(x,y,z-.735),(.2,.1,1),1.2,7,.16,.85,77,.7)
CH=Peca('chapeu'); c=np.array([e+2.02,-.030,1.86]); parafuso(CH,(c[0],-.004,1.90),(0,-1,0),.004,'#5a4a40'); k0=len(CH.b); gr(CH,lambda u,v:c+(lambda R_,h:np.array([R_*math.cos(2*pi*u),-h,R_*math.sin(2*pi*u)*.96+.0]))(*((lambda t:(.095*min(1,t/.25)**.6,.115-.012*(t/.25)**3) if t<.25 else(.095+.006*(t-.25)/.2,.103-.09*(t-.25)/.2) if t<.45 else(.101+.115*(t-.45)/.55,.013+.016*((t-.45)/.55)**2+.012*math.sin(4*pi*u)*((t-.45)/.55)))(v))),90,40,'madeira','#c9a868',suja=0); gr(CH,lambda u,v:c+np.array([(.1015)*math.cos(2*pi*u),-.020-.022*v,.1015*.96*math.sin(2*pi*u)]),60,2,'pano','#5a2a20',suja=0)
CF=Peca('carrinho_feira'); x,y=e+2.18,-.62; z=HZ(x,y); fr='#a8321f'; Ra=Rz(-.25); W=lambda a,b,c_:np.array([x,y,z])+Ra@np.array([a,b,c_])
for s in(-1,1): tb(CF,[W(*q) for q in curva([(s*.19,-.12,.10),(s*.19,.02,.50),(s*.19,.13,.95),(s*.17,.20,1.12)],5)],.013,'ferro',fr,10); rodinha(CF,W(s*.245,-.06,.125),.125,.045,tuple(Ra@np.array([1,0,0])))
tb(CF,[W(-.25,-.06,.125),W(.25,-.06,.125)],.010,'zinco','#b0b0ac',9); [tb(CF,[W(-.19,-.12+.245*(h-.10)/.85*1.0,h),W(.19,-.12+.245*(h-.10)/.85,h)],.010,'ferro',fr,9) for h in(.20,.48,.78)]; tb(CF,[W(-.17,.20,1.12),W(.17,.20,1.12)],.015,'casca','#1d1e20',10); [tb(CF,[W(*q) for q in((s*.17,-.13,.06),(s*.17,-.36,.045))],.010,'ferro',fr,8) for s in(-1,0,1)]; tb(CF,[W(-.17,-.36,.045),W(.17,-.36,.045)],.010,'ferro',fr,8)
bx(NU,(e+2.02,-.012,2.28),(.26,.014,.13),'madeira','#c2a678',.003,Ry(.04)); letra(NU,'18',(0,0),.10,lambda u,w:(e+2.02+u,-.0198,2.28+w-.04*u),'casca','#5a2a20','archivo-black-400-normal',gasto=.75,s=5,passo=.012)
fio(fi,[(e+2.0,-.012,2.60),(e+2.0,-.05,2.56),(e+1.9,-1.0,za(-1.0)-.05),(e+1.86,-1.30,za(-1.3)-.06),(e+1.86,-1.32,2.30)],.0032,'#c9c5b6'); lampada(fi,AC,e+1.86,-1.32,2.255)
# aventais na janela de cima, em cabide de arame
VR=Peca('varal_18'); xa,xb=e+.10,e+1.22; yv,zv=-.44,4.86; [(tb(VR,[(x,-.004,zv),(x,yv-.05,zv)],.009,'ferro','#6d7470',9),tb(VR,[(x,-.004,zv-.32),(x,yv+.06,zv-.01)],.0065,'ferro','#6d7470',8),bx(VR,(x,-.006,zv-.16),(.030,.006,.40),'ferro','#6d7470',.001)) for x in(xa,xb)]; LN=lambda x:np.array([x,yv,zv+.012-.03*4*(x-xa)/(xb-xa)*(1-(x-xa)/(xb-xa))]); tb(VR,[LN(x) for x in np.linspace(xa,xb,40)],.0014,'casca','#c5cbbf',5)
for k_,(xc,m) in enumerate(((.30,'a'),(.80,'b'))):
    l,h=.46,.70; nu_,nv_=32,48; x0=xa+xc-l/2; ini=[tuple(LN(x0+l*(.5+(i/nu_-.5)*.90))+np.array([0,(.020*math.sin(i/nu_*8+k_*2)+.008*math.sin(i*1.2))*min(1,j/3)+.04*j/nv_*(-1)**k_,-h*j/nv_-.004])) for i in range(nu_+1) for j in range(nv_+1)]; pinos=[2,nu_-2]; pin=[(i+a)*(nv_+1)+b for i in pinos for a in(-1,0,1) for b in(0,1)]; fs=gradef(nu_,nv_); q=cai(f'avental{k_}',ini,fs,pin,(),90,.34,.16)
    g_=q.reshape(nu_+1,nv_+1,3); s_=g_.copy(); s_[1:-1]=.5*g_[1:-1]+.25*(g_[2:]+g_[:-2]); s_=s_.reshape(-1,3); s_[pin]=q[pin]; q=s_; t=Peca(f'avental_{k_+1}'); t.add(q,fs,'avental_'+m,'#ffffff',[[(a_/nu_,1-b_/nv_) for a_,b_ in((i,j),(i+1,j),(i+1,j+1),(i,j+1))] for i in range(nu_) for j in range(nv_)],True,0); t.pin=np.array([max([0]+[min(1,max(0,1.45-math.hypot((a-i)*l/nu_,b*h/nv_)/.025)) for i in pinos]) for a in range(nu_+1) for b in range(nv_+1)]); [pregador(VR,LN(q[i*(nv_+1)][0])-np.array([0,0,.004]),(1,0,0),k_*7+i,'#b59a70') for i in pinos]; [tb(VR,curva([q[c_],q[c_]+np.array([.04*s,-.01,-.10]),q[c_]+np.array([.06*s,.0,-.26]),q[c_]+np.array([.05*s,.01,-.42])],5),.0028,'pano','#3f5c46' if m=='a' else '#8b8468',5) for s,c_ in((-1,22),(1,nu_*(nv_+1)+22))]; TEC[f'avental_{k_+1}']=dict(tipo='avental',preso=[q[i*(nv_+1)].tolist() for i in pinos],peso_kg=.16)
gr(CA,lambda u,v:(e+.02+(L-.04)*u,yb-.075-.055*math.cos(pi*v),zb-.045-.012*u-.055*math.sin(pi*v)),60,10,'casca','#8f8d86',suja=.5); x=e+L-.10; tb(CA,curva([(x,yb-.075,zb-.11),(x,yb-.075,zb-.22),(x,-.055,zb-.46),(x,-.055,zb-.60)],5)+[(x,-.055,h) for h in np.linspace(zb-.8,2.95,10)]+[(x,-.075,2.86),(x,-.16,2.80)],.034,'casca','#8f8d86',16)
FR_=Peca('fio_da_rua_2')
for x,z,p_,fl in((EZ+3.45,5.18,(-9.2,-7.0,7.1),.32),(EF+.25,4.98,(15.6,-6.2,7.1),.42)): a=np.array([x,-.09,z]); tb(FR_,[(x,.0,z),(x,-.085,z)],.007,'ferro','#5d6a68',8); tor(FR_,[(-.03,.012),(-.028,.028),(-.010,.028),(-.005,.017),(.005,.017),(.010,.028),(.028,.028),(.03,.012)],a,(0,0,1),'casca','#5d2a20',18); multiplex(FR_,a,np.array(p_),fl); tb(FR_,curva([a,(x+.03,-.03,z-.1),(x+.03,-.012,z-.2),(x+.03,-.012,2.9)],4),.006,'casca','#17181a',7)
for x,y,n,h,s in((-3.70,-2.60,14,.14,1),(-2.4,-2.70,10,.10,2),(-.2,-2.52,16,.16,3),(-3.70,-.08,10,.10,4),(14.95,-2.66,12,.12,5),(18.3,-2.68,16,.15,6),(16.4,-3.62,7,.06,7),(-1.9,-5.35,14,.09,8),(17.1,-5.33,12,.08,9)): capim(PLN,(x,y,HZ(x,y)),n,h,400+s,'#7f8a4a')
# o 14 perde o pedaço de telhado da vizinha velha
t4=Peca('telhado_14'); E0,E1=-.075,3.625; telha(t4,E0+.01,E1+.02,(-.40,5.395),(1.1,5.395+1.5*ti),'#a1948a',2,((1,9),)); ripas(t4,E0+.02,E1,(-.38,5.39),(1.1,5.39+1.5*ti),'#a59478'); bx(t4,((E0+E1)/2,-.355,5.34),(E1-E0-.01,.022,.12),'madeira','#a9a89c',.003); bx(t4,((E0+E1)/2,.075,5.47),(E1-E0,.145,.10),'cimento','#8d8a80',.004)
SA=Peca('saia_chao'); G=GC['chaoc']; h,w=G.shape   # espessura do chão: guia com face, e saia nas emendas para não abrir fresta
gr(SA,lambda u,v:(-7.83-.012*v,8.3-14.9*u,am(G,-7.83,8.3-14.9*u,-7.83,4.055,8.3,14.9)-(.17*v)),260,3,'cimento','#a39f94',suja=.6)
for x_ in(-3.775,-.075,14.725): gr(SA,lambda u,v:(x_+.012*(v-.5),0-6.6*u,min(HZ(x_-.05,-6.6*u),HZ(x_+.05,-6.6*u) if x_!=-.075 else HZ(x_-.05,-6.6*u))-.006-.10*(abs(2*v-1))),120,2,'cimento','#8a8577',suja=0)
gr(SA,lambda u,v:(-7.83+26.3*u,-6.6+.02*v,-.045-.10*v),40,2,'cimento','#8d877a',suja=0); gr(SA,lambda u,v:(-7.9+26.4*u,8.2-14.85*v,-.19),4,4,'cimento','#4a4640',suja=0)
VZ=Peca('vizinhanca_2'); gr(VZ,lambda u,v:(-24+56*u,-6.55-14*v,-.075),8,6,'cimento','#8d877a',suja=0); gr(VZ,lambda u,v:(18.43+12*u,-6.62*v,-.05-.02*v),6,8,'cimento','#8d877a',suja=0); gr(VZ,lambda u,v:(-7.83-16*u,8.3-14.9*v,-.10-.03*u),8,8,'cimento','#6d6a64',suja=0); gr(VZ,lambda u,v:(-24+22*u,8.3+14*v,-.10),6,6,'cimento','#5a6a42',suja=0)
bpy.context.scene.frame_set(1); OB=[]
for p in TODAS:
    if not p.b: continue
    o=fecha(p); OB.append(o)
    if hasattr(p,'pin'): c=o.data.color_attributes['uso']; c.data.foreach_set('color',np.c_[p.pin,0*p.pin,0*p.pin,0*p.pin+1].ravel())
for m in bpy.data.materials:
    if m.name.startswith('M_pf_avental'): T=m.node_tree; b=T.nodes['Principled BSDF']; i=next(n for n in T.nodes if n.type=='TEX_IMAGE' and n.image.filepath.endswith('_cor.jpg')); T.links.new(i.outputs[0],b.inputs['Base Color']); [T.nodes.remove(n) for n in list(T.nodes) if n.type in('MIX','VERTEX_COLOR')]
json.dump(TEC,open(S+'tecidos2.json','w')); tri={}
for o in OB: o.data.calc_loop_triangles(); tri[o.name]=len(o.data.loop_triangles)
print(sorted(tri.items(),key=lambda q:-q[1])[:16]); print('TOTAL',sum(tri.values())); bpy.ops.wm.save_as_mainfile(filepath='/tmp/pf/fileira2.blend')
