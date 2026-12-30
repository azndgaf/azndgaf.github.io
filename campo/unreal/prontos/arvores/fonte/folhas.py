"""Folha de estampas da sibipiruna, desenhada folíolo por folíolo: cor com recorte, relevo (OpenGL), brilho e quanto de luz passa. python3 folhas.py
Medidas: Embrapa (8 a 9 pares de pinas mais uma, 11 a 13 pares de folíolos) e ESALQ (folha de 20 a 25 cm, folíolo de 10 a 12 mm)."""
import numpy as np,math,os; from PIL import Image; from scipy.ndimage import gaussian_filter as gf,distance_transform_edt,binary_erosion
SAI=os.environ.get('ARV_SAIDA','/tmp/arv/'); N=4096; g=np.random.default_rng(11)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
COR=np.zeros((N,N,3),np.float32); ALF=np.zeros((N,N),np.float32); ALT=np.zeros((N,N),np.float32); RUG=np.full((N,N),.5,np.float32); LUZ=np.zeros((N,N,3),np.float32)
VERDE=[(.060,.118,.022),(.050,.102,.020),(.074,.135,.026),(.062,.120,.030)]; NOVA=(.150,.235,.040); AMAR=(.42,.30,.035); SECA=(.215,.120,.050)
def pinta(x0,y0,x1,y1,alfa,cor,alt,rug,luz):
    """alfa sobre o que já está; tudo em pontos da folha"""
    s=(slice(y0,y1),slice(x0,x1)); a=alfa[...,None]; COR[s]=COR[s]*(1-a)+cor*a; LUZ[s]=LUZ[s]*(1-a)+luz*a; ALT[s]=np.where(alfa>.5,alt,ALT[s]); RUG[s]=RUG[s]*(1-alfa)+rug*alfa; ALF[s]=np.maximum(ALF[s],alfa)
def foliolo(cx,cy,ang,L,W,cor,idade,z=0.,lado=1):
    """um folíolo: losango comprido de base torta, nervura fora do meio, borda um nada enrolada, furo e ponta seca de vez em quando"""
    R=int(L*.62)+3; x0,y0=int(cx+math.cos(ang)*L/2)-R,int(cy+math.sin(ang)*L/2)-R; x0,y0=max(x0,0),max(y0,0); x1,y1=min(x0+2*R,N),min(y0+2*R,N); 
    if x1-x0<4 or y1-y0<4: return
    Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); dx,dy=X-cx,Y-cy; u=(dx*math.cos(ang)+dy*math.sin(ang))/L; v=(-dx*math.sin(ang)+dy*math.cos(ang))*lado/L; v=v-.05*np.sin(np.clip(u,0,1)*math.pi)
    uu=np.clip(u,1e-4,1); w1=W*(uu**.46)*(1-uu)**.50*1.55; w2=W*((uu+.02)**.62)*(1-uu)**.42*1.60; h=np.where(v>0,w1,w2); d=(h-np.abs(v))*L; d=np.where((u<=0)|(u>=1),-1,d); a=np.clip(d+.5,0,1); 
    if idade<2 and g.random()<.035: hx,hy,hr=g.uniform(.25,.8),g.uniform(-.1,.1),g.uniform(.05,.12); a=a*np.clip((np.hypot(u-hx,v-hy)-hr)*L+.5,0,1)
    nv=np.exp(-(v/.016)**2)*(u<.96); lat=np.abs(((u*8.5-np.abs(v)*5.5)%1)-.5); nl=np.exp(-((lat-.0)/.12)**2)*ss(0,.06,h-np.abs(v)); dom=1-np.clip(np.abs(v)/np.maximum(h,1e-3),0,1)**2.2
    c=np.array(cor,np.float32)*g.uniform(.84,1.18)*np.array([g.uniform(.92,1.10),1,g.uniform(.9,1.1)]); C=c*(1+.10*dom[...,None]-.10*nl[...,None]); C=C*(1-nv[...,None]*.30)+np.array([.20,.24,.08])*nv[...,None]*.42*(1 if idade<3 else .5); sb=0
    if idade==0 and g.random()<.10: sb=ss(g.uniform(.72,.9),1.,u)
    if idade==1: sb=ss(.55,1.,u+.25*np.abs(v)/W+g.uniform(-.25,.15))
    if idade==2: sb=ss(.9,1.,u+g.uniform(-.2,.05))
    if np.ndim(sb): C=C*(1-sb[...,None])+np.array(SECA)*g.uniform(.8,1.2)*sb[...,None]
    al=z+ (dom*.9-nv*.55-nl*.16)*L*.035; rg=(.40 if idade<2 else .50 if idade==2 else .78)+.10*nl+.08*(1-dom); lz=np.clip(C*np.array([5.6,4.7,1.5])*(.80+.35*dom[...,None]),0,1)*(1-nv[...,None]*.72)*(1-.42*nl[...,None])*(1 if idade<3 else .5); pinta(x0,y0,x1,y1,a.astype(np.float32),C.astype(np.float32),al,rg,lz.astype(np.float32))
