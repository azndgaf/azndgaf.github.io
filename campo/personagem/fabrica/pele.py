"""Mapas da pele no espaço da textura, calculados por região do rosto (nada de foto). Medidas em centímetros no rosto médio."""
from lab import *
import cv2,sys
from scipy.spatial import cKDTree
U=ctypes.CDLL('/home/claude/tmp/uv.so'); ptr=lambda a:a.ctypes.data_as(ctypes.c_void_p); cf=ctypes.c_float
N=int(sys.argv[1]) if len(sys.argv)>1 else 2048; OUT='../pele/'; os.makedirs(OUT,exist_ok=True)
V,VT,F,FT,G=obj(ICT+'generic_neutral_mesh.obj')
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); ga=lambda d,s:np.exp(-(d/s)**2)
Tf=[(f,ft) for f,ft,g in zip(F,FT,G) if max(f)<11248 and g in('M_Face','M_BackHead')]; T=np.array([[f[0],f[i],f[i+1]] for f,_ in Tf for i in range(1,len(f)-1)]); Tt=np.array([[t[0],t[i],t[i+1]] for _,t in Tf for i in range(1,len(t)-1)])
u=VT[Tt]; u=np.where(u[...,:1]<=1,u*[.72,1],np.stack([.73+(u[...,0]-1)*.27,u[...,1]],-1)).astype('f4')
nV=normais(V,T)
def oclusao(P,T,nP,c,esc,k=160,W=700):
    o=np.zeros(len(P)); s=np.zeros(len(P)); g=np.random.default_rng(2)
    for i in range(k):
        az,el=(i*137.508)%360,np.degrees(np.arcsin(2*(i+.5)/k-1)); im,q,z,I=foto(P,T,az,el,W=W,H=W,centro=c,escala=esc,ids=True)
        a,e=np.radians(az),np.radians(el); d=np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]); w=np.clip(nP@d,0,None); x=np.clip(np.round(q[:,0]).astype(int),0,W-1);y=np.clip(np.round(q[:,1]).astype(int),0,W-1)
        o+=w*(q[:,2]>=z[y,x]-.35/1*esc*.12); s+=w
    return o/(s+1e-9)
Te=tris([f for f in F if 21451<=min(f)<24591]); TT=np.concatenate([T,Te])
AO=oclusao(V,TT,nV,(0,-1,1),17)
def uvr(A,n=N):
    A=np.asarray(A,'f4').reshape(len(V),-1); k=A.shape[1]; a=np.ascontiguousarray(A[T].reshape(-1,k)); o=np.zeros((n*n,k),'f4'); m=np.zeros(n*n,'u1'); U.uvr(n,n,len(T),ptr(np.ascontiguousarray(u.reshape(-1))),ptr(a),k,ptr(o),ptr(m)); return o,m
