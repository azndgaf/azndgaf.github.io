from cartas import *
def selo(K,V,cx,cy,R,txt):
    """bola de capotão de cordão: número no meio"""
    D=np.hypot(X-cx,Y-cy);b=np.clip(R-D+.5,0,1);def_=np.clip((D-.55*R)/(R*.6)+((X-cx)*.5+(Y-cy)*.6)/R*.45,0,.8);K=K*(1-b)+b*def_;V=V*(1-b);g=lambda q,w:np.clip(w-np.abs(q)+.5,0,1)*b
    yy=(Y-cy)/R;xx=(X-cx)/R;lat=np.abs(yy)>.40+.0*xx
    K=np.maximum.reduce([K,g(D-R+4,5),g((np.abs(yy)-.50+.12*xx**2)*R,3),g((np.abs(xx)-.30-.10*(1-yy**2))*R,3)*(np.abs(yy)>.50-.12*xx**2)]);t=texto(txt,cx,cy,'alfa-slab-one-400-normal',R*.95);co=contorno(t,9);K=K*(1-co);return np.maximum(K,t),V
def velho(img,sd):
    """papel que passou a vida numa caixa de sapato"""
    b=np.minimum.reduce([X,Y,CW-X,CH-Y]);img=img*(1-(.17*np.exp(-b/80)*np.clip(1+.3*ruido(CH,CW,260,sd),.3,2))[...,None]*np.array([.35,.75,1.35],np.float32));fx=np.clip(ruido(CH,CW,7,sd+1)-2.15,0,1)*1.2;img=sup(img,hx('8a5a2a'),np.clip(bl(fx,2),0,.7));img=img*(1+.025*ruido(CH,CW,1.7,sd+2)+.02*ruido(CH,CW,140,sd+3))[...,None];return np.clip(img,0,1)
def frente():
    z=np.load('F_craque.npz');t,c=z['t'],z['c'];pw,ph=1090,1300;t=cv2.resize(t[40:40+int(1300*ph/pw)],(pw,ph),interpolation=cv2.INTER_AREA) if t.shape[0]>=40+int(1300*ph/pw) else cv2.resize(t,(pw,ph),interpolation=cv2.INTER_AREA);c=cv2.resize(c[40:],(pw,ph),interpolation=cv2.INTER_AREA) if 0 else cv2.resize(c[40:40+int(1300*ph/pw)],(pw,ph),interpolation=cv2.INTER_AREA)
    V=np.ones((CH,CW),np.float32);K=np.zeros((CH,CW),np.float32)
    # moldura de chuteira: couro vermelho, pesponto e o cordão que amarra a foto
    ret=lambda x0,y0,x1,y1,r:np.clip(.5-(np.hypot(np.maximum(np.abs(X-(x0+x1)/2)-(x1-x0)/2+r,0),np.maximum(np.abs(Y-(y0+y1)/2)-(y1-y0)/2+r,0))+np.minimum(np.maximum(np.abs(X-(x0+x1)/2)-(x1-x0)/2+r,np.abs(Y-(y0+y1)/2)-(y1-y0)/2+r),0)-r),0,1)
    V=V*ret(48,48,CW-48,CH-48,60);cou=np.clip(.10+.09*ruido(CH,CW,9,3)+.06*ruido(CH,CW,70,4),0,.35);K=cou*V
    pes=(ret(80,80,CW-80,CH-80,46)-ret(90,90,CW-90,CH-90,40));comp=np.where(np.abs((X-756)/660)>np.abs((Y-1056)/960),Y,X);pes=pes*((comp%46)<30);V=V*(1-pes);K=K*(1-pes)
    x0,y0=(CW-pw)//2,175;g=np.zeros((CH,CW),np.float32)
    # picote de retrato: meia-lua por meia-lua
    pq=ret(x0-42,y0-42,x0+pw+42,y0+ph+42,3);u=43.5
    for k in range(int((pw+84)/u)+1):
        for yy in(y0-42,y0+ph+42): pq=pq*(1-np.clip(13-np.hypot(X-(x0-42+k*u+u/4),Y-yy)+.5,0,1)) if False else pq
    dd=np.minimum(np.hypot(((X-(x0-42))%u)-u/2,np.minimum(np.abs(Y-(y0-42)),np.abs(Y-(y0+ph+42)))),np.hypot(np.minimum(np.abs(X-(x0-42)),np.abs(X-(x0+pw+42))),((Y-(y0-42))%u)-u/2));pq=pq*np.clip(dd-13+.5,0,1)
    so=bl(np.roll(pq,(12,9),(0,1)),6)*(1-pq);K=np.clip(K+so*.65*V,0,1);V=V*(1-pq);K=K*(1-pq);K[y0:y0+ph,x0:x0+pw]=t;V[y0:y0+ph,x0:x0+pw]=c
    # ilhós e cordão nos lados
    il=np.zeros_like(K);co=desenha(lambda q:[(q.set_source_rgba(1,1,1,1),q.set_line_width(17),q.set_line_cap(1),q.move_to(a,y),q.line_to(b_,y+h),q.stroke()) for y in range(330,1330,200) for a,b_,h in((130,x0+16,66),(130,x0+16,-66),(CW-130,x0+pw-16,66),(CW-130,x0+pw-16,-66))]);cc=contorno(co,5);K=np.maximum(K*(1-cc),cc*(1-co));V=V*(1-cc)
    for y in range(330,1330,200):
        for x in(130,CW-130): D=np.hypot(X-x,Y-y);K=np.where(D<27,np.clip((D<13)*1.+(D>23)*1.,0,1),K);V=np.where(D<27,0,V)
    # nome: letra de fachada, vermelho no papel com sombra
    fx=ret(118,1545,CW-118,1990,26);V=V*(1-fx);K=K*(1-fx);bor_=ret(118,1545,CW-118,1990,26)-ret(126,1553,CW-126,1982,20);K=np.maximum(K,bor_)
    ap=texto('Meia-Sola',800,1765,'lobster-two-700-italic',270,ang=4,larg=980);so=np.zeros_like(ap)
    for k in range(1,17): so=np.maximum(so,np.roll(ap,(k,k),(0,1)))
    cc=contorno(ap,7);K=np.maximum(K,so*(1-cc));V=np.maximum(V*(1-so),ap);K=K*(1-ap)
    ne=texto('NÉSIO',170,1618,'alfa-slab-one-400-normal',92,anc='lm');K=np.maximum(K,ne);li=texto('zagueiro e sapateiro  ·  Paralelepípedo F. C.  ·  1963',756,1942,'rokkitt-700-normal',56);K=np.maximum(K,li)
    K,V=selo(K,V,1330,1560,104,'14')
    i=imprime(np.clip(K,0,1),np.clip(V,0,1),9.,papel='ecdcb6',desl=(7,-5));return velho(i,5)
