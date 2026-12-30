# Terceira leva de phonk: catorze faixas, cada uma com instrumento, tom, andamento e estrutura proprios.
from phonk2 import *
from disco import *
from boombap2 import FL,FLS,CLA,CLS
from motor import sino,caixinha,pluck,pad,guitarra
I={'cow':lambda m,d,v:cowbell(m,min(d,.34),2.6),'cowd':lambda m,d,v:cowbell(m,.24,4.4),'cowg':lambda m,d,v:cowbell(m,.42,2.),'harpa':lambda m,d,v:HARPA(m,max(d,1.1),v),'piano':lambda m,d,v:PIANO(m,max(d,.5),v),'sino':lambda m,d,v:sino(m,1.8),'cx':lambda m,d,v:caixinha(m,1.3),'fl':lambda m,d,v:FLS(m,d,v) if d<.4 else FL(m,d,v),'cla':lambda m,d,v:CLA(m,max(d,.4),v),'gt':lambda m,d,v:guitarra(m,d+.4,v),'org':lambda m,d,v:ORG(m,d,v,.1),'viol':lambda m,d,v:VSUS(m,max(d,.5),v),'pl':lambda m,d,v:pluck(m,.9,2400),'celo':lambda m,d,v:CELOS(m,.2,v)}
def melo(M,ins,nota,esc,fr,secoes,g,canal='v',p=0.,oit=0,vel=.95):
    b=N(nota)+oit
    for a,z in secoes:
        for c in range(a,z):
            f=fr[(c-a)%len(fr)]
            for j,(q,i) in enumerate(f):
                prox=f[j+1][0] if j+1<len(f) else 4; e=esc[i%len(esc)]+12*(i//len(esc)) if i>=0 else esc[i]-12
                try: x=I[ins](b+e,(prox-q)*M.b*.92,vel)
                except Exception: x=I[ins](b+e-12,(prox-q)*M.b*.92,vel)
                x=nrm(x)*.62; M.poe(canal,x,c*4+q,g*(1 if q%1==0 else .85),p,.003)
E7=(0,2,3,5,7,8,10); FR=(0,1,3,5,7,8,10); DO=(0,1,4,5,7,8,10); HM=(0,2,3,5,7,8,11)
def acorde(M,ins,seq,secoes,g,qs=(0,),d=3.6,canal='a',p=.0,vel=.7):
    for a,z in secoes:
        for c in range(a,z):
            for q in qs:
                for n in seq[(c-a)%len(seq)]: M.poe(canal,nrm(I[ins](N(n),d*M.b,vel))*.5,c*4+q,g,p,.006)
def mem(t,bpm,B,sw,raiz,lead,extra,p,k,hats=((1.5,3),(3.5,3)),base=.25,sn=200,secos=((20,1),(44,1)),corte=10000,wow=.0013,dr8=4.2,vin=.022,mudo=(28,30),kk=None,ab=(),semente=71):
    M=Mesa(bpm,B,sw); lead(M,B); extra(M,B); bate(M,((4,B//2),(B//2+4,B-2)),p,k,raiz,dr8,snare(sn,1.25,.18),hats,base,semente,.56,1.4,kk or dict(d=.2,dr=3.,cl=.6),.42,ab,1.33)
    vira(M,3,clap(),.34); vira(M,B//2+3,clap(),.34)
    for c,n in secos: corta(M,['808','kick','hat'],c*4-2,c*4)
    corta(M,['v'],mudo[0]*4,mudo[1]*4); z=lambda q:M.c.get(q,np.zeros((M.n,2)))
    x=sala(eco(z('v')+z('v2'),.75*M.b,.28,.12),.10)+M.bombeia(sala(z('a'),.14),.35)+M.c['808']+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.1)+M.c['hat']; return fecha(M,x,-10,t,corte,1.65,wow,vin)
def arr(t,bpm,B,raiz,lead,extra,pb,sn=212,ent=8,meio=4,g=.41,kz=None,secos=(24,56),semente=9,corte=15300,sujo=1.45):
    M=Mesa(bpm,B); lead(M,B); extra(M,B); h=B//2; arranca(M,((ent,h),(h+meio,B-2)),raiz,pb,g,sn,semente,.14,kz or {}); 
    for c in(ent,h+meio): vira(M,c-1,snare(sn,1.3,.12),.4,16); sobe(M,c,8,.12); impacto(M,c,.3)
    for c in secos: corta(M,D+['a'],c*4-2,c*4)
    z=lambda q:M.c.get(q,np.zeros((M.n,2)))
    x=M.bombeia(sala(z('v')+z('v2'),.07),.5,.07)+M.bombeia(sala(z('a'),.1),.6,.08)+M.bombeia(M.c['808'],.9,.07)+M.c['kick']+sala(M.c['caixa']+M.c['caixa2'],.06)+M.c['hat']+reverb(z('ar'),1.4,.2)*.7; return fecha(M,sat(x,sujo),-10,t,corte,1.55,.0002,.0)
S=lambda *a:list(a)
def ponto_morto():
    A=S((0,0),(.75,2),(1.5,4),(2,3),(3,2)); C=S((0,5),(.75,4),(1.5,2),(2.5,1),(3.25,0)); r=S((2.5,7),(2.75,7),(3.25,9))
    return mem('Ponto Morto',128,72,.14,N('F1'),lambda M,B:(melo(M,'harpa','F4',HM,[A,A,A,C],((0,B-2),),.62),melo(M,'harpa','F3',HM,[A,A,A,C],((0,B-2),),.3)),lambda M,B:(melo(M,'cow','F4',HM,[r,[],r,S((3,6),(3.5,4))],((8,36),(44,B-2)),.36,'v2',.4),acorde(M,'celo',[('F2','C3'),('F2','C3'),('C#2','G#2'),('C2','G2')],((12,36),(40,B-2)),.32,(0,.5,1.5,2.5,3),.2)),[[(0,0,1.2),(1.5,0,.6),(2.5,0,1.1)],[(0,0,1.2),(1.5,0,.6),(2.5,7,.8)],[(0,-4,1.2),(1.5,-4,.6),(2.5,-4,1.1)],[(0,-5,1.),(1.5,-5,.6),(2.5,-5,.6),(3.25,-1,.6)]],[[0,1.5,2.5],[0,1.5,2.5],[0,1.5,2.5],[0,.75,1.5,2.5,3.25]],sn=206)
def farol_baixo():
    A=S((0,0),(1.5,1),(2.5,0)); C=S((0,4),(1.,3),(2.,1),(3,0)); b=S((0,0),(.5,0),(1.25,3),(2,1),(2.75,0),(3.5,-1))
    return mem('Farol Baixo',122,68,.16,N('C#1')+12,lambda M,B:melo(M,'sino','C#4',FR,[A,A,A,C],((0,B-2),),.42),lambda M,B:(melo(M,'cowg','C#4',FR,[b,b,b,S((0,4),(1,3),(2,1),(2.75,0))],((12,34),(42,B-2)),.34,'v2',-.2),acorde(M,'viol',[('C#3','G#3','E4'),('D3','A3','F#4')],((4,B-2),),.12,(0,))),[[(0,0,1.8),(2.25,0,.7),(3,0,.8)],[(0,1,1.8),(2.25,1,.7),(3,-2,.8)]],[[0,2.25,3],[0,.75,2.25,3]],hats=((3.5,4),(1.5,3)),sn=188,corte=9200,secos=((18,1),(46,1)),mudo=(26,28),semente=73)
def viaduto():
    A=S((0,0),(.5,0),(1.5,2),(2,1),(3,0)); C=S((0,4),(.5,4),(1.5,5),(2.5,3),(3.25,2)); r=S((1,7),(1.25,7),(1.5,8),(3.5,7))
    return mem('Viaduto',134,74,.12,N('D1')+12,lambda M,B:melo(M,'cow','D4',FR,[A,A,C,A],((0,B-2),),.40),lambda M,B:(melo(M,'cla','D4',FR,[S((0,4),(2,3)),S((0,2),(2,1)),S((0,5),(2,4)),S((0,1),(2,0))],((16,37),(49,B-2)),.30,'a',.35),melo(M,'cx','D5',FR,[r,[]],((8,37),(41,B-2)),.16,'v2',.45)),[[(0,0,.8),(.75,0,.6),(1.75,0,.6),(2.75,1,1.)],[(0,0,.8),(.75,0,.6),(1.75,0,.6),(2.75,-2,1.)],[(0,5,.8),(.75,5,.6),(1.75,3,.6),(2.75,1,1.)],[(0,0,.8),(1.75,0,.6),(2.75,0,.6),(3.5,1,.5)]],[[0,.75,1.75,2.75],[0,.75,1.75,2.75],[0,.75,1.75,2.75],[0,1.75,2.75,3.5]],sn=214,semente=79,kk=dict(d=.2,dr=3.6,cl=.65))
def placa_fria():
    A=S((0,0),(.5,4),(1.,3),(2,0),(2.5,4),(3,3)); C=S((0,1),(.5,5),(1.,4),(2,1),(2.5,3),(3.25,0))
    return mem('Placa Fria',130,70,.15,N('E1')+12,lambda M,B:(melo(M,'piano','E3',FR,[A,C],((0,B-2),),.55),melo(M,'piano','E4',FR,[A,C],((0,B-2),),.25)),lambda M,B:(melo(M,'cowg','E4',FR,[S((0,0),(1.75,0),(2.5,1)),S((0,1),(1.75,1),(2.5,0),(3.5,-1))],((8,35),(39,B-2)),.32,'v2',.2),[M.poe('a',estocada([N('E3'),N('G3'),N('A#3')],.35,2600),c*4+3,.34) for c in range(19,B-2,4)]),[[(0,0,1.6),(1.75,0,.6),(2.5,0,1.2)],[(0,1,1.6),(1.75,1,.6),(2.5,0,.6),(3.25,-2,.6)]],[[0,1.75,2.5],[0,1.75,2.5,3.25]],sn=196,corte=9600,vin=.028,wow=.0015,semente=83)
def acostamento():
    A=S((0,0),(.75,2),(1.5,4),(2.25,6),(3,4)); C=S((0,5),(.75,4),(1.5,2),(2.5,1),(3.25,2)); G=S((0,3),(.75,5),(1.5,7),(2.25,5),(3,3))
    return mem('Acostamento',118,66,.10,N('B0')+12,lambda M,B:melo(M,'gt','B3',E7,[A,A,G,C],((0,B-2),),.55),lambda M,B:(melo(M,'cow','B3',E7,[S((0,0),(1.5,0),(2,1),(3,0)),S((0,0),(1.5,2),(2.5,1))],((12,33),(41,B-2)),.27,'v2',-.35),acorde(M,'org',[('B2','F#3','D4'),('B2','F#3','D4'),('E3','G3','B3'),('F#2','C#3','A3')],((4,B-2),),.13)),[[(0,0,1.8),(2.5,0,1.)],[(0,0,1.8),(2.5,-2,1.)],[(0,5,1.8),(2.5,5,1.)],[(0,-5,1.8),(2.5,-5,.7),(3.25,-1,.7)]],[[0,2.5],[0,.75,2.5],[0,2.5],[0,2.5,3.25]],hats=((1.5,3),(3.5,6)),base=.5,sn=184,corte=11000,wow=.0010,vin=.018,secos=((20,1),(48,1)),mudo=(28,29),semente=89)
def vidro_fume():
    A=S((0,4),(.5,3),(1,4),(2,2),(3,1)); C=S((0,5),(.75,4),(1.5,3),(2.25,1),(3,0)); b=S((0,0),(.75,0),(1.5,1),(2.75,0),(3.25,1))
    return mem('Vidro Fumê',126,70,.17,N('G1'),lambda M,B:melo(M,'fl','G4',DO,[A,A,A,C],((0,B-2),),.46,'v',-.1),lambda M,B:(melo(M,'cow','G4',DO,[b,b,b,S((0,5),(1,4),(2,1),(3,0))],((8,35),(39,B-2)),.33,'v2',.2),melo(M,'pl','G3',DO,[S((.5,0),(1.5,0),(2.5,1),(3.5,0))],((16,35),(43,B-2)),.22,'a',.3)),[[(0,0,1.),(1.25,0,.6),(2,0,.6),(2.75,1,1.)],[(0,0,1.),(1.25,0,.6),(2,0,.6),(2.75,-2,1.)]],[[0,1.25,2.75],[0,1.25,2,2.75,3.5]],sn=208,semente=97,secos=((22,1),(50,1)),mudo=(30,31))
def marcha_lenta():
    A=S((0,0),(1,0),(1.75,1),(2.5,0),(3.25,-2)); C=S((0,3),(1,1),(1.75,0),(2.5,-1),(3.25,0))
    return mem('Marcha Lenta',112,62,.20,N('A0')+12,lambda M,B:melo(M,'cowg','A3',FR,[A,A,A,C],((2,B-2),),.42),lambda M,B:(acorde(M,'org',[('A2','E3','C4'),('A2','E3','C4'),('A#2','F3','D4'),('G2','D3','A#3')],((0,B-2),),.22),melo(M,'celo','A2',FR,[S((0,0),(.5,0),(1,0),(2,0),(2.5,0),(3,1))],((14,31),(35,B-2)),.38,'a',.2),melo(M,'sino','A4',FR,[[],[],[],S((2,4),(3,1))],((6,B-2),),.2,'v2',.4)),[[(0,0,2.2),(2.75,0,1.)],[(0,0,2.2),(2.75,0,1.)],[(0,1,2.2),(2.75,1,1.)],[(0,-2,2.2),(2.75,-1,1.)]],[[0,2.75],[0,1.5,2.75],[0,2.75],[0,.75,2.75,3.5]],hats=((3.5,6),(1.5,4)),sn=178,corte=8800,wow=.0016,vin=.03,secos=((16,1),(42,1)),mudo=(24,26),dr8=4.8,semente=101)
def embreagem():
    A=S((0,0),(.25,0),(.75,2),(1.5,3),(2,2),(2.75,1),(3.5,0)); C=S((0,5),(.25,5),(.75,4),(1.5,3),(2,2),(2.75,3),(3.5,1)); F=[A,A,C,A]
    return arr('Embreagem Queimada',158,84,N('B0')+12,lambda M,B:(melo(M,'cowd','B3',DO,F,((0,42),(46,B-2)),.5),melo(M,'cowd','B4',DO,F,((24,42),(62,B-2)),.17,'v2',.45),melo(M,'cowg','B3',DO,F,((42,46),),.34,'v2')),lambda M,B:None,[[(q,0) for q in(.5,.75,1.5,2.5,2.75,3.5)]]*3+[[(.5,1),(.75,1),(1.5,1),(2.5,4),(3.5,1)]],sn=222)
def ladeira():
    A=S((0,4),(.5,3),(1,4),(1.5,1),(2.25,0),(3,1)); C=S((0,0),(.5,1),(1,3),(1.5,4),(2.25,6),(3,4)); F=[A,A,C,A]
    return arr('Ladeira de Ré',150,78,N('G#0')+12,lambda M,B:(melo(M,'cowd','G#3',FR,F,((0,B-2),),.48),melo(M,'cx','G#5',FR,[S((.5,4),(1.5,4),(2.5,3),(3.5,1))],((20,39),(55,B-2)),.13,'v2',-.45)),lambda M,B:acorde(M,'viol',[('G#3','D#4'),('A3','E4'),('G#3','D#4'),('F#3','C#4')],((8,B-2),),.13),[[(q,s) for q in(.5,1.5,1.75,2.5,3.5)] for s in(0,1,0,-2)],sn=206,semente=13)
def oleo():
    A=S((0,0),(.5,1),(1,0),(1.5,1),(2,4),(2.5,3),(3,1),(3.5,1)); C=S((0,5),(.5,4),(1,5),(1.5,4),(2,1),(2.5,1),(3,0),(3.5,0)); F=[A,A,A,C]
    def ex(M,B):
        for c in range(4,B-2,2): M.poe('a',nrm(VTREM(N('F5' if c%4 else 'E5'),7.6*M.b,.9))*.5,c*4,.20,.2)
    return arr('Óleo na Pista',162,86,N('E1')+12,lambda M,B:(melo(M,'cowd','E4',FR,F,((0,43),(47,B-2)),.46),melo(M,'cowd','E3',FR,F,((26,43),(63,B-2)),.20,'v2',-.4)),ex,[[(q,0) for q in(.5,.75,1.5,1.75,2.5,2.75,3.5,3.75)]]*3+[[(.5,-2),(1.5,-2),(2.5,1),(3.5,1)]],sn=226,semente=17,secos=(26,62),sujo=1.6)
def cambio_seco():
    A=S((0,0),(.75,0),(1.25,2),(2,0),(2.75,0),(3.25,3)); C=S((0,4),(.75,3),(1.25,2),(2,3),(2.75,2),(3.25,0)); F=[A,A,A,C]
    return arr('Câmbio Seco',146,76,N('D#1')+12,lambda M,B:melo(M,'cowd','D#4',E7,F,((0,B-2),),.48),lambda M,B:(melo(M,'pl','D#3',E7,[S((0,0),(.5,0),(1,0),(1.5,2),(2,0),(2.5,0),(3,4),(3.5,3))],((12,38),(42,B-2)),.26,'a',-.3),[M.poe('caixa2',clap(.12),c*4+q,.16,.4) for c in range(16,B-2) for q in(1.75,2.25,3.75)]),[[(.5,s),(1.25,s),(1.5,s),(2.5,s),(3.25,s),(3.5,s)] for s in(0,0,-4,-2)],sn=200,semente=19,kz=dict(serra=3.4,dr=3.6))
def quebra_mola():
    A=S((0,0),(1,3),(1.5,2),(2.5,1),(3,0)); C=S((0,5),(1,4),(1.5,3),(2.5,2),(3,1)); r=S((3.25,7),(3.5,7),(3.75,6))
    return arr('Quebra-mola',140,72,N('C1')+12,lambda M,B:(melo(M,'cow','C4',HM,[A,A,A,C],((0,B-2),),.44),melo(M,'cx','C5',HM,[r,[]],((8,B-2),),.18,'v2',.4)),lambda M,B:acorde(M,'piano',[('C3','D#3','G3'),('G#2','C3','D#3'),('F2','C3','G#3'),('G2','B2','F3')],((4,B-2),),.24,(.5,1.5,2.5,3.5),.4),[[(q,s) for q in(.5,1.5,2.5,2.75,3.5)] for s in(0,-4,5,-5)],sn=196,ent=4,semente=23,kz=dict(serra=3.,dr=3.2),corte=14000,secos=(20,52))
def retorno():
    A=S((0,2),(.5,2),(1,1),(1.5,0),(2.5,4)); C=S((0,5),(.5,5),(1,4),(1.5,2),(2.5,1),(3.25,0)); F=[A,A,C,A]
    return arr('Retorno a 2 km',154,82,N('A1'),lambda M,B:(melo(M,'cowd','A3',HM,F,((0,41),(45,B-2)),.48),melo(M,'sino','A4',HM,[S((0,4),(1.5,2),(3,1)),S((0,0),(2,6))],((16,45),(57,B-2)),.17,'v2',.4)),lambda M,B:acorde(M,'celo',[('A2','E3'),('A2','E3'),('F2','C3'),('E2','B2')],((8,41),(45,B-2)),.30,(0,.5,1,1.5,2,2.5,3,3.5),.2),[[(q,s) for q in(.5,.75,1.5,2.5,3.5)] for s in(0,0,-4,-5)],sn=214,semente=29)
def ultima_saida():
    A=S((0,0),(.5,2),(1,4),(1.5,7),(2.5,6),(3.25,4)); C=S((0,5),(.5,4),(1,2),(1.5,4),(2.5,1),(3.25,2)); G=S((0,3),(.5,5),(1,7),(1.5,5),(2.5,4),(3.25,2))
    return arr('Última Saída',144,78,N('F#1'),lambda M,B:(melo(M,'harpa','F#3',E7,[A,A,G,C],((0,B-2),),.42),melo(M,'cow','F#4',E7,[S((0,4),(1.5,4),(2.5,2),(3.5,1)),S((0,2),(1.5,2),(2.5,1),(3.5,0))],((8,39),(47,B-2)),.34,'v2',.15)),lambda M,B:acorde(M,'viol',[('F#3','C#4','A4'),('F#3','C#4','A4'),('D3','A3','F#4'),('E3','B3','G#4')],((16,B-2),),.15),[[(q,s) for q in(.5,1.5,2.5,3.5,3.75)] for s in(0,0,-4,-2)],sn=192,semente=31,kz=dict(serra=2.8,dr=3.),corte=14500,sujo=1.3)
P3={f.__name__:f for f in(ponto_morto,farol_baixo,viaduto,placa_fria,acostamento,vidro_fume,marcha_lenta,embreagem,ladeira,oleo,cambio_seco,quebra_mola,retorno,ultima_saida)}
if __name__=='__main__':
    os.makedirs('phonk3',exist_ok=True)
    for n in(sys.argv[1:] or P3):
        x,alvo,br,gr,tit=P3[n](); x=x/np.abs(x).max()*.9; y,l=mestre(x,-11,br,gr,2); e=np.sqrt(np.convolve((y**2).mean(1),np.ones(2205)/2205,'same')); f=np.nonzero(e>.03)[0][-1]; y=y[:f+int(.9*SR)]; salva2('phonk3/'+n,y,tit); print(n,tit,'%.0fs'%(len(y)/SR),'LUFS %.1f'%l,flush=True)
