# Tampo de madeira envernizada e chapa de inox: malha e mapas de 1,20 x 0,60 m. python3 madeira_inox.py
from base import *; import scipy.ndimage as nd
Lx,Ly=1.2,.6; n,m=2048,1024; px=Lx/n; N=lambda e,s,o=4,g=.55,**k:ruido(n,Lx,e,s,o,g,m=m,**k); X,Y=np.meshgrid((np.arange(n)+.5)*px,(np.arange(m)+.5)*px)
def pinta(L_,w=1,esc=1): im=np.zeros((m,n),np.uint8); [cv2.polylines(im,[np.round(np.asarray(P)/px*16).astype(np.int32)],False,255,int(w),cv2.LINE_AA,4) for P in L_]; return im.astype(f4)/255
def fibra(k=1024,l=.15):      # fio e poro finos no sentido do veio, para somar de perto
    r=lambda e,s,o=3,**q:ruido(k,l,e,s,o,**q); a=r(.0007,1,ax=70.); b=r(.0018,2,ax=25.); textura('fibra',np.repeat((.35+.3*a+.35*b)[...,None],3,2),(.000035*a+.00003*b)*3,.5,0,l/k,l/k,emenda=True); os.remove(f'{S}/T_fibra_orm.jpg')
def madeira():
    R=np.random.default_rng(2); tb=np.array([0,.148,.302,.447,.6]); ib=np.searchsorted(tb,Y,side='right')-1; dj=np.min(np.abs(Y[...,None]-tb[None,None,1:-1]),-1); of=np.array([.02,.31,.55,.83])[ib]; A=N(.5,1,3,ax=2.4,ay=.35); b=N(.10,2,4,ax=5.); f=N(.0016,3,3,ax=70.); d=N(.02,4,3)
    ve=np.zeros((m,n),f4)
    for k in range(4):      # catedral de cada tábua: anéis cortados por um plano torto
        c=(tb[k]+tb[k+1])/2+.02*(k%2-.5); r=np.random.default_rng(k); z=(Y-c)*1.; an=np.sqrt((z*(3.2,2.7,4.2,3.6)[k]+.14*(A-.5)+(.0,.05,-.16,.12)[k])**2+(.09+.16*np.sqrt((X-(-.35,.88,1.7,-.9)[k])**2+.03))**2)+.016*(b-.5)+.010*(N(.24,30+k,3,ax=2.)-.5)+of; fa=(an/(.0125 if k!=2 else .009))%1; ve=np.where(ib==k,ss(0,.72,fa)*ss(1.,.93,fa),ve)
    no=np.zeros((m,n),f4); 
    for x,y,s in((.78,.215,.013),(.21,.51,.009)): q=np.hypot((X-x)*.75,Y-y)/s; ve=np.where(q<3.2,ve*ss(1.6,3.2,q)+(1-ss(1.6,3.2,q))*(.5+.5*np.sin(q*7+3*d)),ve); no=np.maximum(no,ss(1.1,.7,q+.3*(d-.5)))
    por=np.zeros((m,n),np.uint8)
    for x,y,l in zip(R.uniform(0,Lx,9000),R.uniform(0,Ly,9000),R.gamma(3,.0016,9000)+.001):
        if ve[min(m-1,int(y/px)),min(n-1,int(x/px))]>R.random()*.8: cv2.line(por,(int(x/px*16),int(y/px*16)),(int((x+l)/px*16),int((y+R.normal(0,.0002))/px*16)),int(R.uniform(110,255)),1,cv2.LINE_AA,4)
    por=por.astype(f4)/255; to=np.array([1.,.86,1.10,.93])[ib]; crua=mx(A3(.46,.275,.135),A3(.255,.125,.052),ve*.85)*(to*(.80+.40*f)*(.88+.24*b))[...,None]; crua=mx(crua,A3(.10,.045,.02),no*.8); crua=mx(crua,crua*.35,por*.75)
    # uso: onde o braço e o joelho encostam o verniz acabou
    gas=ss(.44,.60,.55*np.exp(-((Y-.585)/.045)**2)*(.6+.9*N(.18,11))+.45*N(.016,12,ax=6.)*np.exp(-((Y-.56)/.09)**2)+.35*np.exp(-(((X-.45)/.16)**2+((Y-.50)/.05)**2))); gas=np.maximum(gas,ss(.0032,.0010,dj+.0015*(d-.5))*ss(.5,.7,N(.07,13))); an=np.zeros((m,n),f4)
    for x,y,r,q0 in((.86,.36,.034,.9),(.905,.335,.034,.55),(.30,.22,.041,.7)): e=np.hypot(X-x,Y-y); w=(np.arctan2(Y-y,X-x)+q0*5)%6.283; an=np.maximum(an,(np.exp(-((e-r)/.0016)**2)+.35*np.exp(-((e-r+.004)/.003)**2))*q0*ss(.1,.8,w)*(.5+.8*d)*ss(6.28,5.2,w))
    U=[]; 
    for _ in range(70): x,y,g,l=R.uniform(0,Lx),R.uniform(.05,Ly),R.normal(.5,.9),R.gamma(2,.018); q=np.linspace(0,1,10); U.append(np.stack([x+q*l*math.cos(g),y+q*l*math.sin(g)+.15*l*q*q],1))
    ri=pinta(U[:46]); fu=pinta(U[46:],2); esc=N(.055,14,2,ax=.5,ay=2.6); go=np.zeros((m,n),f4)
    for x,y0,l in((.13,.33,.10),(.62,.05,.07),(1.05,.42,.12)): w=.0032*(1+.5*(d-.5)); q=np.abs(X-x-.002*np.sin(Y*60)); s=ss(y0,y0+.02,Y)*ss(y0+l+.002,y0+l,Y); go=np.maximum(go,np.sqrt(np.clip(1-(q/w)**2,0,1))*s*.7); go=np.maximum(go,np.sqrt(np.clip(1-(np.hypot(X-x-.002*np.sin(Y*60),(Y-y0-l)*.8)/.0044)**2,0,1)))      # verniz que escorreu e secou em gota
    jun=ss(.0011,.0004,dj); ve_=1-gas; cor=mx(crua*A3(1.18,1.12,1.05),crua*A3(.80,.58,.40),ve_); cor=mx(cor,mx(cor,A3(.62,.56,.47),.45),an*ve_*.9); cor=mx(cor,cor*.55,an*gas*.8); cor=mx(cor,A3(.16,.11,.07),gas*ss(.45,.8,d)*.18); cor=mx(cor,crua*1.25,np.clip(fu*.8+ri*ve_*.35,0,1)); cor=mx(cor,A3(.022,.014,.009),jun); cor=mx(cor,cor*.82,go*.6)
    h=.00022*(b-.5)*2*gas-.00010*por*(.35+.65*gas)-.00006*ve*gas+.00020*(1-gas)+.00005*(esc-.5)+.0011*go-.00012*fu-.00004*ri-.0016*ss(.0016,.0,dj); rug=np.clip(.13+.10*ss(.4,.8,N(.09,15))+.22*an+.20*ri+.03*por,0,1)*ve_+gas*(.62+.12*d); rug=np.where(jun>.5,.9,rug)
    textura('madeira',cor,h,np.clip(rug,.08,.95),0,px,px,ao=(.003,.0012),q=90); png('M_madeira_uso',np.dstack([u8(an),u8(go),u8(gas)])); return h
