"""Gerador de fachada: transforma um lote em prédio paulistano com profundidade de verdade.
Uso: fachada(plano, H, estilo, chao, rnd) para a frente; parede(plano, y0, y1, ...) para lateral e empena."""
import math
from malha import CAM
R_,CO,PA,GR,CH,ME=(CAM[k] for k in ('reboco','concreto','pastilha','granito','chapa','metal'))
JA,VI,LE,EN,TI,LU,LO,VA=(CAM[k] for k in ('janela','vitrine','letreiro','enrolar','tinta','luz','lona','vao'))
ESC={R_:2.6,CO:3.2,PA:1.5,GR:2.0,CH:1.2,ME:1.0}
ALUM=(.62,.63,.64); PRETO=(.045,.045,.05); BRANCO=(.78,.78,.75); FERRO=(.16,.15,.14); VIDRO=(.55,.62,.62)
# cores de parede vistas em São Paulo: creme, areia, cinza, rosa velho, verde água, amarelo queimado, tijolo pintado
PAREDE=[(.72,.67,.56),(.66,.60,.50),(.60,.60,.58),(.67,.53,.47),(.55,.62,.57),(.71,.59,.38),(.76,.74,.69),(.50,.51,.53),(.62,.44,.35),(.45,.52,.56)]
PASTI=[(.62,.60,.55),(.42,.50,.52),(.70,.66,.58),(.38,.44,.40),(.60,.50,.42),(.74,.74,.72)]
def tom(c,k): return tuple(min(1,max(0,v*k)) for v in c)

