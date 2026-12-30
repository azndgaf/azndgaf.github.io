# tenis baixo da Rua de Baixo: cabedal em secoes, gola acolchoada que vira para dentro, lingua, cadarco, sola de copo.
# um material so por par: atlas 2048. metros; x do pe = para a frente, y = para fora, z = alto, 0 = planta do pe
import numpy as np,pickle,sys;sys.path.insert(0,'.')
from scipy.ndimage import gaussian_filter,gaussian_filter1d as g1,map_coordinates
from PIL import Image
import bota;from bota import ss,ruido
W='./';mm=1e-3
def lin(c):c=np.asarray(c,float)/255;return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def srgb(c):c=np.clip(c,0,1);return (np.where(c<.0031308,c*12.92,1.055*c**(1/2.4)-.055)*255+.5).astype(np.uint8)
def nz(a):return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
mx=lambda x,y,t:x+(y-x)*np.clip(t,0,1)[...,None]
PAR=dict(
 ele=dict(cor=[214,205,188],bico=[170,160,146],linha=[34,33,38],calc=[150,34,32],sola=[172,112,62],cad=[226,220,206],suj=1.25,frente=.0145,salto=.0215,ilhos=6,garganta=.040,biqueira=.058,
   topo=dict(lingua=.122,vista=.100,fora=.066,dentro=.071,tras=.088)),
 ela=dict(cor=[226,222,212],bico=[205,199,188],linha=[38,84,140],calc=[150,34,32],sola=[178,120,70],cad=[238,235,226],suj=.75,frente=.0145,salto=.021,ilhos=6,garganta=.034,biqueira=.054,
   topo=dict(lingua=.110,vista=.090,fora=.058,dentro=.063,tras=.079)))
