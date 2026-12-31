cd /home/claude/ilha/v3; python3 - <<'P'
import json,numpy as np,math
from scipy.spatial import cKDTree
D=json.load(open('decks.json')); P=[];I=[];A=[]
def dens(p):
    p=np.array(p); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p[:,:2],axis=0).T))]; t=np.linspace(0,d[-1],max(3,int(d[-1]/2.5))); q=np.c_[[np.interp(t,d,p[:,k]) for k in range(3)]].T; a=np.arctan2(np.gradient(q[:,1]),np.gradient(q[:,0])); return q,a
Q=[dens(p) for w,p in D]
for n,(q,a) in enumerate(Q): P.append(q);I+=[n]*len(q);A.append(a)
P=np.concatenate(P);I=np.array(I);A=np.concatenate(A);K=cKDTree(P[:,:2]); m_=0
for n,(q,a) in enumerate(Q):
    L=[]
    for m in range(2,len(q)-2):
        b=99
        for j in K.query_ball_point(q[m,:2],22):
            if I[j]==n or abs(P[j,2]-q[m,2])>3 or abs(math.sin(A[j]-a[m]))>.25: continue
            dx,dy=P[j,:2]-q[m,:2]; la=abs(-dx*math.sin(a[m])+dy*math.cos(a[m])); lo=abs(dx*math.cos(a[m])+dy*math.sin(a[m]))
            if lo<3 and la>1: b=min(b,la)
        if b<99: L.append(b)
    if len(L)>4:
        w=max(2.7,np.percentile(L,25)/2-.45)
        if w<D[n][0]: D[n][0]=round(w,1); m_+=1
print('viadutos',len(D),'estreitados',m_); json.dump(D,open('decks.json','w'),separators=(',',':')); open('dist/d/viadutos.js','w').write('window.DECKS='+json.dumps(D,separators=(',',':'))+';window.TUN='+open('tuneis.json').read()+';')
P
python3 lugares.py | tail -3
node_modules/.bin/esbuild src/app.js --bundle --minify --format=iife --outfile=dist/d/app.js --log-level=warning
