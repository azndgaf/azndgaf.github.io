# Casa 29, Marlene, técnica de enfermagem no plantão da noite: a casa que dorme de dia. Origem: canto esquerdo da frente; X direita de quem olha da rua, -Y rua. python3 monta_29.py
from kitb import *
bpy.ops.wm.read_factory_settings(use_empty=True); r=random.Random(29); L=3.7; BR='#c9c5bb'; GF='#8f8c98'; AL='#5a5048'; UN_='#2f6f73'
V1=[(.35,2.05,.95,2.05),(2.55,3.37,0,2.20)]; V2=[(.55,1.75,1.0,2.10),(2.50,3.10,1.45,2.05)]
H=ficha(Peca('casa_29'),'fixo','reboco'); parede(H,'b2t',0,2.75,0,V1,cor_vao='#aaa69c'); parede(H,'b2c',0,2.66,ZL,V2,cor_vao='#85828f'); testa_laje(H,0,L,'#aaa396',29); peitoril(H,.35,1.7,.95,0,'#5d5a58'); peitoril(H,2.50,.6,4.25,0,'#5d5a58')
PD=ficha(Peca('pedra_29'),'fixo','pedra'); pedra(PD,0,L,-.03,.90,-.012,vaos=((2.55,3.37),)); 
for a,b in((0,2.55),(3.37,L)): bx(PD,((a+b)/2,-.022,.912),(b-a,.050,.026),'cimento_rua','#d5cfc2',.004)
[gr(PD,lambda u,v:(x,-.030*(u if s<0 else 1-u)+.004,-.03+.94*v),2,8,'cimento_rua','#8f8674') for x,s in((2.55,1),(3.37,-1))]
ti=math.radians(17); yb,zb,cum=-.40,5.42,4.15; tel=lambda y:zb+((y if y<cum else 2*cum-y)-yb)*math.tan(ti)
for x,s in((.004,-1),(L-.004,1)): gr(H,lambda u,v:(lambda y:(x,y,-.03+(tel(y)-.02)*v))(8.3*u if s>0 else 8.3*(1-u)),16,12,'reboco','#a5a29a')
gr(H,lambda u,v:(L*(1-u),8.3,-.03+tel(8.3)*v),8,10,'reboco','#a5a29a'); [bx(H,(x,8.31,z),(.9,.05,.9),'casca','#30353a',.01) for x,z in((1.0,1.6),(2.6,4.4))]
for a,b in(((.05,8.3),(.05,12.5)),((L-.05,12.5),(L-.05,8.3)),((L,12.45),(0,12.45))): a,b=np.array(a),np.array(b); d=b-a; n=np.array([d[1],-d[0]])/np.linalg.norm(d); [gr(H,lambda u,v:(*(a+d*(u if s>0 else 1-u)+n*s*.05),2.08*v),8,4,'reboco','#8f897c') for s in(1,-1)]; gr(H,lambda u,v:(*(a+d*u+n*(.05-.10*v)),2.08),6,1,'cimento','#8a8576')
# ===== embaixo: persiana de enrolar fechada, com duas ripas que escaparam. Ninguém vê, ninguém é visto
J=ficha(Peca('persiana_29'),'quebra','plastico',nota='trinca e solta ripa por ripa'); persiana(J,.35,1.70,.95,1.10,.045,'#cbc7ba',((9,.020),(10,.034))); bx(J,(1.2,.02,2.00),(1.70,.05,.14),'casca','#c5c1b4',.006); bx(J,(1.2,.13,1.5),(1.8,.01,1.3),'casca','#0e0d0c',.001,suja=0)
VI=ficha(Peca('vidros_29'),'quebra','vidro_comum')
# em cima: papel-alumínio no vidro inteiro. É assim que se faz noite ao meio-dia
JA=ficha(Peca('janela_29'),'fixo','aco'); al='#8f8a80'; x0,x1,z0,z1=.55,1.75,3.80,4.90
for x in(x0+.018,x1-.018,1.15): bx(JA,(x,.055,(z0+z1)/2),(.036,.055,z1-z0),'casca',al,.003)
for z in(z0+.018,z1-.018): bx(JA,((x0+x1)/2,.055,z),(x1-x0-.07,.055,.036),'casca',al,.003)
[bx(VI,((a+b)/2,.050,(z0+z1)/2),(b-a,.003,z1-z0-.07),'vidro','#ffffff',.0005,suja=0) for a,b in((x0+.036,1.132),(1.168,x1-.036))]; bx(JA,(1.105,.024,4.32),(.016,.014,.12),'casca','#2a2826',.003)
FO=ficha(Peca('papel_aluminio_29'),'fixo','plastico',nota='preso por dentro do vidro; a ponta que descolou deixa ver o escuro'); g0=random.Random(9)
def alu(a,b,c,d,sd,ponta=False):
    nu,nv=40,58; vs=[]; am=lambda a_,b_,s:(1-abs(dn((a_*s,b_*s,sd+s)))*3.2); q=random.Random(sd)
    for i in range(nu+1):
        for j in range(nv+1):
            u,v=i/nu,j/nv; dob=.0040*abs(math.sin(v*pi*4.0+.3))**14; k=max(0,(u+v-1.62)/.38) if ponta else 0; vs.append((a+(b-a)*u-k*.09,.072+.0055*am(u,v*1.6,5.)+.0032*am(u,v*1.6,13.)+.0016*q.random()-dob+k*.07,c+(d-c)*v-k*.17))
    FO.add(vs,[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)],'aluminio','#ffffff',None,False,0)
