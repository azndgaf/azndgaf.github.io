# Dinheiro, saque, saúde escondida, ferimentos e sangue (pedido do Victor, 27/12)

## Saúde (nunca aparece na tela)
Cada adulto tem: `sangue` (0 a 100), `consciencia` (0 a 100), e dano por parte (cabeça, pescoço, peito, barriga, braço e perna de cada lado, mãos, pés). O jogador percebe pelo corpo: respiração, mancar, segurar o lugar, voz, palidez. Morre por sangue zerado ou dano fatal na cabeça, no pescoço ou no peito. Desmaia antes de morrer quase sempre. SAMU pode salvar.
**Crianças: nunca são alvo, não recebem dano e não têm nada disto.**

## Ferimento exatamente onde pegou
O golpe devolve ponto, direção, força e material. O ponto vira coordenada de textura no rosto ou corpo DAQUELA pessoa, e a marca é pintada numa máscara própria dela (256 x 256 rosto, 256 x 256 corpo; só é criada para quem se machucou; no máximo 24 ao mesmo tempo).

Canais da máscara: vermelhidão, roxo, corte, sangue molhado. O tempo muda cada um:
| tipo | aparece | evolui |
|---|---|---|
| soco leve | vermelho em 1 s, com o formato da mão, borda suave | some em 5 min |
| socos no mesmo lugar | vermelho, inchaço (desloca a malha até 6 mm), depois corte onde há osso perto: sobrancelha, maçã do rosto, lábio, nariz | roxo em minutos de jogo |
| nariz | sangue escorre pela gravidade até lábio e queixo | seca e escurece |
| queda andando | ralado na palma, joelho e cotovelo, riscos na direção em que arrastou, com sujeira do piso; roupa rasga no ponto | |
| atropelamento | pela altura do para-choque: canela e joelho, depois quadril, depois cabeça no capô ou no vidro | gravidade pela velocidade |
| tiro | furo pequeno na entrada, saída maior, roupa furada e mancha que cresce; membro atingido perde força | |
A cor respeita a pele: em pele escura a vermelhidão aparece mais como brilho, inchaço e tom arroxeado do que como vermelho vivo.

## Opção de violência, 5 níveis, aviso 18+
0 sem sangue; 1 marcas leves; 2 padrão, tudo da tabela; 3 poças e rastro; 4 mutilação, só ligada pelo jogador. A morte para NPC da história é decidida pela missão.

## Dinheiro e saque
Cédulas nossas, com bichos diferentes dos reais. Carteira média vem do ofício e da hora, com muita variação; muita gente só tem celular. Saque: E perto de alguém caído, 1,5 a 3 s agachado, animação de revistar, e quem vê reage e pode ligar para a polícia. O jogador morto perde parte do dinheiro vivo. O dinheiro fica no salvamento.

## CarrosOnline (aplicativo no celular do jogador)
Anúncios com foto do nosso carro no nosso cenário, ano, km, cor, estado e preço. O estado é o do carro de verdade no jogo: amassado, pneu, motor. Comprar, vender, marcar visita num ponto do mapa, pechinchar por conversa. Carro roubado não vende ali.

## Policiais e olhares
Policial usa rosto do criador, idade 25 a 55, postura firme, expressão Desconfiado como base e Em alerta quando algo acontece; olho varre mãos e cintura antes do rosto. Todos: olhar segue barulho, movimento e rosto, nesta ordem; ninguém encara mais de 3 s sem motivo.
