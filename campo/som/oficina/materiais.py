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
LO={'plastico_mole':(150,)*4,'lata':(200,)*4,'garrafa':(250,)*4,'plastico_duro':(110,100,90,80),'chapa':(40,40,40,40)}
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
def plastico_mole():
    A=piscina(['630'],lambda m,p,d:p>-26)+piscina(['fs330735'],lambda m,p,d:p>-32)+piscina([('fs401773',[.01]),('fs173598',[.04])])+piscina(['846'],lambda m,p,d:p>-24)
    B=piscina(['fs762416','fs762417'],lambda m,p,d:p>-14)+piscina(['777','775','846'],lambda m,p,d:p>-30)+piscina(['fs416845'],lambda m,p,d:p>-22)+piscina([('fs330735',[.81]),('fs401773',[.01])])
    O=[('628',.06,.2,0),('628',.88,.2,0),('fs330735',.81,.18,0)]
    toca('plastico_mole',.05,A,B,O,{1:(1.1,.05,.06,12000,-16,1.3,1500,.03,0),2:(1.04,.06,.09,13000,-11,1.15,1300,.04,1),3:(1.,.08,.13,14000,-7,1.0,1200,.05,3),4:(.92,.11,.19,15000,-4,.88,1100,.07,5)},21,nota='garrafa e copo descartavel de verdade')
    feitos('amassa','plastico_mole',.05,[(pega(k,a,d,r,120,15000,exato=False),{k}) for k,a,d,r in (('fs762417',.02,1.6,1),('fs762416',.02,1.9,.95),('776',.05,1.7,.95))],3,-6,'garrafa sendo amassada',2)
    arrasto('plastico_mole','arrasta',.05,nivela(tecido([('fs151216',.05,1.7),('fs416845',.2,3.),('fs416845',8,14)],6,3,300,14000,1.),.5),-16,{'fs151216','fs416845'},'sacola e garrafa arrastadas')
    arrasto('plastico_mole','rola',.05,rolada([p for p in A if p[0] in('630','fs330735')],.42,5.04,3,1.08,.05,9000,4),-15,{'630','fs330735'},'toques reais no compasso de uma volta',x=0)
def lata():
    A=piscina(['fs548243','fs548244','fs548245','fs548246','fs548247','fs548249'],lambda m,p,d:p>-24)+piscina(['246','247'],lambda m,p,d:p>-30)
    B=piscina(['fs649184'],lambda m,p,d:p>-9)+piscina(['fs761706'],lambda m,p,d:p>-9)+piscina(['fs548243','fs548244','fs548245','fs548247','fs548249'],lambda m,p,d:p>-10)+piscina([('246',[.45])])
    am=[('118',.72),('118',2.85),('118',6.75),('fs157300',.7),('fs157300',1.4),('fs157300',2.04)]
    toca('lata',.05,A,B,[],{1:(1.08,.05,.07,13000,None,1,1,1,0),2:(1.,.08,.11,14000,None,1,1,1,1),3:(.95,.11,.17,15000,None,1,1,1,3),4:(.86,.15,.25,16000,None,1,1,1,5)},22,nota='latinha e lata de conserva no concreto',extra=lambda f,i,g:[] if f<4 else [(g.uniform(.0,.02),-6,pega(*c,.2,.85,300,None,.05),c[0]) for c in (g.choice(am),)])
    feitos('amassa','lata',.05,[(pega('fs157300',.68,1.75,1,100),{'fs157300'}),(junta((0,0,pega('118',.7,.6,.9,100)),(.28,-1,pega('118',2.64,.7,.95,100)),(.7,-3,pega('118',5.4,.5,1,100))),{'118'}),(junta((0,0,pega('fs157300',1.38,.9,.85,100)),(.45,-3,pega('118',6.73,.5,.9,100))),{'fs157300','118'})],3,-5,'lata esmagada',2)
    arrasto('lata','arrasta',.05,nivela(tecido([('fs422431',.38,.95),('fs422437',.36,.95),('fs656203',.4,.95),('fs656203',4.1,4.9)],6,4,500,13000,.85),.5),-14,{'fs422431','fs422437','fs656203'},'raspada fina de metal')
    y=le('fs461692');e=env(fil(y,200),4800);n=len(e);w=55;b=max(range(0,n-w),key=lambda i:e[i:i+w].mean()-1.5*e[i:i+w].std());arrasto('lata','rola',.05,nivela(fil(y[b*4800:(b+w)*4800],150,14000),1.5),-13,{'fs461692'},'lata rolando no cimento, gravacao inteira',.4)
