# Carros ao longe: troca de modelo e sumiço

Queixa do Victor (27/12, 16:41, v46): "as texturas bugam a uma certa distância, isso não pode ocorrer; o fadeout até o carro sumir no horizonte tem que ser mais sutil e beeem mais distante".

## O que está no código da v46
1. `js/cars.js:8`: `PERTO2 = 20 * 20`. A 20 m o carro troca SECO do modelo de perto (18 a 76 mil triângulos) para o de longe (3 a 5 mil). O vidro transparente vira cor opaca escura na mesma hora (`aCls > 2.5`). Sem transição e sem folga: na borda dos 20 m pode piscar entre os dois.
2. `js/life.js:8`: `SPAN = 690, HALF = 345`. O trânsito dá a volta em x = ±345: o carro some num ponto fixo e reaparece no outro lado. Perto da ponta do mapa isso acontece a poucos metros do jogador.
3. Nenhum esmaecimento de carro no código: some de um quadro para o outro.
4. `camera near .15, far 3200` sem profundidade logarítmica: ao longe, peças coladas (vidro na lataria, faixa no asfalto) podem cintilar. Conferir na imagem; se cintilar, near de 0,3 dirigindo em 3ª pessoa ou profundidade invertida.

## O que fazer
- **Quatro degraus**, com o MESMO cálculo de cor, brilho e vidro em todos: perto até 45 m (no máximo 30 mil triângulos: hoje Corolla Cross tem 76 mil e o ônibus 70 mil), médio de 45 a 120 m (10 a 12 mil), longe de 120 a 350 m (3 a 5 mil), figura de 350 m em diante.
- Normais do degrau de baixo copiadas do modelo de perto, para o reflexo não mudar na troca. Vidro do degrau médio continua transparente.
- **Troca por pontilhado**: nos 10 m de cada faixa os dois modelos aparecem juntos com padrão pontilhado complementar (ruído azul), nunca corte. Folga de 10% entre ir e voltar.
- **Sumiço**: só depois de 900 m em dia limpo, ao longo de 250 m, junto com a névoa. Com chuva ou neblina, só onde a névoa já cobre 97% do carro. À noite o par de faróis continua como ponto de luz depois que o carro sumiu.
- **Nada nasce nem morre à vista**: o carro só entra ou sai do mundo fora do alcance de cima, atrás de prédio ou numa transversal. A volta em ±345 acaba com a expansão do trecho (`expansao-cidade.md`); até lá, o carro vira na última transversal ou esmaece antes da ponta.
- O mesmo vale para gente (troca a 34 m) e árvores.

## Critério de pronto
Carro se afastando de 5 a 400 m, um quadro por metro: diferença média de cor na área do carro entre quadros vizinhos nunca passa de 2 vezes a mediana do percurso. Nenhum carro à vista some ou aparece entre dois quadros em 3 min de câmera parada nas duas pontas do mapa. Orçamento de triângulos da qualidade Média mantido.
Página: `?teste=distancia&modelo=voyage`.
