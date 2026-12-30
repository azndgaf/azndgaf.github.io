import importlib,subprocess,sys,os,re
import numpy as np
from PIL import Image
from lapis import dd
FT='font-family="Inter Display,Inter,DejaVu Sans Condensed,Arial Narrow,sans-serif"'
D={
'ele1':dict(t='ELE 1',s='o couro de todo dia',dx=110,
 h=['Comprou usada, de um motoboy, por R$ 180.','O forro vinho uma costureira trocou depois.','Esconde o celular que não atende, no bolso','de dentro, do lado do coração.'],
 l=['a chave na mão, a corrente no peito,','o celular escondido'],
 c=[('#302b2d','couro 1,2 mm, brilho no ombro'),('#6a2f2c','forro vinho'),('#efeae0','camiseta lavada mil vezes'),('#2f3646','denim cru, já marcado'),('#b77a45','sola caramelo')],
 m=[(705,556,'quina do ombro'),(706,1092,'barra do couro, no osso do quadril'),(700,1212,'camiseta sobra 12 aqui, 18 no molde'),(806,1960,'quebra da calça no tênis')],
 a='O peso está na perna direita. A mão no bolso levanta a barra da jaqueta desse lado e amassa a camiseta. Nada é simétrico.'),
'ele2':dict(t='ELE 2',s='madrugada fria, ninguém me viu',dx=-10,
 h=['Moletom de feira, R$ 90. O jeans era do pai.','A calça tem bolso porque ele usa todos.','Esconde as duas mãos.'],
 l=['celular na coxa, isqueiro no jeans,','as mãos no canguru'],
 c=[('#a5a19b','moletom mescla 480 g'),('#5a7391','jeans lavado, linha caramelo'),('#5b5342','sarja oliva'),('#2f2c2d','tênis escuro, linha clara')],
 m=[(862,566,'ombro caído 7 além do osso'),(892,1128,'barra do jeans'),(822,1198,'moletom aparece 6'),(884,1560,'bolso cheio muda a coxa')],
 a='Ele empurra as mãos para baixo e o ombro sobe. O jeans não fecha por cima do moletom: abre e cai para trás do braço.'),
'ele3':dict(t='ELE 3',s='34 graus, foi só buscar pão',dx=0,
 h=['Regata de pacote com três, R$ 40.','A bermuda era calça: ele cortou na tesoura.','Não esconde nada, e é isso que engana.'],
 l=['a sacola do pão, a corrente fina,','o dinheiro trocado no bolso'],
 c=[('#ece6da','canelado que estica no peito'),('#4a4b50','jeans preto que virou cinza'),('#c9a565','palmilha de esteira'),('#7c2b2a','tira vinho'),('#e3b95c','corrente folheada')],
 m=[(778,592,'alça 4,5'),(808,1150,'barra solta, mais alta do lado do braço'),(818,1655,'barra a fio, 10 abaixo do joelho')],
 a='O braço levantado puxa a regata inteira: a barra sobe desse lado e as dobras saem da axila. Do outro lado ela cai reta.'),
'ela1':dict(t='ELA 1',s='a jaqueta é dele',dx=-120,
 h=['Pegou emprestada em março e não devolveu.','A calça é de brechó, R$ 60, ajustada na cintura.','Esconde o que está no bolso de dentro dele.'],
 l=['a jaqueta dele, a chave que veio junto,','um bilhete que ela já leu'],
 c=[('#302b2d','a mesma jaqueta, agora grande'),('#6a2f2c','forro que aparece'),('#b8483c','top canelado'),('#c2a981','alfaiataria leve com pregas'),('#b77a45','bico do tênis')],
 m=[(1000,860,'ombro dela fica dentro do dele'),(960,1272,'barra no quadril, não na cintura'),(812,1000,'cós na cintura fina'),(918,2022,'boca cobre o tênis')],
 a='Um lado escorregou do ombro e a gola despencou junto. Três volumes: jaqueta larga, cintura fina, calça larga.'),
'ela2':dict(t='ELA 2',s='dá para correr com isso',dx=120,
 h=['O vestido é de uma loja da galeria, R$ 120.','O casaco é de garoa: São Paulo muda às cinco.','Esconde o cinto de pano por baixo do nó.'],
 l=['o elástico no pulso, o casaco amarrado,','o dinheiro dentro da meia'],
 c=[('#e6c65f','viscose no viés, com queda'),('#7a2f3c','moletom fino vinho'),('#f4efe4','meia'),('#2a5b8c','linha azul do tênis')],
 m=[(648,796,'decote cai em curva, sobra 7'),(700,1066,'nó fora do centro'),(792,1762,'barra na canela, abre no passo'),(690,1950,'tênis de correr')],
 a='Ela está andando. O viés segura no quadril e solta embaixo; a fenda abre na perna que vem para a frente.'),
'ela3':dict(t='ELA 3',s='dona da calçada desde 2003',dx=50,
 h=['Era da irmã mais velha, que guardou.','A fita do escadão foi costurada em casa.','Esconde que esperou a tarde toda para sair.'],
 l=['as argolas, o celular com pingente,','o batom no bolso do agasalho'],
 c=[('#1f6a68','helanca com brilho'),('#efe6d2','fita e vivo cru'),('#d8512f','escadão vermelho'),('#e8c063','argola de 6 cm')],
 m=[(776,660,'fita nasce no ombro'),(744,1092,'barra curta de ribana'),(742,1158,'cós baixo, pele entre os dois'),(912,2024,'boca larga arrasta')],
 a='O quadril sai para um lado e o ombro responde. A peça é justa em cima e abre do joelho para baixo.'),
}
def quebra(t,n):
    o=[];l=''
    for w in t.split():
        if len(l)+len(w)+1>n:o.append(l);l=w
        else:l=(l+' '+w).strip()
    return o+[l]
