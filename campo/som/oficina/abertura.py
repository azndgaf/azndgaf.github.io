# Efeitos da abertura. Só gravação CC0 (nada de oscilador). python3 oficina/abertura.py  -> som/abertura/*.flac
#   fx-abertura.flac  0 a 26,6 s, para a página de hoje: igual até 16,9 s; daí em diante, a lata do filme novo
#   lata.flac         só o filme da lata, 14,4 a 25,4 s (11 s)      p2..p8.flac  os planos da cidade, um arquivo por plano
#   sirene.flac       a viatura gravada que passa, 12 a 24 s
from oficina import *;from lote5 import src;import subprocess
OUT=RAIZ+'/abertura/';T=json.load(open(OUT+'lata-tempos.json'));rng=np.random.default_rng(9);USO={}
def fon(k):USO.setdefault(ATUAL[0],set()).add(k);return src(k)
ATUAL=['']
def arq(p,ch=1):  # um som pronto do pacote
    USO.setdefault(ATUAL[0],set()).add(p);return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',RAIZ+'/arquivos/'+p,'-f','f32le','-ac',str(ch),'-ar','48000','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch).squeeze()
def rms(x):return np.sqrt((x**2).mean()+1e-15)
def nr(x,d):return x*lin(d)/rms(x)
def np_(x,d):return x*lin(d)/(np.abs(x).max()+1e-12)
def vel(x,r):return S.resample(x,int(len(x)/r)) if r!=1 else x     # mais lento = mais grave, como fita
def anda(x,taxa):  # lê x com velocidade variável, amostra por amostra; volta ao começo sem estalo
    y,_=laco(x,None,.12,casa=False);p=np.cumsum(taxa)%len(y);return np.interp(p,np.arange(len(y)+1),np.append(y,y[0]))
def cru(n):return np.zeros((n,2))
def poe(o,t,x,pan=0.,g=0.):
    i=int(round(t*SR));x=x*lin(g)
    if x.ndim==1:a=(pan+1)*np.pi/4;x=np.stack([x*np.cos(a),x*np.sin(a)],1)*1.0
    if i<0:x=x[-i:];i=0
    n=min(len(x),len(o)-i)
    if n>0:o[i:i+n]+=x[:n]
def rampa(n,P):t=np.arange(n)/SR;return lin(np.interp(t,[p[0] for p in P],[p[1] for p in P]))
def larga(k,a,d):  # cama estéreo: dois trechos distantes da mesma gravação, um em cada ouvido
    x=arq(k) if '/' in k else fon(k);n=int(d*SR);b=int(a*SR);m=len(x)//2
    f=lambda i:np.resize(np.roll(x[int(.1*SR):-int(.1*SR)],-i),n);return np.stack([f(b),f(b+m)],1)
IR=None
def sala(x,mol=-16,seg=1.6):  # rua com paredes: cauda tirada de uma gravação real de tiro na rua, sem o estouro
    global IR
    if IR is None:z=arq('trovao/trovao-3.mp3')[int(.5*SR):int(3*SR)];z=z/np.maximum(lp(np.abs(z),6),1e-4);n=len(z);IR=np.stack([z*np.exp(-np.arange(n)/SR*4.2),np.roll(z,int(.37*SR))*np.exp(-np.arange(n)/SR*4.2)],1);IR=hp(IR,160);IR/=np.sqrt((IR**2).sum(0))
    m=x.mean(1) if x.ndim>1 else x;w=np.stack([S.fftconvolve(m,IR[:,c])[:len(m)] for c in(0,1)],1);return w*lin(mol)
def fecha(nome,o,teto=-1.5):
    o=limita(o,teto);assert np.isfinite(o).all() and np.abs(o).max()<.999;p=OUT+nome+'.flac';subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar','48000','-i','-','-c:a','flac','-sample_fmt','s16','-compression_level','12',p],input=o.astype(np.float32).tobytes(),check=True);print(f'{nome:12s} {len(o)/SR:5.2f}s pico {db(np.abs(o).max()):.1f} rms {db(rms(o)):.1f}')

