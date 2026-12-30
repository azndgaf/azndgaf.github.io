# botas texturizadas, cinto, passadores, botoes, rebites, ziper, corrente, relogio, argola
import numpy as np,pickle,sys,ctypes;sys.path.insert(0,'.')
from scipy.ndimage import gaussian_filter,map_coordinates,zoom
from PIL import Image
import bota;from bota import ss,ruido
W='./'
def nz(a):return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
def lin(c):c=np.asarray(c,float)/255;return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def srgb(c):c=np.clip(c,0,1);return (np.where(c<.0031308,c*12.92,1.055*c**(1/2.4)-.055)*255+.5).astype(np.uint8)
def tex_bota(q):
    b=bota.Bota(q,2048,1024);h=b.h/1e-3;v,g,a=b.v,abs(b.g),b.a;L,E,Z=b.P0[...,0],b.P0[...,1],b.P0[...,2]
    al=np.clip(h-gaussian_filter(h,(7,7),mode=('nearest','wrap')),-1,1);n1=ruido(L.shape,22,51);n2=ruido(L.shape,90,52);n3=ruido(L.shape,3,53)
    bico=np.exp(-((L-.095)/.030)**2)*ss(.055,.0,Z);risco=np.clip(ruido(L.shape,(.5,16),54)-2.4,0,1)+np.clip(ruido(L.shape,(12,.5),55)-2.6,0,1)
    dob=np.clip(b.rug,0,1)
    g_=.10+.35*bico*(.7+.4*n1)+.45*np.clip(al,0,1)*1.3+.16*dob*np.clip(n1,0,2)+.10*n2+.40*risco*np.clip(.5+n2*.5,0,1);g_=np.clip(g_,0,1)
    if q=='ele':c0,c1,c2,fio=lin([44,28,19]),lin([104,66,40]),lin([156,116,80]),lin([132,100,62])
    else:c0,c1,c2,fio=lin([17,16,16]),lin([52,46,42]),lin([112,100,90]),lin([40,38,37])
    mx=lambda x,y,t:x+(y-x)*np.clip(t,0,1)[...,None]
    C=mx(mx(c0[None,None]*(1+.12*n1[...,None]),c1,g_*1.3),c2,np.clip(g_-.55,0,1)*1.8);C=C*(1-.55*np.clip(-al*1.6,0,1))[...,None];C=mx(C,C*.6,b.ling);C=mx(C,fio,b.linhaM)
    suja=ss(.028,.0,Z)*(.6+.35*n1+.2*n2);C=mx(C,lin([98,86,72]),np.clip(suja,0,1)*.55)
    R=np.clip(.36+.22*g_+.05*n1+.25*np.clip(suja,0,1)+.12*np.clip(-al,0,1),.2,.95)
    N=b.normal(b.P);save=lambda n,A:Image.fromarray(A[::-1]).save(W+f'tex/{q}_bota_{n}.jpg',quality=92,subsampling=0)
    save('cor',srgb(C));save('orm',(np.dstack([np.clip(1+al*.6,.35,1),R,0*R])*255).astype(np.uint8))
    passo=(28,34);lo={}
    for tipo,(pv,pu) in dict(jogo=(30,38),alta=(8,10)).items():
        rows=np.unique(np.r_[np.arange(0,b.NV,pv),b.NV-1]);cols=np.arange(0,b.NU,pu);cols=np.r_[cols,b.NU]
        hs=gaussian_filter(b.h,(4,4),mode=('nearest','wrap'));Pb=b.P0+b.N0*hs[...,None];Pw=np.concatenate([Pb,Pb[:,:1]],1);Q=Pw[rows][:,cols];NN=b.normal(Pb);Nw=np.concatenate([NN,NN[:,:1]],1)[rows][:,cols]
        n,m=Q.shape[:2];I=np.arange(n*m).reshape(n,m);f=np.r_[np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:]],-1).reshape(-1,3),np.stack([I[:-1,:-1],I[1:,1:],I[1:,:-1]],-1).reshape(-1,3)]
        x=Q.reshape(-1,3);nn=Nw.reshape(-1,3);u=np.stack(np.meshgrid(cols/b.NU,(rows+.5)/b.NV),-1).reshape(-1,2)
        fn=np.cross(x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]]);flip=(fn*nn[f[:,0]]).sum(1).mean()<0
        if flip:f=f[:,::-1]
        lo[tipo]=(x,f,nn,u)
        if tipo=='jogo':
            # normal da malha leve interpolada em bloco
            ci=np.interp(np.arange(b.NU),cols,np.arange(len(cols)));ri=np.interp(np.arange(b.NV),rows,np.arange(len(rows)));rr,cc=np.meshgrid(ri,ci,indexing='ij');Nl=nz(np.stack([map_coordinates(Nw[...,k],[rr,cc],order=1) for k in range(3)],-1))
            T=np.roll(b.P0,-1,1)-np.roll(b.P0,1,1);T=nz(T-(T*Nl).sum(-1,keepdims=True)*Nl);B=np.cross(Nl,T);dv=np.gradient(b.P0,axis=0);s=np.sign((B*dv).sum(-1).mean());B=B*s
            M=np.stack([(N*T).sum(-1),(N*B).sum(-1),(N*Nl).sum(-1)],-1);save('normal',((nz(M)*.5+.5)*255+.5).astype(np.uint8))
    return b,lo
