# Fachada da Farmácia Anchieta, por fora. Mesma origem da loja: meio da frente, no piso; -Y é a rua. Calçada 9 cm abaixo. python3 monta_farmacia.py
import sys,os; A0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A0+'/../fileira',A0+'/../frente']; from kit import *; from roupa import pregador,malha_molde,veste,arred; from shapely.geometry import Polygon,LineString,box as sbox; from shapely.ops import split as corta_l; import hashlib
bpy.ops.wm.read_factory_settings(use_empty=True); r=random.Random(118); ESC.update(cimento_rua=1.6,asfalto_rua=1.6); YF=.10; YP=.0928; VG=2.726; PO=((-4.469,-1.645),(-1.269,1.535),(1.911,4.494)); NC=-.09; YG=-2.30   # face do azulejo em y .0928
# ================= azulejo: plano, quina viva, rejunte de 2,5 mm. O que varia é prumo, tom e a sujeira que tem motivo
AZ=Peca('fora_azulejo'); RJ=Peca('fora_rejunte'); X0,X1,Z0,Z1=-4.968,4.968,NC-.030,4.045; P_=.1525; T_=.150; BARRA=1.05; rz=random.Random(1983); pal_b=[lin('#ffffff')*k for k in(.96,.985,1.,1.,1.02,.93)]; azul=lin('#2c5f74')/lin('#d9dbd2')
dentro_v=lambda x0,x1,z0,z1:[(a,b) for a,b in PO if x1>a and x0<b and z0<VG]
def chapa(x0,x1,z0,z1,u,cor,cel,tx,tz,dy,cx,cz,m='esmalte'):   # uma peça ou um recorte dela: 18 triângulos
    q=.0006; xs=[x0,x0+q,x1-q,x1]; zs=[z0,z0+q,z1-q,z1]; vs=[(x,YP+dy+tx*(x-cx)+tz*(z-cz)+(.0009 if i in(0,3) or k in(0,3) else 0),z) for i,x in enumerate(xs) for k,z in enumerate(zs)]; u0,v0=(cel%4)*.25,.75-(cel//4)*.25; T=lambda n:(u0+min(1,max(0,(vs[n][0]-u[0])/T_))*.25,v0+min(1,max(0,(vs[n][2]-u[1])/T_))*.25); f=[(i*4+k,(i+1)*4+k,(i+1)*4+k+1,i*4+k+1) for i in range(3) for k in range(3)]; AZ.add(vs,f,m,cor,[[T(n) for n in t] for t in f],True,0)
FALTA={(1,2),(2,2),(1,3),(60,9),(35,0)}; TROCA={(4,14):'#c9d3c8',(5,14):'#c9d3c8',(62,12):'#d6cfb9',(20,25):'#c4cfd0'}; nx=int((X1-X0)/P_)+1; nz=int((Z1-Z0)/P_)+1
escorre=lambda x,z:(z<3.0+.95 and (abs(x-(-1.6))<.10 or abs(x-2.04)<.10 or abs(x-.22)<.08) and 1.9<z<2.95) or (z>3.55 and rz.random()<.30) or (abs(x-1.72)<.09 and z>1.0)
for i in range(nx):
    for k in range(nz):
        x0=X0+.002+i*P_; z0=Z0+.004+k*P_; x1=min(X1,x0+T_); z1=min(Z1,z0+T_); cx,cz=x0+T_/2,z0+T_/2
        if x1-x0<.012 or z1-z0<.012 or(i,k) in FALTA: continue
        cel=rz.randrange(10); cel=rz.choice((13,14,15)) if k<2 and rz.random()<.85 else rz.choice((10,11,12)) if escorre(cx,cz) else cel; b=z0+.02<BARRA+NC*0; cor=rz.choice(pal_b)*rz.uniform(.965,1.015); cor=cor*np.array([1,rz.uniform(.992,1.004),rz.uniform(.955,1.0)])
        if b: cor=azul*rz.uniform(.80,1.16)*np.array([1,rz.uniform(.95,1.05),rz.uniform(.95,1.04)])
        if(i,k) in TROCA: cor=lin(TROCA[(i,k)])/lin('#d9dbd2')
        tx,tz,dy=rz.gauss(0,.0042),rz.gauss(0,.0042),rz.gauss(0,.00030); v=dentro_v(x0,x1,z0,z1); pe=[(x0,x1,z0,z1)]
        for a,c in v:
            n=[]
            for p in pe:
                if p[0]<a: n.append((p[0],min(p[1],a-.001),p[2],p[3]))
                if p[1]>c: n.append((max(p[0],c+.001),p[1],p[2],p[3]))
                if p[3]>VG and p[1]>a and p[0]<c: n.append((max(p[0],a),min(p[1],c),max(p[2],VG+.001),p[3]))
            pe=n
        for p in pe:
            if p[1]-p[0]>.012 and p[3]-p[2]>.012: chapa(*p,(x0,z0),np.clip(cor,0,1.25),cel,tx,tz,dy,cx,cz)
# rejunte: uma chapa só, 1,2 mm atrás, encardida no pé
def plano(p,x0,x1,z0,z1,y,m,cor,q=.18,n=1):
    a=max(1,int((x1-x0)/q)); b=max(1,int((z1-z0)/q)); vs=[(x0+(x1-x0)*i/a,y,z0+(z1-z0)*k/b) for i in range(a+1) for k in range(b+1)]; cs=[lin(cor)*(1-.40*max(0,1-(v[2]-NC)/.6)*(.6+.8*dn((v[0]*3,v[2]*3,1)))) for v in vs]; p.add(vs,[(i*(b+1)+k,(i+1)*(b+1)+k,(i+1)*(b+1)+k+1,i*(b+1)+k+1) for i in range(a) for k in range(b)],m,np.clip(cs,0,1),None,True,0)
xs=[X0]+[v for p in PO for v in p]+[X1]
for i in range(0,8,2): plano(RJ,xs[i],xs[i+1],Z0,Z1,YP+.0010,'rejunte','#c9c3b2')
for a,b in PO: plano(RJ,a,b,VG,Z1,YP+.0010,'rejunte','#c9c3b2')
for (i,k) in FALTA:   # caiu: cama de massa com os dentes da desempenadeira
    x0=X0+.002+i*P_; z0=Z0+.004+k*P_; gr(RJ,lambda u,v:(x0-.001+.152*u,YP+.0011+.0040*min(1,8*min(u,1-u,v,1-v))-.0014*(math.sin(u*62)>.1),z0-.001+.152*v),30,3,'cimento_rua','#8f8b80',suja=0)
q0=random.Random(5)   # quina lascada: caco de esmalte faltando, barro à mostra
for _ in range(15):
    i,k=q0.choice([0,1,3,23,24,43,44,62,63]),q0.randrange(1,9); x=X0+.002+i*P_+q0.choice((0,T_)); z=Z0+.004+k*P_+q0.choice((0,T_)); a0=q0.uniform(0,6.28); R0=q0.uniform(.008,.024)
    if any(a-.01<x<b+.01 for a,b in PO) or not(X0<x<X1): continue
    n=11; AZ.add([(x,YP-.0002,z)]+[(x+R0*q0.uniform(.55,1.1)*math.cos(a0+2*pi*j/n),YP-.0012,z+R0*q0.uniform(.55,1.1)*math.sin(a0+2*pi*j/n)) for j in range(n)],[(0,1+j,1+(j+1)%n) for j in range(n)],'barro','#c98f70',None,True,0)
# requadro dos vãos: granilite gasto, com quina quebrada
CO=Peca('fora_corpo'); 
for a,b in PO:
    for x,s in((a,1),(b,-1)): gr(CO,lambda u,v:(x+s*.002*math.sin(pi*min(1,u*6)*.5),YP-.004+.215*u,-.02+(VG+.02)*v),7,16,'cimento_rua','#d6cdbb',suja=1.2)
    gr(CO,lambda u,v:(a+(b-a)*u,YP-.004+.215*v,VG+.012*v),14,5,'cimento_rua','#c9c0ae',suja=0); gr(CO,lambda u,v:(a-.02+(b-a+.04)*u,(lambda q:q[0])((q_:=[(YP+.03,.001),(YP-.035,.0),(YP-.045,-.006),(YP-.047,NC-.03)][int(round(v*3))])),q_[1]-(.010*math.exp(-((u-.5)/.20)**2) if v>.2 and v<.8 else 0)+.002*dn((u*20,v,a))),40,3,'cimento_rua','#b5674f',suja=.5)
# corredor da escada e paredes do lado: só o que se vê
lamina(CO,'fac',1.2,4.2,eixo(-6.17,X0,[-6.02,-4.98],.05),eixo(NC-.03,4.0,[2.21],.06),lambda x,z,a:(x,YF-.004-a,z),lambda x,z:-6.02<x<-4.98 and z<2.21,-6.17,NC); [gr(CO,lambda u,v:(x,YF-.006+.16*u,NC+2.30*v),2,10,'reboco','#a98a7a') for x in(-6.02,-4.974)]; gr(CO,lambda u,v:(-6.02+1.04*u,YF-.006+.16*v,2.216),6,2,'reboco','#a98a7a')
for x,s,z1 in((-6.17,-1,6.52),(4.97,1,4.55)): gr(CO,lambda u,v:(x,(YF+(7.2 if s<0 else 8.8)*u) if s>0 else(YF+7.2*(1-u)),NC-.05+(z1-NC+.05)*v),22,14,'reboco','#a89a86')
gr(CO,lambda u,v:(1.75,YF+7.2*u,4.0+2.52*v),14,8,'reboco','#ab8a79')
ES=Peca('escada'); xa,xb=-6.02,-4.98
for x,s in((xa,1),(xb,-1)):
    for h0,h1,c in((-.12,1.05,'#5f8088'),(1.05,2.9,'#c9bfa8')): gr(ES,lambda u,v:(x,YF+.13+(4.2*u if s<0 else 4.2*(1-u)),h0+(h1-h0)*v+0*u),20,8,'reboco',c)
gr(ES,lambda u,v:(xa+1.04*u,YF+.13+.95*v,NC+.004),6,6,'cimento_rua','#a5604c',suja=.3); nd=15
for i in range(nd): y=YF+1.08+.27*i; z=NC+.004+.178*i; gr(ES,lambda u,v:(xa+1.04*u,*[(y,z),(y-.004,z+.160),(y-.018,z+.166),(y-.018,z+.178),(y+.255,z+.178)][int(round(v*4))]),8,4,'cimento_rua',lin('#a5604c')*(1-.03*i),suja=.4)
gr(ES,lambda u,v:(xb-1.04*u,YF+4.3,NC+3.2*v),4,6,'reboco','#a59a84'); gr(ES,lambda u,v:(xa+1.04*u,YF+.13+4.2*v,2.9),3,3,'reboco','#a59a84'); tb(ES,[(xb-.07,YF+.95,.85),(xb-.07,YF+3.9,2.85)],.017,'madeira','#8a5f40',8); [tb(ES,[(xb,YF+.95+a,.80+a*.678),(xb-.07,YF+.95+a,.85+a*.678)],.007,'ferro','#4a4640',5) for a in(.2,1.4,2.7)]; bx(ES,(xb-.012,YF+.62,1.32),(.02,.24,.30),'casca','#9a9c96',.003); [bx(ES,(xb-.024,YF+.62+.055*(2*a-1),1.32+.07*(2*b-1)),(.006,.095,.11),'casca','#7f827c',.002) for a in(0,1) for b in(0,1)]
# ================= marquise: laje de 62 cm em cima da loja, com pingadeira e mancha; em cima dela, a sacada da Lúcia
MQ=Peca('marquise'); ym=-.52
def mq(u,v): x=-6.17+11.14*u; q=[(YF,4.034),(-.44,4.040),(-.455,4.032),(-.47,4.040),(ym,4.040),(ym-.004,4.046),(ym-.004,4.118),(ym+.006,4.13),(YF,4.146)][int(round(v*8))]; return (x,q[0]+.004*dn((x*4,q[1]*9,2))*(q[0]<0),q[1]+.004*dn((x*2,q[0]*3,3)))
gr(MQ,mq,56,8,'cimento_rua','#a59d8e',suja=.7); [gr(MQ,lambda u,v:(x,YF+(ym-YF)*u,4.038+(.082+.026*(1-u))*v),6,2,'cimento_rua','#a59d8e') for x in(-6.17,4.97)]
for x in(-5.4,-2.6,.4,3.9): tor(MQ,[(0,.014),(.07,.014),(.07,.011)],(x,ym+.01,4.06),(0,-1,-.35),'casca','#b3b0a4',9)
CI=Peca('sobrado'); E0=-6.17; ZS=4.12; VS=[(1.273,2.873,.43,1.68),(4.573,5.973,.04,1.68),(6.903,7.423,1.03,1.63)]
lamina(CI,'fas',7.92,2.75,eixo(E0,E0+7.92,[E0+q for v in VS for q in v[:2]],.05),eixo(ZS,ZS+2.70,[ZS+q for v in VS for q in v[2:]],.05),lambda x,z,a:(x,YF-a,z),lambda x,z:any(E0+a<x<E0+b and ZS+c<z<ZS+d for a,b,c,d in VS),E0,ZS); requadro(CI,E0,ZS,VS,'#ab8a79',YF)
for a,b,c,d in VS:   # moldura de massa em volta do vão, o capricho da época
    x0,x1,z0,z1=E0+a-.09,E0+b+.09,ZS+c-(.0 if c<.1 else .09),ZS+d+.10; bx(CI,((x0+x1)/2,YF-.012,z1-.045),(x1-x0,.045,.09),'cimento_rua','#d6cdbd',.006); [bx(CI,(x,YF-.010,(z0+z1)/2-.04),(.085,.040,z1-z0-.09),'cimento_rua','#d0c6b5',.006) for x in(x0+.043,x1-.043)]; c>.1 and bx(CI,((x0+x1)/2,YF-.045,z0+.045),(x1-x0+.06,.125,.045),'cimento_rua','#c5bbaa',.008,Rx(.05))
bx(CI,(E0+3.96,YF-.02,ZS+2.62),(7.94,.06,.10),'cimento_rua','#d0c6b5',.012); [bx(CI,(x,YF-.012,ZS+1.31),(.16,.030,2.54),'cimento_rua','#c9beae',.006) for x in(E0+.08,E0+7.84)]
J=Peca('janelas'); vd=Peca('vidros'); QF=Peca('comodos')
def em_y(fn,*pe): k=[len(p.b) for p in pe]; fn(); [p.b.__setitem__(i,(p.b[i][0]+np.array([0,YF,0]),)+p.b[i][1:]) for p,k_ in zip(pe,k) for i in range(k_,len(p.b))]
em_y(lambda:(janela(J,vd,E0+1.273,1.6,ZS+.43,1.25,'#3f6272',(1,2)),fundo(QF,E0+1.273,E0+2.873,ZS+.43,ZS+1.68,'#c2a878',ab=.42,n=8,cx='#8f8166',prof=2.2)),J,vd,QF)
em_y(lambda:(janela(J,vd,E0+6.903,.52,ZS+1.03,.60,'#3f6272',(0,3)),fundo(QF,E0+6.903,E0+7.423,ZS+1.03,ZS+1.63,'#b5b9ae',ab=0,n=9,cx='#6d7a74')),J,vd,QF)
# porta-balcão de duas folhas com veneziana, uma aberta: dá para ver a sala dela
xa,xb,z0,z1=E0+4.573,E0+5.973,ZS+.04,ZS+1.68+.0; W=lambda x0,y:(lambda u,z:np.array([x0+u,y,z])); quadro_ferro(J,W(xa,YF+.07),xb-xa,z0,z1,'#3f6272',.04,'casca')
em_y(lambda:fundo(QF,xa,xb,z0,z1,'#a5564a',ab=.80,n=7,cx='#a5916f',prof=2.4),QF)
def folha_ven(p,x,z,w,h,s,ang,sd):
    q=random.Random(sd); Ra=Rz(-s*ang); W=lambda u,zz:np.array([x,YF+.06,0])+Ra@np.array([s*u,-.018,0])+np.array([0,0,zz]); cor=lin('#5b8798')
    for u in(.035,w-.035): bx(p,W(u,z+h/2),(.065,.030,h),'oleo',cor,.004,Ra)
    for zz,a in((z+.05,.10),(z+h*.42,.08),(z+h-.04,.08)): bx(p,W(w/2,zz),(w-.12,.030,a),'oleo',cor,.004,Ra)
    for a,b in((z+.11,z+h*.42-.045),(z+h*.42+.045,z+h-.085)): n=int((b-a)/.045); [bx(p,W(w/2,a+(i+.5)*(b-a)/n),(w-.125,.007,.052),'oleo',cor*q.uniform(.85,1.06),.0,Ra@Rx(.72+q.gauss(0,.05))) for i in range(n) if q.random()>.04]
folha_ven(J,xa+.04,z0+.02,.65,z1-z0-.06,1,2.62,3); folha_ven(J,xb-.04,z0+.02,.65,z1-z0-.06,-1,1.05,4); SL=Peca('sala_da_lucia'); bx(SL,(xa+.95,YF+2.2,5.15),(.75,.05,.95),'casca','#7d5a40',.01); bx(SL,(xa+.95,YF+2.17,5.15),(.66,.01,.86),'casca','#8f9a86',.003); bx(SL,(xa+.5,YF+1.7,4.55),(1.0,.35,.75),'madeira','#a5805a',.01); tor(SL,[(0,.05),(.01,.05),(.012,.012),(.20,.010),(.21,.10),(.36,.065)],(xa+.62,YF+1.62,4.93),(0,0,1),'pano','#d6c08f',24)
# sacada: guarda-corpo de ferro com voluta, cadeira de fio, planta que ela rega, bicicleta do pai não: chinelo e radinho
SC=Peca('sacada'); fe='#33434a'; x0,x1=E0+3.95,E0+6.60; yb=ym+.045; zb=4.146
for x in(x0,(x0+x1)/2,x1): bx(SC,(x,yb,zb+.48),(.032,.032,.97),'ferro',fe,.002)
[bx(SC,((x0+x1)/2,yb,z),(x1-x0,.028,.028) if z<5 else(x1-x0+.05,.052,.018),'ferro',fe,.002) for z in(zb+.09,zb+.80,zb+.965)]; [(bx(SC,(x,(yb+YF)/2,z),(.028,YF-yb,.028),'ferro',fe,.002)) for x in(x0,x1) for z in(zb+.09,zb+.80,zb+.965)]
n=20
for i in range(1,n): x=x0+(x1-x0)*i/n; tb(SC,[(x,yb,zb+.09),(x,yb,zb+.80)],.0062,'ferro',fe,5); tb(SC,[(x+.0+.030*(1-.7*t/9)*math.cos(pi/2+t/9*pi*2.2)*(1 if i%2 else -1),yb,zb+.882+.052*(1-.7*t/9)*math.sin(pi/2+t/9*pi*2.2)) for t in range(10)],.0045,'ferro',fe,4)
[tb(SC,[(x,y,zb+.09),(x,y,zb+.80)],.0062,'ferro',fe,5) for x in(x0,x1) for y in(-.33,-.18,-.03)]
PLN=Peca('plantas_fora'); GER[:]=[28,3]
def vaso_g(x,y,z,R0,sd,fl,n): zz=vaso(PLN,(x,y,z),R0,R0*1.5,'#b98a70'); geranio(PLN,(x,y),zz,sd,fl,n)
for k_,(x,fl,n) in enumerate(((x0+.22,'#b03a55',9),(x0+.50,'#c9b9c0',7),(x1-.25,'#c4683a',9))): zz=zb+.70; tor(SC,[(0,.082),(.004,.082)],(x,yb-.105,zz+.10),(0,0,1),'ferro',fe,18); tb(SC,[(x,yb-.02,zz+.10),(x,yb,zz+.10)],.004,'ferro',fe,5); vaso_g(x,yb-.105,zz,.070,20+k_,fl,n)
zz=vaso(PLN,(x0+.16,-.33,zb),.085,.14,'#a87a62'); samambaia(PLN,(x0+.16,-.33),zz,5,.22,7); cadeira_fio(SC,(.12,-.19,zb+.002),0.,'#8f3f3a')
# ar da Lúcia, com a bandeja que pinga onde a parede descascou
AR=Peca('ar_condicionado'); x,z=E0+3.62,ZS+1.30; bx(AR,(x,-.12,z),(.72,.27,.50),'casca','#c5c1b2',.018); tor(AR,[(0,.195),(.012,.20),(.014,.185),(.004,.18),(.002,0)],(x-.10,-.256,z),(0,-1,0),'casca','#4a4b4a',30); [tor(AR,[(.012,k_*.032+.004),(.016,k_*.032+.006),(.012,k_*.032+.009)],(x-.10,-.256,z),(0,-1,0),'casca','#b9b5a6',26) for k_ in range(1,6)]; [bx(AR,(x+a,-.09,z-.27),(.03,.36,.03),'ferro','#7a5a44',.002) for a in(-.26,.26)]; [tb(AR,[(x+a,YF-.01,z-.52),(x+a,-.25,z-.285)],.008,'ferro','#7a5a44',6) for a in(-.26,.26)]; tb(AR,curva([(x+.30,-.08,z-.10),(x+.44,.02,z-.14),(x+.47,.07,z-.4),(x+.47,.082,4.22)],6),.018,'casca','#c9c5b5',9)
# ================= telhado: barro, uma fila por malha, cor por peça. Quinta parte do peso do outro
TL=Peca('telhado'); ti=math.tan(math.radians(19)); w=.205; yb_,zb_=-.40,6.90; nl=11; e=.36
def fila(p,x0,x1,i,sd):
    q=random.Random(sd*100+i); nc=int(round((x1-x0)/w)); ww=(x1-x0)/nc; U=(0,.10,.25,.40,.50,.74); vs=[];cs=[]; f=[]
    for j in range(nc):
        dx,dy,up=q.gauss(0,.003),q.gauss(0,.008),abs(q.gauss(0,.003)); c=lin('#ad8069')*q.uniform(.68,1.12)*np.array([1,q.uniform(.94,1.05),q.uniform(.9,1.06)]); mu=max(0,dn((j*.23,i*.4,sd))-.12)*1.6; c=c*(1-.55*min(1,mu))+lin('#4a4c38')*.55*min(1,mu); b=len(vs)
        for t,ex in((-.0,-.014),(0,0),(e+.05,-.004)):
            for u in U+(1.02,): h=.012+.052*math.sin(pi*min(1,u/.50))**.8 if u<=.5 else .012-.010*math.sin(pi*(u-.5)/.52); s=i*e+t+dy; o=h+ex+.024*(1-t/e)+up; vs.append((x0+(j+u)*ww+dx,yb_+s*.9455-o*.3256,zb_+s*.3256+o*.9455)); cs.append(c)
        m=len(U)+1; f+=[(b+a*m+k,b+a*m+k+1,b+(a+1)*m+k+1,b+(a+1)*m+k) for a in range(2) for k in range(m-1)]
    p.add(vs,f,'barro',np.clip(cs,0,1),None,True,0)
[fila(TL,E0-.10,E0+8.02,i,3) for i in range(nl)]; y2=yb_+nl*e*.9455; z2=zb_+nl*e*.3256; gr(TL,lambda u,v:(E0-.1+8.12*u,y2+3.9*v,z2-1.34*v),12,4,'barro','#9a705b',suja=0); bx(TL,(E0+3.96,yb_+.035,zb_-.03),(8.12,.024,.15),'oleo','#7d98a0',.003); [bx(TL,(E0+.12+.56*k,-.16,zb_+.035),(.05,.50,.07),'madeira','#a08a70',.003,Rx(math.atan(ti))) for k in range(15)]
def ze(y): return zb_+(y-yb_)*ti+.0 if y<y2 else z2-(y-y2)*1.34/3.9
for x,s in((E0,-1),(E0+7.92,1)): gr(TL,lambda u,v:(lambda y:(x,y,6.50+(ze(y)-6.50)*v))(YF+(y2+3.82-YF)*(u if s>0 else 1-u)),20,3,'reboco','#a07f70')
gr(TL,lambda u,v:(E0+7.92*(1-u),y2+3.82,4.0+(ze(y2+3.82)-4.0)*v),6,4,'reboco','#a07f70')
CL=Peca('calha_e_canos'); zc=6.86; [gr(CL,lambda u,v:(E0-.08+8.08*u,yb_-.07-R_*math.cos(pi*v),zc-.03*u-R_*math.sin(pi*v)),30,8,'zinco','#a9acaa',suja=.6) for R_ in(.058,.055)]; x=1.725; tb(CL,curva([(x,yb_-.07,zc-.09),(x,yb_-.07,zc-.22),(x,-.10,zc-.46),(x,.045,zc-.62)],5)+[(x,.045,z) for z in np.linspace(6.0,4.30,6)]+[(x+.02,.045,4.15),(x+.075,.045,4.0),(x+.075,.045,2.9),(x+.075,.045,1.6),(x+.075,.045,.30)]+[(x+.075,.03,.18),(x+.075,-.04,.12)],.037,'zinco','#a3a6a3',12,suja=.8); [tb(CL,[(xc_-.052,YF-.01,h),(xc_-.036,.03,h),(xc_,.004,h),(xc_+.036,.03,h),(xc_+.052,YF-.01,h)],.004,'zinco','#8f9290',4) for h in(.7,1.9,3.2,5.0,6.0) for xc_ in((x+.075) if h<4 else x,)]
# ================= a laje da direita: quintal da Lúcia no alto. Caixa-d'água de verdade, varal de jaleco, horta na caixa velha
LJ=Peca('laje'); zl=4.146; gr(LJ,lambda u,v:(1.75+3.22*u,YF+5.0*v,zl+.012*dn((u*3,v*3,1))),16,20,'cimento_rua','#9c9486',suja=0); xl0,xl1=1.75,4.97
for (xa_,ya_,xb_,yb2) in((xl0,YF-.02,xl1,YF-.02),(xl1-.07,YF,xl1-.07,YF+5.0)):   # mureta de bloco com vão, capa que solta
    d=np.array([xb_-xa_,yb2-ya_]); LL=np.linalg.norm(d); d/=LL; n_=np.array([d[1],-d[0]]); [gr(LJ,lambda u,v:(*(np.array([xa_,ya_])+d*LL*u+n_*s*.062),zl+.62*v),24,5,'reboco','#ab9a86' if s>0 else '#a59c8c',suja=.8) for s in(1,-1)]; gr(LJ,lambda u,v:(lambda q:(*(np.array([xa_,ya_])+d*LL*u+n_*q[0]),zl+.62+q[1]+.004*dn((u*9,v*3,xa_))))([(.066,-.004),(.092,.0),(.094,.036),(0,.050),(-.094,.036),(-.092,.0),(-.066,-.004)][int(round(v*6))]),40,6,'cimento_rua','#aaa293')
CX=Peca('caixa_dagua'); cx_,cy_=4.02,2.05; [bloco(CX,(cx_+a,cy_+b,zl+.10+.20*k),Rz(rt),lin('#b58a72')*r.uniform(.7,1.05),False) for k in range(4) for a,b,rt in((-.36,-.36,0),(-.17,-.36,0),(.17,-.36,0),(.36,-.36,0),(-.36,.36,0),(-.17,.36,0),(.17,.36,0),(.36,.36,0))]; bx(CX,(cx_,cy_,zl+.86),(1.16,1.16,.09),'cimento_rua','#a59d8e',.01)
zc_=zl+.905; az_='#2f6596'; tor(CX,[(0,0),(0,.44),(.012,.465),(.06,.475),(.07,.483),(.10,.486),(.30,.515),(.31,.524),(.34,.526),(.35,.519),(.56,.545),(.575,.572),(.60,.575),(.61,.56)],(cx_,cy_,zc_),(0,0,1),'casca',az_,56,suja=.5)
def tampa(u,v): a=2*pi*u; R_=.60*v; h=.105*(1-v**2.2)+.010*math.cos(a*12)*min(1,v*2)*(1-v)*2+.0; return (cx_+R_*math.cos(a)+.012,cy_+R_*math.sin(a),zc_+.612+h-(.030 if v>.985 else 0))
gr(CX,tampa,72,14,'casca','#35719f',suja=0); v,f,m,cs,*rs=CX.b[-1]; cs=np.array([lin('#35719f')*(1-k)+lin('#a5a48f')*k for k in(min(.6,max(0,.25+.8*dn((q[0]*3,q[1]*3,1)))) for q in v)]); CX.b[-1]=(v,f,m,cs,*rs); tor(CX,[(0,.05),(.03,.05),(.036,.04),(.036,0)],(cx_+.012,cy_,zc_+.712),(0,0,1),'casca','#2a5a80',20)
[letra(CX,t,(0,0),tm,lambda u,w:(lambda a:(cx_+(.531+w_*.0)*math.cos(a),cy_+.531*math.sin(a),zc_+.45+dz+w))(-pi/2-.15+u/.53) if (w_:=0)==0 else 0,'casca','#c5cdd0','archivo-black-400-normal',gasto=.6,s=3,passo=.03,larg=.6) for t,tm,dz in(('BOJUDA',.095,.02),('500 litros',.045,-.06))]
tb(CX,curva([(cx_-.56,cy_-.05,zc_+.50),(cx_-.66,cy_-.05,zc_+.50),(cx_-.70,cy_-.05,zc_+.42),(cx_-.70,cy_-.05,zl+.12),(cx_-.72,cy_-.05,zl+.05),(cx_-1.3,cy_-.05,zl+.045)],5),.016,'casca','#8a5f48',10); tb(CX,[(cx_-.20,cy_-.52,zc_+.06),(cx_-.20,cy_-.66,zc_+.06),(cx_-.20,cy_-.68,zl+.05)],.021,'casca','#b7b3a5',10); tor(CX,[(0,.034),(.05,.034)],(cx_-.20,cy_-.66,zl+.55),(0,0,1),'casca','#a8352a',12); bx(CX,(cx_-.20,cy_-.72,zl+.575),(.09,.02,.018),'casca','#a8352a',.003); [tb(CX,[(cx_-.0+.09*math.cos(a)*0+(R_:=.60)*math.cos(a),cy_+R_*math.sin(a),zc_+.60),(cx_+.05*math.cos(a),cy_+.05*math.sin(a),zc_+.745)],.0022,'zinco','#b9bcb8',4) for a in(.6,2.7,4.8)]
# a caixa velha de fibrocimento virou horta: ferrugem do cano na cara dela
CV=Peca('caixa_velha'); x,y=2.72,.62; q_=[(-.42,-.27),(.42,-.27),(.42,.27),(-.42,.27)]; [gr(CV,lambda u,v:(x+(a[0]+(b[0]-a[0])*u)*(1+.10*v),y+(a[1]+(b[1]-a[1])*u)*(1+.10*v),zl+.86*0+.62*v+.03),10,8,'cimento_rua','#bdb9ac',suja=.8) for a,b in zip(q_,q_[1:]+q_[:1])]; [tb(CV,[(x+a[0]*1.1,y+a[1]*1.1,zl+.65) for a in q_],.016,'cimento_rua','#b5b1a4',7,True)]; bx(CV,(x,y,zl+.56),(.88,.56,.05),'cimento','#4a3828',.01); tor(CV,[(0,.026),(.05,.026),(.05,.0)],(x-.12,y-.275,zl+.20),(0,-1,0),'ferro','#7a4426',14); gr(CV,lambda u,v:(x-.12+(u-.5)*.07*(1+.5*v),y-.2835-.0*v,zl+.18-.14*v),4,5,'casca','#7a4a2c',suja=0)
q1=random.Random(3); [folhaj(PLN,(x+q1.uniform(-.36,.36),y+q1.uniform(-.2,.2),zl+.58),(q1.gauss(0,.6),q1.gauss(0,.6),1),q1.uniform(.10,.20),q1.uniform(.06,.12),1.0,3,i,q1.uniform(-.3,.3),ny=6,nx=2,onda=.09,tint=q1.uniform(.8,1.)) for i in range(22)]; [folha(PLN,(x+q1.uniform(-.38,.38),y-.18+q1.gauss(0,.05),zl+.58),(q1.gauss(0,.15),q1.gauss(0,.15)-.05,1),q1.uniform(.15,.30),.007,.3,'#6f9a50',0,4,'fita',.8) for i in range(34)]
# varal: dois jalecos no molde, vestindo o vento, e um pano de prato
VA=Peca('varal'); yv=1.02; za_=zl+2.02; A_,B_=np.array([1.78,yv,za_]),np.array([4.86,yv+.05,za_-.02]); LN=lambda x:(lambda t:A_+(B_-A_)*t-np.array([0,0,.10*4*t*(1-t)]))((x-A_[0])/(B_[0]-A_[0])); tb(VA,[LN(x) for x in np.linspace(A_[0],B_[0],40)],.0018,'casca','#6f8f9a',4,suja=0); bx(VA,(4.88,yv+.05,zl+1.05),(.07,.07,2.12),'madeira','#9a8a70',.004)
mol=arred([(-.085,0),(-.055,.030),(0,.045),(.055,.030),(.085,0),(.215,.045),(.485,.50),(.395,.565),(.262,.30),(.272,.70),(.292,1.00),(-.292,1.00),(-.272,.70),(-.262,.30),(-.395,.565),(-.485,.50),(-.215,.045)],raio=.02); RP=Peca('roupa_fora')
for k_,xc in enumerate((2.58,3.62)): veste(f'jaleco{k_}',mol,lambda u,v:(abs(u)<.09 and v<.10) or v>.985 or(abs(u)>.38 and v>.49),.030,[-.165,.165],lambda u,xc=xc:LN(xc+u),lambda u,v,l:(u+.5,1-(v+.03)/1.06),RP,quadros=80,vento=(230.,((-.4,.75,.1),(-.6,.6,.0))[k_]),massa_=.32,dobra=.16,solta=.07,seed=4+k_,topo=.05); [pregador(VA,LN(xc+u*.88)-np.array([0,0,.004]),(1,0,0),k_*7+i,'#b59a70') for i,u in enumerate((-.165,.165))]
for i,b in enumerate(RP.b): RP.b[i]=(b[0],b[1],'jaleco')+b[3:]
nu_,nv_=14,20; xc=4.42; ini=[tuple(LN(xc+.36*(i/nu_-.5)*.9)+np.array([0,.02*math.sin(i*1.1)*min(1,j/3),-.52*j/nv_-.004])) for i in range(nu_+1) for j in range(nv_+1)]; pin=[(i+a)*(nv_+1)+b for i in(1,nu_-1) for a in(-1,0,1) for b in(0,1)]; F_=[(i*(nv_+1)+j,(i+1)*(nv_+1)+j,(i+1)*(nv_+1)+j+1,i*(nv_+1)+j+1) for i in range(nu_) for j in range(nv_)]; ch=S+'q_pano118.npy'
if os.path.exists(ch): q=np.load(ch)
else: q=simula(ini,F_,pin,(),70,.3,.2); np.save(ch,q)
RP.add(q,F_,'felpa_b','#ffffff',[[(a/nu_,1-b/nv_) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))] for i in range(nu_) for j in range(nv_)],True,0); [pregador(VA,LN(xc+u)-np.array([0,0,.004]),(1,0,0),9+i,'#5f7f8a') for i,u in enumerate((-.14,.14))]
# espera de ferro do quarto que não saiu, guarda-sol fechado, banco, e o cordão de lâmpada das noites de sábado
for x,y in((4.86,.30),(1.86,3.4),(4.86,3.4)): bx(LJ,(x,y,zl+.45),(.18,.18,.90),'cimento_rua','#9c9486',.008); [tb(LJ,curva([(x+a,y+b,zl+.88),(x+a*1.1,y+b,zl+1.25),(x+a*1.6+.02*c,y+b*1.3,zl+1.55+.06*c)],3),.005,'ferro','#7a4426',5) for a,b,c in((-.05,-.05,.4),(.05,-.05,1.),(-.05,.05,-.5),(.05,.05,.2))]
AC=Peca('aceso_laje'); P0,P1,P2=np.array([1.76,.20,6.35]),np.array([3.4,.55,5.95]),np.array([4.86,.30,5.75]); ca=[P0+(P1-P0)*t-np.array([0,0,.22*4*t*(1-t)]) for t in np.linspace(0,1,14)]+[P1+(P2-P1)*t-np.array([0,0,.18*4*t*(1-t)]) for t in np.linspace(0,1,12)[1:]]; tb(VA,ca,.0035,'casca','#1d1e20',5); tb(VA,[(3.4,.55,zl),(3.4,.55,5.96)],.017,'zinco','#a9acaa',8); LAMP=[]
for i in range(1,len(ca)-1,2): p=ca[i]; tor(VA,[(0,.012),(.034,.013)],p-np.array([0,0,.036]),(0,0,1),'casca','#1d1e20',8); tor(AC,[(0,.010),(.018,.022),(.036,.022),(.050,.010),(.052,0)],p-np.array([0,0,.034]),(0,0,-1),'aceso_a','#ffffff',10,suja=0); LAMP.append(p-np.array([0,0,.07]))
bx(LJ,(2.35,2.9,zl+.42),(1.1,.30,.04),'oleo','#8f9a8a',.004); [bx(LJ,(2.35+s*.42,2.9,zl+.21),(.05,.26,.42),'oleo','#8f9a8a',.004) for s in(-1,1)]
AN=Peca('antena'); x=-4.6; tb(AN,[(x,1.2,7.3),(x,1.2,8.9)],.016,'zinco','#a9acaa',8); tb(AN,[(x,.7,8.8),(x,1.9,8.8)],.009,'zinco','#a9acaa',6); [tb(AN,[(x-(.40-.025*i),.72+.12*i,8.8),(x+(.40-.025*i),.72+.12*i,8.8)],.0045,'zinco','#a9acaa',4) for i in range(10)]
# ================= CALÇADA: placa por placa. Cada uma assentou do seu jeito; a da raiz levantou, a do carro rachou
CA=Peca('calcada'); JT=Peca('calcada_terra'); g0=np.random.default_rng(1983); CX0,CX1=-6.72,5.16; DECL=.016
alt=lambda x,y:NC+DECL*(y-YF)+.010*dn((x*.45,y*.5,2))+.028*math.exp(-((x+3.0)/.55)**2-((y+1.75)/.45)**2)   # raiz da árvore que cortaram
SUJ=[]   # manchas com motivo: (x,y,rx,ry,força,cor)
for x,y,rx,ry,f,c in((1.72,-.16,.10,.42,.55,'#4a4a3a'),(1.80,-.75,.16,.55,.35,'#4f4b40'),(-3.0,-.30,1.3,.22,.18,'#5a5146'),(4.2,-.55,.22,.16,.38,'#4a3f38'),(-.2,-.75,.55,.5,-.16,'#ffffff'),(.1,-1.5,.6,.6,-.12,'#ffffff'),(-5.5,-.4,.5,.35,-.10,'#ffffff'),(-1.45,-.02,.12,.10,.5,'#3f3a34'),(3.0,-1.95,.30,.18,.28,'#6a4a34')): SUJ.append((x,y,rx,ry,f,lin(c)))
def tom(x,y,base):
    c=base*(1+.16*dn((x*.9,y*.9,5))+.12*dn((x*3.1,y*3.1,6))); 
    for a,b,rx,ry,f,cc in SUJ: d=((x-a)/rx)**2+((y-b)/ry)**2+.7*dn((x*7,y*7,a)); k=math.exp(-max(0,d)); c=c*(1+(-f)*k) if f<0 else c*(1-f*k)+cc*f*k*.6
    pe=max(0,1-(YF-y)/.16)*(.5+.5*dn((x*5,y*5,1))); gu=max(0,1-(y-YG)/.30)*(.55+.5*dn((x*4,y*4,3))); k=min(.75,max(0,.6*pe+.6*gu)); return c*(1-k)+lin('#6a5844')*k
