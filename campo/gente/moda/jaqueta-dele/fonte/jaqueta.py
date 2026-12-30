from veste import *;import time,sys,pickle,ver
from calca import salva
T0=time.time()
def faz(c,k,h):
    z0=c.topo(.10)+k.get('sobe',.02);P=Peca(h)
    def contorno(gd,frente):
        cav=bez((k['peito'],-k['cava']),(k['ombro']-.004,-k['cava']+.0),(k['ombro']-(.030 if frente else .018),-k['cava']*.55),(k['ombro'],-k['desce']))
        omb=reta((k['ombro'],-k['desce']),(k['gl'],0));g=bez((k['gl'],0),(k['gl']*.96,-gd*.75),(k['gl']*.6,-gd),(0,-gd));lat=bez((k['barra'],-k['comp']),(k['barra'],-k['comp']*.8),(k['cint'],-k['comp']*.68),(k['peito'],-k['cava']))
        return cav,omb,g,lat
    larg=lambda y:np.interp(-y,[0,k['cava'],k['comp']],[k['peito'],k['peito'],k['barra']])
    cav,omb,g,lat=contorno(k['gf'],True);cf=comp(cav);lf=comp(g)
    F=[('barra',reta((0,-k['comp']),(k['barra'],-k['comp']))),('lat',lat),('cava',cav),('ombro',omb),('gola',g),('centro',reta((0,-k['gf']),(0,-k['comp'])))]
    ab=k['abre'];base=tronco(c,z0,True,larg,amax=c.ax[0]+.02)
    def pf(U):
        w=larg(-.3);V=U.copy();V[:,0]=ab+U[:,0]*(1-ab/k['peito']);X=base(V);X[:,1]-=.03;return X
    mir=lambda f:(lambda U:f(U*[-1,1])*[-1,1,1])
    P.painel('frente+',F,pf);P.painel('frente-',esp(F),mir(pf))
    cv,om,g,lt=contorno(k['gt'],False);cb=comp(cv);lb=comp(g)
    gg=np.r_[g,(g[::-1]*[-1,1])[1:]];m=lambda q:q[::-1]*[-1,1]
    B=[('barra',reta((-k['barra'],-k['comp']),(k['barra'],-k['comp']))),('lat-',lt),('cava-',cv),('ombro-',om),('gola',gg),('ombro+',m(om)),('cava+',m(cv)),('lat+',m(lt))]
    tb=tronco(c,z0,False,larg,amax=c.ax[0]+.02);P.painel('costas',B,lambda U:tb(U)+[0,.02,0])
    lo,hi=.1,.35
    for _ in range(40):
        wb=(lo+hi)/2
        if 2*comp(cabeca(wb,k['cap']))>(cf+cb)*1.03:hi=wb
        else:lo=wb
    mb=k['mbarra'];mc=k['mcomp'];ca=cabeca(wb,k['cap']);cot=-(mc+k['cap'])*.5;wc=(wb+mb)/2+.004
    L=bez((mb,-mc),(mb,-mc+.12),(wc,cot-.06),(wb,-k['cap']))
    M=[('barra',reta((-mb,-mc),(mb,-mc))),('sub+',L),('cavaT',ca[::-1]),('cavaF',ca*[-1,1]),('sub-',(L*[-1,1])[::-1])]
    r0=lambda s:np.interp(s,[0,k['cap'],mc],[wb,wb,mb]);print('biceps',2*wb,'punho',2*mb)
    av=-.035;pm=manga(c,1,r0,avanco=av,abre=1.08);pul=np.linalg.norm(c.co-c.om)+np.linalg.norm(c.pu-c.co)
    P.painel('manga+',M,pm);P.painel('manga-',[({'sub+':'sub-','sub-':'sub+'}.get(a,a),q) for a,q in esp(M)],mir(pm))
    for s in '+-':
        P.cose('frente'+s,'lat','costas','lat'+s);P.cose('frente'+s,'ombro','costas','ombro'+s);P.cose('frente'+s,'cava','manga'+s,'cavaF');P.cose('costas','cava'+s,'manga'+s,'cavaT');P.cose('manga'+s,'sub+','manga'+s,'sub-')
    # gola: tira de centro a centro. comeca no centro da frente, lado -
    a=lf;b=lb;hg=k['hgola'];cu=k.get('ponta',.0)
    G=[('g+',reta((0,0),(a,0))),('gt',reta((a,0),(a+b,0))),('g-',reta((a+b,0),(2*a+b,0))),('p-',reta((2*a+b,0),(2*a+b+cu,hg))),('topo',reta((2*a+b+cu,hg),(-cu,hg))),('p+',reta((-cu,hg),(0,0)))]
    ey=sum(c.y_em(z0-.01,0))/2
    def pg(U):
        x=np.clip(U[:,0],0,2*a+b);t=np.where(x<a,-np.pi/2+.45+(x/a)*(np.pi/2-.45),0);t=np.where((x>=a)&(x<a+b),(x-a)/b*np.pi,t);t=np.where(x>=a+b,np.pi+(x-a-b)/a*(np.pi/2-.45),t)
        X=np.cos(t);Y=np.sin(t);R=.100
        vi=k.get('vinco');y=U[:,1];Rr=np.full(len(y),R);zz=y
        if vi:q=np.maximum(y-vi,0);zz=np.where(y>vi,vi-q*.80,y);Rr=R+np.where(y>vi,.007+q*.55,0)
        return np.c_[X*Rr,ey+Y*Rr-.01*(Y<0),z0+.012-.075*np.clip(-Y,0,1)+zz]
    P.painel('gola',G,pg)
    for s in '+-':P.cose('frente'+s,'gola','gola','g'+s)
    P.cose('costas','gola','gola','gt')
    if k.get('punho'):
        hp=k['punho'];mp=k['punhol']
        U_=[('m',reta((-mp,0),(mp,0))[::-1]),('e',reta((-mp,0),(-mp,-hp))),('b',reta((-mp,-hp),(mp,-hp))),('d',reta((mp,-hp),(mp,0)))]
        rp=lambda s:np.full(np.shape(s),mp)
        pp=manga(c,1,rp,avanco=av+mc+.004,abre=1.15);P.painel('punho+',U_,pp);P.painel('punho-',[({'d':'e','e':'d'}.get(q,q),v) for q,v in esp(U_)],mir(pp))
        for s in '+-':P.cose('manga'+s,'barra','punho'+s,'m');P.cose('punho'+s,'d','punho'+s,'e')
    if k.get('cos'):
        hc=k['cos'];q=k['coscircf'];r=k['coscirct']
        C=[('b',reta((-r-q,-hc),(r+q,-hc))),('p+',reta((r+q,-hc),(r+q,0))),('f+',reta((r+q,0),(r,0))),('t',reta((r,0),(-r,0))),('f-',reta((-r,0),(-r-q,0))),('p-',reta((-r-q,0),(-r-q,-hc)))]
        zc=z0-k['comp']-.004;ea,eb,ey2=TAB(c,zc);ea+=.045;eb+=.05
        def pc(U):
            t=np.where(abs(U[:,0])<r,U[:,0]/r*np.pi/2,np.sign(U[:,0])*(np.pi/2+(abs(U[:,0])-r)/q*(np.pi/2-.3)));return np.c_[-ea*np.sin(t),ey2+eb*np.cos(t),zc+U[:,1]]
        # visto de tras: x do molde = -x do corpo
        P.painel('cos',C,pc);P.cose('costas','barra','cos','t');P.cose('frente-','barra','cos','f+');P.cose('frente+','barra','cos','f-')
    P.malha();P.k=k;P.c=c;print('vertices',len(P.x),'cava',cf+cb,'gola',2*a+b);return P
