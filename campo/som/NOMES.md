# Nomes combinados: motor quebrando, vidro, fogo, pneu, chão e cidade viva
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
| `escape` | ronco aberto e estouros ao aliviar | `escape-furado`, `escape-estouro` | `est.tanque` abaixo de .95 (pancada por baixo, atrás) |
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
`pneu-estoura` quando `est.pneu[i]` cai mais de .5 de uma vez ou `{ tipo: 'pneu', x, y, z, f, roda }`; `pneu-esvazia` enquanto murcha devagar; `pneu-murcho` rodando vazio. No calor, quem decide a hora é o Dano.

## 5. Chão: os nomes de `campo/fisica/terreno.js`, mais os que o pedido novo criou
A roda diz o piso em `dirigir.estado.rodas[i].piso`; o pé usa `window.__pisoEm(x, z)`, que devolve o nome. Peço à **Obra** ou à **Física** essa função. Sem ela, uso calçada, grama do Trianon e poça, como hoje.
| Nome | Passo | Pneu |
|---|---|---|
| `asfalto`, `remendo`, `faixa` | concreto | asfalto |
| `concreto` | concreto | asfalto, com `baque-junta` |
| `calcada`, `mosaico`, `cimento`, `bloco`, `placa`, `tatil` | calçada | asfalto |
| `ladrilho`, `granito`, `caco`, `miracema` | `passo-ladrilho` | asfalto |
| `paralelepipedo` | calçada | `pneu-paralelo` |
| `terra` | brita baixa | `pneu-terra` |
| `areia` | brita | `pneu-terra` |
| `grama` | grama | `pneu-terra` baixo |
| `metal` | calçada | `baque-tampa` |
| `lama`, `poca`, `madeira`, `brita` | os que já existem | `pneu-molhado` na poça |
Por cima do piso: `folha` toca `passo-folha` e `vidro` toca `passo-caco`; mande `{ piso, sobre }` se tiver.

## 6. Cidade viva (Sistemas)
Leio `cidade.rotina.lugares` (`tipo`, `x`, `z`, `abre`, `fecha`), a ladeira e `vendedores`. Se preferirem mandar na hora exata, ponham em `eventos()`: `{ tipo: 'porta_aco', x, z, abre: true }`, `{ tipo: 'camelo', x, z, monta: true }`, `{ tipo: 'pombos', x, z, n }`. O aviso de vocês vale mais que a minha conta.
| Vida | Som |
|---|---|
| porta de aço, na hora de abrir e de fechar | `porta-aco-sobe`, `porta-aco-desce` |
| camelô montando, vendendo, desmontando | `camelo-monta`, `camelo-gente` |
| pombo no chão e em revoada | `pombo-arrulha`, `pombo-voa` |
| bar, boteco e lanchonete | `bar-gente`, `bar-radio` |
| resto | `gari-varre`, `caminhao-lixo`, `cachorro`, `papel-vento`, `pinga-ar` |
