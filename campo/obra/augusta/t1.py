# Trecho 1: Alfazema 77, roupa de linho para quem viaja de ônibus. A Beatriz fechou correndo para o último ônibus.
from rua import *; F=-3.42; X0,X1=0.,8.15; V0,V1=.68,7.88; ZT=F+2.85; YV_=.20
RP.pinta_roupa('/tmp/pf/ft/') if not os.path.exists('/tmp/pf/ft/T_pf_roupa_cor.jpg') else None
monta_chao(X0,X1); ch=lambda x:float(zcal(x,0)); pr=monta_parede(X0,X1,-4.05,1.90,[(V0,V1,F,ZT)],lambda x:ch(x)-.05)
# espessura do vão e soleira de granito; a base de cal continua embaixo
for a,b in(((V0,F),(V0,ZT)),((V1,F),(V1,ZT))): gr(pr,lambda u,v:(a[0],-.006+.26*u,a[1]+(b[1]-a[1])*v),5,30,'reboco','#cbc5b6',suja=.5)
gr(pr,lambda u,v:(V0+(V1-V0)*u,-.006+.26*v,ZT),40,5,'reboco','#c2bcac',suja=0)
for a,b in((V0,3.72),(4.84,V1)): bx(pr,((a+b)/2,.10,F-.012),(b-a,.27,.030),'cimento','#5b5854',.004)
# degrau da porta, em granito, com a quina gasta onde se pisa
def deg(u,v): x=3.60+1.36*u; q=[(.28,0),(-.27,0),(-.286,-.006),(-.292,-.020),(-.292,-.30)][int(round(v*4))]; g=math.exp(-((x-4.28)/.24)**2); return (x,q[0]+.001*dn((x*9,q[1]*9,1)),F+.0+q[1]-(.007*g if q[1]>-.01 and q[0]<.0 else 0))
gr(pr,deg,50,4,'reboco','#7d7974'); [gr(pr,lambda u,v:(x_,-.292+.3*u,F-.30+.30*v),4,4,'reboco','#6f6b67') for x_ in(3.60,4.96)]
# ===== caixilho de aço fino e vidro inteiro
cx=Peca('caixilho'); vd=Peca('vidros'); mon=[V0+.02,2.20,3.71,4.85,6.36,V1-.02]
for x in mon: perfil(cx,(x,YV_,F),(x,YV_,ZT),.040,.060)
for z in(F+.022,F+2.62,ZT-.02): [perfil(cx,(a,YV_,z),(b,YV_,z),.040,.054) for a,b in zip(mon,mon[1:]) if not(z<F+.1 and a>3.7 and a<3.8)]
for a,b in zip(mon,mon[1:]):
    bx(vd,((a+b)/2,YV_,F+2.735),(b-a-.03,.008,.19),'vidro_loja','#ffffff',.0008,suja=0)
    if not(3.7<a<3.8): bx(vd,((a+b)/2,YV_,F+1.33),(b-a-.03,.010,2.54),'vidro_loja','#ffffff',.0008,suja=0)
    for z in(F+.046,F+2.596): bx(cx,((a+b)/2,YV_-.012,z),(b-a-.045,.006,.010),'casca','#141414',.001) if not(3.7<a<3.8) else None
