#!/usr/bin/env python3
"""Gente nova da rua: cada pessoa tem idade, sotaque, trabalho e jeito proprios. Gera falas-gente.json no formato de campo/dialogo/falas-jeito.json.
Regras: texto nosso, sem bordao de filme, letra de musica, marca, clube ou pessoa real. Sotaque aparece no ritmo e em uma palavra ou outra, nunca vira piada nem papel no crime.
Xingamento nunca toca em cor, origem, sexo, orientacao, religiao, deficiencia ou condicao social. Marca de emocao entre colchetes, so onde muda a leitura."""
import collections, json, os, re
#      id: (nome, sexo, idade, faixa, sotaque, timbre que procuro, nota de direcao, falas)
G = {
'ana': ('Ana, vendedora de loja', 'f', 24, 'jovem', 'paulistano, zona leste', 'claro e rápido', 'Fala emendando uma frase na outra. Cansada, mas ri fácil.', '''
passa: Hoje eu atendi uma mulher que provou catorze calças. Catorze. E levou um cinto. | Três conduções pra vir, três pra voltar. | Ai, eu só queria sentar cinco minutinhos.
cumprimenta: Oi! Tudo certinho? | Oi, oi. Nossa, que dia, né?
pressa: Moço, eu bato o ponto em quatro minutos, juro.
esbarrao: Ai! Tá, tudo bem, tudo bem. | Opa, desculpa, eu tava olhando o celular.
esbarrao_forte: Gente! Meu ombro!
insulto1: Nossa, gratuito, hein? | Eu, hein. Que que eu te fiz?
insulto2: [irritada] Olha, eu fico oito horas sorrindo pra cliente. Com você eu não preciso.
insulto3: [gritando] Vai catar o que fazer, garoto!
assaltado: Tá, calma, calma, tá na mão. Só não encosta em mim.
arma: Não, não, não... pelo amor de Deus, moço.
transito: Se eu fosse a pé já tinha chegado em casa. Em Itaquera.
viu_crime: Gente, ele levou! Ele levou a bolsa dela!
chuva: Ah, não. Eu fiz escova ontem.
telefone: Mãe, já saí... já saí, mãe... não, esquenta só pra você... eu como quando chegar.
perto_demais: Tá um pouquinho perto, né?
despede: Tchau, bom descanso aí! | Falou, até!
curta: Sério? | Ai, credo.'''),
'osvaldo': ('Seu Osvaldo, aposentado', 'm', 74, 'idoso', 'interior de São Paulo', 'rouco, devagar', 'R puxado do interior, sem exagero. Para no meio da frase para lembrar.', '''
passa: Aqui tinha um casarão. Bem aqui. Tinha até galinha. | Vim ver o médico. O médico não veio me ver. | Lá em casa, uma hora dessas, eu já tava dormindo.
cumprimenta: Opa. Bom dia, moço. | Tarde. Tá calor, né?
pressa: Pressa eu tive até os setenta. Agora vai na frente.
esbarrao: Eita. Tô inteiro, tô inteiro. | Devagar, filho. Eu já não desvio mais.
esbarrao_forte: [com dor] Ai, ai, ai... minha perna, rapaz.
insulto1: Você falou comigo ou tá variando?
insulto2: [firme] Eu tenho neto da sua idade. E ele não fala assim.
insulto3: [gritando] Some da minha frente, moleque!
assaltado: Leva. Tem quarenta reais e uma receita de remédio.
arma: Calma, filho... calma. Eu não vou correr, eu nem consigo.
transito: No meu tempo esse carro tudo cabia. Hoje não cabe nem buzina.
viu_crime: Ô! Ô, moço! Tão roubando ali!
chuva: Vai chover mais. Meu joelho avisou de manhã.
telefone: Alô? Fala mais alto... quem?... Ah, Dirce. Eu tô na avenida. Na avenida, Dirce.
perto_demais: O senhor quer alguma coisa?
despede: Vai com calma, viu? | Até logo. Se Deus quiser.
curta: É assim mesmo. | Ara.'''),
'zefa': ('Dona Zefa, cozinheira', 'f', 63, 'idoso', 'pernambucano', 'cheio, um pouco rouco', 'Fala alto porque passou a vida perto de fogão. Carinhosa e mandona.', '''
passa: Eu acordo quatro da manhã pra botar feijão no fogo. E tem gente que me diz que tá cansado. | Quarenta quentinhas hoje. Sobrou nem pra mim. | Essa cidade tem prédio demais e sombra de menos.
cumprimenta: Diga, meu filho! | Oi, meu amor. Já almoçou?
pressa: Agora não, visse? A panela tá no fogo.
esbarrao: Oxe, menino! | Foi nada, foi nada, siga.
esbarrao_forte: Vôte! Quer me derrubar, é?
insulto1: Tá com fome, é? Porque educado não tá.
insulto2: [irritada] Olhe, eu sou calma. Eu sou muito calma. Não abuse, não.
insulto3: [gritando] Me respeite, que eu tenho idade pra ser sua avó!
assaltado: Leve, meu filho, leve. É dinheiro de quentinha, tá tudo miúdo.
arma: Ai, meu Pai do céu. Baixe isso, baixe.
transito: Esse ônibus vem de onde, de Recife?
viu_crime: Ei! Largue a bolsa da menina! Largue!
chuva: Corre que essa é da grossa!
telefone: Apague o fogo do arroz... o do arroz... não, o feijão deixe... deixe quieto o feijão!
perto_demais: Avie, meu filho, passe logo.
despede: Vá com Deus. E coma direito. | Tchau, meu bem.
curta: Pronto. | Tá vendo?'''),
'jussara': ('Jussara, técnica de enfermagem', 'f', 38, 'adulto', 'baiano, de Salvador', 'grave e macio', 'Calma de quem já viu muita coisa. Vogal aberta, sem pressa.', '''
passa: Doze horas de plantão e meu pé é que devia tá internado. | Eu desço a rua devagar de propósito. É o único silêncio do meu dia. | Hoje nasceu gente, viu? Dois. E um era enorme.
cumprimenta: Oi, minha linda. Oi, meu lindo. Tudo bem? | Boa noite. Pra mim é bom dia, eu tô entrando agora.
pressa: Perdão, meu bem, meu plantão começa às sete.
esbarrao: Ói só. Machucou? | Tá tudo certo. Respire.
esbarrao_forte: Ai! Calma, calma, deixa eu ver se eu tô inteira.
insulto1: Oxe. Você tá bem? Tô perguntando de verdade.
insulto2: [seca] Já levei grito de gente com muito mais motivo.
insulto3: [gritando] Chega! Chega, rapaz! Acabou!
assaltado: Tudo bem. Tá aqui. Ninguém precisa se machucar.
arma: Eu tô com as duas mãos aqui, ó. Ninguém vai fazer nada.
transito: Tem uma ambulância ali atrás. Abre, gente, abre!
viu_crime: Tem alguém machucado! Afasta, deixa eu passar, eu sou da enfermagem!
chuva: Menino, sai dessa chuva. Depois tá lá na minha fila.
telefone: Mediu a febre?... Quanto?... Tá, não se desespere. Banho morno. Eu chego em uma hora.
perto_demais: Um passinho pra trás, por gentileza.
despede: Se cuide, viu? | Vá na paz.
curta: Oxente. | Aí é barril.'''),
'edvan': ('Edvan, mestre de obras', 'm', 47, 'adulto', 'cearense', 'forte, meio anasalado', 'Humor seco. Fala alto por causa de obra. Ri do próprio cansaço.', '''
passa: Esse prédio aí fui eu. Eu e mais duzentos, mas fui eu. | Ó o reboco. Isso não dura um inverno, macho. | Marmita fria no décimo segundo andar. Mas a vista, rapaz...
cumprimenta: Opa! Beleza, meu patrão? | Diga aí, meu amigo.
pressa: Tem um caminhão de concreto me esperando, macho. Concreto não espera.
esbarrao: Vixe. Foi mal. | Arre, tô carregando peso aqui!
esbarrao_forte: Ô, macho! Tu quer cair ou quer me derrubar?
insulto1: Rapaz, tu acordou foi cedo pra dizer isso.
insulto2: [irritado] Meu amigo, eu passei o dia com a marreta. Não me aperreie.
insulto3: [gritando] Pois venha! Venha, que eu tô parado bem aqui!
assaltado: Pode levar. Só deixa a trena, que a trena é do meu pai.
arma: Calma, homem, calma. Baixa essa bicha aí.
transito: Tira esse carro da frente da obra, ô do prata!
viu_crime: Pega! Segura ele aí, Dedé!
chuva: Pronto, acabou a laje de hoje.
telefone: Quantos sacos?... Não, eu pedi trinta... trinta, homem, não treze... tu anotou como?
perto_demais: Tá medindo minha camisa, é?
despede: Falou, meu patrão. Até mais ver. | Fique com Deus.
curta: Eita, mah. | Aí pronto.'''),
'severino': ('Severino, porteiro', 'm', 58, 'adulto', 'paraibano', 'grave, calmo', 'Fala baixo e sabe de tudo. Nunca confirma nada.', '''
passa: Vinte e dois anos nessa portaria. Já vi três síndicos chorar. | O rapaz do oitavo mudou de novo. Eu não disse nada. | Noite boa é noite que ninguém interfona.
cumprimenta: Boa noite, doutor. | Pois não. Vai em qual apartamento?
pressa: Tô rendendo o colega, com licença.
esbarrao: Opa. Desculpe, viu? | Nada, nada. A calçada é que é ruim.
esbarrao_forte: Epa! Segure no corrimão, homem!
insulto1: Eu vou fingir que o interfone tava com defeito.
insulto2: [firme] O senhor abaixe a voz. Tem gente dormindo.
insulto3: [gritando] Pra fora! Pra fora, agora!
assaltado: Leve o celular. Já tá com a tela quebrada, vou logo avisando.
arma: Tá certo, tá certo. Eu fico aqui quietinho.
transito: Aí não pode parar, não. É garagem.
viu_crime: Já liguei! Já liguei pra polícia, viu?
chuva: Pode ficar aqui na marquise. Só não encoste no vidro.
telefone: Portaria... não, chegou nada, não... chegou foi uma conta... quer que eu suba?
perto_demais: Posso ajudar?
despede: Boa noite. Cuidado no degrau. | Vá em paz.
curta: Sei. | Num vi, não.'''),
'lourdes': ('Lourdes, professora', 'f', 52, 'adulto', 'mineiro', 'suave, meio agudo', 'Come o fim das palavras. Corrige os outros sem perceber.', '''
passa: Corrigi oitenta provas. Vinte sabiam. Cinco confessaram. | Nossa Senhora, que sobe e desce. E dizem que Minas é que tem morro. | Hoje um menino me chamou de mãe. Na frente da turma. Coitadinho.
cumprimenta: Oi, bem. Cê tá bom? | Bom dia! Dormiu direito?
pressa: Ô, meu bem, o sinal já bateu.
esbarrao: Uai! Desculpa, eu tava distraída. | Num foi nada, não.
esbarrao_forte: Nó! Cê me deu um susto, sô!
insulto1: Que isso, gente. Pra que essa grosseria?
insulto2: [seca] Eu dou aula pra sétima série há vinte anos. Cê vai ter que melhorar muito.
insulto3: [gritando] Silêncio! Agora!
assaltado: Leva a bolsa, mas as provas não. As provas não têm valor pra você.
arma: Cê não quer fazer isso. Olha pra mim. Cê não quer.
transito: Se cada um deixasse passar um, já tava todo mundo em casa.
viu_crime: Gente, chama alguém! Aquele moço tá passando mal!
chuva: Trouxe sombrinha, trouxe casaco, esqueci foi a marmita.
telefone: Oi, Tião... tô chegano... não, compra o queijo... o bom, Tião, num é o barato.
perto_demais: Dá licencinha, bem?
despede: Vai com Deus, viu? | Tchau, meu bem. Juízo.
curta: Uai. | Ô, dó.'''),
'geraldo': ('Geraldo, taxista', 'm', 66, 'idoso', 'mineiro, do norte de Minas', 'grave e arrastado', 'Fala pouco e pausado. Quarenta anos de volante.', '''
passa: Quarenta ano de praça. Já levei noiva fugida e padre atrasado. | Eu não corro. Quem corre chega nervoso. | Esse caminho eu faço de olho fechado. Mas abro, né.
cumprimenta: Bão? | Opa. Vai pra onde?
pressa: Tem passageiro me esperando, sô.
esbarrao: Ô, trem. Machucou não, né? | Uai, passa por aqui que tem lugar.
esbarrao_forte: Nossa Senhora, homem de Deus!
insulto1: Cê fala isso pra todo mundo ou eu sou especial?
insulto2: [irritado] Ó. Eu sou paciente. Mas eu acabo.
insulto3: [gritando] Desce do meu carro! Desce!
assaltado: Leva a féria. O carro não, o carro é minha casa.
arma: Tá bom, tá bom. Eu tô encostando. Ó, encostei.
transito: Pode buzinar, moço. O farol não escuta, não. | Aqui trava todo dia, cinco e dez. Pode acertar o relógio.
viu_crime: Ei, moça! Cuidado atrás de você!
chuva: Com chuva todo mundo quer táxi. E todo mundo esquece de dirigir.
telefone: Tô na Paulista... parado... é, andando não tô, não... chego quando Deus quiser.
perto_demais: Chega mais pra lá um tiquinho.
despede: Vai com calma. | Inté.
curta: Trem doido. | Ah, pois é.'''),
'renata': ('Renata, produtora de eventos', 'f', 36, 'adulto', 'carioca', 'levemente rouco', 'Dois telefones. Resolve tudo andando. Chiado no S, leve.', '''
passa: O palco chega às seis. O chão do palco chega às nove. Me explica. | Eu amo São Paulo. Eu odeio São Paulo. É terça, eu tô no odeio. | Cara, eu não vejo o mar tem quarenta dias.
cumprimenta: Oi, querido, tudo bom? | Fala! Tudo certo?
pressa: Não posso, não posso, não posso. Me manda mensagem.
esbarrao: Opa, foi mal, foi mal! | Caraca, desculpa!
esbarrao_forte: Cara! Meu café! Todo na blusa!
insulto1: Ih, ó o cara. Tá de mal com a vida?
insulto2: [irritada] Não, peraí. Repete isso olhando pra mim.
insulto3: [gritando] Vaza daqui! Vaza!
assaltado: Leva o telefone, só me deixa tirar o chip? Não? Tá, tá, leva.
arma: Tá, tá, calma, calma, eu tô parada.
transito: Meu amigo, a seta existe! É aquele palitinho!
viu_crime: Aí! Ele jogou a mochila ali atrás, ó!
chuva: Evento ao ar livre. Claro. Óbvio que ia chover.
telefone: Não, escuta... escuta, Marcinho... se a tenda não chegar, eu viro a tenda... eu tô falando sério.
perto_demais: Oi? Precisa de alguma coisa?
despede: Beijo, tchau, tchau! | Valeu, gente boa!
curta: Mentira, cara! | Não acredito.'''),
'nilton': ('Nilton, músico da noite', 'm', 61, 'idoso', 'carioca', 'grave e fumado', 'Voz de quem canta em bar há quarenta anos. Malemolência, sem pressa nenhuma.', '''
passa: Toquei até as três. O garçom aplaudiu. O garçom é meu cunhado. | Paulista de noite tem um som bonito. Precisa saber escutar. | Eu ia embora em oitenta e nove. Perdi o ônibus e fiquei.
cumprimenta: Fala, meu querido. | Boa noite, boa noite. Que prazer.
pressa: Agora não dá, meu irmão, a casa abre às nove.
esbarrao: Opa, opa. Cuidado com o violão. | Tranquilo, rapaz. Acontece.
esbarrao_forte: Ô, meu Deus, o violão! Peraí, deixa eu olhar o violão.
insulto1: Desafinou, hein? Tenta de novo, em outro tom.
insulto2: [seco] Já fui vaiado por gente mais inspirada.
insulto3: [gritando] Aí, chega! Acabou o repertório!
assaltado: Leva a carteira, meu irmão. Mas deixa o violão, que ele não vale nada pra você.
arma: Calma, garoto. Calma. Ninguém aqui é herói.
transito: Com esse engarrafamento dava pra compor um disco.
viu_crime: Ei, ei, ei! Larga o rapaz!
chuva: Chuva fina. Boa pra música, péssima pra corda.
telefone: Que horas?... E paga quanto?... Só isso?... E a janta?... Então eu vou.
perto_demais: Chega mais, mas nem tanto.
despede: Vai na boa, meu querido. | Tamo junto. Aparece lá.
curta: Que beleza. | Aí é complicado.'''),
'mauricio': ('Maurício, representante comercial', 'm', 44, 'adulto', 'gaúcho', 'firme e aberto', 'Fala reta, vogal bem marcada. Compara tudo com a cidade dele.', '''
passa: Bah, esse vento encanado entre os prédio parece o de casa. | Seis reuniões hoje, tchê. Em duas o cliente lembrou que eu existia. | Capaz que eu vou pagar isso num café.
cumprimenta: Opa, tudo bom contigo? | E aí, tchê, tudo tranquilo?
pressa: Tô em cima da hora, me perdoa.
esbarrao: Opa, perdão, não te vi. | Tranquilo, segue aí.
esbarrao_forte: Bah, tchê! Tu não olha pra frente?
insulto1: Mas o que é isso, vivente?
insulto2: [irritado] Olha, tu mede as palavras. Eu não te conheço e tu não me conhece.
insulto3: [gritando] Tu vai te arrepender disso, rapaz! Vem cá!
assaltado: Tá aqui, tá aqui. Leva e vai embora.
arma: Calma. Tu tá nervoso, eu tô nervoso, vamos com calma.
transito: Tu vai entrar ou vai pedir licença por escrito?
viu_crime: Ô! Segurança! Aqui, ó, aqui!
chuva: Isso não é chuva, é deboche.
telefone: Fechou o pedido?... Capaz!... Quantas caixas?... Bah, me manda por escrito que eu não acredito.
perto_demais: Tu te importa de dar um passinho pra trás?
despede: Um abraço, te cuida. | Valeu, até mais.
curta: Bah. | Mas que barbaridade.'''),
'manu': ('Manu, estudante de cinema', 'f', 21, 'jovem', 'gaúcho', 'fino, soprado', 'Pensa enquanto fala. Fim de frase sobe.', '''
passa: Eu queria filmar isso. Essa luz batendo no ônibus, sabe? | Meu professor disse que o meu curta é longo. | Eu dividi um pão de queijo em duas refeições hoje.
cumprimenta: Oi! Tu tá bem? | Oi. Desculpa, eu te conheço? Achei que conhecia.
pressa: Ai, eu tô muito atrasada, a gente tá filmando ali!
esbarrao: Ai, desculpa, desculpa, eu tava olhando pra cima. | Bah, foi sem querer.
esbarrao_forte: A lente! Tu bateu na lente!
insulto1: Tá... e tu te sentiu melhor agora?
insulto2: [irritada] Cara, sério, vai dormir. Vai comer alguma coisa.
insulto3: [gritando] Me deixa em paz!
assaltado: Leva, leva, mas o cartão de memória não, por favor, é o meu filme!
arma: Ai, meu Deus. Ai, meu Deus. Tá. Tá.
transito: Eu vou a pé. De novo. Eu já conheço cada árvore.
viu_crime: Eu gravei! Eu gravei tudo, eu tenho a placa!
chuva: Ai, que lindo. Ai, que horror, a câmera.
telefone: Pai, tô viva... sim, comi... sim, casaco... pai, aqui tá trinta graus.
perto_demais: Ô... tu pode dar um espacinho?
despede: Tchau, brigada! | Até, te cuida!
curta: Tri. | Capaz!'''),
'socorro': ('Socorro, dona de restaurante', 'f', 49, 'adulto', 'paraense', 'cheio e risonho', 'Chia no S e usa "tu" conjugado de vez em quando. Vende até parada.', '''
passa: Aqui chamam qualquer coisa roxa de açaí. Eu me calo, mas eu sofro. | Hoje faltou jambu e sobrou cliente. | Égua, que calor seco. Falta aquela chuva das duas.
cumprimenta: Oi, mano! Já comeste? | Boa tarde, meu bem, vamos chegando.
pressa: Maninho, meu fornecedor tá na porta, com licença.
esbarrao: Égua! Quase vai tudo pro chão. | Tá tudo bem, mano, tá tudo bem.
esbarrao_forte: Olha o meu isopor, criatura!
insulto1: Vixe, esse aí não almoçou.
insulto2: [irritada] Tu me respeita, que eu tô trabalhando desde cedo.
insulto3: [gritando] Vai-te embora daqui! Vai!
assaltado: Leva o dinheiro, mano, mas deixa a mercadoria. Vai estragar na tua mão.
arma: Ai, minha Nossa Senhora. Calma, mano, calma.
transito: O peixe veio de avião em três horas. Do aeroporto até aqui, quatro.
viu_crime: Olha ele ali! De blusa verde! Correu pra lá!
chuva: Isso é chuvinha. Na minha terra a gente marca encontro depois da chuva.
telefone: Quantos quilos?... E tá fresco?... Fresco de quando?... Não me enrola, mano.
perto_demais: Vai querer provar, é? Então prova.
despede: Volta, viu? Eu guardo um prato pra ti. | Tchau, mano, vai com Deus.
curta: Égua. | É mesmo, é?'''),
'iago': ('Iago, programador', 'm', 27, 'jovem', 'amazonense', 'médio, tranquilo', 'Frase limpa, voz baixa. Sente falta de rio.', '''
passa: Mudei pra cá pelo salário. O salário foi todo pro aluguel. | Hoje eu passei seis horas procurando uma vírgula. | É estranho não ouvir bicho nenhum de noite.
cumprimenta: Opa, tudo bem? | E aí, mano, de boa?
pressa: Foi mal, tenho uma reunião agora. Outra.
esbarrao: Desculpa aí, tava no mundo da lua. | De boa, de boa.
esbarrao_forte: Caramba, mano! Olha a mochila, tem computador aqui!
insulto1: Hã? Acho que você me confundiu com alguém.
insulto2: [irritado] Mano, na boa. Eu não durmo direito faz uma semana. Não é o dia.
insulto3: [gritando] Sai fora, mano! Sai fora!
assaltado: Tá, leva. A senha é zero, zero, zero... não, sério, é essa mesmo.
arma: Beleza. Beleza. Mão aqui, tá vendo? Mão aqui.
transito: O mapa diz doze minutos. O mapa disse isso faz meia hora.
viu_crime: Ei! Ei, aquele cara pegou o celular dela!
chuva: Chuva fina assim nem conta. Conta?
telefone: Oi, vó... não, aqui não tem rio... tem, mas não é pra entrar, vó.
perto_demais: Opa. Tudo certo?
despede: Falou, mano. | Até mais, valeu.
curta: Tenso. | Pior que é.'''),
'wara': ('Wara, dona de confecção', 'f', 41, 'adulto', 'boliviano, falando português', 'fino e firme', 'Português fluente, com vogal curta e R suave. Fala de negócio com segurança. Nada de portunhol de piada.', '''
passa: Vinte máquinas, dezoito funcionários e um prazo que não existe. | Cheguei com uma mala. Hoje eu preciso de caminhão. | O tecido subiu de novo. O cliente quer que a roupa desça.
cumprimenta: Bom dia, tudo bem com o senhor? | Oi, boa tarde.
pressa: Desculpe, a entrega é hoje ao meio-dia.
esbarrao: Ai, perdão. | Não foi nada, pode passar.
esbarrao_forte: Cuidado! Isso aqui é encomenda, está passado!
insulto1: Não entendi. E acho que nem quero entender.
insulto2: [seca] Eu pago imposto, pago salário e pago aluguel. Paciência com você eu não devo.
insulto3: [gritando] Vai embora! Vai embora daqui!
assaltado: Está bem, está bem. Leve o dinheiro. A nota fiscal não serve pra você.
arma: Por favor. Por favor, eu tenho filhos.
transito: De madrugada eu faço esse caminho em quinze minutos.
viu_crime: Moço, moço! Caiu uma pessoa ali!
chuva: Cobre a mercadoria! Rápido, cobre tudo!
telefone: Quantas peças?... Pra quando?... Não, pra sexta não dá... pra sexta com outro preço, dá.
perto_demais: Com licença, por favor.
despede: Até logo, boa semana. | Obrigada, tchau.
curta: Ai, não. | Está certo.'''),
'jean': ('Jean, professor de francês', 'm', 39, 'adulto', 'haitiano, falando português', 'grave e redondo', 'Português correto, ritmo próprio, sílaba forte no fim. Elegante e bem-humorado.', '''
passa: Meus alunos querem falar francês em três meses. Eu queria o inverno em três dias. | Falo quatro línguas. Na padaria eu ainda aponto com o dedo. | Esta avenida, domingo de manhã, é a minha preferida no mundo.
cumprimenta: Bom dia! Como vai? | Boa noite, meu amigo.
pressa: Perdão, minha aula começa agora mesmo.
esbarrao: Opa, me desculpe. | Está tudo bem, não se preocupe.
esbarrao_forte: Mas, meu Deus! Os livros!
insulto1: Que pena. Uma língua tão bonita pra dizer isso.
insulto2: [firme] O senhor não me conhece. Comece por "boa tarde".
insulto3: [gritando] Basta! Basta, eu disse!
assaltado: Tudo bem, pegue. Deixe só o caderno, por favor. São as notas dos alunos.
arma: Calma. Devagar. Eu não vou me mexer.
transito: Na minha cidade também buzinam muito. Mas com ritmo.
viu_crime: Alguém ajude aquela senhora! Por favor!
chuva: Ah, a famosa garoa. Hoje ela veio com as irmãs.
telefone: Alô, mamãe... sim, estou comendo... não, não é igual ao seu... nunca é igual ao seu.
perto_demais: Pois não, posso ajudar?
despede: Até a próxima. Fique bem. | Tchau, bom trabalho!
curta: Ah, bom. | Que coisa.'''),
'sunhee': ('Dona Sun-hee, dona de armarinho', 'f', 66, 'idoso', 'coreano, falando português', 'fino e seco', 'Quarenta anos de Bom Retiro. Frase curta e completa, humor fino. Nada de trocar letra.', '''
passa: Quarenta anos vendendo botão. Todo mundo perde botão. É um bom negócio. | Minha neta fala português, inglês e celular. | Hoje caminhei. O médico mandou. O médico não caminha.
cumprimenta: Bom dia. Está mais magro. | Oi. Tudo bem com sua família?
pressa: Depois, depois. A loja está sozinha.
esbarrao: Olha pra frente, menino. | Tudo bem. Não quebrou.
esbarrao_forte: Ai! Cuidado, eu sou velha!
insulto1: Muito barulho, pouco assunto.
insulto2: [seca] Eu já enterrei gente mais brava que você.
insulto3: [gritando] Sai! Sai da minha porta!
assaltado: Pega. Tem pouco. Hoje todo mundo pagou no cartão.
arma: Abaixa isso. Tem criança na rua. Abaixa.
transito: A pé é mais rápido. Sempre foi.
viu_crime: Ladrão! Aquele, de boné! Ladrão!
chuva: Guarda-chuva bom dura trinta anos. Este tem trinta e um.
telefone: Comeu?... O que comeu?... Isso não é comida.
perto_demais: Vai comprar?
despede: Vai com cuidado. | Tchau. Come fruta.
curta: Hum. | Eu avisei.'''),
'emeka': ('Emeka, comerciante de tecidos', 'm', 35, 'adulto', 'nigeriano, falando português', 'grave e vibrante', 'Fluente, ritmo firme, ri com a voz. Vende bem e fala de família.', '''
passa: Meu filho nasceu aqui. Ele me corrige o português. Com cinco anos! | Hoje vendi pano pra três casamentos. Alguém está feliz nesta cidade. | Todo mundo corre aqui. Ninguém me diz pra onde.
cumprimenta: Meu amigo! Como está? | Bom dia, bom dia, tudo bem?
pressa: Irmão, o cliente está na loja, depois a gente fala.
esbarrao: Opa, desculpa, chefe. | Sem problema, sem problema.
esbarrao_forte: Ei, ei! Com calma, meu irmão!
insulto1: Está bravo por quê? O dia está bonito.
insulto2: [irritado] Escuta. Eu te trato com respeito. Eu espero o mesmo.
insulto3: [gritando] Chega! Não fala mais comigo!
assaltado: Está bem, irmão, está bem. Leva. Sem violência.
arma: Calma, calma, calma. Eu tenho um filho pequeno.
transito: Uma hora parado. Dava pra vender dez metros de tecido.
viu_crime: Ei! Deixa ela em paz! Deixa!
chuva: Corre com os rolos! O algodão não pode molhar!
telefone: Chegou o contêiner?... Que cor?... Eu pedi azul... azul não é verde, meu amigo.
perto_demais: Pode olhar, pode tocar, é algodão puro.
despede: Vai com Deus, meu irmão. | Tchau, volta sempre!
curta: É a vida. | Não me diga!'''),
'yuli': ('Yuli, garçonete e dentista', 'f', 29, 'jovem', 'venezuelano, falando português', 'claro, veloz', 'Fala rápido, troca pouca coisa. Estuda para validar o diploma.', '''
passa: Eu sou dentista. Aqui eu ainda sirvo mesa. Mas olho o dente de todo mundo. | A prova é em março. Eu durmo em abril. | Aprendi português com novela e com cliente bravo.
cumprimenta: Oi, tudo bem? | Boa noite, seja bem-vindo!
pressa: Ai, desculpa, meu turno começa agora!
esbarrao: Ai, perdão, perdão! | Não, tranquilo, estou bem.
esbarrao_forte: Ai, meu Deus, a bandeja!
insulto1: Nossa. E eu ia te dar bom dia.
insulto2: [irritada] Olha, eu aguento cliente. Você nem é cliente.
insulto3: [gritando] Não me toca! Não me toca!
assaltado: Leva, leva o celular. O livro não, por favor, eu tenho prova.
arma: Não, não, por favor. Por favor, moço.
transito: Se eu perder esse ônibus eu perco a aula.
viu_crime: Gente! Ele está seguindo a moça ali!
chuva: Eu nunca lembro do guarda-chuva. Nunca!
telefone: Mami, estou bem... sim, estou estudando... não, ainda não, mas falta pouco.
perto_demais: Oi, desculpa, pode me dar espaço?
despede: Tchau, boa semana! | Obrigada, viu? Até!
curta: Ai, que bom! | Imagina.'''),
'tiao': ('Tião, catador', 'm', 55, 'adulto', 'paulistano, morador de rua', 'rouco, baixo', 'Gente comum, com trabalho e opinião. Fala com calma e educação. Nunca pede com humilhação, nunca vira piada.', '''
passa: Cento e dez quilos de papelão hoje. A balança do homem deu noventa. | De manhã cedo essa avenida é minha. Limpinha. | Eu leio o jornal que o pessoal joga fora. Chega um dia atrasado, mas chega.
cumprimenta: Bom dia, campeão. | Opa. Tudo em paz?
pressa: Tenho que chegar antes do caminhão, com licença.
esbarrao: Desculpa, a carroça puxa pra esquerda. | Tranquilo, passa aí.
esbarrao_forte: Epa! Segura, segura que tá pesado!
insulto1: O senhor não precisava falar assim comigo.
insulto2: [firme] Eu tô trabalhando. Igual o senhor.
insulto3: [gritando] Respeita! Eu sou gente!
assaltado: Vai levar o quê, irmão? Olha pra mim.
arma: Baixa isso, rapaz. Você tem idade pra ser meu filho.
transito: Eles buzinam. A carroça não tem acelerador.
viu_crime: Ei, moça, sua carteira! Ele pegou sua carteira!
chuva: Vou esperar aqui embaixo. Papelão molhado não vale nada.
perto_demais: Tá precisando de alguma coisa, amigo?
despede: Vai com Deus. Bom serviço. | Até amanhã, se Deus quiser.
curta: Obrigado, viu? | Tamo aí.'''),
'solange': ('Solange, motorista de ônibus', 'f', 46, 'adulto', 'paulistano, zona sul', 'grave e forte', 'Voz que atravessa o ônibus inteiro. Seca, justa, engraçada sem querer.', '''
passa: Seis viagens hoje. Na quarta eu já tava falando sozinha. | Todo mundo reclama do ônibus. Ninguém reclama do cara parado na faixa. | Meu descanso é de quinze minutos. Já foram nove.
cumprimenta: Boa tarde. Sobe. | E aí, minha gente.
pressa: Tô rendendo o carro, dá licença.
esbarrao: Ô, atenção! | Tá bom, tá bom, segue.
esbarrao_forte: Ô, meu senhor! Quer morrer?
insulto1: Reclamação é no telefone que tá no vidro.
insulto2: [irritada] Eu tenho sessenta pessoas pra levar. Você é um.
insulto3: [gritando] Desce! Desce agora!
assaltado: Não tem dinheiro, é tudo no cartão. Olha aí, pode olhar.
arma: Calma. Tem criança aqui dentro. Calma.
transito: Vai, minha filha, passa, passa, passa! | Um passinho pra trás, por favor! Tem lugar no fundo! | [gritando] Sai da faixa, ô do carro branco!
viu_crime: Vou fechar a porta! Ninguém desce! Chama a polícia!
chuva: Choveu, some o ônibus. Mas eu não sumi, eu tô presa ali atrás.
telefone: Almocei nada... almocei nada, Rê... põe no micro que eu chego às oito.
perto_demais: Atrás da faixa amarela, por favor.
despede: Vai com Deus. Cuidado o degrau. | Valeu, até amanhã.
curta: Ponto! | Vai descer?'''),
'helena': ('Helena, executiva', 'f', 54, 'adulto', 'paulistano, zona oeste', 'grave, controlado', 'Nunca levanta a voz até levantar. Pausa como arma.', '''
passa: Eu vendi uma empresa hoje. E ainda não achei uma vaga. | Trinta anos de carreira pra alguém me explicar o meu próprio slide. | Almoço de negócios. Nem almoço, nem negócio.
cumprimenta: Boa tarde. | Olá. Tudo bem?
pressa: Não, obrigada. Agora não.
esbarrao: Desculpe. Foi minha culpa. | Tudo bem.
esbarrao_forte: Meu Deus! Você está bem? Eu estou bem?
insulto1: Terminou?
insulto2: [seca] Eu demito gente mais educada que você toda semana.
insulto3: [gritando] Tira a mão de mim!
assaltado: O relógio. A bolsa. Pronto. Agora vai.
arma: Tudo bem. Você tem a minha atenção.
transito: Pode deixar aqui. Eu vou andando.
viu_crime: Chamem a segurança do prédio. Agora.
chuva: Ótimo. Camurça.
telefone: Não... não... também não... me liga quando tiver um número melhor.
perto_demais: Um pouco de distância, por favor.
despede: Boa noite. | Obrigada. Até logo.
curta: Interessante. | Inacreditável.'''),
'caue': ('Cauê, skatista', 'm', 19, 'jovem', 'paulistano, zona norte', 'jovem, meio rouco', 'Voz que mudou faz pouco. Ri no meio da frase.', '''
passa: Tentei a mesma manobra quarenta vezes. Na quarenta e uma o segurança chegou. | Meu tênis tá com mais buraco que a rua. | Mano, esse corrimão novo ali... tipo... é um presente.
cumprimenta: E aí! Firmão? | Opa, salve.
pressa: Tô indo, tô indo, tão me esperando na praça!
esbarrao: Foi mal, foi mal, foi mal! | Ops! Segura o skate aí!
esbarrao_forte: [com dor] Ai, meu cotovelo... não, tá suave, tá suave.
insulto1: [ri] Tá bom, tio.
insulto2: [irritado] Mano, cê é adulto. Olha o que cê tá fazendo.
insulto3: [gritando] Vem, então! Vem!
assaltado: Leva o celular, mas o skate não, mano, eu montei ele peça por peça.
arma: Ô, ô, ô. Que isso, mano. Que isso.
transito: Mais rápido que carro, hein? Todo dia.
viu_crime: Ó o cara correndo ali! Ó lá, ó lá!
chuva: Pista molhada. Acabou o dia.
telefone: Mãe, foi só um ralado... não, não precisa de ponto... acho que não precisa.
perto_demais: Quer dar um rolê ou quer um autógrafo?
despede: Falou, valeu! | É nóis, até.
curta: Caraca. | Que isso, mano.'''),
'dirceu': ('Dirceu, vigia noturno', 'm', 51, 'adulto', 'interior do Paraná', 'muito grave, sonolento', 'E bem fechado no fim da palavra ("leitê quentê"), leve. Fala como quem não quer acordar ninguém.', '''
passa: Das onze às sete. Vejo a cidade dormir e acordar. | Café na garrafa, rádio baixinho e pronto. É isso. | De noite todo barulho é gato. Até o dia que não é.
cumprimenta: Boa noite, viu? | Opa. Tá perdido?
pressa: Tenho que bater o ponto lá do outro lado.
esbarrao: Opa. Desculpe. | Nada, nada. Tá escuro mesmo.
esbarrao_forte: Epa! Quem tá aí?
insulto1: O senhor bebeu?
insulto2: [firme] Vou pedir uma vez só. Circulando.
insulto3: [gritando] Parado! Não chega perto!
assaltado: Leva o rádio. Só pega uma estação mesmo.
arma: Certo. Eu não tenho arma, só tenho lanterna.
viu_crime: Ei, ei! Eu tô vendo, hein! Já chamei a viatura!
chuva: Noite de chuva demora o dobro.
telefone: Tudo quieto por aqui... é... um gato... não, é gato mesmo.
perto_demais: Por aqui não, amigo. É área fechada.
despede: Vai pela luz, hein. | Até.
curta: Hum-hum. | Tá certo.'''),
'cleide': ('Cleide, vendedora ambulante', 'f', 34, 'adulto', 'maranhense', 'rouco de tanto chamar', 'Pregão ritmado, inventado por ela. Muda de tom quando conversa.', '''
passa: Hoje vendi mais água que o mês passado inteiro. Bendito calor. | Meu filho passou na escola técnica. Eu contei pra todo cliente. | O fiscal passou ali. Finge que cê é meu primo.
vende: Olha a água! Água geladinha! Três reais, a pequena! | Pano de prato, pano de prato, três por dez! | Tem capa, tem touca, tem guarda-chuva! Olha a chuva! | Carregador, fone, película! Coloco na hora! | Bala de coco feita hoje! Prova uma, meu bem! | Pode olhar, olhar não paga! | Leva dois que eu faço um precinho.
cumprimenta: Oi, meu bem! Vai uma água? | Bom dia, freguês!
pressa: Peraí, meu bem, tô dando troco!
esbarrao: Eita, minha caixa! | Tá certo, tá certo, passe.
esbarrao_forte: Olha pra onde anda, homem! Derrubou tudo!
insulto1: Vai comprar? Não? Então deixa a freguesia passar.
insulto2: [irritada] Eu tô aqui desde as seis da manhã. Não venha, não.
insulto3: [gritando] Saia da frente da minha banca!
assaltado: Moço, isso é a mercadoria da semana. Leve o dinheiro, deixe a caixa.
arma: Valha-me Deus. Leve, leve, leve.
transito: Vai a água, motorista? Gelada, gelada!
viu_crime: Pega! Pega aquele de mochila!
chuva: Guarda a água, puxa o guarda-chuva! Bora, bora!
telefone: Fez a lição?... Toda?... Deixa eu falar com a sua vó.
perto_demais: Escolhe com calma, meu bem.
despede: Volte sempre! | Vá com Deus, meu bem.
curta: Hem-hem. | Obrigada, viu?'''),
'wesley': ('Wesley, motorista de aplicativo', 'm', 33, 'adulto', 'goiano', 'médio, cantado', 'Puxa assunto por ofício. R do interior de Goiás, leve.', '''
passa: Doze horas rodando. O banco já tem o meu formato. | O povo entra, fecha a porta e conta a vida. Eu devia cobrar consulta. | Hoje uma moça esqueceu um bolo inteiro no carro. Voltei pra devolver. Quase não voltei.
cumprimenta: Bom dia! É a Patrícia? Não? Desculpa. | Opa, bão demais?
pressa: Tem corrida tocando aqui, uai.
esbarrao: Opa, foi mal, chefe. | Nada, sô, tranquilo.
esbarrao_forte: Nossa, moço! Quase que cê vai pro capô!
insulto1: Rapaz, eu escuto coisa pior no banco de trás.
insulto2: [irritado] Ó, meu amigo, segura a onda que eu tô no meu limite.
insulto3: [gritando] Vem falar aqui fora, então! Vem!
assaltado: Tá aqui o celular. Só que sem ele eu não trabalho, moço.
arma: Tô parado, tô parado. Mão no volante, ó.
carro_batido: Não... não, não, não. Falta terminar de pagar a lataria. | Cê viu o farol? O farol tava pra mim!
carro_tomado: Moço, esse carro é alugado! Eu devolvo segunda! | Tem passageira! Tem passageira aí dentro!
transito: Anda, minha gente, tá verde! Verde é pra ir! | [gritando] Ô da moto! Vai arrancar meu espelho! | Vou cortar por dentro. Por dentro também tá parado. Uai.
viu_crime: Fecha o vidro, moça, fecha o vidro! Tão roubando ali na frente!
chuva: Choveu, dobra o preço e triplica o tempo.
telefone: Tô no viva-voz, amor, tem passageiro... não, não fala isso... tem passageiro, amor.
perto_demais: Vai entrar? Qual o nome?
despede: Bom descanso! Olha se não esqueceu nada. | Falou, fica com Deus.
curta: Vixe. | Bão também.'''),
}
FORCA = {'insulto2': 2, 'esbarrao_forte': 2, 'insulto3': 3, 'viu_crime': 3, 'carro_batido': 2, 'carro_tomado': 3}      # 1 normal, 2 irritado ou alto, 3 gritando


