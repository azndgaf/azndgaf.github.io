"""Pneus: banda de rodagem (3 desenhos) e lateral (4 medidas, 3 marcas inventadas), novo e gasto.
Banda: u = volta inteira, v = largura. Os 4 sulcos do 'comum' e do 'esportivo' caem no mesmo lugar dos sulcos modelados em hatch.py.
Lateral: u = volta inteira (lida no sentido horário por quem olha a roda por fora), v = do talão (0, embaixo) ao ombro (1, em cima)."""
from comum import *
from PIL import Image, ImageDraw, ImageFont
from fotos import foto, amostra, forca
W,Hh=4096,512; SS=2; w,h=W*SS,Hh*SS
def passos(n,s,var=.16):
    """bordas dos gomos: 3 tamanhos misturados, como num pneu de verdade (espalha o ruído)"""
    r=rng(s); t=r.choice([1-var,1,1+var],n); c=np.r_[0,np.cumsum(t)]; return c/c[-1]
def fase(n,s,des=None):
    """para cada x (0..1) devolve (gomo, posição dentro do gomo 0..1, tamanho do gomo)"""
    b=passos(n,s); x=(np.arange(w)+.5)/w; x=np.broadcast_to(x,(h,w)) if des is None else np.mod(x[None]+des,1); i=np.clip(np.searchsorted(b,x,side='right')-1,0,n-1); return i,(x-b[i])/(b[i+1]-b[i]),(b[i+1]-b[i])
