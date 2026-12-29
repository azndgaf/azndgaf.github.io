# A chuva que cai e o ar da noite
O Victor, 29/12, 17h49: "não sei se é viagem mas a chuva e o ambiente ainda me pareciam ruins". Não é viagem.
**O alvo é `alvo-rua.jpg`**: a nossa esquina, a sua foto `ordem5-noite-esquina.jpg`, com chuva calculada gota por gota e ar novo por cima (`alvo.py`). Em cima e embaixo em `alvo-rua-antes-depois.jpg`. É pintura por cima da foto, não é captura: as folhas e os carros são os de hoje.

## 1. O que está errado hoje
- **Poucas gotas, enormes.** São umas dezenas de riscos brancos com 60 a 280 pixels, com cara de 25 cm da câmera. O certo são **milhares, quase invisíveis**.
- **Têm brilho próprio.** Aparecem iguais no céu preto e na frente da loja. Gota não tem luz: ela acende a que está perto.
- **O ar é vazio.** Sem bruma, o céu é cinza chapado e a rua termina num muro.

## 2. As gotas (números, 12 mm por hora, chuva média)
| Distância | Comprimento na tela | Largura real na tela | Opacidade |
|---|---|---|---|
| menos de 1,5 m | **não existe** | | 0 |
| 1,5 a 3 m | 90 a 45 px | 1,7 a 0,8 px | 0,5 |
| 6 m | 23 px | 0,4 px | 0,4 |
| 12 m | 11 px | 0,2 px | 0,2 |
| 25 m | 5 px | 0,1 px | 0,1 |

(1080p, lente de 75 graus.) A partícula tem no mínimo 1 pixel de largura; o que faltar de largura **sai da opacidade**: `opacidade = 0,6 × mín(1; 0,002 × 1251 ÷ distância em m)`. É esta conta que mata o risco grosso.
- **Tamanho no mundo:** 11 cm × 2 mm, variando de 7 a 14 cm. Queda de 6,5 m/s, de 5 a 8. Vento de 6,5 graus, e cada gota com até 2 graus de diferença.
- **Textura:** `T_risco.png` (alfa macio nas pontas e dos lados). Alinhada à velocidade.

## 3. Como montar na Unreal, barato
1. **`NS_ChuvaPerto`**: caixa de 12 × 12 × 6 m presa à câmera, 6 mil partículas na placa de vídeo, *Kill* a menos de 1,5 m. Material translúcido **iluminado** (*Volumetric NonDirectional*), sem emissivo. No escuro ela some sozinha.
2. **`NS_ChuvaLuz`**: um cone de 5 m de raio **em cada poste, letreiro grande e farol aceso**, 1.200 partículas cada, só nas 6 luzes mais perto. Aqui pode ter emissivo: a **cor da própria luz**, caindo com o quadrado da distância até ela. É o que se vê na foto.
3. **Longe, nada de partícula:** a bruma faz o papel.
4. **Embaixo de marquise, toldo e carro não chove:** caixa de abrigo com *Kill*.
Alvo: menos de 1,2 ms somados. Passou? Corte as partículas do 1 pela metade antes de mexer no 2.

## 4. O ar
1. **Bruma por distância:** a rua perde contraste devagar, metade em uns 95 m. *Exponential Height Fog*, densidade baixa, cor de cidade: laranja sujo embaixo (sRGB 48, 42, 38), azul escuro em cima. Volumétrica só até 60 m.
2. **Halo em cada poste:** miolo pequeno e forte e outro largo e fraco, com um cone que abre para baixo e some a 4 m do chão. Longe, um cartão com degradê redondo dá conta.
3. **O fim da rua tem luz.** Nove pares de postes a cada 24 m até sumir, 2.700 K, e sete pares de farol e lanterna entre 60 e 190 m, andando devagar. São pontos de brilho com reflexo comprido, sem luz de verdade.
4. **Céu:** laranja sujo no horizonte subindo para azul escuro, com nuvem de textura larga. Nunca cinza liso.

## 5. O chão, na mesma foto
Cada luz vira um risco **comprido e macio** embaixo dela, quebrado em pedrinhas pequenas e calmas; na poça, mais liso. Pontinhos claros onde o pingo bate, só na parte acesa (`T_pingo_batida_4x4`).

## 6. Pronto quando
Mesma câmera do `alvo-rua.jpg`, foto lado a lado. **Alguém que não sabe qual é qual tem de hesitar.** Mais três: andando, olhando para um poste a 5 m, e dirigindo com farol de frente. Com os quadros por segundo.
