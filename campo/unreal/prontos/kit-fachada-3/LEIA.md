# Kit de fachada 3: Mooca, anos 90, conjunto, neoclássico e torre nova
**Só visto no Blender. Não abri na Unreal, não medi quadros e não passei a régua de luz.** Nada copiado; sem marca, nome nem número.

Vale tudo de `../kit-fachada/LEIA.md` (origem, encaixe, cor do vértice, `_longe`). As peças dos três kits se misturam. O que muda:
- **Entra por fora:** `noventa_garagem` tem garagem de verdade, 4,60 de fundo, e `conjunto_escada` tem dois lances de degrau de 17,5 x 28 com colisão degrau a degrau. Não testei subir andando.
- **Fora da medida:** `mooca_terrea` 4,40 de altura; `noventa_andar` 3,00; `neo_terreo` 4,20; `conjunto_topo` 0,90.
- `torre_varanda` avança 1,80 e vai com `torre_miolo` dos lados. A semente muda quanto do vidro da varanda está fechado.
- Materiais novos: `ardosia` (telha escura, tom sorteado em `Col.R`), `ceramica` (piso da garagem), `galvanizado` (caixa de luz).
- **Vidro que quebra:** em `cacos/<peça>.gltf`. Cada pano de vidro é um nó solto na peça; no tiro, esconda o nó `<peça>_<pano>` e ligue os cacos `<pano>__caco_NN`, já no lugar, com o meio como pivô. O JSON diz o peso de cada um e quais ficam presos no quadro (`fica_no_quadro`). Vidro fumê (guarita) não quebra, de propósito.

| peça | perto | longe | cacos |
|---|---|---|---|
| `mooca_terrea` | 1982 | 88 | 48 |
| `noventa_garagem` | 1184 | 52 | 20 |
| `noventa_andar` | 9614 | 60 | 93 |
| `conjunto_andar` | 1416 | 38 | 44 |
| `conjunto_escada` | 364 | 220 | - |
| `conjunto_topo` | 140 | 12 | - |
| `neo_andar` | 1164 | 24 | 24 |
| `neo_terreo` | 808 | 94 | 30 |
| `neo_topo` | 598 | 32 | 16 |
| `torre_varanda` | 1690 | 74 | 179 |
| `torre_miolo` | 448 | 44 | 20 |

Fonte: `campo/obra/palmeiral/kit-fachada/leva3.py`. Cores em `receitas.json`. Fotos: `foto-ruas-sol.jpg`, `foto-ruas-noite.jpg`.
