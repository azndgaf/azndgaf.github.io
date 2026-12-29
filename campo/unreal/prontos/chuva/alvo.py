# Alvo da noite de chuva, por cima da NOSSA foto da Unreal. Gota por gota em 3D, com tamanho e velocidade de verdade.
import numpy as np, sys
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as G, gaussian_filter1d as G1, median_filter as MF, map_coordinates
sys.path.insert(0,"../cinema"); import cor as cor3
R=np.random.default_rng(11); W,H=1600,900; F=800.; HY,VX=478,1015; ALT=1.75
im=np.asarray(Image.open('../../fotos/ordem5-noite-esquina.jpg').convert('RGB'))/255.; lin=im**2.2
# 1. tira os riscos velhos: claro, fino na horizontal e comprido na vertical
L=im.mean(-1); md=MF(L,size=(1,15)); d=L-md; al=G1(np.clip(d,0,None),9,axis=0); m=(al>.010)&(d>.010); m[:, :60]&=al[:, :60]>.02
livre=Image.new('L',(W,H),0); D=ImageDraw.Draw(livre)
for q in([(824,0),(1300,0),(1190,165),(1060,260),(1040,360),(1005,360),(900,360),(824,300)],[(45,165),(300,240),(300,300),(300,370),(45,345)],[(470,300),(655,345),(655,358),(470,340)],[(0,700),(250,640),(520,612),(760,600),(945,515),(1080,515),(1140,600),(1280,640),(1280,900),(0,900)]): D.polygon(q,fill=255)
m&=(np.asarray(livre)>0); mm=G(m.astype(float),1.1)[...,None]; mm=np.clip(mm*2.4,0,1)
for c in range(3): lin[...,c]=lin[...,c]*(1-mm[...,0])+MF(lin[...,c],size=(1,21))*mm[...,0]
# 2. profundidade de corredor: chao, parede da esquerda, parede da direita
yy,xx=np.mgrid[0:H,0:W].astype(float); inf=400.
zc=np.where(yy>HY+3,ALT*F/np.maximum(yy-HY,3),inf); ze=np.where(xx<VX-3,8.2*F/np.maximum(VX-xx,3),inf); zd=np.where(xx>VX+3,9.*F/np.maximum(xx-VX,3),inf); z=np.minimum(np.minimum(zc,ze),zd)
ceu=Image.new('L',(W,H),0); C=ImageDraw.Draw(ceu); C.polygon([(822,0),(1395,0),(1395,165),(1200,172),(1168,240),(1100,265),(1068,310),(1062,400),(1050,474),(945,474),(1000,400),(905,366),(850,372),(822,300)],fill=255); ceu=G(np.asarray(ceu)/255.,1.6)
esc=np.clip(1-lin.mean(-1)/.035,0,1); ceu=ceu*np.clip(esc+.25,0,1)
# 3. ceu de cidade: laranja sujo embaixo, azul em cima, nuvem
def nuv(s,sd):
    r=np.random.default_rng(sd); t=np.zeros((H,W)); a=1.
    for k in range(5): n=r.normal(0,1,(H,W)); n=G(n,(s/2**k*.55,s/2**k*1.6)); t+=a*n/n.std(); a*=.52
    return t/t.std()
n=nuv(90,5); h=np.clip((HY-yy)/HY,0,1)[...,None]; base=np.array([.0165,.0150,.0150])*np.exp(-h*4.2)+np.array([.0026,.0032,.0046]); cn=base*(1+.30*np.clip(n,-1.4,2.2))[...,None]
lin=lin*(1-ceu[...,None])+cn*ceu[...,None]
# 4. mascara do chao
g=Image.new('L',(W,H),0); D=ImageDraw.Draw(g); D.polygon([(0,665),(250,628),(520,590),(830,535),(945,500),(1085,500),(1150,545),(1290,625),(1600,690),(1600,900),(0,900)],fill=255)
for q in([(526,612),(524,560),(560,520),(640,508),(735,560),(735,592),(655,612)],[(714,568),(714,520),(815,512),(820,560),(780,575)],[(1138,600),(1140,530),(1300,530),(1322,612),(1150,612)],[(1279,606),(1279,692),(1302,730),(1400,792),(1468,846),(1540,900),(1600,900),(1600,560),(1400,556),(1300,585)]): D.polygon(q,fill=0)
chao=G(np.asarray(g)/255.,1.5)
# 5. luzes: postes ate o fim, dos dois lados, e transito la no fundo
def pt(x,y_,z_): return VX+F*x/z_, HY-F*(y_-ALT)/z_, z_
Q=np.array([1.,.56,.24]); FR=np.array([.90,.97,1.]); luz=[]
for k in range(9): luz.append((*pt(-6.6,7.6,27+k*24),Q if k%4==1 else FR,1.0)); luz.append((*pt(6.9,7.6,38+k*24),Q if k%4==2 else FR,1.0))
carros=[]
for z_,x_,t in((62,-2.6,'f'),(88,-2.2,'f'),(120,-2.8,'f'),(74,2.4,'l'),(104,2.0,'l'),(150,2.6,'l'),(190,-2.4,'f')):
    for s in(-.62,.62): carros.append((*pt(x_+s,.68,z_),np.array([1.,.93,.80]) if t=='f' else np.array([1.,.045,.02]),1. if t=='f' else .35))
