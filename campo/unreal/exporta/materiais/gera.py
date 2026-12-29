# Materiais da esquina para a Unreal. python3 gera.py LETREIROS/fonte JOGO/assets/tex SAIDA [so,estes]
# Fotos de grão: Poly Haven e ambientCG, CC0. Desenho e máscara: feitos aqui, em código. Normal em OpenGL (verde para cima).
import sys,os,numpy as np,cv2
from scipy.spatial import cKDTree
F,J,S=sys.argv[1:4]; SO=sys.argv[4].split(',') if len(sys.argv)>4 else None; f4=np.float32
class T:      # uma tela quadrada de N pontos e m metros
    def __init__(s,N,m): s.N,s.m=N,m; s.y,s.x=np.mgrid[0:N,0:N].astype(f4)/N
    def ru(s,lo,hi,sd):      # ruído que emenda, entre lo e hi ondas por lado, desvio 1. Feito pequeno quando é grosso
        n=min(s.N,max(256,2**int(np.ceil(np.log2(hi*8))))); r=np.random.default_rng(sd); f=np.fft.rfft2(r.standard_normal((n,n)).astype(f4)); k=np.hypot(np.fft.fftfreq(n)[:,None]*n,np.fft.rfftfreq(n)[None]*n); k[0,0]=1e9; g=np.exp(-(np.log(k/np.sqrt(lo*hi))/(np.log(hi/lo)/2+.35))**2)/k; o=np.fft.irfft2(f*g,s=(n,n)); o=(o/o.std()).astype(f4)
        if n<s.N: p=8; o=cv2.resize(np.pad(o,p,mode='wrap'),None,fx=s.N/n,fy=s.N/n,interpolation=cv2.INTER_CUBIC); q=int(p*s.N/n); o=o[q:q+s.N,q:q+s.N]
        return o
    def vor(s,g,jit,sd,w=None,k=2):     # células: distância até a divisa em metros, id
        r=np.random.default_rng(sd); P=((np.stack(np.meshgrid(np.arange(g),np.arange(g)),-1).reshape(-1,2)+.5+(r.random((g*g,2))-.5)*jit)/g); Q=np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); m=(Q>-.1).all(1)&(Q<1.1).all(1); ix=np.where(m)[0]%len(P); Q=Q[m].astype(f4); t=cKDTree(Q); E=np.empty((s.N,s.N),f4); I=np.empty((s.N,s.N),np.int32); wx,wy=(w if w else (0,0))
        for a in range(0,s.N,512):
            sl=slice(a,a+512); q=np.stack([(s.x+wx)[sl],(s.y+wy)[sl]],-1).reshape(-1,2); d,i=t.query(q,k=2,workers=-1); l=np.linalg.norm(Q[i[:,0]]-Q[i[:,1]],axis=1); E[sl]=((d[:,1]**2-d[:,0]**2)/np.maximum(2*l,1e-6)).reshape(-1,s.N)*s.m; I[sl]=ix[i[:,0]].reshape(-1,s.N)
        return E,I,r
    def foto(s,n,met):      # grão da foto, variação em volta de 1, sem mancha grande; met: metros que a foto cobre
        p=f'{F}/{n}_cor.webp'; p=p if os.path.exists(p) else f'{J}/{n}/cor.webp'; a=(cv2.imread(p).astype(f4)[...,::-1]/255)**2.2; rep=max(1,round(s.m/met)); a=cv2.resize(a,(s.N//rep,)*2,interpolation=cv2.INTER_CUBIC); g=a.shape[0]//10; b=cv2.GaussianBlur(np.pad(a,((g*3,)*2,(g*3,)*2,(0,0)),mode='wrap'),(0,0),g)[g*3:-g*3,g*3:-g*3]; a=np.clip(a/b,.2,3)
        o=np.tile(a,(rep,rep,1)); return cv2.resize(o,(s.N,s.N)) if o.shape[0]!=s.N else o
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)).astype(f4)
mi=lambda a,b,t:a*(1-t[...,None])+np.asarray(b,f4)*t[...,None]
def grava(n,t,c,h,r,neutro=None,alfa=None,q=90,alt=2048):
    c=np.clip(c,.003,.95).astype(f4)
    if neutro: l=c.mean(-1,keepdims=True); c=l+(c-l)*.35; c=np.clip(c*neutro/c.mean(),.02,.95)
    h=h.astype(f4); p=2*t.m/t.N; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/p; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/p; nn=np.stack([-gx,gy,np.ones_like(h)],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
    k=max(3,t.N/t.m*.012); ao=np.clip(1-(cv2.GaussianBlur(np.pad(h,64,mode='wrap'),(0,0),k)[64:-64,64:-64]-h)/.0035,.45,1); orm=np.stack([ao,np.clip(r,.03,1)*np.ones_like(h),np.zeros_like(h)],-1); u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
    w=lambda nome,a,**k: cv2.imwrite(f'{S}/{nome}',a[...,::-1] if a.ndim==3 and a.shape[2]==3 else a,[cv2.IMWRITE_JPEG_QUALITY,k.get('q',q)])
    cc=u8(c**(1/2.2))
    if alfa is None: w(f'T_{n}_cor.jpg',cc)
    else: al8=u8(alfa); cc=np.where((cv2.dilate(al8,np.ones((17,17),np.uint8))>0)[...,None],cc,np.uint8([22,21,21])); cv2.imwrite(f'{S}/T_{n}_cor.png',np.dstack([cc[...,::-1],al8]),[cv2.IMWRITE_PNG_COMPRESSION,9])      # fora do decalque a cor é chapada: arquivo menor
    w(f'T_{n}_normal.jpg',u8(nn*.5+.5),q=80 if t.N>2048 else 85); w(f'T_{n}_orm.jpg',u8(orm),q=78 if t.N>2048 else 85); lo,hi=np.percentile(h,.2),np.percentile(h,99.8)
    if alt: w(f'T_{n}_altura.jpg',cv2.resize(u8((h-lo)/(hi-lo)),(alt,alt),interpolation=cv2.INTER_AREA),q=90)
    print(f'{n}: {t.m} m, {t.N} px, albedo medio {c.mean():.3f}, rugosidade {np.mean(r):.2f}, altura de {1000*(hi-lo):.1f} mm',flush=True)
def quer(n): return not SO or n in SO
if quer('asfalto_velho'):
    t=T(4096,4.); e,i,r=t.vor(430,1.,2); n=430**2; h=r.random(n).astype(f4); v=r.random((n,3)).astype(f4); H=h[i]; ex=sm(.0004,.0018,e)*sm(.22,.42,H); g=t.foto('asfalto_h',2.); lig=np.array([.052,.050,.048],f4)*g*(1+.07*t.ru(6,20,4))[...,None]
    cor=np.array([[.135,.130,.122]],f4)*np.ones((n,1),f4); cor=np.where(v[:,:1]>.76,np.array([[.175,.155,.128]],f4),cor); cor=np.where(v[:,1:2]>.72,np.array([[.070,.070,.074]],f4),cor)*(.75+.5*v[:,2:]); c=mi(lig,np.zeros(3),np.zeros_like(e)); c=c*(1-ex[...,None]*.80)+cor[i]*ex[...,None]*.80; bur=(H<.045)*sm(.0003,.0016,e); c*=(1-.65*bur)[...,None]
    e2,i2,_=t.vor(9,.95,8,(.010*t.ru(4,24,6),.010*t.ru(4,24,7))); tr=(1-sm(.0006,.0022,e2))*sm(.35,1.1,t.ru(3,9,9)); c=mi(c,[.012,.011,.010],tr*.9); c=mi(c,[.105,.095,.080],np.exp(-(e2/.008)**2)*tr.max()*sm(.35,1.1,t.ru(3,9,9))*.18)
    grava('asfalto_velho',t,c,.0016*ex*(.4+.6*H)-.0020*bur-.0050*tr+.0006*t.ru(10,60,12),.88-.12*ex+.03*t.ru(4,16,13))
def decal(n,seed,m,base,ladrilho,bordas):
    t=T(1024,m); r=np.random.default_rng(seed); w=.006*t.ru(5,30,seed)+.0015*t.ru(40,160,seed+1); a,b=bordas; q=np.maximum(np.abs(t.x-.5)/a,np.abs(t.y-.5)/b); d=np.minimum(a-np.abs(t.x-.5),b-np.abs(t.y-.5))*m+w*m*.35; al=sm(0,.004,d); e,i,rr=t.vor(int(m/ladrilho),1.,seed+2); H=rr.random(int(m/ladrilho)**2).astype(f4)[i]; pe=sm(.0003,.0016,e); g=t.foto('asfalto_h',m/2 if m>1.5 else m); c=np.array(base,f4)*g*(.80+.5*H*pe)[...,None]*(1+.10*t.ru(2,6,seed+3))[...,None]
    pi=(1-sm(.018,.034,np.abs(d-.016)+.006*t.ru(8,40,seed+4)))*al; c=mi(c,[.011,.011,.012],pi*.85); grava(n,t,c,(.0050*sm(0,.012,d)+.0010*pe*H+.0025*t.ru(2,5,seed+5)*.4)*al-.0012*pi,(.84-.10*pe)*(1-pi)+.42*pi,alfa=np.maximum(al,0),alt=0)
if quer('remendo_a'): decal('remendo_a',21,2.,[.034,.034,.036],.0085,(.44,.36))
if quer('remendo_b'): decal('remendo_b',31,2.,[.066,.063,.059],.012,(.30,.45))
if quer('trinca_piche'):      # 2ª versão: vala funda, beirada comida pedra a pedra, piche só no fundo e falhado. A altura vai junto: é ela que junta água
    t=T(2048,4.); y=(t.y-.5)*4; x=(t.x-.5)*4; ca=lambda s,o: o+.16*t.ru(1,3,s)[1024][None,:]+.040*t.ru(4,14,s+1)[1024][None,:]+.012*t.ru(20,80,s+2)[1024][None,:]; e,i,r=t.vor(400,1.,58); z=(r.random(400**2).astype(f4)[i]-.5); D=np.full_like(y,9.)
    for s,o in((41,-.25),(51,.55)): d=np.abs(y-ca(s,o))/(1.+.45*t.ru(3,12,s+7)[1024][None,:]).clip(.35,2); d=d+(0 if s==41 else .05*sm(.2,-.2,t.ru(1,3,57))); D=np.minimum(D,d)
    d=np.abs(x-(.3+.10*t.ru(1,3,61)[:,1024:1025]+.04*t.ru(5,20,62)[:,1024:1025]+.012*t.ru(20,80,67)[:,1024:1025])); en=(y>ca(41,-.25))&(y<ca(51,.55)); D=np.minimum(D,np.where(en,d,9.)); q=D+z*.010
    vala=sm(.011,.0025,q); beira=sm(.032,.008,q); pi=sm(.016,.007,q+.004*t.ru(30,120,68))*sm(-1.5,-.2,t.ru(3,12,64)); al=np.clip(vala+beira*.45+pi*.6,0,1)*sm(.05,.03,D); g=t.foto('asfalto_h',2.); c=np.array([.040,.038,.036],f4)*g; c=mi(c,[.010,.010,.011],pi*.92); c=mi(c,[.0035]*3,vala*(1-pi*.4)*.9); c=mi(c,[.085,.076,.062],sm(.6,1.6,t.ru(10,50,63))*(1-vala)*beira*.5)
    h=-.0090*vala-.0022*beira+.0010*pi*(1-vala)+.0008*z*(1-vala); grava('trinca_piche',t,c,h,.80-.34*pi+.05*t.ru(10,50,69),alfa=al,alt=1024)
if quer('calcada_geo'):
    t=T(4096,3.2); k=16; X,Y=t.x*k,t.y*k; iu,iv=np.floor(X).astype(int),np.floor(Y).astype(int); u,v=X-iu,Y-iv; i=iu+iv*k; L=.2; e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v))*L; r=np.random.default_rng(31); q=r.random((k*k,5)).astype(f4)[i]; gi=(iu+iv)%2; u2=np.where(gi==1,1-u,u); w=.012*t.ru(60,300,33); de=np.floor(u2*4)/4+.125-v+w*.5; esc=sm(-.006,.006,de); g=t.foto('grao_c',1.6)
    cl=np.array([.40,.385,.355],f4)*(.86+.22*q[...,:1]); pr=np.array([.050,.050,.053],f4)*(.8+.7*q[...,1:2]); c=cl*(1-esc[...,None])+pr*esc[...,None]; uso=sm(-.4,1.6,t.ru(4,14,34)); c=mi(c,[.17,.158,.140],uso*(.16+.16*esc)); c*=(.55+.45*g); top=sm(.0009,.0024,e+.0004*t.ru(80,300,35)); jt=np.array([.085,.076,.064],f4)*g; c=jt*(1-top[...,None])+c*top[...,None]; tr=np.zeros_like(e)
    A=r.random((k*k,2)).astype(f4)[i]; ln=np.abs((u-.5)*np.cos(A[...,0]*6.28)+(v-.5)*np.sin(A[...,0]*6.28)+(A[...,1]-.5)*.4+.02*t.ru(30,120,36))*L; tr=(1-sm(.0003,.0012,ln))*(q[...,2]>.90); c=mi(c,[.030,.027,.024],tr*.9); lasca=sm(.9,1.3,t.ru(40,140,37))*(1-sm(.004,.012,e))*top; c=mi(c,[.20,.185,.16],lasca*.8)
    incl=((q[...,3]-.5)*(u-.5)+(q[...,4]-.5)*(v-.5))*.0032; grava('calcada_geo',t,c,.0024*top+(incl+(q[...,1]-.5)*.0016)*top-.0014*lasca-.0015*tr+.00018*t.ru(60,300,38),.72-.12*uso*top+.16*(1-top))
