from lote5 import src,abre,lp,hp
from motores import *
Y=[]
for k,L in {'fs441881':[(3.3,6.4),(27.0,30.4),(43.8,45.5)],'fs343424':[(14.6,16.8)],'fs877215':[(12.6,17.2)]}.items():
    x=src(k)
    for a,b in L:Y.append(hp(x[int(a*SR):int(b*SR)],110,2))
Y=uniforme(Y,18);y,_=tece(Y,14,.01,seed=3,ov=.35);y2=y
z,q=laco(y2,13,.5,casa=False);r=grava('pneu-asfalto',z,'pneu',['FS:441881','FS:343424','FS:877215'],'Pneu rolando no asfalto seco, ouvido da calçada',loop=True,nivel=-20,evento='pneu-asfalto',ganho=-3,kb=112);print(r['dur'],r['med'],r['emenda'])
