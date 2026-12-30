# Radio Subsolo, segunda versao: linguagem de radio de verdade. Nunca duas musicas coladas.
from radio import *
import radio as RD
from boombap2 import *
Z='/home/claude/beats/voz2/'
def corte(arq,a,b=None):
    x=abre(Z+arq+'.mp3'); x=x[int(a*SR):int(b*SR) if b else None]; m=np.abs(x).max(1)>.010; i=np.nonzero(m)[0]; return x[max(0,i[0]-int(.02*SR)):i[-1]+int(.10*SR)]
def trata(x,tipo='mic',alvo=-15.):
    x=np.repeat(x.mean(1)[:,None],2,1); x=x/np.abs(x).max()*.8
    if tipo=='mic': x=fx(x,HighpassFilter(80),LowShelfFilter(170,4),PeakFilter(420,-2.5,.9),PeakFilter(4200,3.5,.8),HighShelfFilter(9000,2),Compressor(-26,4.5,3,80),Compressor(-14,6,1,50)); x=sat(x/np.abs(x).max()*.9,1.5)
    if tipo=='fone': x=fx(x,HighpassFilter(380),HighpassFilter(300),LowpassFilter(3100),LowpassFilter(3300),PeakFilter(1500,5,.8),Compressor(-26,5,3,80)); x=sat(x/np.abs(x).max(),3.); x=x+np.repeat(filt(R.normal(0,1,len(x)),'band',[500,2800])[:,None],2,1)*.012
    if tipo=='anuncio': x=fx(x,HighpassFilter(110),PeakFilter(3000,3,.8),HighShelfFilter(8000,3),Compressor(-26,6,2,60)); x=sat(x/np.abs(x).max()*.9,1.7)
    if tipo=='trailer': # voz padrao: grossa, larga, com cauda
        lo=np.interp(np.arange(len(x)),np.arange(len(x)),x[:,0]); x=fx(x,HighpassFilter(70),LowShelfFilter(160,6),PeakFilter(3500,4,.8),HighShelfFilter(8000,3),Compressor(-28,6,2,70)); x=sat(x/np.abs(x).max(),2.); k=int(.013*SR); l=np.pad(x[:,0],(0,k)); r=np.pad(x[:,1],(k,0)); x=np.stack([l,r],1)*.35+np.pad(x,((0,k),(0,0)))*.8; x=np.vstack([x,np.zeros((int(1.6*SR),2))]); x=x+reverb(eco(x,.28,.3,.35,3500),1.6,.6,.5,seed=9)*.18
    if tipo=='sussurro': x=fx(x,HighpassFilter(140),HighShelfFilter(6000,5),Compressor(-30,6,2,60)); x=np.vstack([x,np.zeros((int(2.4*SR),2))]); x=reverb(eco(x,.36,.5,.5,5000),2.4,.32)
    return fim(nivel(x,alvo),25)
# --- efeitos, todos sintetizados aqui
def env(n,a,b): e=np.ones(n); i=int(a*SR); j=int(b*SR); e[:i]=np.linspace(0,1,i)**2 if i else 1; e[-j:]*=np.linspace(1,0,j)**2; return e
def varre(d,f0_,f1_,g=.5,sobe_=True):
    n=int(d*SR); r=R.normal(0,1,n); y=np.zeros(n); P=24; h=n//P
    for k in range(P+1):
        c=f0_*(f1_/f0_)**(k/P); w=np.zeros(n); a=max(0,(k-1)*h); b=min(n,(k+1)*h); w[a:b]=np.hanning(b-a) if b-a>1 else 0; y+=filt(r,'band',[c*.75,min(c*1.33,20000)])*w
    y=y/np.abs(y).max(); e=np.linspace(0,1,n)**2.2 if sobe_ else np.linspace(1,0,n)**2.2; p=np.linspace(-.8,.8,n); a=(p+1)*np.pi/4; y=y*e*g; return fim(np.stack([y*np.cos(a),y*np.sin(a)],1)*1.41,12)
