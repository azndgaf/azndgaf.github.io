"Tres mundos novos: plastico inflado de chaveiro, selo de 78 rotacoes, metal liquido com uma luz so."
import peca as P; from peca import *; from materia import *
import lovezinhos as Lo, agulhacega as Ag, ultimaantena as Ul
P.cfg(1.0); W,H=P.W,P.H; yy,xx=P.grade()
def dt(g,s=1.2): 
    F2=Folha(W*2,H*2,'#000000'); F2.c.scale(2,2); F2.poe(g,'#ffffff'); return G(G(nd.distance_transform_edt(F2.np()[...,0]>127).astype(np.float32),1.4).reshape(H,2,W,2).mean((1,3))/2,s)
def cx_(v,a,b,s=.06): return smooth(a-s,a+s,v)*smooth(b+s,b-s,v)
def plastico(img,g,cor,R,seed=0,aba=5,cheio=1.0):
    "bexiga de vinil: aba soldada em volta, cor que clareia onde a luz atravessa, janela refletida no ombro"
    ab=m_(g.buffer(aba)); m=m_(g); base=rgb(cor); d=dt(g); d2=np.clip(d,0,R); z=np.sqrt(np.maximum(d2*(2*R-d2),0))*cheio; z=G(z,2.2); gy,gx=np.gradient(z); nz=1/np.sqrt(1+gx*gx+gy*gy); nx,ny=-gx*nz,-gy*nz
    n=fr((60,24),seed+3); nx=nx+.03*n; ny=ny+.02*n
    img=sobre(img,ab,base*.62+.10); img=sobre(img,ab*np.clip(1-m,0,1)*smooth(-1,0,np.sin((xx+yy)*.9))*.25,np.clip(base*1.2+.12,0,1))
    dif=np.clip(-nx*.38-ny*.62+nz*.62,0,1); c=base*(.52+.72*dif)[...,None]+.035; tran=np.clip(ny*.9+nx*.25,0,1)**1.4*(1-nz*.55); c=c+(tran*1.0)[...,None]*(base*.75+np.array([.16,.10,.12])); fz=(1-nz)**2.6; c=c*(1-.34*fz)[...,None]
    ceu=np.clip(-ny,0,1)**1.2*.20; c=c+ceu[...,None]*np.array([.9,.95,1.])
    jan=cx_(nx,-.62,-.20)*cx_(ny,-.80,-.42)*(1-.0*nz); bar=np.abs(nx+.40)<.018; jan=G(jan*(~bar),.7); c=c+(1-c)*(jan*.96)[...,None]; pt=np.exp(-(((nx-.52)/.10)**2+((ny-.50)/.09)**2))*.75; c=c+(1-c)*pt[...,None]
    fri=np.exp(-((nz-.30)/.07)**2)*np.clip(nx*.7+ny*.5,0,1)*.5; c=c+fri[...,None]*np.array([1,.86,.92]); sol=np.exp(-((d-1.6)/1.0)**2)*.45; c=c*(1-sol)[...,None]
    return sobre(img,m,np.clip(c,0,1))
def sombra(img,g,cor,dx=12,dy=26,s=16,f=.5): return sobre(img,np.clip(G(m_(af.translate(g,dx,dy)),s),0,1)*f,cor)
def fundo(c0,c1,x=760,y=420): return rampa(np.clip(np.hypot((xx-x)/1050,(yy-y)/800),0,1),[(0,c0),(1,c1)])
def rosto(img,g,base=None): return sobre(img,m_(g),'#2a0614')
def grao(img,a=.012): return np.clip(img*(1+a*rd(1,77))[...,None],0,1)
def enc(L,x,y,w,h): return encaixa(L,x,y,w,h)
VERM,ROSA,LIL,LIM='#e8123c','#ff5fa8','#8a5cf0','#c8e632'
def lo1():
    L,c=Lo._base1(); q=enc(L+[c],120,130,W-240,H-290); L,c=q[:-1],q[-1]; img=fundo('#a9c4ff','#6f8fe6'); img=sombra(img,U(L),'#1c2f86'); 
    for i,g in enumerate(L):
        if i==1: continue
        img=plastico(img,g,ROSA if i<len(L)-1 else VERM,30 if i<len(L)-1 else 24,i)
    img=sombra(img,L[1],'#5a0f45',6,12,9,.55); img=plastico(img,L[1],VERM,58,1); return grao(rosto(img,c))