def placa(p,pol,m,base,dz,tx,ty,h=.085,uv=None,bev=.005,alto=.05,tom_=True):   # polígono -> laje com beirada comida e lado
    P=np.array(pol.exterior.coords)[:-1]; P=P if pol.exterior.is_ccw else P[::-1]; V,F,nb=malha_molde(P,h); c=V[:nb].mean(0); up=lambda x,y:alt(x,y)+dz+tx*(x-c[0])+ty*(y-c[1]); no=np.roll(V[:nb],-1,0)-np.roll(V[:nb],1,0); no=np.stack([no[:,1],-no[:,0]],-1); no/=np.linalg.norm(no,axis=1)[:,None]+1e-9
    q=[bev*(.55+.9*abs(dn((v[0]*23,v[1]*23,4)))) for v in V[:nb]]; top=[(x,y,up(x,y)) for x,y in V]; r1=[(V[i,0]+no[i,0]*q[i],V[i,1]+no[i,1]*q[i],up(*V[i])-q[i]*.8) for i in range(nb)]; r2=[(a[0],a[1],a[2]-alto) for a in r1]; vs=np.array(top+r1+r2); n=len(V); f=[tuple(t) for t in F]; [f.extend([(i,n+i,n+(i+1)%nb,(i+1)%nb),(n+i,n+nb+i,n+nb+(i+1)%nb,n+(i+1)%nb)]) for i in range(nb)]; cs=np.array([tom(a[0],a[1],base) if tom_ else base for a in vs]); cs[n:n+nb]*=.80; cs[n+nb:]*=.42; U=uv or (lambda x,y:(x/1.6,y/1.6)); u=[[U(vs[j][0],vs[j][1]) for j in t] for t in f]; p.add(vs,f,m,np.clip(cs,0,1.2),u,True,0)
