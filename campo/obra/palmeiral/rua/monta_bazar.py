# Rua do Conjunto, porta baixada 1: Bazar Chega Quinta. Origem no meio da frente, no nível da porta; -Y para a rua, Z para cima. python3 monta_bazar.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ+'/../fileira',AQ+'/../frente']; from kit import *; from roupa import pregador; import hashlib
from mathutils import Matrix
AQ=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); r=random.Random(21); ESC.update(aco0=1,aco1=1); G=np.load(S+'alt_chaobz.npy').astype('f4'); h_,w_=G.shape; HZ=lambda x,y:float(G[int(np.clip(round(-y/4.2*(h_-1)),0,h_-1)),int(np.clip(round((x+3.9)/7.8*(w_-1)),0,w_-1))])
c=Peca('calcada'); xs=np.linspace(-3.9,3.9,w_); ys=np.linspace(0,-4.2,h_); vs=np.stack([np.repeat(xs,h_),np.tile(ys,w_),G.T.ravel()],-1); q=lambda i,j:i*h_+j; c.add(vs,[(q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)) for i in range(w_-1) for j in range(h_-1)],'chaobz','#ffffff',[[(a/(w_-1),1-b/(h_-1)) for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j))] for i in range(w_-1) for j in range(h_-1)],True,0)
E0=-3.5; H=Peca('parede_terreo'); VT=[(.85,6.15,0,2.68)]; parede(H,'bzt',E0,4.05,0,VT,cor_vao='#a89a7c',larg=7.); C=Peca('parede_cima'); VC=[(.9,2.3,.95,2.05),(4.2,5.6,.95,2.05)]; parede(C,'bzc',E0,3.0,4.06,VC,y=-.42,cor_vao='#a09c8e',larg=7.)
# o andar de cima avança 42 cm sobre a calçada: laje aparente, com forma de tábua por baixo
LJ=Peca('laje'); gr(LJ,lambda u,v:(E0+7*u,-.42*v,3.955+.004*(math.sin(v*3*2*pi)>.96)+.004*dn((u*20,v*2,1))),120,12,'cimento','#8d887c'); gr(LJ,lambda u,v:(E0+7*u,-.42-(.022 if 0<v<1 else 0)-.004*dn((u*30,v*3,2)),3.955+.13*v),160,4,'cimento','#99948a'); [tor(LJ,[(0,.013),(.06,.013),(.06,.010)],(x,-.43,3.99),(0,-1,-.5),'casca','#b3b0a4',10) for x in(-3.1,3.1)]
for s in(-1,1):   # laterais, para o prédio ter corpo enquanto a vizinha não chega
    gr(LJ,lambda u,v:(s*3.5,0+(-.0)+4.5*u,4.0*v-.05),20,20,'reboco','#a39c88'); gr(LJ,lambda u,v:(s*3.5,-.42+4.9*u,3.96+3.05*v),20,16,'reboco','#a3a091')
# ---------- porta de aço: lâmina meia-cana, amassada por quem passou
PS=.076
def folha(nome,k,x0,am):
    p=Peca(nome); W_,H_=2.56,2.62; nx,nz=128,int(H_/PS)*7; vs=[];uv=[]
    for i in range(nx+1):
        for j in range(nz+1):
            x,z=W_*i/nx,H_*j/nz; f=(z/PS)%1; y=-.0135*math.sin(pi*f)**.75+.004*(f<.10)+1.75*min(1,max(0,min(x,W_-x)-.05)/.16)*sum(a*math.exp(-((x-cx)/rx)**2-((z-cz)/rz)**2) for cx,cz,rx,rz,a in am)+.0035*dn((x*1.3,z*.5,k)); z2=z+.004*dn((x*2,0,int(z/PS)*3.1+k)); vs.append((x0+x,.150+y,z2+.012)); uv.append((i/nx,j/nz))
    g=lambda i,j:i*(nz+1)+j; F=[(g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)) for i in range(nx) for j in range(nz)]; p.add(vs,F,f'aco{k}','#ffffff',[[uv[t] for t in q] for q in F],True,0); zc='zinco'
    bx(p,(x0+W_/2,.138,.035),(W_-.01,.034,.066),'ferro','#4a5a54',.004); bx(p,(x0+W_/2,.118,.004),(W_-.02,.03,.012),'casca','#1d1c1a',.003)   # soleira da porta, com borracha comida
    xc=x0+W_/2; bx(p,(xc,.118,.98),(.13,.016,.10),'zinco','#a5a8a6',.004); tor(p,[(0,.017),(.010,.016),(.012,.010),(.006,0)],(xc,.110,.98),(0,-1,0),'cromo','#ffffff',24); bx(p,(xc,.1005,.98),(.003,.002,.014),'casca','#050505',.0003); [parafuso(p,(xc+a,.110,.98+b),(0,-1,0),.0045,'#8a8d8b') for a in(-.052,.052) for b in(-.036,.036)]
    for s in(-1,1): xa=x0+W_/2+s*.62; tb(p,curva([(xa-.075,.120,.055),(xa-.070,.060,.070),(xa-.045,.045,.078),(xa+.045,.045,.078),(xa+.070,.060,.070),(xa+.075,.120,.055)],5),.0075,'zinco','#b0b3b0',10)
    return p
