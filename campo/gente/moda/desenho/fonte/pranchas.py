import tec,json,subprocess,sys
from tec import *
JAQ=dict(ombro=47,caida=4.2,cava=24,peito=56,cint=51,barra=49,comp=60,dec=17,df=9,dc=1.6,manga=64,boca=13,biceps=19.5,cot=17,pala=12,prof=27,sobe=.4,curva=14,alto=3)
CAM=dict(ombro=50,caida=4,cava=23,peito=60,cint=59,barra=59,comp=78,dec=19,df=11,dc=2,manga=22,boca=17,biceps=20,curta=1,prof=28,alto=0,ponta=1.4)
CAL=dict(cos=43,cosa=4,quadril=53,gf=28,gc=38,coxa=31.5,joelho=22.5,boca=21,entre=84,prof=25,quebra=3)
MOL=dict(ombro=59,caida=5,cava=26,peito=64,cint=63,barra=61,barra_r=52,rib=6.5,comp=70,dec=20,df=10,dc=2,manga=60,boca=12,boca_r=8.5,punho=7,biceps=24,cot=20,prof=31,capuz_c=24,capuz=(36,26),bolso=(24,38,20),alto=5)
JEA=dict(ombro=55,caida=4.6,cava=26,peito=63,cint=60,barra=56,comp=64,dec=18,df=8,dc=1.8,manga=61,boca=13,biceps=22,cot=18.5,pala=16,prof=30,rib=4.6,alto=3.4)
CAR=dict(cos=43,cosa=4,quadril=56,gf=29,gc=39,coxa=34,joelho=26,boca=22.5,entre=82,prof=27,quebra=3,bolso_y=17)
REG=dict(comp=68,alca=4.5,dec=19,df=17,dc=9,cava=27,peito=47,cint=45,barra=47,prof=23)
BER=dict(cos=43,cosa=4,quadril=55,gf=27,gc=37,coxa=33,joelho=29,boca=27,entre=36,prof=27,abre=4)
TOP=dict(comp=33,alca=4,dec=17,df=13,dc=10,cava=20,peito=38,cint=36,barra=34,prof=20)
RTI=dict(comp=50,alca=2.4,dec=19,df=15,dc=11,cava=19,peito=39,cint=36,barra=40,prof=20)
LAR=dict(cos=35,cosa=5,quadril=51,gf=31,gc=39.5,coxa=34,joelho=31,boca=31,entre=76,prof=25,abre=7,quebra=2)
VES=dict(alca=19,busto=43,cint=40,quadril=50,barra=84,comp=111,fenda=31,prof=21)
AMA=dict(ombro=52,caida=4.6,cava=23,peito=58,cint=57,barra=55,barra_r=47,rib=6,comp=64,dec=18,df=9,dc=2,manga=58,boca=11,boca_r=8,punho=6,biceps=21,cot=18,prof=27,alto=0,mostra_c=0)
AGA=dict(ombro=39,caida=3.8,cava=21,peito=46,cint=42.5,barra=44,barra_r=39,rib=4.5,comp=48,dec=16,df=9,dc=1.6,manga=61,boca=11,boca_r=8,punho=4.5,biceps=16.5,cot=14,prof=23,alto=8)
FLA=dict(cos=37,cosa=4.5,quadril=47.5,gf=21,gc=30,coxa=27.5,joelho=20.5,boca=29,entre=75,prof=23,abre=6)
P3=lambda a,b:(0,a,b)
FICHAS={
'ele1':('ELE 1','couro curto, camiseta que sobra, calça que quebra',[('jaqueta de couro',jaqueta_couro,JAQ,(118,198),88),('camiseta comprida, malha 180 g',lambda *a:malha_cima(*a,'camiseta'),CAM,(118,198),100),('calça reta, denim cru 13 oz',lambda *a:calca(*a,'jeans'),CAL,(118,198),134),('tênis da Rua de Baixo, sola caramelo',lambda *a:calcado(*a,'tenis'),{},(60,100),26)],
 ['folga no peito 10 (corpo 102, peça 112)','cintura da jaqueta 102, barra 98:','  o recorte tira 10 do tubo','couro 1,2 mm, costura dobrada 4 mm','gola de tira tem entretela e abre','camiseta passa 18 da barra do couro','folga na camiseta 18','calça 3 cm mais longa que o chão:','  é ela que faz a quebra no tênis']),
'ele2':('ELE 2','moletom grosso por baixo, jeans aberto por cima',[('moletom 480 g com capuz duplo',lambda *a:malha_cima(*a,'moletom'),MOL,(118,200),98),('jaqueta jeans lavada',lambda *a:malha_cima(*a,'jeans'),JEA,(118,198),94),('calça cargo de sarja',lambda *a:calca(*a,'cargo'),CAR,(118,200),132)],
 ['folga no moletom 26 (corpo 102, peça 128)','jeans 2 menor que o moletom:','  por isso ela não fecha, fica aberta','ombro do jeans cai 7 além do osso','moletom aparece 6 abaixo do jeans','punho de ribana sai 5 da manga','capuz fica de pé sozinho: malha dupla','bolso cargo com celular: volume 3 cm','ribana segura, tecido estufa por cima']),
'ele3':('ELE 3','calor: regata, bermuda jeans, chinelo',[('regata canelada 2x2',regata,REG,(76,126),98),('bermuda jeans preta desbotada, barra a fio',lambda *a:calca(*a,'bermuda'),BER,(92,150),86),('chinelo de trançado da Tatame',lambda *a:calcado(*a,'chinelo'),{},(52,88),40)],
 ['regata 94 no peito: 8 a menos que o corpo','  o canelado estica e abre no peitoral','barra solta por cima do cós','bermuda passa 10 do joelho','boca da bermuda 54, larga na perna','barra cortada na tesoura, fio 1,5','corrente 50 cm, 2 mm, folheada','tira do chinelo vinho, sola 2,2']),
'ela1':('ELA 1','a jaqueta é dele, o resto é dela',[('a mesma jaqueta dele, sem mudar nada',jaqueta_couro,JAQ,(118,198),88),('top canelado',regata,TOP,(66,112),58),('calça larga de alfaiataria com pregas',lambda *a:calca(*a,'alfaiate'),LAR,(128,206),134)],
 ['no peito dela (84) sobram 28','ombro 47 num corpo miúdo: escorrega','manga 64 num braço de 55,5:','  cobre a mão até os dedos','barra da jaqueta bate no quadril dela','cós na cintura fina: 70','pele à mostra: 4 cm','boca 62 no total, cobre o tênis inteiro','duas pregas soltam a perna do quadril']),
'ela2':('ELA 2','vestido leve, tênis, casaco na cintura',[('vestido de alça no viés, viscose acetinada',vestido,VES,(108,176),132),('moletom fino para amarrar',lambda *a:malha_cima(*a,'moletomfino'),AMA,(118,196),94),('tênis da Rua de Baixo, linha azul',lambda *a:calcado(*a,'tenis'),{'c':27},(60,100),26)],
 ['folga no busto 2: quem segura é o viés','barra 168 no total: abre no passo','decote degagê com 7 de sobra','comprimento no meio da canela','fenda 31, na perna da frente','o nó do casaco cai 7 fora do centro','mangas amarradas pendem 27 e 23','casaco pendurado cobre até o joelho','meia branca 4 acima do cano']),
'ela3':('ELA 3','agasalho dos 2000, fita do escadão',[('agasalho curto de helanca com brilho',lambda *a:malha_cima(*a,'agasalho'),AGA,(108,180),92),('regatinha de malha crua',regata,RTI,(66,112),74),('calça de cós baixo com boca larga',lambda *a:calca(*a,'agasalho'),FLA,(114,188),132)],
 ['folga no peito 8, cintura 85','barra acima do osso do quadril','pele à mostra: 4 cm, só atrás do cós','cós 13 abaixo da cintura','joelho 41, boca 58: abre 17 na canela','fita própria: três degraus e respiro','  largura 3, vermelha sobre cru','argola 6 cm, fio 3 mm','zíper aberto 17, regatinha por baixo']),
}
def prancha(k):
    ti,sub,pc,nt=FICHAS[k];o=[];y=260
    for nome,fn,m,ps,alt in pc:
        esq=62*K+70
        if fn is calcado or nome.startswith(('tênis','chinelo')):o+=calcado(esq,y+ (18 if 'tênis' in nome else 22)*K,P3(ps[0]*K,ps[1]*K),'tenis' if 'tênis' in nome else 'chinelo',**({'c':m['c']} if m else {}))
        elif 'moletom fino' in nome:o+=malha_cima(esq,y+4*K,m,P3(ps[0]*K,ps[1]*K),'fino')
        else:o+=fn(esq,y+ (12.5 if m.get('alto',4)>4 else 8)*K,m,P3(ps[0]*K,ps[1]*K))
        o.append(f'<text x="60" y="{y-14}" {FT} font-size="27" font-weight="700" fill="#1b1a1c">{nome}</text>');y+=alt*K+95
    H=y+10;W=3030
    n=''.join(f'<text x="2480" y="{300+i*34}" {FT} font-size="22" fill="#1b1a1c">{t}</text>' for i,t in enumerate(nt))
    ex=f'<path d="M2480 {300+len(nt)*34+30}h{10*K:.0f}" stroke="#1b1a1c" stroke-width="5"/><text x="2480" y="{300+len(nt)*34+66}" {FT} font-size="20" fill="#77706f">10 cm nesta folha</text><text x="2480" y="{300+len(nt)*34+100}" {FT} font-size="20" fill="#77706f">larguras com a peça deitada, em cm</text>'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}"><title>{ti}: desenho técnico</title><rect width="100%" height="100%" fill="#fbf9f4"/><text x="60" y="110" {FT} font-size="64" font-weight="700" fill="#1b1a1c">{ti}</text><text x="60" y="160" {FT} font-size="30" fill="#77706f">{sub}</text><path d="M60 188H{W-60}" stroke="#1b1a1c" stroke-width="2"/><text x="2480" y="255" {FT} font-size="27" font-weight="700" fill="#b3292a">folga e construção</text>{n}{ex}{"".join(o)}</svg>'
    open(f'tecnico_{k}.svg','w').write(s);subprocess.run(['rsvg-convert','--unlimited',f'tecnico_{k}.svg','-o',f'tecnico_{k}.png'],check=True)
if __name__=='__main__':
    for k in (sys.argv[1:] or FICHAS):prancha(k)
