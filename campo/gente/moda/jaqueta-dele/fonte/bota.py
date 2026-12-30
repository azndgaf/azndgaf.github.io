# bota de cadarco: cabedal em laje de secoes horizontais, solado, vira, ilhos, cadarco. metros, eixo do pe local
import numpy as np,pickle
from scipy.ndimage import gaussian_filter,map_coordinates
def ss(a,b,x):
    t=np.clip((x-a)/(b-a+1e-12),0,1);return t*t*(3-2*t)
def ruido(sh,s,seed,wrap=True):
    r=np.random.default_rng(seed).normal(size=sh);r=gaussian_filter(r,s,mode='wrap' if wrap else 'reflect');return r/r.std()
CFG={
'ele':dict(c=(.24531,-.04883),d=(.39554,-.91845),
  xf=[(-.0,.096),(.010,.102),(.022,.100),(.032,.091),(.041,.072),(.049,.047),(.058,.022),(.071,.000),(.082,-.020),(.095,-.036),(.112,-.050),(.135,-.060),(.165,-.066),(.185,-.066)],
  xb=[(0,-.178),(.02,-.183),(.045,-.182),(.075,-.176),(.10,-.175),(.14,-.180),(.185,-.189)],
  lat=[(-.18,.034),(-.14,.035),(-.08,.036),(-.02,.043),(.03,.049),(.06,.043),(.105,.030)],med=[(-.18,.040),(-.14,.042),(-.08,.040),(-.02,.045),(.03,.050),(.06,.047),(.105,.038)],
  sl=[(0,.032),(.1,.030),(.185,.031)],sm=[(0,.032),(.1,.053),(.185,.056)],ilhos=7,garganta=.030,biqueira=.044,sola=.021,salto=.030,trator=.0028),
'ela':dict(c=(.15758,-.06187),d=(.24259,-.97013),
  xf=[(-.0,.092),(.010,.098),(.021,.096),(.030,.087),(.039,.068),(.047,.042),(.055,.018),(.066,-.002),(.076,-.018),(.090,-.032),(.108,-.044),(.135,-.054),(.17,-.058),(.21,-.056),(.235,-.053)],
  xb=[(0,-.150),(.02,-.156),(.045,-.156),(.075,-.151),(.10,-.150),(.14,-.153),(.19,-.159),(.235,-.166)],
  lat=[(-.155,.033),(-.12,.034),(-.07,.033),(-.01,.039),(.03,.044),(.06,.039),(.10,.031)],med=[(-.155,.035),(-.12,.037),(-.07,.035),(-.01,.041),(.03,.045),(.06,.040),(.10,.035)],
  sl=[(0,.034),(.1,.031),(.17,.036),(.235,.046)],sm=[(0,.034),(.1,.041),(.17,.043),(.235,.054)],ilhos=9,garganta=.026,biqueira=.042,sola=.030,salto=.040,trator=.0055)}
import json as _j,os as _o
for _q in CFG:
    if _o.path.exists(f'./osso_{_q}.json'):CFG[_q]['c'],CFG[_q]['d']=map(tuple,_j.load(open(f'./osso_{_q}.json'))['pe'])
