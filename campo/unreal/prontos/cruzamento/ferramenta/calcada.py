# Malhas do que é calçada: piso, ciclovia, guia, tátil, gola de árvore, chiclete, remendo com patas. python3 calcada.py
from planta import *; from sai import *; from piso import *; from cena import cota
from skimage.measure import find_contours
yc=lambda x,z:campo('yc',x,z)
CANT=[(-48.,-39.24),(-33.76,-9.24),(14.24,45.16),(50.64,58.)]
def sd_cant(X,Z,r=.28):      # canteiro, positivo dentro, canto arredondado
    D=np.abs(d_(X,Z)); o=np.full(np.shape(X),-99.,f4)
    for a,b in CANT: u=np.abs(X-(a+b)/2)-(b-a)/2+r; w=D-2.+r; o=np.maximum(o,-(np.hypot(np.maximum(u,0),np.maximum(w,0))+np.minimum(np.maximum(u,w),0)-r))
    return o
borda_=lambda X,Z:np.maximum(sd_pista(X,Z),sd_cant(X,Z))
GREL=(23.0,-5.55,2.03,.63)      # grelha de respiro: centro e meia medida, acompanha a avenida
gola=lambda X,Z:np.maximum(np.max([GOLA-np.maximum(np.abs(X-a),np.abs(Z-b)) for a,b in ARV],0),np.minimum(GREL[2]-np.abs(X-GREL[0]),GREL[3]-np.abs(Z-GREL[1]-.0147*(X-GREL[0]))))
def hpiso(X,Z): sd=borda_(X,Z); return yc(X,Z)+relevo_piso(X,Z)/1000*ss(.18,.7,sd)
def grade(lado,ciclo,passo=.20):
    x0,x1=max(QX[lado],-46),min(QX[lado]+LADO,56); xs=np.linspace(x0,x1,int(round((x1-x0)/passo))+1); zs=np.linspace(Z0,ZF,int(round((ZF-Z0)/passo))+1); X,Z=[a.copy() for a in np.meshgrid(xs,zs)]; f=lambda X,Z:sd_cant(X,Z)-.150 if ciclo else np.minimum(sd_pista(X,Z)-.150,-gola(X,Z)); e=.03; d=f(X,Z); gx=(f(X+e,Z)-f(X-e,Z))/2/e; gz=(f(X,Z+e)-f(X,Z-e))/2/e; q=np.maximum(np.hypot(gx,gz),.5); D=d>0; c=D[:-1,:-1]|D[1:,:-1]|D[:-1,1:]|D[1:,1:]; m=np.minimum(np.where(d<-.004,-.004-d,0),.2); bx=(X>xs[0])&(X<xs[-1]); bz=(Z>zs[0])&(Z<zs[-1]); X+=m*gx/q*bx; Z+=m*gz/q*bz; Y=hpiso(X,Z); I=np.arange(X.size).reshape(X.shape); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1)[c]; us,inv=np.unique(F,return_inverse=True)
    return dict(P=np.stack([X,Y,Z],-1).reshape(-1,3)[us],UV=np.stack([(X-QX[lado])/LADO,(Z-Z0)/LADO],-1).reshape(-1,2)[us],F=inv.reshape(F.shape))
# ---------------------------------------------- guia de granito
VG=.36      # metros de perfil no v
def tex_guia(n=4096,m=512):
    L=4.; H=VG; px,py=L/n,H/m; r=lambda e,s,o=4,**k:ruido(n,L,e,s,o,m=m,**k); X=(np.arange(n)+.5)*px; Y=(np.arange(m)+.5)*py; X,Y=np.meshgrid(X,Y); g1,g2,g3,a,b=r(.0042,1,2),r(.0065,2,2),r(.0026,3,2),r(.6,4),r(.05,5); cor=mx(A3(.30,.285,.265),A3(.42,.405,.38),ss(.4,.7,g2)); cor=mx(cor,A3(.045,.043,.045),ss(.60,.70,g1)*.85); cor=mx(cor,A3(.36,.27,.21),ss(.72,.82,g2)*.5); q=np.array([.86,1.05,.78,.96])[(X).astype(int)%4]; cor=cor*(q*(.80+.36*a))[...,None]; topo=ss(.165,.19,Y); lim=.153; dj=np.abs((X+.5)%1-.5)-.0035*(b-.5)*2; j=ss(.0055,.0030,dj); las=ss(.010,.002,dj+.012*(b-.35))*np.exp(-((Y-.17)/.02)**2)*(1-j)      # quina lascada na junta
    apic=(r(.009,7,3)-.5)*(1-topo)      # face apicoada; topo gasto pelo pé
    suj=np.clip(ss(.075,.0,Y+.05*(b-.5))+.5*ss(.45,.75,b)*(1-topo),0,1); cor=cor*(1-.62*suj)[...,None]; bor=ss(.62,.80,ruido(n,L,.10,8,4,m=m,ax=6.,ay=.16))*np.exp(-((Y-.125)/.045)**2); cor=mx(cor,A3(.030,.028,.028),bor*.80); am=ss(.60,.68,.55*r(.03,9)+.45*r(.35,10)+.12*g1)*((X>1.)&(X<2.)); cor=mx(cor,A3(.50,.31,.045)*(.6+.5*b)[...,None],am*.75*(1-.5*suj)); cor=mx(cor,mx(A3(.05,.045,.038),A3(.14,.13,.115),ss(.4,.6,b)),j); cor=mx(cor,A3(.40,.385,.36),las*.8)
    h=.0010*(g1-.5)*(1-topo*.7)+.0035*apic+.0006*(g3-.5)-.0045*j-.004*las; textura('guia',cor,h,np.clip(.74-.18*topo*(1-j)-.10*bor+.12*suj+.08*(g1-.5),.3,.95),0,px,py)
    return
