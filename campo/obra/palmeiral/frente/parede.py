# Parede pelo método de campo/interiores/blender/rua (pinta.py, parede.py): altura em metros e cor linear, tudo posto onde há motivo. python3 parede.py casa|viz|muro
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/ft/'; pinta.TMP=S; Q=sys.argv[1]; MT=UN+'exporta/materiais/'
C=dict(casa=dict(L=3.7,A=2.75,ox=-.075,W=4096,H=2048,tinta=('7f9896','8fa5a1'),barra=('2f4146',1.02),cam=('a5946e','aaa598'),sem=100,Zu=.40),
 cima=dict(L=3.7,A=2.66,ox=-.075,W=4096,H=2048,tinta=('829b98','92a8a3'),barra=None,cam=('a5946e','aaa598'),sem=700,Zu=-.4),
 viz=dict(L=2.4,A=5.5,ox=-2.475,W=2048,H=4096,tinta=('a8915f','b3a071'),barra=None,cam=('93a088','b9b3a4'),sem=300,Zu=.40),
 viz2=dict(L=2.4,A=2.75,ox=3.625,W=2048,H=2048,tinta=('a17f74','ad8d81'),barra=('6d6a66',.55),cam=('b3ad9c','a9a598'),sem=900,Zu=.35),
 muro=dict(L=4.3,A=1.6,ox=0.,W=2048,H=1024,tinta=('a7a294','b4afa1'),barra=None,cam=('8f8a7d','8a8172'),sem=500,Zu=.55))[Q]
T=Tela(C['W'],C['H'],C['L'],C['A']); X=T.X+C['ox']; Z=C['A']-T.Y; s0=C['sem']; r=lambda tam,sem,*a:T.ru(tam,sem+s0,*a); casa=Q=='casa'
v0,v1,v2,v3,v4=r(3.,0,3),r(1.4,1,4),r(.5,2,5),r(.13,3,5),r(.03,4,4); gao=r(.0034,5,2,.7)
# reboco de colher: onda larga e rasa, passada em arco quase invisível, grão de areia fino
arco=r(.60,6,2,.4,1.7,.7); Hh=(r(3.,0,2)-.5)*.010+(r(1.4,1,2)-.5)*.0050+(arco-.5)*.0010+(r(.16,8,1)-.5)*.0003+(gao-.5)*.00016; rug=.80+.10*(v2-.5)
massa=lin('8b8475')*(.74+.42*v3[...,None])*(.90+.2*gao[...,None]); cor=lin(C['tinta'][0])*(.90+.20*v1[...,None])*(.95+.10*v3[...,None]); cor=mx(cor,lin(C['tinta'][1])*(.93+.14*v2[...,None]),ss(.45,.75,.5*v1+.5*arco)*.55)
g=lambda x,z,rx,rz:np.exp(-((X-x)/rx)**2-((Z-z)/rz)**2)
def caixa(x0,x1,z0,z1,sem,j=.008): return np.minimum(np.minimum(X-x0,x1-X),np.minimum(Z-z0,z1-Z))+j*2*(r(.11,sem,5)-.5)
if casa:   # sobra do rolo: perto do beiral falhou e aparece a tinta velha; retoque de outro lote
    fal=ss(.0,.012,(Z-2.585-.035*(r(.16,11,4,.6,.35,1.6)-.5)*2-.02*(v2-.5))); cor=mx(cor,lin(C['cam'][0])*(.8+.3*v3[...,None]),fal*.80)
    ret=ss(0,.012,caixa(1.38,1.72,1.94,2.30,12,.03)); cor=mx(cor,cor*np.array([.90,.95,.99],f4),ret); Hh+=ret*.0002
if C['barra']:   # óleo passado a pincel, linha tirada no olho
    top=C['barra'][1]+.010*(r(.6,22,4)-.5)*2+.004*X; bz=ss(-.0018,.0018,top-Z+.0025*(v4-.5)); b=lin(C['barra'][0])*(.80+.36*r(.4,23,4,.6,3.,.35)[...,None]); cor=mx(cor,b,bz); rug=rug*(1-bz)+(.50+.16*(v3-.5))*bz; Hh+=bz*(.0003+(r(.02,24,3,.6,9.,.6)-.5)*.0003)
