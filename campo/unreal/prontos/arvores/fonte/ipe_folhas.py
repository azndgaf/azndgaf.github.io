"""Folha de estampas do ipê: folha em mão aberta (5 folíolos), vagem comprida, cacho em bola e tapete de flor em roxo, amarelo e branco."""
import os; os.environ.setdefault('ARV_SAIDA','/tmp/ipe/'); os.environ.setdefault('ARV_PRE','T_ipe_')
import folhas as f; from folhas import *; g=np.random.default_rng(23); f.g=g; N=4096
def lamina(cx,cy,ang,L,W,cor,idade,z):
    """folíolo grande: ponta fina, borda de serra rasa, nervura do meio funda, dez pares de lado, malha miúda, furo de bicho"""
    R=int(L*.56)+4; mx,my=cx+math.cos(ang)*L/2,cy+math.sin(ang)*L/2; x0,y0=max(int(mx-R),0),max(int(my-R),0); x1,y1=min(int(mx+R),N),min(int(my+R),N); Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); u=((X-cx)*math.cos(ang)+(Y-cy)*math.sin(ang))/L; v=(-(X-cx)*math.sin(ang)+(Y-cy)*math.cos(ang))/L; v=v-g.uniform(-.05,.05)*np.sin(np.clip(u,0,1)*math.pi); uu=np.clip(u,1e-4,1); w=W*1.66*uu**.60*(1-uu)**.72*(1-.22*np.exp(-((uu-.90)/.07)**2)); w=w*(1+.030*((u*26)%1-.5)*ss(.35,.6,u))
    d=np.where((u<=0)|(u>=1),-1,(w-np.abs(v))*L); a=np.clip(d+.5,0,1); buraco=0
    for _ in range(g.poisson(1.1 if idade<3 else 3)): hx,hy,hr=g.uniform(.2,.85),g.uniform(-.8,.8)*W*.5,g.uniform(.008,.030); q=np.hypot(u-hx,(v-hy)*g.uniform(.7,1.4))-hr*(1+.3*np.sin(np.arctan2(v-hy,u-hx)*g.integers(2,5)+g.uniform(0,6))); a=a*np.clip(q*L+.5,0,1); buraco=np.maximum(buraco,np.exp(-np.clip(q,0,1)/.010))
    nv=np.exp(-(v/(.012*(1.25-u)))**2)*(u<.97); lat=np.abs(((u*10.5-np.abs(v)*7.5)%1)-.5); nl=np.exp(-(lat/.045)**2)*ss(0,.05,w-np.abs(v)); no=f.gf(g.normal(size=X.shape),2.); no=no/no.std(); ma=np.clip(np.abs(no),0,1); gm=f.gf(g.normal(size=X.shape),22); gm/=gm.std(); dom=np.clip(lat*2,0,1)**.7
    c=np.array(cor)*g.uniform(.88,1.12); C=c*(1+.10*gm+.09*dom-.05*(1-ma))[...,None]; cl=np.array([.24,.27,.10]) if idade<2 else np.array([.34,.24,.10]); C=C*(1-nv[...,None]*.62)+cl*nv[...,None]*.62; C=C*(1-nl[...,None]*.26)+cl*nl[...,None]*.26; seco=ss(g.uniform(.86,1.0),1.06,u+.05*gm) if idade==0 else ss(.35,.9,u*.5+.25*gm+.8*np.abs(v)/np.maximum(w,1e-3)*.5) if idade==1 else 0*u; seco=np.clip(np.maximum(seco,np.asarray(buraco)*.8),0,1); C=C*(1-seco[...,None])+np.array([.20,.105,.045])*seco[...,None]
    alt=z+dom*L*.012-nv*L*.012-nl*L*.006+.35*no+gm*L*.004; rg=.46+.10*(1-dom)+.25*seco+(.2 if idade==3 else 0); lz=np.clip(C*np.array([5.0,4.4,1.5]),0,1)*(1-nv[...,None]*.7)*(1-nl[...,None]*.35); pinta(x0,y0,x1,y1,a.astype(np.float32),np.clip(C,0,1).astype(np.float32),alt.astype(np.float32),rg.astype(np.float32),lz.astype(np.float32))
def mao(cx,cy,mm,cor,idade,k=5):
    b=np.array([cx,cy+472.]); c=np.array([cx+g.uniform(-10,10),cy+190.]); risco([b,(b+c)/2+[6,0],c],mm*2.2,mm*1.6,(.16,.17,.06) if idade<2 else (.24,.15,.06),2.)
    for i in sorted(range(k),key=lambda i:-abs(i-(k-1)/2)): t=(i-(k-1)/2)/((k-1)/2); L=mm*(160-58*abs(t)**1.4)*g.uniform(.94,1.04); a=-math.pi/2+t*1.72+g.normal(0,.05); p=c+np.array([math.cos(a),math.sin(a)])*mm*(26-6*abs(t)); risco([c,p],mm*1.1,mm*.9,(.17,.18,.06) if idade<2 else (.24,.15,.06),3.); lamina(*p,a,L,.37*g.uniform(.92,1.06),cor,idade,4+3*(1-abs(t)))
