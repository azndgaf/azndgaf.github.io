# Nomes combinados: motor quebrando, vidro, fogo, pneu, chão e cidade viva
**O Dano já escreve `c.mec.sintoma` (os nove) e `c.mec.fogo = { q, onde }`** (`carros/visor/mecanica.js`). Conferido nos dois sentidos em `teste/quebra.mjs`. `cilindro` = .5 é um cilindro morto, 1 são dois; no ouvido os dois viram uma explosão a menos em cada quatro.
Quem manda no estado é o dono do sistema; o Som só lê. **Campo que não existir, eu deduzo do que já há no jogo (última coluna).** Ninguém precisa esperar ninguém.
Quem lê é `campo/som/jogo/quebra.js` e `campo/som/jogo/vida.js`, ligados pelo mesmo `ligar-som.mjs`.

## 1. Motor: `c.mec.sintoma` (Dano escreve, de 0 a 1, contínuo, nunca barra única)
| Campo | O que se ouve | Som | Enquanto o campo não existe |
|---|---|---|---|
| `correia` | chiado que sobe com o giro, pior ao acelerar e com o volante esterçado | `correia-chia` | `est.bateria` entre .95 e .4 |
| `biela` | batida metálica no compasso do giro, mais forte com carga | `biela-bate` | `est.nivelOleo` abaixo de .45 e `est.motor` abaixo de .6 |
| `cilindro` | uma explosão a menos a cada quatro, sempre a mesma | o próprio motor, falhando | `efeito.falha` |
| `fervura` | água borbulhando sob o capô; continua com o motor desligado | `agua-ferve` | `est.temp` de 104 a 122 com água |
| `vapor` | chiado de pressão | `vapor-radiador` | `efeito.fumaca` do tipo `vapor` |
| `escape` | ronco aberto e estouros ao aliviar | `escape-furado-lenta` até 1.250 giros, `escape-furado` acima de 1.900, `escape-estouro` ao aliviar | `est.tanque` abaixo de .95 (pancada por baixo, atrás) |
| `escapeCaido` | cano arrastando | `escape-arrasta` | `escape` acima de .8 |
| `cambio` | arranhada na troca | `cambio-arranha` | `est.cambio` abaixo de .7 |
| `direcao` | roda raspando na lata | `roda-raspa` | maior `est.toe`, acima de 6 graus |

Passagens de estado, tocadas uma vez: motor que funde (`est.morto`), `motor-trava`; partida com bateria fraca, `partida-nao-pega`.

## 2. Vidro (Dano empurra em `dirigir.sons`)
`{ tipo: 'vidro', x, y, z, f, lam, est, peca }`. `lam: true` é laminado. `est`: 1 trincou, 2 a trinca cresceu, 3 cedeu. Sem `lam`, eu trato como temperado, que é o que o `solta.js` manda hoje. O para-brisa eu também percebo sozinho, pela lista `c.pecas.vF.trin`.
| Caso | Som |
|---|---|
| laminado trinca / cresce / cede | `vidro-lam-trinca`, `vidro-lam-cresce`, `vidro-lam-cede` |
| temperado estoura, e os grãos caem | `vidro-temp-estoura`, `vidro-graos` |
| vento e rua entrando | `vento-janela`, pela soma de `c.vidroAberto` (0 a 1). Sem o campo, conto as peças de vidro com `est === 3` |

## 3. Fogo: `c.mec.fogo = { q, onde }`, q de 0 a 1 (Dano)
`fogo-pega` uma vez; `fogo-pequeno` até .35, `fogo-medio` de .2 a .75, `fogo-grande` de .55 em diante, cruzando. Sem o campo, `efeito.fogo` cresce sozinho em 75 s. Fogo fora de carro: `dirigir.fogos = [{ x, y, z, q }]`. Extintor: `{ tipo: 'extintor', x, y, z, f }` com `f` em segundos.

## 4. Pneu (Dano e Física)
`pneu-estoura` quando `est.pneu[i]` cai mais de .5 de uma vez ou `{ tipo: 'pneu', x, y, z, f, roda }`; `pneu-esvazia` enquanto murcha devagar; `pneu-murcho` rodando vazio; `aro-asfalto` quando a banda acaba ou a roda sai. No calor, quem decide a hora é o Dano.

