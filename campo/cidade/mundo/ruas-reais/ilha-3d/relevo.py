import numpy as np,pickle,json,math,gzip,base64,collections
from pyproj import Transformer
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,map_coordinates,zoom
from scipy.sparse import coo_matrix,vstack,diags
from scipy.sparse.linalg import lsmr
O='/home/claude/ilha/v3/'; b=json.load(open(O+'base.json')); T=np.load(O+'terra.npz'); W,H,p,x0,y1=b['W'],b['H'],b['p'],b['x0'],b['y1']; ids=b['ids']; J,Re=b['jogo'],b['real']; ex=json.load(open(O+'extra.json')); ysul,cxs=ex['ysul'],ex['cxs']; NIVEL=711.
tr=Transformer.from_crs(4326,31983,always_xy=True)
# altitude medida no chao: GeoSampa ponto_cotado, grade de 110 m por bairro; Diadema: Copernicus 90 m (Open-Meteo)
ALT=np.load('../alt.npy'); GRA=json.load(open('../grade.json')); FA={}; k0=0
def arruma(m):
    ok=np.isfinite(m); i0,i1=edt(~ok,return_distances=False,return_indices=True); f=m[i0,i1]; md=np.zeros_like(f)
    from scipy.ndimage import median_filter; md=median_filter(f,3); return np.where(np.abs(f-md)>16,md,f)
for n_,gx,gy,Rr in GRA:
    w_=max(a+c for a,c in Rr); m=np.full((len(Rr),w_),np.nan)
    for q_,(a,c) in enumerate(Rr): m[q_,a:a+c]=ALT[k0:k0+c]; k0+=c
    m=arruma(m); FA[n_]=(lambda m,gx,gy:lambda x,y:map_coordinates(m,[(np.asarray(y)-gy)/110,(np.asarray(x)-gx)/110],order=1,mode='nearest'))(m,gx,gy)
O2=pickle.load(open('../osm2.pkl','rb')); ge=gf(O2['altd'].astype(float),.55); ti=Transformer.from_crs(31983,4326,always_xy=True)
def fd(x,y): lo,la=ti.transform(x,y); return map_coordinates(ge,[(la+23.709)/.00235,(lo+46.65)/.0028],order=1,mode='nearest')-4
FA['diadema']=fd
g=8.; W2,H2=int(W*p/g),int(H*p/g); X,Y=np.meshgrid(x0+(np.arange(W2)+.5)*g,y1-(np.arange(H2)+.5)*g)
def red(a,o=1): return map_coordinates(a.astype(np.float32),[(y1-Y)/p-.5,(X-x0)/p-.5],order=o,mode='nearest')
lab=red(T['lab'],0).astype(int); terra=red(T['terra'])>.5; urb=red(T['urb'])>.5; rep=red(T['rep'])>.5; baix=red(T['baix'])>.5; drio=red(T['drio'])
H0=np.zeros((H2,W2)); st=lambda a,c,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(c-a),0,1))
s=5; Xs,Ys=X[::s,::s],Y[::s,::s]; Z=np.zeros(Xs.shape); Wt=np.zeros(Xs.shape); ls=lab[::s,::s]
for i,k in enumerate(ids):   # altitude real de cada bairro, com passagem suave na costura
    m=gf((ls==i).astype(float),3.2); w=m>.01; off=np.array(Re[k])-np.array(J[k])+np.array(b['c']); Z[w]+=m[w]*FA[k](Xs[w]+off[0],Ys[w]+off[1]); Wt+=np.where(w,m,0)