pt=Peca('porta',(4.80,YV_,F)); vp=Peca('vidro_porta',(4.80,YV_,F)); 
for x in(3.755,4.805): perfil(pt,(x,YV_-.004,F+.02),(x,YV_-.004,F+2.59),.044,.040)
for z,w in((F+.055,.09),(F+2.572,.044)): perfil(pt,(3.755,YV_-.004,z),(4.805,YV_-.004,z),w,.040)
bx(vp,(4.28,YV_-.004,F+1.32),(1.01,.008,2.45),'vidro_loja','#ffffff',.0008,suja=0); xh=3.88
for s in(-1,1): tb(pt,[(xh,YV_-.004+s*.055,F+.72),(xh,YV_-.004+s*.055,F+1.52)],.0125,'latao','#ffffff',16); [tb(pt,[(xh,YV_-.004,F+z),(xh,YV_-.004+s*.055,F+z)],.008,'latao','#ffffff',10) for z in(.82,1.42)]
tor(pt,[(0,.022),(.004,.022),(.007,.016),(.007,0)],(3.756,YV_-.025,F+1.06),(0,-1,0),'cromo','#ffffff',20)
# ===== a sala: três metros e quarenta de fundo
sl=Peca('sala'); sala(sl,.32,8.0,.24,3.62,F+.004,F+2.92,'#98958f','#d2d1ca','#cbcac4'); [bx(sl,(x_,1.9,F+.004),(.004,3.3,.002),'cimento','#3a3733',.0003) for x_ in(1.9,3.5,5.1,6.7)]
bx(sl,(.5,.12,F+1.4),(.36,.04,3.0),'reboco','#cfc9bb',.002) if 0 else None
for y_ in(.95,2.35): bx(sl,(4.15,y_,F+2.895),(7.4,.035,.040),'casca','#1a1a1a',.003)
SP=[(1.55,.95,1),(3.0,.95,1),(5.6,.95,1),(6.9,.95,1),(2.2,2.35,0),(6.2,2.35,0)]; ac=Peca('aceso_trilho')
for x,y,on in SP:
    q=Rx(-.55 if y<1 else .35); tb(sl,[(x,y,F+2.88),(x,y,F+2.82)],.008,'casca','#1a1a1a',8); c=np.array([x,y,F+2.77]); d=q@np.array([0,0,-1.]); tor(sl,[(-.06,0),(-.06,.030),(.055,.034),(.055,.029),(.035,.026)],c,d,'casca','#1a1a1a',20); on and tor(ac,[(.034,0),(.034,.026)],c,d,'aceso_quente','#ffffff',18,suja=0)
# cortina do provador, linho cru, no varão de latão: dobra funda e barra que arrasta
def cortina(p,x0,x1,y,z0,z1,n,cor,f=.045,m='pano',s=1):
    e=ESC[m]; L=(x1-x0)*1.9; gr(p,lambda u,v:(x0+(x1-x0)*(u+.012*math.sin(v*5+u*9)*v),y+f*(.55+.45*v)*math.sin(2*pi*n*u+.8*math.sin(6*u+s)+.35*math.sin(3*v+u*20)*v)+.012*math.sin(u*5+v*3),z1-(z1-z0)*v),n*16,26,m,cor,lambda u,v:(u*L/e,v*(z1-z0)/e),suja=.2)
cortina(sl,6.05,7.75,3.15,F+.03,F+2.34,15,'#bdb5a3'); tb(sl,[(5.95,3.15,F+2.37),(7.98,3.15,F+2.37)],.011,'latao','#ffffff',12)
# arara de latão com roupa de lado: um só molde de camisa, sete quedas
cam=arred([(-.085,.0),(-.06,.045),(0,.065),(.06,.045),(.085,0),(.215,.045),(.30,.33),(.235,.36),(.205,.22),(.215,.72),(-.215,.72),(-.205,.22),(-.235,.36),(-.30,.33),(-.215,.045)],raio=.02); ra=Peca('roupas'); yr=2.95; xa,xb=.95,2.75
tb(sl,[(xa,yr,F+.02),(xa,yr,F+1.66),(xb,yr,F+1.66),(xb,yr,F+.02)],.011,'latao','#ffffff',12); [tb(sl,[(x_,yr-.24,F+.015),(x_,yr+.24,F+.015)],.011,'latao','#ffffff',12) for x_ in(xa,xb)]
UV0=lambda u,v,l:((u+.5)*4,v*4); LIN=['#d8d0be','#c9bda2','#e2ddd2','#8c7fa0','#7f8468','#b9a98c','#d3c8b2','#8d8894','#cfc4ac']
def pendura(nome,P,c,ang,cor,seed,L_=.02,q=36,vento=(0.,0.),abre=lambda u,v:v>.70 or(abs(u)<.084 and v<.07),pinos=(-.12,.12),p=None,h=.022):
    d=np.array([math.cos(ang),math.sin(ang),0]); p=p or ra; R_,pin,A=veste(nome,P,abre,h,list(pinos),lambda u:tuple(np.array(c)+d*u),UV0,p,quadros=q,vento=vento,massa_=.25,dobra=.12,solta=.0,seed=seed); v,f,m,cs,uv,li,su=p.b[-1]; p.b[-1]=(v,f,'pano',np.broadcast_to(lin(cor),(len(v),3)).copy(),uv,li,.2)
    n_=np.array([-d[1],d[0],0]); c=np.array(c); tb(p,curva([c-d*.20-np.array([0,0,.028]),c-d*.07+np.array([0,0,.012]),c+np.array([0,0,.030]),c+d*.07+np.array([0,0,.012]),c+d*.20-np.array([0,0,.028])],6),.006,'madeira','#a9865c',8); return R_