def laminado():
    C=[('fs669718',t,.3,0) for t in (.42,3.0)]+[('fs806423',.04,.3,0)];K=[('2205',.54),('2205',1.03),('2206',.26),('2206',.64),('2206',1.04),('2207',.29),('2208',.24),('2208',.44)]
    toca('laminado',15,C,C,[SOCO[i] for i in (0,1,2,6,8)],{1:(1.1,.015,.05,2600,-6,1.0,420,.05,0),2:(.96,.018,.07,3000,-2,.9,380,.07,2),3:(.84,.022,.10,3800,0,.75,340,.10,4),4:(.72,.03,.15,4800,1,.6,300,.14,6)},23,nota='para-brisa e vidro de carro chutado; a partir da forca 3 vem estalo por cima',extra=lambda f,i,g:[] if f<3 else [(g.uniform(.004,.05)+.06*z,-9+(f-3)*4-3*z,pega(*c,.15,g.uniform(.7,.95),400,10000,.04),c[0]) for z,c in enumerate(g.sample(K,f-2))])
    def cresce(dur,s):
        g=random.Random(s);L=[(0,0,pega('fs806423',.36,.4,.9,200,9000,.12))];t=.05;us={'fs806423'}
        while t<dur:k,a=g.choice(K);x=t/dur;L.append((t,-9+8*np.sin(np.pi*min(1,x*1.1))+g.uniform(-5,2),pega(k,a,.2,g.uniform(.75,1.1),350,11000,.05)));us.add(k);t+=g.expovariate(1/.075)+.012
        return junta(*L),us
    feitos('amassa','laminado',15,[cresce(.6,1),cresce(1.0,2),cresce(1.5,3)],3,-6,'a trinca andando: gelo real trincando sobre para-brisa real',2)
    def cede(s):c,us=cresce(.7,10+s);g=random.Random(s);return junta((0,1,pega(*C[s][:2],.4,.6,28,900,.14)),(.0,0,pega('fs806423',.04,1.1,(.95,.88,1.02)[s],60,9000,.3)),(.02,-2,c/np.abs(c).max()),(.10,-8,pega('387',.05,.9,.75,90,5000,.3))),us|{C[s][0],'fs806423','387'}
    feitos('quebra','laminado',15,[cede(0),cede(1),cede(2)],4,0,'cede e fica pendurado: sem chuva de caco',4)
def garrafa():
    A=piscina([('fs416288',[.26,.43]),('fs135039',[.10,.28])])+piscina(['fs253337'],lambda m,p,d:p>-34 and d>.2)
    B=piscina(['fs253337'],lambda m,p,d:p>-28)+piscina([('fs135039',[.10]),('fs416288',[.26])])+piscina(['fs698783'],lambda m,p,d:p>-26);O=[('fs698783',15.2,.4,0),('fs698783',8.31,.4,0),('fs698783',10.71,.4,0),('fs397597',2.16,.18,0)]
    toca('garrafa',.4,A,B,O,{1:(1.03,.05,.06,15000,-10,1.1,2500,.05,0),2:(1.,.08,.10,16000,-7,1.0,2500,.07,0),3:(.96,.11,.15,17000,-3,.95,2600,.10,2),4:(.9,.15,.22,18000,0,.88,2800,.13,3)},24,nota='garrafas de verdade no concreto; forca 4 ainda e a garrafa inteira')
    feitos('quebra','garrafa',.4,[(pega(k,a,d,1,60),{k}) for k,a,d in (('fs607910',2.82,2.0),('fs607910',6.18,1.9),('fs212698',.51,1.8))],4,0,'garrafa quebrando no concreto',1)
    arrasto('garrafa','arrasta',.1,nivela(tecido([('fs511784',a,a+.24) for a in (2.29,2.97,3.77)]+[('fs607910',3.15,4.0),('fs607910',6.75,7.4)],6,13,900,16000,.95),.5),-15,{'fs511784','fs607910'},'cacos de garrafa empurrados')
    arrasto('garrafa','rola',.4,nivela(tecido([('fs805564',.2,1.6),('fs698783',.5,1.7),('fs698783',8.3,9.0),('fs698783',19.3,20.2)],6,14,150,14000,1.),.6),-12,{'fs805564','fs698783'},'garrafa rolando')
