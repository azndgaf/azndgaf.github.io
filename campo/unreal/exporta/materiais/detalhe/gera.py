# Detalhes de perto: pneu, porta de aço, mão, gota e casca de fruta. python3 gera.py ../../../../letreiros/fonte ../../../../carros/texturas SAIDA [so,estes]
# Trabalha em 2048 e entrega em 1024. Desenho em código; ferrugem: foto CC0 do ambientCG. Normal OpenGL.
import sys,os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','gera.py')).read().split("if quer('asfalto_velho')")[0])
C=J; ii=lambda a,w,h:cv2.resize(a.astype(f4),(w,h),interpolation=cv2.INTER_AREA); u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8); BG=(1024,1024)
def jpg(n,a,q=88): cv2.imwrite(f'{S}/{n}.jpg',a[...,::-1] if a.ndim==3 else a,[cv2.IMWRITE_JPEG_QUALITY,q]+([cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444] if n[0]=='M' else []))
def bor(a,k): p=int(k*4)+2; return cv2.GaussianBlur(np.pad(a.astype(f4),p,mode='wrap'),(0,0),k)[p:-p,p:-p]
def sai(n,c,h,r,met,ao=(.0015,.0015),out=BG,metal=0):      # met = (largura, altura) em metros; ao = (raio, fundura) em metros
    H,W=h.shape; h=h.astype(f4); px,py=met[0]/W,met[1]/H; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2/px; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2/py; g=np.stack([ii(-gx,*out),ii(gy,*out),np.ones(out[::-1],f4)],-1); g/=np.linalg.norm(g,axis=-1,keepdims=True)
    a=np.clip(1-np.maximum(bor(h,max(2,ao[0]/px))-h,0)/ao[1],.25,1); lo,hi=np.percentile(h,.1),np.percentile(h,99.9); o=lambda x:ii(x*np.ones((H,W),f4),*out)
    jpg(f'T_{n}_cor',u8(ii(np.clip(c,.002,.95),*out)**(1/2.2))); jpg(f'T_{n}_normal',u8(g*.5+.5),90); jpg(f'T_{n}_orm',u8(np.stack([o(a),o(np.clip(r,.03,1)),o(metal)],-1)),85); jpg(f'T_{n}_altura',u8(o((h-lo)/(hi-lo))),92); print(f'{n}: {met} m, {out}, albedo {c.mean():.3f}, rug {np.mean(r):.2f}, altura {1000*(hi-lo):.2f} mm',flush=True)
def bolas(t,lista,sd,folga=1.,forma=0):      # círculos sorteados que não se encostam; devolve (R² - d²)/R² no dono e o dono
    r=np.random.default_rng(sd); N=t.N; oc=np.zeros((N,N),bool); q=np.full((N,N),-1.,f4); I=np.full((N,N),-1,np.int32); k=0
    for R,n in lista:
        for x,y,z in r.random((n,3)):
            Rk=R*(.8+.4*z)*N; w=int(Rk*1.3)+2; ix=np.arange(int(x*N)-w,int(x*N)+w+1); iy=np.arange(int(y*N)-w,int(y*N)+w+1); s=np.ix_(iy%N,ix%N); dx=ix[None]-x*N; dy=iy[:,None]-y*N; d2=dx*dx+dy*dy
            if forma: an=np.arctan2(dy,dx); d2=d2*(1+forma*(np.sin(2*an+z*6)+.6*np.sin(3*an+z*17)))**2
            m=d2<Rk*Rk
            if (oc[s]&(d2<(Rk*folga)**2)).any(): continue
            v=1-d2/(Rk*Rk); M=v>q[s]; q[s]=np.where(M,v,q[s]); I[s]=np.where(M&m,k,I[s]); oc[s]|=m; k+=1
    return np.maximum(q,0),I,k