AT=dict(cab=(.36,1.),lado=(.235,.345),fundo=(.0,.225)) # faixas em v (de baixo para cima)
AM=dict(cad=(.80,.05),forro=(.80,.115),ilhos=(.80,.18),etiq=(.93,.05))
class Tenis(bota.Bota):
    def __init__(s,n,NU=2048,NV=1310):
        s.q=PAR[n];c=bota.CFG[n];g=dict(c);z1=s.q['topo']['lingua']+.012
        for k in('xf','xb'):
            a=np.array(c[k]);z=np.r_[a[a[:,0]<z1-.002,0],z1];g[k]=[(q,np.interp(q,a[:,0],a[:,1])) for q in z]
        g.update(ilhos=s.q['ilhos'],garganta=s.q['garganta'],biqueira=s.q['biqueira']);velho=bota.CFG[n];bota.CFG[n]=g
        try:super().__init__(n,NU,NV)
        finally:bota.CFG[n]=velho
    def monta(s):
        c=s.c;t=s.q['topo'];L,E,z=[s.P0[...,k] for k in range(3)];g=abs(s.g);v=s.v;NU,NV=s.NU,s.NV
        i=np.arange(NV)[s.P0[:,NU//2,0]<c['garganta']][0];s.v0=v[i,0]
        # altura da gola em volta do pe
        Lm=L[NV//2];psi=np.linspace(0,2*np.pi,NU+1)[:-1];Lg=np.interp(np.arange(NU),np.arange(NU),L[int(NV*.62)]);lat=np.where(psi<=np.pi,t['fora'],t['dentro'])
        x0,x1=L[int(NV*.62)].min(),L[int(NV*.62)].max();q=(Lg-x0)/(x1-x0) # 0 atras..1 na frente
        zt=np.where(q<.42,lat+(t['tras']-lat)*(1-ss(.0,.36,q)),lat+(t['vista']-lat)*ss(.46,.93,q));zt=g1(zt,22,mode='wrap')
        a0=np.clip((v-s.v0)/(s.vt-s.v0),0,1);s.a=a0;gap=(.0075+.011*a0)*ss(-.05,.02,a0)*(v>s.v0-.004);s.gap=gap
        w=ss(-.0004,.0008,gap-g) # lingua
        w0=np.where(v<s.v0+.010,(1-np.sqrt(np.clip(1-((s.v0+.010-v)/.010)**2,0,1)))*gap,0);ling=ss(-.45*mm,.45*mm,gap-w0-g)*(v>s.v0-.001);s.ling=ling
        zl=t['lingua']-.010*(np.abs(E)/.030)**2
        ztop=np.where(ling>.5,zl,zt[None]);s.zt=zt
        deg=lambda x:ss(-.4*mm,.4*mm,x)
        fx=gap+.021+.012*np.clip(1-a0*2.4,0,1);baixo=np.where(v<s.v0,-(s.v0-v)*1.5+.023,1);vis=deg(np.minimum(fx-g,np.minimum(baixo-np.where(v<s.v0,g*0,0),v-(s.v0-.012))))*(1-ling)
        bq=c['biqueira']-.010*(np.abs(E)/.045)**2;biq=deg(L-bq)*(z<.06)
        cf=deg(np.minimum(-(L-(x0+.052+.10*(z-.03))),.2))*(L<0)*(1-ling)  # contraforte vermelho
        d_topo=np.where(ling>.5,zl-z,zt[None]-z);gola=ss(.020,.012,d_topo)*(1-ling)*(1-vis);s.gola=gola
        # linha do onibus: desce do cano e corre rente a sola
        comp=x1-x0;xa,xb_=L[2].min(),L[2].max();u=(L-xa)/(xb_-xa);pts=np.array([(.27,.095),(.285,.066),(.315,.045),(.37,.029),(.45,.0205),(.55,.0180),(.67,.0172),(.80,.0165)]);d=np.full(L.shape,9.)
        for (a,b),(a2,b2) in zip(pts[:-1],pts[1:]):
            A=np.array([a*(xb_-xa),b]);B=np.array([a2*(xb_-xa),b2]);X=u*(xb_-xa);k=np.clip(((X-A[0])*(B-A)[0]+(z-A[1])*(B-A)[1])/((B-A)@(B-A)),0,1);d=np.minimum(d,np.hypot(X-A[0]-k*(B-A)[0],z-A[1]-k*(B-A)[1]))
        li=deg(3.2*mm-d)*(1-ling)*(1-vis*.0)*(d_topo>.0);par=0*L
        dp=np.full(L.shape,9.)
        for a,b in((.30,.054),(.45,.0205),(.67,.0172)):dp=np.minimum(dp,np.hypot((u-a)*(xb_-xa),z-b))
        disco=deg(5.0*mm-dp)*(1-ling);miolo=deg(2.7*mm-dp)*(1-ling)
        h=1.2*mm*vis+1.0*mm*biq+1.1*mm*cf-3.2*mm*ling+.8*mm*np.maximum(li,disco)-.35*mm*miolo+gola*2.6*mm*np.sin(np.clip(d_topo/.020,0,1)*np.pi)
        s.linhaM=0*L
        def cost(dist,ao,m,dup=False):
            nonlocal h
            for r in((1.8*mm,4.4*mm) if dup else (1.8*mm,)):
                k=np.exp(-((dist-r)/(.5*mm))**2);p=np.clip(np.cos(2*np.pi*ao/(3.0*mm))*2.2+.9,0,1);h=h+m*(-.34*mm*np.exp(-((dist-r)/(.95*mm))**2)+k*p*.5*mm);s.linhaM=np.maximum(s.linhaM,k*p*m)
        cost(L-bq,E,(z<.06)*(L-bq>0)*(1-ling)*1.,True);cost(fx-g,v,(v>s.v0+.004)*(g>gap+.004)*(d_topo>.004)*1.);cost(g-gap,v,(v>s.v0+.006)*(g<gap+.01)*(d_topo>.003)*(1-ling))
        cost(-(L-(x0+.052+.10*(z-.03))),z,(L<0)*(1-ling)*(d_topo>.018)*1.);cost(d_topo-.0195,s.g,(1-ling)*(1-vis)*1.)
        r=ruido(L.shape,(40,110),5);r2=ruido(L.shape,(14,90),6)
        Lb=c.get('dobra',.020);f1=np.exp(-((L-Lb)/.020)**2)*ss(.012,.022,z)*(1-biq)*(1-ling*.8)*(1-np.maximum(li,disco)*.6)
        for x,a,b,sd,cen,lg in((.031,1.0,.0020,71,-.006,.020),(.021,1.6,.0024,72,.004,.034),(.008,1.1,.0022,73,.010,.024),(.026,.7,.0016,74,.026,.014),(.014,.7,.0016,75,-.028,.014)):
            rr=ruido(L.shape,(70,60),sd);larg_=np.exp(-((E-cen)/lg)**4);h=h-f1*1.6*a*larg_*mm*np.exp(-((L-x-.35*np.abs(E-cen)*(1 if sd%2 else -.6)*.5+.0028*rr)/b)**2);h=h+f1*.35*larg_*mm*np.exp(-((L-x-.0042+.0028*rr)/.0026)**2)
        h=h+f1*.22*mm*r+np.exp(-((L+.055)/.03)**2)*.35*mm*r2*(1-ling)*(z>.02)
        gr=ruido(L.shape,1.0,7);s.graoh=(.045*gr+.03*ruido(L.shape,2.6,8))*mm;h=h+s.graoh*(1-s.linhaM)*(1-li)
        s.h=h;s.m=dict(vis=vis,biq=biq,cf=cf,li=np.maximum(li,disco)*(1-miolo),gola=gola,rug=f1,d_topo=d_topo)
        # gola e lingua viram para dentro em cima da borda
        s.fora=ss(0,.0004,z-ztop)
        jt=np.array([np.argmax(z[:,k]>ztop[:,k]) if (z[:,k]>ztop[:,k]).any() else NV-1 for k in range(NU)]);s.jt=jt
        H=h.copy();P=s.P0+s.N0*H[...,None];Q=P.copy();esp=np.where(ling[jt.clip(max=NV-1),np.arange(NU)]>.5,3.0*mm,6.0*mm);esp=g1(esp,8,mode='wrap')
        J=np.arange(NV)[:,None]-jt[None];dz=np.abs(np.gradient(z,axis=0));cc=np.arange(NU)
        t_=np.maximum(J,0)*np.median(np.diff(v[:,0]))      # caminho depois da borda, m
        bx=np.pi*esp/2;ang=np.clip(t_/bx,0,1)*np.pi;topoP=P[jt,cc];nt=s.N0[jt,cc];up=np.array([0,0,1.])
        nt=nz(nt*[1,1,0]);desc=np.maximum(t_-bx,0)
        jd=np.clip(jt[None]-desc/np.median(np.diff(v[:,0])),0,NV-1).astype(int);base=s.P0[jd,cc[None].repeat(NV,0)]-nz(s.N0[jd,cc[None].repeat(NV,0)]*[1,1,0])*(esp-1*mm)[None,:,None]
        rolo=topoP[None]-nt[None]*((1-np.cos(ang))*esp/2)[...,None]+up*(np.sin(ang)*esp/2)[...,None]
        k=np.clip(desc/.004,0,1)[...,None];Q=np.where((J>0)[...,None],rolo*(1-k)+base*k,P);s.P=Q;s.J=J
    def cadarco(s):
        T=[t for t in super().cadarco() if t[1]!='laco'];vv=s.v0+.0;vt=max(v for _,v in s.furos)-.001
        from scipy.interpolate import make_interp_spline
        def fio(q,off,r=.0019):
            q=np.array(q);t=np.linspace(0,1,len(q));Q=make_interp_spline(t,np.c_[q,off],3)(np.linspace(0,1,44));P,N=s.em(Q[:,0],Q[:,1],np.maximum(Q[:,2],.0022));T.append((s.tubo(P,r,10,up=N),'cadarco'))
        for sg,k in((-1,1.),(1,.86)):
            fio([(0,vt),(sg*.012,vt-.002),(sg*.027*k,vt-.010),(sg*.036*k,vt-.024),(sg*.030*k,vt-.033),(sg*.019,vt-.022),(sg*.008,vt-.006),(0,vt)],[.0062,.0085,.0085,.0045,.0038,.0055,.0070,.0062])
            fio([(0,vt),(sg*.007,vt-.008),(sg*(.013 if sg>0 else .017),vt-.024),(sg*(.012 if sg>0 else .025),vt-.044),(sg*(.018 if sg>0 else .024),vt-.060)],[.0062,.0082,.0062,.0045,.0040])
        fio([(-.0042,vt+.003),(0,vt+.005),(.0045,vt+.001),(.001,vt-.004),(-.004,vt-.002)],[.0072,.0092,.0085,.0092,.0075],.0026)
        return T
def altura_normal(H,du,dv):
    gx=(np.roll(H,-1,1)-np.roll(H,1,1))/(2*du);gy=np.gradient(H,axis=0)/dv;return ((nz(np.stack([-gx,-gy,1+0*H],-1))*.5+.5)*255+.5).astype(np.uint8)
def solado(s,nu):
    """sola de copo: sobe 9 mm no cabedal, parede com friso, chao plano com desenho na textura"""
    p=s.q;i=np.linspace(0,s.NU,nu+1)[:-1].astype(int);j=int(np.argmax(s.zz>.006));O=s.P0[j,i,:2].copy();O=g1(O,1.2*nu/120,axis=0,mode='wrap')
    t=np.roll(O,-1,0)-np.roll(O,1,0);n=np.c_[t[:,1],-t[:,0]];n=nz(n);n*=np.sign((n*(O-O.mean(0))).sum(1).mean());L=O[:,0];lo,hi=L.min(),L.max()
    esporao=.0085*np.clip((L-.030)/.07,0,1.15)**2;F=-(p['frente']+(p['salto']-p['frente'])*ss(lo+.13,lo+.03,L))+esporao
    top=.0062+.0045*ss(hi-.05,hi-.01,L)+.003*ss(lo+.03,lo,L)+esporao*.75
    off=[(-3.0,1.0),(.6,1.0),(2.4,.985),(3.1,.93),(3.5,.70),(4.0,.40),(4.3,.12),(3.9,.03),(2.2,0)];R=[];par=[]
    for o,k in off:R.append(np.c_[O+n*o*mm,F+(top-F)*k]);par.append(k)
    return np.array(R),np.array(par),n
def constroi(n,q=None):
    s=Tenis(n);p=s.q;NV,NU=s.NV,s.NU;S=2048;m=s.m
    # ----- textura
    al=np.clip((s.h-gaussian_filter(s.h,(7,7),mode=('nearest','wrap')))/mm,-1,1);n1=ruido(s.h.shape,24,51);n2=ruido(s.h.shape,95,52);n3=ruido(s.h.shape,(1.2,1.2),57);L,E,Z=[s.P0[...,k] for k in range(3)]
    C=lin(p['cor'])[None,None]*(1+.035*n1+.03*n2+.045*n3)[...,None];C=mx(C,lin(p['bico'])*(1+.05*n1[...,None]),m['biq']);C=mx(C,lin(p['calc'])*(1+.06*n1[...,None]),m['cf']);C=mx(C,lin(p['cor'])*.80,s.ling*.7);C=mx(C,lin(p['cor'])*.52,m['gola']*.85);C=mx(C,lin(p['linha'])*(1+.05*n1[...,None]),m['li'])
    fio=np.where((m['cf']>.5)[...,None],lin(p['calc'])*1.6,lin(p['cor'])*1.08);C=C*(1-s.linhaM[...,None])+fio*s.linhaM[...,None]
    sj=p['suj'];terra=lin([108,92,76]);oc=np.clip(-al,0,1)
    suja=sj*(ss(.030,.004,Z)*(.42+.22*n1+.18*n2)+.55*np.exp(-((L-.105)/.030)**2)*ss(.05,.0,Z)*(.6+.4*n1)+.60*oc*(1-s.linhaM)+.40*m['rug']*np.clip(.5+n1*.5,0,1)+.10*np.clip(n2,0,2))
    risco=np.clip(ruido(s.h.shape,(.6,20),54)-2.5,0,1)*ss(.06,.01,Z)*sj;C=mx(C,terra,np.clip(suja,0,.82));C=mx(C,lin([60,54,50]),risco*.5)
    C=C*(1-.40*oc)[...,None];R=np.clip(.72+.05*n1-.06*m['cf']-.08*m['biq']+.15*np.clip(suja,0,1),.45,.98);AO=np.clip(1-.55*oc-.45*ss(.010,.0,Z-.006),.3,1)
    J=s.J;den=ss(0,9*mm/np.median(np.diff(s.v[:,0])),J)[...,None];C=C*(1-den)+lin([96,90,84] if n=='ele' else [150,146,140])*(1+.06*n3[...,None])*den;AO=AO*(1-.55*den[...,0])
    H=np.where(J>0,0,s.h-gaussian_filter(s.h,(5,5),mode=('nearest','wrap')));H=H*1.0
    du=float(np.median(s.per))/NU;dv=s.vt/(NV-1);Nm=altura_normal(H,du,dv)
    cor=np.zeros((S,S,3),np.uint8)+128;orm=np.zeros((S,S,3),np.uint8);orm[...]=(255,190,0);nor=np.zeros((S,S,3),np.uint8);nor[...]=(128,128,255)
    def cola(fx,Ac,Ar,An):
        a,b=[int(round(f*S)) for f in fx];r=np.clip(np.linspace(0,Ac.shape[0]-1,b-a).round().astype(int),0,Ac.shape[0]-1);cc=np.linspace(0,Ac.shape[1]-1,S).round().astype(int);cor[a:b]=Ac[r][:,cc];orm[a:b]=Ar[r][:,cc];nor[a:b]=An[r][:,cc]
    cola(AT['cab'],srgb(C),(np.dstack([AO,R,0*R])*255).astype(np.uint8),Nm)
    # parede da sola
    a,b=[int(f*S) for f in AT['lado']];hh=b-a;vv=np.linspace(0,1,hh)[:,None]*np.ones((1,S));uu=np.linspace(0,1,S)[None]*np.ones((hh,1));alt=.028;hs=-.7*mm*np.exp(-((vv-.80)/.018)**2)-.5*mm*np.exp(-((vv-.30)/.02)**2)+.35*mm*np.clip(np.cos(uu*2*np.pi*190)*3,-1,1)*((vv<.26)&(vv>.06))
    q1=ruido((hh,S),(9,40),61);q2=ruido((hh,S),(1.0,1.0),62);hs+=.03*mm*q2;Cs=lin(p['sola'])*(1+.05*q1+.03*q2)[...,None];st=(np.abs(vv-.80)<.035)&(np.cos(uu*2*np.pi*210)>0);Cs=np.where(st[...,None],lin([232,214,180])*.9,Cs)
    d2=sj*(np.clip(.55*(1-vv)+.18*q1,0,1)*.8+.5*np.clip(ruido((hh,S),(.8,14),63)-2,0,1));Cs=mx(Cs,lin([72,60,50]),np.clip(d2,0,.8));cor[a:b]=srgb(Cs);orm[a:b]=(np.dstack([1-.25*(vv<.12),np.clip(.62+.2*d2,.4,.95),0*vv])*255).astype(np.uint8);nor[a:b]=altura_normal(hs,float(np.median(s.per))/S,alt/hh)
    # chao da sola: espinha de peixe
    a,b=[int(f*S) for f in AT['fundo']];hh=b-a;ww=int(S*.75);yy,xx=np.mgrid[0:hh,0:ww];X=xx/ww*.32;Y=(yy/hh-.5)*.13*1.0;z=np.abs(((X+np.abs(((Y*1000)%16)-8)/1000*1.0)*1000)%7-3.5)/3.5;hf=1.2*mm*ss(.25,.45,z);n4=ruido((hh,ww),30,71);Cf=lin(p['sola'])*(.72+.25*ss(.25,.45,z))[...,None];Cf=mx(Cf,lin([70,62,56]),sj*np.clip(.45+.2*n4,0,1));cor[a:b,:ww]=srgb(Cf);orm[a:b,:ww]=(np.dstack([.6+.4*ss(.2,.5,z),.75+0*z,0*z])*255).astype(np.uint8);nor[a:b,:ww]=altura_normal(hf,.32/ww,.13/hh)
    # amostras lisas
    for k,c_,r_,me in(('cad',p['cad'],.88,0),('forro',[96,90,84] if n=='ele' else [150,146,140],.95,0),('ilhos',[120,112,98],.38,255)):
        x,y=AM[k];x0,y0=int((x-.025)*S),int((y-.025)*S);e=int(.05*S);yy,xx=np.mgrid[0:e,0:e];tr=.5+.5*np.cos((xx+yy)*2*np.pi/6.)*np.cos((xx-yy)*2*np.pi/6.) if k=='cad' else 1+0*xx
        cor[y0:y0+e,x0:x0+e]=srgb(lin(c_)*(.70+.30*tr)[...,None]*(1-.18*sj));orm[y0:y0+e,x0:x0+e]=(255,int(r_*255),me)
        if k=='cad':nor[y0:y0+e,x0:x0+e]=altura_normal(tr*.35*mm,.0002,.0002)
    for a_,k in((cor,'cor'),(orm,'orm'),(nor,'normal')):Image.fromarray(a_[::-1]).save(W+f'tex/{n}_tenis_{k}.jpg',quality=93,subsampling=0)
    # ----- malhas
    out={}
    for tipo,(nr,nc,ns,kc,seg) in dict(jogo=(38,56,56,5,11),alta=(260,256,256,8,26)).items():
        X=[];F=[];U=[];N=[];b0=0
        def add(V,f,u,nn=None):
            nonlocal b0
            V=np.asarray(V,float);f=np.asarray(f);f=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]] if f.shape[1]==4 else f
            if nn is None:
                fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]);nn=np.zeros_like(V)
                for k in range(3):np.add.at(nn,f[:,k],fn)
                nn=nz(nn)
            X.append(V);F.append(f+b0);U.append(np.asarray(u,float));N.append(nn);b0+=len(V)
        jm=int(s.jt.max());jt=s.jt;ncol=np.linspace(0,NU,nc+1).round().astype(int);
        # linhas: igual espacadas ate a borda de cada coluna, depois 8 linhas viradas para dentro
        up=int(nr*.80);dn=nr-up;step=np.median(np.diff(s.v[:,0]));hs=gaussian_filter(s.h,(5,5),mode=('nearest','wrap')) if tipo=='jogo' else s.h;Pb=s.P0+s.N0*hs[...,None]
        jl=np.array([2]+[0]*0)[0];rows=[];cw=ncol%NU
        for k in range(up+1):
            r=jl+(jt[cw]-jl)*(k/up);P_=np.stack([map_coordinates((Pb)[...,d_],[r,cw.astype(float)],order=1) for d_ in range(3)],-1);rows.append((P_,r))
        for k in range(1,dn+1):
            r=np.minimum(jt[cw]+(k/dn)**1.6*(.016/step),NV-1);P_=np.stack([map_coordinates(s.P[...,d_],[r,cw.astype(float)],order=1) for d_ in range(3)],-1);rows.append((P_,r))
        ini=rows[-1][0];jd0=jt[cw];Vf=[ini];nf=4 if tipo=='jogo' else 14
        for k in range(1,nf+1):
            zz_=s.P0[jd0,cw,2]*(1-k/nf)+.004*(k/nf);zz_=np.minimum(zz_,ini[:,2]);jj=np.array([np.argmax(s.P0[:,c_,2]>=q_) for c_,q_ in zip(cw,zz_)]);P_=s.P0[jj,cw]-nz(s.N0[jj,cw]*[1,1,0])*np.where(s.ling[jd0-6,cw]>.3,8.,3.4)[:,None]*mm;Vf.append(P_)
        Vf=np.array(Vf)
        V=np.array([a for a,_ in rows]);rr=np.array([a for _,a in rows]);nn_,mm_=V.shape[:2];I=np.arange(nn_*mm_).reshape(nn_,mm_);f=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
        u=np.stack([np.repeat((ncol/NU)[None],nn_,0),AT['cab'][0]+(AT['cab'][1]-AT['cab'][0])*(rr/(NV-1))],-1).reshape(-1,2);x=V.reshape(-1,3)
        T_=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]];fn=np.cross(x[T_[:,1]]-x[T_[:,0]],x[T_[:,2]]-x[T_[:,0]]);nv=np.zeros_like(x)
        for k in range(3):np.add.at(nv,T_[:,k],fn)
        nv=nv.reshape(nn_,mm_,3);e=nv[:,0]+nv[:,-1];nv[:,0]=nv[:,-1]=e;nv=nz(nv).reshape(-1,3);c0=x.mean(0)
        if ((x-c0)*nv).sum(1)[:mm_*(up//2)].mean()<0:f=f[:,::-1];nv=-nv
        add(x,f,u,nv);vira=((x-c0)*nv).sum(1)[:1].mean()
        a_,b_=Vf.shape[:2];I=np.arange(a_*b_).reshape(a_,b_);g_=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);y=Vf.reshape(-1,3);ce=y.mean(0);fn=np.cross(y[g_[:,1]]-y[g_[:,0]],y[g_[:,2]]-y[g_[:,0]]);g_=g_ if ((y[g_[:,0]]-ce)*fn*[1,1,0]).sum(1).mean()<0 else g_[:,::-1];lg_=s.ling[np.maximum(jd0-6,0),cw]>.3;g_=g_[~(lg_[g_%b_]).any(1)];fx_,fy_=AM['forro'];add(y,g_,np.c_[fx_-.02+.04*np.tile(np.linspace(0,1,b_),a_),fy_-.02+.04*np.repeat(np.linspace(0,1,a_),b_)])
        Rm,pa,_=solado(s,ns);k_,m_=Rm.shape[:2];Rw=np.concatenate([Rm,Rm[:,:1]],1);I=np.arange(k_*(m_+1)).reshape(k_,m_+1);f=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4);u=np.stack([np.repeat(np.linspace(0,1,m_+1)[None],k_,0),AT['lado'][0]+(AT['lado'][1]-AT['lado'][0])*np.repeat(np.clip(pa,0,1)[:,None],m_+1,1)],-1).reshape(-1,2)
        x=Rw.reshape(-1,3);T_=f[:,[0,1,2]];fn=np.cross(x[T_[:,1]]-x[T_[:,0]],x[T_[:,2]]-x[T_[:,0]]);ce=x.mean(0);
        if ((x[T_[:,0]]-ce)*fn).sum(1).mean()<0:f=f[:,::-1]
        T_=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]];fn=np.cross(x[T_[:,1]]-x[T_[:,0]],x[T_[:,2]]-x[T_[:,0]]);nv=np.zeros_like(x)
        for k in range(3):np.add.at(nv,T_[:,k],fn)
        nv=nv.reshape(k_,m_+1,3);e=nv[:,0]+nv[:,-1];nv[:,0]=nv[:,-1]=e;add(x,f,u,nz(nv).reshape(-1,3))
        ult=Rm[-1];h_=m_//2;f=[]
        for a in range(h_):f.append([a,(a+1)%m_,(m_-a-1)%m_,(m_-a)%m_])
        f=np.array(f);fn=np.cross(ult[f[5,1]]-ult[f[5,0]],ult[f[5,2]]-ult[f[5,0]]);f=f if fn[2]<0 else f[:,::-1];x0=ult[:,0].min();u=np.c_[(ult[:,0]-x0+.005)/.32*.75,AT['fundo'][0]+(AT['fundo'][1]-AT['fundo'][0])*(ult[:,1]/.13+.5)];add(ult,f,u,np.tile([0,0,-1.],(m_,1)))
        # palmilha: tampa por dentro, para nao ver o chao
        T0=s.tubo;pega=lambda c:np.unique(np.linspace(0,len(c)-1,seg).astype(int))
        s.tubo=lambda c,r,k=8,ach=1.,up=None:T0(np.asarray(c)[pega(c)],r*1.25,kc,.55 if ach==1. else ach,None if up is None else np.asarray(up)[pega(c)])
        for (V,ff),mt in s.cadarco():
            if mt=='metal':
                if tipo=='jogo':continue
                k='ilhos'
            else:k='cad'
            x,y=AM[k];d_=V-V.mean(0);ff=np.asarray(ff);per=kc if k=='cad' else 20;nl=len(V)//per;uv=np.c_[np.tile(np.arange(per)/per,nl)*.03,np.repeat(np.arange(nl)/max(nl-1,1),per)*.036]+[x-.015,y-.018];cen=V.reshape(nl,per,3).mean(1).repeat(per,0)
            fn=np.cross(V[ff[:,1]]-V[ff[:,0]],V[ff[:,2]]-V[ff[:,0]]);ff=ff if ((V[ff[:,0]]-cen[ff[:,0]])*fn).sum()>0 or k=='ilhos' else ff[:,::-1];add(V,ff,uv)
        s.tubo=T0;x=np.concatenate(X);f=np.concatenate(F);u=np.concatenate(U);nn=np.concatenate(N);ok=np.linalg.norm(np.cross(x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]]),axis=1)>1e-10;f=f[ok]
        d0=np.array([*s.c['d'],0]);e0=np.array([-d0[1],d0[0],0]);Nw=nn[:,:1]*d0+nn[:,1:2]*e0+nn[:,2:]*[0,0,1];out[tipo]=dict(x=s.mundo(x),f=f,uv=u,n=Nw,L=x[:,0],z=x[:,2])
        print(n,tipo,'triangulos por pe',len(f),'L',x[:,0].min().round(3),x[:,0].max().round(3),'z',x[:,2].min().round(4),x[:,2].max().round(3))
    pickle.dump(out,open(W+f'{n}_tenis.pkl','wb'));return s,out
if __name__=='__main__':
    for n in sys.argv[1:] or('ele','ela'):constroi(n)
