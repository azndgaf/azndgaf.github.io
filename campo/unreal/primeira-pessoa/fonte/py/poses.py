from esquerda import *
def grade(V_,I_,o_,n_): g=Grade(V_,I_,o_,n_,1.); return g
f0=lambda a:sum(([a+.05*i,0,a+.1,.4] for i in range(4)),[])
# --- pente na mão: a base na palma, indicador subindo pela frente, três dedos de um lado e o polegar do outro
Vm,Im=v9(['carregador']); Gm=grade(Vm,Im,(-150,-60,-170),(220,120,190))
p0=np.r_[raiz((.88,-.06,.47),(-.22,-.95,.12),(-34,-6,-112)),[.1,.3,0,.2,.2],f0(.6)]
PE=dict(indicador=(44,38,20),medio=(54,50,32),anelar=(58,52,34),minimo=(60,50,32),_solto=(0,)); al=lambda k:(lambda M,p:[junto(M),natural(p,PE),(c_(M,P1)-np.array([-31,2,-74]))*.12*k,(c_(M,P2)-np.array([-43,-13,-80]))*.10*k,(c_(M,P3)-np.array([-57,-14,-88]))*.10*k,(c_(M,P4)-np.array([-71,-13,-97]))*.10*k,(c_(M,PO)-np.array([-60,14,-86]))*.13*k])
p1=resolve(p0,Livre(),[],al(1.6),w_pr=.35,it=50); q=p1.copy(); C=[(polpa(k+'_c'),-.5,1.2) for k in K]+[(palma(46,2,14),-.4,1.)]
p1=resolve(p1,Gm,C,al(.9),prior=q,w_pr=.3,it=60); pente=resolve(p1,Gm,C,al(.4),prior=p1,w_pr=.2,it=50)
# --- por cima do ferrolho: base da mão de um lado, quatro dedos do outro
Vs,Is=v9(['ferrolho','corpo','mira_tras']); Gs=grade(Vs,Is,(-150,-70,-60),(230,140,130))
p0=np.r_[raiz((.0,-.95,-.10),(1,0,0),(-64,2,36)),[.0,.2,0,.2,.2],[1.0,0,.55,.35]*4]
PU=dict(indicador=(54,66,42),medio=(56,68,44),anelar=(58,68,44),minimo=(60,66,42)); al2=lambda k:(lambda M,p:[junto(M),natural(p,PU),(p[6:11]-np.array([.1,.15,0,.25,.3]))*2.2,(c_(M,P1)-np.array([-80,-14,4]))*.12*k,(c_(M,P2)-np.array([-66,-14,3]))*.12*k,(c_(M,P3)-np.array([-51,-14,3]))*.12*k,(c_(M,P4)-np.array([-37,-14,5]))*.08*k,(c_(M,palma(34,8,15))-np.array([-60,17,8]))*.10*k,(c_(M,PO)-np.array([-96,22,12]))*.02*k])
p1=resolve(p0,Livre(),[],al2(1.6),w_pr=.35,it=50); q=p1.copy(); C=[(polpa(k+'_c'),-.5,1.2) for k in K[1:]]+[(palma(34,8,15),-.4,1.3)]
p1=resolve(p1,Gs,C,al2(.9),prior=q,w_pr=.3,it=60); puxa=resolve(p1,Gs,C,al2(.4),prior=p1,w_pr=.2,it=50)
from punho import pose
solta=np.zeros(27); solta[6:11]=[.05,.10,0,.18,.22]
for i_,(k_,v_) in enumerate(dict(indicador=(20,24,14),medio=(25,29,18),anelar=(30,33,21),minimo=(35,35,22)).items()): solta[11+i_*4:15+i_*4]=[np.radians(v_[0])-REP[k_][0],np.radians([-5,-1,3,7][i_]),np.radians(v_[1])-REP[k_][1],np.radians(v_[2])-REP[k_][2]]
puxa[6:11]=[.12,.05,0,.35,.45]
np.savez('/home/claude/pov/esquerda.npz',apoio=np.load('/home/claude/pov/esquerda.npz')['apoio'],pente=pente,puxa=puxa,solta=solta)
foto('pen',[(Vm,Im,(.05,.05,.055),.5),(pele(fk(pente),X,W),F[kd],(.50,.30,.21),.5)],[((.2,1,.15),(-55,0,-75),420,50),((.2,-1,.15),(-55,0,-75),420,50)]); foto('pux',[(V,I,(.05,.05,.055),.5),(pele(fk(puxa),X,W),F[kd],(.50,.30,.21),.5)],[((.3,1,.35),(-45,0,0),420,50),((.2,-1,.35),(-45,0,0),420,50)])
import cv2; cv2.imwrite('/tmp/r/ab.jpg',np.hstack([cv2.imread('/tmp/r/pen.jpg'),cv2.imread('/tmp/r/pux.jpg')]))