for k,x_ in enumerate((1.08,1.21,1.32,1.47,1.58,1.74,1.88,2.06,2.40)): pendura(f'arara{k%3}',cam,(x_,yr,F+1.555),pi/2+r.gauss(0,.06),LIN[k],k%3); tb(ra,curva([(x_,yr,F+1.585),(x_,yr,F+1.63),(x_,yr+.012,F+1.675),(x_,yr-.014,F+1.676)],5),.0025,'cromo','#ffffff',6)
# balcão, pilha dobrada, caderno, ferro de passar
bx(sl,(4.55,2.75,F+.86),(1.35,.55,.045),'madeira','#d8c4a0',.004); [bx(sl,(4.55+a*.60,2.75+b*.21,F+.42),(.05,.05,.84),'madeira','#cbb48e',.003) for a in(-1,1) for b in(-1,1)]
for k in range(5): bx(ra,(4.15+r.gauss(0,.006),2.74,F+.90+.036*k),(.33,.26,.034),'pano',LIN[(k*2+1)%9],.013,Rz(r.gauss(0,.03)))
bx(sl,(4.78,2.62,F+.888),(.21,.15,.012),'casca','#3d2f45',.002,Rz(.2)); tb(sl,[(4.88,2.60,F+.90),(4.98,2.66,F+.90)],.004,'casca','#b89a5e',6)
bx(sl,(3.42,3.45,F+.98),(.62,.03,1.9),'madeira','#9a7c55',.004,Rx(-.07)); bx(sl,(3.42,3.424,F+.98),(.54,.006,1.80),'espelho','#ffffff',.001,Rx(-.07),suja=0)
# pendente esquecido aceso sobre o balcão
tb(sl,[(4.55,2.7,F+2.9),(4.55,2.7,F+1.92)],.003,'casca','#1a1a1a',6); tor(sl,[(0,.018),(.04,.022),(.07,.10),(.15,.17),(.153,.168),(.075,.092)],(4.55,2.7,F+1.95),(0,0,-1),'casca','#cfc7b4',30); tor(ac,[(.075,.0),(.09,.028),(.115,.034),(.14,.024),(.15,0)],(4.55,2.7,F+1.95),(0,0,-1),'aceso_quente','#ffffff',18,suja=0)
# ===== vitrine da esquerda: banco de ônibus dos anos 80, comprado no ferro-velho, com o paletó largado
bn=Peca('banco_de_onibus'); BX,BY=2.62,1.02; Rb=Rz(-.30); W=lambda x,y,z:tuple(np.array([BX,BY,F])+Rb@np.array([x,y,z]))
prof=curva([(-.02,.40),(.04,.455),(.20,.445),(.36,.425),(.41,.47),(.435,.62),(.46,.82),(.475,.95),(.47,.985)],5)   # (y para trás, z)
def concha(s0,s1,e):
    def f(u,v): k=v*(len(prof)-1); i=min(len(prof)-2,int(k)); a=np.array(prof[i])+(np.array(prof[i+1])-np.array(prof[i]))*(k-i); w=2*u-1; l=(s1-s0)/2; c=(s0+s1)/2; la=l*(1-.06*max(0,(v-.85)/.15)**2); bo=.030*abs(w)**4*(1 if v<.95 else .4); return W(c+w*la,a[0]-.18-(bo if v>.5 else 0)*.9+e*(v>.5),a[1]+(bo if v<=.5 else 0)-e*(v<=.5))
    return f
