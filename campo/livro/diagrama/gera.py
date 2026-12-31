import json
EM='/_blob/a13cdb90356da288ac4fe7850faa28a8'; MF='/_blob/c37bfba7b33bb4de378e480bf5e7e807'
I=dict(augusta='8f506024916e60e3eeda427b3ddba998',santana='90c904b5bf522bfacc96ab3fc7135e53',tosco='b4e605ab3b94e3ec5ca87ef59f4ca8c8',mapa='3c8a4780b9ba593e72d9d2ff279d2492',maofeia='b03f1622b97787a96643acb37f2b92aa',mao1='115debff3354e63e44cbd74d441d8841',mao2='374bd22497fa1c6eb75bd267c658e9d5',ele2='4086211cc579c417f25cab309212d5b4',ele3='87fd3a0708183a8998995a93e852cfa4',olhos='7a73fe056744542000d3eb5ffbcc2b27',branco='dee0cd17c594487ef5c293e741e0c46e',preto='df1e94c74a99cefc0a374e77a26b4ea2',gente='f98fb0bb50f06b3848ba4d46e675b8ec',dia='cb80b535913c6fc61e5d49f50b371f1a',noite='1a4a9db8586e8139af6ccb887c95e6ae',fela1='8583d66afe082122bcb8b5d46d853adf',fele3='72473ba8e2bb3046b63f03b1c013fd7a',fela3='3b0dd806867ef6fa9f72c13e33d3b667',quitanda='3ddd97f679f21a19bf5d6415937f5266',bueiro='4843cf85a450267ba8c35f6a9020ceba',macaneta='737d0a921ab9afe6f377e428958b8d28')
P="'Empena Rolo', Impact, sans-serif"; Q="'Meio-Fio', 'Arial Narrow', sans-serif"
def pag(arq,tit,corpo,fundo='#2a2d31',tinta='#f1efe9',eixo=True):
    ex=''.join(f'<div aria-hidden="true" style="position: absolute; left: {x}px; top: 0; width: 5px; height: 1123px; background: #f0b400"></div>\n' for x in(785,797)) if eixo else ''
    open(f'project/{arq}.dc.html','w').write(f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{tit}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Overpass:wght@400;600&display=swap">
<style>
@font-face{{font-family:'Empena Rolo';src:url({EM}) format('woff2')}}
@font-face{{font-family:'Meio-Fio';src:url({MF}) format('woff2')}}
body{{margin:0}}
a{{color:#f0b400}}a:hover{{color:#fff}}
</style>
</helmet>
<div style="position: relative; width: 1587px; height: 1123px; box-sizing: border-box; overflow: hidden; background: {fundo}; font-family: Overpass, Arial, sans-serif; color: {tinta}">
{corpo}
{ex}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1587,"height":1123}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>
''')
img=lambda k,alt,x,y,w,h,pos='50% 50%',fit='cover':f'<img src="/_blob/{I[k]}" alt="{alt}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; object-fit: {fit}; object-position: {pos}">'
frase=lambda t,x,y,w,s,cor='inherit',lh='.9':f'<h1 style="position: absolute; left: {x}px; top: {y}px; width: {w}px; margin: 0; font-family: {P}; font-size: {s}px; line-height: {lh}; font-weight: 400; color: {cor}">{t}</h1>'
hora=lambda t,x,y,cor='#f0b400':f'<p style="position: absolute; left: {x}px; top: {y}px; margin: 0; font-family: {Q}; font-size: 30px; line-height: 1; letter-spacing: .02em; color: {cor}">{t}</p>'
txt=lambda t,x,w,base=None,topo=None,s=18,cor='inherit':f'<p style="position: absolute; left: {x}px; {"bottom: %dpx"%base if base is not None else "top: %dpx"%topo}; width: {w}px; margin: 0; font-size: {s}px; line-height: 1.5; text-wrap: pretty; color: {cor}">{t}</p>'
pag('Main','Capa','\n'.join([img('augusta','Um carro vermelho desce a rua Augusta do jogo, debaixo das árvores, em cima da faixa amarela',0,0,1587,1123,'26% 50%'),
 '<div aria-hidden="true" style="position: absolute; left: 0; top: 760px; width: 760px; height: 363px; background: linear-gradient(rgba(30,32,35,0), rgba(30,32,35,.55) 50%)"></div>',
 f'<h1 style="position: absolute; left: 930px; top: 502px; margin: 0; width: 650px; height: 599px"><img src="/_blob/{I["branco"]}" alt="Cr1me Hed1ondo" style="width: 650px; height: 599px; display: block"></h1>',
 f'<p style="position: absolute; left: 64px; bottom: 118px; width: 600px; margin: 0; font-family: {P}; font-size: 74px; line-height: .94">“ESsE pRojetO é o mAior soNho dA miNha viDa.”</p>',
 txt('De onde veio, por onde passou e para onde foi.',68,560,base=62,s=20)]),eixo=False)
pag('Mapa','O mapa','\n'.join([hora('31 DE DEZEMBRO, 01H08',74,78),frase('“ESse mApa<br>tá mUito<br>toscO.”',66,120,690,206),
 img('tosco','O primeiro mapa, feito de quarteirões inventados',72,809,268,242),txt('O mapa era feito de quadradinhos inventados. Ele pediu escala, rua de verdade e facilidade para somar bairro. Uma hora depois a cidade tinha 1.787 km de rua, com a ladeira medida no chão de São Paulo.',372,330,base=72),
 img('mapa','O mapa novo da ilha, com as ruas reais de São Paulo e da Baixada',793,0,794,1123),hora('02H27: NENHUMA RUA<br>ENTRAVA MAIS EM RIO',846,64,'#f1efe9')]))
pag('Arvores','As árvores','\n'.join([img('santana','Santana no mapa do jogo, com o metrô elevado e as primeiras árvores',0,0,1587,1123,'50% 100%'),hora('31 DE DEZEMBRO, 02H32',64,56,'#16181a'),
 frase('“ColocAr As priMeiras ÁrvoRes<br>pra ir tesTando o pEso.”',58,88,1480,128,'#16181a','.94'),
 '<div style="position: absolute; right: 64px; bottom: 56px; width: 392px; padding: 22px 26px 20px; background: #2a2d31"><p style="margin: 0; font-size: 18px; line-height: 1.5">Uma hora antes, isto era uma folha cinza e vazia. Agora são 90 mil árvores nas calçadas e nos parques, mata na serra e metrô passando em Santana. A máquina nem sentiu: 152 quadros por segundo.</p></div>']),eixo=False)
pag('Mao','A mão','\n'.join([hora('30 DE DEZEMBRO, 21H21',74,78),frase('“OS dEdOs<br>tUdo torTo.”',66,120,700,186),
 img('maofeia','A primeira mão, com o polegar atravessando a arma',72,844,268,207),txt('Na primeira tentativa o polegar atravessava o ferrolho. Foram quinze mãos em uma noite. No meio dela o Victor parou de explicar e fotografou a própria mão. Em cinco minutos ficou claro o que três pesquisas não mostraram: antebraço e mão são uma linha só.',372,340,base=72),
 img('mao1','A mão pronta, vista de quem segura',793,0,794,561),img('mao2','A mão pronta, vista de lado',793,561,794,562)]))
pag('Rosto','Os rostos','\n'.join([img('ele2','Rosto de um personagem do jogo, de cabeça raspada',0,0,793,1123,'50% 40%'),img('ele3','Rosto de outro personagem do jogo, de topete',793,0,794,1123,'50% 45%'),
 '<div aria-hidden="true" style="position: absolute; left: 0; top: 560px; width: 1587px; height: 563px; background: linear-gradient(rgba(24,20,18,0), rgba(24,20,18,.78) 62%)"></div>',
 hora('30 DE DEZEMBRO',64,722),frase('“CadA rostO feio,<br>já faLei que<br>qUero rEalismO.”',56,760,720,116),
 txt('Treze rostos foram para o lixo. No mesmo dia, estes dois ficaram de pé, com poro, olheira e barba por fazer.',1150,372,base=66)]))
pag('Pele','A pele','\n'.join([hora('31 DE DEZEMBRO, 00H34',74,78),frase('“A peLe<br>do cArA<br>é peLe.”',66,120,700,196),
 txt('A ferida deixou de ser um adesivo em lugar marcado. O osso embaixo manda, o corte rasga, enche e só depois transborda. Quem ditou a regra foi o Victor, em quatro minutos, sem abrir um livro de medicina.',860,560,topo=84,s=22),
 frase('98 corTes.<br>6 nariZes.',856,300,640,132,'#f0b400'),txt('Foi o que apareceu em 282 lutadores estudados. No jogo, nariz quebrado também é raro.',860,520,topo=566),
 img('olhos','O mesmo corte na sobrancelha em cinco momentos: abre, enche, transborda e escorre',0,707,1587,416,'50% 50%')]))
pag('Letra','A letra','\n'.join([hora('31 DE DEZEMBRO, 03H03',74,78,'#16181a'),frase('AaBCcDdEe<br>FGgHhIiJK<br>LMmNnOoPp<br>QqRrSsTtUu<br>VWXYZz?!',62,122,712,212,lh='.93'),
 img('preto','Cr1me Hed1ondo escrito com rolo de tinta preta',842,40,700,258,fit='contain'),
 f'<p style="position: absolute; left: 860px; top: 330px; width: 640px; margin: 0; font-family: {P}; font-size: 86px; line-height: .95">“cRiAr fonTes noSsas.”</p>',
 txt('O pixo reto de São Paulo é letra alta e estreita, feita de traço e não de contorno. Quem escreve com rolo tem a haste larga e a barra fina, porque o rolo não gosta de curva.',860,300,topo=560),
 txt('A nossa tem uma regra só dela: tudo que era deitado sobe a ladeira. A ponta sai em lasca, como o rolo saindo da parede. E cada letra tem dois desenhos, porque ninguém é repetido.',1206,300,topo=560),
 txt('Desenhada do zero nesta noite. Nenhuma assinatura de rua foi copiada: aquilo tem dono.',860,600,base=72,s=16)]),fundo='#cfcbc2',tinta='#16181a')
pag('Gente','Gente',img('gente','Dois personagens do jogo em cartazes rasgados no muro, com a frase ninguém é repetido passada de rolo',0,0,1587,1123),eixo=False)
leg=lambda t,d,x,w:f'<div style="position: absolute; left: {x}px; top: 262px; width: {w}px; display: flex; flex-direction: column; gap: 8px"><p style="margin: 0; font-family: {Q}; font-size: 30px; line-height: 1">{t}</p><p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">{d}</p></div>'
pag('Roupa','Roupa','\n'.join([frase('roUpA',60,14,700,250,lh='.86'),txt('Ninguém no jogo está vestido por acaso. A Estilista desenhou primeiro de onde a peça veio e o que ela esconde, e só depois a costura.',900,560,topo=84,s=22),
 leg('A JAQUETA É DELE','Pegou emprestada em março e não devolveu. A calça é de brechó.',72,330),leg('34 GRAUS, FOI SÓ BUSCAR PÃO','Regata de pacote com três. A bermuda era calça: ele cortou na tesoura.',600,360),leg('DONA DA CALÇADA DESDE 2003','Era da irmã mais velha, que guardou. A fita do escadão foi costurada em casa.',1120,380),
 img('fela1','Croqui dela: jaqueta de couro grande, top vermelho e calça larga',72,372,340,730,fit='contain'),img('fele3','Croqui dele: regata branca, bermuda cortada, chinelo e a sacola do pão',612,372,300,730,fit='contain'),img('fela3','Croqui dela: agasalho verde com fita na lateral e calça boca larga',1140,372,290,730,fit='contain')]),fundo='#f0b400',tinta='#16181a',eixo=False)
pag('Predio','Prédio','\n'.join([img('dia','Três ruas do jogo de dia: sobrados de tijolo, prédio de classe média e casas na ladeira',0,0,1587,331),img('noite','Três endereços de noite: vila, portaria de prédio e muro de casa rica',0,792,1587,331),
 frase('préDio',62,372,820,372,lh='1'),txt('Casa de rico e casa humilde saem do mesmo jogo de peças. Andar de 2,80, módulo de 90 centímetros, e um pé que desce três metros para a casa não ficar no ar quando a rua é ladeira.',900,560,topo=462,s=22),txt('Seis famílias de fachada para começar uma cidade inteira.',900,520,topo=650,cor='#f0b400',s=20)]),eixo=False)
pag('Coisa','Coisa','\n'.join([img('quitanda','A quitanda do jogo, com fruta, balança vermelha e a placa de fiado só amanhã',0,0,793,1123,'62% 50%'),img('bueiro','Tampa de bueiro molhada de chuva',793,0,794,412),img('macaneta','Maçaneta de latão gasta em porta verde descascada',793,412,794,412),
 frase('coiSa',862,836,400,250,lh='1'),txt('Quem faz é o uso. A tampa tem chuva, a porta perdeu tinta onde a chave bate, e na quitanda fiado é só amanhã.',1262,268,topo=868,s=18)]))
o=['Main','Gente','Mapa','Arvores','Mao','Rosto','Pele','Roupa','Predio','Coisa','Letra']; T=dict(Main='Capa',Gente='Gente',Roupa='Roupa',Predio='Prédio',Coisa='Coisa',Mapa='O mapa',Arvores='As árvores',Mao='A mão',Rosto='Os rostos',Pele='A pele',Letra='A letra')
c=json.load(open('project/canvas.json')); c['boards']={f'{n}.dc.html':dict(x=(i%2)*1667,y=(i//2)*1243,w=1587,h=1123,title=T[n]) for i,n in enumerate(o)}; c['order']=[f'{n}.dc.html' for n in o]; json.dump(c,open('project/canvas.json','w'),ensure_ascii=False)
