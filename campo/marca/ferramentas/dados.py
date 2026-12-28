"""Ficha de nome de cada carro. gera.py lê daqui e escreve nomes.json, placas/, candidatos.md e ver.html."""
import letras as L
from shapely.geometry import Point
CR,PB,AD,RE='cromo','preto brilhante','adesivo','relevo na chapa'
def P(texto,letra,alt,lado,z,mat=CR,onde='tampa',partes=None,faz=None,cor=None,y=None,x=None,cores=None):
    """lado: esquerda, direita ou centro, vistos por quem está atrás do carro. z: altura do meio da letra, do chão."""
    return dict(texto=texto,letra=letra,alt=alt,lado=lado,z=z,mat=mat,onde=onde,partes=partes,faz=faz,cor=cor,y=y,x=x,cores=cores)
C={}
def carro(id,nome,versao,tom,porque,cand,ficam,plac,nota=None): C[id]=dict(nome=nome,versao=versao,tom=tom,porque=porque,cand=[c.strip() for c in cand.split(',')],ficam=ficam,plac=plac,nota=nota)
def bocas(alt):
    d=L.escreve('4.1','kaa-sg',alt); a=L.caixa(d); r=alt*.21; p=r*2.35
    an=L.unary_union([Point(a[2]+alt*.55+i*p,r+j*(alt-2*r)).buffer(r).difference(Point(a[2]+alt*.55+i*p,r+j*(alt-2*r)).buffer(r*.52)) for i in range(3) for j in (0,1)])
    return L.junta(d,{'letra':an})

# ---- Os dez primeiros ----
carro('tor-caixote','Tor Pátio','1.6 DK','malícia',
 'Tor é gol em alemão, então cada geração leva um lugar de jogar bola. Pátio de escola em 1991; e pátio, em São Paulo, também é onde o carro apreendido dorme.',
 'Pátio,Caixote,Quadra,Campinho,Paralelo,Ladeira,Alambrado,Arquibancada,Esquina,Beco,Muro,Calçadão,Praça,Terreno,Garagem,Varanda,Travinha,Recuo,Viela,Aterro',
 {'Pátio':'curto, seco, tem dois sentidos sem precisar explicar','Ladeira':'bonito, mas carro nenhum quer ser lembrado na subida','Paralelo':'conversa com o vinco duplo da marca, só que soa a produto importado sem nota'},
 [P('TOR','dop-80',22,'esquerda',790,PB),P('1.6 DK','dop-80',15,'direita',787,PB),P('PÁTIO','ade-80',30,'dois lados',772,AD,'lateral',cor='#D9D4C4')])
carro('tor-terceirao','Tor Terrão','1.0 16V','sério',
 'Terrão é o campo de terra batida da várzea, onde muito jogador daqui começou. Terceira geração, mesma ideia do Pátio e do Quintal.',
 'Terrão,Terceirão,Barranco,Saibro,Poeirão,Arrabalde,Descampado,Capão,Areão,Vila,Rachão,Mutirão,Clube,Ginásio,Grêmio,Geral,Tobogã,Alçapão,Gramado,Cascalho',
 {'Terrão':'forte de falar, é de São Paulo e guarda o som de Terceirão','Saibro':'elegante, mas lembra quadra de tênis','Arrabalde':'bonito demais para um 1.0'},
 [P('TOR','dop-00',26,'esquerda',815),P('16V','dop-00',20,'direita',815),P('Terrão','ade-00',30,'dois lados',770,AD,'lateral',cor='#C9CED2')])
carro('tor-quintal','Tor Quintal','1.0 Flex','malícia',
 'Já aprovado pelo Victor e continua: é o lugar de bola mais brasileiro que existe, e é a quinta geração sem ninguém precisar contar.',
 'Quintal,Edícula,Sobrado,Laje,Portão,Varal,Corredor,Jardim,Terraço,Vizinho,Muro Baixo,Parque,Society,Playground,Condomínio,Cimentado,Alpendre,Pomar,Calçada,Recreio',
 {'Quintal':'aprovado, e nenhum outro chega perto','Cimentado':'tem a mesma verdade, sem o carinho','Society':'boa lembrança de 2010, mas é palavra inglesa numa família toda daqui'},
 [P('TOR','dop-10',26,'esquerda',784),P('QUINTAL','dop-10',11,'esquerda',751),P('1.0','dop-10',24,'direita',783),P('FLEX','dop-10',9,'direita',752,AD,cor='#C9CED2')])
