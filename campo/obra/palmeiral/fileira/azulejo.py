# Azulejo de 15 x 15 desenhado por nós: galho em cruz e quarto de estrela, azul sobre leitoso. Oito peças com queima, craquelê e lasca próprios. python3 azulejo.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; T=Tela(4096,2048,.6,.3); X,Y=T.X,T.Y; r=T.ru; i=np.floor(X/.15)+4*np.floor(Y/.15); u=(X%.15)/.15*2-1; v=(Y%.15)/.15*2-1; h=lambda k:np.abs(np.sin((i+1)*k)*4375.85)%1; v1,v2,v3,v4=r(.12,1,4),r(.03,2,5),r(.008,3,4),r(.002,4,3)
tr=.012*(r(.05,7,3)-.5)*2; dx,dy=(h(3.1)-.5)*.05,(h(7.7)-.5)*.05; a=np.arctan2(v-dy,u-dx); R=np.hypot(u-dx,v-dy)+tr
fl=.30+.13*np.abs(np.cos(2*a))**1.6; m=ss(.035,-.02,R-fl)*(.55+.45*ss(.10,.32,R))                                   # flor de quatro pétalas
m=np.maximum(m,ss(.03,-.01,np.abs(R-fl-.045)-.014)); m=np.maximum(m*(1-ss(.10,.075,R)),ss(.045,.03,R))
ab=np.abs(((a+np.pi/4)%(np.pi/2))-np.pi/4); fo=ss(.03,-.02,np.hypot((R-.70)/.20,(ab-np.pi/4)*R/.075)-1); fo=np.maximum(fo,ss(.012,.0,np.abs(ab-np.pi/4)*R-.012)*(R>.45)*(R<.95)); m=np.maximum(m,fo*.85)
c=np.hypot(1-np.abs(u),1-np.abs(v))+tr; m=np.maximum(m,np.maximum(ss(.02,-.01,np.abs(c-.36)-.022),ss(.03,-.01,c-.20)*.9))   # o canto fecha um círculo com os três vizinhos
m*=.72+.45*(r(.02,9,3)-.3); fun=lin('cfd0c4')*(.93+.10*h(5.3)[...,None])*(.96+.07*v1[...,None]); cor=mx(fun,lin('31507a')*(.75+.5*v2[...,None])*(1+.25*(h(9.1)-.5))[...,None],np.clip(m,0,1)*.92); H=(v1-.5)*.0005+m*.00004+(v3-.5)*.00002; rug=.11+.05*v2
g=np.random.default_rng(3); pts=np.stack([g.random(5200)*.6,g.random(5200)*.3],-1); _,e,_=T.cacos(0,0,pts); cr=ss(.0005,.0,e)*ss(.45,.62,v1+.5*(h(11.)-.5)); cor*=(1-.35*cr)[...,None]
d=.075*(1-np.maximum(np.abs(u),np.abs(v))); sj=ss(.012,.0,d+.010*(v2-.5))*.45; cor=mx(cor,lin('8a7a5e'),sj); rug+=sj*.35
q=np.array([(-1,-1),(1,1),(1,-1),(-1,1)])[(i.astype(int))%4]; la=ss(.0,.03,.16-np.hypot(u-q[...,0],v-q[...,1])+.12*(v2-.5))*(h(13.7)>.55); cor=mx(cor,lin('a5816a')*(.8+.4*v3[...,None]),la); H-=la*.0012; rug=rug*(1-la)+.9*la; po=ss(.55,.8,v2+.2*(v1-.5))*.18; cor=mx(cor,lin('8d8168'),po); rug+=po*.7
salva_n(T.normal(H,1.),'T_pf_azul_normal.jpg',(2048,1024),91); salva(l2s(cor),'T_pf_azul_cor.jpg',(2048,1024),92); salva(np.stack([np.ones_like(X),rug,np.zeros_like(X)],-1),'T_pf_azul_orm.jpg',(2048,1024),90); print('ok azulejo')