if quer('cimento_gasto'):
    t=T(4096,3.6); k=3; X,Y=t.x*k,t.y*k; iu,iv=np.floor(X).astype(int),np.floor(Y).astype(int); u,v=X-iu,Y-iv; i=iu+iv*k; e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v))*1.2+.0008*t.ru(40,160,40); r=np.random.default_rng(41); q=r.random((9,3)).astype(f4)[i]; g=t.foto('grao_c',1.8); c=np.array([.245,.236,.218],f4)*(.50+.50*g)*(.93+.14*q[...,:1])*(1+.05*t.ru(3,10,42))[...,None]; e2,_,_=t.vor(5,.95,43,(.022*t.ru(3,20,44),.022*t.ru(3,20,45))); tr=(1-sm(.0004,.0016,e2))*sm(.1,.8,t.ru(2,6,46)); jt=1-sm(.0030,.0065,e)
    es,ii,rr=t.vor(420,1.,47); pd=rr.random((420**2,2)).astype(f4)[ii]; gasto=sm(.5,1.7,t.ru(4,14,48)); pe=sm(.0004,.0016,es)*gasto; c=c*(1-.55*pe[...,None])+np.array([.27,.25,.22],f4)*(.55+.8*pd[...,:1])*pe[...,None]*.55; chi=sm(2.55,2.75,t.ru(30,70,49)); c=mi(c,[.075,.070,.066],chi*.75); c=mi(c,[.036,.032,.027],np.maximum(tr*.9,jt*.85)); c=mi(c,c*.72,np.exp(-(e/.03)**2)*.6*sm(-.5,1.2,t.ru(5,20,50)))
    grava('cimento_gasto',t,c,-.0055*jt-.0025*tr-.0011*gasto+.0010*pe*pd[...,1]+.00016*t.ru(100,500,51)+.0004*chi+(q[...,1]-.5)*.002,.84-.10*(1-gasto)+.05*tr)
