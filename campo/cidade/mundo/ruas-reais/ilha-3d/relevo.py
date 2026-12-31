import numpy as np,pickle,json,math,gzip,base64,collections
from pyproj import Transformer
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,map_coordinates,zoom
from scipy.sparse import coo_matrix,vstack,diags
from scipy.sparse.linalg import lsmr
O='/home/claude/osm/'; b=json.load(open(O+'base.json')); T=np.load(O+'terra.npz'); W,H,p,x0,y1=b['W'],b['H'],b['p'],b['x0'],b['y1']; ids=b['ids']; J,Re=b['jogo'],b['real']; ex=json.load(open(O+'extra.json')); ysul,cxs=ex['ysul'],ex['cxs']; NIVEL=711.
tr=Transformer.from_crs(4326,31983,always_xy=True)
C=[(-46.6625,-23.5555,818),(-46.656,-23.5614,818),(-46.65,-23.5665,816),(-46.644,-23.572,808),(-46.634,-23.589,800),(-46.641,-23.646,795),(-46.672,-23.552,822),(-46.691,-23.546,790),(-46.708,-23.549,735),(-46.702,-23.527,745),(-46.678,-23.537,780),(-46.664,-23.525,722),(-46.6655,-23.5455,746),(-46.643,-23.5435,742),(-46.634,-23.55,760),(-46.638,-23.5465,738),(-46.6335,-23.535,733),(-46.616,-23.545,725),(-46.635,-23.558,775),(-46.62,-23.565,740),(-46.643,-23.5635,765),(-46.6535,-23.5545,768),(-46.645,-23.557,762),(-46.651,-23.549,762),(-46.667,-23.566,765),(-46.688,-23.574,727),(-46.672,-23.572,742),(-46.693,-23.5665,728),(-46.677,-23.585,728),(-46.657,-23.587,738),(-46.664,-23.603,745),(-46.656,-23.627,800),(-46.672,-23.625,770),(-46.69,-23.615,728),(-46.708,-23.652,750),(-46.704,-23.632,735),(-46.72,-23.6,765),(-46.7135,-23.5985,790),(-46.727,-23.616,778),(-46.735,-23.62,808),(-46.757,-23.649,770),(-46.768,-23.6595,762),(-46.78,-23.67,800),(-46.702,-23.566,718),(-46.6925,-23.585,718),(-46.7005,-23.608,719),(-46.71,-23.632,720),(-46.7235,-23.655,722),(-46.7,-23.516,716),(-46.66,-23.515,717),(-46.626,-23.52,718),(-46.59,-23.527,719),(-46.56,-23.524,720),(-46.625,-23.502,737),(-46.64,-23.49,785),(-46.603,-23.48,790),(-46.637,-23.509,722),(-46.605,-23.513,725),(-46.62,-23.48,800),(-46.598,-23.557,745),(-46.585,-23.567,785),(-46.576,-23.541,742),(-46.566,-23.552,780),(-46.6097,-23.5855,766),(-46.607,-23.575,728),(-46.59,-23.592,731),(-46.603,-23.602,762),(-46.593,-23.612,772),(-46.697,-23.7015,762),(-46.715,-23.69,742),(-46.727,-23.7,737),(-46.66,-23.75,747),(-46.697,-23.737,765),(-46.685,-23.745,790),(-46.7,-23.713,772),(-46.71,-23.74,745)]
C=np.array(C); q=np.array(tr.transform(C[:,0],C[:,1])).T-np.array(b['c']); F=RBFInterpolator(q/1000,C[:,2],kernel='linear',smoothing=.02)
g=8.; W2,H2=int(W*p/g),int(H*p/g); X,Y=np.meshgrid(x0+(np.arange(W2)+.5)*g,y1-(np.arange(H2)+.5)*g)
def red(a,o=1): return map_coordinates(a.astype(np.float32),[(y1-Y)/p-.5,(X-x0)/p-.5],order=o,mode='nearest')
lab=red(T['lab'],0).astype(int); terra=red(T['terra'])>.5; urb=red(T['urb'])>.5; rep=red(T['rep'])>.5; baix=red(T['baix'])>.5; drio=red(T['drio'])
H0=np.zeros((H2,W2)); st=lambda a,c,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(c-a),0,1))
s=5; Xs,Ys=X[::s,::s],Y[::s,::s]; Z=np.zeros(Xs.shape); Wt=np.zeros(Xs.shape); ls=lab[::s,::s]
for i,k in enumerate(ids):   # altitude real de cada bairro, com passagem suave na costura
    m=gf((ls==i).astype(float),5); w=m>.01; off=np.array(Re[k])-np.array(J[k]); Z[w]+=m[w]*F(np.c_[Xs[w]+off[0],Ys[w]+off[1]]/1000); Wt+=np.where(w,m,0)
