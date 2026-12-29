#!/usr/bin/env python3
"""Fila 10: os dois protagonistas, falas da demo da Unreal, dirigidas uma a uma (Direcao, 29/12). Victor aprovou de ouvido as vozes atuais com emocao em 29/12, 1h17.
Regras: cada um tem o SEU texto, ninguem repete o outro. Ele: seco, fala pouco, o humor escapa. Ela: rapida, afiada, cobre medo com ironia. Nada de insulto por cor, origem, sexo, corpo, religiao, deficiencia ou condicao social. Textos originais."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
ELE = '''
chuva|muttering, cold|Hoje vai lavar até a alma, viu.|p
chuva|sighing, amused|Tênis novo... tinha que ser hoje.|p
noite|quiet, content|Augusta de madrugada. Ninguém dorme nessa porra.|p
loja_entra|friendly, relaxed|Opa. Boa noite, chefe.
compra|casual, warm|Só isso aqui. Valeu, hein. Bom trampo aí.
sem_dinheiro|embarrassed, chuckling|Putz... faltou. Deixa a laranja, vai. Fica pra próxima.
porta_fechada|flat, tired|Fechado. Claro que tá fechado.|p
vidro_mao|sharp pain, through teeth|Ssss... ai, caralho! Minha mão.
vidro_quebrou|whispering, tense|Agora todo mundo ouviu. Vai, vai.|p
vidro_piso|whispering, wincing|Devagar... tem vidro em tudo.|p
caco_pega|low, out of breath|Serve isso aqui mesmo.
caco_corta|hissing in pain|Tá me cortando também... merda.
caco_larga|gasping, pained|Não dá... não dá mais pra segurar.
sangra|shaky, trying to stay calm|Tá saindo muito. Aperta. Aperta aí.|p
tontura|weak, slurring, frightened|Tá tudo rodando... não dorme, não dorme.|p
uma_mao|gritted teeth, focused|Uma mão só. Vai ter que dar.|p
curativo|exhaling, relieved|Isso. Respira. Já tomei pior.|p
carro_abre|whispering, focused|Abre, vai... bonitinha. Abre.|p
carro_toma|commanding, sharp|Desce do carro. Agora. Deixa a chave.
carro_toma|cold, controlled|Ninguém precisa se machucar. Só desce.
carro_crianca|startled, softening|Opa... tem criança aí. Não, não. Pode ir. Vai com Deus.
carro_gosta|impressed, half laughing|Olha o ronco disso, mano.|p
carro_bate|jolted, groaning|Uh! Ai, meu pescoço...
carro_bate|angry, frustrated|Porra, eu acabei de pegar!
quase_atropela|shouting, startled|Ô! Tá cego, irmão?!
bike_corrente|dry, amused|Corrente dupla. Esse aí mora em São Paulo faz tempo.|p
bike_pega|half laughing, guilty|Desculpa aí, parceiro. Te devolvo. Mentira.
corre|panting hard|Vai... vai... só mais uma quadra...
corre_fim|exhausted, wheezing|Preciso... parar de... comer dogão.
cai|winded, grunting|Hnf! Caí feio... caí feio.
levanta|groaning, stubborn|Tá inteiro. Tá inteiro. Levanta.|p
policia_ve|whispering, alarmed|Viatura. Anda normal. Não olha.|p
policia_foge|shouting, breathless|Não fui eu! Não fui eu, porra!
policia_escapa|breathing hard, relieved laugh|Foi. Passou... nossa, passou.|p
policia_rende|scared, voice cracking|Calma! Calma. Tô com a mão pra cima, ó.
conversa|warm, easygoing|E aí, meu. Tudo em paz?
conversa|curious, friendly|Cê é daqui? Cara, essa rua mudou, né.
conversa|amused, conspiratorial|Cê viu o cara do gato? Colou cartaz até no poste.
conversa_ouve|softly, listening|Hum. É foda. Imagino.
apazigua|calm, hands open|Ei, ei. Tá tudo certo. Ninguém quer briga aqui.
desculpa|sincere, awkward|Foi mal. De verdade. Não te vi.
desculpa|ashamed, quiet|Eu passei do ponto. Desculpa, tá?
despede|warm, casual|Falou. Se cuida nessa chuva, hein.
insulta|annoyed, mocking|Vai encher o saco de outro, vai, ô mala.
insulta|loud, fed up|Cê acordou só pra me irritar, foi, seu animal?
provocado|low, warning|Fala de novo. Mais perto.
briga|snarling, breathless|Vem! Vem então!
briga_ganha|panting, cold|Fica no chão. É melhor pra você.
ameaca|very low, dead calm|Eu não vou repetir.
socorre|urgent, worried|Ei! Ei, fica comigo. Olha pra mim. Já tão vindo.
socorre_fone|urgent, stammering|Manda alguém na Augusta. Rápido, ele... ele não tá bem.
medo|barely audible, trembling|Tem gente aqui dentro.|p
arrepende|broken, quiet|O que que eu fiz... o que que eu fiz, meu Deus.|p
orelhao|surprised laugh|Isso aqui ainda funciona?|p
orelhao_cartao|laughing under breath|Olha essa letra... "carinho sem pressa". Tá bom, viu.|p
liga_ela|tender, tired|Oi, vida... não, tá tudo bem. Já tô indo. Não me espera acordada.
liga_ela|hiding something, uneasy|Tô só com o Kauan. Não, é rapidinho. Confia.
sozinho|bitter, soft|Só até juntar um dinheiro. Só até lá.|p
'''
ELA = '''
chuva|laughing, shivering|Ai, que gelo! Minha franja já era.|p
chuva|soft, nostalgic|Chuva em Diadema tinha outro cheiro.|p
noite|quiet wonder|Olha isso. Tudo aceso. E ninguém sabe meu nome.|p
loja_entra|bright, tired|Oi, moço! Ainda tá aberto, né?
compra|playful, haggling|Faz um descontinho, vai. Essa manga já viveu muito.
sem_dinheiro|embarrassed, quick|Ai... deu ruim. Tira o suco. Não, tira a maçã também.
porta_fechada|annoyed, rattling|Ah, não. Abre, vai... droga.|p
vidro_mao|cry of pain, then hissing|Aai! Ai, ai, ai... burra, burra, burra.
vidro_quebrou|breathless, half laughing in panic|Meu Deus, que barulho! Entra, entra!|p
vidro_piso|whispering, very careful|Pisa leve... pisa leve.|p
caco_pega|trembling, fierce|Chega perto pra você ver.
caco_corta|crying out, stubborn|Ai! Não solta. Não solta.|p
caco_larga|sobbing breath|Minha mão... não fecha mais...
sangra|panicking, whispering|É muito sangue. É muito sangue. Pensa. Pensa.|p
tontura|faint, slow|Fica acordada... fala alguma coisa... fala.|p
uma_mao|shaky, determined|Eu consigo com essa. Eu consigo.|p
curativo|teary, small laugh|Pronto. Ó... ficou horrível. Mas parou.|p
carro_abre|whispering, impatient|Vai, vai, vai... por favor, vai.|p
carro_toma|yelling, urgent|Sai do carro! Sai, sai, sai! Deixa a chave!
carro_toma|cold, firm|Desce devagar. Isso. Agora anda.
carro_crianca|shocked, gentle|Ai, não... tem um bebê. Vai. Vai embora, moça. Desculpa.
carro_gosta|delighted|Ai, banco de couro! Eu mereço, vai.|p
carro_bate|scream, then dazed|Aah! Tá... tá todo mundo vivo?
carro_bate|furious|Eu buzinei! Eu buzinei, seu louco!
quase_atropela|screaming, furious|Olha por onde anda! Quer me matar?!
bike_corrente|disappointed, teasing|Nossa, tá presa até no pensamento.|p
bike_pega|giggling, nervous|Faz dez anos que eu não ando nisso. Segura!
corre|running, terrified breaths|Não para... não para... não para...|p
corre_fim|gasping, laughing|Espera... espera... eu vou morrer aqui.
cai|yelp, winded|Ai! Meu joelho...
levanta|gritted, angry at herself|Levanta, menina. Você já levantou de coisa pior.|p
policia_ve|whispering fast, tense|Polícia. Sorri. Continua andando.|p
policia_foge|shouting, breathless|Eu não fiz nada! Me deixa em paz!
policia_escapa|laughing in relief, shaking|Não acredito... não acredito que deu certo.|p
policia_rende|terrified, pleading|Tá bom! Tá bom! Não atira, pelo amor de Deus!
conversa|cheerful, curious|Oi! Desculpa, cê sabe que horas passa o ônibus?
conversa|warm, joking|Adorei seu casaco. É sério! Onde cê achou?
conversa|gossiping, amused|Diz que o gato do cartaz chama Pastel. Pastel, gente!
conversa_ouve|gentle, understanding|Ah... eu sei como é. Sei mesmo.
apazigua|soothing, slow|Calma. Respira. Olha pra mim. Tá tudo bem.
desculpa|sincere, hurried|Ai, desculpa! Machucou? Deixa eu ver.
desculpa|guilty, soft|Eu não devia ter falado assim. Desculpa.
despede|warm, smiling|Tchau! Vai pela luz, tá? Vai com cuidado.
insulta|sarcastic, sweet|Nossa, que simpatia. Fez curso ou nasceu assim?
insulta|exploding, fed up|Ah, vai catar coquinho, seu folgado! Vai!
provocado|quiet, dangerous|Ninguém fala assim comigo. Não mais.
briga|screaming, fierce|Encosta em mim de novo! Encosta!
briga_ganha|panting, voice shaking|Acabou. Acabou... fica aí.
ameaca|whisper, ice cold|Eu cresci com um cara pior que você. Pensa bem.
socorre|frantic, caring|Moço! Moço, me ouve! Aperta minha mão. Isso.
socorre_fone|crying, urgent|Por favor, manda uma ambulância! Rua Augusta! Anda!
medo|barely breathing, whisper|Não respira. Não respira.|p
arrepende|crying quietly|Eu virei isso? Foi pra isso que eu saí de casa?|p
orelhao|amused, tender|Minha mãe me ligava de um desses.|p
orelhao_cartao|bursting into laughter|"Atendo em domicílio e em duas línguas". Que currículo!|p
liga_ele|tender, worried|Oi... cê jantou? Tá, volta logo. A casa fica grande sem você.
liga_ele|suspicious, hurt|Que barulho é esse? Você tá com o Kauan, né. Me fala.
sozinho|firm, holding back tears|Eu não volto pra lá. Nunca mais.|p
'''
VOZ = {'ele': 'EeTjZnu1OfgjhGKT6ywY', 'ela': 'Elem61ktaoH7KEkgpgSF'}
CALMO = {'loja_entra', 'compra', 'conversa', 'conversa_ouve', 'despede', 'noite', 'chuva', 'orelhao'}
fila = []
for q, bloco in (('ele', ELE), ('ela', ELA)):
    conta = {}
    for l in bloco.strip().splitlines():
        sit, tom, tx, *p = l.split('|'); n = conta[sit] = conta.get(sit, 0) + 1
        fila.append({'arq': f'protagonista/{q}/{sit}_{n}.opus', 'vozes': [VOZ[q]], 'linhas': [[0, f'[{tom}] {tx}']], 'ev': 'protagonista', 'sit': sit, 'n': n, 'quem': q, 'texto': tx, 'tom': tom, 'pensa': bool(p), 'ajuste': {'stability': .35 if sit in CALMO else .25, 'similarity_boost': .75}})
letras = sum(len(t['linhas'][0][1]) for t in fila)
assert len({t['texto'] for t in fila}) == len(fila) and len({t['arq'] for t in fila}) == len(fila)
json.dump(fila, open(os.path.join(AQUI, 'filas/10-protagonistas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
teto = int(letras * .5) + 60
json.dump({'rodada': 20, 'modo': 'grava', 'fila': 'filas/10-protagonistas.json', 'confirmar': 'sim', 'teto': teto, 'reserva': 5500, 'juntos': 3, 'liberadas': list(VOZ.values()), 'autorizado': 'Victor, 29/12/2026 1h17, aprovou de ouvido as duas vozes atuais com emoção; só para os dois protagonistas'}, open(os.path.join(AQUI, 'filas/PEDIDO-10.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(fila), 'falas', letras, 'letras, custo provavel', int(letras * .39), 'teto', teto, {q: sum(t['quem'] == q for t in fila) for q in VOZ})