def giro_uv(sd): q=random.Random(sd); a,b,k=q.random(),q.random(),q.randrange(4); R=((1,0,0,1),(0,1,-1,0),(-1,0,0,-1),(0,-1,1,0))[k]; return lambda x,y:((x*R[0]+y*R[1])/1.6+a,(x*R[2]+y*R[3])/1.6+b)
def rachadura(a,b,sd,n=16,t=.05): g=np.random.default_rng(sd); a,b=np.array(a),np.array(b); L=np.linalg.norm(b-a); no=np.array([-(b-a)[1],(b-a)[0]])/L; w=np.cumsum(g.normal(0,1,n)); w=(w-np.linspace(w[0],w[-1],n)); w=w/(abs(w).max()+1e-6)*t+g.normal(0,.006,n); return LineString([tuple(a+(b-a)*i/(n-1)+no*w[i]) for i in range(n)])
xg=[CX0,-5.62,-4.44,-3.30,-2.12,-.98,.20,1.36,2.52,3.70,CX1]; yg=[YF-.045,-.72,-1.50,YG+.005]; CACO=sbox(1.98,-.60,4.42,YF-.05); MAO=sbox(3.42,-1.145,4.12,-.6836); TAM=sbox(-1.86,-1.36,-1.44,-.94); n_=0
RACHA={(2,2):[rachadura((-4.5,-1.7),(-3.2,-2.2),1)],(3,2):[rachadura((-3.4,-2.3),(-2.0,-1.55),2),rachadura((-2.75,-1.45),(-2.6,-2.35),3)],(3,1):[rachadura((-3.4,-1.0),(-2.0,-1.48),4)],(8,1):[],(6,2):[rachadura((.1,-1.9),(1.45,-1.62),5)],(9,2):[rachadura((3.9,-1.4),(4.6,-2.4),6),rachadura((3.6,-2.1),(5.3,-1.75),7)],(0,1):[rachadura((-6.8,-1.3),(-5.5,-.9),8)]}
for i in range(10):
    for k in range(3):
        J_=.0055+.004*r.random(); pol=sbox(xg[i]+J_,yg[k+1]+J_,xg[i+1]-J_,yg[k]-J_); novo=(i,k) in((5,1),(5,2)); base=lin('#d6d2c6' if novo else '#bdb5a6')*r.uniform(.90,1.10); m='cimento_rua'
        for t in(CACO,MAO,TAM):
            if pol.intersects(t): pol=pol.difference(t.buffer(.004,join_style=2))
        pd=[pol] if pol.geom_type=='Polygon' else list(pol.geoms); [None for _ in(0,)]
        for l in RACHA.get((i,k),[]): pd=[g for q in pd for g in(corta_l(q,l).geoms if q.intersects(l) else [q])]
        uvf=giro_uv(i*7+k)
        for q in pd:
            q=q.buffer(-.0022,join_style=2) if len(pd)>1 else q
            for q in([q] if q.geom_type=='Polygon' else list(q.geoms)):
                if q.area>.0008: n_+=1; solto=q.area<.12; placa(CA,q.simplify(.002),m,base,r.gauss(0,.0026)-(.006 if solto else 0),r.gauss(0,.0045),r.gauss(0,.005),.19,uvf)