if quer('reboco'):
    t=T(2048,3.); g=t.foto('reboco',1.5); c=.8*g**.55*(1+.02*t.ru(3,9,61))[...,None]; e,_,_=t.vor(4,.95,62,(.02*t.ru(3,18,63),.02*t.ru(3,18,64))); tr=(1-sm(.0005,.0022,e))*sm(.7,1.4,t.ru(2,6,65)); c=mi(c,[.30,.28,.25],tr*.8); rolo=t.ru(90,260,66); grava('reboco',t,c,.00022*rolo+.0009*t.ru(4,14,67)-.0015*tr,.78+.03*rolo,neutro=.72,alt=1024)
if quer('pastilha'):
    t=T(2048,1.2); k=48; X,Y=t.x*k,t.y*k; iu,iv=np.floor(X).astype(int),np.floor(Y).astype(int); u,v=X-iu,Y-iv; i=iu+iv*k; e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v))*.025; cu,cv_=np.abs(u-.5)*.025,np.abs(v-.5)*.025; e=np.where((cu>.0085)&(cv_>.0085),np.minimum(e,.0125-np.hypot(cu-.0085,cv_-.0085)-.0085+.0085),e); r=np.random.default_rng(71); q=r.random((k*k,5)).astype(f4)[i]; top=sm(.0009,.0017,e); falta=q[...,4]<.0035; c=np.ones((2048,2048,3),f4)*(.80+.14*(q[...,:1]-.5)); re=np.array([.50,.485,.455],f4)*(1+.10*t.ru(8,40,72))[...,None]; tt=top*(~falta); c=re*(1-tt[...,None])+c*tt[...,None]; aba=1-sm(.0012,.0050,e)
    incl=((q[...,1]-.5)*(u-.5)+(q[...,2]-.5)*(v-.5))*.00055; grava('pastilha',t,c,.0016*tt-.0004*aba*tt+incl*tt,.16*tt+.85*(1-tt)+.05*q[...,3]*tt,neutro=.72,alt=1024)