# ---------- a lata, em tempo do tema, dentro de um quadro de 26,6 s
def lata(cama=True):  # cama=False: só a lata, sem chuva nem rua, para a abertura ao vivo
    N=int(26.6*SR);o=cru(N);t=np.arange(N)/SR;CB,CD,G=17.05,23.10,24.43
    tx=np.interp(t,T['t'],np.clip(T['taxa'],0,1.8),0,0)
    # chuva e rua: em câmera lenta o mundo fica debaixo d'água; volta inteiro no corte de 23,10
    r=nr(larga('chuva/chuva-asfalto.mp3',3,26.6),-33)+nr(larga('ambiente/paulista-noite.mp3',9,26.6),-37);g=np.interp(t,[16.85,17.0,CB,CB+.35,CD-.02,CD,25.0,25.38],[0,1,1,0,0,1,1,0])[:,None]*cama;o+=r*g
    s=lp(np.stack([vel(r[:,c],.45)[:N] for c in(0,1)],1),620)*lin(7);o+=s*np.interp(t,[CB,CB+.35,CD-.12,CD],[0,1,1,0])[:,None]*cama
    # queda: o ar que a lata corta, crescendo até o chão
    a=lp(vel(larga('chuva/chuva-poca.mp3',1,2)[:,0],.5),500)[:int(.42*SR)];a=np_(a*np.linspace(0,1,len(a))**2.2,-17);poe(o,17.44-.42,a,-.1)
    # 17,44: a batida. Três tamanhos da mesma coisa: a lata de verdade, ela mais grave (câmera lenta) e o peso no chão
    b=fon('fs548249');i=int(ataque(b,.2,.5)*SR);b=b[i:i+int(1.1*SR)]
    poe(o,17.44,np_(borda(vel(b,.62),.0005,.4),-4),-.05);poe(o,17.44,np_(borda(lp(vel(b,.33),1500),.0008,.8),-6),.05);poe(o,17.44,np_(borda(lp(vel(arq('passo/passo-concreto-salto-2.flac'),.42),150),.002,.3),-7))
    # a coroa de água sobe e cai em gotas, seis vezes mais lenta
    for k,(d,v,g,p) in enumerate([(0,.34,-9,-.3),(.02,.28,-11,.35),(.30,.45,-21,.6),(.44,.5,-23,-.6)]):
        w=arq(f'passo/passo-poca-{[3,7,9,12][k]}.flac');poe(o,17.44+d,np_(borda(lp(hp(vel(w,v),90),5200),.003,.35),g),p)
    for k in range(9):w=arq(f'ambiente/pinga-ar-{1+k%4}.flac');poe(o,17.78+k*.105+rng.uniform(0,.06),np_(borda(vel(w,rng.uniform(.5,.75)),.001,.08),rng.uniform(-31,-25)),rng.uniform(-.8,.8))
    c=fon('fs548247');i=int(ataque(c,.6,.9)*SR);c=c[i:i+int(.25*SR)];poe(o,17.615,np_(borda(vel(c,.6),.0008,.15),-15),.1)      # quique
    c=fon('fs548245');i=int(ataque(c,.05,.3)*SR);c=c[i:i+int(.22*SR)];poe(o,19.915,np_(borda(vel(c,.8),.0008,.12),-14),.05)       # segundo quique, dentro da segunda disparada
    # rolagem: gravação de lata rolando, lida na velocidade em que ela rola na tela
    R=hp(fon('fs461692')[int(12.9*SR):int(16.4*SR)],110);lento=(t<CD);v=np.where(lento,np.clip(tx,.0,1.8)**.55,1.);v=np.clip(v,.16,1.25);v=lp(v,30)
    R=lp(R,9500,2);R=limita(R/rms(R),13.);q=anda(R,v);amp=np.where(lento,np.clip(tx/1.2,.0,1)**.8,0);amp=lp(amp,25);chao=.045*np.clip((t-17.75)/.3,0,1)*lento
    env=amp*lin(-12.5)+chao*lin(-13)*1.0
    fim=np.interp(t,[CD-.004,CD,24.38,G,G+.04],[0,1,.66,.40,0]);env=env+fim*lin(-18);env=lp(env,60);m=q*env
    m2=np.where(lento,lp(m,3800),m);o+=np.stack([m2*np.sqrt(.5+.5*np.sin(.0+.25*np.sin(t*.9))),m2*np.sqrt(.5-.5*np.sin(.0+.25*np.sin(t*.9)))],1)
    # a bolinha dentro: chacoalho gravado, na mesma velocidade
    H=hp(fon('fs390334'),500);k0=int(np.argmax(lp(H**2,3)));H=H[max(0,k0-int(1.2*SR)):k0+int(1.2*SR)];h=anda(H,np.clip(v,.2,1.15))/rms(H)*(amp*lin(-22)+fim*lin(-25));o+=np.stack([h*.7,h*.75],1)
    # as três disparadas: cada uma tem um sopro que nasce e morre com ela
    # cada disparo: o ar puxa antes, a lata arranca num toque, corre, e a freada do tempo pesa. Sobe de tom do primeiro ao terceiro
    for d,m,pn in((18.20,.86,-.55),(19.72,1.0,.5),(21.28,1.18,-.35)):
        u=hp(vel(arq('veiculo/carro-passa-2.mp3'),m)[int(1*SR):int(4*SR)],160);n=int(.17*SR);w=lp(u,3200)[:n]*np.linspace(0,1,n)**2.6;poe(o,d-.17,np_(w,-15),-pn*.6)
        n=int(.40*SR);w=lp(u[int(.6*SR):],4200)[:n]*np.sin(np.linspace(.35,1,n)*np.pi)**1.2;k=np.linspace(pn,-pn,n);w=np_(w,-9.5);poe(o,d-.02,np.stack([w*np.sqrt((1-k)/2),w*np.sqrt((1+k)/2)],1)*1.3)
        c=fon('fs548247');i=int(ataque(c,.6,.9)*SR);poe(o,d,np_(borda(vel(c[i:i+int(.2*SR)],.72*m),.0006,.14),-10.5),pn*.5)
        y=np_(borda(lp(vel(arq('passo/passo-concreto-salto-5.flac'),.3*m),130),.004,.35),-8.5);poe(o,d+.27,y)
    # 24,43: encosta na guia, balança duas vezes, a bolinha assenta
    c=fon('fs548246');i=int(ataque(c,.5,.7)*SR);c=c[i:i+int(.28*SR)];poe(o,G,np_(borda(c,.0005,.2),-2.5),.25);poe(o,G,np_(borda(lp(arq('passo/passo-concreto-salto-3.flac'),300),.001,.1),-7),.25)
    c=fon('fs548243')[int(2.09*SR):int(2.2*SR)]
    for d,g in((.17,-19),(.29,-24),(.38,-29)):poe(o,G+d,np_(borda(c,.0005,.06),g),.25)
    h=H[int(1.17*SR):int(1.4*SR)];poe(o,G+.06,np_(borda(h,.001,.1),-20),.2);poe(o,G+.33,np_(borda(h,.001,.1),-30),.25)
    d=o.copy();d[:int(17.4*SR)]=0;o+=sala(d,-21);o*=np.interp(t,[25.15,25.40,26.6],[1,.0,0])[:,None];return o
