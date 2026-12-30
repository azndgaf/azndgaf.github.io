# Terceira leva de boom bap: em cima do que o Victor aprovou (frase curta que anda, instrumento de verdade, bateria na frente).
from boombap import *
from secas import salva2
PESO.update({'hat':1.,'caixa':1.,'caixa2':1.,'808':1.,'kick':1.,'baixo':1.})
FL=Inst('Woodwinds/Flute/expvib','rr1|_v|_1','flauta'); FLS=Inst('Woodwinds/Flute/stac','rr1|_1','flautas'); CLA=Inst('Woodwinds/Clarinet/susLong','v3_rr1','clar'); CLS=Inst('Woodwinds/Clarinet/stac','v3_rr1','clars')
def nome(m): return ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'][m%12]+str(m//12-1)
def ac(v,I,ns,q,d,g=.6,hum=.008):
    for i,n in enumerate(ns): v.poe(I(N(n),d*v.b,.9),q+i*.006,g,hum)
def fr(v,I,ev,g=.7,ve=1.,hum=.01,solta=.12):
    for q,n,d in ev: v.poe(I(N(n),d*v.b,ve,solta),q,g,hum)
def bx(M,v,ev,a,b,comp,g=.66,corte=750): # baixo escrito no tom em que se tocou; acompanha a rotacao do disco
    o=[]
    for q,n,d in ev:
        m=N(n)+v.st
        while m<28: m+=12
        o.append((q,nome(int(m)),d))
    linha(M,o,a,b,comp,g,corte)
_t=None
def pandeirola(M,a,b,g=.15):
    global _t
    _t=_t or [fim(sp12(nrm(le(p))[:int(.16*SR)],26040,12),20) for p in sorted(glob.glob(A_+'vd/Samples/perc/close/tambourine/*'))[:3]]
    for c in range(a,b):
        for q in(.5,1.5,2.5,3.5): M.poe('hat',_t[c%len(_t)],c*4+q,g,-.2,.004)
BT=['kick','caixa','hat']
def domino(): # primo do Fregues Bebado: piano que tropeca, clarinete que responde
    B=50; M=Mesa(94,B,.24); k=Kit(-1.5,-1.5,.21,2.8); v=Vinil90(94,8,1)
    for q,n,d in((0,'G3',.35),(.48,'A#3',.25),(.98,'D4',.3),(1.55,'C#4',.2),(1.8,'C4',.45),(2.6,'A#3',.25),(3.05,'G3',.5),(4.03,'D#3',.35),(4.5,'G3',.25),(4.97,'C4',.35),(5.55,'A#3',.2),(5.8,'A3',.5),(6.6,'F#3',.3),(7.1,'D3',.5)):
        v.poe(PIANO(N(n)+12,d*v.b*1.3,1.),q,.95,.012); v.poe(PIANO(N(n),d*v.b*1.2,.8),q,.6,.012)
    ac(v,PIANO,('G2','D3'),0,.8,.6); ac(v,PIANO,('C2','G2'),4.03,.8,.6); ac(v,PIANO,('D2','A2'),6.05,.8,.6)
    fr(v,CLS,((2.3,'D4',.25),(3.5,'A#3',.25),(3.75,'A3',.25),(7.5,'F#4',.3)),.42)
    v.prensa(4900,.14,.8,2.3,.0012)
    A=[(0,0,8)]; Bq=[(0,0,1),(1,0,1),(2,2,2),(4,4,1.5),(5.5,4,.5),(6,6,2)]; C=[(0,0,.5),(.5,0,.5),(1,.98,1),(2,2,2),(4,4,2),(6,2,1),(7,7,1)]
    poe_loop(M,v,0,10,[A]); poe_loop(M,v,10,18,[Bq,A]); poe_loop(M,v,18,32,[A,A,C]); poe_loop(M,v,32,40,[Bq,C]); poe_loop(M,v,40,B-2,[A])
    bx(M,v,((0,'G1',.6),(.75,'G1',.3),(1.5,'D2',.4),(2.5,'A#1',.4),(3,'G1',.6),(4,'C2',.6),(4.75,'C2',.3),(6,'D2',.6),(7,'D2',.3),(7.5,'F#1',.4)),2,B-2,2)
    P=[dict(b=(0,.75,2.5),f=(1.75,3.75),a=(3.5,)),dict(b=(0,1.5,2.25,2.75),f=(.75,))]; toca(M,k,2,B-2,P,41)
    pandeirola(M,10,18); pandeirola(M,32,40)
    for c in(10,32): risco(M,c*4-1,.16,c)
    return fecha90(M,'Dominó na Praça',((BT+['baixo'],9*4+3,10*4),(['disco'],24*4+2,25*4),(BT,31*4+2,32*4)),corte=10800)
