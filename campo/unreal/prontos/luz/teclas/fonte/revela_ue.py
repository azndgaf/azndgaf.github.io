"""EXR -> foto como a Unreal mostraria: exposicao = 1/2^EV sobre nits, bloom leve, curva Film.   python3 revela_ue.py ARQ EV TOE SLOPE SAIDA"""
import sys,json,numpy as np,OpenEXR,cv2; sys.path.insert(0,'/home/claude/trab/ceu'); import filme as F; from scipy.ndimage import gaussian_filter as G
P='/home/claude/previa/luz24/'; K=.052
def abre(a):
    f=OpenEXR.File(P+a+'.exr'); ch={k:v.pixels for p in f.parts for k,v in p.channels.items()}; im=next(v for k,v in ch.items() if 'Combined' in k and v.ndim==3)[...,:3].astype(np.float64)/K; z=next(v for k,v in ch.items() if k.endswith(('Depth.Z','Depth.V','Depth'))).astype(float); return im,(z[...,0] if z.ndim==3 else z),json.load(open(P+a+'.json'))
def foto(a,ev,toe=.55,slope=.88,sai=None,ini=60,ar=None,forca=1.,shoulder=.26,alto=1.,baixo=1.):
    im,z,J=abre(a); H,W=z.shape; ceu=z>1e4; noite=J['cl']<5; zz=np.clip(np.minimum(z,400)-(0 if noite else ini),0,None); b=J['neb']*forca
    if noite: cor=np.stack([G(np.minimum(im[...,k],np.percentile(im[...,k],99.6)),W/12) for k in range(3)],-1)*.9+np.median(im[ceu],0)
    else: cor=np.median(im[ceu&(np.arange(H)[:,None]>H*.3)],0)*.8
    t=np.exp(-b*zz)[...,None]; t=np.where(ceu[...,None],np.exp(-b*(60 if noite else 0)),t); im=im*t+cor*(1-t); e=im/2**ev
    m=np.minimum(e,40); e=e*(1-.035)+sum(w*np.stack([G(m[...,k],W*s) for k in range(3)],-1) for w,s in((.02,.003),(.010,.012),(.005,.04)))*(1.6 if noite else 1)
    if alto<1 or baixo<1:      # Local Exposure: comprime a parte lisa (base), guarda o detalhe
        l=np.log2(np.maximum(e@[.2126,.7152,.0722],1e-6)).astype(np.float32); b_=l
        for r in(int(W*.035),int(W*.09)): m_=cv2.blur(l,(r,r)); v=cv2.blur(l*l,(r,r))-m_*m_; a_=v/(v+.35); b_=cv2.blur(a_,(r,r))*l+cv2.blur(m_-a_*m_,(r,r)); 
        d=b_-np.log2(.18); e=e*2**(np.where(d>0,d*(alto-1),d*(baixo-1)))[...,None]
    F.T,F.S,F.H=toe,slope,shoulder; y=F.tela(e); y=np.clip(y+np.random.default_rng(1).normal(0,.7,(H,W,1)),0,255).astype(np.uint8)
    if sai: cv2.imwrite(sai,y[...,::-1],[1,93])
    return y
def medidas(y): g=cv2.cvtColor(y,cv2.COLOR_RGB2GRAY); return [int(np.percentile(g,p)) for p in(10,50,90,99)]