if quer('granito'):
    t=T(2048,1.8); k=3; X,Y=t.x*k,t.y*k; iu,iv=np.floor(X).astype(int),np.floor(Y).astype(int); u,v=X-iu,Y-iv; i=iu+iv*k; e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v))*.6; r=np.random.default_rng(81); q=r.random((9,4)).astype(f4)[i]; a,ia,ra=t.vor(420,1.,82); b,ib,rb=t.vor(170,1.,83); ga=ra.random(420**2).astype(f4)[ia]; gb=rb.random(170**2).astype(f4)[ib]; c=np.ones((2048,2048,1),f4)*(.70+.30*ga[...,None])*(.82+.30*gb[...,None]); pr=((ga>.86)|((gb>.90)&(ga>.35))).astype(f4); pr=cv2.GaussianBlur(pr,(0,0),.7); c=c*(1-.80*pr[...,None])*(.95+.10*q[...,:1])*np.ones(3,f4); top=sm(.0008,.0016,e); c=mi(c,[.16,.155,.15],1-top)
    grava('granito',t,c,.0015*top+((q[...,1]-.5)*(u-.5)+(q[...,2]-.5)*(v-.5))*.0009*top,.09+.05*pr*top+.55*(1-top)+.02*np.clip(t.ru(3,12,84),0,2),neutro=.60,alt=1024)
