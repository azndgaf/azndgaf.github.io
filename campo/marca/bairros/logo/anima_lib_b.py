# Liberdade B, 5,4 s: lanternas acendem, o macarrao despenca na tigela e espirra, as pontas ficam chicoteando; petala; UM corte; a metade do nome escorrega
import anima_liberdade as A, logos as L, numpy as np, math, os, shutil, sys, random
from PIL import Image, ImageDraw, ImageFilter
E,w,h,OY,FPS=A.E,A.w,A.h,A.OY,30; N=162; BAT=1.12; COR=2.72; ES=3.26; FIM=4.92; cola,gira,al=A.cola,A.gira,A.al
CA='cache_b.npz'
def red(t): return t.img().resize((620*E,260*E),Image.LANCZOS)
if not os.path.exists('cb_monte.png'):
    for k in('tras','monte','frente'): red(L.tigela(so=k)).save(f'cb_{k}.png')
TR,MO,FR=[Image.open(f'cb_{k}.png') for k in('tras','monte','frente')]; DY=52   # tigela desce DY no quadro
LEG=[(tp,A.rec(L.legume(tp,k),(284,104,336,156))) for k,tp in enumerate('bckncbkcnb')]
BX,BY,RX=310,DY+176,138
K=.62; GA=[((x*K-4) if v<0 else 620-((620-x)*K-4),150+(OY+L.LY-60)*K,v,i) for x,v,i in A.GA]
def postes():
    P=[]
    for p,(a,b) in zip(A.PO,((0,310),(310,620))): q=p.crop((a*E,60*E,b*E,325*E)); P.append(q.resize((int(q.width*K),int(q.height*K)),Image.LANCZOS))
    return P
PO=postes(); esc=lambda q:q.resize((int(q.width*K),int(q.height*K)),Image.LANCZOS); L1,L0=esc(A.LA1),esc(A.LA0); TI=[q.resize((int(q.width*K*1.12),int(q.height*K*1.12)),Image.LANCZOS) for q in A.TI]
SC=1.22; CX,CYN=310,205; NOY=62; cv=lambda im:(lambda o:o)(im.transform((w,h),Image.AFFINE,(1/SC,0,CX*E-CX*E/SC,0,1/SC,CYN*E-(CYN+NOY)*E/SC),Image.BICUBIC)); NI,NB,NC=[cv(x) for x in(A.I,A.B,A.C)]; fn=lambda x:A.fc(CX+(x-CX)/SC)*SC-CYN*SC+CYN+NOY; ux,uy=A.ux,A.uy; AR=[np.asarray(x,'f4')/255 for x in(NI,NB,NC)]
X,Y=A.X,A.Y; IG=[np.exp(-(np.hypot(X-x,(Y-y-60)*.75)/150)**2) for x,y,_,_ in GA]
r=random.Random(21); CORES=((242,178,88),(232,160,70),(220,142,56),(246,192,106),(206,124,46))
FIO=[]
for k in range(64):   # cada fio: raiz na tigela, rumo, comprimento, mola e chicote proprios
    q=(k+.5)/64*2-1; q+=r.uniform(-.05,.05); a=q*1.12+r.uniform(-.16,.16); FIO.append(dict(x=BX+q*RX*.80,y=BY-8-52*math.sqrt(max(0,1-q*q*.75))*r.uniform(.25,1.0),a=a,l=r.uniform(46,104)*(1.10-.25*abs(q)),c=r.choice(CORES),w=r.uniform(2.0,2.7),t=r.uniform(0,.07),f=r.uniform(5,9),am=r.uniform(5,13),fa=r.uniform(0,6.3),en=r.uniform(-.95,.95),pr=r.uniform(.74,1.0),fr=r.random()<.5))
FIO.sort(key=lambda z:z['l'],reverse=True)
def tubo(d,P,wd,c,Q):   # fio gordo em 4 passes: contorno, corpo, luz, brilho
    n=len(P); f=lambda k:tuple(int(min(255,v*k)) for v in c)
    for dx,dy,ww,cc in((.35,.7,wd*2+1.6,(54,26,8)),(0,0,wd*2,f(.70)),(-.30,-.45,wd*1.45,f(.98)),(-.55,-.85,wd*.55,f(1.22))):
        pts=[((x+dx)*Q,(y+dy)*Q) for x,y in P]; W=max(1,int(ww*Q)); d.line(pts,fill=cc+(255,),width=W,joint='curve')
        for x,y in(pts[0],pts[-1]): d.ellipse([x-W/2+.5,y-W/2+.5,x+W/2-.5,y+W/2-.5],fill=cc+(255,))