carro('fiasco-um','Um','Milheiro 1.0 Flex','malícia',
 'Um já era do Victor. Milheiro é como se compra tijolo e panfleto: palavra de quem trabalha, e o motor é mil.',
 'Milheiro,Lida,Roça,Feira,Empreita,Diária,Boia,Marmita,Enxada,Frete,Colono,Meeiro,Safra,Lote,Arroba,Alqueire,Légua,Porteira,Sítio,Balcão',
 {'Milheiro':'mil sem dizer mil, e combina com escada no teto','Arroba':'boa de peso, mas em 2005 já era e-mail','Légua':'bonita, promete distância que o carro não quer andar'},
 [P('UM','fia-00',32,'esquerda',800,PB),P('MILHEIRO','fia-00',15,'direita',808,PB),P('1.0 FLEX','fia-ap',10,'direita',783,AD,cor='#2F3338')])
carro('421','421','Sereno 1.0','malícia',
 'O 421 é do Victor e lê como número de apartamento. Sereno é a umidade da madrugada: carro de garagem é justamente o que não pega sereno.',
 'Sereno,Vigia,Plantão,Corredor,Cobertura,Sacada,Interfone,Bloco B,Térreo,Zelador,Vesperal,Serão,Alvorada,Breu,Penumbra,Lampejo,Insônia,Portaria,Vésper,Elevador',
 {'Sereno':'calmo e noturno ao mesmo tempo, cabe num carro de família','Vesperal':'elegante, mas ninguém fala','Cobertura':'boa para a versão cara, se um dia houver'},
 [P('421','myo-10',30,'esquerda',892),P('1.0','myo-10',18,'direita',905),P('SERENO','myo-20',9,'direita',879)])
carro('bijuteria','Bijuteria','KN 1.0','piada',
 'Aprovado pelo Victor. A marca batiza por pedra, e a mais vendida é a que não é pedra de verdade. A versão agora é só sigla: KN, de Kaassouffle.',
 'KN,KL,KS,KX,KT,KR,KV,KD,LK,NK,Brilho,Verniz,Banho,Lapidado,Cravo,Fecho,Argola,Vitrine,Estojo,Miçanga',
 {'KN':'seca, da casa, nenhum registro igual na Senatran','Estojo':'bonito, mas o nome do carro já faz a graça','Argola':'conversa com a grade de argolas, só que vira brinco'},
 [P('BIJUTERIA','kaa-10',18,'esquerda',893),P('KN','kaa-10',18,'direita',893),P('1.0','kaa-10',10,'direita',864)])
carro('vicinal','Vicinal','Comitiva 1.3 Flex','sério',
 'Vicinal é a estrada de terra que liga o sítio ao asfalto. Picape de trabalho com nome de caminho; comitiva é quem toca o gado por ele.',
 'Vicinal,Carreador,Estradinha,Porteira,Atalho,Variante,Estiva,Picada,Cabresto,Arreio,Tropeiro,Boiadeiro,Invernada,Curral,Cocho,Palanque,Trecho,Ramal,Aceiro,Restolho',
 {'Vicinal':'já era o melhor do catálogo: três sílabas, está em placa de estrada','Carreador':'a rua do canavial; só o interior entende','Invernada':'forte, melhor guardar para uma picape maior'},
 [P('VICINAL','fia-20',60,'centro',992,RE),P('COMITIVA','fia-ap',15,'esquerda',772,PB),P('1.3 FLEX','fia-ap',13,'direita',772,PB)])
carro('grisalho','Jaçanã','OX 1.8 Híbrido','sério',
 'A Origami batiza por pássaro, por causa do tsuru. Jaçanã anda em cima da folha sem afundar, como um híbrido em silêncio, e é o bairro do último trem.',
 'Jaçanã,Grisalho,Garça,Irerê,Saíra,Socó,Maguari,Curió,Sanhaço,Tiê,Bem-te-vi,Juriti,Sabiá,Colhereiro,Biguá,Saracura,Suiriri,Araponga,Gaturamo,Tico-tico',
 {'Jaçanã':'nome de carro sério, com cedilha e til na lataria, coisa que só existe aqui','Saíra':'linda, mas pequena para um sedã','Irerê':'boa, só que se perde no telefone'},
 [P('JAÇANÃ','ori-20',19,'esquerda',845,y=-400),P('HÍBRIDO','ori-20',10,'direita',835,y=400,partes=[('H','detalhe'),('ÍBRIDO','letra')],cores={'detalhe':'azul esmalte'}),P('OX','ori-20',17,'direita',868,y=400)],
 nota='Troca Grisalho, que era piada com o dono. A marca vira passarinho em todos os modelos.')
