# O chão da frente, da parede ao portão: dois cimentos de épocas diferentes, vala do cano, tampa, poça que fica onde é baixo. Mesmo método da calcada.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/ft/'; pinta.TMP=S; MT=UN+'exporta/materiais/'; X0_,X1_,F=-1.0,6.4,6.6; SECO=bool(os.environ.get('SECO')); T=Tela(2560,4096,X1_-X0_,F,(0,0,4.625,F)) if SECO else Tela(4096,4096,X1_-X0_,F); X=T.X+X0_; Y=T.Y   # Y cresce da parede para fora
r=T.ru; v0,v1,v2,v3,v4=r(2.6,1,3),r(1.1,2,4),r(.42,3,5),r(.12,4,5),r(.03,5,4); gr=r(.0055,6,3,.7); cg=T.textura(MT+'T_concreto_cor.jpg',2.3,'s'); lum=np.clip(cg.mean(-1,keepdims=True)/cg.mean(),.5,1.6)**.55; del cg
hc=T.textura(MT+'T_concreto_altura.jpg',2.3,'c'); hc=hc-hc.mean()
cai=-.012*Y; Hh=(v0-.5)*.022+(v1-.5)*.012+(v2-.5)*.0040+(v3-.5)*.0016+(gr-.5)*.0009+hc*.0010
velho=lin('8b8577')*lum*(.70+.36*v2[...,None])*(.92+.16*gr[...,None]); cor=velho
# segunda concretagem, do lado da torneira: mais clara, desempenada, um dedo mais alta
em=X-2.30-.018*(r(.5,11,4)-.5)*2-.02*Y; n=ss(-.002,.002,em)*ss(2.665,2.655,Y); vas=r(.5,12,4,.6,6.,.05); cor=mx(cor,lin('9a968c')*lum**.7*(.78+.26*v1[...,None])*(.94+.12*vas[...,None]),n); Hh=Hh+n*(.005+(vas-.5)*.0012)
rug=.80+.08*(v2-.5)+.04*(v4-.5)
def junta(d,w=.007,f=.009):
    global Hh,cor
    k=np.exp(-(d/w)**2); Hh-=k*f; cor=mx(cor,lin('231d15')*(.7+.6*v4[...,None]),k*.85); return k