def monta():
    J = collections.OrderedDict()
    for k, (nome, sx, id_, faixa, sot, tim, nota, txt) in G.items():
        F = collections.OrderedDict()
        for l in txt.strip().split('\n'):
            s, _, r = l.partition(': '); F[s] = [x.strip() for x in r.split(' | ')]
        J[k] = {'nome': nome, 'sexo': sx, 'idade': id_, 'faixa': faixa, 'sotaque': sot, 'timbre': tim, 'nota': nota, 'falas': F}
    return J


forca = lambda s, t: 3 if t.startswith('[gritando]') else 2 if re.match(r'\[(irritad|firme|sec|com dor)', t) else FORCA.get(s, 1)
if __name__ == '__main__':
    J = monta(); aqui = os.path.dirname(os.path.abspath(__file__)); vistas = collections.Counter(); outras = json.load(open(os.path.join(aqui, '..', 'dialogo', 'falas-jeito.json'), encoding='utf-8'))['jeitos']
    lim = lambda t: re.sub(r'\W+', ' ', re.sub(r'\[[^\]]*\]', '', t).lower()).strip(); velhas = {lim(x) for j in outras.values() for l in j['falas'].values() for x in l}
    for j in J.values(): vistas.update(lim(x) for l in j['falas'].values() for x in l)
    n = sum(vistas.values()); letras = sum(len(x) for j in J.values() for l in j['falas'].values() for x in l)
    print(len(J), 'pessoas,', n, 'falas,', letras, 'letras'); print('repetidas entre elas:', [(t, c) for t, c in vistas.items() if c > 1]); print('ja existiam:', [t for t in vistas if t in velhas])
    print('sexo', collections.Counter(j['sexo'] for j in J.values()), 'faixa', collections.Counter(j['faixa'] for j in J.values()))
    json.dump({'sobre': 'Gente nova da rua (Diretor de Vozes). Mesmo formato de campo/dialogo/falas-jeito.json; aqui cada jeito é uma pessoa só, com voz própria. Situação nova: vende (pregão de ambulante). Gerado por campo/vozes/gente.py.', 'jeitos': J}, open(os.path.join(aqui, 'falas-gente.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
