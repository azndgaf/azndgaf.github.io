"""Street 160: moto inteira, por função e varredura, com as ferramentas de pecas.py. Metros; x para a frente, y para a esquerda, z para cima; origem no chão, no meio dos eixos.
constroi() -> (Malha, ficha). As medidas vêm de seis.json (x de lá + 0,6555)."""
import numpy as np
from casca import *
from pecas import *
from leve import *
from scipy.ndimage import gaussian_filter, map_coordinates, spline_filter
from shapely.geometry import box, LineString
from shapely.affinity import rotate, translate
L=1.311; D=L/2; XF,XT=D,-D; R=.309; CAST=np.radians(27.3); EIXO=np.array([-np.sin(CAST),0,np.cos(CAST)])          # eixo de direção, para cima e para trás
def X(p): return [(x/1000+D,z/1000) for x,z in p]
class Perfil:
    """distância assinada até um polígono do plano x,z, lisa (grade de 2 mm)"""
    def __init__(s,pts,arred=.004,passo=.002,folga=.12):
        g=Polygon(curva_f(pts)) if arred>=0 else Polygon(pts); g=g.buffer(0); s.g=g; x0,z0,x1,z1=g.bounds; s.o=np.array([x0-folga,z0-folga]); s.h=passo; nx,nz=int((x1-x0+2*folga)/passo)+1,int((z1-z0+2*folga)/passo)+1; xx,zz=np.meshgrid(s.o[0]+passo*np.arange(nx),s.o[1]+passo*np.arange(nz),indexing='ij'); p=shapely.points(xx,zz); d=shapely.distance(p,g.exterior); d=np.where(shapely.contains(g,p),-d,d); s.a=spline_filter(gaussian_filter(d,abs(arred)/passo),3)
    def __call__(s,x,z): return map_coordinates(s.a,[(x-s.o[0])/s.h,(z-s.o[1])/s.h],order=3,mode='nearest',prefilter=False)
def curva_f(pts,n=14):
    """contorno fechado com cantos suaves (corta cantos duas vezes)"""
    p=np.array(pts,float)
    for _ in range(2): a=p; b=np.roll(p,-1,0); p=np.stack([a*.90+b*.10,a*.10+b*.90],1).reshape(-1,2)
    return p
def corpo(M,peca,P,larg,mat,passo,r=.02,y0=0.,extra=None,mats=None,f_y=None,bb=None):
    """volume com perfil P e meia largura larg(x,z); canto de raio r"""
    M.peca=peca; x0,z0,x1,z1=P.g.bounds; w=larg if callable(larg) else (lambda x,z:0*x+larg)
    def f(p):
        a=rmax(P(p[:,0],p[:,2]),(np.abs(p[:,1]-y0)-w(p[:,0],p[:,2]))*.95,r); return extra(p,a) if extra else a
    ym=bb or .26; esculpe(M,f,(x0-.02,y0-ym,z0-.02),(x1+.02,y0+ym,z1+.02),passo,mat,uv=lambda v:v[:,[0,2]]*2,mats=mats); return f
def casca_lado(M,peca,P,ys,mat,passo,esp=.0035,avesso=True):
    """chapa que segue y=ys(x,z), dos dois lados da moto, com borda dobrada e avesso de plástico"""
    from shapely.affinity import scale
    g=P.g.buffer(-.004).buffer(.004)
    for s in (1,-1):
        M.peca=peca; relevo(M,scale(g,-1,1,origin=(0,0)) if s>0 else g,(lambda a,b:ys(-a,b)) if s>0 else (lambda a,b:ys(a,b)),(0,0,0),BL if s>0 else BD,mat,passo=.008,lado=2*esp,bisel=.0018,borda=.005)
        if avesso: relevo(M,g if s>0 else scale(g,-1,1,origin=(0,0)),(lambda a,b:-ys(a,b)+2*esp) if s>0 else (lambda a,b:-ys(-a,b)+2*esp),(0,0,0),np.array([[1.,0,0],[0,0,1.],[0,-1.,0]]) if s>0 else np.array([[-1.,0,0],[0,0,1.],[0,1.,0]]),'plastico',passo=.02,lado=.0005,bisel=.0003,borda=.012)
TUBOS=[]
def tubo(M,P,r,mat='preto_liso',n=16,passo=.012,raio=.04,tampas=True,cima=None,sec=None):
    """cano pelos pontos P com dobra de raio `raio`"""
    P=np.array(P,float); o=[P[0]]
    if not Q.n: TUBOS.append((M.peca,P.tolist(),r))          # vira cápsula de contato em contato.py
    for i in range(1,len(P)-1):
        a,b,c=P[i-1],P[i],P[i+1]; u=norm(a-b); w=norm(c-b); d=min(raio,np.linalg.norm(a-b)*.48,np.linalg.norm(c-b)*.48); s=np.linspace(0,1,9)[:,None]; o+=list((1-s)**2*(b+u*d)+2*s*(1-s)*b+s*s*(b+w*d))
    o=np.array(o+[P[-1]]); k=np.r_[True,np.linalg.norm(np.diff(o,axis=0),axis=1)>1e-5]; o=o[k]
    if len(o)==2: o=np.array([o[0],(o[0]+o[1])/2,o[1]])
    d=norm(o[-1]-o[0]); cima=cima or ((0,1,0) if abs(d[1])<.8 else (0,0,1)); varre(M,o,oval(r,r,n) if sec is None else sec,mat,cima=cima,tampas=tampas); return o
