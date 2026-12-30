import sys,time;from atlas import *;from PIL import Image
import calca,jaqueta
OUT='./tex/'
def lin(c):c=np.asarray(c,float)/255;return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4).astype('f')
def srgb(c):c=np.clip(c,0,1);return (np.where(c<.0031308,c*12.92,1.055*c**(1/2.4)-.055)*255+.5).astype(np.uint8)
def mix(a,b,t):return (a+(b-a)*np.clip(t,0,1).astype('f')[...,None]).astype('f')
def g2(x,c,s):return np.exp(-((x-c)/s)**2)
class P_(Atlas):
    def costura(s,p,a,larg=9,alt=.45,vale=.7):
        d,_=s.dist(p,a);sl=s.d[p];q=d/mm;s.h[sl]+=alt*ss(larg+1.2,larg-1.2,q)-vale*np.exp(-(q/.9)**2)
    def duplo(s,p,a,r=(2,8),**k):
        for x in r:s.ponto(p,a,x,**k)
    def zip_(s,p,c,larg=5,fundo=1.2):
        """fecho pintado: fita afundada e dente"""
        d,a=s.dist(p,np.asarray(c));sl=s.d[p];q=d/mm;m=ss(larg+.4,larg-.4,q);t=ss(2.6,2.2,q);dn=np.clip(np.cos(2*np.pi*a/(2.6*mm))*3+.5,0,1)
        s.h[sl]+=-fundo*m+t*(1.1*dn);s.metal[sl]=np.maximum(s.metal[sl],t*dn);s.fita[sl]=np.maximum(s.fita[sl],m*(1-t*dn))
    def limpa(s):
        s.metal=np.zeros_like(s.h);s.fita=np.zeros_like(s.h);s.gasta=np.zeros_like(s.h);s.suja=np.zeros_like(s.h);s.rem=np.zeros_like(s.h);s.quina=np.zeros_like(s.h)
    def beira(s,p,a,ate,esp,rec=None,corda=0,**k):
        """barra dobrada"""
        s.degrau(p,a,ate,esp);sl=s.d[p];d,ar=s.dist(p,a);q=d/mm;s.h[sl]-=.9*np.exp(-(q/1.0)**2)
        if corda:
            s.h[sl]+=corda*ss(ate,ate-3,q)*np.sin(2*np.pi*(ar/mm+q*.9)/11+2*s.n1[sl]);s.quina[sl]+=corda*ss(ate,ate-3,q)*np.clip(np.sin(2*np.pi*(ar/mm+q*.9)/11+2*s.n1[sl]),0,1)
        for r in(rec or []):s.ponto(p,a,r,**k)
        s.quina[sl]+=np.exp(-(q/1.6)**2)
    def bolso(s,p,pts,esp,rec=(2,),**k):
        d,a=s.poligono(p,pts);sl=s.d[p];s.h[sl]+=esp*ss(-.5,.5,d)-.35*np.exp(-((d+1)/1.2)**2);s.quina[sl]+=np.exp(-((d-.6)/1.3)**2)
        c=np.r_[np.asarray(pts,float),[pts[0]]]
        for r in rec:s.ponto(p,c,r,mask=(d>0)*1.,**k)
        return d
    def linha_(s,p,c,rec=(2,),lado=1,esp=.5,**k):
        """recorte costurado: um lado mais alto"""
        c=np.asarray(c,float);d,a=s.dist(p,c);sl,x,y=s.janela(p);t=np.gradient(c,axis=0);n=np.c_[-t[:,1],t[:,0]];n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;i=cKDTree(c).query(np.c_[x.ravel(),y.ravel()])[1].reshape(x.shape);sg=np.sign((x-c[i,0])*n[i,0]+(y-c[i,1])*n[i,1])*lado;q=sg*d/mm
        s.h[sl]+=esp*ss(-.4,.4,q)*ss(13,9,q)-.6*np.exp(-((q)/.8)**2);s.quina[sl]+=np.exp(-((q-.8)/1.1)**2)*.8
        for r in rec:s.ponto(p,c,r,mask=(q>0)*1.,**k)
    def base(s):
        T=s.T;e=s.esc*mm;s.n1=ruido(T,14*e,1);s.n2=ruido(T,60*e,2);s.n3=ruido(T,3*e,3);s.fio=ruido(T,(26*e,.55*e),4);s.tr=ruido(T,(.5*e,18*e),5);s.gr=ruido(T,.9*e,6)
    def salva(s,cor,asp,metal=None,mol=None,q=91):
        ok=s.dentro;n=s.nome;I=Image
        C=s.sangra(cor.astype('f'),ok,np.array(cor[ok].mean(0),'f'),12);I.fromarray(srgb(C)[::-1]).save(OUT+n+'_cor.jpg',quality=q,subsampling=0)
        cav=np.clip(1+(s.h-gaussian_filter(s.h,2.2*mm*s.esc))*.55,.35,1);s.nj=s.nj;R=np.stack([cav,np.clip(asp,.05,1),metal if metal is not None else 0*asp],-1);R=s.sangra(R.astype('f'),ok,np.array([1,.8,0]),12);I.fromarray((np.clip(R,0,1)*255).astype(np.uint8)[::-1]).save(OUT+n+'_orm.jpg',quality=q,subsampling=0)
        e=lambda N:I.fromarray(((np.clip(N,-1,1)*.5+.5)*255+.5).astype(np.uint8)[::-1])
        e(s.nj).save(OUT+n+'_normal.jpg',quality=93,subsampling=0);e(np.where(ok[...,None],s.na,[0,0,1])).save(OUT+n+'_normal_alta.jpg',quality=93,subsampling=0)
        m=np.stack([np.clip(s.gasta,0,1),np.clip(s.suja,0,1),np.clip(mol if mol is not None else 0*asp,0,1)],-1);I.fromarray((s.sangra(m.astype('f'),ok,np.zeros(3),8)*255).astype(np.uint8)[::-1]).resize((2048,2048),I.LANCZOS).save(OUT+n+'_mascara.jpg',quality=90)