CORES=dict(roxo=((.86,.36,.64),(.80,.48,.10)),amarelo=((.95,.67,.025),(.80,.36,.02)),branco=((.83,.80,.76),(.72,.52,.14)))
def trombeta(cx,cy,r,cor,z=6.):
    """flor de frente: cinco lobos crespos e a garganta funda"""
    c,gar=map(np.array,CORES[cor]); R=int(r*1.15)+2; x0,y0=int(cx-R),int(cy-R)
    if x0<0 or y0<0 or x0+2*R>=N or y0+2*R>=N: return
    Y,X=np.mgrid[y0:y0+2*R,x0:x0+2*R].astype(np.float32); th=np.arctan2(Y-cy,X-cx)+g.uniform(0,6); q=np.hypot(X-cx,(Y-cy)*g.uniform(.95,1.15))/r; lob=.70+.30*np.abs(np.cos(th*2.5))**.55+.030*np.sin(th*17)+.02*np.sin(th*29); d=(lob-q)*r; a=np.clip(d+.5,0,1); ve=np.abs(np.sin(th*12.5))**8*ss(.2,.9,q); fu=ss(.34,.10,q); C=c*(1-.20*ve-.16*np.abs(np.sin(th*2.5))**6+.10*np.sin(th*17)*ss(.5,1,q))[...,None]*g.uniform(.86,1.10); C=C*(1-ss(.46,.20,q)[...,None]*.8)+gar*ss(.46,.20,q)[...,None]*.8; C=C*(1-fu[...,None]*.72); pinta(x0,y0,x0+2*R,y0+2*R,a.astype(np.float32),np.clip(C,0,1).astype(np.float32),(z+r*.20*ss(.1,.7,q)+r*.03*np.sin(th*17)*q).astype(np.float32),np.full_like(a,.55),np.clip(C*np.array([1.15,1.3,1.3]),0,1).astype(np.float32))
def bola(cx,cy,r,cor):
    P=sorted([(r*.80*math.sqrt(g.random()),g.uniform(0,6.28)) for _ in range(34)],key=lambda p:-p[0]); [trombeta(cx+q*math.cos(a),cy+q*math.sin(a),r*g.uniform(.24,.30),cor,4+6*(1-q/r)) for q,a in P]
def tapete(cx,cy,cor):
    for q,a in zip(np.sqrt(g.random(230)),g.uniform(0,6.28,230)):
        if g.random()<q**2*.9: continue
        x,y=cx+q*440*math.cos(a),cy+q*440*math.sin(a); r=g.uniform(24,31); k=g.random()
        if k<.45: trombeta(x,y,r,cor,g.uniform(1,5))
        else:                                               # flor deitada, murcha
            b=g.uniform(0,6.28); c=np.array(CORES[cor][0])*g.uniform(.35,.95)*np.array([1,.95,.9]); foliolo(x,y,b,r*2.4,.34,c*(1-.5*(k>.85))+np.array([.10,.05,.02])*(k>.85),2,g.uniform(1,4))
def caida(cor):
    """pétala no chão, quatro idades lado a lado: fresca, mole, seca na borda, pisada. Veia fina, transparência suja, borda marrom roída"""
    ca,ga=map(np.array,CORES[cor]); T_=512; o=np.zeros((T_,4*T_,3)); V,U=np.mgrid[0:T_,0:T_]/T_; v=1-V
    for k in range(4):
        r=lambda sy,sx,s:(lambda a:a/a.std())(gf(np.random.default_rng(40+k*7+s).normal(size=(T_,T_)),(sy,sx),mode=('nearest','wrap'))); no=r(26,20,1); fi=r(3,2,2); tor=U+.006*r(40,30,3); ve=np.abs(np.sin(tor*math.pi*30+.6*np.sin(v*9)))**10*ss(.15,.5,v); rd=np.abs(np.sin(tor*math.pi*95+v*7))**14*ss(.5,.9,v)*.5; C=ca*(1+.07*no+.03*fi)[...,None]; C=C*(1-ve[...,None]*.24)*(1-rd[...,None]*.14); C=C*(1-ss(.42,.08,v)[...,None]*.6)+ga*ss(.42,.08,v)[...,None]*.6; cl=ss(.6,1.,v)*.16; C=C*(1-cl[...,None])+np.array([.92,.80,.84] if cor=='roxo' else [.96,.88,.55])*cl[...,None]
        id_=[0,.30,.62,.85][k]; bo=ss(1-.34*id_-.02,1.0,v+.055*no+.02*fi)*min(id_*1.5,1); mu=ss(1.9-2.1*id_,2.7-2.0*id_,no+.5*r(9,7,5)); mr=np.array([.30,.165,.085]); C=C*(1-.42*id_)+np.mean(ca)*.42*id_*np.array([.82,.62,.52]); C=C*(1-bo[...,None]*.85)+mr*bo[...,None]*.85; C=C*(1-mu[...,None]*.7)+mr*.72*mu[...,None]*.7
        if k==3: te=ss(.2,1.4,r(5,5,8)); C=C*(1-te[...,None]*.45)+np.array([.15,.115,.085])*te[...,None]*.45
        o[:,k*T_:k*T_+T_]=C
    Image.fromarray((np.clip(1.055*np.clip(o,1e-5,1)**(1/2.4)-.055,0,1)*255+.5).astype(np.uint8)).save(f'{SAI}T_ipe_caida_{cor}_cor.jpg',quality=93)
