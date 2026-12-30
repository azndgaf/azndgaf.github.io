from disco import *
import disco, sys
from batidas import corta
PESO.update({'hat':1.,'caixa':1.,'caixa2':1.,'808':1.,'kick':1.,'baixo':1.})
def risco(M,beat,g=.16,seed=1): # risco de disco: ruido de agulha com vai e volta
    r=np.random.default_rng(seed); t=T(.42*M.b*2); v=np.sin(2*np.pi*(2/(M.b*2))*t); x=filt(r.normal(0,1,len(t)),'band',[500,3800]); f=np.cumsum(260+900*np.abs(v))/SR; x=(x*.5+np.sign(np.sin(2*np.pi*f))*.35)*np.abs(v)**1.5; M.poe('disco',fim(filt(x,'low',4200),15),beat,g)
def poe_loop(M,v,a,b,ordem=None,g=.62,canal='disco',comp=None):
    """ordem: lista por bloco de [(tempo destino, tempo origem, duracao)]"""
    comp=comp or int(v.tempos/4); 
    for i,c in enumerate(range(a,b,comp)):
        o=ordem[i%len(ordem)] if ordem else [(0,0,v.tempos)]
        for q,s,d in o:
            if c*4+q<b*4: M.poe(canal,v.pedaco(s,min(d,b*4-(c*4+q))),c*4+q,g,0)
def fecha90(M,tit,mudos=(),x_extra=None,corte=11500):
    for ks,a,b in mudos: corta(M,ks,a,b)
    bt=M.c['kick']+M.c['caixa']+M.c['hat']; bt=bt*.62+sat(reverb(bt,.28,.10,.6,seed=6)*1.9,2.4)*.42
    x=M.bombeia(M.c['disco'],.22,.09)+M.bombeia(M.c['baixo'],.35,.08)+bt
    if 'corte' in M.c: x=x+M.c['corte']
    x=fita(x,.0005,.00012,corte,.0014,1.35)+vinil(M.n,.030); return x,-11,0.,0,tit
EST=48
def sinal(M,k,p,var): # estrutura comum: 4 so disco, 8 verso, 8 refrao, 12 verso, 8 refrao, 8 final
    pass
def bueiro(): # piano de porao, segunda menor raspando
    B=50; M=Mesa(92,B,.30); k=Kit(-2,-2.5,.24,2.6)
    v=Vinil90(92,8,-1)
    for q,ns,d in((0,('C3','D#4','G4'),1.4),(1.5,('B3','C4'),.4),(2,('D#4',),.5),(2.5,('D4',),.5),(3,('C4',),.9),(4,('G#2','D#4','G#4'),1.4),(5.5,('G4','F#4'),.4),(6,('F4',),.5),(6.5,('D#4',),.5),(7,('B3','D4'),.9)):
        for n in ns: v.poe(PIANO(N(n),d*v.b,.9),q,.8 if len(ns)>1 else .95)
    for q,n in((0,'C5'),(4,'B4')): v.poe(VTREM(N(n),3.6*v.b,.5),q,.20)
    v.prensa(4300,.2,1.2,2.0,.0008)
    A=[(0,0,8)]; Bq=[(0,0,1.5),(1.5,1.5,1),(2.5,0,1.5),(4,4,1.5),(5.5,5.5,1),(6.5,4,1.5)]
    poe_loop(M,v,0,12,[A]); poe_loop(M,v,12,20,[Bq,A]); poe_loop(M,v,20,32,[A]); poe_loop(M,v,32,40,[Bq,A]); poe_loop(M,v,40,B-2,[A])
    # tom do loop: C prensado -1 = B
    lb=[(0,'B1',.9),(1.75,'B1',.4),(2.5,'D2',.45),(3,'B1',.8),(4,'G1',.9),(5.75,'G1',.4),(6.5,'A#1',.45),(7,'F#1',.8)]; linha(M,lb,4,B-2,2)
    P=[dict(b=(0,1.75,2.5),f=(2.75,),a=(3.5,)),dict(b=(0,.75,2.25,2.5),f=(3.75,),h=(1.75,))]
    toca(M,k,4,B-2,P,3)
    for c in(12,20,32): risco(M,c*4-1,.15,c)
    return fecha90(M,'Vapor do Bueiro',((['kick','caixa','hat'],19*4+2,20*4),(['disco'],27*4,28*4),(['kick','baixo'],31*4+1,32*4),(['baixo'],40*4,42*4)))