def molhado(s):
    """onde a chuva pega primeiro: normal para cima, e a barra que encosta no chao"""
    d=s.d;N=d['N'][d['inv']];X=d['X'][d['inv']];U=np.array([s.off[p] for p in s.ordem])[d['pn']];v=np.clip(N[:,2]*.9+.25,0,1)*ss(.3,1.,(X[:,2])/X[:,2].max())+ss(.22,.02,X[:,2])
    r,_=s.raster((d['uv']+U)/s.L,d['f'],v[:,None]);return np.clip(r[...,0]+.12*s.n2,0,1)
# ------------------------------------------------------------------ calca
def pinta_calca(n,T):
    k=calca.ELE if n=='ele' else calca.ELA;s=P_(n+'_calca',T);s.S_=s.d['S'];s.base();s.limpa();ele=n=='ele';lc=dict(passo=3.4,larg=.42,alt=.42)
    joelho=np.zeros_like(s.h);coxa=0*joelho;bigode=0*joelho;colm=0*joelho
    for p in s.ordem:
        sl,X,Y=s.janela(p)
        if p=='cos':
            s.h[sl]+=1.0;
            for a in('f+','f-','c+','c-'):s.costura(p,a,0,0,.9);s.ponto(p,a,2.4,**lc)
            s.beira(p,'topo',2,.3,(2.4,),**lc);s.beira(p,'e',2,.2,(2.4,),**lc);continue
        fr=p.startswith('frente');sx=1 if p in('frente+','costas-') else -1;x=X*sx;q=lambda c:np.asarray(c,float)*[sx,1] if sx>0 else (np.asarray(c,float)*[sx,1])
        s.costura(p,'fora',9,.5);s.costura(p,'dentro',9,.5);s.beira(p,'barra',13,1.3,(11,),corda=.5,**lc);s.costura(p,'cos',3,.3)
        if fr:
            s.duplo(p,'dentro',(2,8),**lc);W=k['wf']
            bol=bez((W-.105,.004),(W-.100,-.055),(W-.055,-.088),(k['hf']+.03,-.098));d,_=s.dist(p,q(bol));dentro_=Path(np.r_[bol,[[k['hf']+.1,-.09],[k['hf']+.1,.1],[W-.105,.1]]]).contains_points(np.c_[x.ravel(),Y.ravel()]).reshape(x.shape)
            s.h[sl]+=np.where(dentro_,-1.2,0)*ss(0,.6,d/mm);s.quina[sl]+=np.exp(-(d/mm/1.6)**2)*(~dentro_)
            for r in(2,8):s.ponto(p,q(bol),r,mask=(~dentro_)*1.,**lc)
            if p=='frente-':
                mo=[(W-.075,-.030),(W-.075,-.12),(W+.03,-.12),(W+.03,-.034)];dd,_=s.poligono(p,q(mo));m=dentro_&(dd>0);s.h[sl]+=.9*ss(-.4,.4,dd)*dentro_
                for r in(2,7):s.ponto(p,np.r_[q(mo),q(mo)[:1]],r,mask=m*1.,**lc)
            if p=='frente+':
                j=np.r_[[(.036,.0)],bez((.036,-.115),(.036,-.145),(.022,-.160),(-.004,-.168))];
                for o in(0,6):s.ponto(p,q(j-[o*mm*.95,-o*mm*.6]),0,**lc)
                dj=Path(np.r_[j,[(-.05,-.168),(-.05,.05),(.036,.05)]]).contains_points(np.c_[x.ravel(),Y.ravel()]).reshape(x.shape);s.h[sl]+=1.0*gaussian_filter(dj.astype('f'),.5*mm*s.esc);s.ponto(p,'centro',2,mask=(Y<-.165)*1.,**lc);s.ponto(p,'centro',8,mask=(Y<-.165)*1.,**lc);s.beira(p,'centro',1.5,.3)
            else:s.costura(p,'centro',8,.4)
            kx=(k['hf']-k['ef'])/2;coxa[sl]=np.exp(-((x-kx)/.055)**2)*ss(-.10,-.24,Y)*ss(k['yj']-.18,k['yj']+.02,Y);joelho[sl]=np.exp(-((x-kx)/.060)**2-((Y-k['yj']-.01)/.085)**2)
            # bigode: raios do gancho para fora
            for i,(y0,am,an) in enumerate(((-.135,1,.30),(-.165,.9,.18),(-.195,.8,.05),(-.112,.6,.42),(-.225,.55,-.08))):
                yy=y0+(x-.015)*an+.004*np.sin(x*60+i*2);bigode[sl]+=am*np.exp(-((Y-yy)/.0042)**2)*ss(-.0,.03,x)*ss(.165-.012*i,.09,x)
        else:
            s.duplo(p,'centro',(2,8),**lc) if p=='costas+' else s.costura(p,'centro',8,.4)
            kb=(k['hb']-k['eb'])/2;pal=np.array([(k['cb']-.02,k['sobe']-.062),(k['cb']+k['wb']*.5,-.040),(k['hb']+.02,-.030)]);t=np.linspace(0,1,80)[:,None];pal=(1-t)**2*pal[0]+2*t*(1-t)*pal[1]+t*t*pal[2];s.linha_(p,q(pal),(2,8),lado=-1*sx if sx>0 else 1,esp=.7,**lc)
            cx=k['cb']+k['wb']*.54;w=.074;y0=-.062;h_=.150;po=[(cx-w,y0+.006),(cx-w*.93,y0-h_*.80),(cx,y0-h_),(cx+w*.93,y0-h_*.80),(cx+w,y0)];s.bolso(p,q(po),1.3,(2,8),**lc);
            e1=np.array([(cx-w,y0+.006),(cx+w,y0)]);d,_=s.poligono(p,q(po));s.ponto(p,q(e1),14,mask=(d>1)*1.,**lc);s.h[sl]+=.6*ss(15,14,s.dist(p,q(e1))[0]/mm)*(d>0)
            colm[sl]=np.exp(-((x-kb)/.075)**2-((Y-k['yj']-.005)/.075)**2)
    s.jogo(.0205,[('cos','topo'),('cos','d'),('cos','e')]+[(p,'barra') for p in s.ordem if p!='cos'],esp=2.0);s.assa()
    c=s.curva;cr=np.clip(c[...,1],-1.2,1.2);fina=np.clip(c[...,0],-1.2,1.2)
    s.quina=np.clip(s.quina,0,1.2);al=np.clip((s.h-gaussian_filter(s.h,3*mm*s.esc)),-1,1)
    if ele:
        g=.05+.44*coxa+.38*joelho+.30*bigode+.20*np.clip(cr,0,1)+.22*np.clip(fina,0,1)-.16*np.clip(-fina,0,1)+.12*colm*np.sin(s.Y*420+3*s.n1)+.10*s.n2
        g=g+.42*s.quina*(.65+.35*s.n3)+.22*np.clip(al,-.6,.8);esc_,cla=lin([20,27,45]),lin([126,143,166]);g=np.clip(g,0,1)**1.15
    else:
        g=.02+.07*coxa+.08*joelho+.05*bigode+.10*np.clip(fina,0,1)+.05*np.clip(cr,0,1)+.03*s.n2+.34*s.quina*(.6+.4*s.n3)+.12*np.clip(al,-.6,.8);esc_,cla=lin([13,13,15]),lin([98,96,96])
    f=.055*s.fio+.014*s.tr+.05*s.gr;cor=mix(esc_[None,None],cla,g+f*(.35+g)*.6)
    # fio do pesponto
    cor=mix(cor,lin([150,104,52]) if ele else lin([24,23,23]),s.linha*.9)
    s.gasta=g;pe=np.zeros_like(s.h)
    for p in s.ordem:
        if p!='cos':sl,X,Y=s.janela(p);pe[sl]=ss(-k['comp']+.13,-k['comp'],Y)
    s.suja=np.clip(pe*(.55+.3*s.n2+.25*s.n1),0,1)*(.75 if ele else .45);cor=mix(cor,lin([92,80,66]),s.suja*.42)
    # etiqueta de couro atras, no cos: nossa, so com relevo
    if ele:
        sl,X,Y=s.janela('cos');a=k['wf']*k['ap'];xc=a+.075;po=[(xc-.034,.003),(xc+.034,.003),(xc+.034,k['hcos']-.003),(xc-.034,k['hcos']-.003)];d,_=s.poligono('cos',po);m=ss(-.4,.4,d);cs=cor[sl];cs[:]=mix(cs,lin([112,68,38])*(1+.25*s.n1[sl][...,None]),m);s.h[sl]+=.9*m
    asp=.86-.10*g+.03*s.gr;s.assa();s.salva(cor,asp,None,molhado(s));return s
