# Embaixo do capô: motor de 4 cilindros transversal, radiador com ventoinha, bateria, reservatório, mangueiras, paredes do cofre
import numpy as np
from casca import *
from pecas import *
def monta(M,C,c):
    ed=c['ed']; cx=ed+.10; rx=c['nariz_x']-.175; top=float(C.k['capo'](cx))-.055; pf=c.get('passo_int',.0135)*.75; xb=c['parabrisa'][0][0]
    E=np.eye(3); W=float(C.k['planta'](ed))-.10
    # bloco + cabeçote + tampa de válvulas com nervuras
    M.peca='motor'; zt=top-.035
    esculpe(M,lambda p:np.minimum(caixa(p,(cx,0.02,zt-.27),(.13,.235,.12),.02),caixa(p,(cx-.005,.02,zt-.115),(.105,.225,.05),.012)),(cx-.15,-.24,zt-.41),(cx+.15,.27,zt-.05),pf,'motor_bloco')
    esculpe(M,lambda p:caixa(p,(cx-.01,.02,zt-.035),(.070,.215,.034),.014)-.004*(np.cos((p[:,1]-.02)*2*np.pi/.043)>.55)*(np.abs(p[:,0]-cx+.01)<.055),(cx-.1,-.22,zt-.085),(cx+.08,.26,zt+.02),pf*.7,'motor_tampa')
    revolve(M,[[(.026,0),(.026,.014)],[(.026,.014),(.022,.019),(.001,.020)]],(cx-.01,-.12,zt+.001),(0,0,1),'plastico',n=24)
    for k in range(4):                                     # coletor de admissão e velas
        y=.02+(-1.5+k)*.098; varre(M,curva3([(cx-.08,y,zt-.09),(cx-.15,y,zt-.045),(cx-.19,y*.8,zt-.09),(cx-.20,y*.7,zt-.16)],14),oval(.019,.019,14),'motor_tampa',cima=(0,1,0)); varre(M,curva3([(cx+.05,y,zt-.02),(cx+.085,y,zt+.012),(cx+.12,y*.8-.02,zt-.02),(cx+.13,-.16,zt-.07)],12),oval(.0042,.0042,8),'borracha',cima=(0,1,0))
    esculpe(M,lambda p:caixa(p,(cx-.215,.02,zt-.18),(.035,.17,.035),.03),(cx-.27,-.17,zt-.23),(cx-.16,.21,zt-.13),pf,'motor_tampa')
    for (y,z,r,m) in ((-.275,zt-.30,.070,'aro_escuro'),(-.275,zt-.13,.055,'aro_escuro'),(-.275,zt-.21,.030,'aro_escuro')): revolve(M,[[(r,-.012),(r,.012)],[(r,.012),(r*.8,.006),(r*.35,.006),(r*.33,.014),(.002,.014)]],(cx+.01 if r>.04 else cx+.085,y,z),(0,-1,0),m,n=32)
    revolve(M,[[(.055,-.07),(.058,-.05),(.058,.05),(.055,.07)],[(.055,.07),(.01,.072)]],(cx+.16,-.19,zt-.20),(0,-1,0),'motor_bloco',n=30)      # alternador
    esculpe(M,lambda p:caixa(p,(cx-.04,.36,zt-.10),(.10,.075,.075),.02)-.003*(np.cos(p[:,0]*2*np.pi/.03)>.6),(cx-.16,.27,zt-.19),(cx+.08,.45,zt-.01),pf,'plastico')          # filtro de ar
    # radiador: colmeia, tanques, ventoinha
    M.peca='radiador'; hh=.17; zr=min(c['rz']+.27,float(C.k['capo'](rx))-.024-hh-.045); relevo(M,Polygon([(-.31,-hh),(.31,-hh),(.31,hh),(-.31,hh)]),lambda x,y:.0018*np.sin(y*2*np.pi/.008),(rx-.035,0,zr),base((1,0,0)),'radiador',passo=.004 if False else .02,lado=.036); relevo(M,Polygon([(-.31,-hh),(.31,-hh),(.31,hh),(-.31,hh)]),lambda x,y:0*x,(rx-.072,0,zr),base((-1,0,0)),'radiador',passo=.05,lado=.002)
    for s in (-1,1): esculpe(M,lambda p:caixa(p,(rx-.053,s*.335,zr),(.026,.028,hh+.012),.012),(rx-.09,s*.335-.04,zr-hh-.03),(rx-.015,s*.335+.04,zr+hh+.03),pf,'plastico')
    revolve(M,[[(.150,.0),(.150,.03)],[(.150,.03),(.142,.03),(.142,0)]],(rx-.078,.04,zr),(-1,0,0),'plastico',n=44); revolve(M,[[(.036,0),(.036,.045),(.028,.052),(.001,.053)]],(rx-.078,.04,zr),(-1,0,0),'plastico',n=26)
    for k in range(7):
        a=2*np.pi*k/7; u=np.array([0,np.cos(a),np.sin(a)]); w=np.array([0,-np.sin(a),np.cos(a)]); o=np.array([rx-.098,.04,zr]); P=[o+u*r+w*b+np.array([-(b)*.45,0,0]) for r in (.030,.085,.138) for b in (-.024,0,.026)]; V=np.array(P); F=grade(3,3,False); n=normais(V,F); n*=np.sign(n[:,:1]*-1+1e-9); poe_ori(M,V,n,F,'plastico'); poe_ori(M,V+[.0015,0,0],-n,F,'plastico')
    varre(M,curva3([(rx-.06,.30,zr+hh-.03),(rx-.12,.28,zr+hh),(cx+.20,.22,zt-.05),(cx+.09,.20,zt-.07)],18),oval(.019,.019,14),'borracha',cima=(0,0,1)); varre(M,curva3([(rx-.06,-.30,zr-hh+.04),(rx-.14,-.29,zr-hh+.02),(cx+.22,-.24,zt-.30),(cx+.12,-.21,zt-.30)],18),oval(.019,.019,14),'borracha',cima=(0,0,1))
    # bateria
    M.peca='bateria'; b=np.array([cx-.14,-.43,zt-.10]); esculpe(M,lambda p:np.minimum(caixa(p,b,(.120,.085,.085),.008),caixa(p,b+[0,0,.088],(.115,.080,.010),.004)),b-[.14,.11,.11],b+[.14,.11,.12],pf*.8,'plastico')
    for s,m in ((-1,'borracha'),(1,'bateria_polo')): revolve(M,[[(.010,0),(.009,.022)],[(.009,.022),(.001,.0225)]],b+np.array([s*.085,.045,.098]),(0,0,1),'cromado',n=16); esculpe(M,lambda p:caixa(p,b+np.array([s*.085,.045,.108]),(.020,.017,.010),.005),b+np.array([s*.085-.03,.02,.09]),b+np.array([s*.085+.03,.07,.125]),pf*.5,m); varre(M,curva3([b+[s*.085,.045,.11],b+[s*.10,.10,.10],b+[s*.05,.16,.02],b+[.06,.20,-.06]],14),oval(.0065,.0065,8),m,cima=(1,0,0))
    # reservatórios
    M.peca='cofre'
    for (x,y,m) in ((cx-.10,.52,'reservatorio'),(cx+.14,.50,'reservatorio')): o=np.array([x,y,zt-.10]); esculpe(M,lambda p:caixa(p,o,(.055,.050,.065),.022),o-.09,o+.09,pf,m); revolve(M,[[(.024,0),(.024,.018)],[(.024,.018),(.001,.019)]],o+np.array([0,0,.063]),(0,0,1),'plastico',n=22)
    # paredes: corta-fogo, travessa, longarinas e torres da suspensão
    xf=xb-.02; X=[]; 
    def parede(P,m,inv):
        V=np.array(P,float); F=np.array([[0,1,2],[0,2,3]]); n=np.tile(norm(np.cross(V[1]-V[0],V[2]-V[0])),(4,1)); n=n if (n[0]@np.array(inv))>0 else -n; poe_ori(M,V,n,F,m)
    zf=float(C.k['capo'](xf))-.035; Y=np.linspace(-(W-.03),W-.03,33); tz=np.minimum(zf,C.de_cima(np.stack([0*Y+xf,Y],-1))[:,2]-.016); V=np.vstack([np.stack([0*Y+xf,Y,0*Y+.22],-1),np.stack([0*Y+xf,Y,tz],-1)]); a_=np.arange(32); poe_ori(M,V,np.tile([1.,0,0],(66,1)),np.vstack([np.stack([a_,a_+1,a_+34],-1),np.stack([a_,a_+34,a_+33],-1)]),'pintura_fosca')
    for s in (-1,1):
        zs=float(C.k['capo'](ed))-.085; xp=min(rx-.02,ed+c['ra']+.03); parede([(xf,s*(W-.10),.24),(xp,s*(W-.12),.24),(xp,s*(W-.12),zs-.12),(xf,s*(W-.10),zs)],'pintura_fosca',(0,-s,0)); revolve(M,[[(.105,-.30),(.105,-.02),(.095,-.005),(.060,0),(.055,-.006),(.030,-.006),(.028,.010),(.001,.011)]],(ed-.02,s*(W-.17),zs-.025),(0,0,1),'pintura_fosca',n=32)
        esculpe(M,lambda p:caixa(p,((xf+rx)/2,s*(W-.17),.33),((rx-xf)/2+.03,.035,.05),.01),(xf-.06,s*(W-.17)-.05,.26),(rx+.06,s*(W-.17)+.05,.40),.02,'pintura_fosca')
    esculpe(M,lambda p:np.minimum(caixa(p,(rx+.0,0,.27),(.03,W-.15,.035),.01),caixa(p,(rx-.01,0,min(zr+hh+.022,float(C.k['capo'](rx))-.085)),(.022,W-.30,.014),.008)),(rx-.05,-W+.1,.22),(rx+.05,W-.1,zr+hh+.08),.017,'pintura_fosca')
    # escapamento por baixo
    M.peca='escapamento'; et=c['et']; y0=-c.get('extra',{}).get('escape',(.5,.23))[0]; zz=.235
    varre(M,curva3([(cx+.13,0,zt-.33),(cx+.12,-.02,.27),(ed-.35,-.03,zz),(0,-.03,zz),(et+.25,-.10,zz),(et-.02,y0+.14,zz+.03),(et-.14,y0+.05,zz+.02)],50),oval(.022,.022,14),'escape',cima=(0,1,0)); esculpe(M,lambda p:capsula(p*[1,.75,1.25],np.array([.12,-.03,zz])*[1,.75,1.25],np.array([-.32,-.05,zz])*[1,.75,1.25],.062),(-.45,-.14,zz-.07),(.25,.08,zz+.07),.018,'escape'); esculpe(M,lambda p:caixa(p,(c['tras_x']+.235,y0+.05,zz+.045),(.075,.17,.055),.045),(c['tras_x']+.14,y0-.14,zz-.03),(c['tras_x']+.33,y0+.24,zz+.12),.02,'escape')
def curva3(P,n):
    P=np.array(P,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.6)]; return CubicSpline(t,P)(np.linspace(0,t[-1],n))