def caixa(c,ex,ey,ez,a):
    s=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]])*np.asarray(a)/2;V=c+s[:,:1]*ex+s[:,1:2]*ey+s[:,2:]*ez
    return V,np.array([[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]])
def quad(f):f=np.asarray(f);return np.r_[f[:,[0,1,2]],f[:,[0,2,3]]] if f.shape[1]==4 else f
def torno(c,ex,ey,ez,perfil,k=16):
    A=np.linspace(0,2*np.pi,k,endpoint=False);V=np.concatenate([c+r*np.cos(A)[:,None]*ex+r*np.sin(A)[:,None]*ey+h*ez for r,h in perfil]);n=len(perfil);I=np.arange(n*k).reshape(n,k);return V,quad(np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4))
def torno_forma(c,ex,ey,ez,perfil,fx,fy):
    k=len(fx);V=np.concatenate([c+(r*fx)[:,None]*ex+(r*fy)[:,None]*ey+h*ez for r,h in perfil]);n=len(perfil);I=np.arange(n*k).reshape(n,k);f=quad(np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4))
    return V,(f if np.cross(ex,ey)@ez>0 else f[:,::-1])
def tubo(c,r,k,fecha=False,up=None,ach=1):
    c=np.asarray(c,float);t=(np.roll(c,-1,0)-np.roll(c,1,0)) if fecha else np.gradient(c,axis=0);t=nz(t);u=[];a=np.array([0,0,1.])
    for i in range(len(c)):
        a=up[i] if up is not None else a;a=nz(a-(a@t[i])*t[i]);u.append(a)
    u=np.array(u);w=np.cross(t,u);A=np.linspace(0,2*np.pi,k,endpoint=False);V=(c[:,None]+r*(np.cos(A)[None,:,None]*u[:,None]*ach+np.sin(A)[None,:,None]*w[:,None])).reshape(-1,3);n=len(c);I=np.arange(n*k).reshape(n,k);J=np.roll(I,-1,0) if fecha else I[1:];I0=I if fecha else I[:-1]
    return V,quad(np.stack([I0,np.roll(I0,-1,1),np.roll(J,-1,1),J],-1).reshape(-1,4)[:,::-1])
def fita(C,up,N,larg,esp,fecha=False):
    """tira com canto quebrado: C centro, up largura, N para fora"""
    sec=[(-.5,0),(-.5,.7),(-.44,1),(0,1.06),(.44,1),(.5,.7),(.5,0)];V=np.stack([C+up*(a*larg)+N*(b*esp) for a,b in sec],1);n,m=V.shape[:2];I=np.arange(n*m).reshape(n,m);J=np.roll(I,-1,0) if fecha else I[1:];I0=I if fecha else I[:-1]
    f=quad(np.stack([I0[:,:-1],I0[:,1:],J[:,1:],J[:,:-1]],-1).reshape(-1,4));d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];uv=np.stack([np.repeat(d[:,None],m,1),np.repeat((np.array([a for a,_ in sec])*larg)[None],n,0)],-1).reshape(-1,2);V=V.reshape(-1,3)
    fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]);nn=np.repeat(N[:,None],m,1).reshape(-1,3)
    if (fn*nn[f[:,0]]).sum()<0:f=f[:,::-1]
    return V,f,uv
