# Segunda leva de phonk: as quatro primeiras passaram. Dois jeitos: fita de Memphis (cadeira de balanco) e arrancada (bumbo em todo tempo).
from secas import *
import disco
from boombap2 import FL,CLA
from disco import PIANO,ORG,CELOS,VTREM,sp12,nrm
PESO.update({'hat':2.3,'caixa':1.75,'caixa2':1.7,'808':.62,'kick':1.15})
frig=(0,1,3,5,7,8,10,12); dom=(0,1,4,5,7,8,10,12); menor=(0,2,3,5,7,8,10,12)
def cow(M,raiz,esc,frase,a,b,g=.38,dr=2.4,d=.26,oit=0,canal='v',p=0):
    e=[N(raiz)+i+oit for i in esc]
    for c in range(a,b):
        for q,i in frase[c%len(frase)]: M.poe(canal,cowbell(e[i] if i>=0 else e[0]-2,d,dr),c*4+q,g*(1 if q%1==0 else .82),p,.0012)
def arranca(M,secoes,raiz,pb,g=.42,sn=215,seed=5,alt=.15,k={}):
    for a,bb in secoes:
        for c in range(a,bb):
            for q,s in pb[(c-a)%len(pb)]: M.poe('808',baixo_serra(raiz+s,.24*M.b if q%1 else .42*M.b,k.get('serra',4.5)),c*4+q,g)
            for q in(.5,1.5,2.5,3.5): M.poe('hat',aberto(.12),c*4+q,alt)
        bumbo(M,a,bb,[[0,1,2,3]],.95,f0=230,f1=52,d=.22,dr=k.get('dr',4.5),cl=.8); caixa(M,a,bb,snare(sn,1.3,.15),(1,3),.40); caixa(M,a,bb,clap(.18),(1,3),.40,'caixa2'); chimbal(M,a,bb,.25,(),.12,seed,1.7)
D=['808','kick','hat','caixa','caixa2']
def retrovisor(): # Memphis de fita: cowbell e piano velho, coro nenhum
    B=64; M=Mesa(132,B,.14)
    A=[(0,0),(.75,2),(1.5,3),(2,2),(2.75,0),(3.5,1)]; C=[(0,4),(.75,3),(1.5,2),(2,3),(2.75,2),(3.25,1),(3.5,0)]
    cow(M,'A4',menor,[A,A,A,C],0,B-2,.40,2.2,.3); 
    for c in range(20,34): 
        for q,i in[A,A,A,C][c%4]: M.poe('v2',cowbell(N('A5')+menor[i],.18,1.7),c*4+q,.09,.4)
    for c in range(4,B-2):
        r=('A2','A2','F2','E2')[c%4]
        for q in(0,1.5,2.75): M.poe('p',piano(N(r),.7),c*4+q,.44); M.poe('p',piano(N(r)+12,.6),c*4+q,.26)
        if c%4==3: M.poe('p',piano(N('G#3'),.7),c*4+2.75,.24)
    p=[[(0,0,1.3),(1.5,0,.6),(2.75,0,1.1)],[(0,0,1.3),(1.5,0,.9),(2.75,3,1.1)],[(0,-4,1.3),(1.5,-4,.6),(2.75,-4,1.1)],[(0,-5,1.3),(1.5,-5,.6),(2.75,-5,.6),(3.5,-1,.45)]]; k=[[0,1.5,2.75],[0,1.5,2.75],[0,1.5,2.75],[0,.75,1.5,2.75,3.5]]
    bate(M,((4,34),(38,B-2)),p,k,N('A1'),3.8,snare(205,1.2,.17),((1.5,3),(3.5,3)),.25,61,.56,1.5,dict(d=.2,dr=2.8,cl=.6),.42,(),1.35)
    vira(M,3,clap(),.34); corta(M,['808','kick','hat'],19*4+2,20*4); corta(M,['v'],28*4,30*4); vira(M,37,clap(),.34); corta(M,['808','kick'],53*4+2,54*4)
    x=sala(eco(M.c['v']+M.c['v2'],.75*M.b,.3,.12),.09)+M.bombeia(sala(M.c['p'],.1),.3)+M.c['808']+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.1)+M.c['hat']; return fecha(M,x,-10,'Retrovisor Quebrado',9800,1.7,.0014,.026)