def eixo_(M,a,b,perfis,mat,n=32): a=np.array(a,float); revolve(M,perfis,a,np.array(b,float)-a,mat,n=n)
def parafuso(M,o,e,r=.006,mat='cromado',h=.004): revolve(M,[[(r,-.002),(r,h)],[(r,h),(r*.7,h+.0008),(.0008,h+.0008)]],o,e,mat,n=6)
def tampa_poly(M,pol,o,B,mat,alt,lado,h=None,passo=.012,bis=.002): relevo(M,pol,h or (lambda a,b:0*a+alt),o,B,mat,passo=passo,lado=lado,bisel=bis,borda=.005)
BL=np.array([[-1.,0,0],[0,0,1.],[0,1.,0]]); BD=np.array([[1.,0,0],[0,0,1.],[0,-1.,0]])          # planos do lado esquerdo e do direito, olhando de fora
def roda(M,peca,xc,W,tras):
    o=np.array([xc,0,R]); ex=(0,1,0); ar=.2286; w=W/2; M.peca=peca
    # pneu de moto: coroa redonda, sulcos em volta e cortes de água
    t=np.linspace(-1,1,41); y=w*np.sin(t*1.25)/np.sin(1.25); r=ar+.012+(R-ar-.012)*np.cos(t*1.25*1.02)**.62; cor=np.abs(y)<w*.80
    c0=[(float(b),float(a)) for a,b in zip(y[cor],r[cor])]; revolve(M,[c0[::-1]],o,ex,'banda',n=96,uvs=(1,1),vh=(-w,w))
    for s in (1,-1):
        yy=np.linspace(w*.80,w,6); r0=np.interp(w*.80,y,r); lado=[(r0,w*.80),(r0-.008,w*.93),(r0-.020,w*1.0),(ar+.030,w*1.0),(ar+.014,w*.90),(ar+.004,w*.72)]; q=np.array(lado); q=CubicSpline(np.arange(6),q)(np.linspace(0,5,20)); p=[(float(a),float(s*b)) for a,b in q]; revolve(M,[p if s<0 else p[::-1]],o,ex,'pneu_lado',n=96)
    for s in (() if Q.n else (1,-1)):                         # sulcos: cortes escuros em curva, rentes à banda
        for k in range(22):
            a0=2*np.pi*(k+(.5 if s>0 else 0))/22; u=np.linspace(0,1,10); yy=s*(w*(.10+.62*u)); aa=a0+.16*u**1.5; rr=np.interp(yy,y,r)+.0004; P=np.stack([xc+rr*np.cos(aa),yy,R+rr*np.sin(aa)],-1); n_=norm(np.stack([np.cos(aa),yy*6,np.sin(aa)],-1)); varre(M,P,oval(.0022,.0005,6),'preto',cima=n_,tampas=False)
    # aro de liga: canal, abas, seis raios retos
    cw=w*.66; m='aro_escuro'; revolve(M,[[(ar+.006,cw+.004),(ar+.008,cw+.001),(ar+.006,cw-.003),(ar-.002,cw-.006),(ar-.010,cw*.45),(ar-.010,-cw*.45),(ar-.002,-cw+.006),(ar+.006,-cw+.003),(ar+.008,-cw-.001),(ar+.006,-cw-.004)][::-1]],o,ex,m,n=96)
    revolve(M,[[(ar+.006,cw+.004),(ar-.004,cw+.004),(ar-.016,cw*.55),(ar-.020,0),(ar-.016,-cw*.55),(ar-.004,-cw-.004),(ar+.006,-cw-.004)]],o,ex,m,n=96)
    # filete vermelho no aro
    for s in (1,-1): p=[(ar+.0045,s*(cw+.0046)),(ar-.0005,s*(cw+.0046))]; revolve(M,[p if s>0 else p[::-1]],o,ex,'pintura',n=96)
    def raios(p):
        q=p-o; rho=np.hypot(q[:,0],q[:,2]); a=np.arctan2(q[:,2],q[:,0]); k=np.pi/3; b=np.mod(a+k/2,k)-k/2; u=rho*np.sin(b); v=rho*np.cos(b); meia=.0135+.007*np.clip((.10-rho)/.06,0,1)+.010*np.clip((rho-.185)/.03,0,1)**2; esp=.0085+.010*np.clip((.13-rho)/.09,0,1); d=rmax(np.abs(u)-meia,np.abs(q[:,1])-esp-.0025*(1-(u/meia).clip(-1,1)**2),.004); d=np.maximum(d,-v); d=np.where(v>0,d,.05); c=rmax(rho-.047,np.abs(q[:,1])-(.030 if not tras else .034),.006); return np.maximum(suave_min(d,c,.012),rho-(ar-.0145))
    if not Q.n: esculpe(M,raios,o-[.225,.045,.225],o+[.225,.045,.225],.0052,m)
    else:
        for k in range(6): a=k*np.pi/3; d=np.array([np.cos(a),0,np.sin(a)]); varre(M,np.array([o+d*.04,o+d*.12,o+d*.212]),np.array([(.011,.014),(-.011,.014),(-.011,-.014),(.011,-.014)]),m,cima=(-np.sin(a),0,np.cos(a)),tampas=False)
        revolve(M,[[(.001,.030),(.045,.030),(.045,-.030),(.001,-.030)][::-1]],o,ex,m,n=12)
    for s in (1,-1): revolve(M,[[(.024,.028),(.024,.040),(.021,.043),(.0008,.043)]],o,(0,s,0),'aro',n=28)
def disco(M,peca,o,e,r=.120,ri=.078):
    if Q.n>2: return
    """disco ventilado por furos, com aranha"""
    M.peca=peca; B=base(e); a=lambda r_,n=96:Polygon([(r_*np.cos(t),r_*np.sin(t)) for t in np.linspace(0,2*np.pi,n+1)[:-1]]); g=a(r).difference(a(ri)); f=[]
    for k in range(12):
        for j,rr in enumerate((.090,.101,.111)): t=2*np.pi*k/12+j*.13; f.append(Point(rr*np.cos(t),rr*np.sin(t)).buffer(.0042,6))
    g=g.difference(unary_union(f)); relevo(M,g,lambda x,y:0*x+.002,o,B,'disco',passo=.02,lado=.004,bisel=.0005,borda=.004); relevo(M,g,lambda x,y:0*x+.002,o,base(-np.array(e,float)),'disco',passo=.02,lado=.004,bisel=.0005,borda=.004)
    for k in range(5):
        t=2*np.pi*k/5; br=rotate(box(.030,-.009,.083,.009),t,origin=(0,0),use_radians=True); 
        for q in (B,base(-np.array(e,float))): relevo(M,br if q is B else rotate(box(.030,-.009,.083,.009),np.pi-t,origin=(0,0),use_radians=True),lambda x,y:0*x+.0028,o,q,'aro_escuro',passo=.03,lado=.005,bisel=.0008)
def no_eixo(z,y=0.,ax=0.):
    """ponto na linha do garfo (passa pelo eixo da roda da frente) à altura z; ax afasta para a frente, em ângulo reto"""
    p=np.array([XF,y,R])+EIXO*((z-R)/EIXO[2]); return p+np.array([np.cos(CAST),0,np.sin(CAST)])*ax