def lin(t,A,sd,ani): a=t.ru(*A,sd); return a if ani==1 else cv2.resize(a[:max(8,a.shape[0]//ani)] ,(t.N,t.N))
def fibra(t,n,sd,ond=.004,lon=(1,3)):      # riscos ao longo do V, emendando dos dois lados
    r=np.random.default_rng(sd); L=np.fft.irfft(np.fft.rfft(r.standard_normal(t.N))*np.exp(-(np.fft.rfftfreq(t.N)*t.N/n-1)**2*2)).astype(f4); L/=L.std(); x=((t.x+ond*t.ru(*lon,sd+1))%1)*t.N; i=x.astype(int); f=x-i; return L[i%t.N]*(1-f)+L[(i+1)%t.N]*f
A3=lambda *c:np.array(c,f4)
# ------------------------------------------------ PNEU: banda. 1 ladrilho = 1/16 da volta (12,4 cm) x a faixa toda da banda (12,9 cm)
if quer('pneu_banda'):
    t=T(2048,.1267); W,Hh=.1245,.129; x=t.x*W; y=(.5-t.y)*Hh; P=.0078; sul=lambda d,l:sm(l/2+.0007,l/2-.0005,np.abs(d)); r=np.random.default_rng(301)
    zz=lambda f,a:a*(np.abs(((x*f)%1)-.5)*4-1); C_=np.zeros_like(x); 
    for c,l in((-.0385,.0086),(-.0110,.0080),(.0110,.0080),(.0385,.0086)): C_=np.maximum(C_,sul(y-c-zz(5/W,.0007)*(abs(c)<.02),l))
    def corte(y0,y1,n,ang,l,fa,cur=0,prof=1.):
        q=(y-y0)/(y1-y0); a=(x+ang*(y-y0)+cur*np.sin(np.clip(q,0,1)*3.1416)+fa)/W*n; j=np.floor(a+.5); v=np.array([0,.10,-.07,.05,-.09],f4)[(j%5).astype(int)]; d=(a-j+v*0)*W/n; return sul(d,l)*sm(y0-.0004,y0+.0004,y)*sm(y1+.0004,y1-.0004,y)*prof
    L_=np.zeros_like(x)
    for q in(-1,1):
        a,b=sorted((q*.0385,q*.066)); C_=np.maximum(C_,corte(a,b,5,.30*q,.0042,0,.002,.86)); C_=np.maximum(C_,corte(a,b,5,.30*q,.0016,W/10,.002,.55)); [L_.__iadd__(corte(a+.002,b-.002,5,.30*q,.0008,W/20*k,.0014)*.8) for k in(1,3)]
        a,b=sorted((q*.0148,q*.0380)); C_=np.maximum(C_,corte(a,b,5,-.75*q,.0030,.006*q,.001,.80)); [L_.__iadd__(corte(a+.0025,b-.0025,5,-.75*q,.0008,.006*q+W/20*k,.001)*.8) for k in(1,2,3)]
    for k in range(10): L_+=corte(-.0070,.0070,10,.5,.0007,.004)*.08
    L_=np.clip(L_,0,1); F=np.clip(C_,0,1); chan=.0009*np.clip(bor(np.clip(F,0,1),9)*2-.05,0,1)*(1-F); h=-P*F-np.maximum(L_*(1-F),0)*P*.55-chan
    twi=np.maximum(0,sm(.0050,.0040,np.abs(x-W*.31)))*(F>.5)*(np.abs(np.abs(y)-.0110)<.0055); h=np.maximum(h,-P+.0016*twi-(1-(F>.5))*0) if False else np.where(twi>0,np.maximum(h,-P*(1-.21*twi)),h)
    pel=np.zeros_like(x); med=np.zeros_like(x)      # pelinho do molde: fio de 0,7 mm, 4 a 9 mm, tombado; mais o toquinho dos que já quebraram
    for k in range(34):
        X,Y=r.random(2)*2048; an=r.normal(1.2,.7); l=r.uniform(4,9)/1000/W*2048; pts=[(X+l*s*np.cos(an+.5*s),Y+l*s*np.sin(an+.5*s)) for s in np.linspace(0,1,9)]
        if r.random()<.35: pts=pts[:2]
        for ox in(-2048,0,2048):
            for a,b in zip(pts,pts[1:]): cv2.line(pel,(int(a[0]+ox),int(a[1])),(int(b[0]+ox),int(b[1])),1.,9,cv2.LINE_AA)
    pel=np.sqrt(np.clip(bor(pel,2.2),0,1))*(1-F); gr=t.ru(300,900,302); mo=t.ru(20,80,303); risco=(np.abs(((x+y*.2)/.0011)%1-.5)*2-.5)*sm(.044,.047,np.abs(y))*(1-F)      # riscadinho do molde no ombro
    fundo=np.clip(-h/P,0,1); h=h+.000022*gr+.00004*mo+.00012*risco+.00075*pel; gasto=t.ru(2,6,304)
    c=A3(.0215,.0210,.0212)*(1+.10*gr+.10*mo)[...,None]; po=np.clip(.35+.3*t.ru(4,16,305),0,1)*fundo; c=mi(c,A3(.062,.054,.044),po*.55); c*=(1+.35*pel)[...,None]; rg=.62+.05*gr+.05*mo+.18*fundo-.10*pel; sai('pneu_banda',c,h,rg,(W,Hh),(.003,.006))
    # uso: R gasto (faixa lisa do meio, só nos topos), G pedrinha presa no sulco, B poeira
    q,I,k=bolas(t,[(.026,14),(.019,40),(.013,120)],306,1.1,.13); u=r.random(k+1).astype(f4); dentro=np.zeros(k+1,f4); m=I>=0; cont=np.bincount(I[m],minlength=k+1); so=np.bincount(I[m],weights=(F[m]>.6),minlength=k+1); dentro=((so/np.maximum(cont,1))>.62)&(u<.55); ped=np.sqrt(q)*dentro[I]*m
    borda=sm(.0,.5,1-bor(F,14)); ga=np.clip(sm(.062,.030,np.abs(y))*.85+.18*gasto,0,1)*(1-fundo)*(.6+.4*borda); pp=np.clip(fundo*.9+.22*np.clip(t.ru(6,30,307),0,2),0,1); jpg('M_pneu_uso',u8(np.stack([ii(ga,*BG),ii(ped,*BG),ii(pp,*BG)],-1)),90)
# ------------------------------------------------ PNEU: lateral. O desenho do pneu.py que já existe, agora com altura e em meia volta que repete
if quer('pneu_lateral'):
    P0=os.path.abspath(f'{C}/gera'); aqui=os.getcwd(); S=os.path.abspath(S); os.chdir(P0); sys.path.insert(0,P0); arg=sys.argv; sys.argv=['x']; src=open('pneu.py').read()
    a,b=src.index('    for k,t in enumerate(miud)'),src.index("    for k in (.23,.73)"); src=src[:a]+"    for q in (0,.5):\n        dd=ImageDraw.Draw(I); cx,cy=(.23+q)*w,h-O*.455*mmy; aa=13*mmx; bb_=1.2*mmy; dd.polygon([(cx-aa,cy-bb_*.55),(cx+aa*.5,cy-bb_*.55),(cx+aa*.5,cy-bb_*1.7),(cx+aa,cy),(cx+aa*.5,cy+bb_*1.7),(cx+aa*.5,cy+bb_*.55),(cx-aa,cy+bb_*.55)],fill=255)\n    for q in (0,.5): [arco(I,miud[k],p+q,O*.235,2.5 if k!=3 else 3.2,'m',1.05,val=230,esp=.4) for k,p in ((0,.075),(3,.185),(4,.40))]\n"+src[b:]
    src=src.replace("N=normal(Hs,m); N=np","globals().__setitem__('GUARDA',(Hs,am_:=amac)); N=normal(Hs,m); N=np",1) if False else src.replace("ny=lambda a:cv2.resize(np.asarray(a,np.float32)","globals().update(HS=Hs,AM=amac); ny=lambda a:cv2.resize(np.asarray(a,np.float32)",1)
    pega={}; G={'__name__':'pn'}; exec(compile(src,'pneu','exec'),G); G['salva']=lambda nome,m,**k:pega.update(k,m=m)
    for n,md,ix,ta,om,cg in(('185_60_r15','185/60 R15','84H',.195,107,500),('175_70_r13','175/70 R13','82T',.170,117,475)):
        G['lateral']('x','MARIMBONDO','Cidade 6' if '185' in n else 'Cidade 4',md,ix,ta,om,0,'comum',cg); H=G['HS'].astype(f4); H=cv2.resize(H,(4096,1024),interpolation=cv2.INTER_AREA)
        def meia(a): a=a.astype(f4); w=a.shape[1]; k=w//2; o=a[:,:k].copy(); f=w//25; g=np.linspace(0,1,f,dtype=f4); g=g[None,:] if a.ndim==2 else g[None,:,None]; o[:,-f:]=o[:,-f:]*(1-g)+a[:,-f:]*g; return o
        h=meia(H)*1.5; per,alt=pega['m']; met=(per/2,alt); t=T(2048,per/2); fr=lambda a:cv2.resize(a,(2048,1024),interpolation=cv2.INTER_AREA); med=fr(t.ru(30,120,311)); y=(1-(np.arange(1024)+.5)/1024)[:,None]*np.ones((1,2048),f4)
        e,i,_=t.vor(150,1.,312,(.004*t.ru(10,60,313),.004*t.ru(10,60,314))); rac=fr((1-sm(.0002,.0007,e)))*sm(.3,1.4,fr(t.ru(3,10,315)))*sm(.45,.7,y); h=h-rac*.00022      # ressecado: microtrinca no alto do flanco
        c=meia(pega['cor'])*1.; c=cv2.resize(c,(2048,1024),interpolation=cv2.INTER_CUBIC); am=meia(cv2.resize(G['AM'],(4096,1024),interpolation=cv2.INTER_AREA)); c=c*(1-.5*rac)[...,None]; frg=sm(.22,.0,y)*np.clip(.6+.4*med,0,1); c=mi(c,A3(.040,.022,.012),frg*.5); c=mi(c,A3(.085,.076,.064),np.clip(.18+.12*med,0,1)*(1-am*.7))
        sai(f'pneu_lateral_{n}',c,h,.60+.05*med-.14*am+.12*frg,met,(.003,.003),(2048,512))
    os.chdir(aqui); sys.argv=arg
# ------------------------------------------------ PORTA DE ENROLAR: 4 lâminas de 9 cm. Tinta neutra: a cor vem do Vertex Color
perf=lambda p:.0135*np.clip(np.sin(np.pi*np.clip((p-.07)/.90,0,1)),0,1)**.62-.0065*sm(.035,.012,np.abs(p-.035))+.0022*sm(.030,.010,np.abs(p-.975))
if quer('porta_lamina'):
    t=T(2048,.36); p=(t.y*4)%1; j=np.floor(t.y*4).astype(int); r=np.random.default_rng(320); dv=(r.random(4)-.5).astype(f4)[j]; o=t.ru(1,3,321); h=perf(p)+.0003*o+.00045*dv; cas=t.ru(90,260,322); gota=t.ru(2,9,323); esc=np.clip(t.ru(8,30,324)-1.1,0,2); h+=.000030*cas+.00005*fibra(t,60,325)*0
    for q in(.18,.52,.80): h+=.0009*sm(.0035,.0012,np.hypot((t.x-q)*.36,(p-.90)*.09))*(j%2==0)      # rebite
    rs=np.zeros_like(h); [cv2.line(rs,(int(a*2048),int(b*2048)),(int((a+l*np.cos(g))*2048),int((b+l*np.sin(g))*2048)),float(z),2,cv2.LINE_AA) for a,b,l,g,z in np.stack([r.random(90),r.random(90),.01+.06*r.random(90)**2,r.normal(0,.9,90),r.random(90)],-1)]; h-=rs*.00007
    suj=np.clip(sm(.16,.03,p)+sm(.90,1.,p)*.6,0,1); c=A3(.60,.60,.59)*(1+.03*cas+.05*o+.05*dv)[...,None]; c=mi(c,A3(.20,.175,.145),np.clip(suj*(.55+.2*gota),0,.9)); c=mi(c,A3(.72,.72,.70),rs*.35); topo=sm(.3,.55,p)*sm(.85,.6,p); sai('porta_lamina',c,h,.46+.07*gota+.05*cas+.25*suj-.08*topo+.10*esc,(.36,.36),(.008,.012))
if quer('porta_mascaras'):
    t=T(2048,.72); p=(t.y*8)%1; r=np.random.default_rng(331); n1=t.ru(10,50,332); n2=t.ru(60,300,333); gr=t.ru(2,5,334); aresta=np.maximum(sm(.80,.97,p),sm(.12,.03,p)*.8); crista=sm(.25,.5,p)*sm(.75,.5,p); la=n1*.55+.22*n2+.75*gr+1.15*aresta+.35*crista; lasca=sm(1.22,1.78,la); nuc=sm(1.72,2.35,la+.12*n2); fe=np.clip(nuc*1.1,0,1)
    f=ii(fe,1024,1024); es=np.zeros_like(f); ac=np.zeros(1024,f4); vx=np.clip(np.roll(ii(fibra(t,180,335,0.0),1024,1024)[0],0)*.35+.55,0,1)
    for v in range(3):
        for l in range(1024): ac=np.maximum(ac*.9935,f[l]*vx); es[l]=np.maximum(es[l],ac)
    es=bor(es,1.)*(1-f*.5); jpg('M_porta_perto',u8(np.stack([ii(lasca,*BG),f,es],-1)),90)
    g=T(1024,2.4); am=np.full((1024,1024),.5,f4)
    for k in range(26):
        x,y,z=r.random(3); R=.03+.11*z; dx=np.abs(g.x-x); dx=np.minimum(dx,1-dx)*2.4; dy=np.abs(g.y-y); dy=np.minimum(dy,1-dy)*2.4; d=np.hypot(dx*(.7+.6*r.random()),dy)/R; am-=(.10+.32*r.random()**2)*np.exp(-d**2*1.6)*(1+.3*np.cos(d*3.)) 
    am+=.035*g.ru(3,9,336); ec=np.zeros((1024,1024),f4); vi=(fibra(g,120,337,.004)>.9); s=np.zeros(1024,f4); 
    fz=np.clip(fibra(g,70,338,.006)*.5+.2,0,1)*np.clip(.5+.5*g.ru(1,4,339),0,1); jpg('M_porta_grande',u8(np.stack([am,np.clip(.5+.22*g.ru(2,6,340),0,1),fz],-1)),90)
if quer('ferrugem'):
    t=T(2048,.30); a=cv2.imread(f'{C}/fonte/ferrugem_006_cor.webp').astype(f4)[...,::-1]/255; a=np.clip(cv2.resize(a,(2048,2048),interpolation=cv2.INTER_CUBIC),0,1)**2.2; l=a.mean(-1); l=l/bor(l,200); m=t.ru(8,40,351); e,i,r=t.vor(70,1.,352,(.01*t.ru(5,30,353),.01*t.ru(5,30,354))); pl=r.random(4900).astype(f4)[i]; cas=sm(.0002,.0012,e)*(pl>.62)
    c=np.clip(a*(.75+.35*l)[...,None],0,1); c=mi(c,A3(.045,.020,.012),sm(.4,1.6,m)*.7); c=mi(c,A3(.30,.115,.030),sm(.5,1.6,-m)*.55); h=.00035*(l-1)+.0005*cas+.00018*t.ru(60,300,355)+.0003*m; sai('ferrugem',c,h,.84+.05*m*.5-.10*cas,(.30,.30),(.002,.0015))
if quer('metal_mao'):      # latão ou inox: riscadinho cruzado de mão, anel e chave. Cor neutra
    t=T(2048,.10); r=np.random.default_rng(361); R=np.zeros_like(t.x); R2=R.copy()
    for k in range(5200): x,y=r.random(2)*2048; g=r.normal(0,.35) if r.random()<.7 else r.random()*3.14; l=20+260*r.random()**2; z=float(.15+.85*r.random()**3); [cv2.line(R,(int(x+a),int(y+b)),(int(x+a+l*np.cos(g)),int(y+b+l*np.sin(g))),z,1,cv2.LINE_AA) for a in(-2048,0) for b in(-2048,0)]
    for k in range(70): x,y=r.random(2)*1700+100; g=r.random()*3.14; l=60+200*r.random(); cv2.line(R2,(int(x),int(y)),(int(x+l*np.cos(g)),int(y+l*np.sin(g))),1.,4,cv2.LINE_AA)
    pt=sm(1.9,2.5,t.ru(60,200,362)); n=t.ru(5,25,363); h=-.000010*R-.00005*bor(R2,1.)-.00006*pt+.00002*n; c=A3(.62,.60,.56)*(1-.05*R-.10*R2+.03*n)[...,None]; c=mi(c,A3(.10,.075,.05),pt*.7); sai('metal_mao',c,h,.24+.10*R+.12*R2+.05*n+.35*pt,(.10,.10),(.001,.0003),metal=1-.6*pt)
    v=np.hypot((t.x-.5)*1.35,(t.y-.5)); w=.05*t.ru(3,12,364); po=sm(.46,.20,v+w); su=np.clip(sm(.22,.42,v+w)*(.55+.35*t.ru(6,30,365)),0,1); az=sm(1.0,1.9,t.ru(10,60,366)+1.2*sm(.3,.6,v)); jpg('M_mao',u8(np.stack([ii(po,512,512),ii(su,512,512),ii(az,512,512)],-1)),90)
if quer('gotas'):      # gota parada: serve a porta, fruta, lataria, vidro. R altura da gota, G tamanho sorteado, B gota miúda
    t=T(2048,.10); q,I,k=bolas(t,[(.034,26),(.024,70),(.016,220),(.010,700),(.006,2200)],371,1.12,.07); mi_,I2,_=bolas(t,[(.0032,5000),(.0020,16000)],372,1.05); mi_=mi_*(q<=0); rr=np.random.default_rng(373).random(k+1).astype(f4); R=np.sqrt(np.maximum(q,0)); h=.0016*(R**1.0)*(.55+.45*rr[I])*(q>0)+.00035*np.sqrt(mi_); 
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2/(.1/2048); gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2/(.1/2048); g=np.stack([ii(-gx,*BG),ii(gy,*BG),np.ones(BG,f4)],-1); g/=np.linalg.norm(g,axis=-1,keepdims=True); jpg('T_gotas_normal',u8(g*.5+.5),90); jpg('M_gotas',u8(np.stack([ii(sm(.0,.10,q)*(.4+.6*R),*BG),ii(rr[I]*(q>0),*BG),ii(np.sqrt(mi_),*BG)],-1)),90)
# ------------------------------------------------ CASCAS
def poros(t,g,sd,R):      # furinhos em rede solta: 1 no centro do poro
    r=np.random.default_rng(sd); P=((np.stack(np.meshgrid(np.arange(g),np.arange(g)),-1).reshape(-1,2)+.5+(r.random((g*g,2))-.5)*.85)/g); Q=np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); m=(Q>-.1).all(1)&(Q<1.1).all(1); ix=np.where(m)[0]%len(P); tr=cKDTree(Q[m]); d,i=tr.query(np.stack([t.x,t.y],-1).reshape(-1,2),workers=-1); i=ix[i].reshape(t.x.shape); z=r.random((g*g,2)).astype(f4)[i]; d=d.reshape(t.x.shape).astype(f4)*t.m; return sm(1.,0,d/(R*(.55+.75*z[...,0]))),z[...,1],i
def pinta(t,lista,sd,forma=.2): q,I,k=bolas(t,lista,sd,1.,forma); z=np.random.default_rng(sd+1).random(k+1).astype(f4); return sm(0,.45,q),z[I]
if quer('laranja'):
    t=T(2048,.07); p,z,_=poros(t,48,401,.00072); b,_,_=poros(t,30,402,.0016); m=t.ru(2,7,403); f=t.ru(100,400,404); h=-.00030*p+.00016*b+.00012*m+.000012*f; c=A3(.80,.255,.012)*(1+.05*m+.03*f)[...,None]; c=mi(c,A3(.86,.36,.030),b*.35); c=mi(c,A3(.52,.125,.004),p*.55); s,q=pinta(t,[(.012,5),(.006,22),(.003,60)],405); s*=(q<.55); c=mi(c,A3(.30,.13,.035),s*.65); sai('casca_laranja',c,h,.34+.24*p+.04*m+.28*s,(.07,.07),(.0008,.0005))
if quer('limao'):
    t=T(2048,.05); p,z,_=poros(t,52,411,.00046); m=t.ru(1,4,413); f=t.ru(100,400,414); h=-.00015*p+.00012*t.ru(8,22,415)+.000008*f; c=A3(.115,.250,.018)*(1+.06*f)[...,None]; c=mi(c,A3(.36,.42,.035),np.clip(.18+.24*m,0,.75)); c=mi(c,A3(.20,.34,.040),p*.35); s,q=pinta(t,[(.016,4),(.007,16)],416,.3); s*=(q<.6); c=mi(c,A3(.26,.20,.080),s*.7); sai('casca_limao',c,h,.27+.16*p+.03*m+.35*s,(.05,.05),(.0007,.0003))
if quer('banana'):
    t=T(2048,.10); f=fibra(t,150,421,.003); g=fibra(t,40,422,.004); m=t.ru(2,8,423); h=.00006*f+.00012*g+.00008*m; c=A3(.80,.50,.035)*(1+.035*f+.04*m)[...,None]; r=np.random.default_rng(424); s,q=pinta(t,[(.030,2),(.018,7),(.010,26),(.006,80),(.003,260)],425,.22); s*=(q<.8); ha=np.clip(bor(s,10)*1.3,0,1); c=mi(c,A3(.52,.25,.018),ha*.55); c=mi(c,A3(.085,.036,.012),s*(.70+.25*q)); rk=np.zeros_like(h)
    for k in range(26): x,y=r.random(2)*2048; l=60+500*r.random()**2; an=1.57+r.normal(0,.12) if r.random()<.7 else r.random()*3; a=(x,y); [None for _ in(0,)]; pts=np.array([[x+l*q*np.cos(an)+6*np.sin(q*9+k),y+l*q*np.sin(an)] for q in np.linspace(0,1,12)]); [cv2.polylines(rk,[(pts+[ox,oy]).astype(np.int32)],False,1.,int(1+3*r.random()**2)+1,cv2.LINE_AA) for ox in(-2048,0) for oy in(-2048,0)]
    rk=bor(rk,.8); c=mi(c,A3(.20,.095,.025),rk*.75); h-=.00010*s+.00012*rk; sai('casca_banana',c,h,.44+.04*f+.05*m+.16*s+.15*rk,(.10,.10),(.002,.0005))
if quer('maca'):
    t=T(2048,.08); f=fibra(t,90,431,.006); g=fibra(t,22,432,.012); m=t.ru(2,5,433); v=np.clip(.62+.20*f+.24*g+.16*m,0,1); c=mi(np.ones((2048,2048,3),f4)*A3(.70,.42,.085),A3(.42,.022,.016),v); c*=(1+.05*t.ru(60,240,434))[...,None]; s,q=pinta(t,[(.0052,150),(.0034,900)],435,.05); c=mi(c,A3(.78,.55,.24),s*.75); s2,q2=pinta(t,[(.02,3),(.009,8)],436,.3); s2*=(q2<.6); c=mi(c,A3(.24,.13,.055),s2*.7); h=.00005*s-.00010*s2+.00010*m+.00002*f; sai('casca_maca',c,h,.21+.03*g+.16*s+.32*s2+.04*np.clip(m,0,2),(.08,.08),(.0015,.0004))
if quer('mamao'):
    t=T(2048,.14); m=t.ru(1,4,441); m2=t.ru(5,18,442); f=t.ru(120,420,443); c=mi(np.ones((2048,2048,3),f4)*A3(.76,.36,.030),A3(.26,.30,.045),np.clip(sm(.1,1.3,m+.3*m2)*.85,0,1)); c*=(1+.04*f)[...,None]; s,q=pinta(t,[(.0045,300),(.0028,900)],444,.08); c=mi(c,A3(.80,.58,.16),s*.5); s2,q2=pinta(t,[(.030,3),(.016,9),(.008,30)],445,.25); s2*=(q2<.7); c=mi(c,A3(.17,.085,.030),s2*.75); e=np.clip(fibra(t,18,446,.02)-1.7,0,1)*sm(.2,.9,t.ru(1,3,447)); c=mi(c,A3(.62,.56,.42),e*.5); h=.00030*m2+.00004*s-.00055*s2+.00002*f; sai('casca_mamao',c,h,.36+.05*m2+.12*s+.28*s2+.2*e,(.14,.14),(.004,.0010))
if quer('melancia'):      # U = 1/4 da volta (4 listras), V = de um polo ao outro
    t=T(2048,.18); H_=.36; w=.030*t.ru(2,8,451)+.022*t.ru(8,40,452)+.010*t.ru(40,160,453); a=((t.x*4+w*4*.55)%1); larg=.21+.05*t.ru(1,4,454); d=np.abs(a-.5); li=sm(larg+.05,larg-.05,d+.16*w*4*.3); den=np.clip(t.ru(20,90,455)*.5+t.ru(6,20,456)*.4,-2,2); c=mi(np.ones((2048,2048,3),f4)*A3(.200,.300,.085),A3(.018,.060,.014),li*np.clip(.92+.10*den,0,1)); vei=sm(.9,1.5,t.ru(24,100,457)); c=mi(c,A3(.045,.115,.024),vei*(1-li)*.65); c=mi(c,A3(.045,.115,.030),sm(1.0,1.6,-den)*li*.6); f=t.ru(90,300,458); c*=(1+.05*f)[...,None]
    s,q=pinta(t,[(.022,3),(.010,14),(.005,40)],459,.35); s*=(q<.6); c=mi(c,A3(.30,.25,.13),s*.65); h=.00035*t.ru(4,14,460)+.00010*li+.00002*f-.00015*s; sai('casca_melancia',c,h,.33+.04*f+.05*den*.5+.30*s,(.18,H_),(.006,.0012))
if quer('abacaxi'):      # 4 x 4 olhos em rede de colmeia
    t=T(2048,.10); g=4; r=np.random.default_rng(471); P=np.array([((i+.5*(j%2))/g,(j+.5)/g) for j in range(g) for i in range(g)]); P=P+r.normal(0,.006,P.shape); Q=np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); tr=cKDTree(Q*[1,1.0]); d,i=tr.query(np.stack([t.x+.006*t.ru(6,20,472),t.y+.006*t.ru(6,20,473)],-1).reshape(-1,2),k=2,workers=-1); l=np.linalg.norm(Q[i[:,0]]-Q[i[:,1]],axis=1); e=((d[:,1]**2-d[:,0]**2)/(2*l)).reshape(2048,2048).astype(f4)*.10; o=i[:,0].reshape(2048,2048); dx=(t.x-Q[o][...,0])*.10; dy=(t.y-Q[o][...,1])*.10; z=r.random((16,3)).astype(f4)[o%16]
    dome=sm(0,.0085,e); n=t.ru(20,80,474); f=t.ru(100,400,475); by=dy-.0015; asa=sm(.0085,.0070,np.hypot(dx*(1.05+.0*by),np.minimum(by,0)*1.0+np.maximum(by,0)*1.6)-.0002*n)*sm(-.0100,-.0085,by); pon=sm(.0016,.0002,np.abs(dx))*sm(.004,-.0085,by)*sm(-.0125,-.0095,by); rug_=np.sin(np.arctan2(dy,dx+1e-9)*26+n)*sm(.001,.006,np.hypot(dx,dy))
    h=.0052*dome**.8+.0012*asa*sm(.004,-.007,by)+.0022*pon+.00022*rug_*dome+.0002*n; ver=np.clip(.30+.5*z[...,0]+.15*n,0,1); c=mi(np.ones((2048,2048,3),f4)*A3(.44,.215,.030),A3(.135,.150,.035),ver); c=mi(c,A3(.045,.026,.014),sm(.0024,.0,e)*.9); c=mi(c,A3(.27,.150,.055),asa*(.30+.20*n)); c=mi(c,A3(.10,.052,.022),pon*.8); c*=(1+.10*rug_*dome+.07*f)[...,None]; sai('casca_abacaxi',c,h,.52+.05*n+.16*asa+.15*(1-dome),(.10,.10),(.004,.005))
if quer('tomate'):
    t=T(2048,.08); f=fibra(t,60,481,.01); m=t.ru(1,4,482); s,q=pinta(t,[(.0030,500),(.0020,2600)],483,.03); c=A3(.62,.030,.012)*(1+.05*f+.03*m)[...,None]; c=mi(c,A3(.70,.155,.020),np.clip(.10+.16*m,0,.6)); c=mi(c,A3(.80,.26,.050),s*.45); s2,q2=pinta(t,[(.022,2),(.010,7)],484,.3); s2*=(q2<.6); c=mi(c,A3(.30,.14,.055),s2*.6); h=.00012*t.ru(3,10,485)+.000015*s+.00001*f-.00012*s2; sai('casca_tomate',c,h,.15+.03*np.clip(m,0,2)+.05*s+.30*s2,(.08,.08),(.002,.0005))
if quer('fruta_uso'):      # R batida, G murcho (ruga, é altura), B cera embaçada e pó
    t=T(2048,.12); b,q=pinta(t,[(.085,2),(.055,4),(.030,9),(.014,20)],491,.24); b=bor(b*(.45+.55*q),6); w=.02*t.ru(3,10,492); e,i,_=t.vor(16,1.,493,(w,.03*t.ru(3,10,494))); e2,_,_=t.vor(34,1.,495,(w,w)); ru_=1-.65*np.exp(-(e/.0011)**2)-.35*np.exp(-(e2/.0007)**2); ru_=bor(ru_,3); pz=np.clip(.45+.28*t.ru(3,14,496)+.12*t.ru(40,160,497),0,1); jpg('M_fruta_uso',u8(np.stack([ii(b,*BG),ii(ru_,*BG),ii(pz,*BG)],-1)),90)
