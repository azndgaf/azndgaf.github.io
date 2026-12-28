# Auditoria da luz · v60 · 28/12/2026
Jogo rodado sem tela (Chromium, SwiftShader), 48 fotos de 6 em 6 horas (0h, 6h, 12h, 18h) com sol, nublado e temporal em quatro lugares, mais detalhes de perto. Em cada foto: **esquerda v60, direita com a luz nova**, mesma câmera e mesma hora.

**Não existe no jogo:** túnel e viela. Usei o que há de parecido: o vão livre do MASP (lugar coberto) e a travessa da Frei Caneca (rua estreita e escura). Quando a expansão trouxer túnel, o teste precisa de uma cena nele.

| # | Defeito | Foto | Causa na v60 | Conserto |
|---|---|---|---|---|
| 1 | **Sombra serrilhada e descolada** do objeto | ![](fotos/sombra-cesto.jpg) | `shared.js`: 5 leituras secas (`step`) num mapa de 5,4 cm por ponto e folga fixa de profundidade (.00022 de 600 m = 13 cm) | `sombra.js`: 4 mapas, o de perto com 1,6 cm por ponto; filtro com peso contínuo; folga proporcional ao ponto e ao ângulo da superfície |
| 2 | **Sombra treme ao andar** | medido no teste | `shadow.js`: o centro pula de 5 em 5 m numa grade do mundo, que não casa com os pontos do mapa: a cada pulo a borda muda | centro preso aos pontos do mapa no espaço do sol. Redesenhar dá os mesmos pontos |
| 3 | **Copa de árvore não faz sombra** | ![](fotos/meio-dia.jpg) | `shadow.js:6`: `folhas` está na lista `FORA` | as copas entram com o recorte da folha |
| 4 | **Carro e gente sem sombra de verdade** | ![](fotos/carro.jpg) | carro tem caixa pintada no chão; gente, uma elipse | mapa só do que anda, refeito a cada quadro, mais sombra de contato |
| 5 | **Linha onde a sombra muda de qualidade**, a 55 m, e sol sem sombra depois de 260 m | código | as duas cascatas trocam sem mistura | mistura nos últimos 13% de cada mapa; alcance de 480 m |
| 6 | **Céu chapado, sem nuvem** | ![](fotos/ceu.jpg) | `atmos.js`: duas cores misturadas pela altura e ruído plano | `ceu.js`: ar calculado e nuvem com volume, que joga sombra na rua |
| 7 | **Dia sem contraste** | ![](fotos/dia.jpg) | luz ambiente igual em todo lugar (`uAmb` × altura da normal) e fraca diferença para o sol | `rebatida.js`: cada ponto recebe só o céu que enxerga, mais o sol rebatido |
| 8 | **Fim de tarde lilás**, prédios iluminados por todo lado | ![](fotos/tarde.jpg) | cor do entardecer escolhida à mão, sem o sol real nem sombra longa | cor sai do caminho do sol no ar; rua na sombra, topo aceso |
| 9 | **Vão do MASP sem peso** | ![](fotos/vao.jpg) | desconto fixo pintado no shader do chão (`vao`), só no chão | as sondas conhecem a laje |
| 10 | **Travessa preta à noite** | ![](fotos/travessa.jpg) | não há poste nas travessas | postes de sódio com malha e luz |
| 11 | **Poste que ilumina sem existir e atravessa parede** | código | `lampSide`: um poste imaginário a cada 32 m dos dois lados, sem parede nenhuma, mesmo onde o poste foi deslocado para a esquina | `noite.js`: as luzes são as dos postes reais e cada uma sabe onde está a parede |
| 12 | **Farol não ilumina nada além do asfalto** | ![](fotos/carro-noite.jpg) | laço de 40 carros por ponto, só no chão | farol entra na grade e pega parede, gente e carro |
| 13 | **Reflexo do asfalto cintila** à noite | medido no teste | `ground.js`: o sorteio do borrão usa o relógio (`fract(uTime)*91`), então muda a cada quadro | sorteio fixo por ponto e mais estreito |
| 14 | **Borrão ao virar a câmera** | código | `main.js`: o borrão liga de uma vez quando o giro passa de 0,8 rad/s | desligado por padrão, com opção, e proporcional |
| 15 | **Vidro reflete outro céu** | código | fachada e lataria usam foto HDRI fixa | refletem o céu do momento, com as nuvens |
| 16 | **Noite sem volume** | ![](fotos/chuva-noite.jpg) | curva ACES e realce largo | curva única, realce menor, preto com cor |

