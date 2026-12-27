# Rodas tortas: medida feita nos arquivos (27/12/2026, v44)

Queixa do Victor (16:06): "o Voyage continua com a roda frontal fudida".

Medi cada roda de cada `assets/carros/*.glb` com `campo/ferramentas/roda_check.py` (lê POSITION e _RODA, agrupa os vértices por roda, acha o eixo da roda pela direção de menor espalhamento e compara com o eixo Z do carro, que é o eixo em torno do qual o shader gira a roda).

| Modelo | Pior roda: eixo fora de Z | O que é |
|---|---|---|
| vw-voyage | **31,0° e 29,3° nas duas dianteiras**; 5,0° e 2,8° nas traseiras | dianteiras vieram ESTERÇADAS uns 30° no arquivo de origem; traseiras com cambagem de 2 a 4°; centros das dianteiras em x diferentes (1,22 e 1,28) |
| toyota-corolla-cross | 3,4° a 5,1° nas quatro | convergência |
| renault-logan | 2,4° e 2,5° no lado +z; 1,3 a 1,5° no outro | cambagem |
| hyundai-creta | 1,1° a 2,2° | leve |
| moto-bros, onibus-ecoss | até 1,9° | leve |
| fiat-uno, honda-civic, hyundai-hb20, micro-micruss | até 0,5° | bom |

Por que aparece torta e bamba: o shader gira a roda em torno de Z passando pelo centro declarado. Roda cujo eixo real está a 30° de Z não gira, cambaleia; parada, aparece virada.

Conserto (na conversão do modelo, não no shader):
1. Para cada roda: achar o eixo real (menor autovalor da covariância dos vértices), girar os vértices E as normais em torno do centro até o eixo cair em ±Z.
2. Recentrar: mesma coordenada x para as duas rodas do mesmo eixo, z espelhado, centro y = raio (pneu encostado no chão em y = 0).
3. Regravar `_RODA` com o centro e o raio medidos depois do giro.
4. Critério de pronto, para TODOS os modelos: eixo fora de Z menor que 0,5°; diferença de x entre esquerda e direita menor que 5 mm; y mínimo entre 0 e 3 mm. O `roda_check.py` imprime esses números: pode virar teste da esteira.
5. Poucos vértices: a roda do Voyage tem só 318 vértices (HB20 3.170, Civic 6.060). Mesmo alinhada vai parecer pobre de perto: trocar pela roda refeita do recado CT quando ela existir.
