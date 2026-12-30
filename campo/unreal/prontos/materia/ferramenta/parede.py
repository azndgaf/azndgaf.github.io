# Parede pintada: rolo, pincel, massa, duas tintas. Pano de 2,40 x 2,40 m que emenda na horizontal. python3 parede.py
from base import *; import scipy.ndimage as nd
L=2.4; n=2048; px=L/n; J=(.62,1.42)      # J = canto da janela, de onde a trinca anda (x, altura)
BOL=[(1.72,.58,.105,.0105),(1.86,.66,.062,.0062),(1.60,.69,.040,.0040),(1.80,.44,.050,.0045)]      # bolha de infiltração: x, altura, raio, quanto levanta
PREGO=[(1.18,1.60),(1.52,1.63),(1.20,1.52)]
def anda(a,b,sem,torto=1.,ramos=()):      # rachadura: linha longa que ondula devagar; galho sai rasante, em Y
    r=np.random.default_rng(sem); a,b=np.array(a,float),np.array(b,float); D=np.linalg.norm(b-a); m=max(40,int(D/.0010)); t=np.linspace(0,1,m); d=(b-a)/D; p=np.array([-d[1],d[0]]); o=sum(k*(lambda q:q/q.std())(nd.gaussian_filter1d(r.normal(0,1,m+800),s_)[400:-400]) for s_,k in((85,.0115),(30,.0036),(9,.00095),(2.5,.00020)))*torto; o=o-np.linspace(o[0],o[-1],m); P=a+t[:,None]*(b-a)+o[:,None]*p; O=[P]
    for q,g,l in ramos: i=int(q*m); v=np.array([d[0]*math.cos(g)-d[1]*math.sin(g),d[0]*math.sin(g)+d[1]*math.cos(g)]); O+=anda(P[i],P[i]+v*l,sem*7+i,torto*.8)
    return O
def bandas(m=2048,l=.92):      # faixas do rolo de 23 cm na vertical: tom, brilho e o cordão da emenda. A casca vem em T_casca
    e=l/m; r=lambda x,s,o=3,**k:ruido(m,l,x,s,o,**k); X=((np.arange(m)+.5)*e)[None]*np.ones((m,1)); on=.007*(r(.35,4,2,ax=.3,ay=2.)-.5); u=(X+on)%.23; f=((X+on)/.23).astype(int)%4; q=np.array([.94,1.05,.97,1.06])[f]; ab=np.array([.62,1.15,.8,1.3])[f]; vai=ss(.25,.6,r(.16,5,3,ay=3.)); cr=np.exp(-((u-.0035)/.0011)**2)*vai+.55*np.exp(-((u-.0085)/.0008)**2)*ss(.45,.7,r(.10,6,3,ay=3.)); sob=ss(.0,.003,u)*ss(.026,.020,u); fal=ss(.18,.23,u)*ss(.45,.8,r(.02,7,3,ay=5.)); esc=r(.006,8,3,ay=14.); cor=q*(.965+.07*esc)*(1-.06*sob)*(1+.05*fal); pel=np.zeros((m,m),np.uint8); R=np.random.default_rng(6)
    for _ in range(16): x,y,g_=R.uniform(0,1),R.uniform(0,1),R.uniform(0,6.3); s=np.linspace(0,1,14); z=R.uniform(.006,.020)/l; curva(np.stack([x+s*z*math.cos(g_)+.15*z*np.sin(s*5),y+s*z*math.sin(g_)+.18*z*np.sin(s*4)],1),m,im=pel)
    pl=cv2.GaussianBlur((pel>0).astype(f4),(0,0),1.); h=.00020*cr+.00004*sob+.00013*pl; textura('rolo',np.repeat(np.clip(cor*.93,0,1)[...,None],3,2).astype(f4),h,.50-.10*sob+.07*(q-1)*8+.10*fal,0,e,e,emenda=True,q=92); png('M_rolo',u8(np.clip(ab*(1-.75*fal)*(1+.35*sob)/1.8,0,1)))