ATUAL[0]='lata';L=lata()
v=np.frombuffer(subprocess.run(['git','-C',RAIZ,'show','24377018:campo/menu/abertura/fx-abertura.flac'],capture_output=True).stdout,np.uint8);open('/tmp/ab/velho.flac','wb').write(v.tobytes())
V=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/ab/velho.flac','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)[:len(L)]
t=np.arange(len(V))/SR;fecha('fx-abertura',V*np.sqrt(np.interp(t,[16.80,16.98],[1,0]))[:,None]+L)
f=(V*np.sqrt(np.interp(t,[16.80,16.98],[1,0]))[:,None]+L)[int(14.4*SR):int(25.4*SR)];f[:480]*=np.linspace(0,1,480)[:,None];fecha('lata',f)
# para a abertura ao vivo (campo/marca/abertura/cinema/som.js): 17,0 a 25,4 s, sem chuva nem rua
f=lata(cama=False)[int(17.0*SR):int(25.4*SR)];f[:240]*=np.linspace(0,1,240)[:,None];fecha('lata-viva',f);subprocess.run(['ffmpeg','-v','error','-y','-i',OUT+'lata-viva.flac','-c:a','libmp3lame','-b:a','192k',OUT+'lata-viva.mp3'],check=True);os.remove(OUT+'lata-viva.flac')

