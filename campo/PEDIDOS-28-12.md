# Pedidos do Victor, 28/12 à tarde

# 1. Fogo e fumaça: volumétricos, bonitos, com física
"melhore os efeitos de fogo fumaça etc, volumétrico, bonito e tals, físicas reais"
**Donos: Luz (imagem) e Dano (o que pega fogo e quando). Física dá vento e empurrão. Som acompanha.**

**Dois jeitos, conforme a distância**
| Onde | Como |
|---|---|
| até uns 15 m, o efeito principal (motor, carro em chamas, extintor) | volume de verdade: grade 3D assada do Blender, percorrida por raio a meia resolução, com ruído em movimento, sombra própria e luz do sol, do poste e do próprio fogo |
| mais longe, e tudo o que é pequeno (escapamento, vapor, poeira, pneu) | cartões com **luz de seis direções** (a fumaça simulada é fotografada com luz de cima, baixo, lados, frente e trás e o jogo mistura) e vetor de movimento entre quadros |

**Fonte:** simulação de gás no Blender (`bpy`, domínio GAS, já conferi que funciona aqui). Nossa, então sem licença de ninguém.
**Física que precisa aparecer:** ar quente sobe e puxa ar frio pela base; o vento do jogo entorta tudo junto, chuva inclusive; fumaça bate no teto do vão do MASP e escorre; carro passando arrasta e rasga; mais densa, mais escura e com menos luz por dentro; esfria e some, não apaga de uma vez.
**Cor pela temperatura**, não por gosto: quase branco no miolo, laranja, vermelho, depois fuligem. Óleo e pneu soltam fumaça preta; água do radiador, vapor branco que some em 2 m; mato e papel, cinza-azulada; motor queimando óleo, azulada.
**Em volta:** o fogo ilumina a rua e pisca, ondula o ar atrás, solta brasa que o vento leva, deixa fuligem, pintura empolada, plástico pingando e mancha no asfalto. Reflete no chão molhado. Chuva abaixa o fogo e levanta vapor.
**Carro em chamas, como é de verdade:** num ensaio do NIST o pico foi de 5 MW, uns 18 minutos depois de começar. Com isso a chama chega perto de 4 a 5 m (conta minha, fórmula de Heskestad); só o motor, uns 2 m. O fogo passa do motor para a cabine, e vidro quebrado acelera muito. No jogo o tempo encurta para 60 a 90 s, na mesma ordem: fumaça, chama na grade, capô, cabine, vidro estoura, pneu estoura, carcaça. **Explosão de filme, não:** bola de fogo do tanque só em tanque furado, rara e com aviso.
**Por onde o fogo sai (Victor, 28/12, 12h54, olhando a foto `v67-fogo.jpg`): a chama nunca atravessa a chapa.** Na foto ela nasce no meio do capô fechado, como se o aço não existisse. Está reprovado assim. Vale para a v67.
| Capô | Por onde sai | O que se vê |
|---|---|---|
| fechado e inteiro | primeiro a **grade**, por entre as barras; a **fresta de trás**, no pé do para-brisa; as **frestas dos lados**, entre capô e para-lama; a caixa de roda e por baixo do motor | línguas finas e baixas, de 5 a 40 cm, que aparecem e somem em pontos diferentes; clarão laranja atrás da grade e dentro do farol; fumaça sai antes, pelas mesmas frestas, espremida e rápida. O meio do capô não solta chama: a tinta escurece, empola e descasca a partir de cima do motor, e o ar treme em cima dele |
| amassado | as frestas que a batida abriu, mais largas de um lado | a língua é maior onde a fresta é maior: use a fresta medida na malha amassada |
| destravado ou meio aberto | a boca toda da frente e dos lados | chama lambe por baixo da chapa e dobra na beirada |
| aberto ou arrancado | o cofre inteiro | aí sim a chama alta, de até uns 2 m, nascendo **do motor**, não da altura do capô |
| abrir com fogo dentro | | entra ar: a chama cresce de repente por 1 a 2 s. Quem abre se queima e recua |

Motor atrás: mesma regra, na tampa traseira e nas grelhas dela. Cabine: sai por vidro quebrado ou fresta de porta, nunca pelo teto inteiro. Tanque: por baixo.
**Como fazer:** cada carro ganha uma lista de **bocas** (segmentos com posição, largura e direção para fora), tirada do contorno do capô, da grade e das caixas de roda; as bocas dividem a mesma potência do fogo, e a chapa entra como obstáculo no volume (a chama bate por baixo e corre para a borda). Bocas acompanham a deformação e o abrir do capô.
**Prova:** o mesmo carro com capô fechado, amassado, meio aberto e aberto, de frente, de lado e de cima, de dia e de noite.
**Mais dois defeitos na mesma foto:** uma bola de fogo solta no ar, separada da chama e cor de laranja chapado (chama não flutua sozinha: ou liga na base ou vira fumaça), e o clarão no asfalto igual em volta do carro todo (tem de vir da frente e de baixo do motor, com a sombra do próprio carro).
**Limite:** 2,5 ms na RTX 2060 com um carro em chamas perto e quatro fumaças médias. **Não pode** haver borda de cartão cortando no chão, repetição visível em 10 s nem estalo ao trocar de volume para cartão.

# 2. Chão que varia, cidade viva
"precisa variar mais texturas de chão, quero uma cidade que se sinta viva e real mesmo"
**Donos: Materiais (textura) e Obra (onde vai). Cidade diz o que é típico de cada rua. Sistemas põe a vida.**

