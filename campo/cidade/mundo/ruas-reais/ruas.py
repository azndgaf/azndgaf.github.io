import sqlite3,struct,numpy as np,pickle
c=sqlite3.connect('sp/sao_paulo_street_network_features.gpkg'); L=[]; K=[]; S=[]
for g,h,s in c.execute('select geom,street_hierarchy_class,absolute_slope from sao_paulo_street_network_features'):
    e=(g[3]>>1)&7; o=8+{0:0,1:32,2:48,3:48,4:64}[e]; bo='<' if g[o] else '>'; ty,n=struct.unpack(bo+'II',g[o+1:o+9]); d={0:2,1000:3,2000:3,3000:4}[ty//1000*1000]
    L.append(np.frombuffer(g,bo+'f8',n*d,o+9).reshape(n,d)[:,:2].astype(float)); K.append(h); S.append(s)
import collections; print(len(L),collections.Counter(K).most_common(12)); print('pontos',sum(map(len,L)),'km',sum(np.hypot(*np.diff(l,axis=0).T).sum() for l in L)/1000)
pickle.dump((L,K,S),open('ruas.pkl','wb'))
