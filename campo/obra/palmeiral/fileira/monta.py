# Fileira da casa dele, trecho 1: casas 15 (pedreiro), 16 (manicure) e 17 (motoboy). Mesma régua da frente do sobrado 14: a 15 começa em x 3,625. python3 monta.py
from kit import *; import hashlib; sys.path.append(AF+'/../frente'); from roupa import pregador
bpy.ops.wm.read_factory_settings(use_empty=True); E=dict((k,3.625+3.7*(k-15)) for k in(15,16,17)); L=3.7; r=random.Random(151617); GC={k:np.load(S+f'alt_chao{k}.npy').astype('f4') for k in E}; TEC={}
def HZ(x,y): k=min(17,max(15,15+int((x-3.625)//3.7))); G=GC[k]; h,w=G.shape; return float(G[int(np.clip(round(-y/6.6*(h-1)),0,h-1)),int(np.clip(round((x-E[k])/3.7*(w-1)),0,w-1))])
def cai(nome,ini,fs,pin,obst=(),quadros=70,massa_=.3,dobra=.3,**k):   # simula uma vez e guarda
    ch=S+'q_'+nome+hashlib.md5(repr((np.round(ini,3).tolist(),sorted(pin),quadros,massa_,dobra,len(obst))).encode()).hexdigest()[:8]+'.npy'
    if os.path.exists(ch): return np.load(ch)
    q=simula(ini,fs,pin,obst,quadros,massa_,dobra,**k); np.save(ch,q); print('caiu',nome,flush=True); return q
gradef=lambda nu,nv:[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
for k in E:   # chão
    G=GC[k]; h,w=G.shape; c=Peca(f'chao_{k}'); xs=np.linspace(E[k],E[k]+L,w); ys=np.linspace(0,6.6,h); vs=np.stack([np.repeat(xs,h),-np.tile(ys,w),G.T.ravel()],-1); q=lambda i,j:i*h+j; c.add(vs,[(q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)) for i in range(w-1) for j in range(h-1)],f'chao{k}','#ffffff',[[(a/(w-1),1-b/(h-1)) for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j))] for i in range(w-1) for j in range(h-1)],True,0)
G=np.load(S+'alt_chao14.npy').astype('f4'); h,w=G.shape; c=Peca('chao_14'); xs=np.linspace(-1,3.625,w); ys=np.linspace(0,6.6,h); vs=np.stack([np.repeat(xs,h),-np.tile(ys,w),G.T.ravel()],-1); q=lambda i,j:i*h+j; c.add(vs,[(q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)) for i in range(w-1) for j in range(h-1)],'chao14','#ffffff',[[(a/(w-1),1-b/(h-1)) for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j))] for i in range(w-1) for j in range(h-1)],True,0)
rel=Peca('relogios'); vd=Peca('vidros')
def degrau(p,x,l,cor,h=.10,f=.32): gr(p,lambda u,v:(x-.10+(l+.20)*u,)+(lambda q:(q[0]*(1+.012*dn((u*9,q[1]*20,x))),q[1]-(.008*math.exp(-((u-.5)/.22)**2) if v>.25 else 0)+.0025*dn((u*7,q[0]*9,x))))([(0,-.03),(0,h-.004),(-.02,h),(-f+.02,h-.003),(-f,h-.014),(-f,-.04)][int(round(v*5))]),40,5,'cimento',cor); [gr(p,lambda u,v:(x+s_,-f*u,-.04+(h+.036)*v),5,3,'cimento',cor) for s_ in(-.10,l+.10)]
def lampada(p,al,x,z,y=-.10): tor(al,[(0,.013),(.012,.015),(.030,.027),(.052,.031),(.072,.026),(.084,.012),(.087,0)],(x,y,z),(0,0,-1),'aceso_b','#ffffff',22,suja=0); tor(p,[(0,.018),(.006,.021),(.045,.022),(.048,.016)],(x,y,z+.046),(0,0,-1),'casca','#1a1a1c',20)
AC=Peca('aceso')
# ============================================================ 15: a casa do pedreiro, que nunca fica pronta
e=E[15]; H=Peca('casa_15'); parede(H,'15t',e,2.75,0,[(.45,1.25,0,2.20),(2.25,3.25,1.02,2.06)]); testa_laje(H,e,e+L,'#8f8a7e',15)
peitoril(H,e+2.25,1.0,1.02); degrau(H,e+.45,.80,'#97928a')
P15=Peca('porta_15'); [bx(P15,(e+.85+s*.385,.07,1.15),(.03,.10,2.10),'madeira','#8a6b4c',.003) for s in(-1,1)]; bx(P15,(e+.85,.07,2.185),(.80,.10,.03),'madeira','#8a6b4c',.003); bx(P15,(e+.85,.075,1.135),(.738,.032,2.06),'madeira','#a5825c',.003)   # porta lisa crua, com o preço ainda escrito a lápis e trava de cadeado
letra(P15,'S15 - 80',(0,0),.055,lambda u,w:(e+.72+u*.98+w*.10,.0585,1.62+w-u*.10),'casca','#4a3a30','caveat-brush-400-normal'); bx(P15,(e+1.16,.056,1.10),(.036,.006,.19),'cromo','#ffffff',.002); tb(P15,curva([(e+1.16,.055,1.13),(e+1.16,.012,1.13),(e+1.14,.006,1.13),(e+1.05,.008,1.128)],5),.0085,'cromo','#ffffff',10)
for z in(.35,1.05,1.75): tb(P15,[(e+.478,.052,z-.045),(e+.478,.052,z+.045)],.008,'zinco','#b9b9b6',10)
J=Peca('janelas'); janela(J,vd,e+2.25,1.0,1.02,1.04,'#8f9794',(2,)); QF=Peca('quartos'); fundo(QF,e+2.25,e+3.25,1.02,2.06,'#8c8468',ab=.55); 
for k_,(x0,x1) in enumerate(((2.13,2.62),(2.70,3.36))):   # grade de vergalhão, que ele soldou do que sobrou
    pass
for i in range(9): x=e+2.20+i*.1375; tb(H,[(x,-.042,.99),(x,-.042,2.10)],.0052,'ferro','#6d3f28',7)
for z in(1.09,1.56,2.02): tb(H,[(e+2.16,-.048,z),(e+3.34,-.048,z)],.0052,'ferro','#6d3f28',7); [tb(H,[(e+x,-.048,z),(e+x,.004,z)],.0052,'ferro','#6d3f28',6) for x in(2.17,3.33)]
T15=Peca('casa_15_cima'); vj=(.85,2.35,3.86,5.02)   # tijolo à mostra: fiada, cinta, verga, vão que espera janela
parede_bloco(T15,(e+.18,.055),(e+L-.18,.055),2.845,lambda u:2.60,17,lambda u,z:vj[0]-.18<u<vj[1]-.18 and vj[2]-.02<z<vj[3]+.10)
q0=random.Random(8); mn=.012
for i,b_ in enumerate(T15.b):
    if b_[2]=='tijolo': v,f,m,c,*rs=b_; k=q0.random(); T15.b[i]=(v+np.array([0,q0.gauss(0,.0035),0]),f,m,np.clip(np.asarray(c)*lin('#c4b0a3')*(q0.uniform(.60,1.) if k>.16 else .40)*np.array([1,q0.uniform(.92,1.12),q0.uniform(.85,1.2)]),0,1),*rs)
for k_ in range(44):   # massa que vazou e escorreu
    xq,zq=q0.uniform(.3,3.4),2.845+.202*q0.randint(1,12)-.004; w_=q0.uniform(.03,.11); h_=q0.uniform(.02,.10)
    if vj[0]-.1<xq<vj[1]+.1 and vj[2]-.05<zq<vj[3]+.15: continue
    gr(T15,lambda u,v:(e+xq+(u-.5)*w_*(1-.6*v)+.004*dn((v*4,k_,1)),.008-.006*math.sin(pi*u)*math.sin(pi*min(1,v+.25))-.002*dn((u*4,v*4,k_)),zq-h_*v),8,8,'cimento',lin('#b5b0a4')*q0.uniform(.75,1.05))