ESTILOS={
 'sobrado':   dict(fh=3.2,tf=3.7,vao=(2.3,3.4),jl=.58,jh=1.35,peit=.95,mat=[R_],cor=PAREDE,tipo='correr',corn=.35,ac=.35,grade=.45,suj=.75),
 'comercial': dict(fh=3.4,tf=4.2,vao=(2.4,3.6),jl=.74,jh=1.6,peit=.9,mat=[R_,PA,CO],cor=PAREDE,tipo='correr',corn=.2,ac=.5,grade=.1,suj=.65),
 'anos40':    dict(fh=3.3,tf=4.6,vao=(2.5,3.1),jl=.5,jh=1.6,peit=.85,mat=[R_],cor=PAREDE[:4]+PAREDE[6:7],tipo='veneziana',corn=.55,ac=.3,grade=0,suj=.85,friso=1,sac=.25),
 'anos60':    dict(fh=2.95,tf=4.4,vao=(3.0,3.8),jl=.86,jh=1.45,peit=.95,mat=[PA],cor=PASTI,tipo='correr',corn=.12,ac=.35,grade=0,suj=.55,laje=1),
 'anos80':    dict(fh=2.9,tf=4.6,vao=(3.2,4.2),jl=.62,jh=1.35,peit=1.0,mat=[CO,R_],cor=[(.60,.58,.54),(.66,.60,.52),(.55,.50,.46),(.70,.68,.64)],tipo='correr',corn=.1,ac=.3,grade=0,suj=.5,sac=.5,laje=1),
 'moderno':   dict(fh=3.05,tf=5.2,vao=(2.6,3.2),jl=.92,jh=2.2,peit=.35,mat=[CO,GR],cor=[(.70,.70,.69),(.34,.35,.37),(.80,.79,.76)],tipo='fixa',corn=.08,ac=0,grade=0,suj=.15,sac=.6,vidro=1),
 'escritorio':dict(fh=3.4,tf=5.2,vao=(3.0,3.6),jl=.97,jh=1.95,peit=.8,mat=[CO,GR,PA],cor=[(.56,.55,.52),(.36,.33,.31),(.62,.60,.56)],tipo='fita',corn=.15,ac=.2,grade=0,suj=.4,laje=0),
 'hotel':     dict(fh=3.0,tf=4.6,vao=(2.7,3.2),jl=.55,jh=1.4,peit=.95,mat=[R_,PA],cor=PAREDE[1:5],tipo='correr',corn=.3,ac=.8,grade=0,suj=.8),
 'estacionamento':dict(fh=2.8,tf=3.6,vao=(5,6.5),jl=.95,jh=1.5,peit=.95,mat=[CO],cor=[(.60,.59,.56)],tipo='aberta',corn=.1,ac=0,grade=0,suj=.8),
}
def janela(F,a0,a1,b0,b1,e,rn,st,ls0=(0,1)):
    """vão com jambas de 18 a 28 cm, caixilho, peitoril, e o que o morador pendura"""
    pr=st['pr']; c=st['c']; m=st['m']; es=ESC[m]; w,h=a1-a0,b1-b0
    q=F.q
    q([(a0,b0,0),(a0,b0,-pr),(a0,b1,-pr),(a0,b1,0)],pr,h,m,tom(c,.9),ls0,.5,es); q([(a1,b0,-pr),(a1,b0,0),(a1,b1,0),(a1,b1,-pr)],pr,h,m,tom(c,.9),ls0,.5,es)
    q([(a0,b1,-pr),(a1,b1,-pr),(a1,b1,0),(a0,b1,0)],w,pr,m,tom(c,.8),ls0,.7,es); q([(a0,b0,0),(a1,b0,0),(a1,b0,-pr),(a0,b0,-pr)],w,pr,m,tom(c,.95),ls0,.8,es)
    sala=max(2.6,w); s=rn.random()
    t=st['tipo']
    if t=='aberta':
        F.ret(a0,a1,b0,b1,VA,(.05,.05,.05),(0,1),-pr); F.ret(a0,a1,b0,b1,VA,(.05,.05,.05),(2,),.03)
        for l in (.35,.75): F.caixa(a0,a1,b0+l,b0+l+.05,-.08,-.03,ME,FERRO,(0,))
        return
    uv=lambda:[(e*7.31+0,0),(e*7.31+w/sala,0),(e*7.31+w/sala,h/2.7),(e*7.31,h/2.7)]
    ven=t=='veneziana' and rn.random()<.45
    F.ret(a0,a1,b0,b1,JA,VIDRO,ls0,-pr+.02,s,uv=uv()); F.ret(a0,a1,b0,b1,JA,VIDRO,(2,),.03,s,uv=uv())
    cx=st['cx']; f=.05; d0,d1=-pr+.02,-pr+.075
    F.caixa(a0,a0+f,b0,b1,d0,d1,ME,cx,(0,),.2,1,'fd'); F.caixa(a1-f,a1,b0,b1,d0,d1,ME,cx,(0,),.2,1,'fe'); F.caixa(a0+f,a1-f,b1-f,b1,d0,d1,ME,cx,(0,),.2,1,'fb'); F.caixa(a0+f,a1-f,b0,b0+f,d0,d1,ME,cx,(0,),.2,1,'ft')
    nm=max(1,round(w/ (1.0 if t!='fixa' else 1.5)))
    for i in range(1,nm):
        x=a0+w*i/nm; F.caixa(x-.03,x+.03,b0+f,b1-f,d0,d1+(.02 if i%2 else 0),ME,cx,(0,),.2,1,'fed'); F.ret(x-.03,x+.03,b0,b1,ME,cx,(1,),d1)
    if h>1.5 and t in('correr','fita'): y=b1-.42; F.caixa(a0+f,a1-f,y-.02,y+.02,d0,d1,ME,cx,(0,),.2,1,'ftb')
    if t!='fita': F.caixa(a0-.06,a1+.06,b0-.07,b0,0,.07,m,tom(c,1.05),(0,1),.7,es,'ftbed')
    if ven:       # folhas de madeira abertas contra a parede
        cv=st['cv']
        for x0,x1 in ((a0-w*.46,a0-.03),(a1+.03,a1+w*.46)):
            F.caixa(x0,x1,b0,b1,.015,.055,CH,cv,(0,1),.4,1,'fedt')
            for k in range(int(h/.11)): y=b0+.06+k*.11; F.q([(x0+.05,y,.056),(x1-.05,y,.056),(x1-.05,y+.07,.075),(x0+.05,y+.07,.075)],x1-x0,.07,CH,tom(cv,.75),(0,),.5)
    if st['grade']>rn.random() and b0<F.base+8:
        n=int(w/.13)
        for i in range(n+1): x=a0+w*i/n; F.caixa(x-.008,x+.008,b0,b1,.02,.036,ME,FERRO,(0,),.6,1,'fed')
        for y in (b0+.12,b0+h/2,b1-.12): F.caixa(a0-.04,a1+.04,y-.015,y+.015,.036,.05,ME,FERRO,(0,1),.6,1,'ftb')
    if rn.random()<st['ac']:
        x=a0+rn.uniform(.05,max(.06,w-.85)); y=b0-.75
        cc=tom((.74,.74,.70),rn.uniform(.75,1.05)); F.caixa(x,x+.8,y,y+.55,.12,.42,CH,cc,(0,1),.55,1,'fedtb'); F.ret(x,x+.8,y,y+.55,CH,cc,(2,),.2)
        for k in range(8): a=k*math.pi/4; q([(x+.3,y+.275,.425),(x+.3+.2*math.cos(a),y+.275+.2*math.sin(a),.425),(x+.3+.2*math.cos(a+.785),y+.275+.2*math.sin(a+.785),.425),(x+.3,y+.275,.425)],.2,.2,VA,(.06,.06,.06),(0,))
        for z in (x+.1,x+.68): F.caixa(z,z+.03,y-.06,y,.0,.42,ME,FERRO,(0,),.5)
        F.caixa(x+.85,x+.88,y+.1,b1+.1,.0,.03,CH,(.75,.75,.72),(0,),.5,1,'fed')
