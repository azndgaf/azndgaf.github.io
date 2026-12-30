# a arte limpa de cada letreiro, em mm, fundo transparente. O estrago vem depois, em gasta_rua.py
import sys,subprocess,math,random
sys.path.insert(0,'../../enxoval/gera')
from vet import *
from simbolos import simb
A={}
def a(id,w,h,c,fundo=None): A[id]=(w,h,svg(w,h,c,fundo))
def gordo(t,f,h,x,y,al='m',cor='#fff',claro=None,som=None,cont=None,maxw=None,n=[0]):
    """letra de pintor: sombra chapada, contorno e meia-luz em cima"""
    o='';n[0]+=1;i=f'q{n[0]}'
    if som:
        dx,dy,c=som
        for k in range(0,int(max(abs(dx),abs(dy)))+1,3): q=k/max(abs(dx),abs(dy));o+=g(cam(t,f,h,x,y,al,c,maxw=maxw),dx*q,dy*q)
    if cont: o+=cam(t,f,h,x,y,al,cont[1],maxw=maxw,ex=f'stroke="{cont[1]}" stroke-width="{cont[0]*2}" stroke-linejoin="round"')
    o+=cam(t,f,h,x,y,al,cor,maxw=maxw)
    if claro: o+=f'<clipPath id="{i}">'+cam(t,f,h,x,y,al,'#000',maxw=maxw)+f'</clipPath><rect x="-100" y="{y-h*1.5}" width="9000" height="{h*1.02}" fill="{claro}" clip-path="url(#{i})"/>'
    return o
