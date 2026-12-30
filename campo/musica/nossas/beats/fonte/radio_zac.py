from radio2 import *
G='/home/claude/guia/zac/'; S='/home/claude/campo-repo/campo/som/arquivos/'
def v(n,tipo='mic',al=-15.,st=0):
    x=abre(G+n+'.wav')
    if st: r=2**(st/12); q=np.arange(int(len(x)/r)-1)*r; x=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    m=np.abs(x).max(1)>.01; i=np.nonzero(m)[0]; return trata(x[max(0,i[0]-400):i[-1]+3000],tipo,al)
def acelera(al=-17): # o motor do jogo subindo de giro
    P=[abre(S+f'motor-novo/m13-dentro-carga-{r}.flac') for r in(1500,2000,2500,3000,3500,4000,4500,5000,5500,6000,6500)]; y=np.zeros((SR*4,2)); t=0
    for k,p in enumerate(P):
        d=int((.30-.008*k)*SR); c=int(.07*SR); s=p[SR//4:SR//4+d+c].copy(); s[:c]*=np.linspace(0,1,c)[:,None]; s[-c:]*=np.linspace(1,0,c)[:,None]; y[t:t+len(s)]+=s*(.6+.05*k); t+=d
    return nivel(fx(y[:t+SR//10],LowShelfFilter(120,4),HighShelfFilter(5000,3)),al)
def logo_z(): # marcha: primeira, segunda, terceira
    x=np.zeros((SR*3,2))
    for t,m in((0,'E2'),(.18,'E2'),(.36,'B2')):
        y=sat(np.sum([np.sin(2*np.pi*440*2**((N(m)+q-69)/12)*T(.9)) for q in(0,12,19)],0)*np.exp(-T(.9)*(9 if t<.3 else 4)),2.); i=int(t*SR); x[i:i+len(y)]+=est(y)*.4; k=kick(); x[i:i+len(k)]+=est(k)*.5
    c=clap(); i=int(.36*SR); x[i:i+len(c)]+=est(c)*.4; return nivel(reverb(x,1.2,.18),-19)
def trilha_forro(seg): # anuncio de pneu: triangulo e zabumba
    B=int(np.ceil(seg/(4*60/150)))+2; M=Mesa(150,B,.08)
    for c in range(B-1):
        a=(('G2','B3','D4'),('C3','C4','E4'),('D3','D4','F#4'),('G2','B3','D4'))[c%4]
        for q in(0,1.5,2.5): M.poe('b',BAIXO(N(a[0]),.35,1.),c*4+q,.7); M.poe('b',kick(120,55,.25),c*4+q,.4)
        for q in(.5,1,2,3,3.5):
            for n in a[1:]: M.poe('s',CLS(N(n)+12,.13,.9),c*4+q,.3)
        for q in np.arange(0,4,.5): M.poe('t',filt(metal(T(.09),2.2),'high',5000)*np.exp(-T(.09)*(18 if q%1 else 45)),c*4+q,.10)
    return nivel(sum(M.c.values())[:int(seg*SR)+SR],-21)
def monta():
    F=Fita_(); mk=[]; f=lambda x,t,n,d=0:F.f(x,t,d,n)
    def vin(t,x,n): F.m(varre(.8,300,10000,.45),t-.8); F.m(bomba(.5),t); return f(x,t+.03,n)
    def musica_(t,p,bpm,falas,corpo,intro=4,fade=6.5):
        b=4*60/bpm; d=sum(len(q)/SR for q,_ in falas)+.3*(len(falas)-1); al=0
        while (al+1)*intro*b<d+1.6 and al<6: al+=1
        x,post=faixa('phonk2/'+p+'.wav',bpm,intro,al,-14.); x=apaga(x[:int((post+corpo)*SR)],fade); k=int(.5*SR); x[:k]*=np.linspace(0,1,k)[:,None]; mk.append((round(t,1),'# '+p)); F.m(x,t); q=t+post-.35-d
        for y,n in falas: q=f(y,q,n,.68)+.3
        return t+len(x)/SR
    # abertura: chave, partida, dial, estacao
    F.m(nivel(abre(S+'carro/cinto-poe.flac'),-24),.2); F.m(nivel(abre(S+'motor-novo/m13-dentro-partida.flac')[:SR*3],-20),1.0); F.m(clique(.3),3.6); F.m(sinta(3.4),3.7); F.m(estacao('boom/bebado.wav',30,1.3),4.2); F.m(estacao('saida/chuva.wav',30,1.4),5.4)
    a=acelera(); t=7.0; F.m(a,t); t+=len(a)/SR; e=vin(t,v('grito','trailer',-13.5,-3),'ZERO A CEM')-1.2; F.m(logo_z(),e); e=f(v('id','trailer',-14.5,-3),e+.9,'id')-1.4
    m=musica_(e,'retrovisor',132,[(v('abre'),'abre')],66); e=f(v('sai1'),m-5.6,'sai1',.35)
    e=vin(max(e,m-1)+.9,v('pausa','trailer',-14.5,-3),'pausa')-1.3; F.m(nivel(abre(S+'carro/porta-fecha-dentro-3.flac'),-20),e)
    y=v('ad1','anuncio',-15.); F.m(fim(trilha_forro(len(y)/SR+1.1),700),e+.6); e=f(y,e+1.2,'ad1'); y=v('ad2','anuncio',-16.); L=len(y)/SR; F.m(fim(trilha_colchao(L+1.8),1300),e+.9); bz=nivel(abre(S+'buzina/buzina-popular-segura.mp3')[:int(1.6*SR)],-27); F.m(fim(bz,60),e+1.9+L*.62); e=f(y,e+1.9,'ad2')
    e=vin(e+1.5,v('volta','trailer',-14.5,-3),'volta')-1.3; F.m(logo_z(),e)
    m=musica_(e+1.3,'giro',160,[(v('giro'),'giro')],62,8)
    F.m(chamada_news(),m-1.1); y=v('news','anuncio',-15.); F.m(fim(trilha_news(len(y)/SR+.4),500),m+.6); e=f(y,m+1.1,'news')
    m=musica_(e+.5,'radar',134,[(v('radar'),'radar')],62)
    F.m(a,m-1.6); e=vin(m-1.6+len(a)/SR,v('noventa','trailer',-14.5,-3),'noventa')-1.3; F.m(logo_z(),e)
    r=toque(); q=e+2.0; F.m(r,q); F.m(r,q+2.4); q+=4.2; F.m(clique(.6),q); q=f(v('alo'),q+.3,'alo'); ch=nivel(np.repeat(filt(R.normal(0,1,int(16*SR)),'band',[400,2800])[:,None],2,1),-46); q0=q
    q=f(v('l1','fone',-16.),q+.3,'l1'); q=f(v('l2'),q+.3,'l2'); q=f(v('l3','fone',-16.),q+.9,'l3'); F.m(ch[:int((q-q0)*SR)],q0)
    seta=nivel(np.tile(abre(S+'carro/seta-popular.mp3'),(4,1))[:SR*7],-26); F.m(fim(seta,400),q+.5)
    m=musica_(q+.6,'pisca',154,[(v('l4'),'l4')],62,8)
    e=vin(m-.4,v('grito','trailer',-14.,-3),'ZERO')-1.2; F.m(logo_z(),e)
    m=musica_(e+1.6,'posto',138,[(v('fecha'),'fecha')],58)
    al=abre(S+'motor-novo/m13-dentro-morre.flac'); F.m(nivel(al,-19),m-2.6); F.m(clique(.35),m-2.6+len(al)/SR)
    x=F.fecha(m-2.2+len(al)/SR+.4); x=fx(x,HighpassFilter(30),Compressor(-18,2.2,8,160),PeakFilter(3200,1.2,.7)); x=nivel(x,-14.5); x=np.where(np.abs(x)<.6,x,np.sign(x)*(.6+.28*np.tanh((np.abs(x)-.6)/.28))); return x,sorted(F.log+mk)
if __name__=='__main__':
    x,l=monta(); sf.write('radio/zac.wav',x,SR,subtype='PCM_16'); print('%.2f min %.1f LUFS pico %.2f'%(len(x)/SR/60,lufs(x),np.abs(x).max()))
    for a in l: print(*a,end=' | ')
    h=SR//2; q=[np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]; print('\nburacos:',[i/2 for i,k in enumerate(q) if k<.003])
    os.system('ffmpeg -v error -y -i radio/zac.wav -b:a 192k -metadata title="Zero a Cem, com voz guia" -metadata artist="Asen Studios" radio/zero-a-cem.mp3')
