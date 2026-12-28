from lote3 import *
def direto(id,k,a,b,tipo,nome,xf=.5,est=False,trat=None,nivel=-20,**ex):  # laço longo, um trecho inteiro
    x=A(k)[int(a*SR):int(b*SR)];x=x if est and x.shape[1]>1 else canal(x);x=hp(x,38);x=trat(x) if trat else x;y,q=laco(x,None,xf,casa=False);r=grava(id,y,tipo,sf([k]),nome,loop=True,nivel=nivel,evento=ex.pop('evento',id),**ex);print(id,r['dur'],r['med']['lufs'],r['med']['crista'],r['med']['cen'],r['emenda'],r['canais'])
def nivela(x,a=.55,seg=2.5):  # segura a passagem que sobressai: laço com um evento forte denuncia a volta
    from scipy.ndimage import gaussian_filter1d
    b=480;m=x.mean(1) if x.ndim>1 else x;e=np.sqrt((m[:len(m)//b*b].reshape(-1,b)**2).mean(1))+1e-6;l=gaussian_filter1d(np.log(e),seg*100/2);g=np.exp(-a*np.maximum(0,l-np.median(l)));g=np.interp(np.arange(len(x)),np.arange(len(g))*b+b/2,g);return x*(g[:,None] if x.ndim>1 else g)
def ciclo(id,k,a,per,n,tipo,nome,trat=None,**ex):  # som de relógio: corta em um número inteiro de batidas, no silêncio
    x=canal(A(k));best=None
    for d in np.arange(-.03,.031,.0025):
        i=int(a*SR);L=int((per*n+d)*SR);p,q=x[i-1200:i+4800],x[i+L-1200:i+L+4800];c=(p*q).sum()/np.sqrt((p**2).sum()*(q**2).sum()+1e-12)
        if best is None or c>best[0]:best=(c,L)
    L=best[1];i=int((a-.02)*SR);m=int(.012*SR);y=x[i:i+L].copy();u=np.linspace(0,1,m);y[:m]=y[:m]*u+x[i+L:i+L+m]*(1-u);y=trat(y) if trat else y;r=grava(id,y,tipo,sf([k]),nome,loop=True,nivel=-20,evento=id,**ex);print(id,r['dur'],'casou %.2f'%best[0],r['emenda'])
def carro():
    for i,(k,a,d) in enumerate([('1526',.74,.8),('1524',.07,.9)],1):curto(f'porta-abre-{i}',cor(k,a-.01,a+d),'carro',[k],f'Porta abrindo {i}','porta-abre',ganho=-12)
    for i,(k,a) in enumerate([('1526',3.31),('1524',2.43),('971',.31),('971',4.41),('971',12.67)],1):curto(f'porta-fecha-{i}',cor(k,a-.05,a+.75),'carro',[k],f'Porta fechando {i}','porta-fecha',fim=.2,corte=35,ganho=-5)
    serie('porta-fecha-dentro','655','carro','Porta fechando, de dentro',.9,4,2.,.4,ganho=-6,corte=30)
    curto('cinto-poe',cor('1506',.3,1.3),'carro',['1506'],'Cinto, põe',ganho=-16)
    if os.path.exists(F+'1507.flac'):x=A('1507');a=ataque(x);curto('cinto-tira',cor('1507',max(0,a-.05),a+.8),'carro',['1507'],'Cinto, tira',ganho=-16)
    serie('freio-mao-puxa','91','carro','Freio de mão, puxa',.75,3,1.,.4,antes=.03,ganho=-12)
    curto('freio-mao-solta',cor('3104',.33,1.1),'carro',['3104'],'Freio de mão, solta',ganho=-14)
    curto('cambio-1',lp(cor('3104',.8,1.2),3500),'carro',['3104'],'Alavanca do câmbio 1','cambio',ganho=-18,nota='estalo de freio de mão: substituto');curto('cambio-2',lp(cor('3510',.17,.44),3200),'carro',['3510'],'Alavanca do câmbio 2','cambio',ganho=-18,nota='estalo de freio de mão: substituto')
    serie('trava-central','190','carro','Trava das portas',.45,3,1.,.4,ganho=-13)
    ciclo('seta-popular','1021',.08,1.3645,3,'carro','Seta, carro popular',ganho=-20);ciclo('seta-moderna','3110',.42,.8,4,'carro','Seta, carro atual',ganho=-20)
    ciclo('limpador-seco','1509',1.29,1.664,4,'carro','Limpador, para-brisa quase seco',ganho=-12);ciclo('limpador-chuva','3112',1.55,1.753,6,'carro','Limpador na chuva',ganho=-12)
    curto('vidro-eletrico-desce',cor('1502',.05,3.5),'carro',['1502'],'Vidro elétrico descendo',ganho=-14);curto('vidro-eletrico-sobe',cor('1503',.05,4.4),'carro',['1503'],'Vidro elétrico subindo',ganho=-14);curto('vidro-eletrico-fora',cor('1504',.05,3.7),'carro',['1504'],'Vidro elétrico, de fora',ganho=-16)
    curto('partida-popular',cor('966',2.55,5.2),'carro',['966'],'Partida, 1.0','partida-popular',fim=.7,ganho=-8);curto('partida-gasto',cor('189',0,3.4),'carro',['189'],'Partida, 1.1 rodado','partida-gasto',fim=.7,ganho=-8);curto('partida-dificil',cor('872',.1,13),'carro',['872'],'Partida difícil, custa a pegar',fim=.8,ganho=-8);curto('partida-diesel',cor('967',0,3.6),'carro',['967'],'Partida, diesel',fim=.7,ganho=-8)
    curto('partida-moto',cor('fs211667',1.2,4),'carro',['fs211667'],'Partida, moto 600',fim=.7,ganho=-8);curto('partida-pedal',cor('fs202809',2.6,4),'carro',['fs202809'],'Partida no pedal, moto 160',fim=.4,ganho=-8)
    direto('cabine-asfalto','505',3,33,'carro','Rodando a 80 km/h, de dentro',bus='cabine',ganho=-6);direto('cabine-asfalto-2','fs237374',46,78,'carro','Rodando na cidade, de dentro',bus='cabine',ganho=-6)
    if os.path.exists(F+'fs795866.flac'):direto('cabine-molhado','fs795866',10,40,'carro','Rodando na chuva, de dentro',bus='cabine',ganho=-6)
def buzina():
    B=[('popular','969',1.45,2.05,'Buzina popular'),('hatch','850',4.4,6.9,'Buzina de hatch antigo'),('van','968',3.05,3.75,'Buzina de van'),('sedan','258',.12,1.5,'Buzina de sedã atual'),('antiga','256',.1,1.3,'Buzina de carro antigo'),('moto','3505',.06,.45,'Buzina de moto'),('scooter','fs721413',.5,.78,'Buzina de scooter'),('onibus','3594',.05,.62,'Buzina de ônibus'),('caminhao','2721',.08,.95,'Buzina de caminhão')]
    for n,k,a,b,nm in B:
        x=cor(k,a,b);t0=max(0,ataque(A(k),max(0,a-.5),a+.2)-.004) if k!='850' else .17
        curto(f'buzina-{n}',cor(k,t0,t0+(.42 if k in('969','850','968') else min(.9,b-t0))),'buzina',[k],nm+', toque',f'buzina-{n}',fim=.05,ganho=-4)
        textura(f'buzina-{n}-segura',[x],'buzina',[k],nm+', segurando',1.6,ov=min(.12,(b-a)/5),mx=3,ganho=-3)
def alarme():
    k='968';x=canal(A(k))[int(3.03*SR):int(3.45*SR)]
    z=np.zeros(int(.86*SR));x=borda(x,.003,.03);z[:len(x)]=x;grava('alarme-carro',np.tile(z,4),'buzina',sf([k]),'Alarme de carro disparado',loop=True,nivel=-20,evento='alarme-carro',ganho=-2,nota='toque de buzina gravado, repetido')
    y=canal(A('fs157866'))[2*SR:10*SR];w,q=laco(hp(S.resample_poly(y,170,100),300),None,.03,bus=.8);grava('sirene-ambulancia',w,'sirene',sf(['fs157866']),'Sirene de ambulância',loop=True,nivel=-20,evento='sirene-ambulancia',ganho=-1,nota='a sirene de toque rápido, mais lenta e grave: provisória')
def tiro_extra():
    for i,k in enumerate(['1355','1356','1357','1358','1359','1360'],1):
        a=ataque(A(k));x=cor(k,a-.003,a+.75);curto(f'capsula-concreto-{i}',x,'capsula',[k],f'Cápsula no concreto {i}','capsula-concreto',corte=400,ganho=-14)
        if i<=4:curto(f'capsula-asfalto-{i}',prat(lp(x,7000,1),2500,-5,True),'capsula',[k],f'Cápsula no asfalto {i}','capsula-asfalto',corte=300,ganho=-17,nota='cápsula em concreto, abafada')
    can=[canal(A('246'))[:int(.5*SR)],canal(A('247'))[:int(.5*SR)],canal(A('246'))[int(.45*SR):int(.95*SR)]];ag=gol('690',.7,.3)
    for i in range(3):
        k=['1361','1362','1363'][i];a=ataque(A(k));x=cor(k,a-.003,a+.6)
        curto(f'capsula-metal-{i+1}',soma((x,0,0),(can[i],.002,-7)),'capsula',[k,['246','247','246'][i]],f'Cápsula em lata {i+1}','capsula-metal',corte=300,ganho=-13)
        curto(f'capsula-poca-{i+1}',soma((bp(cor('690',ag[i+1]-.004,ag[i+1]+.3),700,9000,1),0,0),(lp(x,3000),0,-14)),'capsula',['690',k],f'Cápsula na poça {i+1}','capsula-poca',corte=300,fim=.15,ganho=-20,nota='montagem: respingo e cápsula')
    y=canal(A('fs755522'));ped=canal(A('fs179341'))
    for i,(a,b) in enumerate([(.14,.45),(1.06,2.37),(8.49,5.03),(9.77,9.9)],1):curto(f'impacto-parede-{i}',sat(soma((y[int((a-.003)*SR):int((a+.3)*SR)],0,0),(ped[int(b*SR):int((b+.7)*SR)],.03,-11)),6),'impacto',['fs755522','fs179341'],f'Bala na parede {i}','impacto-parede',fim=.25,ganho=-6)
    for i,(k,a,d) in enumerate([('fs151624',None,.45),('246',0,.4),('247',0,.45),('1266',3.65,.4)],1):
        a=ataque(A(k),lim=.5) if a is None else a;curto(f'impacto-lataria-{i}',sat(prat(cor(k,max(0,a-.003),a+d),180,4),7),'impacto',[k],f'Bala na lataria {i}','impacto-lataria',fim=.15,ganho=-6)
    for i,(k,a) in enumerate([('771',None),('1591',None),('387',None)],1):
        a=ataque(A(k)) if a is None else a;curto(f'impacto-vidro-{i}',cor(k,max(0,a-.003),a+.9),'impacto',[k],f'Bala no vidro {i}','impacto-vidro',corte=200,fim=.3,ganho=-6)
    for i,(k,m) in enumerate([('2460',6.52),('2463',7.84),('2459',1.54)],1):curto(f'impacto-corpo-{i}',lp(soma((lento(cor(k,.04,.4),.8),0,0),(cor('495',m,m+.2),.004,-10)),4500),'impacto',[k,'495'],f'Bala no corpo {i}','impacto-corpo',corte=40,ganho=-9)
def luta():
    for i,k in enumerate(['2459','2460','2461','2462','2463','2464','2465','2466','2467','2468'],1):a=ataque(A(k),lim=.3);curto(f'soco-{i}',cor(k,max(0,a-.02),a+.45),'luta',[k],f'Soco {i}','soco',corte=45,ganho=-9)
    serie('soco-forte','444','luta','Soco forte',.5,6,.8,.4,antes=.01,corte=38,ganho=-6);serie('chute','806','luta','Chute',.5,5,.8,.3,antes=.01,corte=35,trat=lambda x:lento(lp(x,3800,1),.82),ganho=-6,nota='soco gravado, mais grave');serie('tapa','597','luta','Tapa',.35,6,.7,.4,ganho=-10)
    for i,k in enumerate(['2452','2453','2456'],1):curto(f'corpo-cai-{i}',cor(k,.05,2.),'luta',[k],f'Corpo caindo {i}','corpo-cai',corte=35,ganho=-8)
def passos():
    for ev,k,nm,d,n,gap,thr,ex in [('passo-concreto-sapato','1318','Sapato no concreto',.32,10,.45,.18,{}),('passo-concreto-corrida','1319','Correndo no concreto',.26,10,.3,.25,{'ganho':-14}),('passo-concreto-tenis','514','Tênis no concreto',.24,8,.3,.2,{}),('passo-concreto-salto','166','Salto no concreto',.35,8,.45,.15,{}),('passo-piso-chinelo','179','Chinelo no azulejo',.35,8,.5,.18,{}),('passo-madeira','1515','Sapato na madeira',.4,8,.7,.16,{}),('passo-escada','606','Escada de pedra',.35,8,.5,.15,{}),('passo-brita','510','Brita',.42,7,.5,.2,{}),('passo-grama','1253','Grama',.45,7,.7,.16,{}),('passo-poca','690','Poça',.5,9,.7,.22,{}),('passo-lama','495','Lama',.4,7,.5,.2,{})]:
        ex={'ganho':-18,**ex};serie(ev,k,'passo',nm,d,n,gap,thr,antes=.012,fim=.12,corte=70,**ex)
    curto('pulo-concreto',cor('1836',.35,.85),'passo',['1836'],'Pulo no concreto',ganho=-9)
def chuva():
    direto('chuva-asfalto','1019',2,38,'chuva','Chuva no asfalto',est=True,ganho=-3);direto('chuva-gotas','1289',1,39,'chuva','Pingos grossos no concreto',ganho=-8,nivel=-23);direto('chuva-poca','1290',1,39,'chuva','Chuva na poça',ganho=-8,nivel=-23)
    direto('chuva-teto-carro','1293',1,30,'chuva','Chuva no teto do carro, de dentro',bus='cabine',ganho=-5);direto('chuva-forte-teto','1294',1,30,'chuva','Temporal no teto do carro',bus='cabine',ganho=-3);direto('chuva-parabrisa','1295',1,30,'chuva','Chuva no para-brisa, de dentro',bus='cabine',ganho=-7)
    direto('chuva-guarda-chuva','2679',6,28,'chuva','Debaixo do guarda-chuva',est=True,ganho=-5)
    if os.path.exists(F+'1291.flac'):direto('chuva-lata','1291',1,30,'chuva','Chuva em lata',ganho=-9)
    for i,(k,p) in enumerate([('3113',0),('2718',1),('3114',1),('3115',1),('3179',1),('3180',1)],1):
        x=A(k);x=x if x.shape[1]==1 else x;y=canal(x);a=max(0,ataque(x,lim=.1)-.03);y=limpa(y[int(a*SR):],.7);curto(f'trovao-{i}',limita(y/np.abs(y).max(),-4),'trovao',[k],f'Trovão {i}','trovao-perto' if not p else 'trovao',fim=2.,ini=.01,corte=22,ganho=0 if not p else -3)
def rua():
    y=limpa(hp(canal(A('fs469411'))[int(1.25*SR):int(6.6*SR)],350),1.);from scipy.ndimage import gaussian_filter1d;e=np.sqrt(gaussian_filter1d(y*y,.35*SR));y=y/(e/e.max())**.85;y,q=laco(y,None,.2,bus=.25);r=grava('sirene-uivo',y,'sirene',sf(['fs469411']),'Sirene, uivo longo (gravada na rua)',loop=True,nivel=-20,evento='sirene-uivo');print('uivo',r['dur'],round(q,2))
    y,q=laco(hp(canal(A('fs157866'))[2*SR:10*SR],300),None,.03,bus=.5);r=grava('sirene-curta',y,'sirene',sf(['fs157866']),'Sirene, toque rápido (caixa de sirene real)',loop=True,nivel=-20,evento='sirene-curta',ganho=-1);print('curta',r['dur'],round(q,2))
    curto('metro-chega',cor('3041',1.5,25,False),'veiculo',['3041'],'Metrô chegando na plataforma',fim=2,ini=.4,ganho=-3);curto('metro-sai',cor('3043',5,28,False),'veiculo',['3043'],'Metrô parando e saindo',fim=2,ini=.4,ganho=-3);direto('metro-dentro','3042',1,26,'veiculo','Dentro do vagão',est=True,ganho=-3);curto('metro-passa',cor('3596',.4,8,False),'veiculo',['3596'],'Metrô passando',fim=1,ini=.3)
    curto('onibus-chega',cor('fs454420',0,12.5),'veiculo',['fs454420'],'Ônibus encostando e soltando o ar',fim=1,ini=.1);curto('onibus-sai',cor('fs607820',2.8,18),'veiculo',['fs607820'],'Ônibus soltando o freio e saindo',fim=1.5,ini=.1);curto('freio-a-ar',cor('1490',.1,.88),'veiculo',['1490'],'Freio a ar',ganho=-6)
    for i,(k,a,b) in enumerate([('fs536173',4,20),('533',0,5.6),('906',.5,9.5)],1):curto(f'moto-passa-{i}',cor(k,a,b),'veiculo',[k],f'Moto passando {i}','moto-passa',fim=1.2,ini=.3,ganho=-3)
    for i,(k,a,b) in enumerate([('2987',3,14),('2996',3,13)],1):curto(f'carro-passa-{i}',cor(k,a,b),'veiculo',[k],f'Carro passando a 50 km/h {i}','carro-passa',fim=1.5,ini=.5,ganho=-6)
    for i,t in enumerate((5.4,18.45,31.1),3):curto(f'carro-passa-{i}',cor('556',t-4,t+4.2),'veiculo',['556'],f'Carro passando a 80 km/h {i}','carro-passa',fim=2,ini=1.2,ganho=-3)
    direto('helicoptero-perto','264',.2,4.8,'veiculo','Helicóptero perto',xf=.25,ganho=0);curto('helicoptero-passa',cor('861',14,39.5),'veiculo',['861'],'Helicóptero passando',fim=3,ini=2)
def ambiente():
    P=dict(est=True);direto('paulista-dia','fs255142',3,79,'ambiente','Paulista de dia (gravada em São Paulo)',xf=2.,trat=nivela,**P)
    direto('paulista-obra','fs561463',4,84,'ambiente','Paulista com bate-estaca ao longe (gravada na Consolação)',xf=1.2,ganho=-2,**P)
    direto('periferia-dia','fs234228',8,60,'ambiente','Rua de bairro, criança e cachorro (gravada no Rio)',xf=2.,ganho=-4,**P)
    direto('mooca-dia','2722',9,39,'ambiente','Cruzamento de bairro',xf=1.5,ganho=-3,nota='gravado perto de Paris',**P)
    noite='fs590763' if os.path.exists(F+'fs590763.flac') else '680';t=(26,100) if noite!='680' else (24,39.5)
    direto('paulista-noite',noite,*t,'ambiente','Avenida de madrugada',xf=1.5,trat=nivela,ganho=-9,nota='gravação de outra cidade',**P)
    # murmúrio: os pedaços são embaralhados, então não sobra palavra de língua nenhuma
    for id,ks,nm,g,d in(('multidao',['526','2728'],'Multidão, murmúrio',-3,16.),('criancas-longe',['1082'],'Crianças ao longe, no parque',-10,16.)):
        Y=[bp(cor(k,1,39),160,3800 if id=='multidao' else 5200,1) for k in ks];y,c=tece(uniforme(Y,8),d,.02,seed=4,ov=.2);y2,_=tece(uniforme(Y,8),d,.02,seed=9,ov=.2);n=min(len(y),len(y2));z,q=laco(np.stack([y[:n]+.35*y2[:n],y2[:n]+.35*y[:n]],1),d,.4,casa=False);r=grava(id,z,'ambiente',sf(ks),nm,loop=True,nivel=-20,evento=id,ganho=g,nota='pedaços embaralhados para não se entender a língua');print(id,r['dur'],r['emenda'])
    # lugares montados: gente embaralhada (sem língua) por cima de um fundo de cidade
    def monta(id,nome,gente,fundo,t0,g1,g2,d=32.,ganho=-3,etapa=1,nota='montagem de gente e cidade; pedaços embaralhados para não se entender a língua'):
        if not all(os.path.exists(F+k+'.flac') for k in gente+[fundo]):print('falta fonte para',id);return
        Y=[bp(cor(k,1,min(39,len(A(k))/SR-1)),150,4200,1) for k in gente];E=[tece(uniforme(Y,8),d+1,.02,seed=q,ov=.22)[0] for q in(3,8)];n=int((d+.9)*SR);b=A(fundo)[int(t0*SR):int(t0*SR)+n];b=hp(b if b.shape[1]>1 else np.repeat(b,2,1),38);n=min(n,len(b));e=np.stack([E[0][:n]+.3*E[1][:n],E[1][:n]+.3*E[0][:n]],1);r=lambda x:x/np.sqrt((x**2).mean());z,q=laco(r(e)*lin(g1)+r(b[:n])*lin(g2),None,.8,casa=False)
        f=grava(id,z,'ambiente',sf(gente+[fundo]),nome,loop=True,nivel=-20,evento=id,ganho=ganho,nota=nota);print(id,f['dur'],f['emenda'],f['med'])
    monta('paulista-domingo','Paulista aberta, domingo',['526','2728','1082'],'fs255142',20,0,-9)
    monta('augusta-noite','Augusta à noite, porta de bar',['480','526'],noite,40,0,-4,ganho=-2)
    if os.path.exists(F+'fs106839.flac'):direto('centro-dia','fs106839',3,60,'ambiente','Avenida movimentada, gente e ônibus',xf=2.,trat=lambda x:nivela(x,.75),ganho=-1,nota='gravação de outra cidade',**P)
    if os.path.exists(F+'904.flac'):direto('parque-folhas','904',2,38,'ambiente','Vento nas árvores do parque',xf=1.5,ganho=-8,**P)
def interface():
    I=[('ui-passa',lp(cor('3110',.415,.46),6500),['3110'],'Passa pela opção',-26),('ui-confirma',soma((cor('1506',.78,1.),0,0),(lento(lp(cor('3110',.415,.47),2500),.5),0,-4)),['1506','3110'],'Confirma',-20),('ui-volta',lento(lp(cor('3510',.18,.4),3800),.85),['3510'],'Volta',-22),('ui-erro',soma((lp(cor('190',.03,.25),1600),0,0),(lp(cor('190',.03,.25),1600),.11,-2)),['190'],'Não pode',-20),('ui-liga',cor('190',.03,.35),['190'],'Liga ou desliga',-22)]
    for id,x,ks,nm,g in I:curto(id,x,'interface',ks,nm,fim=.03,ganho=g)
    x=lento(lp(canal(A('2358'))[int(1.82*SR):int(3.*SR)],500),.55);n=len(x);e=np.minimum(1,np.arange(n)/SR/.18)*np.exp(-np.arange(n)/SR/.5);curto('ui-transicao',x*e,'interface',['2358'],'Transição, um "uom" grave',fim=.3,ini=.02,corte=30,ganho=-16)
    m=cor('644',0,1) if False else None
if __name__=='__main__':
    for f in (sys.argv[1:] or ['carro','buzina','alarme','tiro_extra','luta','passos','chuva','rua','ambiente','interface']):globals()[f]()