folha('porta_aco_e',0,-2.63,((.35,.55,.30,.26,.034),(1.55,.42,.16,.14,.022),(2.25,1.35,.12,.30,.016),(.9,2.1,.5,.2,-.010))); folha('porta_aco_d',1,.07,((2.1,.62,.26,.30,.040),(1.0,.36,.13,.11,.024),(.5,1.5,.35,.15,-.012),(1.75,.95,.10,.10,.018)))
GU=Peca('guias')
for x,s in((-2.650,1),(2.650,-1)): bx(GU,(x,.150,1.32),(.006,.075,2.66),'zinco','#8f9290',.001); [bx(GU,(x+s*.022,.150+t*.036,1.32),(.046,.005,2.66),'zinco','#8f9290',.001) for t in(-1,1)]; [parafuso(GU,(x+s*.030,.1115,z),(0,-1,0),.006,'#6b5a4c') for z in(.25,1.0,1.75,2.45)]
bx(GU,(0,.150,1.32),(.13,.085,2.66),'ferro','#4f6a60',.003); bx(GU,(0,.104,.40),(.05,.012,.20),'zinco','#a5a8a6',.002); tor(GU,[(-.028,.0),(-.028,.012),(.028,.012),(.028,0)],(0,.092,.40),(0,0,1),'zinco','#b9bcb8',14)   # coluna que sai, e o pino dela
bx(GU,(0,.075,2.70),(5.32,.17,.055),'ferro','#5a4438',.003); gr(GU,lambda u,v:(-2.65+5.3*u,.30-.17*math.cos(pi*v),2.62+.02-.0+.19*math.sin(pi*v)),30,14,'zinco','#a5a8a6'); bx(GU,(0,.24,1.3),(5.5,.01,2.8),'casca','#0d0c0b',.001,suja=0)
# cadeado na argola do chão, soleira de granilite gasta
CD=Peca('cadeados'); so=[ -1.35-.62,1.35+.62]
for k_,x in enumerate((-1.97,1.97)): z=HZ(x,-.02); tor(CD,[(0,.0),(0,.032),(.004,.034),(.006,.030),(.006,0)],(x,.075,z+.004),(0,0,1),'zinco','#8f9290',22); tb(CD,[(x+.021*math.cos(a),.075,z+.012+.030*math.sin(a)+.012) for a in np.linspace(-.3,pi+.3,16)],.0045,'zinco','#8f9290',8); bx(CD,(x+.008,.055,z+.030),(.048,.020,.040),'zinco','#c2a55c' if k_ else '#9a9d9b',.006,Ry(.25-.5*k_)); tb(CD,curva([(x-.010,.057,z+.046),(x-.010,.062,z+.068),(x+.008,.066,z+.078),(x+.024,.062,z+.066),(x+.024,.057,z+.046)],5),.0040,'cromo','#ffffff',8)
gr(H,lambda u,v:(-2.65+5.3*u,.20-.24*v,.0040+.003*dn((u*30,v*3,3))-.010*math.exp(-((u-.25)/.09)**2)*v-.009*math.exp(-((u-.76)/.10)**2)*v-(.020 if v>.99 else 0)),140,10,'cimento','#b5afa0',suja=.6)
# ---------- a lona da Marca, presa em requadro de ferro com mão-francesa, e o refletor que ficou
ES=Peca('estrutura_letreiro'); zl=3.30; [bx(ES,(0,-.045,z),(5.34,.03,.03),'ferro','#4a3a30',.002) for z in(2.80,zl,3.80)]; [bx(ES,(x,-.045,zl),(.03,.03,1.03),'ferro','#4a3a30',.002) for x in(-2.65,-1.32,0,1.32,2.65)]; [(bx(ES,(x,-.018,z),(.07,.036,.07),'ferro','#4a3a30',.002),[parafuso(ES,(x+a,-.037,z+b),(0,-1,0),.006,'#7a4a30') for a in(-.024,.024) for b in(-.024,.024)]) for x in(-2.4,0,2.4) for z in(2.80,3.80)]
a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=AQ+'/../../../marca/rua-do-conjunto/rua_do_conjunto.gltf',import_pack_images=False); nv=[o for o in bpy.data.objects if o not in a]; LO=None
for o in nv:
    if o.type=='MESH' and o.name=='rc_bazar': LO=o; o.parent=None; o.matrix_world=Matrix.Translation((0,-.064,zl))
    else: bpy.data.objects.remove(o)
