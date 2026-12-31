# Kit de portaria: do hall de 1955 à guarita de vidro
**Só visto no Blender. Não abri na Unreal, não medi quadros e não passei a régua de luz.** Nenhuma casa copiada: olhei as ruas no mapa para entender o tipo e desenhei do zero. Sem nome, marca nem número.

## Como montar
- Origem de cada peça: canto esquerdo de baixo, na face da parede. Encosta uma na outra e empilha.
- **Medida:** largura múltipla de 0,90 m, andar de 2,80 m. Fora da regra: `ipiranga_sobrado` (5,90 de altura, dois andares numa peça), `hall_antigo` (3,40), `jardins_muro` e `jardins_portao` (3,20), e o vão do kit de portões, que segue o portão.
- **Ladeira:** `embasamento` tem 0,90 de largura e desce 3 m a partir da soleira; repita na cor da casa e deixe a calçada cobrir. `embasamento_degraus` leva a gente até a porta. Vi numa rampa de 14%, não na de 20%. Em ladeira, o vaso de planta das peças de Heliópolis pode ficar no ar: tire a malha `folha` e `barro`.
- **Longe:** cada peça tem a irmã `_longe`, de 2 a 182 triângulos, mesma origem, mesmos materiais e sem colisão. Janela vira vão escuro.
- É **fachada**: não tem lateral, fundo nem laje de miolo. Em esquina ou lateral à vista, gire outra peça a 90 graus.
- Textura não vem no glTF. O material se chama `MI_kit_<matéria>`: `pintura`, `baiano`, `bloco` (textura `concreto`) e `pastilha` usam as `T_kit_muro_*` de `kit-portao/`; o ferro usa as `T_kit_ferro_*`. Contas no `LEIA.md` de lá. A cor é número.
- `Col`: R pé e quina (na folha e na telha, sorteia o tom), G sujeira, B água que escorre.
- Atrás da janela há vidro, cortina e um fundo escuro. **Não é cômodo de mentira.** Luz de janela acesa: atrás da cortina.
- Colisão `UCX_`: uma caixa na parede, mais as da sacada. A parede é cheia, janela não abre. Matéria no campo `superficie`. Miúdo (planta, câmera, ar) sem colisão.
- Nada aqui é de quebrar ainda.
- `gaiola` é a eclusa: a segunda porta só abre com a primeira fechada. As portas ainda estão paradas, na mesma malha.
- Não substitui a portaria principal do conjunto, que tem peça própria em `portaria-principal`.

| peça | perto | longe |
|---|---|---|
| `guarita` | 1332 | 40 |
| `gaiola` | 1076 | 10 |
| `gradil_vidro` | 1108 | 10 |
| `gradil_ferro` | 516 | 10 |
| `hall_antigo` | 2710 | 44 |
| `portao_garagem` | 752 | 14 |

Fonte: `campo/obra/palmeiral/kit-fachada/portaria.py`. Foto: `foto-portaria.jpg`.
