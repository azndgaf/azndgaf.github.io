import sys,cv2,numpy as np,json; sys.path.insert(0,'.'); import cor
def cor_(p,v):
    a=[cv2.imread(f'../{p}/T_{p}_{v}_{s}.jpg')[...,::-1].astype('f4')/255 for s in('mse','ccl')]; M=json.load(open(f'../{p}/ficha.json'))['melanina']; m,c=a; C=cor.le(cor.lut(),M*(m[...,0]/.78)**.85,.0094*(np.maximum(m[...,1],.02)/.135)**1.45); C*=1-m[...,2:]*np.array([.24,.115,.035]); C*=1-c[...,2:]*np.array([.46,.44,.38]); return (np.maximum(C,0)**(1/2.2)).astype('f4')
O_=[]
for p,cx,px0,lados in(('ele2',336.5,20.85,((860,'esq',1),(1808,'dir',-1))),('ele3',330,20.9,((833,'esq',1),(1836,'dir',-1)))):
    k=json.load(open(f'../{p}/pontos.json')); I=cv2.imread(f'../../../fotos/limpa-{p}.jpg')[...,::-1].astype('f4')/255; f=1.35; yy,xx=np.mgrid[0:I.shape[0],0:900].astype('f4'); O,N,B,Q=[k[a] for a in('olho','nariz','boca','queixo')]; E=640/k['pup']; z=k['olho']-(yy-366*f)/(px0*f); v=200+np.where(z>N,1000+(O-z)/(O-N)*450,np.where(z>B,1450+(N-z)/(N-B)*210,np.where(z>Q,1660+(B-z)/(B-Q)*440,2100+(Q-z)*E))); L=[]
    F=I[:,:900]; C=cv2.remap(cor_(p,'frente'),(1024+(xx-cx*f)/(px0*f)*E).astype('f4'),v.astype('f4'),1,borderMode=1); L+=[F,F*.5+C*.5]
    for nx,s,d in lados: x0=0 if s=='esq' else 0; F=I[:,900:1800] if s=='esq' else I[:,1800:]; o0=900 if s=='esq' else 1800; dep=((xx+o0)-nx*f)*d/(px0*f); C=cv2.remap(cor_(p,s),(200+dep*930/(k['ponta_nariz']-k['orelha'])).astype('f4'),v.astype('f4'),1,borderMode=1); L.append(F*.5+C*.5*(F.sum(-1,keepdims=True)>.15))
    O_.append(np.hstack([q[180:1130] for q in L]))
a=(np.vstack(O_)*255).clip(0,255).astype('u1')[...,::-1]; cv2.imwrite('/tmp/r/a.jpg',cv2.resize(a,None,fx=.55,fy=.55,interpolation=3),[1,92])