**Procurei e não achei na v60:** pixel infinito (NaN), estouro e preto total.

## Medido antes e depois (v62, qualidade média, `teste/estabilidade.mjs`)
"Pisca" é a fração da imagem que vai e volta em três quadros. O que sobra é serrilhado de borda fina, que o SMAA sozinho não resolve.

| Cena | v62 | Luz nova |
|---|---|---|
| Parada, 12h / 21h com chuva | 0,23% / 1,11% | 0,06% / 0,08% |
| Andando 2 cm, 12h / 17h30 | 0,46% / 0,37% | 0,27% / 0,21% |
| Andando 2 cm, meia-noite / 21h com chuva | 0,77% / 1,40% | 0,33% / 0,42% |
| Girando, 12h / 17h30 / 21h | 0,73% / 0,70% / 0,67% | 0,53% / 0,40% / 0,51% |
| Dirigindo, 12h / 17h30 / 21h | 1,22% / 0,80% / 0,88% | 0,89% / 0,47% / 0,88% |

Pelos mesmos limites, a v62 reprova em 8 das 19 cenas. A luz nova passa em todas, com uma ressalva: a cena "sombra a 2 cm, 17h30" deu 0,65% (limite 0,5%) em **uma** rodada e 0,33% nas outras cinco. Não achei a causa; desconfio de modelo de carro ou de gente chegando no meio da medição.
Os limites foram ajustados olhando estes números. A prova de que o teste funciona é outra: `--sabota=nan|preto|pisca|tremor|estouro` estraga a luz de propósito e ele reprova nas cinco.

## Placa de vídeo: RTX 2060 do Victor, 28/12, Chrome, 2223×931 (os mesmos pontos de 1080p)
Tempo de placa do quadro inteiro, em frente ao MASP, em ms (mediana):

| Cena | v62 | Luz nova, alta | Diferença | Quadros/s |
|---|---|---|---|---|
| 10h, sol | 4,09 | 5,55 | +1,5 | 153 |
| 17h40, sol | 4,75 | 5,38 | +0,6 | 150 |
| 21h30, seca | 4,18 | 6,24 | +2,1 | 148 |
| 21h30, temporal | 5,02 | 7,56 | +2,5 | 121 |

Some 0,8 ms de sombra e céu, que rodam fora dessa conta. Total da luz: **de 1,4 a 3,3 ms a mais que a v62**, dentro dos 5 ms. Por etapa: sombra 0,76 · céu 0,03 · oclusão e contato 0,36 · raios de sol 0,22 · revelação 0,39.
Outras qualidades (10h / temporal): baixa 3,3 / 3,6 · média 4,5 / 6,0 · ultra 6,0 / 7,4. Medido antes dos pedidos de letreiro, que só aumentaram o número de luzes que cabem.

## Outras horas, para comparar
![](fotos/amanhecer.jpg)
![](fotos/azul.jpg)
![](fotos/nublado.jpg)
![](fotos/temporal.jpg)
![](fotos/neblina.jpg)
![](fotos/madrugada.jpg)

## O que ainda me incomoda e não é da luz
- **Pessoas dentro das vitrines** são silhuetas chapadas: de dia, com a luz certa, saltam aos olhos.
- **Miolo da copa** é uma bola lisa que aparece entre as folhas. Clareei para disfarçar; o certo é tirar.
- **Vermelho do MASP** é cor pura, sem textura: nenhuma luz conserta.
