from escorre import *; import sys
K=3.; X0,Y0,X1,Y1=225,370,685,850; foto=cv2.imread('../../../fotos/limpa-ele2.jpg')[...,::-1].astype('f4')/255; h,w=int((Y1-Y0)*K),int((X1-X0)*K); yy,xx=np.mgrid[0:h,0:w].astype('f4'); px,py=xx/K+X0,yy/K+Y0
vx=(1024+(px-454.3)*3.46-U0).astype('f4'); vy=(np.interp(py,[139,494,636.7,696.7,819,919],[80,1200,1650,1860,2300,2660])-V0).astype('f4'); L=lambda a:cv2.remap(a.astype('f4'),vx,vy,1,borderValue=0); g=lambda dx,dy,rx,ry:np.exp(-(((px-dx)/rx)**2+((py-dy)/ry)**2)); lin=lambda c:np.clip(c,0,1)**2.2
grao=np.random.default_rng(3).standard_normal((h,w)).astype('f4'); poro=cv2.GaussianBlur(grao,(0,0),1.6); poro/=poro.std()
def cena(verm=[],roxo=[],incha=[],torto=0,fecha=0,cort=None,fresco=None,velho=None,suor=.5):
    s=lambda q:sum(a*g(*b) for a,*b in q) if q else 0*px
    inc=s(incha); gy,gx=np.gradient(inc); sx=px+gx*9; sy=py+gy*9; sy=sy-fecha*17*g(552,488,40,13)+fecha*9*g(552,508,38,9); sx=sx+torto*(8*g(458,556,22,26)+4.5*g(455,604,38,26)-2.5*g(458,512,14,14))
    A=lin(cv2.remap(foto,sx.astype('f4'),sy.astype('f4'),cv2.INTER_CUBIC)); lum=A.mean(-1); hi=np.clip((lum-.40)/.3,0,1); A*=(1+np.clip((-gx*.35-gy*.9)*3.6,-.3,.3))[...,None]
    n1=cv2.resize(np.random.default_rng(9).standard_normal((h//40,w//40)).astype('f4'),(w,h),interpolation=2); n2=cv2.resize(np.random.default_rng(10).standard_normal((h//9,w//9)).astype('f4'),(w,h),interpolation=2)
    m=(px>268)&(px<600); v=s(verm)*np.clip(1+.30*n1+.16*n2,.2,2)*(1-.5*hi)*m; b=s(roxo)*np.clip(1+.32*n1+.14*n2,.2,2)*(1-.45*hi)*m
    A*=np.exp(-v[...,None]*np.array([.06,.72,.62])-b[...,None]*np.array([.62,1.12,.92]))
    e=L(fresco) if fresco is not None else 0*px; o=L(velho) if velho is not None else 0*px; e=e*np.clip(1+.10*poro,.5,1.5)
    if cort is not None:
        c=cv2.GaussianBlur(L(cort),(0,0),1.); mc=np.clip(c*3.2,0,1); bo=cv2.GaussianBlur(mc,(0,0),9)
        A*=np.exp(-(bo*(1-mc)*1.5)[...,None]*np.array([.12,.95,.85])); by,bx=np.gradient(cv2.GaussianBlur(mc,(0,0),4.)); A*=(1+np.clip(by*7,-.35,.45)*(1-mc))[...,None]      # beirada levantada
        fib=cv2.GaussianBlur(np.random.default_rng(21).standard_normal((h,w)).astype('f4'),(0,0),sigmaX=1.5,sigmaY=5); fib/=fib.std(); cy=np.gradient(cv2.GaussianBlur(c,(0,0),2.5))[0]
        fu=np.clip(c+fib*.05,0,1)[...,None]; carne=np.array([.30,.045,.035])*(1-fu)+np.array([.040,.004,.004])*fu; carne=carne*np.clip(1-cy*11,.35,1.7)[...,None]*np.clip(1+.22*fib,.5,1.6)[...,None]; A=A*(1-mc[...,None])+carne*mc[...,None]
        br=np.clip(-cy*16+fib*.5-.75,0,1)*mc; A+=(br*.20)[...,None]; e=np.where(mc>.35,e*.22,e)
    A*=np.exp(-o[...,None]*np.array([3.6,13,19])*np.clip(1+.25*poro,.3,2)[...,None])                                    # velho e esfregado: puxa para o marrom
    bor=np.clip(e-cv2.GaussianBlur(e,(0,0),3.5),-.1,.1); ee=np.clip(e+bor*.5,0,1)
    A=A*np.exp(-ee[...,None]*np.array([5.0,24,27]))+np.array([.034,.0016,.0016])*(1-np.exp(-ee*14))[...,None]
    hs=cv2.GaussianBlur(e,(0,0),2.6)*6+cv2.GaussianBlur(lum,(0,0),1.4)*1.6+poro*.035; ny,nx=np.gradient(hs); N=np.dstack([-nx*1.5+(px-454)/170*.35,-ny*1.5+(py-600)/420*.2,np.ones_like(nx)]); N/=np.linalg.norm(N,axis=2,keepdims=True); l=np.array([-.5,-.8,1.1]); l/=np.linalg.norm(l); l+=[0,0,1]; l/=np.linalg.norm(l); l2=np.array([.7,-.5,1.1]); l2/=np.linalg.norm(l2); l2+=[0,0,1]; l2/=np.linalg.norm(l2)
    M=np.clip((e-.10)*6,0,1); sp=np.clip((N*l).sum(-1),0,1)**420*.30+np.clip((N*l2).sum(-1),0,1)**500*.12; A+=(sp*M*np.clip(.6+.7*n2,0,1.6))[...,None]
    if suor: A+=(np.clip(cv2.GaussianBlur(lum,(0,0),2.)-.42,0,.4)*np.clip(.6+.5*poro,0,2)*suor*.30*m*(py<640))[...,None]*np.array([1,.97,.93])
    return (np.clip(A,0,1)**(1/2.2)*255).astype('u1')[...,::-1]
if __name__=='__main__':
    from folhas4 import *
    um=lambda *q:np.maximum.reduce([a[0] for a in q])
    q1=cena(verm=[(1.0,456,585,24,38),(.45,425,545,26,20),(.35,490,560,22,18)],suor=.8)
    q2=cena(verm=[(.9,456,585,26,38),(.5,425,545,30,24)],roxo=[(.18,440,515,12,12)],fresco=um(S1),velho=V1,suor=.8)
    q3=cena(verm=[(.9,560,462,34,18),(.7,566,560,30,24),(.3,456,585,24,34)],roxo=[(.50,554,508,28,13),(.30,556,470,30,11)],incha=[(3.4,556,466,24,11),(2.6,568,556,24,18)],fecha=.42,cort=c3,fresco=um(S3)*rosto,velho=V3,suor=1.)
    q4=cena(verm=[(.9,456,580,34,40),(.8,560,470,36,20),(.7,566,560,32,26),(.5,478,712,26,14)],roxo=[(.55,458,520,20,12),(.62,428,512,16,10),(.72,552,508,32,15),(.45,556,470,32,12),(.25,456,560,18,20)],incha=[(4.4,556,466,26,12),(3.6,568,556,26,20),(2.4,456,548,17,24),(2.4,480,712,20,9)],torto=1,fecha=.85,cort=np.maximum(c3,c4),fresco=um(S3,S4,S4b)*rosto,velho=V4,suor=1.)
    q5=cena(verm=[(1.,457,545,20,22),(.5,456,590,22,26)],roxo=[(.35,436,520,12,11),(.30,482,520,12,11),(.25,457,540,14,14)],incha=[(2.2,457,540,14,18)],cort=c5,fresco=S5[0]*rosto,velho=V5,suor=.8); q6=cena(verm=[(1.,456,560,28,34),(.4,560,540,26,20)],roxo=[(.62,430,514,17,11),(.62,486,514,17,11),(.40,457,540,17,18)],incha=[(3.4,455,545,16,20)],torto=1.25,cort=c5,fresco=np.maximum(S5[0],S4[0])*rosto,velho=np.maximum(V4,V5),suor=1.); cv2.imwrite('../ponte-do-nariz.jpg',cv2.resize(np.hstack([q5[:1290],q6[:1290]]),None,fx=.72,fy=.72,interpolation=3),[1,91])
    for i,q in enumerate((q1,q2,q3,q4)): cv2.imwrite('/tmp/s%d.jpg'%i,q,[1,94])
    cv2.imwrite('../quatro-motivos.jpg',cv2.resize(np.vstack([np.hstack([q1[:1290],q2[:1290]]),np.hstack([q3[:1290],q4[:1290]])]),None,fx=.72,fy=.72,interpolation=3),[1,90]); cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack([q1,q2]),np.hstack([q3,q4])]),[1,92])