def guia():
    e=PPM; from planta import _C; campo('sd',0,0); H_,W_=NG; xx,zz=np.meshgrid((np.arange(W_)+.5)/e+QX[0],(np.arange(H_)+.5)/e+Z0); W=np.maximum(_C['sd'],sd_cant(xx,zz)); G=[]; V0=0; Ps=[];Us=[];Fs=[]
    for c in find_contours(W,0.):
        x=(c[:,1]+.5)/e+QX[0]; z=(c[:,0]+.5)/e+Z0; p=np.stack([x,z],1); l=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        if l[-1]<1: continue
        fechado=np.hypot(*(p[0]-p[-1]))<.1; n=int(l[-1]/.075)+1; s=np.linspace(0,l[-1],n); p=np.stack([np.interp(s,l,p[:,i]) for i in(0,1)],1); p=nd.gaussian_filter1d(p,1.5,axis=0,mode='wrap' if fechado else 'nearest'); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); N=np.stack([-t[:,1],t[:,0]],1); g=np.sign(np.mean(borda_(*(p+N*.05).T)-borda_(*(p-N*.05).T))); N*=g; N=nd.gaussian_filter1d(N,2,axis=0,mode='nearest'); N/=np.linalg.norm(N,axis=1,keepdims=True)
        m=(p[:,0]>-46.05)&(p[:,0]<56.05)&(p[:,1]>Z0-.02)&(p[:,1]<ZF+.02); a=cota(*p.T); q=p+N*.20; b=yc(*q.T); b=nd.gaussian_filter1d(b,4); b=np.maximum(b,a+.004); D_=d_(*p.T); r=np.minimum(.022,(b-a)*.6); nb=np.floor(s); k=sorte((nb+V0*7).astype(np.int64),9); b=b+(k-.5)*.005; ent=(sorte((nb+V0*7).astype(np.int64),10)-.5)*.006      # cada pedra um pouco fora do lugar
        lasca=np.maximum(nuvem(p[:,0],p[:,1],.22,91,3)-.72,0)*.10; r=r+lasca; an=np.linspace(0,np.pi/2,6); pf=[(0*r-.004,a-.07,0.)]+[(.004+.010*f,a+(b-r-a)*f,.02+.12*f) for f in(0,.35,.7,1)]+[(.014+r*(1-np.cos(w)),b-r+r*np.sin(w),.14+.04*w/(np.pi/2)) for w in an[1::2]]+[(.075+0*r,b+.0008,.24),(.148+0*r,b,.325),(.1535+0*r,b-.004,.332),(.1535+0*r,b-.05,.36)]
        P=np.stack([np.stack([p[:,0]+N[:,0]*(o+ent),y,p[:,1]+N[:,1]*(o+ent)],-1) for o,y,_ in pf],1); U=np.stack([np.stack([s/4.+k*0+V0*.37,np.full(n,v/VG)],-1) for _,_,v in pf],1); K_=len(pf); I=np.arange(n*K_).reshape(n,K_)+V0; vao=np.any([(np.abs(p[:,0]-bx)<.69)&(D_*bs>9) for bx,bs in BOCAS],0); m=m&~vao; ok=m[:-1]&m[1:]; F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1)[ok].reshape(-1,4); F=F if g*1>0 else F[:,::-1]; Ps.append(P.reshape(-1,3)); Us.append(U.reshape(-1,2)); Fs.append(F); V0+=n*K_
    F=np.concatenate(Fs); P=np.concatenate(Ps); N=normais(P,F); 
    if N[:,1].mean()<0: F=F[:,::-1]
    us,inv=np.unique(F,return_inverse=True); return dict(P=P[us],UV=np.concatenate(Us)[us],F=inv.reshape(F.shape))