# ---------- sirene de verdade: a viatura passa em 17,35 s, a 15 m/s e 7,2 m; em câmera lenta ela afunda com o resto
ATUAL[0]='sirene';t0,t1=12.0,23.8;n=int((t1-t0)*SR);t=t0+np.arange(n)/SR;x_=-(t-17.35)*15+1.2;d=np.hypot(x_,7.2);dop=343/(343-15*x_/d);len_=np.clip((t-17.05)/.45,0,1);v=dop*(1-.58*len_)
U=arq('sirene/sirene-uivo.mp3');Y=arq('sirene/sirene-curta.mp3');a=np.interp(np.cumsum(v)%(len(U)-1),np.arange(len(U)),U)/rms(U);b=np.interp(np.cumsum(v)%(len(Y)-1),np.arange(len(Y)),Y)/rms(Y);k=np.interp(t,[15.6,16.0],[0,1]);y=a*np.sqrt(1-k)+b*np.sqrt(k)
perto=y*np.minimum(1,9/d);longe=lp(y,1400)*np.minimum(1,9/d);w=np.exp(-d/26)*(1-len_)+.0;y=perto*w+longe*(1-w);y=np.where(t>17.05,lp(y,900)*len_+y*(1-len_),y)
y*=np.interp(t,[t0,13.4,21.4,t1],[0,1,.8,0])*lin(-19);p=np.clip(x_/14,-.9,.9);o=np.stack([y*np.sqrt((1-p)/2),y*np.sqrt((1+p)/2)],1)*1.3;o+=sala(o,-13);o*=np.interp(t,[t0,t0+.1,t1-.3,t1],[0,1,1,0])[:,None];fecha('sirene',o,-6)

# ---------- planos da cidade (campo/marca/abertura/ROTEIRO.md). Cada um tem .6 s de cauda para cruzar com o seguinte
def plano(nome,dur,f,cauda=.6):
    ATUAL[0]=nome;n=int((dur+cauda)*SR);o=cru(n);f(o,np.arange(n)/SR);u=np.arange(n)/SR;o*=np.interp(u,[0,.25 if nome!='p5-augusta' else .004,dur,dur+cauda],[0,1,1,0])[:,None];fecha(nome,o,-3)
def cama(o,k,a,nivel,env=None):
    y=nr(larga(k,a,len(o)/SR+.01)[:len(o)],nivel);o+=y if env is None else y*env[:,None]
def passa(o,t,meio,k,g,lado=1,w=1.1):  # um carro que cruza: a própria gravação de passagem, com o lado andando
    x=arq(k);e=lp(x**2,3);i=int(np.argmax(e));p=np.clip((np.arange(len(x))-i)/SR/w,-.95,.95)*lado;y=np_(x,g);poe(o,meio-i/SR,np.stack([y*np.sqrt((1-p)/2),y*np.sqrt((1+p)/2)],1)*1.3)