Z=Z/np.maximum(Wt,1e-6)-NIVEL; H0=map_coordinates(Z,[np.arange(H2)[:,None]/s*np.ones(W2),np.arange(W2)[None]/s*np.ones((H2,1))],order=1,mode='nearest'); H0=np.maximum(gf(H0,3),5)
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
A=coo_matrix((np.r_[w,-w],(np.r_[np.arange(n),np.arange(n)],np.r_[a,c])),(n,N)); lam=.9; lam=np.full(N,lam); M=vstack([A,diags(lam)]).tocsr()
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
z=np.where(urb,z,zb)+np.where(mt,morro,0); dsan=red(T['dsan']); mor=st(95,330,dsan)*st(0,120,edt(baix)*g)*(X<cxs-1500); z=np.where(baix,3.4+gf(ru(300),2)*.4+mor*(70+60*crista),z); w=gf(baix.astype(float),14); z=np.where(terra&(w>.02)&(w<.98)&~urb,np.where(baix,z,z*(1-w)+3.2*w),z)
NR=26.; k=np.exp(-(drep/150)**2)*(~rep); z=np.where(terra,z*(1-k)+(NR+2.2)*k,z); z=np.where(rep,NR-np.minimum(9,edt(rep)*g*.12)-.8,z)
kb=st(0,200,din); z=np.where(terra&~rep,1.4*(1-kb)+z*kb,z); z=np.where(terra,z,-np.minimum(26,edt(~terra)*g*.09)-.6)
rio=red(T['rio'])>.5; vr=np.exp(-(np.maximum(drio-60,0)/210)**2)*(Y>ysul+1500)*terra*(1-k); z=np.where(terra&~rep,z*(1-vr)+5.2*vr,z); z=np.where(rio,-3.5,z); z=gf(z,.9)
# estrada da serra: curvas, com o chao acompanhando
t=np.linspace(0,1,2600); ya=ysul+250-t*1720; xa=b['jogo']['grajau'][0]+650+st(0,.08,t)*st(1,.86,t)*760*np.sin(t*2*math.pi*4.2); est=np.c_[xa,ya]
he=am(gf(z,14),xa,ya); 
for _ in range(400): he[1:-1]=.5*he[1:-1]+.25*(he[2:]+he[:-2])
ms=np.zeros((H2,W2)); hh=ms.copy(); u,v=((xa-x0)/g).astype(int),((y1-ya)/g).astype(int); hh[v,u]=he; ms[v,u]=1; de,(i0,i1)=edt(ms==0,return_indices=True); kk=st(70,14,de*g)*(~urb); z=z*(1-kk)+gf(hh[i0,i1],1.5)*kk
# ---- pontes e viadutos de verdade (mapa aberto), em dois andares
S2=[(cl,l) for _,cl,l,_ in S]; lab4=np.load('base.npz')['lab']; urb4=T['urb']; iu=lambda x:np.clip(((np.asarray(x)-x0)/p).astype(int),0,W-1); iv=lambda y:np.clip(((y1-np.asarray(y))/p).astype(int),0,H-1)
LGP=[4.6,5.8,8.2,10.5]; PB=[]
for i,k in enumerate(ids):
    off=np.array(J[k])-np.array(Re[k])-np.array(b['c']); src=O2['pontes'] if k!='diadema' else [w for w in O2['diadema'] if w[1]]
    for c,br,tu,ow,ly,l in src:
        if not br: continue
        l=l+off; e=np.concatenate([np.linspace(u_,v_,6) for u_,v_ in zip(l[:-1],l[1:])]); 
        if (lab4[iv(e[:,1]),iu(e[:,0])]==i).all() and urb4[iv(e[:,1]),iu(e[:,0])].all() and T['drio'][iv(e[:,1]),iu(e[:,0])].min()>95: PB.append([c,ly,l,ow])
