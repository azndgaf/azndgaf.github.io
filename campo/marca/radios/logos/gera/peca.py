"Peca cheia. python3 peca.py tabaxixe 2.4  (escala 1 = 1600 x 1067; 2.4 = 3840 x 2560)"
import sys, os; import materia as MT; from materia import *; import finais as Fi
from scipy.spatial import cKDTree
K=1.0; W,H=1600,1067
def cfg(k):
    global K,W,H; K=k; W,H=int(round(1600*k)),int(round(1066.667*k))
def m_(g): return masc(g,W,H,2)
def rd(s,seed): 
    "ruido em unidade de desenho: o mesmo desenho em qualquer escala"
    s=s*K; r=np.random.RandomState(seed).randn(int(H/s)+4,int(W/s)+4).astype(np.float32); z=nd.zoom(r,(H/ (r.shape[0]-3),W/(r.shape[1]-3)),order=3)[:H,:W] if s>1.01 else r[:H,:W]; return z/z.std()
def fr(o,seed): 
    z=sum(rd(s,seed+i)*(s/o[0])**.45 for i,s in enumerate(o)); return z/z.std()
def g_(a,s): return G(a,s*K)
def blob(L,s): return L
def grade(): return np.mgrid[0:H,0:W].astype(np.float32)/K
def ret(cel,ang,val):
    y,x=grade(); a=math.radians(ang); u=(x*math.cos(a)+y*math.sin(a))/cel; v=(-x*math.sin(a)+y*math.cos(a))/cel
    d=np.hypot(u-np.floor(u)-.5,v-np.floor(v)-.5); e=.5/(cel*K); return smooth(e,-e,d-.72*np.sqrt(np.clip(val,0,1)))
def desl(g,x,y): return af.translate(g,x*K,y*K)
def bf(g,r,**k): return g.buffer(r*K,**k)
def tb(g,x,y): return tomba(g,x*K,y*K,max(28,int(28*K)))
def tr(g,a,p,s): return treme(g.segmentize(3*K),a*K,p*K,s)

def tabaxixe():
    papel,A,esc,luz='#e6c23a','#c22a33','#161318','#fff3c9'
    d,_=Fi.poe(Fi.tabaxixe(),215*K,150*K,W-400*K,H-330*K); (s,ox,oy)=_
    let=[tr(g,1.2,37,i) for i,g in enumerate(d['letras'])]; fu=tr(d['fumaca'],.9,41,9); pal=U(let); tudo=U(pal,fu); px,py=d['pe'][0]*s+ox,d['pe'][1]*s+oy
    yy,xx=grade(); img=np.ones((H,W,3),np.float32)*rgb(papel); img*=(1+.008*fr((14,5,2),1)+.012*rd(1.2,9))[...,None]
    es=m_(tr(tb(bf(tudo,11),-24,30),1.3,60,4)); falha=1-smooth(1.7,2.6,fr((60,22,8,3),24))*.7; e=es*falha; img=sobre(img,e,esc)
    face=m_(pal); fum=m_(fu); mi=np.maximum(face,fum); img=sobre(img,mi,papel)
    # a brasa: vermelho cheio na letra, que vai abrindo em ponto ate virar papel conforme a fumaca sobe
    b=[v/K for v in pal.bounds]; t=np.clip((yy-b[1])/(b[3]-b[1]),0,1); val=np.clip(.20+t*1.5,0,1)
    dist=np.hypot(xx-px/K,(yy-py/K)); queim=np.clip(1.02-dist/190,0,1)
    r=np.maximum(ret(9,22,val),(t>.52)*1.)*face; r=np.maximum(r,ret(9,22,queim)*fum*(1-face)); img=sobre(img,np.roll(r,(int(3*K),int(3*K)),(0,1))*np.maximum(mi,es)*.97,A)
    # XIXE faz sombra em TABA
    ba=U(let[4:]); som=m_(desl(bf(ba,3),0,-15))*m_(U(let[:4])); img=sobre(img,som*ret(5,45,np.full((H,W),.45)),esc)
    lu=[];so=[]
    for i,g in enumerate(let):
        q=bf(g,-8.5); c=bf(bf(q.difference(desl(q,5.5,8)),-.9),.9); bb=g.bounds; h=bb[3]-bb[1]
        c=c.intersection(box(bb[0],bb[1],bb[2],bb[1]+h*.52)); u=.26+.035*(i*7%4); lu.append(c.difference(box(bb[0]-9,bb[1]+h*u,bb[2]+9,bb[1]+h*(u+.055)))); q=bf(g,-1); so.append(q.difference(desl(q,-7,-8)))
    img=sobre(img,m_(U(so))*face*.9*ret(5,45,np.full((H,W),.62)),esc); img=sobre(img,m_(U(lu))*face,luz)
    q=bf(fu,-1); s=m_(q.difference(desl(q,-10,-12)))*fum; img=sobre(img,s*ret(8,22,np.full((H,W),.42)),A)
    q=bf(fu,-7); c=bf(bf(q.difference(desl(q,4,6)),-.7),.7); img=sobre(img,m_(c)*fum*.9,luz)
    # vida: dobra da capa, canto branco, poeira
    n=fr((90,30,9,3),7)
    for kx in (.21,.655):
        x=1600*kx+5*np.sin(yy/170); m=np.exp(-((xx-x)/1.3)**2)*smooth(-.3,1.4,n); img=sobre(img,m*.8,'#f3ecdc'); img*=(1-.07*np.exp(-((xx-x-7)/9)**2))[...,None]
    bd=np.minimum(np.minimum(xx,1600-xx),np.minimum(yy,H/K-yy)); img=sobre(img,smooth(1.1,2.0,n*.5+np.exp(-bd/12)*2.0)*.85,'#efe7d6'); img=sobre(img,smooth(3.2,3.7,rd(2,8))*.55,'#f4ecdc')
    return np.clip(img*(1+.018*rd(1,4))[...,None],0,1)