def p2(o,t):  # Paulista às 5h10, do alto: cidade longe, quase nada
    cama(o,'ambiente/paulista-noite.mp3',14,-31);o[:]=lp(o,1500);cama(o,'chuva/chuva-asfalto.mp3',5,-41);y=np.zeros((len(o),2));passa(y,t,2.6,'veiculo/carro-passa-4.mp3',-24,-1,3);o+=lp(y,900);a=arq('ambiente/cachorro-3.mp3');poe(o,3.3,lp(np_(a,-33),1800),-.6)
def p3(o,t):  # rente ao asfalto: gota na lente, spray na barreira, farol que passa por cima
    cama(o,'chuva/chuva-asfalto.mp3',11,-27);cama(o,'chuva/chuva-poca.mp3',4,-31);cama(o,'ambiente/paulista-noite.mp3',22,-37)
    s=hp(fon('fs339121'),900);e=np.sqrt(np.maximum(lp(s**2,8),0));L=np.where(e>.4*e.max())[0];i=L[0]
    for a,d,q in((.55,.42,0),(1.12,.30,.6),(1.55,.5,1.1),(2.2,.28,.3),(2.62,.62,.9)):y=s[i+int(q*SR):i+int((q+d)*SR)];poe(o,a,np_(borda(y,.012,.05),-17),.35)
    passa(o,t,3.7,'veiculo/carro-passa-1.mp3',-7,1,.55);w=lp(hp(arq('pneu/pneu-molhado.mp3'),300),9000)[:int(2.2*SR)];poe(o,2.7,np_(w*np.sin(np.linspace(0,np.pi,len(w)))**3,-13),.1)
    for k in range(5):poe(o,3.85+k*.11,np_(arq(f'ambiente/pinga-ar-{1+k%4}.flac'),-25-k),rng.uniform(-.7,.7))
def p4(o,t):  # porta de aço sobe enquanto a câmera chega; vapor; padaria acordando
    cama(o,'chuva/chuva-asfalto.mp3',20,-35);cama(o,'ambiente/paulista-noite.mp3',30,-40);x=arq('veiculo/porta-aco-sobe-1.mp3');x=x[:int(4.4*SR)];poe(o,.35,np_(borda(x,.005,.3),-8),-.1);y=cru(len(o));poe(y,.35,np_(borda(x,.005,.3),-8));o+=sala(y,-15)
    v=lp(hp(fon('805'),700),7500)[int(34*SR):int(38.2*SR)];poe(o,1.1,np_(v*np.interp(np.arange(len(v))/SR,[0,.8,3,4.2],[0,1,.7,0]),-26),.3);b=arq('ambiente/bar-gente.mp3')[:int(3.2*SR)];poe(o,2.3,lp(np_(b*np.interp(np.arange(len(b))/SR,[0,2,3.2],[0,1,1]),-31),2600),.15)
def p5(o,t):  # ataque da música: a câmera cola no carro
    cama(o,'pneu/pneu-molhado.mp3',1,-23);cama(o,'chuva/chuva-asfalto.mp3',1,-31);x=arq('motor/motor-seis-pe-2600.mp3') if os.path.exists(RAIZ+'/arquivos/motor/motor-seis-pe-2600.mp3') else arq('motor/motor-popular-pe-3300.mp3');q=anda(x,np.interp(t,[0,1.9,2.0,3.9,4.5],[.82,1.24,.9,1.16,1.2]))/rms(x);g=np.interp(t,[0,1.88,1.95,2.05,2.12,4.5],[1,1,.35,.35,1,1])*lin(-19);o+=np.stack([q*g*.95,q*g*1.05],1)
    passa(o,t,1.35,'veiculo/carro-passa-3.mp3',-11,-1,.4);passa(o,t,3.1,'veiculo/carro-passa-5.mp3',-13,-1,.45)
