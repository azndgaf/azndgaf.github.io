# Estação Palmeiral, corte e trilho
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 3.000 | chão, guia, muro de arrimo |
| `colisao` | 1.368 | `UCX_`; o chão usa a própria malha |
| `estacao` | 22.854 | trilho, plataforma, escada, cobertura |
| `mata` | 519.730 | embaúba, jerivá, bananeira, moita e capim, por cópia |
| `rua` | 14.648 | poste, fio, guarda-corpo |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- A rua passa 7,2 m acima do trilho. Duas escadas de 2,4 m descem da rua até as plataformas. **Falta:** catraca, bilheteria, elevador e o trem.
- **90 sibipirunas do Catálogo** em `bloco.json`, `arvores`: porte, x, y, z, giro em graus, escala e se tem cal (1) ou não (0). Usem `prontos/arvores/sibipiruna` com os três níveis. Sem elas a mata fica rala.