# emenda trechos seguidos
Kp=lambda q:(round(q[0]/1.5),round(q[1]/1.5)); mudou=True
while mudou:
    mudou=False; D={}
    for n_,w in enumerate(PB): D.setdefault(Kp(w[2][0]),[]).append((n_,0)); D.setdefault(Kp(w[2][-1]),[]).append((n_,1))
    for kk_,v in D.items():
        if len(v)==2 and v[0][0]!=v[1][0]:
            a,c=PB[v[0][0]],PB[v[1][0]]; la=a[2] if v[0][1]==1 else a[2][::-1]; lc=c[2] if v[1][1]==0 else c[2][::-1]; PB[v[0][0]]=[max(a[0],c[0]),max(a[1],c[1]),np.r_[la,lc[1:]],a[3]]; PB.pop(v[1][0]); mudou=True; break
Dg={}
for w in PB:
    for q in(w[2][0],w[2][-1]): Dg[Kp(q)]=Dg.get(Kp(q),0)+1
def dens(l,ps=6.): d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; t=np.linspace(0,d[-1],max(2,int(d[-1]/ps)+1)); return np.c_[np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1])],t
from scipy.spatial import cKDTree
RP=[];RI=[]
for n_,(cl,l) in enumerate(S2): q,_=dens(l,5.); RP.append(q); RI+= [n_]*len(q)
RP=np.concatenate(RP); RI=np.array(RI); KT=cKDTree(RP); DECK=[]; cava=[]
for c,ly,l,ow in PB:
    q,t=dens(l); L=t[-1]; gz=am(gf(z,1.2),q[:,0],q[:,1]); alto=[Dg[Kp(l[0])]>1,Dg[Kp(l[-1])]>1]; ba=gz[0]+(gz[-1]-gz[0])*t/max(L,1); an=np.arctan2(np.gradient(q[:,1]),np.gradient(q[:,0])); nec=np.full(len(q),-9.)
    for m_ in range(2,len(q)-2):
        for j_ in KT.query_ball_point(q[m_],5.5):
            l2=S2[RI[j_]][1]; k_=np.hypot(*(l2-RP[j_]).T).argmin(); a2=l2[min(k_+1,len(l2)-1)]-l2[max(0,min(k_,len(l2)-2)) if k_<len(l2)-1 else k_-1]; dd=abs(np.sin(np.arctan2(a2[1],a2[0])-an[m_]))
            if dd>.45: nec[m_]=max(nec[m_],am(z,[RP[j_][0]],[RP[j_][1]])[0]+5.7); break
    if L>230 or any(alto):
        su=np.ones(len(q)); R_=95.
        if not alto[0]: su=np.minimum(su,st(0,R_,t))
        if not alto[1]: su=np.minimum(su,st(0,R_,L-t))
        hd=np.maximum(ba,gf(gz,2) if len(gz)>4 else gz)+6.3*su
    else: hd=ba+.5*np.sin(np.pi*t/max(L,1))
    for m_ in np.where(nec>hd+.2)[0]: cava.append((q[m_],an[m_],nec[m_]-hd[m_]))
    if len(hd)>5: e0,e1=hd[0],hd[-1]; hd=gf(hd,1.2,mode='nearest'); hd[0],hd[-1]=e0,e1
    DECK.append((LGP[c]+(.6 if not ow else 0),q,hd))
# rebaixa a rua que passa por baixo
CV=np.zeros((H2,W2))
for (qx,qy),a_,f in cava:
    f=min(f,7.); u0,v0=int((qx-x0)/g),int((y1-qy)/g); r_=16; sl=(slice(max(0,v0-r_),v0+r_+1),slice(max(0,u0-r_),u0+r_+1)); dx,dy=X[sl]-qx,Y[sl]-qy; lo=np.abs(dx*math.cos(a_)+dy*math.sin(a_)); la=np.abs(-dx*math.sin(a_)+dy*math.cos(a_)); CV[sl]=np.maximum(CV[sl],f*st(24,10,lo)*st(40+9*f,14,la))
