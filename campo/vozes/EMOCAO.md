# Emoção nas vozes (Victor, 28/12: "a do principal chega a ser triste de tanta expressão que falta")

## O que estava errado, medido
- **As 544 falas dos dois protagonistas foram mandadas sem nenhuma marca de emoção.** Só 41 têm ponto de exclamação. O modelo leu, não atuou.
- **O ajuste de estabilidade nunca foi mexido.** No padrão, ele segura a interpretação; baixo, solta.
- **Cada fala foi gravada sozinha, sem cena.** "Calma" dito a um amigo e a um cara armado saíram iguais.
- **A voz dele é de narração sussurrada**, rouca e soprada: na medida, é a menos limpa do elenco e a que tem menos parte cantada. Boa para pensamento, difícil para grito.
- Pedir desculpa é o pior caso: 9 semitons de variação nele e 7,5 nela, contra 13 a 15 na rua.

## A regra nova
1. **Toda fala tem cena:** quem ouve, o que ele quer, o que acabou de acontecer. Vai no texto, em marca curta: `[low, threatening]`, `[out of breath]`, `[half laughing]`.
2. **Estabilidade entre 0,20 e 0,35** para emoção; 0,5 só para fala neutra. `ajuste` agora existe na fila.
3. **Fala de gente:** interrompe, engole sílaba, respira, ri no meio. Reticências e quebra valem mais que exclamação.
4. **Três tomadas da fala importante** (`toma: 1, 2, 3`), e fica a melhor.
5. **Medida que reprova:** variação de tom abaixo de 10 semitons em fala com emoção, ou grito que não sobe pelo menos 4 semitons sobre a voz normal da pessoa.
6. O jogo casa o volume e o corpo: grito com veia, sussurro perto do ouvido. Voz boa em boneco parado também parece morta.

## O crédito que resta: 12.356, até 04/01, 15h
| O quê | Créditos |
|---|---|
| Fila 9: teste de emoção, 8 cenas em 4 vozes | ~1.100 |
| Protagonistas: as 150 falas que mais se ouvem, de cada um, dirigidas | ~5.500 |
| **Capítulo 1 da história**, escrito até 02/01 | ~4.500 |
| Folga para regravar | ~1.200 |

**Suspensas até segunda ordem:** efeitos do Som (6.880), fila 3 e fila 6. Efeito tem acervo livre; voz de protagonista não tem.

## Resultado da fila 9 (29/12, 0h10)
32 falas, 786 créditos, **restam 9.940**. Medido na voz atual dele: ameaça a 87 Hz, carinho 107, raiva 264, pânico 321. Antes, calmo e bravo ficavam em 113 e 123. **A direção resolve; falta o ouvido do Victor.**
**Sumiram 1.630 créditos por fora** entre 19h39 e 0h03; perguntado a ele. Novo limite: protagonistas 4.800, capítulo 1 4.200, folga 900.

## Decisão do Victor (29/12, 1h17)
**"As vozes atuais com expressão ficaram pica."** Ele fica com a Lax, ela com a Bah. Samuel e Thiago saem do teste e voltam para a gaveta.

**Fila 10** (`fila10.py`): 116 falas da demo da Unreal, 58 de cada um, cada uma com a sua direção. Custo provável 2.600, teto 3.386. Ninguém repete o texto do outro: ele é seco e fala pouco; ela é rápida e cobre o medo com ironia. `pensa: true` é pensamento, com reverb leve e legenda em itálico. `texto` é a legenda; a marca de emoção nunca aparece na tela.
**O que sobra, uns 7.300, é do capítulo 1**, que espera o Victor fechar a história. As 544 falas antigas não serão regravadas uma a uma: eram para o jogo do navegador, que parou.

**Fila 10 gravada (29/12, 1h26):** 116 de 116, 2.924 créditos, **restam 6.899**. Medido: ele de 82 Hz (ameaça) a 289 (fuga); ela de 195 a 542. Variação do meio: 14 e 12 semitons. O Victor ouve em `Vozes da demo` e marca o que refazer. **1.747 créditos sumiram por fora**, sem rodada nossa. Capítulo 1: teto de 6.000.

**Fila 11 (29/12, 1h55):** 24 versões das 8 reprovadas, 525 créditos, **restam 6.374**. Victor: "manteria todas, pra variar". As 8 antigas saíram, as 24 ficaram: 132 falas em `protagonista/falas.json`.
