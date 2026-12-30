# Tijolo de barro com massa espremida, e reboco cru. Panos de 1,20 m que repetem nos dois sentidos. python3 alvenaria.py
from base import *; import scipy.ndimage as nd
L=1.2; n=2048; px=L/n; N=lambda e,s,o=4,g=.55,**k:ruido(n,L,e,s,o,g,**k); g=(np.arange(n)+.5)*px; X,Y=np.meshgrid(g,g)
def areia(m=1024,l=.2):      # grão de areia de verdade: bolinhas de 0,3 a 1,2 mm, para somar por cima de tudo que é massa ou barro
    e=l/m; R=np.random.default_rng(1); h=np.zeros((m,m),f4); cor=np.full((m,m),.5,f4)
    for x,y,r in zip(R.integers(0,m,15000),R.integers(0,m,15000),R.gamma(5,.000075,15000)+.00012):
        k=int(r/e)+1; yy,xx=np.mgrid[-k:k+1,-k:k+1]; d2=(xx*xx+yy*yy)*e*e; b=np.sqrt(np.maximum(r*r-d2,0))*.7; s=np.ix_((y+np.arange(-k,k+1))%m,(x+np.arange(-k,k+1))%m); q=b>h[s]; h[s]=np.where(q,b,h[s]); cor[s]=np.where(q&(b>0),R.beta(2,2),cor[s])
    textura('areia',np.repeat(cor[...,None],3,2),h*.8+.00012*ruido(m,l,.006,3),.9,0,e,e,emenda=True); os.remove(f'{S}/T_areia_orm.jpg')
def amostra(h,passo):      # malha do pano a partir da altura
    m=int(round(L/passo)); a=np.linspace(0,1,m+1); U,V=np.meshgrid(a,a); hh=cv2.copyMakeBorder(cv2.GaussianBlur(cv2.copyMakeBorder(h.astype(f4),8,8,8,8,cv2.BORDER_WRAP),(0,0),1.1)[8:-8,8:-8],2,2,2,2,cv2.BORDER_WRAP); H=cv2.remap(hh,(U*n+1.5).astype(f4),(V*n+1.5).astype(f4),cv2.INTER_LINEAR); I=np.arange(U.size).reshape(U.shape); return dict(P=np.stack([U*L,L-V*L,H],-1).reshape(-1,3),UV=np.stack([U,V],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4))
def tijolo():
    bw,bh,j=.2,.075,.0125; R=np.random.default_rng(4); fi=(Y/bh).astype(int); des=(fi%2)*.1+R.normal(0,.004,16)[fi]; Xs=(X+des)%L; co=(Xs/bw).astype(int)%6; T=R.random((16,6)); u=Xs-(co+.5)*bw; v=Y-(fi+.5)*bh; r2=lambda s,a:R.normal(0,s,(16,6))[fi,co]*a; gi=r2(.010,1); uu=u*np.cos(gi)+v*np.sin(gi)+r2(.0012,1); vv=v*np.cos(gi)-u*np.sin(gi)+r2(.0009,1); a,b,c,d=N(.05,1),N(.012,2),N(.004,3,3),N(.0016,4,2); mu=N(.018,5)
    q=np.hypot(np.maximum(np.abs(uu)-(bw-j)/2+.005,0),np.maximum(np.abs(vv)-(bh-j)/2+.005,0))-.005+np.minimum(np.maximum(np.abs(uu)-(bw-j)/2+.005,np.abs(vv)-(bh-j)/2+.005),0); bo=-q+.0030*(b-.5)+.0014*(c-.5); 
    canto=ss(.62,.80,.5*N(.06,6)+.5*T[fi,co]); bo-=canto*.010*ss(.35,.65,mu)*np.exp(-((bo-.004)/.008)**2)      # quina comida
    tij=ss(-.0004,.0012,bo); ou=r2(.0016,1); h=ou+.0011*r2(1.,1)*uu*8+.0010*(a-.5)*2+.0007*(b-.5)+.00035*(c-.5)-.0045*ss(.006,.0,bo)**2; fu=ss(.88,.96,N(.006,7,3)); h-=.0028*fu*tij; est=np.sin((uu*math.cos(.06)+vv*.06)/.0085*6.283+3*a); h+=.00016*est*ss(.4,.6,N(.09,8))      # furo, risco do corte de arame
    ms=-.0075+.0034*(a-.5)*2+.0016*(b-.5)*2+.0006*(c-.5)*2; esp=ss(.60,.76,N(.045,9,3,ax=1.6))*np.exp(-((bo+.002)/.0055)**2); ms=ms+.0125*esp*(.7+.6*b)      # massa que espremeu para fora
    H=np.maximum(np.where(tij>.5,h,-1),ms); eh=(h>=ms)&(tij>.5); eh=cv2.GaussianBlur(eh.astype(f4),(0,0),.7)
    t=T[fi,co]; ba=mx(A3(.36,.125,.062),A3(.47,.215,.115),t); ba=mx(ba,A3(.20,.070,.045),ss(.82,.95,t)*.8); ba=ba*(.78+.40*a)[...,None]*(.84+.32*c)[...,None]; quei=ss(.60,.85,N(.10,10)+.25*(t-.5)); ba=mx(ba,A3(.105,.055,.045),quei*.55); ba=mx(ba,A3(.52,.42,.32),ss(.92,1.,N(.0040,11,3))*.35); ba=mx(ba,A3(.09,.05,.04),fu*.7); fil=ss(.55,.75,mu)*ss(.012,.001,bo); ba=mx(ba,A3(.46,.43,.38),fil*.75)
    m_=mx(A3(.44,.415,.37),A3(.31,.285,.245),b)*(.82+.32*d)[...,None]; cor=mx(m_,ba,eh); sal=ss(.62,.85,N(.16,12)+.30*(Y/L-.62)*0)*ss(.35,.7,N(.012,13,3)); cor=mx(cor,A3(.72,.70,.67),sal*.55); cor=cor*(1-.35*ss(.0,.006,ss(-.004,-.0085,H)*.006))[...,None]; textura('tijolo',cor,H,np.clip(.86+.08*(c-.5)+.06*sal,0,1),0,px,px,ao=(.010,.007),emenda=True,q=88); return H