for x_,y_,z_,cc in((-3.4,5.6,70,(.02,1.,.42)),(3.6,5.6,70,(.02,1.,.42)),(5.8,3.1,46,(1.,.04,.02)),(-5.4,3.2,95,(1.,.04,.02))): carros.append((*pt(x_,y_,z_),np.array(cc),.55))
atras=z; ar=np.zeros((H,W,3)); pon=np.zeros((H,W,3)); vis=lambda x,y,zz: 0<=x<W and 0<=y<H and (atras[int(y),int(x)]>zz*.80 or ceu[int(y),int(x)]>.4)
for x,y,zz,c,f in luz:
    if not vis(x,y,zz): continue
    r=np.hypot(xx-x,(yy-y)*.92); px=F/zz; T=np.exp(-zz/140)
    pon+=(np.exp(-(r/max(1.1,.17*px))**2)*5*T)[...,None]*c
    ar+=((.060/(1+(r/(.50*px))**2.2)+.010/(1+(r/(1.8*px))**2.4))*T*f)[...,None]*c
    dy=(yy-y)/px; dx=np.abs(xx-x)/px; larg=.35+np.clip(dy,0,None)*.62; con=np.exp(-(dx/np.maximum(larg,.05))**2*1.3)*(dy>-.1)*np.exp(-np.clip(dy,0,None)/3.4)*np.clip((7.9-dy)*1.5,0,1); ar+=(con*.060*T)[...,None]*c
for x,y,zz,c,f in carros:
    if not(0<=x<W): continue
    r=np.hypot(xx-x,yy-y); px=F/zz; T=np.exp(-zz/170); pon+=(np.exp(-(r/max(1.2,.11*px))**2)*6*f*T)[...,None]*c; ar+=(.085*f*T/(1+(r/(.9*px))**2))[...,None]*c
# 6. bruma pela distancia, com a cor das luzes da rua
sem=G(np.clip(lin-.10,0,.9).mean(-1),1); emi=lin*(np.clip(lin.max(-1)-.16,0,1)[...,None]); banho=np.stack([G(emi[...,c],70) for c in range(3)],-1)*2.6
Tz=np.exp(-np.minimum(z,260)/420)[...,None]; bruma=np.array([.012,.012,.013])+banho*.25; ilha=np.clip(banho.mean(-1,keepdims=True)/.055,0,1); g0=lin.mean(-1,keepdims=True); lin=(g0+(lin-g0)*1.10)*(np.clip(.52+.62*ilha,0,1.15)*(1-(lin.max(-1,keepdims=True)>.2))+(lin.max(-1,keepdims=True)>.2)*1.12)+banho*lin*3.2; c1=lin*Tz+bruma*(1-Tz)*(1-ceu[...,None]*.55)+lin*(1-Tz)*ceu[...,None]*.55
c1=c1+pon+ar
# 7. chao molhado: devolve a rua esticada na vertical, quebrada no grao
gr=R.normal(0,1,(H,W)); grao=np.zeros((H,W)); esc_=np.clip((yy-HY)/(H-HY),.02,1)
for a,b,sd in((.45,1.,1),(.8,.7,2)): q=G(np.random.default_rng(sd).normal(0,1,(H,W)),(a*.6,a)); grao+=b*q/q.std()
grao=.62+.30*np.exp(np.clip(grao*.62*np.clip(esc_*2.2,.35,1),-2,1.9)); src=c1+emi*2.2; esp=np.zeros_like(c1); zw=np.minimum(ze,zd); pe=HY+ALT*F/np.maximum(zw,1); yr=np.clip(2*np.where(zw>70,HY,pe)-yy,0,H-1)
ond=(G(R.normal(0,1,(H,W)),(5,14))); ond=ond/ond.std()
for c in range(3):
    b=G(src[...,c],(1,2.2)); b=G1(b,1+0.*1,axis=1); e1=G(b,(30,4)); e2=G(b,(9,1.6)); e1=map_coordinates(e1,[yr,np.clip(xx+ond*3.0,0,W-1)],order=1); e2=map_coordinates(e2,[yr,np.clip(xx+ond*1.2,0,W-1)],order=1); esp[...,c]=.78*e1+.22*e2
