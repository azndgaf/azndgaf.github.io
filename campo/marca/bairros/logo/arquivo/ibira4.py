# Ibirapuera: cerca viva podada na forma do domo, redoma de vidro, base de concreto com as janelas redondas da Oca, um galho que fugiu
from motor import *
from PIL import ImageChops
B_='/home/claude/letra3/f/node_modules/@fontsource/'
CX0,BA,HW,HT=310,206,276,176
def domo(x,f=0): u=np.clip(np.abs((np.asarray(x,float)-CX0)/(HW-f)),0,1); return (HT-f)*(1-u**2.15)**(1/2.0)   # altura do vidro em x
def letras(fonte,txt='IBIRAPUERA',larg=474,ls=6.5,folga=15):
    L=[];x=0
    for ch in txt: g=M.palavra(fonte,ch,100,0,0)[0]; b=g.bounds; g=AF.scale(AF.translate(g,-b[0],-b[3]),1,100/(b[3]-b[1]),origin=(0,0)); w=b[2]-b[0]; L.append((g,x,w)); x+=w+ls
    k=larg/(x-ls); o=[]
    for g,x0,w in L:
        def f(px,py,z=None): px=np.asarray(px,float); py=np.asarray(py,float); X_=CX0-larg/2+(px+x0)*k; h=domo(X_,0)-folga; return X_,BA-4+py/100*h
        o.append(transform(f,g.segmentize(2.0)).buffer(0))
    return o
def folhas(t,m,qt,sem,prof=(0,0),esc=1.0,tam=2.7,esp=1.6,claro=1.0,L=None):
    """cobre a massa m de folhinha de buxo. a luz vem da forma da moita, nao da folha"""
    g=np.random.default_rng(sem); d=nd.distance_transform_edt(m>.5)/S; h=np.sqrt(np.clip(1-(1-np.clip(d/9,0,1))**2,0,1))*9+ (rui(sem+1,(17,1),(7,.8))-.5)*9*np.clip(d/4,0,1); h=suave(h*S,5); gy,gx=np.gradient(h); n=np.stack([-gx,-gy,np.ones_like(gx)*.9]); n/=np.linalg.norm(n,axis=0); df,_=luz(n,(-.42,-.78,.50)); ca=rui(sem+2,(10,1),(4,.8)); oc=np.clip(d/5,0,1)
    ys,xs=np.nonzero(m>.5); Q=2; im=Image.new('RGBA',(W*Q,H*Q)); dr=ImageDraw.Draw(im)
    for c in range(3):   # fundo escuro, meio, ponta clara
        idx=g.integers(0,len(ys),int(qt*(1.15,1,.62)[c])); px=xs[idx]+g.normal(0,esp*S*(.9,.7,.55)[c],len(idx)); py=ys[idx]+g.normal(0,esp*S*(.9,.7,.55)[c],len(idx)); an=g.uniform(0,2*math.pi,len(idx)); ta=tam*S*g.uniform(.65,1.25,len(idx))*(1.15,1,.85)[c]; iy=np.clip(py.astype(int),0,H-1); ix=np.clip(px.astype(int),0,W-1); lz=df[iy,ix]; cc=ca[iy,ix]; oo=oc[iy,ix]; r=g.random(len(idx))
        for k in range(len(idx)):
            v=(.20+.95*lz[k]**1.25)*(.42,.78,1.12)[c]*(.72+.56*cc[k])*(.90+.20*r[k])*(.72+.28*oo[k])*claro*(L[iy[k],ix[k]] if L is not None else 1)
            a=min(1,max(0,v)); b0=np.array((16,36,22)) if a<.5 else np.array((66,112,42)); b1=np.array((66,112,42)) if a<.5 else np.array((176,204,92)); q=(a*2)%1 if a<1 else 1; col=b0*(1-q)+b1*q
            if r[k]>.988: col=np.array((188,168,70))*(.5+.6*a)
            co,si=math.cos(an[k]),math.sin(an[k]); l,w=ta[k]*Q*.95,ta[k]*Q*.46; X_,Y_=(px[k]+prof[0]*S)*Q,(py[k]+prof[1]*S)*Q; P=[(-l,0),(-l*.35,-w),(l*.35,-w*.85),(l,0),(l*.35,w*.85),(-l*.35,w)]; P=[(X_+a_*co-b_*si,Y_+a_*si+b_*co) for a_,b_ in P]
            dr.polygon(P,fill=tuple(int(z) for z in np.clip(col,0,255))+(255,))
            if c==2 and a>.45: dr.polygon([P[0],P[1],P[2],P[3]],fill=tuple(int(z) for z in np.clip(col*1.16+8,0,255))+(255,))
    im=im.resize((W,H),Image.LANCZOS); A=np.asarray(im,'f4')/255; t.poe(A[...,:3].transpose(2,0,1),A[...,3]); return A[...,3]
