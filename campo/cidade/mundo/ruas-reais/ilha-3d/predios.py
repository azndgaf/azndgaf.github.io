# Poe os predios na rua, lote por lote, pela tabela do Designer (que-predio-vai-onde.json). Bairro novo = mais um id em FAZ.
import numpy as np,pickle,json,math,gzip,base64,sys
from scipy.ndimage import map_coordinates,gaussian_filter as gf
from shapely import contains_xy
from shapely.ops import unary_union
FAZ=sys.argv[1].split(',') if len(sys.argv)>1 else None
b=json.load(open('base.json')); T=np.load('terra.npz'); lab=T['lab']; terra=T['terra']; baix=T['baix']; ids=b['ids']; p,x0,y1=b['p'],b['x0'],b['y1']; H,W=terra.shape; d1=np.load('d1.npy').astype(np.float32); rng=np.random.default_rng(21)
am=lambda A,x,y:A[np.clip(((y1-np.asarray(y))/p).astype(int),0,H-1),np.clip(((np.asarray(x)-x0)/p).astype(int),0,W-1)]
ad=lambda x,y:map_coordinates(d1,[(y1-np.asarray(y))/p-.5,(np.asarray(x)-x0)/p-.5],order=1,mode='nearest')
g=8.; W2,H2=int(W*p/g),int(H*p/g); zt=np.fromfile('z.f32',np.float32).reshape(H2,W2); az=lambda x,y:map_coordinates(zt,[(y1-np.asarray(y))/g-.5,(np.asarray(x)-x0)/g-.5],order=1,mode='nearest')
PQ=pickle.load(open('parques.pkl','rb')); parq=unary_union([u for _,_,u,_ in PQ]).buffer(4); MA=pickle.load(open('malha.pkl','rb')); LGA=dict(LOCAL=4.2,COLETORA=5.4,DIVISA=8.,CONTORNO=8.,ARTERIAL=8.2,MARGINAL=10.5,VTR=10.5,RODOVIA=10.5,SERRA=5.); LGA['VIA DE PEDESTRES']=2.6
Q=json.load(open('/home/claude/campo-repo/campo/interiores/bairros/que-predio-vai-onde.json')); FN=list(Q['familias']); BQ={v['id'] or k.lower():v for k,v in Q['bairros'].items()}; F=Q['familias']
PROF=dict(laje=(8,14),lote5=(9,14),geminado=(10,14),conjunto=(11,13),tres=(12,18),guarita=(16,24),antigo=(16,26),centro=(14,24),brise=(18,28),sobrado_loja=(10,18),galpao=(18,40),muro_rico=(12,18),casa_moderna=(12,18),torre_varanda=(16,24),vidro=(26,44),praia=(16,24))
VAO=dict(guarita=3.,vidro=6.,conjunto=5.,torre_varanda=6.,praia=2.,muro_rico=2.5,casa_moderna=4.)
eixo=[(-1500,200),(1050,1160)]; pau=np.array([-853.8,611.3]); dirp=np.array([math.cos(.735),math.sin(.735)])   # avenida Paulista
def naPaulista(m): v=m-pau; return abs(v@np.array([-dirp[1],dirp[0]]))<95 and abs(v@dirp)<1700
O={}      # ocupacao de 1 em 1 metro
def livre(c,u,n,w,d,marca=False):
    a=np.arange(-w/2+.35,w/2-.3,.9); e=np.arange(.4,d-.2,.9); A,E=np.meshgrid(a,e); P=c+A.reshape(-1,1)*u+E.reshape(-1,1)*n; k=[(int(i),int(j)) for i,j in np.floor(P)]
    if marca: [O.__setitem__(q,1) for q in k]; return True
    return not any(q in O for q in k)
