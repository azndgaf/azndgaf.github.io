# Mapa do mundo com ruas REAIS, 1:1. Bairro novo = uma linha em BAIRROS (longitude, latitude, peso em metros). O resto se arruma.
import numpy as np,pickle,math,json,sys
from pyproj import Transformer
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,binary_fill_holes,label as rot,map_coordinates
R=np.random.default_rng(4); tr=Transformer.from_crs(4326,31983,always_xy=True)
BAIRROS={ # id: nome, lon, lat, peso (quanto de terra ele puxa, m), lado do rio
 'paulista_augusta':('Paulista e Augusta',-46.6545,-23.5615,900,0),'jardins':('Jardins',-46.6700,-23.5690,150,0),'centro':('Centro',-46.6385,-23.5455,250,0),
 'liberdade':('Liberdade',-46.6340,-23.5600,0,0),'perdizes':('Perdizes',-46.6760,-23.5360,100,0),'pinheiros':('Pinheiros',-46.6900,-23.5640,150,0),
 'ibirapuera':('Ibirapuera',-46.6570,-23.5880,350,0),'morumbi':('Morumbi',-46.7180,-23.5990,250,1),'paraisopolis':('Paraisópolis',-46.7270,-23.6170,-150,1),
 'capao':('Capão e Campo Limpo',-46.7690,-23.6560,150,1),'heliopolis':('Heliópolis',-46.5930,-23.6120,-100,0),'ipiranga':('Ipiranga',-46.6090,-23.5870,100,0),
 'mooca_tatuape':('Mooca e Tatuapé',-46.5780,-23.5440,250,0),'santo_amaro':('Santo Amaro',-46.7080,-23.6520,0,0),'interlagos':('Interlagos',-46.6970,-23.7000,100,0),
 'grajau':('Grajaú',-46.6960,-23.7370,450,0),'santana':('Santana',-46.6260,-23.4990,350,2),'diadema':('Diadema',-46.6230,-23.6860,250,0)}
FIXO={'diadema':(1500.,-4950.)}   # lugar escolhido a mao
PASSO=4.
cx,cy=tr.transform(*BAIRROS['paulista_augusta'][1:3]); real={k:np.array(tr.transform(v[1],v[2]))-(cx,cy) for k,v in BAIRROS.items()}
def encolhe(d): return d if d<2100 else 2100+(d-2100)*.47 if d<6000 else 3933+(d-6000)*.25
jogo={k:p*(encolhe(np.hypot(*p))/max(1,np.hypot(*p))) for k,p in real.items()}
jogo.update({k:np.array(v) for k,v in FIXO.items()})
for k in jogo: print('%-18s real %5.1f km  jogo %5.1f km  (%.0f, %.0f)'%(k,np.hypot(*real[k])/1000,np.hypot(*jogo[k])/1000,*jogo[k]))
P=np.array(list(jogo.values())); x0,x1=P[:,0].min()-3300,P[:,0].max()+3300; y0,y1=P[:,1].min()-7300,P[:,1].max()+3900; W,H=int((x1-x0)/PASSO),int((y1-y0)/PASSO); print('raster',W,H)
xs=x0+(np.arange(W)+.5)*PASSO; ys=y1-(np.arange(H)+.5)*PASSO; X,Y=np.meshgrid(xs,ys)
def ru(s): q=gf(R.normal(0,1,(H//4+1,W//4+1)),s/4/PASSO,mode='wrap'); q/=q.std(); return np.kron(q,np.ones((4,4)))[:H,:W]
n1,n2=gf(ru(420),4),gf(ru(420),4); n3,n4=gf(ru(150),4),gf(ru(150),4)
Xw,Yw=X+n1*260+n3*45,Y+n2*260+n4*45
ids=list(BAIRROS); best=np.full((H,W),1e9); lab=np.zeros((H,W),np.int8)
for i,k in enumerate(ids): d=np.hypot(Xw-jogo[k][0],Yw-jogo[k][1])-BAIRROS[k][3]; u=d<best; best[u]=d[u]; lab[u]=i
terra_u=best+ru(260)*110+ru(900)*120<980
dl=edt(~terra_u)*PASSO<1150; terra_u=edt(dl)*PASSO>1150-60*ru(500)*.6          # cidade: o que esta perto de um bairro
L_,_=rot(terra_u); terra_u=L_==np.bincount(L_[L_>0]).argmax(); terra_u=binary_fill_holes(terra_u); terra_u=gf(terra_u.astype(float),14)>.5
np.savez_compressed('base.npz',lab=lab,urb=terra_u,X0=x0,Y1=y1)
json.dump(dict(x0=x0,y1=y1,W=W,H=H,p=PASSO,ids=ids,real={k:list(real[k]) for k in ids},jogo={k:list(jogo[k]) for k in ids},c=[cx,cy]),open('base.json','w'))
print('cidade km2',terra_u.sum()*PASSO**2/1e6,{k:round(((lab==i)&terra_u).sum()*PASSO**2/1e6,1) for i,k in enumerate(ids)})
# ruas: cada bairro traz as suas, deslocadas inteiras
L,K,S=pickle.load(open('/home/claude/osm/ruas.pkl','rb')); mid=np.array([l.mean(0) for l in L])-(cx,cy); at=lambda A,x,y:A[np.clip(((y1-y)/PASSO).astype(int),0,H-1),np.clip(((x-x0)/PASSO).astype(int),0,W-1)]
SAI=[]
O2=pickle.load(open('../osm2.pkl','rb')); NC=['LOCAL','COLETORA','ARTERIAL','VTR']; LD=[w[5] for w in O2['diadema']]; KD=[NC[w[0]] for w in O2['diadema']]; midD=np.array([l.mean(0) for l in LD])-(cx,cy)
for i,k in enumerate(ids):
    off=jogo[k]-real[k]; L_,K_,S_,mid_=(LD,KD,[None]*len(LD),midD) if k=='diadema' else (L,K,S,mid); j=np.where(np.hypot(*(mid_-real[k]).T)<4200)[0]; n=0
    for q in j:
        l=L_[q]-(cx,cy)+off; d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]
        if d[-1]<2: continue
        t=np.unique(np.r_[np.arange(0,d[-1],6.),d]); x,y=np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1]); ok=(at(lab,x,y)==i)&at(terra_u,x,y); e=np.flatnonzero(np.diff(np.r_[0,ok,0]))
        for a,b in zip(e[::2],e[1::2]):
            if b-a<2: continue
            m=np.isin(t[a:b],d); m[0]=m[-1]=True; SAI.append((i,K_[q],np.c_[x[a:b],y[a:b]][m],S_[q])); n+=1
    print(k,n)
pickle.dump(SAI,open('jogo.pkl','wb')); print('trechos',len(SAI),'km',sum(np.hypot(*np.diff(s[2],axis=0).T).sum() for s in SAI)/1000)