def casca(m=1024,l=.24):      # casca de rolo de lã, 0,23 mm por ponto: gotinhas que se juntam, sem grade
    e=l/m; a=grao(m,e,.0016,.0060,1); b=grao(m,e,.0008,.0022,2); c=.5+.5*np.tanh((a*.85+b*.45-.10)*1.15); h=.00015*c+.000010*b+.0000035*grao(m,e,.0004,.0009,3); g=np.pad(h,1,mode='wrap'); n=np.stack([-(g[1:-1,2:]-g[1:-1,:-2])/2/e,(g[2:,1:-1]-g[:-2,1:-1])/2/e,np.ones_like(h)],-1); print('casca inclina',np.abs(n[...,0]).mean().round(3)); n[...,:2]*=2; n/=np.linalg.norm(n,axis=-1,keepdims=True); png('T_casca_normal',u8(n*.5+.5)[...,::-1]); png('M_casca',u8(c))
def pincel(m=1024,l=.5):      # cerda ao longo de u
    e=l/m; r=lambda x,s,o=3,**k:ruido(m,l,x,s,o,**k); a=r(.0016,11,3,ax=60.); b=r(.012,12,3,ax=12.); textura('pincel',np.ones((m,m,3),f4)*(.90+.12*a)[...,None],.00016*a+.00020*b,.46+.08*(a-.5),0,e,e,emenda=True,q=88)
def massa(m=1024,l=.5):      # massa corrida lixada: arco de lixa, furinho, cor de giz
    e=l/m; r=lambda x,s,o=4,**k:ruido(m,l,x,s,o,**k); im=np.zeros((m,m),np.uint8); R=np.random.default_rng(3)
    for _ in range(150): cx,cy,ra,a0=R.uniform(-.2,1.2),R.uniform(-.2,1.2),R.uniform(.15,.5),R.uniform(0,6.3); q=np.linspace(a0,a0+R.uniform(.3,1.1),20); curva(np.stack([cx+ra*np.cos(q),cy+ra*np.sin(q)],1),m,im=im)
    ri=cv2.GaussianBlur((im>0).astype(f4),(0,0),.8); fu=np.zeros((m,m),np.uint8); [curva([[x,y],[x,y]],m,im=fu,w=max(1,int(k))) for x,y,k in zip(R.random(420),R.random(420),R.gamma(2,.9,420)+.6)]; po=cv2.GaussianBlur((fu>0).astype(f4),(0,0),.7); b=r(.05,6); d=r(.0012,7,2); textura('massa',mx(A3(.70,.675,.62),A3(.56,.53,.47),b)*(.95+.08*d)[...,None]*(1-.45*po)[...,None],.00006*d-.00004*ri-.0004*po,.90,0,e,e,emenda=True)
