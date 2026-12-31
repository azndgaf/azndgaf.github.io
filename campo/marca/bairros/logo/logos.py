from motor import *
import re
def grajau():   # latex branco de rolinho, traco reto da quebrada. So a tinta: falha, carrega, escorre
    t=Tela(); a=Image.open('/home/claude/tresd/tinta.png').convert('L'); k=580*S/a.width; a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS); m=np.zeros((H,W),'f4'); q=np.asarray(a,'f4')/255; h=min(H-10,q.shape[0]); m[4:4+h,20*S:20*S+q.shape[1]]=q[:h]; m[int(H*.955):]*=np.linspace(1,0,H-int(H*.955))[:,None]
    ch=suave(m,3*S); sombra(t,m,1.5,3,6,.55); t.poe(cor(12,11,13)*np.ones((3,1,1)),mov(m,1.6,2.2)*.92)
    v=rui(4,(9,1),(3,1),ax=1.2); esc=forca(m*.6+ch*.5,.35,1.0); n=relevo(m,.9,extra=rui(8,(1.4,1),(3,.6))*1.1,forte=.38); df,sp=luz(n,esp=14); c=lerp(cor(188,182,168),cor(252,249,240),esc*.85+v*.25); t.poe(np.clip(c*(.50+.60*df),0,1),m); return t
def bola(t,cx,cy,R,rot=(.5,-.35,.22)):   # capotao de 18 gomos, por conta: face dominante e tres tiras
    x=(X/S-cx)/R; y=(Y/S-cy)/R; r2=x*x+y*y; al=np.clip((1-np.sqrt(r2))*R*S+.5,0,1); z=np.sqrt(np.clip(1-r2,0,1)); a,b,c=rot; v=np.stack([x,y,z]); rx=lambda a:np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); ry=lambda a:np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); rz=lambda a:np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
    u=np.tensordot(rz(c)@ry(b)@rx(a),v,1); ab=np.abs(u); f=ab.argmax(0); mx=ab.max(0); s2=np.sort(ab,0); g=np.full(x.shape,9.,'f4'); g=np.minimum(g,(mx-s2[1])/math.sqrt(2)); tira=np.choose(f,[u[1]/np.maximum(ab[0],1e-3),u[2]/np.maximum(ab[1],1e-3),u[0]/np.maximum(ab[2],1e-3)])*np.pi/4; tira=np.arctan(np.tan(tira*1.0))
    for e in(-.27,.27): g=np.minimum(g,np.abs(tira-e))
    vin=np.exp(-(g/.020)**2); fof=1-np.exp(-g/.05); gr=rui(12,(2.2,1),(5,1)); man=rui(13,(60,1),(22,.7),(9,.4)); hz=(fof*.05+gr*.007)*R*S; gy,gx=np.gradient(hz); n=np.stack([x-gx*.9,y-gy*.9,z]); n/=np.linalg.norm(n,axis=0)+1e-6; df,sp=luz(n,esp=20)
    c=lerp(cor(120,66,28),cor(196,124,62),forca(man,.32,.66)); c=lerp(c,cor(228,186,128),forca(gr*man,.36,.52)*.45); c=c*(1-.78*vin); bor=.35+.65*np.clip(z*1.35,0,1); t.poe(np.clip(c*(.30+.95*df)*bor+sp*.20,0,1),al)
CAM={}
def mooca(so=None,com_bola=True):   # feltro grena de camisa velha, costurado a mao, e o capotao no lugar do O
    t=Tela(); r=random.Random(2); L=[]; x=0; R=43
    for i,ch in enumerate('MOOCA'):
        if i==1: bx=x+R+1; x+=2*R+5; continue
        g=AF.scale(M.palavra('Alfa',ch,112,0,0)[0],.98,1.0,origin=(0,0)); b=g.bounds; L.append(AF.translate(g,x-b[0],0)); x+=b[2]-b[0]+4
    tot=x-4; ox=310-tot/2; by=176; arc=lambda X_,Y_:(X_,by+(Y_)*(1+.30*(1-((X_-310)/(tot/2))**2))-0)
    L=[R5.dobra(AF.translate(g,ox,0),arc) for g in L]; bc=ox+bx; hy=by-46; CAM.update(bc=bc,hy=hy,R=R,cx=[g.centroid.x for g in L],by=by); nada=so=='aro'; L=L if so is None else ([] if nada else [L[so]]); T=unary_union(L); m=ras(T) if L else np.zeros((H,W),'f4'); fel=dil(m,5.2) if L else m; fb=ras(Point(bc,hy).buffer(R+5.4)); fel=np.maximum(fel,fb) if so is None or nada else fel; fel=suave(fel,2); fel=np.clip((fel+(rui(3,(1.6,1),(3,.6))-.5)*.5-.5)*6+.5,0,1)
    sombra(t,fel,2,5,6,.6); t.poe(cor(58,14,24)*np.ones((3,1,1)),corpo(fel,1.6,3.4)); fio=rui(21,(2,1),(1.2,1),ax=2.2,ay=.8); fi2=rui(22,(2,1),(1.2,1),ax=.8,ay=2.4); pel=(fio+fi2)/2
    n=relevo(fel,2.2,extra=pel*5); df,sp=luz(n); t.poe(lerp(cor(206,192,160),cor(246,236,210),forca(pel,.3,.7))*(.50+.60*df),fel)
    m2=np.clip((suave(m,1.6)+(rui(5,(1.6,1))-.5)*.4-.5)*6+.5,0,1); t.poe(cor(40,8,16)*np.ones((3,1,1)),suave(mov(m2,.8,1.5),3)*.65); n=relevo(m2,3.2,extra=pel*6.5); df,sp=luz(n); des=forca(rui(31,(60,1),(20,.8),(6,.5)),.50,.72); c=lerp(cor(112,20,38),cor(152,38,56),forca(pel,.32,.68)); c=lerp(c,cor(176,92,92),des*.42); t.poe(c*(.42+.72*df),m2)
    # ponto a mao: cada um torto do seu jeito
    im=Image.new('L',(W,H)); dr=ImageDraw.Draw(im)
    for g in L:
        for p in ([g] if g.geom_type=='Polygon' else g.geoms):
            q=p.buffer(-3.1)
            for a in ([q] if q.geom_type=='Polygon' else q.geoms):
                for ri in [a.exterior,*a.interiors]:
                    s=0
                    while s<ri.length-2: l=r.uniform(4.2,5.6); A,B=ri.interpolate(s),ri.interpolate(s+l); j=lambda:r.uniform(-.35,.35); dr.line([((A.x+j())*S,(A.y+j())*S),((B.x+j())*S,(B.y+j())*S)],fill=255,width=int(1.25*S)); s+=l+r.uniform(2.4,3.2)
    pt=np.asarray(im,'f4')/255*(m2>.5); t.poe(cor(40,6,14)*np.ones((3,1,1)),suave(mov(pt,.3,.7),1.5)*.8); n=relevo(pt,.7); df,sp=luz(n); t.poe(cor(244,232,204)*(.5+.6*df),pt)
    if com_bola: bola(t,bc,hy,R)
    return t
