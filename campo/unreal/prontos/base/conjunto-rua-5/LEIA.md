# Rua de dentro 5
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 4.192 | chão, guia, muro de arrimo |
| `colisao` | 2.736 | `UCX_`; o chão usa a própria malha |
| `mata` | 2.024 | árvores, por cópia de 6 malhas |
| `predios` | 59.244 | casas e lojas |
| `rua` | 3.980 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