for s0,s1 in((-.44,-.01),(.01,.44)):
    gr(bn,concha(s0,s1,0),18,44,'casca','#8f9aa0',suja=.8); gr(bn,concha(s0,s1,.012),18,44,'casca','#7c868c',suja=.8)
    def al(u,v,s0=s0,s1=s1,a=0): pu=concha(s0+.045,s1-.045,-.012-.018*math.sin(pi*u)**.4*math.sin(pi*v)**.4); return pu(u,.10+.26*v) if a==0 else pu(u,.52+.36*v)
    for a in(0,1): gr(bn,lambda u,v:al(u,v,a=a),16,16,'pano','#3b4f63',suja=1.); [gr(bn,lambda u,v:tuple(np.array(al(k_+.035*u,v,a=a))+Rb@np.array([0,-.0015,.0015])),2,16,'pano','#8c5a3a',suja=0) for k_ in(.22,.48,.74)]
tb(bn,curva([W(-.42,.27,.90),W(-.42,.285,1.02),W(-.34,.29,1.06),W(0,.29,1.065),W(.34,.29,1.06),W(.42,.285,1.02),W(.42,.27,.90)],6),.0135,'casca','#c9a02c',14,suja=1.5)
for s in(-.30,.30): tb(bn,curva([W(s,-.10,.015),W(s,-.08,.20),W(s,.02,.40)],5),.016,'ferro','#4a4d50',12); tb(bn,curva([W(s,.24,.015),W(s,.21,.22),W(s,.10,.41)],5),.016,'ferro','#4a4d50',12); tb(bn,[W(s,-.13,.015),W(s,.27,.015)],.015,'ferro','#4a4d50',12)
tb(bn,[W(-.38,.05,.405),W(.38,.05,.405)],.013,'ferro','#4a4d50',10)
# paletó largado no encosto: pano que cai de verdade sobre o banco
def paleto():   # sentado no banco, como passageiro: o assunto da loja
    P=arred([(-.09,0),(-.05,.10),(0,.30),(.05,.10),(.09,0),(.215,.045),(.30,.30),(.315,.62),(.255,.63),(.225,.34),(.205,.26),(.235,.76),(.03,.77),(-.03,.77),(-.235,.76),(-.205,.26),(-.225,.34),(-.255,.63),(-.315,.62),(-.30,.30),(-.215,.045)],raio=.02); ob=[]
    c=concha(-.44,.44,-.016); ob.append(([c(i/14,j/26) for i in range(15) for j in range(27)],[(i*27+j,(i+1)*27+j,(i+1)*27+j+1,i*27+j+1) for i in range(14) for j in range(26)])); d=Rb@np.array([1.,0,0]); c0=np.array(W(.225,.165,1.03)); R_,pin,A_=veste('paleto_sentado',P,lambda u,v:v>.755 or(v>.60 and abs(u)>.24) or(abs(u)<.088 and v<.31),.019,[-.17,.17],lambda u:tuple(c0+d*u-np.array([0,0,.10*max(0,abs(u)-.09)])),UV0,ra,quadros=75,vento=(0.,0.),massa_=.42,dobra=.9,solta=.0,seed=6,obst=ob,topo=.06)
    v,f,m,cs,uv,li,su=ra.b[-1]; cs=np.array([lin('#cbbb98')*(.72 if abs(abs(q[0])-.055)<.012 and q[1]<.32 else 1.) for q in A_]); ra.b[-1]=(v,f,'pano',cs,uv,li,.2)
    for z_ in(.42,.52): q=np.array(W(.225,.16,.985-z_)); 
