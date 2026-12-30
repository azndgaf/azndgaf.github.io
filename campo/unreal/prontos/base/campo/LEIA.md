# Campo de várzea e portaria das casas
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 1.943 | chão, guia, muro de arrimo |
| `colisao` | 36 | `UCX_`; o chão usa a própria malha |
| `mata` | 21.716 | árvores, por cópia de 6 malhas |
| `provisorio` | 360 | portaria simples, sai quando a da Obra chegar |
| `rua` | 520 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
