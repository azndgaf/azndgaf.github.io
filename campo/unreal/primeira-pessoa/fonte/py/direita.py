from mao import *; import time; t0=time.time()
V,I=v9(['corpo','carregador','ferrolho','gatilho','retem','botao']); Vf,If=v9(['ferrolho']); V_=np.r_[V,Vf-[36,0,0]]; Ve=V_*[1,-1,1]; Ie=np.r_[I,If+len(V)][:,::-1]      # arma espelhada: resolvo a direita com a malha da esquerda
o=(-150,-40,-135); n=(270,82,170); 
if os.path.exists('/tmp/pv/g_dir.npy'): G=Grade.__new__(Grade); G.o=np.array(o,float); G.h=1.; G.n=n; G.d=np.load('/tmp/pv/g_dir.npy')
else: G=Grade(Ve,Ie,o,n,1.); np.save('/tmp/pv/g_dir.npy',G.d)
print('grade',round(time.time()-t0)); 
p0=np.r_[raiz((.87,.33,-.35),(-.375,0,-.927),(-38,31,-50)),[.1,.3,0,.2,.2],[.25,0,.2,.1],[.85,0,1.1,.7],[.95,0,.95,.75],[1.05,0,1.1,.7]]
C=[(polpa('medio_a',(.35,.95)),-.2,.8),(polpa('anelar_a',(.35,.95)),-.2,.8),(polpa('minimo_a',(.35,.95)),-.2,.6),(polpa('medio_c'),-.6,1.),(polpa('medio_b'),-.4,1.),(polpa('anelar_c'),-.6,1.),(polpa('anelar_b'),-.4,1.),(polpa('minimo_c'),-.5,1.),(polpa('minimo_b'),-.3,.9),(palma(62,4,12),-.6,1.5),(palma(30,14,12),0,1.),(polpa('polegar_c'),-.3,1.)]
ia,pb=H[N.index('indicador_a')],H[N.index('polegar_b')]; meio=ia*.5+pb*.5; m=np.nonzero((np.linalg.norm(X-meio,axis=1)<20)&(VN@u_h>.35))[0]; q=X[m]@u_h; m=m[np.argsort(-q)[:60]] if 0 else m; WEB,WW=X[m],W[m]; print('pele do vão',len(m),(WEB.mean(0)-H0)@np.stack([u_h,row,dor],1))
PI=polpa('indicador_c'); PO=polpa('polegar_c'); PM,PA,PN=[polpa(k+'_c') for k in('medio','anelar','minimo')]
TOPO=np.nonzero(np.isin(dono,[N.index('polegar_b'),N.index('polegar_c')]))[0][::12]
c_=lambda M,I_: pele(M,X[I_],W[I_]).mean(0)
SEG=[(N.index(a+'_'+s),N.index(b+'_'+s)) for a,b in(('indicador','medio'),('medio','anelar'),('anelar','minimo')) for s in 'bc']
def junto(M):      # dedo não atravessa dedo: eixos vizinhos a pelo menos 15 mm
    r=[]
    for a,b in SEG:
        A=(H[a]+T[a])/2; B=(H[b]+T[b])/2; A=M[a,:,:3]@A+M[a,:,3]; B0=M[b,:,:3]@H[b]+M[b,:,3]; B1=M[b,:,:3]@T[b]+M[b,:,3]; t=np.clip((A-B0)@(B1-B0)/((B1-B0)@(B1-B0)),-.4,1.4); d=np.linalg.norm(A-B0-t*(B1-B0)); r.append(min(d-15.5,0)*.8)
    return r
NA=dict(medio=(56,74,46),anelar=(60,76,48),minimo=(64,74,46),_solto=(0,)); FO=dict(NA,indicador=(26,20,10)); DE=dict(NA,indicador=(34,44,24))
def base(M): return [junto(M),(c_(M,m_web)-np.array([-82,0,-24]))*np.array([.18,.14,.28]),[max(0,(pele(M,X[TOPO],W[TOPO])[:,2].max()+7))*.4]]
m_web=m
def alvos(k):
    def f(M,p): return base(M)+[natural(p,FO)]+[(c_(M,PI)-np.array([26,14.5,-17]))*.12*k,(c_(M,PO)-np.array([-14,-18,-15]))*.14*k,(c_(M,PM)-np.array([-52,-17,-50]))*.10*k,(c_(M,PA)-np.array([-58,-17,-67]))*.10*k,(c_(M,PN)-np.array([-62,-17,-83]))*.10*k]
    return f
def alto(M,p): return base(M)
class Livre:
    def __call__(s,x): return np.full(len(x),5.)
p1=resolve(p0,Livre(),[],alvos(1.6),w_pr=.35,it=60); print('livre',p1.round(2).tolist()); q0=p1.copy()
CI=C+[(PI,-.3,1.)]; p1=resolve(p1,G,CI,alvos(1.),prior=q0,w_pr=.35,it=60); p1=resolve(p1,G,CI,alvos(.4),prior=p1,w_pr=.2,it=60)
np.save('/home/claude/pov/dir_fora.npy',p1)
cong=lambda p,b:[(p[:6]-b[:6])/np.array([1.]*3+[.02]*3)*3,(p[15:]-b[15:])*25,(p[6:11]-b[6:11])*25]
def dedo(x,k=.45):      # polpa do indicador na frente do gatilho, dedo reto entrando pela direita
    def f(M,p): return base(M)+[natural(p,DE,.8)]+[(c_(M,PI)-np.array([x,-2,-38]))*k]+cong(p,p1)
    return f
V2,I2=v9(['corpo','carregador']); 
if os.path.exists('/tmp/pv/g_dir2.npy'): G2=Grade.__new__(Grade); G2.o=np.array(o,float); G2.h=1.; G2.n=n; G2.d=np.load('/tmp/pv/g_dir2.npy')
else: G2=Grade(V2*[1,-1,1],I2[:,::-1],o,n,1.); np.save('/tmp/pv/g_dir2.npy',G2.d)
p2=p1.copy(); p2[11:15]=[.35,.2,.65,.25]; p2=resolve(p2,Livre(),[],dedo(12,1.4),prior=p2,w_pr=.05,it=60); q2=p2.copy(); p2=resolve(p2,G2,[],dedo(11,1.4),prior=q2,w_pr=.05,it=60); p3=resolve(p2,G2,[],dedo(6,1.4),prior=p2,w_pr=.2,it=40)
for p in(p2,p3): p[:11]=p1[:11]; p[15:]=p1[15:]
np.savez('/home/claude/pov/direita.npz',fora=p1,dentro=p2,aperta=p3); print('indicador fora',p1[11:15].round(2),'dentro',p2[11:15].round(2),'aperta',p3[11:15].round(2),c_(fk(p2),PI).round(1),c_(fk(p3),PI).round(1)); print(round(time.time()-t0),'s')
k=(W[:,MAOS].sum(1)+W[:,N.index('ante2')]>.5)[F].all(1)
for nm,p in(('dirB',p2),): Y=pele(fk(p),X,W)*[1,-1,1]; foto(nm,[(V,I,(.05,.05,.055),.5),(Y,F[k][:,::-1],(.55,.33,.23),.5)],[((0,1,.15),(-35,0,-45),420,50),((0,-1,.15),(-35,0,-45),420,50),((-1,.25,.45),(-35,0,-35),420,50),((1,.6,-.1),(-35,0,-45),420,50)])
