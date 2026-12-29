# Texturas do Palmeiral por fora, todas em código. cor, normal (OpenGL), orm (oclusão, rugosidade, metal). As três fachadas são únicas, 5,4 x 2,7 m cada.
import numpy as np,cv2,sys,json,os,math
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from scipy.spatial import cKDTree
AQ=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1]; so=sys.argv[2].split(',') if len(sys.argv)>2 else None; os.makedirs(S,exist_ok=True); D=json.load(open(AQ+'/medidas.json'))
def ru(R,sh,s,wrap=True):
    s=s if hasattr(s,'__len__') else (s,s); f=max(1,int(min(s)/5)); h,w=sh; x=gf(R.standard_normal((h//f,w//f)).astype('f4'),(s[0]/f,s[1]/f),mode='wrap'); x=cv2.resize(x,(w,h),interpolation=cv2.INTER_CUBIC) if f>1 else x; return (x-x.mean())/x.std()
def fbm(R,sh,s,n=4): return sum(ru(R,sh,max(.7,s/2**k))*.55**k for k in range(n))/1.25
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def lin(h): h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def normal(h,px): gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px); gy=(np.roll(h,1,0)-np.roll(h,-1,0))/(2*px); n=np.dstack([-gx,-gy,np.ones_like(h)]); return ((n/np.linalg.norm(n,axis=2,keepdims=True)*.5+.5)*255+.5).astype('u1')
def poe(nome,cor,h,rug,px,ao=None,met=None,q=90):
    s=np.clip(cor,0,1); s=np.where(s<=.0031308,s*12.92,1.055*s**(1/2.4)-.055); w=lambda k,a:cv2.imwrite(f'{S}/T_pf_{nome}_{k}.jpg',(cv2.resize(a,(4096,2048),interpolation=cv2.INTER_CUBIC) if nome=='fachada_b' else a)[...,::-1],[1,q]); z=np.zeros_like(h); ao=np.ones_like(h) if ao is None else ao; w('cor',(s*255+.5).astype('u1')); w('normal',normal(h,px)); w('orm',(np.clip(np.dstack([ao,rug,z if met is None else met]),0,1)*255).astype('u1')); print(nome,s.shape,flush=True)
mix=lambda a,b,m:a*(1-m[...,None])+b*m[...,None]
quer=lambda n:so is None or n in so
def tijolos(R,sh,px,cb=(.19,.19),junta=.012):   # bloco baiano assentado: cor, altura
    H,W=sh; y,x=np.mgrid[0:H,0:W]*px; fy=y/(cb[1]+junta); i=np.floor(fy); fx=(x+(i%2)*.10)/(cb[0]+junta); j=np.floor(fx); u=(fx-j)*(cb[0]+junta); v=(fy-i)*(cb[1]+junta); d=np.minimum(np.minimum(u,cb[0]+junta-u),np.minimum(v,cb[1]+junta-v))-junta/2; t=sm(-.001,.003,d+.0012*fbm(R,sh,14,3)); k=(np.sin(i*127.1+j*311.7)*43758.5)%1; ris=.5+.5*np.cos(v*2*np.pi/.0165); b=lin('#a2644a')*np.ones((H,W,1)); b=b*(.72+.55*k)[...,None]*(1+.13*fbm(R,sh,24,4))[...,None]; b=mix(b,lin('#8a8377')*np.ones((H,W,1))*(1+.12*fbm(R,sh,6,3))[...,None],1-t); return b,t*.006+t*ris*.0012+(1-t)*.0012*fbm(R,sh,5,3),t
def fachada(casa):
    P={'A':dict(sem=11,novo='#d9b063',velho='#b7c2a4',desc=.36,barra=None,fuligem=.55),'B':dict(sem=23,novo='#8fa9a6',velho='#c9b48a',desc=.10,barra='#33484d',fuligem=.40),'C':dict(sem=37,novo='#c98f7c',velho='#a9a59a',desc=.62,barra=None,fuligem=.6)}[casa]
    R=np.random.default_rng(P['sem']); W,H=4096,2048; px=D['textura'][casa]/W; H=int(round(2.7/px)); sh=(H,W); y,x=np.mgrid[0:H,0:W].astype('f4'); x*=px; z=2.7-y*px; m=D[casa]; jx,jl,jp,ja=m['janela']; px0,pl,ph=m['porta']
    g0,g1,g2,g3=fbm(R,sh,420,4),fbm(R,sh,120,5),fbm(R,sh,34,4),fbm(R,sh,9,3); gr=ru(R,sh,.8)
    # massa: desempenadeira em arco, areia
    arco=ru(R,sh,(5,60))*.5+ru(R,sh,(40,9))*.3; plas=.0011*g0+.0007*g1+.00009*arco+.00016*g3+.00009*gr; cplas=lin('#8d867b')*np.ones((H,W,1))*(1+.10*g1+.07*g2+.05*gr)[...,None]
    tj,htj,_=tijolos(R,sh,px)
    # trinca que nasce no canto da janela e da porta
    tr=np.zeros(sh,'f4'); 
    for cx,cz,dx,dz,n in((jx,jp,-1,-1,1.0),(jx+jl,jp+ja,1,.9,.8),(px0+pl,ph,.9,.8,.6),(jx+jl,jp,.8,-1,.7)):
        q=np.array([cx,cz],float); d=np.array([dx,dz],float); L=[q.copy()]
        for _ in range(int(60*n)): d=d+R.normal(0,.28,2); d/=np.linalg.norm(d); d=d*.8+np.array([dx,dz])/1.4*.2; q=q+d*.014; L.append(q.copy())
        pts=np.array([[(a/px),(2.7-b)/px] for a,b in L]); [cv2.line(tr,tuple(int(v*8) for v in p),tuple(int(v*8) for v in q_),1.,1 if k>len(pts)*.5 else 2,cv2.LINE_AA,3) for k,(p,q_) in enumerate(zip(pts,pts[1:]))]
    trs=gf(tr,9); tr=np.clip(gf(tr,.8)*1.6,0,1)
    # umidade que sobe do chão
    um=.34+.16*ru(R,sh,(900,170))+.10*ru(R,sh,(900,45))+.05*g2; um+=.32*np.exp(-((x-{'A':4.62,'B':6.02,'C':.12}[casa])/.22)**2); molh=1-sm(um-.10,um+.04,z); sal=np.exp(-((z-um-.03)/.035)**2)*sm(-.3,.9,g2+.5*g3)
    # o que se soltou: tinta nova, depois a velha, depois o reboco
    base=.62*g1+.42*g2+.20*g3+.06*gr; onde=-1.75+P['desc']*1.1+(1.15 if casa=='B' else 1.55)*np.exp(-(z/ (um+.12))**2)+1.2*trs*3+.55*np.exp(-((z-2.62)/.10)**2)
    t1=base+onde; sol1=sm(.0,.035,t1); sol2=sm(.42,.46,t1+.25*g2); sol3=sm(1.62,1.66,t1+.35*g1) if casa!='A' else np.zeros(sh)
    bd=np.exp(-((t1+.02)/.05)**2)   # beira levantada
    novo=lin(P['novo'])*np.ones((H,W,1)); velho=lin(P['velho'])*np.ones((H,W,1))
    rolo=ru(R,sh,(260,16))*.6+ru(R,sh,(380,38))*.5; casca=ru(R,sh,1.9)
    tn=1+.045*g0+.035*rolo+.03*g2
    if casa=='B':   # ele mesmo pintou: rolo falha perto do beiral e nas quinas, retoque de outro lote
        fal=sm(.15,.75,.9*ru(R,sh,(30,70))+.55*casca+1.7*(z-2.50)/.12); sol1=np.maximum(sol1,fal*.92*(z>2.36)); ret=sm(-.05,.03,.16-np.hypot((x-4.15)*.9,(z-1.72)*.7)+.03*g2); tn=tn*(1-.10*ret)
    if casa=='C': tn*=(1-.13*sm(-.1,.1,x-3.55+.10*g1+.05*rolo))      # parou a tinta no meio: segunda demão só num lado
    cor=novo*tn[...,None]; hc=.00030*(1-sol1)+.00005*casca*(1-sol1)+.00022*bd*(1-sol1); rug=.70+.05*g2*.5-.03*rolo*.3
    if P['barra']:
        zb=1.02+.0035*ru(R,sh,(900,30)); b=1-sm(-.0015,.0015,z-zb); c=lin(P['barra'])*np.ones((H,W,1))*(1+.06*g2+.05*rolo)[...,None]; cor=mix(cor,c,b); rug=rug*(1-b)+(.34+.07*g2*.5+.04*casca)*b; hc+=.00012*b*(1-sol1)
    cor=mix(cor,velho*(1+.06*g2+.05*g3)[...,None],sol1); rug=rug*(1-sol1)+.80*sol1; cor=mix(cor,cplas,sol2); rug=rug*(1-sol2)+.93*sol2; hc=hc-.00055*sol2; alt=plas+hc; alt=alt-sol3*.013; cor=mix(cor,tj*.9,sol3); alt=alt+sol3*htj; rug=rug*(1-sol3)+.92*sol3
    q3=np.exp(-((t1+.35*g1-1.64)/.06)**2)*(casa!='A'); cor*=(1-.35*q3*(1-sol3))[...,None]
    # riscos, água e fuligem
    esc=np.clip(ru(R,sh,(330,5))*.6+ru(R,sh,(420,17))*.6,0,3); bei=np.exp(-np.maximum(2.68-z,0)/.55)*esc*.55
    def pingo(x0,x1,z0,comp): return ((x>x0)&(x<x1)&(z<z0))*np.exp(-np.maximum(z0-z,0)/comp)*np.clip(ru(R,sh,(260,4))*.8+.25,0,2)*np.minimum(1,np.minimum(x-x0,x1-x)/.02+.2)
    su=bei+.75*pingo(jx-.06,jx+jl+.06,jp-.03,.42)+.9*pingo(jx-.07,jx+.03,jp,.8)+.9*pingo(jx+jl-.03,jx+jl+.07,jp,.7); su=np.clip(su*P['fuligem']*1.35,0,.85); cor=mix(cor,cor*np.array([.30,.285,.25])+.002,su)
    mof=sm(.35,1.3,g2+.6*g3+1.3*np.exp(-np.maximum(2.7-z,0)/.16)-.35)*sm(2.2,2.66,z)*.8; cor=mix(cor,lin('#2a2c26')*np.ones((H,W,1)),mof*.75)
    # umidade, salitre, limo e barro que a chuva espirra
    cor=cor*(1-.48*molh)[...,None]; rug=rug-.16*molh; cor=mix(cor,lin('#cfc9bb')*np.ones((H,W,1)),np.clip(sal*.55,0,.6)); alt+=sal*.0005*np.clip(g3,0,2)
    li=sm(.2,1.2,g2+.5*g3+1.8*np.exp(-z/.10)-.6)*np.exp(-z/.20); cor=mix(cor,lin('#3e4a2a')*np.ones((H,W,1)),np.clip(li*.75,0,.8)); P2=R.random((5200,2))*[D['textura'][casa],1]; zb=R.exponential(.075,5200); r=R.uniform(.0008,.0050,5200)
    bar=np.zeros(sh,'f4'); [cv2.circle(bar,(int(a/px*8),int((2.7-b)/px*8)),int(c/px*8),1.,-1,cv2.LINE_AA,3) for (a,_),b,c in zip(P2,zb,r) if b<.6]; bar=np.clip(gf(bar,.7)+np.exp(-z/.055)*.75*(1+.3*g2),0,1); cor=mix(cor,lin('#5a4634')*np.ones((H,W,1))*(1+.1*g3)[...,None],bar*.62); rug=rug*(1-bar*.5)+.95*bar*.5
    # mão perto da maçaneta, mais escuro e liso
    mao=np.exp(-(((x-(px0+pl+.12))/.10)**2+((z-1.08)/.22)**2))*(.6+.3*g2)+np.exp(-(((x-(px0-.10))/.08)**2+((z-1.25)/.18)**2))*(.5+.3*g2); mao=np.clip(mao,0,1); cor*=(1-.22*mao)[...,None]; rug-=.18*mao
    if casa=='B':   # remendo de massa em volta do cano novo do relógio
        rm=sm(-.02,.012,.052-np.abs(x-5.82-.010*g1)-.004*g3)*sm(1.25,1.30,z); cor=mix(cor,cplas*.92,rm); rug=rug*(1-rm)+.93*rm; alt+=rm*(.0016+.0006*arco)
    cor=mix(cor,cor*.12,tr*.95); alt-=tr*.0030
    ao=1-.45*tr-.25*bd*sol1; poe('fachada_'+casa.lower(),cor,alt,np.clip(rug,.22,1),px,ao); np.save(f'/tmp/pf/alt_{casa}.npy',cv2.resize(alt-.00009*gr,(1024,512),interpolation=cv2.INTER_AREA))
for c in 'ABC': quer('fachada_'+c.lower()) and fachada(c)
def lad(n,m,R,L=1.): P=R.random((m,2))*L; Q=np.concatenate([P+np.array([i,j])*L for i in(-1,0,1) for j in(-1,0,1)]); g=(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1)+.5)*L/n; return Q,g
def simples():
    R=np.random.default_rng(5); n=2048; sh=(n,n)
    if quer('reboco'): a,b,c,d=fbm(R,sh,300),fbm(R,sh,60),fbm(R,sh,12,3),ru(R,sh,.9); ar=ru(R,sh,(5,60))*.5+ru(R,sh,(46,8))*.4; poe('reboco',lin('#cfcac0')*np.ones((n,n,1))*(1+.05*a+.05*b+.03*c)[...,None],.0009*a+.0004*b+.00024*ar+.00012*c+.00006*d,.80+.05*b*.5,2/n)
    if quer('barro'):   # telha e vaso
        a,b,c,d=fbm(R,sh,220),fbm(R,sh,50),fbm(R,sh,10,3),ru(R,sh,.9); cor=lin('#a0664d')*np.ones((n,n,1))*(1+.10*a+.12*b+.06*c+.03*d)[...,None]; q=sm(.55,1.4,b+.6*c+.5*a); cor=mix(cor,lin('#4a443b')*np.ones((n,n,1)),q*.62); l=sm(1.0,1.5,.9*fbm(R,sh,26,4)+.5*c); cor=mix(cor,lin('#8c9078')*np.ones((n,n,1)),l*.6); poe('barro',cor,.0004*b+.00025*c+.00007*d+l*.0004,.84+.05*c*.5-.05*q,1/n)
    if quer('cimento'):   # pátio: queimado, vassourado, areia, bolha; o resto é cor de vértice
        a,b,c,d=fbm(R,sh,320),fbm(R,sh,80),fbm(R,sh,14,4),ru(R,sh,.85); vas=ru(R,sh,(3,150))*.5; Q,g=lad(n,26000,R,2.); t,i=cKDTree(Q).query(g.reshape(-1,2),workers=-1); t=t.reshape(n,n); i=(i%26000).reshape(n,n); r=(R.random(26000)**2*.0060+.0012)[i]; ped=np.clip((r-t)/.0010,0,1)*sm(-.5,.7,b+.5*a); tom=R.random(26000)[i]; cor=lin('#97918a')*np.ones((n,n,1))*(1+.10*a+.09*b+.06*c+.05*d)[...,None]; pc=lin('#77726c')*(.5+1.0*tom)[...,None]; cor=mix(cor,pc,ped*.8); Q,g=lad(n,900,R,2.); t,i=cKDTree(Q).query(g.reshape(-1,2),workers=-1); r=(R.random(900)**3*.007+.0015)[i%900].reshape(n,n); bo=np.clip((r-t.reshape(n,n))/(.4*r),0,1); cor*=(1-.5*bo)[...,None]; poe('cimento',cor,.0012*b*.5+.0005*c+.00022*vas+.00012*d+ped*.0009-bo*.0022,.88-.08*sm(.2,1.2,a)+.03*c-.10*ped,2/n,1-.5*bo)
    if quer('tijolo'):   # bloco baiano solto: risco de extrusão no U
        a,b,c,d=fbm(R,sh,180),fbm(R,sh,40),fbm(R,sh,8,3),ru(R,sh,.9); y=np.arange(n)/n*.2; ri=np.cos(y*2*np.pi/(.2/12))[:,None]*np.ones((1,n)); ri=sm(-.2,.6,ri); ex=ru(R,sh,(1.4,110))*.4; cor=lin('#a6684a')*np.ones((n,n,1))*(1+.10*a+.09*b+.06*c+.06*ex+.04*d)[...,None]*(1-.10*(1-ri))[...,None]; q=sm(.7,1.7,b+.7*c); cor=mix(cor,lin('#a39a8b')*np.ones((n,n,1)),q*.55); poe('tijolo',cor,.0011*ri+.00012*ex+.00016*c+.00005*d,.90+.03*c,.2/n)
    if quer('madeira'):
        a,b=fbm(R,sh,(300)),fbm(R,sh,9,3); v=ru(R,sh,(420,5))*.6+ru(R,sh,(600,16))*.6+ru(R,sh,(260,1.6))*.4; cor=lin('#8b6d4d')*np.ones((n,n,1))*(1+.17*v+.08*a)[...,None]; q=sm(.5,1.6,v+.4*b); cor=mix(cor,lin('#463a2d')*np.ones((n,n,1)),q*.55); poe('madeira',cor,.00028*v+.00008*b,.76+.06*v*.5,1/n)
    if quer('ferro'):   # esmalte sobre ferro: branco para multiplicar, com ferrugem onde lascou
        a,b,c,d=fbm(R,sh,200),fbm(R,sh,40,5),fbm(R,sh,9,3),ru(R,sh,.9); t=b*.75+.5*c+.25*a-.28; fe=sm(1.28,1.34,t); be=np.exp(-((t-1.27)/.05)**2); cor=np.ones((n,n,3))*.80*(1+.05*a+.03*c)[...,None]; ru1=mix(lin('#6b3218')*np.ones((n,n,1)),lin('#2e1a12')*np.ones((n,n,1)),sm(-.6,.9,c+.5*d)); cor=mix(cor,ru1*1.15,fe); esc=sm(.8,1.28,t)*(1-fe); cor=mix(cor,cor*np.array([.80,.62,.46]),esc*.7); poe('ferro',cor,.00020*(1-fe)+.00012*be+.00020*c*fe+.00003*ru(R,sh,2.2),.38+.05*c+.5*fe,.6/n)
    if quer('zinco'):
        a,b,c,d=fbm(R,sh,240),fbm(R,sh,50),fbm(R,sh,9,3),ru(R,sh,.9); Q,g=lad(n,5200,R,1.); i=cKDTree(Q).query(g.reshape(-1,2),workers=-1)[1]%5200; fl=R.random(5200)[i].reshape(n,n); cor=lin('#a9adb0')*np.ones((n,n,1))*(.82+.28*fl+.07*a)[...,None]; q=sm(.9,1.7,b+.5*c); cor=mix(cor,lin('#7c4a2c')*np.ones((n,n,1)),q*.7); w=sm(.3,1.2,a+.4*b); cor=mix(cor,lin('#b9b7af')*np.ones((n,n,1)),w*.35); poe('zinco',cor,.00005*c+.00010*q*c,.40+.14*fl*.5+.10*w+.35*q,1/n,None,1-.75*q-.2*w)
    if quer('pano'):   # trama; branco para multiplicar
        y,x=np.mgrid[0:n,0:n]*(2*np.pi*256/n); t=.5+.25*np.cos(x)*np.sign(np.cos(y/2+.01))+.25*np.cos(y)*np.sign(np.cos(x/2+.01)); a,b,d=fbm(R,sh,150),fbm(R,sh,12,3),ru(R,sh,1.); fio=ru(R,sh,(160,1.5))*.5+ru(R,sh,(1.5,160))*.5; poe('pano',np.ones((n,n,3))*(.74*(1+.05*a+.04*b+.06*fio)*(.80+.28*t))[...,None],.00016*t+.00005*fio+.00004*d,.90+.03*b*.5,.25/n)
    if quer('lona'):   # lona de ráfia
        y,x=np.mgrid[0:n,0:n]*(2*np.pi*192/n); c=(np.sign(np.sin(x))*np.sign(np.sin(y))); a,b,cc=fbm(R,sh,240),fbm(R,sh,30,4),fbm(R,sh,8,3); po=sm(.2,1.5,a+.6*b); cor=np.ones((n,n,3))*(.80*(1+.05*c+.05*b+.04*a))[...,None]; cor=mix(cor,lin('#8a7a63')*np.ones((n,n,1)),po*.34); vi=ru(R,sh,(500,3))+ru(R,sh,(3,500)); cor*=(1+.05*sm(1.2,2.6,vi))[...,None]; poe('lona',cor,.00012*c+.00010*vi*.4+.00015*b,.40+.05*b+.25*po,.5/n)
    if quer('folha'):   # nervura no V, cor para multiplicar
        y,x=np.mgrid[0:n,0:n]/n; e=np.abs(x-.5)*2; ner=np.abs(((y*14-e*2.4)%1)-.5)*2; ne=sm(.86,.98,ner)*sm(.02,.1,e); me=np.exp(-(e/.03)**2); a,b=fbm(R,sh,120),fbm(R,sh,10,3); cor=np.ones((n,n,3))*(.72*(1+.10*a+.07*b))[...,None]; cor=mix(cor,np.ones((n,n,3))*np.array([.95,.96,.72]),np.clip(ne*.4+me*.6,0,1)); poe('folha',cor,-.0004*ne-.0007*me+.0002*b,.46+.06*b,.12/n)
    if quer('azulejo'):   # Dona da casa A: 15 x 15, flor inventada em dois azuis, 4 x 4 peças com três trocadas
        n=2048; L=.60; y,x=np.mgrid[0:n,0:n]/n*4; i,j=np.floor(y).astype(int)%4,np.floor(x).astype(int)%4; u,v=x%1-.5,y%1-.5; bo=np.minimum(.5-abs(u),.5-abs(v)); pc=sm(.008,.020,bo); r=np.hypot(u,v); an=np.arctan2(v,u); cor=lin('#e4e0d2')*np.ones((n,n,1)); pe=sm(-.012,.012,.20+.085*np.cos(an*8)-r); mi=sm(-.01,.01,.075-r); qc=np.hypot(.5-abs(u),.5-abs(v)); ca=sm(-.01,.01,.17+.03*np.cos(4*np.arctan2(.5-abs(v),.5-abs(u)))-qc); an2=sm(-.006,.006,.016-abs(r-.36)); cor=mix(cor,lin('#4f7ea0')*np.ones((n,n,1)),pe); cor=mix(cor,lin('#d9a441')*np.ones((n,n,1)),mi); cor=mix(cor,lin('#2f5674')*np.ones((n,n,1)),ca); cor=mix(cor,lin('#7ba3b8')*np.ones((n,n,1)),an2*(1-pe)); k=((np.sin(i*12.9+j*78.2)*43758.5)%1); cor*=(.90+.16*k)[...,None]; 
        for a,b,c in((1,2,'#dcd5c0'),(3,0,'#b9cbbf')): cor=np.where(((i==a)&(j==b))[...,None],lin(c)*np.ones((n,n,1)),cor)
        a,b,c=fbm(R,sh,160),fbm(R,sh,30),fbm(R,sh,8,3); cra=sm(1.9,2.2,np.abs(1/(np.abs(fbm(R,sh,60,4))+.02))*.07); cor*=(1-.10*np.clip(b,0,2))[...,None]; cor=mix(cor,lin('#6f675a')*np.ones((n,n,1))*(1+.2*c)[...,None],1-pc); cor=mix(cor,cor*.6,np.clip(cra,0,1)*pc*.5); poe('azulejo',cor,.0022*pc+.00035*(1-(2*r)**2)*pc+(1-pc)*.0003*c+.0004*(k-.5),np.where(pc>.5,.12+.05*np.clip(b,0,2),.92),L/n,.55+.45*pc)
    if quer('vermelhao'):   # cimento queimado com cera: liso no meio, gasto na passagem
        a,b,c,d=fbm(R,sh,300),fbm(R,sh,70),fbm(R,sh,12,3),ru(R,sh,.9); ga=sm(.5,1.7,a+.6*b); cor=lin('#a04a36')*np.ones((n,n,1))*(1+.07*a+.06*b+.05*c)[...,None]; cor=mix(cor,lin('#a79588')*np.ones((n,n,1)),ga*.45); ri=np.clip(ru(R,sh,(2,120))-1.6,0,1); cor*=(1-.15*ri)[...,None]; poe('vermelhao',cor,.0006*b*.5+.00010*c+.00003*d+ga*.0001*c,.24+.05*c+.45*ga+.1*ri,2/n)
    if quer('casca'):  # plástico velho e pintura lisa, branco para multiplicar
        a,b,c=fbm(R,sh,240),fbm(R,sh,40),fbm(R,sh,7,3); ri=sm(1.9,2.7,np.abs(ru(R,sh,(90,1.2)))+.0)*.5+sm(1.9,2.7,np.abs(ru(R,sh,(1.2,90))))*.5; po=sm(.3,1.6,a+.5*b); cor=np.ones((n,n,3))*(.80*(1+.03*b))[...,None]; cor=mix(cor,lin('#8c7f6a')*np.ones((n,n,1)),po*.22); cor*=(1+.10*ri)[...,None]; poe('casca',cor,.00004*c-.00006*ri,.42+.05*c+.20*po+.12*ri,1/n)
simples()
if quer('renda'):   # renda da cortina: branco com buraco no alfa
    n=1024; y,x=np.mgrid[0:n,0:n]/n; u,v=(x*4)%1-.5,(y*4)%1-.5; r=np.hypot(u,v); an=np.arctan2(v,u); fl=(r<.21+.09*np.cos(an*6))&(r>.05); an_=abs(r-.40)<.022; tule=((np.abs(((x*96)%1)-.5)>.34)|(np.abs(((y*96)%1)-.5)>.34)); a=np.clip(fl*1.+an_*1.+tule*.8,0,1); a=gf(a.astype('f4'),.7); cv2.imwrite(S+'/T_pf_renda_cor.png',(np.dstack([np.full((n,n),218),np.full((n,n),232),np.full((n,n),238),a*255])).astype('u1'))

if quer('poca'):   # filme d'água: o U é a profundidade. Transparente na beira úmida, mais cheio no meio
    n=512; u=(np.arange(n)+.5)/n; a=np.interp(u,[0,.12,.30,.42,.55,1],[0,.10,.30,.44,.56,.66]); c=np.stack([np.interp(u,[0,.4,1],[k*.55,k*.8,k]) for k in(38,42,46)],1); im=np.concatenate([c,a[:,None]*255],1)[None].repeat(16,0); cv2.imwrite(S+'/T_pf_poca_cor.png',im.astype('u1'))