def tresfios():
    t,v=4.3,2.0; h3=3*t+2*v; H_=61; ln=lambda *p:LineString(p).buffer(t/2,cap_style=2,join_style=2,mitre_limit=9); st=lambda x:unary_union([box(x+k*(t+v),-H_,x+k*(t+v)+t,0) for k in range(3)]); R=H_/2; arc=lambda cx,rr,a0,a1:LineString([(cx+rr*math.cos(math.radians(a)),-R+rr*math.sin(math.radians(a))) for a in range(a0,a1+1,4)]).buffer(t/2,cap_style=2)
    C=unary_union([arc(R,R-t/2,42,318),arc(R,R-t/2-t-v,128,232),arc(R,R-t/2-2*t-2*v,140,220)]); O=unary_union([arc(R,R-t/2,0,360),arc(R,R-t/2-t-v,128,232),arc(R,R-t/2-2*t-2*v,140,220)]); E=unary_union([st(0)]+[box(h3-.5,y,h3+w,y+t) for y,w in((-H_,21),(-H_*.64,16),(-t,23))]); N=unary_union([st(0),ln((h3-1,-H_+1),(h3+27,-1)),box(h3+25,-H_,h3+25+t,0)]); T=unary_union([box(0,-H_,46,-H_+t),st(23-h3/2)]); Rr=unary_union([st(0),box(h3-.5,-H_,h3+10,-H_+t),box(h3-.5,-H_*.46-t,h3+10,-H_*.46),LineString([(h3+10+9.6*math.cos(math.radians(a)),-H_*.73+(H_*.27-t/2)*math.sin(math.radians(a))) for a in range(-90,91,6)]).buffer(t/2,cap_style=2),ln((h3+4,-H_*.47),(h3+20,0))])
    x=0; L=[]
    for g,k in((C,6),(E,8),(N,8),(T,8),(Rr,5),(O,0)): b=g.bounds; L.append(AF.translate(g,x-b[0],0)); x+=b[2]-b[0]+k
    return L,x
def centro():   # letra de portaria: latao de 1950 virando zinabre, escorrido de chuva, e a pomba dona do pedaco
    t=Tela(); L,x=tresfios(); k=520/x; L=[AF.translate(AF.scale(g,k,k*1.02,origin=(0,0)),310-260,196) for g in L]; r=random.Random(9); L[4]=AF.rotate(L[4],3.2,origin=(L[4].bounds[0],L[4].bounds[1])); L[4]=AF.translate(L[4],0,2.4); T=unary_union(L); m=ras(T)
    sombra(t,m,2.5,6,5,.6); t.poe(cor(38,24,8)*np.ones((3,1,1)),dil(corpo(m,2.0,4.4),1.0)); esc=rui(6,(3,1),(1.5,.8),ax=.7,ay=5); n=relevo(m,2.6,extra=esc*.8); df,sp=luz(n,esp=30); gr=(Y/S-120)/76
    c=lerp(cor(255,222,132),cor(168,112,34),np.clip(gr,0,1)); c=c*(.80+.28*esc); z=forca(rui(41,(70,1),(26,.8),(9,.5),(3,.3))+np.clip((Y/S-168)/60,-.12,.10),.53,.63); esco=forca(rui(42,(10,1),(5,.7),ax=1,ay=16)*1.0+z*.18,.63,.80); zi=np.clip(z*.85+esco*.75,0,1); cz=lerp(cor(62,122,108),cor(142,196,176),rui(43,(6,1),(2,1))); esc2=forca(rui(44,(30,1),(8,.8),(3,.5)),.62,.72); c=lerp(c,cz,zi*.88); c=lerp(c,cor(70,44,22),esc2*.55); t.poe(np.clip(c*(.46+.86*df)+sp[None]*cor(255,240,190)*(1-zi*.8)*.85,0,1),m)
    b=L[3].bounds; px,py=(b[0]+b[2])/2+8,b[1]
    po=cairo(f'<g transform="translate({px} {py}) scale(1.55)"><path d="M-4 0V-6M2 0V-6M-7 0h5M-1 0h5" stroke="#a8433a" stroke-width="1.4" fill="none"/><path d="M-30 -5C-24 -8 -19 -10 -15 -14C-10 -21 0 -23 7 -22C9 -27 11 -32 16 -33C21 -33.500 24 -30 24 -27L29 -25L24 -23.500C24 -17 21 -11 14 -7C8 -4 -2 -4 -10 -6C-16 -4 -24 -3 -30 -5Z" fill="#7f8b97"/></g>'); pm=po[...,3]; n=relevo(pm,5.5,extra=rui(61,(5,1),(2,1),ax=2.4,ay=.9)*3.2); df,sp=luz(n); yy=(Y/S-py)/1.55; xx=(X/S-px)/1.55; cab=forca(xx-(yy+22)*-.2,8,12); irid=forca(cab*(1-np.abs(yy+20)/8),0,.7); c=po[...,:3].transpose(2,0,1); corp=yy<-5.6; c=np.where(corp,lerp(cor(150,158,168),cor(78,88,102),cab),c); c=np.where(corp,lerp(c,lerp(cor(60,120,96),cor(122,74,130),rui(62,(9,1))),irid*.85),c); fx=corp&(np.abs((xx+9)*.9-(yy+13)*.55-0)<1.5)&(yy>-18)&(yy<-8)|corp&(np.abs((xx+3)*.9-(yy+13)*.55)<1.5)&(yy>-19)&(yy<-8); c=np.where(fx,cor(38,42,50),c); olho=((xx-17.5)**2+(yy+28.5)**2)<1.7; c=np.where(olho,cor(226,120,30),c); c=np.where(((xx-17.7)**2+(yy+28.4)**2)<.55,cor(14,12,12),c); bic=corp&(xx>24)&(yy>-27.5); c=np.where(bic,cor(48,46,48),c); sombra(t,pm*(yy>-22),1,2,3,.35); t.poe(np.clip(c*(.42+.72*df),0,1),pm)
    # a assinatura dela
    co=ras(unary_union([Polygon([(px-41+a,py+b_) for a,b_ in((-3,-1),(5,-2),(8,2),(6,7),(5.4,19),(6.4,25),(4,28),(2.4,24),(2.8,12),(-1,8),(-2.6,15),(-4,14),(-4,5))]).buffer(1.4).buffer(-.4)])); n=relevo(co,1.8); df,sp=luz(n); t.poe(cor(240,240,230)*(.6+.45*df)+sp*.2,co*.97); return t