paleto()
ml=Peca('mala'); MX,MY=1.62,.98; Rm=Rz(.35); wm=lambda x,y,z:np.array([MX,MY,F])+Rm@np.array([x,y,z])
bx(ml,wm(0,0,.215),(.62,.20,.42),'casca','#6b4a30',.030,Rm); [bx(ml,wm(s*.19,0,.215),(.034,.208,.428),'casca','#3d2a1c',.008,Rm) for s in(-1,1)]; bx(ml,wm(0,-.001,.30),(.622,.206,.006),'casca','#2b1d14',.002,Rm); [bx(ml,wm(s*.19,-.107,.30),(.044,.010,.050),'latao','#ffffff',.003,Rm) for s in(-1,1)]; tb(ml,curva([wm(-.08,0,.43),wm(-.07,0,.468),wm(0,0,.478),wm(.07,0,.468),wm(.08,0,.43)],5),.011,'casca','#3d2a1c',10); [bx(ml,wm(a*.30,b*.09,.40 if c else .03),(.05,.05,.05),'latao','#ffffff',.012,Rm) for a in(-1,1) for b in(-1,1) for c in(0,1)]
# ===== vitrine da direita: um vestido e uma camisa no ar, em fio de nylon
ves=arred([(-.10,0),(-.07,.10),(0,.13),(.07,.10),(.10,0),(.175,.03),(.19,.22),(.165,.40),(.36,1.14),(-.36,1.14),(-.165,.40),(-.19,.22),(-.175,.03)],raio=.02); R_=pendura('vestido',ves,(5.62,1.45,F+2.02),.16,'#d9d2c3',3,q=60,vento=(26.,(.3,.8,.1)),abre=lambda u,v:v>1.12 or(abs(u)<.099 and v<.135) or(abs(u)>.172 and .03<v<.215),h=.018)
R_=pendura('camisa',cam,(7.10,1.40,F+1.98),-.20,'#a99fbb',4,q=60,vento=(18.,(-.4,.8,.1)),h=.016)
for c,a in(((5.62,1.45),.16),((7.10,1.40),-.20)): [tb(ra,[(c[0]+s*.12*math.cos(a),c[1]+s*.12*math.sin(a),F+(2.02 if c[0]<6 else 1.98)),(c[0]+s*.12*math.cos(a),c[1]+s*.12*math.sin(a),F+2.88)],.0009,'casca','#d9d9d9',4,suja=0) for s in(-1,1)]
# ===== letreiro: latão escovado, 3 cm solto da parede, fita quente por trás; o resto é vazio
LT=svg('alfazema-77'); lt=Peca('letreiro'); hl=Peca('aceso_halo'); CX=4.28; pos=lambda cx,cz,y:(lambda u,w,d:(CX+cx+u,y-d,F+cz+w))
for cl,_,pol in LT['nome']: chapa(lt,pol,pos(-.18,3.23,-.036),.050,'latao','#ffffff',bisel=.0012); chapa(hl,pol,pos(-.18,3.23,-.028),0,'aceso_halo'); 
for q in np.linspace(-.78,.80,9): tb(lt,[(CX-.18+q,-.002,3.23+F),(CX-.18+q,-.04,3.23+F)],.0022,'cromo','#ffffff',5)
ad=Peca('adesivos')
for n_,cx_,cz_,m in(('ramo',-2.233,1.33,'vinil_lilas'),('porta',0,1.35,'vinil_branco')):
    for cl,_,pol in LT[n_]: chapa(ad,pol,pos(cx_,cz_,YV_-.0062-(.004 if n_=='porta' else 0)),0,m)