alu(x0+.03,1.14,z0+.03,z1-.03,1); alu(1.16,x1-.03,z0+.03,z1-.03,2,True); bx(FO,(1.15,.16,4.35),(1.3,.01,1.3),'casca','#0b0a0a',.001,suja=0)
for x,z,ro in((.62,4.86,.1),(1.05,4.87,-.05),(1.24,4.86,.0),(1.70,4.1,1.5),(.59,4.0,1.6)): bx(FO,(x,.060,z),(.085,.0012,.026),'casca','#b9a878',.0003,Ry(ro),suja=0)
# banheiro: vitrô canelado com a luz que ela deixa acesa para fingir que tem gente
bx(JA,(2.8,.055,4.265),(.60,.05,.03),'casca',al,.002); bx(JA,(2.8,.055,4.835),(.60,.05,.03),'casca',al,.002); [bx(JA,(x,.055,4.55),(.03,.05,.60),'casca',al,.002) for x in(2.515,3.085)]
for k in range(4): bx(VI,(2.8,.055,4.335+.138*k),(.545,.0045,.140),'vidro_canelado','#ffffff',.0006,Rx(-.42),suja=0); tub(JA,[(2.53,.055,4.335+.138*k),(3.07,.055,4.335+.138*k)],.004,al,5,'casca')
QF=ficha(Peca('fundo_banheiro_29'),'fixo','azulejo'); [gr(QF,f_,4,4,'casca','#c9cfca',suja=0) for f_ in(lambda u,v:(2.35+.9*u,.62,4.1+.9*v),lambda u,v:(2.35,.15+.47*u,4.1+.9*v),lambda u,v:(3.25,.62-.47*u,4.1+.9*v),lambda u,v:(2.35+.9*u,.15+.47*v,4.1),lambda u,v:(2.35+.9*u,.62-.47*v,5.0))]; [tor(QF,[(0,0),(0,.026),(.10,.028),(.11,.012),(.125,.012),(.13,0)],(x,.20,4.262),(0,0,1),'casca',c,14) for x,c in((2.66,'#5f9a8a'),(2.76,'#c98fa5'),(2.99,'#d5d0c2'))]
# ===== jardineira de concreto com babosa: planta que aguenta quem esquece
JD=ficha(Peca('jardineira_29'),'fixo','concreto'); c0='#c5beb0'; bx(JD,(1.15,-.19,3.35),(1.56,.36,.05),'cimento_rua',c0,.006); bx(JD,(1.15,-.345,3.50),(1.56,.05,.30),'cimento_rua',c0,.008); [bx(JD,(x,-.18,3.50),(.05,.33,.30),'cimento_rua',c0,.006) for x in(.395,1.905)]; bx(JD,(1.15,-.17,3.585),(1.44,.31,.04),'cimento','#4a3828',.01); [tor(JD,[(0,.012),(.09,.012),(.09,.009),(.0,.009)],(x,-.37,3.40),(0,-1,-.2),'casca','#b5b1a2',10) for x in(.75,1.6)]
PL=ficha(Peca('plantas_29'),'mexe','folha',colisao='só os vasos'); [babosa(PL,(x,-.17),3.60,k,10,l) for k,(x,l) in enumerate(((.58,.30),(.92,.38),(1.30,.26),(1.66,.36)))]
for k in range(16): x=.46+k*.088+r.gauss(0,.02); tb(PL,curva([(x,-.30,3.60),(x+.01,-.39,3.66),(x+r.gauss(0,.05),-.42,3.52),(x+r.gauss(0,.09),-.41,3.36-r.random()*.22)],3),[.004]*9+[.002],'folha',('#8a9458','#a08f5a')[k%3==0],4,suja=0)
# ===== ar que trabalha de dia: caixa branca, dreno que cai no ralo, não na parede
AR=ficha(Peca('ar_29'),'fixo','chapa_fina',som='zumbido do compressor das 8h às 16h; calado de noite'); x,z=2.80,3.42; bx(AR,(x,-.21,z),(.76,.27,.54),'casca','#d3d0c4',.016); [bx(AR,(x-.13,-.352,z-.21+.030*k),(.46,.008,.012),'casca','#b5b2a6',.002) for k in range(15)]; tor(AR,[(0,.215),(.006,.215),(.006,.205),(0,.205)],(x-.13,-.350,z),(0,-1,0),'casca','#a5a296',30); bx(AR,(x-.13,-.343,z),(.44,.004,.44),'casca','#23262a',.001,suja=0); bx(AR,(x+.24,-.348,z+.12),(.17,.004,.09),'casca','#8f9aa0',.001); [bx(AR,(x+s*.28,-.17,z-.295),(.035,.34,.04),'ferro','#8d8a80',.002) for s in(-1,1)]; [tb(AR,curva([(x+.37,-.20,z-.12+d),(x+.47,-.16,z-.10+d),(x+.50,-.06,z+.10),(x+.50,-.03,z+.36),(x+.50,.02,z+.40)],5),.018,'casca','#d8d4c6',8) for d in(0,.05)]; tb(AR,curva([(x+.20,-.12,z-.27),(x+.20,-.10,z-.36),(x+.62,-.045,z-.42),(x+.80,-.045,z-.50)],4)+[(3.60,-.045,2.4),(3.60,-.045,1.2),(3.60,-.060,.14),(3.58,-.12,.06)],.010,'casca','#cfcabb',7)
# ===== telhado de fibrocimento e o aquecedor solar de forro de PVC pintado de preto
TL=ficha(Peca('telhado_29'),'quebra','concreto',quebra='telha ondulada trinca sob peso'); fibro(TL,-.02,L-.02,(yb,zb),(cum+.02,tel(cum)+.005),'#d8d4c8',3); fibro(TL,-.02,L-.02,(2*cum-yb,zb),(cum-.02,tel(cum)+.005),'#d8d4c8',4); gr(TL,lambda u,v:(-.02+3.70*u,cum-.20+.40*v,tel(cum)+.085-.11*abs(2*v-1)**1.4+.022*math.sin(u*3.7/.177*2*pi)*abs(2*v-1)),160,6,'cimento_rua','#c5c0b2',suja=.4); bx(TL,(L/2-.02,yb+.09,zb-.02),(L-.02,.05,.12),'madeira','#9a8a70',.003); [bx(TL,(.10+.58*k,-.13,zb+.02),(.05,.50,.07),'madeira','#8a7a62',.003,Rx(ti)) for k in range(7)]
SO=ficha(Peca('aquecedor_solar_29'),'quebra','plastico',nota='feito em casa: três placas de forro pintadas de preto'); nrm=np.array([0,-math.sin(ti),math.cos(ti)]); sob=np.array([0,math.cos(ti),math.sin(ti)]); PT=lambda x,s,o:np.array([x,yb,zb])+sob*s+nrm*(.075+o)
for k in range(3): xa=.35+.68*k; gr(SO,lambda u,v:PT(xa+.60*u,.55+1.55*v,.030+.006*(abs(math.sin(u*pi*12))>.25)),48,3,'casca','#1b1c1e',suja=0); gr(SO,lambda u,v:PT(xa+.60*u,.55-.0*v,.030*v-.01),2,1,'casca','#141516')
for s_ in(.52,2.13): tb(SO,[PT(.22,s_,.03),PT(2.45,s_,.03)],.024,'casca','#b9b5a6',10)
tb(SO,curva([PT(2.45,2.13,.03),PT(2.58,2.13,.03),PT(2.75,2.2,.06),PT(2.85,2.35,.16)],5),.024,'casca','#b9b5a6',10); c=PT(3.02,2.75,.27); tor(SO,[(-.42,0),(-.42,.20),(-.38,.235),(.38,.235),(.42,.20),(.42,0)],c,tuple(sob),'casca','#3f6d94',30); [tb(SO,[c+sob*q+np.array([.238*math.cos(t),0,0])+nrm*.238*math.sin(t) for t in np.linspace(0,2*pi,25)[:-1]],.007,'casca','#2f5474',5,True) for q in(-.2,.2)]
# ===== cobertura de policarbonato fumê na porta
CO=ficha(Peca('cobertura_29'),'fixo','aco'); PO=ficha(Peca('policarbonato_29'),'quebra','plastico'); fe=AL; xa,xb=2.30,3.62; zc=lambda y:2.60+.12*y
for x in(xa,(xa+xb)/2,xb): bx(CO,(x,-.56,zc(-.56)),(.03,1.13,.04),'ferro',fe,.002,Rx(math.atan(.12)))
[bx(CO,((xa+xb)/2,y,zc(y)),(xb-xa,.03,.04),'ferro',fe,.002) for y in(-.02,-.56,-1.12)]; [tb(CO,[(x,-.01,2.10),(x,-.92,zc(-.92)-.02)],.010,'ferro',fe,6) for x in(xa,xb)]; gr(PO,lambda u,v:(xa-.03+(xb-xa+.06)*u,-1.17*v,zc(-1.17*v)+.024),4,4,'poli_fume','#ffffff',suja=0); q0=random.Random(3); [folha(PL,(q0.uniform(xa,xb),y,zc(y)+.03),(q0.gauss(0,1),q0.gauss(0,1),.05),.05,.02,.1,'#7a5a34',0,4,'oval',.3) for y in[q0.uniform(-1.1,-.1) for _ in range(9)]]
# ===== porta de madeira envernizada, olho mágico, tapete; a escala na parede
PT_=Peca('porta_29',(3.355,.07,PI)); ficha(PT_,'mexe','madeira',pivo_eixo='y',abre=0,responde='trancada e com pega-ladrão. De dia: três batidas e uma voz de sono, "tô dormindo, meu amor". De noite: ninguém responde, só a luz do banheiro'); mv='#a0683e'; bx(PT_,(2.96,.085,1.145),(.775,.022,2.07),'madeira',mv,.002)
for u in(2.60,3.32): bx(PT_,(u,.075,1.145),(.075,.036,2.07),'madeira',mv,.004)
for z,a in((.20,.18),(1.02,.10),(2.12,.12)): bx(PT_,(2.96,.075,z),(.65,.036,a),'madeira',mv,.004)
for a,b in((.31,.95),(1.09,2.04)): [bx(PT_,(2.96+s*.155,.073,(a+b)/2),(.27,.026,b-a-.05),'madeira',lin(mv)*1.08,.014) for s in(-1,1)]
bx(PT_,(2.96,.075,1.565),(.045,.030,.95),'madeira',mv,.003); tor(PT_,[(0,.012),(.004,.012),(.006,.008),(.006,0)],(2.96,.060,1.55),(0,-1,0),'zinco','#c2a55c',16); [bx(H,(x,.075,1.14),(.035,.13,2.10),'madeira',lin(mv)*.85,.003) for x in(2.567,3.353)]; bx(H,(2.96,.075,2.185),(.75,.13,.03),'madeira',lin(mv)*.85,.003); bx(QF,(2.96,.16,1.1),(.95,.01,2.3),'casca','#0f0d0c',.001,suja=0)
MC=ficha(Peca('macaneta_29',(2.625,.055,1.10)),'mexe','aco',gira_graus=30,eixo=[0,0,1]); bx(MC,(2.625,.052,1.07),(.040,.008,.20),'zinco','#c5c1b2',.003); tb(MC,curva([(2.625,.050,1.10),(2.625,.012,1.10),(2.655,.004,1.10),(2.745,.008,1.097)],5),.009,'zinco','#c5c1b2',9)
CA=ficha(Peca('campainha_29'),'mexe','plastico',nota='fita em cima do botão: apertar não faz som nenhum'); bx(CA,(2.475,-.012,1.18),(.075,.020,.115),'casca','#d3cfc2',.005); tor(CA,[(0,.014),(.005,.013),(.006,0)],(2.475,-.022,1.185),(0,-1,0),'casca','#b9b5a8',16); [bx(CA,(2.475,-.0290-.0006*k,1.185),(.11,.0008,.022),'casca','#c9b98a',.0002,Ry(a),suja=0) for k,a in enumerate((.75,-.72))]
ES=ficha(Peca('escala_29'),'mexe','papelao',massa_kg=.01); xo,zo=2.30,1.52; W=lambda u,v,d=0.:(xo+u,-.004-d,zo+v); PE=folha_papel(ES,W,.27,.35,'#d6d2c4',3); letra(ES,'ESCALA  DEZ',(0,0),.030,lambda u,w:PE(u,.145+w),'casca','#26304a','archivo-black-400-normal',larg=.20); letra(ES,'12 x 36  NOITE',(0,0),.020,lambda u,w:PE(u,.115+w),'casca','#26304a','archivo-black-400-normal',larg=.20)
for i in range(8): bx(ES,PE(-.112+.032*i,-.03),(.0010,.0006,.225),'casca','#5a6272',.0001,suja=0)
for j in range(6): bx(ES,PE(0,.0825-.045*j),(.225,.0006,.0010),'casca','#5a6272',.0001,suja=0)
for k in range(31):
    i,j=k%7,k//7; c=np.array(PE(-.096+.032*i,.060-.045*j))
    if k%2==0: [bx(ES,c,(.030,.0006,.0022),'casca','#a8322a',.0001,Ry(a),suja=0) for a in((.85,-.8) if k<29 else (.85,))]