def dente(): # flauta que sopra, celo curto por baixo
    B=48; M=Mesa(90,B,.27); k=Kit(-2.5,-2.5,.24,2.6); v=Vinil90(90,16,-1)
    for i,(r,a) in enumerate((('A2',('A3','C4','E4')),('A2',('A3','C4','E4')),('F2',('A3','C4','F4')),('E2',('G#3','B3','E4')))):
        for q in(0,1.5,2.5):
            ac(v,CELOS,a,i*4+q,.3,.55); v.poe(CELOS(N(r),.3,1.),i*4+q,.7)
        ac(v,PIANO,(r,),i*4,1.8,.45)
    fr(v,FL,((.5,'E5',.9),(1.5,'D5',.4),(2,'C5',.9),(3,'A4',.9),(4.5,'C5',.4),(5,'D5',.9),(6,'E5',1.7),(8.5,'F5',.9),(9.5,'E5',.4),(10,'C5',1.7),(12.5,'D5',.4),(13,'B4',.9),(14,'G#4',1.7)),.62,.95,.015,.16)
    v.prensa(5200,.2,1.2,1.9,.0006)
    Bq=[(0,0,1.5),(1.5,.5,.5),(2,2,2),(4,4,2),(6,6,1),(7,6,1),(8,8,1.5),(9.5,8.5,.5),(10,10,2),(12,12,2),(14,14,2)]
    poe_loop(M,v,0,12); poe_loop(M,v,12,20,[Bq]); poe_loop(M,v,20,32); poe_loop(M,v,32,40,[Bq]); poe_loop(M,v,40,B-2)
    bx(M,v,((0,'A1',1.2),(2.5,'A1',.4),(3,'C2',.7),(4,'A1',1.2),(6.5,'A1',.4),(7,'G1',.7),(8,'F1',1.2),(10.5,'F1',.4),(11,'C2',.7),(12,'E1',1.2),(14.5,'E2',.4),(15,'G#1',.7)),4,B-2,4)
    P=[dict(b=(0,1.5,2.5),a=(3.5,)),dict(b=(0,.75,2.5),f=(2.75,3.75)),dict(b=(0,1.5,2.5),h=(1.75,)),dict(b=(0,1.75,2.25,2.5),f=(3.75,))]; toca(M,k,4,B-2,P,43)
    for c in(12,32): risco(M,c*4-1,.14,c)
    return fecha90(M,'Dente de Ouro',((BT,19*4+2,20*4),(['disco'],27*4+2,28*4),(BT+['baixo'],39*4+3,40*4)))
