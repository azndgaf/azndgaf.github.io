# Rua de dentro 7
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 4.660 | chão, guia, muro de arrimo |
| `colisao` | 2.784 | `UCX_`; o chão usa a própria malha |
| `mata` | 3.356 | árvores, por cópia de 6 malhas |
| `predios` | 55.212 | casas e lojas |
| `rua` | 5.140 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