def mola(u,f=15,am=5.2): return 1-math.exp(-u*am)*math.cos(u*f) if u>0 else 0
def forma(z,t):
    u=t-BAT-z['t']
    if u<=0: return None
    d=t-COR; so=math.exp(-u*2.6); ex=z['pr']*(1-math.exp(-u*16))+ (1.72-z['pr'])*math.sin(min(math.pi,u*6.2))**1.0*(u<math.pi/6.2)*.62; gr=(1-math.exp(-u*3.2)); ve=6*math.exp(-d*2.2)*math.sin(d*9) if d>0 else 0; P=[]; a=z['a']*(1+.22*gr); l=z['l']*ex
    for i in range(22):
        s=i/21; ch=(z['am']*(1.9*so+.42)*math.sin(s*z['f']*.62-(t-BAT)*(z['f']*1.55*so+3.1)+z['fa']))*s**1.15; cu=z['en']*s*s*.95*gr; aa=a+cu; x=z['x']+math.sin(a+cu*.6)*l*s+math.cos(aa)*ch-ve*s*s; y=z['y']-math.cos(a+cu*.6)*l*s*1.02+math.sin(aa)*ch+(5+17*abs(math.sin(a)))*gr*s*s*z['l']/80; P.append((x,y))
    return P
GO=[dict(x=BX+r.uniform(-90,90),vx=r.uniform(-230,230),vy=r.uniform(-420,-150),s=r.uniform(1.1,3.4),t=r.uniform(0,.08)) for _ in range(46)]
VO=[dict(k=k,x=BX+q*100,vx=q*r.uniform(150,290),vy=-r.uniform(330,470),t=r.uniform(0,.05),r=r.uniform(0,360),w=r.uniform(-420,420),e=r.uniform(.62,.95)) for k,q in enumerate((-.9,-.6,-.35,-.1,.15,.35,.55,.75,.95,-.75))]
CAI=[dict(x=r.gauss(0,26),y=r.uniform(-190,0),l=r.uniform(60,130),fa=r.uniform(0,6),c=r.choice(CORES),w=r.uniform(2,2.7)) for _ in range(46)]
T0={(-1,0):.16,(-1,1):.25,(-1,2):.34,(1,2):.45,(1,1):.53,(1,0):.62}
def acesa(t,v,i):
    u=t-T0[(v,i)]
    if u<0: return 0
    o=1 if u>.2 else (.9,.15,.7,.1,1,.55,1)[int(u*FPS)%7]; d=t-COR; b=t-BAT
    if 0<b<.2: o=(.3,1,.5,1,.8,1)[int(b*FPS)%6]
    if 0<=d<.13: o=0
    elif .13<=d<.62: o=(1,.2,.85,.35,1,.6,1,.9)[int((d-.13)*FPS*.55+i*1.7)%8]
    s=t-FIM-.05*(i+(3 if v>0 else 0)); return o*(1 if s<0 else max(0,1-s*7))