def lo5():
    h,an,co,le,fi,c=Lo._base5(); k=[len(h),len(an),len(co),len(le)]; q=enc(h+an+co+le+[fi,c],90,60,W-180,H-130); h=q[:1]; an=q[1:2]; co=q[2:12]; le=q[12:22]; fi=q[22]; c=q[23]
    img=fundo('#ffe45e','#ffb224',800,380); img=sombra(img,U(h,an,co,fi),'#8a3a00'); d=dt(an[0],.8); t=np.clip(d/6,0,1); gy,gx=np.gradient(G(d,1.2)); l=np.clip(.5-.5*(gx*.5+gy*.8),0,1); img=sobre(img,m_(an[0]),rampa(l,[(0,'#4a4f5c'),(.45,'#8e97a8'),(.6,'#f8fbff'),(.75,'#6f788a'),(1,'#ffffff')]))
    img=sobre(img,m_(fi),'#f7f3ea'); img=plastico(img,h[0],VERM,96,2,8); img=rosto(img,c); cs=['#ff4f97','#8a5cf0','#23b7e8','#ff4f97','#38c172','#8a5cf0','#ff4f97','#23b7e8','#38c172','#8a5cf0']
    for i,(g,l) in enumerate(zip(co,le)): img=sombra(img,g,'#8a3a00',4,8,6,.4); img=plastico(img,g,cs[i],46,i+5,0); a=m_(l); dd=dt(l,.8); img=sobre(img,a,np.array([1,.99,.95])*(.84+.16*smooth(0,4,dd))[...,None])
    return grao(img)
def lo7():
    L=enc(Lo._r7(),130,90,W-260,H-200); img=fundo('#5b2a86','#2b1152'); img=sombra(img,U(L),'#12041f',10,24,16,.7)
    for i,g in enumerate(L): img=plastico(img,g,(LIM if i<10 else VERM if i==10 else LIM),(28 if i<10 else 60 if i==10 else 22),i)
    return grao(img)