def laca(t,g,larg=3.2,c1=(214,26,28),c2=(120,8,14),fio=True):   # ferro pintado de vermelho, com uso
    m=ras(g); sombra(t,m,2,4,4,.45); t.poe(cor(36,5,7)*np.ones((3,1,1)),dil(corpo(m,1.2,2.4),.8)); n=relevo(m,larg,extra=rui(74,(7,1),(2.5,.6))*.5); df,sp=luz(n,esp=34); yy=np.clip((Y/S-30)/190,0,1); d=forca(rui(75,(14,1),(5,.8),(2,.5)),.64,.72); c=lerp(cor(*c1),cor(*c2),yy*.55); c=lerp(c,cor(74,40,32),d*.7); t.poe(np.clip(c*(.42+.80*df)+sp*.55,0,1),m)
GL=[(-34,64,14.5),(0,86,16),(34,64,14.5)]   # as tres bolas de cada poste
def poste(cx):   # poste da Liberdade, forma simplificada nossa
    t=Tela(); tb=lambda p,w:LineString(p).buffer(w/2,cap_style=1,join_style=1); arcoL=lambda v:[(cx+v*34*math.sin(a),36+12*(1-0)*0-10*math.sin(a*2)+ (a/ (math.pi/2))**3*9) for a in np.linspace(0,math.pi/2,26)]
    g=[tb([(cx,40),(cx,214)],6.4),tb(arcoL(1),5),tb(arcoL(-1),5),Point(cx,31).buffer(5.4),Polygon([(cx-2.4,28),(cx,14),(cx+2.4,28)]),Polygon([(cx-9,221),(cx-6,205),(cx+6,205),(cx+9,221)]),box(cx-12,219,cx+12,225)]
    laca(t,unary_union(g)); an=unary_union([box(cx-5.4,y,cx+5.4,y+3.2) for y in(112,118,198)]); m=ras(an); n=relevo(m,1.6); df,sp=luz(n); t.poe(np.clip(lerp(cor(140,88,28),cor(250,214,128),df)+sp*.4,0,1),m); return t
def globo(R=16,luz_=1.0):   # bola de vidro leitoso com a tampinha vermelha; centro no gancho
    t=Tela(); cx,cy=310,130; x=(X/S-cx)/R; y=(Y/S-cy)/R; r=np.sqrt(x*x+y*y); al=np.clip((1-r)*R*S+.5,0,1); z=np.sqrt(np.clip(1-r*r,0,1)); df,sp=luz(np.stack([x,y,z]),esp=40); su=rui(77,(8,1),(3,.6))
    ap=lerp(cor(150,144,132),cor(232,228,216),df)*(.90+.14*su); ac=lerp(cor(255,170,72),cor(255,250,228),np.clip(z**.8*1.12-.06,0,1)); c=lerp(ap,ac,luz_); t.poe(cor(40,20,14)*np.ones((3,1,1)),np.clip((1.05-r)*R*S+.5,0,1)); t.poe(np.clip(c+sp*.35,0,1),al)
    laca(t,unary_union([box(cx-6.2,cy-R-4.5,cx+6.2,cy-R+2.2).buffer(.8),box(cx-1.2,cy-R-9,cx+1.2,cy-R-3)]),1.8); return t
def tira(sem,c):   # tanzaku: papel de pedido, com a mao de quem escreveu (rabisco, nao é texto)
    t=Tela(); r=random.Random(sem); cx,y0=310,100; p=Polygon([(cx-5.5,y0+7),(cx+5.5,y0+7)]+[(cx+5.5+.5*math.sin(k*.9+sem),y0+7+k*4) for k in range(1,9)]+[(cx-5.5+.5*math.sin(k*.9+sem),y0+7+k*4) for k in range(8,0,-1)]); m=ras(p); fi=ras(LineString([(cx,y0),(cx,y0+9)]).buffer(.45)); sombra(t,m,1.5,3,3,.4); t.poe(cor(236,228,206)*np.ones((3,1,1)),fi); fb=rui(78+sem,(3,1),(1.2,.7),ax=2,ay=.7); on=np.sin((Y/S-y0)*.22+sem)*.5+.5; t.poe(np.clip(cor(*c)*(.80+.14*fb+.16*on),0,1),m)
    q=unary_union([LineString([(cx+r.uniform(-3,3),y0+13+k*5.2),(cx+r.uniform(-3,3),y0+13+k*5.2+r.uniform(-1.5,3))]).buffer(r.uniform(.4,.8)) for k in range(5) for _ in range(2)]); t.poe(cor(26,20,24)*np.ones((3,1,1)),ras(q)*m*.85); return t
