import numpy as np,cv2
from ver import le
bl=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def ruido(h,w,s,seed=1):
    r=np.random.default_rng(seed);a=r.standard_normal((int(h/s)+3,int(w/s)+3)).astype(np.float32);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC);return a/a.std()
def traco(b,g=1.0,vinco=.5,ig=()):
    """linha preta 0..1: silhueta grossa, matéria média, vinco fino; engrossa na sombra e treme um pouco. g: largura em pontos"""
    z=b[...,0];m=b[...,4].copy();
    for a,c in ig: m[m==a]=c
    n=b[...,1:4];H,W=z.shape;lz=np.log(z)
    e=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
    dz=cv2.dilate(lz,e(3))-cv2.erode(lz,e(3));fundo=(z>9e3).astype(np.uint8)
    nz=np.clip(n[...,2],.12,1);px=np.abs(lz-cv2.blur(lz,(3,3)))
    sil=((dz>.018/nz*.55+.010)).astype(np.float32);ext=(cv2.dilate(fundo,e(3))-cv2.erode(fundo,e(3))).astype(np.float32)
    md=((cv2.dilate(m,e(3))-cv2.erode(m,e(3)))>0).astype(np.float32)
    d=np.zeros((H,W),np.float32)
    for dx,dy in((1,0),(0,1),(1,1),(1,-1)):
        a=np.roll(n,(dy*2,dx*2),(0,1));c=np.roll(n,(-dy*2,-dx*2),(0,1));d=np.maximum(d,1-np.sum(a*c,2))
    d[fundo>0]=0;cr=np.clip((d-vinco)/.25,0,1)*(1-cv2.dilate(fundo,e(5)))
    esc=1+.8*bl((1-np.clip(b[...,5],0,1)*b[...,6])*(z<9e3),6);tr=1+.22*ruido(H,W,38,3)
    def eng(l,w):
        l8=(l>.5).astype(np.uint8);dt=cv2.distanceTransform(1-l8,cv2.DIST_L2,5);return np.clip(w*g*esc*tr-dt+.5,0,1)
    return np.maximum.reduce([eng(ext,3.4),eng(sil,2.3),eng(md,1.7),eng(cr,1.05)])
def luz(b,amb=.22,occ=.8):
    l=np.clip(b[...,5],0,1)*(.12+.88*b[...,6]);o=b[...,7]**occ
    return np.clip(l*.85+amb*o*(.45+.55*np.clip(b[...,2]*.6+.5,0,1)),0,1.1)
def riscos(b,tom,passo=7,larg=1.0,ang=None,seed=5):
    """hachura que acompanha a forma: linhas de nível de um campo integrado pelo grão. tom 0..1 = quanto escurece"""
    H,W=tom.shape;import ctypes
    return None
def pontilha(tom,seed=2,f=1.0):
    """sombra de tatuagem: névoa de ponto, mais grossa onde clareia"""
    H,W=tom.shape;r=np.random.default_rng(seed);p=r.random((H,W)).astype(np.float32)
    if f!=1: p=cv2.resize(r.random((int(H/f)+1,int(W/f)+1)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR);p=np.clip((p-.5)*1.35+.5,0,1)
    return bl((p<tom).astype(np.float32),.55*f)
import cairocffi as cairo
def fios(b,mask,comp,larg,n,seed=1,curva=0.,abre=.25,ordem=None,passos=9,volta=0.,margem=True):
    """pincelada que segue o grão da forma. devolve lista de (pontos, largura, índice da semente) já de trás para a frente"""
    r=np.random.default_rng(seed);ys,xs=np.nonzero(mask);k=r.integers(0,len(ys),n);H,W=mask.shape
    gx=bl(b[...,8],2.5);gy=bl(b[...,9],2.5);z=b[...,0]
    k=k[np.argsort(-(z[ys[k],xs[k]] if ordem is None else ordem[ys[k],xs[k]]),kind='stable')];o=[]
    for i in k:
        x,y=float(xs[i]),float(ys[i]);L=comp*r.uniform(.6,1.25);a0=r.normal(0,abre);cu=curva*r.normal(0,1)+volta*r.choice([-1,1]);P=[(x,y)];h=L/passos
        for s in range(passos):
            j,q=int(min(max(y,0),H-1)),int(min(max(x,0),W-1));vx,vy=gx[j,q],gy[j,q];l=(vx*vx+vy*vy)**.5
            if l<1e-3: break
            a=a0+cu*(s/passos);c,sn=np.cos(a),np.sin(a);vx,vy=(vx*c-vy*sn)/l,(vx*sn+vy*c)/l;x+=vx*h;y+=vy*h;P.append((x,y))
        o.append((P,larg*r.uniform(.6,1.3),(ys[i],xs[i])))
    return o
def pinta_fio(c,P,w,cor):
    if len(P)<3: return
    P=np.array(P);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-6;nn=np.stack([-t[:,1],t[:,0]],1);n=len(P);f=np.sin(np.pi*np.clip(np.linspace(.06,1,n)**.7,0,1))*w*.5
    A=P+nn*f[:,None];B=(P-nn*f[:,None])[::-1];c.set_source_rgba(*cor);c.move_to(*A[0])
    for q in np.vstack([A[1:],B]): c.line_to(*q)
    c.close_path();c.fill()
def tela(W,H): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);return s,cairo.Context(s)
def arr(s): return np.ndarray((s.get_height(),s.get_stride()//4,4),np.uint8,bytearray(bytes(s.get_data())))[:,:s.get_width()].astype(np.float32)/255
def cola(base,s):
    a=arr(s);return base*(1-a[...,3:4])+a[...,:3]
def penteia(ink,b,mask,comp,larg,n,esc=(.95,.25),**k):
    """pena e cabelo em preto e cinza: o fio escurece na sombra e some na luz"""
    H,W=mask.shape;s,c=tela(W,H);l=luz(b);r=np.random.default_rng(9)
    for P,w,(j,i) in fios(b,mask,comp,larg,n,**k):
        t=1-np.clip(l[j,i],0,1)**.7+r.normal(0,.13);d=np.clip(mi(esc[1],esc[0],np.clip(t*1.25-.12,0,1)),0,1);pinta_fio(c,P,w,(1-d,)*3+(.96,))
    a=arr(s);return ink*(1-a[...,3])+(a[...,3]-a[...,0])
def mi(a,b,t): return a+(b-a)*t
