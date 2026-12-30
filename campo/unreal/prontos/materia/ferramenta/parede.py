# Parede pintada: rolo, pincel, massa, duas tintas. Pano de 2,40 x 2,40 m que emenda na horizontal. python3 parede.py
from base import *; import scipy.ndimage as nd
L=2.4; n=2048; px=L/n; J=(.62,1.42)      # J = canto da janela, de onde a trinca anda (x, altura)
BOL=[(1.72,.58,.105,.0105),(1.86,.66,.062,.0062),(1.60,.69,.040,.0040),(1.80,.44,.050,.0045)]      # bolha de infiltração: x, altura, raio, quanto levanta
PREGO=[(1.18,1.60),(1.52,1.63),(1.20,1.52)]
def anda(a,b,sem,torto=.10,m=70,ramos=0):
    r=np.random.default_rng(sem); a,b=np.array(a,float),np.array(b,float); D=np.linalg.norm(b-a); m=max(24,int(D/.0016)); t=np.linspace(0,1,m); d=(b-a)/D; p=np.array([-d[1],d[0]]); o=np.cumsum(r.normal(0,1,m)); o-=np.linspace(o[0],o[-1],m); o=o/(abs(o).max()+1e-6)*torto*D*.4+nd.gaussian_filter1d(r.normal(0,1,m),1.2)*.0011; t=np.clip(t+nd.gaussian_filter1d(r.normal(0,1,m),1.5)*.0016/D,0,1); P=a+t[:,None]*(b-a)+o[:,None]*p; O=[P]
    for _ in range(ramos): i=r.integers(m//9,m-m//12); g=r.choice([-1,1])*r.uniform(.4,1.1); v=np.array([d[0]*math.cos(g)-d[1]*math.sin(g),d[0]*math.sin(g)+d[1]*math.cos(g)]); O+=anda(P[i],P[i]+v*r.uniform(.05,.24),int(r.integers(1e9)),torto,24)
    return O
def bandas(m=2048,l=.92):      # rolo de 23 cm: quatro passadas; casca e crista na emenda
    e=l/m; r=lambda x,s,o=3,**k:ruido(m,l,x,s,o,**k); a=r(.0042,1,2); b=r(.0021,2,2); g=r(.05,3); c=ss(.35,.72,.62*a+.38*b); X=((np.arange(m)+.5)*e)[None]*np.ones((m,1)); u=(X+.004*(r(.2,4,2,ax=.3,ay=3.)-.5))%.23; f=(X/.23).astype(int)%4; q=np.array([.85,1.15,.70,1.05])[f]; cr=np.exp(-((u-.004)/.0016)**2)*ss(.35,.6,r(.12,5,3,ay=2.)); pel=np.zeros((m,m),np.uint8); R=np.random.default_rng(6)
    for _ in range(26): x,y,g_=R.uniform(0,1),R.uniform(0,1),R.uniform(0,6.3); s=np.linspace(0,1,14); z=R.uniform(.006,.022)/l; curva(np.stack([x+s*z*math.cos(g_)+.12*z*np.sin(s*5),y+s*z*math.sin(g_)+.15*z*np.sin(s*4)],1),m,im=pel)      # pelo do rolo preso na tinta
    pl=cv2.GaussianBlur((pel>0).astype(f4),(0,0),1.1); h=.00012*c*q*(.75+.5*g)+.00008*cr+.00016*pl+.000012*r(.0009,7,2); textura('rolo',np.ones((m,m,3),f4)*(.90+.10*c)[...,None]*(np.array([1.,.965,1.02,.985])[f])[...,None],h,.50-.10*c+.05*g,0,e,e,emenda=True,q=88)
def pincel(m=1024,l=.5):      # cerda ao longo de u
    e=l/m; r=lambda x,s,o=3,**k:ruido(m,l,x,s,o,**k); a=r(.0016,11,3,ax=60.); b=r(.012,12,3,ax=12.); textura('pincel',np.ones((m,m,3),f4)*(.90+.12*a)[...,None],.00016*a+.00020*b,.46+.08*(a-.5),0,e,e,emenda=True,q=88)
def massa(m=1024,l=.5):      # massa corrida lixada: arco de lixa, furinho, cor de giz
    e=l/m; r=lambda x,s,o=4,**k:ruido(m,l,x,s,o,**k); im=np.zeros((m,m),np.uint8); R=np.random.default_rng(3)
    for _ in range(150): cx,cy,ra,a0=R.uniform(-.2,1.2),R.uniform(-.2,1.2),R.uniform(.15,.5),R.uniform(0,6.3); q=np.linspace(a0,a0+R.uniform(.3,1.1),20); curva(np.stack([cx+ra*np.cos(q),cy+ra*np.sin(q)],1),m,im=im)
    ri=cv2.GaussianBlur((im>0).astype(f4),(0,0),.8); fu=np.zeros((m,m),np.uint8); [curva([[x,y],[x,y]],m,im=fu,w=max(1,int(k))) for x,y,k in zip(R.random(420),R.random(420),R.gamma(2,.9,420)+.6)]; po=cv2.GaussianBlur((fu>0).astype(f4),(0,0),.7); b=r(.05,6); d=r(.0012,7,2); textura('massa',mx(A3(.70,.675,.62),A3(.56,.53,.47),b)*(.95+.08*d)[...,None]*(1-.45*po)[...,None],.00006*d-.00004*ri-.0004*po,.90,0,e,e,emenda=True)
def mapas():
    g=(np.arange(n)+.5)*px; X,A=np.meshgrid(g,L-g); N=lambda e,s,o=4,**k:ruido(n,L,e,s,o,**k); a,b,c,f=N(.035,1),N(.009,2,3),N(.30,3),N(.0045,4,2); T=np.zeros((n,n),np.uint8); lin=lambda P:cv2.polylines(T,[np.round(np.stack([P[:,0],L-P[:,1]],1)/px*16).astype(np.int32)],False,255,1,cv2.LINE_8,4)
    cam=anda(J,(1.36,1.98),5,.16,90,7)+anda((.62,1.42),(.40,1.22),9,.12,30,1)+anda((1.62,.62),(1.80,.52),12,.2,30,3)+anda((1.70,.50),(1.77,.68),14,.2,30,2); [lin(P) for P in cam]; dt=cv2.distanceTransform((T==0).astype(np.uint8),cv2.DIST_L2,5)*px; me=cam[0][np.linspace(0,len(cam[0])-1,90).astype(int)]
    sd=np.full((n,n),-.02,f4); el=lambda x,y,rx,ry,gi=0:(1-np.hypot(((X-x)*math.cos(gi)+(A-y)*math.sin(gi))/rx,(-(X-x)*math.sin(gi)+(A-y)*math.cos(gi))/ry))*min(rx,ry)
    for i,s in((22,.034),(27,.018),(48,.022),(60,.010),(75,.012)): x,y=me[i]; sd=np.maximum(sd,el(x+.004,y-.006,s*1.25,s*.8,.6)+.040*s/.03*(a-.5)+.010*(b-.5)+.003*(f-.5))      # lasca pendurada na trinca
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
    halo=np.exp(-((um-.0)/.010)**2)*.9+.35*ss(.0,.05,um)+.35*np.exp(-((um-.045)/.007)**2); pi=ss(.075,.055,L-A+.022*(N(.05,8,3,ax=3.)-.5)); pi=np.maximum(pi,ss(.05,.035,np.abs(np.where(A>J[1]-.02,X-J[0]+.03,9))+.02*(a-.5))*0); png('M_parede_uso',np.dstack([u8(pi),u8(np.clip(halo,0,1)*ss(.35,.65,.5+.5*c)),u8(mao)])); return sd,dt,cam
def fita(cam,g):      # trinca em malha: fita escura de 0,2 a 1,1 mm, colada na superfície do pano
    m=int(round(math.sqrt(len(g['P']))))-1; Hh=g['P'][:,2].reshape(m+1,m+1).astype(f4); Ps=[];Us=[];Fs=[];b=0
    for k,c in enumerate(cam):
        N=len(c); r=np.random.default_rng(k+40); w=.00016+.00034*np.clip(nd.gaussian_filter1d(r.normal(0,1,N),9)*3+.55,0,1.6); w=(w*(1. if k==0 else .62)+nd.gaussian_filter1d(r.normal(0,1,N),.8)*.00009).clip(.00006); s=np.linspace(0,1,N); w=w*np.clip((1-s)/.12,0,1)*(1 if k==0 else np.clip(s/.02,.4,1)); d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; n_=nd.gaussian_filter1d(np.stack([-d[:,1],d[:,0]],1),1.2,axis=0)
        for i,l in enumerate((-1,1)): pass
        V=np.stack([c-n_*w[:,None],c+n_*w[:,None]],1); z=cv2.remap(Hh,(V[...,0]/L*m).astype(f4),((L-V[...,1])/L*m).astype(f4),cv2.INTER_LINEAR)+.00009; I=np.arange(N*2).reshape(N,2)+b; Ps.append(np.concatenate([V,z[...,None]],-1).reshape(-1,3)); Us.append(np.stack([V[...,0]/L,1-V[...,1]/L],-1).reshape(-1,2)); F=np.stack([I[:-1,0],I[:-1,1],I[1:,1],I[1:,0]],-1); Fs.append(F[:,::-1]); b+=N*2
    return dict(P=np.concatenate(Ps),UV=np.concatenate(Us),F=np.concatenate(Fs),N=np.tile([0,0,1.],(b,1)))
def pano(vivida,sd,dt,passo=.0062):
    m=int(round(L/passo)); g=np.linspace(0,L,m+1); X,A=np.meshgrid(g,L-g); am=lambda t:cv2.remap(t.astype(f4),(X/px-.5).astype(f4),((L-A)/px-.5).astype(f4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=lambda e,s,o=3,**k:am(ruido(n,L,e,s,o,**k)-.5); w=lambda e,s,**k:q(e,s,**k); h=.0032*w(.9,21,o=2)+.0014*w(.28,22)+.0005*w(.07,23)      # massa torta
    y0=1.02+.012*np.sin(X/L*4*np.pi)+.010*w(.2,24); h+=.0013*ss(-.02,.0,A-y0)*ss(.35,.06,A-y0)+.0006*np.exp(-((A-y0)/.006)**2)      # emenda do reboco
    if vivida:
        for x,y,s,al in BOL: d=np.hypot((X-x)*(1+.25*w(.12,31)),(A-y)*(1+.3*w(.09,32))*.92)/s; h+=al*np.clip(1-d**2,0,1)**1.4*(1+.35*w(.035,33)); h+=.0009*np.exp(-((d-1.02)/.10)**2)*(d<1.5)
        h+=-.0011*np.clip(am(sd)/.006,0,1)+.0004*np.exp(-(am(dt)/.004)**2)
        for x,y in PREGO: d=np.hypot(X-x,A-y); h+=.0005*np.exp(-(d/.011)**2)-.0006*np.exp(-(d/.0035)**2)
        for x,y,s,k in((1.02,.30,.014,.0022),(.42,.55,.010,.0016)): d=np.hypot(X-x,A-y); h+=-k*np.exp(-(d/s)**2)+k*.22*np.exp(-((d-1.7*s)/(.4*s))**2)
    f=ss(0,.05,np.minimum(X,L-X)); med=h.copy(); h=h*f+(h[:,:1]+h[:,-1:])/2*(1-f); I=np.arange(X.size).reshape(X.shape); return dict(P=np.stack([X,A,h],-1).reshape(-1,3),UV=np.stack([X/L,1-A/L],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4))
if __name__=='__main__':
    bandas(); pincel(); massa(); sd,dt,cam=mapas(); M={'parede':dict(tex=None,cor=[.20,.33,.25,1],metal=0,rug=.5)}; G=pano(True,sd,dt); gltf('parede_vivida',[dict(nome='parede_vivida',mat='parede',**G),dict(nome='parede_vivida',mat='trinca',**fita(cam,G))],{**M,'trinca':dict(tex=None,cor=[.018,.015,.012,1],metal=0,rug=.95)}); gltf('parede_quieta',[dict(nome='parede_quieta',mat='parede',**pano(False,sd,dt,.02))],M)