Z=Z/np.maximum(Wt,1e-6)-NIVEL; H0=map_coordinates(Z,[np.arange(H2)[:,None]/s*np.ones(W2),np.arange(W2)[None]/s*np.ones((H2,1))],order=1,mode='nearest'); H0=np.maximum(gf(H0,6),5)
# inclinacao real de cada trecho -> altura de cada esquina
S=pickle.load(open(O+'jogo.pkl','rb')); no={}; E=[]
def idn(q): k=(round(q[0]/3),round(q[1]/3)); return no.setdefault(k,len(no))
am=lambda A,x,y:map_coordinates(A,[(y1-np.asarray(y))/g-.5,(np.asarray(x)-x0)/g-.5],order=1,mode='nearest')
for bi,cl,l,sl in S:
    L=np.hypot(*np.diff(l,axis=0).T).sum(); a,c=idn(l[0]),idn(l[-1])
    if a!=c and L>8 and sl is not None: E.append((a,c,L,min(.22,abs(sl))))
N=len(no); Pn=np.zeros((N,2)); 
for k,i in no.items(): Pn[i]=k[0]*3,k[1]*3
E=np.array(E); a,c=E[:,0].astype(int),E[:,1].astype(int); h0=am(H0,Pn[:,0],Pn[:,1]); h=h0.copy(); dH=E[:,2]*E[:,3]; w=1/np.sqrt(1+(E[:,2]/60)**2); n=len(E); print('esquinas',N,'trechos',n,'inclinacao mediana',np.median(E[:,3]),'p95',np.percentile(E[:,3],95))
A=coo_matrix((np.r_[w,-w],(np.r_[np.arange(n),np.arange(n)],np.r_[a,c])),(n,N)); lam=.34; A0,B0=[np.array(tr.transform(*q))-b['c'] for q in((-46.6632,-23.5549),(-46.6443,-23.5708))]; dd=B0-A0; tt=np.clip(((Pn-A0)@dd)/(dd@dd),0,1); lam=lam+2.2*np.exp(-(np.hypot(*(Pn-A0-tt[:,None]*dd).T)/70)**2); M=vstack([A,diags(lam)]).tocsr()
for it in range(14):
    d=h[a]-h[c]; sg=np.where(d>=0,1,-1)*np.minimum(1,np.abs(d)/(.15*dH+.15)); h=lsmr(M,np.r_[w*sg*dH,lam*h0],x0=h,maxiter=400)[0]
print('erro da inclinacao',np.median(np.abs(np.abs(h[a]-h[c])-dH)/E[:,2]),'mexeu m',np.std(h-h0),np.abs(h-h0).max())
# espalha a correcao das esquinas pelo terreno
hx=[];hv=[]
for bi,cl,l,sl in S:
    i,j=idn(l[0]),idn(l[-1]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; t=np.arange(0,d[-1],7.); x,y=np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1]); hx.append(np.c_[x,y]); hv.append(h[i]+(h[j]-h[i])*t/max(d[-1],1))