def yakissoba():   # caixinha da feira: macarrao, brocolis, cenoura e o hashi. centro 310, base 200
    t=Tela(); r=random.Random(6); cx,b=310,200; cai=Polygon([(cx-31,b-44),(cx+31,b-44),(cx+23,b),(cx-23,b)])
    for k,(a,l) in enumerate(((-.50,62),(-.36,64))):   # hashi
        x0,y0=cx+9+k*7,b-44; g=Polygon([(x0-1.6,y0+8),(x0+1.6,y0+8),(x0-math.sin(a)*l+2.3,y0-math.cos(a)*l),(x0-math.sin(a)*l-2.3,y0-math.cos(a)*l)]); m=ras(g); sombra(t,m,2,3,3,.4); n=relevo(m,1.8); df,sp=luz(n); v=rui(85,(2,1),(1,.6),ax=.7,ay=9); t.poe(np.clip(lerp(cor(168,96,44),cor(220,156,88),v)*(.5+.7*df)+sp*.25,0,1),m); mm=m*(Y/S<y0-l*.55); t.poe(np.clip(cor(176,20,26)*(.5+.7*df)+sp*.4,0,1),mm)
    dom=np.where(Y/S<b-41,np.clip(((X/S-cx)/31)**2+((Y/S-(b-41))/30)**2<1.0,0,1),(np.abs(X/S-cx)<30)&(Y/S<b-30)).astype('f4')
    for k in range(150):   # fio por fio: laco comprido e mole, os de cima por ultimo
        q=k/150; x=cx+r.gauss(0,13)*(1-.35*q); y=b-40-q*23+r.uniform(-3,3); w=r.uniform(13,27); fr=r.uniform(.8,1.7); fa=r.uniform(0,6.3); h=r.uniform(3,8); an=r.uniform(-.5,.5); P=[]
        for u in np.linspace(0,1,34): px=(u-.5)*2*w; py=h*math.sin(u*math.pi*fr*1.3+fa)+abs(u-.5)**2*20; P.append((x+px*math.cos(an)-py*math.sin(an),y+px*math.sin(an)*.7+py))
        g=LineString(P).buffer(1.22); x0,x1=int((cx-46)*S),int((cx+46)*S); sl=(slice(int((b-92)*S),int((b-16)*S)),slice(x0,x1)); m=(ras(g)*dom)[sl]; d=nd.distance_transform_edt(m>.4)/(1.22*S); gy,gx=np.gradient(nd.gaussian_filter(np.sqrt(np.clip(d,0,1)),1)); lz=np.clip(.66-gy*2.6-gx*1.2,0,1.2); base=np.array(r.choice(([238,190,104],[226,170,84],[206,140,62],[244,204,126]))); c=(base[:,None,None]/255*(.42+.62*lz)+np.clip(lz-.98,0,1)*.9)*(.60+.40*q); so_=nd.shift(m,(1.1*S,.3*S),order=0)*.42; 
        for cc,aa in((np.zeros((3,)+m.shape),so_),(c,m)): na=aa+t.a[sl]*(1-aa); t.c[(slice(None),)+sl]=np.where(na>1e-4,(cc*aa+t.c[(slice(None),)+sl]*t.a[sl]*(1-aa))/np.maximum(na,1e-4),0); t.a[sl]=na
        if k in(70,92,108,124,134,142):
            X0,Y0=x,y-1; ver=k in(70,108,134); g=unary_union([Point(X0+r.uniform(-4.5,4.5),Y0-r.uniform(-1,4.5)).buffer(r.uniform(1.8,3.0)) for _ in range(11)]) if ver else AF.rotate(AF.scale(Point(X0,Y0).buffer(5),1,.62),r.uniform(-40,40)); m=ras(g); n=relevo(m,2.4,extra=rui(86,(1.3,1),(.7,.5))*(4 if ver else .8)); df,sp=luz(n); sombra(t,m,1,2,2,.4); t.poe(np.clip((cor(74,134,48) if ver else cor(238,112,24))*(.34+.86*df)+sp*(.12 if ver else .45),0,1),m)
    m=ras(cai); sombra(t,m,2,4,4,.5); t.poe(cor(60,16,14)*np.ones((3,1,1)),dil(m,.9)); n=relevo(m,2.0,extra=rui(87,(1.5,1))*.6); df,sp=luz(n); fx=(X/S-cx)/27; t.poe(np.clip(cor(246,238,222)*(.55+.55*df)*(1-.16*np.clip(fx,0,1)),0,1),m); f1=ras(Polygon([(cx-31,b-44),(cx+31,b-44),(cx+29.8,b-37),(cx-29.8,b-37)])); t.poe(cor(198,28,30)*(.55+.55*df),f1)
    fl=unary_union([AF.rotate(AF.translate(AF.scale(Point(0,0).buffer(5.2),.72,1),cx,b-25.6),72*k,origin=(cx,b-19)) for k in range(5)]); t.poe(cor(206,34,40)*(.6+.5*df),ras(fl)); t.poe(cor(246,226,190)*np.ones((3,1,1)),ras(Point(cx,b-19).buffer(2.2))); go=forca(rui(88,(12,1),(5,.7)),.74,.78); t.poe(cor(140,84,30)*np.ones((3,1,1)),go*m*.30); return t
def liberdade(so=None):   # laca vermelha com fio de ouro, e UM corte
    t=Tela(); L=[]; x=0
    for ch,k in zip('LIBERDADE',(3,5,4,4,3,2,2,4,0)): g=R5.mincho(ch); b=g.bounds; L.append(AF.translate(g,x-b[0],0)); x+=b[2]-b[0]+k
    k=412/x; T=unary_union([AF.translate(AF.scale(g,k,k*1.34,origin=(0,0)),104,189) for g in L]); b=T.bounds; ang=-.235; cy=(b[1]+b[3])/2; f=lambda x_:cy+(x_-310)*ang; ci=Polygon([(-50,-200),(700,-200),(700,f(700)),(-50,f(-50))]); bx_=Polygon([(-50,f(-50)),(700,f(700)),(700,500),(-50,500)]); u=(1,ang); nn=math.hypot(*u); cima=AF.translate(T.intersection(ci),-12*u[0]/nn-.4,-12*u[1]/nn-2); baixo=AF.translate(T.intersection(bx_),6,6*ang+1.4)
    CAM.update(f=f,ang=ang,u=(u[0]/nn,u[1]/nn),b=b); LL={None:(baixo,cima),'inteiro':(T,),'baixo':(T.intersection(bx_),),'cima':(T.intersection(ci),)}[so]
    for g in LL:
        m=ras(g); sombra(t,m,2,5,4,.55); t.poe(cor(34,4,6)*np.ones((3,1,1)),dil(corpo(m,1.6,3.8),1.0)); n=relevo(dil(m,1.3),1.3); df,sp=luz(n,esp=18); t.poe(np.clip(lerp(cor(150,96,30),cor(248,212,126),df)+sp*.35,0,1),dil(m,1.3)); mi=ras(g.buffer(-.7)); n=relevo(mi,5.2,.9,extra=rui(71,(26,1),(12,.5))*3); df,sp=luz(n,esp=60); fis=np.abs(rui(72,(34,1),(12,.6),(5,.3))-.5); cr=np.exp(-(fis/.0045)**2)*forca(rui(73,(80,1)),.52,.62); c=lerp(cor(196,18,24),cor(112,4,12),np.clip((Y/S-b[1])/(b[3]-b[1]),0,1)); c=lerp(c,cor(236,196,110),cr*.85); jan=forca(np.sin((Y/S-b[1])/(b[3]-b[1])*3.0+X/S*.012),.90,.99)*.16; t.poe(np.clip(c*(.45+.75*df)+sp*.72+jan,0,1),mi)
    if so: return t
    fi=np.exp(-(((Y/S)-(f(X/S)-.4))/.55)**2)*np.exp(-((X/S-310)/215)**6); t.poe(cor(255,250,236)*np.ones((3,1,1)),fi*.95); return t