# ------------------------------------------------------------------ couro
def pinta_couro(T):
    k=jaqueta.ELE;s=P_('ele_jaqueta',T);s.base();s.limpa();lc=dict(passo=3.6,larg=.40,alt=.30,afunda=.45);cot=0*s.h;ruga=0*s.h
    for p in s.ordem:
        sl,X,Y=s.janela(p);sx=-1 if p.endswith('-') else 1;x=X*sx;q=lambda c:np.asarray(c,float)*[sx,1]
        if p.startswith('frente'):
            for a in('lat','cava','ombro','gola'):s.costura(p,a,8,.55,1.0)
            s.beira(p,'barra',26,1.2,(24,),**lc);s.beira(p,'centro',11,.9,(9.5,),**lc);s.ponto(p,'ombro',2.2,**lc)
            s.linha_(p,q([(-.01,-.172),(.08,-.176),(.2,-.186),(.32,-.196)]),(2,),lado=-sx,esp=.8,**lc)
            z=np.array([(.062,-.262),(.168,-.222)]);t=np.linspace(0,1,40)[:,None];z=z[0]*(1-t)+z[1]*t
            if p=='frente-':
                po=lambda c,w:(lambda n:np.r_[c+n*w,(c-n*w)[::-1]])(np.array([[-(c[-1]-c[0])[1],(c[-1]-c[0])[0]]])/np.linalg.norm(c[-1]-c[0]));s.bolso(p,q(po(z,.0085)),.9,(2,),**lc);s.zip_(p,q(z),4.2)
            b=np.array([(.142,-.432),(.186,-.568)]);b=b[0]*(1-t)+b[1]*t;po=lambda c,w:(lambda n:np.r_[c+n*w,(c-n*w)[::-1]])(np.array([[-(c[-1]-c[0])[1],(c[-1]-c[0])[0]]])/np.linalg.norm(c[-1]-c[0]));s.bolso(p,q(po(b,.0095)),1.0,(2,),**lc);s.zip_(p,q(b),4.2)
        elif p=='costas':
            for a in('lat+','lat-','cava+','cava-','ombro+','ombro-','gola'):s.costura(p,a,8,.55,1.0)
            s.beira(p,'barra',26,1.2,(24,),**lc);t=np.linspace(-.3,.3,120);s.linha_(p,np.c_[t,-.118-.05*t**2],(2,8),lado=-1,esp=.8,**lc)
            for g in(-1,1):s.linha_(p,np.c_[np.linspace(.155,.12,60)*g,np.linspace(-.125,-.68,60)],(2,),lado=g,esp=.6,**lc)
        elif p.startswith('manga'):
            for a in('cavaT','cavaF'):s.costura(p,a,8,.8,1.1);s.ponto(p,a,2.4,mask=None,**lc)
            s.costura(p,'sub+',8,.5,1.);s.costura(p,'sub-',8,.5,1.);s.beira(p,'barra',24,1.1,(22,),**lc)
            s.linha_(p,q(bez((.112,-.075),(.120,-.3),(.105,-.45),(.070,-.66))),(2,),lado=sx,esp=.6,**lc)
            zp=q(bez((.088,-.505),(.086,-.55),(.080,-.60),(.074,-.632)));s.zip_(p,zp,4.4)
            cot[sl]=np.exp(-((x-.055)/.055)**2-((Y+.371)/.075)**2);ruga[sl]=np.exp(-((Y+.375)/.11)**2)+.6*np.exp(-((Y+.60)/.07)**2)+.5*np.exp(-((Y+.12)/.06)**2)
        elif p=='gola':
            s.h[sl]+=.4
            for a in('topo','p+','p-'):s.beira(p,a,2,.2,(4,),**lc)
            for a in('g+','g-','gt'):s.costura(p,a,3,.3,1.0)
    T=s.T;e=s.esc*mm
    # vinco de couro: rede fina que abre onde dobra
    r1=1-abs(ruido(T,(3.2*e,9*e),21))/1.3;r2=1-abs(ruido(T,(2.2*e,2.6*e),22))/1.3;v1=np.clip(r1,0,1)**7;v2=np.clip(r2,0,1)**8
    s.jogo(.0190,[(p,a) for p,a in(('frente+','centro'),('frente-','centro'),('frente+','barra'),('frente-','barra'),('costas','barra'),('manga+','barra'),('manga-','barra'),('gola','topo'),('gola','p+'),('gola','p-'))],esp=2.2,dobra=22);s.assa()
    c=s.curva;fi=np.clip(c[...,0],-1.3,1.3);cr=np.clip(c[...,1],-1.3,1.3);ond=.25+.75*np.clip(ruga+.35*abs(cr),0,1)
    s.h+=-.50*v1*ond-.22*v2*(.4+.6*ond)+.10*s.n3*ond+.045*s.gr
    s.quina=np.clip(s.quina,0,1.1);al=np.clip(s.h-gaussian_filter(s.h,3*e),-1,1)
    n=np.clip(.55+.18*s.n2+.12*s.n1+.12*s.n3,0,1.2)
    g=.02+.20*np.clip(fi,0,1)**1.5+.05*np.clip(cr,0,1)**2*n+.30*cot*n+.62*s.quina*np.clip(.55+.5*s.n1,0,1.2)+.18*np.clip(al,-.5,1)+.05*s.n3;g=np.clip(g,0,1)
    risco=np.clip(ruido(T,(9*e,.18*e),31)-2.7,0,1)+np.clip(ruido(T,(.18*e,8*e),32)-2.7,0,1);g=np.clip(g+.45*np.clip(risco,0,1)*n,0,1);s.gasta=g
    pr,ma,cl=lin([19,17,16]),lin([68,43,28]),lin([133,96,66]);cor=mix(mix(pr[None,None]*(1+.10*s.n1[...,None]),ma,g*1.35),cl,np.clip(g-.62,0,1)*1.6)
    cor*=(1-.45*(v1*ond+.4*v2*ond))[...,None].clip(.3,1);cor=mix(cor,lin([30,26,24]),s.linha*.8);cor=mix(cor,lin([14,14,15]),s.fita);cor=mix(cor,lin([168,160,146]),s.metal)
    asp=.45+.13*g+.07*s.n2*.6+.05*s.n1+.10*v1*ond;asp=asp*(1-s.metal)+.32*s.metal+.35*s.fita;s.assa();s.salva(cor,asp,s.metal,molhado(s));return s
