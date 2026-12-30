# Pano com fio de verdade: felpa, malha e lona de rede, em ladrilho de 25 cm que repete. python3 trama.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; n=1024; T=Tela(n,n,.25,.25); X,Y=T.X,T.Y; tau=2*np.pi; g=np.random.default_rng(4)
def ladr(s,k): a=np.random.default_rng(k).standard_normal((n,n)).astype(f4); f=np.fft.fft2(a); q=np.fft.fftfreq(n)*n; e=np.exp(-((q[:,None]**2+q[None]**2)*(s*tau/n)**2)/2); o=np.real(np.fft.ifft2(f*e)).astype(f4); return np.clip(.5+(o-o.mean())/(o.std()*5),0,1)
def sai(nome,cor,H,rug): salva_n(T.normal(np.tile(H,(1,1)),1.),f'T_pf_{nome}_normal.jpg',None,92); salva(l2s(np.clip(cor,0,1)),f'T_pf_{nome}_cor.jpg',None,92); jt=np.clip(T.borra(H,.0015)-H,0,1); salva(np.stack([np.clip(1-jt*700,.35,1),np.full_like(H,rug),0*H],-1),f'T_pf_{nome}_orm.jpg',(512,512),90)
a,b=ladr(14,1),ladr(70,2)
# felpa: laçada em pé, cada uma tombada para um lado; onde a mão lavou demais ela deitou
m=np.zeros((n,n),f4); N=108; c=n/N
for i in range(N):
    for j in range(N):
        x,y=(j+.5+(i%2)*.5+g.normal(0,.16))*c,(i+.5+g.normal(0,.16))*c; t=g.uniform(0,3.14); q=np.zeros((21,21),np.uint8); cv2.ellipse(q,(10,10),(6,3),np.degrees(t),0,360,int(g.uniform(120,255)),-1,cv2.LINE_AA); x0,y0=int(x)-10,int(y)-10; ix=np.ix_(np.arange(y0,y0+21)%n,np.arange(x0,x0+21)%n); m[ix]=np.maximum(m[ix],q/255.)
m=cv2.GaussianBlur(m,(0,0),.9); H=m*.0016*(.5+.8*a)
# cada toalha é uma peça inteira (34 x 50 cm): barra tecida sem laçada, listra, bainha com ponto, e a mancha de esmalte que acetona não tira
TT=Tela(1088,1600,.34,.50); U,V=TT.X,TT.Y; mt=np.tile(m,(2,2))[:1600,:1088]; aa,bb=TT.ru(.09,1,4),TT.ru(.25,2,4); lp=lambda x,c,w:ss(w,w*.7,np.abs(x-c))
for k,(nome,h,li,no) in enumerate((('felpa_a','c9c4b5','8f4a58',1),('felpa_b','b98f93','d3c9b8',0),('felpa_c','8f8ba3','4f5470',2))):
    dob=np.maximum(lp(V,.435,.020),lp(V,.060,.020)*(k!=1)); bai=np.clip(ss(.013,.011,np.minimum(V,.50-V))+ss(.007,.006,np.minimum(U,.34-U)),0,1); lis=np.maximum.reduce([lp(V,.435,.012),lp(V,.405,.003),lp(V,.465,.003)]+([lp(V,.060,.012)] if k!=1 else [])); fe=(1-dob)*(1-bai); tec=.5+.5*np.sin(U/.0011*tau)*np.sin(V/.0014*tau); gas=ss(.45,.8,aa)*.45
    H=mt*.0016*(.5+.8*aa)*fe*(1-gas)+(1-fe)*(tec*.0002+.0005)+bai*.0012; pt=ss(.0006,.0003,np.abs(np.minimum(V,.50-V)-.0105))*(np.sin(U/.0042*tau)>-.3); H-=pt*.0006
    c=lin(h)*(.50*fe+.62*mt*fe+(.80+.20*tec)*(1-fe))[...,None]*(.84+.30*bb[...,None]); c=mx(c,lin(li)*(.60+.40*tec*(1-fe)+.4*mt*fe)[...,None]*(.9+.2*aa[...,None]),lis*.9); c*=(1-.35*pt)[...,None]
    g2=np.random.default_rng(20+k)
    for _ in range(no*3): x,y,R=g2.uniform(.04,.30),g2.uniform(.12,.38),g2.uniform(.004,.013); e=ss(.0,.25,1-np.hypot((U-x)/R,(V-y)/(R*g2.uniform(.6,1.5)))+.7*(TT.ru(.012,60+_,3)-.5)); c=mx(c,lin(['7d2436','a8505c','5a3a5a'][_%3])*(.6+.5*mt[...,None]),e*.62)
    T_=T; pinta_n=TT.normal(H,1.); jt=np.clip(TT.borra(H,.0015)-H,0,1); salva_n(pinta_n,f'T_pf_{nome}_normal.jpg',None,92); salva(l2s(np.clip(c,0,1)),f'T_pf_{nome}_cor.jpg',None,92); salva(np.stack([np.clip(1-jt*700,.35,1),np.full_like(H,.95),0*H],-1),f'T_pf_{nome}_orm.jpg',(544,800),90)
# rede: urdume grosso de algodão, listra com cor de tinta que já lavou
w=(X/.25*96)%1; k=np.floor(X/.25*96); l=(Y/.25*64+k%2*.5)%1; fi=np.sqrt(np.clip(1-(2*w-1)**2,0,1))*(.55+.45*np.sin(np.pi*l)); H=fi*.0011*(.8+.4*a); fx=np.select([k<18,k<24,k<40,k<46,k<70,k<76],[0,1,2,1,0,3],2); pal=np.stack([lin(q) for q in('a99f86','5a6f72','8d4a35','b98a3e')]); sai('rede',pal[fx]*(.40+.68*fi[...,None])*(.86+.28*b[...,None]),H,.93)
# lona de capa: plástico trançado
tr=.5+.5*np.sin(X/.25*tau*90)*np.sin(Y/.25*tau*90); sai('capa',lin('5f6468')*(.75+.30*tr[...,None])*(.8+.4*b[...,None]),tr*.00025+(a-.5)*.0012,.52); print('ok trama')
