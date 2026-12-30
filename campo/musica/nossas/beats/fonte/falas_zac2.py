from kokoro_onnx import Kokoro; import soundfile as sf, os, json
k=Kokoro('k.onnx','voices.bin'); os.makedirs('zac',exist_ok=True)
N='pm_santa';P='pm_alex';D='pf_dora'
H=[ # Nildo, em cima da introducao. {m} e o nome da musica
'Aqui é o Nildo, do Guincho Nildo. Agora vem {m}. Se bater, já sabe o número.',
'{m}. Essa eu coloco no caminhão quando a corrente tá pesada.',
'Vem aí {m}. Reduz na lombada, que a sua suspensão não é minha amiga. Ela é minha cliente.',
'Tem gente que coleciona selo. Eu coleciono retrovisor. {m}.',
'{m}, no volume que faz a placa tremer. A placa que sobrou, né.',
'Minha mulher diz que eu torço contra. Eu não torço. Eu só abasteço antes. {m}.',
'Um abraço pro moço do carro rebaixado, que parou no quebra-mola e virou quebra-mola. {m} pra ele.',
'Eu dirijo há trinta anos e nunca passei de sessenta. Também nunca cheguei atrasado. {m}.',
'Pra quem perguntou: sim, eu durmo no caminhão. Não, não é pra ouvir melhor a freada. {m}.',
'Agora {m}. Dizem que dá vontade de correr. A mim dá vontade de preencher recibo.',
'Hoje reboquei o mesmo carro duas vezes. Na segunda ele já entrou sozinho. {m}.',
'{m}. Dedicada ao meu melhor cliente. Ele prefere não ser identificado. A placa dele também.',
'Alô, Juninho. O pessoal da oficina mandou dizer que cadeira cativa não existe. {m}.',
'Quer saber se o motor tá bom? Escuta. Quer saber se tá ruim? Me escuta. {m}.',
'Essa é {m}. Fecha o vidro, que ninguém no ponto de ônibus pediu.',
'{m}. Lembrando: seta é aquela alavanca do lado esquerdo. Muita gente nunca viu a dela mexer.']
S=[ # saida, em cima da cauda
'Era {m}. Alguém se machucou? Só o para-choque? Então tá ótimo.',
'{m}. Escutei uma freada no fundo, ou foi impressão minha?',
'Acabou {m}. Pode tirar o pé.',
'{m}, na Zero a Cem. O meu telefone já tocou duas vezes.',
'Essa foi {m}. Obrigado, e desculpa qualquer coisa que tenha caído do porta-malas.',
'{m}. Eu chorei um pouquinho. Era o sereno.',
'Foi {m}. Quem tá parado no acostamento, acena.',
'{m}. Boa, né? Boa pra guincho.']
V=['Zero a Cem. O freio é opinião.','Zero a Cem. Se você tá ouvindo a música, o motor tá baixo.','Zero a Cem. A única rádio com perda total.','Zero a Cem. Quem chega primeiro, espera o guincho.','Zero a Cem. Direto do pátio.','Zero a Cem. Aqui, até o silêncio canta pneu.','Zero a Cem. Você acelera, a gente aumenta.','Zero a Cem. Sem airbag.']
B=['Já voltamos. Põe no ponto morto.','Comercial. Aproveita e troca o óleo.','Intervalo. O radar também descansa. Mentira.','Uns segundinhos. Não atende o celular.']
R=['Voltamos. O sinal abriu faz tempo.','De volta. Ainda tem quatro rodas aí?','Voltamos. Pode soltar o freio de mão.','De volta. Quem buzinou, ganhou.']
A=[(P,1.18,'Som do Toninho! Doze alto-falantes, quatro módulos, e um cachorro que não dorme desde março! Som do Toninho! O vizinho vai te procurar! E vai te achar, porque dá pra ouvir de longe!'),
(D,.95,'Seguradora Fé. Nós confiamos em você. Por isso não lemos nada, não perguntamos nada, e não pagamos nada. Seguradora Fé. Vai com ela.'),
(P,1.15,'Lava-Rápido Já Tá Bom! Lavou, enxaguou, já tá bom! Quer cera? Já tá bom! Ficou sabão no vidro? Já tá bom! Lava-Rápido Já Tá Bom!'),
(D,.95,'Funilaria Santa Rita. Amassou na frente? A gente desamassa. Amassou atrás? A gente desamassa. Amassou o relacionamento porque o carro era dela? Aí é com você.'),
(P,1.12,'Vende-se. Hatch, dois mil e oito, único dono, nunca bateu. De frente. Tratar com Sidney. Se atender a esposa, é engano.'),
(D,.92,'Aplicativo Por Onde. Em duzentos metros, vire à direita. Vire à direita. Você não virou à direita. Recalculando a nossa amizade. Por Onde. A gente avisou.'),
(P,1.15,'Energético Olho Aberto! Mais cafeína, mais açúcar, mais arrependimento! Olho Aberto! Se você piscou, compra outro!'),
(D,.95,'Hotel Repouso da Rodovia. Quartos com vista para o seu carro quebrado. Café da manhã, toalha, e o telefone do Nildo na cabeceira. Hotel Repouso.')]
J=['Boletim Zero a Cem. Motorista é multado por excesso de velocidade dentro do estacionamento do shopping. Ele alegou que tinha visto uma vaga.',
'Boletim Zero a Cem. Roubaram as quatro rodas de um carro no Tatuapé, e deixaram um bilhete: o step tá murcho, cuidado.',
'Boletim Zero a Cem. Prefeitura inaugura lombada em cima de lombada. Moradores já chamam de morro.',
'Boletim Zero a Cem. Encontro de carro rebaixado termina mais cedo. Ninguém conseguiu sair do posto.',
'Boletim Zero a Cem. Homem leva o carro pra consertar um barulho. O mecânico achou o barulho: era o homem.',
'Boletim Zero a Cem. Buraco da Radial faz aniversário de seis anos. Vai ter bolo. Dentro do buraco.']
C=[ # telefone: (fala do ouvinte, Nildo)...
[('a','Guincho Nildo, rádio Zero a Cem, fala.'),('o','Nildo, qual o melhor carro pra correr?'),('n','O dos outros.'),('o','Tô falando sério.'),('n','Eu também. Vai devagar, meu filho.')],
[('a','Zero a Cem, Nildo falando.'),('o','Oi, eu queria pedir uma música.'),('n','Pede.'),('o','É aquela que faz tum, tum, tum.'),('n','Minha senhora, são todas.')],
[('a','Guincho Nildo.'),('o','Pai? Peguei o seu caminhão emprestado.'),('n','Pra quê?'),('o','Pra buscar o meu carro.'),('n','E o que aconteceu com o seu carro?'),('o','Foi rebocado.')]]
M=dict(retrovisor='Retrovisor Quebrado',giro='Giro Falso',cinzeiro='Cinzeiro Cheio',pisca='Pisca-alerta',posto='Posto Vinte e Quatro Horas',radar='Radar Apagado',ponto_morto='Ponto Morto',farol_baixo='Farol Baixo',viaduto='Viaduto',placa_fria='Placa Fria',acostamento='Acostamento',vidro_fume='Vidro Fumê',marcha_lenta='Marcha Lenta',embreagem='Embreagem Queimada',ladeira='Ladeira de Ré',oleo='Óleo na Pista',cambio_seco='Câmbio Seco',quebra_mola='Quebra-mola',retorno='Retorno a dois quilômetros',ultima_saida='Última Saída',fita_94='Fita Noventa e Quatro',marginal='Marginal, quatro da manhã',boca='Boca de Lobo',contramao='Contramão')
if __name__=='__main__':
    def g(n,v,s,t):
        p=f'zac/{n}.wav'
        if not os.path.exists(p): a,r=k.create(t,voice=v,speed=s,lang='pt-br'); sf.write(p,a,r)
    for i,t in enumerate(V): g(f'v{i}',P,.95,t)
    for i,t in enumerate(B): g(f'b{i}',P,.95,t)
    for i,t in enumerate(R): g(f'r{i}',P,.95,t)
    for i,(v,s,t) in enumerate(A): g(f'a{i}',v,s,t)
    for i,t in enumerate(J): g(f'j{i}',D,1.12,t)
    for i,c in enumerate(C):
        for q,(w,t) in enumerate(c): g(f'c{i}_{q}_{"o" if w=="o" else "n"}',D if w=='o' else N,1.08,t)
    ms=list(M)
    for i,m in enumerate(ms): g(f'h_{m}',N,1.08,H[i%len(H)].format(m=M[m])); g(f's_{m}',N,1.08,S[(i*3+1)%len(S)].format(m=M[m]))
    print(len(os.listdir('zac')),'falas')
