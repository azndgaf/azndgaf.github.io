# Cor de cinema do Cr1me Hed1ondo. A cor vira LUT 256x16 para a Unreal; o resto (halo, grao, vinheta, quadro) e do pos-processo.
import numpy as np, sys
from PIL import Image
from scipy.ndimage import gaussian_filter as G
P=dict(noite=dict(som=(-.014,.004,.034),luz=(.026,.008,-.018),sat=1.10,lar=.80,con=1.02,pe=.010,exp=1.20),
       dia=dict(som=(-.010,.004,.020),luz=(.024,.010,-.012),sat=1.10,lar=.86,con=1.02,pe=.008,exp=1.04))
def cor(c,k):
    p=P[k]; c=np.clip(c,0,1); c=1-(1-c)**p['exp']; L=(c@np.array([.2126,.7152,.0722]))[...,None]
    # curva: pe macio, meio com contraste, ombro que nao estoura
    s=lambda x:.5+np.tanh((x-.42)*p['con']*1.75)/(2*np.tanh(1.02*p['con']))
    a,b=s(0.),s(1.); L2=(s(L)-a)/(b-a); L2=.55*L2+.45*L; r=np.where(L>1e-4,L2/np.maximum(L,1e-4),1); x=c*np.clip(r,.5,1.6)
    # saturacao: menos no geral, e a laranja/amarelo gritante desce mais (e o que da cara de jogo)
    Y=(x@np.array([.2126,.7152,.0722]))[...,None]; mx=x.max(-1,keepdims=True); mn=x.min(-1,keepdims=True); S=(mx-mn)/np.maximum(mx,1e-4)
    lar=np.clip((x[...,:1]-x[...,2:])*1.8,0,1)*np.clip(1-np.abs(x[...,1:2]/np.maximum(x[...,:1],1e-4)-.55)*2.2,0,1)
    sat=p['sat']*(1-lar*S*(1-p['lar'])*1.4); x=Y+(x-Y)*sat
    # sombra fria, luz quente
    w=np.clip(1-Y*2.2,0,1); h=np.clip(Y*1.6-.35,0,1); x=x+w*np.array(p['som'])+h*np.array(p['luz'])*np.clip(1-1.5*S,0,1)
    return np.clip(p['pe']+x*(1-p['pe']),0,1)
def lut(k,arq):
    n=16; g=np.linspace(0,1,n); im=np.zeros((n,n*n,3))
    for b in range(n):
        R,Gg=np.meshgrid(g,g); im[:,b*n:(b+1)*n]=np.stack([R,Gg,np.full_like(R,g[b])],-1)
    Image.fromarray((cor(im,k)*255+.5).astype('uint8')).save(arq)
def filme(ent,sai,k,quadro=True,caixa=None,alto=.42):
    im=Image.open(ent).convert('RGB'); im=im.crop(caixa) if caixa else im; W=1920; im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
    if quadro and im.height>W/2.2:
        h=round(W/2.0); t=(im.height-h)//2 if caixa else int((im.height-h)*alto); im=im.crop((0,t,W,t+h))
    x=np.asarray(im)/255.; o=x.copy(); lin=x**2.2
    m=np.clip(lin.max(-1)-.55,0,None)[...,None]; br=lin*m*1.3; hal=np.stack([G(br[...,c],7,truncate=3)*a+G(br[...,c],40,truncate=2.5)*b for c,a,b in((0,.60,.42),(1,.26,.32),(2,.13,.26))],-1)   # halo quente em volta da luz
    x=np.clip(lin+hal,0,None); M=np.maximum(x.max(-1,keepdims=True),1e-4); x=x*np.where(M>.8,(.8+.2*np.tanh((M-.8)/.2))/M,1); x=cor(np.clip(x,0,1)**(1/2.2),k)
    H=x.shape[0]; yy,xx=np.mgrid[0:H,0:W]; r=np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)); x*=(1-.16*np.clip(r-.55,0,1)**1.6)[...,None]
    rg=np.random.default_rng(3); g=G(rg.normal(0,1,(H,W)),.75); g/=g.std(); Y=x.mean(-1); x+=(g*.0055*(.4+1.2*np.exp(-((Y-.32)/.25)**2)))[...,None]
    f=(np.clip(x,0,1)*255).astype('uint8'); Image.fromarray(f).save(sai,quality=93); return (o*255).astype('uint8'),f
if __name__=='__main__':
    R='../../'; lut('noite','LUT_filme_noite.png'); lut('dia','LUT_filme_dia.png')
    J=[('quitanda',R+'prontos/rua/foto-do-meio-da-rua.jpg',None,.0),('sala',R+'prontos/palmeiral/foto-da-porta-depois.jpg',None,.5),('ela',R+'fotos/gente-metahuman-ELA.jpg',(0,1010,660,1340),.5),('rua',R+'fotos/ordem5-farol-joguei.jpg',(0,360,640,680),.5)]
    for n,e,cx,al in J:
        a,f=filme(e,n+'.jpg','noite',True,cx,al); Image.fromarray(np.vstack([a,np.zeros((12,a.shape[1],3),'uint8'),f])).save(n+'-ad.jpg',quality=90)
