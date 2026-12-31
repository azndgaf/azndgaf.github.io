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
class Livre:
    def __call__(s,x): return np.full(len(x),5.)
if __name__=='__main__':
    # apoio: a palma tapa o vão esquerdo do cabo, os dedos passam por cima dos dedos da direita, o polegar aponta para a frente
    p0=np.r_[raiz((.86,-.16,-.46),(-.46,0,-.88),(-26,38,-60)),[.1,.2,0,.1,.1],[.55,0,.8,.45]*1,[.6,0,.8,.45],[.65,0,.8,.45],[.7,0,.8,.45]]
    AP={k:(46,60,28) for k in K[1:]}; al=lambda k:(lambda M,p:[junto(M),[(p[2]+36)*.16],natural(p,AP,.55),(c_(M,PO)-np.array([16,20,-17]))*.13*k,(c_(M,P1)-np.array([-8,-34,-52]))*.06*k,(c_(M,P2)-np.array([-16,-36,-66]))*.06*k,(c_(M,P3)-np.array([-24,-36,-80]))*.06*k,(c_(M,P4)-np.array([-30,-34,-93]))*.06*k])
    p1=resolve(p0,Livre(),[],al(1.6),w_pr=.35,it=50); print('livre',p1.round(2).tolist()); q=p1.copy()
    C=[(polpa(k+'_'+s),-.4,1.) for k in K[1:] for s in 'bc']+[(palma(28,10,13),-.5,1.5),(palma(58,4,12),-.3,1.),(PO,-.3,1.)]
    p1=resolve(p1,G,C,al(1.),prior=q,w_pr=.35,it=60); p1=resolve(p1,G,C,al(.4),prior=p1,w_pr=.2,it=60); np.savez('/home/claude/pov/esquerda.npz',apoio=p1); print(p1.round(2).tolist())
    Y=pele(fk(p1),X,W); foto('esq',[(V,I,(.05,.05,.055),.5),(YD,F[kd][:,::-1],(.55,.33,.23),.5),(Y,F[kd],(.50,.30,.21),.5)],[((0,1,.15),(-35,0,-45),420,50),((0,-1,.15),(-35,0,-45),420,50),((-1,.05,.55),(-35,0,-35),420,50),((1,.6,-.1),(-35,0,-45),420,50)])