def bebado(): # piano torto, funk cru, tudo cambaleando
    B=52; M=Mesa(96,B,.22); k=Kit(-1,-1.5,.2,2.8); v=Vinil90(96,8,1)
    fr=[(0,'E4',.3),(.52,'F4',.2),(.95,'E4',.3),(1.55,'A#3',.3),(2.1,'B3',.5),(3.05,'E4',.25),(3.5,'D#4',.35),(4.02,'G4',.3),(4.45,'F#4',.2),(5.0,'E4',.3),(5.6,'A#3',.25),(6.08,'A3',.6),(7.0,'G3',.3),(7.52,'A#3',.4)]
    for q,n,d in fr: v.poe(PIANO(N(n)+12,d*v.b*1.3,1.),q,1.,.012); v.poe(PIANO(N(n)+11 if q in(1.55,5.6) else N(n),d*v.b*1.2,.7),q,.55,.012)
    for q,ns in((0,('E2','E3')),(4,('G2','G3')),(6.08,('A2','A3'))):
        for n in ns: v.poe(PIANO(N(n),.8*v.b,.8),q,.7)
    for q,n in((2.5,'E3'),(6.75,'D3')): v.poe(TBN(N(n),.35,.8),q,.45); v.poe(TBN(N(n)+6,.35,.6),q,.28)
    v.prensa(4800,.12,.7,2.4,.0014)
    A=[(0,0,8)]; Bq=[(0,0,1),(1,0,1),(2,2,2),(4,4,1),(5,4,1),(6,6,2)]; C=[(0,0,.5),(.5,0,.5),(1,0,1),(2,2,2),(4,4,4)]
    poe_loop(M,v,0,12,[A]); poe_loop(M,v,12,20,[Bq,C]); poe_loop(M,v,20,34,[A,A,A,C]); poe_loop(M,v,34,42,[Bq,C]); poe_loop(M,v,42,B-2,[A])
    lb=[(0,'F1',.6),(.75,'F1',.3),(1.5,'F2',.3),(2.5,'D#1',.5),(3.25,'E1',.4),(4,'G#1',.6),(4.75,'G#1',.3),(6,'A#1',.6),(7,'G#1',.35),(7.5,'F#1',.4)]; linha(M,lb,2,B-2,2,.66)
    P=[dict(b=(0,.75,2,2.75),f=(1.75,3.75),a=(1.5,)),dict(b=(0,1.5,2.25,3.5),f=(.75,2.75))]; toca(M,k,2,B-2,P,9)
    tm=[fim(sp12(nrm(le(p))[:int(.16*SR)],26040,12),20) for p in sorted(glob.glob(A_+'vd/Samples/perc/close/tambourine/*Hit*'))[:3] or sorted(glob.glob(A_+'vd/Samples/perc/close/tambourine/*'))[:3]]
    for a,b in((12,20),(34,42)):
        for c in range(a,b):
            for q in(.5,1.5,2.5,3.5): M.poe('hat',tm[c%len(tm)],c*4+q,.16,-.2,.004)
    for c in(12,34): risco(M,c*4-1.5,.17,c)
    return fecha90(M,'Freguês Bêbado',((['kick','caixa','hat','baixo'],11*4+3,12*4),(['disco'],25*4+2,26*4),(['kick','caixa','hat'],33*4+2,34*4)),corte=10500)
A_=disco.A
def cimento(): # cordas curtas, ameaca
    B=48; M=Mesa(88,B,.26); k=Kit(-3,-3.5,.27,2.4); v=Vinil90(88,16,2)
    pr=[('E',('E3','G3','B3')),('E',('E3','G3','B3')),('C',('E3','G3','C4')),('B',('D#3','F#3','B3'))]
    for i,(r,ac) in enumerate(pr):
        for q in(0,.5,1.5,2,2.5,3.25):
            for n in ac: v.poe(CELOS(N(n),.3,.9),i*4+q,.7 if q in(0,2) else .5)
            v.poe(CELOS(N(r+'2'),.3,1.),i*4+q,.75)
        v.poe(VTREM(N(('B4','B4','C5','B4')[i]),3.9*v.b,.6),i*4,.30); v.poe(CELOL(N(r+'2'),3.9*v.b,.6),i*4,.35)
    for q,n in((3,'E4'),(3.5,'F4'),(7,'E4'),(7.5,'D#4'),(11,'G4'),(11.5,'F#4'),(15,'D#4'),(15.5,'F#4')): v.poe(PIANO(N(n)+12,.7*v.b,1.),q,.75)
    v.prensa(5000,.22,1.4,1.9,.0004) # E -> F#
    Bq=[(0,0,1.5),(1.5,0,.5),(2,2,2),(4,4,4),(8,8,1.5),(9.5,8,.5),(10,10,2),(12,12,4)]
    poe_loop(M,v,0,12); poe_loop(M,v,12,20,[Bq]); poe_loop(M,v,20,32); poe_loop(M,v,32,40,[Bq]); poe_loop(M,v,40,B-2)
    lb=[(0,'F#1',1.4),(2.5,'F#1',.4),(3,'A1',.7),(4,'F#1',1.4),(6.5,'F#1',.4),(7,'E1',.7),(8,'D1',1.4),(10.5,'D1',.4),(11,'D2',.7),(12,'C#1',1.4),(14.5,'C#2',.4),(15,'G#1',.7)]; linha(M,lb,4,B-2,4,.66)
    P=[dict(b=(0,2.5),a=(3.5,)),dict(b=(0,.5,2.25,2.5),f=(3.75,)),dict(b=(0,2.5,3.25),h=(1.75,)),dict(b=(0,1.75,2.5),f=(2.75,3.75))]; toca(M,k,4,B-2,P,5)
    return fecha90(M,'Cimento Fresco',((['kick','caixa','hat'],19*4+2,20*4),(['disco'],26*4,27*4),(['kick','baixo','hat'],39*4+2,40*4)))