def cafe(): # jazz de fim de noite: acordes cheios e trompete com surdina
    B=52; M=Mesa(92,B,.34); k=Kit(-1,-2,.21,2.2,False); v=Vinil90(92,16,-2)
    for a,t in((('C4','D#4','G4','A#4'),0),(('A3','D#4','F4','C5'),4),(('A#3','D4','F4','A4'),8),(('B3','D4','F4','G#4'),12)):
        for q in(0,1.75,2.5): ac(v,PIANO,a,t+q,.5,.5 if q else .6)
    fr(v,TPTM,((1,'G5',.6),(1.75,'F5',.4),(2.25,'D#5',1.4),(5,'F5',.4),(5.5,'D#5',.4),(6,'C5',1.7),(9,'D5',.6),(9.75,'F5',.4),(10.25,'A5',1.4),(12.5,'G#5',.4),(13,'F5',.4),(13.5,'D5',1.9)),.56,.9,.02)
    v.prensa(4700,.24,1.4,1.7,.0006)
    Bq=[(0,0,1.5),(1.5,1.75,.5),(2,2.25,2),(4,4,2),(6,6,2),(8,8,1.5),(9.5,8,.5),(10,10.25,2),(12,12,1.5),(13.5,13.5,2.5)]
    poe_loop(M,v,0,12); poe_loop(M,v,12,20,[Bq]); poe_loop(M,v,20,32); poe_loop(M,v,32,40,[Bq]); poe_loop(M,v,40,B-2)
    bx(M,v,((0,'C2',.9),(1,'D#2',.9),(2,'G2',.9),(3,'F#2',.9),(4,'F2',.9),(5,'A1',.9),(6,'C2',.9),(7,'A1',.9),(8,'A#1',.9),(9,'D2',.9),(10,'F2',.9),(11,'A#1',.9),(12,'G1',.9),(13,'B1',.9),(14,'D2',.9),(15,'B1',.9)),4,B-2,4,.60,900)
    P=[dict(b=(0,2.5),f=(1.75,2.75),a=(3.5,)),dict(b=(0,.75,2.25),f=(3.75,))]; toca(M,k,4,B-2,P,45,.95)
    return fecha90(M,'Café Requentado',((BT,11*4+2,12*4),(['disco'],26*4,27*4),(BT,39*4+2,40*4)))
def fio(): # a mais nervosa: celo em colcheia e golpe de metal
    B=54; M=Mesa(99,B,.18); k=Kit(-2,-1,.19,3.1); v=Vinil90(99,8,1)
    for q,n in((0,'D3'),(.5,'D3'),(.75,'F3'),(1.5,'D3'),(2,'G3'),(2.5,'F3'),(3,'D3'),(3.5,'C3'),(4,'A#2'),(4.5,'A#2'),(4.75,'D3'),(5.5,'A#2'),(6,'A2'),(6.5,'C#3'),(7,'E3'),(7.5,'G3')): v.poe(CELOS(N(n),.28,1.),q,.85); v.poe(CELOS(N(n)+12,.25,.9),q,.55); v.poe(VTREM(N(n)+24,.2*v.b,.5),q,.12)
    for q,ns in((1.5,('D3','A3','D4')),(3.5,('C3','G3','C4')),(6.5,('A2','E3','C#4'))):
        for n in ns: v.poe(TBN(N(n),.28,1.),q,.55)
        v.poe(TPT(N(ns[2])+12,.22,.8),q,.32)
    v.prensa(5400,.12,.7,2.4,.0005)
    A=[(0,0,8)]; Bq=[(0,0,1),(1,0,.5),(1.5,1.5,.5),(2,2,2),(4,4,1),(5,4,.5),(5.5,1.5,.5),(6,6,2)]
    poe_loop(M,v,0,12,[A]); poe_loop(M,v,12,20,[Bq,A]); poe_loop(M,v,20,34,[A]); poe_loop(M,v,34,42,[Bq]); poe_loop(M,v,42,B-2,[A])
    bx(M,v,((0,'D2',.45),(.75,'F2',.3),(1.5,'D2',.4),(2.5,'F2',.4),(3.5,'C2',.4),(4,'A#1',.45),(4.75,'D2',.3),(5.5,'A#1',.4),(6,'A1',.45),(7,'E2',.4),(7.5,'G2',.35)),4,B-2,2,.66)
    P=[dict(b=(0,.75,1.5,2.5),f=(3.75,)),dict(b=(0,1.75,2.5,2.75),f=(.75,),a=(3.5,))]; toca(M,k,4,B-2,P,47,1.04)
    pandeirola(M,12,20,.13); pandeirola(M,34,42,.13)
    for c in(12,34): risco(M,c*4-1.5,.17,c)
    return fecha90(M,'Fio Desencapado',((BT,19*4+2,20*4),(['disco'],27*4,27*4+2),(BT+['baixo'],33*4+3,34*4)),corte=11800)