def constroi(q=1.):
    M=Malha(); p=.0052*q
    # ---------------------------------------------------------------- rodas e freios
    roda(M,'roda_f',XF,.080,False); roda(M,'roda_t',XT,.100,True); disco(M,'roda_f',(XF,.058,R),(0,1,0)); M.peca='roda_f'
    M.peca='roda_t'; revolve(M,[[(.070,.030),(.074,.040),(.074,.052)],[(.074,.052),(.030,.056),(.020,.062),(.001,.062)]],(XT,0,R),(0,-1,0),'aro',n=48)      # tambor
    # coroa
    n=43; an=np.linspace(0,2*np.pi,n*4+1)[:-1]; rr=.0875+.0035*np.cos(an*n); g=Polygon(np.c_[rr*np.cos(an),rr*np.sin(an)]).difference(Point(0,0).buffer(.030)); g=g.difference(unary_union([Point(.058*np.cos(t),.058*np.sin(t)).buffer(.012) for t in np.linspace(0,2*np.pi,7)[:-1]])); relevo(M,g,lambda x,y:0*x+.003,(XT,.072,R),BL,'aco',passo=.02,lado=.006,bisel=.0006,borda=.003); relevo(M,g,lambda x,y:0*x+.003,(XT,.072,R),BD,'aco',passo=.02,lado=.006,bisel=.0006,borda=.003)
    # ---------------------------------------------------------------- frente: tudo o que gira com o guidão
    for s in (1,-1):
        y=s*.095; M.peca='garfo'; a,b=no_eixo(.52,y),no_eixo(.872,y); tubo(M,[a,b],.0155,'cromado',n=24); eixo_(M,no_eixo(.873,y),no_eixo(.9,y),[[(.0165,-.002),(.0165,.004),(.013,.006),(.001,.006)]],'aro',n=20)
        M.peca='bainha'; a,b=no_eixo(.300,y,.0),no_eixo(.545,y); eixo_(M,a,b,[[(.021,-.03),(.0235,0),(.0235,.20),(.0225,np.linalg.norm(b-a)-.012)],[(.0225,np.linalg.norm(b-a)-.012),(.0262,np.linalg.norm(b-a)-.010),(.0262,np.linalg.norm(b-a)+.010),(.017,np.linalg.norm(b-a)+.016)]],'cinza',n=28); eixo_(M,no_eixo(.530,y),no_eixo(.6,y),[[(.0262,0),(.0268,.004),(.0268,.020),(.020,.028),(.0158,.030)]],'borracha',n=24)
        esculpe(M,lambda q_:caixa(q_-np.array([XF-.002,y,R-.004]),(0,0,0),(.024,.018,.030),.012),(XF-.04,y-.03,R-.05),(XF+.04,y+.03,R+.04),p*.8,'cinza')
    M.peca='bainha'; tubo(M,[(XF,-.125,R),(XF,.125,R)],.0075,'aco'); [parafuso(M,(XF,s*.124,R),(0,s,0),.011,'aco',.006) for s in (1,-1)]
    # pinça
    esculpe(M,lambda q_:np.minimum(caixa(q_-np.array([XF-.118,.066,R+.030]),(0,0,0),(.030,.022,.044),.010),caixa(q_-np.array([XF-.090,.084,R+.028]),(0,0,0),(.022,.010,.030),.006)),(XF-.17,.03,R-.03),(XF-.05,.11,R+.09),p*.8,'pinca'); [revolve(M,[[(.011,0),(.011,.004),(.008,.006),(.001,.006)]],(XF-.118,.087,R+.030+d),(0,1,0),'aco',n=18) for d in (-.018,.018)]
    tubo(M,[(XF-.125,.075,R+.075),(XF-.150,.085,.50),no_eixo(.62,.118,-.03),no_eixo(.80,.10,-.035),no_eixo(.93,.05,.02),(XF-.40,.02,1.02),(XF-.37,-.20,1.055)],.0038,'borracha',n=10,raio=.10)
    # para-lama
    M.peca='paralama_f'; ang=np.radians(np.linspace(30,150,60)); rp=R+.030; P=np.stack([XF+rp*np.cos(ang)*1.0,0*ang,R+rp*np.sin(ang)],-1); t=np.linspace(-1,1,17); w=.060; out=np.stack([w*np.sin(t*1.35)/np.sin(1.35),.030*(np.cos(t*1.35)-np.cos(1.35))-.012],-1); inn=np.stack([(w-.003)*np.sin(t[::-1]*1.35)/np.sin(1.35),.030*(np.cos(t[::-1]*1.35)-np.cos(1.35))-.0155],-1); n_=np.stack([np.cos(ang),0*ang,np.sin(ang)],-1); e=np.clip(np.minimum((np.arange(60)+.6)/7,(60-np.arange(60)-.4)/7),0,1)**.45; e=.55+.45*e; varre(M,P,np.vstack([out,inn]),'pintura',cima=n_,escala=e) if not Q.n else lamina(M,P,out[[0,4,8,12,16]] if Q.n<4 else out[[0,8,16]],'pintura',n_,(0,-.06),e)
    for s in (1,-1): tubo(M,[(XF+(rp-.004)*np.cos(a_),s*.052,R+(rp-.004)*np.sin(a_)) for a_ in (np.radians(100),)]+[no_eixo(.52,s*.078,0)],.0048,'cinza',n=10); tubo(M,[(XF+(rp-.006)*np.cos(np.radians(60)),s*.050,R+(rp-.006)*np.sin(np.radians(60))),(XF+.07,s*.070,R+.13),no_eixo(.36,s*.078,.012)],.0045,'cinza',n=10)
    # mesas
    M.peca='mesa'
    for z,h in ((.752,.014),(.866,.011)):
        o=no_eixo(z); B=np.stack([np.array([0,1.,0]),np.cross(EIXO,[0,1.,0]),EIXO]); g=unary_union([Point(s*.095,0).buffer(.027) for s in (1,-1)]+[Point(0,-.045).buffer(.030),Polygon([(-.095,.018),(.095,.018),(.095,-.018),(.030,-.066),(-.030,-.066),(-.095,-.018)])]).buffer(-.004).buffer(.004); 
        if B[1][0]<0: pass
        relevo(M,g if B[1][0]>0 else shapely.affinity.scale(g,1,-1,origin=(0,0)),lambda a,b:0*a+h,o,B,'cinza',passo=.02,lado=2*h,bisel=.003); relevo(M,shapely.affinity.scale(g if B[1][0]>0 else shapely.affinity.scale(g,1,-1,origin=(0,0)),-1,1,origin=(0,0)),lambda a,b:0*a+h,o,np.stack([-B[0],B[1],-B[2]]),'cinza',passo=.03,lado=.004,bisel=.003)
    top=no_eixo(.895,0,-.012); 
    # guidão
    M.peca='guidao'; G=[(.0,1.0),(.075,1.0),(.150,1.052),(.373,1.036)]; xg=[-.350,-.352,-.392,-.505]; H=[(x+D,y,z) for x,(y,z) in zip(xg,G)]; P=[(a,-b,c_) for a,b,c_ in H[::-1]][:-1]+H; P=[H[0]]+H[1:]; full=[(a,-b,c_) for a,b,c_ in H[:0:-1]]+H; tubo(M,full,.011,'preto_liso',n=20,raio=.055,cima=(0,0,1))
    for s in (1,-1): esculpe(M,lambda q_:suave_min(caixa(q_-np.array([D-.345,s*.045,.965]),(0,0,0),(.016,.014,.036),.008),np.hypot(q_[:,0]-(D-.351),q_[:,2]-1.0)*1.+np.maximum(np.abs(q_[:,1]-s*.045)-.014,0)-.019,.008),(D-.40,s*.045-.03,.915),(D-.30,s*.045+.03,1.03),p*.8,'cinza')
    a3,b3=np.array(H[2]),np.array(H[3]); d3=norm(b3-a3)
    for s in (1,-1):
        m=lambda v:np.array([v[0],s*v[1],v[2]]); e=m(b3)-m(d3)*.118; ax=m(d3); revolve(M,[[(.0135,0),(.0165,.003)]+[(.0162+.0009*np.cos(k*np.pi),.006+k*.0055) for k in range(18)]+[(.0168,.112),(.0185,.116),(.0185,.122),(.013,.126),(.001,.126)]],e,ax,'borracha',n=22); revolve(M,[[(.0125,0),(.014,.004),(.014,.020),(.0125,.024),(.001,.024)]],m(b3)+m(d3)*.008,ax,'aro',n=22)
        c=m(b3)-m(d3)*.146; esculpe(M,lambda q_:caixa((q_-c)@np.stack([norm(np.cross(ax,[0,0,1.])),ax,norm(np.cross(norm(np.cross(ax,[0,0,1.])),ax))]).T,(0,0,0),(.022,.022,.021),.012),c-.045,c+.045,p*.8,'preto_liso')
        for k,(du,mt) in enumerate(((.006,'pintura' if s<0 else 'painel_claro'),(-.008,'painel_claro'))): revolve(M,[[(.0045,0),(.0045,.004),(.001,.0045)]],c+np.array([-.021,0,.004])+ax*du*1.1+[0,0,-.010*k],(-1,0,.25),mt,n=14)
        # manete
        M.peca='manete'; v0=c+np.array([.022,0,-.004])-ax*.012; tubo(M,[v0,v0+ax*.030+[.022,0,0],v0+ax*.090+[.030,0,-.004],v0+ax*.160+[.018,0,-.006]],.0052,'aro',n=12,raio=.03,sec=oval(.0048,.0075,14)); revolve(M,[[(.0085*np.sin(t),-.0085*np.cos(t)) for t in np.linspace(0,np.pi,9)]],v0+ax*.163+[.018,0,-.006],(1,0,0),'aro',n=14); esculpe(M,lambda q_:caixa(q_-v0,(0,0,0),(.016,.016,.012),.006),v0-.03,v0+.03,p*.8,'preto_liso'); M.peca='guidao'
    esculpe(M,lambda q_:caixa(q_-np.array([D-.395,-.205,1.078]),(0,0,0),(.022,.028,.017),.006),(D-.43,-.25,1.045),(D-.36,-.16,1.11),p*.8,'preto_liso')          # reservatório do freio
    for a,b,c_ in (((D-.41,.215,1.045),(D-.33,.10,.985),(D-.42,.06,.80)),((D-.41,-.215,1.040),(D-.33,-.11,.975),(D-.43,-.06,.79)),((D-.41,-.225,1.030),(D-.325,-.09,.955),(D-.45,-.05,.77))): tubo(M,[a,b,c_],.0034,'borracha',n=8,raio=.10)
    # espelhos
    for s in (1,-1):
        M.peca='retrovisor_'+('e' if s>0 else 'd'); b0=np.array([D-.415,s*.205,1.055]); tubo(M,[b0,b0+[.010,s*.020,.055],b0+[.006,s*.085,.098]],.0045,'preto_liso',n=12,raio=.03); revolve(M,[[(.009,-.004),(.009,.010),(.006,.014),(.001,.014)]],b0,(0,0,1),'preto_liso',n=16); o=b0+np.array([.004,s*.095,.103]); e=norm(np.array([-1,-s*.10,.05])); B=base(e)
        def fe(q_): u=(q_-o)@B.T; k=(np.abs(u[:,0]/.066)**2.8+np.abs(u[:,1]/.042)**2.8+1e-12)**(1/2.8); return rmax((k-1)*.042,np.maximum(-u[:,2]-.024*np.sqrt(np.clip(1-k*k*.9,0,1))-.004,u[:,2]-.004),.004)
        esculpe(M,fe,o-.085,o+.085,p,'preto_liso'); relevo(M,Polygon(oval(.060,.036,44,2.8)),lambda a,b:0*a+.0048,o,B,'espelho',passo=.03,lado=.003,bisel=.0008)
    # painel digital
    M.peca='painel'; o=np.array([D-.300,0,1.010]); e=norm(np.array([-.62,0,.78])); B=base(e); g=Polygon([(-.070,-.034),(.070,-.034),(.085,.012),(.052,.040),(-.052,.040),(-.085,.012)]).buffer(-.008).buffer(.008); relevo(M,g,lambda a,b:0*a+.010,o,B,'preto_liso',passo=.02,lado=.040,bisel=.006); relevo(M,g.buffer(-.011),lambda a,b:0*a+.0108,o,B,'tela',passo=.03,lado=.002,bisel=.0005)
    KL=([.740,.768,.868,.965,1.005,1.03],[.074,.094,.136,.100,.062,.040])
    # carenagem do farol: escudo de cinco lados
    suav=lambda z,k:np.interp(z,*k); lar=lambda z:(suav(z-.004,KL)+suav(z,KL)+suav(z+.004,KL))/3; hol=PchipInterpolator([.760,.785,.860,.912,.925,.95],[.050,.066,.090,.062,.045,.01]); Pf=Perfil(X([(-128,762),(-106,850),(-150,925),(-240,995),(-318,1000),(-330,930),(-300,820),(-240,752)]),.006)
    curvo=lambda y:-.9*y*y                                    # a frente foge para trás nos lados
    def fc(q_):
        x,y,z=q_[:,0]-curvo(q_[:,1]),np.abs(q_[:,1]),q_[:,2]; a=rmax(Pf(x,z),(y-lar(np.clip(z,.74,1.03))*(1-.62*degrau((D-.215-x)/.135)))*.85,.009); furo=np.maximum((y-hol(np.clip(z,.76,.95)))*.9,np.maximum(.774-z,np.maximum(z-.921,D-.215-x))); dentro=np.maximum(a+.012,-(D-.225-x)); return np.maximum(np.maximum(a,-furo),-np.maximum(a+.010,x-(D-.235)))
    M.peca='carenagem_farol'; esculpe(M,fc,(D-.35,-.155,.735),(D-.09,.155,1.015),p*.58,'pintura',uv=lambda v:v[:,[1,2]]*2)
    M.peca='farol'; nz_,ny_=(22,25) if not Q.n else ((4,5) if Q.n<4 else (3,3)); zz=np.linspace(.7765,.9185,nz_); yy=np.linspace(-1,1,ny_); fr=lambda z:np.interp(z,[.775,.85,.925],[D-.125,D-.1065,D-.150]); Y=yy[None]*(hol(zz)-.0022)[:,None]; Z=np.repeat(zz[:,None],ny_,1); Xl=fr(Z)+curvo(Y)-.0025+.004*(1-yy[None]**2); V=np.stack([Xl,Y,Z],-1).reshape(-1,3); F=grade(nz_,ny_,False); N=normais(V,F); N*=np.sign(N[:,:1]); poe_ori(M,V,N,F,'lente',V[:,[1,2]]*4)
    Vb=np.stack([0*Y+D-.205,Y*.97,.8475+(Z-.8475)*.97],-1); poe_ori(M,Vb.reshape(-1,3),np.tile([1.,0,0],(V.shape[0],1)),F,'farol_fundo'); bo=[(i,0) for i in range(nz_)]+[(nz_-1,j) for j in range(1,ny_)]+[(i,ny_-1) for i in range(nz_-2,-1,-1)]+[(0,j) for j in range(ny_-2,0,-1)]; A=np.array([[Xl[i,j]-.002,Y[i,j],Z[i,j]] for i,j in bo]); Bk=np.array([Vb[i,j] for i,j in bo]); W=np.vstack([A,Bk]); nn=norm(np.array([0,0,.8475])-W*[0,1,1]); nn[:,0]=0; poe_ori(M,W,nn,grade(2,len(bo)),'farol_fundo')
    M.peca='carenagem_farol'; ar_=densa(A[:,1:],.004,True); xa=np.array([A[np.argmin(np.hypot(*(A[:,1:]-q_).T)),0] for q_ in ar_]); xa=gaussian_filter(xa,2,mode='wrap'); PA=np.c_[xa+.002,ar_*1.0+norm(ar_-[0,.8475])*.0022]; varre(M,np.vstack([PA,PA[:2]]),oval(.0036,.0036,10),'preto_liso',cima=(1,0,0),tampas=False) if not Q.n else None; M.peca='farol'
    of=np.array([D-.150,0,.862]); revolve(M,[[(r_,10*r_*r_-10*.046**2) for r_ in np.linspace(.046,.008,12)]],of,(1,0,0),'refletor',n=40); revolve(M,[[(.049,-.006),(.049,.002),(.046,.002),(.046,-.004)]],of,(1,0,0),'cromado',n=40); revolve(M,[[(.034*np.cos(t),-.008+.016*np.sin(t)) for t in np.linspace(0,np.pi/2,9)]],of,(1,0,0),'lente_grossa',n=32)
    for s in (1,-1): revolve(M,[[(r_,16*r_*r_-16*.018**2) for r_ in np.linspace(.018,.004,8)]],of+[-.004,s*.066,.004],(1,0,0),'refletor',n=24)
    # barra de luz embaixo do farol
    yb=np.linspace(-.060,.060,25); tubo(M,np.stack([D-.1235+curvo(yb)*1.0,yb,0*yb+.790],-1),.004,'lente_re',n=10,cima=(0,0,1),sec=oval(.0045,.0045,12))
    # piscas
    def pisca(M,peca,o,s,tr_):
        M.peca=peca; o=np.array(o,float); tubo(M,[o,o+[0,s*.030,0]],.0065,'borracha',n=12); c=o+np.array([-.002 if tr_ else .002,s*.062,0]); f=lambda q_:(np.sqrt(((q_[:,0]-c[0])/.021)**2+((q_[:,1]-c[1])/.036)**2+((q_[:,2]-c[2])/.017)**2)-1)*.017; sg=-1 if tr_ else 1; esculpe(M,lambda q_:rmax(f(q_),sg*(q_[:,0]-c[0])-.002,.002),c-.045,c+.045,p*.8,'preto_liso'); esculpe(M,lambda q_:rmax(f(q_)+.0008,-(sg*(q_[:,0]-c[0])-.0024),.002),c-.045,c+.045,p*.8,'ambar')
    for s in (1,-1): pisca(M,'pisca_f',(D-.235,s*.118,.842),s,False)
    # ---------------------------------------------------------------- quadro
    M.peca='quadro'; cab=[no_eixo(.755,0,-.042),no_eixo(.868,0,-.042)]; tubo(M,cab,.027,'preto_liso',n=24); tubo(M,[(D-.385,0,.800),(D-.560,0,.765),(D-.700,0,.690),(D-.800,0,.520),(D-.805,0,.300)],.019,'preto_liso',raio=.10); tubo(M,[(D-.378,0,.760),(D-.405,0,.560),(D-.445,0,.330)],.015,'preto_liso',raio=.05)
    for s in (1,-1): tubo(M,[(D-.640,s*.030,.720),(D-.740,s*.080,.735),(D-1.05,s*.082,.722),(D-1.400,s*.040,.775)],.011,'preto_liso',raio=.06); tubo(M,[(D-.790,s*.030,.440),(D-.900,s*.095,.560),(D-1.180,s*.098,.722)],.010,'preto_liso',raio=.05); tubo(M,[(D-.805,s*.020,.330),(D-.812,s*.110,.330)],.016,'preto_liso')
    tubo(M,[(D-.445,0,.330),(D-.455,.0,.285),(D-.470,0,.270)],.014,'preto_liso'); tubo(M,[(D-.812,-.125,.330),(D-.812,.125,.330)],.008,'aco'); [parafuso(M,(D-.812,s*.124,.330),(0,s,0),.011,'aco',.006) for s in (1,-1)]
    # ---------------------------------------------------------------- motor
    M.peca='motor'; Pm=Perfil(X([(-448,400),(-470,300),(-560,222),(-770,218),(-858,285),(-858,395),(-770,452),(-560,452)]),.006); corpo(M,'motor',Pm,lambda x,z:.088+0*x,'motor_bloco',p,.016,bb=.12)
    cj=np.array([D-.565,0,.330]); cg=np.array([D-.725,0,.330])
    def tampa_motor(s,cs,mat,alt):
        def f(q_):
            d=1e9
            for (cx,cz,r_) in cs: d=np.minimum(d,np.hypot(q_[:,0]-cx,q_[:,2]-cz)-r_) if np.ndim(d)==0 else suave_min(d,np.hypot(q_[:,0]-cx,q_[:,2]-cz)-r_,.03)
            y=s*q_[:,1]; dom=alt-.006*np.clip(1+d/.05,0,1)**2; return rmax(d,np.maximum(y-dom,.07-y),.009)
        x0=min(c[0]-c[2] for c in cs)-.02; x1=max(c[0]+c[2] for c in cs)+.02; z0=min(c[1]-c[2] for c in cs)-.02; z1=max(c[1]+c[2] for c in cs)+.02; ys=sorted((s*.06,s*(alt+.01))); esculpe(M,f,(x0,ys[0],z0),(x1,ys[1],z1),p*.8,mat)
    tampa_motor(1,[(D-.560,.330,.082)],'motor_tampa',.138); tampa_motor(1,[(D-.755,.335,.062)],'preto_liso',.112); tampa_motor(-1,[(D-.690,.335,.092),(D-.560,.318,.058)],'motor_tampa',.140)
    for s,cx,cz,r_ in ((1,D-.560,.330,.050),(-1,D-.690,.335,.056)): revolve(M,[[(r_,-.004),(r_,.0022),(r_-.003,.0034),(r_-.007,.0022),(r_-.008,.0)],[(r_-.008,.0),(.001,.0012)]],(cx,s*.1395,cz),(0,s,0),'motor_bloco',n=48); B=BL if s>0 else BD; g=Polygon([(-.030,-.016),(-.010,.016),(.000,.002),(.008,.012),(.030,-.016)]); relevo(M,g.buffer(-.0008),lambda a,b:0*a+.0040,(cx,s*.1395,cz),B,'aro',passo=.02,lado=.003,bisel=.0008)
    for s,cx,cz,r_,k0 in ((1,D-.560,.330,.073,0),(-1,D-.690,.335,.083,.2)): [parafuso(M,(cx+r_*np.cos(t+k0),s*.1295,cz+r_*np.sin(t+k0)),(0,s,0),.0052,'aco',.004) for t in np.linspace(0,2*np.pi,8)[:-1]]
    # cilindro com aletas, inclinado para a frente
    inc=np.radians(8); uz=np.array([np.sin(inc),0,np.cos(inc)]); ux=np.array([np.cos(inc),0,-np.sin(inc)]); B=np.stack([ux,np.cross(uz,ux),uz]); o=np.array([D-.530,0,.440]); revolve(M,[[(.043,-.01),(.043,.10)]],o,uz,'motor_tampa',n=36)
    ret=lambda a,b,r_:box(-a,-b,a,b).buffer(-r_).buffer(r_)
    for k in range(9): a=.066+.002*np.sin(k*1.3); relevo(M,ret(a,.078,.018),lambda x,y:0*x+.0013,o+uz*(.006+k*.0098),B,'motor_bloco',passo=.05,lado=.0026,bisel=.0008); relevo(M,ret(a,.078,.018),lambda x,y:0*x+.0013,o+uz*(.006+k*.0098),np.stack([B[0],-B[1],-B[2]]),'motor_bloco',passo=.05,lado=.0002,bisel=.0008)
    cb=o+uz*.122; esculpe(M,lambda q_:caixa((q_-cb)@B.T,(0,0,0),(.066,.070,.030),.012)-0,cb-.11,cb+.11,p*.9,'motor_bloco'); 
    for k in range(4): relevo(M,ret(.071,.076,.016),lambda x,y:0*x+.0013,o+uz*(.100+k*.0098),B,'motor_bloco',passo=.05,lado=.0026,bisel=.0008); relevo(M,ret(.071,.076,.016),lambda x,y:0*x+.0013,o+uz*(.100+k*.0098),np.stack([B[0],-B[1],-B[2]]),'motor_bloco',passo=.05,lado=.0002,bisel=.0008)
    cv=o+uz*.166; esculpe(M,lambda q_:rmax(caixa((q_-cv)@B.T,(0,0,0),(.056,.058,.024),.016),-.0,.0001) if False else caixa((q_-cv)@B.T,(0,0,0),(.056,.058,.024),.016),cv-.09,cv+.09,p*.9,'motor_tampa'); [parafuso(M,cv+ux*a+np.array([0,b,0])+uz*.022,uz,.006,'aco',.004) for a in (-.040,.040) for b in (-.042,.042)]
    tubo(M,[cb+[-.02,-.066,0],cb+[-.02,-.088,.004]],.007,'painel_claro',n=12); tubo(M,[cb+[-.02,-.088,.004],cb+[-.05,-.105,.05],cb+[-.13,-.06,.085]],.0042,'borracha',n=8,raio=.03)
    # admissão, filtro de ar, motor de partida
    tubo(M,[cb+[-.055,0,.006],cb+[-.095,0,.020],cb+[-.150,0,.026]],.022,'motor_tampa',n=20); tubo(M,[cb+[-.140,0,.026],cb+[-.215,0,.030]],.029,'borracha',n=22); esculpe(M,lambda q_:caixa(q_-np.array([D-.880,0,.610]),(0,0,0),(.080,.085,.080),.022),(D-.98,-.10,.52),(D-.79,.10,.70),.008,'plastico'); tubo(M,[(D-.485,-.045,.452),(D-.485,.055,.452)],.023,'motor_tampa',n=22)
    # ---------------------------------------------------------------- tanque, abas, banco, laterais, rabeta
    PT=Perfil(X([(-374,846),(-396,925),(-490,975),(-630,968),(-735,905),(-778,822),(-702,772),(-520,742),(-402,768)]),.010)
    quina=lambda v,e=.006:np.sqrt(v*v+e*e)-e
    wt=lambda x,z:.152-.070*degrau((D-.545-x)/.210)-.026*degrau((x-(D-.450))/.10)-.42*quina(np.clip(z-(.878+.10*(x-(D-.55))),-1,1))*np.where(z>.878+.10*(x-(D-.55)),1.,.55)
    corpo(M,'tanque',PT,wt,'pintura',p*.68,.026,bb=.19); M.peca='tanque'; ot=np.array([D-.525,0,.970]); revolve(M,[[(.034,-.02),(.034,.004),(.031,.0075),(.026,.008)],[(.026,.008),(.025,.0068),(.001,.0072)]],ot,(-.06,0,1),'cromado',n=44); relevo(M,box(-.004,-.012,.004,.012).buffer(.002),lambda a,b:0*a+.0095,ot,base((-.06,0,1)),'preto',passo=.02,lado=.002,bisel=.0005)
    ya=lambda x,z:.146+.026*degrau((x-(D-.690))/.22)-.030*np.clip((x-(D-.395))/.09,0,1)**2-.30*quina(z-(.800+.35*(x-(D-.45))),.005)*np.where(z>.800+.35*(x-(D-.45)),.75,.9)
    casca_lado(M,'aba_tanque',Perfil(X([(-332,868),(-362,775),(-455,655),(-600,598),(-612,690),(-560,760),(-690,838),(-560,872),(-400,892)]),.003),ya,'pintura',p*.6); casca_lado(M,'aba_tanque',Perfil(X([(-378,772),(-466,672),(-575,622),(-583,664),(-480,712),(-390,790)]),.003),lambda x,z:ya(x,z)+.004,'preto_liso',p*.8,.003,False)
    PB=Perfil(X([(-716,858),(-760,820),(-890,799),(-1050,806),(-1128,848),(-1330,872),(-1440,874),(-1450,846),(-1340,806),(-1080,758),(-880,748),(-735,776)]),.006); wb=lambda x,z:.088+.044*degrau((D-.760-x)/.18)-.030*degrau((D-1.16-x)/.28)
    sul=lambda p_,a:a+.0035*np.exp(-((p_[:,0]-(D-1.135))/.0045)**2)*(p_[:,2]>.80)+.0022*np.exp(-((np.abs(p_[:,1])-wb(p_[:,0],p_[:,2])+.020)/.0035)**2)*(p_[:,2]>.80)
    corpo(M,'banco',PB,wb,'couro',p*.85,.026,extra=sul,bb=.17,mats=lambda c:np.where((np.abs(c[:,1])<wb(c[:,0],c[:,2])-.020)&(c[:,2]>PB.g.centroid.y-.03),'tecido','couro'))
    yl=lambda x,z:.112+.018*np.clip((z-.54)/.10,0,1)-.030*np.clip((D-.900-x)/.12,0,1)**2-.02*np.clip((x-(D-.72))/.06,0,1)**2-.22*quina(z-(.665+.25*(x-(D-.85))),.004)
    casca_lado(M,'lateral',Perfil(X([(-690,768),(-640,700),(-720,560),(-880,520),(-1075,690),(-1090,752),(-880,744),(-740,772)]),.003),yl,'pintura',p*.6)
    for s in (1,-1): relevo(M,rotate(box(-.055,-.004,.055,.004).buffer(.002),-9 if s>0 else 9),lambda a,b:0*a+.0015,(D-.830,s*(.1275),.700),BL if s>0 else BD,'aro',passo=.03,lado=.010,bisel=.0008)
    PR=Perfil(X([(-960,752),(-1080,756),(-1340,806),(-1450,842),(-1572,874),(-1590,846),(-1480,770),(-1250,712),(-1000,684)]),.005); wr=lambda x,z:.106-.052*degrau((D-1.05-x)/.50); corpo(M,'rabeta',PR,wr,'pintura',p*.85,.018,bb=.13)
    M.peca='lanterna'; PLt=Perfil(X([(-1552,866),(-1602,852),(-1598,806),(-1540,800)]),.003); corpo(M,'lanterna',PLt,.057,'lanterna',p*.8,.010,bb=.08); tubo(M,[(D-1.603,-.048,.832),(D-1.6035,.048,.832)],.004,'lente_re',n=10)
    # alça da garupa
    M.peca='alca'
    for s in (1,-1): tubo(M,[(D-1.240,s*.112,.812),(D-1.310,s*.128,.872),(D-1.440,s*.116,.908),(D-1.555,s*.060,.922),(D-1.572,0,.924)],.0105,'preto_liso',n=16,raio=.06,tampas=False); esculpe(M,lambda q_:caixa(q_-np.array([D-1.245,s*.108,.812]),(0,0,0),(.028,.012,.014),.008),(D-1.29,s*.108-.025,.785),(D-1.20,s*.108+.025,.84),p,'preto_liso')
    # para-lama de trás, suporte e placa
    PQ=Perfil(X([(-1452,776),(-1592,808),(-1652,700),(-1708,540),(-1722,534),(-1716,600),(-1660,775),(-1600,822),(-1470,800)]),.003); corpo(M,'paralama_t',PQ,lambda x,z:.062-.014*np.clip((.70-z)/.16,0,1),'plastico',p,.006,bb=.09)
    M.peca='placa_t'; e=norm(np.array([-.94,0,.34])); o=np.array([D-1.707,0,.640]); B=base(e); relevo(M,box(-.100,-.085,.100,.085).buffer(-.010).buffer(.010),lambda a,b:0*a+.0015,o,B,'placa',passo=.05,lado=.002,bisel=.0008); relevo(M,box(-.092,-.076,.092,.076),lambda a,b:0*a-.002,o,B,'plastico',passo=.05,lado=.010); M.peca='paralama_t'; esculpe(M,lambda q_:caixa(q_-np.array([D-1.684,0,.738]),(0,0,0),(.020,.030,.009),.005),(D-1.72,-.04,.72),(D-1.65,.04,.76),p*.7,'plastico'); relevo(M,box(-.018,-.006,.018,.006),lambda a,b:0*a+.0006,(D-1.692,0,.729),np.array([[0,1.,0],[1.,0,0],[0,0,-1.]]),'bulbo',passo=.03,lado=.002,bisel=.0005)
    for s in (1,-1): pisca(M,'pisca_t',(D-1.640,s*.040,.752),s,True)
    # ---------------------------------------------------------------- traseira: balança, amortecedores, corrente
    M.peca='balanca'
    for s in (1,-1):
        P=[(D-.830,s*.085,.330),(D-.960,s*.090,.328),(XT+.02,s*.098,R),(XT-.045,s*.098,R)]; tubo(M,P,.012,'preto_liso',raio=.05,cima=(0,1,0),sec=oval(.017,.0125,20,4)); parafuso(M,(XT,s*.110,R),(0,s,0),.013,'aco',.008)
    tubo(M,[(D-.812,-.092,.330),(D-.812,.092,.330)],.021,'preto_liso',n=22); tubo(M,[(D-.940,-.088,.328),(D-.940,.088,.328)],.012,'preto_liso'); tubo(M,[(XT,-.118,R),(XT,.118,R)],.0085,'aco')
    M.peca='amortecedor'
    for s in (1,-1):
        a=np.array([D-1.195,s*.128,.722]); b=np.array([D-1.300,s*.124,.350]); d=b-a; Ls=np.linalg.norm(d); e=d/Ls; eixo_(M,a,b,[[(.019,.0),(.022,.012),(.022,.055),(.027,.058),(.027,.064)],[(.027,.064),(.012,.066),(.012,Ls*.60)],[(.0165,Ls*.55),(.0165,Ls-.03),(.014,Ls-.012),(.012,Ls)],[(.027,Ls-.078),(.027,Ls-.070),(.016,Ls-.066)]],'preto_liso',n=26); t=np.linspace(0,1,190); w=t*2*np.pi*8.5; Bz=base(e); P=a+e*(.066+(Ls-.066-.076)*t)[:,None]+(np.cos(w)[:,None]*Bz[0]+np.sin(w)[:,None]*Bz[1])*.0235; varre(M,P,oval(.0038,.0038,8),'pintura',cima=e) if not Q.n else varre(M,np.array([P[0]*0+a+e*.07,(a+b)/2,b-e*.08]),oval(.024,.024,8),'pintura',cima=(0,1,0),tampas=False)
        for c in (a,b): tubo(M,[c-[0,s*.028,0],c+[0,s*.014,0]],.0075,'aco',n=12); tubo(M,[c-[0,s*.012,0],c+[0,s*.011,0]],.0155,'preto_liso',n=20); parafuso(M,c+[0,s*.013,0],(0,s,0),.010,'cromado',.006)
    M.peca='corrente'; y=.072; pc=np.array([D-.755,.333]); rc=np.array([XT,R]); r1,r2=.030,.0885; dv=rc-pc; Lc=np.linalg.norm(dv); th=np.arctan2(dv[1],dv[0]); al=np.arcsin((r2-r1)/Lc)
    arc=lambda c,r_,a,b,n_:[(c[0]+r_*np.cos(t),c[1]+r_*np.sin(t)) for t in np.linspace(a,b,n_)]; u1=th+np.pi/2+al; u2=th-np.pi/2-al; laco=arc(rc,r2,u2,u1,30)[0:] ; laco=arc(rc,r2,u2,u2+(np.pi+2*al),40)+arc(pc,r1,u1,u1+(np.pi-2*al),16); q2=densa(laco,.006,True); m_=len(q2); P=np.c_[q2[:,0],0*q2[:,0]+y,q2[:,1]]; P=np.vstack([P,P[:2]]); esc=1+.10*np.cos(np.arange(len(P))*np.pi); varre(M,P,oval(.0045,.0062,8,4),'aco',cima=(0,1,0),tampas=False) if False else varre(M,P,oval(.0062,.0045,8,4),'aco',cima=(0,1,0),tampas=False)
    Pcp=Perfil([(D-.835,.372),(XT+.03,.408),(XT-.055,.402),(XT-.085,.372),(XT-.02,.392),(XT+.06,.368),(D-.86,.345)],.003); corpo(M,'capa_corrente',Pcp,.018,'preto_liso',p*.8,.004,y0=.080,bb=.03)
    # ---------------------------------------------------------------- escape do lado direito
    M.peca='escape'; pe=cb+ux*.060; tubo(M,[pe,pe+[.052,-.010,-.012],(D-.408,-.060,.440),(D-.440,-.118,.270),(D-.560,-.135,.215),(D-.880,-.138,.225),(D-1.000,-.146,.268)],.0165,'escape',n=22,raio=.075); revolve(M,[[(.030,0),(.030,.010),(.024,.014),(.017,.015)]],pe-ux*.004,ux,'motor_tampa',n=24)
    a=np.array([D-.985,-.150,.262]); b=np.array([D-1.535,-.172,.428]); Le=np.linalg.norm(b-a); B=base(b-a); e=norm(b-a); se=lambda l,k:a+e*l
    pts=np.array([a+e*l for l in np.linspace(0,Le,30)]); esc=np.interp(np.linspace(0,1,30),[0,.10,.25,.85,1],[.42,.78,1.,1.,.90]); varre(M,pts,oval(.044,.056,36,2.6),'preto_liso',cima=(0,1,0),escala=esc) if False else varre(M,pts,oval(.056,.043,36,2.6),'preto_liso',cima=(0,1,0),escala=esc)
    varre(M,np.array([b-e*.004,b+e*.006,b+e*.014]),oval(.050,.038,36,2.6),'aro',cima=(0,1,0)); revolve(M,[[(.016,.0),(.016,.018),(.0135,.018),(.0135,-.006)],[(.0135,-.006),(.001,-.006)]],b+e*.014,e,'escape',n=24)
    # protetor de calor: chapa que abraça o silencioso
    l0,l1=.16,.44; pp=np.array([a+e*l for l in np.linspace(l0,l1,24)]); t=np.linspace(-1.05,1.05,17); arco_=lambda k:np.stack([(.056+k)*np.sign(np.sin(t))*np.abs(np.sin(t))**(2/2.6),-(.043+k)*np.abs(np.cos(t))**(2/2.6)],-1); sec=np.vstack([arco_(.0075),arco_(.0045)[::-1]]); varre(M,pp,sec,'aro',cima=(0,1,0)) if not Q.n else lamina(M,pp,arco_(.0075)[[0,4,8,12,16]],'aro',(0,1,0),(0,0)); [parafuso(M,a+e*l+[0,-.0505,0],(0,-1,0),.005,'aco',.003) for l in (l0+.03,l1-.03)]
    tubo(M,[a+e*.36+[0,.02,.05],(D-1.215,-.118,.440)],.007,'preto_liso')
    # ---------------------------------------------------------------- pedaleiras, pedais, cavalete
    M.peca='pedaleira'
    for s in (1,-1):
        tubo(M,[(D-.770,s*.075,.262),(D-.775,s*.150,.290),(D-.775,s*.195,.312)],.0085,'preto_liso',raio=.03); a=np.array([D-.775,s*.190,.312]); esculpe(M,lambda q_:caixa(q_-a-np.array([0,s*.060,0]),(0,0,0),(.017,.058,.0105),.007)+.0016*(np.cos((q_[:,1])*2*np.pi/.011)>.3)*(np.abs(q_[:,0]-a[0])<.013),a+np.array([-.03,min(0,s*.13)-.01,-.02]),a+np.array([.03,max(0,s*.13)+.01,.02]),p*.7,'borracha')
        tubo(M,[(D-.930,s*.090,.560),(D-1.090,s*.125,.440),(D-1.140,s*.130,.430)],.009,'preto_liso',raio=.04); a=np.array([D-1.145,s*.130,.430]); revolve(M,[[(.009,0),(.014,.004),(.014,.115),(.010,.120),(.001,.120)]],a,(0,s,0),'borracha',n=18)
    M.peca='pedais'; tubo(M,[(D-.790,-.125,.300),(D-.690,-.158,.285),(D-.590,-.168,.300)],.0068,'aco',raio=.03); esculpe(M,lambda q_:caixa(q_-np.array([D-.585,-.172,.304]),(0,0,0),(.020,.018,.005),.003),(D-.62,-.20,.29),(D-.55,-.14,.32),p*.7,'aco'); tubo(M,[(D-.700,.128,.300),(D-.620,.160,.300),(D-.575,.166,.306)],.0060,'aco',raio=.03); tubo(M,[(D-.575,.150,.306),(D-.575,.205,.306)],.0095,'borracha',n=14)
    M.peca='cavalete'; tubo(M,[(D-.800,.080,.262),(D-.815,.110,.262),(D-1.020,.150,.232)],.0085,'preto_liso',raio=.03); tubo(M,[(D-1.020,.140,.232),(D-1.045,.175,.228)],.0065,'preto_liso')
    if not Q.n: tubos=list(TUBOS)
    fic=dict(tubos=tubos if not Q.n else [],entre_eixos=L,raio=R,cabeca=no_eixo(.81,0,-.042).round(4).tolist(),eixo_guidao=[round(float(v),4) for v in EIXO],frente=['roda_f','garfo','bainha','paralama_f','mesa','guidao','manete','retrovisor_e','retrovisor_d','painel','carenagem_farol','farol','pisca_f'],tras=['roda_t','balanca','corrente','capa_corrente'],balanca=[D-.812,0,.330],assento=[D-.900,0,.800],maos=[[float(H[3][0])+.022,.315,1.040],[float(H[3][0])+.022,-.315,1.040]],pes=[[D-.775,.250,.323],[D-.775,-.250,.323]],garupa=[D-1.230,0,.868],pes_garupa=[[D-1.145,.190,.444],[D-1.145,-.190,.444]],bau=[D-1.400,0,.932],cavalete=[D-.800,.080,.262])
    return M,fic