def reboco():      # desempenado com colher, sem tinta
    a,b,c,d=N(.22,21),N(.035,22),N(.008,23,3),N(.0022,24,2); R=np.random.default_rng(12); h=.0042*(a-.5)+.0012*(b-.5)+.0004*(c-.5); lus=np.zeros((n,n),f4)
    for _ in range(34):      # passada em arco: degrau de um lado, alisado do outro
        cx,cy,ra,a0,da,lar=R.uniform(-.2,1.4),R.uniform(-.2,1.4),R.uniform(.18,.55),R.uniform(0,6.28),R.uniform(.5,1.3),R.uniform(.05,.13)
        for i in(-1,0,1):
            for k in(-1,0,1):
                dx,dy=X-cx-i*L,Y-cy-k*L; rr=np.hypot(dx,dy)-ra; an=(np.arctan2(dy,dx)-a0)%6.283; f=ss(0,.12,an)*ss(da,da-.12,an)
                if not f.any(): continue
                h+=f*(.0009*np.exp(-((rr-lar/2)/.0016)**2)-.0004*np.exp(-((rr-lar/2+.004)/.003)**2)); lus=np.maximum(lus,f*ss(lar/2,lar/2-.02,np.abs(rr))*R.uniform(.3,1))
    ri=np.zeros((n,n),np.uint8); [curva((lambda x,y,g_,l:np.stack([x+np.linspace(0,l,8)*math.cos(g_),y+np.linspace(0,l,8)*math.sin(g_)],1))(R.random(),R.random(),R.uniform(0,6.28),R.uniform(.02,.16)),n,im=ri,w=int(R.integers(1,3))) for _ in range(46)]; ri=cv2.GaussianBlur((ri>0).astype(f4),(0,0),.8); h-=.0006*ri      # grão arrastado
    po=np.zeros((n,n),f4)
    for x,y,r in zip(R.integers(0,n,190),R.integers(0,n,190),R.gamma(1.6,.0010,190)+.0006): k=int(r*1.7/px)+2; yy,xx=np.mgrid[-k:k+1,-k:k+1]; s=np.ix_((y+np.arange(-k,k+1))%n,(x+np.arange(-k,k+1))%n); po[s]=np.maximum(po[s],ss(1.15,.75,np.hypot(xx*R.uniform(.7,1),yy)*px/r+1.1*(c[s]-.5)+.6*(b[s]-.5)))
    h-=.0030*po; tr=np.zeros((n,n),np.uint8)
    for k in range(5): x,y,g_=R.random(),R.random(),R.uniform(0,6.28); q=np.linspace(0,1,120); o=nd.gaussian_filter1d(R.normal(0,1,120).cumsum(),2)*.0016; o-=o[0]; curva(np.stack([x+q*.3*math.cos(g_)-o*math.sin(g_),y+q*.3*math.sin(g_)+o*math.cos(g_)],1),n,im=tr)
    dt=perto(tr,px,.01); fr=ss(.0011,.0002,dt); h-=.0012*fr; cor=mx(A3(.42,.395,.35),A3(.30,.275,.235),ss(.25,.75,.6*a+.4*b))*(.86+.24*d)[...,None]; cor=mx(cor,cor*.86,lus*.5); um=ss(.60,.72,N(.35,31)); cor=mx(cor,cor*A3(.62,.60,.57),um*.75); bd=np.exp(-((um-.35)/.22)**2)*ss(.3,.6,c); cor=mx(cor,A3(.74,.72,.69),bd*.75); cor=mx(cor,A3(.09,.08,.068),np.clip(po*.55+fr*.9,0,1)); textura('reboco_cru',cor,h,np.clip(.90-.16*lus-.05*um+.05*bd,0,1),0,px,px,ao=(.008,.004),emenda=True,q=88); return h
if __name__=='__main__': areia(); gltf('tijolo_pano',[dict(nome='tijolo_pano',mat='tijolo',**amostra(tijolo(),.0042))],{'tijolo':{}}); gltf('reboco_pano',[dict(nome='reboco_pano',mat='reboco_cru',**amostra(reboco(),.008))],{'reboco_cru':{}})