o,m=uvr(np.c_[V,nV,AO]); ok=m>0; P=o[ok,:3].copy(); Nn=o[ok,3:6]; ao=o[ok,6]
x,y,z=P.T; ax=np.abs(x); n=len(P); print('texels',n)
def fb(f,oc=4,g=.5,p=P): r=np.zeros(len(p),'f4'); p=np.ascontiguousarray(p,'f4'); U.fbm(len(p),ptr(p),cf(f),oc,cf(g),ptr(r)); return r
def wo(f,j=1.,p=P): r=np.zeros((len(p),3),'f4'); p=np.ascontiguousarray(p,'f4'); U.wor(len(p),ptr(p),cf(f),cf(j),ptr(r)); return r.T
frente=ss(2,5,z)*ss(-.1,.35,Nn[:,2])
def curva(pts,x0): p=np.array(pts,float); return np.interp(x0,p[:,0],p[:,1])
from scipy.interpolate import PchipInterpolator as Pc
def suave(pts,x0): p=np.array(pts,float); return Pc(p[:,0],p[:,1])(np.clip(x0,p[0,0],p[-1,0]))
# ---------- regiões ----------
wl=fb(3.)*.05
ls=suave([(0,-2.74),(.25,-2.68),(.62,-2.62),(1.1,-2.78),(1.7,-3.1),(2.2,-3.38),(2.42,-3.5)],ax)+wl; li=suave([(0,-4.52),(.6,-4.47),(1.1,-4.3),(1.7,-3.98),(2.2,-3.62),(2.42,-3.5)],ax)+wl
labio=ss(-.05,.07,ls-y)*ss(-.05,.09,y-li)*ss(2.5,2.36,ax)*ss(6,7.5,z)
borda=ga(np.minimum(np.abs(y-ls),np.abs(y-li)),.10)*ss(2.5,2.3,ax)*ss(6,7.5,z)
ox,oy=ax-3.2,y-3.55
pal=ga(np.hypot(ox/1.75,(oy-.05)/.95),1.)*ss(6.,7.4,z)
nariz=np.maximum(ga(np.hypot(ax/1.55,(y-.1)/1.3),1.),0)*ss(8.5,10.3,z); asa=ga(np.hypot((ax-1.55)/.55,(y+.35)/.75),1.)*ss(7.5,9,z)
boch=ga(np.hypot((ax-4.3)/2.1,(y-.3)/1.8),1.)*ss(4,7,z); queixo=ga(np.hypot(ax/1.7,(y+6.7)/1.1),1.)*ss(6,8,z); testa=ga(np.hypot(ax/5.2,(y-8)/2.2),1.)*ss(4,7,z)
orelha=np.maximum(ss(7.4,8.0,ax)*ss(-2.6,-1.6,y)*ss(5.6,4.6,y)*ss(-3.6,-2.6,z)*ss(3.4,2.4,z),0)
sang=np.clip(.62*nariz+.50*asa+.75*boch*(.8+fb(.6)*1.2)+.75*orelha+.35*queixo+.35*pal*ss(.2,-.4,oy)+.18*ss(-8.5,-11,y)*ss(0,3,z),0,1)
olheira=np.clip(ga(np.hypot((ox+.35)/1.35,(oy+.98)/.42),1.)*.9+ga(np.hypot((ox+1.35)/.5,(oy+.05)/.75),1.)*.85+ga(np.hypot(ox/1.5,(oy-.75)/.35),1.)*.55,0,1)*ss(6.,7.6,z)
bz=[(0,.0),(1.2,-.0),(2.2,-.15)]
# barba: bigode, cavanhaque, queixo, maxilar, costeleta e pescoço
topo=suave([(0,-1.15),(1.5,-1.2),(2.6,-1.9),(3.8,-2.6),(5.2,-2.4),(6.2,-1.0),(6.75,.8),(8,1.6)],ax)+fb(1.6)*.5
barba=ss(.45,-.55,y-topo)*(1-labio)*ss(.10,.3,np.where(y>-3.5,y-ls,li-y)+3*(ax>2.45))*ss(-10.4,-8.6,y+(z<3)*1.0)*ss(-1.0,1.4,z)*(1-orelha)*(1-ss(7.9,8.3,ax)); barba*=1-.55*ga(np.hypot((ax-1.35)/.42,(y+4.75)/.3),1.); barba*=1-.6*ga(ax,.16)*ss(-2.6,-2.0,y); barba=np.clip(barba,0,1)
raro=np.clip(1-.65*ga(np.hypot((ax-4.6)/1.3,(y+2.)/.9),1.),0,1); barba*=raro
# linha do cabelo: 0 na linha, positivo para dentro do cabelo (cm)
fl=suave([(0,9.4),(1.5,9.55),(3,9.35),(4.6,8.5),(5.6,7.3),(6.3,5.9),(6.9,4.6),(7.2,3.6),(9,3.0)],ax); fl+=fb(1.1)*.55+fb(4.)*.18
hf=y-fl; atr=ss(3.2,.8,z); nuca=suave([(0,-3.7),(2.5,-3.6),(4.5,-3.1),(6,-1.7),(6.8,.4),(7.5,2.4),(9,3.2)],ax)+fb(1.2)*.45; hb=y-nuca
zl=suave([(-1.,2.6),(.6,2.9),(2.,3.3),(3.5,3.9),(5.,4.7),(6.5,5.4),(9.,5.4)],y)+fb(1.4)*.35+fb(4.5)*.15; lad_=np.where(ax>5.2,np.minimum(zl-z,y+.4+fb(2.)*.4),-9.)
caixa=(ax>6.75)&(z>-2.5)&(z<1.45)&(y>-3.)&(y<4.35)
hh=np.where(z>1.45,np.maximum(hf,lad_),hb); hh=np.where((ax>6.3)&(z<=1.45)&(z>-2.7),np.minimum(hb,np.maximum(y-4.2,(-z-2.3)*2)),hh); hh=np.where(caixa,-2.,hh)
cabelo=np.clip(.5+hh/6,0,1)
sobr_y=suave([(1.0,4.95),(1.6,5.2),(2.6,5.52),(3.6,5.74),(4.4,5.66),(5.2,5.28),(5.7,4.9)],ax); esp=suave([(1.0,.16),(1.5,.34),(2.4,.36),(3.6,.28),(4.6,.17),(5.7,.05)],ax)
sobr=np.clip(ga(np.abs(y-sobr_y),esp)*ss(.95,1.35,ax)*ss(5.8,5.2,ax)*ss(5,6.5,z),0,1)
# brilho medido (testa .80, maçã .50, nariz .42, bochecha .31, queixo .30, barba .03) mais lábio e pálpebra
oleo=np.clip(.30+.45*testa+.42*nariz+.34*asa+.22*queixo+.20*boch*ss(-.6,1.2,y)+.35*labio+.18*pal*ss(0,.8,oy)-.10*ss(-4,-8,y)-.15*orelha+fb(1.)*.18,0,1)
fino=np.clip(orelha*.95+ga(np.hypot((ax-1.75)/.42,(y+.2)/.6),1.)*ss(7.5,9,z)*.22+pal*.12,0,1)
# ---------- cor: melanina e sangue variam por conta própria ----------
c1=fb(.45,5,.6);c2=fb(2.2,4,.6);c3=fb(9,3,.6)
mel=.5+c1*.40+c2*.36+c3*.28 -.10*labio+.10*pal+.12*(ga(np.abs(y-ls),.3)*ss(2.6,2.,ax)*ss(-3,-2.7,y))
san=.5+fb(.7,4,.6,P+31)*.50+fb(3.1,4,.65,P+7)*.50+fb(11,2,.6,P+3)*.22
cap=1-np.abs(2*(fb(5.2,2,.5,P+fb(2.)[:,None]*.35)+.5)-1); san+=np.clip(cap**14,0,1)*.30*np.clip(nariz+asa+boch*.7,0,1)
w1=wo(3.4,1.,P+3);w2=wo(5.6,1.,P+11);w3=wo(1.05,1.,P+5)
sar=np.clip(ss(.36,.12,w1[0]+fb(8)*.10+.16*(1-w1[2]))*(w1[2]>.30)*.9+ss(.34,.14,w2[0]+fb(9)*.12+.14*w2[2])*(w2[2]<.62)*.65,0,1)*np.clip(.25+1.05*np.clip(nariz+boch*1.2+testa*.45,0,1),0,1)*(1-labio)
pin=ss(.085,.055,w3[0]+fb(14)*.012+.05*w3[2])*(w3[2]<.33)*(1-labio)*(1-cabelo*0)
sol=np.clip(ss(.10,.32,fb(.95,5,.55,P+50)+.5*fb(3)-.02)*(testa+boch+.3),0,1)
# ---------- relevo ----------
def deriva(hm,forca):
    """altura em cm -> inclinação por eixo da textura, já com o tamanho real de cada pixel"""
    H=np.zeros(N*N,'f4');H[ok]=hm;H=H.reshape(N,N);M=ok.reshape(N,N).astype('f4'); Q=np.zeros((N*N,3),'f4');Q[ok]=P;Q=Q.reshape(N,N,3)
    # preenche a borda para não criar degrau
    for _ in range(4):
        k=np.ones((3,3),'f4');s=cv2.filter2D(M,-1,k,borderType=cv2.BORDER_CONSTANT);H=np.where(M>0,H,cv2.filter2D(H*M,-1,k,borderType=cv2.BORDER_CONSTANT)/np.maximum(s,1e-6)); 
        Qf=np.stack([cv2.filter2D(Q[...,j]*M,-1,k,borderType=cv2.BORDER_CONSTANT) for j in range(3)],-1)/np.maximum(s,1e-6)[...,None];Q=np.where(M[...,None]>0,Q,Qf);M=np.maximum(M,(s>0).astype('f4'))
    lu=np.linalg.norm(np.roll(Q,-1,1)-np.roll(Q,1,1),axis=2);lv=np.linalg.norm(np.roll(Q,-1,0)-np.roll(Q,1,0),axis=2)
    gu=(np.roll(H,-1,1)-np.roll(H,1,1))/np.maximum(lu,.012);gv=-(np.roll(H,-1,0)-np.roll(H,1,0))/np.maximum(lv,.012); ruim=(cv2.erode(M,np.ones((3,3)))==0)|(lu>.6)|(lv>.6); gu[ruim]=0;gv[ruim]=0
    return np.clip(gu*forca,-1,1),np.clip(gv*forca,-1,1)
