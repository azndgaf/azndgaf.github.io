# Chão de cada dono, da parede ao portão, e a rua de dentro que continua de uma casa para a outra. Seco. python3 chao.py 15|16|17
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; MT=UN+'exporta/materiais/'; K=int(sys.argv[1]); X0=(K-15)*3.7; F=6.6; T=Tela(2048,4096,11.1,F,(X0,0,3.7,F)); X=T.X; Y=T.Y; U=X-X0; YP=2.655
r=T.ru; v0,v1,v2,v3,v4=r(2.6,1,3),r(1.1,2,4),r(.42,3,5),r(.12,4,5),r(.03,5,4); gr=r(.0055,6,3,.7); cg=T.textura(MT+'T_concreto_cor.jpg',2.3,'s'); lum=np.clip(cg.mean(-1,keepdims=True)/cg.mean(),.5,1.6)**.55; del cg; hc=T.textura(MT+'T_concreto_altura.jpg',2.3,'c'); hc-=hc.mean()
Hh=(v0-.5)*.020+(v1-.5)*.010+(v2-.5)*.0036+(v3-.5)*.0016+(gr-.5)*.0010+hc*.0010; cor=lin('9a9486')*lum*(.74+.36*v2[...,None])*(.92+.16*gr[...,None]); rug=.86+.06*(v2-.5); js=np.zeros_like(X)
def junta(d,w=.007,f=.009):
    global Hh,cor,js
    k=np.exp(-(d/w)**2); Hh-=k*f; cor=mx(cor,lin('3a3126')*(.7+.6*v4[...,None]),k*.8); js=np.maximum(js,k)
den=ss(YP,YP-.01,Y)
if K==15:   # contrapiso cru: régua, pingo de massa, a marca do saco de cimento e do carrinho
    sar=r(.5,71,4,.6,.10,5.); cor=cor*(1-den[...,None]*(1-(.86+.22*sar[...,None]))); Hh+=den*(sar-.5)*.0018; rg=np.random.default_rng(15); pg=np.zeros((T.h,T.w),np.uint8)
    for x,y,R in zip(rg.beta(1.2,1.2,700)*3.7,rg.random(700)*2.6,rg.gamma(1.4,.006,700)): cv2.ellipse(pg,(int(x*T.px),int(y*T.py)),(max(1,int(R*T.px)),max(1,int(R*T.py*rg.uniform(.6,1.4)))),rg.uniform(0,180),0,360,int(rg.uniform(110,255)),-1,cv2.LINE_AA)
    p=ss(.35,.65,T.borra(pg.astype(f4)/255,.002)+.5*(v4-.5))*den; cor=mx(cor,lin('b0aca1')*(.8+.4*v4[...,None]),p*.85); Hh+=p*(.0022+.003*(v4-.5))
    s_=ss(.004,-.004,np.maximum(np.abs(U-2.72-.03*(Y-.5))-.24,np.abs(Y-.86)-.34)-.01*(v3-.5)); cor=mx(cor,lin('b7b3a8'),s_*.30); bo=np.exp(-((np.maximum(np.abs(U-2.72-.03*(Y-.5))-.24,np.abs(Y-.86)-.34))/.02)**2); cor=mx(cor,lin('b7b3a8'),bo*.45*ss(.4,.6,v3))
    for k in range(3): yy=np.linspace(2.9,.6+.5*k,50); l=np.stack([X0+1.55+.5*k*np.sin((yy-2.9)*.9)+.05*k,yy],-1); m=T.risca([l],.035)*ss(.35,.6,v3+.2)*den; cor*=(1-.22*m)[...,None]; Hh-=m*.0012
    junta(np.where(Y<YP,np.abs(U-1.85-.004*(v2-.5)),9.))
