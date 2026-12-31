from corte5 import *; import prova4 as Q
L,h,w,px,py,lin,g,foto=Q.L,Q.h,Q.w,Q.px,Q.py,Q.lin,Q.g,Q.foto; rn=lambda s,k:(lambda a:a/a.std())(cv2.GaussianBlur(np.random.default_rng(s).standard_normal((h,w)).astype('f4'),(0,0),k))
N1,N3,N8=rn(1,1.2),rn(2,3.),rn(3,8.)
def cena(cort=None,enche=0.,sangue=None,borrao=None,suor_v=None,verm=[],roxo=[],incha=[],torto=0,fecha=0,suor=.6):
    s=lambda q:sum(a*g(*b) for a,*b in q) if q else 0*px
    inc=s(incha); gy,gx=np.gradient(inc); sx=px+gx*9; sy=py+gy*9-fecha*17*g(552,488,40,13)+fecha*9*g(552,508,38,9); sx=sx+torto*(8*g(458,556,22,26)+4.5*g(455,604,38,26)-2.5*g(458,512,14,14))
    A=lin(cv2.remap(foto,sx.astype('f4'),sy.astype('f4'),cv2.INTER_CUBIC)); lum=A.mean(-1); hi=np.clip((lum-.40)/.3,0,1); A*=(1+np.clip((-gx*.35-gy*.9)*3.6,-.3,.3))[...,None]; m=(px>268)&(px<603)
    v=s(verm)*np.clip(1+.22*N8+.12*N3,.2,2)*(1-.5*hi)*m; b=s(roxo)*np.clip(1+.24*N8+.12*N3,.2,2)*(1-.45*hi)*m; A*=np.exp(-v[...,None]*np.array([.06,.72,.62])-b[...,None]*np.array([.62,1.12,.92]))
    e=L(sangue) if sangue is not None else 0*px; o=L(borrao) if borrao is not None else 0*px
    if suor_v is not None: A*=np.exp(-L(suor_v)[...,None]*np.array([1.4,14,13]))
    A*=np.exp(-o[...,None]*np.array([3.6,13,19])*np.clip(1+.25*N1,.3,2)[...,None])
    if cort is not None:
        c=cv2.GaussianBlur(L(cort),(0,0),.8); mc=np.clip(c*5,0,1); bo=cv2.GaussianBlur(mc,(0,0),7)
        ral=np.clip(bo*2.2*(1-mc)*np.clip(.55+.5*N3+.25*N1,0,1.6),0,1); A*=np.exp(-ral[...,None]*np.array([.22,1.05,1.05]))                             # pele ralada e esmagada em volta
        by=np.gradient(cv2.GaussianBlur(mc,(0,0),4.5))[0]; A*=(1+np.clip(by*6,-.30,.35)*(1-mc))[...,None]                                             # beirada inchada
        cy=np.gradient(cv2.GaussianBlur(c,(0,0),3.))[0]; fu=np.clip(c*1.1+.10*N3+.05*N1,0,1)[...,None]; carne=np.array([.36,.075,.058])*(1-fu)**1.3+np.array([.060,.006,.005])*fu**.8; carne*=np.clip(1-cy*9,.35,1.45)[...,None]
        fi=np.clip((N8*.6+N3*.8)-1.25,0,1)*(c>.35); carne=carne*(1-fi[...,None]*.7)+np.array([.30,.10,.08])*fi[...,None]*.7; A=A*(1-mc[...,None])+carne*mc[...,None]
        # o corte enche do fundo para a boca; cheio, a superfície fica abaulada e lisa
        n=np.clip((c-(1-enche*1.02))/.10,0,1) if enche<1 else np.clip(c*9,0,1); brota=np.clip((N3*.7+N1*.35-1.35)*1.6,0,1)*mc*min(enche*3,1)*(enche<.95); n=np.maximum(n,brota)
        if enche>=1:                                                                                # líquido cheio: contorno arredonda (tensão), passa um tico da beirada de baixo
            cheio=np.clip((cv2.GaussianBlur(mc,(0,0),3.2)-.40)/.22,0,1); sob=np.clip((cv2.GaussianBlur(np.roll(mc,4,0),(0,0),3.6)-.42)/.2,0,1); n=np.maximum(cheio,sob)
        n=cv2.GaussianBlur(n,(0,0),.9); di=cv2.distanceTransform((n>.4).astype('u1'),cv2.DIST_L2,5); gro=1-np.exp(-di/5.)                      # fino na beira, grosso no meio
        cor=np.array([.17,.0075,.006])*(1-gro)[...,None]+np.array([.070,.0030,.0028])*gro[...,None]; A=A*(1-n[...,None]*.98)+cor*n[...,None]*.98
        dm=cv2.GaussianBlur(1-(1-np.clip(di/11.,0,1))**2,(0,0),2.2)*6+N8*.10; ny,nx=np.gradient(dm); Nn=np.dstack([-nx*2.0,-ny*2.0,np.ones_like(nx)]); Nn/=np.linalg.norm(Nn,axis=2,keepdims=True)
        for l,q,k in (((-.35,-.75,1.0),150,.34),((.55,-.45,1.0),260,.16)): l=np.array(l)/np.linalg.norm(l); l=l+[0,0,1]; l/=np.linalg.norm(l); A+=(cv2.GaussianBlur((np.clip((Nn*l).sum(-1),0,1)**q*n*np.clip(.35+.75*N8,0,1.2)).astype('f4'),(0,0),.8)*k)[...,None]
        A+=(n*np.clip(-Nn[...,1],0,1)*.007)[...,None]; e=np.where(n>.5,0,e)
    e=e*np.clip(1+.08*N1,.5,1.5); bor=np.clip(e-cv2.GaussianBlur(e,(0,0),3.5),-.1,.1); ee=np.clip(e+bor*.5,0,1); A=A*np.exp(-ee[...,None]*np.array([4.6,24,27]))+np.array([.040,.0018,.0018])*(1-np.exp(-ee*14))[...,None]
    hs=cv2.GaussianBlur(e,(0,0),2.6)*6+cv2.GaussianBlur(lum,(0,0),1.4)*1.6; ny,nx=np.gradient(hs); Nn=np.dstack([-nx*1.5+(px-454)/170*.35,-ny*1.5+(py-600)/420*.2,np.ones_like(nx)]); Nn/=np.linalg.norm(Nn,axis=2,keepdims=True); l=np.array([-.5,-.8,1.1]); l/=np.linalg.norm(l); l+=[0,0,1]; l/=np.linalg.norm(l); A+=(np.clip((Nn*l).sum(-1),0,1)**300*.26*np.clip((e-.10)*6,0,1)*np.clip(.6+.6*N3,0,1.6))[...,None]
    if suor: A+=(np.clip(cv2.GaussianBlur(lum,(0,0),2.)-.42,0,.4)*np.clip(.6+.5*N1,0,2)*suor*.30*m*(py<640))[...,None]
    return (np.clip(A,0,1)**(1/2.2)*255).astype('u1')[...,::-1]
