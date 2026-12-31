# Ponte curta demais: se a rua de baixo passa perto da cabeceira, a ponte cresce 30 m pela rua que continua
import pickle,numpy as np,collections,math
from shapely.geometry import LineString,Point
from shapely.ops import substring
from shapely.strtree import STRtree
from scipy.spatial import cKDTree
M=pickle.load(open('malha_v4.pkl','rb')); AR=[list(a) for a in M['ar']]; st=collections.Counter()
for volta in range(3):
    P=np.array([a[2][k] for a in AR for k in(0,-1)]); K=cKDTree(P); LS=[LineString(a[2]) for a in AR]; ch=[i for i,a in enumerate(AR) if a[1]==0]; T=STRtree([LS[i] for i in ch]); mex=set(); novo=[]; n=0
    for i,a in enumerate(AR):
        if a[1]!=1 or LS[i].length<26: continue
        L=LS[i].length
        for k_ in T.query(LS[i]):
            k=ch[k_]; x=LS[k].intersection(LS[i])
            for pt in getattr(x,'geoms',[x]):
                if pt.is_empty or pt.geom_type!='Point': continue
                s=LS[i].project(pt)
                if s<9 or s>L-9: continue
                for e in(0,1):
                    d=s if e==0 else L-s
                    if d>25: continue
                    v=a[2][0 if e==0 else -1]; u=a[2][1 if e==0 else -2]; dr=v-u; dr=dr/np.hypot(*dr); viz=[j for j in K.query_ball_point(v,2.5) if j//2!=i]
                    if any(AR[j//2][1]!=0 for j in viz): continue
                    best=None
                    for j in viz:
                        l=AR[j//2][2]; l=l if j%2==0 else l[::-1]; w=l[1]-l[0]; w=w/np.hypot(*w); c=float(w@dr)
                        if c>.75 and (best is None or c>best[0]): best=(c,j)
                    if best is None or len(viz)>2: st['esquina na cabeceira']+=1; continue
                    j=best[1]; q=j//2
                    if q in mex or i in mex: continue
                    l=LS[q] if j%2==0 else LineString(AR[q][2][::-1]); 
                    if l.length<34: AR[q][1]=1; mex.add(q); n+=1; continue
                    f=np.array(substring(l,0,30).coords); r=np.array(substring(l,30,l.length).coords); cl=AR[q][0]; AR[q]=[cl,1,f if j%2==0 else f[::-1]]; novo.append([cl,0,r if j%2==0 else r[::-1]]); mex.add(q); n+=1
    AR+=novo; print('volta',volta,'pontes que cresceram',n)
    if not n: break
M['ar']=[tuple(a) for a in AR]; pickle.dump(M,open('malha_v5.pkl','wb')); print(dict(st),len(AR))