def bau():
    """baú de entrega, 440 mm, para prender na alça: arquivo separado. Origem no meio da base"""
    M=Malha(); M.peca='bau'; a,h=.220,.440; f=lambda q:caixa(q,(0,0,h/2),(a,a,h/2),.030)-.0; esculpe(M,lambda q:np.maximum(f(q),-(np.abs(q[:,2]-.335)-.003+0*q[:,0])*1.-(np.maximum(np.abs(q[:,0]),np.abs(q[:,1]))<a-.008)*9) ,(-.24,-.24,-.01),(.24,.24,.45),.008,'pintura',uv=lambda v:v[:,[1,2]]*2)
    for ax in range(4):
        w=[(-1.,0,0),(0,1.,0),(0,-1.,0),(1.,0,0)][ax]; B=base(w); relevo(M,box(-.185,-.012,.185,.012).buffer(.003),lambda x,y:0*x+.0012,np.array(w)*a+[0,0,.070],B,'lanterna' if ax==0 else 'espelho',passo=.05,lado=.003,bisel=.0005); relevo(M,box(-.185,-.004,.185,.004),lambda x,y:0*x+.0030,np.array(w)*a+[0,0,.335],B,'preto_liso',passo=.05,lado=.008,bisel=.001)
    for s in (1,-1): relevo(M,box(-.022,-.030,.022,.030).buffer(-.005).buffer(.005),lambda x,y:0*x+.012,np.array([-a,s*.12,.335]),base((-1,0,0)),'aco',passo=.03,lado=.014,bisel=.002)
    relevo(M,box(-.17,-.17,.17,.17).buffer(.01),lambda x,y:0*x+.006,(0,0,0),np.array([[1.,0,0],[0,-1.,0],[0,0,-1.]]),'aco',passo=.05,lado=.008); return M
