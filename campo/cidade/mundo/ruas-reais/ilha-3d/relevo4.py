import numpy as np,pickle,json,math,gzip,base64,collections
from pyproj import Transformer
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,map_coordinates,zoom
from scipy.sparse import coo_matrix,vstack,diags
from scipy.sparse.linalg import lsmr
O='/home/claude/ilha/v3/'; b=json.load(open(O+'base.json')); Tz_=np.load(O+'terra.npz'); T={k:Tz_[k] for k in Tz_.files}; _p=edt(~T['urb'])*json.load(open(O+'base.json'))['p']; T['drio']=np.where(_p<420,T['drio'],9e3).astype(np.float32); T['rio']=T['rio']&(_p<420); W,H,p,x0,y1=b['W'],b['H'],b['p'],b['x0'],b['y1']; ids=b['ids']; J,Re=b['jogo'],b['real']; ex=json.load(open(O+'extra.json')); ysul,cxs=ex['ysul'],ex['cxs']; NIVEL=711.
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
MA=pickle.load(open('malha_v5.pkl','rb')); 
def dens(l,ps=6.): d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; t=np.linspace(0,d[-1],max(2,int(np.ceil(d[-1]/ps))+1)); return np.c_[np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1])],t
for es in(MA['ser'],MA['mir']):
    q,_=dens(np.array(es),5.); he=am(gf(z,12),q[:,0],q[:,1]); he[0],he[-1]=am(z,[q[0,0],q[-1,0]],[q[0,1],q[-1,1]])
    for _ in range(700): he[1:-1]=.5*he[1:-1]+.25*(he[2:]+he[:-2])
    ms=np.zeros((H2,W2)); hh=ms.copy(); u,v=((q[:,0]-x0)/g).astype(int),((y1-q[:,1])/g).astype(int); hh[v,u]=he; ms[v,u]=1; de,(i0,i1)=edt(ms==0,return_indices=True); kk=st(64,14,de*g); z=z*(1-kk)+gf(hh[i0,i1],1.5)*kk
# ---- ladeira que carro nenhum sobe: alisa so ali, algumas vezes
MA=pickle.load(open('malha_v5.pkl','rb'))
for volta in range(9):
    ms=np.zeros((H2,W2)); nl=0
    for c_,t_,l in MA['ar']:
        if t_: continue
        q,t=dens(np.array(l),8.)
        if len(q)<3: continue
        h_=am(z,q[:,0],q[:,1]); sl_=np.abs(h_[2:]-h_[:-2])/np.maximum(t[2:]-t[:-2],8); k_=np.flatnonzero(sl_>.25)+1
        if len(k_): nl+=len(k_); u,v=((q[k_,0]-x0)/g).astype(int),((y1-q[k_,1])/g).astype(int); ms[v,u]=1
    if nl==0: break
    k_=st(9,3.5,edt(ms==0)); z=z*(1-k_)+gf(z,2.4)*k_
print('ladeira impossivel: pontos que sobraram',nl)
# ---- dois andares, a partir da rede: cada ponta de ponte sabe se encosta no chao ou em outra ponte
from scipy.spatial import cKDTree
from shapely.geometry import LineString
from shapely.strtree import STRtree
AR=[(c,0 if t_==1 and LineString(l).length<26 else t_,l) for c,t_,l in MA['ar']]; LGP=dict(LOCAL=4.4,COLETORA=5.4,ARTERIAL=7.6,VTR=9.6,RODOVIA=9.6,MARGINAL=9.6,CONTORNO=8.,DIVISA=8.); LGP['VIA DE PEDESTRES']=2.4
no={}; kn=lambda q:(round(q[0]),round(q[1])); ch=set(); Pn_=np.array([l[k] for _,_,l in AR for k in(0,-1)]); Kn=cKDTree(Pn_); from scipy.sparse import coo_matrix as _c; from scipy.sparse.csgraph import connected_components as _cc; _q=Kn.query_pairs(2.5,output_type='ndarray'); _l=_cc(_c((np.ones(len(_q)),(_q[:,0],_q[:,1])),(len(Pn_),len(Pn_))),False)[1]; _f=np.full(_l.max()+1,10**9); np.minimum.at(_f,_l,np.arange(len(Pn_))); rep_=_f[_l]; 
for n,(c,t_,l) in enumerate(AR):
    if t_==0: ch|={rep_[2*n],rep_[2*n+1]}
