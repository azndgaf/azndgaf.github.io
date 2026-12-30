# Parede de qualquer dono, por motivo: o vão manda na trinca, no escorrido e na mão. Sai SECA (LUZ-24H.md). python3 parede.py 15t|16c|17t|17c|m16|m17|m18
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; Q=sys.argv[1]
# vao: x0,x1,z0,z1 (z0=0 é porta). velha: tinta que aparece embaixo. gasto: quanto a casa apanhou. sol: desbota
ZU=dict(tinta=('c9c5b6','d6d2c5'),velha=('9fb3bb','c2b596'),sem=1300); FE=dict(tinta=('6d7c62','7a886d'),velha=('bfae80','9fb0b0'),sem=1800)
MO=dict(tinta=('ab9768','b9a77e'),velha=('86a09c','b59a8c'))
CB=dict(tinta=('aaa69c','b7b3a8'),velha=('c2ae8a','8f9a96')); LA=dict(tinta=('85828f','94919c'),velha=('aaa69c','c2ae8a'))
C={'b2t':dict(CB,A=2.75,barra=None,vao=[(.35,2.05,.95,2.05),(2.55,3.37,0,2.20)],gasto=.03,sem=3300,Zu=.30),
 'b2c':dict(LA,A=2.66,barra=None,vao=[(.55,1.75,1.0,2.10),(2.50,3.10,1.45,2.05)],gasto=.05,sem=3350,Zu=-.4),
 'mb2':dict(LA,L=2.8,A=1.75,barra=None,vao=[],gasto=.08,sem=3380,Zu=.45),
 'b1t':dict(MO,A=2.75,barra=('3f5747',.98),vao=[(.32,1.22,1.02,2.06),(1.55,2.35,0,2.20)],gasto=.11,sem=3100,Zu=.50),
 'b1c':dict(MO,A=2.66,barra=None,vao=[(.45,1.25,.04,2.14),(1.90,3.10,1.0,2.10)],gasto=.08,sem=3150,Zu=-.4),
 'mb1':dict(L=2.8,A=1.75,tinta=('ab9768','b9a77e'),barra=('3f5747',.55),velha=('86a09c','b59a8c'),vao=[],gasto=.15,sem=3180,Zu=.60),
 '13t':dict(ZU,A=2.75,barra=('4d6076',.92),vao=[(.35,1.15,0,2.20),(2.0,2.9,1.02,2.06)],gasto=.07,Zu=.42),
 '13c':dict(ZU,A=2.66,barra=None,vao=[(1.0,2.3,1.0,2.10)],gasto=.05,sem=1350,Zu=-.4),
 '13e':dict(ZU,L=8.3,A=5.5,f=.55,barra=('4d6076',.92),vao=[(5.2,5.8,3.95,4.55)],gasto=.11,sem=1380,Zu=.75),
 'm13':dict(ZU,L=2.8,A=1.75,barra=('4d6076',.62),vao=[],gasto=.12,sem=1390,Zu=.45),
 '18t':dict(FE,A=2.75,barra=('a59c80',.98),vao=[(.45,1.65,1.02,2.06),(2.45,3.25,0,2.20)],gasto=.08,Zu=.40),
 '18c':dict(FE,A=2.66,barra=None,vao=[(1.3,2.7,1.0,2.10)],gasto=.06,sem=1850,Zu=-.4),
 'm18':dict(L=2.8,A=1.75,tinta=('6d7c62','7a886d'),barra=None,velha=('bfae80','9fb0b0'),vao=[],gasto=.14,sem=1880,Zu=.55),
 'fas':dict(L=7.92,A=2.75,f=.62,tinta=('ab8878','b79686'),barra=None,velha=('8fa59c','bdb39c'),vao=[(1.273,2.873,.43,1.68),(4.573,5.973,.04,1.68),(6.903,7.423,1.03,1.63)],gasto=.10,sem=2300,Zu=-.4),
 'fac':dict(L=1.2,A=4.2,tinta=('ab8878','b79686'),barra=('3f5f6a',1.10),velha=('8fa59c','bdb39c'),vao=[(.15,1.19,0,2.30)],gasto=.12,sem=2400,Zu=.5),
 'bzt':dict(L=7.,A=4.05,f=.62,tinta=('bcab87','c8b896'),barra=('a3592f',.90),velha=('8fa39a','b7a58c'),vao=[(.85,6.15,0,2.68)],gasto=.12,sem=2100,Zu=.55),
 'bzc':dict(L=7.,A=3.0,f=.62,tinta=('a9a596','b6b2a4'),barra=None,velha=('bcab87','93a29c'),vao=[(.9,2.3,.95,2.05),(4.2,5.6,.95,2.05)],gasto=.15,sem=2200,Zu=-.4),
 '15t':dict(A=2.75,tinta=('a5796d','b18b7e'),barra=('6b5a52',.62),velha=('b9ad93','8f9c96'),vao=[(.45,1.25,0,2.20),(2.25,3.25,1.02,2.06)],gasto=.13,sem=1500,Zu=.62),
 '16c':dict(A=2.66,tinta=('b9ab88','c6bb9d'),barra=None,velha=('9aa88f','b7aea0'),vao=[(.75,2.15,1.0,2.10)],gasto=.03,sem=1600,Zu=-.4),
 '17t':dict(A=2.75,tinta=('9a6048','a6705a'),barra=None,velha=('8d9a9c','b5a88e'),vao=[(.35,1.15,0,2.20),(1.95,3.15,1.02,2.06)],gasto=.08,sem=1700,Zu=.45),
 '17c':dict(A=2.66,tinta=('9a6048','a6705a'),barra=None,velha=('8d9a9c','b5a88e'),vao=[(1.15,2.55,.07,2.20)],gasto=.07,sem=1750,Zu=.16),
 'm16':dict(L=2.8,A=1.75,tinta=('b9ab88','c6bb9d'),barra=None,velha=('9aa88f','b7aea0'),vao=[],gasto=.12,sem=1650,Zu=.5),
 'm17':dict(L=2.8,A=1.75,tinta=('9c9a92','a8a69c'),barra=None,velha=('9a6048','b5a88e'),vao=[],gasto=.15,sem=1780,Zu=.6)}[Q]