def madeira():
    A=piscina(['516'],lambda m,p,d:p>-24)+piscina(['fs211450'],lambda m,p,d:p>-29)+piscina(['fs343164'],lambda m,p,d:p>-30)+piscina([('fs369711',[.02])]);B=piscina(['516'],lambda m,p,d:p>-14)+piscina(['fs211450'],lambda m,p,d:p>-18)+piscina([('fs343164',[1.34]),('fs369711',[.02]),('fs391961',[.15,1.12]),('fs146805',[.45])])
    Q=[('fs66777',.01),('fs66778',.02),('fs66779',.01),('fs66780',.01),('fs500901',.37),('fs500901',.57)]
    toca('madeira',6,A,B,[('fs211450',9.75,.4,0),('fs211450',1.22,.3,0),('fs500901',.1,.27,0),('516',8.76,.34,0)],{1:(1.1,.04,.06,6000,-14,1.1,500,.04,0),2:(1.,.05,.09,7000,-9,1.0,450,.06,2),3:(.9,.07,.14,8000,-5,.9,400,.09,4),4:(.78,.10,.20,9500,-3,.75,360,.12,6)},25,nota='cadeira, porta e tabua reais',extra=lambda f,i,g:[] if f<4 else [(.004,-7,pega(*c,.2,.85,300,None,.06),c[0]) for c in (g.choice(Q),)])
    def q(a,b,c):L=[(0,0,pega(*Q[a],1.1,.9,50,None,.35)),(.05,-4,pega(*Q[b],.8,.85,80,None,.2)),(.14,-7,pega(*Q[c],.8,1,150,None,.2)),(0,-4,pega('fs211450',1.22,.4,.7,28,400,.12))]+[(t,-14,pega('516',x,.25,1.5,200,6000,.05)) for t,x in ((.38,4.12),(.52,4.49),(.71,12.66))];return junta(*L),{Q[a][0],Q[b][0],Q[c][0],'fs211450','516'}
    feitos('quebra','madeira',6,[q(0,4,3),q(1,2,5),q(2,1,4)],4,0,'engradado de madeira arrebentando, com as ripas caindo',4)
    arrasto('madeira','arrasta',6,nivela(tecido([('fs188204',4.05,5.5),('fs188204',6.1,7.6),('fs188204',.6,2.),('fs146805',.5,1.3)],6,5,60,8000,.9)),-9,{'fs188204','fs146805'},'cadeira e bau arrastados')
    arrasto('madeira','rola',6,rolada(piscina(['516'],lambda m,p,d:p>-17)+piscina([('fs369711',[.02])]),.8,5.6,9,.95,.06,4500,3),-11,{'516','fs369711'},'toques reais no compasso de uma volta',x=0)
def papelao():
    A=piscina(['fs465451','fs346169'],lambda m,p,d:p>-33)+piscina(['fs376666'],lambda m,p,d:p>-30)+piscina([('fs364740',[.21])]);B=piscina(['fs465451','fs346169'],lambda m,p,d:p>-17)+piscina(['fs376666'],lambda m,p,d:p>-21)+piscina([('fs364736',[.01,.30])]);a=lambda k,x,d:(k,x,d)
    toca('papelao',1,A,B,[('fs376666',4.68,.3,0),('fs376666',6.14,.4,0),('fs491094',6.61,.4,0)],{1:(1.08,.03,.05,5000,-12,1.1,450,.05,0),2:(1.,.04,.08,6000,-8,1.0,400,.07,1),3:(.92,.05,.12,7000,-4,.9,360,.09,3),4:(.82,.07,.18,8000,-2,.8,330,.12,5)},26,nota='caixa de papelao caindo')
    feitos('amassa','papelao',1,[(junta((0,0,pega('fs465451',8.59,.4,.85,40,5000,.1)),(.03,-3,pega('fs364738',x,d,.7,150,6000,exato=False))),{'fs465451','fs364738'}) for x,d in ((.38,.6),(1.25,.9),(2.6,1.2))],3,-7,'papelao cedendo',3)
    feitos('quebra','papelao',1,[(pega('fs364739',.06,.42,.85,60),{'fs364739'}),(pega('fs364738',.80,.9,1,60,exato=False),{'fs364738'}),(pega('fs364738',1.26,.7,.9,60,exato=False),{'fs364738'})],4,-5,'papelao rasgando',2)
    arrasto('papelao','arrasta',1,nivela(tecido([('fs326045',3.9,4.9),('fs326045',2.3,3.4),('fs326045',5.2,20)],7,6,60,8000,1.),.5),-12,{'fs326045'},'caixa com peso arrastada')
