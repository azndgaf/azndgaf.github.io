from veste import *;import time,sys,pickle
T0=time.time()
def faz(c,k,h):
    P=Peca(h);zg=c.t[(abs(c.t[:,0])<.004)&(c.t[:,2]>.5),2].min();z0=k['zcos']
    kx=(k['hf']-k['ef'])/2
    F=[('barra',reta((kx-k['bf']/2,-k['comp']),(kx+k['bf']/2,-k['comp']))),
       ('fora',np.r_[bez((kx+k['bf']/2,-k['comp']),(kx+k['bf']/2,-k['comp']+.1),(kx+k['jf']/2,k['yj']-.1),(kx+k['jf']/2,k['yj'])),bez((kx+k['jf']/2,k['yj']),(kx+k['jf']/2+.012,k['yj']+.14),(k['hf'],-k['hd']-.16),(k['hf'],-k['hd']))[1:],bez((k['hf'],-k['hd']),(k['hf'],-k['hd']*.6),(k['wf']+.004,-.04),(k['wf'],0))[1:]]),
       ('cos',reta((k['wf'],0),(0,0))),('centro',np.r_[reta((0,0),(0,-k['gf']*.58)),bez((0,-k['gf']*.58),(0,-k['gf']*.86),(-k['ef']*.35,-k['gf']),(-k['ef'],-k['gf']))[1:]]),
       ('dentro',np.r_[bez((-k['ef'],-k['gf']),(-k['ef']+.02,-k['gf']-.06),(kx-k['jf']/2-.004,k['yj']+.14),(kx-k['jf']/2,k['yj'])),bez((kx-k['jf']/2,k['yj']),(kx-k['jf']/2,k['yj']-.1),(kx-k['bf']/2,-k['comp']+.1),(kx-k['bf']/2,-k['comp']))[1:]])]
    kb=(k['hb']-k['eb'])/2+.004;sb=k['sobe'];cb=k['cb'];yb=-k['gf']-.008
    B=[('barra',reta((kb-k['bb']/2,-k['comp']),(kb+k['bb']/2,-k['comp']))),
       ('fora',np.r_[bez((kb+k['bb']/2,-k['comp']),(kb+k['bb']/2,-k['comp']+.1),(kb+k['jb']/2,k['yj']-.1),(kb+k['jb']/2,k['yj'])),bez((kb+k['jb']/2,k['yj']),(kb+k['jb']/2+.014,k['yj']+.14),(k['hb'],-k['hd']-.16),(k['hb'],-k['hd']))[1:],bez((k['hb'],-k['hd']),(k['hb'],-k['hd']*.6),(cb+k['wb']+.003,-.04),(cb+k['wb'],0))[1:]]),
       ('cos',reta((cb+k['wb'],0),(cb,sb))),('centro',np.r_[reta((cb,sb),(.004,-k['gf']*.55)),bez((.004,-k['gf']*.55),(-.004,-k['gf']*.9),(-k['eb']*.35,yb),(-k['eb'],yb))[1:]]),
       ('dentro',np.r_[bez((-k['eb'],yb),(-k['eb']+.035,yb-.07),(kb-k['jb']/2-.006,k['yj']+.14),(kb-k['jb']/2,k['yj'])),bez((kb-k['jb']/2,k['yj']),(kb-k['jb']/2,k['yj']-.1),(kb-k['bb']/2,-k['comp']+.1),(kb-k['bb']/2,-k['comp']))[1:]])]
    # centros da perna por altura
    zs=np.arange(.02,zg-.01,.02);cs=[]
    for z in zs:
        m=(abs(c.t[:,2]-z)<.006)&(c.t[:,0]>0)&(c.t[:,1]>-.4);q=c.t[m]
        if z<.13:q=c.t[(abs(c.t[:,2]-.14)<.006)&(c.t[:,0]>0)]
        cs.append((q.max(0)+q.min(0))/2)
    cs=np.array(cs)
    def poe(ar,frente):
        d=dict(ar);fo=np.asarray(d['fora']);de=np.r_[np.asarray(d['centro']),np.asarray(d['dentro'])[1:]][::-1]
        def f(U):
            y=U[:,1];z=z0+y;xo=np.interp(y,fo[:,1],fo[:,0]);xi=np.interp(y,de[:,1],de[:,0]);W=np.maximum(xo-xi,1e-3);t=np.clip((xo-U[:,0])/W,0,1);S=-1 if frente else 1;out=[]
            for i in range(len(U)):
                zz=z[i];cc=[np.interp(zz,zs,cs[:,j]) for j in(0,1)];esc=max((zz-(k['zcos']-k['comp']))/ (zg-(k['zcos']-k['comp'])),0)
                a=W[i]/np.pi*1.0;th=t[i]*np.pi;a=min(a,.105);L=np.array([cc[0]+a*np.cos(th),cc[1]+S*max(a,W[i]/np.pi)*np.sin(th)])
                ea,eb,ey=TAB(c,max(min(zz,1.15),zg+.02));ea+=.012;eb+=.015;th=t[i]*np.pi/2;Q=np.array([ea*np.cos(th),ey+S*eb*np.sin(th)])
                s=np.clip((zz-(zg-.01))/.09,0,1);s=s*s*(3-2*s);out.append([*(L*(1-s)+Q*s),zz])
            out=np.array(out);out[:,0]=np.maximum(out[:,0],.002);return out
        return f
    esp_=lambda ar,ren:[(ren+a,q) for a,q in ar]
    pf,pb=poe(F,True),poe(B,False);mir=lambda f:(lambda U:f(U*[-1,1])*[-1,1,1])
    P.painel('frente+',F,pf);P.painel('frente-',esp(F),mir(pf));P.painel('costas+',esp(B),lambda U:pb(U*[-1,1]));P.painel('costas-',B,lambda U:pb(U)*[-1,1,1])
    # cos: tira inteira, comeca no centro da frente e da a volta (lado + primeiro)
    a,b=k['wf']*k['ap'],np.hypot(k['wb'],sb)*k['ap'];hc=k['hcos']
    C=[('f+',reta((0,0),(a,0))),('c+',reta((a,0),(a+b,0))),('c-',reta((a+b,0),(a+2*b,0))),('f-',reta((a+2*b,0),(2*a+2*b,0))),('d',reta((2*a+2*b,0),(2*a+2*b,hc))),('topo',reta((2*a+2*b,hc),(0,hc))),('e',reta((0,hc),(0,0)))]
    ea,eb,ey=TAB(c,z0+.01);per=2*(a+b)
    def pc(U):
        x=U[:,0];s=np.where(x<=a+b,1,-1);x=np.where(x>a+b,per-x,x);t=np.where(x<a,x/a*np.pi/2,np.pi/2+(x-a)/b*np.pi/2)
        return np.c_[s*(ea+.012)*np.sin(t),ey-(eb+.015)*np.cos(t),z0+U[:,1]+np.where(x>a,(x-a)/b*sb,0)]
    P.painel('cos',C,pc)
    for s in '+-':
        for e in('fora','dentro'):P.cose('frente'+s,e,'costas'+s,e)
        P.cose('frente'+s,'cos','cos','f'+s);P.cose('costas'+s,'cos','cos','c'+s)
    P.cose('frente+','centro','frente-','centro');P.cose('costas+','centro','costas-','centro');P.cose('cos','d','cos','e')
    P.malha();print('vertices',len(P.x),'cos',per);return P