def fio(x,y,w,c,e=8): return f'<path d="M{x} {y}h{w}" stroke="{c}" stroke-width="{e}"/><path d="M{x+w*.03} {y+e*2.2}h{w*.94}" stroke="{c}" stroke-width="{e*.4}"/>'
def bola(x,y,r,n,c,lista=False): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#F3EAD2" if lista else c}"/>'+(f'<path d="M{x-r*.93} {y-r*.38}H{x+r*.93}A{r} {r} 0 0 1 {x+r*.93} {y+r*.38}H{x-r*.93}A{r} {r} 0 0 1 {x-r*.93} {y-r*.38}Z" fill="{c}"/>' if lista else '')+f'<circle cx="{x}" cy="{y}" r="{r*.42}" fill="#F3EAD2"/>'+cam(str(n),'archivo-black-400',r*.42,x,y+r*.21,cor='#1a1a1a')+f'<path d="M{x-r*.6} {y-r*.45}a{r*.75} {r*.75} 0 0 1 {r*.4} {-r*.33}" stroke="#fff" stroke-width="{r*.12}" fill="none" stroke-linecap="round" opacity=".8"/>'
selo=lambda x,y,s,f='#F4FBFA',a_='#F0694B',b='#A9D6DB': f'<svg x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" viewBox="-50 -50 100 100">'+simb('selo',a_,'#0B4F6C',f,b)[simb('selo',a_,'#0B4F6C',f,b).index('>')+1:]
# 1 farmácia: chapa esmaltada de 1958, a primeira da rede
P='#0B4F6C';a('farmacia',3300,760,f'<rect width="3300" height="760" fill="#E8F0EA"/><rect x="34" y="34" width="3232" height="692" fill="none" stroke="{P}" stroke-width="16"/><rect x="62" y="62" width="3176" height="636" fill="none" stroke="{P}" stroke-width="5"/>'+selo(400,380,480)+cam('FARMÁCIA','josefin-sans-700',118,720,250,'e',P,esp=.22)+gordo('Anchieta','lobster-400',290,712,600,'e',P,som=(-12,12,'#A9C9C6'))+cam('a primeira','oleo-script-400',130,3130,290,'d','#D9563A')+cam('desde 1958','josefin-sans-700',74,3130,600,'d',P,esp=.1))
# 2 padaria: caixa de acrílico leitoso, um tubo morto e o canto queimado
V='#8A1F14';a('padaria',4400,820,f'<rect width="4400" height="820" fill="#FFE9B8"/><rect y="640" width="4400" height="180" fill="{V}"/><path d="M0 640q55 -46 110 0'+'t110 0'*39+f'" fill="{V}"/>'+cam('PANIFICADORA','kanit-700',84,250,160,'e',V,esp=.25)+gordo('Ponto Final','pacifico-400',300,240,560,'e',V,som=(9,9,'#F0B04A'))+cam('PÃO QUENTE 6H E 16H','barlow-condensed-700',104,240,768,'e','#FFE9B8',esp=.06)+f'<g transform="translate(3620 330)"><ellipse rx="430" ry="150" fill="#C9792B"/><ellipse cy="-18" rx="418" ry="130" fill="#E2A04A"/>'+''.join(f'<path d="M{x-50} 60q20 -120 110 -150" stroke="#FFE3A8" stroke-width="34" fill="none" stroke-linecap="round"/>' for x in(-230,-80,70,220))+'</g>')
# 3 barbearia: adesivo recortado no vidro
o='#E9C46A';b='#F7F3E8';a('barbearia',2300,1500,cam('BARBEARIA','rye-400',150,1150,330,cor=b,esp=.08)+gordo('Pezinho','sansita-800',330,1150,760,cor=o,som=(14,14,'#1a1a1a'))+fio(420,850,1460,b,7)+cam('barba, cabelo e conselho','oleo-script-400',118,1150,1030,cor=b)+cam('O CONSELHO É DE GRAÇA','barlow-condensed-700',60,1150,1150,cor=b,esp=.14)+f'<g transform="translate(1150 1330)"><path d="M-330 -44H330L380 0L330 44H-330Z" fill="none" stroke="{o}" stroke-width="9"/>'+cam('seg a sáb, 9 às 20','barlow-600',46,0,23,cor=b)+'</g>')
a('barbearia-placa',900,900,f'<circle cx="450" cy="450" r="440" fill="#17324A"/><circle cx="450" cy="450" r="405" fill="none" stroke="{o}" stroke-width="12"/><path d="M250 300h400l-60 90h-280z" fill="{b}"/>'+''.join(f'<rect x="{320+i*24}" y="390" width="12" height="{170}" fill="{b}"/>' for i in range(12))+cam('Pezinho','sansita-800',96,450,710,cor=o))
# 4a salão: ACM rosé com letra-caixa
a('salao',2800,620,f'<rect width="2800" height="620" fill="#D9A79B"/><path d="M1400 0V620" stroke="#8f625a" stroke-width="4"/>'+cam('escova, unha e café','sacramento-400',88,2060,560,cor='#5a2d2a'))
a('salao-letra',2800,620,cam('Kelly & Mãe','playfair-display-700-italic',250,1400,400,cor='#fff',maxw=2350))
# 4b açaí: adesivo impresso cobrindo a testeira e o vidro
R='#4A1259';L='#B7E34A';fr=lambda x,y,s,c:g(f'<circle r="50" fill="{c}"/><circle cx="-16" cy="-16" r="11" fill="#fff" opacity=".5"/>',x,y,s)
random.seed(3);a('acai',2800,620,f'<rect width="2800" height="620" fill="{R}"/>'+''.join(fr(random.uniform(0,2800),random.uniform(0,620),random.uniform(.5,1.3),'#6B2380') for _ in range(46))+gordo('AÇAÍ','chango-400',250,140,420,'e',L,som=(16,16,'#1d0526'),maxw=1150)+cam('até a','pacifico-400',120,1480,240,'e','#fff')+gordo('borda','chango-400',180,1470,480,'e','#fff',som=(12,12,'#1d0526'),maxw=1180)+cam('se transbordar, é por conta da casa','barlow-600',50,140,560,'e',L))
a('acai-vidro',1300,1000,f'<path d="M210 380H1090L960 940Q650 1000 340 940Z" fill="{R}"/><path d="M190 380Q300 180 470 260Q560 80 720 200Q880 110 930 260Q1090 210 1110 380Z" fill="#6B2380"/>'+''.join(fr(x,y,s,'#2c0838') for x,y,s in((330,320,.8),(470,290,1),(690,250,1.1),(870,300,.9),(1000,340,.7),(590,330,.7)))+cam('300, 500, 700','bangers-400',120,650,640,cor=L)+cam('banana mora aqui','caveat-brush-400',74,650,800,cor='#fff'))
# 5 mercadinho: lona com refletor, remendo por cima do nome do sócio que saiu
B='#1B3F8B';Y='#FFD21C';a('mercadinho',6200,1050,f'<rect width="6200" height="1050" fill="{Y}"/><path d="M0 0H2050L1650 1050H0Z" fill="{B}"/><path d="M2120 0H2230L1830 1050H1720Z" fill="#D8322A"/>'+cam('MERCADINHO','archivo-black-400',150,130,300,'e','#fff',maxw=1450)+cam('frios, limpeza','barlow-condensed-700',110,130,520,'e',Y)+cam('hortifrúti','barlow-condensed-700',110,130,665,'e',Y)+cam('carvão e gelo','barlow-condensed-700',110,130,810,'e',Y)+gordo('Dois Cunhados','kanit-700-italic',330,2330,560,'e',B,som=(18,18,'#fff'),maxw=3650)+cam('sob a mesma briga desde 2003','caveat-brush-400',170,2330,840,'e','#D8322A'))
a('mercadinho-caixa',900,520,f'<rect width="900" height="520" rx="30" fill="#17324A"/>'+cam('CAIXA','archivo-black-400',120,450,215,cor='#fff')+cam('ELETRÔNICO','archivo-black-400',84,450,340,cor='#fff',maxw=800)+cam('no fundo da loja','barlow-600',52,450,435,cor=Y))
# 6 tabacaria: tubo de LED na parede preta
a('tabacaria',3600,900,cam('Nuvem Baixa','nunito-300',300,1900,500,cor='#fff',maxw=2700)+cam('TABACARIA','barlow-condensed-700',110,1900,760,cor='#fff',esp=.5))
a('tabacaria-aviso',520,700,'<rect width="520" height="700" fill="#F2F0EA"/><circle cx="260" cy="250" r="170" fill="none" stroke="#C4281E" stroke-width="34"/>'+cam('18','archivo-black-400',150,260,325,cor='#111')+cam('só maior de 18','barlow-600',42,260,520,cor='#111')+cam('a gente pede o RG','barlow-600',32,260,585,cor='#111')+cam('do seu tio também','barlow-600',32,260,640,cor='#111'))
# 7 tatuagem: porta velha deitada, pintada pelo Tição
k='#1C1613';a('tatuagem',2100,780,gordo('Quintal do Tição','berkshire-swash-400',235,1050,400,cor=k,som=(-9,9,'#C9A56B'),maxw=1880)+fio(260,470,1580,k,7)+cam('TATUAGEM','old-standard-tt-700',84,190,660,'e',k,esp=.1)+cam('lá no fundo','caveat-brush-400',96,1780,660,'d','#8E2A1E')+'<path d="M1820 628h140l-40 -36m40 36l-40 36" stroke="#8E2A1E" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
# 8 loja de tudo: lona com a lista; o que acabou foi coberto com fita
T='#0E7C66';D='#F26B21';li=['pilha','balde','chave na hora','capinha','guarda-chuva','ralo','boné','vela de 1 a 9','tomada','pipa','panela de pressão','borracha de panela'];a('bazar',5200,1000,f'<rect width="5200" height="1000" fill="{T}"/><rect y="800" width="5200" height="200" fill="#F7F1DC"/><path d="M0 0H1010L900 800H0Z" fill="{D}"/>'+cam('BAZAR','titan-one-400',170,480,360,cor='#fff',maxw=800)+cam('tem de tudo','caveat-brush-400',120,460,590,cor='#FFE68A',maxw=780)+gordo('Chega Quinta','titan-one-400',330,1130,470,'e','#FFE68A',som=(20,20,'#063F34'),maxw=3850)+cam('se não tem, chega quinta','caveat-brush-400',120,2700,720,'e','#fff')+cam('  ·  '.join(li),'barlow-condensed-700',74,2600,928,cor=T,maxw=5000))
# 9 bar: pintado à mão na parede
a('bar',4600,1100,gordo('Última Ficha','lobster-400',420,1620,640,'e','#F6E7B4',som=(-20,20,'#5A120E'),maxw=2820)+cam('BAR','bevan-400',130,1290,190,'e','#F6E7B4')+fio(1640,790,2700,'#F6E7B4',9)+cam('SINUCA  ·  CALDO DE MOCOTÓ  ·  CERVEJA GELADA','passion-one-700',92,1640,960,'e','#F2B632',maxw=2700)+'<path d="M140 1010L1330 250" stroke="#C98F4B" stroke-width="34" stroke-linecap="round"/><path d="M1290 276L1330 250" stroke="#8FC3D8" stroke-width="34" stroke-linecap="round"/>'+bola(520,560,235,8,'#1a1a1a')+bola(1030,800,200,3,'#C4281E')+bola(860,300,150,11,'#C4281E',True))
a('bar-porta',760,1400,cam('fichas','oleo-script-700',130,380,200,cor='#F2B632')+cam('no caixa','oleo-script-700',130,380,380,cor='#F2B632')+cam('perdeu,','kalam-700',92,380,640,cor='#F6E7B4')+cam('paga a mesa','kalam-700',92,380,790,cor='#F6E7B4')+cam('ganhou,','kalam-700',92,380,1010,cor='#F6E7B4')+cam('paga também','kalam-700',92,380,1160,cor='#F6E7B4'))
# 10 borracharia: tábua e pneu
W='#F4F1E6';a('borracharia',2600,760,cam('BORRACHARIA','passion-one-700',235,1300,330,cor=W,maxw=2360,esp=.05)+cam('do Seu Olavo','kalam-700',130,720,590,cor='#FFC928',maxw=1100)+cam('24 HORAS','passion-one-700',150,1980,545,cor='#FFC928',maxw=900)+cam('menos domingo','kalam-700',84,1980,680,cor=W))
def arco(t,f,h,R,cor,m=0,fundo=False):
    from vet import _f
    T_,G_,C_=_f(f);bp=BoundsPen(G_);G_[C_[ord('H')]].draw(bp);k=h/bp.bounds[3];W_=[G_[C_[ord(c)]].width*k*1.08 for c in t];tot=sum(W_);p=-tot/2;o=''
    for c,w in zip(t,W_):
        an=(p+w/2)/R;p+=w
        if c!=' ': o+=(f'<g transform="rotate({math.degrees(an)}) translate(0 {-R})">' if not fundo else f'<g transform="rotate({-math.degrees(an)}) translate(0 {R})">')+cam(c,f,h,0,0 if not fundo else h*.0+h/2,cor=cor)+'</g>'
    return o
a('pneu',800,800,'<g transform="translate(400 400)">'+arco('BORRACHEIRO','passion-one-700',82,272,W)+arco('SOLDA E REMOLD','passion-one-700',74,300,'#FFC928',fundo=True)+'</g>')
# estação: placa de entrada, placa de plataforma, placa de linha
G='#2A2F33';E_='#17A398'
pal=lambda x,y,s,c=E_: g(f'<path d="M-46 40V-6L0 -44L46 -6V40Z" fill="{c}"/>'+cam('9','saira-700',44,0,30,cor='#fff'),x,y,s)
a('estacao',6000,1000,f'<rect width="6000" height="1000" fill="{G}"/><rect y="900" width="6000" height="100" fill="{E_}"/>'+pal(560,470,7.4)+cam('Estação','barlow-400',150,1080,350,'e','#C9D1D3')+cam('Palm Lame','saira-700',330,1070,740,'e','#fff')+f'<g transform="translate(5100 500)"><path d="M-560 -60H560M-560 60H560" stroke="#fff" stroke-width="22"/><path d="M-420 -110V110M-210 -110V110M0 -110V110M210 -110V110M420 -110V110" stroke="#fff" stroke-width="34"/><path d="M-560 -190Q-280 -330 0 -190T560 -190" stroke="{E_}" stroke-width="30" fill="none"/></g>')
a('estacao-plataforma',3000,420,f'<rect width="3000" height="420" fill="{G}"/><rect y="372" width="3000" height="48" fill="{E_}"/>'+pal(250,190,2.9)+cam('Palm Lame','saira-700',150,470,265,'e','#fff')+cam('PLATAFORMA','barlow-600',44,2780,120,'d','#C9D1D3',esp=.08)+cam('1','saira-700',150,2780,300,'d','#fff'))
a('estacao-saida',2400,420,f'<rect width="2400" height="420" fill="{G}"/><rect y="372" width="2400" height="48" fill="#F2B632"/>'+cam('Saída','saira-700',120,330,170,'e','#fff')+cam('Rua do Conjunto','barlow-600',78,330,310,'e','#C9D1D3')+cam('Av. Teotônio','barlow-600',78,2030,310,'d','#C9D1D3')+'<path d="M2130 285h140l-44 -44m44 44l-44 44M280 285h-140l44 -44m-44 44l44 44" stroke="#fff" stroke-width="18" fill="none"/>')
if __name__=='__main__':
    import os;os.makedirs('../vetor',exist_ok=True);os.makedirs('/tmp/r1',exist_ok=True)
    for k_,(w,h,s) in A.items():
        open(f'../vetor/{k_}.svg','w').write(s);subprocess.run(['rsvg-convert','-w',str(min(4096,round(w/1.5))),f'../vetor/{k_}.svg','-o',f'/tmp/r1/{k_}.png'],check=True)
