"""Base das texturas dos carros do Cr1me Hed1ondo. Tudo gerado em código, sem foto. Altura sempre em METROS.
Convenções: linha 0 da imagem = topo (v=1); normal OpenGL (+Y para cima), a mesma do Three.js.
ORM: R = oclusão, G = rugosidade, B = metal (aoMap, roughnessMap e metalnessMap do Three.js leem esses canais)."""
import numpy as np, cv2, os, json, sys
from scipy.ndimage import gaussian_filter, gaussian_filter1d, distance_transform_edt, map_coordinates
RAIZ=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
IDX=os.path.join(RAIZ,'indice.json')
def rng(s): return np.random.default_rng(s)
def borra(a,s): return gaussian_filter(a,s,mode='wrap')
def suave(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mistura(a,b,t): return a+(b-a)*(t[...,None] if np.ndim(t)==2 and (np.shape(a)[-1:]==(3,) or np.shape(b)[-1:]==(3,)) else t)
def n01(a,p=.5): lo,hi=np.percentile(a,[p,100-p]); return np.clip((a-lo)/(hi-lo+1e-12),0,1)
def ruido(h,w,tam,mundo,s=0,beta=2.,aniso=(1,1),passa=None):
    """ruído contínuo que repete sem emenda. mundo=(largura,altura) em m; tam = maior detalhe em m; beta = queda do espectro"""
    g=np.fft.rfft2(rng(s).standard_normal((h,w))); fy=np.fft.fftfreq(h)[:,None]*h/mundo[1]*aniso[1]; fx=np.fft.rfftfreq(w)[None]*w/mundo[0]*aniso[0]
    f=np.hypot(fx,fy); f0=1/tam; A=(1+(f/f0)**2)**(-beta/2)
    if passa: A=A*np.exp(-(f*passa)**2)                 # corta detalhe menor que 'passa'
    A=A*(f>0); o=np.fft.irfft2(g*A,(h,w)); return (o/o.std()).astype(np.float32)
def grao(h,w,s=0,sig=.7): a=borra(rng(s).standard_normal((h,w)).astype(np.float32),sig); return a/a.std()
def celulas(h,w,n,s=0,mundo=(1,1),jit=1.,pts=None):
    """voronoi que repete: devolve d1,d2 (em m) e o índice da célula"""
    from scipy.spatial import cKDTree
    r=rng(s); L=np.array(mundo,float)
    if pts is None:
        a=np.sqrt(L[0]*L[1]/n); nx,ny=max(1,round(L[0]/a)),max(1,round(L[1]/a)); g=np.stack(np.meshgrid(np.arange(nx),np.arange(ny)),-1).reshape(-1,2)+.5; pts=(g+(r.random(g.shape)-.5)*jit)/[nx,ny]*L
    T=cKDTree(np.mod(pts,L),boxsize=L); X=np.stack(np.meshgrid((np.arange(w)+.5)/w*L[0],(np.arange(h)+.5)/h*L[1]),-1).reshape(-1,2); d,i=T.query(X,k=2,workers=-1)
    return d[:,0].reshape(h,w).astype(np.float32),d[:,1].reshape(h,w).astype(np.float32),i[:,0].reshape(h,w)
def desloca(a,dx,dy):  # deforma a imagem (em pixels) mantendo a repetição
    h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); f=lambda c:map_coordinates(c,[y+dy,x+dx],order=1,mode='grid-wrap')
    return f(a) if a.ndim==2 else np.stack([f(a[...,k]) for k in range(a.shape[2])],-1)
def normal(H,mundo,forca=1.):
    h,w=H.shape; px,py=mundo[0]/w,mundo[1]/h
    dx=(np.roll(H,-1,1)-np.roll(H,1,1))/(2*px); dy=(np.roll(H,-1,0)-np.roll(H,1,0))/(2*py)
    n=np.stack([-dx*forca,dy*forca,np.ones_like(H)],-1); return n/np.linalg.norm(n,axis=-1,keepdims=True)
def oclusao(H,mundo,raios=(.0004,.0012,.004),forca=1.):
    """oclusão aproximada: quanto o ponto está abaixo da vizinhança, em vários raios"""
    h,w=H.shape; px=mundo[0]/w; py=mundo[1]/h; o=np.zeros_like(H)
    for r in raios: m=gaussian_filter(H,(r/py,r/px),mode='wrap'); o+=np.maximum(m-H,0)/r
    return np.exp(-o*forca*1.3/len(raios)*2)
def srgb(l): l=np.clip(l,0,1); return np.where(l<=.0031308,l*12.92,1.055*l**(1/2.4)-.055)
def lin(c): c=np.asarray(c,float); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def _grava(arq,a,q,perda=True):
    from PIL import Image
    a=np.clip(a*255+.5,0,255).astype(np.uint8); os.makedirs(os.path.dirname(arq),exist_ok=True)
    Image.fromarray(a).save(arq,'WEBP',quality=q,method=5,lossless=not perda,use_sharp_yuv=True)
def reduz(a,t):
    h,w=a.shape[:2]; e=t/max(h,w)
    return cv2.resize(a.astype(np.float32),(max(1,round(w*e)),max(1,round(h*e))),interpolation=cv2.INTER_AREA) if e<1 else a
def anota(nome,mundo,arqs,**k):
    import fcntl
    with open(IDX+'.trava','w') as t:
        fcntl.flock(t,fcntl.LOCK_EX); d=json.load(open(IDX)) if os.path.exists(IDX) else {}
        d[nome]=dict(metros=[round(float(x),5) for x in mundo],arquivos=arqs,script=os.path.basename(sys.argv[0]),**k); json.dump(d,open(IDX,'w'),ensure_ascii=False,indent=1,sort_keys=True)
def salva(nome,mundo,cor=None,H=None,N=None,rug=None,metal=None,ao=None,forca=1.,emis=None,qc=86,qn=84,qo=80,longe=512,extra=None,**info):
    """grava nome_cor, nome_normal, nome_orm (e nome_luz) na resolução cheia e em 512/. Rugosidade de longe recebe a variação da normal perdida (Toksvig)"""
    g=[]; 
    if N is None and H is not None: N=normal(H,mundo,forca)
    if ao is None: ao=oclusao(H,mundo) if H is not None else None
    def par(suf,a,q,al=None):
        _grava(f'{RAIZ}/{nome}_{suf}.webp',a,q); _grava(f'{RAIZ}/512/{nome}_{suf}.webp',al if al is not None else reduz(a,longe),q-6); g.append(suf)
    if cor is not None: par('cor',srgb(cor),qc,srgb(reduz(np.clip(cor,0,1),longe)))
    if N is not None:
        l=reduz(N,longe); c=np.linalg.norm(l,axis=-1,keepdims=True); par('normal',N*.5+.5,qn,l/c*.5+.5)
    if rug is not None:
        o=np.ones(rug.shape+(3,),np.float32); o[...,0]=ao if ao is not None else 1; o[...,1]=rug; o[...,2]=0 if metal is None else metal; ol=reduz(o,longe)
        if N is not None: v=np.clip((1-c[...,0])/np.maximum(c[...,0],.05),0,1); a2=ol[...,1]**4+np.minimum(2*v,.5)*.5; ol[...,1]=np.clip(a2,0,1)**.25
        par('orm',o,qo,ol)
    if emis is not None: par('luz',srgb(emis),qc,srgb(reduz(np.clip(emis,0,1),longe)))
    anota(nome,mundo,g,**info); print('ok',nome,g,flush=True)