TP=ficha(Peca('tapete_29'),'mexe','tecido',massa_kg=.8); gr(TP,lambda u,v:(2.62+.66*u,-.35-.40*v,.066+.006*dn((u*3,v*3,2))+.0-(.012 if min(u,1-u,v,1-v)<.02 else 0)),26,18,'pano','#8a5a62',suja=.3)
# ===== tamanco branco de plantão sobre jornal, balde e rodo: o ritual de quem chega do hospital
JN=ficha(Peca('jornal_29'),'mexe','papelao',massa_kg=.05); gr(JN,lambda u,v:(2.02+.42*u+.05*v,-.12-.33*v,.052+.002*dn((u*4,v*4,1))+.006*(abs(2*u-1)<.04)),14,8,'casca','#c5c0b0',suja=.2); [bx(JN,(2.10+.105*i,-.18-.022*k,.0560),(.085,.009,.0004),'casca','#6d6a66',.0001,Rz(-.0),suja=0) for i in range(4) for k in range(10) if not(i<2 and 2<k<7)]; bx(JN,(2.155,-.275,.0562),(.18,.085,.0004),'casca','#4a4a4c',.0001,suja=0)
TM=ficha(Peca('tamanco_29'),'mexe','borracha',massa_kg=.25)
def tamanco(x,y,z,a,s):
    Ra=Rz(a); O=np.array([x,y,z]); cw='#dcdad2'
    def ct(t,k=0.): ang=2*pi*t; sy=math.sin(ang); sx=math.cos(ang); w=.049*(1+.10*sy)*(1 if sy>0 else .84); return np.array([w*math.copysign(abs(sx)**.8,sx)+.006*s*max(0,sy),.128*math.copysign(abs(sy)**.92,sy),0.])
    gr(TM,lambda u,v:O+Ra@(ct(u)*[1.03,1.0,.97][int(round(v*2))])+np.array([0,0,[.0,.016,.034][int(round(v*2))]]),36,2,'casca',cw,suja=.3)
    def cab(u,v): c=ct(u); f=max(0,min(1,(c[1]+.030)/.11)); alt=.034+(.034+.020*f)*math.sin(v*pi/2)*(1 if f>0 else 0)+.026*(1-min(1,abs(f-0)*8))*math.sin(v*pi/2); k=1-.62*(1-math.cos(v*pi/2)) if f>0 else 1-.10*v; return O+Ra@np.array([c[0]*k,c[1]*(k if f>.3 else 1-.05*v),0])+np.array([0,0,alt])
    gr(TM,cab,36,6,'casca',cw,suja=0); gr(TM,lambda u,v:O+Ra@(ct(u)*(1-v)*.93)+np.array([0,0,.036]),36,3,'casca','#b9b5aa',suja=0); [tor(TM,[(0,.0045),(.0008,.004),(.0009,0)],O+Ra@np.array([a_*.020,.055+.022*b_,0])+np.array([0,0,.0815-.010*abs(a_)-.006*b_]),tuple(Ra@np.array([a_*.4,.25,1.])),'casca','#3a3836',7) for a_ in(-1,0,1) for b_ in(-1,0,1)]
