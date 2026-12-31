# Mooca: placar manual de campo antigo. plaquinha de chapa esmaltada no gancho, e o 0 x 0 no meio do nome. a bola arrombou a tabua no lugar do primeiro O
from seco import *
import logos as LG
PLW,PLH,GAP=86,116,9; X0=310-(5*PLW+4*GAP)/2; Y0=92; CX=[X0+PLW/2+i*(PLW+GAP) for i in range(5)]; CY=Y0+PLH/2
def oct_(x0,y0,x1,y1,c): return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
def letra(ch,w=58,h=86,e=17,c=13):   # numero de placar: bloco chanfrado, desenhado por nos. origem no centro
    W2,H2=w/2,h/2; k=c*.52
    if ch=='0': return Polygon(oct_(-W2,-H2,W2,H2,c),[oct_(-W2+e,-H2+e,W2-e,H2-e,k)[::-1]])
    if ch=='C': g=Polygon(oct_(-W2,-H2,W2,H2,c),[oct_(-W2+e,-H2+e,W2-e,H2-e,k)[::-1]]); return g.difference(box(W2-e-.5,-H2*.36,W2+2,H2*.36))
    if ch=='A': g=Polygon([(-W2,H2),(-W2,-H2+c),(-W2+c,-H2),(W2-c,-H2),(W2,-H2+c),(W2,H2),(W2-e,H2),(W2-e,H2*.42),(-W2+e,H2*.42),(-W2+e,H2)]); return g.difference(Polygon([(-W2+e,H2*.02),(-W2+e,-H2+e+k),(-W2+e+k,-H2+e),(W2-e-k,-H2+e),(W2-e,-H2+e+k),(W2-e,H2*.02)]))
    if ch=='M': W2=33; e=15.5; return Polygon([(-W2,H2),(-W2,-H2),(-W2+e*.95,-H2),(0,-H2+34),(W2-e*.95,-H2),(W2,-H2),(W2,H2),(W2-e,H2),(W2-e,-H2+30),(4,-H2+58),(-4,-H2+58),(-W2+e,-H2+30),(-W2+e,H2)])
LAMP=[(175,1),(445,1)]
def luzcena(lz):
    L=.30*np.ones((H,W),'f4')
    for (x,_),o in zip(LAMP,lz): d=(Y/S-58); s=40+d*.70; L+=o*1.12*np.exp(-((X/S-x)/np.maximum(s,20))**2)*np.exp(-np.maximum(d-14,0)/105)
    return L
def painel(t,L,furo=True):
    fr=box(X0-19,Y0-17,X0+5*PLW+4*GAP+19,Y0+PLH+17).buffer(2.5); m=ras(fr); sombra(t,m,2,7,8,.55); t.poe(cor(30,8,12)*np.ones((3,1,1)),corpo(m,1.0,5.0))
    n=relevo(m,2.0,extra=rui(203,(60,1),(3,.03))*5); df,sp=luz(n,esp=18); ve=rui(201,(14,1),(3,.6)); ga=forca(rui(202,(18,1),(6,.8),(2,.6)),.73,.755); c=cor(126,20,37)*(.86+.24*ve); fe=lerp(cor(84,44,28),cor(140,78,44),rui(204,(3,1),(1.2,.7))); c=lerp(c,fe,ga*.9); t.poe(np.clip(c*(.40+.72*df)*(.60+.75*L)+sp*.16,0,1),m)
    d_=box(X0-10,Y0-8,X0+5*PLW+4*GAP+10,Y0+PLH+8); md=ras(d_); u=(X/S-(X0-10))/20.6; idx=np.floor(u); fr_=np.abs((u-idx)-.5)*2; junta=np.clip((fr_-.93)/.07,0,1); tom=np.random.default_rng(4).uniform(.82,1.12,60)[np.clip(idx,0,59).astype(int)]; ve=rui(205,(2.2,1),(1,.6),(5,.7),ax=.9,ay=16); gs=forca(rui(206,(26,1),(8,.8),(2.5,.6),ax=.7,ay=2.2),.67,.72)
    c=cor(34,58,50)*tom*(.78+.42*ve); c=lerp(c,cor(120,104,84)*(.7+.5*ve),gs*.75); c=c*(1-.78*junta); so=np.clip(1-nd.distance_transform_edt(md>.5)/(11*S),0,1); c=c*(1-.55*so)*(.36+1.05*L); t.poe(np.clip(c,0,1),md)
    for q in range(8):
        for yy in(Y0-12.6,Y0+PLH+12.6): r=ras(Point(X0-12+q*(5*PLW+4*GAP+24)/7,yy).buffer(1.9)); nn=relevo(r,1.9); d2,s2=luz(nn); t.poe(cor(20,4,8)*np.ones((3,1,1)),dil(r,.6)*.6); t.poe(np.clip(cor(140,34,48)*(.3+.9*d2)*(.5+.6*L)+s2*.3,0,1),r)
    return md
