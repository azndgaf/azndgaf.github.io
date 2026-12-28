# Base nova: Human Base Meshes 1.4.1, Blender Studio e comunidade

`base-realista.blend`, trazida pelo Victor em 28/12. Só as peças realistas do pacote. **Licença CC0** segundo a página do Blender; o crédito entra por gentileza.

| Peça | Faces | No nível mais alto |
|---|---|---|
| `GEO-body_female_realistic`, com olhos | 10.590 | 677.760 |
| `GEO-body_male_realistic`, com olhos | 10.590 | 677.760 |
| `GEO-head_animation_realistic` (malha boa para expressão) | 3.234 | 1 nível |
| `GEO-head_sculpting_realistic` | 3.300 | 1 nível |
| `Hand  - Realistic`, `Foot - Realistic`, `Eye`, `Jaw` (dentes e língua) | 820 a 5.058 | |
| `GEO-skeletion.*`, esqueleto inteiro, e `Skull - Realistic` | | guia de osso e de junta |

- O nome do osso vem escrito `skeletion` no original.
- **Homem e mulher têm o mesmo número de faces, mas só 75% das faces estão na mesma ordem e o UV difere em até 0,12.** Para misturar um corpo no outro, primeiro case os vértices.
- Altura: 1,64 e 1,69 m. Leve para as medidas do ANSUR II e do IBGE que vocês já têm.
- São a **base**, não o personagem: o rosto precisa virar gente nossa, assimétrica e brasileira. Ninguém pode reconhecer a malha do pacote.
- Falta nela: poro, veia, unha bem marcada, prega da junta, sobrancelha, cílio.
- Prova: `../prova/base-nova.jpg` (barro, sem textura, Cycles).

## Ajustes tirados das demonstrações de simulação (os arquivos não entram no jogo)
| Demonstração | Licença | O que serve |
|---|---|---|
| tecido com molas internas | CC0 | roupa: massa 0,3; tração e compressão 15; cisalhamento 5; dobra 0,5; qualidade 9; colisão 5, com a própria roupa ligada |
| almofada com pressão de ar | CC0 | sacola cheia, mochila, airbag, travesseiro, saco de lixo: tração 60; dobra 5; pressão 200 |
| corrente de elos | CC0 | corrente de portão e de cadeado, alambrado: vários corpos simples por elo, atrito 0,28 |
| cabelo com pente | CC BY 3.0, Andy Goralczyk | fio com 150 segmentos e colisão, para assentar o penteado antes de virar cartão. Se usar o arquivo, crédito obrigatório |
| líquido FLIP e APIC | sem licença no arquivo | não usar; simulação de líquido também não cabe no navegador |
