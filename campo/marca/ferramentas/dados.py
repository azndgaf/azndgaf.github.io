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

# ---- Doppelgänger ----
carro('tor-bolota','Tor Várzea','DK 1.0','sério',
 'O futebol de domingo na beira do rio, a segunda casa da bola em São Paulo. Fecha a série: Pátio, Várzea, Terrão, Quintal.',
 'Várzea,Bolota,Areal,Baixada,Ribeira,Campão,Domingo,Festival,Vila,Barreiro,Capoeira,Pelada,Rachão,Clube,Gramado,Alameda,Marginal,Baixio,Lagoa,Beira',
 {'Várzea':'é onde o carro redondo de 97 passava o domingo','Baixada':'boa, mas puxa para Santos','Pelada':'a graça estraga o nome'},
 [P('TOR','dop-90',25,'esquerda',812),P('DK','dop-90',15,'direita',820),P('1.0','dop-90',12,'direita',795),P('Várzea','ade-00',30,'dois lados',770,AD,'lateral',cor='#D9D4C4')])
carro('raposao','Raposão','DK 1.0 Flex','piada',
 'Decisão do Victor, fica. É o único bicho da marca, e o aumentativo num carro alto e curto é a graça inteira.',
 'DK,DN,DV,DX,DR,DKS,DKL,DKX,Toca,Rastro,Faro,Pelo,Cauda,Moita,Mato,Esperto,Ligeiro,Ruivo,Uivo,Trilho',
 {'DK':'a sigla comum da marca, para a versão não disputar com o nome','Toca':'simpática, mas explica a piada','Ruivo':'só serviria no carro laranja'},
 [P('RAPOSÃO','dop-00',19,'esquerda',935),P('1.0','dop-00',18,'direita',935),P('FLEX','dop-00',8,'direita',908,AD,cor='#C9CED2')])
carro('fofoca','Fofoca','1.5','piada',
 'Já era do Victor. Corre pela rua inteira, todo mundo conhece e todo mundo tem uma para contar. Escrita à mão, como em 1974.',
 '1.5,Luxo,Especial,Standard,L,Padrão,Série 74,Primavera,Domingo,Passeio,Calçada,Janela,Vizinha,Comadre,Portão,Sofá,Novela,Radinho,Telefone,Recado',
 {'1.5':'em 1974 bastava o motor','Comadre':'ótima palavra, mas são duas piadas juntas','Passeio':'ficaria bem numa série especial'},
 [P('Fofoca','dop-70',34,'esquerda',832,y=-250,faz=lambda:L.barra(L.escreve('Fofoca','dop-70',34),1.8,-.2,(0,8))),P('1.5','dop-80',14,'direita',832,y=250)])
carro('trambolho','Trambolho','1.6','piada',
 'Também do Victor. É o carinho de quem já carregou mudança, feira e time de futebol na mesma semana.',
 '1.6,Standard,Lotação,Carga,Feira,Escolar,Passageiro,Pastel,Mudança,Frete,Furgão,Perua,Caçamba,Sítio,Turma,Romaria,Excursão,Camping,Kit,Obra',
 {'1.6':'carro de trabalho não tem sobrenome','Romaria':'linda para uma série de janela com cortina','Feira':'já é o que se faz com ele'},
 [P('TRAMBOLHO','dop-80',20,'esquerda',1040),P('1.6','dop-80',18,'direita',1040)])
carro('taguatinga','Taguatinga','1.6','malícia',
 'Nome de cidade de verdade, a que cresceu do lado da capital planejada e faz mais barulho que ela. Soa a carro de 1977 sem esforço.',
 'Taguatinga,Gama,Ceilândia,Sobradinho,Planaltina,Paranoá,Guará,Cruzeiro,Asa Sul,Eixão,Lago Norte,Candangolândia,Brazlândia,Núcleo,Planalto,Cerrado,Buriti,Superquadra,Catetinho,Rodoviária',
 {'Taguatinga':'quatro sílabas cheias, ótima em letra cursiva','Paranoá':'bonita, menos lembrada','Buriti':'boa, mas é palmeira e a marca não batiza planta'},
 [P('Taguatinga','dop-70',30,'direita',800,y=640,faz=lambda:L.barra(L.escreve('Taguatinga','dop-70',30),1.8,-.2,(0,8))),P('1.6','dop-80',14,'esquerda',800,y=-640)])