def base(t):   # anel de concreto branco, janelas redondas na beirada
    n=120; xs=np.linspace(CX0-HW-18,CX0+HW+18,n); cu=lambda x:7.5*(1-((x-CX0)/(HW+18))**2)
    topo=Polygon([(x,BA-3-2.2*(1-((x-CX0)/(HW+18))**2)) for x in xs]+[(x,BA+5+cu(x)*.55) for x in xs[::-1]]); face=Polygon([(x,BA+4.4+cu(x)*.55) for x in xs]+[(x,BA+27+cu(x)) for x in xs[::-1]]).buffer(-1.2).buffer(1.2)
    mf=ras(face); mt=ras(topo); sombra(t,np.maximum(mf,mt),1.5,7,9,.55); u=(X/S-CX0)/(HW+18); df=np.clip(.98-.50*np.abs(u+.22)**2.4,0,1); man=rui(301,(26,1),(8,.7),(2,.4)); esc=forca(rui(302,(7,1),(2.5,.6),ax=.55,ay=7),.56,.80); c=cor(232,228,216)*(.90+.14*man)*df; yy=np.clip((Y/S-BA-5)/24,0,1); c=c*(1-.20*yy); c=lerp(c,cor(120,116,98)*df,esc*.42*np.clip(1-yy*.6,0,1)); nn=relevo(mf,1.6,extra=rui(303,(1.2,1),(3,.5))*.9); d2,_=luz(nn); t.poe(np.clip(c*(.62+.48*d2),0,1),mf)
    ct=cor(246,242,230)*(.92+.10*man)*(.86+.14*df); t.poe(np.clip(ct,0,1),mt)
    for i in range(15):   # janela redonda: funda, aro, algumas acesas
        a=(i-7)/7.55; x=CX0+(HW+10)*math.sin(a*math.pi/2*.965); k=max(.18,math.cos(a*math.pi/2*.965)); y=BA+16.5+cu(x)*.80; f=lambda r,dx=0,dy=0:ras(AF.scale(Point(x+dx,y+dy).buffer(r),k,1)); t.poe(cor(150,146,134)*np.ones((3,1,1)),f(7.6)); t.poe(cor(250,247,238)*np.ones((3,1,1)),f(7.5,.3,.7)*.9); ace=i in(3,4,8,11); w=f(6.2); g0=np.clip((Y/S-y)/6.2*.5+.5,0,1); t.poe((lerp(cor(255,214,138),cor(214,140,62),g0) if ace else lerp(cor(20,26,32),cor(58,72,82),g0)),w); t.poe(cor(8,8,10)*np.ones((3,1,1)),w*np.clip(1-suave(f(6.2,.5,1.9),2.0*S/2),0,1)*.85)
    return mt
