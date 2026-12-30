# O lado de lá da rua dele, lote 1: casas 31 e 29 (de três)
Em frente ao portão da 14. Classe **B**: não entra, mas o **quintal da frente é aberto**. Metros, Y para cima. Origem: canto esquerdo da frente, no chão; X para a direita de quem olha da rua, Z para a rua. Normal em **OpenGL**. Tudo seco. **Só visto no Blender.**

**Seu Amaro, conserta ventilador.** O gradil do muro e a antena são grades de ventilador; a hélice velha virou cata-vento; a tinta amarela acabou antes do fim da parede; no portão, o gol de giz dos meninos, com a marca da bola.

## Como entra
- Espaço da planta: **[117.446, 10.5, -184.648], giro 194**, no lugar de `sobrado_077`. Tirem também a cópia de `sobrado_079` que a `fatia1` punha ali, e `UCX_sobrado_077`.
- **Correção:** a divisa direita desta casa fica no lugar da divisa de `sobrado_076` (eu tinha escrito 078).
- `casa_31.json`: ficha de cada peça (`tipo` fixo, mexe ou quebra; `superficie`; massa; pivô; o que responde), luzes e colisão. Os mesmos campos vão nos `extras` de cada nó do glTF.

| Arquivo | O que é |
|---|---|
| `fixo_31` | paredes, telhado, sacada, muro, gradil, piso, bancada. Nanite |
| `mexe_31` | portão (2 folhas), porta e maçaneta, ventilador e hélice, cata-vento, tudo o que se empurra. Pivô de cada um no próprio nó |
| `vidros_31`, `plantas_31`, `panos_31`, `luz_31` | sem Nanite |
| `colisao` | 42 caixas `UCX_31_*`. `grade: true`: mão, bala e olhar passam; o corpo não |

- **Base Color vezes Vertex Color** em todo `M_pf_*`, menos `M_pf_felpa_*`.
- **Cortina (`M_pf_pano`):** *Two Sided Foliage*, para a luz de trás aparecer no pano.
- **Porta:** trancada. A maçaneta desce 35 graus, a folha treme e ele responde lá de dentro. Atrás do vidro só há pano: nenhum cômodo de mentira.

- **Quintal no preto?** `luz_de_dia` no `casa_31.json` é o rebatido do piso, sem especular. Use só se o Lumen não trouxer sozinho: comece em zero.

## Casa 29, Marlene, técnica de enfermagem no plantão da noite
**A casa que dorme de dia.** Papel-alumínio no vidro do quarto, persiana baixada, campainha com fita, escala 12 x 36 na parede, uniforme no varal, tamanco no jornal, e a janta que a Nair (casa 16) pendurou no portão.
- **[121.036, 10.5, -185.543], giro 194**, no lugar de `sobrado_078` e das caixas `UCX_sobrado_078*`. A divisa da direita é a da 31.
- Arquivos `*_29`, com as mesmas regras. Colisão em `colisao_29` (33 caixas). O portão fica no cadeado: o quintal se vê, não se entra.
- **Rotina ao contrário** (`casa_29.json`): dorme das 8h às 16h, com o ar ligado; sai às 18h; volta às 7h30. De noite só há a luz do banheiro, que ela deixa acesa para fingir gente, e o sensor de presença. A marmita some às 17h.
- `M_pf_aluminio` e `M_pf_poli_fume`: metal com rugosidade 0,24 e translúcido. `aceso_p` (sensor) nasce apagado.

## Peças que servem na próxima rua
`obra/palmeiral/lado-b/kitb.py`: `folha_chapa` (portão), `grade_vent`, `ventilador`, `porta_ferro`, `placa_tabua`, `fila_telha`, `piso` rachado, `cx` (colisão), `pedra` (canjiquinha), `persiana`, `gradil` de lança, `fibro`, `roseta`, `folha_papel`, `veste_cor` (roupa). `materia.py`: a chapa de três tintas.

## Peso
31: 219 mil triângulos. 29: 148 mil. Sobram 233 mil para a terceira (o lote vai até 600 mil). As texturas de rua são as mesmas da fileira e da farmácia: carregue uma vez.
Tudo modelado e pintado por nós; letras OFL.