**Regra:** nenhum trecho de 20 m com um chão só, e nada que se repita a olho nu olhando 50 m à frente.
| Chão | Variações pedidas |
|---|---|
| asfalto (6) | novo escuro, velho cinza com pedra à mostra, remendado, recapeado com emenda, trincado em jacaré, concreto de corredor de ônibus com junta |
| por cima do asfalto | remendo de concessionária, tampa de cinco tipos, sarjeta com terra e folha, óleo na vaga e no ponto, borracha na freada, faixa gasta e repintada torta, tachão, poça onde o chão afunda |
| calçada (10) | mosaico português (três desenhos), ladrilho paulista, cimento desempenado, bloco intertravado, placa de concreto, granito de prédio caro, caco de cerâmica vermelho, pedra miracema, piso tátil, cimento cru de obra |
| cada lote com a sua | em São Paulo a calçada muda na divisa do prédio: emenda, degrau e cor diferentes de propósito |
| estrago | raiz levantando placa, buraco com cavalete, placa solta que espirra água, chiclete, bituca, panfleto, cocô de pombo, mato na fresta, cimento respingado |
| outros | paralelepípedo, terra batida, grama pisada, piso de posto, de garagem, de feira |

**Mistura por mapa, não por peça:** cada rua tem um mapa de idade, umidade, sujeira e uso; a trilha de quem anda é mais limpa e lisa, o canto junto ao muro, mais sujo. Som do passo e do pneu e atrito seguem o tipo.
**Vida:** papel e folha que o vento move, pombo que voa, roupa em varal, cachorro, vapor de bueiro, ar-condicionado pingando, luz de janela acendendo, porta de loja abrindo e fechando na hora, camelô montando e desmontando, caminhão de lixo, gari, entrega, fila de ônibus, rádio saindo do bar.

# 3. Carro por dentro, vidro e motor
"melhorar os interiores dos carros, mão no volante, o jeito que se comporta, o dano de vidros também, e o dano no motor tem que ser mais gradual, dependendo do carro aguenta mais pancada"

**3a. Interior (Direção no modelo, Materiais nas texturas, Marca nos painéis)**
Cada época com o seu: popular dos anos 80, 2000, 2014 e atual. Painel com relevo e folga, saída de ar, botão que acende, rádio ou tela, tecido com trama e costura, volante gasto às 10h e 2h, alavanca, pedal, cinto com fivela, porta com maçaneta e manivela, para-sol, espelho que reflete. Uso de gente: terço, cheirinho, boleto no console, copo, areia no tapete, banco rasgado, conforme a idade.

**3b. Quem dirige (Animação, com Física)**
Mão **no aro**, dedo fechado na grossura certa, a até 1 cm. Volante gira com a roda: até 90 graus a mão acompanha; depois disso, troca de mão. Mão direita sai para a marcha na hora da troca, pé esquerdo na embreagem. Corpo com atraso: pende na curva, vai à frente na freada, afunda na arrancada, pula na lombada. Cabeça olha para onde vai e checa o espelho. Cada um dirige de um jeito: braço na janela, duas mãos, um dedo, curvado. Na batida, corpo no cinto, air bag se o carro tem, mão que larga o volante. Vale para o jogador e para todo motorista a menos de 12 m.

**3c. Vidro (Dano)**
Para-brisa **laminado**: trinca em estrela, depois teia, cede e fica pendurado, não some. Lateral e traseiro **temperados**: estouram em cubinho, com borda presa na canaleta e monte no banco e no chão. Tiro faz furo com anel branco no laminado e derruba o temperado. A trinca cresce com vibração. Trinca atrapalha a visão de dentro. Farol, lanterna e retrovisor com cacos próprios. Vento, chuva e som entram pelo buraco.

**3d. Motor gradual, e cada carro aguenta diferente (Dano na regra, Física no efeito, Som no sintoma)**
Nada de barra única. A pancada vale pela **energia que chega na peça**, conforme direção e lugar, e cada peça tem a sua vida:
| Peça | Leve | Médio | Grave |
|---|---|---|---|
| radiador | pinga | vapor, ponteiro subindo | ferve em 1 a 3 min, perde força, trava |
| óleo e cárter | mancha no chão | luz acesa, batida metálica | funde |
| correia e ventoinha | chiado | sem bateria e direção pesada | para |
| ignição e injeção | falha de vez em quando | engasga, perde um cilindro | não pega ou demora |
| escape | mais barulho | ronco e fumaça | arrasta com faísca |
| direção e suspensão | puxa de lado | roda torta, volante fora do centro | roda trava |
| câmbio | arranha | perde marcha | só uma marcha |

**Aguenta mais ou menos conforme o carro**, a partir do `carros.json`: massa, ano, estrutura, tamanho do motor e onde ele fica, altura, idade e estado. Quatro notas por carro: lataria, frente, mecânica, vidro. Guia: jipe e picape velha amassam pouco e a mecânica segue; popular de 90 amassa muito e o radiador vai cedo; sedã novo dobra a frente para salvar a cabine e enche de luz no painel; esportivo quebra fácil embaixo.
**Meta de equilíbrio:** batida a 30 km/h, segue com sintoma; 50, dirige mal por minutos; 80 de frente, popular acaba, jipe ainda anda. O jogador percebe **pelo som, pelo volante e pelo painel** antes de ver fumaça. O Marca mostra só a luz certa.

# Ordem
Agora: 3d, 3c e 3b, que mudam o que se joga. Junto: chão da Paulista e das duas quadras da Augusta. Depois: fumaça média, carro em chamas, interior por época.