# a placa da mão: 1983, com o relevo de verdade
G=np.load(S+'alt_mao.npy'); h_,w_=G.shape; x0,y1,lx,ly=3.4245,-.688,.691,.4525; vs=[(x0+lx*i/(w_-1),y1-ly*j/(h_-1),alt(x0+lx*i/(w_-1),y1-ly*j/(h_-1))+float(G[j,i])*1.0) for i in range(w_) for j in range(h_)]; CA.add(vs,[(i*h_+j,i*h_+j+1,(i+1)*h_+j+1,(i+1)*h_+j) for i in range(w_-1) for j in range(h_-1)],'mao',np.array([tom(v[0],v[1],lin('#e6dfd2')) for v in vs]).clip(0,1.2),[[(a/(w_-1),1-b/(h_-1)) for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j))] for i in range(w_-1) for j in range(h_-1)],True,0)
# caco de verdade: ladrilho que sobrou da obra, quebrado no martelo. Cada um de um tamanho, cada um de um piso
CC=Peca('calcada_caco'); q2=random.Random(83); PED=[]
def parte(q,lim):
    if q.area<lim*q2.uniform(.5,1.9): PED.append(q); return
    c=q.centroid; mr=q.minimum_rotated_rectangle; e=list(mr.exterior.coords); a=(np.array(e[1])-e[0]); b=(np.array(e[2])-e[1]); l=a if np.hypot(*a)>np.hypot(*b) else b; an=math.atan2(l[1],l[0])+pi/2+q2.gauss(0,.42); t=q2.uniform(-.22,.22)*np.hypot(*l); o=np.array([c.x,c.y])+l/np.hypot(*l)*t; d=np.array([math.cos(an),math.sin(an)])*3; g=corta_l(q,LineString([o-d,o+d])).geoms
    for s in g: parte(s,lim)