def marquise(): # metal com surdina, contrabaixo que anda
    B=52; M=Mesa(95,B,.33); k=Kit(-1.5,-2,.22,2.3,False); v=Vinil90(95,16,-2)
    for i,(a,t) in enumerate(((('A#3','D4','F4'),0),(('A3','C#4','G4'),4),(('G3','A#3','F4'),8),(('G#3','C4','F#4'),12))):
        for q in(.5,2.25):
            for n in a: v.poe(PIANO(N(n),.55*v.b,.8),t+q,.55)
    for q,n,d in((0,'D5',1.2),(1.5,'C5',.4),(2,'A#4',1.5),(4.5,'G4',.4),(5,'A4',2.2),(8,'A#4',1.2),(9.5,'A4',.4),(10,'G4',1.6),(13,'F#4',.4),(13.5,'G#4',1.8)): v.poe(TPTM(N(n),d*v.b,.9),q,.62,.02)
    v.prensa(4600,.24,1.5,1.7,.0006) # Gm -> Fm
    Bq=[(0,0,2),(2,.5,1),(3,.5,1),(4,4.5,2),(6,4.5,1),(7,6,1),(8,8,2),(10,8.5,1),(11,8.5,1),(12,12.5,2),(14,13,2)]
    poe_loop(M,v,0,12); poe_loop(M,v,12,20,[Bq]); poe_loop(M,v,20,32); poe_loop(M,v,32,40,[Bq]); poe_loop(M,v,40,B-2)
    lb=[(0,'F1',.9),(1,'G#1',.9),(2,'C2',.9),(3,'B1',.9),(4,'A#1',.9),(5,'B1',.9),(6,'D2',.9),(7,'A1',.9),(8,'F1',.9),(9,'D#1',.9),(10,'F1',.9),(11,'G1',.9),(12,'F#1',.9),(13,'A#1',.9),(14,'C#2',.9),(15,'E1',.9)]; linha(M,lb,4,B-2,4,.60,900)
    P=[dict(b=(0,1.75,2.5),f=(2.75,),a=(3.5,)),dict(b=(0,.75,2.5),f=(1.75,3.75))]; toca(M,k,4,B-2,P,12,.95)
    for c in(12,32): risco(M,c*4-1,.12,c)
    return fecha90(M,'Marquise',((['kick','caixa','hat'],11*4+2,12*4),(['disco'],28*4,29*4),(['kick','hat','caixa'],39*4,40*4)))
