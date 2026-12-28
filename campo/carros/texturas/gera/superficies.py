"""Plásticos (painel x2, preto brilhante, soft touch, para-choque novo e desbotado), carpete, forro do teto, borracha e metais (disco x2, roda de aço, liga, liga usinada, ferro fundido)."""
from comum import *
n=1024
def cz(l,*var): c=np.array(l,float) if np.ndim(l) else np.array([l]*3); return np.clip(c*(1+sum(var))[...,None],0,1)
def fibras(q,cmin,cmax,s,esp=2,tortura=.35,nn=2048,al=None):
    """emaranhado de fibras: devolve altura (ordem de empilhar) e brilho por fibra"""
    r=rng(s); H=np.zeros((nn,nn),np.float32); C=np.zeros((nn,nn),np.float32); B=4
    for k in range(q):
        l=r.uniform(cmin,cmax); a=r.uniform(0,2*np.pi) if al is None else r.normal(*al); t=np.linspace(-.5,.5,7); c=r.normal(0,tortura); aa=a+c*t*3; P=np.cumsum(np.stack([np.cos(aa),np.sin(aa)],-1)*l/6,0)+r.random(2)*nn; h=k/q*.8+.2*r.random(); v=r.uniform(.5,1.4); lo=P.min(0); hi=P.max(0)
        for ox in ((0,nn) if lo[0]<4 else (0,-nn) if hi[0]>nn-4 else (0,)):
            for oy in ((0,nn) if lo[1]<4 else (0,-nn) if hi[1]>nn-4 else (0,)):
                p=np.round((P+[ox,oy])*2**B).astype(np.int32)
                cv2.polylines(H,[p],False,h*.7,esp+2,cv2.LINE_AA,B); cv2.polylines(H,[p],False,h,max(1,esp-1),cv2.LINE_AA,B); cv2.polylines(C,[p],False,v,esp+1,cv2.LINE_AA,B)
    f=lambda a:cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA); return f(H),f(C)
def painel_couro():       # granulado tipo couro, de injeção
    m=(.10,.10); a1,a2,i=celulas(n,n,int(.01/.00105**2),1,m); w=[ruido(n,n,.003,m,s,2.4)*3.2 for s in (2,3)]; e=desloca(a2-a1,*w); q=desloca(rng(4).normal(0,1,i.max()+1)[i],*w); dom=suave(0,.00062,e); H=(dom*.9+.16*q*dom+.05*ruido(n,n,.0004,m,5,1.4))*.000085; po=ruido(n,n,.03,m,6,2.2)
    salva('plastico/painel_couro',m,cor=cz(.030,.03*po,-.16*(1-dom)),H=H,rug=np.clip(.56+.07*(1-dom)+.02*po,0,1))
def painel_areia():       # textura de eletroerosão, fina
    m=(.06,.06); a=ruido(n,n,.00042,m,11,3.2,passa=.00012); b=ruido(n,n,.0011,m,12,2.6); H=(np.tanh(a*1.2)*.75+.35*b)*.000024; po=ruido(n,n,.02,m,13,2.2); salva('plastico/painel_areia',m,cor=cz(.036,.03*po,.05*np.tanh(a)),H=H,rug=np.clip(.62+.03*b+.02*po,0,1))
def preto_brilhante():
    from mascaras import riscos
    m=(.25,.25); R=riscos(1500,n*2,20,260,21,(.4,.9),curva=.5,forca=(.05,.45)); R=cv2.resize(R,(n,n),interpolation=cv2.INTER_AREA); d=ruido(n,n,.03,m,22,2.2,aniso=(.6,1.6)); po=np.maximum(grao(n,n,23,.8)-2.6,0); N=normal(ruido(n,n,.012,m,24,4.,passa=.003)*.0000018-R*.000006,m)
    salva('plastico/preto_brilhante',m,cor=cz(.0075,0*d)+(po*.05+R*.012)[...,None],N=N,rug=np.clip(.055+.10*R+.045*suave(0,1.6,d)+po*.5,0,1),ao=np.ones((n,n)))
def soft_touch():
    m=(.12,.12); a=ruido(n,n,.00035,m,31,2.6); b=ruido(n,n,.035,m,32,2.4); br=suave(.6,2.,ruido(n,n,.05,m,33,2.2)); H=(a*.5+.3*grao(n,n,34,.8))*.0000065; salva('plastico/soft_touch',m,cor=cz(.024,.025*b,.03*a),H=H,rug=np.clip(.70+.02*a-.10*br,0,1))
