from c_capi2 import *
from c_craque import velho
def gastar(n,sd,dob=True):
    i=cv2.imread(pt+n+'.png')[...,::-1].astype(np.float32)/255;b=ret(0,0,CW,CH,72);r=np.random.default_rng(sd);mi_=hx('f4eee0')
    ca=np.minimum.reduce([np.hypot(X-x,Y-y) for x in(0,CW) for y in(0,CH)])
    n1=ruido(CH,CW,5,sd)*.55+ruido(CH,CW,22,sd+1)*.6;w=np.clip((n1-1.05+1.25*np.exp(-b/34)+1.0*np.exp(-ca/95))*2.4,0,1)*np.exp(-b/170);i=sup(i,mi_,w*.9)
    def ris(c):
        c.set_source_rgba(1,1,1,1)
        for q in range(34):
            x,y,a,L=r.uniform(0,CW),r.uniform(0,CH),r.normal(.9,.5),r.uniform(40,330);c.set_line_width(r.uniform(.8,2.0));c.move_to(x,y);c.curve_to(x+np.cos(a)*L*.3,y+np.sin(a)*L*.3+r.normal(0,8),x+np.cos(a)*L*.7,y+np.sin(a)*L*.7,x+np.cos(a)*L,y+np.sin(a)*L);c.stroke()
    i=sup(i,mi_,desenha(ris)*np.clip(.5+.5*ruido(CH,CW,30,sd+3),0,1)*.42)
    if dob: # vinco do canto e tinta que quebrou nele
        d=(X-CW)*.707-(Y)*.707+190+4*ruido(CH,CW,40,sd+4);d=np.abs(d);i=sup(i,mi_,np.clip((1.6+1.6*ruido(CH,CW,6,sd+5)*.6+1.5-d)*.7,0,1));i=i*(1-.10*np.exp(-d/16))[...,None]
        g=np.hypot((X-1120)/1.2,Y-1330)+14*ruido(CH,CW,60,sd+6);i=i*(1-.10*np.clip((118-g)/10,0,1)-.10*np.exp(-((g-118)/7)**2))[...,None]**np.array([.7,1.,1.5],np.float32)
    i=i*(1-.05*np.exp(-b/120))[...,None]*np.array([1.,.985,.94],np.float32);return np.clip(i,0,1)
grava(pt+'frente_gasta.png',gastar('frente',5));grava(pt+'verso_gasto.png',gastar('verso',15,False))
