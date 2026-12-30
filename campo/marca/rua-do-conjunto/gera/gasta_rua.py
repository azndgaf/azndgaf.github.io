# do desenho limpo para a peça usada: cor, normal (OpenGL), orm e, onde acende, emissivo
import numpy as np,json,sys,os,subprocess
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,zoom,map_coordinates,maximum_filter
from artes_rua import A
S='../texturas/';os.makedirs('/tmp/r1',exist_ok=True);os.makedirs(S,exist_ok=True);TEC={'farmacia':'esmalte','padaria':'acrilico','barbearia':'recorte','barbearia-placa':'acrilico2','salao':'acm','acai':'adesivo','acai-vidro':'vidro','mercadinho':'lona','mercadinho-caixa':'acrilico2','tabacaria-aviso':'papel','tatuagem':'tabua','bazar':'lona','bar':'parede','bar-porta':'parede','borracharia':'tabua2','pneu':'pneu','estacao':'placa','estacao-plataforma':'placa','estacao-saida':'placa'}
def ruido(H,W,mm,px,sem,oit=5,est=(1,1)):
    r=np.random.default_rng(sem);o=np.zeros((H,W));a=1;t=0
    for k in range(oit):
        c=max(1.5,mm*px/2**k);h=max(2,int(H/(c*est[1]))+3);w=max(2,int(W/(c*est[0]))+3);n=r.random((h,w));y,x=np.mgrid[0:H,0:W];o+=a*map_coordinates(n,[y/(c*est[1])+.5,x/(c*est[0])+.5],order=1,mode='nearest');t+=a;a*=.55
    return o/t
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda c,d,m:c*(1-m[...,None])+np.array(d)*m[...,None]
h2=lambda s:np.array([int(s[i:i+2],16)/255 for i in(1,3,5)])
def escorre(m,L,px):
    o=m.copy();k=int(L*px);d=np.exp(-3/k);
    for y in range(1,len(m)): o[y]=np.maximum(m[y],o[y-1]*d)
    return gf(o,(0,1.2))