def guarda(): # harpa e clarinete grave, prima da Lata de Sardinha
    B=46; M=Mesa(87,B,.29); k=Kit(-3,-3,.25,2.5); v=Vinil90(87,16,-1)
    for i,a in enumerate((('E3','B3','D4','G4'),('C3','G3','B3','E4'),('A2','E3','G3','C4'),('B2','F#3','A3','D#4'))):
        for q,j in((0,0),(.5,1),(1,2),(1.5,3),(2.5,2),(3,3),(3.5,1)): v.poe(HARPA(N(a[j]),1.5*v.b,1.,.25),i*4+q,.9)
    fr(v,CLA,((1.5,'G4',.9),(2.5,'F#4',.4),(3,'E4',1.8),(6,'G4',.4),(6.5,'E4',1.2),(9.5,'C4',.9),(10.5,'E4',.4),(11,'G4',1.7),(13.5,'F#4',.9),(14.5,'D#4',1.4)),.48,.9,.015,.16)
    v.prensa(4700,.26,1.5,1.9,.0008)
    Bq=[(0,0,1),(1,0,1),(2,2.5,2),(4,4,1),(5,4,1),(6,6,2),(8,8,2),(10,9.5,2),(12,12,1),(13,12,1),(14,14,2)]
    poe_loop(M,v,0,12); poe_loop(M,v,12,20,[Bq]); poe_loop(M,v,20,28); poe_loop(M,v,28,36,[Bq]); poe_loop(M,v,36,B-2)
    bx(M,v,((0,'E1',1.2),(1.75,'E1',.4),(2.5,'G1',.5),(4,'C2',1.2),(5.75,'C2',.4),(6.5,'B1',.5),(8,'A1',1.2),(9.75,'A1',.4),(10.5,'C2',.5),(12,'B1',1.2),(13.75,'B1',.4),(14.5,'D#2',.5),(15.5,'F#1',.4)),4,B-2,4)
    P=[dict(b=(0,1.75,2.5),f=(3.75,)),dict(b=(0,.75,2.5),a=(3.5,),f=(2.75,))]; toca(M,k,4,B-2,P,49)
    return fecha90(M,'Guarda-chuva Virado',((BT,19*4+2.5,20*4),(['disco','baixo'],23*4+2,24*4),(['kick'],35*4,36*4)))
