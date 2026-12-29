# A folha da porta por fora: óleo verde passado três vezes. Gasta onde a mão pega, onde o pé bate e onde a água espirra; o resto está inteiro.
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
pinta.TMP='/tmp/pf/ft/'; T=Tela(1024,2048,.738,2.052); X=T.X; Z=2.052-T.Y; r=T.ru; v1,v2,v3,v4=r(.7,1,4),r(.25,2,5),r(.07,3,5),r(.016,4,4); pin=r(.02,5,3,.6,.14,9.)
cor=lin('44544c')*(.84+.28*v1[...,None])*(.95+.10*pin[...,None]); rug=.42+.14*(v2-.5)+.06*(pin-.5); H=(pin-.5)*.00022+(v3-.5)*.00012
fr=np.zeros_like(X)
for i in range(11):   # quina de cada ripa: o pincel deixa, o pano gasta
    z=.16+i*.122+(.42 if i>7 else 0); fr=np.maximum(fr,np.exp(-((np.abs(Z-z-.049)-.049)/.0035)**2))
mao=np.exp(-((X-.655)/.10)**2-((Z-1.02)/.17)**2); pe=np.exp(-((X-.40)/.20)**2-((Z-.17)/.09)**2); q=.40*v2+.32*v3+.16*v4+.26*ss(.34,.0,Z)*ss(.3,.6,v1+.1)+.22*mao*fr+.24*pe+.10*fr*ss(.9,.0,Z)+.20*ss(.02,.0,np.minimum(X,.738-X))*ss(1.0,.1,Z)
def cam(t,c,b,ru_,k):
    global cor,H,rug
    e=q+.02*(r(.009,k,3)-.5); m=ss(t,t+.003,e); so=np.clip(np.roll(1-m,3,0)-(1-m),0,1)*m; cor=mx(cor,c,m)*(1-.5*so)[...,None]; H=H-m*b; rug=rug*(1-m)+ru_*m; return m
cam(.655,lin('8b8570')*(.8+.3*v3[...,None]),.00018,.6,21); f=cam(.690,mx(np.broadcast_to(lin('3d2a20'),cor.shape)*(.7+.6*v4[...,None]),lin('58402f'),v3),.00022,.85,22)
esc=np.clip(np.stack([np.roll(f,k,0)*(1-k/420) for k in range(0,400,16)]).max(0)-f,0,1)*ss(.5,.7,r(.02,31,3,.6,.5,8.)); cor=mx(cor,cor*np.array([.72,.50,.36],f4),esc*.5)
cor*=(1-.24*mao*ss(.3,.6,v3+.2))[...,None]; rug-=.12*mao; po=ss(.40,.0,Z+.2*(v2-.5)); cor=mx(cor,lin('4d3f2f')*(.7+.5*v3[...,None]),po*.42); rug+=.18*po; g=np.random.default_rng(3); im=Image.new('L',(T.w,T.h)); d=ImageDraw.Draw(im)
for _ in range(9): x,z,a,l=g.uniform(.1,.6),g.uniform(.08,1.1),g.normal(0,.5),g.uniform(.04,.16); d.line([T.P(x,2.052-z),T.P(x+l*np.cos(a),2.052-z-l*np.sin(a))],fill=int(g.uniform(60,150)),width=1)
ri=np.asarray(im).astype(f4)/255; cor=mx(cor,lin('8b8570'),ri*.6)
salva_n(T.normal(H,1.),'T_pf_f_porta_normal.jpg',None,91); salva(l2s(cor),'T_pf_f_porta_cor.jpg',None,92); salva(np.stack([np.ones_like(X),np.clip(rug,.22,.95),np.zeros_like(X)],-1),'T_pf_f_porta_orm.jpg',None,90); print('ok porta')