def gasta(id,tec):
    w,h,_=A[id];px=min(4096/w,1.8);W,H=round(w*px),round(h*px);subprocess.run(['rsvg-convert','-w',str(W),'-h',str(H),f'../vetor/{id}.svg','-o','/tmp/r1/_.png'],check=True)
    im=np.asarray(Image.open('/tmp/r1/_.png').convert('RGBA')).astype(float)/255;c=im[...,:3];a=im[...,3];sem=sum(map(ord,id));N=lambda mm,k=0,o=5,est=(1,1):ruido(H,W,mm,px,sem+k,o,est)
    y,x=np.mgrid[0:H,0:W];X=x/px;Y=y/px;alt=np.zeros((H,W));R=np.full((H,W),.5);M=np.zeros((H,W));O=np.ones((H,W));E=None
    borda=np.minimum(np.minimum(X,w-X),np.minimum(Y,h-Y));n1=N(600);n2=N(120,1);n3=N(18,2,3)
    if tec=='esmalte':
        R[:]=.16+.12*n2;furos=[(60,60),(w-60,60),(60,h-60),(w-60,h-60),(w/2,40),(w/2,h-40)];d=np.min([np.hypot(X-p,Y-q) for p,q in furos],0)
        q=sm(n2*.55+n3*.25+.62*np.exp(-d/38)+.34*np.exp(-borda/13),.76,.79);fo=maximum_filter(gf(q,2*px),int(7*px));fer=mix(np.ones((H,W,3))*h2('#4a2a1c'),h2('#8b4a24'),sm(n3,.4,.65))
        halo=np.clip(gf(q,5*px)*1.6,0,1)*(1-q);c=mix(c,h2('#a8683a'),halo*.55);es=escorre(q*sm(N(9,4,2,(1,40)),.5,.7),170,px)*(1-q);c=mix(c,h2('#9a5a30'),es*.5);c=c*(1-q[...,None])+fer*q[...,None];R=R*(1-q)+.85*q;alt=-q*1.2+n3*.05+n1*2.2;c=c*(.93+.1*n1[...,None])
        for p,s in furos: r=np.hypot(X-p,Y-s);t=sm(-r,-13,-11);c=mix(c,h2('#77716a'),t);R=R*(1-t)+.45*t;M=np.maximum(M,t);alt+=t*3*(1-(r/13)**2).clip(0)
    elif tec=='acrilico':
        R[:]=.22+.1*n2;v=np.zeros((H,W));nt=3;por=h/nt
        E=np.zeros((H,W));lt=w/3
        for j in range(3):
            for i in range(nt):
                f={(0,1):.06,(2,0):.42}.get((j,i),1.);cx=(j+.5)*lt;ds=np.maximum(np.abs(X-cx)-lt*.46,0);E+=f*np.exp(-((Y-(i+.5)*por)**2+ds**2)/(2*95**2));
                for s in(-1,1): v=np.maximum(v,(.95 if f<.5 else .45)*np.exp(-(((X-cx-s*lt*.46)/120)**2+((Y-(i+.5)*por+20)/60)**2)))
        q=np.clip(v*(.55+.8*n2),0,1);c=mix(c,h2('#d9a24a'),.10+.22*sm(n1,.4,.7));c=mix(c,h2('#5a3214'),sm(q,.35,.95)*.85);E=(.22+.78*np.clip(E,0,1.1))*(1-.85*sm(q,.35,.95))
        rng=np.random.default_rng(4);b=np.zeros((H,W))
        for _ in range(230):
            bx,by=int(rng.uniform(.02,.98)*W),int((1-abs(rng.normal(0,.028))-.012)*H);r=rng.uniform(2,5)*px;b[max(0,by-int(r)):by+int(r)//2+1,max(0,bx-int(r)):bx+int(r)]=rng.uniform(.4,.9)
        b=np.clip(gf(b,2.*px)*1.5,0,1);c=mix(c,h2('#2a1c12'),b*.75);E*=1-b*.8;fen=(np.abs(X-lt)<2.5)|(np.abs(X-2*lt)<2.5);c[fen]*=.45;E[fen]*=.4;alt=fen*-2.+n1*1.5-sm(q,.5,1)*1.5
        P=[(4080,0),(4010,150),(4060,260),(3950,430)]
        for(p,s),(p2,s2) in zip(P,P[1:]):
            t=np.clip(((X-p)*(p2-p)+(Y-s)*(s2-s))/((p2-p)**2+(s2-s)**2),0,1);l=np.hypot(X-p-t*(p2-p),Y-s-t*(s2-s))<2.2;c[l]=h2('#3b2a20');alt-=l*1.5
    elif tec in('acrilico2','papel'):
        R[:]=(.28 if tec!='papel' else .7)+.1*n2;c=mix(c,h2('#b5a888'),.05+.14*sm(n1,.45,.7));alt=n1*.8
        if tec=='papel': alt+=N(90,6)*3;c*=(.9+.13*n2)[...,None]
    elif tec=='acm':
        R[:]=.34+.12*n2;j=np.abs(X-w/2)<4;c[j]*=.35;alt=j*-4.+n1*1.5;s=escorre(sm(N(14,3,3,(1,30)),.62,.75)*(Y<20),420,px);c=mix(c,h2('#6d5b50'),s*.35)
    elif tec in('recorte','vidro','adesivo'):
        R[:]=.38+.15*n2;ris=sm(N(5,5,2,(1,26)),.73,.77)*sm(n1,.45,.65) ;fal=sm(n3*.5+n2*.5,.67,.69)
        if tec!='adesivo': a=a*(1-ris)*(1-fal)
        bo=sm(N(34,7,2),.68,.80);alt=a*.25+bo*1.6+n2*.4;c=mix(c,np.array([.93,.9,.84]),(.06 if tec=='recorte' else .13)*np.ones((H,W))+.12*sm(n1,.45,.7))
        if tec=='adesivo':
            for m0 in(w/3,2*w/3):
                j=np.abs(X-m0)<1.6;c[j]*=.6;alt+=(X>m0)*.4
            s=escorre(sm(N(12,8,3,(1,30)),.6,.74)*(Y<16),300,px);c=mix(c,h2('#5d5148'),s*.4);canto=(w-X)+(h-Y)*1.25;q=sm(-canto,-330,-326);c=mix(c,h2('#c9c2b2'),q*(.85+.1*n3));dob=np.exp(-((canto-338)/9)**2);c=mix(c,h2('#ece6dd'),dob*.9);alt+=dob*7;R=R*(1-q)+.8*q
    elif tec=='lona':
        R[:]=.46+.14*n2;passo=w/round(w/520);ang=0;ru=np.zeros((H,W))
        for k in range(round(w/520)+1):
            for y0,s in((28,1),(h-28,-1)):
                dx=X-min(max(k*passo,28),w-28);dy=(Y-y0)*s;r=np.hypot(dx,dy)+1;t=np.arctan2(dx,dy);ru+=np.sin(t*9+k*2.1+s)*np.exp(-r/210)*6;f=r<11;c[r<17]=.62;c[f]=.06;M=np.maximum(M,((r<17)&~f)*1.)
        alt=ru+N(420,9,3,(.5,2.2))*16+ruido(H,W,2.2,px,3,1)*.12
        bainha=np.abs(borda-48)<1.3;alt+=(borda<48)*.5-bainha*.8;c=c*(1-.13*bainha[...,None])
        sol=sm(Y,h*.75,0)*.16+.1*sm(n1,.4,.7);cz=c.mean(-1,keepdims=True);c=c*(1-sol[...,None])+(cz*.35+.62)*sol[...,None];s=escorre(sm(N(16,10,3,(1,30)),.56,.72)*(Y<40),h*.45,px);c=mix(c,h2('#4b463c'),s*.34);c=mix(c,h2('#6b6252'),.25*sm(Y,h*.86,h)*n2)
        if id=='mercadinho': # remendo: o telefone antigo tampado com um pedaço de lona de outro amarelo
            u,v=X-5560,Y-836;ang=.018;u,v=u+v*ang,v-u*ang;q=(np.abs(u)<470)&(np.abs(v)<98);c[q]=c[q]*.45+h2('#f3e27c')*.52;e=q&((np.abs(u)>455)|(np.abs(v)>83));c[e]*=.86;alt+=gf(q*1.,1.2)*2.4
    elif tec in('tabua','tabua2'):
        nb=4 if tec=='tabua' else 3;t=Y/(h/nb);i=np.floor(t);fr=t-i;des=np.array([.0,.13,-.09,.07])[i.astype(int)%4];vei=np.zeros((H,W))
        for k in range(nb): m0=i==k;vei+=m0*ruido(H,W,60,px,sem+40+k,5,(14,.35))
        nos=np.zeros((H,W));rng=np.random.default_rng(sem)
        for _ in range(7): p,s=rng.uniform(0,w),rng.uniform(0,h);nos=np.maximum(nos,np.exp(-(((X-p)/38)**2+((Y-s)/20)**2)))
        mad=mix(np.ones((H,W,3))*h2('#8a6238'),h2('#5b3b20'),sm(vei+nos*.5,.38,.72));mad=mix(mad,h2('#8d8577'),.35*sm(n1,.4,.65));mad*=(1+des)[...,None]
        base=h2('#D9C79C') if tec=='tabua' else h2('#1E4B7A');ft=sm(vei*.6+n2*.4+.25*np.exp(-borda/22)-nos*.1,.56 if tec=='tabua' else .585,.64 if tec=='tabua' else .635) ;tin=mix(np.ones((H,W,3))*base,base*.8,n2);tin=tin*(1-a[...,None])+c*a[...,None]
        c=mad*ft[...,None]+tin*(1-ft[...,None]);a=np.ones((H,W));fres=np.exp(-(np.minimum(fr,1-fr)*(h/nb)/3.2)**2);c*=(1-.75*fres)[...,None];O=1-.7*fres;R=.62+.25*ft;alt=-fres*6+(1-ft)*.8+vei*1.4+des*5
    elif tec=='parede':
        rol=ruido(H,W,4,px,8,2);pin=N(26,11,3,(9,.25));f=sm(n2*.45+n3*.2+N(300,12,3)*.35,.632,.655);a=a*(1-f)*(.88+.12*sm(pin,.3,.5));c=c*(.90+.17*pin[...,None]);c=mix(c,np.array([.8,.77,.7]),.10+.12*sm(n1,.45,.65));R[:]=.72;alt=a*.35+rol*.5+pin*.3
    elif tec=='pneu':
        f=sm(n2*.5+n3*.5,.66,.70);a=a*(1-f);c=c*(.85+.2*n3[...,None]);R[:]=.8;alt=a*.4
    elif tec=='placa':
        R[:]=.42+.12*n2;c=mix(c,h2('#8f8a80'),.05+.12*sm(n1,.45,.7)+.10*sm(Y,h*.2,0)*n2);s=escorre(sm(N(10,3,3,(1,30)),.66,.78)*(Y<14),260,px);c=mix(c,h2('#a39d90'),s*.25);alt=n1*.6
        for u in(.25,.5,.75) if w>4000 else(.5,): j=np.abs(X-w*u)<2.2;c[j]*=.45;alt-=j*3
    pot=lambda v:min((256,512,1024,2048,4096),key=lambda p:abs(np.log(p/v)));TW,TH=pot(W),pot(H);sv=lambda q,n,k: Image.fromarray((np.clip(q,0,1)*255+.5).astype('uint8')).resize((TW,TH),Image.LANCZOS).save(f'{S}T_rc_{id}_{n}',**k)
    gx=np.gradient(gf(alt,.8),axis=1)*px;gy=np.gradient(gf(alt,.8),axis=0)*px;n=np.stack([-gx,gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);J=dict(quality=90,subsampling=0)
    alfa=tec in('recorte','vidro','parede','pneu')
    if alfa:
        m=a>.02;k=gf(m*1.,6);viz=np.stack([gf(c[...,i]*m,6) for i in range(3)],-1)/np.maximum(k,1e-3)[...,None];c=np.where(m[...,None],c,np.where(k[...,None]>.002,viz,c));sv(np.dstack([c,a]),'cor.png',{})
    else: sv(c,'cor.jpg',J)
    sv(n*.5+.5,'normal.jpg',J);sv(np.stack([O,R,M],-1),'orm.jpg',J)
    if E is not None: sv(c*E[...,None],'luz.jpg',J)
    return dict(id=id,tecnica=tec,mm=[w,h],textura=[TW,TH],alfa=alfa,acende=E is not None)
if __name__=='__main__':
    q=sys.argv[1:] or TEC;r=[gasta(i,TEC[i]) for i in q];print(len(r))
    if len(r)==len(TEC): json.dump(r,open('tex.json','w'))
