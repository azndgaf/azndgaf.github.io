from pinta import *
def craque(W=1200,H=1500,var=0,n=1.):
    """devolve o tom (0 papel, 1 tinta) e a chapa da segunda cor"""
    b=roda('craque',W,H,0,var);g=W/1000;m=b[...,4];d=b[...,0]<9e3;l=luz(b,.20,1.1);Y,X=np.mgrid[0:H,0:W].astype(np.float32);u,vv=X/W,Y/H;wx,wy=b[...,10],b[...,11];m=np.where(m==17,16,m);b=b.copy();b[...,4]=m
    t=1-np.clip(l,0,1)**.62;t=np.clip((t-.20)*1.35+.10,0,1)
    esp=np.clip(b[...,1]*.42+b[...,2]*.42+b[...,3]*.80,0,1);t=t-np.isin(m,(1,2))*(esp**18*.35);t=np.where(m==3,t*.55,t);t=np.where(m==7,.72+.2*t,t);t=np.where(m==8,1,t);t=np.where((m==8)|(m==7),np.where(esp**1>.985,.0,t),t)
    t=np.where(m==2,t*.8+.24,t);t=np.where(m==15,t*.75+.02,t);t=np.where(m==18,t*.6+(.0 if var!=2 else 0),t);t=np.where(m==16,np.clip(t*.80+.30+.03*np.sin(X*np.pi/(2.6*g))*np.sin(Y*np.pi/(3.2*g)),0,1),t);t=t;t=np.where(m==10,t*.6+.35,t)
    r=np.random.default_rng(4);barba=((b[...,11]<-.28)&(m==1)&(b[...,11]>-1.2));t=t+barba*.10*(.6+ruido(H,W,2.2*g,7)*.5)
    for ms,k0,k1,comp,la,q,ex in((12,.99,-.05,120,3.4,5200,dict(abre=.03,curva=.05)),(13,.98,.12,46,3.2,3000,dict(abre=.20,curva=.28)),(14,1.0,.35,26,2.8,900,dict(abre=.18,curva=.2))):
        h=m==ms
        if not h.any(): continue
        bi=np.where(h,.88,t);s,c=tela(W,H);rr=np.random.default_rng(ms)
        for P,w,(j,i) in fios(b,h,comp*g,la*g,int(q*n),passos=12,seed=ms,**ex):
            z=np.clip((1.34 if ms==12 else 1.36)-1.05*l[j,i]**.8-(.5*esp[j,i]**14 if ms==12 else 0)+rr.normal(0,.13),k1,k0);pinta_fio(c,P,w,(1-z,)*3+(.95,))
        a=arr(s);perto=np.clip(1-cv2.distanceTransform((~h).astype(np.uint8),cv2.DIST_L2,5)/((9 if ms==12 else 30)*g),0,1);A_=a[...,3]*np.where(h,1,perto);t=np.where(h,.9,t)*(1-A_)+A_*np.clip(1-a[...,0]/np.maximum(a[...,3],1e-3),0,1)
    # fundo de estúdio de bairro: lona com luz caída de um lado
    fu=.40-.34*np.exp(-(((u-.70)/.42)**2+((vv-.36)/.42)**2))+.018*ruido(H,W,200*g,3);t=np.where(d,t,fu);t=np.clip(t,0,1)
    lin=traco(b,g*.62,.55,ig=((2,1),(7,3),(12,1),(13,1),(14,1)));t=np.maximum(t,lin*.9)
    fi=np.floor((wy+3)/.21);fy=(wy+3)/.21-fi;tx=wx/.40+.5*(fi%2);fx=tx-np.floor(tx);junta=((np.abs(fy-.5)>.42)|(np.abs(fx-.5)>.455));cor=np.where((m==16)&~junta,1.,0)*np.where(d,1,0);cor=np.maximum(cor,np.where((m==2),.55,0));cor=np.maximum(cor,np.where(m==1,.17,0));cor=np.where(d,cor,.0)
    return t.astype(np.float32),cor.astype(np.float32),b
def reticula(t,p,ang,X,Y):
    a=np.radians(ang);q1=(np.cos(a)*X+np.sin(a)*Y)*2*np.pi/p;q2=(-np.sin(a)*X+np.cos(a)*Y)*2*np.pi/p;f=.5+.25*(np.cos(q1)+np.cos(q2));
    v_=np.sort(f[:400,:400].ravel());lim_=np.interp(1-np.clip(t,0,1),np.linspace(0,1,len(v_)),v_);return np.clip((f-lim_)*p*1.0+.5,0,1)*(t>.02)
def imprime(t,cor,p=9.,tinta='1d3a33',seg='d8482c',papel='ead9b0',desl=(5,-4)):
    H,W=t.shape;Y,X=np.mgrid[0:H,0:W].astype(np.float32);cor=np.roll(cor,(desl[1],desl[0]),(0,1));K=np.maximum(reticula(np.clip(t*1.04-.03,0,1),p,45,X,Y),np.clip((t-.86)*9,0,1));C=np.where(cor>.9,1,reticula(cor,p,15,X,Y));C=bl(C,.8);K=bl(K,.7)
    f=1-.16*np.clip(ruido(H,W,5,2),0,2)*.6-.10*np.clip(ruido(H,W,60,7),0,2);i=np.ones((H,W,3),np.float32)*hx(papel);i=i*(1-(C*f)[...,None]*(1-hx(seg)/1.0*1.02));return i*(1-(K*f*.96)[...,None]*(1-hx(tinta)))
if __name__=='__main__':
    t,c,_=craque(720,900,0,.7);i=imprime(t,c,6.,desl=(3,-3));grava('v.png',i)