class Bota:
    def __init__(s,n,NU=1536,NV=900):
        c=s.c=CFG[n];s.n=n;T=lambda k,x:np.interp(x,*np.array(c[k]).T)
        # altura amostrada pelo arco do perfil da frente
        z=np.linspace(0,c['xf'][-1][0],4000);xf=gaussian_filter(T('xf',z),60,mode='nearest');d=np.r_[0,np.cumsum(np.hypot(np.diff(z),np.diff(xf)*.8))];s.vt=d[-1]
        zz=np.interp(np.linspace(0,d[-1],NV),d,z);s.zz=zz
        XF=np.interp(zz,z,xf);XB=gaussian_filter(T('xb',np.interp(np.linspace(0,1,NV),[0,1],[0,1])*0+zz),12,mode='nearest')
        psi=np.linspace(0,2*np.pi,NU+1)[:-1] # 0 = atras, pi = frente; lado de fora primeiro
        Lx=XB[:,None]+(XF-XB)[:,None]*(1-np.cos(psi))/2
        lado=np.where(psi<=np.pi,1,-1)
        b=ss(.022,.118,zz)[:,None]
        wl=np.interp(Lx,*np.array(c['lat']).T);wm=np.interp(Lx,*np.array(c['med']).T)
        sl=T('sl',zz)[:,None];sm=T('sm',zz)[:,None]
        W=np.where(lado>0,wl*(1-b)+sl*b,wm*(1-b)+sm*b)
        RF=np.interp(zz,[0,.05,.1,.2],[.062,.055,.045,.055])[:,None];RB=np.interp(zz,[0,.05,.1,.2],[.040,.040,.045,.055])[:,None]
        RF=np.minimum(RF,(XF-XB)[:,None]/2);RB=np.minimum(RB,(XF-XB)[:,None]/2)
        cap=lambda q,p:(1-np.clip(1-q,0,1)**p)**(1/p)
        W=W*cap((XF[:,None]-Lx)/RF,2.1)*cap((Lx-XB[:,None])/RB,2.05)
        # a gaspea estreita para cima
        topo=np.interp(-Lx,-xf[::-1][::1] if xf[0]<xf[-1] else -xf,z) if False else None
        E=lado*W
        # sobe a ponta
        Z=np.repeat(zz[:,None],NU,1)+.010*np.clip((Lx-.02)/.07,0,1.2)**2
        P=np.stack([Lx,E,Z],-1)
        P=np.stack([gaussian_filter(P[...,k],(2,3),mode=('nearest','wrap')) for k in range(3)],-1)
        s.NU,s.NV=NU,NV;s.P0=P
        # arco a partir do centro da frente
        q=np.linalg.norm(np.roll(P,-1,1)-P,axis=2);cu=np.concatenate([np.zeros((NV,1)),np.cumsum(q,1)],1);s.per=cu[:,-1]
        mid=cu[:,NU//2][:,None];s.g=cu[:,:-1]-mid # negativo = lado de fora
        s.tras=np.minimum(cu[:,:-1],s.per[:,None]-cu[:,:-1])
        s.v=np.repeat(np.linspace(0,s.vt,NV)[:,None],NU,1)
        s.N0=s.normal(P);s.monta()
    def normal(s,P):
        du=np.roll(P,-1,1)-np.roll(P,1,1);dv=np.gradient(P,axis=0);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2)[...,None]+1e-15
        o=P-P.mean((0,1));return n if (n*o).sum(-1).mean()>0 else -n
    def monta(s):
        c=s.c;g=abs(s.g);L=s.P0[...,0];z=s.P0[...,2];v=s.v;NU,NV=s.NU,s.NV
        i=(np.arange(NV)[s.P0[:,NU//2,0]<c['garganta']][0]);s.v0=v[i,0];a=np.clip((v-s.v0)/(s.vt-s.v0),0,1);s.a=a
        gap=(.0085+.013*a)*ss(-.05,.02,a-.0)*(v>s.v0-.004);s.gap=gap
        mm=1e-3;W=.45*mm
        def deg(x):return ss(-W,W,x)          # 1 dentro
        dist_topo=s.vt-v
        # lingua: dentro da abertura; ponta de baixo arredondada
        w0=gap-np.where(v<s.v0+.012,(1-np.sqrt(np.clip(1-((s.v0+.012-v)/.012)**2,0,1)))*gap,0);w0=np.where(v<s.v0,-.01,w0)
        ling=deg(w0-g);s.ling=ling
        # vista dos ilhoses
        fx=gap+.024+.010*np.clip(1-a*2.2,0,1);baixo=np.where(v<s.v0,-(s.v0-v)*1.6+.024,1)
        vis=deg(np.minimum(np.minimum(fx-g,baixo-np.where(v<s.v0,g*.0,0)),v-(s.v0-.013)));s.vis=vis*(1-ling)
        # biqueira
        bq=c['biqueira']-.0075*(abs(s.P0[...,1])/.045)**2;biq=deg((L-bq))*(z<.075);s.biq=biq
        # traseiro e contraforte
        tr=deg(.0125+.006*ss(0,.08,s.vt-v)-s.tras);s.tr=tr
        cf=deg(np.minimum(.062-.35*np.maximum(v-.035,0)-s.tras,.075-v))*(L<0);s.cf=cf
        gola=ss(.017,.010,dist_topo);s.gola=gola
        h=0*L;h+=1.3*mm*vis*(1-ling);h+=1.3*mm*biq+1.1*mm*np.maximum(tr,cf);h-=3.6*mm*ling;h+=gola*2.2*mm*np.sin(np.clip(dist_topo/.017,0,1)*np.pi)
        # costuras: distancia assinada a cada borda
        def linha(d,rec,passo=3.1*mm,esp=.55*mm,alt=.55*mm,ao=None):
            k=np.exp(-((d-rec)/esp)**2);t=ao/passo;p=np.clip(np.cos(2*np.pi*t)*2.2+.9,0,1);return -.38*mm*np.exp(-((d-rec)/(esp*1.8))**2)+k*p*alt,k*p
        s.linhaM=0*L
        def cost(d,ao,m=1,dup=True):
            nonlocal h
            for r in((1.9*mm,4.6*mm) if dup else (1.9*mm,)):
                q,k=linha(d,r,ao=ao);h=h+q*m;s.linhaM=np.maximum(s.linhaM,k*m)
        lon=s.g
        cost(L-bq,s.P0[...,1],(z<.07)*1.*(L-bq>0)*(1-ling));fora=(v>s.v0-.004)
        cost(fx-g,v,(v>s.v0+.004)*(g>gap+.004)*(dist_topo>.02));cost(g-gap,v,(v>s.v0+.006)*(g<gap+.01),False)
        cost((.0125+.006*ss(0,.08,s.vt-v))-s.tras,v,(v>.045)*(dist_topo>.02)*1.,False)
        cost(np.minimum(.062-.35*np.maximum(v-.035,0)-s.tras,.075-v),np.where(v>.07,s.g,v),(L<0)*(v>.004)*1.)
        cost(dist_topo-.017,s.g,(ling<.5)*1.,False)
        # rugas de uso: gaspea dobra atras da biqueira, tornozelo quebra
        r=ruido(L.shape,(40,110),5);r2=ruido(L.shape,(13,80),6)
        f1=np.exp(-((L-.018)/.020)**2)*(z>.02)*(1-biq)*(1-ling*.8);h+=f1*(-1.0*mm*np.exp(-((L-.026+.002*r)/.0022)**2)-.9*mm*np.exp(-((L-.012+.003*r)/.0025)**2)+.2*mm*r)
        f2=np.exp(-((z-.090)/.022)**2)*(1-vis*.6)*(1-ling*.5);h+=f2*(.8*mm*r2)
        gr=ruido(L.shape,1.1,7);gr2=ruido(L.shape,3.2,8);s.graoh=(.035*gr+.028*gr2)*mm;h+=s.graoh*(1-s.linhaM)
        s.h=h;s.P=s.P0+s.N0*h[...,None];s.rug=f1+f2
    def em(s,g,v,off):
        """ponto na superficie por arco g (com sinal) e altura v"""
        j=np.clip(np.asarray(v)/s.vt*(s.NV-1),0,s.NV-1);j0=np.round(j).astype(int);out=[];ns=[]
        for gg,jj,j1 in zip(np.atleast_1d(g),np.atleast_1d(j),np.atleast_1d(j0)):
            i=np.interp(gg,s.g[j1],np.arange(s.NU));out.append([map_coordinates(s.P0[...,k],[[jj],[i]],order=1)[0] for k in range(3)]);ns.append([map_coordinates(s.N0[...,k],[[jj],[i]],order=1)[0] for k in range(3)])
        return np.array(out)+np.array(ns)*np.atleast_1d(off)[:,None],np.array(ns)
    def mundo(s,P):
        d=np.array([*s.c['d'],0]);e=np.array([-d[1],d[0],0]);c=np.array([*s.c['c'],0]);return c+P[...,:1]*d+P[...,1:2]*e+P[...,2:]*[0,0,1]
    def solado(s,nu=420):
        i=np.linspace(0,s.NU,nu+1)[:-1].astype(int);O=s.P0[4,i,:2].copy()
        t=np.roll(O,-1,0)-np.roll(O,1,0);n=np.c_[t[:,1],-t[:,0]];n/=np.linalg.norm(n,axis=1)[:,None];n*=np.sign((n*(O-O.mean(0))).sum(1).mean())
        n=gaussian_filter(n,(4,0),mode='wrap');n/=np.linalg.norm(n,axis=1)[:,None]
        L=O[:,0];arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))];c=s.c
        lo,hi=L.min(),L.max();sob=.010*np.clip((L-.02)/.07,0,1.2)**2
        def fundo(L):
            sal=ss(lo+.078,lo+.070,L);arcoo=ss(lo+.070,lo+.078,L)*ss(-.028,-.045,L);return -(c['sola']*(1-sal)+c['salto']*sal-(c['sola']-.014)*arcoo)+.010*np.clip((L-.02)/.07,0,1.2)**2
        F=fundo(L);b=c['trator'];per=arc[-1]
        # tacos na lateral
        k=round(per/.0165);tq=np.clip(np.cos(2*np.pi*arc/per*k)*3+.6,0,1)
        lin=[];mm=1e-3
        perf=[(6.0,-1.2,0),(5.2,.2,0),(1.5,.6,0)] # vira por cima (off mm, z mm)
        rows=[];par=[]
        def fila(off,z,tag):rows.append(np.c_[O+n*off[:,None] if np.ndim(off) else O+n*off,z]);par.append(tag)
        fila(-6*mm,sob+3*mm,0);fila(-.5*mm,sob+3.2*mm,0);fila(5.0*mm,sob+3.0*mm,0);fila(6.0*mm,sob+2.2*mm,0);fila(6.1*mm,sob-.6*mm,0);fila(5.2*mm,sob-1.4*mm,1);fila(4.6*mm,sob-1.8*mm,1)
        m=6;top=sob-1.8*mm;alt=top-F
        for q in np.linspace(.08,1,9):
            z=top-alt*q;corte=ss(.35,.45,q)*(1-tq)*b;ch=ss(.9,1,q)*1.4*mm;fila(4.6*mm-.8*mm*q-corte-ch,z,2)
        for q in(.0,.35,.7,1):
            off=(4.6-.8-1.4)*mm-(1-tq)*b*(1-q)-q*14*mm;z=F+(1-tq)*0+ (3.5*mm if q>.8 else 0);fila(off,z,3)
        R=np.array(rows);nr,nc=R.shape[:2];idx=np.arange(nr*nc).reshape(nr,nc);f=np.stack([idx[:-1],idx[1:],np.roll(idx,-1,1)[1:],np.roll(idx,-1,1)[:-1]],-1).reshape(-1,4)
        # tampa de baixo: liga lado de fora com o de dentro
        V=R.reshape(-1,3);ult=idx[-1];h=nc//2;t=[]
        for a in range(0,h-1):t.append([ult[a],ult[(a+1)%nc],ult[nc-a-2],ult[(nc-a-1)%nc]])
        tag=np.r_[np.repeat(par[:-1],nc),np.full(len(t),3)]
        return V,np.r_[f,np.array(t)],tag
    def tubo(s,c,r,k=8,ach=1.,up=None):
        c=np.asarray(c);t=np.gradient(c,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-12;u=np.zeros_like(c);a=np.array([0,0,1.]) if up is None else up[0]
        for i in range(len(c)):
            a=(up[i] if up is not None else a);a=a-(a@t[i])*t[i];a/=np.linalg.norm(a)+1e-12;u[i]=a
        w=np.cross(t,u);A=np.linspace(0,2*np.pi,k,endpoint=False);V=(c[:,None]+r*(np.cos(A)[None,:,None]*u[:,None]*ach+np.sin(A)[None,:,None]*w[:,None])).reshape(-1,3)
        n=len(c);I=np.arange(n*k).reshape(n,k);f=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4);return V,f
    def cadarco(s,r=.0019):
        c=s.c;n=c['ilhos'];vv=np.linspace(s.v0+.010,s.vt-.012,n);gp=np.interp(vv,s.v[:,0],s.gap[:,s.NU//2])+.0085;s.furos=[(sg*g,v) for v,g in zip(vv,gp) for sg in(-1,1)]
        T=[]
        def lance(g0,v0,g1,v1,alto):
            q=np.linspace(0,1,26);g=g0+(g1-g0)*q;v=v0+(v1-v0)*q;m=np.sin(q*np.pi);off=-.0022+.0068*np.clip(m*3.2,0,1)+alto*np.exp(-((q-.5)/.16)**2)
            # em linha reta por cima da lingua: mistura superficie e corda
            P,N=s.em(g,v,off);ch=P[4]+(P[-5]-P[4])*np.linspace(0,1,26)[:,None];w=(np.clip(m*1.6-.5,0,1)*.55)[:,None];Q=P*(1-w)+np.where(((ch-P)*N).sum(1)[:,None]>0,ch,P)*w;T.append((s.tubo(Q,r,10,up=N),'cadarco'))
        lance(-gp[0],vv[0],gp[0],vv[0],0)
        for k in range(n-1):
            lance(-gp[k],vv[k],gp[k+1],vv[k+1],.0026 if k%2 else .0);lance(gp[k],vv[k],-gp[k+1],vv[k+1],.0 if k%2 else .0026)
        # laco: no, duas alcas e duas pontas
        P,N=s.em([0],[vv[-1]-.001],[.0065]);p=P[0];m=N[0];
        lance(-gp[-1],vv[-1],gp[-1],vv[-1],.0015);s.nl=len(T)
        for sg in(-1,1):
            e=np.array([0,sg,0.]);f=m;g=np.array([0,0,-1.])
            al=np.array([p,p+e*.010+f*.007+g*-.002,p+e*.026+f*.010+g*.006,p+e*.038+f*.008+g*.022,p+e*.033+f*.006+g*.031,p+e*.021+f*.006+g*.020,p+e*.009+f*.004+g*.004,p])
            pt=np.array([p,p+e*.007+f*.006+g*.006,p+e*.014+f*.007+g*.022,p+e*.017+f*.006+g*.045,p+e*.021+f*.007+g*.066+0*sg])
            for q in(al,pt):
                from scipy.interpolate import make_interp_spline
                t=np.linspace(0,1,len(q));Q=make_interp_spline(t,q,3)(np.linspace(0,1,40));T.append((s.tubo(Q,r,10),'cadarco'))
        a=np.linspace(0,2*np.pi,24);T.append((s.tubo(p+np.c_[np.cos(a)*.0032,np.zeros(24),np.sin(a)*.0036]+m*.0015,.0024,10),'cadarco'))
        T=T[:s.nl]+[(q,'laco') for q,_ in T[s.nl:]]
        # ilhos
        for g,v in s.furos:
            P,N=s.em([g],[v],[.0013]);p,m=P[0],N[0];u=np.cross(m,[1,0,.3]);u/=np.linalg.norm(u);w=np.cross(m,u);a=np.linspace(0,2*np.pi,21);V=[];pr=[(.0022,-.002),(.0024,.0002),(.0032,.0007),(.0042,.0003),(.0044,-.0006)]
            for R,H in pr:V.append(p+R*np.cos(a[:-1])[:,None]*u+R*np.sin(a[:-1])[:,None]*w+m*H)
            V=np.array(V);I=np.arange(100).reshape(5,20);f=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4);T.append(((V.reshape(-1,3),f),'metal'))
        return T
def grade(P,passo):
    Q=P[::passo[0],::passo[1]];
    if (P.shape[0]-1)%passo[0]:Q=np.concatenate([Q,P[-1:,::passo[1]]])
    n,m=Q.shape[:2];I=np.arange(n*m).reshape(n,m);f=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4);return Q.reshape(-1,3),f
if __name__=='__main__':
    import bota as _b;Bota=_b.Bota
    for n in("ela","ele"):
        b=Bota(n);T=[]
        V,f=grade(b.P,(2,2));T.append((V,f,'couro'));
        # parte de dentro do cano, so o que se ve
        In=b.P0-b.N0*.0022;V,f=grade(np.concatenate([b.P[-1:],In[-1:]+[0,0,-.0005],In[-60::12][::-1]]),(1,4));T.append((V,f[:,::-1],'forro'))
        V,f,t=b.solado();T.append((V,f[(t<1)],'vira'));T.append((V,f[t>=1],'sola'))
        for (V,f),m in b.cadarco():T.append((V,f,m))
        pickle.dump(dict(b=b,T=[(b.mundo(V),f,m) for V,f,m in T]),open(f'bota_{n}.pkl','wb'));print(n,b.P.shape,b.per.max(),b.vt)
