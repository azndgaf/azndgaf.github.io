from motor import *
import sys
def chimbal(M,b0,b1,base=.5,rolos=((1.5,3),(3.5,4)),g=.2,seed=1,esc=1.55,aberto_em=(),pausa=()):
    r=np.random.default_rng(seed); h=[hat(.036,esc),hat(.05,esc*1.03),hat(.03,esc*.97)]; ab=aberto()
    for c in range(b0,b1):
        if c in pausa: continue
        occ=[]
        for i,(q,n) in enumerate(rolos):
            liga=(c-b0)%2==i%2 or (c-b0)%4==3
            if liga:
                occ.append((q,q+.5)); 
                for k in range(n):
                    v=.55+.45*(k/max(1,n-1)); M.poe('hat',h[k%3],c*4+q+k*.5/n,g*v,-.12+.24*k/n)
        for k in range(int(4/base)):
            q=k*base
            if any(a-1e-6<=q<b-1e-6 for a,b in occ): continue
            v=(1. if q%1==0 else .72)*r.uniform(.85,1.08); M.poe('hat',h[r.integers(3)],c*4+q,g*v,.08,.0012)
        for q in aberto_em:
            if (c-b0)%2==1: M.poe('hat',ab,c*4+q,g*.75,.15)
def grave(M,b0,b1,pad_,raiz,dr=2.2,g=.62,queda=1.1,canal='808'):
    # pad_: por compasso, lista (tempo, semitom sobre a raiz, dur, deslize) ; repete a cada len(pad_)
    ev=[]
    for c in range(b0,b1):
        for e in pad_[(c-b0)%len(pad_)]: ev.append((c*4+e[0],e[1],e[2],e[3] if len(e)>3 else None))
    ev.sort(key=lambda e:e[0])
    for i,(q,s,d,z) in enumerate(ev):
        if i+1<len(ev): d=min(d,ev[i+1][0]-q)
        zz=(z[0]*M.b,raiz+z[1],z[2]*M.b) if z else None
        M.poe(canal,b808(raiz+s,d*M.b,zz,dr,queda=queda),q,g)
def bumbo(M,b0,b1,pad_,g=.8,**k):
    x=kick(**k)
    for c in range(b0,b1):
        for q in pad_[(c-b0)%len(pad_)]: M.poe('kick',x,c*4+q,g); M.bomba.append(c*4+q)
def caixa(M,b0,b1,x,qs=(2,),g=.55,canal='caixa',extra=None):
    for c in range(b0,b1):
        for q in qs: M.poe(canal,x,c*4+q,g,0,.0015)
        if extra and (c-b0)%4==3:
            for q,v in extra: M.poe(canal,x,c*4+q,g*v,.1)
def vira(M,c,x,g=.3,n=8):
    for k in range(n): M.poe('caixa',x,c*4+2+k*2/n,g*(.35+.65*k/n),(-1)**k*.2)
def sobe(M,c,d=4,g=.1):
    t=T(d*M.b); n=R.normal(0,1,len(t)); y=np.zeros(len(t)); k=2048
    for i in range(0,len(t),k):
        f=600+7000*(i/len(t))**2; s=filt(n[max(0,i-k):i+k],'band',[f*.7,min(f*1.4,20000)],1); y[i:i+k]=s[-len(y[i:i+k]):] if i==0 else s[k:k+len(y[i:i+k])]
    M.poe('ar',fim(y*(t/t[-1])**2,10),c*4-d,g)
def impacto(M,c,g=.35): t=T(2.2); M.poe('ar',fim(sat(np.sin(2*np.pi*np.cumsum(38+60*np.exp(-t*7))/SR)*np.exp(-t*2.4),1.5)+.25*filt(R.normal(0,1,len(t)),'low',2600)*np.exp(-t*5),50),c*4,g)
def corta(M,canais,b0,b1,mudo=0.):
    for k in canais:
        if k in M.c:
            a,b=int(M.t(b0)*SR),int(M.t(b1)*SR); e=np.ones(M.n); e[a:b]=mudo; f=int(.006*SR); e=np.convolve(e,np.ones(f)/f,'same'); M.c[k]*=e[:,None]