AC=Peca('aceso'); FI=Peca('fios')
for x in(-1.35,1.45): tb(ES,curva([(x,-.03,3.86),(x,-.20,3.915),(x,-.40,3.90)] if 0 else [(x,-.045,3.82),(x,-.22,3.86),(x,-.50,3.84),(x,-.62,3.78)],6),.011,'ferro','#2b2e30',10); tor(ES,[(0,.018),(.02,.05),(.075,.085),(.080,.085),(.076,.078)],(x,-.63,3.79),(0,.55,-.8),'casca','#2f3a36',28); tor(AC,[(.03,0),(.03,.030),(.055,.034),(.070,.020),(.074,0)],(x,-.63,3.79),(0,.55,-.8),'aceso_b' if x<0 else 'casca','#c9c5b8',20,suja=0)
# ---------- em cima: a casa do dono
J=Peca('janelas'); vd=Peca('vidros'); QF=Peca('quartos'); D0=0
def jan(x,w,z,h,cor,ab,cort,a): k1,k2,k3=len(J.b),len(vd.b),len(QF.b); janela(J,vd,x,w,z,h,cor,ab); fundo(QF,x,x+w,z,z+h,cort,ab=a,n=8); [p.b.__setitem__(i,(p.b[i][0]+np.array([0,-.42,0]),)+p.b[i][1:]) for p,k in((J,k1),(vd,k2),(QF,k3)) for i in range(k,len(p.b))]; peitoril(C,x,w,z,-.42)
jan(E0+.9,1.4,5.01,1.10,'#b9b9b2',(1,),'#8a5a4a',.35); jan(E0+4.2,1.4,5.01,1.10,'#b9b9b2',(),'#7d8a70',.10)
# ar-condicionado de janela velho num suporte, com o pingo que mancha
AR=Peca('ar'); x,y,z=3.02,-.66,5.30; bx(AR,(x,y,z),(.62,.44,.40),'casca','#b0aa98',.012); [bx(AR,(x+a,y,z-.215),(.03,.52,.03),'ferro','#6d4a38',.002) for a in(-.24,.24)]; [barra(AR,(0,0,0),(0,0,0),.0,.0,'ferro','#000') for _ in()]; [tb(AR,[(x+a,-.43,z-.42),(x+a,-.86,z-.225)],.009,'ferro','#6d4a38',8) for a in(-.24,.24)]
[bx(AR,(x-.02+.0,y-.222,z-.15+.022*i),(.50,.006,.008),'casca','#8f8a7a',.001,Rx(.5)) for i in range(14)]; [bx(AR,(x+s*.312,y+.06,z-.10+.03*i),(.004,.20,.012),'casca','#1d1c1a',.0005) for i in range(8) for s in(-1,1)]; tb(AR,curva([(x+.25,y+.18,z-.20),(x+.25,-.47,z-.40),(x+.26,-.445,z-.9),(x+.26,-.445,4.25),(x+.28,-.45,4.10)],7),.007,'casca','#a9a89c',8)
# varal de janela com o estoque: tapete batido no sol; bacia pendurada que mede a altura do pé-direito
VR=Peca('ferragens_cima'); xa,xb=-1.02,.52; yv,zv=-1.00,5.90; [(tb(VR,[(x,-.424,zv),(x,yv-.05,zv)],.011,'ferro','#5d6a68',9),tb(VR,[(x,-.424,zv-.40),(x,yv+.10,zv-.01)],.008,'ferro','#5d6a68',8),bx(VR,(x,-.428,zv-.20),(.035,.008,.48),'ferro','#5d6a68',.001)) for x in(xa,xb)]; tb(VR,[(xa-.05,yv,zv),(xb+.05,yv,zv)],.013,'zinco','#b9bcb8',12); TEC={}
for k_,(xc,l,cor,m) in enumerate(((-.62,.62,'a','felpa_b'),(.16,.58,'c','felpa_c'))):   # dobrado por cima do cano
    nu,nv_=40,86; H2=1.36; f_=.44+.06*k_; ini=[]
    for i in range(nu+1):
        for j in range(nv_+1): s=H2*(j/nv_-f_); th=max(-pi/2,min(pi/2,s/.022)); ini.append((xc+l*(i/nu-.5),yv-.022*math.sin(th)-(.012*math.sin(i*.6+k_)*min(1,abs(s)*3)),zv+.022*math.cos(th)-max(0,abs(s)-.0345)))
    pin=[i*(nv_+1)+j for i in range(nu+1) for j in range(nv_+1) if abs(H2*(j/nv_-f_))<.05]; ch=S+f'q_tapete{k_}'+hashlib.md5(repr(np.round(ini,3).tolist()).encode()).hexdigest()[:8]+'.npy'
    if os.path.exists(ch): q_=np.load(ch)
    else: q_=simula(ini,gradef(nu,nv_) if 'gradef' in globals() else [(i*(nv_+1)+j,(i+1)*(nv_+1)+j,(i+1)*(nv_+1)+j+1,i*(nv_+1)+j+1) for i in range(nu) for j in range(nv_)],pin,(),70,.8,2.5); np.save(ch,q_)
    fs=[(i*(nv_+1)+j,(i+1)*(nv_+1)+j,(i+1)*(nv_+1)+j+1,i*(nv_+1)+j+1) for i in range(nu) for j in range(nv_)]; t=Peca(f'tapete_{k_+1}'); t.add(q_,fs,m,'#ffffff',[[(a_/nu*1.0,1-b_/nv_) for a_,b_ in((i,j),(i+1,j),(i+1,j+1),(i,j+1))] for i in range(nu) for j in range(nv_)],True,0); t.pin=np.array([1. if abs(H2*(j/nv_-f_))<.03 else max(0,1-(abs(H2*(j/nv_-f_))-.03)/.03) for i in range(nu+1) for j in range(nv_+1)]); TEC[f'tapete_{k_+1}']=dict(tipo='toalha',preso=[[xc-l/2,yv,zv],[xc+l/2,yv,zv]],peso_kg=1.1)