# ------------------------------------------------------------------ jeans curta dela
def pinta_jeans(T):
    k=jaqueta.ELA;s=P_('ela_jaqueta',T);s.base();s.limpa();lc=dict(passo=3.3,larg=.42,alt=.42);cot=0*s.h
    for p in s.ordem:
        sl,X,Y=s.janela(p);sx=-1 if p.endswith('-') else 1;x=X*sx;q=lambda c:np.asarray(c,float)*[sx,1]
        if p.startswith('frente'):
            for a in('lat','cava','ombro','gola','barra'):s.costura(p,a,9,.55)
            s.beira(p,'centro',34,1.2,(2,31),**lc);s.duplo(p,'ombro',(2,8),**lc)
            s.linha_(p,q([(.030,-.150),(.12,-.151),(.2,-.156),(.30,-.162)]),(2,8),lado=-sx,esp=.8,**lc)
            ab=[(.066,-.152),(.066,-.196),(.121,-.214),(.176,-.196),(.176,-.155)]
            bo=[(.072,-.20),(.079,-.300),(.121,-.312),(.163,-.300),(.170,-.20)];s.bolso(p,q(bo),.8,(2,),**lc);s.bolso(p,q(ab),1.6,(2,8),**lc)
            for x0,x1 in((.079,.052),(.163,.150)):s.linha_(p,q(np.c_[np.linspace(x0,x1,50),np.linspace(-.306,-.46,50)]),(2,8),lado=sx if x0<.1 else -sx,esp=.6,**lc)
        elif p=='costas':
            for a in('lat+','lat-','cava+','cava-','ombro+','ombro-','gola','barra'):s.costura(p,a,9,.55)
            t=np.linspace(-.28,.28,120);s.linha_(p,np.c_[t,-.128-.03*t**2],(2,8),lado=-1,esp=.8,**lc)
            for g in(-1,1):s.linha_(p,np.c_[np.linspace(.128,.082,60)*g,np.linspace(-.13,-.46,60)],(2,8),lado=g,esp=.6,**lc)
        elif p.startswith('manga'):
            for a in('cavaT','cavaF'):s.costura(p,a,9,.7);s.duplo(p,a,(2,8),**lc)
            s.costura(p,'sub+',9,.5);s.costura(p,'sub-',9,.5);s.costura(p,'barra',4,.3);s.linha_(p,q(bez((.100,-.07),(.108,-.25),(.095,-.4),(.062,-.57))),(2,8),lado=sx,esp=.7,**lc)
            s.bolso(p,q([(.052,-.49),(.052,-.60),(.070,-.60),(.070,-.49)]),.8,(2,),**lc);cot[sl]=np.exp(-((x-.05)/.05)**2-((Y+.346)/.07)**2)
        else:
            s.h[sl]+=.8
            for a,_ in s.cont[p]:
                L_=a in('topo','p+','p-','b','e','d');s.beira(p,a,2,.2,(5,) if p=='gola' and L_ else(2.4,),**lc)
    s.jogo(.0178,[('frente+','centro'),('frente-','centro'),('gola','topo'),('gola','p+'),('gola','p-'),('cos','b'),('cos','p+'),('cos','p-'),('punho+','b'),('punho-','b')],esp=2.0,dobra=16);s.assa()
    c=s.curva;fi=np.clip(c[...,0],-1.2,1.2);cr=np.clip(c[...,1],-1.2,1.2);s.quina=np.clip(s.quina,0,1.2);al=np.clip(s.h-gaussian_filter(s.h,3*mm*s.esc),-1,1)
    g=.40+.20*np.clip(fi,0,1)-.10*np.clip(-fi,0,1)+.06*cr+.16*cot+.45*s.quina*(.65+.35*s.n3)+.26*np.clip(al,-.7,.8)+.09*s.n2+.05*s.n1;g=np.clip(g,0,1);s.gasta=g
    cor=mix(lin([44,62,92])[None,None],lin([172,190,208]),g+(.055*s.fio+.014*s.tr+.05*s.gr)*.6);cor=mix(cor,lin([176,130,72]),s.linha*.92)
    pu=0*s.h
    for p in('punho+','punho-'):sl,X,Y=s.janela(p);pu[sl]=.35
    s.suja=np.clip(pu*(.6+.4*s.n1),0,1);cor=mix(cor,lin([96,86,74]),s.suja*.3);asp=.87-.08*g+.03*s.gr;s.salva(cor,asp,None,molhado(s));return s