tamanco(2.17,-.27,.054,.10,1); tamanco(2.32,-.31,.054,-.22,-1)
BD=ficha(Peca('balde_29'),'mexe','plastico',massa_kg=4.); x,y=1.72,-.30; tor(BD,[(0,0),(0,.105),(.006,.112),(.235,.142),(.245,.150),(.252,.150),(.252,.140),(.02,.106),(.02,0)],(x,y,.045),(0,0,1),'casca','#b0506a',34); tor(BD,[(.17,.129),(.171,0)],(x,y,.045),(0,0,1),'agua','#ffffff',30,suja=0); tb(BD,[(x+.150*math.cos(t),y+.03-.12*math.sin(t)*.9,.285+.0*t-.07*math.sin(t)) for t in np.linspace(0,pi,16)],.003,'zinco','#b5b5b0',6); gr(BD,lambda u,v:(x+.10*math.cos(6.28*u)*(.3+v)*.9+.12*v,y-.08-.075*v,.300-.115*v*v+.010*math.sin(u*31)*(.4+v)+.012*math.cos(12*u)),36,8,'pano','#a5a096',suja=0)
RD=ficha(Peca('rodo_29'),'mexe','madeira',massa_kg=.7); tb(RD,[(1.40,-.16,.085),(1.33,-.035,1.42)],.011,'madeira','#c2a679',9); bx(RD,(1.40,-.165,.075),(.40,.022,.035),'casca','#3f6d94',.004); bx(RD,(1.40,-.165,.054),(.40,.006,.022),'casca','#1c1c1e',.001)
# ===== uniforme lavado, de cabeça para baixo na fila: blusa de gola V e calça de elástico
VA=ficha(Peca('varal_29'),'fixo','aco'); yv=-1.35; A_,B_=np.array([.06,yv,2.13]),np.array([2.40,yv,2.11]); [tb(VA,[(x,yv,1.70 if x<1 else -.0),(x,yv,2.15)],.013,'zinco','#a9acaa',8) for x in(.06,2.40)]; LN=lambda x:(lambda t:A_+(B_-A_)*t-np.array([0,0,.06*4*t*(1-t)]))((x-.06)/2.34); tb(VA,[LN(x) for x in np.linspace(.06,2.40,26)],.0018,'casca','#b0506a',4,suja=0)
RP1=ficha(Peca('blusa_29'),'mexe','tecido',massa_kg=.22); RP2=ficha(Peca('calca_29'),'mexe','tecido',massa_kg=.30); bl=arred([(-.275,0),(-.29,.42),(-.40,.36),(-.445,.52),(-.275,.655),(-.085,.690),(0,.545),(.085,.690),(.275,.655),(.445,.52),(.40,.36),(.29,.42),(.275,0)],raio=.02); bl=[(a,b) for a,b in bl]
def cb(u,v,c): 
    k=1.; k=.62 if v<.022 or (abs(abs(u)-.0)<.12 and abs(v-(.690-.0)+(.085-abs(u))*1.7)<.030 and v>.52) else k; bolso=(.055<u<.205 and .10<v<.30) if c<.5 else False; k*=.72 if bolso and(min(u-.055,.205-u)<.014 or v>.283) else 1.; k*=.92 if bolso else 1.; return lin(UN_)*1.15*k
