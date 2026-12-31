# Mao das ruas: a de verdade (OpenStreetMap) onde temos o dado; pista dupla e marginal pela regra da direita; o resto mao dupla
import numpy as np,pickle,json,math,collections,gzip,base64,networkx as nx,osmium
from pyproj import Transformer
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates
b=json.load(open('base.json')); T=np.load('terra.npz'); lab=T['lab'];dr=T['drio']; ids=b['ids']; p,x0,y1=b['p'],b['x0'],b['y1']; H,W=lab.shape; c0=np.array(b['c']); off={i:np.array(b['jogo'][k])-np.array(b['real'][k])-c0 for i,k in enumerate(ids)}; ex=json.load(open('extra.json')); ysul=ex['ysul']
am=lambda A,x,y:A[np.clip(((y1-np.asarray(y))/p).astype(int),0,H-1),np.clip(((np.asarray(x)-x0)/p).astype(int),0,W-1)]
AR=[a for a in pickle.load(open('malha.pkl','rb'))['ar']]; n=len(AR)
def dens(l,s=5.): d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; t=np.linspace(0,d[-1],max(2,int(d[-1]/s)+1)); return np.c_[np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1])]
tr=Transformer.from_crs(4326,31983,always_xy=True); Q=[];A=[];S=[];nw=0
for o in osmium.FileProcessor('/home/claude/osm/r5git/data/spo_osm.pbf').with_locations():
    if o.is_way() and 'highway' in o.tags and o.tags['highway'] not in('footway','path','cycleway','steps','pedestrian','service'):
        try: l=np.array(tr.transform([v.location.lon for v in o.nodes],[v.location.lat for v in o.nodes])).T
        except Exception: continue
        if len(l)<2: continue
        ow=o.tags.get('oneway'); s=1 if ow in('yes','1','true') or o.tags.get('junction')=='roundabout' or o.tags['highway'] in('motorway','motorway_link') else -1 if ow=='-1' else 0; q=dens(l,4.); Q.append(q);A.append(np.arctan2(np.gradient(q[:,1]),np.gradient(q[:,0])));S+=[s]*len(q); nw+=1