# ------------------------------------------------------------------ malhas
def pinta_camiseta(T):
    s=P_('ele_camiseta',T);s.base();s.limpa();lc=dict(passo=2.7,larg=.30,alt=.26)
    for p in s.ordem:
        sl,X,Y=s.janela(p)
        if p=='gola':
            s.h[sl]+=.34*np.cos(2*np.pi*X/(1.9*mm))+.5
            for a,_ in s.cont[p]:s.costura(p,a,1.5,.2,.8 if a in('bf','bt') else .4)
            continue
        for a,_ in s.cont[p]:
            if a=='barra':s.beira(p,a,21,.65,(18.5,21.5),**lc)
            else:s.costura(p,a,5,.3,.6)
        if p in('frente','costas'):s.ponto(p,'gola',2.2,**lc)
    s.jogo(.0195,[(p,'barra') for p in('frente','costas','manga+','manga-')]+[('gola','topo')],esp=1.2,dobra=12)
    T=s.T;e=s.esc*mm;bol=np.clip(ruido(T,.55*e,41)-2.6,0,1.5);s.h+=.35*bol+.05*s.n3
    me=.6*ruido(T,(1.1*e,.30*e),42)+.4*ruido(T,(.45*e,.35*e),43)
    s.assa();fi=np.clip(s.curva[...,0],-1,1);g=.10*s.n2+.10*fi;s.gasta=np.clip(.3+g+.3*np.clip(s.quina,0,1),0,1)
    cor=mix(lin([66,67,70])[None,None],lin([158,158,160]),.38+.13*me+.16*g+.18*np.clip(s.quina,0,1));cor=mix(cor,lin([120,120,122]),s.linha*.7);asp=.93+.03*s.gr-.02*fi;s.salva(cor,asp,None,molhado(s));return s