## 5. Chão: os 24 nomes de `campo/fisica/pisos.js`, os do `terreno.js` e as camadas de sujeira
Ligado (28/12): a roda lê `estado.rodas[i].piso`; o pé, e a roda sem piso, usam `window.__pisoEm(x, z)` se a Física criar, senão `obra.chao.piso(x, z)` da Obra, na Paulista e na Augusta. Emenda de placa: `V.sai.junta` da Física. Sem nada disso, uso calçada, grama do Trianon e poça.
| Nome | Passo | Pneu |
|---|---|---|
| `asfalto`, `remendo`, `faixa` | concreto | asfalto |
| `concreto` | concreto | asfalto, com `baque-junta` |
| `calcada`, `mosaico`, `cimento`, `bloco`, `placa`, `tatil` | calçada | asfalto |
| `ladrilho`, `granito`, `caco`, `miracema` | `passo-ladrilho` | asfalto |
| `paralelepipedo` | calçada | `pneu-pedra` (mosaico, miracema, intertravado, tátil e caco: 45%; asfalto jacaré: 22%) |
| `terra` | brita baixa | `pneu-areia` |
| `areia` | brita | `pneu-areia` |
| `grama` | grama | `pneu-areia` a 40% |
| `metal` | calçada | `baque-tampa` |
| `lama`, `poca`, `madeira`, `brita` | os que já existem | `pneu-molhado` na poça |
Por cima do piso: `folha` toca `passo-folha` e `vidro` toca `passo-caco`; mande `{ piso, sobre }` se tiver.

## 6. Cidade viva (Sistemas)
Leio `cidade.rotina.lugares` (`tipo`, `x`, `z`, `abre`, `fecha`), a ladeira e `vendedores`. Se preferirem mandar na hora exata, ponham em `eventos()`: `{ tipo: 'porta_aco', x, z, abre: true }`, `{ tipo: 'camelo', x, z, monta: true }`, `{ tipo: 'pombos', x, z, n }`. O aviso de vocês vale mais que a minha conta.
| Vida | Som |
|---|---|
| porta de aço, na hora de abrir e de fechar | `porta-aco-sobe`, `porta-aco-desce` |
| camelô montando, vendendo, desmontando | `camelo-monta`, `camelo-mexe` |
| pombo no chão e em revoada | `pombo-arrulha`, `pombo-voa` |
| bar, boteco e lanchonete | `bar-gente`, `bar-radio` |
| resto | `gari-varre`, `caminhao-lixo`, `cachorro`, `papel-vento`, `pinga-ar` |

## 7. Mão, porta e corpo no carro (Animação, Física, Dano)
Quem lê é `jogo/contato.js`. **A porta eu não espero avisar:** leio o ângulo dela em `c.pecas['portaF-1'].a`. Abriu, toca borracha e rangido; fechou, toca a batida, mais forte quanto mais rápida. De dentro do carro toca a versão de dentro. Época: carro até 2005 é `antiga`, depois `moderna` (campo `porta` em `carros-som.json`).
O resto vem de `window.__tomar.eventos`. Para um contato novo, empurre `{ tipo }` ali **no quadro em que a pele encosta**:
| `tipo` | Som | Já chega hoje |
|---|---|---|
| `macaneta` | `porta-macaneta-antiga` ou `-moderna` | sim |
| `cabeca_volante`, `testa_volante` | `testa-volante` | sim |
| `buzina` com `extra` em segundos | a buzina daquele carro, presa pelo tempo | sim |
| `puxa` | `roupa-agarra` | sim |
| `soco`, `cai`, `empurra`, `marcha` | `soco`, `impacto-corpo`, `mao-pega`, `cambio` | sim |
| `troca_mao`, `mao_aro` | `mao-pega` | leio `motoristas.eu().trocas` |
| `mao_escorrega`, `aperta_aro` | `mao-aro`, `mao-aperta` | deduzo do giro e do freio |
| `tapa_painel`, `soco_painel` | `mao-painel` | não |
| `cinto_puxa`, `cinto_fivela`, `cinto_solta`, `cinto_recolhe` | mesmo nome com hífen | não |
| `freio_mao_puxa`, `freio_mao_solta`, `mao_porta` | idem, e `mao-pega` | não |

Batida no meu carro (`dirigir.sons`, `f` em m/s): até 8 km/h nada; até 15, mão firme; acima, a mão escorrega; com `c.semCinto = true`, testa no aro.

## 8. Loja, chuva e gente
`window.__interiores.aqui`: dentro de loja a rua abafa, e volta conforme `frac` da peça `rua*` de `A.casa.partes`. Guarda-chuva: `people.mov[i].gcQ`. Sapato pela roupa: `avatares[i].uso`. Banca: `obra.vida.aoMover`.