def quadro(*c,q=92,nome='',n=None):
    im=np.zeros((N,N,3),'f4')
    for i,a in enumerate(c):
        if a.ndim==1: b=np.zeros(N*N,'f4');b[ok]=a;b=b.reshape(N,N)
        else: b=a*.5+.5
        im[...,i]=b
    M=ok.reshape(N,N).astype('f4'); 
    for _ in range(10):
        k=np.ones((3,3),'f4');s=cv2.filter2D(M,-1,k,borderType=cv2.BORDER_CONSTANT); fi=np.stack([cv2.filter2D(im[...,j]*M,-1,k,borderType=cv2.BORDER_CONSTANT) for j in range(3)],-1)/np.maximum(s,1e-6)[...,None]; im=np.where(M[...,None]>0,im,fi);M=np.maximum(M,(s>0)*1.)
    im=(np.clip(im,0,1)*255+.5).astype('u1'); 
    if n: im=cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA)
    Image.fromarray(im).save(OUT+nome,quality=q,method=6); print(nome,im.shape,os.path.getsize(OUT+nome)//1024,'KB')
# poros: pontos na superfície, mais fundos e largos no nariz e na maçã
poroso=np.clip(.22+.9*nariz+.75*asa+.75*boch*ss(-1.8,.6,y)+.45*testa+.35*queixo,0,1)*(1-labio)*(1-.75*pal)*(1-.7*orelha)
# estica o espaço ao longo da pele da bochecha: poro vira gota
Pq=P*np.array([1,1,.8],'f4'); a=wo(15.5,1.,Pq);b=wo(23,1.,Pq+9)
hp=-ss(.42+.10*a[2],.06,a[0]+fb(40,1)*.10)*(a[2]>.18)*(.30+1.0*poroso)*.0105-ss(.42,.10,b[0])*(b[2]>.35)*(.35+.6*poroso)*.0052
# rede de sulcos finos: polígonos de meio milímetro, mais compridos no pescoço e na testa
hor=np.clip(testa*.8+ss(-7,-9,y),0,1)[:,None]; Pr=P*(1+hor*np.array([-.45,.55,-.3],'f4')); r1=wo(13,1.,Pr+fb(6)[:,None]*.05);r2=wo(27,1.,Pr+4)
hr=-ss(.20,.0,r1[1]-r1[0])*.0030-ss(.24,.0,r2[1]-r2[0])*.0017+fb(5,3,.6)*.0085+fb(34,2)*.0028
# lábio: sulcos verticais que se abrem em leque
le=ax*(1+.10*(y+3.5)**2)*np.sign(x)+fb(2.5)*.16; q=np.stack([le*6.2,(y+3.5)*.75,z*.2],1); f1=1-np.abs(2*(fb(1.,2,.5,q)+.5)-1); q2=q*np.array([2.3,1.2,1]);f2=1-np.abs(2*(fb(1.,2,.5,q2+7)+.5)-1)
hl=labio*(-np.clip(f1,0,1)**5*.030-np.clip(f2,0,1)**4*.012+fb(22,2)*.006)
rel=(hp+hr*(1-.4*pal))*(1-labio)+hl+borda*.010*ss(2.4,1.8,ax)*(y>-3.5)
cav=np.clip(1-(ss(.36,.05,a[0])*(a[2]>.18)*poroso*.55+labio*np.clip(f1,0,1)**5*.6),0,1)
g=deriva(rel,1.25); quadro(g[0],g[1],cav,nome='poro.webp',q=88)
# ---------- rugas ----------
def risco(d,l): return -np.exp(-(d/l)**2)*1.0+.35*np.exp(-((np.abs(d)-2.1*l)/(1.3*l))**2)
w=fb(1.3,3)*.5;w_=fb(3.7,3)*.22; X=x+w*.5;Y=y+w*.45+w_*.35; AX=np.abs(X)
rt=0
for i,(yy,l,am) in enumerate([(6.55,.075,.55),(7.25,.09,1.),(7.95,.085,.9),(8.6,.075,.6)]): rt=rt+risco(Y-(yy+.25*np.cos(X*.62+i)-.035*AX**1.6),l)*am*ss(5.2-.35*i,3.,AX+fb(1.2,2,.5,P+i*9)*2.4)*np.clip(.45+1.6*(fb(1.1,2,.5,P+i*13)+.25),0,1.3)
rt=rt*ss(5.6,6.3,y)*frente
gl=risco(AX-(.52+.10*(y-5.6)),.075)*ss(4.3,4.9,y)*ss(6.6,5.9,y)*1.0+risco(AX-1.15-.12*(y-5.6),.06)*ss(4.7,5.2,y)*ss(6.2,5.7,y)*.4+risco(Y-3.62,.07)*ss(1.1,.5,AX)*.6; gl=gl*frente
dx,dy=ax-4.85+w*.2,y-3.42+w_*.2;ra=np.hypot(dx,dy);an=np.arctan2(dy,dx); pg=0
for i,(a0,am) in enumerate([(.62,.6),(.30,.9),(.02,1.),(-.27,.9),(-.55,.7)]): pg=pg+risco((an-a0-.10*(ra-1))*ra,.052)*am*ss(.12,.45,ra)*ss(2.1-.2*i,1.1,ra)*(np.abs(an-a0)<.5)
pg=pg*ss(2.5,4,z)
e=np.hypot((ox+.12)/1.62,(oy+.02)*1.02); ab=ss(-.35,-.62,oy)*ss(1.75,1.1,np.abs(ox+.1)); sb=(risco(e-1.02,.045)*.7+risco(e-1.30,.055)*1.+risco(e-1.62,.06)*.6)*ab
fino_=wo(7.5,1.,P*np.array([.55,1.5,1],'f4')); sb=sb-ss(.10,0,fino_[1]-fino_[0])*.30*ga(np.hypot(ox/1.9,(oy+.75)/.65),1.)
t=np.clip((-.1-y)/3.7,-.3,1.4); xn=1.95+1.35*np.clip(t,0,2)**.85+w*.15; ng=risco(ax-xn,.12)*ss(-.12,.10,t)*ss(1.12,.70,t)*1.25*ss(5.5,7,z)
t2=np.clip((-3.75-y)/3.0,-.3,1.4); mn=risco(ax-(2.62+.22*t2)+w*.1,.085)*ss(-.05,.15,t2)*ss(1.1,.5,t2)*ss(4.5,6.5,z)+risco(Y+5.15+.09*ax**2,.12)*ss(1.7,.6,ax)*.7*ss(6,8,z)
ls_=np.clip(.6-np.abs(y+2.25),0,.6)/.6*(y>ls)+np.clip(.35-np.abs(y+4.8),0,.35)/.35*.6*(y<li); fx=ax*2.45+w_*.9; lb=risco((np.abs(fx-np.round(fx)))/2.45,.034)*ls_*ss(2.4,1.7,ax)*.75*(.4+1.2*np.clip(fb(2.1,1,.5,P*np.array([3,.2,.2],'f4'))+.5,0,1))*ss(6,8,z)
bo=wo(1.7,1.,(P@np.array([[.8,.5,0],[-.5,.8,0],[0,0,1.]],'f4').T)*np.array([1.,.42,1],'f4')+w[:,None]*.6); bc=-ss(.09,0,bo[1]-bo[0])*.40*np.clip(boch*1.1+ga(np.hypot((ax-5.2)/1.8,(y+3)/2.4),1.),0,1)
pc=0
for i,(yy,am) in enumerate([(-9.,.8),(-10.1,1.),(-11.3,.8)]): pc=pc+risco(Y-(yy-.02*ax**2+.12*(8-np.clip(z,-6,8))),.10)*am*ss(6.4,4.,ax)*np.clip(.5+1.5*(fb(.7,2,.5,P+i*5)+.2),0,1.2)
pc=pc*ss(-1,2,z)*ss(-7.2,-8.4,y)
fg=wo(5.2,1.,P*np.array([.8,1.25,1],'f4')+w_[:,None]*.5); geral=-ss(.085,0,fg[1]-fg[0])*.16*(1-labio)
hg=(rt*1.0+gl*1.0+pg*.75+sb*.55+ng*1.0+mn*.9+lb*.7+bc+pc*.9+geral)*.032*(1-labio)
hg=hg*(1-.0*orelha); cv_=np.clip(1+np.clip(rt+gl+pg*.8+sb*.6+ng*1.1+mn+lb*.7+pc,-1.2,0)*.45+bc*.3,0,1)
g=deriva(hg,1.0); quadro(g[0],g[1],cv_,nome='ruga.webp',q=88)
quadro(np.clip(mel,0,1),np.clip(san,0,1),sar,nome='mancha.webp',q=88,n=N if N<=1024 else 1536)
quadro(sang,olheira,labio,nome='zona1.webp',q=92,n=1024); quadro(oleo,barba,fino,nome='zona2.webp',q=92,n=1024); quadro(cabelo,np.clip(sobr,0,1),ao,nome='zona3.webp',q=95,n=1024); quadro(np.clip(pin,0,1),sol,np.clip(borda,0,1),nome='zona4.webp',q=90,n=1024)
np.savez('/home/claude/tmp/aoV.npz',ao=AO)

# campos por vértice para plantar cabelo, barba e sobrancelha (mesma régua dos mapas)
pv=V[:11248]; kt=cKDTree(P); dd,ii=kt.query(pv,k=1)
np.save('/home/claude/tmp/campoH.npy',np.clip(hh[ii]*1000,-32000,32000).astype('i2')); np.save('/home/claude/tmp/campoB.npy',(barba[ii]*255).astype('u1')); np.save('/home/claude/tmp/campoS.npy',(sobr[ii]*255).astype('u1'))
json.dump({k:f'/home/claude/tmp/{k}.npy' for k in('campoH','campoB','campoS')},open('/home/claude/tmp/extra.json','w'))
