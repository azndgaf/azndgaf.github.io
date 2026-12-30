import json,base64,subprocess,numpy as np,os
from rua_lib import O,S
J=[s for s in json.load(open(O+'som-rua.json'))['sons'] if s.get('estado','').startswith('aprovado')];T={s['arquivo'].split('/')[-1][:-5] for s in J};f=lambda **k:k
def c(s):return {a.split(':')[0]:float(a.split(':')[1]) if ':' in a else 1 for a in s.split()}
def e(p,de,ate,k=1):return dict(p=p,de=de,ate=ate,k=k)
H=dict(madrugada=f(n='Madrugada',c=['#0a0d18','#1b1a1f'],cama=c('cama-madrugada'),ev=[e('carro-longe',18,45),e('moto-longe',40,90),e('cachorro-longe',30,70),e('apito-guarda',45,100)]),
noite=f(n='Noite',c=['#141a30','#3a2a22'],cama=c('cama-noite vozes-longe-noite'),ev=[e('carro-longe',7,18),e('moto-longe',18,45),e('onibus-longe',25,55),e('sirene-longe',70,160),e('cachorro-longe',60,140,.7)]))
if os.path.exists('/home/claude/som/rua_horas.json'):H=json.load(open('/home/claude/som/rua_horas.json'))|{}
CL=dict(seco=f(n='Seco',cama={}),garoa=f(n='Garoa',cama=c('garoa'),ev=[e('carro-molhado',18,40,.7)]),chuva=f(n='Chuva',cama=c('chuva-asfalto-media chuva-poca:.4'),ev=[e('carro-molhado',12,28),e('trovao-longe',28,60)]),temporal=f(n='Temporal',cama=c('chuva-asfalto-forte chuva-beirada:.7 chuva-asfalto-media:.5'),ev=[e('trovao-longe',14,30),e('trovao-perto',16,38)]),parou=f(n='Parou agora',cama=c('pingando-rua pingando-arvore:.6 chuva-sarjeta:.25'),ev=[e('goteira',.7,2.6),e('carro-molhado',12,28),e('trovao-longe',50,110,.4)]))
p=lambda g,m,t,d='':dict(garoa=c(g),chuva=c(m),temporal=c(t),parou=c(d))
LG=dict(calcada=f(n='Calçada'),toldo=f(n='Debaixo do toldo',por=p('chuva-toldo:.3','chuva-toldo chuva-calha:.4','chuva-toldo:1.5 chuva-toldo-zinco:.6 chuva-calha','chuva-calha:.3')),guarda=f(n='De guarda-chuva',por=p('chuva-guarda-chuva:.35','chuva-guarda-chuva','chuva-guarda-chuva:1.6')),carro=f(n='Ao lado do carro',por=p('chuva-carro:.25 chuva-lata:.3','chuva-carro chuva-lata:.6','chuva-carro-forte chuva-lata')),sarjeta=f(n='Na sarjeta',por=p('chuva-sarjeta:.3','chuva-sarjeta chuva-poca','chuva-sarjeta:1.6 chuva-poca','chuva-sarjeta:.8')),arvore=f(n='Debaixo da árvore',por=p('garoa-folha','chuva-folha','chuva-folha-forte:1.4','pingando-arvore:1.3')))
if 'chuva-guarda-chuva' not in T:del LG['guarda']
D=lambda n,k,ev:f(n=n,dentro=True,cama=c(k),ev=ev)
if 'geladeira-quitanda' in T:LG['quitanda']=D('Dentro da Quitanda','geladeira-quitanda ventilador-velho lampada-velha radio-baixo tom-quitanda',[e('geladeira-liga',50,110),e('radio-chia',15,40)])
if 'tom-hotel' in T:LG['hotel']=D('Dentro do Hotel','tom-hotel lampada-velha:.5 geladeira-hotel ar-hotel',[e('hotel-passo',30,80),e('hotel-porta',45,120),e('hotel-cano',40,100)])
NO={'chuva-asfalto-media':'Chuva no asfalto','chuva-asfalto-forte':'Chuva forte no asfalto','chuva-poca':'Chuva na poça','chuva-toldo':'Chuva no toldo de lona','chuva-toldo-zinco':'Chuva no toldo de zinco','chuva-carro':'Chuva no teto do carro','chuva-carro-forte':'Chuva forte no carro','chuva-lata':'Chuva na lata','chuva-guarda-chuva':'Chuva no guarda-chuva','chuva-folha':'Chuva na folha','chuva-folha-forte':'Chuva forte na folha','chuva-sarjeta':'Sarjeta correndo','chuva-calha':'Calha','chuva-beirada':'Água caindo da marquise','garoa':'Garoa','garoa-folha':'Garoa na árvore','goteira':'Goteira','trovao-longe':'Trovão longe','trovao-perto':'Trovão perto','cama-madrugada':'Fundo da madrugada','cama-noite':'Fundo da noite','vozes-longe-noite':'Vozes longe','apito-guarda':'Apito do guarda noturno','cachorro-longe':'Cachorro longe','carro-longe':'Carro longe','moto-longe':'Moto longe','onibus-longe':'Ônibus longe','sirene-longe':'Sirene longe','pingando-rua':'Rua pingando','pingando-arvore':'Árvore pingando','carro-molhado':'Carro no molhado','vento-predios':'Vento entre prédios','geladeira-quitanda':'Geladeira da Quitanda','geladeira-liga':'Geladeira ligando','ventilador-velho':'Ventilador velho','lampada-velha':'Lâmpada velha','radio-baixo':'Rádio baixo','radio-chia':'Rádio chiando','tom-quitanda':'Ar da Quitanda','tom-hotel':'Ar do Hotel','geladeira-hotel':'Frigobar do Hotel','ar-hotel':'Exaustor do Hotel','hotel-passo':'Passo no corredor','hotel-porta':'Porta no corredor','hotel-cano':'Cano na parede'}
A=[]
for s in J:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',O+s['arquivo'],'-ac','2','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2);P=int(.1*S);n=s['arquivo'].split('/')[-1][:-5]
    if s['laco']:x=np.concatenate([x[-P:],x,x[:P]])
    b=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(S),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','48k' if s['centro_hz']<450 else '80k','-f','mp3','-'],input=x.tobytes(),capture_output=True,check=True).stdout
    A.append(dict(n=n,g=s['ganho'],l=s['laco'],d=s['dur'],s='loja' if s['grupo'] in('quitanda','hotel','loja') else 'rua',b=base64.b64encode(b).decode()))
j=lambda x:json.dumps(x,ensure_ascii=False)
U=set(T)
for G in(H,CL,LG):
    for k,v in G.items():
        for m in [v.get('cama',{})]+list(v.get('por',{}).values()):
            for a in m:
                if a not in U:print('falta',k,a)
t=open('/home/claude/som/pagina-rua-modelo.html').read().replace('/*DADOS*/',f'const A={j(A)},HORAS={j(H)},CLIMAS={j(CL)},LUGARES={j(LG)},NOMES={j(NO)};');open(O+'ouvir-rua.html','w').write(t);print(len(A),round(len(t)/1e6,1),'MB')
