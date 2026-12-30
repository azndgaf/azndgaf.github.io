"""raw do nuvem.c -> duas texturas RGBA de 8 bits por ceu. valor = (png/255)^2 * 1.4  (a raiz guarda o escuro sem degrau); cobertura vai direta
   _lados: R G B A = sol vindo de +X, +Y, -X, -Y.   _resto: R = sol de cima, G = luz do ceu, B = luz da cidade por baixo, A = cobertura"""
import sys,numpy as np,cv2; T=['limpo','algodao','nublado','chumbo','fogo','noite']; k=int(sys.argv[1]); a=np.fromfile(sys.argv[2],np.float32).reshape(1024,4096,8); al=a[...,7:]
def vb(x,s): p=np.concatenate([x[:,-64:],x,x[:,:64]],1); return cv2.GaussianBlur(p,(0,0),s,borderType=cv2.BORDER_REPLICATE)[:,64:-64]
# onde nao ha nuvem a cor continua a da vizinha, senao a borda sai preta quando a placa filtra
c=a[...,:7]*al; pe=al.copy(); N=np.concatenate([vb(c[...,:4],1.2),vb(c[...,4:],1.2)],-1); q=vb(pe,1.2)[...,None]; o=np.where(al>.25,a[...,:7],N/np.maximum(q,1e-6)); ok=(q>.02)|(al>.25)
for s in(4,12,30):
    M=np.concatenate([vb(c[...,:4],s),vb(c[...,4:],s)],-1); w=vb(pe,s)[...,None]; o=np.where(ok,o,M/np.maximum(w,1e-6)); ok|=w>.004
m=c.sum((0,1))/pe.sum(); o=np.where(ok,o,m)
# grao da marcha: limpa so onde e grao (mediana 3x3), sem tocar na borda
g=np.stack([cv2.medianBlur(o[...,i].astype(np.float32),3) for i in range(7)],-1); d=np.abs(o-g); o=np.where(d>.10,g,o*.5+g*.5); A=al[...,0]; A=np.where(np.abs(A-cv2.medianBlur(A,3))>.25,cv2.medianBlur(A,3),A)
A=.35*A+.65*vb(A[...,None],.9); q8=lambda x:(np.sqrt(np.clip(x/1.4,0,1))*255+np.random.default_rng(1).random(x.shape)).clip(0,255).astype(np.uint8); f=sys.argv[3]+'/T_ceu_'+T[k]
cv2.imwrite(f+'_lados.png',cv2.cvtColor(q8(o[...,:4]),cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_PNG_COMPRESSION,9]); r=np.concatenate([q8(o[...,4:7]),(A*255+.5).astype(np.uint8)[...,None]],-1); cv2.imwrite(f+'_resto.png',cv2.cvtColor(r,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_PNG_COMPRESSION,9])
e=np.abs(o[:,0]-o[:,-1]).mean(),np.abs(o[:,1:]-o[:,:-1]).mean(); print(T[k],'emenda',round(float(e[0]),4),'vizinho comum',round(float(e[1]),4),'cobertura',round(float(A.mean()),2),'acima do teto',round(float((o>1.4).mean()),5))