def soma(M,g): return sum(M.c[k]*v for k,v in g.items() if k in M.c)

def fita_94(): # phonk de fita, Memphis antigo
    B=68; M=Mesa(136,B,.10); raiz=N('F#1')
    fr=[N('F#4')+i for i in(0,1,3,5,7,8,10,12)] # frigio
    mel=[[(0,0),(.75,0),(1.5,2),(2,1),(2.75,0),(3.25,1)],[(0,0),(.75,0),(1.5,3),(2,2),(2.5,1),(3.25,2),(3.5,1)],[(0,0),(.75,0),(1.5,2),(2,1),(2.75,0),(3.25,1)],[(0,4),(.5,5),(1,4),(1.5,3),(2,2),(2.5,1),(3,1),(3.5,2)]]
    for c in range(0,B-2):
        s=c//8
        if s in(5,) and c%8<4: continue
        for q,i in mel[c%4]:
            M.poe('sino_vaca',cowbell(fr[i],.34,2.0,R.normal(0,.03)),c*4+q,.26*(1 if q%1==0 else .82),.12,.002)
            if s in(2,3,6,7): M.poe('sino_vaca',cowbell(fr[i]+12,.2,1.6),c*4+q,.07,-.3,.002)
    esc=[(N('F#3'),N('A3'),N('C#4')),(N('G3'),N('B3'),N('D4'))]
    for c in range(0,B-2,2):
        M.poe('pad',pad(esc[(c//2)%2 if c%8>=4 else 0],8*M.b,900,.8,.55),c*4,.34)
    for c in range(0,B-2,4): M.poe('sino',sino(N('C#5'),2.6,1.41,2.0,-14),c*4+0,.10,-.35); M.poe('sino',sino(N('D5'),2.6,1.41,2.0,-14),c*4+10,.10,.35)
    p8=[[(0,0,1.4),(1.5,0,.5),(2.5,0,1.5)],[(0,0,1.4),(1.75,0,.7),(2.75,1,1.2)],[(0,0,1.4),(1.5,0,.5),(2.5,0,1.5)],[(0,-4,1.4),(1.5,-2,.9),(2.5,1,.9,(.35,0,.25)),(3.5,0,.5)]]
    k=[[0,1.5,2.5],[0,1.75,2.75],[0,1.5,2.5],[0,1.5,2.5,3.5]]
    for a,b in((8,40),(44,B-2)): grave(M,a,b,p8,raiz,3.4,.6); bumbo(M,a,b,k,.62,d=.24,dr=2.4); caixa(M,a,b,clap(),(1,3) if False else (2,),.5,extra=((3.5,.45),(3.75,.55))); chimbal(M,a,b,.25,((1.5,3),(3.5,3)),.13,3,1.3)
    chimbal(M,4,8,.5,(),.1,4,1.3); vira(M,7,clap(),.32); vira(M,43,clap(),.34)
    corta(M,['808','kick'],23*4+2,24*4); sobe(M,8); sobe(M,44); impacto(M,8); impacto(M,44)
    mel_=reverb(eco(M.c['sino_vaca'],.75*M.b,.4,.22),1.6,.16); pd=reverb(M.c['pad']+M.c['sino'],3.2,.4)
    x=M.bombeia(mel_+pd,.45)+M.c['808']+M.c['kick']*1.05+reverb(M.c['caixa'],.9,.12)+M.c['hat']+reverb(M.c['ar'],2.5,.3)
    x=fita(x,.0016,.0004,9800,.0022,1.5)+vinil(M.n,.03); return x,-10.5,1.5,0,'Fita 94'

def marginal(): # phonk de arrancada
    B=76; M=Mesa(152,B); raiz=N('E1'); ec=[N('E4')+i for i in(0,1,4,5,7,8,10,12)] # frigio dominante
    A=[(0,0),(.5,0),(1,2),(1.5,1),(2,0),(2.75,1),(3.5,1)]; Bq=[(0,0),(.5,0),(1,3),(1.5,2),(2,1),(2.75,2),(3.5,1)]; C=[(0,4),(.5,4),(1,5),(1.5,4),(2,3),(2.5,2),(3,1),(3.5,2)]; D=[(0,0),(.5,0),(1,2),(1.5,1),(2,0),(2.5,-1),(3,0)]
    mel=[A,A,Bq,D,A,A,Bq,C]
    for c in range(0,B-2):
        if 36<=c<40: continue
        for q,i in mel[c%8]:
            m=ec[i] if i>=0 else N('D4')
            M.poe('vaca',cowbell(m,.3,3.4),c*4+q,.3 if q%1==0 else .25,.0,.0008)
            if (16<=c<36) or c>=56: M.poe('vaca2',cowbell(m+12,.22,2.6),c*4+q,.10,.45); M.poe('vaca2',cowbell(m-12,.34,2.6),c*4+q,.13,-.45)
    pb=[[(.5,0,.45),(1.5,0,.45),(2.5,0,.45),(3.5,0,.45)]]*3+[[(.5,1,.45),(1.5,1,.45),(2.5,4,.45),(3.5,1,.45)]]
    for a,b in((8,36),(40,B-2)):
        grave(M,a,b,pb,raiz+12,4.6,.40); bumbo(M,a,b,[[0,1,2,3]],.85,f0=210,f1=50,d=.26,dr=3.4,cl=.6); caixa(M,a,b,clap(),(1,3),.36); caixa(M,a,b,snare(200,1.1),(1,3),.26,'caixa2'); chimbal(M,a,b,.25,(),.10,5,1.6)
        for c in range(a,b):
            for q in(.5,1.5,2.5,3.5): M.poe('hat',aberto(.18),c*4+q,.12,.1)
    for c in range(36,40):
        for q,i in mel[c%8]: M.poe('vaca2',cowbell(ec[max(i,0)],.5,1.2),c*4+q,.2)
    for c in range(0,B-2,4): M.poe('pad',pad((N('E3'),N('B3'),N('F4') if c%8==4 else N('E4')),16*M.b,1300,1.2,.5),c*4,.26)
    for c in(8,40): sobe(M,c,8,.16); impacto(M,c,.45); vira(M,c-1,snare(),.34,16)
    corta(M,['808','kick','hat','caixa','caixa2'],27*4+3,28*4); corta(M,['808','kick','hat','caixa','caixa2'],55*4+2,56*4)
    v=M.c['vaca']; intro=int(M.t(32)*SR); lp=filt(v,'low',1500); w=np.clip(np.arange(M.n)/intro,0,1)[:,None]**2; v=lp*(1-w)*1.2+v*w
    v=reverb(eco(v+M.c['vaca2'],.75*M.b,.35,.16),1.2,.14); x=M.bombeia(v,.55,.1)+M.bombeia(M.c['808'],.85,.09)*1.1+M.c['kick']+reverb(M.c['caixa']+M.c['caixa2'],.7,.1)+M.c['hat']+M.bombeia(reverb(M.c['pad'],3,.35),.6)+reverb(M.c['ar'],2,.3)
    x=sat(x*1.15,1.5); x=fita(x,.0004,.0001,14500,.0008,1.25); return x,-8.5,1.0,.5,'Marginal, 4 da Manhã'

def porao(): # trap de porao, 808 estourado
    B=66; M=Mesa(140,B); raiz=N('D1')+12
    mel=[[('D5',0),('F5',.5),('A5',1),('G#5',1.5),('F5',2.5),('E5',3)],[('D5',0),('F5',.5),('A5',1),('A#5',1.5),('A5',2.5),('F5',3.25)],[('D5',0),('F5',.5),('A5',1),('G#5',1.5),('F5',2.5),('E5',3)],[('C#5',0),('E5',.75),('G5',1.5),('F5',2.25),('E5',3)]]
    ac=[('D3','A3','D4','F4'),('D3','A3','D4','F4'),('A#2','F3','A#3','D4'),('A2','E3','A3','C#4')]
    for c in range(B-2):
        if c%8==7 and c>40: pass
        for n,q in mel[c%4]:
            M.poe('cx',caixinha(N(n),1.7),c*4+q,.21,.18*np.sin(q*2),.002); M.poe('cx',sino(N(n)-12,1.8,2.0,1.4,9),c*4+q,.10,-.25)
        M.poe('pad',pad([N(n) for n in ac[c%4]],4*M.b,800,.35,.7),c*4,.42)
        if c>=24 and c%2==0: M.poe('pad',pad([N('D5')+(0 if c%4==0 else -1)],8*M.b,2200,1.5,.8),c*4,.12)
    p=[[(0,0,1.7),(1.75,0,.7),(2.75,0,1.2)],[(0,0,1.2),(1.25,0,.5),(2.5,0,.8,(.3,12,.18)),(3.5,0,.5)],[(0,-4,1.7),(1.75,-4,.7),(2.75,-4,1.2)],[(0,-5,1.4),(1.5,-5,.9),(2.5,-1,.7),(3.25,-1,.75,(.3,0,.3))]]
    k=[[0,1.75,2.75],[0,1.25,2.5,3.5],[0,1.75,2.75],[0,1.5,2.5,3.25]]
    for a,b in((8,40),(48,B-2)):
        grave(M,a,b,p,raiz,6.0,.60,.8); bumbo(M,a,b,k,.55,d=.2,dr=2.6,cl=.5); caixa(M,a,b,snare(178,1.15,.3),(2,),.55); caixa(M,a,b,clap(),(2,),.24,'caixa2'); chimbal(M,a,b,.5,((1.5,3),(3.5,6),(2.5,4)),.17,8,1.6,(2.5,))
    chimbal(M,4,8,.5,((3.5,6),),.10,9); chimbal(M,44,48,.5,((3.5,6),),.10,9)
    for c in(8,48): sobe(M,c,4,.13); impacto(M,c,.5); vira(M,c-1,snare(178),.28,8)
    corta(M,['808','kick'],15*4+2,16*4); corta(M,['808','kick','hat'],31*4+2,32*4)
    ml=reverb(eco(M.c['cx'],.75*M.b,.45,.25),2.6,.32); pd=reverb(M.c['pad'],4,.42)
    g=M.c['808']; g=sat(g*1.6,2.0)*.62; x=M.bombeia(ml+pd,.4)+g+M.c['kick']+reverb(M.c['caixa']+M.c['caixa2'],1.3,.16)+M.c['hat']+reverb(M.c['ar'],3,.35)
    x=fita(x,.0012,.0003,10500,.0016,1.45)+vinil(M.n,.018); return x,-9.0,1.8,0,'Porão'

def elevador(): # trap sombrio com guitarra afogada
    B=64; M=Mesa(128,B); raiz=N('C#1')+12
    r=[[('C#3',0),('G#3',.5),('E4',1),('D#4',1.5),('G#3',2),('C#4',2.5),('E4',3),('D#4',3.5)],[('A2',0),('E3',.5),('C#4',1),('E4',1.5),('B3',2),('E3',2.5),('C#4',3),('B3',3.5)],[('F#2',0),('C#3',.5),('A3',1),('G#3',1.5),('F#3',2),('C#3',2.5),('A3',3),('G#3',3.5)],[('G#2',0),('D#3',.5),('C4',1),('D#4',1.5),('F#4',2),('G#3',2.5),('D#3',3),('C4',3.5)]]
    for c in range(B-2):
        for n,q in r[c%4]: M.poe('g',guitarra(N(n),1.25*M.b*2,.5+.12*(q%2==0)),c*4+q,.34,-.15+.3*(q%1),.004)
        if c>=16 and c%4 in(0,1) and not 40<=c<44: M.poe('s',sino(N(['G#5','E5'][c%4]),3,1.41,1.8,12),c*4+1.5,.09,.4)
        if c%4==0: 
            for j,a in enumerate((('C#3','G#3','E4'),('A2','E3','C#4'),('F#2','C#3','A3'),('G#2','D#3','C4'))): M.poe('pad',pad([N(n) for n in a],4*M.b,600,.6,.35),(c+j)*4,.24)
    p=[[(0,0,2.2),(2.5,0,1.4,(.8,-4,.4))],[(0,-4,1.7),(1.75,-4,.6),(2.75,-4,1.2)],[(0,5,2.2),(2.5,5,1.4)],[(0,7,1.4),(1.5,7,.9,(.4,-5,.3)),(2.75,-5,1.2)]]
    k=[[0,2.5],[0,1.75,2.75],[0,2.5],[0,1.5,2.75]]
    for a,b in((8,40),(44,B-2)):
        grave(M,a,b,p,raiz,3.6,.6,.8); bumbo(M,a,b,k,.5,d=.2,dr=2.2); caixa(M,a,b,snare(165,.95,.3),(2,),.5); caixa(M,a,b,rim(),(3.25,),.3,'caixa2'); chimbal(M,a,b,.5,((.5,3),(3.5,4),(1.5,3)),.16,11,1.5)
    for c in(8,44): sobe(M,c,4,.11); impacto(M,c,.45)
    corta(M,['808','kick'],23*4+2.5,24*4)
    g=fx(M.c['g'],Chorus(.6,.35,9,.1,.4)); g=filt(g,'low',2600); i=np.arange(M.n)/SR; g=g*(1-.12*(1+np.sin(2*np.pi*(1/(2*M.b))*i))/2)[:,None]
    g=reverb(eco(g,1.5*M.b,.4,.22,1800),3,.32); x=M.bombeia(g+reverb(M.c['pad']+M.c['s'],3.6,.4),.35)+M.c['808']+M.c['kick']+reverb(M.c['caixa']+M.c['caixa2'],1.2,.15)+M.c['hat']+reverb(M.c['ar'],3,.3)
    x=fita(x,.0022,.0004,9500,.0016,1.3)+vinil(M.n,.022); return x,-10,2.2,0,'Elevador Parado'

def quarto_14(): # trap emo, guitarra limpa
    B=70; M=Mesa(144,B); raiz=N('E1')+12
    r=[[('E3',0),('B3',.5),('G4',1),('F#4',1.5),('B3',2),('E4',2.5),('G4',3),('B4',3.5)],[('C3',0),('G3',.5),('E4',1),('B4',1.5),('G4',2),('E4',2.5),('D4',3),('E4',3.5)],[('G2',0),('D3',.5),('B3',1),('D4',1.5),('A4',2),('G4',2.5),('D4',3),('B3',3.5)],[('F#2',0),('D3',.5),('A3',1),('D4',1.5),('F#4',2),('E4',2.5),('D4',3),('A3',3.5)]]
    solo=[[('B4',0,1.5),('D5',1.5,.5),('B4',2,1),('A4',3,1)],[('G4',0,2.5),('A4',2.5,.5),('B4',3,1)],[('D5',0,1.5),('E5',1.5,.5),('D5',2,1),('B4',3,1)],[('A4',0,2),('F#4',2,1),('G4',3,1)]]
    for c in range(B-2):
        for n,q in r[c%4]: M.poe('g',guitarra(N(n),1.6*M.b*1.6,.72+.2*(q%2==0)+R.normal(0,.04)),c*4+q,.36,-.3,.004)
        if 24<=c<40 or c>=52:
            for n,q,d in solo[c%4]: M.poe('g2',guitarra(N(n),d*M.b+.2,.95),c*4+q,.30,.35,.006)
        if c>=8 and c%4==0:
            for j,a in enumerate((('E3','G3','B3'),('C3','G3','E4'),('G3','B3','D4'),('D3','F#3','A3'))): M.poe('pad',pad([N(n) for n in a],4*M.b,1400,.5,.15),(c+j)*4,.2)
    p=[[(0,0,1.9),(2,0,.6),(2.75,0,1.2)],[(0,-4,1.9),(2.5,-4,1.4)],[(0,3,1.9),(2,3,.6),(2.75,3,1.2)],[(0,-2,1.4),(1.5,-2,.9),(2.75,2,1.2,(.5,0,.4))]]
    k=[[0,2.75],[0,2.5],[0,2.75],[0,1.5,2.75]]
    for a,b in((8,40),(48,B-2)):
        grave(M,a,b,p,raiz,1.9,.58,.7); bumbo(M,a,b,k,.6,d=.22); caixa(M,a,b,snare(205,.9,.24),(2,),.46); caixa(M,a,b,clap(),(2,),.26,'caixa2',((3.75,.6),)); chimbal(M,a,b,.5,((1.5,3),(3.5,4),(.5,3)),.16,14,1.65,(1.5,))
    chimbal(M,44,48,.5,((3.5,4),),.10,3)
    for c in(8,48): sobe(M,c,4,.09); impacto(M,c,.28); vira(M,c-1,clap(),.2,4)
    corta(M,['808','kick'],23*4+2,24*4); corta(M,['g'],7*4+3.5,8*4,.25)
    g=1.35*fx(M.c['g'],HighpassFilter(110),Chorus(.9,.28,8,.08,.38),Compressor(-20,2.5,8,120)); g2=fx(M.c['g2'],HighpassFilter(180),Chorus(.7,.3,9,.1,.4),Compressor(-22,3,6,120)); g2=sat(g2*2.2,1.6)*.42
    mel=reverb(eco(g+g2,.75*M.b,.38,.2,3200),2.4,.27); x=M.bombeia(mel+reverb(M.c['pad'],3,.35),.3)+M.c['808']+M.c['kick']+reverb(M.c['caixa']+M.c['caixa2'],1.1,.14)+M.c['hat']+reverb(M.c['ar'],2.5,.3)
    x=fita(x,.0010,.0002,13500,.0009,1.2)+vinil(M.n,.010); return x,-10,2.5,0,'Quarto dos Fundos'

def chuva(): # trap emo mais lento, duas guitarras
    B=60; M=Mesa(124,B); raiz=N('B1')-12+12
    r=[[('G2',0),('D3',.5),('B3',1),('F#4',1.75),('D4',2.5),('B3',3)],[('A2',0),('E3',.5),('C#4',1),('E4',1.75),('B3',2.5),('A3',3),('E4',3.5)],[('B2',0),('F#3',.5),('D4',1),('C#4',1.75),('F#3',2.5),('D4',3)],[('B2',0),('F#3',.5),('D4',1),('F#4',1.75),('E4',2.5),('C#4',3),('A3',3.5)]]
    for c in range(B-2):
        for n,q in r[c%4]: M.poe('g',guitarra(N(n),2.6*M.b,.6+.15*(q==0)),c*4+q,.38,-.25,.005)
        if c>=16 and not 36<=c<40:
            for n,q in [[('D5',0),('B4',.75),('F#5',1.5)],[('E5',0),('C#5',.75),('B4',1.5)],[('F#5',0),('D5',.75),('C#5',1.5)],[('B4',0),('D5',.75),('F#5',1.5),('E5',2.5)]][c%4]: M.poe('p',pluck(N(n),1.8,2200),c*4+q,.17,.35,.004)
        if c%4==0:
            for j,a in enumerate((('G2','D3','B3'),('A2','E3','C#4'),('B2','F#3','D4'),('B2','F#3','D4'))): M.poe('pad',pad([N(n) for n in a],4*M.b,1000,.8,.3),(c+j)*4,.24)
    p=[[(0,-4,2.4),(2.5,-4,1.4)],[(0,-2,2.4),(2.75,-2,1.2,(.6,0,.4))],[(0,0,2.4),(2.5,0,1.4)],[(0,0,1.7),(1.75,0,.7),(2.75,0,1.2,(.6,-4,.4))]]
    k=[[0,2.5],[0,.75,2.75],[0,2.5],[0,1.75,2.75]]
    for a,b in((8,36),(40,B-2)):
        grave(M,a,b,p,raiz,1.7,.58,.6); bumbo(M,a,b,k,.55,d=.22,dr=1.6); caixa(M,a,b,snare(175,.8,.28),(2,),.42); caixa(M,a,b,rim(),(1.25,3.5),.22,'caixa2'); chimbal(M,a,b,.5,((1.5,3),(3.5,3)),.14,21,1.45)
    for c in(8,40): sobe(M,c,4,.08); impacto(M,c,.25)
    n=filt(R.normal(0,1,(M.n,2)),'band',[700,7000],1)*.010; i=np.arange(M.n)/SR; n*=(1+.35*np.sin(2*np.pi*.07*i))[:,None]
    g=1.35*fx(M.c['g'],HighpassFilter(90),Chorus(.5,.35,10,.12,.45),Compressor(-20,2.5,8,120)); mel=reverb(eco(g+M.c['p'],1.5*M.b,.42,.26,2600),3.2,.34)
    x=M.bombeia(mel+reverb(M.c['pad'],3.6,.4),.3)+M.c['808']+M.c['kick']+reverb(M.c['caixa']+M.c['caixa2'],1.4,.18)+M.c['hat']+reverb(M.c['ar'],3,.3)+n
    x=fita(x,.0018,.0003,11000,.0009,1.2)+vinil(M.n,.014); return x,-10.5,2.5,0,'Chuva no Vidro'

def some(): # melodico triste, sintetizador
    B=70; M=Mesa(146,B); raiz=N('D1')+12
    mel=[[('A4',0),('F4',.5),('A4',1),('D5',1.5),('A4',2.5),('F4',3)],[('A4',0),('E4',.5),('A4',1),('C5',1.5),('G4',2.5),('E4',3.25)],[('F4',0),('D4',.5),('F4',1),('A4',1.5),('G4',2.5),('F4',3)],[('G4',0),('D4',.5),('G4',1),('A#4',1.5),('A4',2.5),('G4',3.25)]]
    ac=(('D3','A3','F4','C4'),('A2','E3','C4','G3'),('A#2','F3','D4','A3'),('G2','D3','A#3','F4'))
    for c in range(B-2):
        if not 40<=c<44:
            for n,q in mel[c%4]: M.poe('p',pluck(N(n)+12,1.3,3000),c*4+q,.22,.0,.003); M.poe('p',caixinha(N(n)+12,1.2),c*4+q,.07,.3)
        for j,n in enumerate(ac[c%4]): M.poe('pi',pluck(N(n),4*M.b*.9,900),c*4+j*.03,.17,-.3+.2*j); M.poe('pi',pluck(N(n),2*M.b,900),c*4+2.5+j*.02,.11,-.3+.2*j)
        if c>=24 and c%4 in(1,3): M.poe('s',sino(N(['G5','D5'][c%4//2]),2.5,2.0,1.0,6),c*4+3.5,.08,.45)
    p=[[(0,0,1.7),(1.75,0,.6),(2.5,0,1.4)],[(0,-5,1.7),(2.5,-5,1.4)],[(0,-4,1.7),(1.75,-4,.6),(2.5,-4,1.4)],[(0,5,1.7),(1.75,5,.6),(2.75,5,1.2,(.4,0,.5))]]
    k=[[0,1.75,2.5],[0,2.5],[0,1.75,2.5],[0,1.75,2.75]]
    for a,b in((8,40),(44,B-2)):
        grave(M,a,b,p,raiz,1.6,.6,.8); bumbo(M,a,b,k,.52,d=.2,dr=1.6); caixa(M,a,b,clap(),(2,),.46); caixa(M,a,b,rim(),(3.5,),.22,'caixa2'); chimbal(M,a,b,.5,((3.5,3),(1.5,4),(2.5,3)),.15,31,1.7,(3,))
    for c in(8,44): sobe(M,c,4,.08); impacto(M,c,.25)
    corta(M,['808','kick','hat'],23*4+2,24*4)
    mel_=fx(M.c['p']+M.c['pi']+M.c.get('s',0),Chorus(.8,.3,8,.1,.35)); mel_=reverb(eco(mel_,.75*M.b,.4,.24,2800),2.6,.30); x=M.bombeia(mel_,.35)+M.c['808']+M.c['kick']+reverb(M.c['caixa']+M.c['caixa2'],1.0,.14)+M.c['hat']+reverb(M.c['ar'],2.5,.3)
    x=fita(x,.0030,.0005,9800,.0012,1.25)+vinil(M.n,.014); return x,-10.5,2.0,0,'Visto por Último'

def catraca(): # sonhador, nuvem
    B=66; M=Mesa(136,B); raiz=N('F#1')
    ac=(('D3','A3','F#4','C#5'),('E3','B3','G#4','D5'),('F#3','C#4','E4','A4'),('C#3','G#3','E4','B4'))
    arp=[(0,3),(.5,2),(1,1),(1.75,3),(2.5,2),(3,1),(3.5,2)]
    for c in range(B-2):
        a=[N(n) for n in ac[c%4]]; M.poe('pad',pad(a,4*M.b,1700,.7,.35),c*4,.42)
        for q,i in arp: M.poe('s',sino(a[i]+12,2.2,2.0,.9+.5*(c>=24),R.normal(0,4)),c*4+q,.15,.4*np.sin(q*1.7),.003)
        if c>=16 and not 40<=c<44:
            for n,q in [[('C#6',0),('A5',1.5)],[('B5',0),('G#5',1.5)],[('A5',0),('C#6',1.5),('E6',2.5)],[('B5',0),('G#5',1.5)]][c%4]: M.poe('v',pad([N(n)-12],1.4*M.b,2600,.08,.75),c*4+q,.17)
    p=[[(0,8,1.9),(2.5,8,1.4)],[(0,10,1.4),(1.5,10,.8),(2.75,10,1.2)],[(0,12,1.9),(2.5,12,1.4)],[(0,7,1.4),(1.75,7,.8),(2.75,7,1.2,(.5,0,.4))]]
    k=[[0,2.5],[0,1.5,2.75],[0,2.5],[0,1.75,2.75]]
    for a,b in((8,40),(44,B-2)):
        grave(M,a,b,p,raiz,2.4,.6,.8); bumbo(M,a,b,k,.55,d=.22); caixa(M,a,b,snare(210,.9),(2,),.40); caixa(M,a,b,clap(),(2,),.26,'caixa2',((3.5,.5),(3.75,.6))); chimbal(M,a,b,.5,((1.5,3),(3.5,6),(.5,4)),.16,41,1.6,(2.5,))
    for c in(8,44): sobe(M,c,8,.10); impacto(M,c,.3)
    corta(M,['808','kick'],23*4+2,24*4)
    mel=reverb(eco(M.c['s']+M.c['v'],.75*M.b,.45,.28,3600),3.6,.40)+reverb(M.c['pad'],4,.42); x=M.bombeia(mel,.45)+M.c['808']+M.c['kick']+reverb(M.c['caixa']+M.c['caixa2'],1.3,.17)+M.c['hat']+reverb(M.c['ar'],3,.35)
    x=fita(x,.0014,.0003,12500,.0009,1.25)+vinil(M.n,.010); return x,-10,2.0,0,'Última Catraca'
TODAS=dict(fita_94=fita_94,marginal=marginal,porao=porao,elevador=elevador,quarto_14=quarto_14,chuva=chuva,some=some,catraca=catraca)
if __name__=='__main__':
    os.makedirs('saida',exist_ok=True)
    for n in (sys.argv[1:] or TODAS):
        x,alvo,br,gr,tit=TODAS[n](); x=x/np.abs(x).max()*.9; y,l=mestre(x,-11.5,br,gr,dict(chuva=5,elevador=5,marginal=4,quarto_14=2,porao=2).get(n,1)); f=np.nonzero(np.abs(y).max(1)>1e-3)[0][-1]; y=y[:f+1]; salva('saida/'+n,y,tit); print(n,tit,'%.0fs'%(len(y)/SR),'LUFS %.1f'%l,flush=True)