for x in(.09,L-.09): bx(T15,(e+x,.05,4.16),(.18,.13,2.68),'cimento','#8b867a',.01); [tb(T15,curva([(e+x+a,.05+b,5.45),(e+x+a*1.1,.05+b,5.72),(e+x+a*1.6+.02*c,.05+b*1.3,5.96+.05*c)],4),.0055,'ferro','#7a4426',7) for a,b,c in((-.05,-.035,.4),(.05,-.035,1.),(-.05,.035,-.5),(.05,.035,.2))]
bx(T15,(e+(vj[0]+vj[1])/2,.05,5.09),(1.9,.12,.13),'cimento','#8f8a7e',.008); bx(T15,(e+L/2,.05,5.49),(L-.01,.14,.10),'cimento','#8b867a',.01)
MD=Peca('madeirite')   # vão fechado com madeirite rosa, sarrafo em X, e uma fresta com lona
bx(MD,(e+1.32,-.012,4.42),(1.12,.012,1.24),'madeira','#c79c92',.001,Ry(.012)); bx(MD,(e+2.14,-.004,4.40),(.50,.012,1.20),'madeira','#d6ab98',.001,Ry(-.02)); [barra(MD,(e+a,-.030,b),(e+c,-.030,d),.06,.022,'madeira',k,.002) for a,b,c,d,k in((.72,4.05,2.46,4.12,'#b39a74'),(.70,4.80,2.44,4.74,'#a5895f'))]; [parafuso(MD,(e+a,-.0415,z),(0,-1,0),.004,'#5a4a40') for a in(.80,1.6,2.05,2.38) for z in(4.075+.012*(a-1),4.775)]
letra(MD,'NÃO É AQUI A OBRA',(0,0),.15,lambda u,w:(e+1.32+u*.98,-.0186,4.46+w+.012*dn((u*5,w*4,2))),'casca','#cfcabb','caveat-brush-400-normal',gasto=.80,s=3,passo=.02,larg=1.02)
on=Peca('telhado_15'); ondulada(on,e+.03,e+L-.03,(-.34,5.60),(1.2,5.86),'#a5a296',15); [bloco(on,(e+x,y,z),Rz(a),lin('#b58a72')*k,True) for x,y,z,a,k in((.55,.12,5.80,.2,.8),(1.7,.02,5.775,-.35,1.),(2.95,.15,5.80,.1,.7))]
# o que ele deixou na frente
PT=Peca('patio_15'); 
for x,h,s in((.12,1.32,1),(3.58,1.05,2)): bx(PT,(e+x,YM,h/2-.08),(.19,.19,h+.16),'cimento','#928d81',.008); [tb(PT,[(e+x+a,YM+b,h-.01),(e+x+a*1.05,YM+b*1.05,h+.28+.07*c),(e+x+a*1.3+.03*c,YM+b,h+.42+.09*c)],.005,'ferro','#7a4426',7) for a,b,c in((-.055,-.055,.2),(.055,-.055,1.),(-.055,.055,-.6),(.055,.055,.5))]
parede_bloco(PT,(e+2.52,YM),(e+3.48,YM),HZ(e+3.,YM)-.01,lambda u:.62+.42*(u>.42)+.21*(u>.68),5); parede_bloco(PT,(e+.23,YM),(e+.62,YM),HZ(e+.4,YM)-.01,lambda u:.42-.2*(u>.2),6)
A_,B_=np.array([e+.215,YM,.92]),np.array([e+2.56,YM-.05,.88]); n=74   # corrente no lugar do portão
for i in range(n): t=(i+.5)/n; c=A_+(B_-A_)*t; c[2]-=.34*4*t*(1-t); d=(B_-A_)+np.array([0,0,-.34*4*(1-2*t)]); d/=np.linalg.norm(d); u_=np.array([0,1.,0]) if i%2 else np.cross(d,(0,1,0)); tb(PT,[c+d*.0215*math.cos(q)+u_*.0105*math.sin(q) for q in np.linspace(0,2*pi,13)[:-1]],.0033,'zinco','#c5c5c2',6,True)
tb(PT,[(e+2.565,YM+.03,.90),(e+2.565,YM-.07,.89)],.006,'ferro','#7a4426',7)
c=(A_+B_)/2; bx(PT,(c[0],c[1]-.004,.40),(.34,.004,.20),'madeira','#c9b48c',.0005,Ry(.05)); letra(PT,'cuidado massa fresca',(0,0),.040,lambda u,w:(c[0]+u-.05*w,c[1]-.0066,.40+w-.05*u),'casca','#7a2b22','caveat-brush-400-normal',gasto=.8,s=2,larg=.30); [tb(PT,[(c[0]+s*.14,c[1]-.004,.485-.007*s),(c[0]+s*.14,c[1],.565)],.0012,'zinco','#ffffff',4) for s in(-1,1)]
# areia no canto: monte com escorregamento e a pá fincada
ax,ay=e+3.10,-2.02; AR=Peca('areia'); hz=lambda x,y:(lambda d:.44*max(0,1-d)**.9*(1+.12*dn((x*5,y*5,1)))+.012*dn((x*18,y*18,2))*max(0,1-d*.8)-.015*(d>.99)+.004)(math.hypot((x-ax)/.56,(y-ay)/.50)); 
gr(AR,lambda u,v:(lambda x,y:(x,y,HZ(x,y)+hz(x,y)))(ax+(.57*v)*math.cos(2*pi*u)*(1 if math.cos(2*pi*u)<0 else .78),ay+.51*v*math.sin(2*pi*u)),64,44,'barro','#b9a07a',suja=0)
PA_=Peca('pa'); a_=np.array([ax-.20,ay-.02,HZ(ax,ay)+.20]); d=np.array([-.42,.16,1.]); d/=np.linalg.norm(d); tb(PA_,[a_+d*t for t in(0.0,.25,.6,1.15)],.0165,'madeira','#b59a70',12); u_=np.cross(d,(.3,1,0)); u_/=np.linalg.norm(u_); w_=np.cross(u_,d); gr(PA_,lambda u,v:a_+d*(.14-.32*v)+u_*(u-.5)*.25*(1-.75*max(0,v-.55)**1.5/.3)+w_*(.03*(1-(2*u-1)**2)),14,14,'ferro','#5a4c42'); tb(PA_,[a_+d*1.15-u_*.06,a_+d*1.15+u_*.06],.014,'madeira','#b59a70',10)
CR=Peca('carrinho'); cx,cy=e+1.98,-1.62; carrinho(CR,(cx,cy,max(HZ(cx,cy),HZ(cx+.5,cy))+.002),.45+pi/2-.7)
SC=Peca('sacos_cimento'); x,y=e+2.74,-.36; z=max(HZ(x+a,y+b) for a in(-.3,0,.3) for b in(-.2,.2)); [bx(SC,(x+a,y,z+.045),(.09,.50,.07),'madeira','#a58c66',.003) for a in(-.26,0,.26)]; [bx(SC,(x,y-.19+.127*k_,z+.090),(.66,.10,.020),'madeira','#b39a74',.002) for k_ in range(4)]
[saco(SC,(x+r.gauss(0,.012),y+r.gauss(0,.01),z+.100+.127*k_),r.gauss(0,.05)+(pi if k_%2 else 0),['#a99b80','#b3a68c','#a2947a'][k_],'CIMENTO',21+k_) for k_ in range(3)]
BL=Peca('blocos'); x0,y0=e+1.76,-.27; z=max(HZ(x0+a,y0+b) for a in(-.1,.3) for b in(-.1,.1)); [bloco(BL,(x0+.196*i+r.gauss(0,.003),y0-.048+.096*j+r.gauss(0,.002),z+.098+.193*k_),Rz(r.gauss(0,.02)),lin('#b58a72')*r.uniform(.72,1.1),True) for k_ in range(3) for i in range(2) for j in range(2) if not(k_==2 and i==1)]
ES=Peca('escada_de_mao'); xe=e+1.50; yb=-1.02; escada_mao(ES,(xe,yb,HZ(xe,yb)+.03),(xe,-.085,3.62),.40,'#b39c78',11)
BA=Peca('baldes'); 
for x,y,c_,k_ in((e+1.50,-.24,'#2a2b2d',1),(e+3.42,-1.12,'#3d5a78',2)): z=HZ(x,y); tor(BA,[(0,0),(0,.095),(.004,.10),(.24,.128),(.245,.134),(.25,.132),(.245,.126),(.03,.098),(.025,0)],(x,y,z),(0,0,1),'casca',c_,34); tb(BA,curva([(x-.130,y,z+.235),(x-.118,y-.06,z+.15),(x,y-.142,z+.12),(x+.118,y-.06,z+.15),(x+.130,y,z+.235)],6),.0025,'zinco','#ffffff',5)
z=HZ(e+1.5,-.24); tb(BA,[(e+1.47,-.26,z+.06),(e+1.58,-.12,z+.36)],.011,'madeira','#a98f68',9)
# rádio na janela, pendurado no vergalhão; prumo no prego
RD=Peca('radio'); x,z=e+2.52,1.030; bx(RD,(x,-.075,z+.075),(.235,.055,.14),'casca','#2c3034',.010); tor(RD,[(0,.050),(.004,.050),(.006,.044),(.002,0)],(x-.055,-.1025,z+.072),(0,-1,0),'zinco','#8f9294',26); bx(RD,(x+.060,-.1035,z+.100),(.088,.002,.026),'casca','#c9c3a8',.001); [tor(RD,[(0,.013),(.010,.012),(.011,0)],(x+.035+.05*k_,-.1025,z+.045),(0,-1,0),'zinco','#c9c9c6',16) for k_ in(0,1)]; tb(RD,[(x+.105,-.06,z+.145),(x+.20,-.10,z+.50)],.0018,'cromo','#ffffff',6); tb(RD,curva([(x-.1,-.075,z+.145),(x,-.075,z+.185),(x+.1,-.075,z+.145)],6),.004,'casca','#2c3034',6)
PR=Peca('prumo'); x,z=e+1.98,2.38; parafuso(PR,(x,-.006,z),(0,-1,0),.004,'#5a4a40'); tb(PR,[(x,-.012,z),(x,-.0125,z-.62)],.0011,'pano','#c9c2ae',4); tor(PR,[(0,.003),(.004,.013),(.07,.014),(.085,.010),(.115,0)],(x,-.018,z-.615),(0,0,-1),'zinco','#b0a070',16)
fi=Peca('fios'); lampada(fi,AC,e+.85,2.36,-.085); fio(fi,[(e+.85,-.085,2.40),(e+.86,-.05,2.50),(e+.84,-.03,2.60),(e+1.0,-.063,2.72),(e+1.6,-.068,2.735),(e+2.9,-.066,2.72),(e+3.40,-.064,2.74)],.0032,'#c9c5b6')
NU=Peca('numeros'); letra(NU,'15',(0,0),.20,lambda u,w:(e+1.86+u*.8,-.0085,2.13+w*.62),'casca','#3a3634','caveat-brush-400-normal',gasto=.7,s=4,passo=.02)
# ============================================================ 16: a manicure
e=E[16]; H=Peca('casa_16'); vaos=[(.45,1.25,0,2.20),(2.05,3.25,1.02,2.06)]
X=eixo(e,e+L,[e+q for v in vaos for q in v[:2]],.2); Z=eixo(-.03,2.70,[q for v in vaos for q in v[2:] if q],.2)   # massa atrás do azulejo
for i in range(len(X)-1):
    for j in range(len(Z)-1):
        mx_,mz_=(X[i]+X[i+1])/2-e,(Z[j]+Z[j+1])/2
        if not any(a<mx_<b and c<mz_<d for a,b,c,d in vaos): H.add([(X[i],.0005,Z[j]),(X[i+1],.0005,Z[j]),(X[i+1],.0005,Z[j+1]),(X[i],.0005,Z[j+1])],[(0,1,2,3)],'cimento','#8a8272')