def buraco(cx,cy,R,folga,sem):   # cada tabua quebra na sua altura, com a ponta em lasca; o lado segue a junta
    x00=X0-10; G=[]; g=random.Random(sem); k0=int((cx-R-x00)//20.6); k1=int((cx+R-x00)//20.6)
    for k in range(k0,k1+1):
        a,b=x00+k*20.6,x00+(k+1)*20.6; mx=(a+b)/2; h=math.sqrt(max(0,1-((mx-cx)/(R*1.12))**2))*R; cima,baixo=cy-h-g.uniform(2,9),cy+h+g.uniform(2,9)
        def ponta(y,s,pt):
            n=g.choice((3,4,5)); xs=[a]+sorted(g.uniform(a+2,b-2) for _ in range(n*2-1))+[b]; return [(x,y+s*((g.uniform(3,11) if i%2 else g.uniform(-3,1.5))+folga)) for i,x in enumerate(xs)]
        G.append(Polygon(ponta(cima,-1,0)+ponta(baixo,1,0)[::-1]).buffer(.05))
    return unary_union(G).buffer(.15)
def rombo(t,L,cx,cy,R):
    a=ras(buraco(cx,cy,R,2.6,11)); b=ras(buraco(cx,cy,R,0,11)); ve=rui(205,(2.2,1),(1,.6),(5,.7),ax=.7,ay=14)
    g=random.Random(5)
    for q in range(7): x=cx+g.uniform(-R*.8,R*.8); s=g.choice((-1,1)); y=cy+s*(R+6); l=g.uniform(8,17); t.poe(cor(8,10,9)*np.ones((3,1,1)),ras(LineString([(x,y),(x+g.uniform(-1,1),y+s*l*.5),(x+g.uniform(-.8,.8),y+s*l)]).buffer(.42))*.85)
    n=relevo(a,2.2,extra=ve*5); df,_=luz(n); c=lerp(cor(150,104,62),cor(222,180,124),ve)*(.35+.8*df)*(.40+.75*L); t.poe(np.clip(c,0,1),a); so=np.clip(suave(b,2.2*S)*1.0,0,1); t.poe(cor(30,18,12)*np.ones((3,1,1)),so*a*.55); t.poe(cor(9,8,9)*np.ones((3,1,1)),b)
def placa_(t,L,i,ch,ang=0,piv=None,k=0,preso=(1,1),so=None):
    cx=CX[i]; tr=lambda g:AF.rotate(g,ang,origin=piv or (cx,Y0+7)); pl=tr(box(cx-PLW/2,Y0,cx+PLW/2,Y0+PLH).buffer(-5).buffer(5)); fu=[tr(Point(cx+s*27,Y0+7).buffer(2.5)) for s in(-1,1)]; m=ras(pl.difference(unary_union(fu))); ml=ras(tr(AF.translate(letra(ch),cx,CY+4)))
    t.poe(cor(0,0,0)*np.ones((3,1,1)),suave(mov(m,3,5.5),2.6*S)*.62); t.poe(cor(58,40,30)*np.ones((3,1,1)),corpo(m,.5,1.5)); d=nd.distance_transform_edt(m>.5)/S; bd=np.clip(1-d/6,0,1); amassa=rui(220+i,(95,1),(48,.35)); n=relevo(m,1.5,extra=amassa*26+rui(225+i,(1.2,1))*.25); df,sp=luz(n,esp=30)
    fd=sum(np.exp(-((X/S-q.centroid.x)**2+(Y/S-q.centroid.y)**2)/70) for q in fu); ru=rui(230+i,(17,1),(5.5,.8),(1.7,.55)); lasca=forca(ru+bd**1.5*.25+fd*.20,.815,.832); sj=rui(240+i,(24,1),(9,.7),ax=.45,ay=3.2); c=lerp(cor(240,230,204),cor(214,196,158),forca(sj,.42,.72)*.8)*(.95+.08*rui(250+i,(2,1)))
    # letra grena pintada no estencil, com a borda comida
    kk=np.clip((suave(ml,1.1)+(rui(260+i,(1.7,1),(3.5,.6))-.5)*.20-.5)*6+.5,0,1); fal=forca(rui(270+i,(15,1),(4,.7),(1.5,.5)),.765,.79); a=kk*(1-.82*fal); c=lerp(c,lerp(cor(140,18,38),cor(112,10,28),np.clip((Y/S-Y0)/PLH,0,1))*(.92+.14*rui(280+i,(3,1),(1,.6))),a)
    fe=lerp(cor(74,36,22),cor(150,82,44),rui(290+i,(2.4,1),(1,.7))); halo=np.clip(suave(lasca,2.4)*1.5,0,1)*(1-lasca); c=lerp(c,cor(150,88,48),halo*.55); c=lerp(c,fe,lasca)
    esc=np.zeros((H,W),'f4')   # ferrugem escorrida dos furos
    for q in fu: x,y=q.centroid.x,q.centroid.y; dy=(Y/S-y); esc+=np.exp(-((X/S-x-(rui(300+i,(9,1))-.5)*4)/1.9)**2)*np.clip(dy/2,0,1)*np.exp(-np.maximum(dy,0)/22)
    c=lerp(c,cor(140,78,40),np.clip(esc,0,1)*.62); t.poe(np.clip(c*(.46+.62*df)*(.27+1.12*L)*np.array([1.03,1.0,.93],'f4')[:,None,None]+sp*.20*(1-lasca)*np.clip(L-.3,0,1),0,1),m)
    if so=='chapa': return
    if so=='gancho': t.c[:]=0; t.a[:]=0
    for s,p,q in zip((-1,1),preso,fu):   # gancho em S
        x,y=cx+s*27,Y0-3.5; gx,gy=q.centroid.x,q.centroid.y; g=(LineString([(x,y-3),(x,y),(gx+1.2,gy-3),(gx,gy+.6)]) if p else LineString([(x,y-3),(x,y+1),(x+1.6,y+5),(x+.2,y+8.2),(x-2.4,y+7)])).buffer(1.05); mg=ras(g); t.poe(cor(0,0,0)*np.ones((3,1,1)),suave(mov(mg,1,1.6),1.2*S/2)*.6); nn=relevo(mg,1.0); d2,s2=luz(nn); t.poe(np.clip(cor(128,120,112)*(.35+.8*d2)*(.4+.7*L)+s2*.4,0,1),mg); pr=ras(Point(x,y-3).buffer(2.1)); nn=relevo(pr,2); d2,s2=luz(nn); t.poe(np.clip(cor(96,86,78)*(.35+.9*d2)*(.4+.7*L)+s2*.4,0,1),pr)
def refletor(t,x,o):   # refletor de lata em pescoco de ganso, preso no topo do quadro
    y=Y0-19; s=1 if x<310 else -1; tt=np.linspace(0,math.pi,40); br=LineString([(x-s*34,y+4)]+[(x-s*17-s*17*math.cos(v),y-27-19*math.sin(v)**.9) for v in tt]).buffer(1.8); m=ras(br); sombra(t,m,1.5,3,3,.4); n=relevo(m,1.9); df,sp=luz(n); t.poe(np.clip(cor(58,60,62)*(.4+.8*df)+sp*.35,0,1),m); b0=ras(box(x-s*34-5,y+1,x-s*34+5,y+5).buffer(1)); t.poe(cor(44,44,46)*np.ones((3,1,1)),b0)
    if o>.02: t.poe(cor(255,214,150)*np.ones((3,1,1)),np.clip(suave(ras(AF.scale(Point(x,y-10).buffer(15),1.3,.5)),7*S)*.75,0,1)*o)
    boca=ras(AF.scale(Point(x,y-11).buffer(21),1,.24)); vv=np.linspace(0,1,40); pr=lambda v:4.6+16.4*(v**2.1*.65+.35*(1-(1-v)**2.2)) if v>.0 else 4.6; sino=Polygon([(x-pr(v),y-36+25*v) for v in vv]+[(x+pr(v),y-36+25*v) for v in vv[::-1]]); ms=np.maximum(ras(sino),0); sombra(t,np.maximum(ms,boca),2,4,4,.4)
    t.poe(np.clip(lerp(cor(70,64,56),cor(255,236,196),min(1,o))*(.75+.35*np.exp(-(((X/S-x)/11)**2+((Y/S-y+9)/5)**2))),0,1),boca)
    v=np.clip((Y/S-(y-36))/25,0,1); rr=4.6+16.4*(v**2.1*.65+.35*(1-(1-v)**2.2)); nx=np.clip((X/S-x)/np.maximum(rr,1),-1,1); n=np.stack([nx,-.45*np.ones_like(nx),np.sqrt(np.clip(1-nx**2,0,1))*.9]); n/=np.linalg.norm(n,axis=0); df,sp=luz(n,esp=16); ga=forca(rui(311+int(x),(9,1),(3,.8),(1.3,.6)),.75,.775); c=lerp(cor(122,20,36),lerp(cor(84,44,28),cor(140,78,44),rui(204,(3,1),(1.2,.7))),ga); ms2=ms*(1-np.clip(boca*(Y/S>y-11.5),0,1)); t.poe(np.clip(c*(.35+.95*df)+sp*.45,0,1),ms2)
    if o>.02: lp=ras(AF.scale(Point(x,y-8.5).buffer(6),1,.62)); t.poe(cor(255,250,232)*np.ones((3,1,1)),lp*min(1,o)); 
def mooca(lz=(1,.92)):
    t=Tela(); L=luzcena(lz); [refletor(t,x,o) for (x,_),o in zip(LAMP,lz)]; painel(t,L); rombo(t,L,CX[1],CY+2,43)
    placa_(t,L,0,'M',-1.0); placa_(t,L,2,'0',.8); placa_(t,L,3,'C',-.5); placa_(t,L,4,'A',11.5,piv=(CX[4]-27,Y0+5),preso=(1,0))
    b=Tela(); LG.bola(b,CX[1],CY+2,43); m=b.a; t.poe(cor(0,0,0)*np.ones((3,1,1)),suave(mov(m,1.5,3),3*S)*.55); t.poe(np.clip(b.c*(.42+.72*L),0,1),m); return t
if __name__=='__main__':
    im=mooca().img(); im.save('mooca2.png'); w,h=1400,int(1400*260/620); g=np.linspace(0,1,h+120)[:,None,None]; g=np.array([30,36,52])*(1-g)+np.array([112,84,78])*g; n=Image.fromarray(np.broadcast_to(g,(h+120,w,3)).astype('u1').copy()); q=im.resize((w,h),Image.LANCZOS); n.paste(q,(0,50),q); n.save('mooca-placar.jpg',quality=93)
