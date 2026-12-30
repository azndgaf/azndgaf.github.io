#!/usr/bin/env python3
"""Os dois na primeira volta jogavel (unreal/VOLTA-1.md): o que cada um resmunga sozinho. So texto: NAO cria PEDIDO, nao gasta credito.
Ele: seco, cansado, faz conta, a graca escapa. Ela: rapida, conversa com as coisas, da bronca em si mesma. Tudo e pensamento falado (pensa: true), menos a batida."""
import json, os
A = os.path.dirname(os.path.abspath(__file__))
ELE = '''
sai_chuva|flat, resigned|Tá. É só água.
sai_chuva|muttering, cold|Meia molhada. Pronto. Acabou o dia.
sai_chuva|dry|Se eu correr, molha igual.
sai_chuva|tired|A outra jaqueta tem capuz. A outra.
sai_chuva|short sigh|Parou uma hora e voltou só porque eu saí.
sai_chuva|quiet, practical|Celular no bolso de dentro. Vai.
sai_chuva|low, almost pleased|Pelo menos a rua fica vazia.
sai_chuva|muttering|Amanhã eu acordo gripado, quer ver?
abre_geladeira|low, relieved|Ô... friozinho bom.
abre_geladeira|dry|Água, água, suco. Tá.
abre_geladeira|tired|Esqueci o que eu vim pegar.
abre_geladeira|muttering, calculating|Tenho vinte. Dá pra uma e o busão.
abre_geladeira|half amused|Lá em casa isso aqui não gela nem gelo.
abre_geladeira|muttering|Emperrou. Não... era só puxar.
abre_geladeira|thoughtful|Ela gosta daquele de uva. Tem não.
abre_geladeira|quiet|Fecha logo, que o cara tá pagando a luz.
pega_fruta|approving, low|Pesada. Essa tá boa.
pega_fruta|dry|Laranja. Não tem erro.
pega_fruta|muttering, careful|Se eu tirar essa, cai tudo.
pega_fruta|soft, remembering|Minha vó batia assim no mamão. Nunca entendi.
pega_fruta|low|Duas. Uma pra ela.
pega_fruta|chuckling under breath|Tô com fome mesmo, hein.
pega_fruta|suspicious|Tá verde. Tá verde, mas vai.
pega_fruta|quiet|Come agora ou guarda? Guarda.
entra_carro|groaning, sitting down|Ai, minhas costas.
entra_carro|dry|Quem sentou aqui por último não tem perna.
entra_carro|quiet, focused|Cinto. Espelho. Bora.
entra_carro|muttering|Embaçou tudo. Não tô vendo nada.
entra_carro|low, to the car|Pega, vai. Não me deixa aqui.
entra_carro|satisfied, quiet|Aí. Pegou de primeira.
entra_carro|sniffing, puzzled|Que cheiro é esse? Pastel?
entra_carro|relieved exhale|Silêncio, finalmente.
ve_paulista|quiet, impressed despite himself|É... bonita, ela é.
ve_paulista|dry|Três ônibus e uma hora e meia pra ver isso.
ve_paulista|soft|De noite nem parece a mesma.
ve_paulista|muttering|Quanto será que é um aluguel aqui? Nem quero saber.
ve_paulista|low, remembering|Vim aqui moleque, no colo do meu pai. Acho que vim.
ve_paulista|calm|Um dia eu trago ela aqui com calma.
ve_paulista|half amused|Todo mundo com pressa. A essa hora, gente.
ve_paulista|quiet, wary|Muita luz. Todo mundo te vê aqui.
bate_carro|jolted, angry|Ah, não. Não, não, não.|f
bate_carro|stunned, low|Eu vi. Eu vi e não freei.|f
bate_carro|exhaling hard|Tá andando ainda? Tá. Então vai.|f
bate_carro|bitter|Isso aí é um mês de trabalho. Fácil.|f
bate_carro|through teeth|Caralho... devagar, porra. Devagar.|f
bate_carro|winded|Hff... bati o joelho.|f
bate_carro|flat, defeated|Lá se foi o farol.|f
bate_carro|tense, looking around|Alguém se machucou? Não? Beleza.|f
volta_casa|tired, warm|Chega por hoje. Casa.
volta_casa|soft|Vou entrar sem barulho, que ela já dormiu.
volta_casa|sighing|Só quero tirar esse tênis.
volta_casa|dry|Agora é achar onde parar.
volta_casa|quiet, thinking|Não falo nada pra ela hoje. Amanhã eu falo.
volta_casa|low, content|Deu tudo certo. Olha só.
volta_casa|muttering, hungry|Se tiver arroz eu já tô feliz.
volta_casa|tired, honest|Fui ali rapidinho. Três horas.
'''
ELA = '''
sai_chuva|gasp, laughing|Ui! Gelada, gelada, gelada!
sai_chuva|scolding herself|Eu olhei o guarda-chuva. Eu olhei e deixei ele lá!
sai_chuva|fast, excited|Vai, corre até ali. Agora. Agora!
sai_chuva|dramatic, joking|Acabei de lavar o cabelo. Hoje. Acabei.
sai_chuva|disgusted yelp|Entrou no meu ouvido! Que nojo!
sai_chuva|playful, face up|Tá bom, chove. Eu nem ligo mais.
sai_chuva|annoyed, muttering|Quem foi que falou que ia abrir o tempo?
sai_chuva|shivering, cheerful|Eu tô rindo de nervoso, só pra constar.
abre_geladeira|delighted|Ai, que delícia esse ar. Fico aqui.
abre_geladeira|singing under her breath|O que que tem, o que que tem...
abre_geladeira|negotiating with herself|Um suco. Só um. Tá, e uma água.
abre_geladeira|playful, to the fridge|Oi, geladeira. Tem coisa boa aí?
abre_geladeira|mock outrage|Quanto?! É suco ou é perfume?
abre_geladeira|homesick, soft|Minha mãe já tava gritando pra eu fechar essa porta.
abre_geladeira|teasing|Ele ia pegar água. Certeza.
abre_geladeira|quick, startled|Ai, a mão grudou! Não, não grudou.
pega_fruta|excited|Olha o tamanho dessa manga, gente.
pega_fruta|smelling, pleased|Hmm! Tem cheiro de verdade.
pega_fruta|whispering, panicking|Não cai. Não cai. Ufa.
pega_fruta|indecisive, fast|Essa. Não, essa. Não, a outra.
pega_fruta|mischievous|Ninguém tá olhando, mas eu vou pagar. Eu vou!
pega_fruta|affectionate, joking|Você vem comigo. Tá decidido.
pega_fruta|remembering, smiling|Eu subia no pé pra pegar isso. Rasguei cada bermuda.
pega_fruta|grimacing|Eca, tá mole atrás. Desculpa, amiga.
entra_carro|shivering, happy|Aquecedor, aquecedor, cadê o aquecedor?
entra_carro|annoyed, struggling|Quem regulou esse banco, um gigante?
entra_carro|playful, checking the mirror|Nossa, a minha cara. Tá. Vamos assim mesmo.
entra_carro|coaxing|Liga, meu amor. Liga pra mim. Isso!
entra_carro|scolding herself|O cinto, criatura. Põe o cinto.
entra_carro|curious|Ai, o que será que esse botão faz?
entra_carro|proud|Dezoito aulas e passei de primeira. Quase de primeira.
entra_carro|impatient|Fecha, porta. Bate direito. Obrigada!
ve_paulista|awed whisper|Nossa... olha isso.
ve_paulista|laughing, thrilled|Eu tô dirigindo na Paulista. Eu!
ve_paulista|soft, honest|Quando eu era pequena, pra mim São Paulo era só isso aqui.
ve_paulista|curious, fast|Quem será que mora lá em cima? Será que tá acordado?
ve_paulista|bossy, joking|Sai, ônibus. Deixa eu ver!
ve_paulista|wistful|Eu trabalhava ali perto e nunca olhei pra cima.
ve_paulista|playful|Aquele ali tá dançando sozinho. Tá certo ele.
ve_paulista|quiet, moved|Ai, eu vou chorar por causa de rua. Para.
bate_carro|yelp, angry|Ai! De onde saiu isso?!|f
bate_carro|panicked, fast|Meu Deus, meu Deus, tá, respira, desliga.|f
bate_carro|denial|Não foi nada. Foi um risquinho. Foi?|f
bate_carro|furious, defensive|A culpa não foi minha! ...Foi um pouco.|f
bate_carro|groaning|Ai, meu peito. Esse cinto aperta, viu.|f
bate_carro|wincing|Eu não vou olhar. Eu não vou olhar. Olhei.|f
bate_carro|shaken, small voice|Minha perna não para de tremer.|f
bate_carro|dreading|Ele vai ver na hora. Eu falo que já tava assim.|f
volta_casa|sighing, happy|Ai, banho. Banho, banho, banho.
volta_casa|soft, surprised|Já falo casa e penso lá. Olha só.
volta_casa|amused|Aposto que ele dormiu no sofá com a tevê ligada.
volta_casa|uneasy, light voice|Tomara que não tenha ninguém lá além dele.
volta_casa|proud|Fui, voltei e tô inteira. Quem diria.
volta_casa|craving|Macarrão com ovo. Ninguém me segura.
volta_casa|groaning, laughing|Meu pé tá chorando dentro desse sapato.
volta_casa|panicked, patting pockets|A chave. Cadê a chave? Ah. Tá na mão.
'''
SIT = {'sai_chuva': 5, 'abre_geladeira': 3, 'pega_fruta': 4, 'entra_carro': 6, 've_paulista': 7, 'bate_carro': 0, 'volta_casa': 12}      # passo da VOLTA-1; 0 = a qualquer hora
VOZ = {'ele': 'EeTjZnu1OfgjhGKT6ywY', 'ela': 'Elem61ktaoH7KEkgpgSF'}; velhas = {x['texto'] for x in json.load(open(os.path.join(A, 'falas.json'), encoding='utf-8'))}; Q = []
for q, b in (('ele', ELE), ('ela', ELA)):
    c = {}
    for l in b.strip().splitlines():
        s, tom, t, *f = l.split('|'); n = c[s] = c.get(s, 0) + 1
        Q.append({'arq': f'protagonista/{q}/{s}_{n}.opus', 'vozes': [VOZ[q]], 'linhas': [[0, f'[{tom}] {t}']], 'ev': 'protagonista', 'sit': s, 'passo': SIT[s], 'n': n, 'quem': q, 'texto': t, 'tom': tom, 'pensa': not f, 'ajuste': {'stability': .25 if s == 'bate_carro' else .35, 'similarity_boost': .75}})
    assert c == {s: 8 for s in SIT}, c
T = [x['texto'] for x in Q]; assert len(set(T)) == len(T) and not set(T) & velhas
json.dump(Q, open(os.path.join(A, 'volta1.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); L = sum(len(x['linhas'][0][1]) for x in Q); print(len(Q), 'falas', L, 'letras, custaria', round(L * .44))
