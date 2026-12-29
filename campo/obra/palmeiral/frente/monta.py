# A frente do sobrado 14, 3,70 m de eixo a eixo (x -0,075 a 3,625), da parede ao portão. Medidas de campo/palmeiral/SOBRADO.md, -Y para o pátio, Z para cima. Porta, janela e cortina são do Interiores 2
import sys,os; AF=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AF,AF+'/..']; os.environ['PF_TEX']='/tmp/pf/ft'; import lib; import casas as CS; CS.X0['B']=0.; from coisas import *; from roupa import *; import cv2
S='/tmp/pf/ft/'; bpy.ops.wm.read_factory_settings(use_empty=True); r=random.Random(14); pinta_roupa(S); jx,jl,jp,ja=D['B']['janela']; px,pl,ph=D['B']['porta']; jp+=PI; ph+=PI; ESC.update(roupa=1)
def amostra(G,L,A): h,w=G.shape; return lambda u,v:float(cv2.remap(G,np.array([[u/L*(w-1)]],'f4'),np.array([[v/A*(h-1)]],'f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[0,0])
E0,E1=-.075,3.625; ZL=2.80
def lamina(p,nome,L,A,X,Z,pos,mat,buraco=lambda x,z:False,ox=0.,oz=0.):   # chapa com o relevo da pintura
    G=np.load(S+f'alt_{nome}.npy').astype('f4'); h,w=G.shape; U,W=np.meshgrid(X,Z,indexing='ij'); H=cv2.remap(G,((U-ox)/L*(w-1)).astype('f4'),((A-W+oz)/A*(h-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); vs=np.array([pos(x,z,a) for x,z,a in zip(U.ravel(),W.ravel(),H.ravel())]); n=len(Z); f=[];uv=[]; T=lambda i,j:((X[i]-ox)/L,(Z[j]-oz)/A)
    for i in range(len(X)-1):
        for j in range(n-1):
            if not buraco((X[i]+X[i+1])/2,(Z[j]+Z[j+1])/2): f.append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1)); uv.append([T(i,j),T(i+1,j),T(i+1,j+1),T(i,j+1)])
    p.add(vs,f,mat,'#ffffff',uv,True,0)
def eixo(a,b,cortes,q=.014): e=sorted({a,b,*cortes}); o=[]; [o.extend(np.linspace(u,w,max(1,int((w-u)/q))+1)[:-1]) for u,w in zip(e,e[1:])]; return np.array(o+[b])
# ===== parede da casa, com a quina comida nos vãos
pc=Peca('parede_casa'); X=eixo(E0,E1,[jx,jx+jl,px,px+pl]); Z=eixo(-.03,2.70,[jp,jp+ja,ph]); vao=lambda x,z:(jx<x<jx+jl and jp<z<jp+ja) or(px<x<px+pl and z<ph)
lamina(pc,'casa',3.7,2.75,X,Z,lambda x,z,a:(x,-a,z),'f_casa',vao,E0)
bx(pc,(jx+jl/2,-.028,jp-.020),(jl+.17,.115,.040),'cimento','#a39e92',.007,Rx(.05)); bx(pc,(px+pl/2,.055,PI-.018),(pl,.21,.036),'cimento','#8f897c',.006)
# degrau que ele fez: quina gasta no meio, onde todo mundo pisa
def deg(u,v): a=u*1.12+px+pl/2-.56; q=[(-.0,0.),(-.0,.082),(-.012,.090),(-.10,.091),(-.22,.090),(-.325,.087),(-.342,.076),(-.348,.05),(-.35,-.03)][int(round(v*8))]; g=math.exp(-((a-px-pl/2)/.22)**2); return (a+(.0),q[0]*(1+.012*dn((a*9,q[1]*20,1))),q[1]-(.010*g if q[0]<-.05 and q[1]>.06 else 0)+.0025*dn((a*7,q[0]*9,2)))
gr(pc,deg,60,8,'cimento','#a09a8d'); [gr(pc,lambda u,v:(px+pl/2+s*.56,-.35*u,-.03+.115*v),6,3,'cimento','#8d877a') for s in(-1,1)]
# ===== muro da esquerda, chapa dos dois lados; e a parede da vizinha por trás dele
mu=Peca('muro'); YM=-2.60; Xm=eixo(0,2.60,[]); Zm=eixo(-.04,1.55,[]); lamina(mu,'muro',4.3,1.6,Xm,Zm,lambda x,z,a:(a,-x,z),'f_muro'); gr(mu,lambda u,v:(-.13,YM*(1-u),1.55*v),4,2,'f_muro','#ffffff',lambda u,v:(u,v),suja=0)
gr(mu,lambda u,v:(lambda q,y:(q[0]+.004*dn((y*5,q[1]*9,3)),y,q[1]+.007*dn((y*2.3,1,4))+.003*dn((y*11,q[0]*20,5))))([(-.155,1.535),(-.158,1.572),(-.148,1.582),(-.065,1.596),(.020,1.584),(.030,1.574),(.027,1.535)][int(round(v*6))],YM*u),110,6,'cimento','#8a8576')
# muro da direita, mais baixo, com capa
gr(mu,lambda u,v:(3.55,YM*u,.80*v-.05),4,2,'f_muro','#ffffff',lambda u,v:(u,v*.5),suja=0); lamina(mu,'muro',4.3,1.6,eixo(1.5,4.1,[]),eixo(-.04,.80,[]),lambda x,z,a:(3.40-a,-(x-1.5),z),'f_muro'); gr(mu,lambda u,v:(lambda q,y:(q[0]+.003*dn((y*5,q[1]*9,3)),y,q[1]+.005*dn((y*2.3,1,4))+.003*dn((y*11,q[0]*20,5))))([(3.375,.785),(3.372,.815),(3.385,.826),(3.475,.836),(3.560,.826),(3.572,.815),(3.57,.785)][int(round(v*6))],YM*u),70,6,'cimento','#8a8576')
# ===== casa geminada: a vizinha da esquerda, ocre, dois andares; o da direita rebocou só embaixo
vz=Peca('vizinha_esquerda'); wx=(-1.525,-.525); wz=(1.12,2.16); hx=(-2.6,-1.525); lamina(vz,'viz',2.4,5.5,eixo(-2.47,E0,[wx[0],wx[1],-1.525],.02),eixo(-.03,5.46,[wz[0],wz[1],3.80,4.90],.02),lambda x,z,a:(x,.004-a,z),'f_viz',lambda x,z:(wx[0]<x<wx[1] and wz[0]<z<wz[1]) or(x<-1.525 and 3.8<z<4.9),-2.475)
bx(vz,(-1.025,-.028,1.10),(1.16,.11,.040),'cimento','#a39e92',.007); bx(vz,(-2.05,-.028,3.78),(1.2,.11,.040),'cimento','#a39e92',.007)
bx(vz,(-1.27,-.022,2.74),(2.39,.05,.13),'cimento','#8f8b80',.008)   # testa da laje dela
vd=Peca('vidro_vizinhos'); B0=CS.D['B']['janela']; CS.D['B']['janela']=[-1.525,1.0,1.02,1.04]; CS.janela_ferro(vz,vd,'B','#c8c2ae',(1,)); CS.D['B']['janela']=[-1.525,1.0,1.02,1.04]; CS.grade_flor(vz,'B','#4a5a50'); CS.D['B']['janela']=[-2.9,1.38,3.70,1.10]; CS.janela_ferro(vz,vd,'B','#c8c2ae',()); CS.D['B']['janela']=B0
for x0_,x1_,z0_,z1_,cc in((-1.6,-.45,1.0,2.3,'#b9a98a'),(-2.95,-1.45,3.7,5.0,'#8f9aa0')):
    gr(vz,lambda u,v:(x0_+(x1_-x0_)*u,.20+.022*math.sin(u*46+.8*math.sin(u*9)),z1_-(z1_-z0_)*v),110,3,'pano',cc,suja=0); bx(vz,((x0_+x1_)/2,.45,(z0_+z1_)/2),(x1_-x0_+.4,.02,z1_-z0_+.4),'casca','#0d0d0e',.001,suja=0)
    [bx(vz,q,t,'cimento','#8f897c',.002,suja=0) for q,t in(((x0_+.03,.10,(z0_+z1_)/2),(.06,.17,z1_-z0_)),((x1_-.03,.10,(z0_+z1_)/2),(.06,.17,z1_-z0_)))]
dr=Peca('vizinho_direita'); lamina(dr,'viz2',2.4,2.75,eixo(E1,6.02,[4.075,4.875],.02),eixo(-.03,2.70,[2.20],.02),lambda x,z,a:(x,.006-a,z),'f_viz2',lambda x,z:4.075<x<4.875 and z<2.20,E1)
bx(dr,(4.475,.09,1.15),(.80,.03,2.10),'casca','#a9aaa6',.004); [bx(dr,(4.13+.0985*i,.070,1.15),(.092,.014,1.95),'casca','#b4b5b0',.003) for i in range(8)]; [bx(dr,(q,.07,1.12),(.05,.116,2.17),'casca','#9c9d99',.003) for q in(4.10,4.85)]; bx(dr,(4.475,.07,2.18),(.8,.12,.05),'casca','#9c9d99',.003); bx(dr,(4.475,-.10,.045),(1.0,.30,.13),'cimento','#8f897c',.012)
bx(dr,(4.83,-.035,2.75),(2.41,.09,.15),'cimento','#8f8a7e',.008); parede_bloco(dr,(E1+.01,.055),(6.02,.055),2.84,lambda u:2.62,17,lambda u,z:False)
q0=random.Random(8)
for i,b_ in enumerate(dr.b):   # tijolo de fornada diferente, um quebrado, massa que escorreu
    if b_[2]=='tijolo': v,f,m,c,*rs=b_; k=q0.random(); dr.b[i]=(v+np.array([0,q0.gauss(0,.003),0]),f,m,np.clip(np.asarray(c)*lin('#cdb5a6')*(q0.uniform(.55,1.) if k>.14 else .36)*np.array([1,q0.uniform(.92,1.10),q0.uniform(.85,1.15)]),0,1),*rs)
for k_ in range(26): xq,zq=q0.uniform(3.85,5.9),q0.uniform(2.95,5.3); gr(dr,lambda u,v:(xq+(u-.5)*q0.uniform(.05,.16)*0+(u-.5)*(.04+.10*((k_*7)%5)/5)*(1-.5*v),.0068-.004*math.sin(pi*u)*math.sin(pi*v),zq-(.03+.16*((k_*3)%7)/7)*v),6,8,'cimento','#a39d90')
bx(dr,(E1+.10,.05,4.15),(.17,.12,2.62),'cimento','#8b867a',.01); bx(dr,(4.83,.05,5.55),(2.41,.14,.17),'cimento','#8f8a7e',.01)
bx(vz,(-1.27,.075,5.50),(2.39,.145,.10),'cimento','#8a7f66',.004)
# ===== em cima: testa da laje, parede do quarto, janela dele
cm=Peca('parede_cima'); jc=[.775,1.40,3.80,1.10]; Zc=eixo(ZL-.005,5.44,[jc[2],jc[2]+jc[3]]); lamina(cm,'cima',3.7,2.66,eixo(E0,E1,[jc[0],jc[0]+jc[1]]),Zc,lambda x,z,a:(x,-a,z),'f_cima',lambda x,z:jc[0]<x<jc[0]+jc[1] and jc[2]<z<jc[2]+jc[3],E0,ZL)
def testa(u,v): x=E0+(E1-E0)*u; q=[(-.0,2.662),(-.052,2.664),(-.057,2.672),(-.057,2.805),(-.050,2.816),(.0,2.824)][int(round(v*5))]; t=.004*dn((x*6,q[1]*18,1))+.0025*dn((x*21,q[1]*40,2)); ta=.0028*(abs(((x/.62)%1)-.5)>.488); return (x,q[0]-(t+ta if 0<v<1 else 0)+(.012*max(0,dn((x*4.3,1,7))-.32)/.2 if q[1]<2.68 else 0),q[1]+.004*dn((x*3,2,5)))
lj=Peca('laje'); gr(lj,testa,230,5,'cimento','#99948a',suja=.4)
for a_,b_,c_,t_ in((jc[0],None,0,0),(jc[0]+jc[1],None,0,0)): gr(cm,lambda u,v:(a_,.15*u-.002,jc[2]+jc[3]*v),3,20,'reboco','#7f9a95',suja=0)
for z_ in(jc[2],jc[2]+jc[3]): gr(cm,lambda u,v:(jc[0]+jc[1]*u,.15*v-.002,z_),20,3,'reboco','#7f9a95',suja=0)
bx(cm,(jc[0]+jc[1]/2,-.028,jc[2]-.020),(jc[1]+.17,.115,.040),'cimento','#a39e92',.007,Rx(.05))
jn=Peca('janela_cima'); vj=Peca('vidro_janela_cima'); CS.D['B']['janela']=[jc[0],jc[1],jc[2]-PI,jc[3]]; CS.janela_ferro(jn,vj,'B','#b9b7a9',(0,3)); CS.D['B']['janela']=B0
qp=Peca('quarto_cima_provisorio'); zq0,zq1=2.90,5.30
for a_,b_ in(((.075,.15),(.075,3.55)),((3.475,.15),(3.475,3.55)),((.075,3.55),(3.475,3.55))): gr(qp,lambda u,v:(a_[0]+(b_[0]-a_[0])*u,a_[1]+(b_[1]-a_[1])*u,zq0+(zq1-zq0)*v),10,8,'reboco','#a9b4ab',suja=0)
for zz_ in(zq0,zq1): gr(qp,lambda u,v:(.075+3.4*u,.15+3.4*v,zz_),6,6,'reboco','#b9b5a9',suja=0)
tb(qp,[(jc[0]-.12,.25,5.02),(jc[0]+jc[1]+.12,.25,5.02)],.009,'zinco','#ffffff',10); [gr(qp,lambda u,v:(xa_+(xb_-xa_)*(u+.05*math.sin(v*3)*(1-u)),.25+.026*math.sin(u*n_*6.28+.7*math.sin(u*7))*(.5+.5*v),5.01-1.30*v),n_*14,16,'pano','#8d8b7c',suja=0) for xa_,xb_,n_ in((jc[0]-.08,jc[0]+.42,6),(jc[0]+1.02,jc[0]+jc[1]+.08,5))]; bx(qp,(2.0,3.25,3.85),(1.3,.5,1.9),'madeira','#7a6a54',.01); bx(qp,(2.0,2.99,3.85),(.008,.01,1.8),'casca','#1a1512',.001)
tp=Peca('tampa_provisoria'); gr(tp,lambda u,v:(.075+3.40+.001,.15+4.75*u,PI+2.58*v),6,4,'reboco','#a9b4ab',suja=0)   # onde ficava o quarto terreo
# ===== chão
ch=Peca('chao'); G=np.load(S+'alt_chao.npy').astype('f4'); h_,w_=G.shape; xs=np.linspace(-1,6.4,w_); ys=np.linspace(0,6.6,h_); vs=np.stack([np.repeat(xs,h_),-np.tile(ys,w_),G.T.ravel()],-1); k=lambda i,j:i*h_+j; ch.add(vs,[(k(i,j),k(i,j+1),k(i+1,j+1),k(i+1,j)) for i in range(w_-1) for j in range(h_-1)],'f_chao','#ffffff',[[((xs[a]+1)/7.4,1-ys[b]/6.6) for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j))] for i in range(w_-1) for j in range(h_-1)],True,0)
def HZ(x,y): return float(G[int(np.clip(round(-y/6.6*(h_-1)),0,h_-1)),int(np.clip(round((x+1)/7.4*(w_-1)),0,w_-1))])
z=HZ(2.86,-1.90); fe=Peca('ferragem'); _dx=2.86-3.28; tb(fe,curva([(3.21+_dx,-1.90,z-.01),(3.212+_dx,-1.902,z+.016),(3.24+_dx,-1.905,z+.030),(3.32+_dx,-1.906,z+.028),(3.348+_dx,-1.902,z+.014),(3.35+_dx,-1.90,z-.01)],5),.0062,'ferro','#5a3a28',10)
# ===== frente: mureta baixa e portão de ferro de duas folhas, abertas para dentro
fm=Peca('mureta_portao'); 
for a,b,n in((.03,.90,0),(2.72,3.42,2)):
    Xq=eixo(a,b,[]); [lamina(fm,'muro',4.3,1.6,np.linspace(.1+n*.6,.1+n*.6+(b-a)*.9,len(Xq)),eixo(-.12,.74,[]),(lambda s:lambda x,z,q:(a+(x-.1-n*.6)/.9,YM+s*(.06+q),z))(s),'f_muro') for s in(-1,1)]; bx(fm,((a+b)/2,YM,.755),(b-a+.03,.195,.045),'cimento','#8d8778',.012)
for x in(.88,2.72): bx(fm,(x,YM,.50),(.17,.17,1.24),'reboco','#8f8a7e',.012); bx(fm,(x,YM,1.135),(.21,.21,.045),'cimento','#8d8778',.014)
hm=Peca('hidrometro'); hx,hz=3.09,.34; yh=YM-.070; bx(hm,(hx,yh,hz),(.40,.05,.30),'cimento','#8f897c',.006); bx(hm,(hx,yh-.026,hz),(.33,.008,.23),'zinco','#b5b9b6',.003); [bx(hm,(hx,yh-.031,hz+.055-.022*i),(.20,.004,.007),'casca','#17181a',.0005) for i in range(4)]; tor(hm,[(0,.009),(.005,.009),(.006,0)],(hx+.14,yh-.030,hz),(0,-1,0),'zinco','#8f8f8c',12); letra(hm,'ÁGUA',(0,0),.030,lambda u,w:(hx+u,yh-.0305,hz-.075+w),'casca','#2f4a55','hammersmith-one-400-normal',gasto=.6,s=3,passo=.008)
pt=Peca('portao'); 
def folha_portao(x0,s,ang):
    c0='#3a4b50'; Ra=Rz(ang); O=np.array([x0,YM+.02,0]); W=lambda u,z:O+Ra@np.array([s*u,0,0])+np.array([0,0,z]); 
    for u in(.02,.74): bx(pt,W(u,.545),(.030,.030,.87),'ferro',c0,.002,Ra)
    for zz in(.14,.45,.95): bx(pt,W(.38,zz),(.72,.026,.030),'ferro',c0,.002,Ra)
    for i in range(6): tb(pt,[W(.125+.102*i,.14),W(.125+.102*i,1.03+.035*math.sin(pi*(i+.5)/6))],.0065,'ferro',c0,8); tor(pt,[(0,.0065),(.010,.012),(.045,.001)],W(.125+.102*i,1.028+.035*math.sin(pi*(i+.5)/6)),(0,0,1),'ferro',c0,10)
    bx(pt,W(.38,.295),(.70,.003,.29),'ferro',lin(c0)*.9,.0008,Ra); [tb(pt,[W(-.02,q),W(.0,q)],.012,'ferro','#2b2422',10) for q in(.26,.86)]
folha_portao(.975,1,1.52); folha_portao(2.625,-1,-1.50)
# ===== ferro e metal da parede
lz=Peca('lampada_porta'); lx=px+pl/2; tor(lz,[(0,.043),(.010,.043),(.016,.036),(.030,.030),(.032,0)],(lx,-.0,2.46),(0,-1,0),'casca','#d6cfbd',26); tb(lz,curva([(lx,-.02,2.46),(lx,-.07,2.468),(lx,-.10,2.450)],5),.0085,'casca','#1e1f21',10); tor(lz,[(0,.018),(.006,.021),(.045,.022),(.048,.016)],(lx,-.10,2.452),(0,0,-1),'casca','#1a1a1c',22); al=Peca('aceso_porta'); tor(al,[(0,.013),(.012,.015),(.030,.027),(.052,.031),(.072,.026),(.084,.012),(.087,0)],(lx,-.10,2.404),(0,0,-1),'aceso_b','#ffffff',24,suja=0)
fi=Peca('fios'); fio(fi,[(lx,-.012,2.47),(lx+.02,-.010,2.52),(lx+.05,-.012,2.60),(lx+.22,-.014,2.635),(1.32,-.012,2.60),(1.33,-.010,2.52)],.0034,'#c9c5b6'); tb(fi,[(1.33,-.002,2.52),(1.33,-.012,2.50)],.012,'casca','#c5c2b6',10); [tb(fi,[(q,-.002,2.645),(q,-.018,2.641),(q,-.016,2.626),(q,-.002,2.624)],.0016,'zinco','#ffffff',4) for q in(1.02,)]
# torneira que pinga e a mangueira mal enrolada
tx=3.10; tb(fe,[(tx,-.012,.90),(tx,-.012,.66)],.0105,'casca','#7d5a40',12); tb(fe,curva([(tx,-.012,.66),(tx,-.014,.635),(tx,-.035,.628),(tx,-.060,.628)],4),.0115,'casca','#7d5a40',12); tor(fe,[(-.0,.017),(.012,.017),(.014,.012),(.060,.012),(.062,.014),(.072,.014)],(tx,-.055,.628),(0,-1,0),'cromo','#ffffff',20); tb(fe,curva([(tx,-.118,.628),(tx,-.138,.622),(tx,-.146,.600),(tx,-.146,.585)],4),.0095,'cromo','#ffffff',12); tb(fe,[(tx,-.098,.636),(tx,-.098,.668)],.006,'cromo','#ffffff',10); tb(fe,[(tx-.028,-.098,.672),(tx+.028,-.098,.668)],.0052,'cromo','#ffffff',8)
mg=Peca('mangueira'); c='#4b6b3c'; P=[(tx,-.146,.598),(tx,-.148,.54),(tx+.02,-.16,.40),(tx+.05,-.20,.22)]
rq=random.Random(5); 
for k_ in range(41): a=1.2+k_*2*pi/11; R_=.150+.014*math.sin(k_*1.7)+rq.gauss(0,.005); xq,yq=tx+.04+R_*math.cos(a)*1.12,-.40+R_*math.sin(a)*.80; P.append((xq,yq,HZ(xq,yq)+.012+.0155*min(3,k_/11)+.004*math.sin(k_*2.3)))
P+=[(2.86,-.74,HZ(2.86,-.74)+.013),(2.70,-1.0,HZ(2.7,-1.)+.012),(2.52,-1.10,HZ(2.52,-1.1)+.012),(2.33,-1.02,HZ(2.33,-1.02)+.013),(2.18,-1.12,HZ(2.18,-1.12)+.012)]; Q=curva(P,7); tb(mg,Q,.0105,'casca',c,12); tor(mg,[(-.012,.0125),(.0,.0135),(.012,.0125)],(tx,-.147,.572),(0,0,1),'zinco','#ffffff',14)
# ===== caixa de correio de casinha: tábua de caixote, telhado, chaminé de rolha, janela riscada
ct=Peca('correio'); qx,qz=1.70,1.33
for k_ in range(4): bx(ct,(qx-.105+.07*k_,-.142+r.gauss(0,.0008),qz-.01),(.0685,.010,.20+r.gauss(0,.002)),'madeira',lin('#b5a68e')*r.uniform(.80,1.08),.0015,Ry(r.gauss(0,.004)))
for s in(-1,1): bx(ct,(qx+s*.139,-.072,qz-.01),(.010,.135,.20),'madeira',lin('#a59880')*r.uniform(.85,1.05),.0015)
bx(ct,(qx,-.072,qz-.112),(.30,.155,.012),'madeira','#9a7e59',.0015); gr(ct,lambda u,v:(qx+(-.142+.284*u)*(1-v),-.1465,qz+.090+.098*v),10,5,'madeira','#b5a68e')
for s in(-1,1):
    for k_ in range(5): t=(k_+.5)/5; bx(ct,(qx+s*(.180*(1-t)+.010),-.077,qz+.077+.120*t),(.052,.188+r.gauss(0,.002),.006),'madeira',lin('#7a4a3e')*r.uniform(.75,1.15),.001,Ry(s*.60)@Ry(-s*.03))
bx(ct,(qx+.075,-.06,qz+.185),(.026,.026,.075),'madeira','#8c6a4c',.003); bx(ct,(qx,-.1480,qz+.045),(.17,.003,.016),'casca','#0c0b0a',.0004); bx(ct,(qx,-.152,qz+.062),(.19,.013,.007),'madeira','#7d3a2c',.0015,Rx(.3)); 
for a_ in(-.055,.055): bx(ct,(qx+a_,-.1478,qz-.050),(.040,.002,.045),'casca','#c9a24a',.0004); bx(ct,(qx+a_,-.1492,qz-.050),(.004,.002,.048),'madeira','#7d3a2c',.0004); bx(ct,(qx+a_,-.1492,qz-.050),(.044,.002,.004),'madeira','#7d3a2c',.0004)
letra(ct,'cartas',(0,0),.036,lambda u,w:(qx+u,-.1478,qz-.004+w),'casca','#3a241a','caveat-brush-400-normal' if os.path.exists(LET+'caveat-brush-400-normal.ttf') else 'hammersmith-one-400-normal',gasto=.75,s=2,passo=.008); [parafuso(ct,(qx+a_,-.1475,qz+b_),(0,-1,0),.0028,'#6a4a38') for a_ in(-.125,-.055,.02,.09,.128) for b_ in(-.095,.075)]
bx(ct,(qx+.02,-.148,qz+.046),(.105,.045,.0012),'casca','#d8d3c4',.0002,Rx(.55)@Ry(.05))   # carta que não coube
# número em dois azulejos que sobraram da obra de alguém
nu=Peca('numero'); 
for k_,(t_,a_) in enumerate((('1',.02),('4',-.03))): cx_=qx-.052+.104*k_; Ra=Ry(a_); bx(nu,(cx_,-.0045,1.765),(.098,.009,.098),'casca','#c9c6b8',.0006,Ra); letra(nu,t_,(0,0),.085,lambda u,w:tuple(np.array([cx_,-.0094,1.765])+Ra@np.array([u,0,w])),'casca','#23415a','cinzel-600-normal')
# ===== a porta dele por fora: ele fechou a chapa com ripa dobrada e três vidros, do mesmo jeito do lado de dentro
pf=Peca('porta_por_fora',(.406,.115,.10)); xa,lw=.406,.738; yo=.098; Cp='#46564e'; k0=len(pf.b); gr(pf,lambda u,v:(xa+lw*u,yo-.0012,.112+2.052*v),24,60,'f_porta','#ffffff',suja=0)
def gasta(k0):
    for i in range(k0,len(pf.b)):
        v,f,m,cs,*rs=pf.b[i]
        if m!='ferro': continue
        cs=np.array(cs).copy()
        for j,q in enumerate(v): pe_=max(0,1-(q[2]-.1)/.35); ma=math.exp(-((q[0]-1.06)/.10)**2-((q[2]-1.10)/.18)**2); t=1+.22*dn((q[0]*3,q[2]*2.2,3))-.42*pe_*(.6+.8*dn((q[0]*7,q[2]*7,4)))-.22*ma; cs[j]=cs[j]*max(.25,t)*np.array([1,1-.05*pe_,1-.14*pe_])
        pf.b[i]=(v,f,m,cs,*rs)
for i in range(11): zz=.10+.16+i*.122+(.42 if i>7 else 0)+.049; bx(pf,(xa+lw/2,yo-.005,zz),(lw-.13,.010,.098),'ferro',Cp,.0045,Rx(r.gauss(0,.006)))
for k_ in range(3):
    zz=.10+1.19+k_*.125; bx(pf,(xa+lw/2,yo-.0035,zz+.035),(lw-.20,.003,.070),'vidro_canelado','#ffffff',.0008,suja=0); [bx(pf,(xa+lw/2,yo-.006,q),(lw-.17,.012,.014),'ferro',Cp,.003) for q in(zz-.005,zz+.075)]; [bx(pf,(xa+lw/2+s*(lw-.19)/2,yo-.006,zz+.035),(.014,.012,.096),'ferro',Cp,.003) for s in(-1,1)]

for i in range(k0,len(pf.b)):
    v,f,m,cs,uv,li,su=pf.b[i]
    if m in('ferro','f_porta'): pf.b[i]=(v,f,'f_porta',np.ones((len(v),3)),[[((v[j][0]-xa)/lw,(v[j][2]-.112)/2.052) for j in q] for q in f],li,0)
xm=xa+lw-.05; bx(pf,(xm,yo-.003,1.12),(.035,.006,.20),'cromo','#ffffff',.002); tb(pf,curva([(xm,yo-.003,1.15),(xm,yo-.045,1.15),(xm-.02,yo-.052,1.15),(xm-.115,yo-.048,1.147)],5),.0085,'cromo','#ffffff',10); tor(pf,[(0,.0085),(.003,.0085),(.003,0)],(xm,yo-.005,1.065),(0,-1,0),'cromo','#ffffff',14); bx(pf,(xm,yo-.0088,1.063),(.002,.002,.009),'casca','#050505',.0002); tor(pf,[(0,.016),(.004,.016),(.007,.011),(.007,0)],(xm,yo-.001,1.72),(0,-1,0),'cromo','#ffffff',18)
# caneca de ágata esquecida no banco, com água da chuva
cg_=Peca('caneca'); 
# ===== banquinho de sobra de caibro, com a espada-de-são-jorge do lado da porta
bc=Peca('banquinho'); bxq,byq=1.62,-.27; hb=min(HZ(bxq+a_,byq+b_) for a_ in(-.2,.2) for b_ in(-.12,.12))
for k_ in range(3): bx(bc,(bxq+r.gauss(0,.004),byq-.105+.105*k_,hb+.408+r.gauss(0,.0012)),(.50+r.gauss(0,.006),.098,.024),'madeira',lin(['#9d8a70','#b19b7c','#8d7a61'][k_]),.004,Ry(r.gauss(0,.005))@Rz(r.gauss(0,.008)))
for s in(-1,1): bx(bc,(bxq+s*.19,byq,hb+.375),(.040,.30,.044),'madeira','#8d7a61',.003); [bx(bc,(bxq+s*.19,byq+e*.115,hb+.177),(.042,.046,.36),'madeira',lin('#97836a')*r.uniform(.85,1.05),.003,Rx(-e*.07)) for e in(-1,1)]
bx(bc,(bxq,byq+.02,hb+.14),(.36,.036,.030),'madeira','#8d7a61',.003); [parafuso(bc,(bxq+s*.19,byq-.105+.105*k_+e,hb+.4205),(0,0,1),.0036,'#6b5a4c') for s in(-1,1) for k_ in range(3) for e in(-.02,.024)]
zc=hb+.4205; tor(cg_,[(0,0),(0,.036),(.004,.040),(.070,.041),(.074,.043),(.076,.041),(.074,.0385),(.008,.037),(.006,0)],(bxq-.11,byq-.03,zc),(0,0,1),'casca','#cfcbbd',30); tor(cg_,[(.0725,.0425),(.0775,.0432),(.0772,.039)],(bxq-.11,byq-.03,zc),(0,0,1),'casca','#2b4358',30); tb(cg_,curva([(bxq-.150,byq-.03,zc+.060),(bxq-.178,byq-.034,zc+.052),(bxq-.176,byq-.034,zc+.026),(bxq-.149,byq-.03,zc+.018)],5),.0040,'casca','#cfcbbd',8)
# ---------- planta de verdade: ponta seca, furo, mancha, pó
def folhav(p,b,d,L,w,cai,cor,seed,forma='fita',torce=0.,nx=4,ny=16,seco=.18,furos=1,fecha_=.3,onda=.0,uvq=1.):
    q=random.Random(seed); b=np.array(b,float); d=np.array(d,float); d/=np.linalg.norm(d); s=np.cross(d,(0,0,1)); s=s/(np.linalg.norm(s)+1e-9) if np.linalg.norm(s)>.05 else np.array([1.,0,0]); vs=[];cs=[]; c0=lin(cor); sec=lin('#8a6a3e'); ps=[]; o=b.copy(); pt=seco*q.uniform(.3,1.6); poe_=lin('#8d8672')
    for i in range(ny+1):
        u=i/ny; ww=w*({'fita':(1-u**3.2)**.75*(.70+.30*min(1,u*3)),'oval':max(.03,math.sin(pi*(u*.95+.03))**.7),'coracao':max(.03,math.sin(pi*min(1,u*.93+.07))**.72*(1.16-.56*u))}[forma]); a=torce*u; s2=s*math.cos(a)+np.cross(d,s)*math.sin(a); up=np.cross(s2,d)
        for j in range(nx+1):
            v=j/nx*2-1; rr=1+.05*dn((u*9,v*3,seed)); vs.append(o+s2*v*ww/2*rr+up*(abs(v)**1.3*ww*fecha_*.5+onda*ww*math.sin(u*17+v*2+seed)*abs(v))); m=max(0,min(1,(u-(1-pt))/max(.04,pt*.5)+.8*dn((u*7,v*2.2,seed*1.3)))) ; m=max(m,max(0,min(1,(abs(v)-.80)/.2*(.4+1.6*dn((u*6,v,seed+9)))))); mn=max(0,min(1,(dn((u*8,v*2.5,seed*2.1))-.42)*6)); k=(.86+.22*u)*(1.10 if abs(v)<.2 else 1)*(1+.18*dn((u*4,v*2,seed))); cc=c0*k; cc=cc*(1-.7*mn)+sec*.7*.7*mn; cc=cc*(1-m)+sec*(.7+.5*dn((u*20,v*4,2)))*m; pz=.16*max(0,up[2]); cc=cc*(1-pz)+poe_*pz; cs.append(cc)
        if i<ny: d=d+np.array([0,0,-cai/ny*(1+u)]); d/=np.linalg.norm(d); o=o+d*L/ny
    f=[(i*(nx+1)+j,i*(nx+1)+j+1,(i+1)*(nx+1)+j+1,(i+1)*(nx+1)+j) for i in range(ny) for j in range(nx)]
    for _ in range(furos): 
        if q.random()<.6: i,j=q.randrange(2,ny-2),q.choice((0,nx-1,q.randrange(nx))); f[i*nx+j]=None
    k_=[t for t in range(len(f)) if f[t]]; p.add(vs,[f[t] for t in k_],'folha',np.clip(np.array(cs),0,1),[[((t%nx+a)/nx*.4,(t//nx+e)/ny*L/.3) for a,e in((0,0),(1,0),(1,1),(0,1))] for t in k_],True,0); return o
def espadav(p,c,z,n,L,seed):
    q=random.Random(seed)
    for k_ in range(n):
        a=q.uniform(0,6.28); d=q.uniform(0,.055); l=L*q.uniform(.38,1.05); w=q.uniform(.040,.060); folhav(p,(c[0]+d*math.cos(a),c[1]+d*math.sin(a),z-.015),(math.cos(a)*.17,math.sin(a)*.17,1),l,w,q.uniform(.02,.12) if k_ else .9,'#6f8a52',seed*31+k_,'fita',q.uniform(-1.8,1.8),4,22,.10,1 if k_%3==0 else 0,.55)
        v,f,m,cs,uv,li,su=p.b[-1]; cs=cs.copy(); 
        for i in range(23): g_=.48 if math.sin(i*1.35+a*3+1.1*math.sin(i*.7+a))>.15 else 1.; cs[i*5+1:i*5+4]*=g_; cs[i*5]=cs[i*5]*.3+lin('#b7ab5c')*.7; cs[i*5+4]=cs[i*5+4]*.3+lin('#b7ab5c')*.7
        p.b[-1]=(v,f,m,cs,uv,li,su)
def boldo(p,c,z,seed,n=9,H=.34):   # boldo: caule quadrado, folha gorda aveludada, embaixo já amarelou
    q=random.Random(seed)
    for k_ in range(n):
        a=k_*2.399; h=H*q.uniform(.55,1.1); t=[(c[0]+.02*math.cos(a),c[1]+.02*math.sin(a),z-.01),(c[0]+.06*math.cos(a),c[1]+.06*math.sin(a),z+h*.5),(c[0]+(.09+.04*q.random())*math.cos(a+.2),c[1]+(.09+.04*q.random())*math.sin(a+.2),z+h)]; Q=curva(t,6); tb(p,Q,[.0042*(1-.5*i/len(Q)) for i in range(len(Q))],'folha','#7a7d55',6,suja=0)
        for i in range(3,len(Q),2):
            for e in(0,1): b_=i*1.3+e*pi+a; vel=1-(i/len(Q)); l=q.uniform(.045,.085)*(1.1-.3*(i/len(Q))); folhav(p,Q[i],(math.cos(b_),math.sin(b_),.35-.7*vel),l,l*.72,.9+vel,lin('#86986a')*q.uniform(.8,1.12)*(np.array([1.45,1.15,.7]) if vel>.62 and q.random()<.45 else 1),seed*77+k_*20+i*2+e,'oval',q.uniform(-.4,.4),4,7,.08,int(q.random()<.35),.35,.05)
def latav(p,c,rq,h,cor,seed,faixa,furo=True):   # lata de tinta pintada à mão, com terra que espirrou e raiz pelo furo
    k0=len(p.b); zt=lata(p,c,rq,h,cor,seed,faixa); v,f,m,cs,uv,li,su=p.b[k0]; cs=np.array(cs).copy()
    for i,q in enumerate(v): t=(q[2]-c[2])/h; a=math.atan2(q[1]-c[1],q[0]-c[0]); m_=max(0,min(1,(.42-t)*1.6+.9*dn((a*3,t*6,seed))))*.75; cs[i]=cs[i]*(1-m_)+lin('#5a4632')*m_
    p.b[k0]=(v,f,m,cs,uv,li,su); [tb(p,[(c[0]+rq*math.cos(a),c[1]+rq*math.sin(a)*0-0+rq*math.sin(a),c[2]+h*(1-w)) for a,w in((s*.0+t_,.02+.16*math.sin(t_)**2) for t_ in np.linspace(0,pi,2))],.0,'ferro') if 0 else None for s in(1,)]
    A=[(c[0]+(rq+.004)*math.cos(t_)*1.0,c[1]+(rq+.004)*math.sin(t_)*1.0,c[2]+h*.93-.55*h*math.sin(t_)**1.3) for t_ in np.linspace(0,pi,22)]; A=[(x,2*c[1]-y,z_) for x,y,z_ in A]; tb(p,A,.0016,'zinco','#ffffff',5)
    if furo: [tb(p,curva([(c[0]+rq*.7,c[1]-rq*.72,c[2]+.012),(c[0]+rq*.9+.02*k_,c[1]-rq*.95-.01,c[2]+.010),(c[0]+rq+.045,c[1]-rq-.02*k_,c[2]+.004)],5),[.0022*(1-.05*i) for i in range(11)],'folha','#b3a27e',5,suja=0) for k_ in range(3)]
    return zt
pl_=Peca('plantas'); y_=-.20; x_=2.27; zz=latav(pl_,(x_,y_,HZ(x_,y_)),.118,.265,'#d2cdbd',4,'#5b7f86'); espadav(pl_,(x_,y_),zz,13,.62,3); x_,y_=2.60,-.17; zz=latav(pl_,(x_,y_,HZ(x_,y_)),.092,.185,'#a83a2b',7,None); boldo(pl_,(x_,y_),zz,5)
x_,y_=.17,-1.02; zz=latav(pl_,(x_,y_,HZ(x_,y_)),.118,.25,'#b98a35',11,'#d2cdbd'); boldo(pl_,(x_,y_),zz,12,12,.42)
bx(pl_,(2.50,-.20,HZ(2.5,-.2)-.004),(.0,.0,.0),'cimento') if 0 else None
# jiboia da vizinha que passou para o lado dele
def ramo(P,seed):
    q=random.Random(seed); Q=curva(P,8); tb(pl_,Q,.0030,'folha','#6f7a45',5,suja=0)
    for i in range(1,len(Q)-1,2): t=Q[i+1]-Q[i]; b_=q.uniform(-1.1,1.1); d=np.array([.55*math.cos(b_)+.25,math.sin(b_),q.uniform(-.2,.4)]); e=Q[i]+d/np.linalg.norm(d)*q.uniform(.03,.06); tb(pl_,[Q[i],(Q[i]+e)/2+np.array([0,0,.010]),e],.0015,'folha','#8a9550',4,suja=0); l=q.uniform(.065,.12); folhav(pl_,e,(d[0]*.7,d[1]*.7,-.30),l,l*.74,.9,lin('#6d8c3c')*q.uniform(.7,1.2)*(np.array([1.6,1.3,.8]) if q.random()<.13 else 1),seed*99+i,'coracao',q.uniform(-.5,.5),4,8,.10,int(q.random()<.3),.28,.03)
for k_,(y0_,dy,H) in enumerate(((-1.55,.25,.55),(-1.72,-.10,.85),(-1.90,-.35,.42),(-2.02,.05,.68),(-1.35,.12,.30))): ramo([(-.45,y0_,1.40),(-.22,y0_+.02,1.62),(-.05,y0_+dy*.2,1.632),(.055,y0_+dy*.4,1.56),(.060,y0_+dy*.7,1.60-H*.55),(.050,y0_+dy,1.60-H)],40+k_)
# mato onde tem terra e água: canto, junta, pé do portão; e folha que o vento trouxe
rm=random.Random(77)
def tufo(x,y,n,h,s,cor='#6b8040'):
    for i in range(n): a=rm.uniform(0,6.28); folhav(pl_,(x+rm.gauss(0,.014),y+rm.gauss(0,.014),HZ(x,y)-.004),(math.cos(a)*.7,math.sin(a)*.7,1),h*rm.uniform(.4,1.2),rm.uniform(.003,.0065),rm.uniform(.5,1.7),lin(cor)*rm.uniform(.6,1.2),s*50+i,'fita',rm.uniform(-1,1),2,6,.25,0,.3)
for k_,(x,y,n,h) in enumerate(((.05,-.05,22,.17),(.04,-.62,12,.10),(.06,-1.95,20,.14),(.05,-2.45,30,.20),(.10,-2.72,18,.13),(1.10,-1.12,7,.05),(1.10,-1.42,9,.06),(1.10,-2.5,11,.08),(3.34,-.95,14,.11),(3.33,-1.7,16,.12),(3.36,-2.4,26,.18),(2.90,-.03,9,.09),(3.33,-.05,22,.16),(2.72,-2.72,16,.12),(.7,-2.5,12,.10),(2.30,-1.34,6,.05),(.45,-1.345,8,.06),(1.75,-1.34,5,.04),(3.1,-2.75,14,.11),(1.9,-2.655,5,.04))): tufo(x,y,n,h,k_)
fl=Peca('folhas_caidas')
for k_ in range(64):
    q_=rm.random(); x,y=(rm.uniform(.05,.40),rm.uniform(-2.5,-.1)) if q_<.35 else (rm.uniform(1.3,3.3),-.06-abs(rm.gauss(0,.08))) if q_<.5 else (rm.uniform(3.0,3.36),rm.uniform(-2.5,-.3)) if q_<.65 else (rm.uniform(.2,3.3),rm.uniform(-5.5,-2.7)) if q_<.82 else (rm.uniform(.3,3.3),rm.uniform(-2.5,-.5))
    if px<x<px+pl+.2 and y>-.5: continue
    a=rm.uniform(0,6.28); l=rm.uniform(.03,.075); k0=len(fl.b); folhav(fl,(0,0,0),(1,0,.06),l,l*rm.uniform(.4,.62),rm.uniform(-.1,.35),['#8a6a34','#6d4a28','#9a8238','#66662f'][k_%4],900+k_,'oval',rm.uniform(-.4,.4),4,8,.35,1,rm.uniform(.05,.35),.03); v,*rs=fl.b[k0]; v=v@Rz(a).T+np.array([x,y,0]); v[:,2]+=max(HZ(p_[0],p_[1])-p_[2] for p_ in v[::3])*1.+.0004-0; dz=min(p_[2]-HZ(p_[0],p_[1]) for p_ in v); v[:,2]-=dz-.0003; fl.b[k0]=(v,*rs)
# vassoura encostada no muro, capacho, tijolo quebrado que segura o portão
vr=Peca('vassoura'); a_=np.array([.115,-.36,HZ(.12,-.36)+.150]); b_=np.array([.030,-.30,1.40]); tb(vr,[a_,b_],.0108,'madeira','#a98f68',12); bx(vr,a_-np.array([0,0,.005]),(.045,.27,.045),'casca','#7a2d28',.008,Ry(-.06)); rv=random.Random(2); [tb(vr,[a_+np.array([w,u,-.024]),a_+np.array([w*1.3+rv.gauss(0,.003)+.006,u*1.10+rv.gauss(0,.004),-.09]),a_+np.array([w*1.6+rv.gauss(0,.006)+.016,u*1.16+rv.gauss(0,.006),-.148+rv.random()*.008])],.0010,'casca',['#a8924a','#8f7a3c'][k_%2],3) for k_,(u,w) in enumerate((u,w) for u in np.linspace(-.125,.125,38) for w in(-.016,-.008,0,.008,.016))]
cp=Peca('capacho'); rc=random.Random(4); cy=-.185; gr(cp,lambda u,v:(px+pl/2+(-.29+.58*u),cy+(-.135+.27*v),.0925+.010*(min(u,1-u,v,1-v)>.001)+.004*max(0,u-.88)/.12*max(0,v-.7)/.3*6),40,20,'pano','#5a4a38')
for _ in range(2600): u,v=rc.random(),rc.random(); x,y=px+pl/2+(-.285+.57*u),cy+(-.13+.26*v); g_=math.exp(-((x-px-pl/2)/.11)**2-((y-cy)/.08)**2); zz=.100+.0; a=rc.uniform(0,6.28); h=rc.uniform(.007,.013)*(1-.6*g_); q=np.array([x,y,zz]); cp.add([q+np.array([.0012*math.cos(a),.0012*math.sin(a),0]),q-np.array([.0012*math.cos(a),.0012*math.sin(a),0]),q+np.array([rc.gauss(0,.003),rc.gauss(0,.003),h])],[(0,1,2)],'pano',lin('#7a6242')*rc.uniform(.5,1.15),None,False,0)
def tijolo_quebrado(p,c,rot,seed):
    k0=len(p.b); bloco(p,(0,0,0),None,lin('#b58a72'),True); v,*rs=p.b[k0]; q=random.Random(seed); v=v.copy(); 
    for t in v:
        if t[0]>0: t[0]=.02+.045*dn((t[1]*22,t[2]*22,seed))+.02*dn((t[1]*70,t[2]*70,seed))
    p.b[k0]=(v@rot.T+np.array(c),*rs)
tj=Peca('tijolo'); xt,yt=1.10,-1.80; tijolo_quebrado(tj,(xt,yt,HZ(xt,yt)+.044),Rz(.5)@Rx(pi/2),3); 
for k_ in range(16): xq,yq=xt+rm.gauss(.05,.06),yt+rm.gauss(-.02,.06); s_=rm.uniform(.004,.013); bx(tj,(xq,yq,HZ(xq,yq)+s_*.3),(s_*1.5,s_,s_*.6),'tijolo',lin('#b58a72')*rm.uniform(.7,1.1),s_*.2,Rz(rm.uniform(0,3))@Rx(rm.uniform(-.3,.3)))
# chinelo largado na soleira de quem entrou correndo da chuva
cn=Peca('chinelo')
for k_,(x,y,a) in enumerate(((1.00,-.545,.35),(1.22,-.70,-.75))):
    z=HZ(x,y); Ra=Rz(a); W=lambda u,v,w:tuple(np.array([x,y,z])+Ra@np.array([u,v,w])); lar=lambda t:.040+.010*math.sin(pi*t)*(1 if t>.4 else .55)+.004*t; gr(cn,lambda u,v:(lambda b,q:W(.0+(lar(.5+.5*math.sin(b))*q*math.cos(b)),.135*q*math.sin(b),.001))(2*pi*u,v),40,6,'casca','#2c4a63'); gr(cn,lambda u,v:(lambda b,q:W((lar(.5+.5*math.sin(b))*q*math.cos(b)),.135*q*math.sin(b),.0175-.0025*math.exp(-((q*math.sin(b)+.55)/.3)**2)))(2*pi*u,v),40,8,'casca','#a9aca6',suja=2.); gr(cn,lambda u,v:(lambda b:W(lar(.5+.5*math.sin(b))*math.cos(b)*1.01,.1355*math.sin(b),.001+.0165*v))(2*pi*u),40,3,'casca','#2c4a63')
    for s in(-1,1): tb(cn,curva([W(0,.085,.015),W(s*.010,.070,.036),W(s*.034,.015,.034),W(s*.044,-.025,.013)],6),[.0050+.0016*math.sin(pi*i/18) for i in range(19)],'casca','#2c4a63',8)
# ===== varal: arame, pregador, roupa dele no vento
va=Peca('varal'); vy=-.46; A_,B_=np.array([2.29,vy,4.93]),np.array([3.545,vy,4.95]); LV=B_[0]-A_[0]; pesos=[(2.74,.030),(3.24,.040)]
def LN(x): t=min(1,max(0,(x-A_[0])/LV)); base=A_+(B_-A_)*t; base[2]-=sum(p_*4*(t/tc if t<tc else(1-t)/(1-tc))*.45 for q_,p_ in pesos for tc in((q_-A_[0])/LV,)); return base
tb(va,[LN(x) for x in np.linspace(A_[0],B_[0],120)],.0016,'casca','#7f9a88',6,suja=0); 
for q_ in(A_,B_):   # mão-francesa de ferro com roldana: ele puxa a roupa da janela
    x_=q_[0]; tb(va,[(x_,-.004,q_[2]+.012),(x_,vy-.03,q_[2]+.012)],.0085,'ferro','#5d6a68',10); tb(va,[(x_,-.004,q_[2]-.30),(x_,vy+.08,q_[2]+.004)],.0065,'ferro','#5d6a68',8); bx(va,(x_,-.005,q_[2]-.14),(.030,.006,.36),'ferro','#5d6a68',.001); [parafuso(va,(x_,-.009,q_[2]+e_),(0,-1,0),.005) for e_ in(-.02,-.28)]; tor(va,[(-.006,.022),(-.002,.015),(.002,.015),(.006,.022)],(x_,vy,q_[2]-.012),(0,1,0),'casca','#c5c2b6',18)
rp=Peca('roupa')
cam=arred([(-.092,0),(-.075,.050),(-.040,.080),(0,.088),(.040,.080),(.075,.050),(.092,0),(.225,.045),(.420,.215),(.330,.335),(.246,.245),(.250,.700),(-.250,.700),(-.246,.245),(-.330,.335),(-.420,.215),(-.225,.045)],raio=.016)
def pend(nome,P,xc,pinos,abre,cel,**k): L_=lambda u:LN(xc+u); R_,pin,A=veste(nome,P,abre,k.pop('h',.015),pinos,L_,UVR(cel),rp,**k); [pregador(va,LN(xc+u*(1-2*k.get('solta',.02)))-np.array([0,0,.004]),(1,0,.0),len(nome)*7+i*3,['#b59a70','#a98f68','#c2a679'][i%3]) for i,u in enumerate(pinos)]; return R_
R1=pend('camiseta',cam,2.74,[-.105,.105],lambda u,v:(abs(u)<.0905 and v<.10) or v>.685 or(abs(u)>.325 and v>.21),0,vento=(250.,(-.55,.75,.15)),massa_=.20,dobra=.04,quadros=70,solta=.06,seed=2,h=.0115)
cal=arred([(-.205,0),(.205,0),(.225,.22),(.185,.985),(.035,.985),(.008,.30),(-.008,.30),(-.035,.985),(-.185,.985),(-.225,.22)],1)
R2=pend('calca',cal,3.24,[-.18,.17],lambda u,v:v<.02 or v>.97,1,vento=(220.,(-.5,.8,.1)),massa_=.50,dobra=.35,quadros=70,solta=.10,seed=5,h=.012)
meia=arred([(-.040,0),(.040,0),(.042,.15),(.060,.185),(.115,.20),(.118,.245),(.02,.262),(-.035,.235),(-.042,.16)],1)
R3=[pend(f'meia{k_}',meia*np.array([s,.92]),x,[0.],lambda u,v:v<.012,3,h=.009,vento=(120.,(-.6,.7,0)),massa_=.2,dobra=.3,quadros=50,seed=8+k_) for k_,(x,s) in enumerate(((2.37,.9),))]
[pregador(va,LN(x)-np.array([0,0,.004]),(1,0,0),int(x*9)) for x in(2.47,2.99)]
# ===== beiral curto de telha, calha e descida até o quintal da frente
tel=Peca('telhado'); y0,z0=-.40,5.395; ti=20*pi/180; y1=1.1; z1=z0+(y1-y0)*math.tan(ti); telha(tel,E0-.02,E1+.02,(y0,z0),(y1,z1),'#a1948a',2,((1,9),)); ripas(tel,E0+.02,E1,(y0+.02,z0-.005),(y1,z1-.005),'#a59478'); bx(tel,((E0+E1)/2,y0+.045,z0-.055),(E1-E0-.01,.022,.12),'madeira','#a9a89c',.003); bx(tel,((E0+E1)/2,.075,5.47),(E1-E0,.145,.10),'cimento','#8d8a80',.004)
telha(tel,-2.47,E0-.03,(y0+.06,z0+.04),(y1,z1+.06),'#8f8379',1,((2,7),)); ripas(tel,-2.46,E0-.04,(y0+.08,z0+.035),(y1,z1+.055),'#6b523c')
cg=Peca('calha'); r_=.055; zc_=z0-.055; yc=y0-.075; 
for q,_e in((r_,1),(r_-.003,-1)): gr(cg,lambda u,v:(E0+.01+(E1-E0-.02)*u,yc-q*math.cos(pi*v),zc_-.012*u-.012*math.exp(-((u-.4)/.16)**2)-q*math.sin(pi*v)),60,10,'casca','#b9b6aa',suja=.5)
for s_ in(-1,1): tb(cg,[(E0+.01+(E1-E0-.02)*k_/40,yc+s_*r_,zc_-.012*k_/40-.012*math.exp(-((k_/40-.4)/.16)**2)) for k_ in range(41)],.0045,'casca','#b9b6aa',6,suja=.5)
[tb(cg,[(x,yc+r_+.02,zc_+.035),(x,yc+r_,zc_-.01),(x,yc+.03,zc_-r_-.012),(x,yc-.03,zc_-r_-.012),(x,yc-r_-.006,zc_-.005)],.004,'ferro','#7a7f80',5) for x in(.15,.95,1.75,2.55,3.35)]
dx=3.475; P=curva([(dx,yc,zc_-r_-.01),(dx,yc,zc_-.15),(dx,-.10,zc_-.40),(dx,-.10,zc_-.52)],5)+[(dx,-.10,h) for h in np.linspace(zc_-.75,1.02,16)]+[(dx,-.10,.94),(dx-.02,-.125,.905),(dx-.10,-.16,.892)]; tb(cg,P,.034,'casca','#b3b0a4',18,suja=.6); [tor(cg,[(-.03,.0375),(.03,.0375)],(dx,-.10,h),(0,0,1),'casca','#a5a296',18) for h in(2.05,3.9)]
for h in(1.4,2.4,3.3,4.4): tb(cg,[(dx-.048,.0,h),(dx-.040,-.10,h),(dx,-.139,h),(dx+.040,-.10,h),(dx+.048,0,h)],.0035,'zinco','#ffffff',5)
# antena pequena no canto, e o fio que vem do poste
an=Peca('antena'); dx,dy,dz=.36,-.0,4.72; bx(an,(dx,-.006,dz),(.10,.012,.14),'zinco','#c9c9c6',.002); tb(an,curva([(dx,-.012,dz),(dx,-.10,dz),(dx,-.15,dz+.05),(dx,-.155,dz+.16)],5),.014,'zinco','#ffffff',12); az=np.array([.40,-.80,.38]); az/=np.linalg.norm(az); u_=np.cross(az,(0,0,1)); u_/=np.linalg.norm(u_); w_=np.cross(u_,az); O_=np.array([dx,-.185,dz+.20]); R0=.235
for e in(0,.004): gr(an,lambda a,b:O_+u_*R0*b*math.cos(2*pi*a)+w_*R0*1.08*b*math.sin(2*pi*a)+az*(.065*b*b-e),40,9,'casca','#a9aaa4')
tb(an,curva([O_-w_*.25+az*.06,O_-w_*.19+az*.21,O_+az*.27-w_*.02],5),.007,'zinco','#ffffff',8); tor(an,[(0,.02),(.06,.02),(.065,.027),(.09,.027),(.092,0)],O_+az*.27,-V(az),'casca','#b9b8b0',18); fio(an,[O_+az*.27-w_*.04,O_+az*.15-w_*.2,(dx+.02,-.05,dz-.02),(dx+.03,-.010,dz-.16),(dx+.035,-.010,3.4),(dx+.03,-.012,2.86),(dx+.03,-.072,2.80),(dx+.03,-.072,2.68),(dx+.04,-.012,2.655),(dx+.045,-.010,2.60)],.0034,'#15161a')
fs=Peca('fio_da_rua'); a_=np.array([1.95,-.07,5.10]); bx(fs,(1.95,-.012,5.10),(.05,.024,.10),'zinco','#c9c9c6',.002) if 0 else None
an_=np.array([.10,-.09,5.12]); tb(fs,[(.10,-.0,5.12),(.10,-.085,5.12)],.007,'ferro','#5d6a68',8); tor(fs,[(-.03,.012),(-.028,.028),(-.010,.028),(-.005,.017),(.005,.017),(.010,.028),(.028,.028),(.03,.012)],an_,(0,0,1),'casca','#5d2a20',20); multiplex(fs,an_,np.array([-5.2,-7.4,7.0]),.30); tb(fs,curva([an_,(.13,-.03,5.02),(.13,-.012,4.95),(.13,-.012,2.9)],4),.006,'casca','#17181a',7); tb(fs,[(.13,-.012,4.9),(.13,-.012,2.86)],.011,'casca','#8f9290',10)
# do outro lado do pátio, e a rua que continua para os lados
vi=Peca('vizinhanca'); gr(vi,lambda u,v:(-14+34*u,-6.55-14*v,-.09),8,6,'cimento','#5f5b53',suja=0); [gr(vi,lambda u,v:(a+(b-a)*u,-6.62*v,-.05-.03*v),6,8,'cimento','#6f6b62',suja=0) for a,b in((-14,-.98),(6.38,20))]
bpy.context.scene.frame_set(1); OB=[fecha(p) for p in TODAS if p.b]; en=bpy.data.objects.new('encaixe_sala',None); en.location=(PA/2,PA,PI); bpy.context.scene.collection.objects.link(en); tri={}
for o in OB: o.data.calc_loop_triangles(); tri[o.name]=len(o.data.loop_triangles)
print(sorted(tri.items(),key=lambda q:-q[1])); print('TOTAL',sum(tri.values())); bpy.ops.wm.save_as_mainfile(filepath='/tmp/pf/frente.blend')