def sacada(F,a0,a1,y,st,rn,e):
    """laje, guarda-corpo e porta-janela recuada"""
    c=st['c']; m=st['m']; es=ESC[m]; p=st['sacp']; pr=st['pr']
    F.caixa(a0,a1,y-.16,y,0,p,m,tom(c,.96),(0,1,2),.6,es,'fedtb')
    k=st['guarda']
    if k=='alvenaria': F.caixa(a0,a1,y,y+1.0,p-.12,p,m,c,(0,1,2),(.6,.6,.3,.3),es,'fedt'); [F.caixa(x0,x1,y,y+1.0,0,p-.12,m,c,(0,1),.4,es,'edt') for x0,x1 in ((a0,a0+.12),(a1-.12,a1))]
    elif k=='vidro':
        F.ret(a0,a1,y+.05,y+1.02,VI,(.6,.72,.72),(0,1,2),p-.02,.99,uv=[(0,-9),(a1-a0,-9),(a1-a0,-8),(0,-8)]); F.caixa(a0,a1,y+1.02,y+1.07,p-.05,p,ME,ALUM,(0,1),.1)
    else:
        F.caixa(a0,a1,y+1.0,y+1.05,p-.05,p,ME,st['cx'],(0,1,2),.3); n=max(4,int((a1-a0)/.14))
        for i in range(n+1): x=a0+(a1-a0)*i/n; F.caixa(x-.009,x+.009,y,y+1.0,p-.04,p-.022,ME,st['cx'],(0,),.3,1,'fed')
        F.ret(a0,a1,y+.02,y+1.0,ME,tom(st['cx'],1.2),(2,),p-.03) if 0 else None
        for x in (a0+.02,a1-.02): F.caixa(x-.02,x+.02,y+.98,y+1.05,0,p,ME,st['cx'],(0,1),.3,1,'edt')
    r=rn.random()
    if r<.22:      # planta
        x=rn.uniform(a0+.2,a1-.5); F.caixa(x,x+.28,y,y+.28,p-.5,p-.2,R_,(.55,.28,.18),(0,),.3)
        for i in range(7):
            a=i*.9; q=F.q; hx=x+.14; q([(hx-.02,y+.28,p-.35),(hx+.02,y+.28,p-.35),(hx+.3*math.cos(a)+.05,y+.85,p-.35+.25*math.sin(a)),(hx+.3*math.cos(a)-.05,y+.8,p-.35+.25*math.sin(a))],.3,.5,CAM['folha'],(.35,.55,.22),(0,),.1)
    elif r<.42:    # varal
        for i in range(rn.randint(2,5)):
            x=rn.uniform(a0+.2,a1-.7); F.q([(x,y+.75,p-.25),(x+.45,y+.75,p-.25),(x+.45,y+1.5,p-.25),(x,y+1.5,p-.25)],.45,.75,LO,rn.choice([(.75,.75,.78),(.25,.32,.5),(.62,.2,.2),(.2,.2,.22),(.7,.62,.3)]),(0,),.1)
        F.caixa(a0+.1,a1-.1,y+1.5,y+1.51,p-.26,p-.25,ME,ALUM,(0,))