carro('minuano','Pampeiro','DG 1.6','sério',
 'Pampeiro é a tempestade de vento que sobe do sul e chega sem pedir licença. DG é a sigla esportiva da casa, com moldura vermelha.',
 'Pampeiro,Minuano,Ventania,Rebojo,Tufo,Lestada,Nordeste,Sudoeste,Vendaval,Redemoinho,Rajada,Borrasca,Procela,Temporal,Aguaceiro,Trovoada,Ressaca,Mareta,Friagem,Geada',
 {'Pampeiro':'mais bravo que Minuano, que já é marca de carreta','Borrasca':'ótimo som, perdeu por pouco','Rajada':'numa cidade com tiro no jogo, leva para o outro sentido'},
 [P('Pampeiro','dop-70',29,'esquerda',835,y=-650,faz=lambda:L.barra(L.escreve('Pampeiro','dop-70',29),1.8,-.2,(0,8))),
  P('DG','dop-sg',20,'direita',835,y=640,faz=lambda:L.placa(L.escreve('DG','dop-sg',20),8,6,raio=4,moldura=1.6,cor_moldura='detalhe'),cores={'base':'preto brilhante','detalhe':'vermelho esmalte'}),
  P('DG','dop-sg',24,'frente',620,CR,'grade',y=-230,faz=lambda:L.placa(L.escreve('DG','dop-sg',24),8,6,raio=4,moldura=1.8,cor_moldura='detalhe'),cores={'base':'preto brilhante','detalhe':'vermelho esmalte'})],
 nota='Minuano já é marca de carreta registrada na Senatran (50 unidades).')
carro('bate-volta','Viração','DK 1.8','malícia',
 'Viração é a brisa do mar no fim da tarde. E é o que o dono faz de segunda a sexta para pagar o carro.',
 'Viração,Terral,Aragem,Brisa,Noroeste,Maresia,Orla,Serra Abaixo,Descida,Feriado,Baldeação,Comboio,Pedágio,Neblina,Sereno,Estio,Calmaria,Lufada,Zéfiro,Mormaço',
 {'Viração':'nome de vento da marca, com o segundo sentido de graça','Aragem':'elegante e meio mole','Lufada':'boa, curta, esquisita de repetir'},
 [P('VIRAÇÃO','dop-80',17,'esquerda',835,PB,y=-700),P('1.8 DK','dop-80',15,'direita',833,PB,y=700)],
 nota='Terral, a primeira escolha, é ônibus registrado sobre chassi VW.')
carro('santinho','Alísio','DK 1.8','sério',
 'O vento que trouxe as caravelas e nunca muda de ideia. É o sedã do gerente em 1987.',
 'Alísio,Santinho,Zéfiro,Setentrião,Levante,Poente,Ponteiro,Noroeste,Mistral,Siroco,Monção,Travessia,Bonança,Cirro,Estrato,Nimbo,Austral,Boreal,Garoa,Brisa',
 {'Alísio':'sério, macio, com acento na lataria','Monção':'forte, mas é chuva dos outros','Poente':'bonito para uma perua'},
 [P('ALÍSIO','dop-80',19,'esquerda',880,y=-750),P('1.8 DK','dop-80',15,'direita',878,y=750)])
carro('bocha','Mormaço','DGi Turbo','sério',
 'Mormaço é o calor parado antes da chuva: quieto por fora, quente por dentro. É o esportivo da marca hoje, com o DGi na grade.',
 'Mormaço,Bocha,Estiagem,Canícula,Abafo,Veranico,Solama,Calor,Trovoada,Relâmpago,Corisco,Faísca,Centelha,Chama,Brasa,Fervura,Estio,Soalheira,Verão,Bafo',
 {'Mormaço':'cheio na boca, e combina com turbo','Veranico':'charmoso, só que leve','Corisco':'ótimo, mas já é avião'},
 [P('MORMAÇO','dop-20',18,'esquerda',882),P('DGi','dop-sg',18,'direita',893,faz=lambda:L.placa(L.escreve('DGi','dop-sg',18),8,6,raio=4,moldura=1.5,cor_moldura='detalhe'),cores={'base':'preto brilhante','detalhe':'vermelho esmalte'}),P('TURBO','dop-10',9,'direita',860,PB),
  P('DGi','dop-sg',24,'frente',620,CR,'grade',y=-300,faz=lambda:L.placa(L.escreve('DGi','dop-sg',24),8,6,raio=4,moldura=1.8,cor_moldura='detalhe'),cores={'base':'preto brilhante','detalhe':'vermelho esmalte'})])
carro('quilo','Chuvisco','DK Turbo','sério',
 'O menor da família leva a menor chuva. Diminutivo que não é bobo e que qualquer paulistano usa duas vezes por semana.',
 'Chuvisco,Quilo,Pingo,Sereno,Orvalho,Respingo,Garoinha,Brisa,Aragem,Cirro,Nuvem,Gota,Névoa,Relento,Friagem,Geada,Granizo,Poça,Bruma,Arco',
 {'Chuvisco':'pequeno e simpático sem ser infantil','Orvalho':'delicado demais para lama','Bruma':'boa, só que é de perfume'},
 [P('CHUVISCO','dop-20',19,'centro',952),P('DK','dop-10',14,'esquerda',866,y=-790),P('TURBO','dop-10',11,'direita',866,PB,y=790)])