carro('espigao','Espigão','BT6','sério',
 'Espigão é o alto onde a Paulista passa, e é prédio alto na boca do povo. BT6 é biturbo, seis cilindros: três toques secos, com o 6 em vermelho.',
 'Espigão,Jaraguá,Cantareira,Mantiqueira,Paredão,Cumeeira,Divisor,Anhangava,Itatinga,Paranapiacaba,Cuscuzeiro,Contraforte,Corcova,Penhasco,Rampa,Fenda,Serrote,Cuesta,Chapadão,Pedreira',
 {'Espigão':'a rua principal do jogo está em cima dele','Contraforte':'pesado e bonito, mas longo para a tampa','Cuesta':'geografia paulista de verdade, só que ninguém sabe dizer'},
 [P('ESPIGÃO','mis-90',17,'esquerda',690,y=-690),P('BT6','mis-sg',32,'direita',688,y=690,partes=[('BT','letra'),('6','detalhe')],cores={'detalhe':'vermelho esmalte'}),
  P('BT6','mis-sg',28,'frente',600,CR,'grade',partes=[('BT','letra'),('6','detalhe')],cores={'detalhe':'vermelho esmalte'},y=230),P('BITURBO','mis-90',12,'dois lados',640,CR,'para-lama dianteiro')])
carro('turmalina-seis-bocas','Carbonado','SB 4.1','sério',
 'Carbonado é o diamante negro da Bahia. SB quer dizer seis bocas, gíria de oficina para os seis cilindros respirando sozinhos, e as seis argolas estão na placa do para-lama.',
 'Carbonado,Turmalina,Diamantina,Basalto,Obsidiana,Hematita,Braúna,Jacarandá,Granito,Azeviche,Cristalina,Garimpo,Bateia,Lavra,Ferro Preto,Aroeira,Ipê,Pedreira,Quartzo,Galena',
 {'Carbonado':'preto, raro e duro; lembra carvão e carburador sem forçar','Azeviche':'pedra preta de amuleto, bonita, porém leve para um seis cilindros','Braúna':'a madeira mais dura daqui, fica guardada para um utilitário'},
 [P('Carbonado','kaa-70',27,'direita',822,faz=lambda:L.barra(L.escreve('Carbonado','kaa-70',27),2.0,-.3,(0,10))),
  P('SB','kaa-sg',22,'esquerda',822,faz=lambda:L.placa(L.escreve('SB','kaa-sg',22),9,7,raio=3,moldura=1.8,cor_moldura='detalhe'),cores={'base':'preto brilhante','detalhe':'vermelho esmalte'}),
  P('4.1 e seis argolas','kaa-sg',20,'dois lados',600,CR,'para-lama dianteiro',faz=lambda:bocas(20)),
  P('SB','kaa-sg',26,'frente',590,CR,'grade',partes=[('SB','letra')],y=300,cores={'base':'preto brilhante','detalhe':'vermelho esmalte'},faz=lambda:L.placa(L.escreve('SB','kaa-sg',26),9,7,raio=3,moldura=2,cor_moldura='detalhe'))],
 nota='Turmalina saiu: é o nome do carro equivalente num mod conhecido de GTA V (Declasse Turmalina).')

# siglas conferidas junto com o nome, e o que a busca na web mostrou
SIGLAS={'tor-caixote':['DK'],'421':['Sereno'],'bijuteria':['KN'],'fiasco-um':['Milheiro'],'vicinal':['Comitiva'],'grisalho':['OX'],'espigao':['BT6'],'turmalina-seis-bocas':['SB']}
WEB={'grisalho':'busca comum "Jaçanã carro": nada de montadora','espigao':'busca comum "Espigão" e "BT6" com carro: nada de montadora','vicinal':'busca comum "Vicinal" e "Comitiva" com picape: nada de montadora',
 'turmalina-seis-bocas':'busca comum "Carbonado" com carro: nada. "Turmalina" caiu aqui (mod de GTA V)'}

# cor do catálogo usada no desenho (só para a letra aparecer bem na página)
COR={'tor-terceirao':3,'tor-quintal':2,'421':4,'bijuteria':3,'grisalho':2,'vicinal':1,'turmalina-seis-bocas':3}
