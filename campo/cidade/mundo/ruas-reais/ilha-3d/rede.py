# A malha vira rede: toda ponta de rua encosta em outra rua, menos os becos que existem de verdade.
import pickle,json,math,collections,numpy as np,networkx as nx
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from scipy.spatial import cKDTree
from skimage.measure import find_contours
from shapely.geometry import LineString,Point,Polygon,MultiLineString,box
from shapely.ops import unary_union,polygonize,linemerge,snap
from shapely.strtree import STRtree
from shapely import prepare,set_precision
b=json.load(open('base.json')); Tz=np.load('terra.npz'); T={k:Tz[k] for k in Tz.files}; ids=b['ids']; p,x0,y1=b['p'],b['x0'],b['y1']; H,W=T['terra'].shape; c0=np.array(b['c']); J={k:np.array(v) for k,v in b['jogo'].items()}; Re={k:np.array(v) for k,v in b['real'].items()}; ex=json.load(open('extra.json')); ysul,cxs=ex['ysul'],ex['cxs']
raw=np.load('base.npz'); lab0,urb0=raw['lab'],raw['urb']; am=lambda A,x,y:A[np.clip(((y1-np.asarray(y))/p).astype(int),0,H-1),np.clip(((np.asarray(x)-x0)/p).astype(int),0,W-1)]
cont=lambda F,v,p=p:[LineString(np.c_[x0+(c[:,1]+.5)*p,y1-(c[:,0]+.5)*p]) for c in find_contours(F.astype(np.float32),v) if len(c)>12]
# campos lisos
q=2; lb=lab0[::q,::q]; lado=np.array([dict(morumbi=1,paraisopolis=1,capao=1,santana=2).get(k,0) for k in ids])
sd=lambda m:(edt(m)-edt(~m))*p
ur=gf((T['urb']|((T['drio']<90)&urb0)).astype(np.float32),3)>.5; durb=sd(ur); durb-=0
f=gf(np.minimum(durb-46,T['drio']-70).astype(np.float32),2.2)
del ur; import gc; gc.collect()
LOOP=[Polygon(c.simplify(1.6).coords) for c in cont(f,0) if c.is_ring]; LOOP=[a.buffer(0) for a in LOOP if a.area>3e5]; print('lados',len(LOOP),[round(a.area/1e6,1) for a in LOOP]); TODO=unary_union(LOOP)
# costura entre bairros do mesmo lado
G=np.stack([gf((lb==i).astype(np.float32),3.6) for i in range(len(ids))]); CEL={}; JA=None
def polis(F):
    F=np.pad(F.astype(np.float32),1,constant_values=-1); r=[]
    for c in find_contours(F,0):
        if len(c)<20: continue
        a=Polygon(np.c_[x0+(c[:,1]-.5)*p*q,y1-(c[:,0]-.5)*p*q]).buffer(0).simplify(2.5)
        r.append(a)
    r.sort(key=lambda a:-a.area); o=None
    for a in r: o=a if o is None else (o.difference(a) if o.contains(a.representative_point()) else o.union(a))
    return o
for i in range(len(ids)):
    m=np.full(G[0].shape,-1.,np.float32)
    for j in range(len(ids)):
        if j!=i: np.maximum(m,G[j],out=m)
    a=polis(G[i]-m); 
    if a is None: continue
    a=a.buffer(7).intersection(TODO); a=a if JA is None else a.difference(JA); JA=a if JA is None else JA.union(a); CEL[i]=a
del G
sobra=[a for a in getattr(TODO.difference(JA),'geoms',[TODO.difference(JA)]) if a.area>.5]; 
for i in list(CEL):
    g=[a for a in getattr(CEL[i],'geoms',[CEL[i]]) if a.geom_type=='Polygon']; sobra+=[a for a in g if a.area<6e4]; CEL[i]=unary_union([a for a in g if a.area>=6e4])
for a in sorted(sobra,key=lambda a:-a.area):
    k=max(CEL,key=lambda k:CEL[k].buffer(.2).intersection(a.boundary).length if CEL[k].distance(a)<.5 else -1); CEL[k]=CEL[k].union(a.buffer(.05))