def parachoque():
    m=(.12,.12); a=ruido(n,n,.0008,m,41,3.4,passa=.0002); g=np.tanh(a*1.5); b=ruido(n,n,.03,m,42,2.2); f=ruido(n,n,.003,m,43,1.6); H=(g*.8+.15*f)*.000050
    salva('plastico/parachoque_novo',m,cor=cz(.021,.03*b,.10*g),H=H,rug=np.clip(.60-.05*g+.02*b,0,1))
    m2=(.5,.5); a=ruido(n,n,.0016,m2,44,2.6); g=np.tanh(a*1.4); man=ruido(n,n,.16,m2,45,2.1); esc=ruido(n,n,.03,m2,46,1.8,aniso=(.4,1.7)); fi=ruido(n,n,.004,m2,47,1.4); des=np.clip(.55+.17*man+.08*esc+.05*fi,0,1); c=ruido(n,n,.009,m2,48,1.2); rac=suave(.05,0,np.abs(c+.3*fi))*suave(.3,1.4,ruido(n,n,.08,m2,49)); H=(g*.7-1.2*rac)*.00006
    cor=mistura(np.array([.050,.050,.050]),np.array([.118,.116,.111]),des)*(1+.08*g-.35*rac)[...,None]; salva('plastico/parachoque_desbotado',m2,cor=np.clip(cor,0,1),H=H,rug=np.clip(.74+.14*des+.03*fi,0,1))
def carpete():
    m=(.12,.12); H,C=fibras(52000,40,110,51,3,.55); po=ruido(n,n,.03,m,52,2.2); rel=ruido(n,n,.004,m,53,2.); cor=cz(.030,(C-.95)*.55,.06*po,.05*rel); H2=(H+.35*rel)*.00042; salva('tecido/carpete',m,cor=cor*(.45+.55*suave(.15,.75,H))[...,None],H=H2,rug=np.clip(.95+.02*po,0,1),forca=.85)
def forro():
    m=(.12,.12); H,C=fibras(38000,30,120,61,2,.4); a=ruido(n,n,.003,m,62,2.2); po=ruido(n,n,.05,m,63,2.3); cor=cz([.46,.445,.415],(C-.95)*.13,.02*po,.025*a); salva('tecido/forro',m,cor=cor*(.84+.16*suave(.1,.8,H))[...,None],H=(H*.5+a*.35)*.00011,rug=np.clip(.94+.01*po,0,1))
def borracha():
    m=(.10,.10); a=ruido(n,n,.0005,m,71,2.); b=ruido(n,n,.02,m,72,2.2); f=ruido(n,n,.008,m,73,1.3,aniso=(6,.3)); po=suave(.4,2.2,ruido(n,n,.03,m,74,1.8)); H=(a*.6+.15*f)*.000009; cor=mistura(cz(.0135,.04*b,.04*a),np.array([.062,.058,.052]),po*.10); salva('plastico/borracha',m,cor=cor,H=H,rug=np.clip(.60+.03*b+.05*a+.16*po+.02*f,0,1))
def discos():
    W,Hh=2048,512; m=(np.pi*.18,.056); v=1-(np.arange(Hh)+.5)[:,None]/Hh; v=np.broadcast_to(v,(Hh,W)); r=rng(81)
    def aneis(s,tam,rugoso=1.): a=ruido(Hh,W,tam,m,s,rugoso,aniso=(260,1)); return a
    g=aneis(82,.0006,1.2); G=aneis(83,.004,1.8); u=ruido(Hh,W,.05,m,84,2.2,aniso=(1,2)); arc=ruido(Hh,W,.0005,m,85,1.,aniso=(60,1)); pista=suave(.05,.075,v)*suave(.965,.94,v); lab=1-pista
    ba=np.array([.50,.485,.47]); az=suave(.35,1.7,u)*pista; cor=ba*(1+.10*g+.06*G+.05*arc)[...,None]; cor=mistura(cor,np.array([.36,.33,.37]),az*.16); ox=suave(-1.1,.6,ruido(Hh,W,.006,m,86,1.8)); cor=mistura(cor,np.array([.115,.052,.024])*(1+.3*ruido(Hh,W,.002,m,87,1.5))[...,None],lab*(.55+.4*ox)); H=(g*.55+G*.9+.2*arc)*.0000085*pista+lab*(ox*.00005-.0002)
    salva('metal/disco_riscado',m,cor=np.clip(cor,0,1),H=H.astype(np.float32),rug=np.clip(.30+.05*g+.06*u*.5+lab*.5,0,1),metal=1-lab*(.55+.4*ox),longe=1024)
    a=ruido(Hh,W,.03,m,88,1.9); b=ruido(Hh,W,.0025,m,89,1.5); c=ruido(Hh,W,.0007,m,90,1.3); past=suave(.14,.20,v+.012*a)*suave(.90,.84,v+.012*a); fe=np.clip(1-past*(.74+.10*G)+past*suave(.5,1.5,a+.5*b)*.45,0,1); ora=suave(-1.2,1.5,a*.5+b*.7+c*.4); cf=mistura(np.array([.055,.020,.010]),np.array([.27,.095,.030]),ora)*(1+.18*c+.16*b+.14*ruido(Hh,W,.012,m,91,1.8))[...,None]; cor=mistura(np.array([.40,.37,.35])*(1+.12*g+.07*G)[...,None],cf,fe)
    salva('metal/disco_enferrujado',m,cor=np.clip(cor,0,1),H=(fe*(b*.00004+c*.000018+.00006)+(1-fe)*(g*.7+G)*.000010).astype(np.float32),rug=np.clip(.36+.05*g*(1-fe)+fe*(.50+.04*b),0,1),metal=np.clip(1-fe*1.05,0,1),longe=1024)