veste_cor('blusa29',bl,lambda u,v:v<.004 or(abs(u)<.10 and v>.50) or(abs(u)>.38),.026,[-.235,.0,.235],LN,.72,'pano',cb,RP1,quadros=80,vento=(260.,(-.5,.6,.1)),massa_=.26,dobra=.12,solta=.05,seed=4,topo=.05)
cl=arred([(-.215,0),(-.235,.30),(-.225,.98),(-.045,.98),(-.004,.33),(.004,.33),(.045,.98),(.225,.98),(.235,.30),(.215,0)],raio=.015)
veste_cor('calca29',cl,lambda u,v:v<.004 or v>.975,.028,[-.18,.18],LN,1.52,'pano',lambda u,v,c:lin(UN_)*1.12*(.62 if v<.035 or v>.950 else 1.)*(.80 if abs(abs(u)-.0)<.006 and v<.33 else 1.),RP2,quadros=80,vento=(260.,(-.4,.7,.1)),massa_=.28,dobra=.14,solta=.05,seed=7,topo=.05)
[pregador(VA,LN(x)-np.array([0,0,.004]),(1,0,0),i,'#7f9ab0') for i,x in enumerate((.485,.72,.955,1.34,1.70))]
# ===== muro baixo de pedra, gradil de lança, portãozinho com a marmita da Nair pendurada
MU=ficha(Peca('muro_29'),'fixo','pedra'); yf,yt=-2.60,-2.45; ym=(yf+yt)/2; hz=.52; pedra(MU,.10,2.42,-.03,hz,yf+.004,ox=.0); gr(MU,lambda u,v:(2.42-2.32*u,yt,-.03+(hz+.03)*v),10,5,'reboco','#aaa69c'); bx(MU,(1.26,ym,hz+.018),(2.36,.20,.045),'cimento_rua','#d5cfc2',.008)
for x,w in((.10,.20),(2.44,.16),(3.60,.20)): lamina(MU,'mb2',2.8,1.75,eixo(x-w/2,x+w/2,(),.04),eixo(-.03,1.70,(),.05),lambda a,z,q:(a,yf-.012-q,z),ox=x*.4); [gr(MU,lambda u,v:(x+s*w/2,yf-.012+(.174)*(u if s>0 else 1-u),-.03+1.73*v),2,8,'cimento_rua',GF) for s in(-1,1)]; gr(MU,lambda u,v:(x+w/2-w*u,yt+.012,-.03+1.73*v),2,8,'cimento_rua',GF); bx(MU,(x,ym,1.715),(w+.05,.23,.045),'cimento_rua','#d5cfc2',.008)
GL=ficha(Peca('gradil_29'),'fixo','aco'); gradil(GL,.24,2.34,hz+.055,1.66,ym,AL,18)
PG=ficha(Peca('portao_29',(3.485,ym,0.)),'mexe','aco',eixo=[0,1,0],abre_graus=[-95,0],comeca_graus=0,trancado=True,responde='cadeado: sacode e bate ferro com ferro',colisao='UCX_29_portao anda junto'); gradil(PG,2.55,3.475,.07,1.66,ym,AL,8); [bx(PG,(3.0125,ym,z),(.925,.026,.034),'ferro',AL,.002) for z in(.09,.95)]; bx(PG,(2.60,ym,1.00),(.10,.05,.14),'ferro',lin(AL)*.8,.004)
CD=ficha(Peca('cadeado_29'),'mexe','aco',massa_kg=.2); bx(CD,(2.535,ym-.052,.925),(.048,.020,.042),'zinco','#c2a55c',.004); tb(CD,[(2.535+.016*math.cos(t),ym-.052,.945+.030*math.sin(t)) for t in np.linspace(0,pi,9)],.004,'zinco','#c5c8c4',7); tb(CD,[(2.505+.055*math.cos(t),ym-.004+.056*math.sin(t),.965+.006*math.sin(3*t)) for t in np.linspace(0,2*pi,24)[:-1]],.0055,'zinco','#a9aca8',6,True)
MM=ficha(Peca('marmita_29'),'mexe','plastico',massa_kg=.7,nota='some às 17h, quando ela acorda; o pote volta lavado no portão da 16 no dia seguinte'); xo,zo=2.885,1.00; ys=ym-.105
def sac(u,v): a=2*pi*u; k=v; w=.118*(1-.18*abs(2*k-1)**3)*(1-.42*max(0,k-.72)/.28); d=.062*(1-.55*max(0,k-.60)/.40); pr=1+.10*max(0,k-.45)*math.sin(a*11+.6*math.sin(a*3)); w*=pr; d*=pr; c,s_=math.cos(a),math.sin(a); return np.array([xo+w*math.copysign(abs(c)**.55,c)*(1+.05*dn((c*3,k*6,2))),ys+d*math.copysign(abs(s_)**.6,s_)+.008*dn((c*6,k*9,5)),zo-.235+.275*k+.006*dn((u*14,k*3,3))])
gr(MM,sac,88,16,'casca','#c6c3b8',suja=0); gr(MM,lambda u,v:sac(1-u,.0)*(1-v)+np.array([xo,ys,zo-.236])*v,30,2,'casca','#cfccc2',suja=0); [tb(MM,curva([(xo+s*.050,ys+.01,zo+.035),(xo+s*.040,ys+.05,zo+.13),(xo+s*.012,ym-.018,zo+.205),(xo+s*.006,ym+.018,zo+.205)],5),[.011]*8+[.007]*8,'casca','#dcd9d0',7,suja=0) for s in(-1,1)]
tb(MM,[(xo-.09,ym-.022,zo+.200),(xo+.09,ym-.022,zo+.200)],.006,'ferro',AL,6); bx(MM,(xo,ys-.0665,zo-.115),(.150,.0014,.085),'casca','#d8c68c',.0003,Ry(.05),suja=0); [letra(MM,t,(0,0),h,lambda u,w:(xo+u,ys-.0676,zo-.115+z+w),'casca','#26304a','caveat-brush-400-normal',larg=.135) for t,z,h in(('janta, Marlene',.020,.034),('2 min. bj, Nair',-.018,.034))]
AV=ficha(Peca('aviso_29'),'mexe','papelao',massa_kg=.03); xo2,zo2=1.94,1.26; W2=lambda u,v,d=0.:(xo2+u,ym-.018-d,zo2+v); PA=folha_papel(AV,W2,.42,.30,'#d9d6ca',5,.012); [letra(AV,t,(0,0),h,lambda u,w:PA(u,z+w),'casca',c,f,larg=.37) for t,z,h,c,f in(('DURMO DE DIA',.075,.062,'#8a2a26','archivo-black-400-normal'),('trabalho de noite.',.018,.044,'#26304a','caveat-brush-400-normal'),('fale baixo, obrigada!',-.040,.044,'#26304a','caveat-brush-400-normal'))]; [tb(AV,[W2(s*.19+.008*math.cos(t),.135,.004+.016*math.sin(t)-.012) for t in np.linspace(0,2*pi,9)[:-1]],.0018,'casca','#e5e2d8',4,True) for s in(-1,1)]
# medidor dentro do pilar da esquerda e frascos de soro cortados com suculenta
k0=len(VI.b); RL=ficha(Peca('relogio_29'),'fixo','chapa_fina'); BE_=CS.BE; CS.BE=1.66; relogio(RL,VI,.10,1.25,'11982','#b5b2a8'); CS.BE=BE_
for p_,k in((RL,0),(VI,k0)): p_.b[k:]=[(np.asarray(b[0])*np.array([.74,.62,1.])+np.array([.026,yf-.014,0]),)+tuple(b[1:]) for b in p_.b[k:]]
SR=ficha(Peca('soro_com_suculenta_29'),'quebra','plastico',massa_kg=.35,nota='frasco de soro cortado, preso no gradil por dentro')
for k,(x,z,c) in enumerate(((.47,1.08,'#7f9a78'),(.705,.92,'#8fa39a'),(.94,1.10,'#9a8f7a'),(1.17,.93,'#6f8f6a'),(1.40,1.09,'#a58a88'))):
    y=ym+.075; tor(SR,[(0,.022),(.004,.040),(.03,.046),(.13,.046),(.132,.044),(.03,.043),(.008,.038),(.006,0)],(x,y,z),(0,0,1),'frasco','#ffffff',22,suja=0); tor(SR,[(.009,0),(.009,.037),(.03,.0425),(.105,.0425),(.112,0)],(x,y,z),(0,0,1),'cimento','#4a3828',18,suja=0); [bx(SR,(x,y-.0468,z+.03+.012*i),(.016 if i%3 else .026,.0008,.0012),'casca','#3f5f94',.0001,suja=0) for i in range(6)]; tb(SR,[(x+.048*math.cos(t),y+.048*math.sin(t),z+.10) for t in np.linspace(0,2*pi,15)[:-1]],.0014,'zinco','#c5c8c4',4,True); tb(SR,[(x,y-.047,z+.10),(x,ym+.012,z+.112)],.0014,'zinco','#c5c8c4',4); roseta(PL,(x,y,z+.115),.062+.008*(k%2),c,k,15)