carro('travessa','Neblina','DK Turbo','sério',
 'É a serra às seis da manhã e é o pico mais alto do Brasil. O SUV da família do tempo.',
 'Neblina,Travessa,Cerração,Nevoeiro,Bruma,Serração,Friagem,Invernada,Vendaval,Temporal,Estiagem,Horizonte,Altura,Cume,Mirante,Serrania,Trovão,Nuvem,Cúmulo,Lestada',
 {'Neblina':'soa caro e é daqui','Cerração':'mais raiz, porém ninguém acerta a grafia','Vendaval':'forte, guardado para um maior'},
 [P('NEBLINA','dop-20',23,'centro',980),P('DK','dop-10',15,'esquerda',860,y=-800),P('TURBO','dop-10',11,'direita',860,PB,y=800)])
carro('garoa','Garoa','DK Turbo','sério',
 'São Paulo é a terra dela. Já estava no catálogo e nenhum candidato chegou perto.',
 'Garoa,Sereno,Chuva,Brisa,Bruma,Vapor,Asfalto Molhado,Guarda-Chuva,Enxurrada,Poça,Reflexo,Calçada,Anoitecer,Nublado,Quinze Graus,Cachecol,Marquise,Toldo,Friozinho,Outono',
 {'Garoa':'imbatível','Marquise':'linda, guardada para uma loja ou um prédio','Sereno':'virou versão do 421'},
 [P('GAROA','dop-20',26,'centro',970),P('DK','dop-10',15,'esquerda',835,y=-800),P('TURBO','dop-10',11,'direita',835,PB,y=800)])
carro('chalana','Chalana','1.6 Flex','sério',
 'O barco chato que sobe o rio carregado. Picape pequena com nome de quem leva coisa, já estava certo.',
 'Chalana,Canoa,Batelão,Jangada,Balsa,Barcaça,Catraia,Piroga,Voadeira,Bote,Lancha,Regatão,Rabeta,Saveiro,Falua,Baleeira,Traineira,Escuna,Veleiro,Barco',
 {'Chalana':'dá para cantar e dá para vender','Batelão':'melhor para caminhão','Catraia':'boa para o porto, mas tem uso ofensivo'},
 [P('CHALANA','dop-10',34,'centro',905,PB),P('1.6','dop-10',16,'direita',760),P('FLEX','dop-10',8,'direita',736,AD,cor='#C9CED2')])
carro('carreto','Carreto','9 T','sério',
 'O que ele faz, escrito na frente da cabine. O número agora é só o peso: nove toneladas.',
 'Carreto,Fretista,Estiva,Doca,Lonado,Carga,Entrega,Cegonha,Romaneio,Pátio,Transbordo,Boleia,Baldeio,Empreita,Lastro,Tonelada,Comboio,Viagem,Percurso,Rodeiro',
 {'Carreto':'palavra de placa em muro, todo mundo entende','Estiva':'forte, fica para o porto','Boleia':'simpática, combina com um maior'},
 [P('CARRETO','dop-10',60,'frente',1250,PB,'frente da cabine',y=0),P('9 T','dop-10',45,'dois lados',1150,CR,'porta')])
# ---- Fiasco ----
carro('pareo','Páreo','Lida 1.0 Flex','sério',
 'Páreo é corrida de cavalo e é quem aguenta a briga de igual para igual. Lida é o trabalho de todo dia.',
 'Páreo,Raia,Galope,Jóquei,Trote,Cocheira,Cabresto,Baia,Potro,Tordilho,Haras,Estribo,Rédea,Turfe,Cancha,Azarão,Poldro,Arreio,Trotão,Laço',
 {'Páreo':'duro e curto, já era bom','Azarão':'delicioso, mas aposta contra o próprio carro','Tordilho':'cor de cavalo, serve para tinta'},
 [P('PÁREO','fia-00',24,'esquerda',820),P('LIDA','fia-00',13,'direita',832),P('1.0 FLEX','fia-ap',10,'direita',807,AD,cor='#C9CED2')])
carro('171','171','1.05','piada',
 'Artigo do Código Penal e número com cara de modelo antigo. Quem não sabe lê um carro; quem sabe não compra sem olhar embaixo.',
 '1.05,Standard,Luxo,Oficial,Autêntico,Garantido,Único Dono,Procedência,Recibo,Firma,Cartório,Carimbo,Lábia,Conversa,Papel,Promessa,Troco,Sinal,Fiado,Rolo',
 {'1.05':'a piada está no número, a versão fica quieta','Garantido':'ótima, mas são duas piadas','Autêntico':'fica para o anúncio de jornal'},
 [P('171','fia-70',30,'esquerda',845,y=-650),P('1.05','fia-70',14,'direita',845,y=650)])