borda=Polygon([(1.99,YF-.055),(4.41,YF-.055),(4.415,-.36),(4.40,-.585),(3.4,-.592),(2.6,-.57),(1.995,-.590)]); parte(borda,.0062); COR=[('ladrilho_fa','#ffffff',.34),('casca','#8f4434',.24),('casca','#c2ab82',.14),('casca','#3b3a38',.08),('casca','#5f7f7a',.08),('casca','#d0c9b8',.12)]
for i,q in enumerate(PED):
    s=q.buffer(-q2.uniform(.0028,.0062),join_style=2)
    if s.is_empty or s.geom_type!='Polygon' or s.area<.00016: continue
    P=np.array(s.exterior.coords)[:-1]; P=P if s.exterior.is_ccw else P[::-1]; c=P.mean(0); t=q2.random(); ac=0
    for m,cor,w in COR:
        ac+=w
        if t<ac: break
    dz=q2.gauss(.0034,.0008); tx,ty=q2.gauss(0,.010),q2.gauss(0,.010); k=len(P); Zt=lambda p:alt(*p)+dz+tx*(p[0]-c[0])+ty*(p[1]-c[1]); vi=c+(P-c)*(1-.0016/max(.012,np.hypot(*(P-c).T).mean())); vs=[(*p,Zt(p)) for p in vi]+[(*p,Zt(p)-.0012) for p in P]+[(*p,Zt(p)-.014) for p in P]; f=[tuple(range(k))]+[t_ for j in range(k) for t_ in((j,k+j,k+(j+1)%k,(j+1)%k),(k+j,2*k+j,2*k+(j+1)%k,k+(j+1)%k))]; a=q2.uniform(0,6.28); ou,ov=q2.random(),q2.random(); UV=lambda v:((math.cos(a)*(v[0]-c[0])-math.sin(a)*(v[1]-c[1]))/.40+ou,(math.sin(a)*(v[0]-c[0])+math.cos(a)*(v[1]-c[1]))/.40+ov) if m!='casca' else (v[0]+ou,v[1]+ov); co=lin(cor)*q2.uniform(.78,1.12); cs=np.array([co]*k+[co*.8]*k+[lin('#8a5a45')*.7]*k); CC.add(vs,f,m,np.clip(cs,0,1),[[UV(vs[j]) for j in t_] for t_ in f],False,0)
