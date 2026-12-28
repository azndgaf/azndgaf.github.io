#!/usr/bin/env python3
"""Conversas de rua ouvidas de passagem, falas de telefone e pregao. Gera conversas.json.
Tom: gente comum em Sao Paulo, conversa pela metade, sem piada pronta e sem frase de efeito no fim. As falas se alternam sempre (A, B, A, B), porque o jogo troca a boca por linha.
onde: sinal (esperando para atravessar), ponto (onibus), camelo (A vende, B compra), rua (andando ou parados juntos), museu (A pergunta, B responde), comida (os dois decidindo).
Quem fala e um jeito do jogo (campo/dialogo) ou uma pessoa de gente.py, com o sexo depois do ponto."""
import collections, json, os
C = '''
sinal clt.m clt.f: Esse demora, hein. / Demora. Ainda mais nessa hora. / Será que dá pra pegar o das seis? / Se abrir agora, dá.
sinal escritorio.f escritorio.m: Você mandou o arquivo pra ele? / Mandei ontem à noite. / E ele respondeu? / Ainda não. Vou ligar quando chegar lá.
sinal dona.f mooca.f: Espera, que ainda tá vermelho. / Mas não vem ninguém. / Vem moto. Espera. / Tá bom, tá bom.
sinal quebrada.m quebrada.f: Vai, dá tempo. / Dá nada, olha o ônibus vindo. / Então a gente vai chegar atrasado. / Já tá atrasado, um minuto não muda.
sinal boteco.m mooca.m: Aqui não tinha esse farol antes. / Tinha, sim. Era mais pra lá. / Não, senhor. Puseram depois. / Pode ser. Faz tempo já.
sinal augusta.f augusta.m: Você trouxe o casaco? / Não. Tava quente quando eu saí. / Vai esfriar. / Eu sei, eu sei.
sinal doutor.f doutor.m: A audiência é às duas? / Duas e meia. / Então dá tempo de um café. / Rápido, sim.
sinal corre.m clt.m: Esse sinal abre pra quem primeiro? / Pra gente, depois do carro da transversal. / Valeu, chefe. / Falou.
ponto clt.f clt.m: O oitocentos e setenta e cinco já passou? / Passou agora, cheio. / Ai, não. / O outro vem atrás, geralmente.
ponto dona.f clt.f: Moça, esse vai pra Vila Mariana? / Esse não. É o próximo que vier. / Você me avisa? Eu não enxergo o letreiro. / Aviso, sim. Pode ficar tranquila.
ponto boteco.m clt.m: Quanto tempo você tá aqui? / Uns vinte minutos. / E não veio nenhum? / Vieram dois, mas não era o meu.
ponto quebrada.f quebrada.m: Carregou o bilhete? / Carreguei de manhã. / Empresta a passagem? Amanhã eu te devolvo. / Beleza, passa comigo.
ponto escritorio.f clt.f: Será que tá tendo greve? / Não, é trânsito. Bateram ali na Consolação. / Nossa. Então vou de metrô. / É melhor.
ponto mooca.f dona.f: Hoje tá demais esse calor. / Tá. E não tem um banco na sombra. / Quer sentar? Eu fico em pé. / Não precisa, já tá vindo.
ponto augusta.m augusta.f: Vem ver aqui. Diz que chega em três minutos. / Tava três minutos faz dez. / Então a gente racha um carro? / Vamos esperar mais um pouco.
ponto clt.m corre.f: Você desce onde? / Lá no terminal. E você? / Um ponto antes. / Então me acorda se eu dormir.
ponto doutor.m boteco.m: Com licença, este passa no Paraíso? / Passa, sim, senhor. / Obrigado. / Desce no segundo ponto depois do hospital.
ponto quebrada.m clt.m: Mano, esse aí vai pra zona norte? / Vai. Mas dá uma volta. / Quanto tempo mais ou menos? / Nessa hora, uma hora e meia.
ponto dona.f mooca.m: O senhor viu se a farmácia tá aberta? / Tava, passei agora. / Será que dá tempo de eu ir? / Dá. Se vier o seu, eu seguro a porta.
ponto clt.f augusta.f: Você tá na fila? / Não, pode passar. / Obrigada. / De nada.
camelo corre.f clt.f: Pode olhar, moça. Tem de várias cores. / Quanto tá o guarda-chuva? / Vinte. Esse aqui é reforçado. / Me vê um preto, então.
camelo corre.m escritorio.m: Carregador, fone, cabo. Qual você precisa? / Cabo. Desse aqui, ó. / Quinze. Quer testar? / Testa pra mim, por favor.
camelo corre.f quebrada.m: Vai levar a água? / Duas. Tá gelada? / Tá, acabei de pôr gelo. / Fica com o troco.
camelo corre.m dona.f: Bom dia, senhora. Procurando alguma coisa? / Uma capa pra chuva. Tem pequena? / Tenho essa. Serve pra senhora. / Deixa eu ver o comprimento.
camelo corre.f augusta.m: Cartão também passa, viu? / Então vou levar esse óculos. / Quer a capinha? São cinco. / Pode ser.
camelo corre.m clt.m: Película na hora, chefe. Dois minutos. / Pra esse modelo tem? / Tem. Me dá aqui que eu limpo a tela. / Tá trincado no canto, cuidado.
camelo corre.f doutor.f: Pano de prato bordado, senhora. Feito à mão. / Que bonito. Foi você que fez? / Minha mãe. Eu só vendo. / Me separa três, por favor.
camelo corre.m mooca.f: Leva a sombrinha, tia, que vai cair água. / Da outra vez quebrou no primeiro vento. / Essa aqui é outra, olha a armação. / Tá, vou confiar em você.
camelo corre.m escritorio.f: Milho, pamonha, curau. / Tem milho sem manteiga? / Tenho. No prato ou na espiga? / No pratinho, por favor.
camelo corre.f clt.m: Bala, chiclete, amendoim. / Me vê dois amendoim. / Seis reais. / Tenho trocado, espera aí.
rua clt.f clt.m: Amanhã você entra que horas? / Seis. E você? / Também. A gente vai junto, então. / Te espero na catraca.
rua escritorio.m escritorio.f: Remarcaram a reunião pra quinta. / De novo? / O cliente pediu. / Tá. Então eu termino a planilha amanhã.
rua escritorio.f escritorio.m: Você viu quem saiu? / Vi. Não sabia que ele ia sair. / Nem ele, pelo jeito. / Complicado.
rua dona.f mooca.f: E a sua filha, melhorou? / Melhorou, graças a Deus. Já tá em casa. / Que bom. Manda um beijo pra ela. / Mando, sim.
rua mooca.m boteco.m: Vai ver o jogo onde? / Em casa mesmo. O médico proibiu cerveja. / Então vai lá pra casa, eu faço um café. / Fechado. Levo o pão.
rua quebrada.f quebrada.m: Minha mãe perguntou de você. / Fala que eu passo lá domingo. / Você falou isso domingo passado. / Dessa vez eu vou, tô falando sério.
rua augusta.f augusta.m: Que horas abre? / Onze. Mas enche rápido. / Então vamos jantar antes. / Pode ser. Tô sem fome, mas pode ser.
rua augusta.m clt.f: Você ainda mora com a Carol? / Moro, mas ela sai em janeiro. / E vai ficar com o quarto vago? / Vou. Conhece alguém?
rua doutor.m doutor.f: O prazo é sexta. / Eles pediram mais uma semana. / Não vai dar. / Eu avisei. Vamos protocolar assim mesmo.
rua clt.m quebrada.m: Conseguiu a entrevista? / Consegui. Segunda, oito da manhã. / Boa! Precisa de camisa? / Preciso, se você puder emprestar.
rua clt.f dona.f: A senhora quer que eu leve essa sacola? / Quero, minha filha. Tá pesada. / É pra qual lado? / Só até ali na esquina.
rua escritorio.f clt.f: Você já almoçou? / Ainda não. Desci só pra pagar uma conta. / Quer comer alguma coisa rápida? / Quero, mas tenho vinte minutos.
rua quebrada.m corre.m: E a moto, arrumou? / Arrumou. Era a corrente. / Ficou quanto? / Cento e oitenta, já com a mão de obra.
rua mooca.f mooca.m: Fechou a papelaria da esquina. / Fechou? Aquela antiga? / Fechou ontem. Tem até placa de aluga. / Poxa. Meu filho comprava caderno lá.
museu clt.f escritorio.m: Com licença, o museu é pra que lado? / É ali na frente, aquele prédio vermelho. / Ah, dá pra ver daqui. Obrigada! / De nada. A entrada é por baixo.
museu augusta.f clt.m: Moço, você sabe se o museu abre hoje? / Acho que segunda não abre. / Ah, sério? / Dá uma olhada na placa, mas acho que não.
museu doutor.f boteco.m: Por favor, onde fica a bilheteria? / No vão, do lado direito. / Tem muita fila? / Quando eu passei tinha umas dez pessoas.
museu escritorio.m dona.f: A senhora sabe se aqui tem banheiro? / Dentro do museu tem. No parque também. / O parque é esse aqui da frente? / É, atravessando a avenida.
museu clt.m augusta.m: Cara, dá pra ver a cidade lá de trás? / Dá, do vão. Vai até o fundo. / Precisa pagar? / Não, o vão é aberto.
comida clt.f clt.m: Você tá com fome? / Tô. O que você quer? / Qualquer coisa que não seja cara. / Tem um por quilo na rua de trás.
comida augusta.f augusta.m: Japonês? / Comi ontem. / Então pizza. / Pizza eu topo.
comida escritorio.f escritorio.m: Aquele da galeria tá com fila. / Quantas pessoas? / Umas quinze. / Vamos no outro, então.
comida dona.f boteco.m: Quer comer aqui mesmo ou em casa? / Em casa não tem nada pronto. / Então a gente senta ali. / Tá bom. Só não quero coisa muito salgada.
comida quebrada.m quebrada.f: Racha um lanche? / Racha. Mas com batata. / Quanto você tem aí? / Vinte. Dá, né?
comida mooca.f mooca.m: Reservou a mesa? / Reservei pras oito. / Pra quantos? / Seis. Seu irmão falou que vem.
comida doutor.m doutor.f: Prefere almoçar por aqui? / Prefiro. Tenho cliente às duas. / Tem um lugar calmo na travessa. / Ótimo. Vamos lá.
comida escritorio.m augusta.f: Tem alguma coisa sem carne lá? / Tem, eu olhei o cardápio. / Então tá decidido. / Só vou tirar dinheiro antes.
'''
# com as pessoas novas (fila 4): visitante de outro estado e gente que mora aqui
N = '''
museu lourdes.f clt.m: Moço, cê sabe se o museu é longe? / É ali, dois quarteirões. / Dá pra ir andando? / Dá, é tudo reto.
museu osvaldo.m escritorio.f: Moça, meu neto falou de um museu suspenso. / É aquele vermelho ali na frente. / Aquele? Olha só. / A entrada é pela escada, do lado.
museu mauricio.m doutor.f: Tudo bom? O museu fecha que horas? / Às seis, eu acho. / Então ainda dá. Obrigado. / Boa visita.
museu manu.f augusta.f: Oi, tu sabe se pode filmar lá embaixo? / No vão pode. Dentro eu acho que não. / Bah, ótimo. Brigada! / Imagina.
museu yuli.f clt.f: Desculpa, onde pega o metrô? / Ali, está vendo a escada? / Ah, sim. Muito obrigada. / De nada, boa noite.
ponto zefa.f clt.m: Meu filho, esse passa no Brás? / Passa, não. Tem que pegar o metrô. / Oxe, de novo mudaram? / Faz tempo já, senhora.
ponto severino.m jussara.f: Tá indo pro plantão? / Tô saindo. Vou pra casa dormir. / Bom descanso, viu? / Obrigada. Bom serviço pro senhor.
ponto iago.m edvan.m: O senhor sabe se esse vai até o fim? / Vai até o terminal, macho. / Beleza, valeu. / Disponha.
sinal helena.f mauricio.m: O contrato chegou? / Chegou hoje cedo. Já tá contigo. / Ótimo. Leio no almoço. / Qualquer coisa me liga.
sinal emeka.m jean.m: Seu filho já está na escola? / Começa em fevereiro. / Que bom. O tempo passa. / Passa rápido, meu amigo.
camelo cleide.f lourdes.f: Leve um pano, minha senhora. / É de algodão mesmo? / É, pode pegar. Sinta. / Me dá dois, então.
camelo cleide.f caue.m: Vai querer, meu bem? / Uma água, por favor. / Com gás ou sem? / Sem. Valeu.
rua ana.f solange.f: Você ainda faz a linha da Penha? / Faço, mas mudei de horário. / Por isso que eu não te vi mais. / Tô de manhã agora.
rua ruben.m sunhee.f: A senhora recebeu os botões? / Recebi. Faltou uma caixa. / Eu mando amanhã sem falta. / Está bem. Amanhã.
rua nilton.m renata.f: Que horas é a passagem de som? / Às quatro. Não atrasa. / Quatro eu tô lá. / Eu te conheço, hein.
rua wesley.m geraldo.m: Tá rodando muito, seu Geraldo? / De manhã só. De noite não enxergo mais. / Tá certo. Tem que se cuidar. / É, uai. Fazer o quê.
rua tiao.m dirceu.m: Posso deixar a carroça aqui essa noite? / Pode. Encosta do lado do portão. / Obrigado, viu? / Tranquilo. Eu olho pra você.
comida jean.m yuli.f: Você já jantou? / Não, saí do trabalho agora. / Tem um lugar simples aqui perto. / Vamos. Estou com muita fome.
comida osvaldo.m zefa.f: A senhora sabe onde tem comida caseira? / Sei. Na rua de baixo, tem bandeirinha na porta. / É bom lá? / Sou eu que faço.
'''
# terceira leva (fila 6): mais gente, para a mesma conversa demorar a voltar
N2 = '''
rua ana.f cleide.f: Vendeu bem hoje? / De manhã sim, depois parou. / Aqui na loja também. / Sexta melhora.
rua edvan.m severino.m: A obra lá termina quando? / Falaram março. Eu acho que maio. / O pessoal do prédio tá reclamando do barulho. / Eu sei. Oito horas a gente para.
rua lourdes.f helena.f: Seu filho passou de ano? / Passou, mas ficou em matemática. / Precisando de aula, me fala. / Vou falar com ele, obrigada.
rua jussara.f yuli.f: Você tá estudando ainda? / Todo dia, depois do trabalho. / Quando é a prova? / Em março. Falta pouco.
rua mauricio.m iago.m: Tu é daqui mesmo? / Não, vim faz um ano. / E tá gostando? / Tô me acostumando.
rua zefa.f osvaldo.m: O senhor melhorou da perna? / Melhorei um pouco. / Tá tomando o remédio direito? / Tomando eu tô. Direito, não sei.
rua renata.f caue.m: Você consegue ajudar na montagem sábado? / Consigo. Que horas? / Sete da manhã. / Beleza, eu vou direto.
rua emeka.m ruben.m: Chegou o algodão que você pediu. / Quantos rolos? / Doze. Posso separar? / Separa, eu passo à tarde.
rua socorro.f wesley.m: Tu ainda faz entrega de noite? / Faço, até meia-noite. / Então me passa teu número. / Passo agora, anota aí.
rua dirceu.m tiao.m: Fez frio essa noite. / Fez. O pessoal da igreja trouxe cobertor. / Se precisar de café, eu tenho. / Aceito, sim. Obrigado.
rua clt.f jussara.f: Você sabe se o posto abre amanhã? / Abre, mas só até meio-dia. / Preciso levar o documento? / Leva, e a carteirinha também.
rua escritorio.m helena.f: A senhora viu o meu e-mail? / Vi. Está bom, só mude a última página. / Mudo hoje ainda. / Pode ser amanhã cedo.
rua quebrada.f ana.f: Tá precisando de gente na sua loja? / Acho que sim, pro fim de ano. / Posso levar o currículo? / Leva comigo, eu entrego pra ela.
rua mooca.m geraldo.m: Você ainda faz ponto na praça? / Faço, desde cedo. / Vou precisar de uma corrida na quinta. / Me liga na véspera.
rua augusta.m manu.f: Você que tava filmando ontem? / Era eu, sim. / Ficou bom? / Não vi ainda, tenho medo de ver.
ponto solange.f clt.m: Você tá esperando o de Santo Amaro? / Tô. A senhora sabe se vem? / Vem, mas desviou por causa da obra. / Então eu ando até o outro ponto.
ponto lourdes.f quebrada.m: Moço, me ajuda a ver o número daquele ali? / É o que vai pro Ipiranga. / Então não é o meu. / O próximo já aparece, tá ali atrás.
ponto caue.m augusta.f: Esse ônibus aceita levar o skate? / Aceita, se segurar na mão. / Valeu. / Só não fica na porta.
ponto wesley.m ana.f: Seu carro quebrou? / Tá na oficina até sexta. / E como faz pra trabalhar? / Hoje eu fui de ônibus mesmo.
ponto dona.f zefa.f: A senhora também vai pro Brás? / Vou, fazer compra. / Então a gente desce junto. / Que bom, eu não gosto de ir só.
ponto geraldo.m severino.m: Tem jeito de ir sem trocar de ônibus? / Desse ponto, não. / E do outro lado? / Do outro lado tem um direto.
ponto escritorio.f iago.m: Tá funcionando a internet aí? / Tá lenta. / A minha nem abre o mapa. / Usa a minha, eu ligo aqui.
sinal ana.f caue.m: Cuidado que ali vem virando. / Eu vi. / Eles não olham. / Não olham mesmo.
sinal osvaldo.m jussara.f: Moça, me dá o braço pra atravessar? / Claro. Vamos com calma. / O tempo aqui é curto. / Eu seguro o trânsito, fica tranquilo.
sinal wesley.m emeka.m: Esse cruzamento é complicado. / Todo dia tem batida aqui. / Ontem teve? / Teve, de moto.
sinal lourdes.f sunhee.f: Está muito pesada essa bolsa? / Um pouco. / Deixa eu levar uma. / Obrigada. Só até o outro lado.
camelo cleide.f escritorio.f: Vai levar o carregador? / Vou. Ele é rápido? / É desse mais grosso aqui. / Então quero esse.
camelo cleide.f jean.m: Capa de chuva, moço? / Quanto custa? / Dez. Serve por cima da mochila. / Perfeito, vou levar.
camelo cleide.f mauricio.m: Boa tarde, meu bem. Pilha, isqueiro? / Pilha pequena, tu tem? / Tenho, cartela com quatro. / Me dá duas.
camelo cleide.f zefa.f: Essa toalha é boa, minha senhora. / Solta tinta? / Solta não. A primeira vez lava separada. / Então me dê a azul.
museu geraldo.m ana.f: Moça, onde é que entra no museu? / Ali embaixo, perto da escada. / Precisa comprar antes? / Acho que dá pra comprar na hora.
museu socorro.f escritorio.m: Mano, tem lugar pra guardar mala lá? / No museu tem um guarda-volumes. / É pago? / Não que eu saiba.
museu severino.m clt.f: A senhora sabe se idoso paga? / Meia, eu acho. / Tá certo. Vou perguntar lá. / Leva a identidade.
comida ana.f caue.m: Tem lugar aberto a essa hora? / A lanchonete da esquina fica até tarde. / Tá cheia? / Agora não.
comida helena.f nilton.m: Você prefere sentar dentro ou fora? / Fora, se não chover. / Vai chover. / Então dentro.
comida edvan.m iago.m: Tu come baião? / Como, claro. / Tem um lugar aqui perto que faz direito. / Bora, tô sem almoço.
comida renata.f mauricio.m: Você come churrasco todo dia? / Todo dia não. Quase. / Hoje eu queria um peixe. / Pode ser, eu topo.
comida lourdes.f geraldo.m: Vamos tomar um café? / Vamos. Com pão de queijo. / Aqui não é igual ao de lá. / Não é, mas mata a vontade.
comida emeka.m yuli.f: Você já provou a comida da minha terra? / Ainda não. É muito apimentada? / Um pouco. Eu peço sem. / Pode pedir com, eu aguento.
comida solange.f edvan.m: Tem quanto tempo de almoço? / Quarenta minutos. / Dá pra ir no prato feito. / Dá, se não tiver fila.
'''
# um lado so, com pausa; entram nas situacoes telefone e vende dos jeitos que o jogo ja tem
T = '''
corre telefone mf: Tô com o pedido aqui na portaria... qual o bloco?... Tá, tô subindo.
corre telefone mf: Oi, é da entrega... o número não tá na fachada... é o prédio de vidro ou o do lado?... Achei.
corre telefone mf: Tô parado aqui embaixo faz dez minutos... não, não posso deixar sem o código... quatro números.
corre telefone mf: Saiu agora da cozinha... sei, sei que tá atrasado... em quinze minutos eu tô aí.
corre telefone mf: Mãe, tô trabalhando ainda... umas onze... deixa a chave no vizinho.
corre telefone mf: O pneu furou aqui na Paulista... dá pra passar pra outro?... Tá, eu aviso o cliente.
clt telefone mf: Tô no ponto... não veio ainda... se atrasar, bate o meu e eu explico.
clt telefone mf: Busca ele pra mim?... Às seis... fala que eu chego antes de dormir.
escritorio telefone mf: Me manda por escrito, por favor... não, hoje ainda... isso, com cópia pra ela.
quebrada telefone mf: Tô chegando, tô na avenida... pode descer... tô de blusa preta.
augusta telefone mf: Cheguei... tô do lado da banca... não, da outra... levanta a mão.
dona telefone f: Já tomei o remédio, sim... às oito... tomei, minha filha, tomei.
mooca telefone mf: Fala pra ele que o encanador vem amanhã... de manhã... alguém tem que tá em casa.
doutor telefone mf: Estou a caminho... sim, com os documentos... peça para aguardarem cinco minutos.
corre vende mf: Olha a água! Água gelada!
corre vende mf: Guarda-chuva, capa de chuva! Guarda-chuva!
corre vende mf: Carregador, cabo, fone! Pode chegar!
corre vende mf: Bom dia! Pode olhar à vontade.
corre vende mf: Tem de várias cores, moça. Pode pegar.
corre vende mf: Amendoim, bala, chiclete!
corre vende mf: Aceito cartão e Pix, viu?
corre vende mf: Película na hora! Dois minutinhos!
'''
TEM = {'quebrada': 'mf', 'raul': 'm', 'clt': 'mf', 'escritorio': 'mf', 'boteco': 'm', 'dona': 'f', 'augusta': 'mf', 'doutor': 'mf', 'corre': 'mf', 'mooca': 'mf'}


