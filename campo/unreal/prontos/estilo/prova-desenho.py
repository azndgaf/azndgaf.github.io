# Ramo de cafe, traco nosso, com pontilhismo. 2400x960, preto = tinta
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
S=2; W,H=2400*S,960*S; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); R=np.random.default_rng(5)
def linha(P,w0,w1):
    n=len(P)
    for i in range(n-1):
        t=i/(n-1); w=(w0+(w1-w0)*t)*S; x0,y0=P[i]; x1,y1=P[i+1]; d.line((x0,y0,x1,y1),fill=255,width=max(1,int(w))); r=w/2; d.ellipse((x1-r,y1-r,x1+r,y1+r),fill=255)
def ponto(x,y,r): d.ellipse((x-r*S,y-r*S,x+r*S,y+r*S),fill=255)
haste=lambda t:(W*(.05+.80*t),H*(.55+.13*math.sin(t*5.2-.6)-.05*t))
T=np.linspace(0,1,260); P=[haste(t) for t in T]; linha(P,15,5)
def folha(t,lado,L,ab):
    x,y=haste(t); x2,y2=haste(min(t+.01,1)); a=math.atan2(y2-y,x2-x)+lado*ab; ca,sa=math.cos(a),math.sin(a); L*=S
    f=lambda u,v:(x+ca*u*L-sa*v*L, y+sa*u*L+ca*v*L); larg=lambda u:.225*math.sin(math.pi*u**.82)*(1+.05*math.sin(u*24)); cv=lambda u:lado*.13*math.sin(u*math.pi)
    U=np.linspace(0,1,90); A=[f(u,cv(u)+larg(u)) for u in U]; B=[f(u,cv(u)-larg(u)) for u in U]
    d.polygon(A+B[::-1],fill=0); linha(A,6,4); linha(B,6,4); linha([f(u,cv(u)) for u in U],6,2)
    for k in range(8):
        u=.10+k*.10
        for s in(1,-1): V=np.linspace(0,1,22); linha([f(u+.12*v**1.1,cv(u+.12*v)+s*larg(min(u+.12*v,1))*.94*v) for v in V],3.2,1.4)
    for _ in range(3400):   # sombra em pontos, mais densa junto da nervura e de um lado
        u=R.random(); v=R.beta(.9,2.3); s=1 if R.random()<.74 else -1
        if R.random()<(1-v)**1.2: q=f(u,cv(u)+s*larg(u)*v*.97); ponto(*q,R.uniform(1.0,2.1))
for t,l,L,a in((.10,-1,380,.95),(.12,1,360,.95),(.34,-1,430,.9),(.36,1,410,.95),(.58,-1,410,.85),(.60,1,390,.9),(.80,-1,330,.75),(.82,1,320,.8),(.985,1,300,.05)): folha(t,l,L,a)
def graos(t,n):
    x,y=haste(t)
    for k in range(n):
        a=2*math.pi*k/n+R.uniform(-.3,.3); r=R.uniform(48,58)*S; cx,cy=x+math.cos(a)*r*1.05,y+math.sin(a)*r*.95; q=41*S; d.ellipse((cx-q,cy-q,cx+q,cy+q),fill=0,outline=255,width=6*S); d.ellipse((cx+q*.30,cy-q*.62,cx+q*.52,cy-q*.40),outline=255,width=3*S)
        for _ in range(900):
            b=R.uniform(0,2*math.pi); z=q*math.sqrt(R.random()); px,py=math.cos(b)*z,math.sin(b)*z
            if R.random()<np.clip((-px*.6+py*.8)/q*.75+.32,0.02,1): ponto(cx+px,cy+py,R.uniform(1.1,2.2))
for t,n in((.225,5),(.47,6),(.70,5)): graos(t,n)
im.resize((2400,960),Image.LANCZOS).save('traco.png')
a=np.asarray(im.resize((2400,960),Image.LANCZOS)).astype(float)/255
Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save('adesivo.png')
# na pele: a tinta espalha uns 0,25 mm, a densidade varia e o ponto fino clareia
from scipy.ndimage import gaussian_filter as G
e=.60*G(a,2.3)+.40*G(a,5.0); n=G(R.normal(0,1,a.shape),26); n/=n.std(); m=G(R.normal(0,1,a.shape),3); m/=m.std(); e=np.clip(e*1.30*(1+.09*n+.05*m),0,1)**.95
Image.fromarray((np.clip(e,0,1)*255).astype('uint8')).save('tinta.png')