# ---------------------------------------------- piso tátil 40 x 40: atlas 4 x 2 (em cima direcional, embaixo alerta)
def tex_tatil(n=2048):
    c=n//4; px=.4/c; H=np.zeros((n//2,n),f4); C=np.zeros((n//2,n,3),f4); R=H.copy(); g=(np.arange(c)+.5)*px-.2; X,Y=np.meshgrid(g,g); q=.1985-np.maximum(np.abs(X),np.abs(Y))
    for i in range(2):
        for j in range(4):
            s=100+i*10+j; r=lambda e,o,k:ruido(c,.4,e,s*7+k,o); a,b,d=r(.12,4,1),r(.02,4,2),r(.003,3,3)
            if i==0: rel=sum(ss(.0190,.0150,np.hypot(np.maximum(np.abs(X)-.150,0),Y-o)) for o in(-.147,-.049,.049,.147))
            else: rel=sum(ss(.0155,.0085,np.hypot(X-u,Y-v)) for u in np.linspace(-.16,.16,6) for v in np.linspace(-.16,.16,6))
            gas=ss(.35,.75,.7*a+.3*b)*(.55+.15*j); que=ss(.0,.012,.055+.02*(b-.5)*3-np.hypot(X-(.2 if j%2 else -.2),Y-(.2 if j<2 else -.2)))*(j in(1,3)); h=.0042*rel*(1-.45*gas)+.0004*(d-.5)-.0035*ss(.004,0,q)-.006*que+.0005*(b-.5); cor=mx(A3(.42,.265,.050),A3(.30,.215,.085),a)*(.82+.36*d)[...,None]; cor=mx(cor,A3(.25,.235,.205),np.clip(rel*gas*1.3,0,1)*.75); cor=mx(cor,A3(.075,.066,.055),np.clip((1-rel)*ss(.30,.72,.5*a+.5*b),0,1)*.78); cor=mx(cor,A3(.20,.19,.17),que); cor=mx(cor,A3(.03,.026,.022),ss(.0035,.0008,q)); H[i*c:(i+1)*c,j*c:(j+1)*c]=h; C[i*c:(i+1)*c,j*c:(j+1)*c]=cor; R[i*c:(i+1)*c,j*c:(j+1)*c]=.84-.22*rel*gas
    textura('tatil',C,H,R,0,px,px); return H
def tatil(H):
    r=np.random.default_rng(6); O=[]      # x,z,giro,linha do atlas
    for n,p,j,ac in le_base('chao'):
        if n['name'].startswith('tatil'):
            P=ac(p['attributes']['POSITION'])+np.array(n.get('translation',[0,0,0])); x0,x1=P[:,0].min()+.2,P[:,0].max()-.1; zc=np.mean([np.mean(P[np.abs(P[:,0]-P[:,0].min())<.3][:,2])])-.0147*P[:,0].min()
            for x in np.arange(x0,x1,.402): O.append((x,zc+.0147*x,-.0147,0))
    X,Z=np.meshgrid(np.arange(-46,56,.1),np.arange(-47,4,.1)); sd=sd_pista(X,Z); m=(sd>.15)&(sd<.27)&(np.abs(d_(X,Z))>3.5); h=yc(X,Z)-campo('yp',X,Z); l,k=nd.label(nd.binary_dilation(m&(h<.10),iterations=4)); RP=[]
    for i in range(1,k+1):
        q=(l==i)&m
        if q.sum()<20: continue
        cx,cz=X[q].mean(),Z[q].mean(); e=.05; g=np.array([sd_pista(cx+e,cz)-sd_pista(cx-e,cz),sd_pista(cx,cz+e)-sd_pista(cx,cz-e)]); g=(g/np.linalg.norm(g)).astype(float); t=np.array([-g[1],g[0]]); u=(X[q]-cx)*t[0]+(Z[q]-cz)*t[1]; lar=np.ptp(u); RP.append((round(float(cx),1),round(float(cz),1),round(float(lar),1))); N=int(lar/.402)
        for v in range(N): w=(v-(N-1)/2)*.402; s0=.62-(sd_pista(cx+t[0]*w,cz+t[1]*w)); O.append((cx+t[0]*w+g[0]*s0,cz+t[1]*w+g[1]*s0,-math.atan2(t[1],t[0]),1))
    print('rampas',RP); n=9; g=np.r_[0,np.linspace(.006,.994,n-1),1]; U,V=np.meshgrid(g,g); I=np.arange(U.size).reshape(U.shape); F0=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4); borda=(U==0)|(U==1)|(V==0)|(V==1); Ps=[];Us=[];Fs=[]; b=0; c=H.shape[1]//4
    for x,z,gi,i in O:
        if r.random()<.02: continue
        j=r.integers(4); vi=r.integers(2); a=(U-.5)*.398; w=(V-.5)*.398; X=x+a*math.cos(gi)+w*math.sin(gi); Z=z-a*math.sin(gi)+w*math.cos(gi); uu,vv=(1-U,1-V) if vi else (U,V); hh=cv2.remap(H,((j+uu*.998+.001)*c-.5).astype(f4),((i+vv*.998+.001)*c-.5).astype(f4),cv2.INTER_LINEAR); Y=yc(x,z)+(yc(x+.2,z)-yc(x-.2,z))/.4*(X-x)+(yc(x,z+.2)-yc(x,z-.2))/.4*(Z-z)+.0045+hh+r.normal(0,.0008)+r.normal(0,.0015)*(U-.5)-np.where(borda,.014,0); Ps.append(np.stack([X,Y,Z],-1).reshape(-1,3)); Us.append(np.stack([(j+uu*.998+.001)/4,(i+vv*.998+.001)/2],-1).reshape(-1,2)); Fs.append(F0+b); b+=U.size
    print('tatil',len(Ps),'peças'); return dict(P=np.concatenate(Ps),UV=np.concatenate(Us),F=np.concatenate(Fs))