def pinta_regata(T):
    s=P_('ela_regata',T);s.base();s.limpa();lc=dict(passo=2.6,larg=.30,alt=.24)
    for p in s.ordem:
        sl,X,Y=s.janela(p);v=np.zeros_like(X)
        for a in('gola','cava+','cava-'):v=np.maximum(v,ss(9.6,9.0,s.dist(p,a)[0]/mm))
        r=np.cos(2*np.pi*X/(2.5*mm));s.h[sl]+=.42*np.clip(r*1.4,-1,1)*(1-v)+v*.75
        for a in('gola','cava+','cava-'):s.h[sl]-=.5*np.exp(-((s.dist(p,a)[0]/mm-9.6)/.7)**2);s.ponto(p,a,7.2,mask=v,**lc);s.quina[sl]+=np.exp(-(s.dist(p,a)[0]/mm/1.4)**2)
        for a in('ombro+','ombro-','lat+','lat-'):s.costura(p,a,4,.3,.6)
        s.beira(p,'barra',18,.5,(16,),**lc)
    s.jogo(.0170,[(p,a) for p in('frente','costas') for a in('gola','cava+','cava-','barra')],esp=1.2,dobra=9);s.assa();al=np.clip(s.h-gaussian_filter(s.h,2*mm*s.esc),-1,1);s.gasta=np.clip(.2+.2*s.n2*.5,0,1)
    cor=mix(lin([176,164,146])[None,None],lin([226,217,201]),.55+.75*al+.08*s.n2+.05*s.fio);cor=mix(cor,lin([224,216,202]),s.linha*.6);s.salva(cor,.9+.03*s.gr,None,molhado(s));return s
TODAS=dict(ele_calca=lambda T:pinta_calca('ele',T),ela_calca=lambda T:pinta_calca('ela',T),ele_jaqueta=pinta_couro,ela_jaqueta=pinta_jeans,ele_camiseta=pinta_camiseta,ela_regata=pinta_regata)
if __name__=='__main__':
    import os;os.makedirs(OUT,exist_ok=True);T=int(sys.argv[1])
    for n in(sys.argv[2:] or TODAS):
        t=time.time();s=TODAS[n](T if n not in('ele_camiseta','ela_regata') else T);d=s.d
        U=np.array([s.off[p] for p in s.ordem])[d['pn']]
        pickle.dump(dict(jogo=dict(x=s.lx,f=s.lf,n=s.ln,uv=s.luv,m=s.lxy,ncorpo=s.ncorpo),alta=dict(x=d['X'][d['inv']],f=d['f'],n=d['N'][d['inv']],uv=(d['uv']+U)/s.L,m=d['uv']),ordem=s.ordem,off=s.off,L=s.L),open(f'{n}_m.pkl','wb'));print(n,'s',round(time.time()-t))
