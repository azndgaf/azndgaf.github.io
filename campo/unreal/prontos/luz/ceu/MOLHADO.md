# MF_Molhado: um número de 0 a 1 molha e seca a rua
*Material Function* que entra no fim de todo material de rua, antes de ligar nas saídas. A conta está em `fonte/molhado.py`. **Não abri na Unreal.** Custo esperado: uns 45 cálculos e duas leituras (`M_variacao`), nada novo de luz.

## Entradas
Do material: `Cor`, `Rugosidade`, `Normal`, `Altura` (0 a 1), e dois números do *Material Instance*: `Bebe` (tabela) e `Chao` (1 chão, 0 parede).
Do `MPC_Clima`: `Molhado` (coluna `molhado` do dia), `Secando` (0 ou 1, em rampa de 5 s **enquanto Molhado é 1**; ali as duas contas dão o mesmo valor, por isso não há salto).
Do lugar: `Coberto` (0 aberto, 1 debaixo de marquise ou toldo) e `Sarjeta` (0 no meio da faixa, 1 na guia). `Sarjeta` = 1 - `Saturate`(distância até a guia / 2,6 m), pintada em cor de vértice ou calculada do eixo da rua.

## 1. Quem seca primeiro: `ordem`, de 0 (primeiro) a 1 (último)
- **Chão:** `ordem = 0,12 + 0,52 x Sarjeta + 0,30 x (1 - Altura) + 0,50 x (V - 0,5)`; poça (`M_poca` acima do nível da água) = **1**.
  Na trilha do pneu, -0,12: o carro enxuga.
- **Parede:** `ordem = 0,80 - 0,62 x Saturate(alturaDoChao / 5 m) + 0,90 x (V - 0,5)`; embaixo de beiral e janela, -0,15. **Seca de cima para baixo**; o pé da parede fica escuro por último.
- `V` = `M_variacao`, canal G, em duas leituras: 0,62 x a de 23 m + 0,38 x a de 7,3 m, girada. Uma só faz bolinha (testei). É ela que deixa a borda em mancha, e não em linha reta.

## 2. Quanto está molhado aqui: `m`
- **Molhando:** `chega = 0,30 x V + 0,25 x (parede ? Saturate(alturaDoChao / 5) : 0)`; `sobe = SmoothStep(chega; chega + 0,45; Molhado) x (1 - 0,92 x Coberto)`. A parede começa pelo pé, onde respinga.
- **Secando:** `x = 1 - Molhado`; `desce = 1 - SmoothStep(ordem x 0,86; ordem x 0,86 + 0,14; x)`, vezes a mesma cobertura.
- `m = Lerp(sobe; desce; Secando)`.

## 3. A cor demora mais que o brilho
Primeiro some o espelho, depois a mancha escura. É o detalhe que faz parecer chão de verdade.
- `escuro = SmoothStep(0; 0,55; m)`; `brilho = SmoothStep(0,35; 1; m)`.
- `Cor = Cor x Lerp(1; CorMolhada; escuro)`. Com a cor já escura, some 8% de saturação.
- `Rugosidade = Lerp(Rugosidade; Rugosidade x RugMolhada; brilho)`.
- `Normal = Lerp(Normal; reta; brilho x 0,25)`; na poça, 0,96.
- `Poça = SmoothStep(0,55; 0,95; m) x máscara`: rugosidade 0,04. O anel de pingo só com `chuva_mm_h` acima de 0.

| Material | Bebe | CorMolhada | RugMolhada |
|---|---|---|---|
| asfalto | 1 | 0,55 | 0,34 |
| calçada de pedra | 0,8 | 0,62 | 0,45 |
| cimento, concreto | 1 | 0,58 | 0,42 |
| reboco, tijolo | 1 | 0,62 | 0,50 |
| madeira, lona, papelão | 0,9 | 0,65 | 0,60 |
| pintura de faixa | 0,3 | 0,88 | 0,40 |
| azulejo, vidro, lata, carro | 0 | 1,00 | 0,70 |

Asfalto, calçada e cimento vêm da `RECEITA.md` da casa; o resto é escolha nossa.

## 4. As texturas que já vieram molhadas (`T_rua_*`, `T_hotel_*`, `T_cantina_*`)
Ligue `VeioMolhada`: a conta anda ao contrário. Entra antes da seção 3:
`CorSeca = Cor x 2` (parede e solto, x 1,22) e `RugSeca = max(Rugosidade; 0,75)`. Depois `Cor = Lerp(CorSeca; Cor; escuro)` e `Rugosidade = Lerp(RugSeca; Rugosidade; brilho)`.
**Não** aplique a tabela por cima.

## 5. O tempo
`dia/verao-temporal.csv` já traz `molhado` por minuto: molha em 4 minutos do jogo, fica cheio até o fim da chuva e desce.
**Uma diferença a decidir:** a lei 9 fala em secar em uns 20 minutos do jogo, mas o `horas.json` pede 0,85 às 17h48 e 0,35 às 19h12. Segui o `horas.json`: com sol baixo e de noite a água demora mesmo. Os 20 minutos valem para sol alto; aí troque a coluna por `Molhado -= 1/20` por minuto.
