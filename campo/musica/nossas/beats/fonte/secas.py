# Segunda leva: seca, suja, na cara. Sem coro, sem sino longo, reverb so de sala pequena.
import batidas as b
from batidas import *
from pedalboard import Distortion, Clipping
PESO.update({'hat':2.3,'caixa':1.75,'caixa2':1.7,'808':.62,'kick':1.15})
sala=lambda x,mix=.07,d=.35:reverb(x,d,mix,.7,seed=9)
def piano(m,d=.9,v=1.): # piano velho de filme de terror: martelo, tres cordas desafinadas, inarmonico
    t=T(d); f=hz(m); x=np.zeros(len(t))
    for c in(-.006,.0,.0075):
        for k in range(1,11):
            fk=f*(1+c)*k*np.sqrt(1+.0009*k*k)
            if fk<15000: x+=np.sin(2*np.pi*fk*t+k*c*90)*np.exp(-t*(2.2+k*1.1))/k**1.15
    x+=.35*filt(R.normal(0,1,len(t)),'band',[300,2800])*np.exp(-t*130); return fim(sat(x*.42*v,1.8),40)
def estocada(ms,d=.32,corte=3200): # metal de sintetizador, curto
    t=T(d); x=sum((((hz(m)*(1+c))*t+p)%1*2-1) for m in ms for c,p in((-.007,.1),(.0,.4),(.008,.8)))/len(ms)/3; e=np.exp(-t*7); return fim(sat(filt(x*e,'low',corte)*1.6,2.0),25)
def baixo_serra(m,d,dr=4.5): 
    t=T(d); f=hz(m)*(1+.5*np.exp(-t*60)); ph=np.cumsum(f)/SR; x=.55*((ph*1.004)%1*2-1)+.55*((ph*.996)%1*2-1)+.6*np.sin(2*np.pi*ph); x=filt(sat(x,dr),'low',1500); return fim(x*np.minimum(1,t/.003),18)
def lead(m,d,cor=.5): 
    t=T(d); f=hz(m)*(1+.004*np.sin(2*np.pi*5.4*t)*np.clip((t-.12)*6,0,1)); ph=np.cumsum(f)/SR; x=np.tanh(5*(np.sin(2*np.pi*ph)+cor*.4)); return fim(filt(x,'low',2300)*np.exp(-t*3.2)*np.minimum(1,t/.004)*.5,30)
def distorce(x,g=26): x=fx(x,HighpassFilter(95),Distortion(g),LowpassFilter(5200),LowpassFilter(6500),PeakFilter(420,-3,.8),PeakFilter(2300,3,.9),HighpassFilter(90)); return x*.16
def acorde_pesado(M,ms,beat,dur,g=.5,abafa=0):
    for lado in(-1,1):
        for m in ms: M.poe('gd',guitarra(m,dur*M.b,.95,abafa),beat+lado*.004,g,lado*.95,.004)
def bate(M,secoes,p,k,raiz,dr,cx=None,hats=((1.5,3),(3.5,4)),base=.5,seed=1,g8=.6,queda=1.,kk={},clap_g=.3,abertos=(2.5,),esc=1.6):
    for a,bb in secoes:
        grave(M,a,bb,p,raiz,dr,g8,queda); bumbo(M,a,bb,k,.62,**kk); caixa(M,a,bb,cx if cx is not None else snare(190,1.2,.2),(2,),.52); caixa(M,a,bb,clap(.2),(2,),clap_g,'caixa2'); chimbal(M,a,bb,base,hats,.17,seed,esc,abertos)
def varia(M,mel,seco,volta):
    corta(M,['hat'],2*4,6*4); corta(M,mel,seco*4,(seco+4)*4,.0); corta(M,['hat'],(seco+3)*4,(seco+4)*4); corta(M,['808','kick'],(volta)*4,(volta+1)*4); vira(M,seco+3,snare(200,1.2,.12),.34,8)