# --- onde a água age: o pé sobe mais no canto, na torneira e na descida da calha
Zu=C['Zu']+.16*(r(1.1,31,3)-.5)*2; tri=[]
if casa: Zu+=.34*np.exp(-((X-3.10)/.32)**2)+.22*np.exp(-(X/.30)**2)+.36*np.exp(-((X-3.46)/.16)**2)-.10*np.exp(-((X-.78)/.5)**2)
um=ss(Zu+.10,Zu-.16,Z+.09*(v3-.5))
if casa:
    # trinca nasce no canto do vão, que é onde a parede cede
    P=lambda x,z:(x-C['ox'],C['A']-z); tri=T.trinca(P(3.175,2.16),P(3.52,2.66),41,.16,70,2)+T.trinca(P(1.175,2.20),P(1.62,2.55),42,.18,60,1)+T.trinca(P(2.175,1.12),P(1.93,.42),43,.14,80,2)
elif Q=='cima': P=lambda x,z:(x-C['ox'],C['A']-z); tri=T.trinca(P(2.175,2.10),P(2.62,2.62),46,.15,70,1)+T.trinca(P(.775,1.0),P(.52,.02),47,.13,70,1)
elif Q=='muro': P=lambda x,z:(x,C['A']-z); tri=T.trinca(P(1.5,1.6),P(1.9,.2),44,.14,80,3)
def macia(l):   # trinca de verdade anda reto, desvia no grão e engrossa
    o=[]
    for a in l:
        k=np.exp(-(np.arange(-4,5)/1.7)**2); k/=k.sum(); b=np.stack([np.convolve(np.pad(a[:,j],4,'edge'),k,'valid') for j in(0,1)],-1); t=np.linspace(0,len(b)-1,len(b)*9); b=np.stack([np.interp(t,np.arange(len(b)),b[:,j]) for j in(0,1)],-1); g_=np.random.default_rng(len(o)); b+=np.cumsum(g_.normal(0,.0009,b.shape),0)*.8; o.append(b)
    return o
tri=macia(tri)
tl=T.risca(tri,.0014)*ss(.10,.55,v3+.1) if tri else np.zeros_like(X); td=T.dist(T.risca(tri,.004)>.3) if tri else np.full_like(X,9.)
mot=1.05*um*ss(.0,.10,Z+.03)*(.35+.65*ss(Zu,Zu*.35,Z))+.50*np.exp(-(td/.035)**2)*ss(.40,.62,v2)
if casa:
    for x,z,rx,rz,f in((.33,.75,.07,.70,.50),(1.235,.45,.07,.42,.52),(1.24,1.10,.05,.14,.42),(2.15,1.05,.10,.10,.80),(3.20,1.03,.13,.16,.95),(3.10,.55,.16,.30,.90),(3.40,.62,.07,.50,.55),(0.,.8,.10,.7,.7)): mot+=f*g(x,z,rx,rz)
elif Q=='cima':
    for x,z,rx,rz,f in((.74,.93,.09,.09,.85),(2.23,.92,.12,.12,.95),(3.36,2.30,.07,.22,.8),(1.2,.0,.5,.05,.75),(2.9,.0,.35,.045,.7),(3.55,1.5,.05,.5,.55)): mot+=f*g(x,z,rx,rz)
elif Q=='muro': mot+=.75*ss(1.42,1.6,Z)
elif Q=='viz2': mot+=.7*g(3.65,.9,.07,.9)+.5*g(4.03,.6,.06,.5)
else: mot+=.6*g(-.10,.9,.09,.9)+.8*g(-.10,3.3,.07,.5)+.6*ss(.12,0,np.abs(Z-2.78))*ss(.45,.7,v1)
q=.26*v1+.32*v2+.20*v3+.06*v4+.40*np.clip(mot,0,1.2)-.115*(1-ss(.0,.28,mot)); lim=.665; vl=r(.8,37,3)
def camada(t,c,b,ru_=.88,lb=.00018,k0=7):   # casca de meio milímetro: beira levantada, sombra embaixo dela
    global cor,Hh,rug
    e=q+.016*(r(.022,k0*10,3)-.5)+.006*(r(.007,k0*10+1,2)-.5); m=ss(t,t+.0012,e).astype(f4); k=max(1,int(.0026*T.py)); so=np.clip(np.roll(1-m,k,0)-(1-m),0,1)*m; so=np.maximum(so,.5*np.clip(np.roll(1-m,2*k,0)-(1-m),0,1)*m); la=np.clip(m-np.roll(m,-k,0),0,1); lab=np.exp(-(np.clip(t-e,0,1)/.004)**2)*(1-m); cor=mx(cor,c,m); Hh=Hh-m*b+lab*lb; rug=rug*(1-m)+ru_*m; cor=cor*(1-.55*so)[...,None]; cor=mx(cor,np.clip(cor*1.30,0,1),lab*.38); return m