if __name__=='__main__':
    from folhas5 import *; O=np.zeros((H,W),'f4')
    V=[(.9,560,462,32,18),(.6,566,556,28,22)]; R0=[(.25,556,470,28,11)]; R1=[(.50,554,508,28,13),(.35,556,470,30,11)]; I1=[(3.2,556,462,26,13),(2.2,568,556,24,18)]
    k=[cena(c3,0,None,None,None,V,R0,[(1.4,556,462,24,12)]),cena(c3,.55,None,None,None,V,R0,[(1.9,556,462,24,12)],fecha=.08),cena(c3,1,None,None,None,V,R1,[(2.6,556,462,26,13)],fecha=.2),cena(c3,1,S3[0]*rosto,O,VV3*.5,V,R1,I1,fecha=.35),cena(c3,1,np.maximum(S3[0],RE3)*rosto,B3,VV3*1.3,V+[(.8,556,480,36,30)],[(.62,554,508,30,14),(.5,556,470,32,12)],[(3.8,556,462,26,13),(2.8,568,556,24,18)],fecha=.6)]
    a=np.hstack([cv2.resize(q[150:700,840:1180],(396,640),interpolation=2) for q in k])
    VN=[(.9,456,585,26,38),(.5,425,545,30,24)]
    n=[cena(None,0,S1[0]*rosto,B1,None,VN,[(.18,440,515,12,12)]),cena(None,0,S4[0]*rosto,B4,None,[(.9,456,570,30,36)],[(.62,430,514,17,11),(.62,486,514,17,11),(.40,457,545,17,18)],[(3.6,455,548,16,20)],torto=1.25),cena(c5,1,S5[0]*rosto,B5,None,[(1.,457,545,20,22),(.5,456,590,22,26)],[(.35,436,520,12,11),(.30,482,520,12,11),(.25,457,540,14,14)],[(2.2,457,540,14,18)])]
    b=np.hstack([cv2.resize(q[430:1230,400:980],(660,910),interpolation=2) for q in n]); cv2.imwrite('../corte-enche-escorre.jpg',a,[1,92]); cv2.imwrite('../sangue-de-dentro.jpg',b,[1,92])
    todos=np.maximum.reduce([S3[0],S4[0],S4b[0],RE3])*rosto; cv2.imwrite('../fim-de-briga.jpg',cv2.resize(cena(np.maximum(c3,c4),1,todos,np.maximum(B4,B3),VV3*(XX<P(600,600)[0]),V+[(.9,456,570,30,36),(.6,478,712,26,14)],[(.62,554,508,30,14),(.5,556,470,32,12),(.55,430,514,17,11),(.40,457,545,17,18)],[(3.8,556,462,26,13),(3.,568,556,24,18),(3.2,455,548,16,20),(2.4,480,712,20,9)],torto=1.15,fecha=.8)[:1300],None,fx=.8,fy=.8,interpolation=3),[1,92])