gz=lambda q:am(z,q[:,0],q[:,1]); PT=[n for n,a in enumerate(AR) if a[1]==1]; hn={}
for n in PT:
    for e in(0,1):
        v=rep_[2*n+e]; hn[v]=gz(Pn_[v][None])[0]+(0 if v in ch else 6.2)
Lp={n:LineString(AR[n][2]).length for n in PT}
for _ in range(60):      # rampa de no maximo 9%
    for n in PT:
        a,c=rep_[2*n],rep_[2*n+1]; d=hn[a]-hn[c]; m=.09*Lp[n]+.3
        if abs(d)>m:
            alto_=a if d>0 else c
            if alto_ not in ch: hn[alto_]-=min(.5,abs(d)-m)
GR=[(c,l) for c,t_,l in AR if t_==0]; TG=STRtree([LineString(l) for c,l in GR]); DECK=[];cava=[]
def carv(q,a_,f): cava.append((q,a_,f))
for n in PT:
    c,_,l=AR[n]; q,t=dens(l); L=max(t[-1],1); h0_,h1_=hn[rep_[2*n]],hn[rep_[2*n+1]]; g_=gz(q); g0_=gf(g_,1.5) if len(g_)>4 else g_; s0=np.ones(len(q)) if rep_[2*n] not in ch else st(0,min(95,L*.5),t); s1=np.ones(len(q)) if rep_[2*n+1] not in ch else st(0,min(95,L*.5),L-t); ba=h0_+(h1_-h0_)*t/L
    hd=np.maximum(ba,g0_+6.2*np.minimum(s0,s1)) if L>210 else ba+min(.6,L*.006)*np.sin(np.pi*t/L)
    if len(hd)>5: hd=gf(hd,1.3,mode='nearest'); hd[0],hd[-1]=h0_,h1_
    an=np.arctan2(np.gradient(q[:,1]),np.gradient(q[:,0])); LS_=LineString(l); 
    for k_ in TG.query(LS_):
        x=TG.geometries[k_].intersection(LS_)
        for pt in getattr(x,'geoms',[x]):
            if pt.is_empty or pt.geom_type!='Point': continue
            s_=LS_.project(pt)
            if s_<9 or s_>L-9: continue
            hh_=np.interp(s_,t,hd); f=am(z,[pt.x],[pt.y])[0]+5.6-hh_
            if f>.2: carv((pt.x,pt.y),an[min(len(an)-1,int(np.searchsorted(t,s_)))],f)
    DECK.append([LGP[c],q,hd])
RIOP=[a for a in AR if a[1]==3]
for c,_,l in RIOP:
    q,t=dens(l,5.); g_=gz(q); DECK.append([8.6,q,g_[0]+(g_[-1]-g_[0])*t/t[-1]+4.2*np.sin(np.pi*t/t[-1])])
CV=np.zeros((H2,W2))
for (qx,qy),a_,f in cava:
    f=min(f,6.6); u0,v0=int((qx-x0)/g),int((y1-qy)/g); r_=16; sl=(slice(max(0,v0-r_),v0+r_+1),slice(max(0,u0-r_),u0+r_+1)); dx,dy=X[sl]-qx,Y[sl]-qy; lo=np.abs(dx*math.cos(a_)+dy*math.sin(a_)); la=np.abs(-dx*math.sin(a_)+dy*math.cos(a_)); CV[sl]=np.maximum(CV[sl],f*st(26,11,lo)*st(44+9*f,14,la))
