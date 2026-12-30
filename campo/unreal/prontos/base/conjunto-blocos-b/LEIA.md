# Chão dos blocos B, ADM, estradinha de terra e churrasqueira
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 14.873 | chão, guia, muro de arrimo |
| `colisao` | 672 | `UCX_`; o chão usa a própria malha |
| `mata` | 552.181 | embaúba, jerivá, bananeira, moita e capim, por cópia |
| `pintura` | 16 | faixa no asfalto |
| `predios` | 6.388 | casas e lojas |
| `rua` | 940 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- **110 sibipirunas do Catálogo** em `bloco.json`, `arvores`: porte, x, y, z, giro em graus, escala e se tem cal (1) ou não (0). Usem `prontos/arvores/sibipiruna` com os três níveis. Sem elas a mata fica rala.
- A entrada da estradinha foi 5 m para oeste: na planta ela cortava a quina do bloco B 6.
- **Interiores 1:** `churrasqueira` em `pecas` tem lugar e giro. É base.