grz=np.arctan2(ALT,np.maximum(zc,.1)); fres=.045+.95*(1-np.sin(np.clip(grz,0,1.2)))**5; poca=np.clip((G(R.normal(0,1,(H,W)),(7,38))/G(R.normal(0,1,(H,W)),(7,38)).std()-.75)*1.6,0,1)
c1=c1*(1-chao[...,None])+chao[...,None]*(c1*.70+esp*(fres*(1.7*grao*(1-poca)+2.2*poca))[...,None]*1.15)
lm=c1.mean(-1); perto=G(lm,2.2); longe=G(lm,16); oc=np.clip((longe-perto)/(longe+.012),0,1); c1*=(1-.42*oc)[...,None]
for a,b,w_,h_ in((625,607,112,11),(768,566,54,7),(1228,607,96,10)): c1*=(1-.80*np.exp(-(np.abs((xx-a)/w_)**4+((yy-b)/h_)**2)))[...,None]
det=c1-np.stack([G(c1[...,k],1.6) for k in range(3)],-1); c1=np.clip(c1+det*.55*(1-chao[...,None]*.6),0,None)
# 8. A CHUVA. Diametro pela distribuicao de Marshall-Palmer a 12 mm/h, queda de Gunn e Kinzer, obturador 1/60
lam=4.1*12**-.21; N=int(8000/lam*np.exp(-lam*.9)*0+0); campo=np.stack([G((c1*.75+emi*1.3)[...,c],22) for c in range(3)],-1)+np.stack([G((pon+ar*1.5)[...,c],10) for c in range(3)],-1)*1.6
ch=np.zeros((H,W,3)); tot=0
for z0,z1 in((1.6,4),(4,9),(9,18),(18,34)):
    v=(W/F)*(H/F)*(z1**3-z0**3)/3; dens=8000/lam*np.exp(-lam*1.0); n=int(v*dens*.13); n=min(n,60000); zz=(R.uniform(z0**3,z1**3,n))**(1/3); u=R.uniform(-40,W+40,n); w=R.uniform(-60,H+20,n); D_=1.0+R.exponential(1/lam,n); vel=9.65-10.3*np.exp(-.6*D_); comp=vel/60; ang=np.radians(R.normal(6.5,1.7,n)); px=F/zz; lp=comp*px; lar=np.maximum(D_*1e-3*px,1e-3)
    ok=(u>=0)&(u<W)&(w>=0)&(w<H); u,w,zz,lp,lar,ang=[a[ok] for a in(u,w,zz,lp,lar,ang)]; ob=z[w.astype(int),u.astype(int)]>zz; u,w,zz,lp,lar,ang=[a[ob] for a in(u,w,zz,lp,lar,ang)]; tot+=len(u)
    b=campo[w.astype(int),u.astype(int)]; pas=int(np.ceil(lp.max()))+1
    for k in range(pas):
        t=k-lp/2; on=(k<=lp); s=np.sin(np.clip((k+.5)/np.maximum(lp,1),0,1)*np.pi)**.6; X=u+t*np.tan(ang); Y=w+t; i=on&(X>=1)&(X<W-2)&(Y>=0)&(Y<H-1); xi=X[i].astype(int); fx=X[i]-xi; yi=Y[i].astype(int); a=(np.minimum(lar[i],1.6)*s[i]*1.05)[:,None]*b[i]
        np.add.at(ch,(yi,xi),a*(1-fx)[:,None]); np.add.at(ch,(yi,xi+1),a*fx[:,None])
print('gotas visiveis',tot); c1=c1+ch
# 9. onde bate: coroinha e anel, so no chao claro
n=2600; zz=R.uniform(2.6**.5,30**.5,n)**2; X=R.uniform(-9,9,n); u=VX+F*X/zz; w=HY+F*ALT/zz; ok=(u>4)&(u<W-5)&(w<H-4); 
for a,b,zq in zip(u[ok],w[ok],zz[ok]):
    if chao[int(b),int(a)]<.6: continue
    p=F/zq; r=max(.6,R.uniform(.006,.018)*p); q=campo[int(b),int(a)]*R.uniform(.5,1.6); x0,x1,y0,y1=int(max(a-r*3-2,0)),int(min(a+r*3+3,W)),int(max(b-r*3-2,0)),int(min(b+r*2+3,H)); X_,Y_=xx[y0:y1,x0:x1]-a,yy[y0:y1,x0:x1]-b
    an=np.exp(-((np.hypot(X_,Y_*3.2)-r*1.4)/max(.55,r*.25))**2)*.5+np.exp(-(X_/max(.6,r*.45))**2-((Y_+r*.8)/max(.7,r*.8))**2)*.8; c1[y0:y1,x0:x1]+=an[...,None]*q*.75
c1=np.clip(c1,0,None); M=np.maximum(c1.max(-1,keepdims=True),1e-5); k=np.where(M>.55,(.55+.45*np.tanh((M-.55)/.55))/M,1); bruto=c1*k+.10*np.clip(M-1.2,0,4)*k
Image.fromarray((np.clip(bruto,0,1)**(1/2.2)*255).astype('uint8')).save('bruto.png'); a,f=cor3.filme('bruto.png','alvo3.jpg','noite',False)
o=Image.open('../../fotos/ordem5-noite-esquina.jpg').resize((1920,1080)); v=Image.new('RGB',(1920,2172)); v.paste(o,(0,0)); v.paste(Image.open('alvo3.jpg'),(0,1092)); v.save('ad3.jpg',quality=90)
