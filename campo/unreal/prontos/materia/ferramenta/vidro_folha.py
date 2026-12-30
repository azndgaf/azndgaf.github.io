# Vidro de vitrine (0,80 x 0,60 m, 4 mm) e quatro folhas com espessura. python3 vidro_folha.py
from base import *; import scipy.ndimage as nd
def vidro():
    Lx,Ly=.8,.6; n,m=2048,1536; px=Lx/n; N=lambda e,s,o=4,g=.55,**k:ruido(n,Lx,e,s,o,g,m=m,**k); X,Y=np.meshgrid((np.arange(n)+.5)*px,(np.arange(m)+.5)*px); R=np.random.default_rng(3); a,b,c=N(.05,1),N(.006,2),N(.25,3); q=np.minimum(np.minimum(X,Lx-X),np.minimum(Y,Ly-Y)); f=np.zeros((m,n),f4)
    def dedo(cx,cy,g,s=1.,k=1.):
        nonlocal f; p=(X-cx)*math.cos(g)+(Y-cy)*math.sin(g); w=-(X-cx)*math.sin(g)+(Y-cy)*math.cos(g); e=np.hypot(p/.0078,w/.011)/s; f=np.maximum(f,k*ss(1.06,.80,e)*(.25+.75*(.5+.5*np.sin(np.hypot(p*1.2,w+.004*s)/.00050*np.pi/2*1.1+2.2*(a-.5)*2)))*ss(.12,.42,b+.35))
    for i,(x,y,g) in enumerate(((.30,.25,-.35),(.326,.228,-.12),(.352,.226,.05),(.377,.240,.22),(.283,.300,-1.0))): dedo(x,y,g,k=.95)      # a mão que empurrou
    f=np.maximum(f,.55*ss(1.1,.5,np.hypot((X-.338)/.040,(Y-.300)/.034)+.6*(a-.5))*(.5+.8*(b-.3)))
    for x,y,g in((.58,.40,.5),(.605,.385,.9),(.14,.12,.2)): dedo(x,y,g,.95,.7)
    im=np.zeros((m,n),f4)
    for k in range(80): r=.21+R.normal(0,.035); s=np.linspace(3.5+R.normal(0,.1),5.6+R.normal(0,.12),50); cv2.polylines(im,[np.round(np.stack([.46+r*np.cos(s),.52+r*np.sin(s)],1)/px*16).astype(np.int32)],False,float(R.uniform(.2,1)),1,cv2.LINE_AA,4)
    f=np.clip(.10*c+.30*cv2.GaussianBlur(im,(0,0),1.1)*(1-.8*ss(.1,.5,f))+f,0,1); go=np.zeros((m,n),f4)
    for x,y,r in zip(R.uniform(0,Lx,230),R.beta(2.5,1.5,230)*Ly,R.gamma(2.5,.0008,230)+.0005): e=np.hypot(X-x,Y-y)/r+.2*(b-.5); go=np.maximum(go,np.exp(-((e-.92)/.10)**2)*R.uniform(.3,1)+.12*(e<.9))
    can=np.exp(-np.hypot(np.minimum(X,Lx-X),Ly-Y)/.035); po=np.clip(ss(.022,.0,Ly-Y+.016*(a-.5))*.75+ss(.007,.0,q+.004*(b-.5))*.5+can*ss(.3,.7,a)*.9+.45*go+.05*N(.0012,9,1),0,1)
    co=np.zeros((m,n),f4)
    for x,y,w,h,g in((.66,.10,.055,.012,.05),(.66,.215,.055,.012,-.02),(.715,.155,.012,.10,.0)): u=(X-x)*math.cos(g)+(Y-y)*math.sin(g); v=-(X-x)*math.sin(g)+(Y-y)*math.cos(g); co=np.maximum(co,ss(-.0004,.0006,np.minimum(w/2-np.abs(u),h/2-np.abs(v))+.003*(a-.5))*(.35+.65*ss(.35,.55,.6*a+.4*b)))      # fita que alguém arrancou
    ri=np.zeros((m,n),np.uint8); [cv2.line(ri,(int(x/px),int(y/px)),(int((x+l*math.cos(g))/px),int((y+l*math.sin(g))/px)),int(R.uniform(80,255)),1,cv2.LINE_AA) for x,y,g,l in zip(R.uniform(0,Lx,34),R.uniform(0,Ly,34),R.normal(.2,.6,34),R.gamma(2,.02,34))]; dg=lambda a:(np.round(u8(a)/2)*2).astype(np.uint8); png('M_vidro',np.dstack([np.maximum(dg(co),0),dg(po),np.maximum(dg(f),(ri*.8).astype(np.uint8))]))
    r=.0008; s=lambda L_,k:np.r_[0,.00025,r,np.linspace(.004,L_-.004,k),L_-r,L_-.00025,L_]; U,V=np.meshgrid(s(Lx,110),s(Ly,84)); on=lambda s_:cv2.remap((ruido(256,Lx,.13,s_,2,.35)-.5).astype(f4),(U/Lx*255).astype(f4),(V/Lx*255).astype(f4),cv2.INTER_CUBIC)*.00030; e=np.minimum(np.minimum(U,Lx-U),np.minimum(V,Ly-V)); q_=np.where(e<r,r-e,0)*.8; cd=np.hypot(U-Lx,V-0); la=.0016*np.clip(1-cd/.007,0,1)**.6; I=np.arange(U.size).reshape(U.shape); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4); A=np.stack([U,Ly-V,on(1)-q_-la],-1).reshape(-1,3); B=np.stack([U,Ly-V,-.004+on(2)+q_+.0*la],-1).reshape(-1,3); T=np.stack([U/Lx,V/Ly],-1).reshape(-1,2); k=U.size; P=[A,B]; TT=[T,T]; FF=[F,F[:,::-1]+k]; 
    for i in(I[0,::-1],I[-1],I[:,0],I[::-1,-1]): FF.append(np.stack([i[:-1],i[:-1]+k,i[1:]+k,i[1:]],-1))
    gltf('vidro_chapa',[dict(nome='vidro_chapa',mat='vidro',P=np.concatenate(P),UV=np.concatenate(TT),F=np.concatenate(FF))],{'vidro':dict(tex=None,cor=[.86,.96,.91,.12],metal=0,rug=.03,alfa='BLEND')})
