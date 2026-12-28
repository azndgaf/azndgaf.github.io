# Fábrica de gente: todo mundo do jogo sai deste sistema

Pedido do Victor (27/12, 21:50): "os nossos personagens poderiam vir todos desse sistema ao invés de usar NPCs pré-moldados". Substitui os bonecos prontos, aos poucos e sem piorar a rua no caminho.

## Ideia
Um pedestre é uma ficha pequena (o mesmo `PJ.S` da tela de criação, mais corpo, roupa e jeito de andar), sorteada com semente. A ficha gera malha, textura e cabelo. O jogador usa a mesma ficha, então pode encontrar na rua alguém tão bem feito quanto ele.

## Como produzir (tudo grátis, no GitHub Actions)
1. **Fichas:** 200 pessoas com semente fixa; tom de pele, origem, idade e corpo pelas proporções de São Paulo (Censo 2022); regras de roupa de `campo/`. Nenhum papel ligado a cor de pele ou a rosto.
2. **Corpo:** malha base inteira do MakeHuman (CC0) com o esqueleto dela, religado aos ossos que as animações do jogo já usam. As formas do rosto já são da mesma malha.
3. **Textura:** o shader de pele desenhado no espaço da textura e gravado: cor, relevo e aspereza. Cabeça 1024 px, corpo 512 px, WebP. Idade, sardas, barba rala e folículos entram no assado.
4. **Cabelo:** os fios da tela de criação viram cartões (30 a 80 tiras) com a mesma penteada; um osso de balanço na nuca e um na franja recebem a inércia.
5. **Roupa:** peças separadas por cima do corpo, com o corpo escondido embaixo, cor por ficha.
6. **Distâncias:** até 8 m, cabeça completa e cartões; 8 a 40 m, malha de 6 mil triângulos; 40 a 120 m, 1,2 mil; além, 300 triângulos. Todas com esqueleto e caminhada, nunca retrato parado.
7. **Peso:** até 350 KB por pessoa comprimida; carregar 24 na entrada e o resto conforme anda. No máximo 300 pessoas vivas ao mesmo tempo.

## Quando troca
O elenco pronto fica no ar até a primeira leva de 24 passar: rosto a 1 m, corpo a 5 m, caminhada a 30 m, tempo de quadro igual ou menor que o atual. Depois troca por grupos.

## Quem faz
Claude no Chrome: corpo inteiro, assado da textura e cartões, entregues em `campo/personagem/`. Outro Claude: leitura no jogo, animação e distâncias.

## Mudança do Victor, 27/12: menos gente, mais detalhe
Prioridade é o detalhe por pessoa, não a quantidade. Alvo novo: até 90 vivas ao mesmo tempo no PC (45 no nível baixo), das quais 6 a 8 em detalhe máximo (até 15 m), com fios em cartões, poros e expressão. Concentrar em esquina, metrô, ponto de ônibus e boteco, para a rua parecer cheia.