def simula(P,K,k):
    if k.get('vinco'):P.vinco=[('gola',k['vinco'])]
    d=k['duro'];P.molas(estica=1e-7,dobra=k['dobra'],comprime=6e-7,longe=[(.022,d),(.035,d*1.5),(.05,d*3)][:k.get('nl',3)])
    n=len(P.x);m=k['marg']
    P.sim(K,110,sub=14,grav=0,amort=6,rampa=60,atr=.05,vmax=1.5,auto=False,marg=m);print('costurou',time.time()-T0)
    ce=np.r_[P.idx['frente+','centro'],P.idx['frente-','centro']];ka=np.zeros(n);ka[ce]=.004
    if k.get('punho_em'):
        mb=np.r_[P.idx['manga+','barra'],P.idx['manga-','barra']];cp=P.c;L1=np.linalg.norm(cp.co-cp.om);u1=nn(cp.co-cp.om);w1=nn(cp.pu-cp.co);sm=np.sign(P.x[mb,0])[:,None]*[1,0,0]+[0,1,1]
        def prende(al,kk):
            q=P.x[mb]*sm;t=(q-cp.co)@w1;alv=k['punho_em']-.030-L1+.004;q=q+np.outer(np.minimum(alv-t,0),w1);al[mb]=q*sm;kk[mb]=.010
    a,b=P.P['gola']['faixa'];hg=k['hgola'];gy=P.uv[a:b,1]
    for i in range(k.get('passos',26)):
        al=P.x.copy();kk=np.zeros(n)
        if 1:kk[ce]=k.get('pux',.004) if i<16 else k.get('pux',.004)*.4;lad=np.r_[np.ones(len(P.idx['frente+','centro'])),-np.ones(len(P.idx['frente-','centro']))];al[ce,0]=lad*np.maximum(k['vao'],lad*al[ce,0])
        if k.get('punho_em'):prende(al,kk)
        if 0:
            j=a+np.where(gy>k['vinco']+.012)[0];o=P.x[j]*[1,1,0]-[0,.03,0];o/=np.linalg.norm(o,axis=1)[:,None]+1e-9
            al[j]=P.x[j]+o*.012+[0,0,-.02 if i>3 else 0.004];kk[j]=.02
        P.sim(K,12,sub=18,amort=2.5,atr=(.08 if i<16 else .5),alvo=al,kalvo=kk,marg=m,vmax=1.5)
    for i in range(5):
        al=P.x.copy();kk=np.zeros(n)
        if k.get('punho_em'):prende(al,kk)
        P.sim(K,18,sub=18,amort=10,atr=.8,marg=m,alvo=al,kalvo=kk)
    print('assentou',time.time()-T0)
    d=np.linalg.norm(P.x[P.cs[:,0]]-P.x[P.cs[:,1]],axis=1);print('costura max mm',1000*d.max(),'med',1000*d.mean())
    l=np.linalg.norm(P.x[P.e[:,0]]-P.x[P.e[:,1]],axis=1)/P.L;print('estica',np.percentile(l,[1,50,99,100]))
