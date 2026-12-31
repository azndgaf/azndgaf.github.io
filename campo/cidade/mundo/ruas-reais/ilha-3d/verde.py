# Planta a cidade: arvore de calcada por bairro, parques, lago, e os trilhos do metro
import numpy as np,pickle,json,gzip,base64,math,collections
from shapely.geometry import shape,LineString,Point,Polygon
from shapely.ops import unary_union,transform
from shapely.affinity import translate
from shapely.strtree import STRtree
from shapely import contains_xy,prepare
from scipy.ndimage import map_coordinates,gaussian_filter as gf,distance_transform_edt as edt
from scipy.spatial import cKDTree
from pyproj import Transformer
b=json.load(open('base.json')); T=np.load('terra.npz'); lab=T['lab']; baix=T['baix']; terra=T['terra']; ids=b['ids']; p,x0,y1=b['p'],b['x0'],b['y1']; H,W=terra.shape; ex=json.load(open('extra.json')); d1=np.load('d1.npy').astype(np.float32); rng=np.random.default_rng(11)
am=lambda A,x,y:A[np.clip(((y1-np.asarray(y))/p).astype(int),0,H-1),np.clip(((np.asarray(x)-x0)/p).astype(int),0,W-1)]
ad=lambda x,y:map_coordinates(d1,[(y1-np.asarray(y))/p-.5,(np.asarray(x)-x0)/p-.5],order=1,mode='nearest')
g=8.; W2,H2=int(W*p/g),int(H*p/g); zt=np.fromfile('z.f32',np.float32).reshape(H2,W2); az=lambda x,y:map_coordinates(zt,[(y1-np.asarray(y))/g-.5,(np.asarray(x)-x0)/g-.5],order=1,mode='nearest')
def ruido(s,seed): r=np.random.default_rng(seed); m=int(s/p); q=gf(r.normal(0,1,(H//m+3,W//m+3)),1); q/=q.std(); return lambda x,y:map_coordinates(q,[(y1-np.asarray(y))/p/m,(np.asarray(x)-x0)/p/m],order=1,mode='nearest')
PQ=pickle.load(open('parques.pkl','rb')); ibi=next(u for n,k,u,a in PQ if n=='IBIRAPUERA'); parq=unary_union([u for _,_,u,_ in PQ])
# lago do Ibirapuera: segue o corrego de verdade dentro do parque (forma aproximada)
tr=Transformer.from_crs(4326,31983,always_xy=True); off=np.array(b['jogo']['ibirapuera'])-np.array(b['real']['ibirapuera'])-np.array(b['c']); c_=[]
for x in json.load(open('/home/claude/osm/g/sp-mapas/mapas/05_Hidrografia_Rios.geojson'))['features']:
    if x['properties'].get('NOME_RIOS')=='Córr. do Sapateiro': c_.append(translate(transform(lambda a,c,z=None:tr.transform(a,c),shape(x['geometry'])),*off).intersection(ibi.buffer(-45)))
co=max((q for u in c_ for q in getattr(u,'geoms',[u]) if q.length>50),key=lambda q:q.length); L=co.length; print('corrego no parque m',round(L)); lago=[]
for a,z_ in((.12,.44),(.49,.76),(.81,.96)):
    t=np.linspace(a,z_,26); q=[co.interpolate(s*L) for s in t]; lago.append(unary_union([Point(s.x,s.y).buffer((16+34*math.sin(math.pi*k/25)**.7)*(1+.22*math.sin(k*.9+a*20))) for k,s in enumerate(q)]).buffer(14).buffer(-14).intersection(ibi.buffer(-22)).simplify(1.5))
lago=[Polygon(max(getattr(l,'geoms',[l]),key=lambda q:q.area).exterior) for l in lago]; LG=[]
for l in lago: q=np.array(l.exterior.coords); LG.append([round(float(np.percentile(az(q[:,0],q[:,1]),18)),2),np.round(q[:-1],1).tolist()])
LAGO=unary_union(lago); print('lago ha',round(LAGO.area/1e4,1),[a for a,_ in LG])
# ---- calcada
DN=dict(jardins=.80,morumbi=.62,ibirapuera=.55,pinheiros=.55,perdizes=.48,paulista_augusta=.42,interlagos=.42,santo_amaro=.40,santana=.30,ipiranga=.27,mooca_tatuape=.27,liberdade=.24,centro=.22,capao=.13,diadema=.12,grajau=.12,paraisopolis=.05,heliopolis=.05)
ESP=['adulta','larga','nova','ipe','jeriva']; MIX={'rica':(.40,.22,.10,.16,.12),'media':(.26,.28,.20,.18,.08),'pobre':(.12,.26,.40,.17,.05),'praia':(.05,.20,.15,.05,.55)}
cl=lambda k:'rica' if DN[k]>.45 else 'media' if DN[k]>.2 else 'pobre'
MA=pickle.load(open('malha.pkl','rb')); LGA=dict(LOCAL=4.2,COLETORA=5.4,DIVISA=8.,CONTORNO=8.,ARTERIAL=8.2,MARGINAL=10.5,VTR=10.5,RODOVIA=10.5,SERRA=5.); LGA['VIA DE PEDESTRES']=2.6
DK=json.load(open('decks.json'))+json.load(open('tuneis.json')); Dp=np.array([q[:2] for w,l in DK for q in l]); KD=cKDTree(Dp); X=[];E=[];S=[]
for c,t,l in MA['ar']:
    if t or c in('SERRA','MARGINAL','VTR','RODOVIA'): continue
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]
    if d[-1]<26: continue
    m=l[len(l)//2]; pr=bool(am(baix,*m)); k=ids[int(am(lab,*m))]; den=(.34 if pr else DN[k])*(1.15 if c!='LOCAL' else 1); gosto=np.clip(rng.gamma(2.2,1/2.2),.12,2.3); mix=MIX['praia' if pr else cl(k)]; fav=rng.choice(5,p=mix)   # cada rua tem a sua arvore preferida
    for lado in(-1,1):
        s=np.arange(9+rng.random()*8,d[-1]-9,10.5); s=s+rng.normal(0,1.6,len(s)); s=s[rng.random(len(s))<min(.93,den*gosto)]
        if not len(s): continue
        i=np.clip(np.searchsorted(d,s)-1,0,len(l)-2); u=l[i+1]-l[i]; u/=np.hypot(*u.T)[:,None]+1e-9; q=l[i]+u*(s-d[i])[:,None]+np.c_[-u[:,1],u[:,0]]*lado*(LGA[c]+1.0); X.append(q); e=np.where(rng.random(len(q))<.62,fav,rng.choice(5,len(q),p=mix)); E.append(e); S.append(np.clip(rng.normal(1,.11,len(q)),.72,1.28))
X=np.concatenate(X);E=np.concatenate(E);S=np.concatenate(S); ok=(ad(X[:,0],X[:,1])>.55)&(KD.query(X,k=1)[0]>13)&am(terra,X[:,0],X[:,1])&~contains_xy(LAGO.buffer(3),X[:,0],X[:,1]); X,E,S=X[ok],E[ok],S[ok]; nr=len(X)
o=np.argsort(rng.random(nr)); K=cKDTree(X); fica=np.ones(nr,bool)      # uma nao nasce dentro da outra
for i in o:
    if fica[i]:
        for j in K.query_ball_point(X[i],5.2):
            if j!=i: fica[j]=False
X,E,S=X[fica],E[fica],S[fica]; nr=len(X)
# ---- parques: mata, gramado e clareira
na,nb=ruido(150,3),ruido(48,4); PX=[]
for n,k,u,a in PQ:
    u=u.buffer(-3); a0,b0,a1,b1=u.bounds; gx,gy=np.meshgrid(np.arange(a0,a1,7.6),np.arange(b0,b1,7.6)); q=np.c_[gx.ravel(),gy.ravel()]+rng.uniform(-3.4,3.4,(gx.size,2)); q=q[contains_xy(u,q[:,0],q[:,1])]; f=na(q[:,0],q[:,1])*.7+nb(q[:,0],q[:,1])*.6; pr_=np.clip(.52+f*.42,.03,.96); bo=np.array([u.exterior.distance(Point(*v)) if u.geom_type=='Polygon' else u.boundary.distance(Point(*v)) for v in q])<13; pr_=np.where(bo,np.maximum(pr_,.62),pr_); q=q[rng.random(len(q))<pr_]; PX.append(q)
PX=np.concatenate(PX); ok=(ad(PX[:,0],PX[:,1])>2.5)&~contains_xy(LAGO.buffer(2.5),PX[:,0],PX[:,1])&(KD.query(PX,k=1)[0]>12); PX=PX[ok]; e=rng.choice(5,len(PX),p=(.36,.26,.12,.14,.12)); s=np.clip(rng.normal(1.08,.17,len(PX)),.65,1.5)
X=np.r_[X,PX];E=np.r_[E,e];S=np.r_[S,s]; print('arvores de calcada',nr,'de parque',len(PX),'total',len(X),dict(zip(ESP,np.bincount(E))))
kk=[ids[int(v)] for v in am(lab,X[:nr,0],X[:nr,1])]; print(collections.Counter(kk).most_common())
TL=512.; tx=((X[:,0]-x0)/TL).astype(int); ty=((y1-X[:,1])/TL).astype(int); key=ty*100+tx; o=np.lexsort((rng.random(len(X)),key)); X,E,S,key=X[o],E[o],S[o],key[o]; uk,ini,cnt=np.unique(key,return_index=True,return_counts=True)
ux=np.round((X[:,0]-x0)/TL%1*65535).astype('<u2'); uy=np.round((y1-X[:,1])/TL%1*65535).astype('<u2'); bb=np.stack([E,np.round((S-.6)/1.*255)],1).clip(0,255).astype(np.uint8)
# mascara de verde dos parques (8 m)
mw,mh=W//2+W%2,H//2+H%2; gx=x0+(np.arange(mw)*2+1)*p; gy=y1-(np.arange(mh)*2+1)*p; PM=np.zeros((mh,mw),np.float32)
for n,k,u,a in PQ:
    a0,b0,a1,b1=u.bounds; i0,i1=np.searchsorted(gx,[a0-20,a1+20]); j0,j1=int((y1-b1-20)/p/2),int((y1-b0+20)/p/2); XX,YY=np.meshgrid(gx[i0:i1],gy[j0:j1]); PM[j0:j1,i0:i1]=np.maximum(PM[j0:j1,i0:i1],contains_xy(u,XX,YY))
PM=np.clip(gf(PM,.6)*255,0,255).astype(np.uint8)
PT=[('pm',PM.tobytes()),('ux',ux.tobytes()),('uy',uy.tobytes()),('bb',bb.tobytes())]; gzb=gzip.compress(b''.join(q for _,q in PT),9); print('verde MB',len(gzb)/1e6)
# ---- trilhos
NET=pickle.load(open('trilhos.pkl','rb')); TK=[]; KDz=cKDTree(Dp); Dh=np.array([q[2] for w,l in json.load(open('decks.json')) for q in l]); KH=cKDTree(np.array([q[:2] for w,l in json.load(open('decks.json')) for q in l]))
ALTO={'METRÔ L1':lambda x,y:y>2700,'METRÔ L3':lambda x,y:x>2350,'METRÔ L5':lambda x,y:x<-3050,'CPTM L09':lambda x,y:x<1e9}
m=pickle.load(open('margem.pkl','rb')); G_=np.array(b['jogo']['grajau']); a=min(m,key=lambda q:-q[2][:,0].mean())[2]; a=a if a[0,1]>a[-1,1] else a[::-1]; a=a[::4]; est=[]
print('esmeralda margem',a[0],a[-1])
fim=np.array([[a[-1,0]+120,a[-1,1]-350],[-2450.,-6900.],[-1500.,-7350.],G_+[-350,250]]); q=np.r_[a,fim]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; t=np.arange(0,d[-1],10.); q=np.c_[np.interp(t,d,q[:,0]),np.interp(t,d,q[:,1])]; from scipy.ndimage import gaussian_filter1d as g1; q=np.c_[g1(q[:,0],7,mode='nearest'),g1(q[:,1],7,mode='nearest')]
fr=[('Pinheiros',.10),('Cidade Jardim',.24),('Berrini',.38),('Santo Amaro',.56),('Socorro',.72),('Grajaú',.985)]; NET.append(dict(id='CPTM L09',cor='#2fae9c',q=q,est=[(n,'',q[int(f*(len(q)-1))]) for n,f in fr]))
for N in NET:
    q=N['q']; al=np.array([ALTO.get(N['id'],lambda x,y:False)(*v) for v in q]); gz=az(q[:,0],q[:,1]); h=np.maximum(gz,0)+7.6; D_,I_=KH.query(q,distance_upper_bound=13); h=np.where(np.isfinite(D_),np.maximum(h,Dh[np.minimum(I_,len(Dh)-1)]+6.8),h)
    for _ in range(3000//10):       # rampa de no maximo 3,5%
        h2=h.copy(); h2[1:]=np.maximum(h2[1:],h[:-1]-.35); h2[:-1]=np.maximum(h2[:-1],h[1:]-.35)
        if np.abs(h2-h).max()<1e-3: break
        h=h2
    h=g1(h,3,mode='nearest'); e=np.flatnonzero(np.diff(np.r_[0,al,0])); tre=[]
    for i,j in zip(e[::2],e[1::2]):
        if j-i<25: continue
        hh=h[i:j].copy(); n=min(28,(j-i)//3); r=np.linspace(0,1,n)
        if i>0: hh[:n]=gz[i:i+n]-6+(hh[:n]-gz[i:i+n]+6)*r      # sai da boca do tunel
        if j<len(q)-1: hh[-n:]=gz[j-n:j]-6+(hh[-n:]-gz[j-n:j]+6)*r[::-1]
        tre.append([[round(float(v[0]),1),round(float(v[1]),1),round(float(z),2)] for v,z in zip(q[i:j],g1(hh,4,mode='nearest'))])
    ES=[]
    for n,_,v in N['est']:
        i=int(np.hypot(*(q-v).T).argmin()); ES.append([n,round(float(q[i,0])),round(float(q[i,1])),bool(al[i])])
    TK.append(dict(n=N['id'],c=N['cor'],q=np.round(q[::3]).astype(int).tolist(),t=tre,e=ES)); print(N['id'],'km',len(q)/100,'elevado km',sum(len(v) for v in tre)/100,'altura max',round(float(max([v[2] for w in tre for v in w] or [0]))),'estacoes',len(ES))
open('dist/d/verde.js','w').write('window.VERDE='+json.dumps(dict(partes=[(k,len(q)) for k,q in PT],tl=TL,tiles=[[int(k%100),int(k//100),int(i),int(c)] for k,i,c in zip(uk,ini,cnt)],lagos=LG,trilhos=TK,esp=ESP,mw=mw,mh=mh),ensure_ascii=False,separators=(',',':'))+';window.VERDEB="'+base64.b64encode(gzb).decode()+'";')
pickle.dump(dict(X=X,E=E,LAGO=LAGO),open('verde.pkl','wb'))