# ===== piso cerâmico, canteiro de tijolo em pé com pedrisco e mandacaru
CH=ficha(Peca('piso_29'),'fixo','azulejo'); alt=lambda x,y:.026+.0085*(y+2.6)+.003*dn((x*.7,y*.7,5)); cq=random.Random(12); TR=ficha(Peca('terra_29'),'fixo','concreto'); gr(TR,lambda u,v:(.03+3.64*u,-2.62*v,alt(.03+3.64*u,-2.62*v)-.0055),16,12,'rejunte','#7d7362',suja=0); troc={(6,1),(3,4)}
MN=[(2.95,-1.6,.55,1.0,-.10),(1.72,-.30,.24,.18,.28),(3.55,-.15,.16,.22,.45),(.55,-1.35,.10,.30,.25)]
for i in range(9):
    for k in range(7):
        a,b=.02+.41*i,.0-.41*k; xa_,xb_=a+.0025,min(L-.055,a+.4075); yb_,ya_=b-.0025,max(-2.62,b-.4075)
        if xb_-xa_<.03 or yb_-ya_<.03 or(i,k)==(4,5): continue
        n=cq.randrange(9); u0,v0=(n%3)*.41,(n//3)*.41; dz,tx,ty=cq.gauss(0,.0007),cq.gauss(0,.0016),cq.gauss(0,.0016); q=.0022; xs=[xa_,xa_+q,xb_-q,xb_]; yS=[ya_,ya_+q,yb_-q,yb_]; base=lin('#ffffff')*cq.uniform(.88,1.)*(np.array([1.1,.93,.80]) if(i,k) in troc else 1.); vs=[];cs=[]
        for s in range(4):
            for t in range(4):
                x,y=xs[s],yS[t]; e=s in(0,3) or t in(0,3); vs.append((x,y,alt((xa_+xb_)/2,(ya_+yb_)/2)+dz+(x-xa_-.2)*tx+(y-ya_-.2)*(ty+.0085)-(.0018 if e else 0))); c=base*(1+.10*dn((x*1.3,y*1.3,6)))
                for mx_,my,rx,ry,f in MN: g_=math.exp(-((x-mx_)/rx)**2-((y-my)/ry)**2); c=c*(1-f*g_)
                pe=max(0,1-min(x,L-.05-x)/.16,1+(y+.01)/.12,1-(y+2.5)/.2)*(.5+.4*dn((x*5,y*5,1))); pe=min(.6,max(0,pe)); cs.append(c*(1-pe)+lin('#7a6a52')*pe)
        CH.add(vs,[(s*4+t,(s+1)*4+t,(s+1)*4+t+1,s*4+t+1) for s in range(3) for t in range(3)],'ceramica',np.clip(cs,0,1.1),[[((vs[j][0]-xa_+u0)/1.23,(vs[j][1]-ya_+v0)/1.23) for j in f] for f in[(s*4+t,(s+1)*4+t,(s+1)*4+t+1,s*4+t+1) for s in range(3) for t in range(3)]],True,0)
placa(CH,sbox(1.662,-2.462,2.068,-2.052),alt,lambda x,y:lin('#d5cdbd')*(1+.2*dn((x*4,y*4,2))),-.004,0,0,.10,giro_uv(4),.004,.02)   # a peça que nunca acharam igual: cimento
DE=ficha(Peca('degrau_29'),'fixo','pedra'); bx(DE,(2.96,-.13,.052),(1.02,.34,.060),'cimento_rua','#8a8684',.010); bx(DE,(2.96,.07,PI-.018),(.80,.14,.030),'cimento_rua','#8a8684',.004)
gr(DE,lambda u,v:(2.52+.96*u,-2.60-.36*v,.022-.018*v+.003*dn((u*5,v*3,2))-(.012 if v>.95 else 0)),14,8,'cimento_rua','#d5cdbd',suja=.3); [gr(DE,lambda u,v:(x,-2.60-.36*(u if s>0 else 1-u),-.02+(.042-.018*(u if s>0 else 1-u))*v),4,1,'cimento_rua','#b5ad9d') for x,s in((3.48,1),(2.52,-1))]
CN=ficha(Peca('canteiro_29'),'fixo','terra'); xq,ya_,yb_=.50,-2.38,-.62
for k in range(15): bloco(CN,(xq,ya_+.06+.118*k,.085),Rz(pi/2+r.gauss(0,.05))@Ry(r.gauss(0,.16)),lin('#b0694c')*r.uniform(.75,1.05),False,.10,.16,.05)
gr(CN,lambda u,v:(.065+.42*u,ya_+(yb_-ya_)*v,.075+.020*dn((u*3,v*7,2))),10,30,'cimento','#5a4634',suja=0); q0=random.Random(6)
for _ in range(260): x,y=q0.uniform(.09,.45),q0.uniform(ya_+.03,yb_-.03); s=q0.uniform(.008,.019); bx(CN,(x,y,.082+.020*dn(((x-.065)/.42*3,(y-ya_)/(yb_-ya_)*7,2))),(s,s*q0.uniform(.6,1.),s*.6),'casca',lin(('#c9c4b8','#b5aea0','#d8d4c8')[q0.randrange(3)])*q0.uniform(.8,1.05),s*.28,Rz(q0.random()*3),suja=0)
def mandacaru(x,y,z,h,R0,sd,bracos=()):
    def col(P,R_):
        P=curva(P,6); n=len(P)-1; Q=np.array(P); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; a=np.array([1.,0,0])
        def fn(u,v): i=v*n; k=min(n-1,int(i)); f=i-k; c=Q[k]*(1-f)+Q[k+1]*f; t=T[k]; e1=a-t*(a@t); e1/=np.linalg.norm(e1); e2=np.cross(t,e1); an=2*pi*u; co=R_*(.70+.38*abs(math.cos(an*3)))*(1-.0*v)*min(1,math.sqrt(max(0,(1-v)*n/1.2))+.02)*(1+.05*math.sin(v*n*1.3)); return c+(e1*math.cos(an)+e2*math.sin(an))*co
        gr(PL,fn,36,n*2,'casca','#6d8a63',suja=0); q=random.Random(sd)
        for k in range(1,n,1):
            for m in range(6): p0=np.array(fn(m/6,k/n)); d=p0-(Q[k]); d/=np.linalg.norm(d); [tb(PL,[p0-d*.002,p0+(d+np.array([q.gauss(0,.5),q.gauss(0,.5),q.gauss(0,.5)]))*.016],.0006,'casca','#c5b48a',3,suja=0) for _ in range(2)]
    col([(x,y,z-.03),(x+.01,y,z+h*.35),(x-.01,y+.01,z+h*.7),(x+.005,y,z+h)],R0); [col([(x,y,z+h*a),(x+d*.10,y+.02,z+h*a+.01),(x+d*.135,y+.02,z+h*a+.10),(x+d*.14,y+.02,z+h*b)],R0*.78) for a,b,d in bracos]
mandacaru(.27,-.98,.08,1.25,.060,3,((.42,.80,1),)); babosa(PL,(.26,-1.62),.085,21,14,.34); babosa(PL,(.30,-2.10),.085,22,10,.24)
# ===== divisa da esquerda (a da direita é da 31), barro, mato
DV=ficha(Peca('divisa_29'),'fixo','reboco'); lamina(DV,'mb2',2.8,1.75,eixo(.0,2.45,(),.07),eixo(-.03,1.72,(),.07),lambda x_,z,a:(.055+a,-x_,z)); gr(DV,lambda u,v:(-.055,-2.45*(1-u),-.03+1.75*v),8,8,'reboco','#a5a29a'); capa_muro(DV,0.,-2.45,.0,1.72,.15)
MT=ficha(Peca('mato_29'),'fixo','folha',colisao=False); [capim(MT,(x,y,z),n,h,s,'#7f8a4a') for x,y,z,n,h,s in((.35,-2.63,0,8,.09,1),(1.5,-2.63,0,6,.06,2),(2.47,-2.64,0,9,.11,3),(3.62,-2.64,0,7,.08,4),(3.60,-.9,.03,5,.05,5))]
BR=ficha(Peca('barro_do_muro_29'),'fixo','terra',colisao=False); [gr(BR,lambda u,v:(a+(b-a)*u,-2.600-(.03+.08*(.5+.8*dn((u*(b-a)*5,1,a))))*v,.002+.024*(1-v)**1.6*(.55+.8*dn((u*(b-a)*9,v,a+3)))),int((b-a)/.04),5,'cimento','#7a6650',suja=0) for a,b in((.0,2.50),(3.50,3.70))]
# ===== luz: sensor de presença em cima da porta, e o banheiro que finge gente
SN=ficha(Peca('sensor_29'),'quebra','plastico',nota='acende quando alguém passa a 5 m, por 40 s'); AC=ficha(Peca('aceso_29'),'quebra','vidro_comum'); x,z=2.14,2.40; bx(SN,(x,-.02,z),(.09,.04,.12),'casca','#d3cfc2',.008); bx(SN,(x,-.075,z+.03),(.17,.055,.12),'casca','#2a2c2e',.006,Rx(.5)); bx(AC,(x,-.106,z+.014),(.145,.004,.095),'aceso_p','#ffffff',.001,Rx(.5),suja=0); tor(SN,[(0,.026),(.012,.025),(.026,.016),(.032,0)],(x,-.045,z-.05),(0,-1,-.4),'casca','#e2dfd5',16)
# ===== colisão
cx('casa_terreo',0,L,-.03,8.3,0,2.75,'reboco'); cx('casa_cima',0,L,0,8.3,2.75,5.5,'reboco'); cx('degrau',2.45,3.47,-.30,-.03,0,.082,'pedra'); cx('jardineira',.37,1.93,-.37,0,3.32,3.65,'concreto'); cx('ar',2.42,3.18,-.36,0,3.10,3.70,'chapa_fina'); cx('cobertura',xa,xb,-1.17,0,2.45,2.65,'plastico')
cx('muro_baixo',.10,2.44,yf-.02,yt+.03,0,hz+.04,'pedra'); cx('gradil',.20,2.36,ym-.02,ym+.02,hz+.04,1.74,'aco',grade=True); cx('portao',2.55,3.485,ym-.02,ym+.02,.06,1.74,'aco','mexe',grade=True,peca='portao_29'); [cx(f'pilar_{n}',x-w/2,x+w/2,yf-.02,yt+.02,0,1.74,'reboco') for n,x,w in(('esq',.10,.20),('meio',2.44,.16),('dir',3.60,.20))]; cx('divisa_esq',-.06,.06,-2.45,0,0,1.77,'reboco'); cx('relogio',.0,.20,yf-.12,yf,1.06,1.44,'chapa_fina')
cx('piso',0,L,-2.62,0,-.15,.036,'azulejo'); cx('rampa',2.50,3.50,-2.96,-2.62,-.15,.012,'concreto'); cx('canteiro',.06,.53,ya_,yb_,0,.13,'terra'); cx('mandacaru',.20,.42,-1.05,-.90,.13,1.33,'folha'); [cx(f'mastro_varal_{n}',x-.015,x+.015,yv-.015,yv+.015,a,2.15,'aco') for n,x,a in(('esq',.06,1.77),('dir',2.40,0))]
for n,x0_,x1_,y0_,y1_,z0_,z1_,su,m,pc in(('balde',1.57,1.87,-.45,-.15,.04,.30,'plastico',4.,'balde_29'),('rodo',1.19,1.61,-.19,-.02,.03,1.42,'madeira',.7,'rodo_29'),('tamanco',2.10,2.40,-.45,-.12,.05,.14,'borracha',.25,'tamanco_29'),('marmita',2.76,3.01,ys-.07,ys+.07,.76,1.05,'plastico',.7,'marmita_29'),('aviso',1.73,2.15,ym-.035,ym-.015,1.11,1.41,'papelao',.03,'aviso_29'),('cadeado',2.45,2.57,ym-.065,ym+.06,.90,.98,'aco',.2,'cadeado_29'),('blusa',.28,1.16,yv-.10,yv+.10,1.42,2.13,'tecido',.22,'blusa_29'),('calca',1.28,1.76,yv-.10,yv+.10,1.12,2.12,'tecido',.30,'calca_29')): cx(n,x0_,x1_,y0_,y1_,z0_,z1_,su,'mexe',massa_kg=m,peca=pc)
[cx(f'soro_{k}',x-.05,x+.05,ym+.025,ym+.125,z,z+.18,'plastico','quebra',peca='soro_com_suculenta_29') for k,(x,z) in enumerate(((.47,1.08),(.705,.92),(.94,1.10),(1.17,.93),(1.40,1.09)))]
bpy.context.scene.frame_set(1); tri={}
for p in TODAS:
    if p.b: o=fecha(p); o.data.calc_loop_triangles(); tri[o.name]=len(o.data.loop_triangles); f=next((q for q in FX if q['no']==p.nome),None); assert f,p.nome; o['superficie']=f['superficie']; o['tipo']=f['tipo']
json.dump(dict(pecas=FX,colisao=UCX,tri=tri,piv={p.nome:list(map(float,p.piv)) for p in TODAS}),open(S+'casa29.json','w'),default=float); print(sorted(tri.items(),key=lambda q:-q[1])); print('TOTAL',sum(tri.values())); bpy.ops.wm.save_as_mainfile(filepath='/tmp/pf/casa29.blend')
