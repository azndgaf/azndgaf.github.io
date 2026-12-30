# Rua do Conjunto: comércio, ponte e portaria principal
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 8.267 | chão, guia, muro de arrimo |
| `colisao` | 636 | `UCX_`; o chão usa a própria malha |
| `mata` | 143.217 | embaúba, jerivá, bananeira, moita e capim, por cópia |
| `pintura` | 1.286 | faixa no asfalto |
| `predios` | 15.680 | casas e lojas |
| `provisorio` | 360 | portaria simples, sai quando a da Obra chegar |
| `rua` | 3.040 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- **Entram de verdade:** farmácia, padaria, barbearia, mercadinho, tabacaria e bar. O salão de cada um está vazio, 22,7 x 11,85 m, 3,20 m de altura, porta e giro em `bloco.json`. Piso no nível da calçada, sem degrau.
- Fachada funda: salão, tatuagem, loja de tudo e borracharia.
- Nome de loja é proposta minha, menos a Farmácia Anchieta.
- **13 sibipirunas do Catálogo** em `bloco.json`, `arvores`: porte, x, y, z, giro em graus, escala e se tem cal (1) ou não (0). Usem `prontos/arvores/sibipiruna` com os três níveis. Sem elas a mata fica rala.