def ipiranga():   # bronze de monumento, letra em arco, e ele la em cima com a espada
    t=Tela(); L=M.palavra('Yeseva','IPIRANGA',92,310,0,2); T=unary_union(L); b=T.bounds; k=548/(b[2]-b[0]); T=AF.scale(T,k,k*1.0,origin=(310,0)); T=R5.dobra(T,lambda x_,y_:(x_,226+y_*(1.0+.0*0)-26*(1-((x_-310)/274)**2)*1.0)); m=ras(T)
    s=R7.ipiranga(); i=s.index('<g class="rab">'); j=s.index('<g class="glt"'); g=s[i:j]; pen=re.search(r'<path d="M-3 -113[^>]*/>',g)[0]; s=s.replace(pen,''); g=g.replace(pen,''); ch=re.search(r'<path d="M-10 -106Q[^>]*/>',g)[0]; nv='<path d="M-12 -104Q-9 -113 1 -112.500Q11 -113 14 -104Q8 -108 1 -107.500Q-6 -108 -12 -104Z" fill="#1a1613"/>'; s=s.replace(ch,nv); g=g.replace(ch,nv); j=s.index('<g class="glt"'); g=re.sub(r'fill="url\([^)]*\)"','fill="#000"',g); g=re.sub(r'(fill|stroke)="#[0-9a-fA-F]+"',r'\1="#000"',g); top=226-26-T.bounds[3]*0-(-1)*0; yt=min(p[1] for p in np.array(unary_union([q for q in ([T] if T.geom_type=='Polygon' else T.geoms)]).intersection(box(250,0,370,400)).envelope.exterior.coords)); est=cairo(f'<g transform="translate(306 {yt-3:.1f}) scale(.80)">{g}</g>')[...,3]; ba=ras(Polygon([(262,yt+1),(268,yt-5),(352,yt-5),(358,yt+1)])); est=np.maximum(est,ba); sem=np.maximum(m,est)
    sombra(t,sem,2.5,6,5,.6); t.poe(cor(26,16,8)*np.ones((3,1,1)),dil(corpo(sem,1.8,4.2),1.2))
    def bronze(m,l,e): n=relevo(m,l,extra=rui(81,(5,1),(2,1))*.45+e); df,sp=luz(n,esp=22); p=forca(rui(82,(48,1),(18,.8),(6,.5)),.52,.66); esc=forca(rui(83,(9,1),(4,.8),ay=14),.60,.76); c=lerp(cor(255,208,122),cor(158,92,38),np.clip((Y/S-60)/170,0,1)); c=lerp(c,cor(96,144,122),np.clip(p*.30+esc*.35,0,.55)); t.poe(np.clip(c*(.36+.92*df)+sp[None]*cor(255,232,180)*.80,0,1),m)
    bronze(m,5.2,0); co=cairo(f'<g transform="translate(306 {yt-3:.1f}) scale(.80)">'+re.sub(r'fill="url\(#ip_h\)"','fill="#777"',re.sub(r'fill="url\(#ip_e\)"','fill="#fff"',s[i:j]))+'</g>'); lu=co[...,:3].mean(-1)*co[...,3]; bronze(est,2.6,suave(lu,2.6)*4.5); return t
def santoamaro():   # o letreiro do onibus: caixa preta, ponto de ambar, uma coluna morta
    import bairros_f57 as B; t=Tela(); cols=B.cols; nc=len(cols)+4; p=8.35; x0=310-nc*p/2; y0=92; bx=box(x0-9,y0-15,x0+nc*p+9,y0+7*p+15).buffer(5); m=ras(bx); sombra(t,m,2,6,6,.6); t.poe(cor(20,21,23)*np.ones((3,1,1)),corpo(m,1.2,4)); n=relevo(m,3.2,extra=rui(91,(2,1))*1.2); df,sp=luz(n); t.poe(cor(58,60,64)*(.4+.8*df)+sp*.12,m); vi=ras(bx.buffer(-6)); t.poe(cor(8,8,9)*np.ones((3,1,1)),vi)
    ac=np.zeros((H,W),'f4'); ap=np.zeros((H,W),'f4'); r=random.Random(5)
    for i in range(nc):
        for j in range(7):
            cx,cy=x0+(i+.5)*p,y0+(j+.5)*p; on=2<=i<nc-2 and cols[i-2][j] and i!=nc-12; a,b_=int((cx-5)*S),int((cy-5)*S); sl=(slice(b_,b_+10*S),slice(a,a+10*S)); d=np.hypot(X[sl]/S-cx,Y[sl]/S-cy); v=np.clip((3.15-d)*S/1.5,0,1)*(r.uniform(.72,1) if on else 1); (ac if on else ap)[sl]=np.maximum((ac if on else ap)[sl],v)
    t.poe(cor(40,34,26)*np.ones((3,1,1)),ap); gl=suave(ac,9*S/4)*1.0+suave(ac,26*S/4)*.9; t.poe(cor(255,120,10)*np.ones((3,1,1)),np.clip(gl,0,1)*.55); t.poe(lerp(cor(255,146,18),cor(255,232,150),suave(ac,2.4)**2),ac); re_=ras(Polygon([(x0-9,y0-15),(x0+190,y0-15),(x0+120,y0+7*p+15),(x0-9,y0+7*p+15)])); t.poe(cor(255,255,255)*np.ones((3,1,1)),re_*vi*.05); ris=forca(rui(95,(3,1),(1.4,1),ax=26,ay=.8),.70,.82); t.poe(cor(200,200,200)*np.ones((3,1,1)),ris*vi*.10); return t