Q=np.concatenate(Q);A=np.concatenate(A);S=np.array(S);K=cKDTree(Q); print('vias com mao no dado',nw,'pontos',len(Q))
D=np.zeros(n,int); fonte=np.zeros(n,int); ds=[dens(l) for _,_,l in AR]; an=[np.arctan2(np.gradient(q[:,1]),np.gradient(q[:,0])) for q in ds]; st=collections.Counter(); km=np.array([np.hypot(*np.diff(l,axis=0).T).sum() for _,_,l in AR])/1000
for i,(c,t,l) in enumerate(AR):
    m=ds[i][len(ds[i])//2]
    if m[1]<ysul or c in('SERRA','CONTORNO','DIVISA'): continue
    q=ds[i]-off[int(am(lab,*m))]; d,j=K.query(q,distance_upper_bound=6.5); ok=np.isfinite(d); 
    if ok.mean()<.6: continue
    al=np.cos(A[j[ok]]-an[i][ok]); g=np.abs(al)>.9
    if g.mean()<.6: continue
    v=(np.sign(al[g])*S[j[ok]][g]); D[i]=int(np.sign(v.mean())) if abs(v.mean())>.5 else 0; fonte[i]=1
print('com mao real',int((fonte==1).sum()),'km',round(km[fonte==1].sum()),'mao unica',int((D!=0).sum()))
# marginal: rio a esquerda. pista dupla: a outra pista a esquerda
P=np.concatenate(ds); I=np.repeat(np.arange(n),[len(q) for q in ds]); Z=np.concatenate(an); KK=cKDTree(P); G=dict(ARTERIAL=1,VTR=1,RODOVIA=1,COLETORA=1)
for i,(c,t,l) in enumerate(AR):
    if fonte[i]: continue
    q=ds[i]; u=np.c_[np.cos(an[i]),np.sin(an[i])]; e=np.c_[-u[:,1],u[:,0]]
    if c=='MARGINAL':
        a=am(dr,*(q+e*16).T).mean(); d_=am(dr,*(q-e*16).T).mean(); D[i]=1 if a<d_ else -1; fonte[i]=2; continue
    if c not in G or km[i]<.03: continue
    v=[]
    for k in range(1,len(q)-1):
        s=0
        for j in KK.query_ball_point(q[k],34):
            if I[j]==i or AR[I[j]][0] not in G: continue
            r=P[j]-q[k]; lo=abs(r@u[k]); la=r@e[k]
            if lo<4 and 7<abs(la)<34 and abs(math.sin(Z[j]-an[i][k]))<.2: s=np.sign(la) if s==0 or s==np.sign(la) else 2
        v.append(s if s!=2 else 0)
    v=np.array(v)
    if len(v) and abs(v.mean())>.6: D[i]=int(np.sign(v.mean())); fonte[i]=2
print('pela regra',int((fonte==2).sum()),'km',round(km[fonte==2].sum()))
# da para chegar em todo lugar? senao, abre a mao onde prende
E=np.array([l[k] for _,_,l in AR for k in(0,-1)]); KE=cKDTree(E); g=nx.Graph(); g.add_nodes_from(range(2*n)); g.add_edges_from(KE.query_pairs(2.5)); no=np.zeros(2*n,int)
for k,c in enumerate(nx.connected_components(g)):
    for v in c: no[v]=k
abriu=0
for volta in range(60):
    G_=nx.DiGraph(); G_.add_nodes_from(set(no.tolist()))
    for i in range(n):
        a,z=no[2*i],no[2*i+1]
        if D[i]>=0: G_.add_edge(a,z)
        if D[i]<=0: G_.add_edge(z,a)
    C=list(nx.strongly_connected_components(G_)); big=max(C,key=len); fora=[i for i in range(n) if D[i] and ((no[2*i] in big)!=(no[2*i+1] in big) or (no[2*i] not in big and no[2*i+1] not in big))]
    if len(C)==1: break
    fr=[i for i in fora if (no[2*i] in big)!=(no[2*i+1] in big)]; 
    if not fr: break
    # primeiro as de regra e as pequenas
    fr.sort(key=lambda i:(fonte[i]==1,km[i])); usados=set()
    for i in fr:
        f=no[2*i] if no[2*i] not in big else no[2*i+1]
        if f in usados: continue
        usados.add(f); D[i]=0; abriu+=1
print('pedacos presos no fim',len(C)-1,'nos fora',sum(len(c) for c in C)-len(big),'trechos abertos para nao prender',abriu); print('mao unica km',round(km[D!=0].sum()),'de',round(km.sum()))
pickle.dump(dict(D=D,fonte=fonte),open('mao.pkl','wb'))
# para a pagina: linha, classe, mao, grau das pontas
dg=np.bincount(no); CL=dict(LOCAL=0,COLETORA=1,DIVISA=2,CONTORNO=2,ARTERIAL=2,MARGINAL=3,VTR=3,RODOVIA=3,SERRA=0); o=bytearray()
def zz(v): v=int(v); v=v*2 if v>=0 else -v*2-1
def vi(v):
    v=int(v)
    while v>127: o.append(v&127|128); v>>=7
    o.append(v)
x=y=0; nv=0
for i,(c,t,l) in enumerate(AR):
    if t or c not in CL or km[i]<.012: continue
    q=np.round((l-[x0,y1])*4).astype(int); vi(CL[c]|((D[i]+1)<<2)|((dg[no[2*i]]>2)<<4)|((dg[no[2*i+1]]>2)<<5)); vi(len(q)); nv+=1
    for a,z in q: d=a-x; vi(d*2 if d>=0 else -d*2-1); d=z-y; vi(d*2 if d>=0 else -d*2-1); x,y=a,z
z=gzip.compress(bytes(o),9); open('dist/d/vias.js','w').write('window.VIAS=%d;window.VIASB="%s";'%(nv,base64.b64encode(z).decode())); print('vias.js KB',len(z)//1024)
