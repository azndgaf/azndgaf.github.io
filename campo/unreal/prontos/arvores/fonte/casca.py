"""Casca da sibipiruna, 2K, repete a cada 0,80 m: cinza áspera, fissurada, plaquinha que solta, marca deitada de lenticela, líquen e musgo; e a mesma casca com cal velha."""
import numpy as np,os; from scipy.ndimage import gaussian_filter as gf; from scipy.spatial import cKDTree; from PIL import Image
SAI=os.environ.get('ARV_SAIDA','/tmp/arv/'); N=2048; g=np.random.default_rng(7); Y,X=np.mgrid[0:N,0:N]/N
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); n_=lambda sy,sx:(lambda a:a/a.std())(gf(g.normal(size=(N,N)),(sy,sx),mode='wrap'))
fbm=lambda s,e=1.,o=5:(lambda a:a/a.std())(sum(n_(max(s*e/2**k,.6),max(s/2**k,.6))*.55**k for k in range(o)))
def cel(nx,ny,w=.35,sem=1):
    """distância à fresta entre placas compridas, com a borda torcida por ruído"""
    r=np.random.default_rng(sem); a=np.stack(np.meshgrid(np.arange(nx),np.arange(ny)),-1).reshape(-1,2).astype(float); a[:,0]+=.5*(a[:,1]%2); a+=r.uniform(.1,.9,a.shape); a/= [nx,ny]; T=np.vstack([a%1+[i,j] for i in(-1,0,1) for j in(-1,0,1)])*[nx,ny]; wx,wy=fbm(60,2.5)*w*.5,fbm(60,1.)*w*.4; d,i=cKDTree(T).query(np.stack([X*nx+wx,Y*ny+wy],-1).reshape(-1,2),k=2); return ((d[:,1]-d[:,0])*.5).reshape(N,N),r.random(len(a))[i[:,0]%len(a)].reshape(N,N)
d,i=cel(15,6,.55,1); d2,i2=cel(34,17,.5,2); fis=1-ss(.0,.20,d+.05*fbm(14,2)); rac=(1-ss(0,.10,d2))*ss(-.2,.9,fbm(120,1.6)); solta=ss(.55,.75,i)*ss(.05,.25,d); lent=ss(1.7,2.4,n_(1.6,15))*(1-fis); gr=fbm(7,1.4,4); H=(1-fis)*(.62+.30*i)+solta*.22-rac*.20+gr*.045+lent*.09-ss(.3,.1,d)*.08
fundo=gf(H,18,mode='wrap'); alto=np.clip((H-fundo)*2.2,-1,1); m=ss(-.8,1.2,fbm(160)); C=np.array([.155,.140,.122])*(1-m[...,None])+np.array([.215,.200,.178])*m[...,None]; C=C*(1+.42*alto[...,None])*(1+.07*gr[...,None]); C=C*(1-fis[...,None]*.72)+np.array([.030,.022,.016])*fis[...,None]*.72; nu=solta*ss(.8,1.4,fbm(50)); C=C*(1-nu[...,None]*.7)+np.array([.235,.150,.088])*nu[...,None]*.7; C=C*(1-lent[...,None]*.35)+np.array([.30,.27,.22])*lent[...,None]*.35
lq=ss(1.05,1.25,fbm(38,1.,6))*(1-fis*.8); lq2=ss(2.0,2.15,fbm(26,1.,6))*(1-fis*.8); C=C*(1-lq[...,None]*.75)+np.array([.36,.40,.32])*(1+.12*gr[...,None])*lq[...,None]*.75; C=C*(1-lq2[...,None]*.8)+np.array([.40,.30,.06])*lq2[...,None]*.8; H2=H+(lq+lq2)*.05
srgb=lambda x:1.055*np.clip(x,1e-5,1)**(1/2.4)-.055; u8=lambda x:np.clip(x*255+.5,0,255).astype(np.uint8)
def salva(nome,C,H,rg,k):
    h=H*k; dx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; dy=(np.roll(h,1,0)-np.roll(h,-1,0))/2; n=np.stack([-dx,-dy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); ao=np.clip(1-np.clip(gf(H,10,mode='wrap')-H,0,1)*2.6,.15,1); Image.fromarray(u8(srgb(C))).save(f'{SAI}T_sib_{nome}_cor.jpg',quality=91); Image.fromarray(u8(n*.5+.5)).save(f'{SAI}T_sib_{nome}_normal.jpg',quality=91); Image.fromarray(u8(np.dstack([ao,rg,0*rg]))).resize((1024,1024),3).save(f'{SAI}T_sib_{nome}_orm.jpg',quality=88)
salva('casca',C,H2,.86-.10*alto+.05*fis-.06*lent,17.)
cal=ss(-.55,-.15,fbm(46,1.5,6)+alto*1.1)*(1-fis*.75); esc=ss(.6,1.4,n_(120,5)); B=np.array([.60,.585,.54])*(1+.05*gr[...,None])*(1-esc[...,None]*.24); salva('caiada',C*(1-cal[...,None])+B*cal[...,None],H2*.88+cal*.07,.84-.02*cal,15.)
np.save(SAI+'casca_h.npy',gf(H2,3,mode='wrap')[::4,::4].astype(np.float32))
