# O lado de lá da rua dele, lote 1: casa 31 (de três)
Em frente ao portão da 14. Classe **B**: não entra, mas o **quintal da frente é aberto**. Metros, Y para cima. Origem: canto esquerdo da frente, no chão; X para a direita de quem olha da rua, Z para a rua. Normal em **OpenGL**. Tudo seco. **Só visto no Blender.**

**Seu Amaro, conserta ventilador.** O gradil do muro e a antena são grades de ventilador; a hélice velha virou cata-vento; a tinta amarela acabou antes do fim da parede; no portão, o gol de giz dos meninos, com a marca da bola.

## Como entra
- Espaço da planta: **[117.446, 10.5, -184.648], giro 194**, no lugar de `sobrado_077`. Tirem também a cópia de `sobrado_079` que a `fatia1` punha ali, e `UCX_sobrado_077`.
- A divisa direita desta casa fica no lugar da divisa de `sobrado_078`, até a próxima casa chegar.
- `casa_31.json`: ficha de cada peça (`tipo` fixo, mexe ou quebra; `superficie`; massa; pivô; o que responde), luzes e colisão. Os mesmos campos vão nos `extras` de cada nó do glTF.

| Arquivo | O que é |
|---|---|
| `fixo_31` | paredes, telhado, sacada, muro, gradil, piso, bancada. Nanite |
| `mexe_31` | portão (2 folhas), porta e maçaneta, ventilador e hélice, cata-vento, tudo o que se empurra. Pivô de cada um no próprio nó |
| `vidros_31`, `plantas_31`, `panos_31`, `luz_31` | sem Nanite |
| `colisao` | 37 caixas `UCX_31_*`. `grade: true`: mão, bala e olhar passam; o corpo não |

- **Base Color vezes Vertex Color** em todo `M_pf_*`, menos `M_pf_felpa_*`.
- **Cortina (`M_pf_pano`):** *Two Sided Foliage*, para a luz de trás aparecer no pano.
- **Porta:** trancada. A maçaneta desce 35 graus, a folha treme e ele responde lá de dentro. Atrás do vidro só há pano: nenhum cômodo de mentira.

## Peças que servem na próxima rua
`obra/palmeiral/lado-b/kitb.py`: `folha_chapa` (portão), `grade_vent`, `ventilador`, `porta_ferro`, `placa_tabua`, `fila_telha`, `piso` rachado, `cx` (colisão). `materia.py`: a chapa de três tintas.

## Peso
226 mil triângulos (o lote das três vai até 600 mil). As texturas de rua são as mesmas da fileira e da farmácia: carregue uma vez.
Tudo modelado e pintado por nós; letras OFL.
