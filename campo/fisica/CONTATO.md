# Nada atravessa nada

Pedido do Victor (28/12, 15h37): "precisa refinar bastante a colisão de objetos pra nada ficar atravessando, as mãos segurarem as coisas corretamente, quero coisa linda, TRIPLE S mesmo."

**Dono: Física** (regra, formas e medida). **Animação** é dona da mão e do corpo que encosta (`campo/anima/MAOS.md`). Cada equipe entrega a forma de colisão do que cria. **Direção** reprova por foto.

## 1. O que já sei que atravessa hoje
| Caso | De onde sei | Dono |
|---|---|---|
| boneco caído atravessa outro boneco | LEIA da Física: "boneco não bate em boneco" | Física |
| boneco caído não bate em objeto solto | LEIA da Física | Física |
| corpo na parede: barriga, ponta de dedo e bico do tênis, 2 a 6 cm | mural da Animação, parkour | Animação |
| dedo corta o aro na troca de mão, até 15 mm | mural da Animação | Animação |
| jogador é empurrado para fora **depois** de entrar: `P.x += vel.x*dt; collide(P)` em `main.js`, sem passo intermediário | código da v67 | Física, Dev encaixa |
| pé dentro do degrau, da guia e da ladeira; pessoa sentada dentro do banco | conferir | Animação |
| sacola, mochila, cabelo, guarda-chuva e arma longa dentro do corpo, do carro ou da parede | conferir | Animação e Gente |
| porta de carro aberta que entra em poste, parede, pessoa ou outro carro | conferir | Física e Dano |
| peça solta, vidro e pneu que somem no asfalto | conferir | Dano |
| câmera que entra em parede, carro ou cabeça | conferir | Dev |

## 2. A regra
1. **Para antes, não corrige depois.** Todo movimento é varrido do ponto A ao ponto B. Corpo rápido (carro, moto, bala, objeto jogado, boneco) usa detecção contínua. Quadro lento divide o passo: nunca mais que metade da espessura do que se move por vez.
2. **Cada coisa tem forma própria, perto da que se vê.** Caixa só para o que é caixa. Carro é um conjunto de cascos convexos por peça, e eles acompanham amassado, porta, capô e tampa. Poste e árvore são cilindros. Grade, escada, banco, balcão, cadeira e carrinho têm forma vazada onde se passa ou se pega.
3. **Pessoa é cápsula por parte do corpo**, não um cilindro só: cabeça, tronco, braço, antebraço, mão, coxa, canela e pé. De longe pode ser um cilindro; até 10 m, as partes.
4. **Quem é mais leve cede.** Pessoa contra parede: ela para, põe a mão e gira o ombro. Pessoa contra pessoa: ombro cede e as duas desviam. Contra carro parado: apoia ou contorna. Objeto leve é empurrado, rola ou tomba.
5. **Fora da pilha, nada treme nem salta.** Se duas coisas já nasceram encavaladas, separam-se devagar, em até 0,3 s, sem explosão. Ninguém nasce dentro de nada.
6. **O que se carrega também colide:** sacola, arma, celular, guarda-chuva. Perto da parede a arma recolhe, a sacola encosta e o braço dobra.

## 3. Mão e objeto
- **O objeto é da mão enquanto ela o segura, e a mão obedece ao objeto quando ele está preso no mundo** (volante, maçaneta, corrimão).
- Todo objeto que se pega traz, no próprio arquivo, **de um a quatro pontos de pega**: posição, direção da palma, tipo de pega dos seis do `MAOS.md` e raio. Sem ponto de pega, não entra no jogo.
- Dedo fecha até encostar na **mesma forma** usada na colisão. Largou, o objeto sai com a velocidade da mão, cai e bate.
- Troca de mão, guardar e tirar do bolso: há sempre uma mão ou uma superfície segurando. Objeto nunca aparece na mão.

## 4. Metas, medidas por máquina
| O que se mede | Meta |
|---|---|
| maior entrada de um corpo em outro, parado | 3 mm; pano e pele, 8 mm |
| maior entrada em movimento, por um quadro | 15 mm |
| travessia completa de parede, chão, carro ou pessoa | **zero**, em 1 hora simulada, a 20, 60 e 165 quadros |
| carro a 200 km/h contra poste fino, muro e outro carro | para sempre do lado certo |
| objeto que treme depois de assentar | zero após 1 s |
| pega: folga e entrada do dedo | 3 mm e 2 mm |
| custo, RTX 2060, rua cheia | até 2 ms de processador a mais por quadro |

**Máquina de prova:** `campo/fisica/testes/atravessa.mjs`. Um robô anda, corre, pula, dirige, empurra, joga e cai por uma hora simulada na Paulista, na Augusta, na padaria e no apartamento, com semente fixa, e grava **onde** e **quanto** cada par entrou. Sai uma lista ordenada pelo pior, com posição, para cada equipe consertar a sua. **Nenhuma versão sai com item novo no topo dessa lista.**
**Ver com o olho:** `?teste=contato` no jogo pinta de vermelho o que está dentro de outra coisa e desenha as formas.

## 5. Quem entrega o quê, em ordem
| # | Entrega | Dono |
|---|---|---|
| 1 | máquina de prova e a primeira lista, com a v67 como está | Física |
| 2 | jogador varrido, com passo dividido, na rua e nos interiores | Física e Dev |
| 3 | corpo por partes; boneco contra boneco e contra objeto solto | Física |
| 4 | porta de carro que respeita o que está ao lado; forma do carro acompanha o amassado | Física e Dano |
| 5 | forma e ponto de pega em tudo: mobília da rua (Obra), loja e casa (Interiores), carro e moto (Direção e Catálogo), produtos e placas (Marca), roupa e acessório (Gente) | cada dono |
| 6 | mão, pé, quadril sentado e corpo encostado | Animação |
| 7 | pessoa que desvia, encosta e pede licença; ninguém nasce dentro de nada | Sistemas |
| 8 | câmera que nunca entra em nada, com folga de 15 cm | Dev |
| 9 | som pelo par de materiais e pela força do contato | Som |