carro('largo','Largo','Lida 1.3 Flex','malícia',
 'Largo é praça pequena com ônibus, pastel e gente esperando. Também é o que o carro diz ser por dentro.',
 'Largo,Praça,Coreto,Chafariz,Esquina,Beco,Adro,Rossio,Paço,Arcada,Passeio,Mercado,Feira,Terreiro,Pracinha,Ponto,Vila,Arraial,Povoado,Freguesia',
 {'Largo':'uma palavra, dois sentidos, nenhum esforço','Coreto':'lindo, só que é para o Recife de 1920','Arraial':'pede festa junina'},
 [P('LARGO','fia-20',34,'centro',895,RE),P('LIDA','fia-ap',14,'esquerda',812),P('1.3 FLEX','fia-ap',12,'direita',812,PB)])
carro('garrote','Garrote','Estância Turbo','sério',
 'Boi novo, forte e teimoso. É exatamente o tamanho da picape: entre a pequena e a grande.',
 'Garrote,Novilho,Marruá,Zebu,Boiada,Mangueiro,Curral,Aboio,Berrante,Ferrão,Laço,Peão,Invernada,Estância,Rancho,Tropa,Cangalha,Chifre,Mourão,Cerca',
 {'Garrote':'bravo sem ser ameaça','Marruá':'melhor ainda, mas é jipe militar de verdade','Mourão':'firme como nome de poste, e é isso que é'},
 [P('GARROTE','fia-20',58,'centro',1040,RE),P('ESTÂNCIA','fia-ap',15,'esquerda',835),P('TURBO','fia-ap',15,'direita',835,cores={'letra':'vermelho esmalte'})])
carro('trocado','Balaio','1.4 Flex','sério',
 'Cesto grande de palha onde cabe tudo. O furgão da padaria, do chaveiro e da ração.',
 'Balaio,Trocado,Alforje,Embornal,Cesto,Jacá,Cangalha,Bruaca,Sacola,Caçuá,Tabuleiro,Engradado,Caixote,Barril,Baú,Bagageiro,Matula,Fardo,Saca,Samburá',
 {'Balaio':'redondo, popular, bom de dizer ao telefone','Alforje':'ótimo, mas é bolsa de moto','Caçuá':'mais raro, só o Nordeste pega de primeira'},
 [P('BALAIO','fia-20',30,'esquerda',1030,PB,'folha',y=-640),P('1.4 FLEX','fia-ap',13,'direita',1030,PB,'folha',y=640)])
# ---- Kaassouffle ----
carro('racha','Seixo','KN 1.0','sério',
 'Pedra de rio, redonda de tanto rolar. O carro é isso: não tem uma quina.',
 'Seixo,Racha,Cascalho,Pedregulho,Brita,Calhau,Rolimã,Jaspe,Ágata,Berilo,Citrino,Quartzo,Opalina,Perolado,Conta,Botão,Ladrilho,Pastilha,Areia,Lajedo',
 {'Seixo':'curto, macio, com o x que os anos 90 adoravam','Jaspe':'pedra boa, som frio','Ágata':'vira nome de gente'},
 [P('Seixo','kaa-90',27,'esquerda',815),P('KN','kaa-90',18,'direita',822),P('1.0','kaa-90',11,'direita',796)])
carro('druida','Pirita','KN 1.0 Flex','malícia',
 'Pirita é o ouro de tolo: brilha igual e custa bem menos. Para quem não sabe, é só um nome bonito.',
 'Pirita,Druida,Mica,Latão,Cobre,Zircônia,Vidrilho,Strass,Berilo,Galena,Jaspe,Estanho,Níquel,Lantejoula,Purpurina,Quartzo,Malaquita,Hematita,Calcita,Feldspato',
 {'Pirita':'a melhor malícia da lista, porque ninguém precisa dela','Mica':'curta e lisa, mas é de ferro de passar','Malaquita':'verde e linda, longa para um 1.0'},
 [P('Pirita','kaa-90',25,'esquerda',832),P('KN','kaa-90',17,'direita',838),P('1.0 FLEX','fia-ap',9,'direita',812,AD,cor='#C9CED2')])
carro('chaveco','Chaveco','KN 1.6','malícia',
 'É conversa mole de paquera, e era nele que se ia buscar a moça em 1990. Um dono diz sem rir.',
 'Chaveco,Imbuia,Jacarandá,Cabreúva,Xaveco,Galanteio,Serenata,Paquera,Baile,Domingueira,Cantada,Lábia,Fivela,Topete,Brilhantina,Vitrola,Discoteca,Matinê,Footing,Coreto',
 {'Chaveco':'parece nome de fábrica até alguém reparar','Imbuia':'madeira de lei, a escolha séria','Topete':'ótimo, só que é do penteado'},
 [P('CHAVECO','kaa-80',14,'esquerda',835,y=-690),P('1.6 KN','kaa-80',12,'direita',834,y=690)])