def mapas():
    g=(np.arange(n)+.5)*px; X,A=np.meshgrid(g,L-g); N=lambda e,s,o=4,**k:ruido(n,L,e,s,o,**k); a,b,c,f=N(.035,1),N(.009,2,3),N(.30,3),N(.0045,4,2); T=np.zeros((n,n),np.uint8); lin=lambda P:cv2.polylines(T,[np.round(np.stack([P[:,0],L-P[:,1]],1)/px*16).astype(np.int32)],False,255,1,cv2.LINE_8,4)
    cam=anda(J,(1.62,2.18),5,1.,((.30,-.42,.34),(.62,.50,.26)))+anda((.60,1.40),(.36,1.12),9,.8)+anda((1.60,.63),(1.84,.50),12,.7,((.55,.6,.10),)); [lin(P) for P in cam]; dt=cv2.distanceTransform((T==0).astype(np.uint8),cv2.DIST_L2,5)*px; me=cam[0][np.linspace(0,len(cam[0])-1,90).astype(int)]
    sd=np.full((n,n),-.02,f4); el=lambda x,y,rx,ry,gi=0:(1-np.hypot(((X-x)*math.cos(gi)+(A-y)*math.sin(gi))/rx,(-(X-x)*math.sin(gi)+(A-y)*math.cos(gi))/ry))*min(rx,ry)
    for i,s in((24,.030),(29,.018),(50,.021),(66,.009)): x,y=me[i]; sd=np.maximum(sd,el(x+.004,y-.006,s*1.25,s*.8,.6)+.040*s/.03*(a-.5)+.010*(b-.5)+.003*(f-.5))      # lasca pendurada na trinca
    for x,y,s in((1.735,.60,.050),(1.80,.505,.022),(1.655,.555,.016)): sd=np.maximum(sd,el(x,y,s*1.1,s*.8,-.4)+.046*s/.05*(a-.5)*1.3+.012*(b-.5)+.003*(f-.5))
    R=np.random.default_rng(17)
    for _ in range(26): x,y=R.uniform(.2,1.5),R.normal(.86,.028); l=R.gamma(2,.022); w=R.uniform(.0003,.0017); gi=R.normal(0,.05); sd=np.maximum(sd,np.minimum(l/2-np.abs((X-x)*math.cos(gi)+(A-y)*math.sin(gi)),w-np.abs(-(X-x)*math.sin(gi)+(A-y)*math.cos(gi)))+.0022*(b-.5)+.0010*(f-.5))      # encosto da cadeira
    for _ in range(16): x,y,s=R.uniform(0,L),R.uniform(.05,2.3),R.gamma(2,.0011)+.001; sd=np.maximum(sd,el(x,y,s,s*R.uniform(.6,1),R.uniform(0,3))+.0025*(b-.5))
    rm=np.full((n,n),-.02,f4)
    for x,y in PREGO: rm=np.maximum(rm,el(x,y,.017,.021,.3)+.010*(a-.5)+.004*(b-.5))
    rm=np.maximum(rm,np.minimum(.11-np.abs(X-.26+.02*(c-.5)),.075-np.abs(A-1.14))+.02*(a-.5)); png('M_parede',np.dstack([u8(.5+rm/.02),u8(1-np.clip(dt/.012,0,1)),u8(.5+sd/.02)]))
    mao=ss(1.2,.2,np.hypot((X-2.16)/.13,(A-1.15)/.17)+.9*(a-.5)+.3*(c-.5)); mao=np.maximum(mao,.55*np.exp(-((A-.87)/.045)**2)*ss(.1,.3,X)*ss(1.65,1.4,X)*ss(.3,.6,a+.3*(c-.5))); mao=np.maximum(mao,.45*ss(.10,.0,A+.05*(a-.5)))
    um=np.full((n,n),-1.,f4)
    for x,y,s,_ in BOL: um=np.maximum(um,1.9*s-np.hypot(X-x,(A-y)*.9)+.10*(c-.5)+.03*(a-.5))
    halo=np.exp(-((um-.0)/.010)**2)*.9+.35*ss(.0,.05,um)+.35*np.exp(-((um-.045)/.007)**2); pi=ss(.075,.055,L-A+.022*(N(.05,8,3,ax=3.)-.5)); vj=np.hypot(np.maximum(X-J[0],0),np.maximum(J[1]-A,0)); pi=np.maximum(pi,ss(.055,.040,vj+.022*(N(.05,8,3)-.5))*((X>J[0]-.6))); png('M_parede_uso',np.dstack([u8(pi),u8(np.clip(halo,0,1)*ss(.35,.65,.5+.5*c)),u8(mao)])); return sd,dt,cam

