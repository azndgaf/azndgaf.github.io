# Kit de fachada 2: dez lugares, do Grajaú à Faria Lima
**Só visto no Blender. Não abri na Unreal, não medi quadros e não passei a régua de luz.** Nada copiado: desenhado do zero sobre o tipo de prédio. Sem marca, nome nem número; a placa das lojas sai **vazia**, o nome é com a Marca.

## Como montar
Vale tudo o que está em `../kit-fachada/LEIA.md` (origem, encaixe, cor do vértice, colisão, `_longe`). As peças dos dois kits se misturam. O que muda:
- **Medida:** módulo de 2,70 ou 5,40, andar de 2,80. Fora da regra: `centro_loja` (3,40, igual ao `hall_antigo`), `bras_galpao` (5,60), `centro_topo` (1,63), `morumbi_entrada` (3,80) e `morumbi_muro` (3,20).
- **Loja fechada é fechada:** `centro_loja` e `bras_galpao` têm a porta de aço baixada. Para loja em que se entra, ponha a loja de verdade no módulo; não abra um vão com fundo preto.
- **Três andares:** o zero de `tres_entrada` é a soleira. Ela fica a 0,875 da calçada; a escada já desce cinco degraus e segue 1,30 abaixo, para ladeira.
- **Esquina:** ocupa 1,80 x 1,80 em chanfro. Encoste onde acaba a fachada da frente; a da rua do lado começa em (+1,80, +1,80), girada 90 graus. Serve para a esquina da direita; na da esquerda, comece a conta pela outra rua.
- **Morumbi:** a torre fica 9 m para dentro, com `predio_pilar` dos dois lados.
- **Paulista:** `paulista_saguao` tem 5,60 de altura; os andares começam ali. O vidro de verdade vai na Unreal com reflexo: `vidro_opaco` é o peitoril, `vidro_fume` a janela. O saguão **não é entrável**.
- **Periferia:** `periferia_escada` é entrável por fora: portãozinho parado, 16 degraus de 17,5 por 27, patamar a 2,80. Ela vai 6,12 m para dentro do lote e precisa dos vizinhos dos dois lados.
- **Praia:** a semente de `praia_andar` escolhe o que o morador fez da varanda (resto por 4). Só a semente 1 está no glTF; as outras três saem da fonte. Para o prédio torto, gire o **conjunto inteiro** de 0,5 a 2 graus, com o eixo no chão.
- **Morumbi:** `morumbi_casa` tem 15 m de frente e balança 1,80 para a frente; 9 m atrás do muro. A água é um plano parado.
- **Faria Lima:** `farialima_torre` é **uma peça só** (a quina inclina, não dá para empilhar). O saguão não é entrável. O **café é entrável**: vão de 1,80 na frente, sem folha; as luzes são suas, posições em `receitas.json`. O vidro `vidro_fl` é claro e meio espelhado: cor 86a4aa, metal 0,55, rugosidade 0,025, opacidade 0,66; `vidro_flo` é o peitoril (8fb0b4, metal 0,25); `vidro_fl2` só existe na versão de longe (4d6d76, metal 0,35); `vidro_limpo` (café) tem opacidade 0,13. `copa` mistura 22381c e 7f9a4a por `Col.R`, dois lados, e não balança ainda.
- Cores e bairros em `receitas.json`.

## Materiais novos
| nome | o que é |
|---|---|
| `aluminio_velho` | porta de aço pintada: material de `kit-portao`, `idade` 0,04 a 0,13, `acab` fosco |
| `letreiro` | chapa pintada, mesmo material, `idade` 0,02 |
| `granito` | mesmo material sem metal, cor 4b4744, `idade` 0 |
| `pintura2` | reboco da moldura, cor própria |
| `vidro_opaco` | 22343d, rugosidade 0,07, metal 0,35 |
| `lona` | listra: cor A ou B conforme `Col.R` (0 ou 1) |
| `pintura3` | reboco da guarda da praia, cor própria |
| `madeira2` | deck, 8a7a66 |
| `granito2` | canteiro, 6d6a66 |
| `pedra_lisa` | parede do saguão, 8a7a62 |
| `piscina`, `terra` | água 2f7f93 lisa; terra 33271d |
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
| `paulista_vidro` | pele de vidro, cada persiana numa altura | 122 | 28 |
| `paulista_aleta` | aleta de concreto dos anos 70, ar-condicionado aqui e ali | 630 | 74 |
| `paulista_saguao` | pé-direito duplo, coluna de granito, marquise; o fundo é parede de pedra a 4,20 m | 1002 | 78 |
| `paulista_coroa` | andar das máquinas, veneziana | 294 | 4 |
| `paulista_canteiro` | canteiro com banco corrido | 1008 | 30 |
| `periferia_comercio` | porta de aço, porta da casa, toldo, faixa para pintar o nome | 1314 | 56 |
| `periferia_sacada` | sacada de ferro com arco, parabólica | 2550 | 46 |
| `periferia_escada` | corredor com 16 degraus até a laje, portãozinho, varal | 942 | 192 |
| `placa_em_pe` | placa vazia saindo da parede | 156 | 10 |
| `praia_andar` | varanda em onda: cadeira, cortina de vidro, toldo ou rede, pela semente | 2026 | 46 |
| `praia_pilotis` | térreo solto, coluna em V, canteiro | 866 | 16 |
| `praia_topo` | mureta e pérgola | 442 | 2 |
| `morumbi_casa` | pedra e vidro embaixo, caixa de madeira em balanço, piscina | 10780 | 112 |
| `farialima_torre` | torre inteira: quina inclinada, jardim no 16º ao 18º andar, saguão, coroa | 42018 | 152 |
| `farialima_andar` | torre média: vidro inteiro e duas lâminas brancas | 142 | 42 |
| `farialima_arvore` | árvore de 7,50 m | 6294 | 30 |
| `farialima_banco` | banco em arco com canteiro no meio | 1958 | 10 |
| `farialima_cafe` | quiosque **entrável**: balcão, máquina, vitrine, mesas dentro e fora | 8672 | 120 |

**Não tem:** porta que abre, quebra, lateral e fundo. Pesadas: `morumbi_casa`, `morumbi_muro`, `morumbi_entrada` e `tres_escada`; Nanite ou uso contado.

Fonte: `campo/obra/palmeiral/kit-fachada/mais.py` e `mais2.py` (medida e semente por número), `foto_mais.py`. Fotos: `foto-bairros-sol.jpg`, `foto-bairros-noite.jpg`, `foto-bairros2-sol.jpg`, `foto-bairros2-noite.jpg` `foto-faria-lima.jpg` e as duas `perto-e-longe` (à direita, a versão de longe).
