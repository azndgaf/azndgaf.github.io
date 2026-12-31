import pickle,json,math,collections,numpy as np,networkx as nx
from scipy.spatial import cKDTree
from shapely.geometry import LineString,Point
from shapely.ops import unary_union,linemerge
from shapely.strtree import STRtree
from shapely import set_precision
D=pickle.load(open('rede1.pkl','rb')); b=json.load(open('base.json')); ids=b['ids']; J={k:np.array(v) for k,v in b['jogo'].items()}; ex=json.load(open('extra.json')); ysul,cxs=ex['ysul'],ex['cxs']; Tz=np.load('terra.npz'); T={k:Tz[k] for k in('drio','baix','terra','rep','urb')}; p,x0,y1=b['p'],b['x0'],b['y1']; H,W=T['terra'].shape; am=lambda A,x,y:A[np.clip(((y1-np.asarray(y))/p).astype(int),0,H-1),np.clip(((np.asarray(x)-x0)/p).astype(int),0,W-1)]
CO={'VIA DE PEDESTRES':0,'LOCAL':1,'COLETORA':2,'CONTORNO':3,'DIVISA':3,'ARTERIAL':4,'MARGINAL':5,'VTR':5,'RODOVIA':5}
def planta(chao,outros,reais,nome,maxext=48):
    """chao: [(classe,linha)], outros: [(classe,tipo,linha)] ponte/tunel, reais: pontos de beco verdadeiro. Devolve arestas ligadas."""
    G5=.5; ln=[set_precision(LineString(l),G5) for _,l in chao]; ok=[i for i,l in enumerate(ln) if l.length>1]; ln=[ln[i] for i in ok]; cl=[chao[i][0] for i in ok]
    def nodar(ln,cl):
        U=unary_union(ln); U=set_precision(U,G5); pc=list(getattr(U,'geoms',[U])); tr=STRtree(ln); r=[]
        for g in pc:
            if g.length<.6: continue
            m=g.interpolate(.5,normalized=True); k=[j for j in tr.query(m.buffer(1.5)) if ln[j].distance(m)<1.1]; r.append((max((cl[j] for j in k),key=lambda c:CO[c]) if k else 'LOCAL',np.array(g.coords)))
        return r
    E=nodar(ln,cl); OT=[(c,t,np.array(set_precision(LineString(l),G5).coords)) for c,t,l in outros if LineString(l).length>4]; rel=[]
    KR=cKDTree(reais) if len(reais) else None
    for volta in range(4):
        # nos: junta o que esta a menos de 2,2 m
        P=np.array([e[1][k] for e in E for k in(0,-1)]+[o[2][k] for o in OT for k in(0,-1)]); Kt=cKDTree(P); g=nx.Graph(); g.add_nodes_from(range(len(P))); g.add_edges_from(Kt.query_pairs(2.2)); nid=np.zeros(len(P),int); C=[]
        for n,cc in enumerate(nx.connected_components(g)):
            cc=list(cc); nid[cc]=n; C.append(P[cc].mean(0))
        C=np.array(C); E2=[]; no=[]; OT2=[];noo=[]
        for i,(c,l) in enumerate(E):
            a,z=nid[2*i],nid[2*i+1]; L=np.hypot(*np.diff(l,axis=0).T).sum()
            if a==z and L<14: continue
            l=l.copy(); l[0],l[-1]=C[a],C[z]; E2.append((c,l)); no.append((a,z))
        m=2*len(E)
        for i,(c,t,l) in enumerate(OT): a,z=nid[m+2*i],nid[m+2*i+1]; l=l.copy(); l[0],l[-1]=C[a],C[z]; OT2.append((c,t,l)); noo.append((a,z))
        # duplicadas entre os mesmos nos
        vi={}; k2=[]
        for n,((c,l),(a,z)) in enumerate(zip(E2,no)):
            L=np.hypot(*np.diff(l,axis=0).T).sum(); k=(min(a,z),max(a,z),round(L/3))
            if k in vi and a!=z: continue
            vi[k]=n; k2.append(n)
        E=[E2[n] for n in k2]; no=[no[n] for n in k2]; OT=OT2; dg=collections.Counter(x for q in no+noo for x in q); LS=[LineString(l) for _,l in E]; tr=STRtree(LS)
        solt=[(n,e) for n,(a,z) in enumerate(no) for e,v in((0,a),(1,z)) if dg[v]==1]; solo=[(n,e) for n,(a,z) in enumerate(noo) for e,v in((0,a),(1,z)) if dg[v]==1]
        rel.append(dict(volta=volta,trechos=len(E),pontas=len(solt),pontas_ponte=len(solo)))
        # ponta que ja encosta numa rua: cola de verdade
        ins=collections.defaultdict(list); cola=0
        for L_,q_ in((E,solt),(OT,solo)):
            for n,e in q_:
                l=L_[n][-1]; pt=l[0] if e==0 else l[-1]; bs=None
                for j in tr.query(Point(pt).buffer(3.6)):
                    if L_ is E and j==n: continue
                    s_=LS[j].project(Point(pt)); v=np.array(LS[j].interpolate(s_).coords[0]); d=np.hypot(*(v-pt))
                    if d<3.6 and (bs is None or d<bs[0]): bs=(d,j,s_,v)
                if bs: 
                    v=np.round(bs[3]*2)/2; l[0 if e==0 else -1]=v; ins[bs[1]].append((bs[2],v)); cola+=1
        nE=[]
        for n,(c,l) in enumerate(E):
            if n not in ins: nE.append((c,l)); continue
            d_=np.r_[0,np.cumsum(np.hypot(*np.diff(LS[n].coords,axis=0).T))]; ps=sorted(ins[n],key=lambda a:a[0]); at_=[(x,q) for x,q in zip(d_,l)]+ps; at_.sort(key=lambda a:a[0]); q=np.array([a[1] for a in at_]); ct=[0]
            for s_,v in ps: ct.append(int(np.flatnonzero((q==v).all(1))[0]))
            ct=sorted(set(ct+[len(q)-1])); nE+=[(c,q[a:z+1]) for a,z in zip(ct[:-1],ct[1:]) if z>a and np.hypot(*np.diff(q[a:z+1],axis=0).T).sum()>.4]
        rel[-1]['coladas']=cola
        if cola:
            E=nE; P=np.array([e[1][k] for e in E for k in(0,-1)]+[o[2][k] for o in OT for k in(0,-1)]); Kt=cKDTree(P); g=nx.Graph(); g.add_nodes_from(range(len(P))); g.add_edges_from(Kt.query_pairs(2.2)); nid=np.zeros(len(P),int); C=[]
            for n,cc in enumerate(nx.connected_components(g)): cc=list(cc); nid[cc]=n; C.append(P[cc].mean(0))
            C=np.array(C); m=2*len(E); no=[(nid[2*i],nid[2*i+1]) for i in range(len(E))]; noo=[(nid[m+2*i],nid[m+2*i+1]) for i in range(len(OT))]
            E=[(c,np.r_[[C[a]],l[1:-1],[C[z]]]) for (c,l),(a,z) in zip(E,no)]; OT=[(c,t,np.r_[[C[a]],l[1:-1],[C[z]]]) for (c,t,l),(a,z) in zip(OT,noo)]
            dg=collections.Counter(x for q in no+noo for x in q); LS=[LineString(l) for _,l in E]; tr=STRtree(LS); solt=[(n,e) for n,(a,z) in enumerate(no) for e,v in((0,a),(1,z)) if dg[v]==1]; solo=[(n,e) for n,(a,z) in enumerate(noo) for e,v in((0,a),(1,z)) if dg[v]==1]
        if volta==3: break
        nov=[]; tira=set(); PS=np.array([E[n][1][0 if e==0 else -1] for n,e in solt]) if solt else np.zeros((0,2)); KS=cKDTree(PS) if len(PS) else None; usado=set()
        def liga(pt,di,cls,own,alc,alcq):
            # 1) reto em frente 2) outra ponta solta 3) a rua mais perto
            best=None
            for ang in(0,.22,-.22,.45,-.45):
                dd=np.array([di[0]*math.cos(ang)-di[1]*math.sin(ang),di[0]*math.sin(ang)+di[1]*math.cos(ang)]); r=LineString([pt+dd*.8,pt+dd*alc]); d0=1e9;q=None
                for j in tr.query(r):
                    if j==own: continue
                    x=LS[j].intersection(r)
                    if x.is_empty: continue
                    for a in getattr(x,'geoms',[x]):
                        v=np.array(a.coords[0]); d=np.hypot(*(v-pt)); 
                        if d<d0: d0,q=d,v
                if q is not None and (best is None or d0*(1+abs(ang))<best[0]): best=(d0*(1+abs(ang)),q)
                if best and ang==0: break
            if best: return best[1]
            B=Point(pt).buffer(alcq); d0=1e9;q=None
            for j in tr.query(B):
                if j==own: continue
                s=LS[j].project(Point(pt)); v=np.array(LS[j].interpolate(s).coords[0]); d=np.hypot(*(v-pt)); u=(v-pt)/max(d,1e-6)
                if d<alcq and d>.3 and u@di>-.25 and d<d0: d0,q=d,v
            return q
        for m_,(n,e) in enumerate(solt):
            c,l=E[n]; pt=l[0] if e==0 else l[-1]; q=l[1] if e==0 else l[-2]; di=(pt-q)/max(np.hypot(*(pt-q)),1e-6); L=LS[n].length; real=KR is not None and KR.query(pt)[0]<3; forte=CO[c]>=2
            if real and not forte:
                v=liga(pt,di,c,n,20,0) if volta==0 else None       # beco que quase encosta: falha do desenho
                if v is not None: nov.append((c,np.array([pt,v])))
                continue
            v=liga(pt,di,c,n,150 if CO[c]>=4 else 110 if forte else maxext,60 if forte else 34)
            if v is not None: nov.append((c,np.array([pt,v])))
            elif L<45 and not forte: tira.add(n)
        for n,e in solo:
            c,t,l=OT[n]; pt=l[0] if e==0 else l[-1]; q=l[1] if e==0 else l[-2]; di=(pt-q)/max(np.hypot(*(pt-q)),1e-6); v=liga(pt,di,c,-1,120,70)
            if v is not None: nov.append((c,np.array([pt,v])))
        E=nodar([LineString(l) for n,(c,l) in enumerate(E) if n not in tira]+[LineString(l) for c,l in nov],[c for n,(c,l) in enumerate(E) if n not in tira]+[c for c,l in nov])
        rel[-1].update(ligadas=len(nov),tiradas=len(tira))
    # pedacos ilhados
    for vez in range(3):
        g=nx.MultiGraph(); 
        for n,q in enumerate(no): g.add_edge(*q,k=('E',n))
        for n,q in enumerate(noo): g.add_edge(*q,k=('O',n))
        cc=sorted(nx.connected_components(g),key=len,reverse=True); rel.append(dict(pedacos=len(cc),maior=len(cc[0]),total=g.number_of_nodes()))
        if len(cc)==1: break
        pr=cc[0]; Pp=C[list(pr)]; Kp=cKDTree(Pp); lp=list(pr); fora=set()
        for c_ in cc[1:]:
            q=C[list(c_)]; d,i=Kp.query(q); k=d.argmin(); Lc=sum(LineString(E[e['k'][1]][1]).length for u,v,e in g.subgraph(c_).edges(data=True) if e['k'][0]=='E')
            if d[k]<230 and Lc>90: E.append(('LOCAL',np.array([q[k],C[lp[i[k]]]]))); no.append((list(c_)[k],lp[i[k]]))
            else: fora|=c_
        ke=[n for n,(a,z) in enumerate(no) if a not in fora]; E=[E[n] for n in ke]; no=[no[n] for n in ke]; ko=[n for n,(a,z) in enumerate(noo) if a not in fora]; OT=[OT[n] for n in ko]; noo=[noo[n] for n in ko]
    # avenida sem buraco e sem toco
    TOD=[['E',n,c,l,q] for n,((c,l),q) in enumerate(zip(E,no))]+[['O',n,o[0],o[2],q] for n,(o,q) in enumerate(zip(OT,noo))]; ln_=[LineString(a[3]).length for a in TOD]; g=nx.MultiGraph()
    for k,a in enumerate(TOD): g.add_edge(*a[4],key=k,w=ln_[k])
    fte=lambda c:CO[c]>=4; pro=0;dem=0
    def dirp(k,v): l=TOD[k][3]; q=l if TOD[k][4][0]==v else l[::-1]; j=min(len(q)-1,3); d=q[0]-q[j]; return d/max(np.hypot(*d),1e-6)
    for vez in range(3):
        fo=collections.defaultdict(list)
        for k,a in enumerate(TOD):
            if CO[a[2]]>=3: fo[a[4][0]].append(k); fo[a[4][1]].append(k)
        folhas=[v for v,q in fo.items() if len(q)==1 and fte(TOD[q[0]][2])]; Lf=set(folhas)
        for v in folhas:           # segue reto por rua comum ate reencontrar avenida
            k0=fo[v][0]; d=dirp(k0,v); cur=v; cam=[]; tot=0; pv=k0; cls=TOD[k0][2]
            while tot<620:
                op=[(float(np.dot(-dirp(k,cur),d)),k,w) for _,w,k in g.edges(cur,keys=True) if k!=pv and k not in cam]
                if not op: break
                c_,k,w=max(op); 
                if c_<.90: break
                cam.append(k); tot+=ln_[k]; d=dirp(k,w); pv=k; cur=w
                if fo.get(cur): break
            if cam and fo.get(cur) and cur!=v and (cur in Lf or tot<330):
                for k in cam:
                    if not fte(TOD[k][2]): TOD[k][2]=cls; pro+=1
    for vez in range(12):
        fo=collections.defaultdict(list)
        for k,a in enumerate(TOD):
            if CO[a[2]]>=3: fo[a[4][0]].append(k); fo[a[4][1]].append(k)
        mud=0
        for v,q in fo.items():
            if len(q)!=1 or not fte(TOD[q[0]][2]): continue
            k=q[0]; cam=[k]; tot=ln_[k]; cur=TOD[k][4][1] if TOD[k][4][0]==v else TOD[k][4][0]
            while len(fo[cur])==2 and tot<240:
                k2=[x for x in fo[cur] if x not in cam]
                if not k2: break
                cam.append(k2[0]); tot+=ln_[k2[0]]; a=TOD[k2[0]][4]; cur=a[1] if a[0]==cur else a[0]
            if tot<240:
                for x in cam: TOD[x][2]='COLETORA'; dem+=1; mud=1
        if not mud: break
    for a in TOD:
        if a[0]=='E': E[a[1]]=(a[2],E[a[1]][1])
        else: OT[a[1]]=(a[2],OT[a[1]][1],OT[a[1]][2])
    rel.append(dict(avenida_completada=pro,toco_virou_rua=dem))
    dg=collections.Counter(x for q in no+noo for x in q); bec=[C[v] for v in dg if dg[v]==1]; fal=[v for v in bec if KR is None or KR.query(v)[0]>=3]
    print(nome); [print('  ',r) for r in rel]; print('   becos no fim',len(bec),'sendo de verdade',len(bec)-len(fal),'com retorno',len(fal)); return E,no,OT,noo,C,np.array(fal).reshape(-1,2)
if __name__=='__main__':
    R=D['R']; ANEL=D['ANEL']; chao=[(r['c'],r['l']) for r in R if r['t']==0]; out=[(r['c'],r['t'],r['l']) for r in R if r['t']>0]; reais=[r['l'][0] for r in R if r['ra']]+[r['l'][-1] for r in R if r['rz']]
    Bd=D['BORDA']; an=ANEL.buffer(2.)
    for g in getattr(Bd,'geoms',[Bd]):
        for h,no_ in((g.intersection(an),1),(g.difference(an),0)):
            for u in getattr(h,'geoms',[h]):
                if u.is_empty or u.geom_type!='LineString' or u.length<2: continue
                l=np.array(u.coords); 
                if not no_: chao.append(('DIVISA',l)); continue
                k=am(T['drio'],l[:,0],l[:,1])<92; e=np.flatnonzero(np.diff(k.astype(int)))+1; ini=0
                for f in list(e)+[len(l)]:
                    s=l[max(0,ini-1):f]; 
                    if len(s)>1: chao.append(('MARGINAL' if k[ini] else 'CONTORNO',s))
                    ini=f
    r=planta(chao,out,np.array(reais),'capital'); pickle.dump(r,open('rede2.pkl','wb'))
