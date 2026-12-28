import cv2,numpy as np
def foco(img,z,perto,longe,fD,forca,mx=22):
    I=cv2.imread(f'/tmp/ih/{img}.png').astype(np.float32); d=.05*2**(cv2.imread(f'/tmp/ih/{z}.png',0).astype(np.float32)/255*14); L=(I/255)**2.2; L=L*(1+3.5*np.clip(L.max(2,keepdims=True)-.45,0,1))   # luz forte vira disco
    coc=forca*np.abs(1/fD-1/d); coc=np.where((d>perto)&(d<longe),0,coc); coc=np.clip(coc,0,mx); fr=d<perto; out=L.copy(); R=[1.5,3,5,8,12,17,22]
    def disco(r): k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(r)+1,)*2).astype(np.float32); return k/k.sum()
    M=(d>=longe).astype(np.float32); base=L*M[...,None]
    for i,r in enumerate(R):
        if r>mx: break
        k=disco(r) if r>=3 else None; f=(lambda a:cv2.filter2D(a,-1,k)) if k is not None else (lambda a:cv2.GaussianBlur(a,(0,0),1)); b=f(base)/np.maximum(f(M),1e-3)[...,None]; p=R[i-1] if i else 0; w=np.clip((coc-p)/(r-p),0,1)*M; out=out*(1-w[...,None])+b*w[...,None]
    if fr.any():
        w=cv2.GaussianBlur((np.clip(coc/8,0,1)*fr).astype(np.float32),(0,0),6)[...,None]; out=out*(1-w)+cv2.GaussianBlur(L,(0,0),6)*w
    e=lambda x:np.clip(np.where(x<=1,x,1),0,1)**(1/2.2)*255; o=e(out); o[(d>=perto)&(d<longe)]=I[(d>=perto)&(d<longe)]; return o.astype(np.uint8)
S=[('P3n','Z3',2.0,12,6.2,55,9),('P6','Z6',0,2.6,.75,10,9),('P7','Z7',3,10,6.3,70,9),('P8','Z8',1.6,5.2,3.1,34,13)]
for a,z,p,l,f,k,m in S: cv2.imwrite(f'/tmp/ih/F{a[1]}.png',foco(a,z,p,l,f,k,m))
cv2.imwrite('/tmp/ih/F3L.png',foco('P3L','Z3L',7,12,9.8,80,8))