def puff(img,lst,luzc,somc,seed):
    "fumaca de aerografo: disco macio por cima de disco macio, claro onde a letra ilumina"
    r=np.random.RandomState(seed); n=fr((60,24,10),seed)
    for (x,y,R,al,quente) in lst:
        x,y,R=x*K,y*K,R*K; x0,x1,y0,y1=[int(v) for v in (max(0,x-R),min(W,x+R),max(0,y-R),min(H,y+R))]
        if x1-x0<2 or y1-y0<2: continue
        v,u=np.mgrid[y0:y1,x0:x1].astype(np.float32); u=(u-x)/R; v=(v-y)/R; nn=n[y0:y1,x0:x1]; dd=np.hypot(u,v)+.10*nn; a=smooth(1,.25,dd)*al
        l=np.clip(.45-.55*v+.25*u*quente+.06*nn,0,1)[...,None]; c=rgb(somc)*(1-l)+rgb(luzc)*l; img[y0:y1,x0:x1]=img[y0:y1,x0:x1]*(1-a[...,None])+c*a[...,None]
    return img
def fios(img,curva,larg,cor,forca,seed,n=46):
    "borracha: feixe de fios finos em paralelo, cada um com sua falha; curva = pontos (x,y)"
    from traco import _cr
    c=_cr(np.array(curva,float),60); L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; t=cKDTree(c*K); x0,y0=(c.min(0)-larg)*K; x1,y1=(c.max(0)+larg)*K; x0,y0=int(max(0,x0)),int(max(0,y0)); x1,y1=int(min(W,x1)),int(min(H,y1))
    v,u=np.mgrid[y0:y1,x0:x1]; d,i=t.query(np.c_[u.ravel(),v.ravel()],distance_upper_bound=larg*K); i=np.minimum(i,len(c)-1); tg=np.gradient(c,axis=0); tg/=np.hypot(*tg.T)[:,None]
    of=((u.ravel()/K-c[i,0])*-tg[i,1]+(v.ravel()/K-c[i,1])*tg[i,0]); w=larg*.5; q=of/w; s=L[i]
    R=np.random.RandomState(seed); tex=G(R.randn(n,int(L[-1]/16)+3),(.5,2.2)); tex/=tex.std(); a=nd.map_coordinates(tex,[np.clip((q+1)/2*(n-1),0,n-1),s/16],order=1)
    fo=R.rand(n); lin=np.interp(np.clip((q+1)/2*(n-1),0,n-1),np.arange(n),fo)
    m=smooth(1.02,.86,np.abs(q))*np.clip(.62+.34*a+.35*(lin-.5),0,1)*smooth(0,L[-1]*.16,s)*smooth(L[-1],L[-1]*.90,s)*np.isfinite(d); M=m.reshape(u.shape)*forca
    M=M*(.80+.20*np.clip(rd(1.6,seed+9)[y0:y1,x0:x1]+.6,0,1)); img[y0:y1,x0:x1]=img[y0:y1,x0:x1]*(1-M[...,None])+rgb(cor)*M[...,None]; return img
