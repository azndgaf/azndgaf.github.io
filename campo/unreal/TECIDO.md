# Tecido de verdade
O Victor, 29/12, 18h41: "vi que tem uns tecidos pendurados tipo cortina do banheiro, isso precisa ser tecido mesmo, que se mexe se tocar". **Vale para todo pano solto do jogo.** Pano duro é erro, igual a cadeira atravessando fogão.

## O que o jogador sente
- Encostou, o pano **cede no lugar do toque**, escorrega pelo corpo e volta balançando uns 2 segundos.
- A mão **puxa a cortina**: as argolas correm no varão, com som, e as dobras se juntam de um lado. Dá para se esconder atrás, e quem olha vê o volume e os pés.
- Correu, passa vento: o que está a menos de 1 m responde. Porta batendo, ventilador, janela aberta e carro passando também.
- **Molhado pesa:** quase não balança, gruda, pinga na barra e fica mais escuro.
- Toalha e roupa **saem do lugar**: pega, larga, cai e se amontoa no chão. Tiro faz furo; faca rasga.

## Números para começar (ESTIMADOS, afinar no olho)
| Pano | Peso (g/m²) | Dobra | Amortece | Comportamento |
|---|---|---|---|---|
| Cortina de box, plástico | 120 | média, faz bico | baixo | farfalha, gruda molhada |
| Cortininha de pia, chita | 110 | mole | médio | leve, vai com o joelho |
| Cortina de janela, voal | 60 | muito mole | alto | infla com o vento |
| Toalha | 450 | pesada | alto | balança pouco e para logo |
| Camiseta e lençol no varal | 150 a 180 | mole | médio | bate no vento |
| Toldo e lona | 500 | dura | alto | só a barra bate; faz barriga d'água |

## Quem modela (Interiores 1 e 2, Obra)
1. Pano é **malha à parte**, uma face só, sem espessura, em quadrados de 2 a 3 cm; a barra com costura é outra malha que segue. Até 2.500 vértices.
2. A pose de descanso **sai de simulação** no Blender, com o peso da tabela. Nunca dobra desenhada na mão.
3. Cor de vértice **vermelha** diz quanto está preso: 1 na argola, no pregador e no prego; 0 no resto, com 3 cm de passagem.
4. Folga de 1,5 cm até parede, pia e vaso, para não atravessar quando mexer.
5. No `.json`, um bloco `tecidos`: nome, tipo da tabela, pontos presos, se corre no varão, se sai na mão, e em que objetos bate.

## Quem monta (Unreal)
- ***Chaos Cloth*** nos panos a menos de 6 m, **no máximo quatro ao mesmo tempo**, os mais perto do jogador. Bate nas cápsulas do corpo, nas mãos e nos móveis que o `.json` diz.
- De 6 a 25 m: balanço no material (vento), que não custa quase nada. Mais longe: parado. A troca é em meio segundo, para não dar pulo.
- Parou de mexer por 3 s, dorme. Acorda com toque, vento ou tiro.
- Cortina que corre: as argolas são o controle; a mão leva, o pano segue.
- **Orçamento: 1 ms no total.** Passou, corte de quatro para dois.
- **Pronto quando:** andar pela cortina do box, puxar com a mão e soltar, em vídeo curto ou oito quadros, sem atravessar o corpo.