# chapinha esmaltada do número, com lasca no parafuso
nx_,nz_=3.52,2.28; bx(ad,(CX+nx_+.10,-.012,F+nz_),(.25,.007,.15),'esmalte','#ffffff',.0025); letra(ad,'1619',(0,0),.095,lambda u,w:(CX+nx_+.10+u,-.0163,F+nz_+w),'esmalte_branco','#ffffff','archivo-narrow-700-normal'); [parafuso(ad,(CX+nx_+.10+s*.108,-.0158,F+nz_),(0,-1,0),.005,'#7a5a44') for s in(-1,1)]
gr(ad,lambda u,v:(CX+2.233-.105+.21*u,.42+(.030*(1-abs(2*v-1))*0+(-.045+.09*v)),F+.012+.075*(1-abs(2*v-1))),2,8,'casca','#d9d4c8',suja=0); letra(ad,'linho não pede pressa',(0,0),.017,lambda u,w:(CX+2.233+u,.42-.0225-.0012+w*.5,F+.052+w*.86),'casca','#4a4036','josefin-sans-700-normal',larg=.18)
# ===== lavanda na calçada, no canteiro de cimento que ela mandou fazer
cn=Peca('canteiro'); a0,a1=1.05,3.05; zb=ch(1.05); zt=F-.02
for c,s in((((a0+a1)/2,-.40,0),(a1-a0,.06)),((a0+.03,-.20,0),(.06,.40)),((a1-.03,-.20,0),(.06,.40))): h_=zt-zb+.08; bx(cn,(c[0],c[1],zt-h_/2),(s[0],s[1],h_),'reboco','#a39e92',.010,suja=1.6)
gr(cn,lambda u,v:(a0+.05+(a1-a0-.1)*u,-.38+.37*v,zt-.045+.018*dn((u*14,v*4,2))+.02*math.sin(pi*v)),50,12,'cimento','#4a3a2c',suja=0)
pl=Peca('plantas'); rl=random.Random(5)
for k in range(11):
    x_=a0+.14+.172*k+rl.gauss(0,.02); y_=-.20+rl.gauss(0,.04); z_=zt-.035; H_=rl.uniform(.24,.38)
    for i in range(42): a=rl.uniform(0,6.28); q=rl.uniform(.05,.8); folha(pl,(x_+.02*math.cos(a),y_+.02*math.sin(a),z_),(math.cos(a)*q,math.sin(a)*q,1),H_*rl.uniform(.35,.75),.0045,.5,lin('#7c8a72')*rl.uniform(.6,1.15),rl.uniform(-1,1),5,'fita',.3)
    for i in range(rl.randint(9,16)):
        a=rl.uniform(0,6.28); q=rl.uniform(.03,.42); L_=H_*rl.uniform(1.0,1.5); P=[(x_,y_,z_),(x_+math.cos(a)*q*L_*.4,y_+math.sin(a)*q*L_*.4,z_+L_*.55),(x_+math.cos(a)*q*L_,y_+math.sin(a)*q*L_,z_+L_*.98)]; Q_=curva(P,6); tb(pl,Q_,.0012,'folha','#7d8a62',4,suja=0); c0=lin('#6f5f94')*rl.uniform(.7,1.25); seco=rl.random()<.2; c0=lin('#8a7a5c') if seco else c0
        for j in range(7): e=Q_[-1]-(Q_[-1]-Q_[-4])*(j/6.); w_=.0052*(1.15-.5*(1-j/6.)); tor(pl,[(-.0045,0),(-.0025,w_),(.0025,w_),(.0045,0)],e,(Q_[-1]-Q_[-3]),'folha',np.minimum(c0*(.8+.4*(j%2)),1),6,suja=0)