if K==16:   # caquinho: caco de lajota vermelho, amarelo e preto, encerado; refeito num canto com caco que não casa
    g_=np.random.default_rng(16); pts=np.stack([X0-.05+g_.random(2400)*3.8,g_.random(2400)*2.72],-1); [None for _ in(0,)]
    from scipy.spatial import cKDTree
    for _ in range(6): d,i=cKDTree(pts).query(pts,7); pts+=(pts-pts[i[:,1:]].mean(1))*.22*(d[:,1:2]<.06)
    lab,e,_=T.cacos(0,0,pts); h=np.abs(np.sin(lab*12.9898)*43758.5453)%1; h2=np.abs(np.sin(lab*78.233)*12543.123)%1; pal=np.stack([lin(q) for q in('8a3a28','964630','7d3324','a04e34','c09a4e','2a2826')]); ix=np.select([h<.30,h<.55,h<.74,h<.86,h<.95],[0,1,2,3,4],5); rem=((U-3.05)/.55)**2+((Y-1.95)/.42)**2+.4*(h2-.5)<1; ix=np.where(rem&(h>.5),4,ix)
    caco=ss(.0022,.0042,e+.0012*(v4-.5)); falta=(h2>.988)*caco; te=caco*(1-falta)*den; ca=pal[ix]*(.72+.56*h2[...,None])*(.90+.2*v3[...,None]); rej=lin('8f897c')*(.62+.4*v3[...,None]); cor=mx(cor,rej,den); cor=mx(cor,ca,te); incl=(h-.5)*.02*(U-X0*0-pts[lab][...,0]+X0)*1.; Hh=Hh*(1-.35*den)+te*(.0030+(h2-.5)*.0012+incl)-(1-caco)*den*.0006; cam=np.exp(-((U-.85-.25*np.sin(Y*1.1))/.40)**2); rug=rug*(1-te)+te*(.34+.22*v3+.16*cam-.05*h2); cor*=(1-.16*te*(1-cam))[...,None]; lasc=ss(.60,.68,v4)*np.exp(-((e-.004)/.004)**2)*te; cor=mx(cor,lin('b07a5c'),lasc*.6)
if K==17:   # garagem: cimento queimado que rachou, óleo, a faixa do pneu, papelão que gruda
    vas=r(.6,72,4,.6,2.6,.6); cor=mx(cor,lin('7f7c74')*lum**.4*(.78+.36*vas[...,None])*(.95+.1*gr[...,None]),den); Hh=Hh*(1-.4*den)+den*.004; rug=rug*(1-den)+den*(.50+.22*(vas-.3)); tr=T.trinca((X0+.1,1.2),(X0+2.3,1.9),21,.16,80,3)+T.trinca((X0+3.6,.5),(X0+2.2,1.86),23,.16,70,2); m=T.risca(tr,.0022)*ss(.15,.5,v3+.15); Hh-=m*.006; cor*=(1-.78*m)[...,None]
    for x,y,a,b,f in((2.45,1.02,.30,.17,.75),(2.62,1.42,.12,.09,.6),(2.1,.72,.07,.05,.5),(1.0,2.2,.10,.07,.4)): o=ss(.0,.35,1-np.sqrt(((U-x)/a)**2+((Y-y)/b)**2)+.5*(v3-.5)+.3*(v2-.5)); cor*=(1-f*o)[...,None]; rug=rug*(1-.35*o)
    yy=np.linspace(0,1,60); pl=T.dist(T.risca([np.stack([X0+2.30+.35*yy**2,5.4-4.7*yy],-1)],.01)>.3); s_=np.abs(((U*.6-Y)*42)%1-.5); pn=ss(.040,.028,pl)*(.35+.65*ss(.18,.30,s_))*ss(.34,.60,v2+.35*(v3-.5)); cor*=(1-.40*pn)[...,None]