BC=Peca('bacias'); 
for x,y,z,R0,cor,inc in((-2.20,-.30,3.955,.235,'#b0452a',0),(-2.20,-.30,3.80,.19,'#4f6f8f',1),(-2.20,-.30,3.67,.15,'#8f9a5a',2)): pass
bcx=2.98; tb(BC,[(bcx,-.21,3.955),(bcx,-.21,3.80)],.0025,'pano','#b9ad90',5)
for k_,(R0,cor) in enumerate(((.25,'#a8452f'),(.205,'#4f6f8f'),(.165,'#a5984a'))): z=3.42-.14*k_*0-.36*k_; Rb=Rx(1.30+.08*k_)@Ry(.1*k_); k0=len(BC.b); tor(BC,[(0,0),(0,R0*.70),(.008,R0*.74),(.105,R0*.97),(.110,R0*1.05),(.116,R0*1.05),(.114,R0*.95),(.014,R0*.71),(.010,0)],(0,0,0),(0,0,1),'casca',cor,52); v,*rs=BC.b[k0]; BC.b[k0]=(v@Rb.T+np.array([bcx,-.17-.02*k_,z]),*rs); tb(BC,[(bcx,-.21,z+R0+.36 if k_ else 3.80),(bcx,-.20,z+R0*1.0)],.0025,'pano','#b9ad90',5)
# caderno do que chega quinta, no barbante, com a caneta
CA=Peca('caderno'); x,z=-2.93,1.36; parafuso(CA,(x,-.005,z+.26),(0,-1,0),.0045,'#6b5a4c'); [tb(CA,[(x,-.010,z+.255),(x+s*.055,-.016,z+.135)],.0011,'pano','#c9c2ae',4) for s in(-1,1)]; bx(CA,(x,-.016,z),(.165,.010,.24),'casca','#c9c3b0',.002,Ry(.03)); bx(CA,(x,-.0225,z+.004),(.160,.0016,.228),'casca','#d6d0bc',.0005,Ry(.05)); [tb(CA,[(x-.068+.0091*i,-.012-.008*math.sin(a),z+.118+.006*math.cos(a)) for a in np.linspace(0,2*pi,9)[:-1]],.0008,'zinco','#ffffff',3,True) for i in range(16)]
[letra(CA,t,(0,0),tm,lambda u,w:(x+u+.05*(dz+w),-.0238,z+dz+w-.05*u),'casca',cor,'caveat-brush-400-normal',larg=.145) for t,tm,dz,cor in(('CHEGA QUINTA:',.026,.092,'#8a2a22'),('ralo do 14',.022,.058,'#23324a'),('2 lâmp. D. Zulmira',.022,.030,'#23324a'),('borracha da panela',.022,.002,'#23324a'),('esmalte p/ Nair',.022,-.026,'#23324a'),('prego 17x21 (de novo)',.020,-.054,'#23324a'),('balança? perguntar',.020,-.080,'#23324a'))]; tb(CA,curva([(x+.055,-.018,z+.118),(x+.12,-.02,z+.02),(x+.105,-.02,z-.12)],5),.0009,'pano','#c9c2ae',4); tb(CA,[(x+.105,-.018,z-.10),(x+.112,-.016,z-.235)],.0038,'casca','#2a4a7a',8)
# padrão de luz, tomada de ar, hidrômetro na parede, calha, cano
RL=Peca('padrao'); BE0=CS.BE; CS.BE=3.95; CS.relogio(RL,vd,3.02,1.52,'31976'); CS.BE=BE0; fio(FI,[(-3.05,-.012,2.62),(-3.05,-.016,2.9),(-2.72,-.03,3.2)],.004); GT=Peca('grelha'); bx(GT,(-2.93,-.004,2.52),(.30,.008,.22),'zinco','#9a9d9b',.002); [bx(GT,(-2.93,-.012,2.44+.022*i),(.26,.012,.010),'zinco','#8a8d8b',.001,Rx(.6)) for i in range(8)]
tl=Peca('telhado'); telha(tl,E0-.03,3.53,(-.86,6.98),(1.4,6.98+2.26*math.tan(math.radians(17))),'#a88672',21,((1,6),(2,19),(1,27))); ripas(tl,E0,3.5,(-.84,6.975),(1.4,6.975+2.24*math.tan(math.radians(17))),'#8f8468'); bx(tl,(0,-.815,6.925),(7.02,.022,.13),'oleo','#7d8a82',.003); bx(tl,(0,-.345,7.05),(7.,.145,.12),'cimento','#99948a',.004)
CL=Peca('calha'); [gr(CL,lambda u,v:(E0+7*u,-.93-R_*math.cos(pi*v),6.93-.03*u-R_*math.sin(pi*v)),90,10,'zinco','#a9acaa',suja=.6) for R_ in(.06,.057)]; x=3.40; P_=curva([(x,-.93,6.85),(x,-.93,6.72),(x,-.62,6.42),(x,-.475,6.25)],5)+[(x,-.475,z) for z in np.linspace(6.0,4.05,14)]+[(x,-.44,3.90),(x,-.20,3.72),(x,-.055,3.55)]+[(x,-.055,z) for z in np.linspace(3.3,.20,20)]+[(x,-.075,.13),(x,-.16,.085)]; tb(CL,P_,.038,'zinco','#9fa29f',16,suja=.8); [tb(CL,[(x-.055,0,h),(x-.040,-.05,h),(x,-.097,h),(x+.040,-.05,h),(x+.055,0,h)],.004,'zinco','#8f9290',5) for h in(.8,1.9,3.0)]
# ---------- a tralha da rua: banco do dono, engradado virado mesa, vaso em balde de tinta, vassoura, papelão para o caminhão de quinta
TR=Peca('tralha'); PLN=Peca('plantas'); x,y=-2.94,-.34; z=HZ(x,y); zz=lata(PLN,(x,y,z),.15,.30,'#c9c3b0',31,'#3f6f8a'); espada(PLN,(x,y),zz,13,.62,5); x,y=3.05,-.34; z=HZ(x,y); zz=vaso(PLN,(x,y,z),.15,.24,'#b08a72'); jiboia(PLN,(x,y),zz,[[(x,y,zz),(x+a,y-.12*b,zz+.10),(x+a*1.8,y-.18*b,zz-.04),(x+a*2.0,y-.19*b,zz-.17)] for a,b in((-.10,1),(.08,1.1),(-.03,1.4),(-.14,.4),(.11,.3))],8)
def engradado(x,y,rt,cor,sd):
    z=max(HZ(x+a,y+b) for a in(-.18,.18) for b in(-.14,.14)); Ra=Rz(rt); W=lambda a,b,c_:np.array([x,y,z])+Ra@np.array([a,b,c_]); [bx(TR,W(sx*.20,sy*.15,.14),(.022,.022,.28),'casca',cor,.003,Ra) for sx in(-1,1) for sy in(-1,1)]
    for h in(.03,.10,.17,.25): [bx(TR,W(0,s*.155,h),(.40,.010,.034),'casca',cor,.003,Ra) for s in(-1,1)]; [bx(TR,W(s*.205,0,h),(.010,.30,.034),'casca',cor,.003,Ra) for s in(-1,1)]
    [bx(TR,W(a,0,.272),(.012,.30,.014),'casca',cor,.002,Ra) for a in np.linspace(-.18,.18,9)]; [bx(TR,W(0,b,.272),(.40,.012,.014),'casca',cor,.002,Ra) for b in np.linspace(-.13,.13,6)]; return z+.279,W