def vidro(t,mg,atras=False):
    xs=np.linspace(CX0-HW,CX0+HW,400); P=Polygon([(x,BA-domo(x)) for x in xs]+[(CX0+HW,BA+.5),(CX0-HW,BA+.5)]); m=ras(P); d=nd.distance_transform_edt(np.pad(m,((0,60),(0,0)),mode='edge')>.5)[:H]/S
    if atras: t.poe(cor(150,186,196)*np.ones((3,1,1)),m*(.10+.22*np.exp(-d/9))); return
    fr=np.exp(-d/2.0)*.50+np.exp(-d/13)*.20; u=(X/S-CX0)/HW; v=(BA-Y/S)/HT; t.poe(cor(222,240,244)*np.ones((3,1,1)),m*fr*(.45+.55*np.clip(.55-u*.5+v*.3,0,1)))
    def arco(f0,a0,a1,l0,l1,seg=120):   # reflexo comprido acompanhando a curva
        th=np.linspace(a0,a1,seg); fx=lambda r,a:(CX0-(HW-r)*np.sign(np.cos(a))*np.abs(np.cos(a))**(.93),BA-(HT-r)*np.sin(a)**(.96)); w=np.sin(np.linspace(0,math.pi,seg))**.6; A=[fx(f0,a) for a in th]; B_=[fx(f0+l0+(l1-l0)*q*0+w[i]*l1,a) for i,(a,q) in enumerate(zip(th,np.linspace(0,1,seg)))]; return ras(Polygon(A+B_[::-1]).buffer(0))
    t.poe(cor(255,255,255)*np.ones((3,1,1)),suave(arco(9,.34,1.22,.5,15),1.2*S)*np.clip(.62-.15*v,0,1)*.60); t.poe(cor(255,255,255)*np.ones((3,1,1)),suave(arco(5,1.40,1.62,.4,4),.5*S)*.55); t.poe(cor(255,246,226)*np.ones((3,1,1)),suave(arco(7,2.30,2.86,.3,6),.9*S)*.38)
    bo=np.clip(m-nd.shift(nd.binary_erosion(m>.5,iterations=int(1.0*S)).astype('f4'),(0,0),order=0),0,1); t.poe(cor(236,248,250)*np.ones((3,1,1)),suave(bo,1.2)*np.clip(.95-.35*np.abs(u+.2),0,1)*.85); return m
def puxador(t):
    y=BA-HT
    for g,c in((AF.scale(Point(CX0,y+.5).buffer(11),1,.26),(168,122,52)),(Polygon([(CX0-3.4,y),(CX0+3.4,y),(CX0+2.4,y-7),(CX0-2.4,y-7)]),(188,140,62)),(Point(CX0,y-12.5).buffer(7.2),(206,158,74))): m=ras(g); sombra(t,m,1,2,2.5,.35); n=relevo(m,7); df,sp=luz(n,esp=26); t.poe(np.clip(cor(*c)*(.28+.95*df)+sp*.75*cor(255,244,210),0,1),m)
def galho(t,L):   # o que nao aceitou a poda: saiu pela trinca do vidro
    x0=438; y0=BA-float(domo(x0)); g=random.Random(5)
    for a in(-2.75,-2.1,-1.55,-.25,.35,.9,1.6,2.5):   # trinca
        P=[(x0,y0+2)]; aa=a
        for k in range(4): aa+=g.uniform(-.32,.32); l=g.uniform(4,9)*(1 if k else .8); P.append((P[-1][0]+l*math.cos(aa),P[-1][1]+l*math.sin(aa)))
        P=[p for p in P if p[1]>BA-float(domo(p[0]))-.3]
        if len(P)>1: q=ras(LineString(P).buffer(.34)); t.poe(cor(20,40,46)*np.ones((3,1,1)),mov(q,.35,.5)*.5); t.poe(cor(244,252,254)*np.ones((3,1,1)),q*.95)
    t.poe(cor(8,18,16)*np.ones((3,1,1)),ras(AF.rotate(AF.scale(Point(x0,y0+1.5).buffer(6),1.25,.8),30))*.85)
    R=[[(424,104),(432,88),(440,72),(452,54),(470,38),(488,30)],[(446,62),(450,48),(448,34),(454,22)],[(462,45),(476,46),(490,54)],[(440,72),(452,70),(462,74)]]; F_=[]
    for i,P in enumerate(R):
        c=LineString(P); nn=40; pts=[c.interpolate(k/nn,normalized=True) for k in range(nn+1)]; w0=(2.3,1.3,1.2,1.0)[i]; br=unary_union([Point(p.x+.5*math.sin(k*.9),p.y+.4*math.cos(k*.7)).buffer(w0*(1-k/nn*.72)) for k,p in enumerate(pts)]); m=ras(br); n=relevo(m,2,extra=rui(330,(1.2,1),(3,.6))*1.5); df,_=luz(n); t.poe(np.clip(cor(112,82,54)*(.3+.95*df),0,1),m)
        for k in range(8 if i==0 else 3,nn+1,2): F_.append((pts[k].x,pts[k].y))
    im=Image.new('RGBA',(W*2,H*2)); dr=ImageDraw.Draw(im); q2=S*2
    for k,(x,y) in enumerate(F_*2):
        a=g.uniform(-3.1,.6); l=g.uniform(6.5,10.5); w=l*.27; x+=g.uniform(-1,1); y+=g.uniform(-1,1); c,s_=math.cos(a),math.sin(a); b=g.uniform(.6,1.1)*(1-.25*(a>-.4)); P=lambda u,v:((x+c*u*l-s_*v*w)*q2,(y+s_*u*l+c*v*w)*q2); cu=[P(u,v*math.sin(math.pi*min(1,u*.96+.02))**.75) for v,us in((-1,np.linspace(0,1,9)),(1,np.linspace(1,0,9))) for u in us]; me=[P(u,-math.sin(math.pi*min(1,u*.96+.02))**.75) for u in np.linspace(0,1,9)]+[P(1,0),P(0,0)]; co=np.array((92,142,48))*b; dr.polygon(cu,fill=tuple(int(z) for z in co*.72)+(255,)); dr.polygon(me,fill=tuple(int(min(255,z)) for z in co*1.28+10)+(255,)); dr.line([P(0,0),P(.96,0)],fill=tuple(int(min(255,z)) for z in co*1.7+20)+(255,),width=3)
    A=np.asarray(im.resize((W,H),Image.LANCZOS),'f4')/255; sombra(t,A[...,3],1,2.5,3,.35); t.poe(A[...,:3].transpose(2,0,1),A[...,3])
