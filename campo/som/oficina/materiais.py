#!/usr/bin/env python3
"""Banco de materiais (Unreal): cada coisa soa pelo que e. So gravacao CC0 de fonte/. Desenho em MATERIAIS.md. Uso: python3 materiais.py [material ...]
Cada toque = um golpe gravado do proprio material + peso por baixo conforme a forca. Batida mais forte: mais grave, mais longa e mais aberta em cima, como na vida."""
import html,sys,os,json,subprocess,random,numpy as np
from scipy.signal import resample
from golpes import le,fil,env,golpes,medida,tine,S
R='/home/claude/azndgaf.github.io/campo/som/arquivos/material/'
F_='/home/claude/azndgaf.github.io/campo/som/fonte/'
db=lambda g:10**(g/20)
def ataca(k,t):  # acerta o comeco no milissegundo: onde o golpe passa de 12% do pico
    x=le(k);a=max(0,int((t-.03)*S));s=np.abs(x[a:a+int(.13*S)]);return max(0,a+int(np.argmax(s>s.max()*.12))-48)
def pega(k,t,d,r=1.,lo=None,hi=None,cai=None,seco=None,exato=True):  # r<1: mais lento, coisa maior. seco: constante de tempo do que passa de 700 Hz
    x=le(k);a=ataca(k,t) if exato else int(t*S);y=x[a:a+int(d*r*S)].copy();y=resample(y,max(8,int(len(y)/r))) if r!=1 else y;y=fil(y,lo,hi);n=np.arange(len(y))/S
    if seco:b=fil(y,None,700);y=b+(y-b)*np.exp(-n/seco)
    if cai:y=y*np.exp(-n/cai)
    f=min(len(y)//2,int(.03*S));y[-f:]*=np.linspace(1,0,f)**2;f=min(len(y)//4,24);y[:f]*=np.linspace(0,1,f);return y/(np.abs(y).max()+1e-9)
def junta(*P):
    y=np.zeros(int(max(t+len(x)/S for t,g,x in P)*S)+8)
    for t,g,x in P:i=int(t*S);y[i:i+len(x)]+=x*db(g)
    return y
def piscina(L,so=None):  # L: 'gravacao' (todos os golpes) ou ('gravacao',[tempos]); so: filtro pela medida
    P=[]
    for q in L:
        k,T=(q,None) if isinstance(q,str) else q
        if T is None:P+=[(k,t,d,p) for t,d,p,m in golpes(k) if (so is None or so(m,p,d))]
        else:P+=[(k,t,1.2,0) for t in T]
    return P
def fecha(y,pico=-1.5,aperta=0,fim=.05):
    y=y-y.mean();y=fil(y,24)
    if aperta:y/=np.abs(y).max();y=np.tanh(y*db(aperta))
    e=env(y);u=np.nonzero(e>e.max()-52)[0][-1]+3;y=y[:max(int(.06*S),u*240)];f=min(len(y)//3,int(fim*S));y=y.copy();y[-f:]*=np.cos(np.linspace(0,np.pi/2,f))**2;return y/np.abs(y).max()*db(pico)
def laco(y,x=.25,pico=-3):  # fecha o laco cruzando o fim com o comeco
    n=int(x*S);u=np.linspace(0,np.pi/2,n);L=len(y)-n;z=y[:L].copy();z[:n]=y[:n]*np.sin(u)+y[L:]*np.cos(u);return z/np.abs(z).max()*db(pico)
def nivela(y,j=.35):  # laco sem ondas de volume
    n=int(j*S);e=np.sqrt(np.convolve(y**2,np.ones(n)/n,'same'))+1e-5;return y/np.maximum(e,np.percentile(e,20))
def tecido(L,dur,seed,lo=60,hi=14000,r=1.):  # costura trechos reais num arrasto comprido
    g=random.Random(seed);n=int(.07*S);u=np.linspace(0,np.pi/2,n);o=None;P=[]
    for k,a,b in L:x=fil(le(k)[int(a*S):int(b*S)],lo,hi);x=resample(x,int(len(x)/r)) if r!=1 else x;P.append(x/np.sqrt((x**2).mean()))
    while o is None or len(o)<dur*S:
        p=g.choice(P);t=int(min(len(p),g.uniform(.35,.9)*S));s=g.randrange(0,max(1,len(p)-t));q=p[s:s+t].copy()
        o=q if o is None else np.concatenate([o[:-n],o[-n:]*np.cos(u)+q[:n]*np.sin(u),q[n:]])
    return o[:int(dur*S)]
def rolada(P,volta,dur,seed,r=1.,cai=.05,hi=9000,toques=3,**f):  # coisa que rola: toques leves reais, no compasso torto de uma volta. Fecha em laco porque conta voltas inteiras
    g=random.Random(seed);n=max(1,round(dur/volta));N=int(n*volta*S);o=np.zeros(N);A=[(g.uniform(0,1),g.uniform(-9,0)) for _ in range(toques)];ult=None
    for v in range(n):
        for a,q in A:
            c=g.choice([p for p in P if p is not ult]);ult=c;x=pega(c[0],c[1],min(c[2],.4),r*g.uniform(.94,1.06),80,hi,cai,**f)*db(q+g.uniform(-4,2));i=int(((v+a+g.uniform(-.03,.03))%n)*volta*S);ix=(i+np.arange(len(x)))%N;np.add.at(o,ix,x)
    return o
FICHA=[];FONTES={}
def grava(mat,ev,f,i,y,ganho,usa,massa,loop=False,nota=None):
    d=R+mat;os.makedirs(d,exist_ok=True);n=f'{ev}-{f}-{i}';p=f'{d}/{n}.flac'
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-sample_fmt','s16','-map_metadata','-1',p],input=np.asarray(y,'f4').tobytes(),check=True)
    m=medida(y);P=np.abs(np.fft.rfft(y,max(len(y),S)))**2;q=np.fft.rfftfreq(max(len(y),S),1/S);w=(q>30)&(q<6000);alt=float(q[w][np.argmax(np.convolve(P[w]*q[w],np.ones(7),'same'))])
    FICHA.append(dict(material=mat,evento=ev,forca=f,n=i,arquivo=f'{mat}/{n}.flac',dur=round(len(y)/S,3),ganho=ganho,altura=round(alt),massa=massa,laco=loop,med=m,fontes=sorted({('FS:'+k[2:] if k.startswith('fs') else 'BSB:'+k) for k in usa}),**({'nota':nota} if nota else {})))
LO={'plastico_duro':(110,100,90,80),'chapa':(40,40,40,40)}
GAN={1:-20,2:-12,3:-5,4:0}
def toca(mat,massa,macia,forte,corpo,par,seed,nota=None,extra=None):
    """par[f]=(r, seco, cai, hi, corpo dB, corpo r, corpo hi, corpo cai, aperta)"""
    g=random.Random(seed);usou=set()
    for f in(1,2,3,4):
        P=macia if f<3 else forte;r,seco,cai,hi,cg,cr,chi,ccai,ap=par[f];C=sorted(P,key=lambda p:((p[0],p[1]) in usou,g.random()));esc=[];ks={}
        for p in C:  # espalha as gravacoes: no maximo 2 golpes da mesma por forca, enquanto der
            if ks.get(p[0],0)<2:esc.append(p);ks[p[0]]=ks.get(p[0],0)+1
        esc+=[p for p in C if p not in esc]
        while len(esc)<5:esc+=esc
        bs=corpo[:];g.shuffle(bs)
        for i in range(5):
            p=esc[i];usou.add((p[0],p[1]));j=g.uniform(.95,1.05);L=[(0,0,pega(p[0],p[1],min(p[2],.35+.3*f),r*j,LO.get(mat,(40,)*4)[f-1],hi,cai,seco))];usa=[p[0]]
            if bs and cg is not None:b=bs[i%len(bs)];L.append((0,cg+g.uniform(-1,1),pega(b[0],b[1],.45,cr*g.uniform(.94,1.06),28,chi,ccai)));usa.append(b[0])
            if extra:
                for t,q,x,k in extra(f,i,g):L.append((t,q,x));usa.append(k)
            grava(mat,'toca',f,i+1,fecha(junta(*L),aperta=ap),GAN[f],usa,massa,nota=nota)
def feitos(ev,mat,massa,L,f,ganho,nota=None,ap=3):
    for i,(y,k) in enumerate(L):grava(mat,ev,f,i+1,fecha(y,aperta=ap),ganho,k,massa,nota=nota)
def arrasto(mat,ev,massa,y,ganho,usa,nota=None,x=.25):grava(mat,ev,1,1,laco(y,x) if x else y/np.abs(y).max()*db(-3),ganho,usa,massa,loop=True,nota=nota)
SOCO=[(k,t,.4,0) for k,T in (('fs819669',(2.88,8.22,13.97)),('fs840870',(7.68,10.74,18.07)),('fs213563',(.28,)),('fs483191',(1.0,)),('fs387982',(3.13,.98))) for t in T]
def chapa():
    m=1.5;P=piscina(['773'],lambda m,p,d:p>-36 and m['brilho']<14)+piscina([('fs403715',[15.27]),('fs475221',[.02])])+piscina(['fs263620'],lambda m,p,d:p>-24);F=[p for p in P if p[3]>-32 or p[3]==0]
    toca('chapa',8,P,F,SOCO,{1:(1.05,.04,.07,3000,-10,1.1,500,.05,0),2:(.92,.055,.11,3600,-5,.9,420,.08,2),3:(.82,.075,.18,4400,-2,.68,340,.13,5),4:(.72,.10,.28,5200,0,.5,300,.20,8)},11,nota='arquivo de aco, porta de caminhao e chapa; o que passa de 700 Hz e abafado para nao tinir')
    def am(i,dur,s):  # a chapa cede: a lata esmagada, muito mais lenta, faz o vinco; o corpo grave da a pancada
        g=random.Random(s);A=[('118',t) for t in (.72,1.59,2.66,2.85,5.38,6.75)]+[('fs157300',t) for t in (.7,.96,1.22,1.4,1.65)];L=[(0,1,pega(*SOCO[i][:2],.5,.55,28,320,.16))];t=.01;us={SOCO[i][0]}
        while t<dur*.8:k,a=g.choice(A);x=t/dur;L.append((t,-3-9*x+g.uniform(-3,1),pega(k,a,.5,g.uniform(.26,.38),70,2800,.13)));us.add(k);t+=g.uniform(.05,.13)*(1+x)
        for z in range(4):p=g.choice(P);L.append((g.uniform(0,dur*.6),-8,pega(p[0],p[1],.4,.7,60,2200,.12,.05)));us.add(p[0])
        L.append((.03,-13,pega('fs556714',g.uniform(.4,3.5),dur,.7,70,1600,dur*.6,exato=False)));us.add('fs556714');return junta(*L),us
    feitos('amassa','chapa',m*5,[am(0,.7,1),am(1,1.05,2),am(4,1.5,3)],3,-3,'lata esmagada bem mais lenta, dobra de aco e pancada surda',5)
    y=nivela(tecido([('fs104351',.4,3.7),('fs104351',.6,3.6)],7,5,120,4200,.72))+.9*nivela(tecido([('fs545562',8.85,11.6),('fs545562',13.7,16.3)],7,6,50,900,.85));arrasto('chapa','arrasta',8,y,-8,{'fs104351','fs545562'},'metal arrastado no concreto, mais lento')
def ferro():
    P=piscina([('fs383458',[1.22,1.70]),('fs98867',[.29,.10]),('fs104353',[.20,.52]),('fs505669',[.69]),('fs321482',[.18]),('235',[.25]),('1771',[.04]),('fs133101',[1.54,1.74]),('fs562162',[.03]),('1776',[.07]),('1778',[.09]),('2358',[1.85]),('2360',[.23]),('2359',[1.09])])+piscina(['fs426849'],lambda m,p,d:p>-27)
    r=lambda k:.55 if k in('fs426849','fs104353','fs133101','fs562162') else 1
    P2=[p for p in P if p[0] not in('fs98867',)]
    global _pega;velho=pega
    def peso(k,t,d,rr=1.,*a,**b):return velho(k,t,d,rr*r(k),*a,**b)
    globals()['pega']=peso
    try:toca('ferro',5,P2,P,SOCO+[('fs151624',.28,.3,0)],{1:(1.05,.07,.10,6500,-14,1.1,600,.04,0),2:(.95,.11,.16,7500,-8,.95,500,.06,2),3:(.85,.16,.26,8500,-3,.8,420,.09,5),4:(.74,.22,.40,9500,0,.62,360,.14,7)},12,nota='cano, vergalhao e grade reais; os finos foram baixados quase uma oitava')
    finally:globals()['pega']=velho
    y=nivela(tecido([('fs104361',.15,1.8),('fs104361',4.3,6.3)],7,7,200,7000,.6))+.35*nivela(tecido([('fs422431',.4,.85)],7,8,300,7000,.7))+.6*nivela(tecido([('fs545562',8.85,11.6)],7,9,60,1200,.9));arrasto('ferro','arrasta',5,y,-7,{'fs104361','fs422431','fs545562'},'cano e ferro pesado no concreto')
    arrasto('ferro','rola',5,rolada([('fs383458',1.22,.3),('fs383458',1.70,.3),('235',.25,.3),('fs562162',.03,.4),('fs426849',18.12,.3)],.62,6.2,4,.7,.07,6000,4,seco=.05)+.10*np.resize(nivela(fil(le('fs362452')[int(1.4*S):int(3.4*S)],60,1500)),int(6.2*S)),-10,{'fs383458','235','fs562162','fs426849','fs362452'},'toques reais no compasso de uma volta',x=0)
def temperado():
    C=[('fs669718',t,.3,0) for t in (.42,3.0,5.45)];V=[('fs397597',t,.2,0) for t in (.32,2.16,2.35,5.62,5.79,7.12,3.74)]
    toca('temperado',12,C,C,[SOCO[i] for i in (0,1,2,6)],{1:(1.25,.02,.05,4200,-10,1.2,500,.04,0),2:(1.08,.025,.07,4600,-6,1.05,420,.05,2),3:(.92,.03,.10,5200,-2,.85,380,.07,4),4:(.78,.04,.14,6000,0,.7,340,.10,6)},13,nota='chute num vidro de carro de verdade, sem quebrar, e copo grosso por cima',extra=lambda f,i,g:[(0,-6+f,pega(*g.choice(V)[:2],.2,g.uniform(.75,1.15),250,7000,.03,.02),'fs397597')])
    def q(k,a,d,s,chuva):
        g=random.Random(s);L=[(0,0,pega('fs669718',(.42,3.0,8.64)[s%3],.3,.85,35,7000,.1)),(.012,-1,pega(k,a,d,g.uniform(.94,1.0),120,None,d*.6))];us={'fs669718',k}
        for t,(c,b) in zip((.16,.42,.75),chuva):L.append((t,-11,pega(c,b,1.2,1,1800,None,.55,exato=False)));us.add(c)
        return junta(*L),us
    feitos('quebra','temperado',12,[q('fs669718',8.64,2.2,2,[('fs591069',3.45),('fs591069',8.4),('fs591069',12.2)]),q('fs591069',2.83,2.0,0,[('fs669718',9.0),('fs591069',17.3),('fs591069',12.4)]),q('fs591069',7.28,2.3,1,[('fs591069',3.6),('fs669718',9.4),('fs591069',8.5)])],4,0,'janela de carro real estourando: primeiro o baque, depois a chuva de cubinhos',2)
    arrasto('temperado','arrasta',1,nivela(tecido([('fs511784',a,a+.24) for a in (2.29,2.97,3.77)]+[('fs591069',3.45,4.9),('fs591069',12.2,13.3)],6,3,900,16000,1.),.5),-14,{'fs511784','fs591069'},'cacos empurrados no chao')
def plastico_duro():
    A=piscina(['fs151470'])+piscina(['2895','2896','2897','2898','2899','2900','2901','2902'])+piscina(['fs128618','fs133978'],lambda m,p,d:p>-27 and m['brilho']<10)+piscina(['628'])
    B=piscina(['fs450810'],lambda m,p,d:p>-22 and d>.12)+piscina(['fs201503'],lambda m,p,d:p>-6)+piscina(['fs504585'],lambda m,p,d:p>-20 and m['brilho']<15)+piscina(['2895','2896','2902','fs151470'])
    PB=[('fs450810',t,.4,0) for t in (1.57,4.11,4.92,5.12)]+[('fs201503',t,.4,0) for t in (4.8,8.6,9.38,11.19)]
    est=[('fs504585',t) for t in (5.13,6.83,4.17,3.94)]
    toca('plastico_duro',4,A,B,PB,{1:(1.12,.035,.05,6000,-20,1.3,700,.03,0),2:(1.02,.05,.08,7000,-15,1.15,600,.04,2),3:(.95,.07,.13,8500,-10,1.0,520,.06,4),4:(.86,.09,.18,10000,-7,.85,480,.09,6)},14,nota='lixeira, balde, tampa e caixa de plastico de verdade',extra=lambda f,i,g:[] if f<4 else [(g.uniform(.004,.03),-2,pega(*g.choice(est),.25,g.uniform(.7,.95),500,11000,.05),'fs504585')])
    def am(dur,s):
        g=random.Random(s);L=[(0,0,pega(*PB[s%8][:2],.4,.8,30,400,.09))];us={PB[s%8][0],'fs504585'};t=0
        while t<dur:k,a=g.choice([('fs504585',5.13),('fs504585',6.83),('fs504585',.56),('fs504585',2.98),('fs762416',.25),('fs762417',.47),('846',2.06),('fs504585',6.62)]);L.append((t,-3-8*t/dur+g.uniform(-3,1),pega(k,a,.3,g.uniform(.42,.6),160,5000,.06)));us.add(k);t+=g.uniform(.035,.1)
        return junta(*L),us
    feitos('amassa','plastico_duro',4,[am(.45,1),am(.7,2),am(1.0,6)],3,-5,'plastico cedendo, mais lento porque a peca e grande',4)
    def qb(s,c):g=random.Random(s);L=[(0,-5,pega(*B[s][:2],.4,.95,100,6000,.10,.05)),(.004,-1,pega('fs504585',c[0],.35,.85,200,None,.09)),(.05,-5,pega('fs504585',c[1],.35,.9,300,None,.08)),(.12,-8,pega('fs504585',c[2],.3,1,400,None,.07))]+[(g.uniform(.22,.75),-13+g.uniform(-4,2),pega(*g.choice(A)[:2],.2,g.uniform(1.4,1.9),500,9000,.03)) for _ in range(6)];return junta(*L),{B[s][0],'fs504585','fs151470'}
    feitos('quebra','plastico_duro',4,[qb(1,(5.13,4.17,5.79)),qb(3,(4.17,6.83,6.08)),qb(5,(6.83,5.13,3.94))],4,0,'peca de plastico rachando, e os pedacos caindo',4)
    arrasto('plastico_duro','arrasta',4,nivela(tecido([('fs79389',.15,1.65)],6,2,130,9000,.85)),-9,{'fs79389'},'caixa de plastico arrastada')
    arrasto('plastico_duro','rola',4,rolada(piscina(['fs151470'])+piscina([('2895',[.24]),('2902',[.35])]),.7,5.6,8,.9,.045,5000,4),-11,{'fs151470','2895','2902'},'toques reais no compasso de uma volta',x=0)
def resumo():
    M=sorted({f['material'] for f in FICHA})
    for m in M:
        for ev,fo in sorted({(f['evento'],f['forca']) for f in FICHA if f['material']==m}):
            L=[f for f in FICHA if f['material']==m and f['evento']==ev and f['forca']==fo];a=lambda k:round(sum(f['med'][k] for f in L)/len(L),2);print(f"{m:14s}{ev:8s}{fo} n{len(L)} dur{sum(f['dur'] for f in L)/len(L):5.2f} g{a('grave'):6} m{a('medio'):6} a{a('alto'):6} b{a('brilho'):6} c{a('centro'):7} tine {a('tine')} max{max(f['med']['tine'] for f in L)} fontes {len(set(sum((f['fontes'] for f in L),[])))}")
def salva():
    p=R+'material.json';J=json.load(open(p)) if os.path.exists(p) else {'sons':[]};mm={f['material'] for f in FICHA};L=[f for f in J['sons'] if f['material'] not in mm]+FICHA;OR=['chapa','plastico_duro','ferro','temperado','plastico_mole','borracha','lata','laminado','garrafa','madeira','papelao','saco'];L.sort(key=lambda f:(OR.index(f['material']),f['evento'],f['forca'],f['n']))
    J=dict(sobre='Banco de materiais para a Unreal. Mono, 48 kHz, 16 bits, FLAC. Desenho em campo/som/MATERIAIS.md.',campos=dict(forca='toca: 1 encosta, 2 bate, 3 amassa, 4 arrebenta. amassa sai na forca 3 e quebra na 4. Lacos usam 1.',ganho='dB a aplicar sobre o arquivo, que ja vem com o pico em -1,5 dB (lacos em -3)',altura='frequencia mais forte, em Hz, com a massa de referencia',massa='kg de referencia do arquivo. Altura no jogo: -2 semitons a cada dobro de massa, isto e, 2 ** (-log2(massa_da_peca / massa) / 6)',med='grave <120 Hz, medio ate 1 kHz, alto ate 4 kHz, brilho acima, em % da energia; centro em Hz; tine = segundos ate o som acima de 700 Hz cair 20 dB; tom = quanto a energia se junta em poucas notas'),sons=L);json.dump(J,open(p,'w'),ensure_ascii=False,indent=1)
    B=dict(l.strip().split('|') for l in open('/home/claude/som/bsb.txt') if '|' in l);FS={}
    for l in open(F_+'FREESOUND.txt'):
        q=[a.strip() for a in l.split('|')]
        if 'zero' in q[2]:FS[q[0]]=html.unescape(html.unescape(q[1].replace('<title>Freesound - ','')))
    for l in open(F_+'FREESOUND-OGG.txt'):
        q=[a.strip() for a in l.split(' | ')]
        if q[-1]=='CC0':FS[q[0]]=q[1]
    U={};[U.setdefault(k,set()).add(f['material']) for f in L for k in f['fontes']];T=['','<!-- materiais -->','## Banco de materiais (`arquivos/material/`)','Tudo CC0. Gerado por `oficina/materiais.py`; o que cada arquivo usa esta em `arquivos/material/material.json`.','']
    for k in sorted(U):
        a,n=k.split(':');t,u=(FS[n],f'https://freesound.org/s/{n}/') if a=='FS' else (B[n]+' by '+('cecilegatina' if n=='628' else 'Joseph Sardin'),f'https://bigsoundbank.com/detail-{int(n):04d}.html');T.append(f'- [{t}]({u}), {"Freesound" if a=="FS" else "BigSoundBank"}, CC0: {", ".join(sorted(U[k]))}')
    c=F_+'../CREDITOS.md';o=open(c).read().split('\n<!-- materiais -->')[0].rstrip('\n');open(c,'w').write(o+'\n'+'\n'.join(T)+'\n')
TODOS=['chapa','plastico_duro','ferro','temperado']
if __name__=='__main__':
    for m in sys.argv[1:] or TODOS:globals()[m]()
    resumo()
    salva()
