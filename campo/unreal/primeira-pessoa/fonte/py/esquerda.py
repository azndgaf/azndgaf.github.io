from mao import *; import time,sys
V,I=v9(['corpo','carregador','ferrolho']); Vf,If=v9(['ferrolho']); r=np.load('/home/claude/pov/direita.npz'); YD=pele(fk(r['dentro']),X,W)*[1,-1,1]; kd=(W[:,MAOS].sum(1)+W[:,N.index('ante2')]>.5)[F].all(1); Td=np.r_[F[kd][:,[0,1,2]],F[kd][:,[0,2,3]]][:,::-1]
o=(-190,-60,-150); n=(300,130,190); VO=np.r_[V,Vf-[36,0,0],YD]; IO=np.r_[I,If+len(V),Td+len(V)+len(Vf)]
arq='/tmp/pv/g_esq.npy'
if os.path.exists(arq) and '-n' not in sys.argv: G=Grade.__new__(Grade); G.o=np.array(o,float); G.h=1.; G.n=n; G.d=np.load(arq)
else: G=Grade(VO,IO,o,n,1.); np.save(arq,G.d)
c_=lambda M,I_: pele(M,X[I_],W[I_]).mean(0); PO=polpa('polegar_c'); P1,P2,P3,P4=[polpa(k+'_c') for k in K[1:]]; SEG=[(N.index(a+'_'+s),N.index(b+'_'+s)) for a,b in(('indicador','medio'),('medio','anelar'),('anelar','minimo')) for s in 'bc']
def junto(M):
    r=[]
    for a,b in SEG:
        A=(H[a]+T[a])/2; A=M[a,:,:3]@A+M[a,:,3]; B0=M[b,:,:3]@H[b]+M[b,:,3]; B1=M[b,:,:3]@T[b]+M[b,:,3]; t=np.clip((A-B0)@(B1-B0)/((B1-B0)@(B1-B0)),-.4,1.4); r.append(min(np.linalg.norm(A-B0-t*(B1-B0))-15.5,0)*.8)
    return r
BASEP=polpa('polegar_b',(.0,.7),.35)      # a base do polegar encosta na outra mão: vão ali é o que faz parecer que elas não se encontram
class Livre:
    def __call__(s,x): return np.full(len(x),5.)
if __name__=='__main__':
    # apoio: a palma tapa o vão esquerdo do cabo, os dedos passam por cima dos dedos da direita, o polegar aponta para a frente
    p0=np.r_[raiz((.93,-.32,.12),(.10,0,-.99),(-30,38,-64)),[.1,.2,0,.1,.1],[.6,0,.85,.4],[.75,0,.85,.5],[.85,0,.7,.55],[.95,0,.9,.55]]
    AP=dict(indicador=(46,56,34),medio=(50,60,37),anelar=(54,62,39),minimo=(58,62,39)); al=lambda k:(lambda M,p:[junto(M),[(p[2]+82)*.25,(p[1]-64)*.35,(p[0]+112)*.25],(M[IM,:,:3]@u_h-nor(np.array([.965,-.28,.06])))*70,[(M[IM,2,:3]@dor-.08)*70],natural(p,AP),(c_(M,PO)-np.array([30,18.5,-17]))*.20*k,[(p[9])*5.,(p[10]-.05)*5.],(c_(M,P1)-np.array([-10,-34,-50]))*.06*k,(c_(M,P2)-np.array([-16,-36,-66]))*.06*k,(c_(M,P3)-np.array([-24,-36,-80]))*.06*k,(c_(M,P4)-np.array([-34,-34,-96]))*.06*k])
    p1=resolve(p0,Livre(),[],al(1.6),w_pr=.35,it=50); print('livre',p1.round(2).tolist()); q=p1.copy()
    C=[(polpa(k+'_'+s),-.4,1.) for k in K[1:] for s in 'bc']+[(palma(28,10,13),-.5,1.5),(palma(58,4,12),-.3,1.),(PO,-.3,1.),(palma(18,14,12),-.6,1.4),(palma(38,8,12),-.6,1.2),(BASEP,-.4,.7)]
    p1=resolve(p1,G,C,al(1.),prior=q,w_pr=.35,it=60); p1=resolve(p1,G,C,al(.4),prior=p1,w_pr=.2,it=60); print('punho',p1[:3].round(1),'dorso para cima',(fk(p1)[IM,2,:3]@dor).round(2),'mão',(fk(p1)[IM,:,:3]@u_h).round(2),'fundo na arma mm',G(pele(fk(p1),X[S],W[S])).min().round(1)); np.savez('/home/claude/pov/esquerda.npz',apoio=p1); print(p1.round(2).tolist())
    Y=pele(fk(p1),X,W); foto('esq',[(V,I,(.05,.05,.055),.5),(YD,F[kd][:,::-1],(.55,.33,.23),.5),(Y,F[kd],(.50,.30,.21),.5)],[((0,1,.15),(-35,0,-45),420,50),((0,-1,.15),(-35,0,-45),420,50),((-1,.05,.55),(-35,0,-35),420,50),((1,.6,-.1),(-35,0,-45),420,50)])