def cobrador(): # lenta e pesada: orgao, piano oitavado
    B=44; M=Mesa(83,B,.30); k=Kit(-3.5,-3.5,.28,3.0); v=Vinil90(83,16,-2)
    for i,a in enumerate((('G3','A#3','D4'),('D#3','G3','A#3'),('C3','D#3','G3'),('D3','F#3','C4'))): ac(v,ORG,[nome(N(n)+12) for n in a],i*4,3.8,.36); ac(v,PIANO,(nome(N(a[0])-12),),i*4,2.,.6)
    ev=((0,'D5',.7),(.75,'C5',.3),(1.25,'A#4',.7),(2.5,'G4',1.),(4,'G4',.4),(4.5,'A#4',.4),(5,'D#5',.9),(6.5,'D5',.9),(8,'C5',.7),(8.75,'A#4',.3),(9.25,'G4',.7),(10.5,'D#4',1.),(12,'F#4',.4),(12.5,'A4',.4),(13,'D5',.9),(14.5,'C5',.9))
    fr(v,PIANO,ev,.85); fr(v,PIANO,[(q,nome(N(n)-12),d) for q,n,d in ev],.45)
    v.prensa(4500,.2,1.3,2.2,.0008)
    Bq=[(0,0,1.25),(1.25,0,1.25),(2.5,2.5,1.5),(4,4,2.5),(6.5,6.5,1.5),(8,8,1.25),(9.25,8,1.25),(10.5,10.5,1.5),(12,12,2.5),(14.5,14.5,1.5)]
    poe_loop(M,v,0,8); poe_loop(M,v,8,20); poe_loop(M,v,20,28,[Bq]); poe_loop(M,v,28,36); poe_loop(M,v,36,B-2,[Bq])
    bx(M,v,((0,'G1',1.3),(1.75,'G1',.4),(2.5,'A#1',.7),(4,'D#1',1.3),(5.75,'D#2',.4),(6.5,'D2',.7),(8,'C2',1.3),(9.75,'C2',.4),(10.5,'G1',.7),(12,'D2',1.3),(13.75,'D2',.4),(14.5,'F#1',.9)),4,B-2,4,.68)
    P=[dict(b=(0,1.75,2.5),a=(3.5,)),dict(b=(0,.75,2.5,3.25),f=(2.75,)),dict(b=(0,1.75,2.5),f=(3.75,)),dict(b=(0,2.25,2.5),h=(1.75,3.75))]; toca(M,k,4,B-2,P,51,1.03)
    for c in(20,): risco(M,c*4-1,.15,c)
    return fecha90(M,'Cobrador Dormindo',((BT,19*4+2,20*4),(['disco'],25*4,26*4),(BT+['baixo'],35*4+3,36*4)))
def retrato(): # a mais quente: violino segurando, piano de bairro
    B=48; M=Mesa(91,B,.31); k=Kit(-1.5,-2.5,.23,2.4); v=Vinil90(91,16,2)
    for i,(r,a) in enumerate((('C#2',('E4','G#4','B4')),('F#2',('E4','A4','C#5')),('B1',('D#4','F#4','A4')),('E2',('D#4','G#4','B4')))):
        ac(v,PIANO,a,i*4,.9,.55); ac(v,PIANO,a,i*4+1.5,.4,.45); ac(v,PIANO,a,i*4+2.75,.9,.5); v.poe(PIANO(N(r)+12,1.4*v.b,1.),i*4,.6)
        for n in a[:2]: v.poe(VSUS(N(n)+12,3.8*v.b,.6,.3),i*4,.20)
    fr(v,VSOLO,((2,'G#5',.9),(3,'B5',.9),(4,'A5',1.8),(6.5,'G#5',.4),(7,'E5',.9),(8,'F#5',1.8),(10.5,'E5',.4),(11,'D#5',.9),(12,'G#5',2.8)),.34,.8,.015,.18)
    v.prensa(5000,.24,1.5,1.8,.0009)
    Bq=[(0,0,1.5),(1.5,2.75,1.25),(2.75,2.75,1.25),(4,4,1.5),(5.5,6.75,1.25),(6.75,6.75,1.25),(8,8,2),(10,8,2),(12,12,4)]
    poe_loop(M,v,0,12); poe_loop(M,v,12,20,[Bq]); poe_loop(M,v,20,32); poe_loop(M,v,32,40,[Bq]); poe_loop(M,v,40,B-2)
    bx(M,v,((0,'C#2',1.2),(1.75,'C#2',.4),(2.75,'G#1',.6),(4,'F#1',1.2),(5.75,'F#1',.4),(6.75,'A1',.6),(8,'B1',1.2),(9.75,'B1',.4),(10.75,'F#1',.6),(12,'E1',1.2),(13.75,'E1',.4),(14.75,'G#1',.6),(15.5,'B1',.35)),4,B-2,4)
    P=[dict(b=(0,1.75,2.75),f=(2.25,)),dict(b=(0,.75,1.75,2.75),a=(3.5,))]; toca(M,k,4,B-2,P,53)
    return fecha90(M,'Retrato 3x4',((BT,11*4+2,12*4),(['disco'],27*4+2,28*4),(BT,39*4+2,40*4)))