def fecha(M,x,alvo,tit,corte=15500,dr=1.35,wow=.0004,v=.012): x=sat(x*1.1,dr); x=fita(x,wow,.0001,corte,.0008,1.15)+vinil(M.n,v); return x,alvo,1.5,0,tit
def boca():
    B=66; M=Mesa(140,B,.12); raiz=N('G1'); e=[N('G4')+i for i in(0,1,3,5,7,8,10,12)]
    A=[(0,0),(.5,0),(1,3),(1.5,2),(2,1),(2.5,0),(3.25,1),(3.5,0)]; C=[(0,0),(.5,0),(1,4),(1.5,3),(2,2),(2.5,1),(3,1),(3.5,2)]
    for c in range(B-2):
        for q,i in (A if c%4!=3 else C): M.poe('v',cowbell(e[i],.26,2.4),c*4+q,.40 if q%1==0 else .32)
        if c>=4:
            for q,m in((0,'G2'),(.75,'G2'),(1.5,'G#2'),(2.5,'G2'),(3.25,'F2' if c%2 else 'G#2')): M.poe('p',piano(N(m),.55),c*4+q,.42,0); M.poe('p',piano(N(m)+12,.5),c*4+q,.22,0)
        if c>=18 and c%4==3: M.poe('st',estocada([N('G3'),N('A#3'),N('D4')],.3),c*4+3,.30); M.poe('st',estocada([N('G#3'),N('C4'),N('D#4')],.3),c*4+3.5,.30)
    p=[[(0,0,.9),(1,0,.45),(1.5,0,.9),(2.75,0,1.)],[(0,0,.9),(.75,0,.6),(1.75,1,.7),(2.75,0,.6),(3.5,-2,.5)]]; k=[[0,1,1.5,2.75],[0,.75,1.75,2.75,3.5]]
    bate(M,((2,32),(34,B-2)),p,k,raiz+12,4.2,snare(210,1.3,.16),((1.5,3),(3.5,3),(.5,3)),.25,3,.52,2.,dict(d=.2,dr=3,cl=.6),.42,(),1.35)
    corta(M,['808','kick','hat','p'],17*4+2,18*4); corta(M,['808','kick','hat'],49*4+3,50*4)
    varia(M,['v','st'],42,24)
    x=sala(M.c['v'],.06)+M.bombeia(sala(M.c['p'],.08),.35)+sala(M.c['st'],.1)+M.c['808']+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.09)+M.c['hat']; return fecha(M,x,-10,'Boca de Lobo',10500,1.7,.0012,.02)
def contramao():
    B=76; M=Mesa(156,B); e=[N('D4')+i for i in(0,1,3,5,6,7,8,10,12)]
    A=[(0,0),(.5,0),(.75,0),(1.5,1),(2,0),(2.5,3),(3,2),(3.5,1)]; C=[(0,5),(.5,5),(.75,5),(1.5,4),(2,3),(2.5,2),(3,1),(3.5,1)]
    for c in range(B-2):
        for q,i in(C if c%8 in(3,7) else A): M.poe('v',cowbell(e[i],.22,5.),c*4+q,.36); 
        for q,i in(C if c%8 in(3,7) else A):
            if c>=22: M.poe('v2',cowbell(e[i]+12,.16,3.5),c*4+q,.13,.5 if q%1 else -.5)
    for a,bb in((4,38),(40,B-2)):
        for c in range(a,bb):
            r=N('D2')+(1 if c%4==2 else -2 if c%4==3 else 0)
            for q in(.5,.75,1.5,2.5,2.75,3.5): M.poe('808',baixo_serra(r,.24*M.b if q%1 else .42*M.b),c*4+q,.42)
        bumbo(M,a,bb,[[0,1,2,3]],.95,f0=230,f1=52,d=.22,dr=5,cl=.8); caixa(M,a,bb,snare(215,1.3,.15),(1,3),.40); caixa(M,a,bb,clap(.18),(1,3),.40,'caixa2'); chimbal(M,a,bb,.25,(),.12,5,1.7)
        for c in range(a,bb):
            for q in(.5,1.5,2.5,3.5): M.poe('hat',aberto(.12),c*4+q,.15)
    for c in(4,40): vira(M,c-1,snare(215,1.3,.12),.4,16)
    corta(M,['808','kick','hat','caixa','caixa2'],21*4+2,22*4); corta(M,['808','kick','hat','caixa','caixa2'],57*4+3,58*4)
    varia(M,['v','v2'],46,30)
    x=M.bombeia(sala(M.c['v']+M.c['v2'],.05),.5,.07)+M.bombeia(M.c['808'],.9,.07)+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.06)+M.c['hat']; return fecha(M,sat(x,1.6),-10,'Contramão',16000,1.6,.0001,.0)
