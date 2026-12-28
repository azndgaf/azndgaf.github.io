"""Mede a emenda com a Paulista, buracos e degraus no chão da malha pronta (nível 0) e resume pesos."""
import gzip,struct,json,glob,numpy as np
def le(f):
    b=gzip.decompress(open(f,'rb').read()); n=struct.unpack('<I',b[:4])[0]; h=json.loads(b[4:4+n]); v=np.frombuffer(b,dtype=[('p','<i2',3),('l','u1'),('a','u1'),('n','i1',4),('t','<i2',2),('c','u1',4)],count=h['v'],offset=4+n); i=np.frombuffer(b,'<u4',h['i'],4+n+h['v']*20); return h,v['p']/200+np.array(h['o']),v['l'],i.reshape(-1,3)
D=json.load(open('../dados/augusta.json')); T=[]
for f in glob.glob('../dados/celulas/*-l0.bin'):
    h,p,l,i=le(f); k=np.isin(l[i[:,0]],(6,7,8)); t=p[i[k]]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); q=np.abs(n[:,1])>1e-6; T.append(np.c_[t[q].reshape(-1,9),l[i[k]][q,0]])
T=np.concatenate(T)
def alt(x,z):
    a,b,c=T[:,[0,2]],T[:,[3,5]],T[:,[6,8]]; d=(b[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,1]-c[:,1]); u=((b[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b[:,0])*(z-c[:,1]))/d; v=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(z-c[:,1]))/d; k=(u>-1e-3)&(v>-1e-3)&(u+v<1.001)
    return (u*T[:,1]+v*T[:,4]+(1-u-v)*T[:,7])[k], T[k,9]
e=[alt(x,24.02) for x in np.arange(556,586,.5)]; print('buraco na linha z=24:',sum(len(a)==0 for a,_ in e),'de',len(e)); print('pista em z=24:',[round(float(a[l==7].max()),3) for a,l in e if (l==7).any()][:20:5],' calçada:',[round(float(a[l==6].max()),3) for a,l in e if (l==6).any()][::6])
bur=0;deg=0;N=0;R=[]
E=D['eixo']
for t in (-9.0,-7.0,-3,0,3,7.0,9.0):
    ant=None
    for a,b in zip(E,E[1:]):
        L=np.hypot(b['x']-a['x'],b['z']-a['z']); ux,uz=(b['x']-a['x'])/L,(b['z']-a['z'])/L
        for k in np.arange(0,L,1.0):
            x=a['x']+ux*k-uz*t; z=a['z']+uz*k+ux*t
            if z<24.1: continue
            h,_=alt(x,z); N+=1
            if not len(h): bur+=1; ant=None; R.append((t,round(a['s']+k))); continue
            h=h.max(); 
            if ant is not None and abs(h-ant)>.27: deg+=1; print('  degrau em s',round(a['s']+k),'t',t,round(h-ant,2))
            ant=h
print('pontos',N,'sem chão',bur,'degrau acima de 27 cm em 1 m',deg)
I=json.load(open('../dados/celulas/indice.json'))['celulas']; print('níveis: triângulos',[sum(c['tri'][k] for c in I.values()) for k in range(4)],'kB',[sum(c['kb'][k] for c in I.values()) for k in range(4)],'células',len(I),'maior L0',max(c['tri'][0] for c in I.values()))
from collections import Counter; print('sem chão por t:',Counter(t for t,_ in R)); print([r for r in R if abs(r[0])<9][:20])