# ------------- selo de 78
def disco(papel,L,ouro='#b3924f',extra=None,seed=0,R=505,cy=533,gasto=1.0):
    cx=800; r=np.hypot(xx-cx,yy-cy); a=np.arctan2(yy-cy,xx-cx); rs=np.random.RandomState(seed).randn(4000).astype(np.float32); sul=np.interp(r*2,np.arange(4000),G(rs,.7)); br=np.abs(np.cos(a-.62))**26*.42+np.abs(np.cos(a-.98))**60*.22+.035; img=np.ones((H,W,3),np.float32)*rgb('#0c0b0b'); img=img+(br*np.clip(.55+.42*sul,0,2))[...,None]*np.array([.86,.88,.95])*.62
    sal=(np.abs((r-R)%46-3)<1.4)&(r>R+8)*(r<R+10); img*=np.where(r<R+22,.72,1)[...,None]; ma=smooth(R+.8,R-.8,r); fib=fr((9,4,2),seed+1); pp=rgb(papel)*(1+.035*fib+.05*fr((260,90),seed+2))[...,None]; img*= (1-.6*np.exp(-((r-R)/5)**2))[...,None]; img=sobre(img,ma,pp)
    # dourado de po de bronze: fosco, com grao, falha onde o dedo passou
    des=fr((90,28,9,3),seed+4); dedo=smooth(.9,2.1,fr((150,60,12),seed+6)); fal=np.clip(smooth(1.25,2.2,des)*.85+dedo*.5*smooth(-.6,.8,rd(2.2,seed+7)),0,1)*gasto; g=m_(U(L)); g=smooth(.40,.62,G(g,.7)+.05*rd(2.4,seed+8)); g2=np.roll(g,(2,2),(0,1)); po=rgb(ouro)*(1+.16*rd(1.1,seed+9)+.09*fr((120,40),seed+10))[...,None]*(1.0+.35*np.clip(np.cos(a-.7),0,1)*np.clip(r/R,0,1))[...,None]
    img=sobre(img,g2*(1-g)*.35*ma,rgb(papel)*.4); 
    if extra is not None: img=sobre(img,m_(extra[0])*ma*(1-.4*smooth(1.3,2.2,des)),extra[1])
    img=sobre(img,g*(1-fal)*ma*.96,po)
    # furo, papel comido em volta, risco de agulha e de prego
    fu=r+5*fr((26,9),seed+11); com=smooth(50,38,fu); img=sobre(img,com*.9*(1-smooth(22,20,r)),rgb('#cfc4ac')*(1+.10*rd(1.5,seed+12))[...,None]); img=sobre(img,smooth(21,19.5,r),'#1a1512'); img=sobre(img,np.exp(-((r-22)/2)**2)*.7,'#3a322a')
    rr=np.random.RandomState(seed+13); sc=np.zeros((H,W),np.float32)
    for _ in range(16):
        a0=rr.rand()*6.28; R0=60+900*rr.rand(); w0=.25+.5*rr.rand(); rad=300+700*rr.rand(); ox=cx+R0*math.cos(a0); oy=cy+R0*math.sin(a0)*.6; th=rr.rand()*3.14; t=(xx-ox)*math.cos(th)+(yy-oy)*math.sin(th); o=-(xx-ox)*math.sin(th)+(yy-oy)*math.cos(th)+t*t/rad*.12; sc=np.maximum(sc,np.exp(-(o/w0)**2)*smooth(rad*.35,rad*.1,np.abs(t))*(.3+.6*rr.rand()))
    img=sobre(img,sc*.55,'#d9d2c4'); img=sobre(img,(rd(1.6,seed+14)>3.4)*.45,'#cfc9bd'); an=np.exp(-((r-R*.80)/16)**2)*.05; img*=(1-an)[...,None]; return np.clip(img*(1.05-.30*np.hypot((xx-640)/1100,(yy-380)/900))[...,None]*(1+.02*rd(1,seed+15))[...,None],0,1)
def ag1():
    L=[af.translate(af.scale(g,1.36,1.36,origin=(0,0)),800,533) for g in Ag.r1()]; return disco('#17120f',L,seed=3)
def ag9():
    g,f,n=Ag.r9(); q=enc([g,f,n],370,150,860,420); mo=[af.translate(x,800,533) for x in (Ag.anel(470,9),Ag.anel(454,2.5))]; b=[af.translate(af.scale(x,.42,.42,origin=(0,0)),0,0) for x in ()]
    fx=af.translate(Point(0,0).buffer(452,64),800,533).intersection(box(300,600,1300,1000)); ra=[]
    for i in range(27): 
        a=.10+(math.pi-.20)*i/26; ra.append(Polygon([(800+62*math.cos(a-.012),600+62*math.sin(a-.012)*.9),(800+520*math.cos(a-.020),600+520*math.sin(a-.020)),(800+520*math.cos(a+.020),600+520*math.sin(a+.020)),(800+62*math.cos(a+.012),600+62*math.sin(a+.012)*.9)]))
    ra=U(ra).intersection(af.translate(Point(0,0).buffer(446,64),800,533)).intersection(box(300,628,1300,1000)); return disco('#143530',q+mo+[ra,box(350,612,1250,616)],seed=21)
def ag10():
    L=enc(Ag.r10(),398,232,804,602); mo=[af.translate(x,800,533) for x in (Ag.anel(486,14),Ag.anel(462,3))]; return disco('#5c1418',L+mo,'#c4a45e',seed=40,gasto=.75)