def verso():
    K=np.zeros((CH,CW),np.float32);V=np.zeros_like(K);T=lambda *a,**k:texto(*a,**k)
    V=np.maximum(V,((Y>110)&(Y<330)&(X>90)&(X<CW-90)).astype(np.float32));ti=T('Craques da Várzea',756,218,'lobster-two-700-italic',150,larg=1080);V=V*(1-ti)
    K,V=selo(K,V,1370,330,92,'14');K=np.maximum(K,T('NÉSIO “MEIA-SOLA” TRAVASSOS' if 0 else 'NÉSIO, O MEIA-SOLA',100,420,'courier-prime-700-normal',82,anc='lm'))
    L=[('Partidas','214'),('Gols a favor','3'),('Gols contra','3'),('Bolas furadas','61'),('Canelas','parou de contar'),('Expulsões','19'),('   da arquibancada','4'),('Pênalti batido','1'),('   bola','não voltou')];y=530
    for a,b in L:
        K=np.maximum(K,T(a,100,y,'courier-prime-400-normal',66,anc='lm'));K=np.maximum(K,T(b,CW-100,y,'courier-prime-700-normal',66,anc='rm'));K=np.maximum(K,((np.abs(Y-y-40)<1.6)&(X>100)&(X<CW-100)).astype(np.float32)*.9);y+=94
    K=np.maximum(K,T('Na segunda consertava de graça\na chuteira que estragava\nno domingo.',100,1430,'courier-prime-400-normal',70,anc='lt',al='left',sp=16));V=np.maximum(V,((np.abs(Y-1738)<4)&(X>100)&(X<CW-100)).astype(np.float32))
    u=desenha(lambda c:(c.set_source_rgba(1,1,1,1),guarda(c,165,1880,1.05)));V=np.maximum(V,u);K=np.maximum(K,T('Editora Garoa\nSão Paulo · 14 de 60',250,1885,'courier-prime-400-normal',46,anc='lm',al='left'))
    i=imprime(K,V,9.,papel='e4d2a8',desl=(5,-4));i=velho(i,45)
    q=np.hypot(X-1130,Y-1240)+7*ruido(CH,CW,160,8);i=i*(1-(.30*np.exp(-((q-330)/8)**2)+.10*np.exp(-np.abs(q-318)/16)*(q<330))[...,None]*np.array([.5,.8,1.1],np.float32))
    ca=T('é do Júnior.\nnão mexe.',1085,1875,'covered-by-your-grace-400-normal',150,ang=8,sp=-10);i=i*(1-(ca*(.86+.08*ruido(CH,CW,5,3)))[...,None]*(1-hx('2a3f9c')));return np.clip(i,0,1)
if __name__=='__main__': grava('craque_frente.png',frente());grava('craque_verso.png',verso())