R=[]; RK=dict(ARTERIAL=0,DIVISA=0,COLETORA=1,LOCAL=2); S=[]
for c,t,l in MA['ar']:
    if t or c not in RK: continue
    m=l[len(l)//2]; k='baixada' if bool(am(baix,*m)) else ids[int(am(lab,*m))]; q=np.hypot(*np.diff(l,axis=0).T).sum()
    if (FAZ is None or k in FAZ) and k in BQ and q>14: S.append((RK[c],-q,k,c,l))
S.sort(key=lambda s:s[:2]); print('ruas',len(S)); cont={}
for _,_,k,c,l in S:
    B=BQ[k]; mist=dict(B['mistura']); rs=B['resto']; [mist.__setitem__(r_,B['resto_pct']/len(rs)) for r_ in rs]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; L=d[-1]; m=l[len(l)//2]
    if k=='paulista_augusta' and naPaulista(m) and c in('ARTERIAL','DIVISA'): mist=dict(vidro=60,brise=25,antigo=15)
    if c=='LOCAL': mist={a:v for a,v in mist.items() if a not in('vidro','brise')} or mist
    if c!='LOCAL' and k=='grajau': mist['sobrado_loja']=60
    no=list(mist); pr=np.array([mist[a] for a in no],float); pr/=pr.sum(); fav=rng.choice(no,p=pr)
    for lado in(-1,1):
        s=1.5+rng.random()*2
        while s<L-3:
            f=fav if rng.random()<.45 else rng.choice(no,p=pr); q=F[f]; w=rng.uniform(*q['lote_m']); w=round(w/.9)*.9; va=VAO.get(f,0.)
            if s+w>L-1: 
                w=L-1-s; f='sobrado_loja' if 'sobrado_loja' in mist and c!='LOCAL' else next((a for a in('lote5','laje','geminado','antigo','muro_rico','praia') if a in mist),'antigo')
                if w<4.2: break
                w=min(w,F[f]['lote_m'][1]); va=0
            i=min(np.searchsorted(d,s+w/2)-1,len(l)-2); i=max(i,0); u=(l[i+1]-l[i])/(d[i+1]-d[i]+1e-9); ce=l[i]+u*(s+w/2-d[i]); n=np.array([-u[1],u[0]])*lado; W_=w-va; rec=rng.uniform(*F[f]['recuo_m']) if f in F else 0
            fr=ce+n*(LGA[c]+2.75+rec); pf=rng.uniform(*PROF[f]); ok=False
            for z_ in(1,.75,.55,.4):
                de=pf*z_; pt=np.array([fr+u*a*W_/2+n*e for a in(-1,0,1) for e in(0,de/2,de)])
                if ad(pt[:,0],pt[:,1]).min()>2.35 and am(terra,pt[:,0],pt[:,1]).all() and not contains_xy(parq,pt[:,0],pt[:,1]).any() and livre(fr,u,n,W_,de): ok=True; break
                if de<6: break
            if ok:
                livre(fr,u,n,w,de,True); lo,hi=F[f]['andares']; a=int(np.clip(round(lo+(hi-lo)*rng.beta(1.6,2.1)),lo,hi)); zf=float(az(fr[:1],fr[1:])[0]); zm=float(az(pt[:,0],pt[:,1]).min()); alt=dict(vidro=3.9,centro=3.2,brise=3.0,galpao=5.6).get(f,2.8)*a+(1.1 if f not in('laje','lote5') else .9 if rng.random()<.6 else .2)
                R.append((fr[0]+n[0]*de/2,fr[1]+n[1]*de/2,zf,zf-zm+.6,math.atan2(-n[1],-n[0]),W_,de,alt,FN.index(f),rng.integers(256))); cont[(k,f)]=cont.get((k,f),0)+1; s+=w+(.0 if f in('laje','lote5','sobrado_loja','centro','antigo','geminado','brise') else .4)
            else: s+=min(w,4.5)
R=np.array(R); print('predios',len(R)); print({f'{a}:{c}':n for (a,c),n in sorted(cont.items())})
q=np.zeros((len(R),10),np.int16); q[:,0]=np.round(R[:,0]*4-0); q[:,1]=np.round((R[:,1]+3800)*3); q[:,2]=np.round(R[:,2]*40); q[:,3]=np.round(R[:,3]*40); q[:,4]=np.round(R[:,4]*10000); q[:,5]=np.round(R[:,5]*50); q[:,6]=np.round(R[:,6]*50); q[:,7]=np.round(R[:,7]*50); q[:,8]=R[:,8]; q[:,9]=R[:,9]
z=gzip.compress(q.tobytes(),9); open('dist/d/predios.js','w').write("window.PREDB='"+base64.b64encode(z).decode()+"';"); print('KB',len(z)//1024)
json.dump(dict(leia='x leste, y norte, z chao na frente (m). desce = quanto o pe desce ate o ponto mais baixo. giro = para onde a frente olha, em radianos, de leste para norte. centro e o meio da caixa.',campos=['x','y','z','desce','giro','largura','fundo','altura','familia','semente'],familias=FN,lotes=[[round(float(v),2) for v in r] for r in R]),open('predios.json','w'),separators=(',',':'))
