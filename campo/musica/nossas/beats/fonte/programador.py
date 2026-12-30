# O programador: monta a radio sem fim. As mesmas regras vao para o jogo (Sistemas).
import random
from radio_zac import *
from glob import glob as gl
PASTA={**{n:('phonk2/'+n,b,i) for n,b,i in(('retrovisor',132,4),('giro',160,8),('cinzeiro',126,4),('pisca',154,8),('posto',138,4),('radar',134,4))},**{n:('phonk3/'+n,b,i) for n,b,i in(('ponto_morto',128,4),('farol_baixo',122,4),('viaduto',134,4),('placa_fria',130,4),('acostamento',118,4),('vidro_fume',126,4),('marcha_lenta',112,4),('embreagem',158,8),('ladeira',150,8),('oleo',162,8),('cambio_seco',146,8),('quebra_mola',140,4),('retorno',154,8),('ultima_saida',144,8))},'fita_94':('saida/fita_94',136,4),'marginal':('saida/marginal',152,8),'boca':('seca/boca',140,2),'contramao':('seca/contramao',156,4)}
class Saco: # tira sem repetir ate acabar, e nunca o ultimo de novo
    def __init__(s,l,r): s.l=list(l);s.r=r;s.f=[];s.u=None
    def __call__(s,ok=lambda x:True):
        if not s.f: s.f=s.l[:]; s.r.shuffle(s.f)
        for i,x in enumerate(s.f):
            if x!=s.u and ok(x): s.u=s.f.pop(i); return s.u
        s.u=s.f.pop(0); return s.u
def programa(minutos,semente=1,saida='radio/hora.wav'):
    r=random.Random(semente); F=Fita_(); T_=int((minutos+4)*60*SR); F.mus=None; F.fal=None; F.duck=None; F.mus=np.memmap('/tmp/_m.dat',np.float32,'w+',shape=(T_,2)); F.fal=np.memmap('/tmp/_f.dat',np.float32,'w+',shape=(T_,2)); F.duck=np.memmap('/tmp/_d.dat',np.float32,'w+',shape=(T_,)); L=[]
    f=lambda x,t,n,d=0:F.f(x,t,d,n); mus=Saco(PASTA,r); vin_=Saco([f'v{i}' for i in range(8)]+['id','noventa'],r); vai=Saco([f'b{i}' for i in range(4)]+['pausa'],r); vol=Saco([f'r{i}' for i in range(4)]+['volta'],r); ads=Saco([f'a{i}' for i in range(8)]+['ad1','ad2'],r); news=Saco([f'j{i}' for i in range(6)]+['news'],r); tel=Saco(range(3),r)
    ac=acelera(); lz=logo_z(); toq=toque(); cn=chamada_news()
    def vin(t,n): F.m(varre(.8,300,10000,.45),t-.8); F.m(bomba(.5),t); e=f(v(n,'trailer',-14.5,-3),t+.03,n); F.m(lz,e-1.3); return e+.5
    def comercial(e):
        n=ads(); y=v(n,'anuncio',-15.); s=len(y)/SR; q=r.random(); tr=trilha_forro(s+1.1) if q<.4 else trilha_colchao(s+1.6) if q<.65 else trilha_ferro(s+1.) if q<.8 else trilha(s+1.2); F.m(fim(tr,800),e+.4); L.append((e,'comercial '+n)); return f(y,e+1.,n)+.4
    bp_=140; ev=Saco(['vinheta','vinheta','noticia','telefone','comercial','comercial','motor'],r); t=2.; F.m(ac,.2); e=vin(.2+len(ac)/SR,'grito'); n_ev=None
    while e<minutos*60:
        m=mus(lambda x:abs(PASTA[x][1]-bp_)>=8); p,b,i=PASTA[m]; bp_=b; bar=4*60/b; h=v('h_'+m); d=len(h)/SR; al=0
        while (al+1)*i*bar<d+1.6 and al<8: al+=1
        x,post=faixa(p+'.wav',b,i,al,-14.); corpo=r.uniform(68,100); x=apaga(x[:int((post+corpo)*SR)],7.); k=int(.5*SR); x[:k]*=np.linspace(0,1,k)[:,None]; F.m(x,e); L.append((e,'MUSICA '+m)); f(h,e+post-.35-d,'h_'+m,.68); e+=len(x)/SR
        if r.random()<.6: s=v('s_'+m); e=max(e-1.,f(s,e-5.8,'s_'+m,.35))+.3
        n_ev=ev(lambda q:q!=n_ev); L.append((e,n_ev))
        if n_ev=='vinheta': e=vin(e+.9,vin_())
        elif n_ev=='motor': F.m(ac,e-.8); e=vin(e-.8+len(ac)/SR,vin_())
        elif n_ev=='noticia': F.m(cn,e-.4); y=v(news(),'anuncio',-15.); F.m(fim(trilha_news(len(y)/SR+.4),500),e+1.2); e=f(y,e+1.7,'noticia')+.3
        elif n_ev=='comercial':
            e=vin(e+.9,vai())-1.; e=comercial(e); e=comercial(e)
            if r.random()<.35: e=comercial(e)
            e=vin(e+1.1,vol())
        else:
            e=vin(e+.9,vin_())+1.; F.m(toq,e); F.m(toq,e+2.4); e+=4.1; F.m(clique(.6),e); q0=e; c=tel()
            for a in sorted(gl(G+f'c{c}_*.wav')): o=a.endswith('_o.wav'); e=f(v(a.split('/')[-1][:-4],'fone' if o else 'mic',-16. if o else -15.),e+r.uniform(.25,.7),a[-9:-4])
            ch=nivel(np.repeat(filt(R.normal(0,1,int((e-q0)*SR)),'band',[400,2800])[:,None],2,1),-46); F.m(ch,q0); F.m(clique(.5),e+.3); F.m(tu(3),e+.7); e+=1.9
    n=int((e+.5)*SR); from scipy.ndimage import uniform_filter1d
    B=SR*120; O=SR*3; ga=None; out=sf.SoundFile(saida,'w',SR,2,subtype='PCM_16'); pk=0; bur=[]
    for a in range(0,n,B): # em pedacos, para caber na memoria
        i0=max(0,a-O); i1=min(n,a+B+O); g=1-uniform_filter1d(uniform_filter1d(np.array(F.duck[i0:i1],float),int(.45*SR)),int(.3*SR)); x=np.array(F.mus[i0:i1],float)*g[:,None]+np.array(F.fal[i0:i1],float)
        x=fx(x,HighpassFilter(30),Compressor(-18,2.2,8,160),PeakFilter(3200,1.2,.7)); 
        if ga is None: ga=10**((-14.5-lufs(x))/20)
        x=x*ga; x=np.where(np.abs(x)<.6,x,np.sign(x)*(.6+.28*np.tanh((np.abs(x)-.6)/.28))); x=x[a-i0:a-i0+min(B,n-a)]
        if a+B>=n: x=apaga(x,2)
        out.write(x); pk=max(pk,np.abs(x).max()); bur+=[(a//SR)+i for i in range(len(x)//SR) if np.sqrt((x[i*SR:(i+1)*SR]**2).mean())<.003]
    out.close(); return n/SR,pk,bur,L
if __name__=='__main__':
    d,pk,bur,L=programa(float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]); print('%.1f min pico %.2f buracos %s'%(d/60,pk,bur))
    for t,n in L: print('%02d:%02d %s'%(t//60,t%60,n),end=' | ')