def risco(p,r0,r1,cor,z=2.,rug=.6):
    """nervura e pedicelo: cápsulas em fila"""
    p=np.asarray(p,float)
    p=np.clip(p,3,N-4)
    for i,(a,b) in enumerate(zip(p[:-1],p[1:])):
        r=max(r0+(r1-r0)*i/len(p),.8); x0,y0=np.maximum(np.floor(np.minimum(a,b)-r-2).astype(int),0); x1,y1=np.minimum(np.ceil(np.maximum(a,b)+r+2).astype(int),N); Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=b-a; t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/max(d@d,1e-6),0,1); q=np.hypot(X-a[0]-t*d[0],Y-a[1]-t*d[1]); al=np.clip(r-q+.5,0,1); k=np.sqrt(np.clip(1-(q/r)**2,0,1)); pinta(x0,y0,x1,y1,al.astype(np.float32),(np.array(cor)*(.75+.35*k[...,None])).astype(np.float32),z+k*r*.7,np.full_like(al,rug),(np.array(cor)*np.ones((*al.shape,3))*.35).astype(np.float32))
def pina(base,ang,L,cor,idade,mm,z=0.,curva=0.,falta=0.):
    n=13 if L>75*mm else 11; t=np.linspace(0,1,n*2+1); th=ang+curva*t; P=[np.array(base,float)]
    for k in th[1:]: P.append(P[-1]+np.array([math.cos(k),math.sin(k)])*L/(n*2))
    P=np.array(P); fl=[]
    for i in range(n):
        for s in (1,-1): j=min(2*i+1+(1 if s>0 else 0),2*n-1); q=(i+.5)/n; l=mm*11.6*(.72+.42*math.sin(math.pi*min(q*.9+.12,1)))*g.uniform(.92,1.07); fl.append((P[j],th[j]+s*(1.18-.30*q)+g.normal(0,.05),l,s))
    fl.append((P[-1],th[-1]+g.normal(0,.1),mm*10,1)); [foliolo(*c,a,l,.205*g.uniform(.92,1.08),cor,idade,z,s) for c,a,l,s in fl if g.random()>falta]; risco(P,mm*.55,mm*.28,(.12,.15,.045) if idade<2 else (.20,.13,.05),z+1.5)
def folha(cx,cy,mm,cor,idade,falta=0.,tam=225):
    """folha inteira de pé: 9 pares de pinas e uma na ponta"""
    L=tam*mm; n=9; b=np.array([cx,cy+L/2]); pe=.17; cv=g.uniform(-.10,.10); t=np.linspace(0,1,40); R=np.stack([b[0]+cv*L*np.sin(t*1.5)**2*.5,b[1]-t*L*.60],-1); at=lambda q:R[int(q*39)]
    for i in range(n):
        q=pe+(1-pe)*i/(n-.3)
        for s in (1,-1): pl=mm*(98-34*abs(i/(n-1)-.42)**1.3*1.5-16*(i==0))*g.uniform(.94,1.05); pina(at(min(q+.012*s,1)),-math.pi/2+s*(1.20-.46*i/n)+g.normal(0,.04),pl,cor if g.random()>.06 else [c*1.25 for c in cor],idade if g.random()>.05 else min(idade+1,3),mm,g.uniform(0,3),-s*g.uniform(.08,.32),falta)
    pina(R[-1],-math.pi/2+g.normal(0,.1),mm*82,cor,idade,mm,1.,g.uniform(-.1,.1),falta); risco(R,mm*1.25,mm*.6,(.13,.15,.05) if idade<2 else (.20,.13,.055),4.)
