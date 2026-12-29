#!/usr/bin/env python3
"""Sons da mixa e da porta (arquivos/porta/), para a Unreal. So gravacao CC0 ou credito de fonte/. Nenhum tom gerado. Uso: python3 porta.py"""
import os,json,random,subprocess,numpy as np
from materiais import pega,junta,fecha,nivela,db
from golpes import le,fil,env,medida,S
from oficina import laco
R='/home/claude/azndgaf.github.io/campo/som/';O=R+'arquivos/porta/';os.makedirs(O,exist_ok=True);L=[]
CR={}
for l in open(R+'fonte/CREDITO.txt'):q=[a.strip() for a in l.split(' | ')];CR[q[0].replace('fs ','fs').replace('bsb ','')]=(q[1],q[2],q[3] if len(q)>3 else '')
for l in open(R+'fonte/FREESOUND-OGG.txt'):
    q=[a.strip() for a in l.split(' | ')]
    if q[-1]=='CC0':CR.setdefault('fs'+q[0],(q[1],'CC0',f'https://freesound.org/s/{q[0]}/'))
def grava(nome,y,ganho,usa,nota='',lc=False,**k):
    p=O+nome+'.flac';subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-sample_fmt','s16','-map_metadata','-1',p],input=np.asarray(y,'f4').tobytes(),check=True)
    m={a:float(b) for a,b in medida(y).items()};L.append(dict(arquivo=nome+'.flac',evento=nome.rsplit('-',1)[0],dur=round(len(y)/S,3),ganho=ganho,laco=lc,med=m,rms=round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1),fontes=[dict(nome=CR[u][0],licenca=CR[u][1],pagina=CR[u][2]) for u in dict.fromkeys(usa)],**({'nota':nota} if nota else {}),**k));print(f"{nome:28s}{len(y)/S:5.2f}s g{m['grave']:4.0f} m{m['medio']:4.0f} a{m['alto']:4.0f} b{m['brilho']:4.0f} c{m['centro']:6.0f} tine{m['tine']:.2f} tom{m['tom']:.0f}")
sobe=lambda y,ms:np.concatenate([y[:int(ms*S/1000)]*np.sin(np.linspace(0,np.pi/2,int(ms*S/1000)))**2,y[int(ms*S/1000):]])
# ---- 1. cliques: 1 longe e abafado, 12 em cima e seco. Cada um e um clique diferente de cadeado sendo mexido ou de disco de cofre
CL=[('fs17972',14.58),('fs17972',10.29),('fs17972',16.5),('fs17972',12.38),('fs17972',15.83),('fs17972',6.36),('fs17972',5.32),('fs342703',44.60),('fs17972',.88),('fs17972',1.77),('fs342627',7.21),('fs342677',.36)]
for i,(k,t) in enumerate(CL):
    s=i/11;y=pega(k,t,.12,1.,110+190*s,650*(15000/650)**s,.030-.016*s);grava(f'mixa-clique-{i+1:02d}',fecha(y,-2,fim=.02),round(-20+18*s,1),[k],sinal=round(s,2))
# ---- 2. toc
for i,(a,b,c) in enumerate(((('fs347153',1.11,.62),('fs378935',1.78,.80),('fs494128',.47,.55)),(('fs452551',8.95,.80),('fs378930',.02,1.25),('fs347153',.93,.60)),(('538',3.33,.62),('fs378935',1.78,.70),('fs494128',.47,.5)))):
    y=junta((0,0,pega(a[0],a[1],.26,a[2],62,1300,.055)),(0,-2,pega(b[0],b[1],.28,b[2],58,420,.075)),(.002,-11,pega(c[0],c[1],.2,c[2],350,2600,.035)));grava(f'mixa-toc-{i+1}',fecha(sobe(y,3.5),-2,2,.05),0,[a[0],b[0],c[0]],'a fechadura cede: grave e macio')