L_=C.get('L',3.7); A=C['A']; f_=C.get('f',1); T=Tela(int(L_/3.7*4096*f_)//2*2,int(A/2.75*3072*f_)//2*2,L_,A); X=T.X; Z=A-T.Y; s0=C['sem']; r=lambda tam,sem,*a:T.ru(tam,sem+s0,*a); em_cima=Q[-1]=='c'; mu_=Q[0]=='m'
v0,v1,v2,v3,v4=r(3.,0,3),r(1.4,1,4),r(.5,2,5),r(.13,3,5),r(.03,4,4); gao=r(.0034,5,2,.7); arco=r(.60,6,2,.4,1.7,.7)
Hh=(r(3.,0,2)-.5)*.010+(r(1.4,1,2)-.5)*.0050+(arco-.5)*.0014+(r(.16,8,1)-.5)*.0005+(gao-.5)*.00022; rug=.84+.08*(v2-.5)
massa=lin('9c9688')*(.74+.42*v3[...,None])*(.90+.2*gao[...,None]); cor=lin(C['tinta'][0])*(.88+.24*v1[...,None])*(.95+.10*v3[...,None]); cor=mx(cor,lin(C['tinta'][1])*(.93+.14*v2[...,None]),ss(.40,.75,.5*v1+.5*arco)*.65)
if Q in('b1t','b1c','mb1'): ar_=r(.0016,98,3); ar3=r(.006,99,3); Hh+=(ar_-.5)*.00055+(ar3-.5)*.0006-ss(.80,.88,r(.0035,97,2))*.0011; cor*=(.93+.14*ar_)[...,None]   # reboco de areia grossa: o grão se vê a 50 cm
rolo=r(.022,9,3,.6,1.,9.); cor*=(1+.05*(rolo-.5))[...,None]; Hh+=(rolo-.5)*.00012   # o rolo sobe e desce
g=lambda x,z,rx,rz:np.exp(-((X-x)/rx)**2-((Z-z)/rz)**2); caixa=lambda x0,x1,z0,z1,sem,j=.008:np.minimum(np.minimum(X-x0,x1-X),np.minimum(Z-z0,z1-Z))+j*2*(r(.11,sem,5)-.5)
dpt=np.minimum(X,L_-X)
if not mu_:   # emenda com a casa do lado: a cor invade torta, e retoque de outro lote
    ret=ss(0,.012,caixa(L_*.62,L_*.62+.5,A*.55,A*.55+.42,12,.03)); cor=mx(cor,cor*np.array([1.10,1.06,1.0],f4),ret); fal=ss(.0,.012,Z-(A-.10)-.035*(r(.16,11,4,.6,.35,1.6)-.5)*2); cor=mx(cor,lin(C['velha'][0])*(.8+.3*v3[...,None]),fal*.7)
if C['barra']:
    top=C['barra'][1]+.012*(r(.6,22,4)-.5)*2; bz=ss(-.0018,.0018,top-Z+.0025*(v4-.5)); b=lin(C['barra'][0])*(.80+.36*r(.4,23,4,.6,3.,.35)[...,None]); cor=mx(cor,b,bz); rug=rug*(1-bz)+(.55+.16*(v3-.5))*bz
Zu=C['Zu']+.20*(r(1.1,31,3)-.5)*2+.22*np.exp(-(X/.30)**2)+.26*np.exp(-((L_-X)/.25)**2); um=ss(Zu+.10,Zu-.16,Z+.10*(v3-.5)); mot=1.05*um*(.35+.65*ss(Zu,Zu*.35,Z)); tri=[]; F=[]; P=lambda x,z:(x,A-z)
rg=np.random.default_rng(s0)
for k,(a,b,c,d) in enumerate(C['vao']):
    if c>0:   # janela: canto de baixo apodrece, trinca sobe do canto de cima, escorre do peitoril
        mot+=.8*g(a-.05,c-.03,.10,.13)+.95*g(b+.05,c-.03,.13,.17); tri+=T.trinca(P(b,d+.02),P(min(L_-.05,b+.38),min(A-.02,d+.45)),41+k,.16,70,2)+T.trinca(P(a,c-.06),P(a-.24,max(.05,c-.62)),43+k,.15,70,1)
        F+=[(a-.075,c-.055,rg.uniform(.5,.9),.018,.85),(a-.038,c-.055,rg.uniform(.2,.4),.009,.6),(b+.085,c-.055,rg.uniform(.5,.8),.020,.85),(b+.05,c-.055,rg.uniform(.7,1.1),.007,.6),((a+b)/2+rg.uniform(-.2,.2),c-.055,.18,.010,.45)]
    else: mot+=.50*g(a-.05,.6,.06,.6)+.62*g(b+.07,.40,.07,.40)+.42*g(b+.08,1.08,.06,.15); tri+=T.trinca(P(b,d),P(min(L_,b+.42),min(A,d+.40)),45+k,.18,60,1)
if em_cima: mot+=.8*g(.05,.05,.35,.05)+.75*g(L_-.2,.0,.4,.06)+.6*g(L_-.12,A*.8,.08,.3); F+=[(rg.uniform(.2,L_-.2),A,rg.uniform(.3,1.),rg.uniform(.015,.035),rg.uniform(.5,.8)) for _ in range(5)]
if Q=='fas': F+=[(3.62,.98,.9,.040,.9),(3.50,.95,.5,.018,.7),(6.80,1.0,.6,.020,.8)]; mot+=.9*g(3.6,.80,.22,.24)+.5*g(7.86,1.3,.06,1.0)
if Q=='bzc': F+=[(6.52,1.05,1.0,.045,.95),(6.45,1.02,.55,.022,.7),(6.60,1.0,.8,.014,.6)]; mot+=1.0*g(6.5,.85,.24,.26)
if em_cima: pass
elif mu_: mot+=.85*ss(A-.18,A,Z)+.4*ss(.3,.0,dpt); F+=[(rg.uniform(.1,L_-.1),A-.015,rg.uniform(.2,.9),rg.uniform(.014,.045),.8) for _ in range(7)]; tri+=T.trinca(P(L_*.4,A),P(L_*.52,.2),44,.14,80,3)
else: mot+=.55*g(.02,.9,.08,.8)+.5*g(L_-.02,1.2,.07,.7)
def macia(l):
    o=[]
    for a in l: k=np.exp(-(np.arange(-4,5)/1.7)**2); k/=k.sum(); b=np.stack([np.convolve(np.pad(a[:,j],4,'edge'),k,'valid') for j in(0,1)],-1); t=np.linspace(0,len(b)-1,len(b)*9); b=np.stack([np.interp(t,np.arange(len(b)),b[:,j]) for j in(0,1)],-1); g_=np.random.default_rng(len(o)+s0); o.append(b+np.cumsum(g_.normal(0,.0009,b.shape),0)*.8)
    return o
tri=macia(tri); tl=T.risca(tri,.0014)*ss(.10,.55,v3+.1); td=T.dist(T.risca(tri,.004)>.3); mot+=.50*np.exp(-(td/.035)**2)*ss(.40,.62,v2)
q=.26*v1+.32*v2+.20*v3+.06*v4+.40*np.clip(mot,0,1.2)-.115*(1-ss(.0,.28,mot)); lim=.70-C['gasto']*.45; vl=r(.8,37,3)
def camada(t,c,b,ru_=.90,lb=.00020,k0=7):
    global cor,Hh,rug
    e=q+.016*(r(.022,k0*10,3)-.5)+.006*(r(.007,k0*10+1,2)-.5); m=ss(t,t+.0012,e).astype(f4); k=max(1,int(.0026*T.py)); so=np.clip(np.roll(1-m,k,0)-(1-m),0,1)*m; so=np.maximum(so,.5*np.clip(np.roll(1-m,2*k,0)-(1-m),0,1)*m); lab=np.exp(-(np.clip(t-e,0,1)/.004)**2)*(1-m); cor=mx(cor,c,m); Hh=Hh-m*b+lab*lb; rug=rug*(1-m)+ru_*m; cor=cor*(1-.55*so)[...,None]; cor=mx(cor,np.clip(cor*1.30,0,1),lab*.38)
camada(lim,lin(C['velha'][0])*(.80+.3*v3[...,None]),.00035); camada(lim+.004+.095*vl,lin(C['velha'][1])*(.74+.4*v3[...,None]),.00045,k0=8); camada(lim+.030+.115*vl,massa,.0012,.94,k0=9)
emp=ss(.60,.72,r(.035,33,3,.6))*um*(1-ss(lim-.02,lim,q)); Hh+=emp*.0009
if Q=='15t':   # ele arrancou o reboco podre do canto e refez: massa nova, risco da desempenadeira, ainda sem tinta. E as três cores que a mulher não escolheu
    nv=ss(0,.004,caixa(1.62,2.12,.0,2.32,51,.05)); vas=r(.35,52,4,.6,1.8,.10); cor=mx(cor,lin('a19c90')*(.72+.30*v2[...,None])*(.90+.20*vas[...,None])*(.95+.1*gao[...,None]),nv); Hh=Hh*(1-nv*.6)+nv*(.0030+(vas-.5)*.0016+(gao-.5)*.0005); rug=rug*(1-nv)+.93*nv; tl*=1-nv
    from PIL import ImageFont as IF
    for i,(h,z0) in enumerate((('6f8f86',1.62),('c08a3c',1.36),('8d5a78',1.10))):
        pa=r(.05,60+i,3,.6,7.,.35); m=ss(0,.004,caixa(1.70,2.03,z0,z0+.21,61+i,.012)+.02*(pa-.62)); cor=mx(cor,lin(h)*(.82+.3*pa[...,None]),m*(.80+.2*ss(.3,.6,pa))); rug=rug*(1-m)+.62*m; Hh+=m*(.0002+(pa-.5)*.0003)
        if i<2: F.append((1.78+.13*i,z0+.01,.16+.05*i,.005,.0))
    im=Image.new('L',(T.w,T.h)); d=ImageDraw.Draw(im); fo=IF.truetype(UN+'../marca/letras/caveat-brush-400-normal.ttf',int(.052*T.py)); [d.text((1.70*T.px,(A-z)*T.py),t,font=fo,fill=170) for t,z in(('1',1.325),('2',1.065),('3 ?',1.89))]; la=np.asarray(im).astype(f4)/255*ss(.25,.5,gao+.1); cor=mx(cor,lin('3d3a38'),la*.75)
if Q=='b1c':   # a lata acabou no meio do segundo dia: rolo secando, e a cor de antes ficou no resto
    bo=2.62+.16*(r(.30,81,2,.6,3.,.6)-.5)*2+.20*(Z>1.75)-.24*(Z<.75); sec=ss(-.02,.42,bo-X); m=ss(0,.004,X-bo+.0); fa=r(.05,82,4,.6,5.,.18); m=np.clip(m+(1-sec)*ss(.50,.56,fa),0,1); cor=mx(cor,lin('86a09c')*(.80+.24*v1[...,None])*(.93+.14*v3[...,None]),m); Hh-=m*.00025
if Q in('b2c','mb2'):   # grafiato: massa riscada na vertical com desempenadeira de plástico, areia presa no sulco
    gf=r(.0052,95,3,.55,.42,16.); gf2=r(.0024,96,2,.5,.6,9.); su=ss(.52,.68,gf); Hh-=su*.0021; Hh+=(gf2-.5)*.0006; cor*=(1-.30*su)[...,None]; cor*=(.94+.12*gf2)[...,None]; po=ss(.45,.75,.6*v2+.4*v1)*su; cor=mx(cor,lin('8a7f6c'),po*.35); rug=np.maximum(rug,.90)
for (x,z,rx) in ((.0,.0,.0),): pass
if Q=='13e':   # o letreiro da entrega do conjunto, que quarenta anos de cal não conseguiram cobrir
    from PIL import ImageFont as IF
    im=Image.new('L',(T.w,T.h)); d=ImageDraw.Draw(im); fd=UN+'../marca/letras/'; [d.text((x*T.px,(A-z)*T.py),t,font=IF.truetype(fd+f_n,int(h*T.py)),fill=255,anchor='mm') for t,x,z,h,f_n in(('RESIDENCIAL',3.05,3.62,.34,'barlow-condensed-700-normal.ttf'),('PALM LAME',3.05,3.02,.86,'barlow-condensed-700-normal.ttf'),('RUA DE DENTRO, 5',3.05,2.46,.24,'barlow-condensed-700-normal.ttf'))]; d.rectangle([1.25*T.px,(A-2.68)*T.py,4.85*T.px,(A-2.655)*T.py],fill=255)
    le=np.asarray(im).astype(f4)/255; le=T.borra(le,.004); vis=np.clip(.16+1.1*(ss(.40,.70,.5*v1+.35*v2+.15*v3)),0,1)*(.72+.28*r(.05,75,4)); cor=mx(cor,lin('54687e')*(.85+.3*v3[...,None]),le*vis*.92); Hh+=le*.00015
for k_ in(0,):
    pass
Hh-=tl*.0030; cor*=(1-.80*np.clip(tl*1.3,0,1))[...,None]
def fio(x,z,L,w,f,sem,fer=0.):
    global cor,rug
    cx=x+.012*(r(.5,sem,3,.5,1,1)-.5)*2*ss(z,z-L,Z); lar=w*(1+1.3*np.clip((z-Z)/L,0,1)); m=np.exp(-((X-cx)/lar)**2)*ss(0,.012,z-Z)*(1-ss(.35,1.,(z-Z)/L+.35*(v3-.5)))*(.55+.75*(r(.03,sem+1,4,.6,.35,7.)-.1)); m=np.clip(m*f,0,.9); cor=mx(cor,cor*(np.array([.46,.43,.38]) if not fer else np.array([.62,.33,.17])),m).astype(f4)
[fio(*a,61+2*k) for k,a in enumerate(F)]
for k in range(3): x,z=rg.uniform(.3,L_-.3),rg.uniform(A*.45,A*.92); d=np.hypot(X-x,Z-z); cor=mx(cor,lin('2c1c14'),ss(.004,.003,d)); Hh-=ss(.004,.003,d)*.004; fio(x,z,.14,.004,.55,91+2*k,1)
for (a,b,c,d) in C['vao']:
    if c==0: mao=np.clip(g(b+.12,1.08,.075,.17)*1.1+g(b+.10,1.36,.05,.10)*.5,0,1)*ss(.30,.62,v3+.12*(v2-.5)); cor*=(1-.32*mao)[...,None]; rug-=.12*mao; pe=np.clip(g(b+.35,.28,.22,.10)+g(b+.75,.33,.16,.07),0,1)*ss(.45,.62,v3); cor*=(1-.28*pe)[...,None]
fu=ss(.16,.0,A-Z-.10*(v2-.5)-.03)*.65; cor*=(1-.50*fu)[...,None]; fulig=ss(.45,.75,.6*v1+.4*v3)*.16; cor*=(1-fulig*np.array([.8,1.,1.15],f4)[None,None]) if 0 else (1-fulig)[...,None]
if Q[:2]=='13':   # cal: brocha cruzada, camada sobre camada; escorrido de anil
    br_=r(.09,71,3,.6,4.,.22); br2=r(.09,72,3,.6,.22,4.); cor*=(1+.10*(np.where(v2>.5,br_,br2)-.5))[...,None]; Hh+=(np.where(v2>.5,br_,br2)-.5)*.0005
sal=np.exp(-((Z-Zu-.05*(v3-.5)-.01)/.028)**2)*ss(.46,.66,v3)*ss(.3,.6,v1); cor=mx(cor,lin('b4b2a8'),sal*.35*ss(.45,.6,v4+.4*(v3-.5))); cor*=(1-.20*um)[...,None]; mus=ss(.48,.70,v3+.15*(v2-.5))*ss(.19,.0,Z-.08*(v2-.5))*(.25 if em_cima else 1); cor=mx(cor,lin('3a4627'),mus*.62)
if Q=='mb1':   # caixa de cartas: o dedo do carteiro e o de quem espera carta. Gordura em volta da boca, dedo a dedo; poeira que senta de baixo para cima
    ma=np.clip(1.0*g(2.06,.745,.17,.055)+.7*g(1.90,.80,.06,.09)+.9*g(2.23,.79,.07,.10)+.5*g(2.06,.88,.16,.05),0,1)*ss(.30,.66,v3+.15*(v2-.5)); cor=mx(cor,cor*np.array([.60,.55,.48],f4),np.clip(ma*1.25,0,.95)); rug-=.16*ma
    for k in range(34): a_=rg.uniform(-.5,.5); x,z=2.06+rg.choice([-.165,.165,0])+rg.normal(0,.055),.80+rg.normal(-.02,.070); u_=(X-x)*np.cos(a_)+(Z-z)*np.sin(a_); w_=-(X-x)*np.sin(a_)+(Z-z)*np.cos(a_); d=np.sqrt((u_/.0072)**2+(w_/.0100)**2); m=ss(1.,.75,d)*(.45+.55*(np.sin(np.hypot(u_,w_*.8+.004)/.00055*6.28/1.6)>0))*rg.uniform(.3,.8); cor=mx(cor,lin('40372c'),m*.62)
    pz=ss(.95,.05,Z+.16*(v2-.5)+.06*(v3-.5))*(.45+.75*v3); cor=mx(cor,lin('8a7657')*(.8+.4*v4[...,None]),np.clip(pz*.80,0,.8)); rug+=.08*pz
res=np.zeros((T.h,T.w),np.uint8); ch=0 if em_cima else 1
for x,z,R in zip(rg.random(4200)*L_,rg.exponential(.085,4200),rg.gamma(2.2,.00055,4200)): z<.55 and cv2.ellipse(res,(int(x*T.px*8),int((A-z)*T.py*8)),(max(6,int(R*T.px*8)),max(6,int(R*T.py*8*rg.uniform(1,1.8)))),0,0,360,int(rg.uniform(120,255)),-1,cv2.LINE_AA,3)
ba=np.clip(res.astype(f4)/255+ss(.12,.0,Z+.05*(v3-.5))*.7,0,1)*ch; cor=mx(cor,lin('6e5b45')*(.7+.5*v3[...,None]),ba*.62); rug=rug*(1-ba)+.93*ba
if mu_: li=ss(A-.32,A,Z+.18*(v2-.5))*ss(.35,.6,v3); cor=mx(cor,lin('38402a'),li*.6)
jt=np.clip(T.borra(Hh,.008)-Hh,0,.01); cor*=(1-.55*ss(.0004,.004,jt))[...,None]; oc=np.clip(1-.8*ss(0,.006,jt),.2,1); rug=np.clip(rug,.45,.96)
nx,nz=int(L_/.014),int(A/.014); G=cv2.resize(T.borra(Hh.astype(f4),.007),(nx+1,nz+1),interpolation=cv2.INTER_AREA); np.save(S+f'alt_{Q}.npy',G); volta=cv2.resize(G,(T.w,T.h),interpolation=cv2.INTER_LINEAR)
salva_n(T.normal(Hh-volta,1.),f'T_pf_c{Q}_normal.jpg',None,91); salva(l2s(cor),f'T_pf_c{Q}_cor.jpg',None,91); salva(np.stack([oc,rug,np.zeros_like(X)],-1),f'T_pf_c{Q}_orm.jpg',(T.w//2,T.h//2),90); salva(l2s(cor*1.2),f'olha_{Q}.jpg',(1000,int(1000*A/L_))); print('ok',Q,flush=True)