def bomba(g=.7): t=T(2.6); x=np.sin(2*np.pi*np.cumsum(33+95*np.exp(-t*7))/SR)*np.exp(-t*1.7); c=filt(R.normal(0,1,len(t)),'low',3500)*np.exp(-t*7)*.35; return reverb(est(fim(sat(x+c,1.6),200)*g),1.8,.22)
def risca(v,d=.95): # disc-jockey riscando a propria vinheta
    s=v.mean(1); s=s/np.abs(s).max(); L=min(len(s)-1,int(.62*SR)); t=np.arange(int(d*SR))/SR; pts=[(0,0),(.10,.55),(.20,.05),(.30,.6),(.38,.1),(.45,.55),(.52,.12),(.58,.5),(.70,.0),(.82,.75),(d,.0)]
    pos=np.interp(t,*zip(*pts)); pos=filt(pos,'low',28,1)*L; vel=np.abs(np.gradient(pos)); y=np.interp(pos,np.arange(len(s)),s)*np.clip(vel*2.2,0,1); y+=filt(R.normal(0,1,len(t)),'band',[900,5000])*np.clip(vel,0,1.6)*.05; return est(fim(sat(filt(y,'high',160),2.),20)*.5)
def logo(alto=1.): # assinatura da radio: tres notas, sempre iguais
    x=np.zeros((int(3.4*SR),2))
    def p(y,t,g): i=int(t*SR); y=y if y.ndim==2 else est(y); k=min(len(y),len(x)-i); x[i:i+k]+=y[:k]*g
    for t,m in((0,'D2'),(.21,'F2'),(.42,'A#1')): p(BAIXO(N(m),1.2 if m=='A#1' else .3,1.),t,.8); p(PIANO(N(m)+24,.9,1.),t,.45); p(PIANO(N(m)+36,.9,1.),t,.25)
    p(kick(),0,.5); p(snare(),.42,.35); return nivel(reverb(fim(x,600),1.4,.2),-19+20*np.log10(alto))
def sinta(d): # chiado de sintonia com estacoes que passam
    n=int(d*SR); t=np.arange(n)/SR; r=filt(R.normal(0,1,n),'band',[500,6500]); a=.55+.45*np.sin(2*np.pi*.9*t+1.1*np.sin(2*np.pi*2.3*t)); ap=np.sin(2*np.pi*np.cumsum(900+700*np.sin(2*np.pi*.55*t)+300*np.sin(2*np.pi*1.7*t))/SR)*np.clip(np.sin(2*np.pi*.8*t),0,1)**3; return est(r*a*.10+ap*.05)
def estacao(p,ini,d): x=abre(p); x=x[int(ini*SR):int((ini+d)*SR)]; x=np.repeat(x.mean(1)[:,None],2,1); x=fx(x,HighpassFilter(450),LowpassFilter(3000),LowpassFilter(3200)); x=nivel(x,-21); n=len(x); return x*np.hanning(n)[:,None]**.6
def toque(): # telefone de mesa velho, campainha de sino
    d=1.05; t=T(d); q=np.floor(t*21); x=np.zeros(len(t)); dt=t-q/21; al=(q%2)
    for f,g in((1210,1),(2790,.55),(4320,.3),(6050,.15)): x+=g*np.sin(2*np.pi*f*t)*np.where(al==0,1,.25)*np.exp(-dt*9)
    for f,g in((1435,1),(3240,.5),(5030,.28)): x+=g*np.sin(2*np.pi*f*t)*np.where(al==1,1,.25)*np.exp(-dt*9)
    x+=filt(R.normal(0,1,len(t)),'high',3000)*np.exp(-dt*160)*.5; x=np.concatenate([x,x[-1]*0*T(.9)]); c=T(.9); x[int(d*SR):int(d*SR)+len(c)]+=(np.sin(2*np.pi*1210*c)+.8*np.sin(2*np.pi*1435*c)+.3*np.sin(2*np.pi*2790*c))*np.exp(-c*5)*.6; return nivel(reverb(est(filt(x,'low',6500)),.5,.18,.5),-21.5)