def p6(o,t):  # dentro do carro: rua abafada, couro na mão, seta, sirene crescendo atrás
    cama(o,'carro/cabine-molhado.mp3',2,-25);l=hp(fon('fs630005'),250);poe(o,.5,np_(borda(l[int(.1*SR):int(.75*SR)],.03,.1),-23),-.3);poe(o,2.35,np_(borda(l[int(1.85*SR):int(2.5*SR)],.03,.1),-22),.25);x=arq('sirene/sirene-uivo.mp3');n=len(o);y=lp(np.resize(x,n),700,2)*np.interp(t,[0,3.9],[.12,1])**1.5;y=nr(y,-31);o+=np.stack([y,y*.8],1);w=arq('carro/limpador-seco.mp3' if os.path.exists(RAIZ+'/arquivos/carro/limpador-seco.mp3') else 'carro/limpador-chuva.mp3')[:n];poe(o,0,np_(w,-22))
def p7(o,t):  # dois correndo na poça, um passo no muro, some
    cama(o,'chuva/chuva-asfalto.mp3',15,-30);cama(o,'ambiente/paulista-noite.mp3',2,-36);y=cru(len(o))
    for q,(t0_,f,lado) in enumerate(((.15,.292,-.5),(.33,.306,-.8))):
        for k in range(8 if q==0 else 9):
            tt=t0_+k*f;p=lado+k*.13;poe(y,tt,np_(arq(f'passo/passo-concreto-corrida-{1+(k*3+q)%10}.flac'),-12-q*4),p)
            if k%2==q:poe(y,tt+.004,np_(arq(f'passo/passo-poca-{1+(k*5+q)%14}.flac'),-17-q*4),p)
    poe(y,2.62,np_(arq('passo/passo-concreto-salto-4.flac'),-10),.45);h=fon('fs771247');i=int(9.59*SR);poe(y,2.84,np_(lp(h[i:i+int(.12*SR)],3000),-16),.5);poe(y,2.95,np_(arq('passo/passo-concreto-corrida-5.flac'),-13),.5);poe(y,3.45,lp(np_(arq('passo/passo-concreto-salto-6.flac'),-19),1400),.65);o+=y+sala(y,-13);x=lp(np.resize(arq('sirene/sirene-curta.mp3'),len(o)),1100);x=nr(x,-36);o+=np.stack([x*.9,x*.5],1)
def p8(o,t):  # a música para: só chuva
    cama(o,'chuva/chuva-asfalto.mp3',7,-29);cama(o,'chuva/chuva-poca.mp3',9,-33);cama(o,'ambiente/paulista-noite.mp3',40,-44)
plano('p2-neblina',4.7,p2);plano('p3-asfalto',4.8,p3);plano('p4-padaria',4.9,p4);plano('p5-augusta',3.9,p5);plano('p6-volante',3.9,p6);plano('p7-vultos',4.0,p7);plano('p8-chuva',7.8,p8)
def bala(nome,k,r,seed):  # cartucho cheio cai de pé no molhado: o toque de latão gravado, mais grave porque a peça é maior
    ATUAL[0]=nome;o=cru(int(1.8*SR));x=arq(f'capsula/capsula-concreto-{k}.flac');i=int(ataque(x)*SR);x=x[max(0,i-48):];p=-.18 if seed==0 else .2;y=cru(len(o));poe(y,.02,np_(borda(vel(x,r),.0004,.25),-5),p);poe(y,.02,np_(borda(lp(vel(arq('passo/passo-concreto-salto-1.flac'),.7),260),.001,.12),-11),p);poe(y,.022,np_(borda(vel(arq(f'capsula/capsula-poca-{1+seed}.flac'),.8),.001,.1),-17),p);o+=y+sala(y,-15);o[-4800:]*=np.linspace(1,0,4800)[:,None];fecha(nome,o,-3)
bala('p8-bala-1',2,.62,0);bala('p8-bala-2',5,.58,1)
json.dump({k:sorted(v) for k,v in USO.items()},open(OUT+'fontes.json','w'),ensure_ascii=False,indent=1)