def saco():
    A=piscina(['fs213912'],lambda m,p,d:p>-24)+piscina(['1523'],lambda m,p,d:p>-41)+piscina(['fs118619'],lambda m,p,d:p>-28);B=piscina(['fs213912'],lambda m,p,d:p>-12)+piscina(['fs118619'],lambda m,p,d:p>-20)+piscina([('1523',[.73])]);X=[('fs416845',.48),('fs151216',.47),('fs416845',.18),('fs151216',1.01)];Z=[('fs783771',t) for t in (.6,1.92,2.15)]
    toca('saco',6,A,B,[('fs213912',t,.4,0) for t in (7.87,12.9,18.41)],{1:(1.1,.04,.07,3500,-6,1.1,300,.07,0),2:(1.,.05,.10,4000,-2,1.0,280,.10,2),3:(.92,.06,.15,4500,0,.9,260,.14,3),4:(.82,.08,.22,5000,1,.8,240,.19,5)},27,nota='saco cheio caindo, plastico por fora e miolo de lixo',extra=lambda f,i,g:[(.01,-15+f,pega(*c,.35,.9,600,9000,.1,exato=False),c[0]) for c in (g.choice(X),)]+[(.02,-20+2*f,pega(*g.choice(Z),.3,.85,200,3500,.08),'fs783771')])
    feitos('amassa','saco',6,[(junta((0,0,pega('fs213912',t,.5,.9,28,1500,.15)),(.03,-6,pega('fs416845',x,d,.8,200,7000,exato=False)),(.05,-9,pega('fs783771',z,.5,.8,150,3000,.2))),{'fs213912','fs416845','fs783771'}) for t,x,d,z in ((7.87,.4,.6,.6),(12.9,3,.9,1.92),(18.41,8,1.2,2.15))],3,-7,'saco de lixo esmagado',3)
    arrasto('saco','arrasta',6,nivela(tecido([('fs268909',.7,1.6),('fs268909',2.4,11)],7,7,60,6500,.85),.5),-12,{'fs268909'},'saco pesado arrastado')
def borracha():
    T=(['fs36792'] if os.path.exists(F_+'fs36792.ogg') else [])+(['fs36790'] if os.path.exists(F_+'fs36790.ogg') else [])
    B=(piscina(T) if T else [])+[('fs62532',t,.4,0) for t in (10.70,14.77,14.99)]+[('fs173598',.04,.24,0),('fs805167',1.91,.2,0),('fs805167',1.48,.2,0),('fs805167',.07,.25,0),('fs187136',.33,.4,0)]
    toca('borracha',10,B,B,[SOCO[0],SOCO[2],SOCO[4]]+[('fs62532',14.77,.3,0)],{1:(1.15,.02,.05,1600,-6,1.1,260,.06,0),2:(1.,.022,.08,2000,-3,1.0,240,.08,2),3:(.88,.025,.12,2400,0,.85,220,.11,4),4:(.75,.03,.17,2800,1,.7,200,.15,6)},28,nota='pneu no buraco, sola e baque surdo'+('' if T else '; nao achei pneu caindo em CC0'))
    arrasto('borracha','arrasta',10,nivela(tecido([('163',.6,5.),('163',6,11.)],7,8,90,6000,.8),.5),-10,{'163'},'borracha raspando')
    arrasto('borracha','rola',10,rolada([(k,t,d,p) for k,t,d,p in B[-7:]],.9,6.3,5,.95,.06,1600,3,seco=.02)+.12*np.resize(nivela(fil(le('163')[int(.6*S):int(6*S)],80,1800)),int(6.3*S)),-10,{'fs62532','fs173598','fs805167','fs187136','163'},'pneu solto rolando: toques reais no compasso de uma volta',x=0)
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
    c=F_+'../CREDITOS.md';O=open(c).read();o=O.split('\n<!-- materiais -->')[0].rstrip('\n');z=O.split('\n<!-- bicicleta e motor -->');open(c,'w').write(o+'\n'+'\n'.join(T)+'\n'+('\n<!-- bicicleta e motor -->'+z[1] if len(z)>1 else ''))
TODOS=['chapa','plastico_duro','ferro','temperado','plastico_mole','borracha','lata','laminado','garrafa','madeira','papelao','saco']
if __name__=='__main__':
    for m in sys.argv[1:] or TODOS:globals()[m]()
    resumo()
    salva()
