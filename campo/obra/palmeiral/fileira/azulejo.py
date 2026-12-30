# Azulejo de 15 x 15 desenhado por nós. Esmalte é vidro: ondinha, poça na borda, poro, gota do forno; craquelê só em quatro das oito peças, com sujeira dentro. python3 azulejo.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; T=Tela(4096,2048,.6,.3); X,Y=T.X,T.Y; r=T.ru; i=np.floor(X/.15)+4*np.floor(Y/.15); u=(X%.15)/.15*2-1; v=(Y%.15)/.15*2-1; h=lambda k:np.abs(np.sin((i+1)*k)*4375.85)%1; v1,v2,v3,v4=r(.12,1,4),r(.03,2,5),r(.008,3,4),r(.002,4,3); g=np.random.default_rng(3)
tr=.012*(r(.05,7,3)-.5)*2; dx,dy=(h(3.1)-.5)*.05,(h(7.7)-.5)*.05; a=np.arctan2(v-dy,u-dx); R=np.hypot(u-dx,v-dy)+tr
fl=.30+.13*np.abs(np.cos(2*a))**1.6; m=ss(.035,-.02,R-fl)*(.55+.45*ss(.10,.32,R)); m=np.maximum(m,ss(.03,-.01,np.abs(R-fl-.045)-.014)); m=np.maximum(m*(1-ss(.10,.075,R)),ss(.045,.03,R))
ab=np.abs(((a+np.pi/4)%(np.pi/2))-np.pi/4); fo=ss(.03,-.02,np.hypot((R-.70)/.20,(ab-np.pi/4)*R/.075)-1); fo=np.maximum(fo,ss(.012,.0,np.abs(ab-np.pi/4)*R-.012)*(R>.45)*(R<.95)); m=np.maximum(m,fo*.85)
c=np.hypot(1-np.abs(u),1-np.abs(v))+tr; m=np.maximum(m,np.maximum(ss(.02,-.01,np.abs(c-.36)-.022),ss(.03,-.01,c-.20)*.9)); pinc=r(.012,9,4,.6,.35,2.5); m*=.66+.62*(pinc-.25)
fun=lin('c3c5b9')*(.90+.13*h(5.3)[...,None])*(.95+.09*v1[...,None]); cor=mx(fun,lin('2b4a75')*(.62+.75*v2[...,None])*(1+.25*(h(9.1)-.5))[...,None],np.clip(m,0,1)*.94); cor=mx(cor,lin('5d7fa8'),np.clip(T.borra(m.astype(f4),.0022)-m,0,1)*.45)   # o azul sangrou no esmalte
d=.075*(1-np.maximum(np.abs(u),np.abs(v))); poca=np.exp(-((d-.0032)/.0022)**2)*ss(-.6,1.,v+.5*(v2-.5)); H=(v1-.5)*.00042+(r(.034,11,2)-.5)*.00016+(r(.010,12,2)-.5)*.000022+poca*.00012; rug=.045+.035*v2
got=np.zeros_like(X)
for k in(1,4,6): x,y=(k%4)*.15+g.uniform(.03,.12),(k//4)*.15+g.uniform(.03,.07); l=g.uniform(.03,.06); got+=np.exp(-((X-x-.002*np.sin(Y*90))/.0042)**2)*ss(y,y+.02,Y)*ss(y+l+.004,y+l-.003,Y)*(1+.8*np.exp(-((Y-y-l+.004)/.005)**2))
H+=got*.00022
po=np.zeros((T.h,T.w),np.uint8); [cv2.circle(po,(int(x*T.px*8),int(y*T.py*8)),int(q*T.px*8),int(g.uniform(130,255)),-1,cv2.LINE_AA,3) for x,y,q in zip(g.random(420)*.6,g.random(420)*.3,g.gamma(2.,.00016,420)+.00012)]; po=po.astype(f4)/255; H-=po*.00035; cor=mx(cor,lin('5a4c38'),po*.75); rug+=po*.5
pts=np.stack([g.random(3000)*.6,g.random(3000)*.3],-1); _,e,_=T.cacos(0,0,pts); tem=(h(11.)>.42)*ss(.36,.62,v1+.25*(h(4.4)-.3)); cr=ss(.00030,.00005,e)*tem*(.35+.9*ss(.35,.6,v2)); cor=mx(cor,lin('6d5a3f'),np.clip(cr,0,1)*.55); H-=cr*.00002; rug+=cr*.12
sj=ss(.0045,.0,d+.004*(v2-.5))*.42; cor=mx(cor,lin('7d6c50'),sj); rug+=sj*.30
q=np.array([(-1,-1),(1,1),(1,-1),(-1,1)])[(i.astype(int))%4]; ld=.11-np.hypot(u-q[...,0],v-q[...,1])+.10*(v2-.5)+.05*(v3-.5); la=ss(.0,.012,ld)*(h(13.7)>.70); H=H*(1-la)-la*(.0011+.0006*v3); bl=np.exp(-((ld)/.010)**2)*(h(13.7)>.70); cor=mx(cor,lin('dcd8ca'),bl*.6); cor=mx(cor,lin('9d6a4c')*(.65+.6*v3[...,None]),la); rug=rug*(1-la)+.92*la
# o que o tempo pôs por cima: arco do pano, respingo seco, dedo. Só mexe no brilho
for k,(x,y,R0) in enumerate(((.07,.21,.075),(.40,.16,.09),(.55,.28,.10))): rr=np.hypot(X-x,(Y-y)); arc=np.exp(-((rr-R0)/.016)**2)*(.5+.5*np.sin(rr/.0011*2*np.pi+3*v2))*ss(.35,.6,v2); rug+=arc*.13
for _ in range(60): x,y,q_=g.uniform(0,.6),g.uniform(0,.3),g.uniform(.0012,.0045); rr=np.hypot(X-x,Y-y)/q_; an=np.exp(-((rr-1)/.16)**2); rug+=an*.22+(rr<1)*.05; cor=mx(cor,lin('d6d3c6'),an*.16)
rug+=ss(.60,.80,v2+.25*(v1-.5))*.16; rug=np.clip(rug,.035,.95)
salva_n(T.normal(H,1.),'T_pf_azul_normal.jpg',None,94); salva(l2s(cor),'T_pf_azul_cor.jpg',None,92); salva(np.stack([1-.4*la,rug,np.zeros_like(X)],-1),'T_pf_azul_orm.jpg',(2048,1024),93)
T=Tela(1024,1024,.25,.25); g1,g2,g3=T.ru(.05,1,4),T.ru(.004,2,3),T.ru(.0012,3,2); fu=ss(.66,.80,T.ru(.0035,5,2)); H=(g1-.5)*.0009+(g2-.5)*.0006+(g3-.5)*.00025-fu*.0011; cor=lin('a29a88')*(.72+.4*g1[...,None])*(.85+.3*g3[...,None]); cor=mx(cor,lin('4a4032'),fu*.6); salva_n(T.normal(H,1.),'T_pf_rejunte_normal.jpg',None,91); salva(l2s(cor),'T_pf_rejunte_cor.jpg',None,91); salva(np.stack([1-.6*fu,.90+.06*g2,0*H],-1),'T_pf_rejunte_orm.jpg',(512,512),90); print('ok azulejo')