def couro(m):
    """molde da jaqueta a partir das medidas em cm (nomes do criador do MetaHuman). Mudou o corpo? Mude so o arquivo."""
    c=lambda k:m[k]/100
    return dict(peito=c('Chest')/4+.0285,cint=c('Waist')/4+.0695,barra=max(c('Waist')/4+.0595,c('Hip')/4+.016),comp=c('Height')*.368,ombro=.232*(c('Chest')/1.022)**.5,desce=.048,cava=.262*(c('Chest')/1.022)**.5,
        gl=c('Neck')/2/np.pi+.033,gf=.105,gt=.020,cap=.125,mbarra=c('Wrist')/2+.033,mcomp=c('Ombro ao punho')+.052,hgola=.045,abre=.11,pux=.02,vao=.085,duro=9e-6,dobra=2.2e-5,marg=.0052,sobe=.022,punho_em=c('Ombro ao punho')+.010)
import json as _js,os as _os
MED=_js.load(open('./medidas_ele.json'));ELE=couro(MED)
ELA=dict(peito=.255,cint=.246,barra=.238,comp=.445,ombro=.205,desce=.042,cava=.235,gl=.088,gf=.095,gt=.018,cap=.115,mbarra=.128,mcomp=.562,hgola=.082,ponta=.022,vinco=.034,abre=.07,vao=.085,duro=2.5e-5,dobra=9e-5,nl=2,marg=.0048,sobe=.018,punho=.058,punhol=.112,cos=.045,coscircf=.228,coscirct=.226)
if __name__=='__main__':
    n=sys.argv[1];h=float(sys.argv[2]);k=dict(ele=ELE,ela=ELA)[n];c=Corpo(n)
    SO='--so-corpo' in sys.argv   # sem camiseta e calca prontas: da a folga da camiseta na margem
    if SO:k['marg']+=.0025
    S=[] if SO else [ver.solda(pickle.load(open(f'{n}_{p}.pkl','rb'))) for p in dict(ele=['calca','camiseta'],ela=['regata','calca'])[n]]
    from ele_camiseta import cintos;K=Campo(c.v,c.f,extra=S+([] if SO else cintos(n)));P=faz(c,k,h);simula(P,K,k);salva(P,n+'_jaqueta')