# ===== o que a pressa deixou: a sacola da encomenda na maçaneta, com bilhete, e a ponta do lenço presa na porta
sc=Peca('sacola',(xh,YV_-.07,F+1.20)); SX,SY,SZ=xh-.01,.045,F+.98; w2,d2,h2=.12,.045,.32; am_=lambda z:.0018*math.sin(z*11)
def sac(u,v): k=u*4; i=int(k)%4; f=k-int(k); c=[(-w2,-d2),(w2,-d2),(w2,d2),(-w2,d2)]; a,b=c[i],c[(i+1)%4]; x=a[0]+(b[0]-a[0])*f; y=a[1]+(b[1]-a[1])*f; if_=(i in(1,3)); y0=(1-.55*v)*y; x0=x*(1-.02*v)-(.018*math.sin(pi*f)*v*(1 if x>0 else -1) if if_ else 0); return (SX+x0+am_(v),SY+y0-.012,SZ-.30+h2*v+.003*dn((u*9,v*6,2)))
gr(sc,sac,48,20,'casca','#e4deea',suja=.4); gr(sc,lambda u,v:(SX-w2+2*w2*u,SY-d2-.012+2*d2*v,SZ-.30),4,2,'casca','#d9d2e2',suja=0)
for s in(-1,1): tb(sc,curva([(SX-.055,SY-.012+s*.018,SZ+.015),(SX-.045,SY+s*.012,SZ+.11),(xh-.008,YV_-.062+s*.006,F+1.193+.028),(SX+.045,SY+s*.012,SZ+.11),(SX+.055,SY-.012+s*.018,SZ+.015)],7),.0026,'casca','#7a6a42',6)
LG=open(UN+'../marca/logos/alfazema-77.svg').read(); pol=[[((float(a)-157.7)/315.4*.19,-(float(b)-46.3)/315.4*.19) for a,b in re.findall(r'(-?[\d.]+) (-?[\d.]+)',s_)] for d in re.findall(r' d="([^"]+)"',LG) for s_ in d.split('Z') if s_.strip()]
try: chapa(sc,pol,lambda u,w,d:(SX+u,SY-d2*(1-.55*.5)-.0165-.0,SZ-.14+w),0,'vinil_lilas')
except Exception as e: print('logo',e)
gr(sc,lambda u,v:(SX-.045+.10*u,SY-d2*.62-.022-.010*v*v,SZ-.075+.075*(1-v)+.0),6,6,'casca','#ece6cf',suja=0); [letra(sc,t,(0,0),.017,lambda u,w,k=k:(SX+.005+u,SY-d2*.62-.0245-.010*((k*.022+.018)/.075)**2,SZ-.018-k*.022+w),'casca','#2b2f5a','kalam-700-normal',larg=.085) for k,t in enumerate(('D. Cida, sua','encomenda!','bj, Bia'))]
le=Peca('lenco'); lm=arred([(-.09,0),(.09,0),(.13,.55),(-.11,.62)],raio=.01); V_,F_,nb=malha_molde(lm,.020); L0=np.array([3.722,YV_-.03,F+.62]); ini=[(L0[0]-.01-.35*v*.35+.0*u,L0[1]-.03-.60*v,L0[2]+u-.10*v) for u,v in V_]; pin=[i for i,(u,v) in enumerate(V_) if v<.012]
ch_='/tmp/pf/ft/lenco1.npy'
if os.path.exists(ch_): R_=np.load(ch_)
else: R_=simula(ini,F_,pin,[([(3.4,-.29,F),(5.0,-.29,F),(5.0,.3,F),(3.4,.3,F)],[(0,1,2,3)]),([(3.4,.17,F-.5),(5,.17,F-.5),(5,.17,F+2),(3.4,.17,F+2)],[(0,1,2,3)])],80,.12,.05,8,.004,True,.0,8); np.save(ch_,R_)
print('lenço',R_.min(0).round(2),R_.max(0).round(2)); e=ESC['pano']; cs=np.array([lin('#7a6a9c') if (v>.52 or abs(u)>.085+.03*v) else lin('#ddd6c8') if int(v/.07)%2 else lin('#b9aecb') for u,v in V_]); le.add(R_,F_,'pano',cs,[[(V_[k][0]/e,V_[k][1]/e) for k in f] for f in F_],True,0); TECIDOS.append(dict(nome='lenco',tipo='Camiseta e lençol no varal',preso='1 no caixilho da porta',corre=False,sai_na_mao=True,bate_em=['porta','caixilho']))
# ===== a parede como ela é: cano da massa, interfone velho, câmera, fio, dreno do ar
fe=Peca('ferragem'); tb(fe,[(.31,-.016,-3.25),(.31,-.016,-.36)],.0165,'casca','#9da1a0',14); [tb(fe,[(.285,-.002,q),(.292,-.038,q),(.31,-.042,q),(.328,-.038,q),(.335,-.002,q)],.0026,'zinco','#ffffff',5) for q in(-2.9,-2.0,-1.0)]; bx(fe,(.31,-.045,-.28),(.17,.09,.20),'casca','#a9aaa4',.008)
bx(fe,(8.02,-.018,F+1.42),(.095,.036,.17),'zinco','#c9c9c4',.005); [tor(fe,[(0,.0045),(.004,.0045),(.005,0)],(8.005+.03*(k%2),-.037,F+1.38+.026*(k//2)),(0,-1,0),'casca','#1a1a1a',10) for k in range(4)]; bx(fe,(8.02,-.0375,F+1.475),(.06,.002,.035),'casca','#22201e',.0005)
bx(fe,(7.62,-.05,F+3.05),(.05,.10,.05),'casca','#d6d5cf',.006); tor(fe,[(0,.030),(.11,.030),(.115,.026),(.118,0)],(7.62,-.10,F+3.02),V((-.35,-.8,-.45)),'casca','#d6d5cf',18)
for k in range(4): fio(fe,[(x,-.020-.007*k,1.62-.055*k+.03*math.sin(x*1.3+k)-.05*abs(math.sin(x*1.1+k*.7))) for x in np.arange(-.05,8.3,.42)],.0045+.001*(k%2),['#15161a','#1b1c20','#2a2b30','#d0cec4'][k],5)
fio(fe,[(.31,-.05,-.18),(.31,-.03,.5),(.33,-.02,1.52)],.006,'#17181a'); fio(fe,[(CX+.62,-.012,F+3.23),(CX+.72,-.010,F+3.36),(CX+.75,-.010,1.55)],.0035,'#c9c4b4')
# mato, folha da árvore do vizinho, bituca
mt=Peca('mato_e_folha'); rm=random.Random(9)
def tufo(x,y,n,h,s):
    for i in range(n): a=rm.uniform(0,6.28); folha(mt,(x+rm.gauss(0,.018),y+rm.gauss(0,.010),zchao(x,y)-.004),(math.cos(a)*.7,math.sin(a)*.7,1),h*rm.uniform(.4,1.2),rm.uniform(.003,.006),rm.uniform(.5,1.6),lin('#66793d')*rm.uniform(.5,1.15),rm.uniform(-1,1),5,'fita',.3)
for k,(x,y,n,h) in enumerate(((.06,-.03,26,.13),(.5,-.03,14,.08),(3.35,-.03,18,.09),(6.24,-.03,16,.10),(7.3,-.02,10,.06),(1.02,-2.03,14,.06),(2.55,-2.03,18,.07),(4.62,-2.03,12,.05),(6.9,-2.03,20,.08),(5.52,-.9,8,.04),(2.9,-.85,7,.03),(8.05,-.03,16,.09))): tufo(x,y,n,h,k)
for k in range(150):
    q=rm.random(); x,y=(rm.uniform(0,8.1),-2.24-abs(rm.gauss(0,.10))) if q<.45 else (rm.triangular(0,6,0),rm.uniform(-1.9,-.45)) if q<.7 else (rm.uniform(0,8.1),rm.uniform(-7.6,-2.6))
    if y>-.55 and 1.0<x<3.1: continue
    a=rm.uniform(0,6.28); l=rm.uniform(.035,.085); k0=len(mt.b); folha(mt,(0,0,0),(1,0,.05),l,l*rm.uniform(.45,.62),rm.uniform(0,.3),['#8a6a34','#6d4a28','#9a8238','#5f6a30'][k%4],rm.uniform(-.4,.4),7,'oval',rm.uniform(.03,.25)); v,*rs=mt.b[k0]; v=v@Rz(a).T+np.array([x,y,0]); v[:,2]+=zchao(x,y); dz=min(p_[2]-zchao(p_[0],p_[1]) for p_ in v[1::3]); v[:,2]-=dz-.0006; mt.b[k0]=(v,*rs)
for k in range(16): x,y=rm.uniform(.3,8),rm.uniform(-1.95,-.5); a=rm.uniform(0,3.14); z=zchao(x,y)+.0045; d=np.array([math.cos(a),math.sin(a),0]); tb(mt,[np.array([x,y,z]),np.array([x,y,z])+d*.013],.0038,'casca','#b9803c',7); tb(mt,[np.array([x,y,z])+d*.013,np.array([x,y,z])+d*rm.uniform(.020,.034)],.0037,'casca','#d9d6cc',7)
# ===== luz
for x,y,on in SP:
    if on: luz(f'trilho_{int(x*10)}',(x,y-.02,F+2.70),950,3500,(1,.92,.82),'SpotLight',.03,(x+(.12 if x<5 else .06),y+(.10 if x<5 else .42),F+.9),None,'foco da vitrine; os de trás já apagaram no timer',1.5)
luz('pendente',(4.55,2.7,F+1.80),700,2700,(1,.78,.54),'PointLight',.03,None,None,'esquecido aceso'); luz('rebatida',(4.1,1.9,F+2.75),900,3500,(1,.92,.82),'RectLight',.1,(4.1,1.9,F),[560,240],'luz que o piso claro devolve: na Unreal o Lumen faz, use só se faltar'); luz('halo',(4.10,-.06,F+3.23),110,2900,(1,.80,.54),'RectLight',.02,(4.10,.4,F+3.23),[178,30],'fita atrás do latão, virada para a parede')
solto('sacola',.6,'papel'); solto('mala',4.5,'couro'); solto('lenco',.08,'pano'); fim()