def faz(k):
    d=D[k];p,F=importlib.import_module(k).desenha();W,H=1860,2200;dx=d['dx'];dy=30
    corpo=f'<g transform="translate({dx} {dy})">'+''.join(F.o)+'</g>'
    X=1270;o=[f'<rect width="{W}" height="{H}" fill="#e9e4dc"/>',f'<text x="70" y="150" {FT} font-size="104" font-weight="800" fill="#1b1a1c">{d["t"]}</text>',f'<text x="74" y="200" {FT} font-size="36" fill="#6d6560">{d["s"]}</text>']
    ys=[]
    for x,y,t in d['m']:
        yy=y+dy;ty=yy
        while any(abs(ty-q)<74 for q in ys):ty+=8
        ys.append(ty);o.append(f'<path d="M{x+dx+12} {yy}L{X-60} {ty}H{X-14}" fill="none" stroke="#b3292a" stroke-width="2"/><circle cx="{x+dx+12}" cy="{yy}" r="5" fill="#b3292a"/><text x="{X}" y="{ty+9}" {FT} font-size="27" font-weight="600" fill="#b3292a">{t}</text><text x="{X}" y="{ty+38}" {FT} font-size="22" fill="#6d6560">a {max(0,(2062-y)/10):.0f} cm do chão</text>')
    # blocos de texto nos vaos livres da coluna
    bl=[('',d['h'],28,'#1b1a1c')]
    def bloco(y,ls,tam,cor,peso=400):
        for i,l in enumerate(ls):o.append(f'<text x="{X}" y="{y+i*(tam+10)}" {FT} font-size="{tam}" font-weight="{peso}" fill="{cor}">{l}</text>')
        return y+len(ls)*(tam+10)
    livre=[(120,min(ys)-60)]+[(a+80,b-60) for a,b in zip(sorted(ys),sorted(ys)[1:]+[H-20])]
    blocos=[('h',len(d['h'])*38),('l',len(d['l'])*36+40),('c',len(d['c'])*52),('a',len(quebra(d['a'],44))*34)]
    usados=[]
    for nome,alt in blocos:
        for i,(a,b) in enumerate(livre):
            if b-a>=alt:break
        else:raise SystemExit((k,nome,livre))
        if nome=='h':f=bloco(a+20,d['h'],28,'#1b1a1c')
        elif nome=='l':f=bloco(a+20,['carrega'],22,'#6d6560');f=bloco(f,d['l'],26,'#1b1a1c')
        elif nome=='c':
            for j,(c,t) in enumerate(d['c']):o.append(f'<rect x="{X}" y="{a+j*52}" width="70" height="40" fill="{c}" stroke="#1b1a1c" stroke-width="1.5"/><text x="{X+86}" y="{a+j*52+29}" {FT} font-size="25" fill="#1b1a1c">{t}</text>')
            f=a+len(d['c'])*52
        else:f=bloco(a+20,quebra(d['a'],44),24,'#1b1a1c')
        livre[i]=(f+34,b)
    svg=F.svg('',['<title>'+d['t']+': croqui</title>']+[o[0],corpo]+o[1:]).replace(f'viewBox="0 0 {F.W} {F.H}" width="{F.W}" height="{F.H}"',f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"',1)
    open(f'croqui_{k}.svg','w').write(svg);subprocess.run(['rsvg-convert','--unlimited',f'croqui_{k}.svg','-o',f'croqui_{k}.png'],check=True)
    # figura solta transparente, para a silhueta
    open('_s.svg','w').write(re.sub(r'<ellipse [^>]*fill="#3a2f2c"[^>]*/>','',F.svg('')));subprocess.run(['rsvg-convert','--unlimited','_s.svg','-o',f'fig_{k}.png'],check=True)
def silhueta():
    ks=list(D);T=[]
    for k in ks:
        a=np.array(Image.open(f'fig_{k}.png'))[...,3]>150;T.append(a)
    from PIL import ImageDraw,ImageFont
    fo=lambda t:ImageFont.truetype(subprocess.run(['fc-match','-f','%{file}','DejaVu Sans Condensed:bold'],capture_output=True,text=True).stdout,t)
    # tela 1080p, lente de 60 graus na vertical: 1 cm = 1080/(2*d*tan30)/100 px
    px=lambda d:1080/(2*d*np.tan(np.radians(30)))/100/10
    im=Image.new('RGB',(3300,1500),'#e9e4dc');g=ImageDraw.Draw(im)
    g.text((60,40),'TESTE DA SILHUETA',font=fo(54),fill='#1b1a1c');g.text((60,108),'tela 1080p, lente de 60°, tamanho real de jogo. Sem cor, sem linha, sem rosto.',font=fo(28),fill='#6d6560')
    for i,(k,a) in enumerate(zip(ks,T)):
        ys,xs=np.where(a);cx=(xs.min()+xs.max())//2;m=Image.fromarray((~a*255).astype(np.uint8))
        for d,base in((2,1080),(10,1420)):
            s=px(d);r=Image.fromarray(np.where(a,255,0).astype(np.uint8)).resize((round(1200*s),round(2150*s)),Image.LANCZOS)
            x=330+i*530-round(cx*s);y=base-round(2062*s);im.paste(Image.new('RGB',r.size,'#0b0a0b'),(x,y),r)
        g.text((330+i*530,1110),D[k]['t'],font=fo(30),fill='#b3292a',anchor='mm')
    g.text((60,1050),'a 2 m',font=fo(30),fill='#6d6560');g.text((60,1390),'a 10 m',font=fo(30),fill='#6d6560');im.save('silhueta.png')
if __name__=='__main__':
    for k in sys.argv[1:] or D:faz(k)
    silhueta()
