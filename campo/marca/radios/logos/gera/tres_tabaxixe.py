from materia import *; import tabaxixe as T
W,H=1600,1150
def reticula(w,h,cel,ang,val):
    y,x=np.mgrid[0:h,0:w]; a=math.radians(ang); u=(x*math.cos(a)+y*math.sin(a))/cel; v=(-x*math.sin(a)+y*math.cos(a))/cel
    d=np.hypot(u-np.floor(u)-.5,v-np.floor(v)-.5); return smooth(.06,-.06,d-.72*np.sqrt(np.clip(val,0,1)))
def capa(L,nf,papel,A,esc,claro,fora,bloco=(26,34),seed=1,dir_=None):
    """L ja encaixado; nf = quantas camadas do fim sao fumaca. A tinta quente, esc tinta escura (contorno). So duas tintas no papel."""
    let=L[:-nf] if nf else L; fu=U(L[-nf:]) if nf else Polygon()
    let=[treme(g,1.6,37,seed+i) for i,g in enumerate(let)]; pal=U(let); tudo=U(pal,fu)
    img=np.ones((H,W,3),np.float32)*rgb(papel); fib=fract(H,W,seed,(180,60,14,4)); img*=(1+.007*fract(H,W,seed,(14,5,2))+.012*ruido(H,W,1,9))[...,None]
    yy,xx=np.mgrid[0:H,0:W]
    if fora: # segundo contorno solto, mancha de tinta quente por tras
        m=masc(treme(tomba(tudo.buffer(34),*bloco),5,120,seed),W,H); img=sobre(img,np.roll(m,(5,-4),(0,1))*(.96-.05*np.clip(fract(H,W,5),0,2)),A)
    esc_m=masc(treme(tomba(tudo.buffer(11),*bloco),1.4,60,seed),W,H)
    # riscos de luz na lateral do bloco
    lado=tomba(pal.buffer(2),*bloco).difference(pal.buffer(9)); 
    face=masc(pal,W,H); fum=masc(fu,W,H); q=np.zeros((H,W),np.float32)
    # quente cai em reticula para o papel no alto da letra
    b=pal.bounds; t=(yy-b[1])/(b[3]-b[1]); ret=np.where(t>.0,reticula(W,H,9,22,np.clip(.25+t*1.35,0,1)),0); ret=np.maximum(ret,(t>.62)*1.0)
    falha=1-smooth(1.5,2.4,fract(H,W,seed+20,(60,22,8,3)))*.75
    e=esc_m*falha; img=sobre(img,e,esc)
    miolo=np.maximum(face,fum); img=sobre(img,miolo,np.ones(3)*rgb(papel)*1.0)
    img=sobre(img,np.roll(face*ret,(3,4),(0,1))*np.maximum(face,esc_m)*(.97),A)
    # brilho: gomo de luz no ombro de cima a esquerda, pintado a caneta, com falha
    lu=[]; so=[]
    for i,g in enumerate(let):
        d=g.buffer(-9); c=d.difference(af.translate(d,5.5,8)).buffer(-.9).buffer(.9); bb=g.bounds; h=bb[3]-bb[1]
        c=c.intersection(box(bb[0],bb[1],bb[2],bb[1]+h*.52)); r=box(bb[0]-9,bb[1]+h*(.26+.03*(i%3)),bb[2]+9,bb[1]+h*(.31+.03*(i%3))); lu.append(c.difference(r))
        d2=g.buffer(-1); so.append(d2.difference(af.translate(d2,-7,-8)))
    img=sobre(img,masc(U(so),W,H)*face*.9*reticula(W,H,5,45,np.full((H,W),.62)),esc)
    img=sobre(img,masc(U(lu),W,H)*face,claro)
    if nf:
        d=fu.buffer(-1); s=masc(d.difference(af.translate(d,-9,-9)),W,H); img=sobre(img,s*fum*reticula(W,H,8,22,np.full((H,W),.45)),A)
    return img
def papelada(img,seed=3,dobra=(.33,.71)):
    "capa de fita que viveu no porta-luvas: vinco, canto branco, poeira de xerox"
    yy,xx=np.mgrid[0:H,0:W]; n=fract(H,W,seed,(90,30,9,3))
    for k in dobra:
        x=W*k+n*.0+6*np.sin(yy/170); d=np.abs(xx-x); m=np.exp(-(d/1.6)**2)*(smooth(-.4,1.3,n)); img=sobre(img,m*.8,'#f3ecdc'); img*=(1-.07*np.exp(-((xx-x-7)/9)**2))[...,None]
    bd=np.minimum(np.minimum(xx,W-xx),np.minimum(yy,H-yy)); m=smooth(1.0,2.0,n*.5+np.exp(-bd/14)*2.1); img=sobre(img,m*.85,'#efe7d6')
    ris=smooth(3.0,3.5,ruido(H,W,2,8)); img=sobre(img,ris*.55,'#f4ecdc'); return np.clip(img*(1+.022*ruido(H,W,1,4))[...,None],0,1)
def a():
    L=encaixa(T.r1(),110,120,W-250,H-260); return papelada(capa(L,1,'#ead9b4','#e2521d','#1d1420','#fff6df',True),3)
def b():
    L=encaixa(T.r4(),190,120,W-400,H-270); return papelada(capa(L,1,'#e6c23a','#c22a33','#161318','#fff3c9',False,(-24,30),4),7,(.27,.62))
def c():
    # letra ligada: uma peca so, com a perna do segundo x virando fumaca
    L,w=T.ligada(); g=U(T.linha(L,w,gap=0)); rabo=risco([(716,56,10),(754,62,18),(752,108,30),(660,146,36),(420,148,42),(160,158,34),(10,176,18),(-30,152,8)])
    f=lambda x,y:(x-.16*y,y-.10*x); g=warp(U(g,rabo),f); fu=T.fumaca(612,-62,.62).difference(g.buffer(5))
    L=encaixa([g,fu],150,150,W-300,H-300); return papelada(capa(L,1,'#dfe0cf','#1f7f78','#231a24','#ffffff',True,(20,30),6),11,(.4,.8))
if __name__=='__main__':
    for n,f in (('01',a), ('04',b), ('07',c)): salva(f(),f'../rascunhos/tabaxixe-{n}.jpg')