zt,W=engradado(-2.30,-.36,.12,'#a8452f',1); bx(TR,(-2.30,-.36,zt+.022),(.38,.28,.040),'pano','#6d7a5a',.014,Rz(.2)); zt,W=engradado(-1.72,-.40,-.25,'#3f5f8a',2); tor(TR,[(0,0),(0,.030),(.004,.034),(.066,.040),(.068,.038),(.008,.031),(.006,0)],(-1.76,-.42,zt),(0,0,1),'vidro','#ffffff',26,suja=0); tor(TR,[(0,.030),(.018,.032),(.018,0)],(-1.76,-.42,zt+.007),(0,0,1),'casca','#2a1a12',24)
q0=random.Random(9); x,y=2.28,-.12; [bx(TR,(x+q0.gauss(0,.012),y-.020-.0085*k_,HZ(x,y-.05)+.40+q0.gauss(0,.01)),(.62+q0.uniform(-.08,.06),.005,.80+q0.uniform(-.12,.05)),'casca',lin('#a5855c')*q0.uniform(.75,1.1),.001,Rx(-.07-.004*k_)@Ry(q0.gauss(0,.02))) for k_ in range(7)]; [tb(TR,[(x-.32,y-.095,HZ(x,y)+h),(x+.32,y-.100,HZ(x,y)+h)],.0022,'pano','#c9c2ae',5) for h in(.26,.58)]
a_,b_=np.array([-3.33,-.20,HZ(-3.3,-.2)+.17]),np.array([-3.38,-.035,1.42]); tb(TR,[a_,b_],.0115,'madeira','#a5916f',10); bx(TR,a_-np.array([0,0,.01]),(.28,.05,.05),'casca','#3f6f5a',.008,Rx(-.1)); [tb(TR,[a_+np.array([u,w,-.03]),a_+np.array([u*1.1+q0.gauss(0,.004),w*1.5-.01,-.158+q0.random()*.01])],.0011,'casca','#8a9a4a',3) for u in np.linspace(-.13,.13,40) for w in(-.016,0,.016)]
for a,b,n,h,sd in((-3.45,-.03,14,.12,1),(3.46,-.06,16,.14,2),(-2.6,-2.43,9,.07,3),(.9,-2.44,12,.08,4),(3.1,-2.45,10,.08,5),(-.55,-.80,5,.04,6)): capim(PLN,(a,b,HZ(a,b)),n,h,sd,'#7f8a4a')
AN=Peca('antena'); x=-2.6; tb(AN,[(x,.35,7.35),(x,.35,9.1)],.016,'zinco','#a9acaa',10); [tb(AN,[(x-l/2,.35-.0+d_*.0+.0,8.95-.0),(x+l/2,.35,8.95)],.005,'zinco','#a9acaa',6) for l,d_ in()]; tb(AN,[(x,-.25,8.95),(x,1.05,8.95)],.009,'zinco','#a9acaa',8); [tb(AN,[(x-(.42-.025*i),-.22+.11*i,8.95),(x+(.42-.025*i),-.22+.11*i,8.95)],.0045,'zinco','#a9acaa',6) for i in range(11)]
a=np.array([-3.2,-.50,6.35]); tor(FI,[(-.03,.012),(-.028,.028),(-.010,.028),(-.005,.017),(.005,.017),(.010,.028),(.028,.028),(.03,.012)],a,(0,0,1),'casca','#5d2a20',18); tb(FI,[(a[0],-.42,a[2]),tuple(a)],.007,'ferro','#5d6a68',8); multiplex(FI,a,np.array([-7.5,-4.6,7.6]),.22); tb(FI,curva([a,(a[0]+.03,-.44,6.2),(a[0]+.03,-.432,4.2),(a[0]+.04,-.40,3.94)],5),.007,'casca','#17181a',7)
SA=Peca('saia_calcada'); [gr(SA,lambda u,v:(s*(3.895+.01*v),-4.2*u,HZ(s*3.88,-4.2*u)-.22*v),120,2,'cimento','#8d887c',suja=.5) for s in(-1,1)]
VZ=Peca('chao_de_foto'); gr(VZ,lambda u,v:(-14+28*u,-4.18-12*v,HZ(0,-4.1)-.004),6,6,'cimento','#55524b',suja=0); [gr(VZ,lambda u,v:(a_+(b_-a_)*u,-4.2*v,-.03-.10*v),6,6,'cimento','#8d877a',suja=0) for a_,b_ in((-14,-3.89),(3.89,14))]
bpy.context.scene.frame_set(1)
for p in TODAS:
    if not p.b: continue
    o=fecha(p)
    if hasattr(p,'pin'): c=o.data.color_attributes['uso']; c.data.foreach_set('color',np.c_[p.pin,0*p.pin,0*p.pin,0*p.pin+1].ravel())
for m in bpy.data.materials:
    if m.name.startswith('M_pf_felpa'): T=m.node_tree; b=T.nodes['Principled BSDF']; i=next(n for n in T.nodes if n.type=='TEX_IMAGE' and n.image.filepath.endswith('_cor.jpg')); T.links.new(i.outputs[0],b.inputs['Base Color']); [T.nodes.remove(n) for n in list(T.nodes) if n.type in('MIX','VERTEX_COLOR')]
json.dump(TEC,open(S+'tecidos_bz.json','w')); t=0
for o in bpy.data.objects:
    if o.type=='MESH': o.data.calc_loop_triangles(); t+=len(o.data.loop_triangles)
print('TOTAL',t); bpy.ops.wm.save_as_mainfile(filepath='/tmp/pf/bazar.blend')
