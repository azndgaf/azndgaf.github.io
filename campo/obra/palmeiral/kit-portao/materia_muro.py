# Muro do kit: reboco nu, bloco cerâmico baiano e bloco de concreto. 1,20 m que emenda. python3 materia_muro.py
exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/materia_ferro.py').read().split('# ordem de queda')[0]); g=np.random.default_rng(77)
sr=lambda a:(np.where(np.clip(a,0,1)<=.0031308,a*12.92,1.055*np.clip(a,1e-6,1)**(1/2.4)-.055)); w=lambda n_,a,q_=90:cv2.imwrite(O+n_,(np.clip(a[...,::-1],0,1)*255+.5).astype('u1'),[1,q_]); Y,X=np.mgrid[0:N,0:N].astype('f4')*(M/N); Zp=M-Y
def nor(H): ch=np.stack([np.roll(H,1,1)-np.roll(H,-1,1),np.roll(H,1,0)-np.roll(H,-1,0)],-1)*(N/M/2); ch[...,1]*=-1; n=np.dstack([ch,np.ones((N,N),'f4')]); return n/np.linalg.norm(n,axis=2)[...,None]
a1,a2,a3,a4=ru(.5,2.2),ru(.05,1.9),ru(.0042,1.3,corte=.0010),ru(.0018,1.0,corte=.0005); desemp=ru(.35,1.8,.25,5.)
H=.0007*a1+.00016*desemp+.00020*a3+.00006*a4-.0008*ss(2.2,3.,ru(.006,1.8)); c=lin('9b9080')*(1+.10*a1+.05*a2+.10*a3)[...,None]; c=mx(c,lin('6f675a'),ss(1.2,2.4,a3)*.6); c=mx(c,lin('b9b0a0'),ss(1.3,2.4,-a3)*.5); w('T_kit_muro_reboco.jpg',sr(c)); w('T_kit_muro_reboco_normal.jpg',nor(H)*.5+.5,91)
def blocos(nome,bw,bh,cores,riscado,ju,massa,torto):
    nx,ny=round(M/bw),round(M/bh); H=np.zeros((N,N),'f4'); C=np.zeros((N,N,3),'f4'); H[:]=-.006+.0016*a2+.0009*a3; C[:]=(lin(massa)*(1+.10*a2+.12*a3)[...,None])
    borda=.0022*a2*.6+.0012*a3*.5
    for j in range(ny):
        for i in range(nx):
            ox=(i+.5*(j%2))*bw+g.normal(0,.002); oz=j*bh+g.normal(0,.0018); u=(X-ox+M*.5)%M-M*.5; v=(Zp-oz+M*.5)%M-M*.5; d=np.minimum(np.minimum(u,bw-u),np.minimum(v,bh-v))-ju/2+borda; m=ss(0,.0022,d); on=m>.02
            if not on.any(): continue
            t,z=g.normal(0,torto),g.normal(0,.0016); h=z+(v-bh/2)*t+(u-bw/2)*g.normal(0,torto*.6)-.0030*np.exp(-np.maximum(d,0)/.003)+.00022*a3
            if riscado: h=h-.0011*(np.sin(v/bh*2*pi_*9)>.55)
            k=lin(cores[g.integers(len(cores))])*g.uniform(.86,1.10); cc=k*(1+.07*a1+.08*a2+.09*a3)[...,None]; H=np.where(on,H*(1-m)+h*m,H); C=np.where(on[...,None],C*(1-m[...,None])+cc*m[...,None],C)
    baba=ss(1.0,2.0,a2+.7*a1)*ss(-.004,-.0005,H-bl(H,.02))*.0; C*=(1-.35*ss(.0005,.006,bl(H,.012)-H))[...,None]; w(f'T_kit_muro_{nome}.jpg',sr(C)); w(f'T_kit_muro_{nome}_normal.jpg',nor(H)*.5+.5,91)
pi_=np.pi; blocos('baiano',.30,.20,('95604a','a06c56','8b5643','a67a61'),True,.013,'8d8474',.012); blocos('concreto',.40,.20,('8d8a83','97938a','827f79'),False,.011,'99948a',.007)
print({f:os.path.getsize(O+f)>>10 for f in os.listdir(O) if 'muro' in f})