LS=[dict(x=A.rg.uniform(60,560),v=(A.rg.uniform(-60,-5),A.rg.uniform(-70,10)),t=A.rg.uniform(0,.16),s=A.rg.uniform(1.2,4),w=A.rg.uniform(-14,14),o=A.rg.random()<.45,r=A.rg.uniform(0,6)) for _ in range(80)]; LS=[x for x in LS if AR[0][int(fn(x['x'])*E),int(x['x']*E),3]>.4]
def quadro(t):
    im=Image.new('RGBA',(w,h)); dc=t-COR; de=t-ES; b=t-BAT; sa=np.clip((t-FIM)/.40,0,1); ent=np.clip(t/.28,0,1); ent=1-(1-ent)**3; fo=ent*(1-sa); on=[acesa(t,v,i) for _,_,v,i in GA]; vt=.8*math.sin(t*2.1)+(14*math.exp(-dc*1.7)*math.sin(dc*7.5+.25) if dc>0 else 0)+(8*math.exp(-b*2.4)*math.sin(b*9) if b>0 else 0)
    hl=np.zeros((h//4,w//4),'f4'); yy,xx=np.mgrid[0:h//4,0:w//4]*(4/E)
    for (x,y,_,_),o in zip(GA,on): q=np.hypot(xx-x,yy-y-13); hl+=o*(.40*np.exp(-(q/17)**2)+.17*np.exp(-(q/44)**2))
    hl=Image.fromarray((np.clip(hl,0,.85)*255).astype('u1')).resize((w,h),Image.BICUBIC); g=Image.new('RGBA',(w,h),(255,168,78,0)); g.putalpha(hl); im.alpha_composite(al(g,1-sa))
    for q,x in zip(PO,(-4,None)): cola(im,al(q,fo),(-4 if x else 620+4)*E-(0 if x else q.width),(150+10*(1-ent))*E)
    for j,(x,k) in enumerate([(L.esp(a,v),(i+(3 if v>0 else 0))%6) for v in(-1,1) for i,a in enumerate((126,172,212))]):
        X0=(x*K-4) if x<310 else 620-((620-x)*K-4); q,ax,ay=gira(TI[k],20*K*1.12,6*K*1.12,vt*2.3*(1+.25*math.sin(j*2.1))+3.2*math.sin(t*3.1+j*1.3)); cola(im,al(q,fo),X0*E-ax,(150+(OY+36-60)*K)*E-ay)
    for (x,y,v,i),o in zip(GA,on): s=L0 if o<=0 else (L1 if o>=1 else Image.blend(L0,L1,o)); q,ax,ay=gira(s,30*K,7.5*K,vt*(.8+.13*i)); cola(im,al(q,fo),x*E-ax,y*E-ay)
    # tigela
    ge=np.clip((t-.30)/.5,0,1); tq=5.5*math.exp(-b*8)*math.sin(b*34) if b>0 else 0; dyt=(DY+tq)*E+18*(1-ge); ces=Image.new('RGBA',(w,h)); cola(ces,TR,0,dyt)
    Q=E*2; can=Image.new('RGBA',(w*2,h*2)); d=ImageDraw.Draw(can); frente=Image.new('RGBA',(w*2,h*2)); d2=ImageDraw.Draw(frente); y0c=None
    if -.26<b<.10:   # a meada caindo
        v=(b+.26)/.26
        for z in CAI:
            yy0=-60+(BY-10+60)*v**1.5+z['y']*(1.15-.4*v); P=[(BX+z['x']*(1+.5*v)*(1-.25*s)+9*math.sin(s*7+z['fa']+t*20),yy0-z['l']*(1.2-s*1.2)*(1+.3*v)) for s in np.linspace(0,1,18)]; P=[p for p in P if p[1]<BY+6]
            if len(P)>2: tubo(d,P,z['w'],z['c'],Q)
    if b>0:
        s=.12+.88*(1-math.exp(-b*13)*math.cos(b*21)); mm=MO.resize((MO.width,max(2,int(MO.height*s))),Image.BICUBIC); piv=176*E; cola(ces,mm,0,dyt+piv-piv*s)
        for z in FIO:
            P=forma(z,t)
            if P: tubo(d2 if z['fr'] else d,P,z['w'],z['c'],Q)
    can=can.resize((w,h),Image.LANCZOS); frente=frente.resize((w,h),Image.LANCZOS); pal=Image.new('RGBA',(w,h)); pal.alpha_composite(ces.crop((0,0,w,h)) if b<=0 else Image.new('RGBA',(w,h)));
    cam=Image.new('RGBA',(w,h)); 
    if b<=0: cam.alpha_composite(ces); cam.alpha_composite(can)
    else: ba=Image.new('RGBA',(w,h)); cola(ba,TR,0,dyt); cam.alpha_composite(ba); cam.alpha_composite(can); mo=Image.new('RGBA',(w,h)); cola(mo,mm,0,dyt+piv-piv*s); cam.alpha_composite(mo); cam.alpha_composite(frente)
    cola(cam,FR,0,dyt)
    if b>0:   # legume e shoyu no ar
        dg=ImageDraw.Draw(cam)
        for z in GO:
            u=b-z['t']
            if 0<u<1.3: x=z['x']+z['vx']*u; y=BY-30+z['vy']*u+520*u*u; sx=z['s']; vy=z['vy']+1040*u; an=math.atan2(vy,z['vx']); k=1+min(1.6,math.hypot(vy,z['vx'])/300); p=[((x+math.cos(q)*sx*k*math.cos(an)-math.sin(q)*sx*math.sin(an))*E,(y+math.cos(q)*sx*k*math.sin(an)+math.sin(q)*sx*math.cos(an))*E) for q in np.linspace(0,6.28,16)]; dg.polygon(p,fill=(78,34,10,235)); dg.ellipse([(x-sx*.5)*E,(y-sx*.6)*E,(x)*E,(y-sx*.1)*E],fill=(236,170,96,220))
        for z in VO:
            u=b-z['t']
            if 0<u<1.6:
                x=z['x']+z['vx']*u; y=BY-40+z['vy']*u+470*u*u; q=LEG[z['k']][1]; q=q.resize((int(q.width*z['e']),int(q.height*z['e']*max(.35,abs(math.cos(u*5+z['k']))))),Image.LANCZOS).rotate(z['r']+z['w']*u,Image.BICUBIC,expand=True); cola(cam,q,x*E-q.width/2,y*E-q.height/2)
    lz=max(.62 if b>0 and sa<=0 else 0,min(1,.10+sum(on)/6*.9)); a=np.asarray(cam,'f4')/255; a=a.copy(); a[...,:3]*=(.12+.88*lz); a[...,3]*=ge*(1-sa); im.alpha_composite(Image.fromarray((np.clip(a,0,1)*255).astype('u1'),'RGBA'))
    if b>.15:   # fumaca
        fu=Image.new('L',(w//2,h//2)); d=ImageDraw.Draw(fu)
        for m in range(7):
            P=[((BX-84+m*28+math.sin(z/25*5+t*2.1+m*1.9)*(3+13*z/25))*E/2,(BY-66-z/25*96)*E/2) for z in range(26)]
            for a_,b_,z in zip(P,P[1:],range(25)): d.line([a_,b_],fill=int(150*math.sin(math.pi*min(1,(z+1)/25))**1.2*(.55+.45*math.sin(t*1.7+m*2+z*.25))),width=int(4+z*.5))
        g=Image.new('RGBA',(w,h),(255,244,228,0)); g.putalpha(fu.filter(ImageFilter.GaussianBlur(9)).resize((w,h),Image.BICUBIC).point(lambda v:int(v*min(1,(b-.15)*1.5)*(1-sa)))); im.alpha_composite(g)
    # nome: sai do escuro, sente a pancada
    il=sum(g_*o for g_,o in zip(IG,on)); ge2=np.clip((t-.62)/.42,0,1); lu=np.clip(il*.9+ge2*.85,0,1.08); ap=np.clip(il*1.8+ge2,0,1); pul=lambda f:6.5*math.exp(-b*7)*math.sin(b*30) if b>0 else 0
    def pinta(k): a=AR[k].copy(); a[...,:3]=np.clip(a[...,:3]*(.10+.92*lu)[...,None],0,1); a[...,3]*=ap; return Image.fromarray((a*255).astype('u1'),'RGBA')
    ds=Image.new('RGBA',(w,h)); 
    if de<0: ds.alpha_composite(A.mex(pinta(0),0,-pul(0)))
    else:
        q=min(1,de/.20); q=q*q*(1.6-.6*q) if q<1 else 1; tr=math.exp(-max(0,de-.20)*13)*math.sin(max(0,de-.20)*46)*1.5 if de>.2 else 0; s2=sa*sa; ds.alpha_composite(A.mex(pinta(1),7*q+80*s2*ux,(7*uy+1.6)*q+80*s2*uy+tr*.3,1-s2)); ds.alpha_composite(A.mex(pinta(2),-15*q*ux-80*s2*ux+tr*ux,-15*q*uy-2.4*q-80*s2*uy+tr*.5,1-s2))
    so=Image.new('RGBA',(w,h)); so.putalpha(ds.getchannel('A').point(lambda v:int(v*.72)).filter(ImageFilter.GaussianBlur(8))); cola(im,so,3,11); im.alpha_composite(ds)
    for p in A.PV:
        g=dc-.10-p['t']*.8
        if 0<g<2.4: x=640-p['v']*g*(1.35-.16*g); A.petala(im,0,x,p['y']+38*g+10*math.sin(g*3+p['f']),p['s'],p['r']+p['w']*g,math.cos(g*4+p['f']),min(1,g/.12)*(1-sa))
    PX=356; ti=1.62; tp=max(0,(t-ti)/(COR-ti)); px=PX+30*math.sin((t-COR)*2.6); wr=lambda q:28*math.sin(q*3.1)+14
    if dc<.045:
        if t>ti: A.petala(im,0,px,24+(fn(PX)-24)*min(1,tp)**1.12,34,wr(t),math.cos((t-COR)*3.7+.35),min(1,(t-ti)/.25))
    else: g=max(0,dc-.10); y0=fn(PX); a=1-np.clip((t-4.3)/.5,0,1); k=min(1,(dc-.045)/.1); A.petala(im,1,PX-15*g-13*math.sin(g*2.4),y0-5*k+17*g*g+10*g,34,wr(COR)+60*g,math.cos(.35+g*2.4),a); A.petala(im,2,PX+17*g+11*math.sin(g*2.1),y0+4*k+26*g*g+20*g,34,wr(COR)-85*g,math.cos(.35-g*2.9),a)
    if 0<=dc<.60:
        hd=np.clip(dc/.075,0,1)*860-110; ta=np.clip((dc-.05)/.34,0,1)*900-160; dd=np.abs((Y-fn(X))/math.hypot(1,uy/ux)); es=2.2*math.exp(-dc*7)+.42; ca=np.clip((hd-X)/24,0,1)*np.clip((X-ta)/150,0,1); z=np.clip(np.exp(-(dd/es)**2)*ca+np.exp(-dd/(9*math.exp(-dc*6)+.8))*ca*.5*math.exp(-dc*7),0,1); im.alpha_composite(Image.fromarray(np.dstack([np.full((h,w),v,'u1') for v in(255,250,238)]+[(z*255).astype('u1')]),'RGBA'))
    if .033<=dc<.115: a=np.asarray(im,'f4').copy(); g=a[...,:3].mean(-1); g=np.where(g>92,255,12); a[...,:3]=g[...,None]; im=Image.fromarray(a.astype('u1'),'RGBA')
    if de>0:
        dr=ImageDraw.Draw(im)
        for x in LS:
            g=de-x['t']
            if 0<g<1.5: cx=x['x']+x['v'][0]*g; cy=fn(x['x'])+x['v'][1]*g+330*g*g; s=x['s']*(1-g/1.9); an=x['r']+x['w']*g; v_=abs(math.cos(an*1.7)); P=[((cx+s*(math.cos(an)*p*v_-math.sin(an)*q))*E,(cy+s*(math.sin(an)*p*v_+math.cos(an)*q))*E) for p,q in((-1,-.5),(.8,-.7),(1.1,.4),(-.6,.7))]; dr.polygon(P,fill=tuple(int(c*(.55+.45*v_)) for c in((250,214,128) if x['o'] else (208,26,32)))+(int(255*min(1,(1.5-g)*2)),))
    return im
if __name__=='__main__':
    if len(sys.argv)>1:
        T=[float(v) for v in sys.argv[1:]]; W2,H2=930,600; n=Image.new('RGB',(W2*2,H2*-(-len(T)//2)),(54,50,60))
        for i,t in enumerate(T): a=quadro(t).resize((W2,H2),Image.LANCZOS); n.paste(a,(i%2*W2,i//2*H2),a)
        n.save('q.jpg',quality=88)
    elif os.environ.get('PAR'):
        os.makedirs('liberdadeb_q',exist_ok=True); p=int(os.environ['PAR']); [quadro(f/FPS).save(f'liberdadeb_q/{f:03d}.png',compress_level=3) for f in range(p,N,2)]