if quer('concreto'):
    t=T(2048,2.4); g=t.foto('concreto',2.4); tab=np.floor(t.x*16).astype(int); fx=(t.x*16)%1; r=np.random.default_rng(91); q=r.random((16,3)).astype(f4)[tab]; em=np.minimum(fx,1-fx)*.15; veio=t.ru(3,9,92)*0; w=cv2.resize(np.random.default_rng(93).standard_normal((64,2048)).astype(f4),(2048,2048),interpolation=cv2.INTER_CUBIC); w=cv2.GaussianBlur(np.pad(w,16,mode='wrap'),(0,0),1.3)[16:-16,16:-16]; w=w*sm(0,.06,t.y)*sm(1,.94,t.y); rr=np.random.default_rng(94); b=np.zeros_like(em); bx=rr.random((430,3)); [cv2.ellipse(b,(int((x+ox)*2048),int((y+oy)*2048)),(int(1+5*z**3),int(1+4*z**3)),0,0,360,1.,-1,cv2.LINE_AA) for x,y,z in bx for ox in(-1,0,1) for oy in(-1,0,1) if -.01<x+ox<1.01 and -.01<y+oy<1.01]; hz=np.minimum(t.y,1-t.y)*2.4; jh=1-sm(.002,.005,hz); c=.8*g**.6*(.93+.14*q[...,:1])*(1+.045*w)[...,None]*(1+.05*t.ru(2,7,95))[...,None]; ri=1-sm(.0008,.0028,em); c=mi(c,[.42,.41,.39],np.maximum(ri*.45,jh*.6)); c=mi(c,[.22,.21,.20],b*.85); grava('concreto',t,c,.0008*(q[...,1]-.5)+.0018*ri*(q[...,2]>.4)-.0030*jh-.0050*b+.00022*w,.82+.03*w-.05*q[...,2],neutro=.66,alt=1024)
