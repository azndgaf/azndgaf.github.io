# Letreiro da portaria do Residencial Palm Lame: pintado à mão em chapa, 1979. python3 arte.py -> /tmp/lpl/*.png e as texturas prontas
# Letra de partida: Molle (OFL). Cada letra repetida é torcida de um jeito, porque foi pincel. O erro é uma perna a mais: tirando a terceira perna do m, lê-se Lane.
import numpy as np,cv2,math,os,sys
from fontTools.ttLib import TTFont;from fontTools.pens.recordingPen import DecomposingRecordingPen
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__));LET=AQ+'/../../letras/';OUT='/tmp/lpl/';os.makedirs(OUT,exist_ok=True)
LARG,ALT=7.2,1.5;PX=int(os.environ.get('PX',8192))/LARG;W,H=round(LARG*PX),round(ALT*PX);R=np.random.default_rng(1979);f4=np.float32
SS=4   # contorno em subpixel
h2=lambda s:np.array([int(s[i:i+2],16)/255 for i in(0,2,4)],f4)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ru(tam,sem,oit=4,ex=1,ey=1):   # 0..1, tam em metros
    g=np.random.default_rng(sem);o=np.zeros((H,W),f4);a=1;t=0
    for i in range(oit):
        c=tam/2**i;nx=min(W//2,int(LARG/(c*ex))+3);ny=min(H//2,int(ALT/(c*ey))+3);o+=a*cv2.resize(g.random((ny,nx)).astype(f4),(W,H),interpolation=cv2.INTER_CUBIC);t+=a;a*=.55
    return np.clip((o/t-.5)*1.7+.5,0,1)
# ---------------------------------------------------------------- traço
def glifo(fonte,ch):   # lista de contornos, em unidades da fonte
    T=TTFont(LET+fonte);G=T.getGlyphSet();n=T.getBestCmap()[ord(ch)];p=DecomposingRecordingPen(G);G[n].draw(p);C=[];q=[]
    for op,a in p.value:
        if op=='moveTo': q=[a[0]]
        elif op=='lineTo': q+=[tuple(np.add(q[-1],(np.subtract(a[0],q[-1]))*t)) for t in np.linspace(0,1,9)[1:]]
        elif op=='curveTo': P=[q[-1],*a];q+=[tuple(sum(np.array(P[k])*math.comb(3,k)*(1-t)**(3-k)*t**k for k in range(4))) for t in np.linspace(0,1,17)[1:]]
        elif op=='qCurveTo':
            pts=list(a);on=q[-1]
            for i,c in enumerate(pts[:-1]):
                fim=pts[-1] if i==len(pts)-2 else tuple(np.add(c,pts[i+1])/2);q+=[tuple((1-t)**2*np.array(on)+2*t*(1-t)*np.array(c)+t*t*np.array(fim)) for t in np.linspace(0,1,13)[1:]];on=fim
        elif op in('closePath','endPath'): C.append(np.array(q));q=[]
    return C,G[n].width
def onda(P,sem,amp,tam):   # torcida suave da mão, em metros
    g=np.random.default_rng(sem);o=np.zeros_like(P)
    for k in(0,1):
        for _ in range(4): a=g.uniform(0,6.28);f=g.uniform(.6,1.5)/tam;o[:,k]+=np.sin((P[:,0]*math.cos(a)+P[:,1]*math.sin(a))*f*6.28+g.uniform(0,6.28))/4
    return P+o*amp
def enche(cs):   # contornos em metros (x direita, y para baixo) -> máscara 0..1
    area=lambda c:float(np.sum(c[:,0]*np.roll(c[:,1],-1)-c[:,1]*np.roll(c[:,0],-1)));sg=[area(c) for c in cs];ref=np.sign(max(sg,key=abs));m=np.zeros((H,W),np.uint8);f=np.zeros((H,W),np.uint8)   # contorno que se cruza soma, contorno ao contrario fura
    for c,q in zip(cs,sg):
        p=np.round(c*PX*2**SS).astype(np.int32);cv2.fillPoly(m if q*ref>0 else f,[p],255,cv2.LINE_AA,SS)
        if q*ref>0 and len(cs)<9:   # o traco que passa por cima de si mesmo nao abre buraco
            x0,y0=np.maximum(np.floor(c.min(0)*PX).astype(int)-3,0);x1,y1=np.ceil(c.max(0)*PX).astype(int)+3;v=m[y0:y1,x0:x1];C,h=cv2.findContours((v>127).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
            for k in range(len(C)):
                if h[0][k][3]>=0 and cv2.contourArea(C[k])<(.02*PX)**2: cv2.drawContours(v,C,k,255,3);cv2.drawContours(v,C,k,255,-1)
    return cv2.subtract(m,f)
def soma(L):   # uma mascara por vez, para nao encher a memoria
    m=np.zeros((H,W),np.uint8)
    for c in L: np.maximum(m,enche([c]),out=m)
    return m
def pincel(pts,larg,sem=0,am=.0):   # pincelada: linha de centro e largura ao longo
    P=np.asarray(pts,float);t=np.linspace(0,1,len(P));u=np.linspace(0,1,70);
    from scipy.interpolate import CubicSpline
    C=CubicSpline(t,P)(u);D=np.gradient(C,axis=0);N=np.stack([-D[:,1],D[:,0]],-1)/np.linalg.norm(D,axis=1,keepdims=True);w=np.interp(u,np.linspace(0,1,len(larg)),larg)[:,None]/2;g=np.random.default_rng(sem);w=w*(1+am*np.interp(u,np.linspace(0,1,12),g.normal(0,1,12))[:,None]);return np.concatenate([C+N*w,(C-N*w)[::-1]])
def palavra(t,fonte,cap,x,y,sem,esp=0,amp=.0045,tam=.32,larg=None):
    CH=glifo(fonte,'H')[0];k=cap/max(c[:,1].max() for c in CH);m=np.zeros((H,W),np.uint8);cx=x;ONDE={}
    for i,ch in enumerate(t):
        C,w=glifo(fonte,ch) if ch!=' ' else ([],glifo(fonte,'n')[1]*.62);g=np.random.default_rng(sem+31*i);e=1+g.normal(0,.010);r=g.normal(0,.0065);dy=g.normal(0,.0035)*cap/.7
        Q=[]
        for c in C:
            p=c*k*e;p=np.stack([p[:,0]*math.cos(r)-p[:,1]*math.sin(r),p[:,0]*math.sin(r)+p[:,1]*math.cos(r)],-1);p=np.stack([cx+p[:,0],y+dy-p[:,1]],-1);Q.append(onda(p,sem+i,amp,tam))
        if Q: m=np.maximum(m,enche(Q));ONDE[i]=(min(q[:,0].min() for q in Q),max(q[:,0].max() for q in Q))
        cx+=w*k+esp
    return m.astype(f4)/255,cx-esp,ONDE
def mede(t,fonte,cap,esp=0): k=cap/max(c[:,1].max() for c in glifo(fonte,'H')[0]);return sum((glifo(fonte,c)[1] if c!=' ' else glifo(fonte,'n')[1]*.62)*k+esp for c in t)-esp
def desloca(m,dx,dy): return cv2.warpAffine(m,np.array([[1,0,dx*PX],[0,1,dy*PX]],f4),(W,H))
borra=lambda a,s:cv2.GaussianBlur(a,(0,0),s*PX)
def palmeira(x,y,h):
    """tronco de uma pincelada só e nove folhas, cada uma feita de batidas de pincel"""
    T=[];top=np.array([x+.10*h,y-.70*h]);tr=[(x-.02*h,y),(x+.005*h,y-.26*h),(x+.045*h,y-.50*h),tuple(top)];T.append(pincel(tr,[.088*h,.058*h,.046*h,.040*h],1,.03));F=[];N=[]
    for j,(a,c,q) in enumerate(((-168,.40,.30),(-146,.44,.21),(-118,.40,.12),(-90,.36,.04),(-62,.40,-.12),(-36,.44,-.21),(-12,.41,-.30),(158,.30,.26),(24,.31,-.26))):
        a=math.radians(a);d=np.array([math.cos(a),math.sin(a)]);L=c*h;m=top+d*L*.52+np.array([0,-.05*h]);f=top+d*L*.96+np.array([0,.17*h*(1 if abs(math.cos(a))>.3 else .25)]);u=np.linspace(0,1,17)[:,None];eixo=(1-u)**2*top+2*u*(1-u)*m+u*u*f;F.append(pincel(eixo,[.019*h,.014*h,.004*h],10+j))
        for i in range(2,17):
            if (i*7+j*3)%9==0: continue   # batida que falhou
            t=i/16;p=eixo[i];tg=eixo[i]-eixo[i-1];tg/=np.linalg.norm(tg);c_=(.112*math.sin(math.pi*min(1,t*.80+.14))+.022)*h*(1+.10*math.sin(j*5+i*2.3))
            for s in(-1,1): n=np.array([-tg[1],tg[0]])*s;v=tg*.95+n*.55+np.array([0,.30]);v/=np.linalg.norm(v);e=p+v*c_;meio=p+v*c_*.5+n*.012*h;F.append(pincel([p,meio,e],[.007*h,.0135*h,.0015*h],j*40+i*2+s,.05))
    for i in range(1,12): t=i/12.5;yy=y-.70*h*t;xx=np.interp(t,[0,.37,.71,1],[x-.02*h,x+.005*h,x+.045*h,x+.10*h]);l=np.interp(t,[0,1],[.074,.036])*h/2;N.append(pincel([(xx-l*.9,yy+.004*h),(xx,yy+.017*h),(xx+l*.9,yy-.002*h)],[.004*h,.007*h,.003*h],i))
    return enche(T).astype(f4)/255,soma(F).astype(f4)/255,enche(N).astype(f4)/255
def main():
    Y,X=np.mgrid[0:H,0:W].astype(f4)/PX;v1=ru(.9,1);v2=ru(.22,2);v3=ru(.03,3,3);cerda=ru(.5,4,4,1.6,.012);inc=ru(.030,5,3,1.,1.)
    CR,VD,VC,OC,CO=h2('ecdfbd'),h2('103a2d'),h2('2f6b53'),h2('d08f1f'),h2('b8451f')
    c=np.ones((H,W,3),f4)*CR;c*=(1+.035*(cerda-.5)+.05*(v1-.5))[...,None];alt=.00010*(cerda-.5);rug=np.full((H,W),.40,f4)+.10*(cerda-.5)
    def tinta(m,cor,sem,cobre=.985,dir=(1.,.02),var=.10):   # esmalte sintético: cerda, borda mais cheia, uma demão
        nonlocal c,alt,rug;b=ru(.30,sem,3,*dir);bd=np.clip(m-borra(m,.006),0,1)*2;k=m*(cobre-.045*ss(.55,.95,b))
        c=c*(1-k[...,None])+(cor*(1+var*(b-.5)-.10*bd)[...,None])*k[...,None];alt+=m*.00022+m*(b-.5)*.00012+np.clip(bd,0,1)*.00010;rug=rug*(1-m)+(.34+.14*(b-.5))*m
    # linha de giz do letrista, que sobrou por baixo
    base,topo=1.150,.455
    for y0 in(base,base-.4437,topo-.0): g=np.exp(-((Y-y0-.0012*np.sin(X*1.7))/.0011)**2)*(.28+.5*ru(.05,60+int(y0*9),3))*(X>1.5)*(X<6.95);c*=(1-.20*g)[...,None]
    # moldura: um filete grosso, um fino e a voltinha no canto
    def filete(m0,l,cor,sem):
        n=60;C=[];
        for a,b in(((m0,m0),(LARG-m0,m0)),((LARG-m0,m0),(LARG-m0,ALT-m0)),((LARG-m0,ALT-m0),(m0,ALT-m0)),((m0,ALT-m0),(m0,m0))):
            a,b=np.array(a),np.array(b);d=(b-a)/np.linalg.norm(b-a);a=a+d*.10;b=b-d*.10;u=np.linspace(0,1,n)[:,None];C.append(pincel(onda(a+(b-a)*u,sem+len(C),.0016,.9),[l*.9,l*1.06,l*.94,l*1.04,l*.9],sem,.04))
        for sx,sy in((0,0),(1,0),(1,1),(0,1)):
            o=np.array([m0 if not sx else LARG-m0,m0 if not sy else ALT-m0]);q=np.array([1 if not sx else -1,1 if not sy else -1]);t=np.linspace(0,1,12)[:,None];p0,p1,p2=o+q*[0,.10],o+q*[.10,.10],o+q*[.10,0];C.append(pincel((1-t)**2*p0+2*t*(1-t)*p1+t*t*p2,[l,l],sem+9))
        tinta(soma(C).astype(f4)/255,cor,sem)
    filete(.060,.022,VD,70);filete(.094,.008,CO,80)
    # sol e palmeirinha
    sx,sy=.86,.70;sol=enche([onda(np.stack([sx+.405*np.cos(np.linspace(0,6.283,240)),sy+.405*np.sin(np.linspace(0,6.283,240))],-1),5,.004,.6)]).astype(f4)/255
    faixa=np.zeros((H,W),f4)
    for i,(y0,e) in enumerate(((.80,.010),(.865,.016),(.935,.022),(1.012,.029))): faixa=np.maximum(faixa,enche([pincel(onda(np.stack([np.linspace(sx-.5,sx+.5,30),np.full(30,y0)],-1),90+i,.003,.5),[e,e*1.1,e],90+i,.05)]).astype(f4)/255)
    tinta(sol*(1-faixa),OC,21,dir=(1.,.02));g=ss(sy-.40,sy+.40,Y)*sol*(1-faixa);b=ru(.3,22,3,1.,.03);k=np.clip(g*1.15-.25*b,0,1)*.90;c=c*(1-k[...,None])+CO*(1+.10*(b-.5))[...,None]*k[...,None]
    tr,fo,no=palmeira(.79,1.345,1.10);tinta(np.maximum(tr,fo),VD,24,dir=(.1,.1));tinta(no,CR*.93,25,.9);
    # as duas linhas de letra
    MO,LA='molle-400-italic.ttf','josefin-sans-700-normal.ttf';cap=.715;larg=mede('Palm Lame',MO,cap);xt=1.60+(LARG-.27-1.60-larg)/2;m,fim,on=palavra('Palm Lame',MO,cap,xt,base,400)
    # rabicho: a última letra sai em pincelada por baixo do nome
    rab=enche([pincel([(fim-.06,base-.045),(fim-.02,base+.075),(fim-.75,base+.150),(fim-1.9,base+.128),(xt+2.55,base+.118),(xt+1.35,base+.150)],[.018,.050,.060,.044,.026,.004],7,.03)]).astype(f4)/255
    nome=np.maximum(m,rab);so=nome*0
    for i in range(1,9): np.maximum(so,desloca(nome,-.0036*i,.0036*i),out=so)
    tinta(so*(1-nome),CO,30,dir=(.1,.1));tinta(nome,VD,31,dir=(1.,.05),var=.12)
    ne=ss(.02,.98,nome);d=cv2.distanceTransform((nome>.5).astype(np.uint8),cv2.DIST_L2,5)/PX;ins=ss(.0155,.0185,borra(d,.0008));luz=np.clip(ins-desloca(ins,.0068,.0085),0,1);luz=borra(luz,.0011);luz=ss(.25,.7,luz)*(.50+.5*ss(.35,.62,v2));tinta(luz*m,h2('8fb79a'),33,.80)
    es=.128;t2='RESIDENCIAL';l2=mede(t2,LA,.128,es);r2,_,_=palavra(t2,LA,.128,xt+.90+(larg-.90-l2)/2,.285,700,es,.0016,.12);tinta(r2,CO,34,dir=(.1,.1))
    ass,_,_=palavra('Dirceu Letras  79',"damion-400-normal.ttf",.052,1.74,1.330,820,.001,.0008,.05);tinta(ass,VD,36,.92)
    mask=np.maximum.reduce([nome,so,r2,tr,fo,sol])
    np.save(OUT+'m.npy',np.array(on[7]));print('m do Lame em',on[7],'nome de',round(xt,2),'a',round(fim,2),'largura',round(larg,2))
    limpa=np.clip(c,0,1);Image.fromarray((limpa*255+.5).astype(np.uint8)).resize((2400,500),Image.LANCZOS).save(OUT+'nova.jpg',quality=94)
    # ---------------------------------------------------------------- quarenta e sete anos de sol
    MT=np.zeros((H,W),f4);PRI,FE,FC=h2('8d8a80'),h2('5e2c18'),h2('9a5226')
    des=.10+.14*v1;lum=c.mean(-1,keepdims=True);c=c*(1-des[...,None]*.55)+(lum*.55+CR*.45)*des[...,None]*.55;rug+=.27+.10*v2
    furos=[(x,y) for x in np.arange(.05,LARG,.297) for y in(.028,ALT-.028)]+[(x+s,y) for x in(2.4,4.8) for s in(-.022,.022) for y in np.arange(.17,ALT-.1,.29)]
    d=np.full((H,W),9.,f4)
    for x,y in furos: x0,x1,y0,y1=[int(max(0,q)) for q in((x-.12)*PX,(x+.12)*PX,(y-.12)*PX,(y+.12)*PX)];d[y0:y1,x0:x1]=np.minimum(d[y0:y1,x0:x1],np.hypot(X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y))
    jun=np.minimum(np.abs(X-2.4),np.abs(X-4.8));bor=np.minimum(np.minimum(X,LARG-X),np.minimum(Y,ALT-Y));baixo=ALT-Y
    chance=.50*np.exp(-d/.016)+.34*np.exp(-jun/.010)+.36*np.exp(-bor/.012)+.22*np.exp(-baixo/.05)+.30*ss(.70,.95,v1)*ss(.55,.8,v2);q=.42*v2+.20*v3+.10*inc+chance
    lasca=ss(.800,.812,q);ferr=ss(.885,.905,q);halo=np.clip(borra(ferr,.012)*1.7,0,1)*(1-ferr)
    c=c*(1-lasca[...,None])+PRI*(.86+.28*v3)[...,None]*lasca[...,None];c=c*(1-ferr[...,None])+(FE+(FC-FE)*ss(.35,.7,v3)[...,None])*ferr[...,None];c=c*(1-.50*halo[...,None])+c*FC*1.55*.50*halo[...,None]
    alt-=lasca*.00035;alt+=ferr*(v3-.3)*.0008;rug=rug*(1-lasca)+.72*lasca;rug=rug*(1-ferr)+.92*ferr
    # escorrido: ferrugem do parafuso e sujeira da beira de cima
    def corre(m,L):
        o=m.copy();a=math.exp(-1/(L*PX))
        for y in range(1,H): o[y]=np.maximum(o[y],o[y-1]*a)
        return o
    col=ss(.45,.75,ru(.018,40,2,1.,60.));e=borra(corre(np.clip(ferr,0,1)*col,.16),.0012)*(1-ferr);c=c*(1-(e*.62)[...,None])+c*h2('b0703c')*(e*.62)[...,None]*1.05
    topo_=(Y<.012).astype(f4)*(.55*ss(.35,.85,ru(.16,41,4,1.,60.))+.45*ss(.55,.85,ru(.035,42,3,1.,60.)));e=cv2.GaussianBlur(corre(topo_,.38),(0,0),sigmaX=.0045*PX,sigmaY=.02*PX)*(.35+1.0*v2)*(.6+.7*ru(.35,43,3,.25,1.6));c*=(1-np.clip(e,0,1)[...,None]*np.array([.34,.38,.44],f4))
    c*=(1-.20*np.exp(-Y/.05)*(.5+v2)-.16*np.exp(-baixo/.07)*(.4+v2))[...,None]
    # trinca fina de tinta velha, só na letra e no sol
    tri=np.abs(ru(.045,50,3)-.5);tk=ss(.012,.003,tri)*ss(.45,.7,v1)*mask;c=c*(1-.35*tk[...,None])+PRI*.35*tk[...,None];alt-=tk*.00015
    # a chave: alguém tentou tirar a terceira perna do m e desistiu
    a0,a1=on[7];g=np.random.default_rng(12);risco=np.zeros((H,W),np.uint8);lw=a1-a0
    PER=[(a0+lw*.635,base-.050),(a0+lw*.785,base-.345)]   # pé e ombro da terceira perna
    for i in range(64):
        s=g.beta(1.3,1.5);p=np.array(PER[0])*(1-s)+np.array(PER[1])*s+g.normal(0,[.024,.010]);a=math.radians(g.choice([-64,-60,-68,18])+g.normal(0,9));L=g.uniform(.05,.19)*(1 if i%7 else 1.5);v=np.array([math.cos(a),math.sin(a)])*L/2;b=onda(np.linspace(p-v,p+v,14),900+i,.0022,.10);cv2.polylines(risco,[np.round(b*PX*16).astype(np.int32)],False,int(g.uniform(130,255)),max(1,round(PX*g.uniform(.0011,.0021))),cv2.LINE_AA,4)
    ri=risco.astype(f4)/255;ri*=.55+.6*ru(.02,51,2);ri=np.clip(ri,0,1);fu=ss(.55,.95,ri);aço=h2('b9b6ac');c=c*(1-(ri*.80)[...,None])+(PRI*1.18)*(ri*.80)[...,None];c=c*(1-fu[...,None]*.7)+(aço*.75+FC*.25)*fu[...,None]*.7;alt-=ri*.00030;MT=np.maximum(MT,fu*.6);rug=rug*(1-fu)+.42*fu
    # respingo de passarinho e poeira
    c*=(1-.05*(v3-.5))[...,None];c=np.clip(c,0,1)
    jt=(jun<.0016);c[jt]*=.30;alt[jt]-=.0015
    esc=PX*1.;gx=cv2.Sobel(borra(alt,.0010),cv2.CV_32F,1,0,ksize=3)/8*PX;gy=cv2.Sobel(borra(alt,.0010),cv2.CV_32F,0,1,ksize=3)/8*PX;N=np.stack([-gx,gy,np.ones_like(gx)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    oc=np.clip(1-.35*np.exp(-bor/.02),0,1);sv=lambda a,n,t,q:Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).resize(t,Image.LANCZOS).save(OUT+n,quality=q,subsampling=0)
    sv(c,'T_port_letreiro_cor.jpg',(8192,2048) if W>5000 else (4096,1024),91);sv(N*.5+.5,'T_port_letreiro_normal.jpg',(4096,1024),90);sv(np.stack([oc,np.clip(rug,.05,1),MT],-1),'T_port_letreiro_orm.jpg',(4096,1024),88)
    sv(c,'velha.jpg',(2400,500),94);p=int(on[7][0]*PX-.25*PX);Image.fromarray((c[int(.55*PX):int(1.42*PX),p:p+int(1.5*PX)]*255).astype(np.uint8)).save(OUT+'perto.jpg',quality=92)
if __name__=='__main__': main()