def giro(): # arrancada mais rapida
    B=80; M=Mesa(160,B); A=[(0,0),(.5,0),(1,2),(1.5,0),(2,3),(2.5,2),(3,1),(3.5,1)]; E_=[(0,0),(.5,0),(1,2),(1.5,0),(2,4),(2.5,3),(3,2),(3.5,1)]; C=[(0,5),(.5,4),(1,5),(1.5,4),(2,3),(2.5,2),(3,1),(3.5,0)]
    F=[A,E_,A,C]; cow(M,'C#4',dom,F,0,38,.36,4.6,.24); cow(M,'C#4',dom,F,42,B-2,.36,4.6,.24); cow(M,'C#5',dom,F,24,38,.13,3.2,.17,0,'v2',.45); cow(M,'C#5',dom,F,58,B-2,.13,3.2,.17,0,'v2',-.45)
    r=N('C#2'); pb=[[(q,0) for q in(.5,.75,1.5,1.75,2.5,3.5)],[(q,0) for q in(.5,.75,1.5,2.5,2.75,3.5)],[(q,1) for q in(.5,.75,1.5,1.75,2.5,3.5)],[(.5,-2),(.75,-2),(1.5,-2),(2.5,1),(3.5,1)]]
    arranca(M,((8,40),(44,B-2)),r,pb,.42,220,7)
    for c in range(40,44):
        for q,i in F[c%4]: M.poe('v2',cowbell(N('C#4')+dom[i],.45,1.3),c*4+q,.24)
    vira(M,7,snare(220,1.3,.12),.4,16); vira(M,43,snare(220,1.3,.12),.4,16); corta(M,D,23*4+2,24*4); corta(M,D,57*4+3,58*4); corta(M,['v'],32*4,33*4)
    x=M.bombeia(sala(M.c['v']+M.c['v2'],.06),.5,.07)+M.bombeia(M.c['808'],.9,.07)+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.06)+M.c['hat']; return fecha(M,sat(x,1.6),-10,'Giro Falso',15500,1.6,.0001,.0)
def cinzeiro(): # Memphis lento, orgao de verdade e estocada
    B=60; M=Mesa(126,B,.18); A=[(0,0),(.5,0),(1.25,1),(2,0),(2.75,3),(3.5,2)]; C=[(0,0),(.5,0),(1.25,1),(2,4),(2.75,3),(3.25,2),(3.5,1)]
    cow(M,'E4',frig,[A,C],4,B-2,.38,2.1,.32)
    for c in range(0,B-2,2):
        for j,a in enumerate((('E3','B3','G4'),('F3','C4','A4'))):
            for n in a: M.poe('o',ORG(N(n),3.8*M.b,.8,.12),(c+j)*4,.34)
    for c in range(18,B-2,2): M.poe('st',estocada([N('E3'),N('G3'),N('B3')],.35,2600),c*4+7,.34); M.poe('st',estocada([N('F3'),N('A3'),N('C4')],.35,2600),c*4+7.5,.34)
    p=[[(0,0,1.6),(1.75,0,.6),(2.5,0,1.2)],[(0,1,1.6),(1.75,1,.6),(2.5,1,.6),(3.25,-2,.6)]]; k=[[0,1.75,2.5],[0,.75,1.75,2.5,3.25]]
    bate(M,((4,32),(36,B-2)),p,k,N('E1')+12,4.4,snare(190,1.3,.2),((3.5,4),(1.5,3)),.5,63,.56,1.1,dict(d=.22,dr=3,cl=.55),.44,(),1.3)
    vira(M,3,clap(),.34); corta(M,['808','kick','hat'],17*4+2,18*4); corta(M,['o'],24*4,26*4); vira(M,35,clap(),.34); corta(M,['808','kick'],49*4+2,50*4)
    x=sala(M.c['v'],.08)+M.bombeia(sala(M.c['o'],.1),.35)+sala(M.c['st'],.1)+M.c['808']+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.1)+M.c['hat']; return fecha(M,x,-10,'Cinzeiro Cheio',9600,1.7,.0015,.028)
def pisca(): # arrancada com celo de verdade por baixo do cowbell
    B=76; M=Mesa(154,B); A=[(0,0),(.75,0),(1.5,1),(2,2),(2.75,1),(3.5,0)]; C=[(0,4),(.75,4),(1.5,3),(2,2),(2.75,1),(3.5,1)]; F=[A,A,C,A]
    cow(M,'F#4',frig,F,0,B-2,.36,3.8,.26); cow(M,'F#5',frig,F,24,40,.12,2.8,.18,0,'v2',.4); cow(M,'F#5',frig,F,56,B-2,.12,2.8,.18,0,'v2',-.4)
    for c in range(8,B-2):
        r=N('F#2')+(0,0,-2,1)[c%4]
        for k in range(8): M.poe('c',CELOS(r+12,.16,1.),c*4+k*.5,.30 if k%2==0 else .22,-.25); M.poe('c',CELOS(r+19 if k%4==0 else r+12,.16,.9),c*4+k*.5,.16,.25)
    pb=[[(q,s) for q in(.5,1.5,2.5,2.75,3.5)] for s in(0,0,-2,1)]
    arranca(M,((8,40),(44,B-2)),N('F#1')+12,pb,.40,210,9)
    vira(M,7,snare(210,1.3,.12),.4,16); vira(M,43,snare(210,1.3,.12),.4,16); corta(M,D+['c'],23*4+3,24*4); corta(M,D,55*4+2,56*4)
    x=M.bombeia(sala(M.c['v']+M.c['v2'],.06),.5,.07)+M.bombeia(sala(M.c['c'],.08),.6,.08)+M.bombeia(M.c['808'],.9,.07)+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.06)+M.c['hat']; return fecha(M,sat(x,1.4),-10,'Pisca-alerta',15500,1.55,.0002,.0)