def solta_fio(q,comp,n,raio,z0,campo,y0):
    """corrente que cai no peito: fio fechado com colisao"""
    import molde;t=np.linspace(0,2*np.pi,n,endpoint=False);R=comp/2/np.pi;x=np.c_[R*.97*np.sin(t),y0-R*np.cos(t)*1.03,z0+.02*np.cos(t)*-1].astype('f');i=np.arange(n);j=np.roll(i,-1);k=np.roll(i,-2);e=np.r_[np.c_[i,j],np.c_[i,k]].astype(np.int32);l=comp/n;Lr=np.r_[np.full(n,l),np.full(n,2*l)].astype('f');C=np.r_[np.full(n,1e-8),np.full(n,2e-3)].astype('f');v=np.zeros((n,3),'f');w=np.ones(n,'f');P=lambda a:a.ctypes.data_as(ctypes.c_void_p);F=ctypes.c_float;z=np.zeros((1,2),np.int32);sl=np.zeros(1,'f');mg=np.full(n,raio,'f');uv=np.c_[np.arange(n)*l,0*t].astype('f').copy();pn=np.zeros(n,np.int32)
    for am,at,qd in((1.5,.05,240),(8,.6,120)):molde.lib.sim(n,P(x),P(v),P(w),2*n,P(e),P(Lr),P(C),P(C),0,P(z),P(sl),P(campo.d),*campo.d.shape,P(campo.o),F(campo.c),P(mg),F(at),F(9.8),F(am),qd,20,F(.001),P(uv),P(pn),F(0),F(1.5),None,None,0,None)
    return x.astype(float)
def elos(c,comp,larg,fio,k,ks):
    n=len(c);t=nz(np.roll(c,-1,0)-np.roll(c,1,0));VV=[];FF=[];b=0;a=np.array([0.,-1,0])
    for i in range(n):
        a=nz(a-(a@t[i])*t[i]);w=np.cross(t[i],a);ang=np.pi/4*(1 if i%2 else -1);s=np.cos(ang)*w+np.sin(ang)*a;m=np.cross(t[i],s);A=np.linspace(0,2*np.pi,k,endpoint=False);cc=c[i]+(comp/2)*np.cos(A)[:,None]*t[i]+(larg/2)*np.sin(A)[:,None]*s
        V,f=tubo(cc,fio,ks,True,up=np.repeat(m[None],k,0));VV.append(V);FF.append(f+b);b+=len(V)
    return np.concatenate(VV),np.concatenate(FF)
