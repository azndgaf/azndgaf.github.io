# Mão, cabeça e contato: hiper-realista

Pedido do Victor (28/12, 14h42): "o animador precisa trabalhar muito as mãos dos bonecos, como ele segura as coisas, cabeça do personagem na hora de bater no volante, como ele puxa, como ele abre e fecha porta, TUDO. A mão está bugada, quero hiper-realista."

**Dono: Animação.** Gente entrega a mão nova (malha, unha, prega). Física dá força, batida e pescoço. Direção marca nos carros onde se pega. Som toca cada contato.
**Passa na frente dos clipes novos de parkour.**

## 1. A regra
**A mão toca o objeto de verdade ou não toca.** Nada de mão aberta encostada por fora, dedo que atravessa, polegar em pé, objeto que gruda no ar ou porta que se mexe sozinha.

| Fase | O que se vê |
|---|---|
| olha | o olho chega 0,2 a 0,4 s antes da mão, a cabeça vem depois |
| vai | a mão sai em curva, acelera e freia; abre um pouco mais que o objeto, no máximo na metade do caminho |
| encosta | primeiro a polpa do dedo, depois a palma; pele amassa, o punho cede uns graus |
| fecha | cada dedo para **quando encosta**, um depois do outro, do indicador ao mínimo; o polegar fecha por último, do lado oposto |
| faz força | aparece no corpo antes do objeto andar: ombro desce, tronco inclina, pé apoia. Pesado demora |
| solta | os dedos abrem pela ponta, a mão sai pela curva, nunca para trás em linha reta |

## 2. Como fazer os dedos
- **Fechar por contato:** cada falange é uma cápsula; o dedo dobra até a cápsula encostar na forma do objeto (cilindro, caixa, chapa, malha simples). Junta com limite humano: a base dobra até 90°, a do meio até 100°, a ponta até 70°, e a ponta acompanha uns dois terços da do meio.
- **Palma primeiro:** braço e punho levam a palma ao ponto e ao ângulo certos; só depois os dedos fecham. Punho nunca passa de 70° para frente ou para trás nem de 30° para os lados. Passou, o cotovelo e o ombro é que se mexem.
- **Seis pegas, escolhidas pelo objeto:** cilindro grosso (volante, garrafa), cilindro fino (freio de mão, corrimão), gancho (maçaneta, alça de sacola), pinça (chave, moeda, cigarro, cartão), palma aberta (empurrar porta, apoiar no muro) e pinça larga (celular, copo, nota).
- **Nunca parada:** aperto que varia, dedo que ajeita, tremor de 1 a 2 mm quando faz força.

## 3. O que fazer, em ordem
| # | Cena | Como tem de ficar |
|---|---|---|
| 1 | **volante** | palma no aro, quatro dedos por trás, polegar deitado por cima ou enganchado. Aro de 0,187 m de raio e tubo de 15,5 mm. Nove e quinze; na manobra, uma mão empurra e a outra cruza e pega; na reta, uma mão só no alto ou embaixo |
| 2 | **porta do carro por fora** | dedos entram por trás da maçaneta, palma para cima ou para dentro conforme o tipo, o trinco cede 2 a 3 cm **antes** de a porta andar; puxa com o corpo, solta a maçaneta e troca para a borda da porta |
| 3 | **entrar e fechar** | uma mão na borda ou no teto, bacia primeiro, perna depois; pega no puxador de dentro, puxa com o braço e o tronco, a porta acelera e bate; o corpo sente a batida |
| 4 | **sair** | mão no trinco de dentro, empurra com o antebraço, apoia no banco; do lado de fora fecha com a palma aberta ou de costas, sem olhar |
| 5 | **puxar alguém do carro** | agarra roupa no ombro e no antebraço, não o ar; pés afastados, peso para trás; o outro segura o volante e os dedos dele soltam um por um |
| 6 | **batida** | seção 4 |
| 7 | marcha, freio de mão, chave, seta, rádio, cinto | palma sobre a bola; polegar no botão do freio; pinça na chave e gira o punho; cinto puxado com a mão de fora, atravessa e a fivela entra com o polegar |
| 8 | arma, celular, sacola, copo, dinheiro, porta de loja e de casa | indicador fora do gatilho até mirar; nota contada com o polegar; porta com maçaneta de alavanca e de bola |
| 9 | muro, no parkour | polpa dos quatro dedos na quina, dedo branco de força, polegar solto |

## 4. Cabeça na batida
O corpo segue reto e o carro para. Por ordem, em 0,15 s: bacia presa no banco, cinto segura o peito, **cabeça continua, o pescoço dobra e o queixo vem ao peito**, volta e bate no encosto.
| Batida (queda de velocidade) | Com cinto | Sem cinto |
|---|---|---|
| até 15 km/h | cabeça balança, mãos ficam no aro | braço estica, peito encosta |
| 15 a 35 | queixo no peito, mãos escorregam no aro | testa ou rosto no aro, com a cabeça virada um pouco para um lado, nunca de frente perfeito |
| acima de 35 | air bag nos carros que têm; nos antigos, rosto roça no aro | peito no volante, cabeça no vidro, vidro com marca de teia |
Depois: 1 a 4 s tonto, mão no rosto onde bateu, olha para a mão, sacode a cabeça, só então volta a dirigir. O machucado aparece **onde tocou**. De lado, a cabeça vai para o vidro da porta. Criança nunca entra nesta conta.
**Dono da conta: Física** (pescoço como mola com freio, força que entra por contato). **Dono da pose: Animação.**

## 5. Números para passar
| Critério | Meta |
|---|---|
| polpa do dedo até a superfície, pego | até 3 mm de folga, até 2 mm para dentro |
| mão que escorrega no objeto sem querer | menos de 5 mm |
| porta que se move antes da mão puxar | nunca |
| junta fora do limite humano | nunca |
| custo | 0,1 ms por corpo com dedo; só até 6 m da câmera, e sempre no jogador |

**Prova:** página `campo/anima/maos.html`, com cada cena da lista, câmera de perto na mão, câmera lenta, ele e ela, nos catorze carros. Fotos de perto antes e depois. Referência: vídeo livre de gente fazendo a mesma coisa, só para olhar. Nada copiado de outro jogo.
