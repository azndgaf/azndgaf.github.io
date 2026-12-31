# Kit de portaria: do hall de 1955 à guarita de vidro
**Só visto no Blender. Não abri na Unreal, não medi quadros e não passei a régua de luz.** Nenhuma casa copiada: olhei as ruas no mapa para entender o tipo e desenhei do zero. Sem nome, marca nem número.

## Como montar
- Origem de cada peça: canto esquerdo de baixo, na face da parede. Encosta uma na outra e empilha.
- É **fachada**: não tem lateral, fundo nem laje de miolo. Em esquina ou lateral à vista, gire outra peça a 90 graus.
- Textura não vem no glTF. O material se chama `MI_kit_<matéria>`: `pintura`, `baiano`, `bloco` (textura `concreto`) e `pastilha` usam as `T_kit_muro_*` de `kit-portao/`; o ferro usa as `T_kit_ferro_*`. Contas no `LEIA.md` de lá. A cor é número.
- `Col`: R pé e quina (na folha e na telha, sorteia o tom), G sujeira, B água que escorre.
- Atrás da janela há vidro, cortina e um fundo escuro. **Não é cômodo de mentira.** Luz de janela acesa: atrás da cortina.
- Colisão `UCX_`: uma caixa na parede, mais as da sacada. A parede é cheia, janela não abre. Matéria no campo `superficie`. Miúdo (planta, câmera, ar) sem colisão.
- Nada aqui é de quebrar ainda.
- `gaiola` é a eclusa: a segunda porta só abre com a primeira fechada. As portas ainda estão paradas, na mesma malha.
- Não substitui a portaria principal do conjunto, que tem peça própria em `portaria-principal`.

| peça | triângulos |
|---|---|
| `guarita` | 1326 |
| `gaiola` | 1076 |
| `gradil_vidro` | 1210 |
| `gradil_ferro` | 568 |
| `hall_antigo` | 2704 |
| `portao_garagem` | 752 |

Fonte: `campo/obra/palmeiral/kit-fachada/portaria.py`. Foto: `foto-portaria.jpg`.