gr(CC,lambda u,v:(1.98+2.44*u,YF-.05-.545*v,alt(1.98+2.44*u,YF-.05-.545*v)+.0004+.0012*dn((u*60,v*14,1))),44,12,'rejunte','#a89f8e',suja=0)
# terra embaixo de tudo: aparece na junta, na rachadura e no pé da parede; mato onde tem água
gr(JT,lambda u,v:(CX0+(CX1-CX0)*u,YF+.03+(YG-YF-.03)*v,alt(CX0+(CX1-CX0)*u,YF+(YG-YF)*v)-.011+.003*dn((u*70,v*16,2))),60,14,'cimento','#4d3d2d',suja=0)
for x,y,n,h,s in((-5.62,-.95,5,.05,1),(-4.44,-1.5,8,.07,2),(-3.1,-1.5,7,.05,3),(-2.6,-2.0,6,.06,4),(1.73,.02,9,.10,5),(1.66,-.02,6,.06,6),(3.7,-1.5,6,.06,7),(4.93,.03,9,.09,8),(-6.2,.03,8,.09,9),(-4.95,.04,5,.06,10),(4.3,-1.95,4,.04,11),(.2,-1.5,4,.04,12)): capim(PLN,(x,y,alt(x,y)-.008),n,h,s,'#7f8a4a')
TP=Peca('tampa_ferro'); x,y=-1.65,-1.15; z=alt(x,y); bx(TP,(x,y,z-.004),(.415,.415,.022),'ferro','#4a4038',.004); [bx(TP,(x-.15+.05*i,y-.15+.05*j,z+.0085),(.026,.007,.004),'ferro','#6a5e54',.001,Rz(pi/4 if(i+j)%2 else -pi/4)) for i in range(7) for j in range(7) if not(2<=j<=4 and 1<=i<=5)]; letra(TP,'ÁGUA',(0,0),.075,lambda u,w:(x+u,y+w,z+.0095),'ferro','#746a60','archivo-black-400-normal',larg=.24); [bx(TP,(x+s*.16,y,z+.007),(.03,.012,.004),'casca','#0d0c0b',.001) for s in(-1,1)]
gr(JT,lambda u,v:(CX0+(CX1-CX0)*u,[YG+.01,YG-.09,YG-.10,YG-.10][int(round(v*3))],alt(CX0+(CX1-CX0)*u,YG)+[-.012,-.022,-.045,-.22][int(round(v*3))]),40,3,'cimento','#4d3d2d',suja=0)
# guia: peça por peça, quina comida por pneu, tinta amarela que já foi; sarjeta e asfalto com remendo, óleo e a marca do ônibus
GU=Peca('guia'); xs_=[CX0]; [xs_.append(xs_[-1]+r.uniform(.92,1.04)) for _ in range(14) if xs_[-1]<CX1-.5]; xs_[-1]=CX1
for i,(a,b) in enumerate(zip(xs_,xs_[1:])):
    if b-a<.05: continue
    dz,dy,rt=r.gauss(0,.005),r.gauss(0,.005),r.gauss(0,.004); lp=[(r.uniform(a,b),r.uniform(.02,.07),r.uniform(.006,.020)) for _ in range(r.randrange(1,4))]; am=-1.2<(a+b)/2<1.6
    def gu(u,v): x=a+.004+(b-a-.008)*u; q=[(YG+.002,-.03),(YG+.001,.0),(YG-.012,.002),(YG-.105,-.001),(YG-.122,-.007),(YG-.130,-.020),(YG-.142,-.150),(YG-.145,-.20)][int(round(v*7))]; ch=sum(d*math.exp(-((x-c)/w_)**2) for c,w_,d in lp)*(1 if 3<=round(v*7)<=5 else 0); fi=.004*(u<.02 or u>.98); return (x,q[0]+dy+rt*(x-a)+ch*.8+.0025*dn((x*14,q[1]*20,i)),alt(x,YG)+q[1]+dz-ch*.7-fi+.002*dn((x*9,q[0]*9,i)))
    k0=len(GU.b); gr(GU,gu,24,7,'cimento_rua','#b9b3a6',suja=0); v,f,m,cs,*rs=GU.b[k0]; c0=lin('#b3ad9f')*r.uniform(.85,1.1); C_=[]
    for q in v: k=min(.8,max(0,(alt(q[0],YG)-.09-q[2])/.07))*(.6+.6*dn((q[0]*6,q[2]*9,1))); c=c0*(1+.14*dn((q[0]*3,q[2]*8,2))); t=(1 if am else 0)*min(1,max(0,.55+1.3*dn((q[0]*7,q[1]*9,q[2]*9)))); c=c*(1-.75*t)+lin('#c29a3a')*.75*t; C_.append(c*(1-k)+lin('#4d4336')*k)
    GU.b[k0]=(v,f,m,np.clip(C_,0,1),*rs)