BRASA=[(0,'#180406'),(.18,'#7a0f12'),(.34,'#f0571d'),(.46,'#ffe9a8'),(.49,'#fffbe8'),(.508,'#0a0508'),(.60,'#1f2338'),(.73,'#54638c'),(.86,'#b9c9e4'),(.96,'#ffffff'),(1,'#ffffff')]
def cromo(L,ramp,bis,seed):
    img=np.zeros((H,W,3),np.float32); A=np.zeros((H,W),np.float32); yy,xx=grade(); on=fr((180,70),seed)
    for i,g in enumerate(L):
        b=g.bounds; p=20*K; x0,y0,x1,y1=int(max(0,b[0]-p)),int(max(0,b[1]-p)),int(min(W,b[2]+p)),int(min(H,b[3]+p)); w,h=x1-x0,y1-y0; gg=af.translate(g,-x0,-y0)
        m=masc(gg,w,h,2); hu=masc(gg.convex_hull,w,h,2)>.5; cols=np.flatnonzero(hu.any(0)); X=np.arange(w); top=np.interp(X,cols,hu.argmax(0)[cols]); bot=np.interp(X,cols,(h-1-hu[::-1].argmax(0))[cols]); Y,Xx=np.mgrid[0:h,0:w].astype(np.float32)
        t=(Y-top[None])/np.maximum(bot-top,1)[None]; F2=Folha(w*2,h*2,'#000000'); F2.c.scale(2,2); F2.poe(gg,'#ffffff'); d=G(nd.distance_transform_edt(F2.np()[...,0]>127).astype(np.float32),1.6*K).reshape(h,2,w,2).mean((1,3))/2/K; d=G(d,1.2*K)
        bi=min(bis,max(4,(b[3]-b[1])/K*.052)); al=G(np.minimum(d,bi),2.4*K); gy,gx=np.gradient(al); gy*=K; gx*=K; cur=G(d,6*K); cy,cx=np.gradient(cur); cy*=K; cx*=K; o=on[y0:y1,x0:x1]
        tt=.5+(t-.5)*.92+.028*np.sin((Xx+x0)/K/83+i*1.3)+.016*o+.10*cy-.06*cx; face=rampa(np.clip(tt,0,1),ramp)
        lum=np.clip(.5+.60*(gy*.85+gx*.55),0,1); cha=rampa(np.clip(1-lum*.98+.02*o,0,1),[(0,'#ffffff'),(.16,'#fff2e4'),(.32,'#c9a99a'),(.47,'#4a3440'),(.62,'#0c0a10'),(.80,'#2f1a1c'),(.92,'#a34a22'),(1,'#ffb070')])
        q=smooth(bi*.86,bi*.66,d)[...,None]; c=face*(1-q)+cha*q; fio=np.exp(-((d-bi*.9)/1.2)**2); c=c+(1-c)*(fio*smooth(.35,.75,lum))[...,None]*.95; c=c*(1-.8*(fio*smooth(.55,.25,lum))[...,None])
        # risquinho de lixa e ponto de poeira: cromado de verdade tem uso
        img[y0:y1,x0:x1]=sobre(img[y0:y1,x0:x1],m,c); A[y0:y1,x0:x1]=np.maximum(A[y0:y1,x0:x1],m)
    return img,A
def estrela(img,x,y,r,rot=.12):
    yy,xx=grade(); dx,dy=xx-x,yy-y; a,b=dx*math.cos(rot)+dy*math.sin(rot),-dx*math.sin(rot)+dy*math.cos(rot)
    ray=lambda u,v,R,w: np.exp(-(np.abs(v)/(w*np.clip(1-np.abs(u)/R,.02,1)))**1.4)*(np.abs(u)<R)*np.clip(1-np.abs(u)/R,0,1)**.6
    h=np.clip(ray(b,a,r,3.2)+ray(a,b,r*.72,2.8)+.7*np.exp(-(np.hypot(dx,dy)/(r*.09))**2)+.30*np.exp(-np.hypot(dx,dy)/(r*.32)),0,1); return img+(1-img)*h[...,None]
