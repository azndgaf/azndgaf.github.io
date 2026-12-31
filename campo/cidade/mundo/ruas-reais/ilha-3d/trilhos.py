# Metro e trem: estacoes e tracado do GTFS da SPTrans, encaixados nos bairros do jogo
import zipfile,io,csv,collections,json,pickle,math,numpy as np
from pyproj import Transformer
from shapely.geometry import Point,LineString
b=json.load(open('base.json')); tr=Transformer.from_crs(4326,31983,always_xy=True); c0=np.array(b['c']); ids=b['ids']; J={k:np.array(v) for k,v in b['jogo'].items()}; Re={k:np.array(v) for k,v in b['real'].items()}; D=pickle.load(open('rede1.pkl','rb')); CEL={ids[i]:a for i,a in D['CEL'].items()}
z=zipfile.ZipFile('/home/claude/osm/r5git/data/spo_gtfs.zip'); le=lambda f:list(csv.DictReader(io.TextIOWrapper(z.open(f),'utf-8-sig')))
RT={r['route_id']:r for r in le('routes.txt') if r['route_type'] in '012'}; TP={}
for t in le('trips.txt'):
    if t['route_id'] in RT and t['route_id'] not in TP: TP[t['route_id']]=t
SH=collections.defaultdict(list)
for s in le('shapes.txt'): SH[s['shape_id']].append((int(s['shape_pt_sequence']),float(s['shape_pt_lon']),float(s['shape_pt_lat'])))
ST={s['stop_id']:s for s in le('stops.txt')}; SQ=collections.defaultdict(list)
for s in le('stop_times.txt'): SQ[s['trip_id']].append((int(s['stop_sequence']),s['stop_id']))
def lugar(r):   # r: posicao real relativa ao centro -> posicao no jogo
    m=[]
    for k,cel in CEL.items():
        q=r+J[k]-Re[k]
        d=np.hypot(*(r-Re[k])); 
        if cel.buffer(25).contains(Point(q)): m.append((d,k,q))
    return min(m,key=lambda a:a[0]) if m else None
LIN={}
for rid,t in TP.items():
    s=np.array([p[1:] for p in sorted(SH[t['shape_id']])]); g=np.array(tr.transform(s[:,0],s[:,1])).T-c0 if len(s) else None; E=[]
    for _,i in sorted(SQ[t['trip_id']]): 
        p=np.array(tr.transform(float(ST[i]['stop_lon']),float(ST[i]['stop_lat'])))-c0; m=lugar(p); E.append((ST[i]['stop_name'],p,m))
    LIN[rid]=(g,E); print(rid,'pontos',len(s),'|',', '.join('%s%s'%(n.title(),'['+m[1][:5]+']' if m else '-') for n,p,m in E))
pickle.dump(LIN,open('trilhos0.pkl','wb'))
# ---- traçado do jogo
from shapely.ops import nearest_points
from scipy.ndimage import gaussian_filter1d as g1
def perto(r,tol=420):
    m=lugar(r)
    if m: return m[1],m[2]
    c=[]
    for k,cel in CEL.items():
        q=Point(r+J[k]-Re[k]); d=cel.distance(q)
        if d<tol: n=np.array(nearest_points(cel.buffer(-30),q)[0].coords[0]); c.append((d+.15*np.hypot(*(r-Re[k])),k,n))
    return min(c,key=lambda a:a[0])[1:] if c else None
COR={'METRÔ L1':'#1f5fae','METRÔ L2':'#2a8c5a','METRÔ L3':'#cf3b34','METRÔ L4':'#e8b72c','METRÔ L5':'#8a5aa8','CPTM L09':'#2fae9c'}
ALTO={'METRÔ L1':lambda a,z:min(a[1],z[1])>2700,'METRÔ L3':lambda a,z:min(a[0],z[0])>2350,'METRÔ L5':lambda a,z:max(a[0],z[0])<-1500 and max(a[1],z[1])<-4000,'CPTM L09':lambda a,z:True}
NET=[]
for rid,cor in COR.items():
    g,E=LIN[rid]
    if rid=='CPTM L09': continue
    K_=[]
    for n,p,_ in E:
        m=perto(p)
        if m and all(np.hypot(*(m[1]-q[2]))>330 for q in K_): K_.append((n.title().replace(' Metrô',''),m[0],m[1],p))
    nat={n.title().replace(' Metrô','') for n,p,m in E if m}; mud=True
    while mud:       # estacao puxada da costura que faria a linha voltar para tras: sai
        mud=False
        for i in range(1,len(K_)-1):
            u,v=K_[i][2]-K_[i-1][2],K_[i+1][2]-K_[i][2]
            if (u*v).sum()<-.1*np.hypot(*u)*np.hypot(*v):
                f=[j for j in(i,i-1,i+1) if K_[j][0] not in nat]; 
                if f: K_.pop(f[0]); mud=True; break
    P=[K_[0][2]]; 
    for a,z_ in zip(K_[:-1],K_[1:]):
        ia,iz=[int(np.hypot(*(g-q[3]).T).argmin()) for q in(a,z_)]; r=np.hypot(*(z_[3]-a[3])); j=np.hypot(*(z_[2]-a[2]))
        if abs(iz-ia)>2 and .7<j/r<1.4 and LineString(g[min(ia,iz):max(ia,iz)+1]).length<2.2*r:
            s=g[ia:iz+1] if iz>ia else g[iz:ia+1][::-1]; t=np.r_[0,np.cumsum(np.hypot(*np.diff(s,axis=0).T))]; t=t/t[-1]; s=s+(a[2]-s[0])*(1-t)[:,None]+(z_[2]-s[-1])*t[:,None]
        else: s=np.array([a[2],z_[2]])
        P+=list(s[1:])
    l=np.array(P); d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; t=np.arange(0,d[-1],10.); q=np.c_[np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1])]; q=np.c_[g1(q[:,0],9,mode='nearest'),g1(q[:,1],9,mode='nearest')]
    NET.append(dict(id=rid,cor=cor,q=q,est=[(n,k,p) for n,k,p,_ in K_])); print(rid,round(d[-1]/1000,1),'km |',' · '.join('%s(%s %.0f,%.0f)'%(n,k[:4],*p) for n,k,p,_ in K_))
# Esmeralda: beira do Pinheiros, entre a marginal e a agua, ate o Grajau
from skimage.measure import find_contours
T=np.load('terra.npz'); dr=T['drio']; lab=T['lab']; H,W=dr.shape; p,x0,y1=b['p'],b['x0'],b['y1']; mor=ids.index('morumbi')
dr=dr.copy(); c=[np.c_[x0+(a[:,1]+.5)*p,y1-(a[:,0]+.5)*p] for a in find_contours(dr,57.)]; ma=[l for t,_,l in [(a[0],a[1],a[2]) for a in pickle.load(open('malha.pkl','rb'))['ar']] if t=='MARGINAL']
G_=J['grajau']; Pn=J['pinheiros']; best=[]
for a in c:      # lado leste do rio de baixo
    k=(a[:,1]<Pn[1]+200)&(a[:,1]>-6200)&(a[:,0]<1500); 
    if k.sum()>300: best.append((k.sum(),a[k][:,0].mean(),a[k]))
for n,mx,a in best: print('margem',n,round(mx),a[0].round(),a[-1].round())
pickle.dump(NET,open('trilhos.pkl','wb')); pickle.dump(best,open('margem.pkl','wb'))
