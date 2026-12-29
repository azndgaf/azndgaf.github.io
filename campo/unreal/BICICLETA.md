# A Magrela amassa (Victor, 29/12: "é de metal: se atropelar ela, fica toda fudida; se não bater com tudo, anda normal")
Direção. **[F]** tem fonte (li o resumo, não o estudo inteiro), **[E]** é estimativa minha. Mesma regra do carro: o dano fica e muda como ela anda.

## A que velocidade
Bicicleta de aço, 15 kg mais 75 de gente, batendo de frente em parede, guia alta ou carro parado:

| Batida | O que acontece | |
|---|---|---|
| Até 8 km/h | nada: ela quica e o pé vai ao chão | [E] |
| 8 a 15 | aro levemente torto; roda **ginga**, raspa no freio uma vez por volta | [E] |
| 15 a 22 | aro em "oito", 2 a 5 raios soltos. Anda mal e pesada | [E] |
| **22 a 31** | **garfo entorta para trás; perto de 31 pode partir**. Os testes de 2001 da SAE foram justo nesta faixa: de empeno leve a quebra | [F] |
| Acima de 35 | o quadro dobra logo atrás do tubo da frente. Acabou | [E] |

Guia de 15 cm sem levantar a roda: 12 km/h já entorta o aro. Buraco de rua: a partir de 20 [E].

**Atropelada é outra conta: manda o peso, não a velocidade.** Cada roda do Tor Quintal põe uns 240 kg no chão. Passou por cima, **mesmo a 5 km/h**: roda dobra, tubo amassa chato, guidão torce. **Carro batendo nela em pé, vazia:** 10 km/h derruba e risca; 20 entorta a roda do lado da batida; 40 ou mais, dobra o quadro e joga longe, girando. O carro fica com risco e amassado pequeno.
**Cair de lado** parada ou empurrada: só risco, manopla ralada e, às vezes, guidão torto. **Nunca estraga por encostar.**

## Dano por peça, de 0 a 3
A peça que levou a força é que sofre; o ponto de contato decide.

| Peça | 1 | 2 | 3 | Como anda |
|---|---|---|---|---|
| Roda (cada) | torta 6 mm | "oito" de 25 mm, raio solto | dobrada feito taco | ginga na frequência da volta; em 3 não gira, arrasta |
| Garfo | 2° para trás | 8°, roda quase no quadro | partido | puxa para um lado; em 3 não anda |
| Quadro | amassado no tubo | dobrado 6° | dobrado 25° | uma roda não segue a outra; em 3 é sucata |
| Guidão | girado 10° | torto | – | anda com ele torto; dá para alinhar com o joelho em 3 s |
| Corrente | caiu | arrebentou | – | pedal gira solto; caiu, põe de volta em 4 s e suja a mão |

- **Raspa e canta:** aro torto roça no freio com um "xic" por volta; raio solto tilinta; tudo pela tabela de som de metal.
- **Tinta trinca na dobra** e mostra aço claro; na chuva, ferrugem em dois dias de jogo.
- **Como fazer na Unreal:** níveis 1 e 2 são deslocamento no material (onda no aro em volta do eixo, dobra por plano no garfo e no quadro), então servem às cinco cores e custam zero. O nível 3 é malha trocada; a Direção modela quatro: roda taco, garfo partido, quadro dobrado, guidão torcido. **Não espere por elas.**
- **Força:** use o impulso da colisão do Chaos dividido pela massa; dá a mudança de velocidade, e a tabela é ela.

## A mão só, que ficou esquisita
O Victor viu e riu. O erro nasceu da ordem ("ela sai do lugar na mão dele"). Conserto, em ordem:
1. **Empurrando:** ele fica **do lado esquerdo** dela, não atrás. Mão esquerda na manopla esquerda; direita no selim ou na outra manopla. As duas sempre, por IK, com **dedos fechados** (hoje a mão nem encosta). Ela inclina 5° para o lado dele.
2. **Ninguém monta nela** até existir animação de pedalar com as duas mãos no guidão e os pés no pedal. Enquanto isso, F só empurra.
3. Pedalar de verdade: joelho sobe com o `pedivela` (IK dos pés), corpo inclina na curva, 15 km/h normal, 25 com força.

**Pronto quando:** três fotos: empurrando com as duas mãos, roda em "oito" depois de bater na guia, e ela embaixo do Tor Quintal.

**Fontes:** SAE 2001, ensaios de bicicleta contra barreira e carro a 22,5 a 31 km/h; estudo da EVU com batidas frontais de 20 a 35 km/h.
