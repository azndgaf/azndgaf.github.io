# A ponta da fileira: do lado da casa 13 até a guia da Rua do Meio. Terra que virou horta, calçada torta, guia. x de -7,83 a -3,775; y de -6,6 a 8,3. python3 chao_canto.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; MT=UN+'exporta/materiais/'; LX,LY=4.055,14.9; T=Tela(2048,7168,LX,LY); X=T.X-7.83; Y=T.Y-8.3   # Y cresce para a rua de dentro: -8,3 no fundo, 6,6 na rua
r=T.ru; v0,v1,v2,v3,v4=r(2.6,1,3),r(1.1,2,4),r(.42,3,5),r(.12,4,5),r(.03,5,4); gr=r(.0065,6,3,.7); cg=T.textura(MT+'T_concreto_cor.jpg',2.3,'s'); lum=np.clip(cg.mean(-1,keepdims=True)/cg.mean(),.5,1.6)**.55; del cg
calc=lin('918b7e')*lum*(.72+.38*v2[...,None])*(.92+.16*gr[...,None]); Hh=(v0-.5)*.026+(v1-.5)*.014+(v2-.5)*.005+(v3-.5)*.0018+(gr-.5)*.0010; cor=calc.copy(); rug=np.full_like(X,.88)
jd=ss(-.03,.03,np.minimum(X+6.62,2.45-Y)+.05*(v2-.5)+.03*(v3-.5)); cam=np.exp(-((X+6.05-.25*np.sin(Y*.8))/.30)**2)*jd; tor_=r(.05,21,4,.65); ped=ss(.72,.80,r(.028,22,2,.5)); terra=mx(np.broadcast_to(lin('4e3727'),cor.shape)*(.62+.75*tor_[...,None]),lin('86694c')*(.7+.5*v3[...,None]),cam*.75); terra=mx(terra,lin('8d8678')*(.6+.6*v4[...,None]),ped*.7); cor=mx(cor,terra,jd); Hh=Hh*(1-.3*jd)+jd*(.030+(tor_-.5)*.030*(1-.75*cam)+(v2-.5)*.03+ped*.006-.012*cam); rug=rug*(1-jd)+.95*jd
def junta(d,w,f):
    global Hh,cor
    k=np.exp(-(d/w)**2)*(1-jd); Hh-=k*f; cor=mx(cor,lin('3a3126'),k*.8)
for y in np.arange(-8.3,2.4,1.55): junta(np.abs(Y-y-.02*(v2-.5)),.008,.010)
rz=T.trinca((LX-3.0,2.),(.25,3.4),31,.2,80,3)+T.trinca((1.1,8.1),(.1,8.9),32,.2,80,3); m=T.risca(rz,.004)*(1-jd); lv=np.exp(-(T.dist(m>.3)/.25)**2)*(1-jd); Hh+=lv*.035-m*.012; cor*=(1-.75*m)[...,None]   # a raiz levantou a calçada
gu=ss(.004,-.004,X+7.83-.15); cor=mx(cor,lin('8d897f')*(.75+.4*v3[...,None])*(.92+.16*gr[...,None]),gu); junta(np.abs(X+7.68),.006,.010); cor=mx(cor,lin('c9b25a')*(.8+.3*v3[...,None]),gu*ss(.40,.62,.5*v2+.5*v3)*(Y>.5)*(Y<2.0)*.8)
fr=1-ss(2.60,2.63,Y); br=r(.017,41,2,.8); ru_=(1-fr); cor=mx(cor,lin('858075')*lum*(.60+.5*br[...,None])*(.80+.3*v2[...,None]),ru_*(1-gu)); Hh+=ru_*(-.014+(br-.5)*.003)*(1-gu); junta(np.abs(Y-2.615),.012,.012); can=np.exp(-((Y-5.35-.03*(v1-.5))/.13)**4); Hh-=can*.03; cor*=(1-.22*can)[...,None]; junta(np.where(Y>2.7,np.abs(Y-3.62-.02*(v1-.5)),9.),.008,.008)
g=np.random.default_rng(6); fo=Image.new('L',(T.w,T.h)); d=ImageDraw.Draw(fo)
for _ in range(900): x,y,a,l=g.uniform(.9,4.05),g.uniform(0,10.7),g.uniform(0,3.14),g.uniform(.01,.035); d.line([(x*T.px,y*T.py),((x+l*np.cos(a))*T.px,(y+l*np.sin(a))*T.py)],fill=int(g.uniform(90,230)),width=int(g.uniform(2,7)))
pa=np.asarray(fo).astype(f4)/255*jd; cor=mx(cor,lin('9a7f50')*(.6+.6*v4[...,None]),pa*.8); Hh+=pa*.0025
jt=np.clip(T.borra(Hh,.014)-Hh,0,.03); te=np.clip(ss(.10,.0,np.abs(X+6.62)+.12*(v2-.5))*(Y<2.45)+ss(.0008,.008,jt)*.5*(1-jd)+ss(.35,.0,np.abs(Y-2.5)+.25*(v2-.5))*.8,0,1)*(1-jd); cor=mx(cor,lin('5d4632')*(.6+.7*v4[...,None]),te*.75); mu=ss(.52,.70,v3+.25*(v2-.5))*ss(1.1,.0,-3.775-X)*(1-cam); cor=mx(cor,lin('46542c'),mu*.55); cor*=(1-.5*ss(.002,.014,jt))[...,None]; oc=np.clip(1-.75*ss(0,.016,jt),.2,1)
Hf=(Hh-.012*np.clip(Y,0,5.35)+.012*np.maximum(0,Y-5.35)).astype(f4); nx,ny=int(LX/.02),int(LY/.02); G=cv2.resize(T.borra(Hf,.008),(nx+1,ny+1),interpolation=cv2.INTER_AREA); np.save(S+'alt_chaoc.npy',G); volta=cv2.resize(G,(T.w,T.h),interpolation=cv2.INTER_LINEAR)
salva_n(T.normal(Hf-volta,1.),'T_pf_chaoc_normal.jpg',None,91); salva(l2s(cor),'T_pf_chaoc_cor.jpg',None,91); salva(np.stack([oc,np.clip(rug,.3,.97),np.zeros_like(X)],-1),'T_pf_chaoc_orm.jpg',(1024,3584),90); salva(l2s(cor*1.1),'olha_chaoc.jpg',(400,1470)); print('ok canto')
