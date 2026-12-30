"""Folha de estampas da mangueira e da aroeira-pimenteira. python3 duas_folhas.py manga|aroeira"""
import os,sys; ESP=sys.argv[1] if len(sys.argv)>1 else 'manga'; os.environ.update(ARV_SAIDA=f'/tmp/{ESP}/',ARV_PRE=f'T_{ESP}_'); os.makedirs(f'/tmp/{ESP}',exist_ok=True)
import folhas as f; from folhas import *; import ipe_folhas as I; g=np.random.default_rng(37); f.g=I.g=g
def lam(cx,cy,ang,L,W,cor,idade,z,pares=17,cl=(.26,.27,.09),brilho=.30,serra=0.,onda=1.):
    """folha comprida e lustrosa: nervura do meio clara, muitos pares finos, borda ondulada"""
    R=int(L*.56)+4; mx,my=cx+math.cos(ang)*L/2,cy+math.sin(ang)*L/2; x0,y0=max(int(mx-R),0),max(int(my-R),0); x1,y1=min(int(mx+R),N),min(int(my+R),N); Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); u=((X-cx)*math.cos(ang)+(Y-cy)*math.sin(ang))/L; v=(-(X-cx)*math.sin(ang)+(Y-cy)*math.cos(ang))/L-g.uniform(-.06,.06)*np.sin(np.clip(u,0,1)*math.pi); uu=np.clip(u,1e-4,1); w=W*.5*np.clip(np.sin(np.pi*uu**.88),0,1)**.80*(1-.30*ss(.78,1.,uu)); w=w*(1+.035*onda*np.sin(uu*34+g.uniform(0,6)))*(1+serra*((u*13)%1-.5)*ss(.15,.3,u)); d=np.where((u<=0)|(u>=1),-1,(w-np.abs(v))*L); a=np.clip(d+.5,0,1)
    for _ in range(g.poisson(.35 if idade<3 else 1.)): hx,hy,hr=g.uniform(.2,.85),g.uniform(-.7,.7)*W*.4,g.uniform(.006,.020); a=a*np.clip((np.hypot(u-hx,v-hy)-hr)*L+.5,0,1)
    nv=np.exp(-(v/(.0085*(1.3-u)))**2)*(u<.98); lat=np.abs(((u*pares-np.abs(v)*pares*.55)%1)-.5); nl=np.exp(-(lat/.075)**2)*ss(0,.03,w-np.abs(v)); no=gf(g.normal(size=X.shape),2.); no/=no.std(); gm=gf(g.normal(size=X.shape),24); gm/=gm.std(); dom=np.clip(lat*2,0,1); C=np.array(cor)*g.uniform(.86,1.14)*(1+.10*gm+.07*dom)[...,None]; cl=np.array(cl); C=C*(1-nv[...,None]*.75)+cl*nv[...,None]*.75; C=C*(1-nl[...,None]*.20)+cl*nl[...,None]*.20
    sc=ss(g.uniform(.90,1.02),1.10,u+.04*gm) if idade==0 else ss(.45,.95,u*.6+.30*gm+.2) if idade==1 else 0*u; mancha=ss(2.45,2.6,gm*1.1+.4*no)*(idade<3); sc=np.clip(np.maximum(sc,mancha*.8),0,1); C=C*(1-sc[...,None])+np.array([.18,.095,.045])*sc[...,None]; rg=brilho+.10*(1-dom)+.35*sc+(.3 if idade==3 else 0); lz=np.clip(C*np.array([4.4,3.9,1.4]),0,1)*(1-nv[...,None]*.78)*(1-nl[...,None]*.30); I.pinta(x0,y0,x1,y1,a.astype(np.float32),np.clip(C,0,1).astype(np.float32),(z+dom*L*.006-nv*L*.010+.25*no+3.5*onda*np.sin(u*34)*np.clip(np.abs(v)/np.maximum(w,1e-3),0,1)**2).astype(np.float32),rg.astype(np.float32),lz.astype(np.float32))