def sulco(d,larg,raio=.0009): return suave(larg/2+raio,larg/2-raio*.2,np.abs(d))      # 1 dentro do sulco
def banda(nome,desenho,volta,larg,gasto):
    m=(volta,larg); V=1-(np.arange(h)+.5)[:,None]/h; v=np.broadcast_to(V,(h,w)); y=(v-.5)*larg; P=.0078 if desenho!='misto' else .0105; res=.38 if gasto else 1.       # fundura que resta
    C=np.zeros((h,w),np.float32); L=np.zeros((h,w),np.float32)                         # C sulco fundo, L lamela fina
    f=lambda a:(np.array(a)-0)/.1*larg                                                 # posição em fração da meia-banda do hatch
    if desenho=='comum':
        for c in (-.030,-.0085,.0085,.030): C=np.maximum(C,sulco(y-f(c),f(.0082)+.0006*0))
        def corta(y0,y1,n,s,ang,lc,ll,meio=0,prof=1.):                                 # entalhes atravessados entre y0 e y1
            t=(y-f(y0))/(f(y1)-f(y0)); dentro=(t>-.02)&(t<1.02); i,p,z=fase(n,s,des=(ang*(t-.5)*(f(y1)-f(y0))+meio*np.sin(t*np.pi)*.006)/volta); d=(np.minimum(p,1-p))*z*volta; C[:]=np.maximum(C,sulco(d,lc)*dentro*prof); d2=np.abs(p-.5)*z*volta; L[:]=np.maximum(L,sulco(d2,ll,.0003)*dentro*(np.abs(t-.5)<.42))
        corta(-.050,-.034,68,1,.35,.0034,.0011,prof=.80); corta(.034,.050,68,1,-.35,.0034,.0011,prof=.80)
        corta(-.026,-.0125,74,2,-.75,.0022,.0010,.6,.72); corta(.0125,.026,74,2,.75,.0022,.0010,.6,.72)
        i,p,z=fase(74,5,des=.9*(y)/volta); d=np.minimum(p,1-p)*z*volta; ct=np.abs(y)<f(.0045); L=np.maximum(L,sulco(d,.0011,.0003)*ct*(y>-f(.0018)))
    elif desenho=='esportivo':
        for c,l in ((-.030,.0100),(-.0085,.0092),(.0085,.0092),(.030,.0100)): C=np.maximum(C,sulco(y-f(c),f(l)))
        def risco(y0,y1,n,s,ang,lc,cur,prof=1.,pt=.0):
            t=(y-f(y0))/(f(y1)-f(y0)); i,p,z=fase(n,s,des=(ang*(t)*(f(y1)-f(y0))+cur*t*t)/volta); d=np.minimum(p,1-p)*z*volta; e=np.clip(1-t*pt,0,1); return sulco(d,lc*e+1e-5)*((t>-.01)&(t<1.))*prof
        for q in (-1,1):
            C=np.maximum(C,risco(q*.0340,q*.052,58,11+q,q*.55,.0036,.004*q,.85)); C=np.maximum(C,risco(q*.0260,q*.0165,58,11+q,-q*1.5,.0030,.0,.8,.75)); L=np.maximum(L,risco(q*.0130,q*.0200,58,21+q,q*1.2,.0014,.0,1.,.3))
        L=np.maximum(L,risco(-.0045,.0012,58,31,1.3,.0013,0,1.,.5))
    else:                                                                             # misto: blocos soltos que se encaixam
        zz=lambda n,s,a:(lambda q:a*np.sign(q[1]-.5)*suave(0,.12,np.minimum(np.abs(q[1]-.5),np.minimum(q[1],1-q[1]))))(fase(n,s))
        for q in (-1,1):
            C=np.maximum(C,sulco(y-q*f(.0145)-zz(46,41,.0042),.0092)); C=np.maximum(C,sulco(y-q*f(.0335)-zz(46,41,-.0036),.0086))
            def atr(y0,y1,n,s,ang,lc,fa=0.,prof=1.):
                a,b=sorted((f(y0),f(y1))); i,p,z=fase(n,s,des=(ang*(y-(a+b)/2)+fa)/volta); d=np.minimum(p,1-p)*z*volta; dd=np.abs(p-.5)*z*volta; mk=(y>a)&(y<b); C[:]=np.maximum(C,sulco(d,lc)*mk*prof); 
                for k in (.30,.70): zg=.0011*np.sign(((y/.0052)%1)-.5)*np.minimum(np.minimum((y/.0052)%.5,.5-(y/.0052)%.5)*8,1); L[:]=np.maximum(L,sulco((p-k)*z*volta+zg,.0010,.0003)*mk*(np.abs(y-(a+b)/2)<(b-a)*.40))
            atr(q*.0335,q*.056,46,41,q*.10,.0098); atr(q*.0145,q*.0335,46,41,-q*.55,.0070,.010)
        atr(-.0145,.0145,46,41,.75,.0062,.004)
    if gasto: L*=suave(.2,.7,n01(ruido(h,w,.06,m,51))) *.8
    # ombro: borda arredondada, entalhes que descem
    d1,d2,_=celulas(h,w,int(volta*larg/.0000030),6,m) if False else (0,0,0); fino=ruido(h,w,.0006,m,7,1.6); med=ruido(h,w,.004,m,8,2.); gr=ruido(h,w,.03,m,9,2.)
    topo=1-np.clip(C+L,0,1); Hs=-C*P*res*.0-np.maximum(C*P*res,L*P*res*.55)
    # indicador de desgaste (TWI): ponte a 1,6 mm no fundo do sulco, 6 por volta
    tw=np.zeros(w); xs=(np.arange(w)+.5)/w
    for k in range(6): tw=np.maximum(tw,suave(.0065,.0050,np.abs((xs-(k+.31)/6+.5)%1-.5)*volta))
    Hs=np.where(tw[None]>.01,np.maximum(Hs,-(P*res)+(P*res-.0002 if gasto and P*res<.0018 else .0016)*tw[None]),Hs)
    fr=ruido(h,w,.02,m,10,1.2,aniso=(6,.25)) if gasto else 0
    Hs=Hs+topo*(fino*(.000022 if not gasto else .00005)+(med*.00003+fr*.00002 if gasto else 0)) + (1-topo)*fino*.00002
    if gasto:                                                                         # bordas comidas, pedrinha, cortes
        Hs=np.minimum(Hs,-(borra(1-topo,5)*topo)*.0013); A=np.zeros((h,w),np.float32); r=rng(12)
        for _ in range(420): x0,y0=r.random(2)*[w,h]; a=r.normal(0,1.2); l=r.uniform(4,34)*SS/2; cv2.line(A,(int(x0),int(y0)),(int(x0+l*np.cos(a)),int(y0+l*np.sin(a))),float(r.uniform(.3,1)),1,cv2.LINE_AA)
        Hs-=A*topo*.0004
    ny=lambda a:cv2.resize(a.astype(np.float32),(W,Hh),interpolation=cv2.INTER_AREA)
    N=normal(Hs.astype(np.float32),m,.85 if P*res>.006 else 1.); N=np.stack([ny(N[...,k]) for k in range(3)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
    ao=ny(np.exp(-np.maximum(borra(Hs,7)-Hs,0)/.0022)*(1-.35*np.clip(C+L,0,1))); topo=ny(topo); fino,med,gr=map(ny,(fino,med,gr)); vv=ny(v)
    if not gasto: cor=np.array([.0280,.0276,.0278])*(1+.10*med+.10*gr)[...,None]; rug=.70+.05*med+.05*(1-topo); brilho=0
    else:
        po=np.clip(.30+.22*gr+.08*med,0,1)*(.45+.55*suave(.10,.02,np.minimum(vv,1-vv))); base_=np.array([.046,.0445,.043])*(1+.14*med+.10*fino)[...,None]; fundo=np.array([.060,.053,.044])*(1+.25*gr)[...,None]; cor=mistura(mistura(base_,np.array([.085,.076,.064]),po*.40),fundo,(1-topo)*.75); rug=.84+.05*med+.04*(1-topo)
    bl,bN,br=matéria(m); cor=cor*(.55+.45*bl)[...,None]; rug=rug+br*.6; fnd=np.clip(1-topo,0,1); qg,cg,Ng=grude(m,fnd*(.95 if gasto else .55)+(.10 if gasto else 0),61); qg=qg*(.85 if gasto else .45); cor=mistura(cor,cg*(.7 if gasto else .55),qg); rug=rug+qg*.10
    Z=np.stack([N[...,0]/N[...,2]+bN[...,0]*.5+Ng[...,0]*1.1*qg,N[...,1]/N[...,2]+bN[...,1]*.5+Ng[...,1]*1.1*qg,np.ones((Hh,W))],-1); N=Z/np.linalg.norm(Z,axis=-1,keepdims=True)
    cor=cor*(.35+.65*ao)[...,None]; salva(nome,m,cor=np.clip(cor,0,1).astype(np.float32),N=N.astype(np.float32),rug=np.clip(rug,0,1),ao=ao,longe=1024,qn=82,foto=['ambientcg:Rubber004','ambientcg:Asphalt031'],desenho=desenho,altura_m=P*res)
def matéria(m,s=0): # borracha escaneada: variação de cor, grão e rugosidade
    b=foto('borracha'); l=b['cor']@np.array([.2126,.7152,.0722]); return amostra(l/l.mean(),W,Hh,m,.30),amostra(b['N'],W,Hh,m,.30),amostra(b['rug']-b['rug'].mean(),W,Hh,m,.30)
def grude(m,onde,s): # asfalto grudado: brita miúda e areia da foto, presas onde 'onde' manda. devolve quanto, cor e normal
    a=foto('asfalto_031'); l=amostra(a['cor']@np.array([.2126,.7152,.0722]),W,Hh,m,.16); alt=amostra(a['alt'],W,Hh,m,.16); z=np.clip(ruido(Hh,W,.012,m,s,1.7)*.5+ruido(Hh,W,.05,m,s+1,2.)*.6,-2,2); q=suave(.55,.80,(alt-alt.min())/(np.ptp(alt)+1e-6)*.45+onde*.55+z*.10); return q,np.clip(np.array([.150,.143,.130])*(l/l.mean())[...,None]**1.4,0,1),amostra(a['N'],W,Hh,m,.16)
# ---- lateral
F=lambda wd,t:(lambda f:(f.set_variation_by_axes([100,wd]) if False else f,f)[1])(ImageFont.truetype({'x':'/usr/share/fonts/opentype/inter/InterDisplay-Black.otf','b':'/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf','m':'/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'}[wd],t))
def lateral(nome,marca,modelo,medida,indice,talao,ombro_mm,gasto,estilo,carga):
    per=np.pi*(talao+ombro_mm/1000+talao)                                             # volta no meio da lateral
    m=(per,ombro_mm/1000); mmx=w/(per*1000); mmy=h/ombro_mm; r=rng(3)
    I=Image.new('L',(w,h),0); D=Image.new('L',(w,h),0); T=Image.new('L',(w,h),0)
    def arco(alvo,txt,u,vmm,alt,fonte='x',lar=1.,cont=0,val=255,esp=0,incl=0.):       # texto centrado em u (0..1), altura em mm da lateral
        # largura corrigida: perto do talão a volta é menor, então o desenho precisa de mais pixels
        raio=talao+vmm/1000; kx=mmx*(talao*2+ombro_mm/1000)/2/raio; f=F(fonte,200); s=0; L=[]
        for ch in txt: b=f.getlength(ch); L.append((ch,s)); s+=b+esp*20
        g=Image.new('L',(int(s)+80,300),0); d=ImageDraw.Draw(g)
        for ch,x in L: d.text((40+x,30),ch,font=f,fill=255)
        bb=f.getbbox('H'); g=g.crop((0,30+bb[1]-24,g.width,30+bb[3]+24)); e=alt*mmy/(bb[3]-bb[1]); ex=alt/(bb[3]-bb[1])*kx*lar
        if incl: g=g.transform((g.width+60,g.height),Image.AFFINE,(1,incl,-30*0-incl*g.height/2-10,0,1,0),Image.BICUBIC)
        g=g.resize((max(1,int(g.width*ex)),max(1,int(g.height*e))),Image.LANCZOS); a=np.array(g)
        if cont: k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(3,int(cont*kx*2)|1),max(3,int(cont*mmy*2)|1))); a=cv2.subtract(a,cv2.erode(a,k))
        cx=int((u%1)*w); cy=int(h-vmm*mmy); x0=cx-a.shape[1]//2; y0=cy-a.shape[0]//2; B=np.array(alvo); xx=(np.arange(a.shape[1])+x0)%w; yy=np.arange(a.shape[0])+y0; ok=(yy>=0)&(yy<h); q=B[np.ix_(yy[ok],xx)]; B[np.ix_(yy[ok],xx)]=np.maximum(q,(a[ok].astype(int)*val//255)); alvo.paste(Image.fromarray(B.astype(np.uint8)))
    O=ombro_mm; me=O*.56
    ha=min(O*.24,17); 
    for k in (0,.5): arco(I,marca,.125+k,me,ha,'x',1.12 if estilo!='misto' else 1.0,esp=1.0,incl=.22 if estilo=='esportivo' else 0)
    for k in (0,.5): arco(I,modelo,.335+k,me+O*.035,ha*.50,'b',1.05,cont=.42,incl=.22 if estilo=='esportivo' else 0); arco(I,medida+'  '+indice,.335+k,me-O*.095,ha*.42,'m',1.05)
    for k in (0,.5): arco(I,'TUBELESS   RADIAL',.445+k,me+O*.05,3.6,'m'); arco(I,'M+S' if estilo=='misto' else 'REFORÇADO' if estilo=='esportivo' else 'USO URBANO',.445+k,me-O*.05,3.6,'m')
    miud=[f'CARGA MÁX. {carga} kg   PRESSÃO MÁX. 300 kPa (44 psi)','BANDA: 2 LONAS POLIÉSTER + 2 LONAS AÇO + 1 LONA NÁILON   LATERAL: 1 LONA POLIÉSTER','TREADWEAR 340   TRACTION A   TEMPERATURE B','INDÚSTRIA BRASILEIRA','PRODUTO FICTÍCIO   ASEN BORRACHAS   LOTE 4726']
    for k,t in enumerate(miud): arco(I,t,(.09+k*.205)%1,O*.235,2.5 if k!=3 else 3.2,'m',1.05,val=200,esp=.4)
    for k in (.23,.73): 
        arco(I,'ROTAÇÃO' if estilo=='esportivo' else 'LADO EXTERNO',k,O*.385,3.4,'m',1.05)
        if estilo=='esportivo':
            d=ImageDraw.Draw(I); cx,cy=k*w,h-O*.325*mmy; a=15*mmx; b=1.3*mmy; d.polygon([(cx-a,cy-b*.55),(cx+a*.5,cy-b*.55),(cx+a*.5,cy-b*1.7),(cx+a,cy),(cx+a*.5,cy+b*1.7),(cx+a*.5,cy+b*.55),(cx-a,cy+b*.55)],fill=255)
    for k in range(6): # triângulo do TWI no ombro
        d=ImageDraw.Draw(I); cx,cy=((k+.31)/6)*w,h-O*.90*mmy; d.polygon([(cx-2.*mmx,cy+1.5*mmy),(cx+2.*mmx,cy+1.5*mmy),(cx,cy-1.8*mmy)],fill=255)
    A=np.array(I,np.float32)/255; Y=(1-(np.arange(h)+.5)/h)[:,None]*O; X=(np.arange(w)+.5)[None]/w; anel=lambda c,l,q=.25:suave(l/2+q,l/2-q*.2,np.abs(Y-c))
    Hs=np.zeros((h,w),np.float32); X=np.broadcast_to(X,(h,w)); Yb=np.broadcast_to(Y,(h,w))
    # cinta serrilhada (estrias finas) atrás da marca, cordões, protetor de aro
    pr={'comum':(.72,.80),'misto':(.70,.86),'esportivo':(.70,.76)}[estilo]; ser=(np.abs(((X*per*1000/1.05)%1)-.5)*2); faixa=suave(O*pr[0]-.2,O*pr[0]+.2,Yb)*suave(O*pr[1]+.2,O*pr[1]-.2,Yb); Hs+=faixa*(ser-.5)*.00028
    bx=(suave(.215,.219,np.mod(X,.5))*suave(.455,.451,np.mod(X,.5))) ; bm=bx*suave(me-O*.165,me-O*.165+.3,Yb)*suave(me+O*.115+.3,me+O*.115,Yb); borda=borra(A,3)>.02
    if estilo=='misto':                                                               # garras que descem do ombro
        q=np.mod(X*46,1); g=suave(.06,.10,q)*suave(.62,.58,q)*suave(O*.80,O*.82,Yb+3*np.sin(q*6)); Hs+=g*.0020
    else: q=np.mod(X*68,1); Hs-=suave(.03,.05,q)*suave(.17,.15,q)*suave(O*.925,O*.95,Yb)*.0016
    for c,l,a_ in ((O*.045,1.6,.0004),(O*.115,2.4,.0010),(O*.165,.7,.0003),(O*.30,.5,.00025),(O*.685,.55,.0003),(O*.875,.8,.0004)): Hs+=anel(c,l,.35)*a_
    Hs+=anel(O*.02,1.2)*.0003
    amac=borra(A,1.1); alt=.00095 if not gasto else .00080; Hs+=amac*alt+borra(A,.7)*0
    # letra com fundo levemente fosco (textura de laser)
    fino=ruido(h,w,.0007,m,5,1.7); med=ruido(h,w,.01,m,6,2.); Hs+=fino*.000006+(1-amac)*fino*.000006
    # emenda do molde e pelinhos de borracha
    Hs+=suave(.00022,.00008,np.abs((X-.03+.5)%1-.5)*per)*.00016
    P_=np.zeros((h,w),np.float32)
    if not gasto:
        for k in range(26): x0,y0=(k+.5+r.normal(0,.05))/26*w,h*(1-r.choice([.62,.90,.34])); a=r.uniform(-1,1); l=r.uniform(8,20)*SS/2; cv2.line(P_,(int(x0),int(y0)),(int(x0+l*a),int(y0+l)),1.,2,cv2.LINE_AA)
        Hs+=P_*.0005
    rach=0
    if gasto:                                                                         # ressecado: rachas finas na volta + ralado de guia
        c=ruido(h,w,.02,m,21,1.4,aniso=(9,.55)); rach=suave(.055,.0,np.abs(c+.25*fino))*suave(.1,1.3,ruido(h,w,.10,m,22)); Hs-=rach*.00022
        g1=ruido(h,w,.05,m,23,1.1,aniso=(5,.12)); onde=suave(.35,1.1,ruido(h,w,.45,m,24,2.4,aniso=(1.,.0001)))*suave(O*.42,O*.56,Yb)*suave(O*.90,O*.78,Yb); ral=onde*suave(.2,.9,g1); Hs-=ral*.00025; Hs=Hs-onde*amac*.0004
    ny=lambda a:cv2.resize(np.asarray(a,np.float32),(W,Hh),interpolation=cv2.INTER_AREA); N=normal(Hs,m); N=np.stack([ny(N[...,k]) for k in range(3)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
    ao=ny(oclusao(Hs,m,(.0006,.002),.7)); med,fino,am=map(ny,(med,fino,amac)); Yb=ny(Yb); fx=ny(faixa)
    cor=np.array([.0270,.0266,.0268])*(1+.05*med+.22*am-.12*fx)[...,None]; rug=.58+.03*med+.12*fx+.02*fino-.13*am
    if gasto:
        po=np.clip(.40+.20*ny(ruido(h,w,.08,m,25,2.))+.10*med,0,1); frg=suave(O*.12,0,Yb); cor=np.array([.046,.044,.042])*(1+.10*med+.20*am)[...,None]; cor=mistura(cor,np.array([.105,.092,.075]),po*(.34*(1-.45*am)+.10*(1-ao)*3)); cor=mistura(cor,np.array([.040,.022,.012]),frg*(.45+.3*po)); cor=mistura(cor,np.array([.115,.110,.104]),ny(ral)*.5); cor=cor*(1-.45*ny(rach))[...,None]; rug=.82+.05*med+.05*po
    bl,bN,br=matéria(m); cor=cor*(.60+.40*bl)[...,None]; rug=rug+br*.6; qg=0
    if gasto: qg,cg,Ng=grude(m,suave(O*.80,O*1.0,Yb)*.8+suave(O*.16,0,Yb)*.45,71); qg=qg*.7; cor=mistura(cor,cg*.6,qg); rug=rug+qg*.08
    Z=np.stack([N[...,0]/N[...,2]+bN[...,0]*.45,N[...,1]/N[...,2]+bN[...,1]*.45,np.ones((Hh,W))],-1); Z[...,:2]+=Ng[...,:2]*qg[...,None] if gasto else 0; N=Z/np.linalg.norm(Z,axis=-1,keepdims=True)
    cor=cor*(.55+.45*ao)[...,None]; salva(nome,m,foto=['ambientcg:Rubber004','ambientcg:Asphalt031'],cor=np.clip(cor,0,1).astype(np.float32),N=N.astype(np.float32),rug=np.clip(rug,0,1),ao=ao,longe=1024,qn=82,medida=medida,marca=marca,raio_talao_m=talao)
if __name__=='__main__':
    q=sys.argv[1:] 
    for g,s in ((0,'novo'),(1,'gasto')):
        for d,v,l in (('comum',1.82,.150),('misto',2.33,.215),('esportivo',1.98,.185)):
            if not q or any(a in f'banda_{d}_{s}' for a in q): banda(f'pneu/banda_{d}_{s}',d,v,l,g)
        for n,ma,mo,md,ix,ta,om,es,cg in (('175_70_r13','MARIMBONDO','Cidade 4','175/70 R13','82T',.170,117,'comum',475),('185_60_r15','MARIMBONDO','Cidade 6','185/60 R15','84H',.195,107,'comum',500),('205_55_r16','TATURANA','Sprint RS','205/55 R16','91V',.208,108,'esportivo',615),('265_65_r17','JAGUNÇO','Trilha A/T','265/65 R17','112S',.221,165,'misto',1120)):
            if not q or any(a in f'lateral_{n}_{s}' for a in q): lateral(f'pneu/lateral_{n}_{s}',ma,mo,md,ix,ta,om,g,es,cg)