carro('taruma','Tarumã','KN 2.0','sério',
 'Árvore de madeira dura e nome de autódromo no Sul. Sedã de 1989 com til no porta-malas.',
 'Tarumã,Jacarandá,Imbuia,Aroeira,Jatobá,Peroba,Canela,Cedro,Cabreúva,Ipê,Sucupira,Angico,Braúna,Cerejeira,Marfim,Pau-Brasil,Cumaru,Itaúba,Guatambu,Mogno',
 {'Tarumã':'três sílabas, fim forte, e a coincidência da pista','Jatobá':'honesto e robusto, menos elegante','Itaúba':'guardado para uma perua'},
 [P('TARUMÃ','kaa-80',16,'esquerda',915,y=-740),P('2.0','kaa-80',16,'direita',915,y=740),P('KN','kaa-80',11,'direita',890,y=740)])
carro('recruta','Sílex','SB 1.8','sério',
 'A pedra que dá faísca. Hatch afiado de 1993 com x no fim; o SB vem do seis cilindros e ficou como sigla de esporte da marca.',
 'Sílex,Recruta,Quartzo,Basalto,Ônfalo,Obsidiana,Ardósia,Granito,Xisto,Gnaisse,Topázio,Lasca,Faísca,Isqueiro,Pederneira,Lâmina,Gume,Cristal,Prisma,Marga',
 {'Sílex':'parece turbo parado','Xisto':'tem x e é pedra, mas também é petróleo','Basalto':'pesado, guardado para uma picape'},
 [P('SÍLEX','kaa-90',25,'esquerda',835,PB),P('SB','kaa-sg',22,'direita',835,faz=lambda:L.placa(L.escreve('SB','kaa-sg',22),9,7,raio=3,moldura=1.8,cor_moldura='detalhe'),cores={'base':'preto brilhante','detalhe':'vermelho esmalte'}),
  P('SB','kaa-sg',24,'frente',610,CR,'grade',y=280,faz=lambda:L.placa(L.escreve('SB','kaa-sg',24),9,7,raio=3,moldura=1.8,cor_moldura='detalhe'),cores={'base':'preto brilhante','detalhe':'vermelho esmalte'}),P('1.8','kaa-90',14,'dois lados',610,PB,'para-lama dianteiro')])
carro('turmalina','Diamantina','Senado 2.5','sério',
 'Cidade mineira nascida do garimpo de diamante. Senado é a versão preta, com motorista esperando do lado de fora.',
 'Diamantina,Turmalina,Cristalina,Esmeralda,Ametista,Safira,Vila Rica,Garimpo,Lavra,Bateia,Serro,Jaspe,Rubi,Água-Marinha,Alexandrita,Topázio,Pepita,Filão,Quilate,Lapidação',
 {'Diamantina':'pedra e lugar no mesmo nome, com pompa de 1988','Vila Rica':'nobre, mas já foi cidade, condomínio e pizzaria','Quilate':'bom para versão, fraco para carro'},
 [P('DIAMANTINA','kaa-80',14,'esquerda',900,y=-790),P('Senado','vau-90',17,'direita',902,y=790),P('2.5','kaa-80',10,'direita',878,y=790)],
 nota='Turmalina saiu pelo mesmo motivo do Carbonado.')
# ---- Vau ----
carro('balada','Balada','VL 1.0','malícia',
 'Aprovado pelo Victor. É a festa de sábado e é a música lenta: a marca vende as duas.',
 'VL,VLX,VS,VX,VR,VN,Pista,Camarote,Lista,Entrada,Consumação,Madrugada,Domingueira,Vip,Fila,Hostess,Comanda,Pulseira,Drinque,Refrão',
 {'VL':'sigla da casa, quieta ao lado de um nome festeiro','Pista':'boa, só que já é Ferrari','Camarote':'fica para a série de luxo'},
 [P('Balada','vau-00',26,'esquerda',860),P('VL','vau-00',16,'direita',868),P('1.0','vau-00',12,'direita',842)])
carro('cade','Matinê','VL 1.3','sério',
 'A festa da tarde, para os pequenos. Carro miúdo de 1999, da mesma casa da Balada.',
 'Matinê,Cadê,Sarau,Quermesse,Brincadeira,Recreio,Serelepe,Vesperal,Bailinho,Gincana,Retreta,Quadrilha,Coreto,Confete,Serpentina,Balão,Bazar,Piquenique,Domingo,Merenda',
 {'Matinê':'pequena festa, pequeno carro, circunflexo no fim','Confete':'fofo demais','Quermesse':'saborosa, longa para a tampinha'},
 [P('Matinê','vau-00',24,'esquerda',800),P('1.3','vau-00',16,'direita',797),P('VL','vau-00',11,'direita',773)])
