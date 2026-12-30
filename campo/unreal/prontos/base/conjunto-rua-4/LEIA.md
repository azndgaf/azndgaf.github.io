# A rua da casa dele
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 3.160 | chão, guia, muro de arrimo |
| `colisao` | 1.644 | `UCX_`; o chão usa a própria malha |
| `mata` | 2.697 | embaúba, jerivá, bananeira, moita e capim, por cópia |
| `predios` | 40.128 | casas e lojas |
| `rua` | 1.780 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- **Casa 14 (`sobrado_077`):** aqui só tem fundo, telhado de trás e quintal. Ponham `prontos/palmeiral-frente` inteiro em **[117.446, 10.5, -184.648]**, giro de **194.0 graus** em Y, menos `vizinhos` e `vizinhanca`, e escondam o nó `chao_14_sai`. A sala entra pelo `encaixe.json` de lá.
- Rua plana nos 6 m da frente: o portão, o pátio e a rua ficam no mesmo nível.