hx=np.concatenate(hx); hv=np.concatenate(hv); r=hv-am(H0,hx[:,0],hx[:,1]); u=np.clip(((hx[:,0]-x0)/g).astype(int),0,W2-1); v=np.clip(((y1-hx[:,1])/g).astype(int),0,H2-1)
n0=np.zeros((H2,W2)); n1=n0.copy(); np.add.at(n0,(v,u),1); np.add.at(n1,(v,u),r); D=np.zeros((H2,W2)); 
for sg in(40,14,5,2.2): k0,k1=gf(n0,sg),gf(n1,sg); cf=np.clip(k0/(.35/sg**1.0*.12),0,1); D=D*(1-cf)+cf*k1/np.maximum(k0,1e-9)
z=H0+D
# serras, praia, represa, rios
R=np.random.default_rng(3)
def ru(sx): m=max(1,int(sx/g/4)); q=gf(R.normal(0,1,(H2//m+2,W2//m+2)),sx/g/m); q/=q.std(); return map_coordinates(q,[np.arange(H2)[:,None]/m*np.ones(W2),np.arange(W2)[None]/m*np.ones((H2,1))],order=1,mode='nearest')
crista=sum(a_*(1-np.abs(np.tanh(ru(sx)*1.1))) for sx,a_ in((520,1.),(230,.5),(105,.24),(48,.10)))/1.84
din=edt(terra)*g; mt=terra&~urb&~baix&~rep; fora=edt(~urb)*g; dcity=np.where(mt,fora,0); db=edt(~baix)*g; drep=edt(~rep)*g
pe=st(0,900,dcity)*st(0,850,din)*st(0,650,np.where(baix,0,db)); morro=pe*(90+430*crista**1.5)
i0,i1=edt(~urb,return_distances=False,return_indices=True); zb=gf(z[i0,i1],10)*np.exp(-fora/900)+22*(1-np.exp(-fora/900))
z=np.where(urb,z,zb)+np.where(mt,morro,0); z=np.where(baix,3.2+gf(ru(300),2)*.5,z); w=gf(baix.astype(float),14); z=np.where(terra&(w>.02)&(w<.98)&~urb,np.where(baix,z,z*(1-w)+3.2*w),z)
NR=26.; k=np.exp(-(drep/150)**2)*(~rep); z=np.where(terra,z*(1-k)+(NR+2.2)*k,z); z=np.where(rep,NR-np.minimum(9,edt(rep)*g*.12)-.8,z)
kb=st(0,200,din); z=np.where(terra&~rep,1.4*(1-kb)+z*kb,z); z=np.where(terra,z,-np.minimum(26,edt(~terra)*g*.09)-.6)
rio=red(T['rio'])>.5; vr=np.exp(-(np.maximum(drio-60,0)/210)**2)*(Y>ysul+1500)*terra*(1-k); z=np.where(terra&~rep,z*(1-vr)+5.2*vr,z); z=np.where(rio,-3.5,z); z=gf(z,.9)
# estrada da serra: curvas, com o chao acompanhando
t=np.linspace(0,1,2600); ya=ysul+250-t*2150; xa=b['jogo']['grajau'][0]+250+st(0,.08,t)*st(1,.86,t)*760*np.sin(t*2*math.pi*4.2); est=np.c_[xa,ya]
he=am(gf(z,14),xa,ya); 
for _ in range(400): he[1:-1]=.5*he[1:-1]+.25*(he[2:]+he[:-2])
ms=np.zeros((H2,W2)); hh=ms.copy(); u,v=((xa-x0)/g).astype(int),((y1-ya)/g).astype(int); hh[v,u]=he; ms[v,u]=1; de,(i0,i1)=edt(ms==0,return_indices=True); kk=st(70,14,de*g)*(~urb); z=z*(1-kk)+gf(hh[i0,i1],1.5)*kk
# pontes: ligam uma marginal na outra, a cada 750 m de rio (por enquanto, aterro liso)
vy,vx=np.where((T['drio']<.5)&T['rio']&(Yc_:=((y1-(np.arange(H)+.5)*p)[:,None]>ysul+1700))); bx,by=x0+(vx+.5)*p,y1-(vy+.5)*p; PON=[]
for i in R.permutation(len(bx)):
    if any((bx[i]-q[0])**2+(by[i]-q[1])**2<750**2 for q in PON): continue
    w=np.hypot(bx-bx[i],by-by[i])<130; m_=np.c_[bx[w],by[w]]; m_=m_-m_.mean(0); e_,v_=np.linalg.eigh(m_.T@m_); nx,ny=v_[:,0]; a_,c_=(bx[i]+nx*88,by[i]+ny*88),(bx[i]-nx*88,by[i]-ny*88)
    if min(am(urb.astype(float),[a_[0]],[a_[1]])[0],am(urb.astype(float),[c_[0]],[c_[1]])[0])>.9: PON.append((bx[i],by[i],nx,ny))
for q in PON:
    lo=np.abs((X-q[0])*q[2]+(Y-q[1])*q[3]); la=np.abs(-(X-q[0])*q[3]+(Y-q[1])*q[2]); w=st(19,9,la)*st(104,74,lo); z=z*(1-w)+7.*w
print('pontes',len(PON))
S2=[(cl,l) for _,cl,l,_ in S]+[('SERRA',est[::12])]+[('ARTERIAL',np.array([(q[0]-q[2]*84,q[1]-q[3]*84),(q[0]+q[2]*84,q[1]+q[3]*84)])) for q in PON]
print('relevo',z.min(),z.max(),{k:round(float(am(z,[J[k][0]],[J[k][1]])[0]),0) for k in ids}); print('Paulista pontas',[round(float(am(z,*[[c_] for c_ in np.array(tr.transform(*q))-b['c']])[0]),1) for q in((-46.6625,-23.5555),(-46.656,-23.5614),(-46.6443,-23.5708),(-46.6515,-23.549))])
# distancia exata ate a rua, 4 m por ponto
LG=dict(LOCAL=4.4,COLETORA=5.8,ARTERIAL=8.6,VTR=11.5,RODOVIA=11.5,SERRA=5.); LG['VIA DE PEDESTRES']=2.6; d1=np.full((H,W),40.,np.float32); d2=np.full((H,W),40.,np.float32); Xc=x0+(np.arange(W)+.5)*p; Yc=y1-(np.arange(H)+.5)*p
for cl,l in S2:
    lg=LG[cl]
    for (ax,ay),(bx,by) in zip(l[:-1],l[1:]):
        m=lg+18; u0,u1=max(0,int((min(ax,bx)-m-x0)/p)),min(W,int((max(ax,bx)+m-x0)/p)+1); v0,v1=max(0,int((y1-max(ay,by)-m)/p)),min(H,int((y1-min(ay,by)+m)/p)+1)
        if u0>=u1 or v0>=v1: continue
        px,py=Xc[u0:u1][None]-ax,Yc[v0:v1][:,None]-ay; dx,dy=bx-ax,by-ay; q=np.clip((px*dx+py*dy)/max(dx*dx+dy*dy,1e-6),0,1); dd=np.hypot(px-q*dx,py-q*dy); np.minimum(d1[v0:v1,u0:u1],dd-lg,out=d1[v0:v1,u0:u1])
        if lg>8: np.minimum(d2[v0:v1,u0:u1],dd,out=d2[v0:v1,u0:u1])
dc=np.where(T['drio']<200,1e3,gf(T['dcost'],1.2)); cs=T['urb']; d1=np.where(cs,np.minimum(d1,dc-8.6),d1); d2=np.where(cs,np.minimum(d2,dc),d2); dr=np.abs(gf(T['drio'],1.5)-70); d1=np.where(cs|(T['drio']<90)&(d1<30),np.minimum(d1,dr-9),d1); d2=np.where(cs,np.minimum(d2,dr),d2)
u8=lambda a:np.clip(np.round(a),0,255).astype(np.uint8); A1=u8(d1*8+128); A2=u8(d2*8)
tipo=u8(gf(np.where(T['serra'],255.,0),1.5)); ar=u8(gf(np.where(T['baix']&(edt(T['terra'])*p<75)&(Yc[:,None]<ysul-2050),255.,0),1.5))
zq=np.round((z+40)*50).astype('<i4'); P=[('z',np.diff(zq,axis=1,prepend=0).astype('<i2').tobytes()),('rua',A1.tobytes()),('av',A2.tobytes()),('mata',tipo[::2,::2].tobytes()),('areia',ar[::2,::2].tobytes())]
z.astype(np.float32).tofile('z.f32'); gz=gzip.compress(b''.join(q for _,q in P),9); print('gz MB',len(gz)/1e6)
meta=dict(W=W,H=H,p=p,x0=x0,y1=y1,W2=W2,H2=H2,g=g,mw=tipo[::2,::2].shape[1],mh=tipo[::2,::2].shape[0],nr=NR,ysul=ysul,cxs=cxs,partes=[(k,len(q)) for k,q in P],bairros={k:[round(q) for q in J[k]] for k in ids})
open('dist/d/dados.js','w').write('window.META='+json.dumps(meta)+';window.DADOS="'+base64.b64encode(gz).decode()+'";')