def posto(): # para dirigir de madrugada: mais reta, cowbell que conversa
    B=68; M=Mesa(138,B); A=[(0,0),(.5,2),(1,3),(1.75,2),(2.5,0)]; R_=[(3,4),(3.25,4),(3.5,3)]; C=[(0,5),(.5,4),(1,3),(1.75,2),(2.5,1),(3.25,0)]
    cow(M,'D4',menor,[A,A,A,C],0,B-2,.38,2.8,.3,0,'v',-.15); cow(M,'D5',menor,[R_,R_,R_,[]],8,B-2,.22,2.4,.2,0,'v2',.45)
    for c in range(4,B-2):
        a=(('D3','F3','A3'),('D3','F3','A3'),('A#2','D3','F3'),('C3','E3','G3'))[c%4]
        for q in(.5,1.5,2.5,3.5): 
            for n in a: M.poe('p',piano(N(n),.35),c*4+q,.13,.1)
    pb=[[(q,s) for q in(.5,.75,1.5,2.5,2.75,3.5)] for s in(0,0,-4,-2)]
    arranca(M,((4,34),(38,B-2)),N('D2'),pb,.40,200,11,.13,dict(serra=3.2,dr=3.4))
    vira(M,3,snare(200,1.2,.12),.36,8); vira(M,37,snare(200,1.2,.12),.36,8); corta(M,D,19*4+2,20*4); corta(M,['v'],27*4,28*4); corta(M,D,51*4+2,52*4)
    x=M.bombeia(sala(eco(M.c['v']+M.c['v2'],.75*M.b,.3,.10),.08),.45,.08)+M.bombeia(sala(M.c['p'],.1),.5)+M.bombeia(M.c['808'],.85,.08)+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.08)+M.c['hat']; return fecha(M,x,-10,'Posto 24 Horas',14000,1.55,.0006,.008)
def radar(): # a mais escura: violino tremendo, cowbell grave
    B=62; M=Mesa(134,B,.10); A=[(0,0),(.5,1),(1,0),(1.75,4),(2.5,3),(3.25,1)]; C=[(0,0),(.5,1),(1,0),(1.75,5),(2.5,4),(3,3),(3.5,1)]
    cow(M,'G#3',frig,[A,A,C,A],0,B-2,.42,3.,.34); cow(M,'G#4',frig,[A,A,C,A],18,32,.14,2.2,.2,0,'v2',.4); cow(M,'G#4',frig,[A,A,C,A],46,B-2,.14,2.2,.2,0,'v2',-.4)
    for c in range(0,B-2,2): 
        for n,q in((('G#4',0),('A4',4)) if c%4==0 else (('E5',0),('D#5',4))): M.poe('s',VTREM(N(n),3.9*M.b,.8),c*4+q,.20,.2)
    p=[[(0,0,.9),(1,0,.5),(1.75,0,.6),(2.5,0,1.3)],[(0,0,.9),(1.75,1,.6),(2.5,1,1.3)],[(0,-4,.9),(1,-4,.5),(1.75,-4,.6),(2.5,-4,1.3)],[(0,0,.9),(1.75,1,.6),(2.5,0,.6),(3.25,-2,.6)]]; k=[[0,1,1.75,2.5],[0,1.75,2.5],[0,1,1.75,2.5],[0,.75,1.75,2.5,3.25]]
    bate(M,((4,32),(36,B-2)),p,k,N('G#1'),5.,snare(196,1.3,.18),((1.5,3),(3.5,6)),.25,67,.54,1.4,dict(d=.2,dr=3.2,cl=.6),.42,(),1.3)
    vira(M,3,clap(),.34); corta(M,['808','kick','hat'],17*4+2,18*4); vira(M,35,clap(),.34); corta(M,['v'],26*4,28*4); corta(M,['808','kick'],45*4+2,46*4)
    x=sala(M.c['v']+M.c['v2'],.09)+M.bombeia(sala(M.c['s'],.14),.35)+M.c['808']+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.1)+M.c['hat']; return fecha(M,x,-10,'Radar Apagado',10200,1.7,.0012,.024)
P2=dict(retrovisor=retrovisor,giro=giro,cinzeiro=cinzeiro,pisca=pisca,posto=posto,radar=radar)
if __name__=='__main__':
    os.makedirs('phonk2',exist_ok=True); PESO.update({'hat':2.3,'caixa':1.75,'caixa2':1.7,'808':.62,'kick':1.15})
    for n in(sys.argv[1:] or P2):
        x,alvo,br,gr,tit=P2[n](); x=x/np.abs(x).max()*.9; y,l=mestre(x,-11,br,gr,2); e=np.sqrt(np.convolve((y**2).mean(1),np.ones(2205)/2205,'same')); f=np.nonzero(e>.03)[0][-1]; y=y[:f+int(.9*SR)]; salva2('phonk2/'+n,y,tit); print(n,tit,'%.0fs'%(len(y)/SR),'LUFS %.1f'%l,flush=True)