def inox():
    R=np.random.default_rng(5); L_=[]; 
    for _ in range(520):      # esponja em círculo
        cx,cy=R.uniform(0,Lx),R.uniform(0,Ly); r=R.gamma(5,.012); a=R.uniform(0,6.28); q=np.linspace(a,a+R.uniform(.5,2.6),26); L_.append(np.stack([cx+r*np.cos(q),cy+r*.85*np.sin(q)],1))
    c1=pinta(L_[:400]); c2=pinta(L_[400:]); es=N(.0011,1,3,ax=90.); a,b=N(.25,2),N(.02,3); fu=pinta([np.array([[x,y],[x+l*math.cos(g),y+l*math.sin(g)]]) for x,y,g,l in zip(R.uniform(0,Lx,22),R.uniform(0,Ly,22),R.uniform(0,6.28,22),R.gamma(2,.03,22))],1); go=np.zeros((m,n),f4); g2=go.copy()
    for x,y,r in zip(R.uniform(0,Lx,170),R.uniform(0,Ly,170),R.gamma(3,.0011,170)+.0008): e=np.hypot(X-x,Y-y)/r+.18*(b-.5); go=np.maximum(go,np.exp(-((e-.93)/.09)**2)*R.uniform(.4,1)); g2=np.maximum(g2,(e<.93)*.35)
    dt=np.abs(Y-.44-.0006*np.sin(X*300)); so=np.zeros((m,n),f4); esq=np.exp(-(dt/.016)**2)      # solda: escama a cada 2,2 mm
    u=((X-.012*0)/.0022); so=np.sqrt(np.clip(1-(dt/.0030)**2,0,1))*(.75+.25*np.sqrt(np.abs(np.cos(u*np.pi)))); gor=ss(.30,.95,.75*N(.30,21,2)+.25*N(.09,22,2))
    cor=mx(A3(.56,.555,.54),A3(.50,.49,.47),es)*(.95+.1*a)[...,None]; cor=mx(cor,A3(.43,.31,.17),esq*ss(.2,.5,b)*.55*(dt>.0055)); cor=mx(cor,A3(.24,.25,.36),np.exp(-((dt-.0075)/.0022)**2)*.5); cor=mx(cor,A3(.60,.59,.57),go*.5); rug=.15+.10*es+.10*c1+.07*c2+.09*gor+.26*go+.08*g2+.10*so; me=np.clip(1-.55*go,0,1); h=.000010*es-.000016*c1-.00001*c2-.00005*fu+.00004*go+.0011*so
    textura('inox',cor,h*3,np.clip(rug,.08,.9),me,px,px,ao=(.004,.003),q=92); return h