def monta():
    A = os.path.dirname(os.path.abspath(__file__)); G = json.load(open(os.path.join(A, 'falas-gente.json'), encoding='utf-8'))['jeitos']; R = []; k = 0
    for bloco, fila in ((C, 3), (N, 4), (N2, 6)):
        for l in bloco.strip().split('\n'):
            cab, txt = l.split(': ', 1); onde, a, b = cab.split(); fs = txt.split(' / ')

            q = [x.split('.') for x in (a, b)]
            for j, s in q: assert s in (TEM[j] if j in TEM else G[j]['sexo']), (j, s)
            assert len(fs) in (4, 3, 5, 6) and q[0] != q[1], l
            R.append({'id': f'conv_{k:02d}', 'onde': onde, 'a': q[0][0], 'b': q[1][0], 'sexos': [q[0][1], q[1][1]], 'falas': fs, 'fila': fila}); k += 1
    T1 = [dict(zip(('jeito', 'sit', 'sexos'), l.split(': ', 1)[0].split()), t=l.split(': ', 1)[1]) for l in T.strip().split('\n')]
    pos = {(q['jeito'], q['sit'], q['linhas'][0][1]): q['n'] for q in json.load(open(os.path.join(A, 'filas', '3-conversas.json'), encoding='utf-8')) if q['ev'] == 'solta'}
    for t in T1: t['k'] = pos[t['jeito'], t['sit'], t['t']]      # a posicao na lista do jogo foi fixada quando a fila 3 saiu
    return R, T1


if __name__ == '__main__':
    R, T1 = monta(); A = os.path.dirname(os.path.abspath(__file__)); print(len(R), 'conversas', collections.Counter(c['onde'] for c in R), collections.Counter(c['fila'] for c in R)); L = [f for c in R for f in c['falas']]
    print('letras das conversas', sum(map(len, L)), '| falas soltas', len(T1), sum(len(t['t']) * len(t['sexos']) for t in T1), 'letras'); print('repetidas', [f for f, n in collections.Counter(L).items() if n > 1])
    json.dump({'sobre': 'Conversas ouvidas de passagem, telefone e pregão (Diretor de Vozes). Textos nossos. Gerado por conversas.py.', 'conversas': R, 'soltas': T1}, open(os.path.join(A, 'conversas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
