# Kit de fachada: do Jardins a Heliópolis
**Só visto no Blender. Não abri na Unreal, não medi quadros e não passei a régua de luz.** Nenhuma casa copiada: olhei as ruas no mapa para entender o tipo e desenhei do zero. Sem nome, marca nem número.

## Como montar
- Origem de cada peça: canto esquerdo de baixo, na face da parede. Encosta uma na outra e empilha.
- É **fachada**: não tem lateral, fundo nem laje de miolo. Em esquina ou lateral à vista, gire outra peça a 90 graus.
- Textura não vem no glTF. O material se chama `MI_kit_<matéria>`: `pintura`, `baiano`, `bloco` (textura `concreto`) e `pastilha` usam as `T_kit_muro_*` de `kit-portao/`; o ferro usa as `T_kit_ferro_*`. Contas no `LEIA.md` de lá. A cor é número.
- `Col`: R pé e quina (na folha e na telha, sorteia o tom), G sujeira, B água que escorre.
- Atrás da janela há vidro, cortina e um fundo escuro. **Não é cômodo de mentira.** Luz de janela acesa: atrás da cortina.
- Colisão `UCX_`: uma caixa na parede, mais as da sacada. A parede é cheia, janela não abre. Matéria no campo `superficie`. Miúdo (planta, câmera, ar) sem colisão.
- Nada aqui é de quebrar ainda.
- `receitas.json` diz o que combina com o quê em cada bairro, com as cores.
- Pesadas: `jardins_muro` (hera folha a folha) e `ipiranga_sobrado` (telha e palheta). Nanite, ou uso contado.
- `ipiranga_sobrado` tem versão com platibanda em degrau, sem telhado à vista: na fonte, `platibanda=True`. Medida, semente e quantas janelas também mudam lá.

| peça | triângulos |
|---|---|
| `predio_quarto` | 582 |
| `predio_servico` | 904 |
| `predio_sacada_parede` | 722 |
| `predio_sacada_grade` | 1210 |
| `predio_sacada_vidro` | 880 |
| `predio_pilar` | 16 |
| `predio_topo` | 146 |
| `predio_pilotis` | 110 |
| `casa_janelas` | 1170 |
| `casa_balaustre` | 3462 |
| `casa_laje` | 892 |
| `jardins_muro` | 16256 |
| `jardins_portao` | 1184 |
| `jardins_casa` | 2360 |
| `ipiranga_sobrado` | 9746 |
| `ipiranga_mureta` | 3212 |
| `heliopolis_terreo` | 1330 |
| `heliopolis_andar` | 858 |
| `heliopolis_cobertura` | 1408 |

Fonte: `campo/obra/palmeiral/kit-fachada/`. Fotos: `foto-ruas-sol.jpg`, `foto-vila-e-noite.jpg`.
