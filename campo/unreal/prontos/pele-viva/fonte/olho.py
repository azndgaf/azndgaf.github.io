import numpy as np,cv2,os
A='/home/claude/azndgaf.github.io/campo/unreal/prontos/pele-viva/olho/'; os.makedirs(A,exist_ok=True); S=1024; rn=np.random.default_rng(8); V=np.zeros((S*2,S*2),'f4')
def ramo(p,a,l,w,k):
    q=np.array(p,float); n=int(l/6)
    for i in range(n):
        a+=rn.normal(0,.20); r=np.array([S,S])-q; alvo=np.arctan2(r[1],r[0]); d=(alvo-a+np.pi)%(2*np.pi)-np.pi; a+=.05*d; q2=q+6*np.array([np.cos(a),np.sin(a)]); f=1-i/n
        if np.hypot(*(q2-S))<430: break
        L=np.zeros_like(V); 
        cv2.line(V,tuple(int(x*8) for x in q),tuple(int(x*8) for x in q2),float(min(1,.25+.75*w/3.4)*(.35+.65*f)),max(1,int(round(w*(.5+.5*f)))),cv2.LINE_AA,3); q=q2
        if k and rn.random()<.09: ramo(q,a+rn.choice([-1,1])*rn.uniform(.3,.8),l*(1-i/n)*rn.uniform(.35,.7),w*.62,k-1)
for t in rn.uniform(0,2*np.pi,46):
    c=abs(np.cos(t)); 
    if rn.random()>.25+.75*c**2: continue
    ramo((S+960*np.cos(t),S+960*np.sin(t)),t+np.pi+rn.normal(0,.3),rn.uniform(200,560)*(.5+.6*c),rn.uniform(1.6,3.8)*(.6+.5*c),3)
V=cv2.GaussianBlur(V,(0,0),1.1); V=cv2.resize(V,(S,S),interpolation=3); yy,xx=np.mgrid[0:S,0:S]/S*2-1; r=np.hypot(xx,yy); ang=np.abs(xx)/np.maximum(r,1e-3); base=np.stack([np.full_like(r,.56),np.full_like(r,.47),np.full_like(r,.41)],-1); k=(np.clip((np.abs(xx)-.45)/.5,0,1)**1.5*ang)[...,None]; base=base*(1-k*.55)+k*.55*np.array([.55,.30,.26]); f=cv2.GaussianBlur(rn.normal(0,1,(S,S)).astype('f4'),(0,0),30); f/=f.std(); base*=(1+.035*f)[...,None]; base=base*(1-V[...,None]*np.array([.18,.62,.66])); l=np.exp(-((r-.44)/.03)**2)[...,None]; base=base*(1-.35*l); s=np.where(base<=.0031308,base*12.92,1.055*np.maximum(base,1e-6)**(1/2.4)-.055); cv2.imwrite(A+'T_olho_branco.png',(s.clip(0,1)*255+.5).astype('u1')[...,::-1]); cv2.imwrite('/tmp/r/b.jpg',(s.clip(0,1)*255)[...,::-1].astype('u1'))
