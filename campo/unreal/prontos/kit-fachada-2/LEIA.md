# Kit de fachada 2: Centro, três andares, Brás, Morumbi e esquina
**Só visto no Blender. Não abri na Unreal, não medi quadros e não passei a régua de luz.** Nada copiado: desenhado do zero sobre o tipo de prédio. Sem marca, nome nem número; a placa das lojas sai **vazia**, o nome é com a Marca.

## Como montar
Vale tudo o que está em `../kit-fachada/LEIA.md` (origem, encaixe, cor do vértice, colisão, `_longe`). As peças dos dois kits se misturam. O que muda:
- **Medida:** módulo de 2,70 ou 5,40, andar de 2,80. Fora da regra: `centro_loja` (3,40, igual ao `hall_antigo`), `bras_galpao` (5,60), `centro_topo` (1,63), `morumbi_entrada` (3,80) e `morumbi_muro` (3,20).
- **Loja fechada é fechada:** `centro_loja` e `bras_galpao` têm a porta de aço baixada. Para loja em que se entra, ponha a loja de verdade no módulo; não abra um vão com fundo preto.
- **Três andares:** o zero de `tres_entrada` é a soleira. Ela fica a 0,875 da calçada; a escada já desce cinco degraus e segue 1,30 abaixo, para ladeira.
- **Esquina:** ocupa 1,80 x 1,80 em chanfro. Encoste onde acaba a fachada da frente; a da rua do lado começa em (+1,80, +1,80), girada 90 graus. Serve para a esquina da direita; na da esquerda, comece a conta pela outra rua.
- **Morumbi:** a torre fica 9 m para dentro, com `predio_pilar` dos dois lados.
- Cores e bairros em `receitas.json`.

## Materiais novos
| nome | o que é |
|---|---|
| `aluminio_velho` | porta de aço pintada: material de `kit-portao`, `idade` 0,04 a 0,13, `acab` fosco |
| `letreiro` | chapa pintada, mesmo material, `idade` 0,02 |
| `granito` | mesmo material sem metal, cor 4b4744, `idade` 0 |
| `pintura2` | reboco da moldura, cor própria |
| `pedra` | cor entre dois tons, sorteada por lasca em `Col.R`, rugosidade 0,86 |

| peça | o que tem | perto | longe |
|---|---|---|---|
| `centro_loja` | porta de aço baixada, barra de granito, placa vazia com dois refletores | 736 | 24 |
| `centro_andar` | porta-janela, sacada de ferro batido, sobreverga | 2752 | 44 |
| `centro_topo` | cimalha com dentículo e balaústre | 1542 | 22 |
| `centro_brise` | fita de vidro atrás de lâmina de concreto | 618 | 74 |
| `tres_entrada` | escada de cinco degraus, marquise, porta de ferro, medidores | 1336 | 86 |
| `tres_escada` | cobogó redondo de piso a teto | 4918 | 20 |
| `tres_janela` | janela com grade barriguda | 1120 | 14 |
| `bras_galpao` | porta de 3,40, vitrô basculante com vidro remendado | 2172 | 190 |
| `bras_empena` | frontão com óculo, para dois galpões | 472 | 4 |
| `morumbi_muro` | canjiquinha lasca por lasca, jardim em cima | 7692 | 4 |
| `morumbi_entrada` | portão de ripa, porta de vidro, marquise de 1,90 | 5252 | 46 |
| `morumbi_torre` | varanda em arco de ponta a ponta | 1958 | 74 |
| `esquina_loja` | chanfro | 736 | 24 |
| `esquina_andar` | chanfro | 2774 | 44 |
| `esquina_topo` | chanfro | 1418 | 22 |
| `esquina_brise` | chanfro | 378 | 74 |

**Não tem:** porta que abre, quebra, lateral e fundo. Pesadas: `morumbi_muro`, `morumbi_entrada` e `tres_escada`; Nanite ou uso contado.

Fonte: `campo/obra/palmeiral/kit-fachada/mais.py` (medida e semente por número) e `foto_mais.py`. Fotos: `foto-bairros-sol.jpg`, `foto-bairros-noite.jpg` e `foto-perto-e-longe.jpg` (à direita, a versão de longe).
