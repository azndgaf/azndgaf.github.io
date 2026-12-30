# couro da jaqueta dele: trama de poro, vinco que nasce do caimento, quina gasta com causa, remendo
from pinta import *
def trama_couro(n=1536,lado=.06):
    """quadro de 6 cm que repete: poligono de poro, em dois tamanhos, e o pelo que ja saiu"""
    r=np.random.default_rng(12);H=np.zeros((n,n),'f')
    yy,xx=np.mgrid[0:n,0:n]/n
    q=np.stack([xx+.0016*np.sin(2*np.pi*(3*yy+xx)),yy+.0016*np.sin(2*np.pi*(2*xx-yy))],-1).reshape(-1,2)%1
    for cel,am in((.95*mm,1.),(2.6*mm,.45)):
        m=int((lado/cel)**2);p=r.random((m,2))
        # espalha melhor (relaxa duas vezes)
        for _ in range(3):
            P=np.concatenate([p+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);d,i=cKDTree(P).query(p,k=7);v=(p[:,None]-P[i[:,1:]]);w=np.exp(-(d[:,1:]/(cel/lado*.8))**2);p=(p+(v*w[...,None]).sum(1)*.35)%1
        P=np.concatenate([p+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);d,i=cKDTree(P).query(q,k=2,workers=2);e=(d[:,1]-d[:,0])*lado/cel
        dome=ss(0,.42,e)*(.75+.25*np.tile(r.random(m),9)[i[:,0]]);H+=am*dome.reshape(n,n)
    po=r.random((900,2));P=np.concatenate([po+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);d,_=cKDTree(P).query(np.stack([xx,yy],-1).reshape(-1,2));H-=.9*np.exp(-(d.reshape(n,n)*lado/(.16*mm))**2)
    H=gaussian_filter(H,1.2,mode='wrap')*.115 # mm
    e=n/lado*mm;gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2*e;gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2*e;N=np.stack([-gx,-gy,np.ones_like(gx)],-1);N/=np.linalg.norm(N,axis=2)[...,None]
    Image.fromarray(((N*.5+.5)*255+.5).astype(np.uint8)[::-1]).save(OUT+'det_couro2.png');c=np.clip(.5+(H-H.mean())/H.std()*.10,0,1);Image.fromarray((c*255).astype(np.uint8)[::-1]).save(OUT+'detcor_couro2.png')
def campo_dobra(s):
    """direcao e forca da dobra, medidas na malha simulada, no plano do molde"""
    d=s.d;f=d['f'];uv=d['uv'];N=d['N'][d['inv']];X=d['X'][d['inv']];e1,e2=uv[f[:,1]]-uv[f[:,0]],uv[f[:,2]]-uv[f[:,0]];de=cr2(e1,e2);ok=abs(de)>1e-10
    D=lambda A:(((A[f[:,1]]-A[f[:,0]])*e2[:,1:]-(A[f[:,2]]-A[f[:,0]])*e1[:,1:])/de[:,None],(-(A[f[:,1]]-A[f[:,0]])*e2[:,:1]+(A[f[:,2]]-A[f[:,0]])*e1[:,:1])/de[:,None])
    Xu,Xv=D(X);Nu,Nv=D(N);a=(Nu*Xu).sum(1);b=.5*((Nu*Xv).sum(1)+(Nv*Xu).sum(1));c=(Nv*Xv).sum(1);T=np.c_[a,b,c];T[~ok]=0
    n=len(uv);w=abs(de);M=np.c_[[np.bincount(f.ravel(),np.repeat(T[:,k]*w,3),n)/np.maximum(np.bincount(f.ravel(),np.repeat(w,3),n),1e-12) for k in range(3)]].T
    I=np.r_[f[:,0],f[:,1],f[:,2]];J=np.r_[f[:,1],f[:,2],f[:,0]];I,J=np.r_[I,J],np.r_[J,I];g=np.bincount(I,minlength=n)[:,None]
    for _ in range(6):M=.5*M+.5*np.c_[[np.bincount(I,M[J,k],n) for k in range(3)]].T/g
    dif=(M[:,0]-M[:,2])/2;R=np.hypot(dif,M[:,1]);me=(M[:,0]+M[:,2])/2;k1=me+R;k2=me-R;ma=np.maximum(abs(k1),abs(k2));sg=np.where(abs(k1)>=abs(k2),1,-1);co,se=sg*dif/(R+1e-9),sg*M[:,1]/(R+1e-9) # angulo dobrado da direcao de maior curvatura
    U=(uv+np.array([s.off[p] for p in s.ordem])[d['pn']])/s.L;r,_=s.raster(U,f,np.c_[co*R,se*R,ma,np.where(sg>0,k1,k2)]);return r
def pinta(T):
    k=jaqueta.ELE;s=P_('ele_jaqueta',T);s.base();s.limpa();e=s.esc*mm;lc=dict(passo=3.4,larg=.36,alt=.34,afunda=.55);Z=lambda:np.zeros_like(s.h);uso=Z();roc=Z();cot=Z()
    L1=jaqueta._cot if hasattr(jaqueta,'_cot') else .371
    franze=lambda p,a,ate=16,am=.30:None
    def franze(p,a,ate=15,am=.26):
        d,ar=s.dist(p,a);sl=s.d[p];q=d/mm;ph=s.n1[sl]*2.2;s.h[sl]+=am*np.sin(2*np.pi*(ar/mm)/8.5+ph)*ss(ate,3,q)*ss(.5,3,q)
    def gasta(p,a,l=2.2,f=1.):d,_=s.dist(p,a);sl=s.d[p];uso[sl]=np.maximum(uso[sl],f*np.exp(-(d/mm/l)**1.4))
    def fxz(p,c,L=.0085):
        t=np.asarray(c,float);v=t[-1]-t[0];n=np.array([-v[1],v[0]])/np.linalg.norm(v);w=v/np.linalg.norm(v)*.004;po=np.r_[t[:1]+n*L-w,t[-1:]+n*L+w,t[-1:]-n*L+w,t[:1]-n*L-w];d=s.bolso(p,po,1.1,(2.2,),**lc);s.zip_(p,t,4.2,1.5);sl=s.d[p];uso[sl]=np.maximum(uso[sl],.95*np.exp(-((d-.4)/1.5)**2))
    for p in s.ordem:
        sl,X,Y=s.janela(p);sx=-1 if p.endswith('-') else 1;x=X*sx;q=lambda c:np.asarray(c,float)*[sx,1]
        if p.startswith('frente'):
            for a in('lat','cava','ombro','gola'):s.costura(p,a,8,.6,1.1);franze(p,a)
            s.beira(p,'barra',26,1.2,(23.5,),**lc);franze(p,'barra',40,.22);s.beira(p,'centro',13,.9,(11,),**lc);franze(p,'centro',26,.16);s.ponto(p,'ombro',2.2,**lc);gasta(p,'barra',2.6,.9);gasta(p,'centro',1.6,.55)
            c=q([(-.01,-.172),(.08,-.176),(.2,-.186),(.32,-.196)]);s.linha_(p,c,(2.2,),lado=-sx,esp=.9,**lc)
            t=np.linspace(0,1,40)[:,None]
            if p=='frente-':fxz(p,q(np.array([(.062,-.262)])*(1-t)+np.array([(.168,-.222)])*t))
            y0=-k['comp']*.65;fxz(p,q(np.array([(.142,y0)])*(1-t)+np.array([(.186,y0-.136)])*t))
            # mao entra e sai do bolso: mancha lisa em volta
            roc[sl]=np.maximum(roc[sl],np.exp(-((x-.150)/.030)**2-((Y-y0+.05)/.055)**2)*.7)
        elif p=='costas':
            for a in('lat+','lat-','cava+','cava-','ombro+','ombro-','gola'):s.costura(p,a,8,.6,1.1);franze(p,a)
            s.beira(p,'barra',26,1.2,(23.5,),**lc);franze(p,'barra',40,.22);gasta(p,'barra',2.6,.8);t=np.linspace(-.3,.3,120);s.linha_(p,np.c_[t,-.118-.05*t**2],(2.2,8),lado=-1,esp=.9,**lc)
            for g in(-1,1):s.linha_(p,np.c_[np.linspace(.155,.12,60)*g,np.linspace(-.125,-k['comp']-.01,60)],(2.2,),lado=g,esp=.7,**lc)
        elif p.startswith('manga'):
            for a in('cavaT','cavaF'):s.costura(p,a,8,.9,1.2);s.ponto(p,a,2.4,**lc);franze(p,a,18,.34)
            s.costura(p,'sub+',8,.5,1.);s.costura(p,'sub-',8,.5,1.);s.beira(p,'barra',24,1.1,(21.5,),**lc);franze(p,'barra',34,.2);gasta(p,'barra',4.2,1.)
            m=k['mcomp'];s.linha_(p,q(bez((.112,-.075),(.120,-m*.45),(.105,-m*.68),(.070,-m-.005))),(2.2,),lado=sx,esp=.7,**lc)
            s.zip_(p,q(bez((.086,-m*.77),(.084,-m*.84),(.079,-m*.91),(.0735,-m+.004))),4.4,1.5)
            cot[sl]=np.exp(-((x-.050)/.045)**2-((Y+L1)/.060)**2)
            if p=='manga-':
                # rasgo de 38 mm, costurado a mao com linha grossa
                c0=np.array([.006,-.475]);t=np.linspace(-1,1,60);ra=np.c_[c0[0]+.006*np.sin(t*2.1),c0[1]+.019*t];d,ar=s.dist(p,ra);qd=d/mm;m_=np.exp(-(qd/.55)**2);s.h[sl]+=-1.0*m_+.55*np.exp(-((qd-1.6)/1.2)**2);roc[sl]=np.maximum(roc[sl],.9*np.exp(-(qd/2.0)**2))
                rg=np.random.default_rng(5)
                for i,v in enumerate(np.linspace(-.92,.92,11)):
                    pc=np.array([c0[0]+.006*np.sin(v*2.1),c0[1]+.019*v+rg.normal(0,.0004)]);g=rg.normal(0,.22);l=.0032+rg.normal(0,.0005);dv=np.array([np.cos(g),np.sin(g)])*l;d2,_=s.dist(p,np.array([pc-dv,pc,pc+dv]));w=np.exp(-(d2/mm/.42)**4);s.h[sl]+=.75*w;s.linha[sl]=np.maximum(s.linha[sl],0);s.rem[sl]=np.maximum(s.rem[sl],w)
        elif p=='gola':
            s.h[sl]+=.5
            for a in('topo','p+','p-'):s.beira(p,a,2,.2,(4,),**lc);gasta(p,a,3.4,1.)
            franze(p,'topo',14,.18)
            for a in('g+','g-','gt'):s.costura(p,a,3,.3,1.0);franze(p,a,14,.24)
    for kk in [q for q in s.d if isinstance(q,tuple) and q[0]=='q']:del s.d[kk]
    # vinco: ruido comprido na direcao da dobra, forte so onde o couro dobrou
    r=campo_dobra(s);print('curva p50 80 95',np.percentile(r[...,2][s.dentro],[50,80,95]));am=.05+.95*np.clip((r[...,2]-15)/30,0,1);am=gaussian_filter(am,3*e);vale=np.clip(-r[...,3]/30,0,1);cresta=np.clip(r[...,3]/34,0,1);th=.5*np.arctan2(r[...,1],r[...,0]);del r
    am=np.clip(am+.55*cot,0,1);NA=8;v=Z();v2=Z();rs=np.random.default_rng(77);fy=np.fft.fftfreq(T)[:,None].astype('f');fx=np.fft.rfftfreq(T)[None].astype('f');Fw=np.fft.rfft2(rs.standard_normal((T,T),dtype='f')).astype('c8');so=Z()
    for i in range(NA):
        a=np.pi*i/NA;u=fx*np.cos(a)+fy*np.sin(a);w=-fx*np.sin(a)+fy*np.cos(a);wt=np.clip(np.cos(th-a)**2,0,1)**10;so+=wt # u: atravessa a dobra (curto); w: ao longo (comprido)
        for S,(cu,co) in((v,(1.7,8.)),(v2,(.8,2.6))):
            n=np.fft.irfft2(Fw*np.exp(-2*np.pi**2*((u*cu*e)**2+(w*co*e)**2)),(T,T)).astype('f');n/=n.std();S+=wt*n;del n
    del Fw,fx,fy;v/=so;v2/=so;del so,th
    l1=np.clip(1-abs(v)/.75,0,1)**1.7;l2=np.clip(1-abs(v2)/.62,0,1)**1.8;f1=am**1.1;f2=np.clip(am*1.2,0,1)
    s.h+=-.62*l1*f1-.26*l2*f2+.26*np.clip(abs(v),0,1.6)*f1;fend=np.clip(l1*f1+.45*l2*f2,0,1);del v,v2,l1,l2
    # couro cheio e mole: almofada larga bem suave
    s.h+=.10*s.n1*(.3+.7*am)
    s.jogo(.0155,LIVRES,esp=2.2,dobra=34);s.assa()
    al=np.clip(s.h-gaussian_filter(s.h,2.6*e),-1,1);nn_=np.clip(.42+.40*s.n1+.25*s.n3+.2*s.n2,0,1.3)
    roc=np.maximum(roc,.85*cot);g=1.0*uso*np.clip(.36+.42*s.n1+.22*s.n3+.22*s.n2+.25*np.clip(al,0,1),0,1.1)+.34*np.clip(s.quina,0,1)*nn_*.8+.30*cresta*am*nn_+.55*roc*np.clip(.35+.55*s.n1+.3*s.n3+.8*al,0,1)+.22*np.clip(al,0,1)*(.3+am)
    ri=np.clip(ruido(T,(8*e,.16*e),31)-2.9,0,1);ri+=np.clip(ruido(T,(.16*e,6*e),32)-3.0,0,1);g=np.clip(g+.5*np.clip(ri,0,1)*(.25+roc+uso*.6),0,1);del ri;s.gasta=g
    pr,ma,cl=lin([22,19,18]),lin([55,40,31]),lin([112,89,69]);cor=mix(pr[None,None]*(1+.07*s.n2[...,None]),ma,ss(.16,.72,g));cor=mix(cor,cl,ss(.70,1.05,g)*.8)
    cor*=np.clip(1-.30*fend,.25,1)[...,None];po=np.clip(fend*.5+np.clip(-al,0,1)*.5,0,1)*np.clip(.4+.4*s.n2,0,1);cor=mix(cor,lin([92,84,74]),po*.10);s.suja=po
    cor=mix(cor,lin([66,56,47]),s.linha*.85);cor=mix(cor,lin([13,13,14]),s.fita);cor=mix(cor,lin([170,160,144]),s.metal);cor=mix(cor,lin([112,92,68]),s.rem)
    asp=.45+.045*s.n3+.035*ruido(T,(2.2*e,1.1*e),61)-.07*roc-.05*uso+.03*s.n2+.03*s.n1+.10*fend+.05*np.clip(-al,0,1);asp=np.where(g>.7,asp+.10*(g-.7)/.3,asp);asp=asp*(1-s.metal)+.34*s.metal+.35*s.fita;asp=asp*(1-s.rem)+.85*s.rem
    s.salva(cor,asp,s.metal,molhado(s));return s
LIVRES=[(p,a) for p,a in(('frente+','centro'),('frente-','centro'),('frente+','barra'),('frente-','barra'),('costas','barra'),('manga+','barra'),('manga-','barra'),('gola','topo'),('gola','p+'),('gola','p-'))]
def forro(n=1024,lado=.12):
    """matelasse: losango de 6 cm, pano fino cor de vinho gasto"""
    y,x=np.mgrid[0:n,0:n]/n;a=(x+y)%1*2%1;b=(x-y)%1*2%1;da=np.minimum(a,1-a);db=np.minimum(b,1-b);d=np.minimum(da,db)*lado/2/np.sqrt(2)*1000
    H=2.6*(1-np.exp(-(d/6.5)))+.12*ruido(n,9,3)*ss(0,4,d);t=(x-y if 0 else x+y)*n;st=np.exp(-(d/.35)**2)*np.clip(np.cos(2*np.pi*(np.where(da<db,x-y,x+y))*lado*1000/3.2)*2.5+1,0,1);H+=.25*st;H+=.03*np.sin(2*np.pi*y*lado*1000/.45)
    e=n/lado*mm;gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2*e;gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2*e;N=np.stack([-gx,-gy,np.ones_like(gx)],-1);N/=np.linalg.norm(N,axis=2)[...,None]
    f=ruido(n,(.6,30),4)*.05+ruido(n,40,6)*.05;C=mix(lin([44,20,22])[None,None]*np.ones((n,n,1),'f'),lin([74,38,37]),.35+.12*np.clip(d/6,0,1)+f);C=mix(C,lin([44,18,20]),st*.6)
    Image.fromarray(srgb(C)[::-1]).save(OUT+'forro_cor.jpg',quality=93);Image.fromarray(((N*.5+.5)*255+.5).astype(np.uint8)[::-1]).save(OUT+'forro_normal.jpg',quality=94)
def malha_forro(s,h=.020,folga=.0052):
    P=Peca(h);ps=['frente+','frente-','costas'];d=s.d
    for p in ps:P.painel(p,s.cont[p],lambda U:np.zeros((len(U),3)))
    P.S=[tuple(c) for c in d['S'] if c[0] in ps and c[2] in ps];P.malha();x=np.zeros((len(P.uv),3));n=x.copy()
    for p in ps:
        a,b=P.P[p]['faixa'];U=P.uv[a:b].copy();U[:,1]=np.maximum(U[:,1],-jaqueta.ELE['comp']+.010);
        if p!='costas':U[:,0]=np.where(abs(U[:,0])<.03,np.sign(U[:,0]+(1e-6 if p.endswith('+') else -1e-6))*.030,U[:,0])
        cv=[np.asarray(c) for q_,c in s.cont[p] if q_.startswith('cava')];ce=U.mean(0)
        for c in cv:
            cc=np.c_[np.interp(np.linspace(0,1,400),np.linspace(0,1,len(c)),c[:,0]),np.interp(np.linspace(0,1,400),np.linspace(0,1,len(c)),c[:,1])];dd,ii=cKDTree(cc).query(U);tg=np.gradient(cc,axis=0);nr=np.c_[-tg[:,1],tg[:,0]];nr/=np.linalg.norm(nr,axis=1)[:,None];nr*=np.sign(((ce-cc)*nr).sum(1).mean());w=np.clip(1-dd/.060,0,1)[:,None];U=U+w*.026*nr[ii]
        x[a:b],n[a:b],_,_=s.acha(p,U)
    P.x=x-n*folga;X,inv=P.solda();x=X[inv];f=P.f[:,::-1]
    from junta import dentro
    Xj,Fj=d['X'],d['F']
    for _ in range(3):
        X,t=dentro(X,Xj,Fj,.0050,alc=.03);print('forro corrigido',t)
    x=X[inv];return dict(x=x,f=f,n=normais(X,inv[f])[inv],m=P.uv)
if __name__=='__main__':
    T=int(sys.argv[1]);trama_couro();forro();s=pinta(T);d=s.d;U=np.array([s.off[p] for p in s.ordem])[d['pn']]
    pickle.dump(dict(jogo=dict(x=s.lx,f=s.lf,n=s.ln,uv=s.luv,m=s.lxy,ncorpo=s.ncorpo,pn=s.lpn),alta=dict(x=d['X'][d['inv']],f=d['f'],n=d['N'][d['inv']],uv=(d['uv']+U)/s.L,m=d['uv'],pn=d['pn']),forro=malha_forro(s),ordem=s.ordem,off=s.off,L=s.L),open('ele_jaqueta_m.pkl','wb'))
