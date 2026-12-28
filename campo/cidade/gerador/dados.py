# monta augusta.json a partir das extrações (GeoSampa) + quadro do jogo
from lib import *
import pickle,random
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
pred,lot=pickle.load(open('entrada/pl.pkl','rb'))
# ---- relevo pelo eixo: curvas de nível de 1 m e pontos cotados lidos no mapa oficial
R=[(-52,816.15),(0,816.55),(76,814.31)]
for px,a in [(15,812),(105,811),(280,810),(455,809),(561,808),(646,807.46),(745,807),(883,806),(980,805),(1122,804),(1206,803.44),(1254,803),(1412,802)]: R.append((st(*px2utm('c0',px,391))[0],a))
for px,py,a in [(218,374,799),(437,369,798),(566,366,797),(682,363,796.56),(741,362,796),(917,360,795),(1105,357,794),(1222,354,793.56),(1320,352,793),(1482,350,792)]: R.append((st(*px2utm('c1',px,py))[0],a))
for px,py,a in [(145,390,790.26),(188,389,790),(462,380,789),(725,370,788.16),(802,367,788),(1080,358,787),(1161,355,786.93),(1318,374,786),(1387,385,785.75),(1485,400,785)]: R.append((st(*px2utm(3,px,py))[0],a))
R=sorted(R); print([(round(a),b) for a,b in R])
from scipy.interpolate import PchipInterpolator
alt=PchipInterpolator([a for a,_ in R],[b for _,b in R],extrapolate=True)
S0=31.6
def Y(s):
    s=np.asarray(s,float); a=(alt(np.minimum(s,R[-1][0]))-alt(S0)); k=np.clip((s-S0)/14,0,1); k=k*k*(3-2*k)
    return np.where(s<=S0,0,a*k)
# ---- guia e alinhamento por lado, medidos na camada de calçada
def pts_via(t):
    im=cv2.cvtColor(cv2.imread(f'entrada/via{t}.jpg'),cv2.COLOR_BGR2RGB).astype(int); im[748:]=255
    r,g,b=im[...,0],im[...,1],im[...,2]
    def blobs(m,amin,amax):
        n,l,s,c=cv2.connectedComponentsWithStats(m.astype(np.uint8)); return [c[i] for i in range(1,n) if amin<s[i,4]<amax]
    return dict(arvore=blobs((r<40)&(g>70)&(g<130)&(b<50),60,500),luz=blobs((r>210)&(g<60)&(b<60),25,200),onibus=blobs((r<60)&(g>160)&(b<60),40,250),semaforo=blobs((b>200)&(r<60)&(g<60),40,250),lixeira=blobs((r>220)&(g>180)&(g<230)&(b<70),15,120)),\
      (abs(r-224)<14)&(abs(g-224)<14)&(abs(b-224)<14)
prof={};pontos=[]
for t in range(4):
    P_,cal_=pts_via(t)
    for k,L in P_.items():
        for c in L:
            s,q=st(*px2utm(t,*c))
            if abs(q)<13 or (k!='lixeira' and abs(q)<45): pontos.append((k,round(float(s),1),round(float(q),1)))
    for px in range(12,1512,4):
        for sg in (-1,1):
            col=cal_[:,px]; 
            # anda do eixo para fora
            (x,y)=px2utm(t,px,394.5); s,q=st(x,y); y0=394.5-q/M
            ys=[int(y0+sg*k) for k in range(10,130) if 0<=int(y0+sg*k)<789]; v=[col[i] for i in ys]
            if any(v):
                i=v.index(True); j=i
                while j<len(v) and v[j]: j+=1
                if j-i>5: prof.setdefault(sg,[]).append((s,(i+10)*M,(j+10)*M))
u=[];
for p in pontos:
    if not any(p[0]==q[0] and abs(p[1]-q[1])<1.5 and abs(p[2]-q[2])<1.5 for q in u): u.append(p)
pontos=sorted(u,key=lambda p:p[1])
SMAX=1068
g=np.arange(30,SMAX+1,1.0); GU={}
for sg in (-1,1):
    a=np.array(sorted(prof[sg])); f=lambda c:np.array([np.median(a[abs(a[:,0]-x)<3,c]) if (abs(a[:,0]-x)<3).any() else np.nan for x in g])
    GU[sg]=(f(1),f(2))
TR=[('Rua Luís Coelho',187.5,0),('Rua Antônio Carlos',None,0),('Rua Matias Aires',None,0),('Rua Fernando de Albuquerque',None,0),('Rua Peixoto Gomide',None,1),('Rua Costa',None,-1),('Rua Dona Antônia de Queirós',None,0)]
CR=[(330676,7393844),(330748.8,7393920.1),(330824.4,7393998.4),(330899.2,7394076.7),(330995.2,7394176.4),(331049.2,7394232.3),(331321.8,7394393.6)]
VZ=[[(330586,7393927),(330785,7393744)],[(330661,7394004),(330846,7393830)],[(330737,7394081),(330909,7393920)],[(330851,7394121),(330899,7394077),(330950,7394030)],[(330995,7394176),(331041,7394077)],[(331049,7394232),(331010,7394292)],[(331254,7394539),(331322,7394394),(331377,7394274)]]
trav=[]
SL=[(.043,.01),(.064,.031),(.046,.03),(.063,.03),(0,0),(.09,0),(.03,-.045)]   # subida por metro para o lado esquerdo e direito, das curvas de nível
for (n,_,l),c,v,sl in zip(TR,CR,VZ,SL): trav.append(dict(nome=n,s=round(float(st(*c)[0]),1),lado=l,linha=v,rampa=sl))
for t in trav: print(t['nome'],t['s'])
if __name__=='__main__':
    from collections import Counter
    print(Counter(p[0] for p in pontos)); 
    for sg in (-1,1): print(sg,[(int(g[i]),round(float(GU[sg][0][i]),1),round(float(GU[sg][1][i]),1)) for i in range(0,len(g),40)])
    print([ (s,round(float(Y(s)),2)) for s in (31,40,60,100,187,300,400,500,650,724)])