RU=Peca('rua'); zr=lambda x,y:alt(x,YG)-.150+(.012 if y>YG-.42 else .0)*0+.030*min(1,max(0,(YG-.15-y)/.9))+.010*dn((x*.6,y*.6,9)); YR=-5.6
def massa_rua(x,y): 
    c=1+.16*dn((x*.7,y*.9,11))+.10*dn((x*2.3,y*2.3,12)); tr=math.exp(-((y+3.55+.05*math.sin(x))/.17)**2)+math.exp(-((y+5.05+.05*math.sin(x))/.17)**2); c*=1-.20*tr; o=math.exp(-((x+.8)/.20)**2-((y+4.25)/.15)**2+.8*dn((x*6,y*6,3)))+.7*math.exp(-((x-3.6)/.13)**2-((y+4.35)/.10)**2+.8*dn((x*8,y*8,4)))+.5*math.exp(-((x-.6)/.07)**2-((y+4.3)/.06)**2); c*=1-.62*min(1,o); s=max(0,1-(YG-.14-y)/.42)*(.55+.6*dn((x*3,y*5,7))); s=min(.8,max(0,s)); return np.array([1.55,1.5,1.42])*c*(1-s)+lin('#8a7458')*2.2*s
def chao_rua(x0,x1,y0,y1,q,m,dz,fn,uvf): a,b=int((x1-x0)/q)+1,int((y0-y1)/q)+1; vs=[(x0+(x1-x0)*i/a,y0+(y1-y0)*j/b) for i in range(a+1) for j in range(b+1)]; f=[(i*(b+1)+j,i*(b+1)+j+1,(i+1)*(b+1)+j+1,(i+1)*(b+1)+j) for i in range(a) for j in range(b)]; RU.add([(x,y,zr(x,y)+dz) for x,y in vs],f,m,np.clip([fn(x,y) for x,y in vs],0,2.4),[[uvf(*vs[k]) for k in t] for t in f],True,0)
chao_rua(CX0,CX1,YG-.135,YR,.11,'asfalto_rua',0,massa_rua,lambda x,y:(x/1.6+.13*math.sin(y*.7),y/1.6+.11*math.sin(x*.5)))
# remendo da companhia de água, com beirada em degrau e piche na emenda; bueiro de ferro
def remendo(P,cor,dz,sd):
    pol=Polygon(P); P_=np.array(pol.exterior.coords)[:-1]; P_=P_ if pol.exterior.is_ccw else P_[::-1]; V_,F_,nb=malha_molde(P_,.12); uvf=giro_uv(sd); vs=[(x,y,zr(x,y)+dz-(.007 if i<nb else 0)+.003*dn((x*3,y*3,sd))) for i,(x,y) in enumerate(V_)]; RU.add(vs,F_,'asfalto_rua',np.array([lin(cor)*(1+.2*dn((x*2,y*2,sd))) for x,y,z in vs]).clip(0,2.4),[[uvf(vs[j][0],vs[j][1]) for j in t] for t in F_],True,0); n=len(P_); L_=[]; [L_.extend([P_[i]+(P_[(i+1)%n]-P_[i])*t for t in np.linspace(0,1,max(2,int(np.hypot(*(P_[(i+1)%n]-P_[i]))/.05)))[:-1]]) for i in range(n)]; L_=np.array(L_); no=np.roll(L_,-1,0)-np.roll(L_,1,0); no=np.stack([no[:,1],-no[:,0]],-1); no/=np.linalg.norm(no,axis=1)[:,None]; m=len(L_); w=[.016+.012*dn((*p,sd))+.010*max(0,dn((p[0]*5,p[1]*5,sd))) for p in L_]; vs=[(*(L_[i]+no[i]*s*w[i]),zr(*L_[i])+(.0035 if s==0 else .0008)+dz*.3) for s in(-1,0,1) for i in range(m)]; RU.add(vs,[(a*m+i,a*m+(i+1)%m,(a+1)*m+(i+1)%m,(a+1)*m+i) for a in(0,1) for i in range(m)],'asfalto_rua','#4a4a48',None,True,0)
