# Rua do Conjunto: comércio, ponte e portaria principal
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 9.038 | chão, guia, muro de arrimo |
| `colisao` | 840 | `UCX_`; o chão usa a própria malha |
| `mata` | 21.182 | árvores, por cópia de 6 malhas |
| `pintura` | 1.302 | faixa no asfalto |
| `predios` | 29.874 | casas e lojas |
| `provisorio` | 360 | portaria simples, sai quando a da Obra chegar |
| `rua` | 3.880 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- **Entram de verdade:** farmácia, padaria, barbearia, mercadinho, tabacaria e bar. O salão de cada um está vazio, 22,7 x 11,85 m, 3,20 m de altura, porta e giro em `bloco.json`. Piso no nível da calçada, sem degrau.
- Fachada funda: salão, tatuagem, loja de tudo e borracharia.
- Nome de loja é proposta minha, menos a Farmácia Anchieta.