def flor(cx,cy,r,z=6.,nova=1.):
    for k in range(5):
        a=k*2*math.pi/5+g.uniform(-.2,.2); q=np.array([math.cos(a),math.sin(a)]); R=int(r*1.2)+2; x0,y0=int(cx-R),int(cy-R); 
        if x0<0 or y0<0 or x0+2*R>=N or y0+2*R>=N: return
        Y,X=np.mgrid[y0:y0+2*R,x0:x0+2*R].astype(np.float32); u=((X-cx)*q[0]+(Y-cy)*q[1])/r; v=(-(X-cx)*q[1]+(Y-cy)*q[0])/r; w=.40*np.clip(u,1e-3,1)**.8*np.clip(1.02-u,0,1)**.28*1.45; on=.03*np.sin(u*22+k)*u; d=(w-np.abs(v+on))*r; al=np.where((u>0)&(u<1.02),np.clip(d+.5,0,1),0); c=np.array([.92,.61,.020])*g.uniform(.86,1.06)*nova; C=c*(1-.22*np.exp(-(v/.03)**2)[...,None])*(1-.18*np.clip(1-u*3,0,1)[...,None]); C[...,0]+=.0; 
        if k==0: m=np.exp(-((u-.45)/.2)**2-(v/.10)**2)[...,None]; C=C*(1-m*.7)+np.array([.55,.10,.01])*m*.7
        pinta(x0,y0,x0+2*R,y0+2*R,al.astype(np.float32),C.astype(np.float32),z+np.clip(1-np.abs(v)/np.maximum(w,1e-3),0,1)*r*.12+2*np.sin(v*30),np.full_like(al,.55),(np.clip(C*np.array([1.1,1.35,6]),0,1)).astype(np.float32))
    for k in range(7): a=g.uniform(0,6.28); l=r*g.uniform(.35,.6); risco([(cx,cy),(cx+l*math.cos(a)*.6,cy+l*math.sin(a)*.6),(cx+l*math.cos(a),cy+l*math.sin(a))],r*.030,r*.02,(.62,.30,.03),z+r*.16); risco([(cx+l*math.cos(a),cy+l*math.sin(a)),(cx+l*1.06*math.cos(a),cy+l*1.06*math.sin(a))],r*.055,r*.05,(.36,.14,.02),z+r*.2)
def cacho(cx,cy,w,h):
    """cacho em cone, de pé: aberto embaixo, botão em cima"""
    risco([(cx,cy+h/2),(cx+4,cy),(cx,cy-h/2)],w*.022,w*.008,(.16,.13,.04),1.)
    F=[]
    for i in range(92): q=(i/92)**.85; y=cy+h*.40-q*h*.88; r=w*.40*(1-q)**.62; a=g.uniform(-1,1); x=cx+a*r; yy=y-abs(a)*r*.18; F.append((x,yy,q)); risco([(cx,y+w*.05),(x,yy)],w*.007,w*.005,(.22,.18,.05),2.)
    for k in g.permutation(92):
        x,yy,q=F[k]
        if q<.66: flor(x,yy,w*.105*g.uniform(.85,1.1),z=5+g.uniform(0,8),nova=g.uniform(.86,1.05))
        else: rr=w*(.030-.018*(q-.66)/.34); risco([(x,yy),(x,yy-rr)],rr,rr*.7,(.46,.30,.035),6.)
def vagem(cx,cy,L,W):
    Y,X=np.mgrid[int(cy-L/2):int(cy+L/2),int(cx-W):int(cx+W)].astype(np.float32); u=(Y-cy)/L+.5; v=(X-cx)/W+.12*np.sin(u*3); w=.46*np.clip(u,1e-3,1)**.35*np.clip(1-u,0,1)**.45*1.7; al=np.clip((w-np.abs(v))*W+.5,0,1); sem=sum(np.exp(-((u-k)/.075)**2-(v/.24)**2) for k in (.25,.45,.65,.80)); ru=gf(g.normal(size=X.shape),(3,9)); ru/=ru.std(); C=np.array([.120,.066,.034])*(1+.14*ru+.25*sem)[...,None]; borda=ss(.10,.0,w-np.abs(v)); C=C*(1-.4*borda[...,None]); pinta(int(cx-W),int(cy-L/2),int(cx-W)+X.shape[1],int(cy-L/2)+X.shape[0],al.astype(np.float32),C.astype(np.float32),sem*W*.16+ru*.8+borda*4,np.full_like(al,.62),(C*.2).astype(np.float32))
