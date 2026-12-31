# Regua dos trevos: mede toda ponte, viaduto, passagem e ladeira
import json,pickle,numpy as np,math
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
from shapely.geometry import LineString
from shapely.strtree import STRtree
b=json.load(open('base.json')); p,x0,y1,W,H=b['p'],b['x0'],b['y1'],b['W'],b['H']; g=8.; W2,H2=int(W*p/g),int(H*p/g); z=np.fromfile('z.f32',np.float32).reshape(H2,W2); az=lambda x,y:(lambda r:r if np.ndim(x) else float(r[0]))(map_coordinates(z,[(y1-np.atleast_1d(y))/g-.5,(np.atleast_1d(x)-x0)/g-.5],order=1,mode='nearest'))
D=[(w,np.array(l)) for w,l in json.load(open('decks.json'))]; AR=pickle.load(open('malha.pkl','rb'))['ar']; G=[(c,l) for c,t,l in AR if t==0]; E=np.array([l[k] for c,l in G for k in(0,-1)]); K=cKDTree(E); ED=np.array([q[k] for w,q in D for k in(0,-1)]); KD=cKDTree(ED[:,:2]); sol=[];solto=[]
for n,(w,q) in enumerate(D):
    for k in(0,-1):
        e=q[k]; ch=K.query(e[:2])[0]<3; viz=[j for j in KD.query_ball_point(e[:2],3) if j//2!=n]
        if ch: v=e[2]-az(e[0],e[1]); sol.append((float(v),n,k))
        elif not viz: solto.append((n,k,e.tolist()))
        else:
            d=max(abs(ED[j][2]-e[2]) for j in viz)
            if d>.6: solto.append((n,k,'degrau %.1f'%d))
s=np.array([a[0] for a in sol]); print('pontas no chao',len(s),'| no ar mais de 0,5 m:',int((s>.5).sum()),'| enterradas mais de 0,5:',int((s<-.5).sum()),'| pior',s.max().round(1),s.min().round(1),'| soltas ou com degrau entre pontes',len(solto),solto[:4])
gr=[max(np.abs(np.diff(q[:,2]))/np.maximum(np.hypot(*np.diff(q[:,:2],axis=0).T),.5)) for w,q in D]; print('viaduto com rampa acima de 11%:',sum(v>.11 for v in gr),'pior %.0f%%'%(100*max(gr)))
LS=[LineString(l) for c,l in G]; T=STRtree(LS); DL=[LineString(q[:,:2]) for w,q in D]; TD=STRtree(DL); hD=lambda n,s:np.interp(s,np.r_[0,np.cumsum(np.hypot(*np.diff(D[n][1][:,:2],axis=0).T))],D[n][1][:,2]); lv=[];lu=[]
for n,L in enumerate(DL):
    for k in T.query(L):
        x=LS[k].intersection(L)
        for pt in getattr(x,'geoms',[x]):
            if pt.is_empty or pt.geom_type!='Point': continue
            s=L.project(pt)
            if s<9 or s>L.length-9: continue
            lv.append((float(hD(n,s)-az(pt.x,pt.y)),round(pt.x),round(pt.y)))
    for k in TD.query(L):
        if k<=n: continue
        x=DL[k].intersection(L)
        for pt in getattr(x,'geoms',[x]):
            if pt.is_empty or pt.geom_type!='Point': continue
            s=L.project(pt); u=DL[k].project(pt)
            if min(s,L.length-s,u,DL[k].length-u)<9: continue
            lu.append((abs(float(hD(n,s)-hD(k,u))),round(pt.x),round(pt.y)))
a=np.array([v[0] for v in lv]); c=np.array([v[0] for v in lu] or [9]); print('rua embaixo de viaduto',len(a),'| altura livre menor que 4,4 m:',int((a<4.4).sum()),'pior',a.min().round(1),'| viaduto sobre viaduto',len(lu),'com menos de 4,4:',int((c<4.4).sum()))
rd=0;tot=0;pg=[]
for c_,l in G:
    if c_=='VIA DE PEDESTRES': continue
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; t=np.arange(0,d[-1]+.1,10.); 
    if len(t)<3: continue
    h=az(np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1])); q=np.abs(h[2:]-h[:-2])/20; tot+=len(q); rd+=(q>.25).sum(); 
    if q.max()>.32: i=q.argmax(); pg.append((round(100*float(q.max())),c_,round(float(np.interp(t[i+1],d,l[:,0]))),round(float(np.interp(t[i+1],d,l[:,1])))))
pg.sort(reverse=True); print('rua acima de 25%% de ladeira: %.1f%% dos pontos'%(100*rd/tot),'| acima de 32%%:'%(),len(pg),pg[:8])
json.dump(dict(ar=[(v,n,k) for v,n,k in sol if abs(v)>.5],baixa=[v for v in lv if v[0]<4.4],cruz=[v for v in lu if v[0]<4.4],lad=pg),open('regua.json','w'))