EC=np.array([DECK[m][1][k] for m,n in enumerate(PT) for k in(0,-1) if rep_[2*n+(0 if k==0 else 1)] in ch]); EH=np.array([DECK[m][2][k] for m,n in enumerate(PT) for k in(0,-1) if rep_[2*n+(0 if k==0 else 1)] in ch]); FZ=np.ones((H2,W2)); ZE=np.zeros((H2,W2)); WE=np.zeros((H2,W2))
KCv=cKDTree(np.array([c_[0] for c_ in cava if c_[2]>.4]))
for (qx,qy),hh_ in zip(EC,EH):       # na cabeceira o chao nao desce: encosta na ponte
    u0,v0=int((qx-x0)/g),int((y1-qy)/g); sl=(slice(max(0,v0-4),v0+5),slice(max(0,u0-4),u0+5)); d_=np.hypot(X[sl]-qx,Y[sl]-qy); perto=KCv.query([qx,qy])[0]; FZ[sl]=np.minimum(FZ[sl],st(9,25,d_) if perto>25 else st(3,max(8,perto-3),d_)); w_=st(20,6,d_) if perto>25 else st(max(9,perto*.6),3,d_); ZE[sl]+=w_*hh_; WE[sl]+=w_
z=z-gf(CV*FZ,.55); k_=np.clip(WE,0,1); z=z*(1-k_)+ZE/np.maximum(WE,1e-6)*k_
# ---- tuneis: ficam embaixo do morro; onde nao cabe tunel, a rua fica no chao
TUN=[];S2=list(GR); vira=[0,0,0]; TT=[[c,rep_[2*n],rep_[2*n+1],l] for n,(c,t_,l) in enumerate(AR) if t_==2]; mudou=True
while mudou:      # emenda os pedacos do mesmo tunel
    mudou=False; D_={}
    for n,w in enumerate(TT): D_.setdefault(w[1],[]).append((n,0)); D_.setdefault(w[2],[]).append((n,1))
    for v_,q in D_.items():
        if len(q)==2 and q[0][0]!=q[1][0]:
            a,c=TT[q[0][0]],TT[q[1][0]]; la=a[3] if q[0][1]==1 else a[3][::-1]; lc=c[3] if q[1][1]==0 else c[3][::-1]; TT[q[0][0]]=[max(a[0],c[0],key=lambda k:LGP[k]),a[1] if q[0][1]==1 else a[2],c[2] if q[1][1]==0 else c[1],np.r_[la,lc[1:]]]; TT.pop(q[1][0]); mudou=True; break
print('tuneis inteiros',len(TT),sorted(round(LineString(w[3]).length) for w in TT))
for c,na,nz,l in TT:
    q,t=dens(l); L=max(t[-1],1); g_=gz(q); a_,c_=g_[0],g_[-1]; ba=a_+(c_-a_)*t/L; dip=np.minimum(np.minimum(t,L-t)*.10,7.4); h_=ba-np.where(g_-ba<7.,np.minimum(dip,np.maximum(0,7.-(g_-ba))),0); h_=gf(h_,2,mode='nearest') if len(h_)>8 else h_; h_[0],h_[-1]=a_,c_; cob=g_-h_
    if L<240 or (cob>5.4).mean()<.3: S2.append((c,l)); vira[0]+=1; continue
    ab=[k for k in range(2,len(q)-2) if .4<cob[k]<5.2 and 14<t[k]<L-14]; bate=0
    for k in ab:
        s_=LineString([q[k-1],q[k+1]])
        for m_ in TG.query(s_): bate+=TG.geometries[m_].intersects(s_)
    if bate>1: S2.append((c,l)); vira[1]+=1; continue
    TUN.append([LGP[c],q,h_,cob])
KTu=[]
for w,q,h_,cob in TUN:       # boca aberta: o chao desce ate a pista
    for (qx,qy),hh_,cb in zip(q,h_,cob):
        if 0.15<cb<5.4:
            u0,v0=int((qx-x0)/g),int((y1-qy)/g); r_=3; sl=(slice(max(0,v0-r_),v0+r_+1),slice(max(0,u0-r_),u0+r_+1)); d_=np.hypot(X[sl]-qx,Y[sl]-qy); k_=st(w+11,w+3,d_); z[sl]=np.minimum(z[sl],z[sl]*(1-k_)+(hh_-.02)*k_)
print('viadutos',len(PT),'sobre rio',len(RIOP),'rebaixos',len(cava),'mais fundo',CV.max().round(1),'| tuneis',len(TUN),'km',round(sum(np.hypot(*np.diff(t_[1],axis=0).T).sum() for t_ in TUN)/1000,1),'viraram rua',vira)
for w_ in DECK:            # pistas gemeas nao se atravessam
    pass
