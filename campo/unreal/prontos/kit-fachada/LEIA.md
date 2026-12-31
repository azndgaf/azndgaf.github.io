# Kit de fachada: do Jardins a Heliópolis
**Só visto no Blender. Não abri na Unreal, não medi quadros e não passei a régua de luz.** Nenhuma casa copiada: olhei as ruas no mapa para entender o tipo e desenhei do zero. Sem nome, marca nem número.

## Como montar
- Origem de cada peça: canto esquerdo de baixo, na face da parede. Encosta uma na outra e empilha.
- **Medida:** largura múltipla de 0,90 m, andar de 2,80 m. Fora da regra: `ipiranga_sobrado` (5,90 de altura, dois andares numa peça), `hall_antigo` (3,40), `jardins_muro` e `jardins_portao` (3,20), e o vão do kit de portões, que segue o portão.
- **Ladeira:** `embasamento` tem 0,90 de largura e desce 3 m a partir da soleira; repita na cor da casa e deixe a calçada cobrir. `embasamento_degraus` leva a gente até a porta. Vi numa rampa de 14%, não na de 20%. Em ladeira, o vaso de planta das peças de Heliópolis pode ficar no ar: tire a malha `folha` e `barro`.
- **Longe:** cada peça tem a irmã `_longe`, de 2 a 182 triângulos, mesma origem, mesmos materiais e sem colisão. Janela vira vão escuro.
- Cada peça é só a **fachada**. Lateral, fundo e laje são peças do `kit-fachada`; esquina em chanfro está no `kit-fachada-2`.
- Textura não vem no glTF. O material se chama `MI_kit_<matéria>`: `pintura`, `baiano`, `bloco` (textura `concreto`) e `pastilha` usam as `T_kit_muro_*` de `kit-portao/`; o ferro usa as `T_kit_ferro_*`. Contas no `LEIA.md` de lá. A cor é número.
- `Col`: R pé e quina (na folha e na telha, sorteia o tom), G sujeira, B água que escorre.
- Atrás da janela há vidro, cortina e um fundo escuro. **Não é cômodo de mentira.** Luz de janela acesa: atrás da cortina.
- Colisão `UCX_`: uma caixa na parede, mais as da sacada. A parede é cheia, janela não abre. Matéria no campo `superficie`. Miúdo (planta, câmera, ar) sem colisão.
- **Vidro que quebra:** em `cacos/<peça>.gltf`. Cada pano de vidro é um nó solto na peça; no tiro, esconda o nó `<peça>_<pano>` e ligue os cacos `<pano>__caco_NN`, já no lugar, com o meio como pivô. O JSON diz o peso de cada um e quais ficam presos no quadro (`fica_no_quadro`). Vidro fumê (guarita) não quebra, de propósito.
- **Fechar a caixa:** `lateral_cega`, `lateral_janelinha`, `fundo_area` e `laje_topo`. Lado direito: gire 90 graus (no plano visto de cima, anti-horário), origem no canto direito da frente. Esquerdo: gire ao contrário, origem no canto do fundo.
- `receitas.json` diz o que combina com o quê em cada bairro, com as cores.
- Pesadas: `jardins_muro` (hera folha a folha) e `ipiranga_sobrado` (telha e palheta). Nanite, ou uso contado.
- `ipiranga_sobrado` tem versão com platibanda em degrau, sem telhado à vista: na fonte, `platibanda=True`. Medida, semente e quantas janelas também mudam lá.

| peça | perto | longe | cacos |
|---|---|---|---|
| `predio_quarto` | 574 | 14 | 22 |
| `predio_servico` | 884 | 26 | 13 |
| `predio_sacada_parede` | 716 | 24 | 24 |
| `predio_sacada_grade` | 1204 | 24 | 24 |
| `predio_sacada_vidro` | 874 | 32 | 24 |
| `predio_pilar` | 28 | 2 | - |
| `predio_topo` | 128 | 2 | - |
| `predio_pilotis` | 98 | 24 | - |
| `casa_janelas` | 1140 | 26 | 35 |
| `casa_balaustre` | 3246 | 46 | 40 |
| `casa_laje` | 884 | 24 | - |
| `embasamento` | 44 | 2 | - |
| `embasamento_degraus` | 72 | 60 | - |
| `jardins_muro` | 14390 | 4 | - |
| `jardins_portao` | 1312 | 182 | - |
| `jardins_casa` | 2298 | 14 | 48 |
| `ipiranga_sobrado` | 10358 | 92 | 60 |
| `ipiranga_mureta` | 3534 | 30 | - |
| `heliopolis_terreo` | 1368 | 56 | 17 |
| `heliopolis_andar` | 898 | 26 | 29 |
| `heliopolis_cobertura` | 1416 | 24 | - |
| `lateral_cega` | 60 | 2 | - |
| `lateral_janelinha` | 452 | 14 | 11 |
| `fundo_area` | 298 | 24 | - |
| `laje_topo` | 12 | 10 | - |

Fonte: `campo/obra/palmeiral/kit-fachada/`. Fotos: `foto-ruas-sol.jpg`, `foto-vila-e-noite.jpg`.