# casas: x,y,w,h em pontos (4096)
CASA={}
def casa(n,x,y,w,h): CASA[n]=(x,y,w,h); return x+w/2,y+h/2
def tudo():
    mm=4.35
    for i,(n,c,i_,f) in enumerate((('f_verde1',VERDE[0],0,.0),('f_verde2',VERDE[2],0,.015),('f_verde3',VERDE[1],0,.03),('f_nova',NOVA,0,0.))): folha(*casa(n,i*1024,0,1024,1024),mm,c,i_,f)
    folha(*casa('f_amarela',0,1024,1024,1024),mm,AMAR,2,.14); folha(*casa('f_seca',1024,1024,1024,1024),mm,SECA,3,.42); folha(*casa('f_mista',2048,1024,1024,1024),mm,(.16,.17,.03),1,.10); cx,cy=casa('cacho',3072,1024,1024,1024); cacho(cx,cy,820,960)
    MM=10.4                                                  # pinas grandes, para galho que passa perto do rosto
    for i,(n,c,a) in enumerate((('p1',VERDE[0],0),('p2',VERDE[2],0),('p3',VERDE[1],0),('p4',NOVA,0))): x,y=casa(n,(i%4)*1024,2048,1024,512); pina((x-490,y),0.,MM*87,c,a,MM,0.,g.uniform(-.06,.06))
    x,y=casa('flor',0,2560,512,512); flor(x,y,205); [vagem(*casa(n,512+i*256,2560,256,512),470,105) for i,n in enumerate(('vagem1','vagem2'))]
    x,y=casa('tapete_ouro',1024,2560,1536,1536)              # o pó amarelo no chão, e o confete seco
    for _ in range(620): r=abs(g.normal(0,.42)); a=g.uniform(0,6.28); X,Y=x+r*700*math.cos(a),y+r*700*math.sin(a); 
    P=lambda s:[(x+s*640*r*math.cos(a),y+s*640*r*math.sin(a)) for r,a in zip(np.sqrt(g.random(900)),g.uniform(0,6.28,900)) if g.random()>r**2.2*.92]
    for q in P(1.05):
        if abs(q[0]-x)<735 and abs(q[1]-y)<735:
            if g.random()<.16: flor(*q,g.uniform(24,34),z=g.uniform(0,5),nova=g.uniform(.6,1))
            else: a=g.uniform(0,6.28); foliolo(*q,a,g.uniform(24,34),.30,np.array([.80,.46,.02])*g.uniform(.5,1.05),2,g.uniform(0,4))
    x,y=casa('tapete_seco',2560,2560,1536,1536)
    for q in P(1.05)+P(1.05)+P(.8):
        if abs(q[0]-x)<735 and abs(q[1]-y)<735: k=g.random(); foliolo(*q,g.uniform(0,6.28),g.uniform(22,34),.21,AMAR if k<.35 else SECA if k<.85 else VERDE[2],2 if k<.35 else 3,g.uniform(0,4))
    for _ in range(26): a=g.uniform(0,6.28); X,Y=x+g.uniform(-560,560),y+g.uniform(-560,560); risco([(X,Y),(X+60*math.cos(a),Y+60*math.sin(a)),(X+120*math.cos(a+.2),Y+120*math.sin(a+.2))],2.6,1.6,(.13,.085,.05),4.)
def grava():
    # a cor vaza para fora do recorte, para não dar franja escura ao longe
    m=ALF>.5; i=distance_transform_edt(~m,return_distances=False,return_indices=True); srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,0,1)**(1/2.4)-.055); C=np.where(m[...,None],COR/np.maximum(ALF,.5)[...,None],COR[i[0],i[1]]); L=np.where(m[...,None],LUZ,LUZ[i[0],i[1]]); H=gf(np.where(m,ALT,ALT[i[0],i[1]]),.7); dx=np.gradient(H,axis=1); dy=-np.gradient(H,axis=0); lm=lambda q:np.tanh(q*.55/.9)*.9; n=np.stack([-lm(dx),-lm(dy),np.ones_like(H)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); u8=lambda x:np.clip(x*255+.5,0,255).astype(np.uint8)
    Image.fromarray(np.dstack([u8(srgb(C)),u8(ALF)]),'RGBA').save(SAI+'T_sib_folha_cor.png'); Image.fromarray(u8(n*.5+.5)).save(SAI+'T_sib_folha_normal.jpg',quality=92); Image.fromarray(u8(srgb(L))).resize((2048,2048),3).save(SAI+'T_sib_folha_luz.jpg',quality=90); Image.fromarray(u8(np.dstack([np.ones_like(RUG),np.where(m,RUG,RUG[i[0],i[1]]),0*RUG]))).resize((2048,2048),3).save(SAI+'T_sib_folha_orm.jpg',quality=88)
    import json; json.dump({k:[x/N,1-(y+h)/N,(x+w)/N,1-y/N] for k,(x,y,w,h) in CASA.items()},open(SAI+'casas.json','w'))
if __name__=='__main__': tudo(); grava()
