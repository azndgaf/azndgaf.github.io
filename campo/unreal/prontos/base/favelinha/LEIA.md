# Favelinha, viela e o terreno da ponta
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 9.112 | chão, guia, muro de arrimo |
| `colisao` | 1.716 | `UCX_`; o chão usa a própria malha |
| `mata` | 94.884 | árvores, por cópia de 6 malhas |
| `predios` | 40.324 | casas e lojas |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- 93 casas de volume simples, para a Obra trocar. A viela sobe 9,5 m em 150 m. O terreno da ponta está vazio de propósito.