def masc(n,a,q=90): cv2.imwrite(f'{S}/M_{n}.jpg',(np.clip(a,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,q]); print('mascara',n,a.shape[::-1],f'media {np.clip(a,0,1).mean():.2f}',flush=True)
if quer('mascaras'):
    t=T(2048,2.); r=np.random.default_rng(101); a=np.zeros((2048,2048),f4); y=t.y      # escorrido: topo da imagem é o peitoril; 2 m de largura por 3 m de altura
    for p in range(150): x0=r.random()*2048; l=2+26*r.random()**2.2; c=.12+.88*r.random()**1.6; f=.15+.55*r.random()**2; x=(x0+np.cumsum(r.standard_normal(2048))*.16+7*np.sin(np.arange(2048)/(120+200*r.random())+r.random()*6))[:,None]; d=(np.arange(2048)[None]-x+1024)%2048-1024; ll=l*(1+.7*np.arange(2048)[:,None]/2048); a+=np.exp(-(d/ll)**2)*f*sm(c,c*.25,y)
    a=1-np.exp(-a*1.05); a*=(.72+.28*np.clip(t.ru(6,40,102)*.5+.5,0,1)); a=np.maximum(a,.75*sm(.035,.0,y)*(.7+.3*t.ru(8,40,103))); masc('escorrido',a*sm(1.,.86,y))
    r4=T(2048,4.); h=1-r4.y; b=sm(.34+.10*r4.ru(3,9,111),.02,h)**1.4; res=sm(1.2,1.9,r4.ru(50,170,112))*sm(.75,.15,h); b=np.maximum(b*(.65+.25*r4.ru(10,60,113)),res*.8); masc('rodape',cv2.resize(b,(2048,1024),interpolation=cv2.INTER_AREA))      # base da imagem = chão; 4 x 1 m
    o=T(1024,1.2); d=np.hypot(o.x-.5,o.y-.5)+.035*o.ru(2,8,121)*.7; ol=.60*sm(.34,.10,d)+.40*sm(.20,.12,d+.02*o.ru(5,20,122)); go=np.zeros_like(d)
    for p in range(46): an=r.random()*6.28; R=.10+.32*r.random(); s=.003+.012*r.random()**2; go=np.maximum(go,sm(s*1.2,s*.7,np.hypot(o.x-.5-R*np.cos(an),o.y-.5-R*np.sin(an)))*(.4+.6*r.random()))
    masc('oleo',np.maximum(ol*(.85+.15*o.ru(6,30,123)),go)*sm(.5,.42,np.maximum(np.abs(o.x-.5),np.abs(o.y-.5))))
    p=T(2048,12.); z=p.ru(2,7,131)+.30*p.ru(8,24,132)+.08*p.ru(30,120,133); masc('poca',z.argsort(axis=None).argsort().reshape(z.shape)/z.size)      # mapa de fundura: água onde a máscara passa de (1 - chuva)
    v=T(1024,1.); m=lambda z:np.clip(z*.17+.5,0,1); cv2.imwrite(f'{S}/M_variacao.png',(np.stack([m(v.ru(8,30,143)),m(v.ru(3,9,142)),m(v.ru(1,4,141))],-1)*255).astype(np.uint8)); print('variacao RGB')      # R grande, G média, B miúda
if quer('brita_detalhe'):      # 1 m, pedra por pedra: cada uma é um polígono próprio, sorteado sem encostar na vizinha, serrado em cima pelo pneu
    N=2048; t=T(N,1.); r=np.random.default_rng(205); G=80; gr={}; P=[]
    for R,tent in((5.7,900),(5.0,2600),(4.3,7000),(3.6,20000),(3.1,60000),(2.8,140000)):      # raio em mm, da maior para a menor
        for x,y,z in r.random((tent,3)):
            R1=(R+.6*(z-.5))/1000; a,b=int(x*G),int(y*G); ok=True
            for i in(-1,0,1):
                for j in(-1,0,1):
                    for X,Y,R2 in gr.get(((a+i)%G,(b+j)%G),()):
                        dx=abs(x-X); dy=abs(y-Y); dx=min(dx,1-dx); dy=min(dy,1-dy)
                        if dx*dx+dy*dy<(.875*(R1+R2))**2: ok=False; break
                    if not ok: break
                if not ok: break
            if ok: gr.setdefault((a,b),[]).append((x,y,R1)); P.append((x,y,R1))
    n=len(P); sd=np.full((N,N),-.004,f4); I=np.zeros((N,N),np.int32); inc=np.zeros((N,N),f4)
    for k,(x,y,R) in enumerate(P):      # distância até a borda do polígono, positiva dentro
        W=int(R*1.45*N)+3; cx,cy=int(x*N),int(y*N); ix=np.arange(cx-W,cx+W+1); iy=np.arange(cy-W,cy+W+1); dx=(ix/N-x)[None]; dy=(iy/N-y)[:,None]; th=r.random()*3.14; es=.74+.26*r.random(); u=dx*np.cos(th)+dy*np.sin(th); dy=(dy*np.cos(th)-dx*np.sin(th))/es; dx=u*np.sqrt(es); m=r.integers(4,8); an=(np.arange(m)+.75*r.random(m))/m*6.283+r.random()*6.283; af=R*(.80+.30*r.random(m)); q=np.min([D-(np.cos(A)*dx+np.sin(A)*dy) for A,D in zip(an,af)],0)
        q=np.minimum(q,R*1.20-np.hypot(dx,dy)).astype(f4); s=np.ix_(iy%N,ix%N); M=q>sd[s]; sd[s]=np.where(M,q,sd[s]); I[s]=np.where(M,k,I[s]); inc[s]=np.where(M,((dx*np.cos(an[0])+dy*np.sin(an[0]))*(r.random()*.16)),inc[s])
    v=r.random((n,5)).astype(f4); al=v[:,0]; sd+=.00022*t.ru(150,420,206)-.00030; den=sm(-.00015,.00045,sd); fundo=(al<.10)      # 1 em 10 já soltou: sobra o buraco
    topo=.0011+.0010*al; hp=np.minimum(topo[I]+inc,.00015+np.clip(sd,0,1)*1.9)+.00005*t.ru(200,700,207)
    e,i2,r2=t.vor(620,1.,208); gz=r2.random(620**2).astype(f4)[i2]; ar=(gz>.55)*sm(.0001,.0006,e)      # areia de 1 a 2 mm presa no piche
    piche=.00025*t.ru(20,90,209)+.00045*ar; bur=fundo[I]*den; h=np.where(den>0,piche*(1-den)+np.maximum(hp,piche)*den,piche)-bur*.0030
    pal=np.array([[.128,.124,.118],[.098,.099,.102],[.165,.158,.146],[.150,.128,.104],[.066,.067,.071],[.215,.208,.196]],f4); esc=np.searchsorted([.34,.60,.76,.86,.96],v[:,1]); cp=pal[esc]*(.78+.44*v[:,2:3]); mg=1+.13*t.ru(160,420,210)+.10*t.ru(500,1000,211); cr=t.vor(900,1.,212); cx=cr[2].random(900**2).astype(f4)[cr[1]]; mg=mg*np.where(cx>.93,1.55,np.where(cx<.09,.55,1.))      # cristal claro e mica escura
    gasto=sm(.0003,.0012,sd)*den; pc=np.array([.021,.020,.019],f4)*(1+.18*t.ru(30,200,213))[...,None]; pc=pc+ar[...,None]*np.array([.050,.046,.040],f4)*(gz-.4)[...,None]*1.6
    suj=(1-.55*(1-gasto))[...,None]; c=pc*(1-den[...,None])+cp[I]*mg[...,None]*suj*den[...,None]*1.12; filme=(sm(.55,1.5,t.ru(8,40,214)+.6*(v[:,3][I]-.5))*.62*den)[...,None]; c=c*(1-filme)+pc*filme; c=c*(1-.80*bur[...,None])      # filme de piche que ainda cobre parte das pedras
    pox=sm(-.0002,-.0014,sd); rug=.80*(1-den)+den*(.72-.14*gasto*v[:,4][I])-.16*pox*(1-ar)+.04*t.ru(100,400,215)
    c*=.071/c.mean(); print(n,'pedras; diametro de',round(min(p[2] for p in P)*2000,1),'a',round(max(p[2] for p in P)*2000,1),'mm; cobrem',round(float((sd>0).mean()),2)); grava('brita_detalhe',t,c,h,rug,q=88)