# ------------------------------------------------ folhas: quadro 2 x 2 de 1K; largura e comprimento em metros
TIPO=[dict(nome='folha_larga',C=.150,W=.105,pico=.34,ponta=1.5,base=.42,nerv=9,dob=.30,cur=.9,seca=.10,furo=1),dict(nome='folha_nova',C=.085,W=.055,pico=.36,ponta=1.4,base=.45,nerv=8,dob=.55,cur=.5,seca=0,furo=0),dict(nome='folha_velha',C=.140,W=.092,pico=.35,ponta=1.5,base=.42,nerv=9,dob=.20,cur=1.5,seca=.30,furo=3),dict(nome='folha_comprida',C=.170,W=.048,pico=.45,ponta=1.2,base=.8,nerv=15,dob=.45,cur=1.1,seca=.05,furo=1)]
def largura(t,d): a=np.clip(t,0,1); p=d['pico']; return np.where(a<p,np.sin(np.clip(a/p,0,1)*np.pi/2)**d['base'],np.cos(np.clip((a-p)/(1-p),0,1)*np.pi/2)**(d['ponta']*1.02)*(1-.35*np.clip((a-.86)/.14,0,1)*(1-np.clip((a-.86)/.14,0,1))*2))      # meia largura, 0 a 1
def folhas():
    k=1024; Q=2*k; H=np.zeros((Q,Q),f4); C=np.zeros((Q,Q,3),f4); Rg=H.copy(); Lz=H.copy(); G=[]; g=(np.arange(k)+.5)/k; S1,T1=np.meshgrid(g*2-1,1-g)      # s de -1 a 1 na largura cheia do quadro; t do pé para a ponta
    for i,d in enumerate(TIPO):
        r=lambda e,s,o=4,**q:ruido(k,.12,e,i*50+s,o,**q); a,b,c,f=r(.03,1),r(.007,2),r(.0024,3,3),r(.0010,4,2); w=np.maximum(largura(T1,d),1e-3); x=S1*d['W']/2; y=T1*d['C']; xn=np.abs(S1)/w; le=(S1>0)*1.; R=np.random.default_rng(i+3); dm=np.abs(x+.0016*(a-.5))
        nv=np.zeros((k,k),f4); fase=(T1*1.0-.30*np.abs(S1)**.85*(d['W']/d['C'])/.7+.055*xn**3)*d['nerv']+.5*le+.10*(a-.5); q=np.abs((fase+.5)%1-.5)/d['nerv']*d['C']; la=.00075*(1-.75*np.clip(xn,0,1)); nv=np.exp(-(q/la)**2)*ss(1.02,.86,xn)
        ce=np.random.default_rng(i).random((900,2)); from scipy.spatial import cKDTree; dd=cKDTree(ce*[1,1]).query(np.stack([(S1+1)/2,T1],-1).reshape(-1,2),k=2)[0].reshape(k,k,2); re=np.exp(-(((dd[...,1]-dd[...,0]))/.0032)**2); me=np.exp(-(dm/(.0013*(1-.6*T1)+.0003))**2); bo=(1-xn)*w*d['W']/2      # nervura do meio, do lado e a redinha
        vd=mx(A3(.030,.110,.022),A3(.060,.175,.035),ss(.25,.8,.6*a+.4*b)) if i!=1 else mx(A3(.12,.28,.045),A3(.17,.35,.07),a); vd=vd*(.90+.16*c)[...,None]; vd=mx(vd,vd*A3(2.0,1.7,1.5)+A3(.02,.03,.008),np.clip(.75*me+.42*nv+.14*re,0,1)); am=ss(.55,1.05,.5*a+.35*b+.35*xn**4+(.12 if i==2 else -.10)); vd=mx(vd,A3(.36,.31,.045),am*(.75 if i==2 else .35))
        sec=ss(-.03,.03,T1-(1-d['seca'])+.10*(a-.5)+.03*(b-.5)+.05*xn**2) if d['seca'] else 0*T1; sec=np.maximum(sec,ss(.0012,.0002,bo+.0022*(a-.45))*(i!=1)); pt=np.zeros((k,k),f4)
        for u,v,s in zip(R.uniform(-.8,.8,40),R.uniform(.1,.9,40),R.gamma(2,.00016,(0 if i==1 else 14 if i!=2 else 34))+.0003): e=np.hypot(x-u*d['W']/2,y-v*d['C'])/s+.7*(b-.5); pt=np.maximum(pt,ss(1.1,.8,e))
        vd=mx(vd,A3(.40,.33,.07),cv2.GaussianBlur(np.maximum(pt,sec).astype(f4),(0,0),7)*.5); vd=mx(vd,mx(A3(.20,.095,.035),A3(.36,.21,.10),b)*(.8+.4*c)[...,None],np.maximum(sec,pt*.9)); po=(.25+.5*r(.05,7,2)+.35*c)*np.exp(-np.minimum(q,dm)/.004)*(.30 if i!=1 else .05); vd=mx(vd,A3(.33,.30,.25),po*.55); fu=[]
        for z in range(d['furo']): u,v,s=R.uniform(-.55,.55),R.uniform(.25,.7),R.uniform(.0035,.0065); u=u if abs(u)>.18 else .3; fu.append((u*d['W']/2,v*d['C'],s))
        an=np.zeros((k,k),f4)
        for u,v,s in fu: e=np.hypot(x-u,(y-v)*.8)/s+.28*(np.sin(np.arctan2(y-v,x-u)*3+i)*.6); an=np.maximum(an,ss(1.75,1.05,e+.5*(b-.5)))
        vd=mx(vd,A3(.17,.085,.035),an*.9); h=.00055*me+.00026*nv*ss(1,.7,xn)+.00006*re-.00012*(c-.5)*.3+.00025*(b-.5)*sec*3+.00003*f; sl=(slice((i//2)*k,(i//2+1)*k),slice((i%2)*k,(i%2+1)*k)); H[sl]=-h*.55; C[sl]=vd; Rg[sl]=np.clip(.30+.12*(c-.5)+.40*po/.28*.5+.45*np.maximum(sec,an)+.08*re,.1,.95); Lz[sl]=np.clip((.95-.75*me-.62*nv-.22*re)*(1-.6*np.maximum(sec,an))*(1-.5*po),0,1)
        # malha: duas faces e beirada redonda
        nt,ns=96,44; t=1-(1-np.linspace(0,1,nt))**1.15; s=np.linspace(-1,1,2*ns+1); s=np.sign(s)*np.abs(s)**.85; Tm,Sm=np.meshgrid(t,s,indexing='ij'); W=largura(Tm,d)*d['W']/2; X=Sm*W; Yp=Tm*d['C']; fora=np.zeros_like(X,bool); fv=lambda X,Y,u,v,s_:np.hypot(X-u,(Y-v)*.8)/s_+.28*np.sin(np.arctan2(Y-v,X-u)*3+i)*.6
        for u,v,s_ in fu:      # tira o miolo e puxa a beirada para a curva do furo
            fora|=fv(X,Yp,u,v,s_)<1.
        nf=[nd.binary_dilation(~fora)&fora]; mv=nf[0]
        for u,v,s_ in fu: f0=fv(X,Yp,u,v,s_); m_=mv&(f0<1.); th=np.arctan2(Yp-v,X-u); ra=(1.-.168*np.sin(th*3+i))*s_/np.sqrt(np.cos(th)**2+(.8*np.sin(th))**2); X=np.where(m_,u+ra*np.cos(th),X); Yp=np.where(m_,v+ra*np.sin(th),Yp)
        Tm=Yp/d['C']; W=largura(Tm,d)*d['W']/2; Sm=np.where(W>1e-6,X/np.maximum(W,1e-6),Sm).clip(-1,1); ond=.10*d['cur']*np.sin(Tm*17+i*2+1.5*np.sign(Sm))*np.abs(Sm)**2.5*W; Z=d['dob']*np.abs(X)*.8-.012*d['cur']*(np.abs(Sm)**4)*np.sin(np.pi*Tm)+ond; cu=d['cur']*.9; an_=cu*Tm; Yb=d['C']*np.where(cu>0,np.sin(an_)/cu,Tm); Zb=-d['C']*(1-np.cos(an_))/cu; Yc=Yb+Z*np.sin(an_); Zc=Zb+Z*np.cos(an_); esp=(.00028+.0009*np.exp(-(X/(.0016*(1-.6*Tm)+.0004))**2))*np.clip((1-np.abs(Sm))/.05,.15,1)
        U=((i%2)+.5+Sm*np.maximum(largura(Tm,d),1e-3)/2)/2; V=((i//2)+1-Tm)/2; I=np.arange(X.size).reshape(X.shape); ok=~(fora[:-1,:-1]&fora[1:,1:]&fora[1:,:-1]&fora[:-1,1:]); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1); F=F[ok]; k0=X.size; A=np.stack([X,Yc,Zc],-1).reshape(-1,3); B=np.stack([X,Yc-esp*np.sin(an_),Zc-esp*np.cos(an_)],-1).reshape(-1,3); FF=[F,F[:,::-1]+k0]; E={}
        for q in F: 
            for p1,p2 in zip(q,np.roll(q,-1)): E[(p1,p2)]=1
        lado=np.array([(p1,p2) for p1,p2 in E if (p2,p1) not in E]); FF.append(np.stack([lado[:,0],lado[:,0]+k0,lado[:,1]+k0,lado[:,1]],-1)); UVv=np.stack([U,V],-1).reshape(-1,2); G.append(dict(nome=d['nome'],mat='folha',P=np.concatenate([A,B]),UV=np.concatenate([UVv,UVv]),F=np.concatenate(FF)))
        w_=np.linspace(0,2*np.pi,9); tt=np.linspace(0,1,14); cen=np.stack([.004*np.sin(tt*3),-.055*tt,-.020*tt**2],1); P=np.stack([cen[:,None,0]+(.0013+.0007*tt**4)[:,None]*np.cos(w_)[None],cen[:,None,1]+0*w_[None],cen[:,None,2]-.0004+(.0013+.0007*tt**4)[:,None]*np.sin(w_)[None]],-1); I=np.arange(14*9).reshape(14,9); u0=((i%2)+.5)/2; v0=((i//2)+.75)/2; G.append(dict(nome=d['nome'],mat='folha',P=P.reshape(-1,3),UV=np.stack([u0+0*P[...,0],v0+P[...,1]*.4],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)))      # cabinho
    e=.12/k; textura('folha',C,H,Rg,0,e,e,ao=(.002,.0006),q=90); jpg('T_folha_luz',u8(Lz),88); gltf('folhas',G,{'folha':dict(dupla=True)})
if __name__=='__main__': vidro(); folhas()