def ferro():
    m=(.12,.12); a=ruido(n,n,.0016,m,101,2.6); b=ruido(n,n,.0004,m,102,1.6); c=ruido(n,n,.02,m,103,2.); fe=suave(.1,1.5,c+.5*ruido(n,n,.004,m,104,1.6)); cor=mistura(cz([.085,.082,.080],.10*a,.05*b),mistura(np.array([.055,.022,.012]),np.array([.13,.056,.026]),suave(-1,1.4,a+.4*b))*(1+.12*b)[...,None],fe*.65); salva('metal/fundido',m,cor=np.clip(cor,0,1),H=(np.tanh(a)*.00009+b*.000012+fe*.00002).astype(np.float32),rug=np.clip(.62+.05*a+.28*fe,0,1),metal=np.clip(.75-.75*fe,0,1),qo=92)
def roda_aco():           # chapa estampada, tinta prata em pó, lascas e ferrugem começando
    m=(.25,.25); c=ruido(n,n,.004,m,111,4.,passa=.0012); f=grao(n,n,112,.7); fl=ruido(n,n,.0004,m,113,1.); d=ruido(n,n,.05,m,114,1.9)+.45*ruido(n,n,.006,m,115,1.7); fe=suave(2.05,2.25,d); bol=suave(1.7,2.05,d)*(1-fe); po=suave(-.5,2.2,ruido(n,n,.08,m,116,2.)+.3*ruido(n,n,.01,m,117,1.6)); b=ruido(n,n,.002,m,118,1.5)
    cor=cz([.42,.425,.43],.05*fl,.03*f); cor=mistura(cor,np.array([.20,.10,.05]),bol*.5); cor=mistura(cor,mistura(np.array([.05,.018,.010]),np.array([.28,.10,.03]),suave(-1,1,b))*(1+.15*f)[...,None],fe); cor=mistura(cor,np.array([.10,.085,.068]),po*.42); salva('metal/roda_aco',m,cor=np.clip(cor,0,1),H=(c*.0000045+bol*.00007+fe*(b*.00003+.00001)).astype(np.float32),rug=np.clip(.42+.02*f+bol*.2+fe*.55+po*.30,0,1),metal=np.clip(.80*(1-fe)*(1-po*.55)-.4*bol,0,1),qo=92)
def liga():               # prata pintada com verniz e pó de freio
    m=(.25,.25); fl=ruido(n,n,.0004,m,121,1.); f=grao(n,n,122,.7); c=ruido(n,n,.008,m,123,4.,passa=.002); po=suave(.1,2.6,ruido(n,n,.07,m,124,2.)+.35*grao(n,n,125,1.)); cor=mistura(cz([.50,.505,.515],.07*fl,.04*f),np.array([.17,.15,.13]),po*.28); salva('metal/liga',m,cor=np.clip(cor,0,1),H=(c*.0000028).astype(np.float32),rug=np.clip(.36+.02*fl+po*.12,0,1),metal=np.clip(.86-po*.22,0,1),ao=np.ones((n,n)))
    # face usinada: disco inteiro, centro no meio da imagem, 0,46 m de lado (não repete)
    L=.46; y,x=(np.mgrid[0:n*2,0:n*2]+.5)/(2*n)-.5; R=np.hypot(x,y)*L; A=np.arctan2(y,x); r=rng(126); k=np.arange(6000); l=gaussian_filter1d(r.standard_normal(6000),1.1); l/=l.std(); l2=gaussian_filter1d(r.standard_normal(6000),14); l2/=l2.std(); q=R/L*6000; s1=np.interp(q,k,l); s2=np.interp(q,k,l2); ar=ruido(2*n,2*n,.03,(L,L),127,2.); passo=np.sin(2*np.pi*R/.00055+.6*ar)
    f=lambda a:cv2.resize(np.asarray(a,np.float32),(n,n),interpolation=cv2.INTER_AREA); g=.6*s1+.5*s2+.35*passo; nx,ny=np.cos(A),np.sin(A); s=.030*(s1*.8+passo*.6+.5*s2); N=np.stack([f(s*nx),f(-s*ny),np.ones((n,n))],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); 
    cor=cz([.66,.665,.67],.045*f(g),.02*f(ar)); salva('metal/liga_usinada',(L,L),cor=cor,N=N.astype(np.float32),rug=np.clip(.25+.03*f(g),0,1),metal=np.ones((n,n)),ao=np.ones((n,n)),repete=False)
    an=np.stack([-ny*.5+.5,-nx*.5+.5,np.ones_like(nx)],-1); _g=f(an); from comum import _grava; _grava(f'{RAIZ}/metal/liga_usinada_aniso.webp',_g,95); _grava(f'{RAIZ}/512/metal/liga_usinada_aniso.webp',reduz(_g,512),95)
if __name__=='__main__':
    q=sys.argv[1:]
    for f in (painel_couro,painel_areia,preto_brilhante,soft_touch,parachoque,carpete,forro,borracha,discos,ferro,roda_aco,liga):
        if not q or f.__name__ in q: f()