def faz(q,tipo,bt):
    import calca,jaqueta;from atlas import Atlas;from veste import Corpo;import molde,ver
    b,lo=bt;out=[];ele=q=='ele';hi=tipo=='alta'
    def add(peca,mat,V,f,uv=None,n=None,m=None):out.append(dict(peca=peca,mat=mat,x=np.asarray(V,float),f=np.asarray(f),uv=uv,n=n,m=m))
    # botas
    x,f,nn,u=lo[tipo];X=b.mundo(x);d0=np.array([*b.c['d'],0]);e0=np.array([-d0[1],d0[0],0]);Nn=nn[:,:1]*d0+nn[:,1:2]*e0+nn[:,2:]*[0,0,1]
    ref=[]
    ref.append(('couro',X,f,u,Nn))
    In=b.P0-b.N0*.0022;st=2048//(48 if not hi else 128);r=np.concatenate([b.P[-1:],In[-1:]+[0,0,-.0005],In[-110::50 if not hi else 20][::-1]])[:,::st];n,m=r.shape[:2];I=np.arange(n*m).reshape(n,m);ff=quad(np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4));ref.append(('forro',b.mundo(r.reshape(-1,3)),ff[:,::-1],None,None))
    V,ff,t=b.solado(120 if not hi else 480);ff=quad(ff);t=np.r_[t,t];V=b.mundo(V)
    if not hi: # tira filas que quase nao aparecem
        nc=120;keep=[0,2,3,4,6,8,10,12,15,16,19] ;keep=[k for k in keep if k<len(V)//nc];V2=np.concatenate([V[k*nc:(k+1)*nc] for k in keep]);I=np.arange(len(keep)*nc).reshape(-1,nc);ff=np.stack([I[:-1],I[1:],np.roll(I,-1,1)[1:],np.roll(I,-1,1)[:-1]],-1).reshape(-1,4);ff=quad(ff);tg=np.repeat([0 if k<5 else 1 for k in keep[:-1]],nc);t=np.r_[tg,tg];u_=I[-1];h=nc//2;cap=np.array([[u_[a],u_[a+1],u_[nc-a-2],u_[(nc-a-1)%nc]] for a in range(h-1)]);cap=quad(cap);ff=np.r_[ff,cap];t=np.r_[t,np.ones(len(cap),int)];V=V2
    ref.append(('vira',V,ff[t<1],None,None));ref.append(('sola',V,ff[t>=1],None,None))
    T0=b.tubo;b.tubo=(lambda c,r,k=8,ach=1.,up=None:T0(c,r,8,ach,up)) if hi else (lambda c,r,k=8,ach=1.,up=None:T0(np.asarray(c)[np.unique(np.linspace(0,len(c)-1,11).astype(int))],r,5,ach,None if up is None else np.asarray(up)[np.unique(np.linspace(0,len(c)-1,11).astype(int))]))
    for (V,ff),mt in b.cadarco():
        if mt=='metal' and not hi:
            V=V.reshape(5,20,3)[[1,3,4]][:,::3];n,m=V.shape[:2];I=np.arange(n*m).reshape(n,m);ff=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4);V=V.reshape(-1,3)
        ref.append(({'metal':'ilhos'}.get(mt,mt),b.mundo(V),quad(ff),None,None))
    b.tubo=T0
    for g,ld in((1,'e'),(-1,'d')):
        M=np.array([g,1,1.])
        for mt,V,ff,uv,n in ref:add('laco' if mt=='laco' else 'bota','cadarco' if mt=='laco' else mt,V*M,ff if g>0 else ff[:,::-1],uv,None if n is None else n*M)
    # cinto
    A=Atlas(q+'_calca',256);k=calca.ELE if ele else calca.ELA;hc=k['hcos'];per=2*k['ap']*(k['wf']+np.hypot(k['wb'],k['sobe']));y=hc*.5;lar=.036 if ele else .028;es=.0032;N_=72 if not hi else 240
    xs=np.linspace(.002,per-.002,N_);P,n,tu,up=A.acha('cos',np.c_[xs,np.full(N_,y)])
    from scipy.ndimage import gaussian_filter1d as g1
    P=g1(P+n*.0042,2 if not hi else 6,axis=0,mode='wrap');n=nz(g1(n,2 if not hi else 6,axis=0,mode='wrap'));up=nz(g1(up,3,axis=0,mode='wrap'));V,f,uv=fita(P,up,n,lar,es,True);add('cinto','couro_cinto',V,f,uv)
    s=np.linspace(.012,.125,14 if not hi else 40);Pq,nq,_,uq=A.acha('cos',np.c_[s,np.full(len(s),y)]);Pq=Pq+nq*(.0042+es+.0006+.0015*ss(.02,.0,s)[:,None]);V,f,uv=fita(Pq,uq,nq,lar*.985,es*.9);add('cinto','couro_cinto',V,f,uv)
    c,n0,t0,u0=[a[0] for a in A.acha('cos',[[.004,y]])];c=c+n0*(.0042+es+.003);h2=lar/2+.006;w2=.017
    a=np.linspace(0,2*np.pi,40 if hi else 20,endpoint=False);sq=lambda v,e:np.sign(v)*abs(v)**e;cc=c+(w2*sq(np.cos(a),.35))[:,None]*t0+(h2*sq(np.sin(a),.35))[:,None]*u0;V,f=tubo(cc,.0021,8 if hi else 6,True,up=np.repeat(n0[None],len(a),0),ach=.8);add('cinto','metal_fivela',V,f)
    V,f=tubo([c-t0*w2,c-t0*w2*.4+n0*.0024,c+t0*w2*.5+n0*.0022,c+t0*w2*1.04+n0*.0014],.0017,6);add('cinto','metal_fivela',V,f)
    for xc in((lambda a,b_:[.075,a-.01,a+b_,per-a+.01,per-.075])(k['wf']*k['ap'],np.hypot(k['wb'],k['sobe'])*k['ap'])):
        P,n,tu,up=[v[0] for v in A.acha('cos',[[xc,y]])];h=hc/2+.004;w=.0055
        pr=[(-h,.0008),(-h+.001,.0022),(-lar/2-.001,.006+es),(0,.0068+es),(lar/2+.001,.006+es),(h-.001,.0022),(h,.0008)];VV=np.array([[P+up*a_+n*b_-tu*w,P+up*a_+n*b_+tu*w] for a_,b_ in pr]);r=np.arange(7);f=quad(np.array([[2*i,2*i+1,2*i+3,2*i+2] for i in range(6)]));u=[[A.uv('cos',[[xc+sg*w,np.clip(y+a_,.003,hc-.003)]])[0] for sg in(-1,1)] for a_,_ in pr];m=[[[xc+sg*w,y+a_] for sg in(-1,1)] for a_,_ in pr];add('calca',q+'_calca',VV.reshape(-1,3),f,np.array(u).reshape(-1,2),None,np.array(m).reshape(-1,2))
    def botao(A,p,xy,R,mat,peca,alt=.0022):
        P,n,tu,tv=[v[0] for v in A.acha(p,[xy])];V,f=torno(P,tu,tv,n,[(R*.45,.0004),(R*.9,alt*.55),(R,alt*.8),(R*.94,alt),(R*.74,alt*.86),(R*.66,alt*.95),(R*.2,alt*1.1),(0.00001,alt*1.12)] if hi or R>.005 else [(R,.0002),(R*.92,alt),(0.00001,alt*1.15)],24 if hi else(12 if R>.005 else 7));add(peca,mat,V,f)
    for sx in(1,-1):
        p='frente+' if sx>0 else 'frente-';w=k['wf']
        for xy in((w-.103,-.004),(w-.006,-.086)):botao(A,p,(xy[0]*sx,xy[1]),.0042,'metal_rebite','calca',.0014)
    # jaqueta
    J=Atlas(q+'_jaqueta',256);kj=jaqueta.ELE if ele else jaqueta.ELA
    if ele:
        for p,sx in(('frente+',1),('frente-',-1)):
            y0,y1=-kj['gf']-.004,-kj['comp']+.006;pas=.0042 if not hi else .0026;ys=np.arange(y1,y0,pas);P,n,tu,tv=J.acha(p,np.c_[np.full(len(ys),.0012*sx),ys]);VV=[];FF=[];o=0
            for i in range(len(ys)):V,f=caixa(P[i]-tu[i]*sx*.0026-n[i]*.0006,tu[i],tv[i],n[i],(.0040,pas*.50,.0021));VV.append(V);FF.append(f+o);o+=8
            add('jaqueta','metal_ziper',np.concatenate(VV),np.concatenate(FF));ys=np.linspace(y1,y0,40 if not hi else 120);P,n,tu,tv=J.acha(p,np.c_[np.full(len(ys),.006*sx),ys]);a=P-n*.0014;b_=P-tu*sx*.0068-n*.0010;V=np.stack([a,b_],1).reshape(-1,3);r=np.arange(len(ys)-1);f=quad(np.stack([2*r,2*r+1,2*r+3,2*r+2],-1));f=np.r_[f,f[:,::-1]] if 0 else f;add('jaqueta','fita_ziper',V,f)
        def puxa(p,xy,dr):
            P,n,tu,tv=[v[0] for v in J.acha(p,[xy])];e=nz(tu*dr[0]+tv*dr[1]);l=np.cross(n,e);pl=lambda C,a,b_,La,Lb,H,ex:(lambda A:torno_forma(C,a,b_,n,[(1,0),(1,H*.7),(.86,H),(.00001,H)],np.sign(np.cos(A))*abs(np.cos(A))**ex*La,np.sign(np.sin(A))*abs(np.sin(A))**ex*Lb))(np.linspace(0,2*np.pi,16 if not hi else 32,endpoint=False));V,f=pl(P+n*.0004,e,l,.0055,.0036,.0034,.7);add('jaqueta','metal_ziper',V,f);z_=np.array([0,0,1.]);z_=nz(z_-(z_@n)*n);V,f=pl(P+n*.0032-z_*.0125,z_,np.cross(n,z_),.0125,.0030,.0014,.55);add('jaqueta','metal_ziper',V,f)
        puxa('frente-',(-.066,-.260),(1,.3));puxa('frente+',(.143,-.436),(.3,-1));puxa('frente-',(-.143,-.436),(.3,-1));puxa('manga+',(.075,-.625),(0,1));puxa('manga-',(-.075,-.625),(0,1));puxa('frente+',(.003,-kj['comp']+.02),(0,1))
        botao(J,'gola',(.016,.024),.0065,'metal_rebite','jaqueta',.0026)
    else:
        for i in range(5):botao(J,'frente+',(.0165,-.118-.076*i),.0082,'metal_rebite','jaqueta',.0032)
        L=kj['coscirct']+kj['coscircf'];botao(J,'cos',(-L+.0165,-.0225),.0082,'metal_rebite','jaqueta',.0032)
        for sx in(1,-1):botao(J,'frente+' if sx>0 else 'frente-',(.121*sx,-.203),.0070,'metal_rebite','jaqueta',.003)
        for sx in(1,-1):botao(J,'punho+' if sx>0 else 'punho-',(sx*(kj['punhol']-.018),-.029),.0078,'metal_rebite','jaqueta',.003)
    # corrente no pescoco
    c=Corpo(q);D=pickle.load(open(W+(q+('_camiseta_f' if ele else '_regata_f')+'.pkl'),'rb'));K=molde.Campo(c.v,c.f,c=.003,extra=[(D['X'],D['F'])]);y0=sum(c.y_em(c.topo(.10),0))/2
    n=92 if ele else 118;comp=.585 if ele else .47;zz_=np.arange(c.topo(.10)+.02,c.topo(.10)+.11,.005);lg=[np.ptp(c.t[(abs(c.t[:,2]-z)<.005)&(abs(c.t[:,0])<.12)][:,0]) for z in zz_];zc=zz_[int(np.argmin(lg))];pe=c.t[(abs(c.t[:,2]-zc)<.006)&(abs(c.t[:,0])<.12)];y0=(pe[:,1].max()+pe[:,1].min())/2;print('pescoco raio',np.ptp(pe[:,0])/2,np.ptp(pe[:,1])/2,'y',y0);cc=solta_fio(q,comp,n,.0022 if ele else .0014,zc,K,y0)
    V,f=elos(cc,comp/n*1.28,.0043 if ele else .0024,.00072 if ele else .00042,12 if hi else 6,6 if hi else 3);add('corrente','prata' if ele else 'ouro',V,f);baixo=cc[cc[:,2].argmin()];print(q,'corrente cai em z',baixo)
    if not ele:
        V,f=torno(baixo+[0,-.0012,-.0062],np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,-1.,0]),[(.0048,-.0005),(.0052,0),(.0048,.0006),(.0040,.0004),(.00001,.0005)],20 if hi else 12);add('corrente','ouro',V,f)
        a=np.linspace(0,2*np.pi,48 if hi else 24,endpoint=False);V,f=tubo(np.c_[0*a,.0085*np.sin(a),-.0085+.0085*np.cos(a)],.0011,8 if hi else 6,True);add('argola_na_origem','ouro',V,f)
    else:
        # relogio no pulso esquerdo
        w=nz(c.pu-c.co);cen=c.co+(c.pu-c.co)*.985;v=c.v[c.arm&(c.v[:,0]>0)];m=abs((v-cen)@w)<.004;q_=v[m];cen=(q_.max(0)+q_.min(0))/2;e1=nz(np.cross(w,[0,1,0]));e1*=np.sign(e1[0]);e2=np.cross(w,e1);r=np.c_[(q_-cen)@e1,(q_-cen)@e2];from scipy.spatial import ConvexHull;h=r[ConvexHull(r).vertices];th=np.arctan2(h[:,1],h[:,0]);R=np.hypot(h[:,0],h[:,1]);o=th.argsort();a=np.linspace(-np.pi,np.pi,36 if not hi else 90,endpoint=False);rr=np.interp(a,th[o],R[o],period=2*np.pi)+.0012;Pq=cen+rr[:,None]*(np.cos(a)[:,None]*e1+np.sin(a)[:,None]*e2);nn=nz(Pq-cen);V,f,uv=fita(Pq,np.repeat(w[None],len(a),0),nn,.018,.0022,True);add('relogio','couro_cinto',V,f,uv)
        i=np.argmax(nn[:,0]*.8+nn[:,1]*.45);p=Pq[i];z=nn[i];x_=w;y_=np.cross(z,x_);kk=40 if hi else 20;V,f=torno(p+z*.001,x_,y_,z,[(.0165,0),(.0185,.0012),(.0185,.0062),(.0172,.0078),(.0162,.0078),(.0158,.0068)],kk);add('relogio','aco',V,f);V,f=torno(p+z*.0076,x_,y_,z,[(.0160,0),(.00001,.0)],kk);add('relogio','mostrador',V,f)
        for g,l,w_ in((2.2,.0090,.0011),(.3,.0125,.0008)):V,f=caixa(p+z*.0081+(x_*np.cos(g)+y_*np.sin(g))*l*.45,x_*np.cos(g)+y_*np.sin(g),-x_*np.sin(g)+y_*np.cos(g),z,(l,w_,.0003));add('relogio','ponteiro',V,f)
        for i in range(12):
            g=i*np.pi/6;V,f=caixa(p+z*.0078+(x_*np.cos(g)+y_*np.sin(g))*.0134,x_*np.cos(g)+y_*np.sin(g),-x_*np.sin(g)+y_*np.cos(g),z,(.0026,.0007 if i%3 else .0013,.0003));add('relogio','ponteiro',V,f)
    return out