m1=camada(lim,lin(C['cam'][0])*(.80+.3*v3[...,None]),.00035); m2=camada(lim+.004+.095*vl,lin(C['cam'][1])*(.74+.4*v3[...,None]),.00045,k0=8); m3=camada(lim+.030+.115*vl,massa,.0011,.92,k0=9)
emp=ss(.60,.72,r(.035,33,3,.6))*um*(1-ss(lim-.02,lim,q)); Hh+=emp*.0009   # bolha só na tinta que ainda segura no úmido
if casa:   # tijolo só onde a torneira pinga há anos
    e=1-np.sqrt(((X-3.17)/.23)**2+((Z-.24)/.24)**2)+.55*(r(.24,45,6,.6)-.5)*2; a=ss(.05,.07,e); b=ss(.22,.24,e); bw,bh=.202,.202; l=np.floor(Z/bh); u=X/bw+(l%2)*.5; i=np.floor(u); fu,fv=u-i,Z/bh-l; eb=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv))*bw+.006*(v4-.5); ti=ss(.005,.008,eb); t=np.abs(np.sin(i*12.9+l*78.2)*43758.5)%1; ris=.5+.5*np.cos(fv*bh*2*np.pi/.017); tj=mx(np.broadcast_to(lin('6d6657'),cor.shape)*(.7+.5*v4[...,None]),mx(np.broadcast_to(lin('7d3f28'),cor.shape),lin('95583b'),t)*(.65+.6*v3[...,None])*(.8+.2*ris[...,None]),ti); Hh=Hh*(1-a)+a*(-.007+(v4-.5)*.003); cor=mx(cor,massa*.85,a); Hh=Hh*(1-b)+b*(-.017+ti*.006+ti*ris*.0014+(v4-.5)*.002); cor=mx(cor,tj,b); cor*=(1-.5*np.exp(-((e-.235)/.02)**2)-.35*np.exp(-((e-.06)/.012)**2))[...,None]; rug=np.where(a>.5,.92,rug)
    for cx in((3.05,3.15,.60,.90,52),):   # massa dos canos, posta com o dedo
        a=ss(0,.005,caixa(*cx,.018)); cor=mx(cor,lin('86827a')*(.66+.35*v2[...,None])*(.9+.2*r(.04,53,3)[...,None]),a); Hh=Hh*(1-a*.7)+a*(.0022+(r(.05,54,4)-.5)*.004); rug=rug*(1-a)+.88*a
Hh-=tl*.0030; cor*=(1-.80*np.clip(tl*1.3,0,1))[...,None]
# --- água que desce: sai dos dois cantos do peitoril, do prego e da abraçadeira, cada uma do seu tamanho
def fio(x,z,L,w,f,sem,fer=0.):
    global cor,rug
    cx=x+.012*(r(.5,sem,3,.5,1,1)-.5)*2*ss(z,z-L,Z); lar=w*(1+1.3*np.clip((z-Z)/L,0,1)); m=np.exp(-((X-cx)/lar)**2)*ss(0,.012,z-Z)*(1-ss(.35,1.,(z-Z)/L+.35*(v3-.5)))*(.55+.75*(r(.03,sem+1,4,.6,.35,7.)-.1)); m=np.clip(m*f,0,.9); cor=mx(cor,cor*(np.array([.40,.37,.32]) if not fer else np.array([.62,.33,.17]))+(0 if not fer else lin('4a2410')*.15),m).astype(f4); rug=rug-.10*m
if casa:
    for a in((2.098,1.085,.66,.013,.85,61),(2.135,1.085,.30,.008,.6,62),(3.262,1.085,.41,.016,.80,63),(3.232,1.085,.88,.006,.55,64),(2.74,1.085,.13,.007,.40,65)): fio(*a)
    for a in((1.70,1.05,.10,.004,.5,67,1),(2.62,2.45,.16,.004,.6,68,1),(3.12,.50,.4,.010,.8,69,1)): fio(*a)
    for x,z in((2.62,2.45),(1.36,1.93),(1.86,1.12)): d=np.hypot(X-x,Z-z); cor=mx(cor,lin('2c1c14'),ss(.004,.003,d)); Hh-=ss(.004,.003,d)*.004   # prego que ficou, furo de bucha
    mao=np.clip(g(1.30,1.10,.075,.16)*1.1+g(1.27,1.36,.05,.10)*.5,0,1)*ss(.30,.62,v3+.12*(v2-.5)); cor*=(1-.30*mao)[...,None]; rug-=.14*mao
    ch=[(1.30,1.52),(1.33,1.40)]