def cadeado():
    B=66; M=Mesa(146,B); raiz=N('E1')+12
    A=[('E2',0),('E2',.5),('G2',1),('F2',1.5),('E2',2),('A#2',2.75),('A2',3.25)]; C=[('E2',0),('E2',.5),('G2',1),('F2',1.5),('E2',2),('D#3',2.75),('D3',3.25)]
    for c in range(B-2):
        for n,q in(C if c%4==3 else A):
            M.poe('g',guitarra(N(n)+12,.5*M.b,.9,5.),c*4+q,.62,-.35,.003); M.poe('g',guitarra(N(n)+12,.5*M.b,.9,5.),c*4+q,.62,.35,.003)
            if c>=18: M.poe('l',cowbell(N(n)+36,.12,1.3),c*4+q,.06)
    p=[[(0,0,1.4),(1.5,0,.45),(2,0,.7),(2.75,6,.45),(3.25,5,.7)],[(0,0,1.4),(1.5,1,.9),(2.75,0,1.2,(.4,12,.2))],[(0,0,1.4),(1.5,0,.45),(2,0,.7),(2.75,6,.45),(3.25,5,.7)],[(0,0,.9),(1,3,.45),(1.5,1,.45),(2.75,-1,.45),(3.25,-2,.7)]]; k=[[0,1.5,2.75],[0,1.5,2.75,3.5],[0,1.5,2.75],[0,1,1.5,2.75,3.25]]
    bate(M,((2,32),(34,B-2)),p,k,raiz,9.,snare(172,1.3,.2),((1.5,4),(3.5,6),(.5,3)),.5,7,.60,.9,dict(d=.18,dr=3.2,cl=.7),.34)
    corta(M,['808','kick','hat'],17*4+2.5,18*4); corta(M,['808','kick'],49*4+2,50*4)
    g=fx(M.c['g'],Distortion(9),LowpassFilter(3600),PeakFilter(900,3,.8))*.62; s=M.c['808']; s=np.clip(s*2.1,-.62,.62); s=filt(s,'low',6500)
    varia(M,['g','l'],42,26)
    x=M.bombeia(sala(g+M.c['l'],.06),.3)+s*1.0+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.08)+M.c['hat']; return fecha(M,x,-10,'Cadeado',14500,1.5,.0004,.010)
def chapa():
    B=68; M=Mesa(150,B); raiz=N('C1')+12
    A=[('C4',0),('D#4',.5),('G4',1),('F#4',1.5),('D#4',2.5),('C4',3)]; C=[('C4',0),('D#4',.5),('G#4',1),('G4',1.5),('F4',2.5),('B3',3)]
    for c in range(B-2):
        for n,q in(C if c%2 else A): M.poe('p',piano(N(n),.6),c*4+q,.34,.15); M.poe('p',piano(N(n)-12,.7),c*4+q,.30,-.15)
        if c>=20 and c%4 in(1,3): M.poe('st',estocada([N('C3'),N('C4'),N('D#4')] if c%4==1 else [N('B2'),N('B3'),N('D4')],.4,2600),c*4+3.5,.34)
    p=[[(0,0,1.2),(1.25,0,.45),(1.75,0,.7),(2.75,0,.6),(3.5,0,.5)],[(0,-4,1.2),(1.5,-4,.9),(2.75,-1,1.2,(.35,11,.2))]]; k=[[0,1.25,1.75,2.75],[0,1.5,2.75,3.5]]
    bate(M,((2,34),(36,B-2)),p,k,raiz,5.5,snare(200,1.25,.17),((.5,3),(1.5,6),(3,3),(3.5,8)),.5,17,.60,1.2,dict(d=.2,dr=3,cl=.6),.36)
    corta(M,['808','kick','hat'],19*4+2,20*4); corta(M,['p'],27*4+2,28*4); corta(M,['808','kick'],51*4+3,52*4)
    varia(M,['p','st'],44,26)
    x=M.bombeia(sala(M.c['p']+M.c['st'],.07),.3)+M.c['808']+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.08)+M.c['hat']; return fecha(M,x,-10,'Chapa Quente',13500,1.45,.0006,.014)
def escada():
    B=68; M=Mesa(150,B); raiz=N('A1')
    # VI VII i III em La menor
    r=[[('F3',0),('C4',.5),('A4',1),('G4',1.5),('C4',2),('A4',2.5),('C5',3),('A4',3.5)],[('G3',0),('D4',.5),('B4',1),('A4',1.5),('D4',2),('B4',2.5),('D5',3),('B4',3.5)],[('A3',0),('E4',.5),('C5',1),('B4',1.5),('E4',2),('C5',2.5),('E5',3),('C5',3.5)],[('A3',0),('E4',.5),('C5',1),('B4',1.5),('G4',2),('E4',2.5),('D4',3),('E4',3.5)]]
    pc=[('F2',),('G2',),('A2',),('A2',)]
    for c in range(B-2):
        ref=(18<=c<34) or c>=50
        for n,q in r[c%4]: M.poe('g',guitarra(N(n),.62*M.b,.95,1.6),c*4+q,.46 if not ref else .34,-.25,.003)
        if ref and c<B-2:
            f=N(pc[c%4][0]); ch=[f,f+7,f+12]
            acorde_pesado(M,ch,c*4,1.4); acorde_pesado(M,ch,c*4+1.5,.45,.45,7); acorde_pesado(M,ch,c*4+2,.95); acorde_pesado(M,ch,c*4+3,.45,.45,7); acorde_pesado(M,ch,c*4+3.5,.45,.45,7)
    p=[[(0,-4,1.4),(1.5,-4,.45),(2,-4,.7),(2.75,-4,1.)],[(0,-2,1.4),(1.5,-2,.45),(2,-2,.7),(2.75,-2,1.)],[(0,0,1.4),(1.5,0,.45),(2,0,.7),(2.75,0,1.)],[(0,0,1.4),(1.5,0,.9),(2.75,-5,1.2,(.5,-2,.4))]]; k=[[0,1.5,2.75]]*3+[[0,.75,1.5,2.75,3.5]]
    bate(M,((2,34),(36,B-2)),p,k,raiz+12,3.0,snare(198,1.2,.22),((1.5,3),(3.5,4)),.5,14,.56,1.,dict(d=.22,dr=2.4,cl=.6),.34)
    for c in(18,50): vira(M,c-1,snare(198,1.2,.16),.38,8)
    corta(M,['808','kick','hat'],17*4+3,18*4); corta(M,['g','gd'],33*4+3.5,34*4)
    g=fx(M.c['g'],HighpassFilter(120),Distortion(6),Chorus(.9,.15,7,.05,.22),Compressor(-20,3,6,110))*1.7; gd=distorce(M.c['gd'],27)*1.7
    varia(M,['g'],42,26)
    x=M.bombeia(sala(g,.09,.5)+sala(gd,.05),.25)+M.c['808']+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.1,.5)+M.c['hat']; return fecha(M,x,-10,'Escada de Incêndio',16000,1.3,.0003,.006)
