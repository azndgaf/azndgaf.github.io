from lib import *
def regioes(fn,tol=4):
    im=cv2.cvtColor(cv2.imread(fn),cv2.COLOR_BGR2RGB)[5:784,8:1519]; h,w=im.shape[:2]
    m=cv2.medianBlur(im,3).astype(int); br=(m.min(2)>150)
    br[750:, 1415:]=True
    # crescimento por cor parecida: rotula por semelhança com vizinhos
    lab=np.zeros((h,w),int); nx=0; out=[]
    g=(np.abs(np.diff(m,axis=1,prepend=m[:,:1])).max(2)>tol)|(np.abs(np.diff(m,axis=0,prepend=m[:1])).max(2)>tol)
    ok=((~g)&(~br)).astype(np.uint8); n,lab,stt,_=cv2.connectedComponentsWithStats(ok,connectivity=4)
    seeds=[i for i in range(1,n) if stt[i,4]>60]
    # expande as sementes até cobrir as bordas
    mk=np.zeros((h,w),np.int32); 
    for j,i in enumerate(seeds): mk[lab==i]=j+2
    mk[br]=1; cv2.watershed(im.copy(),mk)
    for j,i in enumerate(seeds):
        a=(mk==j+2).astype(np.uint8); a=cv2.dilate(a,np.ones((3,3),np.uint8))
        if a.sum()<60: continue
        c=max(cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
        if cv2.contourArea(c)<60: continue
        c=cv2.approxPolyDP(c,1.6,True)[:,0]+[8,5]
        out.append((np.median(im[lab==i],0),c,stt[i,4]))
    return out
pred=[];lot=[]
for t in range(4):
    for col,c,ar in regioes(f'entrada/alt{t}.jpg'):
        F=int(round(col[0]/8.0)) if 0 else int(np.abs(np.array([VAL[min(5*i,99)] for i in range(20)])-col[0]).argmin()); h=F*10+qd(col[1])[0]/10
        U=[px2utm(t,*p) for p in c]; pred.append((t,h,U,ar*M*M))
    for col,c,ar in regioes(f'entrada/lot{t}.jpg'):
        U=[px2utm(t,*p) for p in c]; lot.append((t,[int(v) for v in qd(col)],U,ar*M*M))
from shapely.geometry import Polygon
def borda(e):
    n=0
    for u in e[2]:
        (cx,cy),a=TILES[e[0]]; a=math.radians(a); X,Y=u[0]-cx,u[1]-cy
        px=763.5+(X*math.cos(a)+Y*math.sin(a))/M; n+= px<14 or px>1512
    return n>0
def junta(L):
    R=[]
    for e in sorted(L,key=lambda e:(borda(e),-e[3])):
        pg=Polygon(e[2]).buffer(0)
        if pg.is_empty: continue
        if any(pg.intersection(q).area>.35*min(pg.area,q.area) and x[0]!=e[0] for x,q in R): continue
        R.append((e,pg))
    return R
pred=junta(pred); lot=junta(lot)
import pickle; pickle.dump((pred,lot),open('entrada/pl.pkl','wb'))
print(len(pred),len(lot))
for (t,c,U,a),pg in lot:
    s=[st(*u) for u in U]; T=[abs(x[1]) for x in s]
    if min(T)<16:
        ss=[x[0] for x in s if abs(x[1])<min(T)+2.5]; print(t,'D' if np.mean([x[1] for x in s])>0 else 'E',round(min(ss)),round(max(ss)),c)
# conferência com os contornos exatos lidos do WFS
for (x,y,h) in [(330553.7,7393753,55.711),(330602.9,7393727.9,90.254),(330628,7393853,47.965),(330675,7393897,54.015),(330904,7394050,12.78),(330823,7393973,26.075),(330825,7393957,50.745),(331070,7394210,11.225),(331045,7394208,11.035),(330625,7393750,21.624),(330815,7393952,11.885),(330920,7394058,10.33)]:
    from shapely.geometry import Point
    print(h,[ (e[1]) for e,pg in pred if pg.contains(Point(x,y))])
