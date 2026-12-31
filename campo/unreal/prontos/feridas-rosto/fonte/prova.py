from ferida import *
C,Bx,I,S=pinta(); K=3.; X0,Y0,X1,Y1=205,345,705,885; foto=cv2.imread('../../../fotos/limpa-ele2.jpg')[...,::-1].astype('f4')/255; h,w=int((Y1-Y0)*K),int((X1-X0)*K); yy,xx=np.mgrid[0:h,0:w].astype('f4'); px,py=xx/K+X0,yy/K+Y0
vx=1024+(px-454.3)*3.46-U0; vy=(np.interp(py,[139,494,636.7,696.7,819,919],[80,1200,1650,1860,2300,2660])-V0).astype('f4'); L=lambda a:cv2.remap(a.astype('f4'),vx.astype('f4'),vy,1,borderValue=0); T=lambda a:cv2.remap(a.astype('f4'),vx.astype('f4'),vy,1,borderValue=1)
lin=lambda c:np.clip(c,0,1)**2.2; g=lambda dx,dy,rx,ry:np.exp(-(((px-dx)/rx)**2+((py-dy)/ry)**2))
def cena(d,t,seco=0.):             # d = pancada somada por parte (0 a 1), t = quanto o sangue já correu por parte
    inc=sum(L(I[k])*d.get(k,0) for k in I); inc=cv2.GaussianBlur(inc,(0,0),6); gy,gx=np.gradient(inc)
    f=d.get('olho',0); n=d.get('quebra',0); sx=px-(-gx*9)*1.0; sy=py-(-gy*9)*1.0
    sy=sy-f*17*g(552,488,40,13)+f*9*g(552,508,38,9); sx=sx+n*(12*g(458,558,24,28)+7*g(455,606,40,26)-4*g(458,512,14,14))
    A=lin(cv2.remap(foto,sx.astype('f4'),sy.astype('f4'),cv2.INTER_CUBIC))
    foto2=cv2.GaussianBlur(A.mean(-1).astype('f4'),(0,0),1.5)
    A*=(1+np.clip((-gx*.35-gy*.9)*4.2,-.4,.4))[...,None]                      # luz no inchaço: vem de cima
    b=sum(L(Bx[k])*d.get('roxo_'+k,d.get(k,0)) for k in Bx); b=b*(1+.22*L(ruido(90,77,5)))+.0; b=np.clip(b,0,1.3)*(px<603); br=np.clip((A.mean(-1)-.42)/.3,0,1); A*=np.exp(-(b*(1-.35*br))[...,None]*np.array([.58,1.18,1.02]))
    e=np.zeros((h,w),'f4')
    for k in S: 
        q=t.get(k,0); e=np.maximum(e,L(S[k].e)*np.clip((q-T(S[k].t))/.05,0,1))
    c=sum(np.clip((L(C[k])-(1-d.get('c_'+k,0)))/max(d.get('c_'+k,0),.01),0,1) for k in C); borda=cv2.GaussianBlur(c,(0,0),5); A*=1+(borda*(1-c)*.9)[...,None]*np.array([.25,-.42,-.38]); cy=np.gradient(cv2.GaussianBlur(c,(0,0),1.6))[0]
    fundo=np.array([.115,.012,.010])*(1+.35*L(ruido(14,5,3)))[...,None]*np.clip(1-cy*7,.35,1.7)[...,None]; mc=np.clip(c*2.6,0,1)[...,None]; A=A*(1-mc)+fundo*mc; e=np.maximum(e,c*.25)
    e=cv2.GaussianBlur(e,(0,0),1.1); sombra=cv2.GaussianBlur(e,(0,0),4); sombra=np.roll(sombra,5,0); A*=(1-.28*np.clip(sombra*2-e*2,0,1))[...,None]
    poro=L(ruido(9,3,2)); A=A*np.exp(-e[...,None]*np.array([3.3,14,14])*(1+.06*poro)[...,None])+np.array([.044,.0017,.0015])*(1-np.exp(-e*9))[...,None]
    es=cv2.GaussianBlur(e,(0,0),2.2); ny,nx=np.gradient(es); f0=foto2; my,mx=np.gradient(f0); N=np.dstack([-nx*11-mx*2.2+(px-454)/150*.40,-ny*11-my*2.2+(py-600)/420*.25,np.ones_like(nx)]); N/=np.linalg.norm(N,axis=2,keepdims=True); M=np.clip((e-.03)*9,0,1)*(1-seco)
    sp=0
    for l,q,k in (((-.55,-.75,1.),170,1.1),((-.30,-.95,1.),60,.16),((.9,-.2,1.),160,.35)): l=np.array(l)/np.linalg.norm(l); l=l+[0,0,1]; l/=np.linalg.norm(l); sp=sp+k*np.clip((N*l).sum(-1),0,1)**q
    A+=(sp*.42*M)[...,None]; return (np.clip(A,0,1)**(1/2.2)*255).astype('u1')[...,::-1]
if __name__=='__main__':
    a=cena(dict(olho=.12,nariz=.25,maca=.15,boca=.1),dict(nariz=.2)); b=cena(dict(olho=.45,nariz=.55,maca=.5,boca=.7,c_supercilio=.75,c_boca=.8),dict(nariz=.5,boca=.35,supercilio=.45)); c=cena(dict(olho=1,nariz=1,maca=.9,boca=1,quebra=1,c_supercilio=1,c_boca=1),dict(nariz=1,boca=1,supercilio=1))
    for i,q in enumerate((a,b,c)): cv2.imwrite('/tmp/f%d.jpg'%i,q,[1,93])
    cv2.imwrite('/tmp/fer.jpg',cv2.resize(np.hstack([a,b,c]),None,fx=.55,fy=.55,interpolation=3),[1,92])