MAT=dict(forro=((.17,.12,.08),.85,0),vira=((.10,.055,.026),.62,0),sola=((.018,.018,.019),.72,0),cadarco=((.030,.021,.014),.85,0),ilhos=((.32,.26,.17),.40,1),couro_cinto=((.050,.028,.017),.48,0),metal_fivela=((.42,.40,.36),.33,1),metal_rebite=((.42,.30,.19),.38,1),metal_ziper=((.40,.38,.35),.34,1),fita_ziper=((.012,.012,.013),.9,0),prata=((.62,.60,.57),.24,1),ouro=((.80,.55,.24),.25,1),aco=((.48,.47,.45),.28,1),mostrador=((.012,.014,.018),.18,0),ponteiro=((.70,.68,.62),.4,1))
MATELA=dict(vira=((.013,.013,.013),.55,0),cadarco=((.012,.012,.012),.85,0),couro_cinto=((.016,.014,.013),.42,0),forro=((.05,.045,.04),.85,0),ilhos=((.36,.35,.33),.35,1))
def poe(ex,q):
    import foto,bpy;M={};pm={**MAT,**(MATELA if q=='ela' else {})}
    for i,d in enumerate(ex):
        if d['peca'] in('laco','argola_na_origem'):continue
        m=d['mat']
        if m not in M:
            if m=='couro':M[m]=foto.mat_peca(q+'_bota','jogo')
            elif m.endswith('_calca'):t=foto.TRAMA[m];M[m]=foto.mat_peca(m,'alta',t[0],t[1],t[2],sheen=t[3],kc=t[4])
            else:c,r,me=pm[m];M[m]=foto.liso(m,c,r,me)
        uv=d['uv'];o=foto.malha(d['peca'],d['x'],d['f'],uv,d['m'] if d['m'] is not None else uv,d['n']);o.data.materials.append(M[m])
        if d['mat'] in('metal_ziper','ponteiro','fita_ziper'):o.data.polygons.foreach_set('use_smooth',[False]*len(d['f']))
if __name__=='__main__':
    for q in sys.argv[1:]:
        bt=tex_bota(q);R={t:faz(q,t,bt) for t in('jogo','alta')};pickle.dump(R,open(W+f'extras2_{q}.pkl','wb'))
        for t in R:
            c={}
            for d in R[t]:c[d['peca']]=c.get(d['peca'],0)+len(d['f'])
            print(q,t,c,sum(c.values()))