def simula(P,K,k):
    P.molas(estica=1e-7,dobra=k['dobra'],comprime=8e-7,longe=[(.022,k['duro']),(.034,k['duro']*1.5)])
    ic=np.zeros(len(P.x),bool);a,b=P.P['cos']['faixa'];ic[a:b]=1
    alvo=P.x.copy();ka=np.where(ic,.05,0)
    P.sim(K,80,sub=12,grav=0,amort=6,rampa=55,atr=.05,vmax=1.5,auto=False,marg=k['marg'],alvo=alvo,kalvo=ka);print('costurou',time.time()-T0)
    # cos preso na altura: puxa so no z
    def seg(q,**kw):
        al=P.x.copy();al[:,2]=alvo[:,2];P.sim(K,q,alvo=al,kalvo=np.where(ic,.02,0),marg=k['marg'],**kw)
    for i in range(10):seg(12,sub=16,amort=3,atr=.25,vmax=1.5)
    for i in range(20):seg(12,sub=18,amort=2,atr=.15 if i<14 else .5)
    for i in range(6):seg(15,sub=18,amort=10,atr=.7)
    print('assentou',time.time()-T0)
    d=np.linalg.norm(P.x[P.cs[:,0]]-P.x[P.cs[:,1]],axis=1);print('costura max mm',1000*d.max(),'med',1000*d.mean())
    l=np.linalg.norm(P.x[P.e[:,0]]-P.x[P.e[:,1]],axis=1)/P.L;print('estica p1 50 99 max',np.percentile(l,[1,50,99,100]))
def salva(P,n,**x):pickle.dump(dict(x=P.x,f=P.f,uv=P.uv,pn=P.pn,cs=P.cs,ordem=P.ordem,idx=P.idx,S=P.S,contornos={a:P.P[a]['a'] for a in P.ordem},faixa={a:P.P[a]['faixa'] for a in P.ordem},**x),open(n+'.pkl','wb'))
def botas(n):
    d=pickle.load(open(f'bota_{n}.pkl','rb'));out=[]
    for V,f,m in d['T']:
        if m in('couro','sola','vira','cadarco','metal'):
            out+= [(V,f),(V*[-1,1,1],f)]
    return out
ELE=dict(chao=-.026,zcos=1.02,wf=.208,wb=.212,hf=.250,hb=.264,ef=.052,eb=.112,hd=.20,gf=.252,jf=.210,jb=.236,bf=.196,bb=.222,yj=-.56,comp=1.045,sobe=.035,cb=.028,ap=.985,hcos=.040,dobra=1.2e-4,duro=4e-5,marg=.004)
ELA=dict(chao=-.036,zcos=1.045,wf=.178,wb=.180,hf=.236,hb=.250,ef=.046,eb=.100,hd=.215,gf=.292,jf=.212,jb=.240,bf=.212,bb=.240,yj=-.60,comp=1.012,sobe=.028,cb=.026,ap=.985,hcos=.045,dobra=1.2e-4,duro=4e-5,marg=.004)
def outras(n):
    import ver
    if n!='ela':return []
    x,f=ver.solda(pickle.load(open('ela_regata.pkl','rb')));return [(x,f[x[f][:,:,2].min(1)>ELA['zcos']])]
if __name__=='__main__':
    n=sys.argv[1];h=float(sys.argv[2]);k=dict(ele=ELE,ela=ELA)[n];c=Corpo(n);K=Campo(c.v,c.f,extra=botas(n)+outras(n),chao=k['chao']);P=faz(c,k,h);simula(P,K,k);salva(P,n+'_calca')