def sem_sinal():
    B=68; M=Mesa(142,B); raiz=N('B1')
    A=[('F#4',0),('D4',.5),('B3',1),('D4',1.5),('E4',2),('D4',2.75)]; C=[('F#4',0),('D4',.5),('B3',1),('D4',1.5),('A4',2),('F#4',2.75),('E4',3.25)]; D=[('G4',0),('F#4',.5),('D4',1),('B3',1.5),('D4',2),('C#4',2.75)]
    for c in range(B-2):
        for n,q in(A,C,A,D)[c%4]: M.poe('l',lead(N(n)+12,.5*M.b),c*4+q,.34,0); M.poe('l',lead(N(n),.6*M.b,.9),c*4+q,.17,.2)
        if c>=18:
            for q,ns in((0,('B2','F#3')),(1.5,('B2','F#3')),(2.75,('G2','D3') if c%2 else ('A2','E3'))): 
                for n in ns: M.poe('p',piano(N(n)+12,.5),c*4+q,.16,-.2)
    p=[[(0,0,1.2),(1.5,0,.45),(2.25,0,.45),(2.75,-2,1.1)],[(0,0,1.2),(1.5,0,.45),(2.25,0,.45),(2.75,-4,1.1)],[(0,0,1.2),(1.5,0,.45),(2.25,0,.45),(2.75,-2,1.1)],[(0,-4,1.2),(1.5,-4,.9),(2.75,-2,1.2,(.4,0,.3))]]; k=[[0,1.5,2.25,2.75],[0,1.5,2.75]]
    bate(M,((2,34),(36,B-2)),p,k,raiz+12,2.8,snare(205,1.1,.16),((3.5,3),(1.5,4)),.5,31,.58,1.4,dict(d=.2,dr=2.4,cl=.55),.40,(3,),1.75)
    corta(M,['808','kick','hat'],17*4+2,18*4)
    varia(M,['l','p'],44,26)
    x=M.bombeia(sala(M.c['l']+M.c.get('p',0),.08),.3)+M.c['808']+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.08)+M.c['hat']; return fecha(M,x,-10,'Sem Sinal',15000,1.3,.0008,.010)
def salva2(n,y,t):
    e=int(.8*SR); y=y.copy(); y[-e:]*=(np.linspace(1,0,e)**2)[:,None]; sf.write(n+'.wav',y,SR,subtype='PCM_24'); os.system(f'ffmpeg -v error -y -i {n}.wav -b:a 256k -metadata title="{t}" -metadata artist="Asen Studios" {n}.mp3')
S=dict(boca=boca,contramao=contramao,cadeado=cadeado,chapa=chapa,escada=escada,sem_sinal=sem_sinal)
if __name__=='__main__':
    os.makedirs('seca',exist_ok=True)
    for n in(sys.argv[1:] or S):
        x,alvo,br,gr,tit=S[n](); x=x/np.abs(x).max()*.9; y,l=mestre(x,-11,br,gr,2); e=np.sqrt(np.convolve((y**2).mean(1),np.ones(2205)/2205,'same')); f=np.nonzero(e>.03)[0][-1]; y=y[:f+int(.9*SR)]; salva2('seca/'+n,y,tit); print(n,tit,'%.0fs'%(len(y)/SR),'LUFS %.1f'%l,flush=True)