MV=[(.030,.066,.016),(.038,.080,.018),(.026,.056,.015)]
def manga():
    """tufo da ponta: 9 a 12 folhas em roda, de 18 a 28 cm; folha nova sai cor de cobre"""
    mm=1.92
    def tufo(cx,cy,cores,idade,n=11):
        c=np.array([cx,cy+300.]); risco([c+[0,190],c],mm*4,mm*3.4,(.10,.095,.045),1.)
        for i in np.argsort(-np.abs(np.arange(n)-(n-1)/2)): t=(i-(n-1)/2)/((n-1)/2); L=mm*g.uniform(200,265)*(1-.14*abs(t)); an=-math.pi/2+t*1.95+g.normal(0,.06); p=c+np.array([math.cos(an),math.sin(an)])*mm*14; risco([c,p],mm*1.7,mm*1.3,(.17,.16,.06),3.); lam(*p,an,L,.235*g.uniform(.9,1.1),cores[g.integers(0,len(cores))],idade if g.random()>.10 else min(idade+1,3),4+4*(1-abs(t)))
    tufo(*casa('f_verde1',0,0,1024,1024),MV,0); tufo(*casa('f_verde2',1024,0,1024,1024),MV[1:],0,10); tufo(*casa('f_verde3',2048,0,1024,1024),MV[:2],0,12); tufo(*casa('f_nova',3072,0,1024,1024),[(.23,.075,.035),(.30,.115,.045),(.20,.10,.035)],2,9); tufo(*casa('f_mista',0,1024,1024,1024),[(.12,.115,.025),MV[0],(.33,.23,.035)],1,10); tufo(*casa('f_seca',1024,1024,1024,1024),[(.17,.095,.048),(.22,.13,.065)],3,8)
    x,y=casa('flor',2048,1024,1024,1024); risco([(x,y+500),(x+10,y+100),(x,y-460)],7,3,(.20,.09,.05),1.)       # panícula: mil florzinhas creme e rosa
    for i in range(46):
        q=i/46; b=np.array([x,y+330-q*760]); s=1 if i%2 else -1; l=(1-q)**.8*330+40; e=b+np.array([s*l,-l*.45]); risco([b,(b+e)/2+[0,8],e],3.2,1.6,(.27,.10,.06),2.)
        for _ in range(int(16+l*.16)): t=g.uniform(.15,1.05); p=b+(e-b)*t+g.normal(0,13,2); r=g.uniform(5,9); c=np.array([(.78,.70,.42),(.80,.52,.42),(.62,.60,.26)][g.integers(0,3)])*g.uniform(.8,1.1); risco([p,p+[.5,.5]],r,r,c,5+g.uniform(0,4))
    for i,(c1,c2) in enumerate((((.10,.17,.025),(.13,.20,.03)),((.52,.24,.03),(.42,.075,.03)))):               # a casca da fruta, verde e de vez
        x,y=casa('fruta_verde' if i==0 else 'fruta_madura',3072,1024+i*512,1024,512); V,U=np.mgrid[0:512,0:1024].astype(np.float32); v=1-V/512; u=U/1024; no=gf(g.normal(size=(512,1024)),(34,60),mode=('nearest','wrap')); no/=no.std(); k=ss(-.6,1.,np.cos(u*2*math.pi)+.35*no+.6*(v-.5)); C=np.array(c1)*(1-k[...,None])+np.array(c2)*k[...,None]; pt=np.zeros((512,1024)); pt[g.integers(0,512,2600),g.integers(0,1024,2600)]=1; pt=np.clip(gf(pt,1.5)*13,0,1); C=C*(1-pt[...,None]*.45)+np.array([.55,.46,.20])*pt[...,None]*.45; ma=ss(1.7,1.9,no); C=C*(1-ma[...,None]*.7)+np.array([.04,.028,.015])*ma[...,None]*.7; I.pinta(3072,1024+i*512,4096,1536+i*512,np.ones((512,1024),np.float32),C.astype(np.float32),(pt*2+no).astype(np.float32),(.36+.2*ma).astype(np.float32),(C*.3).astype(np.float32))
    MM=5.2                                                  # folha solta grande, para o que cai no chão
    for i,(n,c,a) in enumerate((('solta1',(.17,.095,.048),3),('solta2',(.40,.27,.04),2),('solta3',MV[1],0),('solta4',(.12,.115,.025),1))): x,y=casa(n,0,2048+i*400,1536,400); lam(x-560,y,0.,MM*230,.235,c,a,4); risco([(x-690,y+4),(x-560,y)],MM*1.6,MM*1.3,(.17,.13,.06),3.)
    x,y=casa('tapete',2048,2048,2048,2048)
    for q,a in zip(np.sqrt(g.random(88)),g.uniform(0,6.28,88)): b=g.uniform(0,6.28); k=g.random(); X,Y=x+q*840*math.cos(a),y+q*840*math.sin(a); L=g.uniform(270,390); lam(X-L/2*math.cos(b),Y-L/2*math.sin(b),b,L,.235,(.17,.095,.048) if k<.62 else (.38,.26,.04) if k<.88 else MV[1],3 if k<.62 else 2 if k<.88 else 0,g.uniform(1,12))