def feira(): # trombone gordo, pandeirola, tudo empurrando
    B=54; M=Mesa(97,B,.25); k=Kit(-1,-1.5,.2,2.9); v=Vinil90(97,8,-1)
    for q,n,d in((0,'F2',.5),(.75,'F2',.25),(1.5,'G#2',.35),(2.05,'A#2',.4),(3.0,'B2',.2),(3.25,'A#2',.45),(4,'F2',.5),(4.75,'F2',.25),(5.5,'D#3',.35),(6.05,'C3',.4),(7,'G#2',.3),(7.5,'A#2',.35)): v.poe(TBN(N(n)+12,d*v.b,1.),q,.8); v.poe(TBN(N(n)+19,d*v.b,.7),q,.35)
    for q,ns in((1,('F4','G#4','C5')),(2.75,('F4','A#4','D5')),(5,('F4','G#4','C5')),(6.75,('D#4','G4','C5'))): ac(v,PIANO,ns,q,.35,.5)
    fr(v,FLS,((3.5,'C6',.2),(3.75,'G#5',.2),(7.75,'F5',.2)),.34)
    v.prensa(5000,.12,.7,2.4,.0010)
    A=[(0,0,8)]; Bq=[(0,0,1),(1,1,1),(2,2.05,2),(4,4,1),(5,1,1),(6,6.05,2)]; C=[(0,0,.5),(.5,0,.5),(1,1,1),(2,2,2),(4,4,4)]
    poe_loop(M,v,0,8,[A]); poe_loop(M,v,8,18,[A,C]); poe_loop(M,v,18,26,[Bq]); poe_loop(M,v,26,36,[A,C]); poe_loop(M,v,36,44,[Bq]); poe_loop(M,v,44,B-2,[A])
    bx(M,v,((0,'F1',.6),(.75,'F1',.3),(1.5,'G#1',.35),(2,'A#1',.7),(3.25,'A#1',.4),(4,'F1',.6),(4.75,'F1',.3),(5.5,'D#2',.35),(6,'C2',.7),(7,'G#1',.35),(7.5,'A#1',.35)),2,B-2,2,.64)
    P=[dict(b=(0,.75,2),f=(1.75,2.75),a=(3.5,)),dict(b=(0,.75,1.5,2.25),f=(3.75,))]; toca(M,k,2,B-2,P,55,1.02)
    pandeirola(M,18,26); pandeirola(M,36,44)
    for c in(18,36): risco(M,c*4-1,.16,c)
    return fecha90(M,'Fim de Feira',((BT+['baixo'],17*4+3,18*4),(['disco'],30*4+2,31*4),(BT,35*4+2,36*4)),corte=11000)
B2=dict(domino=domino,dente=dente,cafe=cafe,fio=fio,guarda=guarda,cobrador=cobrador,retrato=retrato,feira=feira)
if __name__=='__main__':
    os.makedirs('boom2',exist_ok=True)
    for n in(sys.argv[1:] or B2):
        x,alvo,br,gr,tit=B2[n](); x=x/np.abs(x).max()*.9; y,l=mestre(x,alvo,br,gr,1); e=np.sqrt(np.convolve((y**2).mean(1),np.ones(2205)/2205,'same')); f=np.nonzero(e>.03)[0][-1]; y=y[:f+int(.9*SR)]; salva2('boom2/'+n,y,tit); print(n,tit,'%.0fs'%(len(y)/SR),'LUFS %.1f'%l,flush=True)
