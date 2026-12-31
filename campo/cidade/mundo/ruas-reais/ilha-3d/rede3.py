from rede2 import *
from scipy.ndimage import distance_transform_edt as edt
E,no,OT,noo,C,ret=pickle.load(open('rede2.pkl','rb')); O=pickle.load(open('../osm2.pkl','rb')); NC=['LOCAL','COLETORA','ARTERIAL','VTR']; rng=np.random.default_rng(5)
# ligacoes que atravessaram o rio por engano: saem, e a ponta volta para a marginal do proprio lado
f_=lambda l:np.concatenate([np.linspace(a,z,max(2,int(np.hypot(*(z-a))/3)+1)) for a,z in zip(l[:-1],l[1:])])
def molha(l): q=f_(l); return ((am(T['drio'],q[:,0],q[:,1])<53)&(q[:,1]>ysul+1500)).any()
ru=[n for n,(c,l) in enumerate(E) if molha(l)]; pt={v for n in ru for v in no[n]}; E=[e for n,e in enumerate(E) if n not in set(ru)]; no=[q for n,q in enumerate(no) if n not in set(ru)]; dg_=collections.Counter(x for q in no+noo for x in q); vv=np.array(sorted(dg_)); Kc=cKDTree(C[vv]); vz=collections.defaultdict(set)
for a_,z_ in no: vz[a_].add(z_); vz[z_].add(a_)
nl=0
for v in pt:
    if dg_[v]!=1: continue
    d,i=Kc.query(C[v],40)
    for d_,w in zip(d,vv[i]):
        if 1<d_<130 and w not in vz[v] and dg_[w]>1 and not molha(np.array([C[v],C[w]])): E.append(('LOCAL',np.array([C[v],C[w]]))); no.append((v,w)); nl+=1; break
print('atravessavam o rio',len(ru),'religadas',nl)
# ---- Baixada
k1=lambda v:(round(v[0]),round(v[1])); u=collections.Counter(k1(v) for w in O['santos'] for v in w[5]); SA=[]; dg=collections.Counter()
for w in O['santos']:
    l=w[5]; a=0
    for m in range(1,len(l)):
        if m==len(l)-1 or u[k1(l[m])]>1: SA.append((NC[w[0]],1 if w[1] else 2 if w[2] else 0,l[a:m+1])); dg[k1(l[a])]+=1; dg[k1(l[m])]+=1; a=m
off=np.array([ex['SX'],ex['SY']]); bx=T['baix']&T['terra']; db=edt(bx)*p; ch=[];ot=[];re_=[]
for c,t,l in SA:
    g=l-off; d=np.concatenate([np.linspace(a,z,max(2,int(np.hypot(*(z-a))/6)+1)) for a,z in zip(g[:-1],g[1:])])
    if am(db,d[:,0],d[:,1]).min()<30: continue
    (ch.append((c,g)) if t==0 else ot.append((c,t,g)))
    for e in(0,-1):
        if dg[k1(l[e])]==1: re_.append(g[e])
S=planta(ch,ot,np.array(re_),'baixada')
Cb=S[4]; 
# ---- pontes sobre os rios: ligam marginal com marginal, de preferencia onde chega avenida
deg=collections.Counter(x for q in no+noo for x in q); forca=collections.defaultdict(int)
for (c,l),(a,z) in zip(E,no):
    for v in(a,z): forca[v]=max(forca[v],CO[c] if c not in('MARGINAL','CONTORNO') else 0)
mar={v for (c,l),q in zip(E,no) if c=='MARGINAL' for v in q}; mar=[v for v in mar if deg[v]>=3]; M=C[mar]; Km=cKDTree(M); cand=[]
for i,v in enumerate(mar):
    for j in Km.query_ball_point(M[i],205):
        d=np.hypot(*(M[i]-M[j]))
        if j<=i or d<118: continue
        q=np.linspace(M[i],M[j],25); r=am(T['drio'],q[:,0],q[:,1])
        if r[8:17].min()>18 or r[0]<60 or r[-1]<60 or (r<48).mean()<.45: continue
        cand.append((d*1.0-28*min(forca[v],4)-28*min(forca[mar[j]],4),v,mar[j]))
cand.sort(); PR=[]
for s,a,z in cand:
    m=(C[a]+C[z])/2
    if all(np.hypot(*(m-(C[q]+C[w])/2))>560 for q,w in PR): PR.append((a,z))
for a,z in PR: OT.append(('ARTERIAL',3,np.array([C[a],C[z]]))); noo.append((a,z))
print('pontes sobre os rios',len(PR),'candidatas',len(cand))
# ---- serra e mirante
G=J['grajau']; Sn=J['santana']; sul=[v for v in range(len(C)) if deg[v]>=3 and abs(C[v][0]-(G[0]+650))<500 and C[v][1]<ysul+190]; a=min(sul,key=lambda v:C[v][1]); topo=[v for v in range(len(Cb)) if abs(Cb[v][0]-(G[0]+650))<700]; z=max(topo,key=lambda v:Cb[v][1]); A,Z=C[a],Cb[z]; t=np.linspace(0,1,420); sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
sx=A[0]+(Z[0]-A[0])*t+sm(t/.1)*sm((1-t)/.12)*760*np.sin(t*2*math.pi*4); SER=np.c_[sx,A[1]+(Z[1]-A[1])*t]; print('serra de',A.round(),'a',Z.round(),'km',LineString(SER).length/1000)
nor=max((v for v in range(len(C)) if deg[v]>=3 and am(T['drio'],*C[v])>400),key=lambda v:C[v][1]); A=C[nor]; Z=np.array([Sn[0]+600,Sn[1]+2350.]); L_=Z-A; n_=np.array([-L_[1],L_[0]])/np.hypot(*L_); MIR=A+L_*t[:,None]+n_*(sm(t/.12)*sm((1-t)/.1)*520*np.sin(t*2*math.pi*2.5))[:,None]; print('cantareira de',A.round(),'a',Z.round(),'km',LineString(MIR).length/1000)
ar=[(c,0,l) for c,l in E]+[(c,t_,l) for c,t_,l in OT]+[(c,0,l) for c,l in S[0]]+[(c,t_,l) for c,t_,l in S[2]]+[('SERRA',0,SER),('SERRA',0,MIR)]
# ---- conferencia final, com regua
f=lambda l:np.concatenate([np.linspace(a,z,max(2,int(np.hypot(*(z-a))/4)+1)) for a,z in zip(l[:-1],l[1:])]); agua=0;fora=0
for c,t_,l in ar:
    if t_: continue
    q=f(l); r=am(T['drio'],q[:,0],q[:,1]); s=(r<52)&(q[:,1]>ysul+1500); agua+=s.any(); fora+=(~am(T['terra'],q[:,0],q[:,1])).any() or am(T['rep'],q[:,0],q[:,1]).any()
P=np.array([l[k] for c,t_,l in ar for k in(0,-1)]); K=cKDTree(P); g=nx.Graph(); g.add_edges_from(K.query_pairs(2.5)); g.add_nodes_from(range(len(P))); 
for i in range(len(ar)): g.add_edge(2*i,2*i+1)
print('CONFERENCIA: ruas dentro do rio',agua,'| fora da terra ou na represa',fora,'| pedacos separados',nx.number_connected_components(g),'| trechos',len(ar),'| km',round(sum(LineString(l).length for _,_,l in ar)/1000)); 
pickle.dump(dict(ar=ar,ret=np.r_[ret,S[5]],ser=SER,mir=MIR),open('malha.pkl','wb')); print(collections.Counter(c for c,_,_ in ar),collections.Counter(t_ for _,t_,_ in ar))
