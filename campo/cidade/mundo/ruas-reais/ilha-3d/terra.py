import numpy as np,pickle,json,cv2,math
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,label as rot,binary_fill_holes as fill
b=json.load(open('base.json')); z=np.load('base.npz'); lab,urb=z['lab'],z['urb']; W,H,p,x0,y1=b['W'],b['H'],b['p'],b['x0'],b['y1']; ids=b['ids']; J=b['jogo']; R=np.random.default_rng(9)
X,Y=np.meshgrid(x0+(np.arange(W)+.5)*p,y1-(np.arange(H)+.5)*p)
def ru(s,m=4): q=gf(R.normal(0,1,(H//m+1,W//m+1)),s/m/p,mode='wrap'); q/=q.std(); return gf(np.kron(q,np.ones((m,m)))[:H,:W],m*.7)
r1,r2,r3=ru(700,8),ru(230),ru(60)
S=pickle.load(open('jogo.pkl','rb'))
# rio na costura entre os lados
lado=np.array([dict(morumbi=1,paraisopolis=1,capao=1,santana=2).get(k,0) for k in ids])[lab]; ls=np.stack([gf((lado==i).astype(np.float32),14) for i in range(3)]).argmax(0)
bo=np.zeros((H,W),bool); bo[1:]|=ls[1:]!=ls[:-1]; bo[:,1:]|=ls[:,1:]!=ls[:,:-1]; drio=edt(~bo)*p
bl=np.stack([gf((lab==i).astype(np.float32),5) for i in range(len(ids))]).argmax(0); bs=np.zeros((H,W),bool); bs[1:]|=bl[1:]!=bl[:-1]; bs[:,1:]|=bl[:,1:]!=bl[:,:-1]; dcost=edt(~bs)*p
# terra
sy=np.where(urb.any(1))[0]; ysul=y1-sy.max()*p; dcid=edt(~urb)*p; G=J['grajau']; print('fim da cidade ao sul',ysul)
el=lambda cx,cy,rx,ry:np.hypot((X-cx)/rx,(Y-cy)/ry)+r2*.05+r1*.05
tor=lambda x,y,rx,ry,k=.09:np.hypot((X-x)/rx,(Y-y)/ry)+r1*k+r2*.035
gx,gy=G; sx,syy=J['santana']; cxs=gx+500
serra_s=(tor(cxs,ysul-150,4300,1750,.07)<1)|(tor(cxs+2300,ysul-300,2300,1300)<1)|(tor(cxs-2400,ysul-250,2100,1200)<1)
# Baixada: ruas de Santos de verdade, encostadas no pe da serra; o mar fica onde o mar fica
O2=pickle.load(open('../osm2.pkl','rb')); SX,SY=364679.5-(cxs-100),7348330.-(ysul-4050); NC=['LOCAL','COLETORA','ARTERIAL','VTR']; SAN=[]; im=np.full((H,W),255,np.uint8)
for c,br,tu,ow,ly,l in O2['santos']:
    l=l-(SX,SY); 
    if l[:,1].min()<ysul-4500 or l[:,1].max()>ysul-1430 or np.abs(l[:,0]-cxs).max()>3300: continue
    SAN.append((NC[c],l,br)); cv2.polylines(im,[np.round(np.c_[(l[:,0]-x0)/p,(y1-l[:,1])/p]).astype(np.int32)],False,0,1)
ds=edt(im>0)*p; dl=ds<330; ce=edt(dl)*p>205; ce=gf(ce.astype(float),9)>.5; L_,_=rot(ce); q=np.bincount(L_[L_>0]); ce=np.isin(L_,[i+0 for i in np.argsort(q)[-1:]]); ce=fill(ce); print('santos',len(SAN),'km2',ce.sum()*p*p/1e6)
baix=ce&(Y<ysul-1250+r2*60)
serra_s&=~baix; serra_n=(tor(sx-1500,syy+1500,2500,1150)<1)|(tor(sx+900,syy+1850,2200,1300)<1)
rep=(tor(gx+2150,gy+150,1050,1000)<1)|(tor(gx+2500,gy+1050,900,700)<1)|(tor(gx+1900,gy-600,640,420)<1)|(tor(gx-1650,gy+100,480,820)<1)
ponte_=(np.abs(X-cxs)<2700+r1*150)&(Y<ysul-900)&(Y>ysul-1900)
terra=urb|(dcid<130)|serra_s|baix|ponte_|serra_n|(tor(gx+2300,gy+300,1950,2050)<1)|(tor(gx-1500,gy-100,1100,1500)<1); terra=gf(terra.astype(float),9)>.5; L_,_=rot(terra); terra=L_==np.bincount(L_[L_>0]).argmax(); terra=fill(terra)
for a in((cxs-1300,ysul-5100,330),(cxs+2100,ysul-4900,150),(5900,-6600,230),(6700,300,150),(-6300,2100,190)): terra|=np.hypot(X-a[0],Y-a[1])*(1+r2*.1+r1*.08)<a[2]
rep&=terra&(edt(terra)*p>130)&(~urb|(dcid<1)&(dcost>1e9)); rep=rep&~urb; rep=gf(rep.astype(float),6)>.5
rio=(drio<np.where(ls==9,0,46))&terra&(Y>ysul+1500)&~rep; urbR=urb&(drio>78)
print('terra km2',terra.sum()*p*p/1e6,'cidade',urb.sum()*p*p/1e6)
np.savez_compressed('terra.npz',terra=terra,rio=rio,rep=rep,urb=urbR,baix=baix&terra,serra=(terra&~urb&~baix&~rep),dsan=ds.astype(np.float32),drio=drio.astype(np.float32),dcost=dcost.astype(np.float32),lab=bl.astype(np.int8))

pickle.dump(SAN,open('santos.pkl','wb')); json.dump(dict(ysul=ysul,cxs=cxs,SX=SX,SY=SY),open('extra.json','w'))
v=np.zeros((H,W,3),np.uint8); v[:]=(90,60,25); v[terra]=(110,140,110); v[urbR]=(190,195,200); v[baix&terra]=(170,205,215); v[rep]=(170,150,70); v[rio]=(170,150,70)
for i,k,l,s in S: cv2.polylines(v,[np.round(np.c_[(l[:,0]-x0)/p,(y1-l[:,1])/p]).astype(np.int32)],False,(60,60,60),1)
for k,l,b_ in SAN: cv2.polylines(v,[np.round(np.c_[(l[:,0]-x0)/p,(y1-l[:,1])/p]).astype(np.int32)],False,(60,60,60),1)
cv2.imwrite('/tmp/m3.jpg',cv2.resize(v,None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