CV=gf(CV,.7); z=z-CV
# a rua da ponte nao aparece pintada no chao
DT=cKDTree(np.concatenate([q for _,q,_ in DECK])); S3=[]
for cl,l in S2:
    q,_=dens(l,7.); fo=DT.query(q)[0]>4.2; e=np.flatnonzero(np.diff(np.r_[0,fo,0]))
    if fo.all(): S3.append((cl,l)); continue
    for a,c in zip(e[::2],e[1::2]):
        if c-a>=2: S3.append((cl,q[a:c]))
S2=S3+[('SERRA',est[::12])]
SA=[(c,l) for c,l,br in pickle.load(open('santos.pkl','rb')) if T['baix'][iv(l[:,1]),iu(l[:,0])].all()]; S2+=SA
# pontes sobre os rios, de uma marginal a outra
vy,vx=np.where((T['drio']<.5)&T['rio']&((y1-(np.arange(H)+.5)*p)[:,None]>ysul+1700)); bx,by=x0+(vx+.5)*p,y1-(vy+.5)*p; PON=[]
for i in R.permutation(len(bx)):
    if any((bx[i]-q[0])**2+(by[i]-q[1])**2<700**2 for q in PON): continue
    w=np.hypot(bx-bx[i],by-by[i])<130; m_=np.c_[bx[w],by[w]]; m_=m_-m_.mean(0); e_,v_=np.linalg.eigh(m_.T@m_); nx,ny=v_[:,0]; a_,c_=(bx[i]+nx*92,by[i]+ny*92),(bx[i]-nx*92,by[i]-ny*92)
    if min(am(urb.astype(float),[a_[0]],[a_[1]])[0],am(urb.astype(float),[c_[0]],[c_[1]])[0])>.9: PON.append((bx[i],by[i],nx,ny)); q,t=dens(np.array([(bx[i]+nx*68,by[i]+ny*68),(bx[i]-nx*68,by[i]-ny*68)])); gz=am(z,q[:,0],q[:,1]); DECK.append((9.5,q,gz[0]+(gz[-1]-gz[0])*t/t[-1]+3.4*np.sin(np.pi*t/t[-1])))
print('viadutos',len(DECK)-len(PON),'km',round(sum(np.hypot(*np.diff(q,axis=0).T).sum() for _,q,_ in DECK)/1000,1),'sobre rio',len(PON),'rebaixos',len(cava),'mais fundo',CV.max().round(1),'santos',len(SA))
json.dump([[round(w,1),[[round(a,1),round(c,1),round(e,2)] for (a,c),e in zip(q,h_)]] for w,q,h_ in DECK],open('decks.json','w'),separators=(',',':'))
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
tipo=u8(gf(np.where(T['serra'],255.,0),1.5)); ar=u8(gf(np.where(T['baix']&(edt(T['terra'])*p<88)&(Yc[:,None]<ysul-3300-.10*np.abs(Xc[None]-cxs)),255.,0),1.5))
zq=np.round((z+40)*50).astype('<i4'); P=[('z',np.diff(zq,axis=1,prepend=0).astype('<i2').tobytes()),('rua',A1.tobytes()),('av',A2.tobytes()),('mata',tipo[::2,::2].tobytes()),('areia',ar[::2,::2].tobytes())]
z.astype(np.float32).tofile('z.f32'); gz=gzip.compress(b''.join(q for _,q in P),9); print('gz MB',len(gz)/1e6)
meta=dict(W=W,H=H,p=p,x0=x0,y1=y1,W2=W2,H2=H2,g=g,mw=tipo[::2,::2].shape[1],mh=tipo[::2,::2].shape[0],nr=NR,ysul=ysul,cxs=cxs,partes=[(k,len(q)) for k,q in P],bairros={k:[round(q) for q in J[k]] for k in ids})
open('dist/d/dados.js','w').write('window.META='+json.dumps(meta)+';window.DADOS="'+base64.b64encode(gz).decode()+'";')

js='window.DECKS='+open('decks.json').read()+';'; open('dist/d/viadutos.js','w').write(js); print('viadutos kb',len(js)//1024)