remendo([(-3.6,-2.95),(-2.35,-2.90),(-2.28,-4.3),(-2.5,-5.55),(-3.3,-5.58),(-3.42,-4.2)],'#ded8cf',.006,3); remendo([(2.2,-3.6),(3.15,-3.52),(3.22,-4.05),(2.15,-4.12)],'#c5c0b8',.004,5)
BU=Peca('bueiro'); x,y=1.05,-4.55; z=zr(x,y)+.004; tor(BU,[(0,.36),(.004,.36),(.006,.335),(-.004,.330),(-.004,.322),(.004,.318),(.004,0)],(x,y,z),(0,0,1),'ferro','#4d443c',48); [bx(BU,(x+.075*i,y+.075*j,z+.0065),(.040,.040,.005),'ferro','#6d6258',.002,Rz(.0)) for i in range(-4,5) for j in range(-4,5) if .13<math.hypot(i,j)*.075<.29]; letra(BU,'PALM LAME',(0,0),.045,lambda u,w:(x+u,y+w,z+.0085),'ferro','#7a6e64','archivo-black-400-normal',larg=.23)
# o que ficou no chão: bituca, chiclete, tampinha, bula, folha
LX=Peca('miudezas'); q3=random.Random(7); zc2=lambda x,y:alt(x,y) if y>YG else zr(x,y)
for i in range(34): x,y=q3.uniform(-6.2,5.0),q3.choice((q3.uniform(-2.2,-.2),q3.uniform(-1.6,-.8))); R0=q3.uniform(.007,.015); a0=q3.random()*6; 
for i in range(34):
    x,y=q3.gauss(0,2.6),q3.uniform(-2.15,-.15); R0=q3.uniform(.007,.015); a0=q3.random()*6
    if -6.4<x<4.9: n=9; z=zc2(x,y); LX.add([(x,y,z+.0052)]+[(x+R0*q3.uniform(.7,1.15)*math.cos(a0+2*pi*j/n),y+R0*q3.uniform(.7,1.15)*math.sin(a0+2*pi*j/n),z+.0012) for j in range(n)],[(0,1+j,1+(j+1)%n) for j in range(n)],'casca',lin(q3.choice(('#3d3a36','#4a4640','#57524a','#6d5a5a')))*q3.uniform(.8,1.1),None,True,0)
for i in range(22): x=q3.uniform(-5.9,4.8); y=q3.choice((YG-.20-abs(q3.gauss(0,.06)),YG-.19,q3.uniform(-1.9,-.2))); z=zc2(x,y)+.0045; a=q3.uniform(0,6.28); d=np.array([math.cos(a),math.sin(a),0]); l=q3.uniform(.010,.022); P=np.array([x,y,z]); tb(LX,[P,P+d*.021],.0037,'casca','#b98a4f',7,suja=0); tb(LX,[P+d*.021,P+d*(.021+l)],.0036,'casca','#c9c5b8',7,suja=0); tb(LX,[P+d*(.021+l),P+d*(.024+l)],.0033,'casca','#2a2624',6,suja=0)
for i in range(5): x,y=q3.uniform(-5,4.5),q3.uniform(-2.8,-.6); z=zc2(x,y); c=q3.choice(('#a8352a','#c2a040','#3f6f5a')); tor(LX,[(0,0),(.0005,.012),(.004,.0135),(.0062,.013),(.0066,0)],(x,y,z),(q3.gauss(0,.05),q3.gauss(0,.05),1),'casca',c,20)
for i in range(26): x=q3.uniform(-6.4,5.0); y=q3.choice((YG-.18-abs(q3.gauss(0,.05)),YF-.08-abs(q3.gauss(0,.04)))); a=q3.uniform(0,6.28); l=q3.uniform(.035,.07); folha(LX,(x,y,zc2(x,y)+.006),(math.cos(a),math.sin(a),.12),l,l*.5,q3.uniform(-.2,.4),q3.choice(('#8a6a34','#6d4a28','#9a8238')),q3.uniform(-.5,.5),5,'oval',.3)
x,y=2.30,-1.72; bx(LX,(x,y,zc2(x,y)+.004),(.085,.12,.0012),'casca','#d0cdbf',.0003,Rz(.6)@Rx(.04)); bx(LX,(x+.035,y+.02,zc2(x,y)+.007),(.085,.05,.0012),'casca','#c9c6b8',.0003,Rz(.9)@Rx(-.10))
# calçada e asfalto dos vizinhos, só para a foto
FT=Peca('foto_chao'); CA_,NCx=CA,0
for (a,b) in((-29.5,CX0),(CX1+7.3,22)):
    x=a
    while x<b-.05: l=min(b-x,r.uniform(1.05,1.25)); [placa(FT,sbox(x+.006,y1_+.006,x+l-.006,y0_-.006),'cimento_rua',lin('#bdb5a6')*r.uniform(.85,1.12),r.gauss(0,.002),r.gauss(0,.004),r.gauss(0,.004),.6,giro_uv(int(x*10)),.004,.03) for y0_,y1_ in((YF,-1.1),(-1.1,YG))]; gr(FT,lambda u,v:(x+l*u,[YG,YG-.12,YG-.13,YG-.145][int(round(v*3))],alt(x+l*u,YG)+[0,0,-.02,-.2][int(round(v*3))]),3,3,'cimento_rua','#b3ad9f',suja=0); x+=l
gr(FT,lambda u,v:(-29.5+51.5*u,[YF+.03,YG+.01,YG-.11,YG-.11][int(round(v*3))],[-.115,-.15,-.155,-.40][int(round(v*3))]),8,3,'cimento','#4d3d2d',suja=0)
U_=lambda x,y:(x/1.6+.13*math.sin(y*.7),y/1.6+.11*math.sin(x*.5)); RUx=RU; RU=FT
for a,b in((-29.5,CX0),(CX1,22)): chao_rua(a,b,YG-.135,YR,.35,'asfalto_rua',0,massa_rua,U_)
chao_rua(-29.5,22,YR,-13.,.8,'asfalto_rua',0,massa_rua,U_)
bpy.context.scene.frame_set(1); tri={}
for p in TODAS:
    if p.b: o=fecha(p); o.data.calc_loop_triangles(); tri[o.name]=len(o.data.loop_triangles)
json.dump([p.tolist() for p in LAMP],open(S+'lamp_fa.json','w')); print(sorted(tri.items(),key=lambda q:-q[1])); print('TOTAL sem foto',sum(v for k,v in tri.items() if k!='foto_chao')); bpy.ops.wm.save_as_mainfile(filepath='/tmp/pf/farmacia.blend')