elif Q=='muro': [fio(x,1.585,L,w,.75,70+k) for k,(x,L,w) in enumerate(((.42,.5,.03),(1.12,.22,.016),(2.05,.75,.022),(2.9,.35,.04),(3.7,.6,.02)))]
elif Q=='cima':   # escorrido só do peitoril e da calha
    for a in((.705,.955,.95,.016,.85,61),(.742,.955,.38,.009,.6,62),(2.245,.955,.62,.018,.85,63),(2.214,.955,1.0,.007,.55,64),(1.52,.955,.16,.007,.4,65)): fio(*a)
    for a in((.62,2.66,.55,.030,.75,66),(.70,2.66,.24,.014,.6,67),(2.52,2.66,.85,.026,.7,68),(3.30,2.55,.95,.020,.8,69)): fio(*a)
    for a in((3.33,1.30,.35,.006,.7,70,1),(.36,2.02,.28,.005,.7,71,1)): fio(*a)
elif Q=='viz2': fio(3.95,2.7,.5,.03,.6,61)
else: [fio(*a) for a in((-.50,1.08,.55,.014,.8,61),(-.46,1.08,.2,.008,.6,62),(-.30,5.45,.8,.03,.7,63),(-.9,5.45,.4,.03,.6,64),(-1.5,3.78,.6,.02,.8,65))]
fu=ss(.14,.0,C['A']-Z-.10*(v2-.5)-.03)*.6; cor*=(1-.55*fu)[...,None]
# --- sal, limo, barro que a chuva espirra: tudo no pé
sal=np.exp(-((Z-Zu-.05*(v3-.5)-.01)/.028)**2)*ss(.46,.66,v3)*ss(.3,.6,v1); cor=mx(cor,lin('9d9c94'),sal*.24*ss(.45,.6,v4+.4*(v3-.5))); cor*=(1-.34*um)[...,None]; mu=ss(.48,.70,v3+.15*(v2-.5))*ss(.17,.0,Z-.08*(v2-.5))*(.25 if Q=='cima' else 1); cor=mx(cor,lin('2d3a1d'),mu*.75); rug+=.08*mu
rg=np.random.default_rng(5+s0); chuv=0 if Q=='cima' else 1; res=np.zeros((T.h,T.w),np.uint8)
for x,z,R in zip(rg.random(5200)*C['L'],rg.exponential(.085,5200),rg.gamma(2.2,.00055,5200)): z<.55 and cv2.ellipse(res,(int(x*T.px*8),int((C['A']-z)*T.py*8)),(max(6,int(R*T.px*8)),max(6,int(R*T.py*8*rg.uniform(1,1.8)))),0,0,360,int(rg.uniform(120,255)),-1,cv2.LINE_AA,3)
ba=np.clip(res.astype(f4)/255+ss(.10,.0,Z+.05*(v3-.5))*.7,0,1)*chuv; cor=mx(cor,lin('4d3d2c')*(.7+.5*v3[...,None]),ba*.62); rug=rug*(1-.5*ba)+.45*ba
if Q=='muro': li=ss(1.32,1.6,Z+.18*(v2-.5))*ss(.35,.6,v3); cor=mx(cor,lin('2b3020'),li*.75)
# --- acabou de chover: o reboco bebeu, a tinta segura filme
mo=np.clip(.22+.55*um+.35*ss(.5,.72,.6*v1+.4*v2)+.4*fu,0,1); cor*=(1-.22*mo)[...,None]; rug=np.clip(rug-.20*mo,.25,.95)
jt=np.clip(T.borra(Hh,.008)-Hh,0,.01); cor*=(1-.55*ss(.0004,.004,jt))[...,None]; oc=np.clip(1-.8*ss(0,.006,jt),.2,1)
nx,nz=int(C['L']/.014),int(C['A']/.014); G=cv2.resize(T.borra(Hh.astype(f4),.007),(nx+1,nz+1),interpolation=cv2.INTER_AREA); np.save(S+f'alt_{Q}.npy',G); volta=cv2.resize(G,(T.w,T.h),interpolation=cv2.INTER_LINEAR)
salva_n(T.normal(Hh-volta,1.),f'T_pf_f_{Q}_normal.jpg',None,92); salva(l2s(cor),f'T_pf_f_{Q}_cor.jpg',None,92); salva(np.stack([oc,rug,np.zeros_like(X)],-1),f'T_pf_f_{Q}_orm.jpg',(C['W']//2,C['H']//2),91)
im=l2s(cor*1.4); salva(im,f'olha_{Q}.jpg',(1800,int(1800*C['A']/C['L']))); print('ok',Q)