# ---------------------------------------------- o remendo da história
def tex_pata(n=2048):
    L=HIST['l']; m=int(n*HIST['c']/L); px=L/n; X,Y=np.meshgrid((np.arange(n)+.5)*px,(np.arange(m)+.5)*px); r=lambda e,s,o=4,**k:ruido(n,L,e,s,o,m=m,**k); a,b,c,d=r(.5,1),r(.08,2),r(.008,3,3),r(.0022,4,2); h=.0022*(a-.5)+.0008*(b-.5)+.0004*(c-.5)+.0002*(d-.5)+.0011*(r(.010,5,3,ax=40.)-.5); fun=np.zeros_like(h); bei=np.zeros_like(h)
    def pisa(dist,prof,lab=.010): nonlocal h,fun,bei; k=ss(.0035,-.0035,dist); h=np.minimum(h,np.where(dist<.02,h-prof*k,h)); h+=.0022*np.exp(-((dist-.006)/lab)**2)*(dist>0); fun=np.maximum(fun,k)
    el=lambda cx,cz,ra,rb,g:(np.hypot(((X-cx)*math.cos(g)+(Y-cz)*math.sin(g))/ra,(-(X-cx)*math.sin(g)+(Y-cz)*math.cos(g))/rb)-1)*min(ra,rb)
    p=np.array([.16,1.30]); g=-.52
    for i in range(9):      # o cachorro atravessa na diagonal
        q=p+np.array([math.cos(g),math.sin(g)])*.205*i+np.array([-math.sin(g),math.cos(g)])*(.045 if i%2 else -.045)+np.random.default_rng(i).normal(0,.012,2); gi=g+np.random.default_rng(50+i).normal(0,.12); f=lambda u,v:(q[0]+u*math.cos(gi)-v*math.sin(gi),q[1]+u*math.sin(gi)+v*math.cos(gi)); D=el(*f(-.004,0),.017,.021,gi); [D:=np.minimum(D,el(*f(u,v),.0125,.0085,gi+w)) for u,v,w in((.024,-.021,-.35),(.034,-.0075,-.1),(.034,.0085,.1),(.023,.022,.35))]; [D:=np.minimum(D,el(*f(u,v),.004,.0018,gi)) for u,v in((.049,-.0085),(.049,.0095))]; pisa(D,.0062)
    yb=.42+.10*np.sin(X*1.7+.6)+.05*X; w=Y-yb; ban=np.abs(w)-.019; cr=np.abs(((X+np.abs(w)*1.1)/.026)%1-.5)*.026-.0065; pisa(np.maximum(ban,-1),.0030); h+=.0024*ss(.002,-.002,np.maximum(ban,cr))      # pneu de bicicleta
    im=Image.new('L',(n,m)); dr=ImageDraw.Draw(im); le={'L':[((0,0),(0,1)),((0,1),(.6,1))],'I':[((0,0),(0,1))],'A':[((0,1),(.35,0)),((.35,0),(.7,1)),((.15,.6),(.55,.6))],'+':[((.3,.25),(.3,.85)),((0,.55),(.6,.55))],'N':[((0,1),(0,0)),((0,0),(.6,1)),((.6,1),(.6,0))],'E':[((.6,0),(0,0)),((0,0),(0,1)),((0,1),(.6,1)),((0,.5),(.45,.5))],'O':[((.3,0),(0,.5)),((0,.5),(.3,1)),((.3,1),(.65,.5)),((.65,.5),(.3,0))]}; x=.98; al=.105; rr=np.random.default_rng(3)      # nome riscado com prego
    for ch in 'LIA + NEO': 
        for A_,B_ in le.get(ch,[]): dr.line([tuple(((x+(A_[0])*al*.85+rr.normal(0,.003))/px,(1.10+A_[1]*al+rr.normal(0,.003))/px)),tuple(((x+B_[0]*al*.85+rr.normal(0,.003))/px,(1.10+B_[1]*al+rr.normal(0,.003))/px))],fill=255,width=3)
        x+=.045 if ch in ' I' else .085
    dl=cv2.distanceTransform((np.asarray(im)<128).astype(np.uint8),cv2.DIST_L2,5)*px; pisa(dl-.0022,.0040,.004); cor=mx(A3(.335,.325,.300),A3(.265,.255,.235),ss(.3,.7,b))*(.86+.28*a)[...,None]*(.88+.24*d)[...,None]; su=np.clip(fun*ss(.2,.7,b+.25),0,1); cor=mx(cor,A3(.115,.098,.078),su*.72); q=np.minimum(np.minimum(X,L-X),np.minimum(Y,HIST['c']-Y))-.02*b; cor=mx(cor,A3(.16,.15,.135),ss(.05,.0,q)*.6); cor=mx(cor,A3(.13,.12,.105),ss(.55,.8,r(.35,9))*.45); textura('patas',cor,h,.86-.06*(c-.5),0,px,px); return h,L