def zeroacem():
    d,_=Fi.poe(Fi.zero(),235*K,95*K,W-470*K,H-335*K); L=d['letras']; pal=U(L); b=[v/K for v in pal.bounds]; ch=b[3]; yy,xx=grade()
    # asfalto molhado de luz: chao so embaixo, noite em cima
    gr=.55*rd(1.6,3)+.45*rd(3.2,4)+.35*rd(1,5); pf=np.clip((yy-ch+70)/ (H/K-ch+70),0,1); cu=np.exp(-((xx-900)/620)**2)
    chao=np.array([.215,.195,.20],np.float32)*(.60+.55*cu)[...,None]*(1+.17*gr*(.35+pf))[...,None]+rgb('#ff5a1c')*(.30*cu*np.exp(-np.maximum(yy-ch,0)/70))[...,None]
    ceu=rampa(np.clip(np.hypot((xx-1010)/980,(yy-ch)/760),0,1),[(0,'#3a1d1a'),(.35,'#1c1216'),(1,'#070609')]); hz=smooth(ch-58,ch-2,yy); img=ceu*(1-hz[...,None])+chao*hz[...,None]
    for c,w,f,s in (([(-60,ch+165),(300,ch+128),(700,ch+74),(1060,ch+40),(1330,ch+20)],62,.93,3),([(-60,ch+262),(360,ch+214),(800,ch+134),(1180,ch+78),(1420,ch+30)],84,.96,5),([(1700,ch+215),(1340,ch+232),(1010,ch+190),(840,ch+120),(960,ch+58)],50,.55,8)): img=fios(img,c,w,'#0a0607',f,s)
    h=np.clip(g_(m_(bf(pal,24)),40)*(1+.16*rd(1,8)+.10*rd(2,9)),0,1); img=sobre(img,np.clip(h*1.1,0,1)*.92*(1-.55*smooth(ch,ch+60,yy)),'#ff4a12')
    r=np.random.RandomState(12); lst=[]
    for i in range(230):
        u=r.rand(); x=60+u*1420; al=(18+70*u**1.6); y=ch+16-r.rand()**1.7*al*1.15+8*r.randn(); lst.append((x,y,(26+70*r.rand()*(.5+u))*(.8),.10+.10*r.rand(),1))
    img=puff(img,lst,'#ffb98a','#3a1a18',4)
    img=sobre(img,np.clip(g_(m_(bf(desl(pal,12,22),8)),9),0,1)*.85,'#050308'); img=sobre(img,m_(tb(bf(pal,11,join_style=2,mitre_limit=2.5),9,14)),'#07070c')
    c,A=cromo(L,BRASA,14,8); img=sobre(img,A,c); br=np.clip(img.min(-1)-.86,0,1)/.14*A; img=img+(1-img)*np.clip(g_(br,8)*.5+g_(br,26)*.32,0,1)[...,None]
    # fumaca da frente: come o pe das letras
    lst=[]
    for i in range(150):
        u=r.rand()**.8; x=150+u*1330; y=ch+34-r.rand()**2*(10+46*u)+10*r.randn(); lst.append((x,y,(20+58*r.rand()*(.4+u))*.85,.07+.09*r.rand(),1))
    img=puff(img,lst,'#ffd0ab','#4a2320',9); e=L[-1].bounds; img=estrela(img,e[2]/K-20,e[1]/K+20,165)
    return np.clip(img*(1+.028*rd(1,7)+.010*rd(2,8))[...,None],0,1)

