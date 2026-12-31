# Tira rua local que repete a vizinha. Avenida e coletora ficam sempre; Paulista/Augusta e Grajau ficam inteiros.
import pickle,numpy as np,json,math,collections
S=pickle.load(open('v2/cheio.pkl','rb')); ids=json.load(open('v2/base.json'))['ids']; INTE={ids.index(k) for k in('paulista_augusta','grajau')}
T=118.; ang=lambda a,b:math.atan2(b[1]-a[1],b[0]-a[0])
key=lambda q:(round(q[0]/2),round(q[1]/2)); liv=[i for i,s in enumerate(S) if s[1] in('LOCAL','VIA DE PEDESTRES')]; fixo=set(range(len(S)))-set(liv)
no=collections.defaultdict(list)
for i in liv: l=S[i][2]; no[key(l[0])].append((i,0)); no[key(l[-1])].append((i,1))
def sai(i,e): l=S[i][2]; return ang(l[0],l[1]) if e==0 else ang(l[-1],l[-2])
par={}
for k,v in no.items():       # emenda trechos que seguem reto: vira uma rua so
    c=[]
    for a in range(len(v)):
        for b in range(a+1,len(v)):
            if v[a][0]==v[b][0]: continue
            d=abs((sai(*v[a])-sai(*v[b])+math.pi)%(2*math.pi)-math.pi); 
            if d>2.6: c.append((-d,v[a],v[b]))
    for d,a,b in sorted(c):
        if a not in par and b not in par: par[a]=b; par[b]=a
vis=set(); ruas=[]
for i in liv:
    if i in vis: continue
    r=[i]; vis.add(i)
    for e in(0,1):
        a=(i,e)
        while a in par:
            b=par[a]
            if b[0] in vis: break
            vis.add(b[0]); r.append(b[0]); a=(b[0],1-b[1])
    ruas.append(r)
def pts(i):
    l=S[i][2]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; t=np.arange(4,max(d[-1],5),12.); x,y=np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1]); x2,y2=np.interp(t+3,d,l[:,0]),np.interp(t+3,d,l[:,1]); x1,y1=np.interp(t-3,d,l[:,0]),np.interp(t-3,d,l[:,1]); return np.c_[x,y,np.arctan2(y2-y1,x2-x1)%math.pi]
G=collections.defaultdict(list)
def poe(i):
    for q in pts(i): G[(int(q[0]//T),int(q[1]//T))].append(q)
for i in fixo: poe(i)
L=lambda i:np.hypot(*np.diff(S[i][2],axis=0).T).sum()
def perto(q):
    a,b=int(q[0]//T),int(q[1]//T)
    for x in(a-1,a,a+1):
        for y in(b-1,b,b+1):
            for o in G.get((x,y),()):
                if (o[0]-q[0])**2+(o[1]-q[1])**2<T*T:
                    d=abs(o[2]-q[2]); d=min(d,math.pi-d)
                    if d<.42:
                        lat=abs(-(o[0]-q[0])*math.sin(q[2])+(o[1]-q[1])*math.cos(q[2]))
                        if lat>14: return True
    return False
ruas.sort(key=lambda r:(-(S[r[0]][0] in INTE),-sum(map(L,r)))); fica=set(fixo)
for r in ruas:
    if S[r[0]][0] in INTE: ok=True
    else:
        P=np.concatenate([pts(i) for i in r]); c=sum(map(L,r)); ok=c>70 and np.mean([perto(q) for q in P])<.38
    if ok:
        for i in r: fica.add(i); poe(i)
# tira ponta solta curta
for _ in range(3):
    g=collections.Counter()
    for i in fica: g[key(S[i][2][0])]+=1; g[key(S[i][2][-1])]+=1
    fica={i for i in fica if i in fixo or S[i][0] in INTE or L(i)>55 or min(g[key(S[i][2][0])],g[key(S[i][2][-1])])>1}
V=[S[i] for i in sorted(fica)]; km=lambda q:sum(np.hypot(*np.diff(s[2],axis=0).T).sum() for s in q)/1000
print('ruas km antes',round(km(S)),'depois',round(km(V)),{k:(round(km([s for s in S if s[0]==i])),round(km([s for s in V if s[0]==i]))) for i,k in enumerate(ids)}); pickle.dump(V,open('v2/jogo.pkl','wb'))