ANEL=unary_union([a.exterior for a in LOOP]); BORDA=unary_union([a.boundary for a in CEL.values()]+[ANEL]); BORDA=linemerge(BORDA) if BORDA.geom_type!='LineString' else BORDA; print('bairros',len(CEL),{ids[k]:(round(a.area/1e6,1),len(getattr(a,'geoms',[a]))) for k,a in CEL.items()},'divisas km',round(BORDA.length/1000,1))
# ruas originais
L,K,Sl=pickle.load(open('/home/claude/osm/ruas.pkl','rb')); O=pickle.load(open('../osm2.pkl','rb')); NC=['LOCAL','COLETORA','ARTERIAL','VTR']; L=[l for l in L]; mid=np.array([l.mean(0) for l in L])
k1=lambda v:(round(v[0]),round(v[1])); dgo=collections.Counter()
for l in L: dgo[k1(l[0])]+=1; dgo[k1(l[-1])]+=1
# Diadema: quebra nos cruzamentos
def quebra(ws):
    u=collections.Counter(k1(v) for w in ws for v in w[5]); out=[]
    for w in ws:
        l=w[5]; a=0
        for m in range(1,len(l)):
            if m==len(l)-1 or u[k1(l[m])]>1: out.append((NC[w[0]],w[1],w[2],w[4],l[a:m+1])); a=m
    return out
DI=quebra(O['diadema']); dgd=collections.Counter()
for c,br,tu,ly,l in DI: dgd[k1(l[0])]+=1; dgd[k1(l[-1])]+=1
# marca ponte e tunel nas ruas da capital
def dens(l,ps=5.): d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; n=max(2,int(d[-1]/ps)+1); t=np.linspace(0,d[-1],n); return np.c_[np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1])]
ZP=[];ZA=[];ZI=[]
for n,w in enumerate(O['pontes']): q_=dens(w[5],3.); a=np.arctan2(np.gradient(q_[:,1]),np.gradient(q_[:,0])); ZP.append(q_);ZA.append(a);ZI+=[n]*len(q_)
ZP=np.concatenate(ZP);ZA=np.concatenate(ZA);ZI=np.array(ZI); KZ=cKDTree(ZP)
def marca(l):
    q_=dens(l,4.); a=np.arctan2(np.gradient(q_[:,1]),np.gradient(q_[:,0])); d,i=KZ.query(q_,distance_upper_bound=4.5); ok=np.isfinite(d); 
    if ok.mean()<.72: return 0
    ok2=ok.copy(); ok2[ok]=np.abs(np.sin(ZA[i[ok]]-a[ok]))<.3
    if ok2.mean()<.7: return 0
    w=O['pontes'][collections.Counter(ZI[i[ok2]].tolist()).most_common(1)[0][0]]; return 2 if w[2] and not w[1] else 1
R=[]  # dict(c,l,t(0 chao,1 ponte,2 tunel),s, ra, rb: ponta real?, bairro)
FA=BORDA.buffer(11.5); prepare(FA); st=collections.Counter()
for i,k in enumerate(ids):
    if i not in CEL: continue
    off=J[k]-Re[k]-c0; cel=CEL[i]; prepare(cel); 
    fonte=[(c,1 if br else 2 if tu else 0,l,None,dgd) for c,br,tu,ly,l in DI] if k=='diadema' else [(K[j],-1,L[j],Sl[j],dgo) for j in np.where(np.hypot(*(mid-c0-Re[k]).T)<4600)[0]]
    for c,t,l,s,dg in fonte:
        g=LineString(l+off)
        if not cel.intersects(g): continue
        if t<0: t=marca(l)
        a,z=l[0]+off,l[-1]+off; ra,rz=dg[k1(l[0])]==1,dg[k1(l[-1])]==1; u=g.intersection(cel).difference(FA)
        for h in (u.geoms if hasattr(u,'geoms') else [u]):
            if h.is_empty or h.geom_type!='LineString' : continue
            q_=np.array(h.coords); pa=np.hypot(*(q_[0]-a))<.05; pz=np.hypot(*(q_[-1]-z))<.05; corta=[not pa,not pz]
            if h.length<9 and any(corta): st['migalha']+=1; continue
            for e in(0,1):      # ponta cortada: entra reta na avenida da divisa
                if corta[e]:
                    pt=Point(q_[0 if e==0 else -1]); z_=np.array(BORDA.interpolate(BORDA.project(pt)).coords[0])
                    if np.hypot(*(z_-np.array(pt.coords[0])))<16: q_=np.r_[[z_],q_] if e==0 else np.r_[q_,[z_]]; st['encostou na divisa']+=1
                    else: st['cortada longe']+=1
            R.append(dict(c=c,l=q_,t=t,s=s,ra=(rz and pz) if False else (ra and pa),rz=(rz and pz),i=i))
print('trechos',len(R),dict(st),'pontes',sum(r['t']==1 for r in R),'tuneis',sum(r['t']==2 for r in R))
pickle.dump(dict(R=R,BORDA=BORDA,ANEL=ANEL,CEL=CEL,TODO=TODO),open('rede1.pkl','wb'))
