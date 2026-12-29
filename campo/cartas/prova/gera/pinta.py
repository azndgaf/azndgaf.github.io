from folha import *
hx=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],np.float32)/255
def rampa(t,cores,pos=None):
    c=np.array([hx(x) for x in cores]);p=np.linspace(0,1,len(c)) if pos is None else pos;t=np.clip(t,0,1);return np.stack([np.interp(t,p,c[:,k]) for k in range(3)],-1).astype(np.float32)
def sup(base,cor,a): a=a[...,None] if a.ndim==2 else a;return base*(1-a)+cor*a
def tela_(b,c): return 1-(1-np.clip(b,0,1))*(1-np.clip(c,0,1))
def pincela(img,b,mask,comp,larg,n,cor,alfa=.92,**k):
    """cor(j,i,r) devolve rgb da pincelada na semente"""
    H,W=mask.shape;s,c=tela(W,H);r=np.random.default_rng(k.get('seed',1)+50)
    for P,w,(j,i) in fios(b,mask,comp,larg,n,**k): q=np.clip(cor(j,i,r),0,1);pinta_fio(c,P,w,(float(q[0]),float(q[1]),float(q[2]),alfa))
    a=arr(s);return img*(1-a[...,3:4])+a[...,2::-1]
def rim(b,dx,dy,p=2.5): n=b[...,1:4];return np.clip(n[...,0]*dx+n[...,1]*dy+.15,0,1)**1.2*np.clip(1-n[...,2],0,1)**p
def grava(f,x): cv2.imwrite(f,(255*np.clip(x,0,1)[...,::-1]).astype(np.uint8))
def predios(W,H,base,seed,altura,cor,jan,larg=(40,110),dens=.28,esc=1):
    """linha de prédios de noite, janela por janela"""
    r=np.random.default_rng(seed);s,c=tela(W,H);x=-20
    while x<W:
        w=r.uniform(*larg)*esc;h=r.uniform(*altura)*H;c.set_source_rgba(*cor,1);y=base-h
        t=r.integers(0,4);c.rectangle(x,y,w,H-y);c.fill()
        if t==1:c.rectangle(x+w*.2,y-14*esc,w*.35,15*esc);c.fill()
        if t==2:c.rectangle(x+w*.45,y-70*esc,3*esc,71*esc);c.fill();c.rectangle(x+w*.45-9*esc,y-46*esc,21*esc,2*esc);c.fill()
        if t==3:c.move_to(x,y);c.line_to(x+w*.5,y-20*esc);c.line_to(x+w,y);c.fill()
        pw,ph=9*esc,13*esc
        for yy in np.arange(y+10*esc,H,ph):
            for xx in np.arange(x+6*esc,x+w-8*esc,pw):
                if r.random()<dens: q=jan[r.integers(len(jan))];c.set_source_rgba(*q,r.uniform(.35,1));c.rectangle(xx,yy,pw*.55,ph*.5);c.fill()
        x+=w+r.uniform(-4,5)*esc
    a=arr(s);return a[...,2::-1],a[...,3]
