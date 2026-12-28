# Régua visual: geração atual, ou não entra
Victor, 28/12 04h24: "não quero ambiente malfeito 3D com cara de Play 2. Quero coisa LINDA mesmo, triple A dessa geração, gráficos PS5 ou melhor." "Quero tudo com gráficos tipo PlayStation 5 mesmo."

**Decisão da Direção: para de crescer, começa a brilhar.** Nenhuma rua nova é construída até o **trecho-vitrine** passar: a frente do MASP (nº 1480 a 1640, os dois lados, vão incluído) e a primeira quadra da Augusta. É o que ele vê ao entrar. Levantamento de dados pode seguir; construção, não.

## O que entrega a cara velha, visto hoje na v62 (sol, 16h, em frente ao MASP)
1. **Luz sem rebote.** O vão, a sombra e o lado escuro têm um cinza só. Falta a luz que bate no chão e sobe, e o vermelho da viga pintando o concreto ao lado.
2. **Vidro que não reflete.** A fachada inteira do MASP é uma parede preta com listras. Vidro é céu, prédio da frente e um pouco do que há dentro.
3. **Cor chapada.** O vermelho é um tom único, de plástico. Concreto pintado tem marca de forma, emenda, escorrido, desbotado no topo.
4. **Prédio de fundo é papel de parede.** Janela desenhada, sem recuo, sem sombra de peitoril, sem sacada de verdade.
5. **Quina viva.** Nada no mundo real tem aresta de zero milímetro. Sem chanfro, a borda não pega luz e tudo parece caixa.
6. **Contato que falta.** Poste, carro e gente parecem pousados na frente do chão: sombra de contato fraca.
7. **Rua vazia e limpa.** Faltam as mil coisas pequenas: tampa, emenda, chiclete, folha, papel, cabo, placa, lixeira cheia, bicicleta, banca.
8. **Calçada e asfalto sem segunda escala:** de perto a textura borra; de longe repete.
9. **Céu liso** e horizonte que termina de repente, sem ar entre um prédio e outro.

A quadra da Augusta resolve bem os itens 4, 7 e 8. **O método dela passa a ser o da cidade inteira**, começando por refazer a frente do MASP.

## Como chegar lá num navegador, numa RTX 2060
Não há traçado de raio em tempo real aqui. O que dá esse visual é **calcular a luz difícil antes** e gastar a placa só no que muda:
1. **Luz rebatida assada no Cycles** (temos o Blender na nuvem, e o GitHub Actions é de graça): mapa de luz e oclusão para o que não se move, e uma grade de sondas para carro e gente, em cinco horas do dia mais noite, misturadas pela hora. É o maior salto que existe para nós.
2. **Reflexo por lugar:** sondas de reflexo com correção de caixa a cada 15 a 20 m e no vão; reflexo de tela por cima no chão molhado, no vidro e na lataria.
3. **Oclusão e sombra de contato na tela** (GTAO e contato curto), em meia resolução.
4. **Vidro de verdade:** reflexo, sujeira, leve ondulação entre chapas, interior com profundidade atrás.
5. **Material em três camadas:** base, desgaste por máscara (borda, escorrido, poeira por cima) e detalhe fino que só aparece perto. Texel de 5 mm a 2 m do chão, no que se toca.
6. **Chanfro em tudo:** 3 a 15 mm em geometria perto, na normal em longe.
7. **Decalques** em quantidade, sorteados com causa.
8. **Ar:** névoa por altura e distância com a cor da hora, feixe só onde há poeira ou chuva.
9. **Cor:** trocar o ACES do `main.js`, que queima o vermelho do MASP, por AgX ou curva própria da Luz.
10. **Texturas em KTX2**, para caber quatro vezes mais detalhe na mesma memória.

## Prova: comparar com a verdade
Para cada uma das **oito câmeras fixas** do trecho-vitrine (quatro no MASP, quatro na Augusta), renderize **a nossa mesma cena** no Cycles, traçando raio, com 512 amostras. Essa é a imagem-alvo. Ponha o quadro do jogo ao lado, mesma câmera, mesma hora.
**Passa quando** alguém que não sabe qual é qual erra ou hesita, e a diferença média de cor fica abaixo de 6% fora do que se move. Sol, fim de tarde, noite seca e noite com chuva: 32 pares, publicados em `campo/luz/prova/`.
Meta de velocidade: 60 quadros a 3440 x 1178 na RTX 2060, com gente e carro.

## Quem faz, hoje à noite
| Quem | O quê |
|---|---|
| **Luz** | dona da prova: as oito câmeras, os alvos no Cycles, o assado da luz rebatida, sondas, curva de cor |
| **Obra** | refaz a frente do MASP e o vão com o método da Augusta: volume, recuo, chanfro, vidro, laje, calçada; depois os quatro prédios de fundo que aparecem na primeira imagem |
| **Materiais** | os materiais do trecho: concreto pintado de vermelho, concreto aparente, vidro grande, pedra da calçada, asfalto gasto. Depois os letreiros |
| **Dev** | encaixa: mapa de luz, sondas, oclusão, contato, reflexo de tela, KTX2, curva de cor |
| **Cidade** | medidas do MASP e do entorno em dado aberto e foto de licença livre |
| **Direção** | compara, reprova com o motivo, mede no PC do Victor |

Regra final: **se a peça não aguenta uma foto a 50 cm e outra a 5 m, ela não sobe.** Menos coisa, linda.