def patas(h,L):
    n,m=170,142; U,V=np.meshgrid(np.linspace(0,1,n+1),np.linspace(0,1,m+1)); c=HIST['c']; g=HIST['giro']; bo=np.minimum(np.minimum(U,1-U)*L,np.minimum(V,1-V)*c); tor=.028*(nuvem(U*L,V*c,.35,95,4)-.5); a=(U-.5)*L; w=(V-.5)*c; X=HIST['x']+a*math.cos(g)-w*math.sin(g); Z=HIST['z']+a*math.sin(g)+w*math.cos(g); hh=cv2.remap(cv2.GaussianBlur(h.astype(f4),(0,0),1.6),(U*h.shape[1]-.5).astype(f4),(V*h.shape[0]-.5).astype(f4),cv2.INTER_LINEAR); Y=hpiso(X,Z)+.0085+hh-ss(.02+0*tor,.0,bo+tor)*.02; I=np.arange(U.size).reshape(U.shape); return dict(P=np.stack([X,Y,Z],-1).reshape(-1,3),UV=np.stack([U,V],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4))
# ---------------------------------------------- gola de árvore e miudeza
def tex_terra(n=1024,L=1.):
    r=lambda e,s,o=4:ruido(n,L,e,s,o); a,b,c,d=r(.3,1),r(.04,2),r(.011,3,3),r(.003,4,2); cor=mx(A3(.075,.050,.034),A3(.140,.098,.066),.5*a+.5*b)*(.7+.6*d)[...,None]; pd=ss(.70,.80,c); cor=mx(cor,A3(.20,.185,.165),pd*.7); textura('terra',cor,.010*(b-.5)+.004*(c-.5)+.0012*d+.003*pd,.93,0,L/n,L/n,emenda=True)
def golas():
    O=[]; T=[]; b0=0
    for i,(x,z) in enumerate(ARV):
        n=40; g=np.linspace(-GOLA,GOLA,n+1); X,Z=np.meshgrid(g,g); y0=float(yc(x,z)); d=np.hypot(X,Z); Y=y0-.035+.05*np.exp(-(d/.33)**2)+.025*(nuvem(X+x,Z+z,.25,97,4)-.5); I=np.arange(X.size).reshape(X.shape); T.append(dict(P=np.stack([X+x,Y,Z+z],-1).reshape(-1,3),UV=np.stack([X+x,Z+z],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)))
        r=np.random.default_rng(i)
        for lado in range(4):      # moldura de granito, com uma pedra solta
            q=np.linspace(-GOLA-.01,GOLA-.11,14); w=lado*math.pi/2; so=(r.random()<.25)*r.uniform(.01,.03); pr=[(0,-.05),(0,.012),(.006,.018),(.094,.018),(.10,.012),(.10,-.05)]; P=np.array([[[a,b_+so*(a+GOLA)/GOLA/2,-GOLA-.01+o] for o,b_ in pr] for a in q]); xx=P[...,0]*math.cos(w)-P[...,2]*math.sin(w)+x; zz=P[...,0]*math.sin(w)+P[...,2]*math.cos(w)+z; Pp=np.stack([xx,y0+P[...,1],zz],-1); U=np.array([[(a/4+i*.3+lado*.13,(.19+v)/VG) for v in(0,.02,.028,.115,.123,.14)] for a in q]); I=np.arange(len(q)*6).reshape(-1,6); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); tampa=[[I[e,0],I[e,1],I[e,4],I[e,5]] for e in(0,-1)]+[[I[e,1],I[e,2],I[e,3],I[e,4]] for e in(0,-1)]; F=np.concatenate([F,[tampa[0],tampa[1][::-1],tampa[2],tampa[3][::-1]]]); O.append(dict(P=Pp.reshape(-1,3),UV=U.reshape(-1,2),F=F))
    return junta(O),junta(T)