def tudo():
    mm=3.55
    for i,(n,c,a,k) in enumerate((('f_verde1',(.052,.100,.026),0,5),('f_verde2',(.066,.118,.030),0,5),('f_verde3',(.045,.088,.024),0,6),('f_nova',(.150,.200,.045),0,5))): mao(*casa(n,i*1024,0,1024,1024),mm,c,a,k)
    mao(*casa('f_amarela',0,1024,1024,1024),mm,(.44,.31,.045),2); mao(*casa('f_seca',1024,1024,1024,1024),mm,(.205,.115,.055),3); mao(*casa('f_mista',2048,1024,1024,1024),mm,(.17,.16,.04),1)
    for i in range(4): x,y=casa(f'vagem{i+1}',3072+i*256,1024,256,1024); p=[(x+18*math.sin(t*3+i),y-480+960*t) for t in np.linspace(0,1,24)]; risco(p,16,9,(.105,.062,.036),3.,.7); risco([(a-3,b) for a,b in p],2,2,(.05,.03,.02),14.)
    for i,c in enumerate(CORES): bola(*casa('bola_'+c,i*1024,2048,1024,1024),470,c); tapete(*casa('tapete_'+c,i*1024,3072,1024,1024),c)
    x,y=casa('tapete_folha',3072,3072,1024,1024)
    for q,a in zip(np.sqrt(g.random(46)),g.uniform(0,6.28,46)): k=g.random(); b=g.uniform(0,6.28); X,Y=x+q*400*math.cos(a),y+q*400*math.sin(a); lamina(X-60*math.cos(b),Y-60*math.sin(b),b,g.uniform(90,140),.38,(.20,.11,.05) if k<.7 else (.42,.30,.05),3 if k<.7 else 2,g.uniform(1,8))
    x,y=casa('petala',3072,2048,1024,512)                    # tira para vestir a trombeta de verdade: três cores, garganta embaixo, borda em cima
    for i,c in enumerate(CORES): X0=3072+i*340; h,w=512,340; V,U=np.mgrid[0:h,0:w].astype(np.float32); v=1-V/h; u=U/w; ca,ga=map(np.array,CORES[c]); ve=np.abs(np.sin(u*math.pi*10))**6; C=np.minimum(ca*1.12+np.array([.03,.07,.06]),1)*(1-.12*ve*ss(.2,.9,v)+.10*ss(.7,1,v)-.10*np.abs(np.sin(u*math.pi*5))**5)[...,None]; C=C*(1-ss(.45,.10,v)[...,None]*.55)+ga*ss(.45,.10,v)[...,None]*.55; pinta(X0,2048,X0+w,2560,np.ones((h,w),np.float32),np.clip(C,0,1).astype(np.float32),(ve*2.2+np.sin(u*60+v*9)*1.2*ss(.6,1,v)).astype(np.float32),np.full((h,w),.55,np.float32),np.clip(C*np.array([1.15,1.3,1.3]),0,1).astype(np.float32)); f.CASA['petala_'+c]=(X0+3,2048,w-6,512)
if __name__=='__main__':
    tudo(); grava(); i=Image.open(SAI+'T_sib_folha_cor.png').convert('RGB'); [i.crop((3072+k*340+3,2048,3072+k*340+337,2560)).resize((512,512),3).save(f'{SAI}T_ipe_flor_{c}_cor.jpg',quality=92) for k,c in enumerate(CORES)]; [caida(c) for c in CORES]; [os.replace(SAI+x,SAI+x.replace('T_sib_','T_ipe_')) for x in os.listdir(SAI) if x.startswith('T_sib_')]