def apara(t,sem=7,n=130):   # folhinha cortada caida na beirada
    g=random.Random(sem); im=Image.new('RGBA',(W*2,H*2)); dr=ImageDraw.Draw(im); q2=S*2
    for _ in range(n):
        x=CX0+g.choice((-1,1))*(HW+10-abs(g.gauss(0,46))); y=BA+1+g.uniform(0,5.5); a=g.uniform(0,6.28); l=g.uniform(1.6,3.4); w=l*.4; c,s_=math.cos(a),math.sin(a)*.5; b=g.uniform(.55,1.15); dr.polygon([((x+c*u*l-s_*v*w)*q2,(y+s_*u*l+c*v*w*.7)*q2) for u,v in((-1,0),(-.3,-1),(.4,-.8),(1,0),(.4,.8),(-.3,1))],fill=tuple(int(min(255,z*b)) for z in g.choice(((104,146,56),(74,112,44),(176,170,78))))+(255,))
    A=np.asarray(im.resize((W,H),Image.LANCZOS),'f4')/255; sombra(t,A[...,3],.4,.9,1.2,.4); t.poe(A[...,:3].transpose(2,0,1),A[...,3])
def ibira(fonte='Alfa',qt=15000):
    t=Tela(); G=letras(fonte); m=ras(unary_union(G)); base(t); vidro(t,None,True)
    so=suave(mov(m,5,5),3*S)*.55; t.poe(cor(4,12,8)*np.ones((3,1,1)),so*(Y/S<BA+5)); folhas(t,m,int(qt*.55),40,(2.6,2.6),claro=.36); folhas(t,m,qt,50)
    sol=ras(Polygon([(CX0-HW+14,BA+1),(CX0+HW-14,BA+1),(CX0+HW-16,BA-6),(CX0-HW+16,BA-6)])); folhas(t,sol,3200,60,tam=2.0,claro=.8); vidro(t,m); galho(t,None); apara(t); puxador(t); return t
if __name__=='__main__':
    im=ibira(*(sys.argv[1:2] or ['Alfa'])).img(); im.save('ibira4.png'); w,h=1400,int(1400*260/620); g=np.linspace(0,1,h+100)[:,None,None]; g=np.array([30,36,52])*(1-g)+np.array([112,84,78])*g; n=Image.fromarray(np.broadcast_to(g,(h+100,w,3)).astype('u1').copy()); q=im.resize((w,h),Image.LANCZOS); n.paste(q,(0,50),q); n.save('ibira-domo.jpg',quality=93)