BOCAS=[(-43.7,1),(-14.3,1),(27.4,1),(39.2,1),(-23.3,-1),(-7.9,-1),(20.3,-1),(39.6,-1)]
TAMP=dict(agua=[(-43.7,-8.3),(-23.7,-8.),(-14.3,-7.8),(-4.3,-44.4),(10.7,-44.1),(27.4,-7.2),(27.9,-38.3),(48.5,-38.)],fone=[(-42.6,-39.3),(-31.5,-7.6),(-31.,-40.1),(-25.8,-7.1),(-13.8,-39.7),(14.5,-6.7),(14.9,-39.5),(43.7,-39.3),(-8.7,3.2),(10.8,-2.2)],luz=[(-43.,-7.6),(-36.8,-40.3),(-25.3,-40.3),(-20.,-7.7),(-7.9,-2.9),(31.7,-6.3),(37.5,-6.6)],velha=[(49.,-5.8),(49.4,-39.2),(55.2,-38.9)])
TP=dict(agua=(0,0,.33,.33),fone=(1,0,.355,.275),luz=(0,1,.295,.295),velha=(1,1,.355,.275)); LT=.76
def tex_tampinha():      # quatro tampas de calçada num quadro de 2K
    import tampas as T; n=2048; Hs=np.zeros((n,n),f4); C=np.zeros((n,n,3),f4); R=Hs.copy(); M_=Hs.copy()
    for t,(cx,cy,ma,mb) in TP.items():
        X,Y=T.base(LT); q=np.maximum(np.abs(X)-ma,np.abs(Y)-mb); sem=300+cx*40+cy*90; v=ruido(n,LT,.12,sem+7); co,hc,rc=T.concreto(X,Y,LT,sem); s=2400; e=s/LT; im=Image.new('L',(s,s)); dr=ImageDraw.Draw(im); tx={'agua':['ÁGUAS DO','ESPIGÃO'],'fone':['LINHA','CRUZADA'],'luz':['LUZ DA','SERRA'],'velha':['REGISTRO','1974']}[t]
        fo=__import__('PIL.ImageFont',fromlist=['x']).truetype(T.FT,int((.052 if t!='luz' else .046)*e)); [dr.text((s/2,s/2+(i-.5)*.062*e),w,font=fo,fill=255,anchor='mm') for i,w in enumerate(tx)]; lt=cv2.resize(cv2.GaussianBlur(np.asarray(im).astype(f4)/255,(0,0),2),(n,n),interpolation=cv2.INTER_AREA); pl=ss(0,.004,np.minimum(.165-np.abs(X),.075-np.abs(Y)))
        if t=='luz':      # placa de concreto com alça de vergalhão em dois rebaixos
            vao=np.exp(-((q+.030)/.0035)**2); reb=sum(ss(.036,.031,np.hypot(np.maximum(np.abs(X-u)-.03,0),Y)) for u in(-.17,.17)); al=sum(np.exp(-((np.hypot(np.maximum(np.abs(X-u)-.032,0),Y)-.0)/.0055)**2) for u in(-.17,.17)); let=lt*(1-reb); que=ss(.0,.01,.06+.02*(v-.5)-np.hypot(X-.27,Y+.27)); h=hc-.010*vao-.012*reb+.011*al-.0025*let-.008*que; cor=co*(1-.72*np.clip(vao+reb*.6,0,1))[...,None]*1.25; cor=mx(cor,A3(.16,.060,.022),np.clip(al,0,1)); cor=mx(cor,A3(.05,.046,.04),let*.7); rug=rc; me=al*.2
        else:
            ce=.034 if t!='velha' else .048; u,w=(X+Y)*.7071,(X-Y)*.7071; iu,iv=np.floor(u/ce),np.floor(w/ce); fu,fv=u/ce-iu-.5,w/ce-iv-.5; par=(iu+iv)%2==0; el=(np.where(par,fu,fv)/.42)**2+(np.where(par,fv,fu)/.13)**2; rel=ss(1.15,.75,el) if t!='velha' else ss(.44,.34,np.maximum(np.abs(X/ce%1-.5),np.abs(Y/ce%1-.5))); rel=np.where(pl>.5,np.maximum(lt,ss(.006,.003,np.minimum(.165-np.abs(X),.075-np.abs(Y)))),rel); gas=np.clip(.35+.9*(v-.5)+(.25 if t=='agua' else 0),0,1)*(.5 if t=='velha' else 1); cf,hf,rf,me=T.ferro(rel,gas,X,Y,LT,sem+20); vao=ss(-.062,-.0595,q)*ss(-.0545,-.057,q); aro=ss(-.0555,-.053,q); fe=ss(-.028,-.030,q); fur=sum(ss(.0095,.008,np.hypot(np.maximum(np.abs(X-a)-.012,0),Y-b)) for a,b in((-ma+.10,0),(ma-.10,0))); h=np.where(aro>.5,.002,-.001+rel*.0028*(1-.5*gas))+hf-(vao+fur).clip(0,1)*.024; cf=mx(cf,A3(.012,.010,.008),np.clip(vao+fur,0,1)); jun=np.exp(-((q+.028)/.003)**2); cor=np.where(fe[...,None]>.5,cf,co*1.25*(1-.5*jun)[...,None]); h=np.where(fe>.5,h,hc-.003*jun); rug=np.where(fe>.5,rf,rc); me=me*fe*(1-np.clip(vao+fur,0,1))
        d=lambda a:cv2.resize(a.astype(f4),(n//2,n//2),interpolation=cv2.INTER_AREA); sl=(slice(cy*n//2,(cy+1)*n//2),slice(cx*n//2,(cx+1)*n//2)); Hs[sl],C[sl],R[sl],M_[sl]=d(h),d(cor),d(rug*np.ones_like(h)),d(me*np.ones_like(h))
    textura('tampinha',C,Hs,R,M_,LT*2/n,LT*2/n); return Hs
def tampinhas(H):
    O=[]; n=28; r=np.random.default_rng(31)
    for t,L_ in TP.items():
        cx,cy,ma,mb=L_
        for x,z in TAMP[t]:
            g=np.r_[-1,np.linspace(-.985,.985,n-1),1]; U,V=np.meshgrid(g*ma,g*mb); vi=(x,z) in((-8.7,3.2),(10.8,-2.2)); gi=(math.pi/2 if vi else -.0147)+r.normal(0,.012); X=x+U*math.cos(gi)+V*math.sin(gi); Z=z-U*math.sin(gi)+V*math.cos(gi); uu=(cx+.5+U/LT)/2; vv=(cy+.5+V/LT)/2; hh=cv2.remap(H,(uu*2048-.5).astype(f4),(vv*2048-.5).astype(f4),cv2.INTER_LINEAR); bo=np.maximum(np.abs(U)/ma,np.abs(V)/mb)>.999; Y=hpiso(X,Z)+.0065+hh-np.where(bo,.02,0); I=np.arange(U.size).reshape(U.shape); O.append(dict(P=np.stack([X,Y,Z],-1).reshape(-1,3),UV=np.stack([uu,vv],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)))
    return junta(O)
def bocas():      # boca de lobo: laje, verga e caixa escura
    A,B=[],[]
    for bx,bs in BOCAS:
        z0=float(eixo(bx)+bs*14); z0-=bs*float(np.ravel(sd_pista(np.array([bx]),np.array([z0])))[0]); r=np.random.default_rng(int(bx*10+900))
        def leva(u,o): return bx+u,z0+.0147*u+bs*o
        def pedra(u0,u1,o0,o1,ya,yb,L_,bev=.008,nu=10,dentro=False):      # caixa chanfrada; ya e yb são funções da cota (chão, calçada)
            us=np.r_[u0,np.linspace(u0+bev,u1-bev,nu),u1]; pr=[(o0,0,0),(o0,1,-bev),(o0+bev,1,0),(o1-bev,1,0),(o1,1,-bev),(o1,0,0)]; P=[];U=[]
            for i,u in enumerate(us):
                e=i in(0,len(us)-1); X,Z=leva(u,np.array([o for o,_,_ in pr])); X=np.broadcast_to(X,(6,)); cc=hpiso(X,np.maximum(Z*bs,(z0+.0147*u)*bs+.24)*bs); a=float(np.ravel(cota(np.array([bx+u]),np.array([z0+.0147*u-bs*.05])))[0]); b=float(np.ravel(yc(np.array([bx+u]),np.array([z0+.0147*u+bs*.25])))[0]); lo=ya(a,b)
                for (o,k,dl),x_,z_,b_ in zip(pr,X,Z,cc): y=(yb(a,float(b_))+dl-(bev if e else 0)) if k else lo; P.append((x_,y,z_)); U.append(((bx+u)/2,(y+o)/2))
            n=len(us); I=np.arange(n*6).reshape(n,6); F=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4); F=F.reshape(-1,4) if not dentro else F[np.arange(len(F))%6!=0]; F=np.concatenate([F,[[I[0,0],I[0,1],I[0,4],I[0,5]],[I[0,1],I[0,2],I[0,3],I[0,4]],[I[-1,5],I[-1,4],I[-1,1],I[-1,0]],[I[-1,4],I[-1,3],I[-1,2],I[-1,1]]]]); F=F if bs>0 else F[:,::-1]; F=F if not dentro else F[:,::-1]; L_.append(dict(P=np.array(P),UV=np.array(U),F=F))
        pedra(-.705,.705,-.004,.84,lambda a,b:b-.052,lambda a,b:b+.011,A,.010,24)
        for q in(-1,1): u=sorted((q*.705,q*.54)); pedra(u[0],u[1],.014,.20,lambda a,b:a-.12,lambda a,b:b-.050,A,.006,4)
        pedra(-.56,.56,.012,.62,lambda a,b:a-.62,lambda a,b:b-.051,B,.002,4,True)
    return junta(A),junta(B)
def junta(L):
    b=0; F=[]
    for g in L: F.append(np.asarray(g['F'])+b); b+=len(g['P'])
    return dict(P=np.concatenate([g['P'] for g in L]),UV=np.concatenate([g['UV'] for g in L]),F=np.concatenate(F))
def miudeza():      # chiclete, bituca e tampinha: malha rasa, cor por uma paleta de 8 x 8
    pal=np.zeros((64,64,3),f4); ru=np.full((64,64),.7,f4); C=[(.030,.029,.028),(.045,.043,.041),(.075,.071,.067),(.13,.122,.115),(.26,.24,.23),(.34,.20,.20),(.022,.021,.021),(.17,.16,.15),(.55,.52,.46),(.46,.20,.055),(.09,.075,.06),(.45,.44,.42),(.42,.03,.025),(.03,.10,.22),(.55,.42,.05),(.05,.045,.04)]
    for i,c in enumerate(C): pal[i//8*8:i//8*8+8,i%8*8:i%8*8+8]=c; ru[i//8*8:i//8*8+8,i%8*8:i%8*8+8]=.55 if i<8 else .7 if i<12 else .35
    textura('miudo',pal,np.zeros((64,64)),ru,0,.001,.001,q=98); uv=lambda i:((i%8+.5)/8,(i//8+.5)/8); r=np.random.default_rng(21); P=[];U=[];F=[]; b=0; foco=[(-7.2,-3.8,2.),(9.2+1,-3.8,2.),(-33.6,-8.6,2.),(50.8,-7.4,2.),(33.5,-7.8,2.2),(18.6,-6.5,2.5),(-15.4,-39.3,2.),(21.2,-39.5,2.5),(-3.6,-41.,1.8),(10.6,-41.,1.8),(-29,-8.4,1.),(39,-7.4,1.),(23,-38.2,1.),(-33,-39.,2.),(-22,-6.,4),(28,-5.,4)]
    cota_={}
    def onde():
        while True:
            if r.random()<.62: f=foco[r.integers(len(foco))]; x,z=f[0]+r.normal(0,f[2]),f[1]+r.normal(0,f[2])
            else: x,z=r.uniform(-46,55.4),r.choice([r.uniform(-9,4),r.uniform(-47,-37)])
            if -46<x<55.4 and Z0<z<ZF and sd_pista(x,z)>.2 and abs(d_(x,z))>4 and gola(x,z)<-.03: return float(x),float(z)
    for _ in range(1700):
        x,z=onde(); R=r.gamma(6,.0021)+.004; n=9; t=np.linspace(0,2*np.pi,n,endpoint=False)+r.random(); q=1+.22*np.sin(t*2+r.random()*6)+.14*r.normal(0,1,n); al=r.uniform(.7,1.); an=r.random()*6; y=float(np.ravel(hpiso(x,z))[0]); V=[]
        for f,h in((1.,-.0006),(.86,.0011),(.5,.0015)): a,c=R*f*q*np.cos(t),R*f*q*np.sin(t)*al; V+=list(zip(x+a*math.cos(an)-c*math.sin(an),y+h+0*a,z+a*math.sin(an)+c*math.cos(an)))
        V.append((x,y+.0014,z)); P+=V; U+=[uv(int(r.choice(8,p=[.2,.24,.2,.12,.05,.03,.12,.04])))]*len(V); F+=[(b+k*n+i,b+(k+1)*n+i,b+(k+1)*n+(i+1)%n,b+k*n+(i+1)%n) for k in(0,1) for i in range(n)]+[(b+2*n+i,b+3*n,b+3*n,b+2*n+(i+1)%n) for i in range(n)]; b+=len(V)
    for _ in range(520):      # bituca: filtro e resto
        x,z=onde(); y=float(np.ravel(hpiso(x,z))[0]); a=r.random()*6.28; R=.0038; fl=r.uniform(.45,.9); L=[(0,9),(.018,9),(.018,8),(.018+r.uniform(.004,.014),8),(.021+.012,15)][:4]; n=7; ca,sa=math.cos(a),math.sin(a); s0=b
        for l,c in L:
            for i in range(n): t=i/n*6.2832; w,h=R*math.cos(t),R*fl*(1+math.sin(t)); P.append((x+l*ca-w*sa,y+h,z+l*sa+w*ca)); U.append(uv(c)); b+=1
        for k in(0,2): F+=[(s0+k*n+i,s0+k*n+(i+1)%n,s0+(k+1)*n+(i+1)%n,s0+(k+1)*n+i) for i in range(n)]
        for k,c in((0,8),(3,15)): m=[P[s0+k*n+i] for i in range(n)]; P.append(tuple(np.mean(m,0))); U.append(uv(c)); F+=[(b,s0+k*n+i,s0+k*n+(i+1)%n,s0+k*n+(i+1)%n) if k else (b,s0+k*n+(i+1)%n,s0+k*n+i,s0+k*n+i) for i in range(n)]; b+=1
    for _ in range(90):      # tampinha pisada
        x,z=onde(); y=float(np.ravel(hpiso(x,z))[0]); n=15; t=np.linspace(0,2*np.pi,n*2,endpoint=False); s0=b; c=int(r.choice([11,12,13,14])); a=r.random()*6
        for R,h in((.0158,.0),(.0130,.0048),(.0,.0052)): q=R*(1+(.05*np.cos(t*n) if h==0 else 0)); P+=list(zip(x+q*np.cos(t),y+h+.002*np.cos(t-a),z+q*np.sin(t))); U+=[uv(c)]*len(t); b+=len(t)
        N=len(t); F+=[(s0+k*N+i,s0+(k+1)*N+i,s0+(k+1)*N+(i+1)%N,s0+k*N+(i+1)%N) for k in(0,1) for i in range(N)]
    P=np.array(P); F=np.array(F); return dict(P=P,UV=np.array(U),F=F)
def cima(g):      # vira para cima quem está de costas
    F=np.asarray(g['F']); n=np.cross(g['P'][F[:,2]]-g['P'][F[:,0]],g['P'][F[:,3]]-g['P'][F[:,1]]); print('  virados',round(float((n[:,1]<-1e-12).mean()),3)); return g
if __name__=='__main__':
    tex_guia(); HT=tex_tampinha(); H=tex_tatil(); h,L=tex_pata(); tex_terra(); G=[]
    for i,nm in enumerate(('oeste','leste')): G+=[dict(nome='calcada_'+nm,mat=nm+'_longe',**grade(i,False)),dict(nome='ciclovia_'+nm,mat=nm+'_longe',**grade(i,True))]
    ma,te=golas(); bo,fu=bocas(); G+=[dict(nome='boca_de_lobo',mat='concreto',**bo),dict(nome='boca_fundo',mat='fundo',**fu),dict(nome='tampinhas',mat='tampinha',**tampinhas(HT)),dict(nome='guia',mat='guia',**guia()),dict(nome='tatil',mat='tatil',**tatil(H)),dict(nome='remendo_patas',mat='patas',**patas(h,L)),dict(nome='gola_pedra',mat='guia',**ma),dict(nome='gola_terra',mat='terra',**te),dict(nome='miudeza',mat='miudo',**miudeza())]
    for g in G: print(g['nome'],len(g['F'])); cima(g)
    gltf('calcada',G,{'oeste_longe':dict(normal=0),'leste_longe':dict(normal=0),**{k:{} for k in('guia','tatil','tampinha','concreto','patas','terra','miudo')},'fundo':dict(tex='T_cruz_concreto',cor=[.10,.09,.08,1])})