# ---- 3. zumbido: mastro de ferro vibrando, gravado com microfone colado nele
n1=lambda k,t,lo,hi:(lambda z:z/np.sqrt((z**2).mean()))(fil(le(k)[int(t*S):int((t+7)*S)],lo,hi))
x=n1('fs102862',601,45,160)+.55*n1('fs169798',70,110,330)
for w in(.6,.25,.16):x=x/np.sqrt(np.convolve(x**2,np.hanning(int(w*S))/np.hanning(int(w*S)).sum(),'same')+1e-3)
x=x[int(.4*S):-int(.4*S)]
y,r=laco(x,None,.35,bus=1.2);y=y/np.abs(y).max()*db(-6);e=env(np.tile(y,3),4800)[len(y)//4800:2*(len(y)//4800)];print('zumbido emenda',round(r,2),'onda',round(e.max()-e.min(),1),'salto',abs(y[0]-y[-1])/np.abs(np.diff(y)).max());grava('mixa-zumbido-1',y,-20,['fs102862','fs169798'],'ferro vibrando de verdade; entrar e sair em 0,15 s',True)
# ---- 4. cansando
CA=[('fs172158',93.6,.40),('fs489442',36.81,.50),('fs489442',39.74,.62),('fs172158',107.98,.75),('fs489442',9.95,.9),('fs172158',81.7,1.1)]
g=random.Random(4)
for i,(k,t,d) in enumerate(CA):
    f=i/5;y=pega(k,t,d,1.0+.10*f,260+140*f,3200+9000*f,None,exato=False);y=sobe(y,60-30*f);P=[(0,0,y),(.02,-15+5*f,pega('fs378925',.66,d,1.5+.3*f,300,5000,None,exato=False))];us=[k,'fs378925']
    for z in range((0,0,0,1,3,6)[i]):P.append((g.uniform(.15,d-.1),-13+g.uniform(-4,4)+3*f,pega('fs518731',g.choice((.16,.74)),.06,g.uniform(1.1,1.5),900,None,.012)));us.append('fs518731')
    grava(f'mixa-cansa-{i+1}',fecha(junta(*P),-3,2*f,.08),round(-18+12*f),us,cansaco=round(.65+.35*f,2))
# ---- 5. quebra e toco no piso
for i,(t,k,u) in enumerate(((2.85,'fs342626',1.18),(.74,'fs342625',.44),(.16,'fs342628',.32))):grava(f'mixa-quebra-{i+1}',fecha(junta((0,0,pega('fs518731',t,.16,1.12,350,None,.035)),(.001,-4,pega(k,u,.08,1,600,None,.015)),(.004,-10,pega('fs378925',4.87,.35,1.9,400,7000,.06))),-1.5,3),-2,['fs518731',k,'fs378925'],'aba de aco partindo')
for i,(k,t,d,r) in enumerate((('fs413296',.62,.75,1.15),('fs322477',1.44,.65,1.2),('fs525167',.06,.45,1.0))):grava(f'mixa-toco-cai-{i+1}',fecha(pega(k,t,d,r,400,15000,.3),-3,2),-12,[k],'peca pequena de metal no piso')
# ---- 6. macaneta, trinco, dobradica
for i,(k,t,d) in enumerate((('fs216869',.48,.95),('fs216875',.43,1.5),('fs108407',2.69,1.15),('fs108407',12.5,.9))):grava(f'macaneta-trancada-{i+1}',fecha(pega(k,t,d,1,60,14000),-2,2),-6,[k])
for i,(k,t,d) in enumerate((('fs494128',.25,.42),('fs347153',.67,.65),('fs538617',8.18,.5),('1496',4.27,.75))):grava(f'trinco-abre-{i+1}',fecha(pega(k,t,d,1,50,15000),-2,2),-5,[k])
for i,(k,t,d) in enumerate((('fs824249',.45,5.0),('fs367052',.38,2.4),('fs398919',2.6,1.5))):grava(f'dobradica-velha-{i+1}',fecha(sobe(pega(k,t,d,1,110,14000,exato=False),40),-3,2,.15),-9,[k])
for i,(k,t,d,r,n) in enumerate((('303',.07,1.1,.62,'portao de ferro, mais lento'),('fs462714',10.09,2.0,.8,'aco grosso rangendo, nao e dobradica'),('538',.83,2.4,.9,'porta de celeiro, pesada'))):grava(f'dobradica-pesada-{i+1}',fecha(sobe(pega(k,t,d,r,45,7000,exato=False),30),-3,2,.2),-9,[k],n)
# ---- 7. ombro e chute
CHAC=[('fs216869',.48),('fs216875',.83),('fs108407',3.18),('fs108407',12.72)]
PO=dict(madeira=dict(ombro=[('fs211450',1.22),('fs211450',12.87),('fs211450',9.75)],chute=[('fs198868',.01),('fs550715',.03),('fs315935',.89)]),macica=dict(ombro=[('fs250539',1.17),('fs211450',12.87),('fs250539',3.5)],chute=[('fs250539',t) for t in(4.66,5.83,8.15,9.32,10.48,11.65)]),blindada=dict(ombro=[('fs250539',1.17),('fs250539',6.99)],chute=[('fs250539',t) for t in(12.81,13.98,8.15)]))
CFG=dict(madeira=(1.08,75,(3200,4500,7000),.16),macica=(.88,38,(1300,1900,3000),.24),blindada=(.80,34,(600,850,1200),.20))
g=random.Random(9)
for porta in PO:
    r0,lo,hs,cai=CFG[porta]
    for ge in('ombro','chute'):
        n=0
        for f in(1,2,3):
            for v in(1,2):
                P=PO[porta][ge];k,t=P[n%len(P)];n+=1;r=r0*(1.05,1.,.92)[f-1]*g.uniform(.97,1.03);h=hs[f-1]*(.6 if ge=='ombro' else 1);Q=[(0,0,sobe(pega(k,t,.7,r,lo,h,cai*(.8+.2*f)),5 if ge=='ombro' else .5))];us=[k]
                if ge=='chute':Q.append((0,-12 if porta!='blindada' else -15,pega('fs198868',.01,.12,1.1,500,5000,.02)));us.append('fs198868')
                if porta=='blindada':
                    a=g.choice((1.11,4.78,3.27));Q+=[(.001,-9 if ge=='ombro' else -5,pega('fs621230',a,.3,.72,150,1500,.05,.02)),(0,-3,pega('fs483191',1.0,.4,.85,40,700,.10))];us+=['fs621230','fs483191']
                c=g.choice(CHAC);Q.append((.012,(-19,-14,-10)[f-1]-(4 if porta=='blindada' else 0),pega(c[0],c[1],.35,g.uniform(.9,1.05),200,8000,.09)));us.append(c[0])
                if f==3 and porta!='blindada':w=g.choice((('fs178593',.26),('fs441665',.09),('fs178658',1.13)));Q.append((.006,-7 if porta=='madeira' else -12,pega(w[0],w[1],.3,.85,150,9000,.07)));us.append(w[0])
                grava(f'{ge}-{porta}-f{f}-{v}',fecha(junta(*Q),-1.5,(1,3,6)[f-1]),(-10,-4,0)[f-1],us,porta=porta,gesto=ge,forca=f)
for i,(k,t,d,r) in enumerate((('fs178658',.01,3.2,1),('fs178593',.04,.73,.9),('fs441665',.09,.62,.9),('fs391961',.15,1.6,.9))):grava(f'madeira-racha-{i+1}',fecha(pega(k,t,d,r,60,None,exato=False),-1.5,3),-3,[k])
for i,(k,t,d,r) in enumerate((('fs89387',.01,.75,1.1),('fs391961',1.81,.62,1.),('fs89387',.33,.42,1.25))):grava(f'lasca-cai-{i+1}',fecha(pega(k,t,d,r,150,12000,exato=False),-3,2),-12,[k])
for i,(k,t,d) in enumerate((('fs216749',.0,2.4),('fs816456',1.17,1.2))):grava(f'porta-cede-{i+1}',fecha(pega(k,t,d,1,35,None,exato=False),-1,3),0,[k],('porta caindo no chao','porta aberta no chute')[i])
json.dump(dict(sobre='Mixa e porta, para a Unreal. FLAC mono 48 kHz 16 bits. Regra em campo/sistemas/porta/PORTA-UNREAL.md.',campos=dict(ganho='dB sobre o arquivo',sinal='mixa-clique: valor do clique (0 a 1) em que este entra',cansaco='mixa-cansa: cansaco (0 a 1) em que este entra',forca='1 a 3',med='grave <120 Hz, medio ate 1 kHz, alto ate 4 kHz, brilho acima, em %; centro em Hz; tine = s ate o som acima de 700 Hz cair 20 dB'),sons=L),open(O+'porta.json','w'),ensure_ascii=False,indent=1);print(len(L))
