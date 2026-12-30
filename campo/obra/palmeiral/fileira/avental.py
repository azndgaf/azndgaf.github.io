# Avental de feirante (46 x 70 cm), brim verde com bolso e nó de banana, e a cortina de crochê. python3 avental.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; tau=2*np.pi
for k,(nome,h,man) in enumerate((('avental_a','3f5c46',3),('avental_b','8b8468',5))):
    T=Tela(1536,2304,.46,.70); U,V=T.X,T.Y; a,b=T.ru(.12,1+k,4),T.ru(.003,2,3); tr=.5+.5*np.sin((U+V)/.0011*tau); H=tr*.00016+(b-.5)*.00004; c=lin(h)*(.66+.42*tr[...,None])*(.84+.32*a[...,None]); bol=np.minimum(np.minimum(U-.08,.38-U),np.minimum(V-.36,.57-V)); e=ss(0,.0008,bol); H+=e*.0009; cos_=np.maximum.reduce([np.exp(-((bol-q)/.0005)**2) for q in(.004,.009)]+[np.exp(-((np.minimum(np.minimum(U,.46-U),np.minimum(V,.70-V))-q)/.0005)**2) for q in(.006,.012)]+[np.exp(-((U-.23)/.0005)**2)*(bol>0)]); pt=ss(-.1,.3,np.sin((U+V)/.0036*tau)); c=mx(c,lin('c2b48c'),cos_*pt*.8); H+=cos_*pt*.0004; c*=(1-.4*np.exp(-(np.clip(-bol,0,1)/.0025)**2)*(bol<0))[...,None]
    g=np.random.default_rng(k)
    for _ in range(man): x,y,R=g.uniform(.08,.38),g.uniform(.15,.62),g.uniform(.015,.05); q=ss(.0,.3,1-np.hypot((U-x)/R,(V-y)/(R*1.4))+.9*(T.ru(.03,30+_,3)-.5)); c=mx(c,lin('2f2418'),q*.40)   # nódoa de banana não sai
    c=mx(c,c*1.35+.02,ss(.55,.85,a)*.35*ss(.2,.5,V)); salva_n(T.normal(H,1.),f'T_pf_{nome}_normal.jpg',None,91); salva(l2s(np.clip(c,0,1)),f'T_pf_{nome}_cor.jpg',None,91); salva(np.stack([np.clip(1-.5*cos_,.4,1),np.full_like(H,.9),0*H],-1),f'T_pf_{nome}_orm.jpg',(768,1152),88)
print('ok avental')