requadro(H,e,0,vaos,'#b9ab88'); rz=random.Random(16); p_=.1535; LI={(20,3),(20,4),(3,15)}; FA={(23,1),(13,0),(12,1),(23,2)}
for i in range(25):
    for j in range(18):
        x0,x1=e+.005+i*p_,min(e+L-.003,e+.005+i*p_+.150); z0,z1=.012+j*p_,min(2.664,.012+j*p_+.150)
        if x1-x0<.02 or z1-z0<.02 or(i,j) in FA: continue
        cel=rz.randrange(8); u0,v0=(cel%4)*.25,(cel//4)*.5; P0=[(x0,x1,z0,z1)]
        for a,b,c,d in vaos:   # recorta no vão, como o azulejista
            n_=[]
            for q in P0:
                A_=(e+a,e+b,c,d)
                if q[1]<=A_[0] or q[0]>=A_[1] or q[3]<=A_[2] or q[2]>=A_[3]: n_.append(q); continue
                if q[0]<A_[0]: n_.append((q[0],A_[0]-.002,q[2],q[3]))
                if q[1]>A_[1]: n_.append((A_[1]+.002,q[1],q[2],q[3]))
                w0,w1=max(q[0],A_[0]),min(q[1],A_[1])
                if q[2]<A_[2]: n_.append((w0,w1,q[2],A_[2]-.002))
                if q[3]>A_[3]: n_.append((w0,w1,A_[3]+.002,q[3]))
            P0=n_
        tx,tz,dy=rz.gauss(0,.0045),rz.gauss(0,.0045),rz.gauss(0,.0005); liso_=(i,j) in LI
        for a,b,c,d in P0:
            if b-a<.012 or d-c<.012: continue
            xs=[a,a+.0016,a+.004,b-.004,b-.0016,b]; zs=[c,c+.0016,c+.004,d-.004,d-.0016,d]; bo=[.0005,-.0058,-.0072,-.0072,-.0058,.0005]; vs=[(x,max(bo[m],bo[k])+(0 if m in(0,5) or k in(0,5) else dy+tx*(x-(x0+.075))+tz*(z-(z0+.075))),z) for m,x in enumerate(xs) for k,z in enumerate(zs)]; f=[(m*6+k,(m+1)*6+k,(m+1)*6+k+1,m*6+k+1) for m in range(5) for k in range(5)]; T=lambda q:(u0+min(1,max(0,(vs[q][0]-x0)/.150))*.25,v0+min(1,max(0,(vs[q][2]-z0)/.150))*.5)
            H.add(vs,f,'azul' if not liso_ else 'casca','#ffffff' if not liso_ else '#a9b9a6',[[T(q) for q in t] for t in f],True,0)
testa_laje(H,e,e+L,'#a39a80',16); peitoril(H,e+2.05,1.2,1.02,-.004); degrau(H,e+.45,.80,'#8a3f30'); C16=Peca('casa_16_cima'); parede(C16,'16c',e,2.66,ZL,[(.75,2.15,1.0,2.10)],cor_vao='#b9ab88'); peitoril(C16,e+.75,1.4,3.80)
janela(J,vd,e+2.05,1.2,1.02,1.04,'#c9c6bb',(0,)); fundo(QF,e+2.05,e+3.25,1.02,2.06,'#b3a0a4',ab=.18); com_vao(CS.grade_flor,e+2.05,1.2,1.02,1.04,H,'B','#c5c3b8'); janela(J,vd,e+.75,1.4,3.80,1.10,'#c9c6bb',(1,2)); fundo(QF,e+.75,e+2.15,3.80,4.90,'#b9b4a0',ab=.4,n=7)
P16=Peca('porta_16'); y=.075; cp_='#c9c7bd'   # porta de vidro canelado, entreaberta para dentro: tem cliente
[bx(P16,(e+.85+s*.385,y,1.15),(.03,.085,2.10),'casca',cp_,.003) for s in(-1,1)]; bx(P16,(e+.85,y,2.185),(.80,.085,.03),'casca',cp_,.003); Ra=Rz(.62); O=np.array([e+.48,y+.02,0]); W=lambda u,z,q=0.:O+Ra@np.array([u,q,0])+np.array([0,0,z]); quadro_ferro(P16,W,.735,.112,2.165,cp_,.045,'casca',Ra); bx(P16,W(.3675,1.02),(.645,.034,.07),'casca',cp_,.003,Ra); bx(P16,W(.3675,.57),(.645,.012,.83),'casca','#d2d0c6',.001,Ra); bx(vd,W(.3675,1.59),(.645,.004,1.06),'vidro_canelado','#ffffff',.0008,Ra,suja=0); tb(P16,[W(.69,.95,-.045),W(.69,1.13,-.045)],.009,'cromo','#ffffff',10); [tb(P16,[W(.69,z,-.018),W(.69,z,-.045)],.006,'cromo','#ffffff',8) for z in(.97,1.11)]
fundo(QF,e+.48,e+1.22,.10,2.17,'#a99a8c',ab=1.6,prof=1.6,cx='#8f7f76'); bx(QF,(e+.98,1.70,1.45),(.42,.02,.62),'cromo','#ffffff',.004); bx(QF,(e+.98,1.715,1.45),(.48,.02,.68),'casca','#a88a8e',.006); [bx(QF,(e+.80+.07*k_,1.66,.98+.02),(.028,.028,.07),'casca',c_,.006) for k_,c_ in enumerate(('#8e2434','#b9574a','#5a3a5a','#c79a9a','#3a5a62','#a83a5a'))]; bx(QF,(e+.95,1.62,.95),(.7,.22,.025),'madeira','#c9b89a',.003); tor(AC,[(0,.02),(.03,.045),(.075,.05),(.11,.03),(.12,0)],(e+.88,1.0,2.05),(0,0,-1),'aceso_b','#ffffff',20,suja=0)
# plaquinha recortada em unha, pendurada na grade
PL=Peca('placa_salao'); x,z,yq=e+2.62,1.62,YM-.030; uq=lambda t:(.29*math.copysign(abs(math.cos(t))**.75,math.cos(t)),.215*math.copysign(abs(math.sin(t))**.75,math.sin(t))); 
for y_,s in((yq,1),(yq+.012,-1)): gr(PL,lambda u,v:(x+uq(2*pi*u)[0]*v,y_,z+uq(2*pi*u)[1]*v),48,4,'casca','#b98d92' if s>0 else '#8a6a4a')
gr(PL,lambda u,v:(x+uq(2*pi*u)[0],yq+.012*v,z+uq(2*pi*u)[1]),48,1,'casca','#8a6a4a'); tb(PL,[(x+uq(t)[0]*.92,yq-.001,z+uq(t)[1]*.90) for t in np.linspace(0,2*pi,60)[:-1]],.0028,'casca','#7a2b3e',5,True)
TX=lambda dz,k=1:(lambda u,w:(x+u,yq-.0012,z+dz+w)); letra(PL,'Nair',(0,0),.150,TX(.070),'casca','#7a2b3e','damion-400-normal',larg=.4); letra(PL,'unha · sobrancelha',(0,0),.050,TX(-.035),'casca','#4a2a34','caveat-brush-400-normal',larg=.44); letra(PL,'bate palma que eu ouço',(0,0),.040,TX(-.105),'casca','#4a2a34','caveat-brush-400-normal',larg=.40); [tb(PL,curva([(x+s*.17,yq+.004,z+.175),(x+s*.18,yq+.012,z+.27),(x+s*.185,YM+.004,z+.345)],4),.0018,'zinco','#ffffff',5) for s in(-1,1)]
GR=Peca('grade_16'); cg='#c2c1b8'; pilar(GR,e+.10,YM,2.12,.16,'reboco','#b9ab88'); pilar(GR,e+3.60,YM,2.12,.16,'reboco','#b9ab88'); grade_losango(GR,(e+1.32,YM,0),0,2.195,.10,2.05,cg,17); grade_losango(GR,(e+.215,YM+.01,0),.95,1.06,.06,2.02,cg,8); [tb(GR,[(e+.185,YM,z),(e+.225,YM+.01,z)],.013,'ferro','#8f8f88',10) for z in(.35,1.75)]; bx(GR,(e+2.42,YM,.045),(2.2,.15,.11),'cimento','#8d8778',.01); bx(GR,(e+1.30,YM,1.05),(.045,.045,2.0),'ferro',cg,.003)
M1=Peca('muro_15_16'); xm=e-.0; parede_bloco(M1,(xm,-.02),(xm,YM+.10),HZ(e+.1,-1)-.015,lambda u:1.62-.21*(u>1.6)-.0*(u>2.1),31)
for i,b_ in enumerate(M1.b):
    if b_[2]=='tijolo': v,f,m,c,*rs=b_; M1.b[i]=(v,f,m,np.clip(np.asarray(c)*lin('#c4b0a3')*q0.uniform(.55,1.),0,1),*rs)
M2=Peca('muro_16_17'); xm=E[17]; lamina(M2,'m16',2.8,1.75,eixo(.0,2.52),eixo(-.05,1.70),lambda x,z,a:(xm-.065-a,-x,z)); lamina(M2,'m17',2.8,1.75,eixo(.0,2.52),eixo(-.05,1.70),lambda x,z,a:(xm+.065+a,-2.52+x,z)); capa_muro(M2,xm,0,-2.52,1.70,.19,'#8d8675'); gr(M2,lambda u,v:(xm-.065+.13*u,-2.52,-.05+1.75*v),2,8,'cimento','#8d8675')
# toldo de lona pequena em cima da porta, cadeira de fio, plantas, geladeirinha de isopor não: ela cuida de planta
TO=Peca('toldo_16'); x0,x1=e+.30,e+1.42; zt,zf,yf=2.52,2.24,-.62
def lona(u,v): b=.012*math.sin(u*pi*4)**2*math.sin(pi*min(1,v*1.2)); return (x0+(x1-x0)*u,-.012+(yf+.012)*min(1,v*1.18),zt+(zf-zt)*min(1,v*1.18)-b-(.10*max(0,v-.847)/.153+.012*abs(math.sin(u*pi*9))*(v>.98)))
k0=len(TO.b); gr(TO,lona,90,26,'capa','#ffffff',suja=0); v,f,m,cs,uv,li,su=TO.b[k0]; cs=np.array([lin('#cdd6c9' if int((q[0]-x0)/(x1-x0)*8.999)%2 else '#6f8f74')*(1.5-.35*max(0,dn((q[0]*3,q[1]*4,1)))-.25*max(0,(q[1]+.2)*3)) for q in v]); TO.b[k0]=(v,f,m,np.clip(cs,0,1),uv,li,su); tb(TO,[(x0,yf-.004,zf+.008),(x1,yf-.004,zf+.008)],.009,'zinco','#d5d5d2',9); [tb(TO,q,.008,'zinco','#d5d5d2',8) for x in(x0+.01,x1-.01) for q in([(x,-.008,zt-.012),(x,yf,zf-.004)],[(x,-.008,zf-.12),(x,yf,zf-.004)])]
CD=Peca('cadeira_de_fio'); x,y=e+1.72,-.62; cadeira_fio(CD,(x,y,max(HZ(x+a,y+b) for a in(-.24,.24) for b in(-.23,.21))),-.35,'#4f7f78')
CD2=Peca('banco_da_cliente'); x,y=e+2.42,-.52; z=HZ(x,y); tor(CD2,[(0,.0),(0,.185),(.012,.19),(.035,.185),(.040,.15),(.040,0)],(x,y,z+.42),(0,0,1),'casca','#a5596a',34); [tb(CD2,[(x+.13*math.cos(a),y+.13*math.sin(a),z+.42),(x+.19*math.cos(a),y+.19*math.sin(a),z+.004)],.011,'casca','#a5596a',9) for a in(.6,2.17,3.74,5.31)]; bx(CD2,(x-.01,y,z+.466),(.22,.16,.010),'pano','#c9bfa8',.003,Rz(.3)); [bx(CD2,(x-.06+.05*k_,y-.01*k_,z+.471+.024),(.020,.020,.048),'casca',c_,.006,Rz(k_)) for k_,c_ in enumerate(('#8e2434','#5a3a5a','#c79a9a'))]
PLN=Peca('plantas'); zz=vaso(PLN,(e+3.32,-.32,HZ(e+3.32,-.32)),.17,.30,'#c9a58c'); samambaia(PLN,(e+3.32,-.32),zz,30,.52,3); zz=lata(PLN,(e+3.36,-.86,HZ(e+3.36,-.86)),.115,.25,'#c5bfae',4,'#a5596a'); babosa(PLN,(e+3.36,-.86),zz,5,18,.34); zz=vaso(PLN,(e+3.30,-1.36,HZ(e+3.3,-1.36)),.13,.22,'#b98a70'); geranio(PLN,(e+3.30,-1.36),zz,8,'#b03a55',34); zz=vaso(PLN,(e+3.40,-1.80,HZ(e+3.4,-1.8)),.10,.17,'#d0ab90'); espada(PLN,(e+3.40,-1.80),zz,9,.46,6)
for k_,(x,z,fl) in enumerate(((1.45,1.62,'#b03a55'),(1.80,1.40,'#c9b9c0'),(3.47,1.86,'#c4683a'))):   # vaso de parede em arame
    x+=e; y=-.115; tor(PLN,[(-.0,.086),(.004,.086)],(x,y,z),(0,0,1),'ferro','#c2c1b8',26); tb(PLN,[(x,-.010,z),(x,-.03,z)],.004,'ferro','#c2c1b8',6); bx(PLN,(x,-.011,z-.02),(.02,.005,.12),'ferro','#c2c1b8',.001); zz=vaso(PLN,(x,y,z-.10),.074,.125,'#c08f76'); geranio(PLN,(x,y),zz,20+k_,fl,18) if k_!=1 else jiboia(PLN,(x,y),zz,[[(x,y,zz),(x+a,y-.07,zz+.03),(x+a*1.4,y-.09,zz-.12),(x+a*1.3,y-.07,zz-.34-b)] for a,b in((-.06,.10),(.05,.22),(.0,-.02),(.08,.02),(-.09,.30),(-.03,.38))],4)
bx(PLN,(e+1.45,-.075,4.0-.40),(.0,.0,.0),'casca') if 0 else None
# varal de janela: toalhinha do salão, uma de cada cliente
VR=Peca('varal_16'); xa,xb=e+2.28,e+3.52; yv,zv=-.52,4.52; [(tb(VR,[(x,-.004,zv),(x,yv-.05,zv)],.009,'ferro','#c2c1b8',9),tb(VR,[(x,-.004,zv-.32),(x,yv+.06,zv-.01)],.0065,'ferro','#c2c1b8',8),bx(VR,(x,-.006,zv-.16),(.030,.006,.40),'ferro','#c2c1b8',.001)) for x in(xa,xb)]; ys=(yv,yv+.17,yv+.34); LN=lambda x,y:np.array([x,y,zv+.012-.022*4*(x-xa)/(xb-xa)*(1-(x-xa)/(xb-xa))]); [tb(VR,[LN(x,y) for x in np.linspace(xa,xb,40)],.0014,'casca','#c5cbbf',5) for y in ys]
TW=[]
for k_,(xc,l,h,y,m) in enumerate(((.21,.32,.50,0,'a'),(.58,.33,.46,0,'b'),(.96,.32,.52,0,'a'),(.40,.34,.50,1,'c'),(.80,.33,.44,1,'a'),(1.05,.26,.42,2,'b'))):
    nu_,nv_=int(l/.0125),int(h/.0125); x0=xa+xc-l/2; fo=(.86,.91,.88,.93,.87,.90)[k_]; ini=[tuple(LN(x0+l*(.5+(i/nu_-.5)*fo),ys[y])+np.array([0,(.016*math.sin(i/nu_*(9+2*(k_%3))+k_)+.007*math.sin(i*1.3+k_))*min(1,j/3)+.03*(j/nv_)*math.sin(k_*2.1),-h*j/nv_-.004])) for i in range(nu_+1) for j in range(nv_+1)]; pinos=[int(nu_*q) for q in((.06,.94) if k_%3 else(.06,.55,.94))]; pin=[i*(nv_+1)+j for i in pinos for j in(0,1)]+[(i+1)*(nv_+1) for i in pinos if i<nu_]+[(i-1)*(nv_+1) for i in pinos if i>0]; fs=gradef(nu_,nv_); q=cai(f'toalha{k_}',ini,fs,pin,(),90,.38,.10); t=Peca(f'toalha_{k_+1}'); 
    for _ in range(2):   # tira o serrilhado, sem mexer em quem está preso
        g_=q.reshape(nu_+1,nv_+1,3).copy(); s_=g_.copy(); s_[1:-1]=.5*g_[1:-1]+.25*(g_[2:]+g_[:-2]); s_[:,1:-1]=.5*s_[:,1:-1]+.25*(s_[:,2:]+s_[:,:-2]); s_=s_.reshape(-1,3); s_[pin]=q[pin]; q=s_
    t.add(q,fs,'felpa_'+m,'#ffffff',[[(a_/nu_,1-b_/nv_) for a_,b_ in((i,j),(i+1,j),(i+1,j+1),(i,j+1))] for i in range(nu_) for j in range(nv_)],True,0); d=np.zeros(len(q)); 
    for i in pinos: 
        for a in range(nu_+1):
            for b in range(nv_+1): d[a*(nv_+1)+b]=max(d[a*(nv_+1)+b],min(1,max(0,1.45-math.hypot((a-i)*l/nu_,b*h/nv_)/.025)))
        pregador(VR,LN(q[i*(nv_+1)][0],ys[y])-np.array([0,0,.004]),(1,0,0),k_*7+i,['#b59a70','#5f7f8a','#a5596a'][(k_+i)%3])
    TEC[f'toalha_{k_+1}']=dict(tipo='toalha',preso=[q[i*(nv_+1)].tolist() for i in pinos],peso_kg=round(.38*l*h,3)); t.pin=d
# jardineira debaixo da janela dela: caixote pintado, o que ela ganhou de cliente
JR=Peca('jardineira_16'); xj,zj=e+1.45,3.55; bx(JR,(xj,-.125,zj),(1.18,.19,.17),'madeira','#8fa08c',.004); [bx(JR,(xj+s*.45,-.10,zj-.115),(.035,.19,.06),'ferro','#c2c1b8',.002) for s in(-1,1)]; gr(JR,lambda u,v:(xj-.57+1.14*u,-.21+.17*v,zj+.082+.006*dn((u*20,v*4,1))),40,6,'cimento','#4a3a2c',suja=0)
[geranio(PLN,(xj+a,-.125),zj+.075,60+i_,c_,n_) for i_,(a,c_,n_) in enumerate(((-.42,'#c4683a',16),(-.12,'#b03a55',22),(.40,'#c9b9c0',15)))]; jiboia(PLN,(xj,-.13),zj+.08,[[(xj+a,-.13,zj+.08),(xj+a+.03,-.21,zj+.13),(xj+a+.05,-.25,zj-.02),(xj+a+.02+.04*b,-.235,zj-.18-b)] for a,b in((-.28,.12),(.14,.30),(.22,.05),(.50,.20))],9)
te=Peca('telhado_16'); y0,z0=-.42,5.40; ti=20*pi/180; y1=1.1; z1=z0+(y1-y0)*math.tan(ti); telha(te,e+.01,e+L-.01,(y0,z0),(y1,z1),'#c79a80',16,((1,4),(2,13))); ripas(te,e+.03,e+L-.03,(y0+.02,z0-.005),(y1,z1-.005),'#b9ab88'); bx(te,(e+L/2,y0+.045,z0-.055),(L-.02,.022,.12),'madeira','#c2c1b8',.003); bx(te,(e+L/2,.075,5.47),(L-.01,.145,.12),'cimento','#a39a80',.004)
letra(NU,'16',(0,0),.12,lambda u,w:(e+1.62+u,-.0165,2.13+w),'casca','#31507a','abril-fatface-400-normal'); tor(NU,[(0,.095),(.004,.093),(.006,.085),(.006,0)],(e+1.62,-.010,2.13),(0,-1,0),'casca','#cfd0c4',36)
AR16=Peca('arandela_16'); x=e+1.62; 
CS.relogio(rel,vd,e+3.47,1.34,'04127') if 0 else None
# ============================================================ 17: o motoboy
e=E[17]; H=Peca('casa_17'); parede(H,'17t',e,2.75,0,[(.35,1.15,0,2.20),(1.95,3.15,1.02,2.06)],cor_vao='#a6705a'); testa_laje(H,e,e+L,'#8a867d',17); peitoril(H,e+1.95,1.2,1.02,0,'#7d7a73'); degrau(H,e+.35,.80,'#6f6c66'); C17=Peca('casa_17_cima'); parede(C17,'17c',e,2.66,ZL,[(1.15,2.55,.07,2.20)],cor_vao='#a6705a')
janela(J,vd,e+1.95,1.2,1.02,1.04,'#3f4346',(1,)); fundo(QF,e+1.95,e+3.15,1.02,2.06,'#4f5a66',ab=.25,n=6); com_vao(CS.grade_reta,e+1.95,1.2,1.02,1.04,H,'B','#33373a')
P17=Peca('porta_17'); cp_='#3a4148'; [bx(P17,(e+.75+s*.385,.07,1.15),(.03,.10,2.10),'ferro',cp_,.003) for s in(-1,1)]; bx(P17,(e+.75,.07,2.185),(.80,.10,.03),'ferro',cp_,.003); bx(P17,(e+.75,.080,1.135),(.735,.006,2.05),'ferro',cp_,.001); [bx(P17,(e+.75,.070,z),(.733,.028,.05),'ferro',cp_,.003) for z in(.14,.98,2.135)]; [bx(P17,(e+.75+s*.342,.070,1.135),(.05,.028,2.05),'ferro',cp_,.003) for s in(-1,1)]
for i in range(5): z=.27+.142*i; [barra(P17,(e+.75+s*.30,.071,z-.05),(e+.75,.071,z+.07),.018,.012,'ferro',cp_,.002) for s in(-1,1)]
bx(vd,(e+.75,.078,1.55),(.62,.004,1.05),'vidro_canelado','#ffffff',.0008,suja=0); [tb(P17,[(e+.75+k_*.105,.058,1.0),(e+.75+k_*.105,.058,2.12)],.006,'ferro',cp_,8) for k_ in(-2,-1,0,1,2)]; bx(P17,(e+1.075,.054,1.06),(.036,.006,.19),'cromo','#ffffff',.002); tb(P17,curva([(e+1.075,.053,1.09),(e+1.075,.010,1.09),(e+1.05,.004,1.09),(e+.965,.006,1.088)],5),.0085,'cromo','#ffffff',10)
# varanda: laje em balanço que ele encheu num domingo, guarda-corpo, porta de correr, rede e churrasqueira de tambor
VA=Peca('varanda_17'); xa,xb=e+.55,e+3.62; yv=-.98
def bal(u,v): t=[(0,2.665),(-.06,2.668),(yv+.02,2.69),(yv,2.70),(yv,2.835),(yv+.012,2.848),(-.06,2.862),(0,2.866)][int(round(v*7))]; x=xa+(xb-xa)*u; return (x,t[0]+.004*dn((x*5,t[1]*9,1))*(t[0]<-.1),t[1]+.003*dn((x*4,t[0]*4,2)))
gr(VA,bal,110,7,'cimento','#8f8b82',suja=.5); [gr(VA,lambda u,v:(x,yv*u,2.668+.03*u+(.196-.045*u)*v),14,3,'cimento','#8f8b82') for x in(xa,xb)]; [tor(VA,[(0,.012),(.05,.012),(.05,.009)],(x,yv+.10,2.70),(0,-1,-.6),'casca','#b3b0a4',10) for x in(xa+.12,)]
cg='#33373a'; zg=2.85; 
for x in(xa+.02,(xa+xb)/2-.35,xb-.02): bx(VA,(x,yv+.035,zg+.50),(.035,.035,1.02),'ferro',cg,.002)
for x in(xa+.02,xb-.02): [bx(VA,(x,yv/2,z),(.030,-yv-.03,.030),'ferro',cg,.002) for z in(zg+.10,zg+1.0)]; [tb(VA,[(x,y_,zg+.11),(x,y_,zg+.99)],.0065,'ferro',cg,7) for y_ in np.linspace(yv+.15,-.10,6)]
[bx(VA,((xa+xb)/2,yv+.035,z),(xb-xa-.02,.030,.030),'ferro',cg,.002) for z in(zg+.10,zg+1.0)]; n=26
for i in range(1,n): x=xa+(xb-xa)*i/n; tb(VA,[(x,yv+.035,zg+.11),(x,yv+.035,zg+.99)],.0065,'ferro',cg,7); i%3==0 and tor(VA,[(-.02,.0065),(-.012,.014),(0,.018),(.012,.014),(.02,.0065)],(x,yv+.035,zg+.62),(0,0,1),'ferro','#6f7376',10)
[bx(VA,((xa+xb)/2,yv+.035,zg+1.0),(xb-xa,.045,.012),'ferro',cg,.002)]
PV=Peca('porta_varanda_17'); W=lambda x0,y:(lambda u,z:np.array([x0+u,y,z])); quadro_ferro(PV,W(e+1.15,.075),1.40,2.87,5.0,'#b9b9b2',.035,'casca'); quadro_ferro(PV,W(e+1.185,.090),.70,2.905,4.965,'#b9b9b2',.04,'casca'); quadro_ferro(PV,W(e+1.40,.055),.70,2.905,4.965,'#b9b9b2',.04,'casca'); bx(vd,(e+1.535,.090,3.935),(.62,.004,1.98),'vidro','#ffffff',.0008,suja=0); bx(vd,(e+1.75,.055,3.935),(.62,.004,1.98),'vidro','#ffffff',.0008,suja=0); fundo(QF,e+1.15,e+2.55,2.88,5.0,'#5a6672',ab=.62,n=6,prof=1.2,cx='#4a4642'); bx(QF,(e+2.2,1.10,3.45),(.5,.03,.75),'casca','#30343a',.004)
RE=Peca('rede_17'); a_,b_=np.array([xa+.16,-.10,4.42]),np.array([xb-.10,-.36,4.42]); [tor(VA,[(0,.030),(.006,.028),(.008,.012),(.010,0)],(q[0],-.001,q[2]),(0,-1,0),'zinco','#b9b9b6',16) for q in(a_,)]; tb(VA,curva([(a_[0],-.004,a_[2]),(a_[0],-.05,a_[2]-.012),(a_[0],-.085,a_[2]+.004),(a_[0],-.10,a_[2]+.03)],5),.006,'zinco','#b9b9b6',8)
bx(VA,(xb-.02,-.36,zg+1.21),(.05,.05,2.42),'ferro',cg,.003); tb(VA,[(xb-.045,-.36,4.42),(b_[0]-.01,-.36,4.42)],.006,'zinco','#b9b9b6',8); b_=np.array([xb-.11,-.36,4.42])
c0,c1=a_+np.array([.42,-.02,-.56]),b_+np.array([-.42,.0,-.56]); lr,wr=np.linalg.norm(c1-c0),1.05; nu_,nv_=48,24
def rd(i,j): t=i/nu_; w=(j/nv_-.5); fr=.34+.66*math.sin(pi*t)**.6; m=c0+(c1-c0)*t; m=m+np.array([0,0,-.52*4*t*(1-t)]); return m+np.array([0,w*wr*fr*.52,.30*fr*(abs(w)*2)**1.7*.8+.010*math.sin(j*1.7)*(1-math.sin(pi*t))])
q=np.array([rd(i,j) for i in range(nu_+1) for j in range(nv_+1)]); q[:,1]=np.clip(q[:,1],yv+.10,-.05)
pano(RE,q,nu_,nv_,'rede','#ffffff',1.9,wr,0); RE.pin=np.array([max(0,1-min(i,nu_-i)/2.) for i in range(nu_+1) for j in range(nv_+1)]); TEC['rede_17']=dict(tipo='rede',preso=[a_.tolist(),b_.tolist()],peso_kg=1.1)
PU=Peca('punho_da_rede')
for o,i in((a_,0),(b_,nu_)): tb(PU,[o+.022*np.array([math.cos(t),0,math.sin(t)]) for t in np.linspace(0,2*pi,16)[:-1]],.0035,'zinco','#b9b9b6',6,True); [tb(PU,[o-np.array([0,0,.02]),(o+q[i*(nv_+1)+j])/2+np.array([0,.0,-.012]),q[i*(nv_+1)+j]],.0024,'pano','#b9ad90',5) for j in range(0,nv_+1,2)]
CH=Peca('churrasqueira_17'); x,y,z=e+.98,-.42,zg+.012; R0=.215
gr(CH,lambda u,v:(x-.30+.60*u,y-R0*math.cos(pi*v),z+.62-R0*math.sin(pi*v)),12,22,'ferro','#5a4a40'); [gr(CH,lambda u,v:(x+s*.30,y+R0*u*math.cos(pi+pi*v),z+.62+R0*u*math.sin(pi+pi*v)),4,20,'ferro','#5a4a40') for s in(-1,1)]; [tb(CH,[(x+a*.24,y+b*.10,z+.44),(x+a*.27,y+b*.17,z)],.011,'ferro','#3a3330',8) for a in(-1,1) for b in(-1,1)]; [tb(CH,[(x-.29+.029*i,y-R0+.01,z+.625),(x-.29+.029*i,y+R0-.01,z+.625)],.003,'zinco','#8f8a84',5) for i in range(21)]; [tb(CH,[(x+s*.302,y-R0,z+.62),(x+s*.302,y+R0,z+.62)],.005,'ferro','#5a4a40',6) for s in(-1,1)]; bx(CH,(x+.1,y,z+.60),(.35,.25,.03),'cimento','#5f5b56',.01)
# garagem: a moto com capa, capacete e a caixa de entrega; portão de chapa com amasso de bola
MO=Peca('moto_17'); mx,my=e+2.35,-1.05; mz=max(HZ(mx-.63,my),HZ(mx+.62,my)); ob=moto(MO,(mx,my,mz)); nu,nv=96,76; L_,H_=2.66,2.10; ini=[(mx-.10-L_/2+L_*i/nu,my-H_/2+H_*j/nv,mz+1.24+.02*math.sin(i*.2)*math.sin(j*.3)) for i in range(nu+1) for j in range(nv+1)]; q=cai('capa17',ini,gradef(nu,nv),[],ob,120,.30,.9,atr=25,esp=.010,auto=True,qual=10); q[:,2]=np.maximum(q[:,2],mz+.012); g_=q.reshape(nu+1,nv+1,3)
for _ in range(7): m_=g_.copy(); m_[1:-1]=.5*m_[1:-1]+.25*(g_[2:]+g_[:-2]); n_=m_.copy(); n_[:,1:-1]=.5*n_[:,1:-1]+.25*(m_[:,2:]+m_[:,:-2]); g_=n_
CP=Peca('capa_moto_17'); pano(CP,g_.reshape(-1,3),nu,nv,'capa','#ffffff',L_,H_,0)
BG=Peca('caixa_entrega'); x,y=e+1.56,-.34; z=HZ(x,y); bx(BG,(x,y,z+.235),(.40,.40,.44),'casca','#b0452a',.022,Rz(.12)); bx(BG,(x,y,z+.462),(.415,.415,.030),'casca','#8f3822',.012,Rz(.12)); Rb=Rz(.12); FR=lambda u,w:np.array([x,y,0])+Rb@np.array([u,-.2015,0])+np.array([0,0,z+w]); bx(BG,FR(0,.10),(.40,.004,.035),'casca','#c9c8bd',.001,Rb); letra(BG,'JÁ JÁ',(0,0),.125,lambda u,w:tuple(FR(u,.30+w)+np.array([0,-.0015,0])),'casca','#d9d2bd','archivo-black-400-normal',gasto=.75,s=5,larg=.34); letra(BG,'chega quente',(0,0),.045,lambda u,w:tuple(FR(u,.20+w)+np.array([0,-.0015,0])),'casca','#d9d2bd','archivo-700-normal',larg=.3)
CC=Peca('capacete'); c=np.array([x-.02,y-.01,z+.477]); gr(CC,lambda u,v:c+np.array([.115*math.cos(2*pi*u)*math.sin(1.95*v),.145*math.sin(2*pi*u)*math.sin(1.95*v),.115+.135*math.cos(1.95*v)]),40,20,'casca','#b7b4a9',suja=.5); gr(CC,lambda u,v:c+np.array([.1165*math.cos(2*pi*u)*math.sin(t_),.1465*math.sin(2*pi*u)*math.sin(t_),.115+.137*math.cos(t_)]) if (t_:=1.90+.17*v) else 0,40,2,'casca','#1c1d1f',suja=0); [tb(CC,[c+np.array([.1175*math.cos(a)*math.sin(q),.1475*math.sin(a)*math.sin(q),.115+.1375*math.cos(q)]) for q in np.linspace(.05,1.05,16)],.004,'casca','#b0452a',5) for a in(-1.72,-1.42,1.42,1.72)]; gr(CC,lambda u,v:c+np.array([.121*math.cos(-2.45+1.76*u),.152*math.sin(-2.45+1.76*u),.105+.075*v]),24,6,'casca','#0a0b0d',suja=0); tb(CC,[c+np.array([.122*math.cos(-2.45+1.76*u/20),.153*math.sin(-2.45+1.76*u/20),.183]) for u in range(21)],.003,'casca','#b0452a',5)
PO=Peca('portao_17'); cg='#454b50'; pilar(PO,e+.11,YM,2.10,.17,'reboco','#9a9890'); pilar(PO,e+3.59,YM,2.10,.17,'reboco','#9a9890'); portao_chapa(PO,(e+1.62,YM,0),0,1.86,2.02,cg,1,1.05,12,((.62,.55,.13,.014),(1.12,.72,.09,.010),(1.45,.38,.11,.012)),17); portao_chapa(PO,(e+.215,YM+.012,0),1.12,1.36,2.0,cg,1,1.05,9,((.7,.5,.12,-.012),),18); [tb(PO,[(e+.19,YM,z),(e+.22,YM+.012,z)],.014,'ferro','#2b2e30',10) for z in(.30,1.72)]
BO=Peca('bola'); x,y=e+1.28,-2.05; z=HZ(x,y)+.108; k0=len(BO.b); gr(BO,lambda u,v:(x+.108*math.cos(2*pi*u)*math.sin(pi*v),y+.108*math.sin(2*pi*u)*math.sin(pi*v),z+.108*math.cos(pi*v)),48,24,'casca','#b9b4a4',suja=.8); v,f,m,cs,*rs=BO.b[k0]; t=(1+5**.5)/2; IC=np.array([(a,b*t,0) for a in(-1,1) for b in(-1,1)]+[(0,a,b*t) for a in(-1,1) for b in(-1,1)]+[(b*t,0,a) for a in(-1,1) for b in(-1,1)])/math.hypot(1,t); dt=((v-np.array([x,y,z]))/.108@IC.T).max(1); BO.b[k0]=(v,f,m,np.where((dt>.945)[:,None],lin('#2b2c2e'),lin('#b9b4a4')*(.8+.2*np.array([dn(q*30) for q in v]))[:,None]),*rs)
PNE=Peca('pneu_17'); 
for k_ in range(2): tor(PNE,[(0,.17),(0,.235),(.012,.262),(.03,.27),(.055,.27),(.073,.262),(.085,.235),(.085,.17),(.06,.178),(.025,.178),(0,.17)],(e+3.32,-2.15+.02*k_,HZ(e+3.32,-2.15)+.086*k_),(.02*k_,0,1),'casca','#222225',44)
te=Peca('telhado_17'); telha(te,e+.01,e+L-.01,(y0,z0+.03),(y1,z1+.03),'#b0866f',17,((1,12),)); ripas(te,e+.03,e+L-.03,(y0+.02,z0+.025),(y1,z1+.025),'#7a6a54'); bx(te,(e+L/2,.075,5.49),(L-.01,.145,.12),'cimento','#8a867d',.004); bx(te,(e+L/2,y0+.045,z0-.025),(L-.02,.022,.12),'madeira','#6b5a48',.003)
letra(NU,'17',(0,0),.15,lambda u,w:(e+1.45+u,-.012,1.95+w),'casca','#2a2d30','black-ops-one-400-normal',gasto=.8,s=6,passo=.02)
tor(fi,[(0,.075),(.010,.078),(.045,.070),(.060,.045),(.064,0)],(e+1.45,-.004,2.36),(0,-1,0),'casca','#c5c3b8',26); [tb(fi,[(e+1.45-.07,-.03,2.36+d_),(e+1.45,-.074,2.36+d_),(e+1.45+.07,-.03,2.36+d_)],.004,'ferro','#2b2e30',6) for d_ in(-.03,.03)]
# ============================================================ o que liga as três: calha, descida, fio da rua, relógio, pipa
for e_,px_ in((E[15],.45),(E[17],.35)): bx(QF,(e_+px_+.4,.075,.082),(.80,.15,.055),'cimento','#77736a',.004); bx(QF,(e_+px_+.4,.165,1.12),(.90,.01,2.24),'casca','#14110f',.001,suja=0)   # soleira, e o escuro da casa atrás da folha
gr(QF,lambda u,v:(E[15]+.70+1.75*u,.112+.9*math.sin(pi*u)**.4,3.80+1.32*v),16,3,'reboco','#2a2420',suja=0); [gr(QF,lambda u,v:(E[15]+.70+1.75*u,.112+.9*v*math.sin(pi*u)**.4,z_),16,3,'reboco','#2a2420',suja=0) for z_ in(3.80,5.12)]
CA=Peca('calhas')
for k,cor,dx in((16,'#b9b6aa',.12),(17,'#8f8d86',L-.26)):
    e=E[k]; zc=5.40-.055+(.03 if k==17 else 0); yc=-.42-.075; gr(CA,lambda u,v:(e+.02+(L-.04)*u,yc-.055*math.cos(pi*v),zc-.012*(u if dx>1 else 1-u)-.055*math.sin(pi*v)),60,10,'casca',cor); gr(CA,lambda u,v:(e+.02+(L-.04)*u,yc-.052*math.cos(pi*v),zc-.012*(u if dx>1 else 1-u)-.052*math.sin(pi*v)),60,10,'casca',cor); x=e+dx; yp=-.055; zf=.14 if k==16 else 2.98
    P=curva([(x,yc,zc-.065),(x,yc,zc-.15),(x,yp,zc-.42),(x,yp,zc-.56)],5)+[(x,yp,h) for h in np.linspace(zc-.75,zf+.08,18)]+[(x,yp-.02,zf+.02),(x,yp-.08,zf)]; tb(CA,P,.034,'casca',cor,16)
    for h in(1.2,3.2,4.4): h>zf and tb(CA,[(x-.048,0,h),(x-.036,yp-.02,h),(x,yp-.039,h),(x+.036,yp-.02,h),(x+.048,0,h)],.0035,'zinco','#ffffff',5)
FR_=Peca('fio_da_rua'); 
for k,x,z in((15,.50,5.30),(16,3.30,5.18),(17,.30,5.20)):
    a=np.array([E[k]+x,-.09,z]); tb(FR_,[(a[0],.0,z),(a[0],-.085,z)],.007,'ferro','#5d6a68',8); tor(FR_,[(-.03,.012),(-.028,.028),(-.010,.028),(-.005,.017),(.005,.017),(.010,.028),(.028,.028),(.03,.012)],a,(0,0,1),'casca','#5d2a20',18); multiplex(FR_,a,np.array([15.6,-6.2,7.1]),.22+.05*(k-15)); tb(FR_,curva([a,(a[0]+.03,-.03,z-.1),(a[0]+.03,-.012,z-.2),(a[0]+.03,-.012,2.9)],4),.006,'casca','#17181a',7)
PI_=Peca('pipa'); a,b=np.array([E[16]+3.30,-.09,5.18]),np.array([15.6,-6.2,7.1]); t=.30; o=a+(b-a)*t-np.array([0,0,4*.27*t*(1-t)]); pipa(PI_,o-np.array([0,.02,.13]),(.93,.33,.16),(-.25,.12,.96),('#a8432f','#c9b04a'),[o+np.array(q) for q in((-.02,-.05,-.52),(.10,-.02,-.72),(.05,.04,-.98),(.20,.02,-1.22))],3)
for x,y,n,h,s in((3.75,-2.55,18,.16,1),(4.0,-2.66,9,.10,2),(6.9,-2.68,16,.14,3),(3.72,-.06,14,.13,4),(7.15,-.10,12,.12,5),(7.2,-1.3,10,.10,6),(7.40,-2.68,12,.10,7),(11.1,-2.70,20,.17,8),(14.6,-2.68,16,.15,9),(11.15,-.08,12,.11,10),(14.5,-.08,14,.14,11),(9.2,-3.62,6,.05,12),(5.95,-3.3,7,.06,13),(12.3,-3.62,8,.06,14),(5.1,-5.3,14,.08,15),(8.6,-5.38,10,.07,16),(12.9,-5.32,16,.09,17)): capim(PLN,(x,y,HZ(x,y)),n,h,s,'#7f8a4a')
VZ=Peca('vizinhanca'); gr(VZ,lambda u,v:(-10+42*u,-6.55-14*v,-.075),8,6,'cimento','#8d877a',suja=0); gr(VZ,lambda u,v:(14.73+12*u,-6.62*v,-.05-.02*v),6,8,'cimento','#8d877a',suja=0)
bpy.context.scene.frame_set(1); OB=[]
for p in TODAS:
    if not p.b: continue
    o=fecha(p); OB.append(o)
    if hasattr(p,'pin'):   # pano: vermelho diz quanto está preso, e a cor vem toda da textura
        c=o.data.color_attributes['uso']; c.data.foreach_set('color',np.c_[p.pin,0*p.pin,0*p.pin,0*p.pin+1].ravel())
for m in bpy.data.materials:
    if m.name.startswith(('M_pf_felpa','M_pf_rede')):
        T=m.node_tree; b=T.nodes['Principled BSDF']; i=next(n for n in T.nodes if n.type=='TEX_IMAGE' and n.image.filepath.endswith('_cor.jpg')); T.links.new(i.outputs[0],b.inputs['Base Color']); [T.nodes.remove(n) for n in list(T.nodes) if n.type in('MIX','VERTEX_COLOR')]
json.dump(TEC,open(S+'tecidos.json','w')); tri={}
for o in OB: o.data.calc_loop_triangles(); tri[o.name]=len(o.data.loop_triangles)
print(sorted(tri.items(),key=lambda q:-q[1])[:24]); print('TOTAL',sum(tri.values())); bpy.ops.wm.save_as_mainfile(filepath='/tmp/pf/fileira.blend')
