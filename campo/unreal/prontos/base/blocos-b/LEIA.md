# Os oito blocos B
Base andável, lugar inventado. Metros, Y para cima, x leste, z sul; origem no zero de `campo/palmeiral/planta/conjunto.json` (planta x, y vira x, -z). **Todos os blocos entram na mesma origem.** Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**.

| Arquivo | Triângulos | O que é |
|---|---|---|
| `chao` | 4.000 | chão, guia, muro de arrimo |
| `colisao` | 40.536 | `UCX_`; o chão usa a própria malha |
| `escadas` | 21.072 | escadas, iguais em todos |
| `ferro` | 113.280 | guarda-corpo |
| `garagem` | 63.799 | cobertura e vaga pintada |
| `janelas` | 348.378 | janelas e grades, por cópia |
| `patio` | 6.138 | viela, vasos, ralo |
| `plantas` | 107.908 | jardim do pátio e da garagem |
| `portas` | 104.700 | portas e números |
| `predio` | 107.210 | lâminas, letreiro |
| `vida` | 28.102 | varal, ar-condicionado, lâmpada, coisa de patamar |

- **Base Color vezes Vertex Color.** Texturas em `exporta/`, `prontos/palmeiral-frente/` e `../conjunto-comum/`: não mudem de lugar.
- Peças, giro, dono e luzes em `bloco.json`.
- **Nenhum repete:** par de cores, varal, ar, grade, porta e planta mudam por bloco. Escada, ferro, cobertura e colisão são a mesma malha em todos: usem instância.
- Medidas da escada e do pátio em `../bloco-b7/LEIA.md`. Lugar, giro e cores em `pecas`.
- **Parede:** `painel` é uma prancha de 16 placas, com o escorrido no lugar de cada peitoril; a lasca é malha recortada, só em rodapé, quina, peitoril e junta. O rolo e o reboco são da biblioteca de Materiais.
- `patio` e `chao` trazem piso de pátio e viela; o resto do chão está em `../conjunto-blocos-b/`.