js=np.zeros_like(X)
for x,a,b in((1.10,0,2.65),(3.62,0,2.65),(4.9,0,2.65)): js=np.maximum(js,junta(np.where((Y>a)&(Y<b),np.abs(X-x-.004*(v2-.5)),9.)))
for y in(1.34,): js=np.maximum(js,junta(np.abs(Y-y-.006*(v2-.5)-.01*(X>2.62))*np.where(Y<4.3,1,99)))
js=np.maximum(js,junta(np.where(Y<2.66,np.abs(em),9.),.005,.006)); js=np.maximum(js,junta(np.abs(Y-2.655-.006*(v2-.5)),.012,.014)); pe=np.exp(-(Y/.016)**2); Hh-=pe*.006
# trincas: a laje velha cedeu perto da tampa e no canto
tr=T.trinca((X0_*-1+.02,1.9),(1.+1.10,1.6),21,.2,80,3)+T.trinca((1+.9,4.9),(1+2.9,3.7),22,.2,70,3)+T.trinca((1+2.32,1.0),(1+2.9,.35),23,.16,60,2); tr=[(lambda a:(lambda t:np.stack([np.interp(t,np.arange(len(a)),np.convolve(np.pad(a[:,j],3,'edge'),[.05,.1,.2,.3,.2,.1,.05],'valid')) for j in(0,1)],-1)+np.cumsum(np.random.default_rng(len(a)).normal(0,.001,(len(t),2)),0)*.7)(np.linspace(0,len(a)-1,len(a)*8)))(q_) for q_ in tr]; m=np.maximum(T.risca(tr,.0022)*ss(.15,.5,v3+.15),.15*T.risca(tr,.005)); Hh-=m*.007; cor*=(1-.78*m)[...,None]
# vala do cano, da torneira à tampa: cimento novo mal alisado, afundou no meio
def caixa(x0,x1,y0,y1,sem,j=.012): return np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))+j*2*(r(.16,sem,4)-.5)
va=ss(-.002,.003,np.maximum(caixa(2.92,3.24,-.2,1.60,31),caixa(2.92,3.24,1.0,1.6,32))); hv=.003-.005*np.exp(-((X-3.08)/.10)**2)+(v3-.5)*.004+(r(.022,33,3,.6,6.,.8)-.5)*.0028+(v1-.5)*.012+(v0-.5)*.022; Hh=Hh*(1-va)+hv*va; cor=mx(cor,lin('a5a196')*(.66+.3*v2[...,None])*(.9+.2*gr[...,None]),va)
# tampa da caixa de inspeção, moldada no lugar, com a alça de vergalhão (a alça é malha)
tx,ty,tw=2.86,1.90,.27; d=np.maximum(np.abs(X-tx-.02*(Y-ty)),np.abs(Y-ty+.03*(X-tx)))-tw-.004*(v3-.5); a=ss(.002,-.002,d); fr=np.exp(-((d-.006)/.006)**2); ht=.007+(v3-.5)*.003+(gr-.5)*.0012+(v0-.5)*.022+(v1-.5)*.012; can=ss(.010,-.004,(tw+tx-X)+(tw+ty-Y)*1.2-.13+.05*(v3-.5))*a; ht=ht-can*.016; Hh=Hh*(1-a)+ht*a-fr*.014; cor=mx(cor,lin('7b766a')*(.70+.4*v3[...,None]),a); cor=mx(cor,lin('6a604f')*(.5+.9*v4[...,None]),can); cor*=(1-.72*fr)[...,None]; fer=ss(.10,.02,np.hypot(X-tx,(Y-ty)*1.3))*ss(.4,.6,v3)*a; cor=mx(cor,lin('5a2f18'),fer*.55)
# da soleira do portão para fora: o pátio, piso mais grosso, com brita aparecendo
fo=ss(2.65,2.665,Y); br=r(.017,41,2,.8); cor=mx(cor,lin('6f6b62')*lum*(.55+.5*br[...,None])*(.8+.3*v2[...,None]),fo); Hh+=fo*(-.012+(br-.5)*.0035)
# amarelinha de giz e tinta que a criança do lado riscou, já lavada
im=Image.new('L',(T.w,T.h)); dr=ImageDraw.Draw(im); ca,sa=np.cos(.20),np.sin(.20); c=.33; ox,oy=1.30,2.50; R_=np.random.default_rng(9)
P=lambda u,w:((ox+u*ca+w*sa-X0_)*T.px,(oy+u*sa-w*ca)*T.py)
def linha(a,b): t=np.linspace(-.03,1.03,24)[:,None]; q=np.array(a)*(1-t)+np.array(b)*t+np.cumsum(R_.normal(0,.0022,(24,2)),0); [dr.line([P(*u),P(*w)],fill=int(R_.uniform(130,255)),width=int(.021*T.px)) for u,w in zip(q,q[1:])]
feito=set(); fo_=ImageFont.truetype('/home/claude/azndgaf.github.io/campo/marca/letras/caveat-brush-400-normal.ttf' if os.path.exists('/home/claude/azndgaf.github.io/campo/marca/letras/caveat-brush-400-normal.ttf') else '/home/claude/azndgaf.github.io/campo/marca/letras/hammersmith-one-400-normal.ttf',int(.23*T.px))
for k,(i,j) in enumerate(((0,0),(1,0),(2,-.5),(2,.5),(3,0),(4,-.5),(4,.5),(5,0))):
    q=[((j-.5)*c,i*c),((j+.5)*c,i*c),((j+.5)*c,(i+1)*c),((j-.5)*c,(i+1)*c)]
    for a_,b_ in zip(q,q[1:]+q[:1]):
        k_=tuple(sorted((tuple(np.round(a_,3)),tuple(np.round(b_,3))))); k_ in feito or(feito.add(k_),linha(a_,b_))
    l=Image.new('L',(int(.33*T.px),int(.33*T.px))); ImageDraw.Draw(l).text((l.width/2,l.height/2),str(k+1),font=fo_,fill=215,anchor='mm'); l=l.resize((l.width,int(l.height*T.py/T.px))).rotate(-np.degrees(.20)+R_.uniform(-6,6),Image.BICUBIC); x_,y_=P(j*c,(i+.5)*c); im.paste(255,(int(x_-l.width/2),int(y_-l.height/2)),l)
