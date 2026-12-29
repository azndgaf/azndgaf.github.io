"""Marcas leves, uma por folha, cor em alfa. python3 marcas_leves.py pasta. Desenhado por conta, sem foto."""
import numpy as np,cv2,sys
S=sys.argv[1].rstrip('/')+'/';cl=lambda a:np.clip(a,0,1);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(cl((x-a)/(b-a)));G=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);RN=np.random.default_rng
def rui(N,M,s,sd): a=G(RN(sd).normal(size=(N,M)),s);return (a-a.mean())/a.std()
def rgba(nm,rgb,a): cv2.imwrite(S+nm,(cl(np.dstack([rgb[...,::-1],a]))*255+.5).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,9])
# folhas de frente: 100 px = 1 cm, pupilas (704,1000) e (1344,1000), nariz 1450
N,M=2560,2048;y,x=np.mgrid[0:N,0:M].astype('f4');x=(x-1024)/100;y=(y-1000)/100;g=lambda cx,cy,rx,ry:np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
r1,r2,r3=rui(N,M,80,1),rui(N,M,30,2),rui(N,M,7,3)
peso=cl(.95*g(0,2.5,1.5,1.5)+.85*g(-2.9,2.6,1.9,1.0)+.75*g(2.9,2.7,1.8,1.0)+.10*g(0,-3.2,4,1.6))*cl(.75+.35*r2)*(1-cl(g(-3.2,-.1,1.7,.9)+g(3.2,-.1,1.7,.9)))
a=np.zeros((N,M),'f4');tom=np.zeros((N,M),'f4');rn=RN(9)
for _ in range(9000):
    px,py=rn.integers(200,M-200),rn.integers(400,1900)
    if rn.random()>peso[py,px]*.85: continue
    r=100*np.clip(rn.lognormal(-3.25,.40),.018,.085);R=int(r*3)+2;dy,dx=np.mgrid[-R:R+1,-R:R+1];f=rn.random(3)*6.3;t=np.arctan2(dy,dx);w=np.hypot(dx,dy*rn.uniform(1,1.4))/(r*(1+.13*np.sin(2*t+f[0])+.08*np.sin(3*t+f[1])));k=rn.uniform(.35,1)*np.exp(-w**2.2);s=np.s_[py-R:py+R+1,px-R:px+R+1];a[s]=np.maximum(a[s],k)
rgba('sarda_leve_frente.png',np.dstack([.42+.03*r2,.23+.02*r2,.14+.01*r2]),cl(G(a,.7)*(1+.10*r3)))
# sol no nariz: dorso, ponta e um sopro na maça, com borda que some
q=cl((.90*g(.05,2.7,1.45,1.7)+.35*g(0,1.2,.7,1.1)+.30*g(-2.6,2.9,1.5,.9)+.24*g(2.6,2.9,1.4,.9))*(1+.16*r1+.13*r2+.05*r3));q=G(q,14);rgba('sol_nariz_frente.png',np.ones((N,M,3))*[.78,.33,.27],q*.62)
# cicatriz pequena: carimbo de 2 x 1 cm, 1,1 cm de risco, sem ponto de costura
N,M=512,1024;y,x=np.mgrid[0:N,0:M]/512.;x-=1;y-=.5;an=-.92;u=x*np.cos(an)+y*np.sin(an);v=-x*np.sin(an)+y*np.cos(an);v=v-.05*np.sin(u*2.6+.4)-.010*np.sin(u*11+1);n1,n2=rui(N,M,11,5),rui(N,M,3,6)
lg=(.030+.011*np.sin(u*5+.7)+.004*n1)*np.sqrt(cl(1-(u/.56)**2))+1e-4;p=sm(-.56,-.38,u)*sm(.56,.34,u);c=np.exp(-(np.abs(v)/lg)**2.6)*p;b=np.exp(-((np.abs(v)-lg*1.5)/.035)**2)*p;t=c[...,None]
rgba('cicatriz_pequena_cor.png',np.array([.88,.70,.62])*t+np.array([.70,.42,.35])*(1-t)+.012*n2[...,None],cl(c*.95+b*.34))
h=(-.0095*c*(1+.12*n1)+.003*b);gy,gx=np.gradient(h,1/512);n=np.stack([-gx,gy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);cv2.imwrite(S+'cicatriz_pequena_normal.png',((n*.5+.5)*255+.5).astype('u1')[...,::-1]);sem=np.exp(-(np.abs(v)/(lg*1.9+.05))**4)*p;cv2.imwrite(S+'cicatriz_pequena_sem_pelo.png',((1-sem)*255).astype('u1'));np.savez('/home/claude/tmp/ent2/leve.npz',H=h,SC=sem)
# pinta: carimbo de 0,5 cm
y,x=(np.mgrid[0:256,0:256]-128)/128*.25;t=np.arctan2(y,x);w=np.hypot(x,y*1.12)/(.085*(1+.06*np.sin(2*t+1)+.04*np.sin(3*t)));k=np.exp(-w**5)*.85;m=rui(256,256,9,8);rgba('pinta.png',np.dstack([.33+.03*m,.19+.02*m,.13+.015*m]),k)