# ------------- metal liquido
def liquido(img,g,lx,ly,R=16,forca=1.0,seed=0,alc=260):
    m=m_(g); d=np.clip(dt(g,.9),0,R); z=G(np.sqrt(np.maximum(d*(2*R-d),0)),1.3); gy,gx=np.gradient(z); nz=1/np.sqrt(1+gx*gx+gy*gy); nx,ny=-gx*nz,-gy*nz; n=fr((70,26),seed); t=ny*.62+nx*.18+.12*n+.10*np.sin(xx/37+n*1.4)*nz
    c=rampa(np.clip(t*.5+.5,0,1),[(0,'#eef4ff'),(.10,'#aab6c8'),(.22,'#39424f'),(.36,'#0d1016'),(.52,'#07080c'),(.62,'#1f2733'),(.70,'#8fa0b8'),(.77,'#ffffff'),(.86,'#dfe8f5'),(.93,'#5b6779'),(1,'#c9d6e8')])
    ve=np.exp(-((nx+.55)/.10)**2)*.55; c=c+(1-c)*ve[...,None]; fi=smooth(.42,.10,nz)*.35; c=c+(1-c)*fi[...,None]*np.array([.80,.90,1.])
    dx,dy=lx-xx,ly-yy; D=np.hypot(dx,dy)+1; fac=np.clip((nx*dx+ny*dy)/D*.9+.25*(1-nz),0,1); at=np.exp(-D/alc); c=c+(fac*at*1.5)[...,None]*np.array([1,.13,.10])*forca; return sobre(img,m,np.clip(c,0,1)),m
def luzinha(img,x,y,r,f=1):
    D=np.hypot(xx-x,yy-y); img=img+(np.exp(-D/(r*5.5))*.42*f+np.exp(-D/(r*20))*.16*f)[...,None]*np.array([1,.10,.08]); img=img+(np.exp(-(np.abs(yy-y)/1.3)**1.2)*np.exp(-np.abs(xx-x)/(r*9))*.35*f)[...,None]*np.array([1,.2,.16]); img=sobre(np.clip(img,0,1),smooth(r+.8,r-.8,D),'#ff2a20'); return img+(np.exp(-((xx-x+r*.2)**2+(yy-y+r*.25)**2)/(r*.42)**2)*.9)[...,None]*np.array([1,.86,.8])
def noite(c0,c1,x,y): 
    n=fr((420,190),5)*.02; return rampa(np.clip(np.hypot((xx-x)/1100,(yy-y)/900)+n,0,1),[(0,c0),(1,c1)])
def ul(L,box_,R,bg,forca=1.0,rl=1,seed=0,nev=False,luzr=None):
    q=enc(L,*box_); ca=q[-1].centroid; r=luzr or max(5,(q[-1].bounds[2]-q[-1].bounds[0])/2); img=noite(*bg,ca.x,ca.y+200); g=U(q[:-1]); m=m_(g); 
    if nev:
        for k,(a,b) in enumerate(((520,.018),(260,.014))): img=img*(1+b*nd.zoom(G(np.random.RandomState(60+k).randn(int(H/a*3)+3,int(W/a)+3),.6),(H/(int(H/a*3)+3),W/(int(W/a)+3)),order=3)[:H,:W,None]*1.6)
        img=np.clip(img,0,1); img=sobre(img,np.clip(G(m_(af.translate(g,10,26)),14),0,1)*.35,'#3a4256')
    else: img=sobre(img,np.clip(G(m,20),0,1)*.55,'#8ea3c4'); img=sobre(img,np.clip(G(m,3.5),0,1)*.55,'#05070b')
    
    img,m=liquido(img,g,ca.x,ca.y,R,forca,seed); img=luzinha(img,ca.x,ca.y,r,rl); return np.clip(img*(1+.022*rd(1,9))[...,None],0,1)
def ul1(): return ul(Ul.r1(),(200,50,W-400,H-90),12,('#33415e','#090c14'),1.7,1.2)
def ul2(): return ul(Ul.r2(),(110,110,W-220,H-220),10,('#a3abbd','#4d566c'),1.6,1.3,nev=True,luzr=9)
def ul4(): return ul(Ul.r4(),(300,90,W-600,H-180),20,('#39424e','#0a0c10'),1.3,luzr=15)
FIN=(('lovezinhos',(('01',lo1),('05',lo5),('07',lo7))),('agulhacega',(('01',ag1),('09',ag9),('10',ag10))),('ultimaantena',(('01',ul1),('02',ul2),('04',ul4))))
if __name__=='__main__':
    import sys
    for n,fs in FIN:
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        for i,f in fs: salva(f(),f'../rascunhos/{n}-{i}.jpg')
