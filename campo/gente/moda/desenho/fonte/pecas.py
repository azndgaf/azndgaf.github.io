from gente import *
def mascara(p):
    m=np.zeros((H_,W_),np.uint8);cv2.fillPoly(m,[curva(p,True).astype(np.int32)],1);return m>0
class T:
    """mapeia (u,v) -> px. u calcanhar..bico, v chao..cano (0..1 = 100px)"""
    def __init__(s,cal,bico,chao,incl=0,esc=100):s.a,s.b,s.c,s.i,s.e=cal,bico,chao,incl,esc
    def __call__(s,L):return [(s.a+(s.b-s.a)*q[0]-(s.i*q[1]*s.e),s.c-q[1]*s.e+s.i*0)+tuple(q[2:]) for q in L]
def tenis_lado(F,t,cor='#e9e2d6',som='#a69c92',sola='#b77a45',solas='#7d4d28',calc='#b3292a',linha='#2b2a30',cad='#f7f3ea',sil=True):
    F.abre('tenis',t([(.03,.10,1),(-.01,.35),(.02,.62),(.0,.98,1),(.13,1.02),(.36,.98,1),(.47,.80),(.62,.60),(.80,.47),(.94,.40),(1.0,.24),(1.0,.12,1)]),cor,som,desl=(-6,-14),borrao=3)
    F.poly(curva(t([(-.05,.1,1),(-.05,1.1,1),(.17,1.1,1),(.19,.8),(.12,.5),(.13,.1,1)]),True),calc)              # contraforte vermelho
    F.poly(curva(t([(.80,.1,1),(.78,.36),(.84,.60,1),(1.1,.6,1),(1.1,.1,1)]),True),'#cfc5b6',.9)  # biqueira
    F.linha(t([(.80,.12),(.78,.34),(.82,.50)]),2.4);F.linha(t([(.13,.15),(.13,.5),(.19,.8),(.17,1.05)]),2.4)
    # linha do onibus: sai do calcanhar, sobe e faz a curva no cano, corre rente a sola
    L=t([(.79,.20),(.62,.205),(.46,.22),(.36,.33),(.31,.52),(.28,.92)]);F.poly(fita(curva(L),6.5,perfil='x'),linha)
    for q in t([(.62,.205),(.36,.33),(.29,.8)]):F.add(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="5.2" fill="{cor}" stroke="{linha}" stroke-width="2.6"/>')
    for k in range(5):
        a=.44+.075*k;F.linha(t([(a-.045,.90-.095*k),(a+.03,.70-.075*k)]),5.5,cad,perfil='meio');F.linha(t([(a-.05,.885-.095*k),(a+.025,.685-.075*k)]),1.6,'#554c48',.7)
    F.linha(t([(.36,.98),(.40,.72),(.50,.55),(.74,.40)]),2.0,TINTA,.8)
    F.fecha()
    F.abre('sola',t([(.02,-.12,1),(-.03,.02),(-.01,.12,1),(.3,.09),(.6,.07),(.85,.09),(1.01,.17,1),(1.04,.08),(.98,-.07),(.88,-.12,1),(.5,-.12)]),sola,solas,desl=(-3,-7),borrao=2,w=3.6)
    F.ponto(t([(.0,.075),(.4,.065),(.9,.09)]),'#f2d9b0',.8,1.5);F.fecha()
def tenis_frente(F,x,y,l=112,h=88,vira=0,cor='#e9e2d6',som='#a69c92',sola='#b77a45',solas='#7d4d28',linha='#2b2a30'):
    """visto quase de frente; vira>0 bico para a direita"""
    m=lambda L:[(x+q[0]*l/2+vira*(1-q[1])*l*.32,y-q[1]*h)+tuple(q[2:]) for q in L]
    F.abre('tenisf',m([(-.88,.12),(-.95,.32),(-.78,.55),(-.62,.80),(-.60,1.12,1),(.60,1.12,1),(.62,.8),(.78,.55),(.95,.32),(.88,.12)]),cor,som,desl=(-9,-8),borrao=3)
    F.poly(curva(m([(-.62,.48),(0,.62),(.62,.48),(1.1,.5,1),(1.1,-.1,1),(-1.1,-.1,1),(-1.1,.5,1)]),True),'#cfc5b6',.9);F.linha(m([(-.72,.44),(-.3,.58),(.3,.58),(.72,.44)]),2.6)
    for k in range(4):
        v=.70+.12*k;F.linha(m([(-.40,v+.02),(0,v-.03),(.40,v+.02)]),6.5,'#f7f3ea');F.linha(m([(-.38,v-.03),(0,v-.085),(.38,v-.03)]),1.7,'#554c48',.8)
    F.linha(m([(-.46,1.1),(-.45,.75),(-.3,.6)]),2,TINTA,.8);F.linha(m([(.46,1.1),(.45,.75),(.3,.6)]),2,TINTA,.8)
    F.poly(fita(curva(m([(.93,.22),(.80,.36),(.70,.62),(.62,1.1)])),6,perfil='x'),linha)
    F.fecha()
    F.abre('solaf',m([(-.92,.20),(-.5,.13),(0,.11),(.5,.13),(.92,.20),(.97,.08),(.82,-.06),(0,-.10),(-.82,-.06),(-.97,.08)]),sola,solas,desl=(-4,-6),borrao=2,w=3.6);F.fecha()
def sombrachao(F,cx,y,rx,ry=16):F.add(f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="#3a2f2c" opacity=".28" filter="url(#b8)"/>')
def ziperL(F,p,cor='#c9c6c2',w=7):
    c=curva(p);F.poly(fita(c,w+4,perfil='x'),'#17151a');F.add(f'<path d="{dd(c,False)}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-dasharray="3 2.6"/>')

def canelado(F,a,b,n,cor='#000',op=.25,w=1.8,t0=.02,t1=.98):
    """linhas de canelado entre duas curvas abertas de mesmo sentido"""
    A,B=ream(curva(a),40),ream(curva(b),40)
    for t in np.linspace(t0,t1,n):F.add(f'<path d="{dd(A+(B-A)*t,False)}" fill="none" stroke="{cor}" stroke-width="{w}" opacity="{op}"/>')
def ream(c,n):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];u=np.linspace(0,s[-1],n);return np.c_[np.interp(u,s,c[:,0]),np.interp(u,s,c[:,1])]
def fitalado(F,p,w,cor,degrau=None,passo=52):
    """fita lateral propria: faixa com escadinha (o escadao) recortada"""
    c=ream(curva(p),200);F.poly(fita(c,w,perfil='x'),cor)
    if degrau:
        L=np.hypot(*np.diff(c,axis=0).T).sum();n=int(L/passo);e=w*.36
        q=ream(c,int(L/2));g=np.gradient(q,axis=0);g/=np.linalg.norm(g,axis=1,keepdims=True);nn=np.c_[-g[:,1],g[:,0]]
        for b in range(n): # tres degraus do escadao, encostados, e um respiro
            P=[]
            for d,k in enumerate((.30,.58,.86)):
                for u in(d*e,(d+1)*e):
                    i=min(len(q)-1,int((b*passo+u+6)/2));P.append(q[i]-nn[i]*w*.43+nn[i]*w*k)
            i0=min(len(q)-1,int((b*passo+6)/2));i1=min(len(q)-1,int((b*passo+3*e+6)/2))
            if i1<=i0+3:continue
            F.poly(np.array([q[i0]-nn[i0]*w*.43]+P+[q[i1]-nn[i1]*w*.43]),degrau)
def mostra(desenha,nome):
    import subprocess
    p,F=desenha();open(f'{nome}.svg','w').write(F.svg('<rect width="100%" height="100%" fill="#e9e4dc"/>'));subprocess.run(['rsvg-convert','--unlimited',f'{nome}.svg','-o',f'{nome}.png'],check=True)
