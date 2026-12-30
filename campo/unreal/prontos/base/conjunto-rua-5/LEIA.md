# Rua de dentro 5
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 4.312 | chão, guia, muro de arrimo |
| `colisao` | 2.652 | `UCX_`; o chão usa a própria malha |
| `mata` | 2.710 | embaúba, jerivá, bananeira, moita e capim, por cópia |
| `predios` | 59.244 | casas e lojas |
| `rua` | 3.980 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- **1 sibipirunas do Catálogo** em `bloco.json`, `arvores`: porte, x, y, z, giro em graus, escala e se tem cal (1) ou não (0). Usem `prontos/arvores/sibipiruna` com os três níveis. Sem elas a mata fica rala.