AV=[(.046,.100,.024),(.058,.120,.028),(.040,.088,.022)]
def aroeira():
    """folha de 7 a 13 folíolos com raque de asinha; cacho de pimenta-rosa"""
    mm=5.0
    def composta(cx,cy,cores,idade,n=5):
        b=np.array([cx,cy+490.]); L=mm*118; R=[b+np.array([10*math.sin(t*2),-t*L]) for t in np.linspace(0,1,30)]; risco(R,mm*1.3,mm*.8,(.25,.10,.06),2.)
        for i in range(n):
            q=.26+.70*i/(n-.4); p=R[int(q*29)]
            for s in (1,-1): lam(*p,-math.pi/2+s*(1.18-.30*q)+g.normal(0,.05),mm*g.uniform(52,64)*(1-.18*abs(q-.55)),.42*g.uniform(.92,1.08),cores[g.integers(0,len(cores))],idade if g.random()>.08 else min(idade+1,3),4+q*3,11,(.27,.27,.10),.38,.10,.35)
        lam(*R[-1],-math.pi/2+g.normal(0,.06),mm*66,.40,cores[0],idade,9,11,(.27,.27,.10),.38,.10,.35)
    composta(*casa('f_verde1',0,0,1024,1024),AV,0); composta(*casa('f_verde2',1024,0,1024,1024),AV[1:],0,4); composta(*casa('f_verde3',2048,0,1024,1024),AV,0,5); composta(*casa('f_nova',3072,0,1024,1024),[(.16,.17,.04),(.22,.12,.05)],0,4); composta(*casa('f_mista',0,1024,1024,1024),[(.15,.13,.03),AV[0],(.36,.20,.04)],1); composta(*casa('f_seca',1024,1024,1024,1024),[(.19,.10,.055)],3,4)
    def cacho(nome,X,cores,r0,r1,dens):
        x,y=casa(nome,X,1024,1024,1024); risco([(x,y+490),(x,y-440)],6,2.5,(.17,.12,.06),1.); P=[]
        for i in range(30):
            q=i/30; b=np.array([x,y+330-q*740]); s=1 if i%2 else -1; l=(1-q)**.7*300+50; e=b+np.array([s*l,-l*.6]); risco([b,e],3,1.6,(.18,.12,.06),2.); P+=[b+(e-b)*g.uniform(.2,1.05)+g.normal(0,20,2) for _ in range(int(dens*(.4+l/300)))]
        for p in P:
            r=g.uniform(r0,r1); c=np.array(cores[g.integers(0,len(cores))])*g.uniform(.8,1.12); X0,Y0=int(p[0]-r-2),int(p[1]-r-2); m=int(2*r+4); yy,xx=np.mgrid[Y0:Y0+m,X0:X0+m].astype(np.float32); d=np.hypot(xx-p[0],yy-p[1]); a=np.clip(r-d+.5,0,1); h=np.sqrt(np.clip(1-(d/r)**2,0,1)); C=c*(.62+.45*h)[...,None]; po=np.exp(-((xx-p[0]-r*.1)**2+(yy-p[1]-r*.55)**2)/(r*.18)**2); C=C*(1-po[...,None]*.7)+np.array([.06,.03,.02])*po[...,None]*.7; I.pinta(X0,Y0,X0+m,Y0+m,a.astype(np.float32),np.clip(C,0,1).astype(np.float32),(6+h*r*.8+g.uniform(0,4)).astype(np.float32),np.full_like(a,.30),(C*.5).astype(np.float32))
    cacho('fruta',2048,[(.62,.045,.055),(.70,.10,.10),(.50,.03,.04)],10,14,15); cacho('flor',3072,[(.66,.64,.44),(.60,.62,.36),(.72,.70,.55)],5,9,24)
    x,y=casa('tapete',2048,2048,2048,2048)
    for q,a in zip(np.sqrt(g.random(230)),g.uniform(0,6.28,230)): b=g.uniform(0,6.28); k=g.random(); X,Y=x+q*860*math.cos(a),y+q*860*math.sin(a); L=g.uniform(95,130); lam(X-L/2*math.cos(b),Y-L/2*math.sin(b),b,L,.42,(.19,.10,.055) if k<.6 else (.40,.24,.04) if k<.85 else AV[1],3 if k<.6 else 2 if k<.85 else 0,g.uniform(1,9),11,(.27,.27,.10),.4,.10,.35)
    for q,a in zip(np.sqrt(g.random(150)),g.uniform(0,6.28,150)): X,Y=x+q*800*math.cos(a),y+q*800*math.sin(a); r=g.uniform(7,10); risco([(X,Y),(X+.6,Y)],r,r,np.array([.55,.05,.05])*g.uniform(.5,1.1),14.)
if __name__=='__main__':
    dict(manga=manga,aroeira=aroeira)[ESP](); f.SAI=os.environ['ARV_SAIDA']; grava(); [os.replace(f.SAI+x,f.SAI+x.replace('T_sib_',f'T_{ESP}_')) for x in os.listdir(f.SAI) if x.startswith('T_sib_')]