giz=np.asarray(im).astype(f4)/255; giz=giz*ss(.34,.60,.45*v2+.35*v3+.35*gr)*ss(.0,.0010,.0012+(gr-.5)*.0022); cor=mx(cor,lin('c9c2ab'),giz*.62); rug+=giz*.05
# pneu da moto: a faixa que ele repete todo dia do portão até o canto, e o pingo de óleo
yy=np.linspace(0,1,60); cx=2.45+.25*yy**1.7; cy=6.4-5.0*yy; pl=T.dist(T.risca([np.stack([cx+1.,cy],-1)],.01)>.3); s_=np.abs((pl*0+(X*.6-Y)*42)%1-.5); pn=ss(.040,.028,pl)*(.35+.65*ss(.18,.30,s_))*ss(.34,.60,v2+.35*(v3-.5))*ss(1.5,2.0,Y); cor*=(1-.42*pn)[...,None]; rug-=.10*pn
ol=ss(.0,.35,1-np.sqrt(((X-2.62)/.22)**2+((Y-1.18)/.14)**2)+.5*(v3-.5)+.3*(v2-.5)); cor*=(1-.62*ol)[...,None]
# sujeira que a água junta: terra no canto e na junta, limo na sombra do muro, o caminho limpo do portão à porta
jt=np.clip(T.borra(Hh,.012)-Hh,0,.02); fun=ss(.0008,.006,jt); cam=np.exp(-((X-(.80+.10*np.sin(Y*1.4)+ss(1.6,2.8,Y)*.9))/.42)**2); can_=np.clip(ss(.30,.0,Y+.22*(v2-.5))+ss(.34,.0,X+.24*(v2-.5))*(X>-.02)*(Y<2.7)+ss(3.12,3.42,X+.2*(v2-.5))*(X<3.45)*(Y<2.7)+.9*ss(.16,.0,np.abs(Y-2.57)+.10*(v2-.5))*(np.abs(X-1.78)>.75),0,1)*(1-.6*cam); te=np.clip(can_*ss(.28,.62,v3+.35*(v2-.35))+fun*.5,0,1); cor=mx(cor,lin('43352a')*(.55+.8*v4[...,None]),te*.80); Hh+=te*(.0025+.004*(v4-.5))*can_
mu=ss(.50,.70,v3+.25*(v2-.5))*np.clip(ss(.55,.0,X)*(X>-.1)*(Y<2.8)*.9+ss(.20,.0,Y)+js*.8,0,1)*(1-cam*.8); cor=mx(cor,lin('303a20'),mu*.62); cor*=(1-.20*ss(.52,.75,r(.7,52,5)))[...,None]; cor*=(1+.10*cam*(1-te))[...,None]
# água: parou no que é baixo, com beira molhada larga
liso=T.borra(Hh.astype(f4),.10); base=T.borra(Hh.astype(f4),.55); fundo=base-liso+.0050*(np.exp(-((X-2.05)/.40)**2-((Y-1.55)/.24)**2)*1.9+np.exp(-((X-.50)/.30)**2-((Y-1.85)/.30)**2)*1.6+np.exp(-((X-1.5)/.75)**2-((Y-3.9)/.42)**2)*2.2+np.exp(-((X-3.2)/.28)**2-((Y-.45)/.30)**2)*1.4-cam*.5-.55*np.exp(-((X-1.6)/.4)**2-((Y-.9)/.5)**2)); nivel=liso+(fundo-.0022); prof=np.clip(nivel-Hh,-.02,.02); ag=ss(-.0002,.0022,prof); bei=ss(-.0075,.0002,prof+.0022*(v2-.5))
SECO and (ag.fill(0),bei.fill(0)); mo=np.clip(.30+.45*bei+.35*ss(.38,.66,.55*v1+.45*v2)+.4*fun+.25*te,0,1)*(0 if SECO else 1); cor*=(1-.40*mo)[...,None]; cor=cor*(1-.62*ag)[...,None]; rug=rug*(1-mo)+(.23+.14*v3)*mo; rug=rug*(1-ag)+.022*ag; plano=np.maximum(nivel,Hh); Hh=Hh*(1-ag)+plano*ag; oc=np.clip(1-.75*ss(0,.012,jt),.2,1)
if SECO:   # o mesmo chão, seco e cortado no limite do lote, para a fileira (LUZ-24H.md: textura nova vem seca)
    pinta.TMP=S='/tmp/pf/fi/'; cor*=1.12; Hf=(Hh+cai).astype(f4); nx,ny=int(4.625/.016),int(F/.016); G=cv2.resize(T.borra(Hf,.008),(nx+1,ny+1),interpolation=cv2.INTER_AREA); np.save(S+'alt_chao14.npy',G); volta=cv2.resize(G,(T.w,T.h),interpolation=cv2.INTER_LINEAR); salva_n(T.normal(Hf-volta,1.),'T_pf_chao14_normal.jpg',None,91); salva(l2s(cor),'T_pf_chao14_cor.jpg',None,91); salva(np.stack([oc,np.clip(rug,.3,.97),np.zeros_like(X)],-1),'T_pf_chao14_orm.jpg',(1280,2048),90); sys.exit(print('ok chao14 seco'))
Hf=(Hh+cai).astype(f4); nx,ny=int((X1_-X0_)/.016),int(F/.016); G=cv2.resize(T.borra(Hf,.008),(nx+1,ny+1),interpolation=cv2.INTER_AREA); np.save(S+'alt_chao.npy',G); volta=cv2.resize(G,(T.w,T.h),interpolation=cv2.INTER_LINEAR); N=T.normal(Hf-volta,1.); N=mx(N,np.array([0,0,1],f4),ag*.9)
salva_n(N,'T_pf_f_chao_normal.jpg',None,92); salva(l2s(cor),'T_pf_f_chao_cor.jpg',None,92); salva(np.stack([oc,rug,np.zeros_like(X)],-1),'T_pf_f_chao_orm.jpg',(2048,2048),91); salva(np.stack([ag,bei,mo],-1),'M_pf_f_agua.png',(1024,1024)); salva(l2s(cor*1.8),'olha_chao.jpg',(1300,1160)); salva(np.stack([ag,rug,te],-1),'olha_chao2.jpg',(900,803)); print('ok chao')