def corpo(F,y0,y1,nome,rn,st,semjanela=False):
    """andares de y0 até y1. Devolve a altura de cada piso"""
    e=ESTILOS[nome]; L=F.L; H=y1-y0; nf=max(1,round(H/e['fh'])); fh=H/nf; m,c=st['m'],st['c']; es=ESC[m]; su=st['suj']
    nb=max(1,round(L/st['vao'])); marg=min(.45,L*.06); vb=(L-2*marg)/nb
    def sj(b): k=(b-F.base)/max(1,(st['topo']-F.base)); return su*(.25+.75*k)
    sac=set()
    if e.get('sac') and nf>2 and rn.random()<e['sac'] and L>5:
        if nb<=2: sac={rn.randrange(nb)}
        else: sac=set(rn.choice([[0,nb-1],[nb//2],list(range(nb))[::2]]))
    for f in range(nf):
        y=y0+f*fh; fita=st['tipo'] in('fita','aberta'); 
        p0=min(st['peit'],fh-.9); p1=min(p0+st['jh'],fh-.28); b0,b1=y+p0,y+p1
        F.ret(0,L,y,y+fh,m,c,(3,),0,(sj(y),sj(y),sj(y+fh),sj(y+fh)),es); F.ret(0,L,y,y+fh,m,c,(2,),0,(sj(y),sj(y),sj(y+fh),sj(y+fh)),es)
        if fita:
            vaos=[(marg+i*vb+.06,marg+(i+1)*vb-.06,0) for i in range(nb)]
        else:
            jw=min(vb*.96,max(.7,vb*st['jl'])); vaos=[(marg+(i+.5)*vb-jw/2,marg+(i+.5)*vb+jw/2,i in sac) for i in range(nb)]
        F.ret(marg,L-marg,b0,b1,JA,VIDRO,(3,),.05,.5,uv=[(f*3.7,0),(f*3.7+nb,0),(f*3.7+nb,.55),(f*3.7,.55)]) if fita or st['jl']>.8 else [F.ret(a0,a1,b0,b1,JA,VIDRO,(3,),.05,rn.random(),uv=[(f*3.7+i,0),(f*3.7+i+.9,0),(f*3.7+i+.9,.55),(f*3.7+i,.55)]) for i,(a0,a1,_) in enumerate(vaos)]
        s0,s1=sj(y),sj(y+fh)
        x=0
        for i,(a0,a1,sc) in enumerate(vaos):
            B0=y+.05 if sc else b0; B1=y+min(2.25,fh-.3) if sc else b1
            F.ret(x,a0,y,y+fh,m,c,(0,1),0,(s0,s0,s1,s1),es); F.ret(a0,a1,y,B0,m,c,(0,1),0,(s0*1.3,s0*1.3,s0*1.6,s0*1.6),es); F.ret(a0,a1,B1,y+fh,m,c,(0,1),0,(s0,s0,s1,s1),es)
            ac=st['ac']; 
            if sc: st['ac']=0
            janela(F,a0,a1,B0,B1,(f*13+i*3.1+st['id']),rn,st)
            st['ac']=ac
            if sc: sacada(F,max(0.02,a0-.35),min(L-.02,a1+.35),y,st,rn,i)
            x=a1
        F.ret(x,L,y,y+fh,m,c,(0,1),0,(s0,s0,s1,s1),es)
        if e.get('laje'): F.caixa(0,L,y-.1,y+.12,0,.05,CO,tom(st['c2'],1),(0,1),.6,ESC[CO],'ftb')
        if e.get('friso') and f in(0,nf-1): F.caixa(0,L,y-.1,y+.1,0,.12,m,tom(c,1.08),(0,1),.7,es,'ftbed')
    return fh
def parede(F,y0,y1,m,c,suj,rn=None,jan=0,id=0,ls=(0,1,2,3)):
    """empena ou lateral; com jan>0 abre janelas pequenas (basculantes) em prumada"""
    es=ESC[m]; F.ret(0,F.L,y0,y1,m,c,ls,0,(suj*.4,suj*.4,suj,suj),es)
    if jan and F.L>4 and y1-y0>5:
        n=max(1,int(F.L/5.2)); fh=3.0; k=int((y1-y0-1)/fh)
        for f in range(k):
            for i in range(n):
                a=(i+.5)*F.L/n; w=.6 if (i+id)%3 else 1.3; b=y0+f*fh+1.2; h=.9 if w<1 else 1.25; s=rn.random()
                uv=[(f*5.1+i*3.3,0),(f*5.1+i*3.3+.4,0),(f*5.1+i*3.3+.4,.4),(f*5.1+i*3.3,.4)]
                F.ret(a-w/2,a+w/2,b,b+h,JA,VIDRO,(0,1,2),.02,s,uv=uv)
                F.caixa(a-w/2-.05,a+w/2+.05,b-.06,b,0,.06,CO,(.6,.59,.56),(0,1),.6); F.caixa(a-w/2-.05,a+w/2+.05,b+h,b+h+.05,0,.05,CO,(.6,.59,.56),(0,),.6)
                for x in (a-w/2-.05,a+w/2): F.caixa(x,x+.05,b,b+h,0,.045,ME,ALUM,(0,1),.3,1,'fed')
def letreiro(F,a0,a1,b0,b1,d,idx,atlas,ls=(0,1,2,3)):
    """caixa de letreiro com o desenho do atlas; idx = linha do atlas"""
    c,r=idx%atlas[0],idx//atlas[0]; u0,u1=c/atlas[0],(c+1)/atlas[0]; v1,v0=1-r/atlas[1],1-(r+1)/atlas[1]
    F.caixa(a0,a1,b0,b1,0,d,ME,(.1,.1,.11),(0,1),.4,1,'edtb'); F.ret(a0,a1,b0,b1,LE,(1,1,1),ls,d+.012,.1,uv=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
def terreo(F,chao,y1,rn,st,unid,atlas):
    """unid: lista de (a0, a1, tipo, letreiro|None). chao(a) = altura da calçada naquele ponto da fachada"""
    m,c=st['m0'],st['c0']; es=ESC[m]; L=F.L; su=st['suj']
    F.ret(0,L,min(chao(0),chao(L))-.4,y1,m,c,(2,3),0,.5,es)
    x=0
    for a0,a1,tp,lt in unid:
        g=min(chao(a0),chao(a1)); gt=max(chao(a0),chao(a1)); o0,o1=a0+.22,a1-.22; top=min(y1-.95,gt+3.05) if lt is not None else min(y1-.5,gt+2.9); w=o1-o0; b=gt if tp!='garagem' else g
        F.ret(x,o0,g-.5,y1,m,c,(0,1),0,(.9,.9,.4,.4),es); F.ret(o0,o1,top,y1,m,c,(0,1),0,(.4,.4,.5,.5),es); F.ret(o0,o1,g-.5,b,m,tom(c,.7),(0,1),0,.9,es); x=o1
        pr={'bar':.35,'vitrine':.3,'enrolar':.22,'garagem':.5,'portaria':1.1,'vao':.6,'cinema':1.6}[tp]
        F.q([(o0,b,0),(o0,b,-pr),(o0,top,-pr),(o0,top,0)],pr,top-b,m,tom(c,.8),(0,1),.6,es); F.q([(o1,b,-pr),(o1,b,0),(o1,top,0),(o1,top,-pr)],pr,top-b,m,tom(c,.8),(0,1),.6,es)
        F.q([(o0,top,-pr),(o1,top,-pr),(o1,top,0),(o0,top,0)],w,pr,CO,(.5,.49,.46),(0,1),.6); F.q([(o0,b,0),(o1,b,0),(o1,b,-pr),(o0,b,-pr)],w,pr,CAM['piso'],(.8,.78,.74),(0,1),.6)
        e=rn.random()*50
        if tp in('enrolar','garagem'):
            cr=rn.choice([(.50,.51,.52),(.42,.44,.46),(.30,.34,.38),(.55,.52,.45),(.28,.36,.30),(.45,.22,.18)]); n=max(1,round(w/3.4)) if tp=='enrolar' else 1
            for i in range(n):
                u0,u1=o0+w*i/n+.05,o0+w*(i+1)/n-.05; F.ret(u0,u1,b,top,EN,cr,(0,1),-pr,(.9,.9,.4,.4)); F.ret(u0,u1,b,top,EN,cr,(2,3),.03,(.9,.9,.4,.4)); F.caixa(u0,u1,b,b+.1,-pr,-pr+.05,ME,tom(cr,.6),(0,),.8); st['pixo'].append((F,u0,u1,b,top,-pr+.03))
                for z in (u0-.05,u1-.02): F.caixa(z,z+.07,b,top,-pr,-pr+.07,ME,FERRO,(0,1),.7,1,'fed')
        elif tp in('bar','vitrine','vao','cinema','portaria'):
            K=VI if tp!='vao' else VA; tipo={'bar':0,'vitrine':1,'cinema':2,'portaria':3,'vao':0}[tp]
            uv=[(e,tipo*10),(e+w/4.2,tipo*10),(e+w/4.2,tipo*10+1),(e,tipo*10+1)]
            F.ret(o0,o1,b,top,K,(.62,.68,.68) if K==VI else (.05,.05,.05),(0,1),-pr,rn.random(),uv=uv); F.ret(o0,o1,b,top,K,(.62,.68,.68) if K==VI else (.05,.05,.05),(2,3),.03,.5,uv=uv)
            if tp!='vao' and tp!='bar':
                n=max(2,round(w/1.4)); cx=st['cx']
                for i in range(n+1): z=o0+w*i/n; F.caixa(z-.03,z+.03,b,top,-pr,-pr+.07,ME,cx,(0,1),.2,1,'fed')
                for z in (b+.03,b+2.12,top-.06): F.caixa(o0,o1,z-.03,z+.03,-pr,-pr+.06,ME,cx,(0,),.2,1,'ftb')
            if tp=='bar':
                F.caixa(o0,o1,top-.32,top,-pr+.02,-pr+.3,EN,(.5,.5,.5),(0,1),.6,1,'fb')
                for i in range(int(w/1.7)):       # mesa e cadeira de lata na calçada
                    z=o0+.8+i*1.7; gg=chao(z); cr=(.72,.12,.08) if st['id']%2 else (.80,.62,.10)
                    F.caixa(z-.33,z+.33,gg+.70,gg+.73,.35,1.0,CH,cr,(0,1),.3); [F.caixa(z+k-.015,z+k+.015,gg,gg+.7,.5+j,.53+j,ME,ALUM,(0,),.3) for k in(-.28,.28) for j in(0,.38)]
                    for k in (-.62,.62): F.caixa(z+k-.2,z+k+.2,gg+.43,gg+.45,.45,.85,CH,cr,(0,1),.3); F.caixa(z+k*1.28-.015,z+k*1.28+.015,gg+.45,gg+.85,.45,.85,CH,cr,(0,1),.3); [F.caixa(z+k+q-.012,z+k+q+.012,gg,gg+.43,.47+j,.49+j,ME,ALUM,(0,),.3) for q in(-.17,.17) for j in(0,.34)]
        if lt is not None:
            hl=min(1.0,y1-top-.12); wl=min(w,hl*4.6*1.25); ac=(o0+o1)/2; letreiro(F,ac-wl/2,ac+wl/2,top+.08,top+.08+hl,.16,lt,atlas)
            if rn.random()<.5 and tp!='enrolar':
                cr=rn.choice([(.55,.10,.08),(.08,.25,.16),(.09,.15,.32),(.62,.48,.12),(.13,.13,.14)]); y=top+.02; z0,z1=o0-.05,o1+.05; n=max(2,int((z1-z0)/.45))
                for i in range(n):
                    u0,u1=z0+(z1-z0)*i/n,z0+(z1-z0)*(i+1)/n; k=cr if i%2 else tom(cr,1.0) if st['id']%3 else (.72,.70,.64)
                    F.q([(u0,y-.55,1.15),(u1,y-.55,1.15),(u1,y,.17),(u0,y,.17)],u1-u0,1.1,LO,k,(0,1,2),.4); F.q([(u1,y-.555,1.15),(u0,y-.555,1.15),(u0,y-.005,.17),(u1,y-.005,.17)],u1-u0,1.1,LO,tom(k,.6),(0,1),.4); F.q([(u0,y-.75,1.15),(u1,y-.75,1.15),(u1,y-.55,1.15),(u0,y-.55,1.15)],u1-u0,.2,LO,k,(0,1),.5)
        if tp=='portaria':
            ac=(o0+o1)/2; F.caixa(ac-w*.55,ac+w*.55,top+.05,top+.2,0,1.3,CO,(.62,.61,.58),(0,1,2),.6,3); F.caixa(o1+.03,o1+.15,b+1.25,b+1.55,0,.05,ME,(.3,.3,.31),(0,),.2)
    F.ret(x,L,min(chao(x),chao(L))-.5,y1,m,c,(0,1),0,(.9,.9,.4,.4),es)
    # quadro de luz, cano e luminária de parede
    for _ in range(1+int(L>9)):
        z=rn.uniform(.05,.2) if rn.random()<.5 else L-.2; F.caixa(z-.03,z+.03,chao(z)-.1,y1,0,.055,ME,(.45,.45,.44),(0,),.7,1,'fed')