if __name__=='__main__':
    N=sys.argv[1:] or ['grajau','mooca','centro','liberdade','ipiranga','santoamaro']; w,h=930,390; f=Image.new('RGB',(2*w,-(-len(N)//2)*h)); px=f.load()
    g=np.linspace(0,1,f.height)[:,None,None]; g=np.array([34,42,58])*(1-g)+np.array([176,120,92])*g; f=Image.fromarray(np.broadcast_to(g,(f.height,f.width,3)).astype('u1').copy())
    for i,k in enumerate(N): im=globals()[k]().img(); im.save(k+'.png'); im=im.resize((w,h),Image.LANCZOS); f.paste(im,(i%2*w,i//2*h),im); print(k,flush=True)
    f.save('folha.jpg',quality=92)

# --- Liberdade: o poste como é na rua (foto do Victor so de referencia): curva que se debruca, tabua de ponta virada, tres lanternas em gota
LX=(103,149,195); LY=42   # ganchos do poste da esquerda
def esp(x,v): return x if v<0 else 620-x
def portal(v):
    t=Tela(); q=lambda P:[(esp(a,v),b) for a,b in P]; bz=lambda a,b,c,d,n=40:[tuple((1-u)**3*a[i]+3*(1-u)**2*u*b[i]+3*(1-u)*u*u*c[i]+u**3*d[i] for i in(0,1)) for u in np.linspace(0,1,n)]
    cur=bz((34,236),(50,160),(44,96),(56,56))+bz((56,56),(60,38),(68,31),(84,28),18)
    pos=unary_union([LineString(q(cur)).buffer(3.7,cap_style=2),Polygon(q([(26,243),(29,229),(40,229),(43,243)])).buffer(.8),box(*sorted((esp(22,v),esp(47,v)))[:1],242,sorted((esp(22,v),esp(47,v)))[1],247)]); laca(t,pos,3.4)
    n=30; cima=[(78+(142)*k/n, 23.5-6.5*abs(2*k/n-1)**2.6+1.2*math.sin(k/n*9)) for k in range(n+1)]; bai=[(80+138*k/n, 38.5-3.6*abs(2*k/n-1)**2.6) for k in range(n,-1,-1)]; tab=Polygon(q(cima+bai)).buffer(0); m=ras(tab); sombra(t,m,2,5,5,.5); t.poe(cor(44,6,8)*np.ones((3,1,1)),dil(corpo(m,1.4,3.2),.8)); ve=rui(101,(2.2,1),(1,.6),ax=16,ay=.8); nr=relevo(m,2.0,extra=ve*1.5); d_,sp=luz(nr,esp=30); des=forca(rui(102,(26,1),(8,.8),(3,.5),ax=2.4),.60,.68); c=lerp(cor(226,34,26),cor(176,16,18),np.clip((Y/S-18)/22,0,1))*(.86+.24*ve); c=lerp(c,cor(120,74,48)*(.7+.5*ve),des*.75); t.poe(np.clip(c*(.42+.76*d_)+sp*.28,0,1),m)
    for x in LX: g=ras(box(esp(x,v)-1.1,37,esp(x,v)+1.1,LY+2)); t.poe(cor(24,20,20)*np.ones((3,1,1)),g)
    return t
def lanterna(on=1.0):   # gota de vidro leitoso, armacao vermelha dos lados, tampa preta. gancho em (310,60)
    t=Tela(); cx,y0=310,60; H0=37; larg=lambda u:17.6*(np.sin(np.pi*np.clip(u*.80+.135,0,1))**.62)*(1-.30*np.clip(u-.42,0,1)**1.25/.50)
    us=np.linspace(0,1,50); P=[(cx-larg(u),y0+5+u*H0) for u in us]+[(cx+larg(u),y0+5+u*H0) for u in us[::-1]]; co=Polygon(P); m=ras(co); arm=ras(co.buffer(1.5)); mi=ras(co.buffer(-.4)); t.poe(cor(40,8,8)*np.ones((3,1,1)),ras(co.buffer(2.3))); n=relevo(arm,1.6); df,sp=luz(n); t.poe(np.clip(cor(206,28,26)*(.45+.75*df)+sp*.3,0,1),arm)
    u=np.clip((Y/S-y0-5)/H0,0,1); w=np.maximum(larg(u),1); x=(X/S-cx)/w; z=np.sqrt(np.clip(1-x*x,0,1)); yy=(u-.42)*1.1; df,sp=luz(np.stack([x*.95,yy*.9,z+.15])/np.sqrt((x*.95)**2+(yy*.9)**2+(z+.15)**2),esp=36); su=rui(103,(9,1),(3,.6)); ap=lerp(cor(132,128,122),cor(236,234,228),df)*(.92+.12*su); br=np.clip(z*(1-.9*(u-.45)**2)*1.10-.06,0,1); ac=lerp(cor(255,150,62),cor(255,248,222),br**.9); c=lerp(ap,ac,on); nerv=np.zeros_like(x)
    for k in(-.62,0,.62): nerv=np.maximum(nerv,np.exp(-((x-k)*w/.55)**2))
    c=c*(1-.13*nerv); t.poe(np.clip(c+sp*.34*(1-.5*on),0,1),mi)
    for a,b,l,c0 in((y0+1,y0+6.4,8.6,(34,30,32)),(y0+3+H0,y0+7.4+H0,8.4,(196,24,24))): g=ras(box(cx-l,a,cx+l,b).buffer(.9)); n=relevo(g,1.8); df,sp=luz(n); t.poe(cor(20,8,8)*np.ones((3,1,1)),dil(g,.6)); t.poe(np.clip(cor(*c0)*(.45+.8*df)+sp*.4,0,1),g)
    t.poe(cor(24,20,20)*np.ones((3,1,1)),ras(box(cx-1,y0-3,cx+1,y0+2))); return t

def tigela(sem=6,N=400,so=None):   # yakissoba grande, para ficar atras do nome: tigela de laca, monte de macarrao, legumes, hashi. centro 310, base 236
    t=Tela(); r=random.Random(sem); cx,by_=310,176; RX,RT,RB=138,80,19   # meia largura, altura do monte, beira da frente
    def rec_(g,mg=6): b=g.bounds; return (slice(max(0,int((b[1]-mg)*S)),min(H,int((b[3]+mg)*S))),slice(max(0,int((b[0]-mg)*S)),min(W,int((b[2]+mg)*S))))
    def local(g,sl):   # rasteriza so o pedaco
        hh,ww=sl[0].stop-sl[0].start,sl[1].stop-sl[1].start; im=Image.new('L',(ww*2,hh*2)); d=ImageDraw.Draw(im)
        for p in ([g] if g.geom_type=='Polygon' else g.geoms): d.polygon([(x*S*2-sl[1].start*2,y*S*2-sl[0].start*2) for x,y in p.exterior.coords],fill=255)
        return np.asarray(im.resize((ww,hh),Image.LANCZOS),'f4')/255
    def poe(sl,c,a): ta=t.a[sl]; tc=t.c[(slice(None),)+sl]; na=a+ta*(1-a); t.c[(slice(None),)+sl]=np.where(na>1e-4,(c*a+tc*ta*(1-a))/np.maximum(na,1e-4),tc); t.a[sl]=na
    # fundo da tigela
    an=[(cx+(RX+9)*math.cos(a),by_+(RB+4)*math.sin(a)) for a in np.linspace(0,2*math.pi,90)]; laca(t,Polygon(an),3,(150,18,20),(70,6,10))
    if so=='tras': return t
    if so=='monte': t=Tela()
    if so=='frente': t=Tela(); N=0
    dom=((((X/S-cx)/RX)**2+((Y/S-by_)/RT)**2<1)&(Y/S<=by_)|(((X/S-cx)/RX)**2+((Y/S-by_)/RB)**2<1)&(Y/S>by_)).astype('f4'); dom=np.clip(suave(dom,2.5)*2-.5,0,1); sl=(slice(int((by_-RT-4)*S),int((by_+RB+4)*S)),slice(int((cx-RX-4)*S),int((cx+RX+4)*S))); dom[:int((by_-RT*.93)*S)]=0; poe(sl,cor(120,68,26)*np.ones((3,1,1)),dom[sl]*(Y[sl]/S>by_-RT*.72)*(so!='frente'))
    itens={int(N*q):tp for q,tp in((.70,'b'),(.73,'k'),(.76,'c'),(.79,'n'),(.82,'c'),(.85,'k'),(.87,'b'),(.89,'c'),(.91,'n'),(.93,'k'),(.95,'b'),(.965,'c'),(.98,'k'))}; pos=[(-104,-18),(-62,-20),(-24,-14),(26,-18),(66,-14),(106,-18),(92,-40),(-88,-42),(44,-38),(-8,-42),(-48,-58),(-26,-34),(70,-54)]; ni=0
    for k in range(N):
        q=k/N; a=r.uniform(0,2*math.pi); ra=math.sqrt(r.random()); x=cx+math.cos(a)*ra*RX*(1-.42*q); y=by_-(.06+.86*q)*RT*math.sqrt(max(0,1-((x-cx)/RX)**2))+r.uniform(-7,9)*(1-.5*q); w=r.uniform(24,54); fr=r.uniform(.7,1.6); fa=r.uniform(0,6.3); h_=r.uniform(5,13); an_=r.uniform(-.45,.45)+(x-cx)/RX*.35; P=[]
        for u in np.linspace(0,1,44): px=(u-.5)*2*w; py=h_*math.sin(u*math.pi*fr*1.3+fa)+abs(u-.5)**2*34; P.append((x+px*math.cos(an_)-py*math.sin(an_),y+px*math.sin(an_)*.6+py))
        g=LineString(P).buffer(2.25); s_=rec_(g); m=local(g,s_)*dom[s_]
        if m.max()<.1: continue
        d=nd.distance_transform_edt(m>.4)/(2.25*S); hh=nd.gaussian_filter(np.clip(d,0,1)**.7,2.4)*2.0; gy,gx=np.gradient(hh); lz=np.clip(.66-gy*2.3-gx*1.0,.1,1.05); base=np.array(r.choice(([242,178,88],[232,160,70],[220,142,56],[246,192,106],[206,124,46])),'f4'); mo=rui_l(m.shape,k); mlh=forca(rui_l(m.shape,k+999),.55,.8); c=base[:,None,None]/255*np.stack([.60+.46*lz,.50+.54*lz,.36+.60*lz])*(.84+.24*mo)*(1-.20*mlh)*(.66+.34*q)+(np.clip(lz-.86,0,1)*mo*1.1)[None]*np.array([1,.90,.66])[:,None,None]
        poe(s_,np.zeros((3,1,1),'f4'),nd.gaussian_filter(nd.shift(m,(2.2*S,.6*S),order=0),2)*.40*dom[s_]); poe(s_,np.clip(c,0,1),m)
        if k in itens and ni<len(pos):
            tp=itens[k]; ES=1.45; X0,Y0=cx+pos[ni][0],by_+pos[ni][1]; ni+=1
            if tp=='b': tr=Polygon([(X0-2.6,Y0),(X0+2.6,Y0),(X0+4,Y0+12),(X0-4,Y0+12)]); m=ras(tr); n=relevo(m,3); df,sp=luz(n); sombra(t,m,1.5,3,3,.4); t.poe(cor(150,184,96)*(.4+.8*df),m); g=unary_union([Point(X0+r.gauss(0,7.4),Y0-3-abs(r.gauss(0,6))).buffer(r.uniform(3.6,6.6)) for _ in range(24)]); m=ras(g); n=relevo(m,4,extra=rui(86+ni,(1.5,1),(.7,.7))*8); df,sp=luz(n,esp=12); c=lerp(cor(34,84,30),cor(96,158,58),rui(120+ni,(2,1),(.8,.8)))*(.34+.92*df)+sp*.10
            elif tp=='c': g=AF.rotate(AF.scale(Point(X0,Y0).buffer(12),1,.58),r.uniform(-35,35)); m=ras(g); n=relevo(m,1.8,extra=rui(140+ni,(3,1))*1.2); df,sp=luz(n); an2=np.hypot(X/S-X0,(Y/S-Y0)*1.5); c=lerp(cor(250,150,48),cor(226,92,16),forca(an2,4.2,5.2))*(.45+.75*df)+sp*.45
            elif tp=='k': g=AF.rotate(Polygon([(X0-12,Y0-5),(X0+2,Y0-8),(X0+13,Y0-3),(X0+10,Y0+6),(X0-6,Y0+7)]).buffer(2.4).buffer(0),r.uniform(-30,30)); g=AF.scale(g,1.4,1.35); m=ras(g); n=relevo(m,3.6,extra=rui(150+ni,(5,1),(2,.4),ax=2.4,ay=.6)*2.4); df,sp=luz(n); c=lerp(cor(96,52,28),cor(168,104,60),rui(160+ni,(4,1),(1.5,.7),ay=.5))*(.42+.78*df)+sp*.35
            else: g=AF.rotate(Polygon([(X0-14,Y0-2),(X0-4,Y0-7),(X0+10,Y0-6),(X0+15,Y0+1),(X0+4,Y0+4),(X0-8,Y0+5)]).buffer(1.6),r.uniform(-25,25)); g=AF.scale(g,1.4,1.4); m=ras(g); n=relevo(m,1.6,extra=rui(170+ni,(9,1),(4,.4),ax=.6,ay=2)*3.2); df,sp=luz(n); c=lerp(cor(196,216,140),cor(242,240,208),rui(180+ni,(5,1)))*(.46+.72*df)+sp*.35
            sombra(t,m*dom,2,4,4,.45); t.poe(np.clip(c,0,1),m)
    if so=='monte': return t
    # frente da tigela: laca preta com friso de ouro e uma flor
    fr_=[(cx+(RX+9)*math.cos(a),by_+(RB+4)*math.sin(a)) for a in np.linspace(math.pi,0,60)]; ba=[(cx+(RX+9)*(1-u)**.0*(math.cos(u*math.pi/2)**.55*.62+.38),by_+u*70) for u in np.linspace(.02,1,30)]; bb=[(2*cx-x,y) for x,y in ba[::-1]]; g=Polygon(fr_+ba+bb).buffer(0); m=ras(g); sombra(t,m,2,6,6,.5); cil=np.sqrt(np.clip(1-((X/S-cx)/(RX+9))**2,0,1)); n=np.stack([(X/S-cx)/(RX+9),np.full_like(X,.25)-(Y/S-by_-30)/150,cil+.1]); n/=np.linalg.norm(n,axis=0); df,sp=luz(n,esp=50); c=lerp(cor(9,8,10),cor(52,44,46),df); re=np.exp(-(((X/S-cx+78)/9)**2))*forca(Y/S,by_+22,by_+40)*(1-forca(Y/S,by_+62,by_+82))*.30; t.poe(np.clip(c+sp*.55+re,0,1),m)
    be=LineString(fr_).buffer(3.0); mb=ras(be); n=relevo(mb,3); df,sp=luz(n); t.poe(np.clip(lerp(cor(134,80,24),cor(252,214,124),df)+sp*.5,0,1),mb); return t
def puxado(sem=3):   # o macarrao suspenso e o hashi, em camada propria para poder subir e ser cortado. ponta em (322,44), pe em y=112
    t=Tela(); r=random.Random(sem); tx,ty=322,46
    def fio(P,l,b):
        g=LineString(P).buffer(l); m=ras(g); hh=suave(np.clip(nd.distance_transform_edt(m>.4)/(l*S),0,1)**.7,2.4)*2; gy,gx=np.gradient(hh); lz=np.clip(.66-gy*2.3-gx*1.6,.1,1.05); mo=rui(200+r.randint(0,9),(8,1)); t.poe(np.zeros((3,1,1),'f4'),suave(mov(m,1.3,1.2),2)*.35); t.poe(np.clip(np.array(b,'f4')[:,None,None]/255*np.stack([.60+.46*lz,.50+.54*lz,.36+.60*lz])*(.86+.22*mo)+(np.clip(lz-.86,0,1)*mo*1.1)[None]*np.array([1,.9,.66])[:,None,None],0,1),m)
    cs=([242,178,88],[232,160,70],[220,142,56],[246,192,106],[206,124,46])
    def pau(dy,da):
        a=math.radians(-17+da); L_=140; ux_,uy_=math.cos(a),math.sin(a); nx,ny=-uy_,ux_; x0,y0=tx-13,ty+dy; g=Polygon([(x0+nx*1.8,y0+ny*1.8),(x0+ux_*L_+nx*4,y0+uy_*L_+ny*4),(x0+ux_*L_-nx*4,y0+uy_*L_-ny*4),(x0-nx*1.8,y0-ny*1.8)]).buffer(.8); m=ras(g); sombra(t,m,2,4,4,.4); n=relevo(m,3.2); df,sp=luz(n,esp=34); al_=(X/S-x0)*ux_+(Y/S-y0)*uy_; c=lerp(cor(28,20,22),cor(74,58,58),df); v=forca(al_,74,75); c=lerp(c,cor(190,20,26)*(.45+.75*df),v); ou=((al_>72)&(al_<76)|(al_>130)&(al_<133)); c=np.where(ou,lerp(cor(140,88,28),cor(252,214,126),df),c); t.poe(np.clip(c+sp*.45,0,1),m)
    pau(-5.5,3.4)
    for k in range(26):
        q=(k+.5)/26*2-1; x1=tx-6+q*46+r.uniform(-5,5); o=r.uniform(0,6.3); am=r.uniform(1.5,4); P=[(tx-2+q*8*(1-u)+(x1-tx+2)*u**1.7+am*math.sin(u*5+o)*u*(1-u)*3, ty+1+u*(70+r.uniform(-3,6)*0+8*(1-q*q))) for u in np.linspace(0,1,30)]; fio(P,2.25,r.choice(cs))
    for k in range(6): q=r.uniform(-1,1); P=[(tx-9+q*4+18*u+q*2,ty+4-9*math.sin(u*math.pi)+q*2) for u in np.linspace(0,1,16)]; fio(P,2.2,r.choice(cs))
    pau(4.5,-1.6); return t
def rui_l(sh,k):
    g=np.random.default_rng(k); a=g.random((max(3,sh[0]//22+2),max(3,sh[1]//22+2))).astype('f4'); return np.asarray(Image.fromarray(a).resize((sh[1],sh[0]),Image.BICUBIC))

def legume(tp,k=0):   # um so, solto no ar. centro (310,130)
    t=Tela(); r=random.Random(40+k); X0,Y0=310,130
    if tp=='b': m=ras(Polygon([(X0-3.4,Y0),(X0+3.4,Y0),(X0+5,Y0+15),(X0-5,Y0+15)])); n=relevo(m,3.4); df,sp=luz(n); t.poe(cor(150,184,96)*(.4+.8*df),m); g=unary_union([Point(X0+r.gauss(0,7),Y0-3-abs(r.gauss(0,6))).buffer(r.uniform(3.6,6.4)) for _ in range(24)]); m=ras(g); n=relevo(m,4,extra=rui(86+k,(1.5,1),(.7,.7))*8); df,sp=luz(n,esp=12); c=lerp(cor(34,84,30),cor(96,158,58),rui(120+k,(2,1),(.8,.8)))*(.34+.92*df)+sp*.1
    elif tp=='c': m=ras(AF.scale(Point(X0,Y0).buffer(11),1,.9)); n=relevo(m,2,extra=rui(140+k,(3,1))*1.2); df,sp=luz(n); c=lerp(cor(250,150,48),cor(226,92,16),forca(np.hypot(X/S-X0,Y/S-Y0),4.2,5.2))*(.45+.75*df)+sp*.45
    elif tp=='k': m=ras(Polygon([(X0-15,Y0-6),(X0+2,Y0-10),(X0+16,Y0-4),(X0+12,Y0+8),(X0-8,Y0+9)]).buffer(2.4)); n=relevo(m,4,extra=rui(150+k,(5,1),(2,.4),ax=2.4,ay=.6)*2.4); df,sp=luz(n); c=lerp(cor(96,52,28),cor(168,104,60),rui(160+k,(4,1),(1.5,.7),ay=.5))*(.42+.78*df)+sp*.35
    else: m=ras(Polygon([(X0-17,Y0-2),(X0-5,Y0-9),(X0+12,Y0-7),(X0+18,Y0+2),(X0+5,Y0+6),(X0-10,Y0+7)]).buffer(1.8)); n=relevo(m,1.8,extra=rui(170+k,(9,1),(4,.4),ax=.6,ay=2)*3.2); df,sp=luz(n); c=lerp(cor(196,216,140),cor(242,240,208),rui(180+k,(5,1)))*(.46+.72*df)+sp*.35
    t.poe(cor(20,12,8)*np.ones((3,1,1)),dil(m,.7)*.8); t.poe(np.clip(c,0,1),m); return t
