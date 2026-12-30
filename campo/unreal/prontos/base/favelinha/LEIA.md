# Favelinha, viela e o terreno da ponta
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 9.147 | chão, guia, muro de arrimo |
| `colisao` | 1.188 | `UCX_`; o chão usa a própria malha |
| `mata` | 673.097 | embaúba, jerivá, bananeira, moita e capim, por cópia |
| `predios` | 41.070 | casas e lojas |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- 93 casas de volume simples, para a Obra trocar. A viela sobe 9,5 m em 150 m. No fim, horta e galinheiro; a biqueira saiu daqui.
- **161 sibipirunas do Catálogo** em `bloco.json`, `arvores`: porte, x, y, z, giro em graus, escala e se tem cal (1) ou não (0). Usem `prontos/arvores/sibipiruna` com os três níveis. Sem elas a mata fica rala.