def placa(nome,mat,H,esp,raio,extra=None):      # tampo com espessura e quina redonda; y para cima, frente em +Z
    a=np.r_[0,np.linspace(.0004,raio,6),np.linspace(raio+.004,Lx-raio-.004,170),Lx-np.linspace(.0004,raio,6)[::-1],Lx]; b=np.r_[0,np.linspace(.0004,raio,6),np.linspace(raio+.004,Ly-raio-.004,86),Ly-np.linspace(.0004,raio,6)[::-1],Ly]; U,V=np.meshgrid(a,b); hh=cv2.remap(cv2.GaussianBlur(H.astype(f4),(0,0),1.5),(U/px-.5).astype(f4),(V/px-.5).astype(f4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=np.minimum(np.minimum(U,Lx-U),np.minimum(V,Ly-V)); bo=np.where(q<raio,raio-np.sqrt(np.maximum(raio**2-(raio-q)**2,0)),0); Z=hh-bo+(extra(U,V) if extra else 0); I=np.arange(U.size).reshape(U.shape); P=[np.stack([U,Ly-V,Z],-1).reshape(-1,3)]; T=[np.stack([U/Lx,V/Ly],-1).reshape(-1,2)]; F=[np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)]; k=U.size
    for id_ in(I[0,::-1],I[-1],I[:,0],I[::-1,-1]): p=P[0][id_]; p2=p.copy(); p2[:,2]=-esp; P.append(np.concatenate([p,p2])); T.append(np.concatenate([T[0][id_],T[0][id_]+[0,.03]])); s=len(id_); i=np.arange(s-1)+k; F.append(np.stack([i,i+s,i+s+1,i+1],-1)); k+=2*s
    return dict(nome=nome,mat=mat,P=np.concatenate(P),UV=np.concatenate(T),F=np.concatenate(F))
def parafusos():      # cabeça com fenda gasta
    O=[]; b=0; Ps=[];Us=[];Fs=[]; R=np.random.default_rng(8)
    for x,y in((.03,.03),(1.17,.03),(.03,.57),(1.17,.57),(.6,.57)):
        g=R.uniform(0,3.14); r=np.r_[0,np.linspace(.0006,.0052,22),.0056,.0058]; w=np.linspace(0,2*np.pi,97); W,Q=np.meshgrid(w,r); u,v=Q*np.cos(W),Q*np.sin(W); fe=np.abs(-u*math.sin(g)+v*math.cos(g)); go=ss(.00075,.00045,fe-.00025*np.exp(-((np.abs(u*math.cos(g)+v*math.sin(g))-.004)/.0012)**2)); z=.0022*np.sqrt(np.clip(1-(Q/.0062)**2,0,1))-.0011*go+.0003; z=np.where(Q>.0055,0,z); I=np.arange(W.size).reshape(W.shape)+b; Ps.append(np.stack([x+u,y+v,z],-1).reshape(-1,3)); Us.append(np.stack([(x+u)/Lx,1-(y+v)/Ly],-1).reshape(-1,2)); Fs.append(np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)); b+=W.size
    return dict(nome='inox_chapa',mat='inox',P=np.concatenate(Ps),UV=np.concatenate(Us),F=np.concatenate(Fs))
def amassado(U,V): z=0*U; 
if __name__=='__main__':
    fibra(); gltf('madeira_tampo',[placa('madeira_tampo','madeira',madeira(),.03,.005)],{'madeira':{}}); am=lambda U,V:sum(-k*np.exp(-(((U-x)*c+(V-y)*s)/r)**2-((-(U-x)*s+(V-y)*c)/(r*.6))**2) for x,y,r,k,c,s in((.42,.20,.030,.0016,.9,.43),(.88,.28,.050,.0022,.6,-.8),(.70,.12,.014,.0008,1,0)))+.0005*np.sin(U*7)*np.sin(V*9+1); gltf('inox_chapa',[placa('inox_chapa','inox',inox(),.0015,.0012,am),parafusos()],{'inox':{}})