def sardinha(): # harpa em loop curto, violino la longe
    B=46; M=Mesa(86,B,.28); k=Kit(-2.5,-3,.25,2.5); v=Vinil90(86,8,1)
    for q,n in((0,'D3'),(.5,'A3'),(1,'F4'),(1.5,'E4'),(2,'A3'),(2.5,'D4'),(3,'C#4'),(3.5,'A3'),(4,'A#2'),(4.5,'F3'),(5,'D4'),(5.5,'E4'),(6,'G3'),(6.5,'C#4'),(7,'E4'),(7.5,'A#4')): v.poe(HARPA(N(n),1.4*v.b,1.,.25),q,.95)
    for q,n,d in((1,'A5',1.8),(3,'G#5',.9),(5,'F5',1.4),(6.5,'E5',1.4)): v.poe(VSOLO(N(n),d*v.b,.7),q,.22,.02)
    v.prensa(4200,.3,1.8,2.1,.0010) # Dm -> D#m
    Bq=[(0,0,1),(1,0,1),(2,2,1),(3,3,1),(4,4,1),(5,4,1),(6,6,.5),(6.5,6,.5),(7,7,1)]
    poe_loop(M,v,0,12); poe_loop(M,v,12,20,[Bq,[(0,0,8)]]); poe_loop(M,v,20,30); poe_loop(M,v,30,38,[Bq,[(0,0,8)]]); poe_loop(M,v,38,B-2)
    lb=[(0,'D#1',1.2),(1.75,'D#1',.4),(2.5,'F#1',.45),(3,'E1',.7),(4,'B1',1.2),(5.75,'B1',.4),(6.5,'A#1',.45),(7,'D1',.7)]; linha(M,lb,4,B-2,2,.66)
    P=[dict(b=(0,1.5,2.5),f=(3.75,)),dict(b=(0,.75,2.5,2.75),a=(3.5,))]; toca(M,k,4,B-2,P,21)
    return fecha90(M,'Lata de Sardinha',((['kick','caixa','hat'],19*4+2.5,20*4),(['disco','baixo'],25*4+2,26*4),(['kick'],37*4,38*4)))
def portao(): # orgao baixo, piano solto e metal pesado
    B=50; M=Mesa(90,B,.24); k=Kit(-3.5,-3,.23,3.2); v=Vinil90(90,8,-1)
    for t,ac in((0,('F2','C3','G#3')),(4,('F#2','C#3','A3'))):
        for n in ac: v.poe(ORG(N(n)+12,3.8*v.b,.8,.1),t,.34)
    for q,n in((0,'F4'),(1.5,'C5'),(2,'B4'),(3,'G#4'),(4,'F#4'),(5.5,'C#5'),(6,'C5'),(7,'A4')): v.poe(PIANO(N(n),1.1*v.b,1.),q,.8); v.poe(PIANO(N(n)-12,1.0*v.b,.8),q,.4)
    for q in(3.5,7.5):
        for n in('F3','C4','F4') if q<4 else('F#3','C#4','F#4'): v.poe(TBN(N(n),.3,1.),q,.5); v.poe(TPT(N(n)+12,.25,.8),q,.25)
    v.prensa(4400,.18,1.0,2.6,.0009) # F -> E
    Bq=[(0,0,1.5),(1.5,3.5,.5),(2,2,1.5),(3.5,3.5,.5),(4,4,1.5),(5.5,7.5,.5),(6,6,1.5),(7.5,7.5,.5)]
    poe_loop(M,v,0,12); poe_loop(M,v,12,20,[Bq]); poe_loop(M,v,20,32); poe_loop(M,v,32,40,[Bq]); poe_loop(M,v,40,B-2)
    lb=[(0,'E1',.7),(.75,'E1',.3),(2.25,'E1',.3),(2.5,'G1',.5),(3.5,'E1',.4),(4,'F1',.7),(4.75,'F1',.3),(6.25,'F1',.3),(6.5,'G#1',.5),(7.5,'B1',.4)]; linha(M,lb,4,B-2,2,.68)
    P=[dict(b=(0,.75,2.25,2.5),f=(3.75,),a=(1.5,)),dict(b=(0,1.75,2.5,3.5),f=(2.75,))]; toca(M,k,4,B-2,P,31,1.03)
    for c in(12,32): risco(M,c*4-1,.15,c)
    return fecha90(M,'Portão Enferrujado',((['kick','caixa','hat'],19*4+3,20*4),(['disco'],24*4,25*4),(['kick','baixo'],31*4+2,32*4)))
BB=dict(bueiro=bueiro,bebado=bebado,cimento=cimento,marquise=marquise,sardinha=sardinha,portao=portao)
if __name__=='__main__':
    os.makedirs('boom',exist_ok=True)
    from secas import salva2
    PESO.update({'hat':1.,'caixa':1.,'caixa2':1.,'808':1.,'kick':1.,'baixo':1.})
    for n in(sys.argv[1:] or BB):
        x,alvo,br,gr,tit=BB[n](); x=x/np.abs(x).max()*.9; y,l=mestre(x,alvo,br,gr,1); e=np.sqrt(np.convolve((y**2).mean(1),np.ones(2205)/2205,'same')); f=np.nonzero(e>.03)[0][-1]; y=y[:f+int(.9*SR)]; salva2('boom/'+n,y,tit); print(n,tit,'%.0fs'%(len(y)/SR),'LUFS %.1f'%l,flush=True)