def matadouro():
    d,(s,ox,oy)=Fi.poe(Fi.matadouro(),250*K,38*K,W-500*K,H-76*K); yy,xx=grade(); cam=[d[n] for n in ('nome','avesso','chifre','espinho','orelha','cara','seis')]
    def tinta_(g,sd): m=m_(g); return smooth(.42,.58,g_(m,.9)+.045*(rd(3,sd)*.6+rd(7,sd+1)*.5))
    tot=tinta_(U(cam),3); cz=np.hypot((xx-800)/900,(yy-560)/620); img=rampa(np.clip(cz,0,1),[(0,'#2a1714'),(.45,'#150c0b'),(1,'#060404')])*(1+.05*fr((5,2),6))[...,None]
    img=sobre(img,g_(m_(af.translate(U(cam),14*K,22*K)),10)*.75,'#030202'); img=sobre(img,g_(tot,20)*.32,'#5a1710')
    F2=Folha(W,H,'#000000'); dt=g_(nd.distance_transform_edt(tot>.5).astype(np.float32)/K,1.3)*(tot>.02)
    al=np.sqrt(np.clip(dt,0,26)*52-np.clip(dt,0,26)**2)*.62; po=fr((9,4),31); al=g_(al,1.7)+.045*np.clip(rd(2.6,33),-2,2)*smooth(1,5,dt)+.5*np.clip(fr((26,12),35),-1.5,1.5)*smooth(2,8,dt)
    gy,gx=np.gradient(al); gy*=K; gx*=K; nz=1/np.sqrt(1+gx**2+gy**2); lx,ly,lz=-.45,-.70,.56; dif=np.clip((-gx*lx-gy*ly+lz)*nz,0,1); ref=np.clip((gx*.5-gy*-.35)*nz*.5+.10,0,1)
    osso=rampa(np.clip(.52+.16*fr((70,24,8),9)+.05*po,0,1),[(0,'#a98a5e'),(.40,'#dcc79f'),(.72,'#f0e4c8'),(1,'#fbf5e6')])
    # chifre: anel na base, veio no comprido, ponta preta. parametro ao longo do eixo
    ex=np.array([(x*s+ox,y*s+oy) for x,y,_w in d['eixo']]); from traco import _cr
    cu=_cr(ex,40); cx=d['cx']*s+ox; tch=m_(d['chifre'])>.4; Yc,Xc=np.nonzero(tch); xm=np.where(Xc>cx,2*cx-Xc,Xc); dd,ii=cKDTree(cu).query(np.c_[xm,Yc]); tg=np.gradient(cu,axis=0); of=(xm-cu[ii,0])*tg[ii,1]-(Yc-cu[ii,1])*tg[ii,0]; of/=np.hypot(*tg[ii].T); pr=np.full((H,W),-1,np.float32); pr[Yc,Xc]=ii/len(cu); oo=np.zeros((H,W),np.float32); oo[Yc,Xc]=of/K
    no=m_(U(d['nome'],d['cara'],d['orelha']))>.5; ic=(pr>=0)&~(no&(pr<.10)); pc=np.where(ic,pr,0)
    cor=rampa(np.clip(pc+.05*fr((40,12),17),0,1),[(0,'#cdb58c'),(.10,'#a58a64'),(.26,'#7d6650'),(.52,'#4a3f39'),(.80,'#2b2625'),(1,'#1c1a1b')]); osso=np.where(ic[...,None],cor,osso)
    vei=nd.zoom(np.random.RandomState(5).randn(1,90),(1,1)); vv=np.interp(oo+45,np.arange(90),G(vei[0],.6)); an=np.sin(pc*150+oo*.10+.8*po)*smooth(.42,.05,pc)
    dif=np.where(ic,np.clip(dif*(1+.20*vv+.30*an),0,1.3),dif); esp_=np.where(ic,np.clip(dif,0,1)**7*.75,np.clip(dif,0,1)**14*.18)
    rac=np.exp(-(np.abs(fr((46,17),41))/.035)**1.2)*smooth(2.5,6,dt)*smooth(.2,1.1,fr((120,60),44))*(~ic); po2=smooth(1.9,2.4,rd(2.4,51))*smooth(3,7,dt)*(~ic)
    c=osso*(.20+1.12*dif)[...,None]*(1-.62*rac-.45*po2)[...,None]; c=c*(.55+.45*smooth(0,4.5,dt))[...,None]+esp_[...,None]*np.array([1,.95,.86]); c+=ref[...,None]*np.array([.34,.07,.04])*.6
    c*=np.where(m_(d['avesso'])*(1-m_(d['nome']))>.5,.55,1)[...,None]
    img=sobre(img,tot,np.clip(c,0,1)); return np.clip(img*(1+.022*rd(1,2))[...,None],0,1)
if __name__=='__main__':
    n=sys.argv[1]; cfg(float(sys.argv[2])); im=globals()[n](); salva(im,sys.argv[3],94)