json.dump([[round(w,1),[[round(a,1),round(c,1),round(e,2)] for (a,c),e in zip(q,h_)]] for w,q,h_ in DECK],open('decks.json','w'),separators=(',',':')); json.dump([[round(w,1),[[round(a,1),round(c,1),round(e,2),round(k_,1)] for (a,c),e,k_ in zip(q,h_,cob)]] for w,q,h_,cob in TUN],open('tuneis.json','w'),separators=(',',':'))
print('relevo',z.min(),z.max(),{k:round(float(am(z,[J[k][0]],[J[k][1]])[0]),0) for k in ids}); print('Paulista pontas',[round(float(am(z,*[[c_] for c_ in np.array(tr.transform(*q))-b['c']])[0]),1) for q in((-46.6625,-23.5555),(-46.656,-23.5614),(-46.6443,-23.5708),(-46.6515,-23.549))])
# distancia exata ate a rua, 4 m por ponto
LG=dict(LOCAL=4.2,COLETORA=5.4,DIVISA=8.,CONTORNO=8.,ARTERIAL=8.2,MARGINAL=10.5,VTR=10.5,RODOVIA=10.5,SERRA=5.); LG['VIA DE PEDESTRES']=2.6; d1=np.full((H,W),40.,np.float32); d2=np.full((H,W),40.,np.float32); Xc=x0+(np.arange(W)+.5)*p; Yc=y1-(np.arange(H)+.5)*p
for cl,l in S2:
    lg=LG[cl]
    for (ax,ay),(bx,by) in zip(l[:-1],l[1:]):
        m=lg+18; u0,u1=max(0,int((min(ax,bx)-m-x0)/p)),min(W,int((max(ax,bx)+m-x0)/p)+1); v0,v1=max(0,int((y1-max(ay,by)-m)/p)),min(H,int((y1-min(ay,by)+m)/p)+1)
        if u0>=u1 or v0>=v1: continue
        px,py=Xc[u0:u1][None]-ax,Yc[v0:v1][:,None]-ay; dx,dy=bx-ax,by-ay; q=np.clip((px*dx+py*dy)/max(dx*dx+dy*dy,1e-6),0,1); dd=np.hypot(px-q*dx,py-q*dy); np.minimum(d1[v0:v1,u0:u1],dd-lg,out=d1[v0:v1,u0:u1])
        if lg>=8: np.minimum(d2[v0:v1,u0:u1],dd,out=d2[v0:v1,u0:u1])
np.save('d1.npy',d1.astype(np.float16)); u8=lambda a:np.clip(np.round(a),0,255).astype(np.uint8); A1=u8(d1*8+128); A2=u8(d2*8)
tipo=u8(gf(np.where(T['serra'],255.,0),1.5)); ar=u8(gf(np.where(T['baix']&(edt(T['terra'])*p<88)&(Yc[:,None]<ysul-3300-.10*np.abs(Xc[None]-cxs)),255.,0),1.5))
zq=np.round((z+40)*50).astype('<i4'); P=[('z',np.diff(zq,axis=1,prepend=0).astype('<i2').tobytes()),('rua',A1.tobytes()),('av',A2.tobytes()),('mata',tipo[::2,::2].tobytes()),('areia',ar[::2,::2].tobytes())]
z.astype(np.float32).tofile('z.f32'); gz=gzip.compress(b''.join(q for _,q in P),9); print('gz MB',len(gz)/1e6)
meta=dict(W=W,H=H,p=p,x0=x0,y1=y1,W2=W2,H2=H2,g=g,mw=tipo[::2,::2].shape[1],mh=tipo[::2,::2].shape[0],nr=NR,ysul=ysul,cxs=cxs,partes=[(k,len(q)) for k,q in P],bairros={k:[round(q) for q in J[k]] for k in ids})
open('dist/d/dados.js','w').write('window.META='+json.dumps(meta)+';window.DADOS="'+base64.b64encode(gz).decode()+'";')

print('ok')
