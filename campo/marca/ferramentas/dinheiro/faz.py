import sys,cv2,numpy as np; import nota as N,figuras as F,cenas as C
NOTAS={200:dict(v=200,nome='DUZENTOS',escura=(82,42,14),escura2=(96,48,14),papel=(.835,.905,.935),iris=((222,150,66),(204,112,84),(176,150,66)),meia=(176,104,48),meia2=(150,70,46),bicho=F.caramelo,alt=54,pos=(107.5,4.2),cena=C.bar,latim='Canis familiaris',lat=(147.5,61.9,'d'),tato=5,cab=(.24,-.0,.80,.43),pe=(127,56.6,16))}
def N_(v,nome,e,e2,papel,iris,m1,m2,b,alt,pos,cena,latim,tato,cab,pe,lat=(147.5,61.9,'d')): NOTAS[v]=dict(v=v,nome=nome,escura=e,escura2=e2,papel=papel,iris=iris,meia=m1,meia2=m2,bicho=b,alt=alt,pos=pos,cena=cena,latim=latim,lat=lat,tato=tato,cab=cab,pe=pe)
# papel em BGR 0..1; tinta em RGB
N_(2,'DOIS',(12,66,74),(14,74,78),(.905,.915,.865),((70,164,160),(96,140,170),(120,172,120)),(44,130,134),(40,96,128),F.beta,41,(80,9),C.aquario,'Betta splendens',0,(-.10,-.24,.42,.50),(0,-50,1))
N_(5,'CINCO',(78,26,66),(84,30,70),(.925,.90,.92),((176,110,170),(150,110,180),(196,124,140)),(140,74,130),(116,60,130),F.pombo,54,(85,7.6),C.praca,'Columba livia',1,(-.10,-.07,.50,.42),(0,-50,1))
N_(10,'DEZ',(98,28,16),(106,32,18),(.862,.895,.94),((216,102,82),(206,122,88),(208,112,78)),(176,66,46),(152,52,46),F.galinha,48,(80,13.6),C.quintal,'Gallus gallus domesticus',2,(-.10,-.03,.32,.42),(0,-50,1))
N_(20,'VINTE',(60,58,16),(66,62,18),(.84,.915,.92),((160,160,70),(200,160,70),(120,150,84)),(118,116,40),(140,104,36),F.gorila,55,(78,6.6),C.mata,'Gorilla gorilla',3,(.20,.0,.78,.72),(0,-50,1))
N_(50,'CINQUENTA',(108,44,14),(116,48,16),(.84,.90,.94),((228,138,58),(214,116,70),(214,160,66)),(188,94,34),(164,70,36),F.gato,36,(76,8.0),C.muro,'Felis catus',4,(.58,.0,1.,.72),(108,43.6,30))
N_(100,'CEM',(10,44,70),(14,50,76),(.93,.915,.885),((70,130,170),(80,110,160),(70,160,160)),(40,96,134),(48,72,124),F.piranha,42,(78,9.5),C.rio,'Pygocentrus nattereri',5,(.0,.12,.42,.80),(0,-50,1))
NOTAS[200]['tato']=6
if __name__=='__main__':
    n=NOTAS[int(sys.argv[1])]
    for nome,f in(('frente',N.frente),('verso',N.verso)): P,m=f(n); np.savez_compressed(f'{n["v"]}-{nome}.npz',**{k:cv2.resize(a.astype(np.float32),(1024,433),interpolation=cv2.INTER_AREA) for k,a in m.items()}); cv2.imwrite(f'{n["v"]}-{nome}.png',(N.baixa(P)*255).astype(np.uint8)); print(nome)