carro('vice-rei','Vice-Rei','Corte 1.8','malícia',
 'Título de quem mandava aqui em nome de outro. Fica pomposo no porta-malas e quase ninguém nota o vice.',
 'Vice-Rei,Marquês,Visconde,Barão,Fidalgo,Conselheiro,Chanceler,Embaixador,Infante,Condado,Solar,Palacete,Comenda,Brasão,Coroa,Trono,Baronete,Alferes,Ouvidor,Regente',
 {'Vice-Rei':'já era ótimo; Corte, na versão, deixa mais sério','Ouvidor':'cargo e rua, bom demais para gastar','Comenda':'medalha no peito, serve para série especial'},
 [P('Vice-Rei','vau-90',24,'esquerda',866,y=-740),P('Corte','vau-90',18,'direita',864,y=740),P('1.8','vau-90',12,'direita',837,y=740)])
# ---- Kazan ----
carro('cidadao','Cidadão','ZL 2.0','malícia',
 'Aprovado pelo Victor. ZL parece letra de versão de carro japonês. Em São Paulo, é endereço.',
 'ZL,ZN,ZS,ZO,ZX,ZE,ZC,ZR,ZK,ZT,Cume,Encosta,Lava,Cinza,Cratera,Sopé,Magma,Fumaça,Brasa,Pico',
 {'ZL':'a melhor versão da lista: nenhum folheto precisa mudar','ZN':'fica para a versão de entrada','ZS':'a mais cara, claro'},
 [P('CIDADÃO','kaz-10',17,'esquerda',845),P('ZL','kaz-10',20,'direita',848),P('2.0','kaz-10',11,'direita',818,y=480)])
# ---- Origami ----
carro('cruzado','Curió','OX 1.5 Híbrido','malícia',
 'Passarinho cantador, pequeno e valente, e gente com muito dinheiro disputa um bom. SUV compacto da casa dos pássaros.',
 'Curió,Cruzado,Sabiá,Tiziu,Coleirinha,Bigodinho,Trinca-Ferro,Pintassilgo,Canário,Azulão,Tico-tico,Corruíra,Bem-te-vi,Tesourinha,Saíra,Sanhaço,Andorinha,Pardal,Rolinha,Cambacica',
 {'Curió':'três sílabas e acento no fim, dá para gritar da garagem','Tiziu':'pula sem parar, ótimo para um subcompacto','Azulão':'só daria certo numa cor'},
 [P('CURIÓ','ori-20',24,'centro',995),P('OX','ori-20',16,'esquerda',868,y=-810),P('HÍBRIDO','ori-20',10,'direita',868,y=810,partes=[('H','detalhe'),('ÍBRIDO','letra')],cores={'detalhe':'azul esmalte'})])
carro('agroluxo','Acauã','OX 2.8 4x4','sério',
 'O gavião do sertão que canta e, dizem, chama a seca. Picape alta que vê tudo de cima.',
 'Acauã,Agroluxo,Carcará,Gavião,Harpia,Urutau,Caburé,Curicaca,Seriema,Tuiuiú,Falcão,Condor,Suindara,Carrapateiro,Jaburu,Anhuma,Mutum,Jacupemba,Cauré,Inhambu',
 {'Acauã':'forte, seco e de fora do dicionário de carro','Carcará':'seria o primeiro, mas já foi o DKW do recorde','Seriema':'elegante, boa para uma perua'},
 [P('ACAUÃ','ori-20',48,'centro',1080),P('OX','ori-20',22,'esquerda',935,y=-740),P('4x4','ori-20',20,'direita',935,y=740,cores={'letra':'vermelho esmalte'}),P('2.8 DIESEL','ori-20',11,'direita',905,y=740)],
 nota='Agroluxo ria do dono. Carcará não entra: foi o carro de recorde da DKW.')
# ---- Myownnight ----
carro('treta','Madrugada','Vigília 1.0 Turbo','sério',
 'A marca nasceu às 23h59, e esta é a hora em que São Paulo é mais bonita de dirigir. Nove letras soltas atravessando a tampa.',
 'Madrugada,Treta,Plantão,Serão,Vigília,Insônia,Meia-Noite,Alvorada,Saideira,Coruja,Turno,Ronda,Penumbra,Breu,Sentinela,Vésper,Luar,Virada,Noitada,Boêmia',
 {'Madrugada':'longa de propósito: letra espaçada é a cara de 2025','Plantão':'boa e curta, fica para a perua de serviço','Boêmia':'tem dono demais'},
 [P('MADRUGADA','myo-20',22,'centro',965),P('VIGÍLIA','myo-20',10,'esquerda',885,y=-555),P('TURBO','myo-20',10,'direita',885,y=555)])