def clique(g=.35): t=T(.16); x=filt(R.normal(0,1,len(t)),'band',[300,4000])*(np.exp(-t*90)+.6*np.where(t>.06,np.exp(-(t-.06)*110),0)); return est(fim(x)*g)
def tu(n=4): o=T(.25); a=np.sin(2*np.pi*425*o)*env(len(o),.008,.008)**1; y=np.concatenate([np.concatenate([a,a*0]) for _ in range(n)]); return est(sat(y,1.5)*.07)
def pip(): a=T(.12); b=T(.55); s=np.zeros(int(.88*SR)); y=np.concatenate([np.concatenate([np.sin(2*np.pi*1000*a)*env(len(a),.004,.01),s]) for _ in range(3)]+[np.sin(2*np.pi*1000*b)*env(len(b),.004,.02)]); return est(y*.10)
# --- trilhas dos comerciais e da noticia
def trilha_ferro(seg):
    B=int(np.ceil(seg/(4*60/168)))+2; M=Mesa(168,B,0)
    for c in range(B-1):
        r=N(('E2','E2','G2','F2')[c%4])
        for q in np.arange(0,4,.5):
            for n in(r,r+7,r+12): M.poe('g',guitarra(n,.16,1.,5),c*4+q,.5)
        for q in(0,.5,2,2.5): M.poe('k',kick(),c*4+q,.7)
        for q in(1,3): M.poe('s',snare(),c*4+q,.6); M.poe('s',clap(),c*4+q,.3)
        for q in range(8): M.poe('h',hat(),c*4+q/2,.12)
    g=fx(sat(fx(M.c['g'],HighpassFilter(120))*6,3.5),PeakFilter(800,3,.7),LowpassFilter(5200)); g=g/np.abs(g).max()*.45; return nivel((g+M.c['k']*.6+M.c['s']*.5+M.c['h'])[:int(seg*SR)+SR],-20.5)
def trilha_colchao(seg):
    B=int(np.ceil(seg/(3*60/76)))+2; M=Mesa(76,B,0)
    for c in range(int(B*3/4)+2):
        a=(('F3','A3','C4','E4'),('D3','F3','A3','C4'),('A#2','D3','F3','A3'),('C3','E3','G3','A#3'))[c%4]
        for k,n in enumerate(a+(a[2],a[1])):
            if c*3+k*.5<B*4: M.poe('m',HARPA(N(n)+12,1.4,.8),c*3+k*.5,.35,(-.3,.3)[k%2])
        for n in a: M.poe('m',VSUS(N(n)+12,2.4,.5),c*3,.10)
    return nivel(reverb(M.c['m'],2.4,.3)[:int(seg*SR)+SR],-24)
def trilha_news(seg):
    B=int(np.ceil(seg/(4*60/126)))+2; M=Mesa(126,B,0)
    for c in range(B-1):
        r=('D3','D3','A#2','C3')[c%4]
        for q in np.arange(0,4,.5): M.poe('c',CELOS(N(r)+(12 if q%2==1.5 else 0),.2,1.),c*4+q,.5)
        for q in np.arange(0,4,.25): M.poe('t',rim(),c*4+q,.05+.04*(q%1==0))
        M.poe('b',BAIXO(N(r)-12,.5,1.),c*4,.7); M.poe('b',BAIXO(N(r)-12,.3,1.),c*4+2.5,.5)
    return nivel(sum(M.c.values())[:int(seg*SR)+SR],-24)
def chamada_news(): # golpe de abertura
    M=Mesa(126,3,0)
    for q,ns in((0,('D3','A3','D4','F4')),(.75,('D3','A3','D4','F4')),(1.5,('C3','G3','C4','E4')),(2,('D3','A3','D4','F4','A4'))):
        for n in ns: M.poe('m',CELOS(N(n),.3,1.),q,.5); M.poe('m',PIANO(N(n),.5,1.),q,.35)
        M.poe('m',PIANO(N(ns[0])-12,.8,1.),q,.5); M.poe('m',snare(),q,.25)
    M.poe('m',kick(),2,.6); return nivel(reverb(M.c['m'][:int(3.2*SR)],1.4,.18),-18)
def musica(p,ate,entra_=0.,sai=3.5,alvo=-14.5,de=0.):
    x,_=sf.read(p); x=nivel(x,alvo)[int(de*SR):int((de+ate)*SR)]
    if entra_: k=int(entra_*SR); x[:k]*=(np.linspace(0,1,k)**1.4)[:,None]
    return apaga(x,sai)