# rua de dentro: concreto grosso, canaleta no meio, remendo do encanamento, a vaga que cada um pintou
fo=1-den; br=r(.017,41,2,.8); cor=mx(cor,lin('858075')*lum*(.60+.5*br[...,None])*(.80+.3*v2[...,None]),fo); Hh=Hh*(1-.5*fo)+fo*(-.014+(br-.5)*.0032); rug=rug*den+fo*(.92-.05*v2)
for x in(-1.2,2.35,5.9,9.4): junta(np.where(Y>YP+.02,np.abs(X-x-.012*(v2-.5)),9.),.009,.008)
junta(np.where(Y>YP+.02,np.abs(Y-3.62-.02*(v1-.5)),9.),.008,.008); junta(np.abs(Y-YP-.006*(v2-.5)),.012,.012)
can=np.exp(-((Y-5.35-.03*(v1-.5))/.13)**4); Hh-=can*.030*fo; cor*=(1-.22*can)[...,None]
rem=ss(-.003,.003,np.minimum(np.minimum(X-6.55,7.15-X)+.02*(r(.2,81,4)-.5),np.minimum(Y-YP-.02,5.2-Y))); cor=mx(cor,lin('a7a399')*(.70+.35*v2[...,None])*(.94+.12*gr[...,None]),rem*fo); Hh+=rem*fo*(.004+(r(.03,82,3,.6,5.,.8)-.5)*.003); tr=T.trinca((-1.,4.4),(4.2,3.7),31,.13,90,3)+T.trinca((7.2,4.9),(11.6,4.0),32,.13,90,3)+T.trinca((4.9,2.7),(5.6,5.2),33,.15,70,2); m=T.risca(tr,.0028)*ss(.15,.5,v3+.15)*fo; Hh-=m*.007; cor*=(1-.75*m)[...,None]
im=Image.new('L',(T.w,T.h)); d=ImageDraw.Draw(im); R_=np.random.default_rng(K)
def lt(a,b,w): t=np.linspace(0,1,30)[:,None]; q=np.array(a)*(1-t)+np.array(b)*t+np.cumsum(R_.normal(0,.0016,(30,2)),0); [d.line([(u[0]*T.px,u[1]*T.py),(z[0]*T.px,z[1]*T.py)],fill=int(R_.uniform(190,255)),width=int(w*T.px)) for u,z in zip(q,q[1:])]
if K>15:
    [lt((x,2.95),(x,5.0),.075) for x in((.18,3.50) if K==17 else(.22,))]; fo_=ImageFont.truetype(UN+'../marca/letras/'+('caveat-brush-400-normal.ttf' if K==17 else 'hammersmith-one-400-normal.ttf'),int((.62 if K==17 else .46)*T.px)); l=Image.new('L',(int(1.1*T.px),int(.8*T.px))); ImageDraw.Draw(l).text((l.width/2,l.height/2),str(K),font=fo_,fill=240,anchor='mm'); l=l.resize((l.width,int(l.height*T.py/T.px))).rotate(R_.uniform(-4,4),Image.BICUBIC); im.paste(255,(int(1.85*T.px-l.width/2),int(4.35*T.py-l.height/2)),l)
giz=np.asarray(im).astype(f4)/255; giz=giz*ss(.36,.56,.40*v2+.35*v3+.30*br)*fo; cor=mx(cor,lin('cfc9b4' if K==17 else 'c3a34a'),giz*.80); rug-=.12*giz
# terra na junta e no canto, limo na sombra, o caminho limpo do portão à porta
jt=np.clip(T.borra(Hh,.012)-Hh,0,.02); fun=ss(.0008,.006,jt); px=.85 if K<17 else .75; cam=np.exp(-((U-px-.10*np.sin(Y*1.4))/.42)**2)*den; pr=np.where(Y<YP,np.minimum(np.minimum(U,3.7-U),np.minimum(Y,np.abs(YP-Y))),np.abs(YP-Y)); te=np.clip(ss(.26,.0,pr+.20*(v2-.5))*ss(.30,.62,v3+.35*(v2-.35))*(1-.7*cam)*(.8 if K!=16 else .35)+fun*.45+can*.35*ss(.4,.6,v3),0,1); cor=mx(cor,lin('5d4c3a')*(.55+.8*v4[...,None]),te*.75); Hh+=te*.002; rug=rug*(1-te)+.95*te
mu=ss(.50,.70,v3+.25*(v2-.5))*np.clip(ss(.20,.0,Y)+js*.8+can*.6,0,1)*(1-cam*.8); cor=mx(cor,lin('3e4a28'),mu*.50); cor*=(1-.16*ss(.52,.75,r(.7,52,5)))[...,None]; oc=np.clip(1-.75*ss(0,.012,jt),.2,1)
Hf=(Hh-.012*np.minimum(Y,5.35)+.012*np.maximum(0,Y-5.35)).astype(f4); nx,ny=int(3.7/.016),int(F/.016); G=cv2.resize(T.borra(Hf,.008),(nx+1,ny+1),interpolation=cv2.INTER_AREA); np.save(S+f'alt_chao{K}.npy',G); volta=cv2.resize(G,(T.w,T.h),interpolation=cv2.INTER_LINEAR)
salva_n(T.normal(Hf-volta,1.),f'T_pf_chao{K}_normal.jpg',None,91); salva(l2s(cor),f'T_pf_chao{K}_cor.jpg',None,91); salva(np.stack([oc,np.clip(rug,.2,.97),np.zeros_like(X)],-1),f'T_pf_chao{K}_orm.jpg',(1024,2048),90); salva(l2s(cor*1.1),f'olha_chao{K}.jpg',(700,1250)); print('ok chao',K,flush=True)