# ---- Perrengue ----
carro('bussola','Bússola','Travessia Turbo','sério',
 'Aprovado pelo Victor. A versão deixou de rir do dono e virou o que o folheto promete.',
 'Travessia,Expedição,Picada,Rumo,Norte,Azimute,Atalho,Vereda,Trilha,Acampamento,Fogueira,Lampião,Cantil,Barraca,Clareira,Vau,Pinguela,Serrote,Desvio,Estirão',
 {'Travessia':'grande e verdadeira, com turbo ao lado','Azimute':'boa para quem já usou bússola','Picada':'ficou com o Lampião'},
 [P('BÚSSOLA','per-10',26,'esquerda',850,y=-800),P('TRAVESSIA','per-10',13,'direita',862,y=800),P('TURBO','per-10',11,'direita',838,cores={'letra':'vermelho esmalte'},y=800)])
carro('renegociado','Lampião','Picada 1.8 Flex','malícia',
 'Coisa de acampamento, como a Bússola, e também o fora da lei mais famoso do Brasil. Caixa quadrada, luz redonda.',
 'Lampião,Renegociado,Cantil,Facão,Fogareiro,Candeeiro,Lanterna,Mochila,Barraca,Corda,Mosquetão,Machadinha,Botina,Coturno,Cangaço,Volante,Matulão,Bornal,Rede,Estaca',
 {'Lampião':'objeto e lenda numa palavra só','Candeeiro':'mais calmo, som antigo','Matulão':'delicioso, só que pouca gente conhece'},
 [P('LAMPIÃO','per-10',26,'esquerda',955),P('PICADA','per-10',15,'direita',962),P('1.8 FLEX','per-10',10,'direita',935,PB)])
# ---- Méquetrèfe ----
carro('chinelo','Mocassim','Prestance 1.6','sério',
 'Sapato sem cadarço de quem foi trabalhar mas não muito. A marca batiza por roupa, e a versão fala francês de folheto.',
 'Mocassim,Chinelo,Tamanco,Alpargata,Sapatilha,Bota,Botina,Polaina,Colete,Gravata,Paletó,Boina,Cachecol,Suspensório,Bengala,Chapéu,Luva,Sobretudo,Bermuda,Cinto',
 {'Mocassim':'francês, brasileiro e confortável','Tamanco':'robusto como o carro, pesado como o tamanco','Boina':'perfeita para um menor'},
 [P('MOCASSIM','meq-10',22,'esquerda',900),P('PRESTANCE','meq-10',11,'direita',915),P('1.6','meq-10',15,'direita',887)])
carro('merreca','Galocha','Pratique 1.0 Flex','sério',
 'Bota de borracha que se calça por cima da vida. Carrinho alto que passa na enxurrada.',
 'Galocha,Merreca,Boina,Sandália,Alpargata,Conga,Meia,Touca,Capuz,Avental,Bolso,Botão,Zíper,Fivela,Pochete,Guarda-Chuva,Capa,Jardineira,Suspensório,Babador',
 {'Galocha':'útil, engraçada só um pouco, e veio do francês mesmo','Pochete':'o carro é isso, mas ninguém quer ouvir','Capuz':'bom para um conversível'},
 [P('GALOCHA','meq-20',15,'esquerda',885),P('1.0','meq-20',15,'direita',885),P('PRATIQUE','meq-20',7,'direita',861)])
carro('recreio','Jaleco','2.3 Escolar','sério',
 'Uniforme de quem cuida: professora, enfermeira, merendeira. A mesma van serve de escolar e de ambulância.',
 'Jaleco,Recreio,Avental,Guarda-Pó,Uniforme,Merenda,Lancheira,Mochila,Crachá,Colete,Farda,Bata,Sobretudo,Touca,Capote,Casaco,Paletó,Capa,Poncho,Manto',
 {'Jaleco':'respeitoso, brasileiro, e vale para as duas vans','Uniforme':'correto e sem gosto','Poncho':'lindo para uma van de viagem'},
 [P('JALECO','meq-20',28,'esquerda',780,PB,'folha',y=-880),P('2.3','meq-20',20,'direita',780,PB,'folha',y=880)])
# ---- Tomada ----
carro('boto','Boto','30 kWh','sério',
 'Bicho de rio, liso, esperto e cor-de-rosa, que nem o carro. Já estava certo no catálogo.',
 'Boto,Lontra,Ariranha,Capivara,Pirarucu,Tucunaré,Tambaqui,Dourado,Lambari,Traíra,Piau,Poraquê,Jaú,Pacu,Curimba,Mandi,Tilápia,Acará,Bagre,Piranha',
 {'Boto':'quatro letras e uma lenda','Poraquê':'peixe elétrico de verdade, guardado para o esportivo da marca','Lambari':'para o menor ainda'},
 [P('BOTO','tom-20',22,'esquerda',818,y=-780),P('30 kWh','tom-20',11,'direita',818,PB,y=780)])