def alt(g,X,A): m=int(round(math.sqrt(len(g['P']))))-1; Hh=g['P'][:,2].reshape(m+1,m+1).astype(f4); return cv2.remap(Hh,np.atleast_2d(X/L*m).astype(f4),np.atleast_2d((L-A)/L*m).astype(f4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(np.shape(X))
def fita(cam,g):      # rachadura em malha: engrossa, afina, some e volta
    Ps=[];Us=[];Fs=[];b=0
    for k,c in enumerate(cam):
        N=len(c); r=np.random.default_rng(k+40); s=np.linspace(0,1,N); lento=(lambda q:q/q.std())(nd.gaussian_filter1d(r.normal(0,1,N+600),38)[300:-300]); med=(lambda q:q/q.std())(nd.gaussian_filter1d(r.normal(0,1,N+600),9)[300:-300]); fin=(lambda q:q/q.std())(nd.gaussian_filter1d(r.normal(0,1,N+600),1.6)[300:-300]); w=(1. if k==0 else .55)*(1-.75*s)*np.exp(.75*lento+.22*med)*.00024+.000022*fin-.000045; w=np.where(w<.00002,0,w)*np.clip((1-s)/.05,0,1); d=np.gradient(nd.gaussian_filter1d(c,3,axis=0),axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; n_=np.stack([-d[:,1],d[:,0]],1)
        V=np.stack([c-n_*w[:,None],c+n_*w[:,None]],1); z=alt(g,V[...,0],V[...,1])+.00010; I=np.arange(N*2).reshape(N,2)+b; ok=(w[:-1]>0)|(w[1:]>0); Ps.append(np.concatenate([V,z[...,None]],-1).reshape(-1,3)); Us.append(np.stack([V[...,0]/L,1-V[...,1]/L],-1).reshape(-1,2)); F=np.stack([I[:-1,0],I[:-1,1],I[1:,1],I[1:,0]],-1)[ok]; Fs.append(F[:,::-1]); b+=N*2
    return dict(P=np.concatenate(Ps),UV=np.concatenate(Us),F=np.concatenate(Fs),N=np.tile([0,0,1.],(b,1)))
def beirada(sd,g):      # a tinta que descolou: tira em volta da lasca, levantada, com espessura e avesso
    from skimage.measure import find_contours
    Ps=[];Us=[];Fs=[];b=0; R=np.random.default_rng(4); S_=cv2.GaussianBlur(sd,(0,0),.8)
    for c in find_contours(S_,0.):
        p=np.stack([(c[:,1]+.5)*px,L-(c[:,0]+.5)*px],1); l=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        if l[-1]<.018 or np.hypot(*(p[0]-p[-1]))>.002: continue
        N=int(l[-1]/.0007); q=np.linspace(0,l[-1],N+1); p=np.stack([np.interp(q,l,p[:,i]) for i in(0,1)],1)[:-1]; p=nd.gaussian_filter1d(p,1.6,axis=0,mode='wrap'); t_=np.roll(p,-1,0)-np.roll(p,1,0); t_/=np.linalg.norm(t_,axis=1,keepdims=True)+1e-9; n_=np.stack([-t_[:,1],t_[:,0]],1); tst=p+n_*.0015; v=cv2.remap(S_,(tst[:,0]/px-.5).astype(f4),((L-tst[:,1])/px-.5).astype(f4),cv2.INTER_LINEAR).ravel(); n_=n_ if v.mean()<0 else -n_; n_=nd.gaussian_filter1d(n_,5,axis=0,mode='wrap'); n_/=np.linalg.norm(n_,axis=1,keepdims=True)+1e-9
        rd=lambda s_:(lambda q:q/(q.std()+1e-9))(nd.gaussian_filter1d(R.normal(0,1,N),s_,mode='wrap')); esc=min(1,l[-1]/.09); k=(.00075+.00055*rd(16)+.00022*rd(5)).clip(.00012,.0026)*esc; av=.0006*rd(4)*esc; e_=.00032; pr=[(.0085,0.,0),(.0062,.06,0),(.0042,.22,0),(.0024,.52,0),(.0010,.84,0),(.00015,1.,0),(0.,.985,1),(0.,.985,2),(.0011,.80,3),(.0028,.45,3),(.0045,.15,3)]      # (para fora, parte da subida, onde)
        P=[];U=[]
        for o,f_,w in pr:
            oo=o*(.45+.55*esc)+(av if o<.0012 else 0)*(1 if w<3 else .6); x=p+n_*oo[:,None] if np.ndim(oo) else p+n_*oo; ref=p+n_*.0085*(.45+.55*esc); z0=alt(g,x[:,0],x[:,1]); z=z0-.00012*(f_==0)+.00002+k*f_-(e_ if w>=2 else .00006 if w==1 else 0); uv=x if w<2 else p-n_*.0012; P.append(np.stack([x[:,0],x[:,1],z],1)); U.append(np.stack([uv[:,0]/L,1-uv[:,1]/L],1))
        P=np.stack(P,1); K_=len(pr); I=np.arange(N*K_).reshape(N,K_)+b; J_=np.roll(I,-1,0); F=np.stack([I[:,:-1],J_[:,:-1],J_[:,1:],I[:,1:]],-1).reshape(-1,4); q0=P.reshape(-1,3)[F[:3]-b] if 0 else None; nz=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])[2]; F=F if nz>0 else F[:,::-1]; Ps.append(P.reshape(-1,3)); Us.append(np.stack(U,1).reshape(-1,2)); Fs.append(F); b+=N*K_
    print('beiradas',len(Ps)); return dict(P=np.concatenate(Ps),UV=np.concatenate(Us),F=np.concatenate(Fs))
def farelo(sd,g):      # reboco que esfarelou e ficou preso, mais na borda de baixo
    R=np.random.default_rng(14); Y_,X_=np.where(sd>.0035); pe=np.random.default_rng(1).random(len(X_)); O=[];F=[];U=[];b=0; ico=np.array([(0,0,1.),(.9,0,.3),(.28,.86,.35),(-.73,.53,.28),(-.73,-.53,.33),(.28,-.86,.3),(.75,.5,-.4),(-.3,.8,-.4),(-.9,0,-.4),(-.3,-.8,-.4),(.75,-.5,-.4)]); fc=[(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(1,10,6),(2,6,7),(3,7,8),(4,8,9),(5,9,10)]
    for i in R.integers(0,len(X_),900): s_=R.gamma(2,.00022)+.0002; x,a=(X_[i]+.5)*px,L-(Y_[i]+.5)*px; V=ico*(1+R.normal(0,.22,(11,1)))*[s_,s_*R.uniform(.6,1),s_*.75]; w=R.uniform(0,6.28); V=V@np.array([[math.cos(w),math.sin(w),0],[-math.sin(w),math.cos(w),0],[0,0,1]]); O.append(V+[x,a,0]); U.append(np.tile([x/1.2%1,a/1.2%1],(11,1))); F+=[(b+p,b+q,b+r,b+r) for p,q,r in fc]; b+=11
    P=np.concatenate(O); P[:,2]+=alt(g,P[:,0],P[:,1])-.0002; return dict(P=P,UV=np.concatenate(U),F=np.array(F))
def pano(vivida,sd,dt,passo=.0062,lasca=True):
    m=int(round(L/passo)); g=np.linspace(0,L,m+1); X,A=np.meshgrid(g,L-g); am=lambda t:cv2.remap(t.astype(f4),(X/px-.5).astype(f4),((L-A)/px-.5).astype(f4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=lambda e,s,o=3,**k:am(ruido(n,L,e,s,o,**k)-.5); w=lambda e,s,**k:q(e,s,**k); h=.0032*w(.9,21,o=2)+.0014*w(.28,22)+.0005*w(.07,23)      # massa torta
    y0=1.02+.012*np.sin(X/L*4*np.pi)+.010*w(.2,24); h+=.0013*ss(-.02,.0,A-y0)*ss(.35,.06,A-y0)+.0006*np.exp(-((A-y0)/.006)**2)      # emenda do reboco
    if vivida:
        for x,y,s,al in BOL: d=np.hypot((X-x)*(1+.25*w(.12,31)),(A-y)*(1+.3*w(.09,32))*.92)/s; h+=al*np.clip(1-d**2,0,1)**1.4*(1+.35*w(.035,33)); h+=.0009*np.exp(-((d-1.02)/.10)**2)*(d<1.5)
        h+=-.0010*np.clip(am(sd)/.004,0,1)*lasca+.0004*np.exp(-(am(dt)/.004)**2)
        for x,y in PREGO: d=np.hypot(X-x,A-y); h+=.0005*np.exp(-(d/.011)**2)-.0006*np.exp(-(d/.0035)**2)
        for x,y,s,k in((1.02,.30,.014,.0022),(.42,.55,.010,.0016)): d=np.hypot(X-x,A-y); h+=-k*np.exp(-(d/s)**2)+k*.22*np.exp(-((d-1.7*s)/(.4*s))**2)
    f=ss(0,.05,np.minimum(X,L-X)); med=h.copy(); h=h*f+(h[:,:1]+h[:,-1:])/2*(1-f); I=np.arange(X.size).reshape(X.shape); return dict(P=np.stack([X,A,h],-1).reshape(-1,3),UV=np.stack([X/L,1-A/L],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4))
if __name__=='__main__':
    bandas(); casca(); pincel(); massa(); sd,dt,cam=mapas(); M={'parede':dict(tex=None,cor=[.20,.33,.25,1],metal=0,rug=.5)}; G=pano(True,sd,dt); gltf('parede_vivida',[dict(nome='parede_vivida',mat='parede',**G),dict(nome='parede_vivida',mat='trinca',**fita(cam,G)),dict(nome='parede_vivida',mat='parede',**beirada(sd,pano(True,sd,dt,lasca=False))),dict(nome='parede_vivida',mat='farelo',**farelo(sd,G))],{**M,'trinca':dict(tex=None,cor=[.018,.015,.012,1],metal=0,rug=.95),'farelo':dict(tex='T_reboco_cru')}); gltf('parede_quieta',[dict(nome='parede_quieta',mat='parede',**pano(False,sd,dt,.02))],M)