# ---- Überpreis ----
carro('maratona','Maratona','42','sério',
 'Quarenta e dois quilômetros, todo dia, antes do almoço. O número é a distância e parece código de motor.',
 'Maratona,Pernada,Percurso,Etapa,Fôlego,Fundista,Pelotão,Largada,Revezamento,Bastão,Travessia,Estirão,Itinerário,Turno,Jornada,Romaria,Escala,Comboio,Caravana,Empreita',
 {'Maratona':'já era bom, e o 42 fecha a conta sem explicar','Fundista':'para quem corre longe, bonito e raro','Jornada':'todo aplicativo já se chamou assim'},
 [P('MARATONA','ube-00',24,'esquerda',1080,PB,'folha',y=-800),P('42','ube-00',24,'direita',1080,PB,'folha',y=800)])
carro('48x','48X','S 3.0','malícia',
 'Parece código de carro alemão e é o carnê. A marca inteira funciona assim: 12X, 24X, 36X, 48X, 60X.',
 '48X,36X,60X,24X,72X,48S,480,48Z,X48,48C,48R,48T,4X8,48L,48K,48V,48M,48P,48D,48E',
 {'48X':'ninguém desconfia até ver a fatura','36X':'fica para o sedã','60X':'fica para o SUV'},
 [P('48X','ube-00',26,'esquerda',912,y=-640),P('3.0 S','ube-00',20,'direita',912,y=640,partes=[('3.0 ','letra'),('S','detalhe')],cores={'detalhe':'vermelho esmalte'}),P('S','ube-00',26,'dois lados',640,CR,'para-lama dianteiro',cores={'letra':'vermelho esmalte'})])

# siglas conferidas junto com o nome, e o que a busca na web mostrou
SIGLAS={'tor-bolota':['DK'],'raposao':['DK'],'minuano':['DG'],'bocha':['DGi'],'recruta':['SB'],'racha':['KN'],'turmalina':['Senado'],'vice-rei':['Corte'],'balada':['VL'],'cidadao':['ZL'],'cruzado':['OX'],'agroluxo':['OX'],'treta':['Vigília'],'bussola':['Travessia'],'renegociado':['Picada'],'chinelo':['Prestance'],'merreca':['Pratique'],'pareo':['Lida'],'garrote':['Estância'],'tor-caixote':['DK'],'421':['Sereno'],'bijuteria':['KN'],'fiasco-um':['Milheiro'],'vicinal':['Comitiva'],'grisalho':['OX'],'espigao':['BT6'],'turmalina-seis-bocas':['SB']}
WEB={'minuano':'busca comum "Pampeiro" com carro: só aparece a Ford Pampa','agroluxo':'busca comum "Acauã" com picape: nada de montadora','recruta':'busca comum "Silex" com carro, moto e pneu: nada de montadora','renegociado':'busca comum "Lampião" com SUV e jipe: nada de montadora','turmalina':'busca comum "Diamantina" com carro: nada de montadora. Turmalina caiu aqui (mod de GTA V)','druida':'busca comum "Pirita" com carro: nada de montadora','racha':'busca comum "Seixo" com carro: nada de montadora','santinho':'busca comum "Alísio" com carro: nada de montadora','grisalho':'busca comum "Jaçanã carro": nada de montadora','espigao':'busca comum "Espigão" e "BT6" com carro: nada de montadora','vicinal':'busca comum "Vicinal" e "Comitiva" com picape: nada de montadora',
 'turmalina-seis-bocas':'busca comum "Carbonado" com carro: nada. "Turmalina" caiu aqui (mod de GTA V)'}

# cor do catálogo usada no desenho (só para a letra aparecer bem na página)
COR={'tor-bolota':4,'pareo':4,'racha':3,'druida':5,'balada':4,'cade':2,'raposao':3,'chinelo':3,'fofoca':5,'trambolho':2,'taguatinga':3,'chaveco':2,'taruma':0,'recruta':1,'turmalina':0,'minuano':5,'bate-volta':3,'vice-rei':2,'santinho':1,'171':0,'bocha':0,'quilo':5,'travessa':3,'largo':5,'boto':4,'cidadao':4,'bussola':5,'renegociado':0,'treta':3,'cruzado':2,'garrote':2,'agroluxo':2,'merreca':1,'garoa':3,'trocado':0,'chalana':3,'recreio':1,'48x':2,'tor-terceirao':3,'tor-quintal':2,'421':4,'bijuteria':3,'grisalho':2,'vicinal':1,'turmalina-seis-bocas':3}
