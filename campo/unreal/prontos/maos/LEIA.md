# Mãos e corpo: curvas de alvo para IK
`maos-corpo.json`: 22 movimentos, 9 objetos com pega, a Magrela. **Feito e provado fora da Unreal**, num boneco nosso; o corpo das fotos é só figura de prova. Tudo escrito por nós, sem captura de ninguém. Fotos: `prova-magrela.jpg`, `prova-segurar.jpg`, `prova-arremessos.jpg`, `prova-troca-e-arma.jpg` (todas tiradas lendo o JSON).

## Ler
- **Metros; x frente, y direita, z cima** do ator (na Unreal, × 100). Origem no chão entre os pés; na Magrela, a origem dela.
- Cada canal é uma lista corrida, `amostras` × 1 ou × 3, espaçada por igual na `duracao`. `pedalar` e `pedalar_forte` andam com a **volta do pedal**, não com o relógio: 0 = pedal direito no alto. Ligue ao ângulo da `pedivela`; ela parou, a perna para (troque para `roda_livre`).
- **Peito** = meio entre os dois ombros, com o giro do tronco. `peito_p`, `peito_frente` e `peito_cima` dizem onde ele está. **`objeto_*` e `mao_*` são relativos ao peito.**
- `quadril_p` é o meio entre as juntas das coxas. `_r` = giro (+ direita), frente (+ curva), lado (+ pende para a direita), em graus. `tronco_r` soma ao quadril, repartido na coluna; `cabeca_r` é no ator, não soma.
- `pe_*_p` é o tornozelo; `ponta` + = calcanhar sobe.

## Ligar, nesta ordem
1. Quadril, coluna, pés e joelhos. 2. Ponha o objeto. 3. **Com `mao_*_presa` = 1, o alvo da mão sai do objeto:** `pegas.<objeto>.D` ou `.E` (`punho`, `dedos`, `palma`), aplicado no objeto já colocado. É isso que impede a mão de escorregar. Com menos de 1, use `mao_*_p`. 4. Cotovelo aponta para `mao_*_cotovelo` (*pole vector*). 5. Dedos: `dobra` em graus (base, meio, ponta), ou IK até `pontas`, que é onde cada dedo encosta. `mao_*_abre` = 1 é mão aberta.
- **Giro da mão: não use ângulo de Euler.** `dedos` vai do punho ao nó do dedo médio; `palma` sai da palma. Meça esses dois vetores no seu osso, em repouso, e guarde a diferença: assim a mão não vira ao contrário, que foi o erro da bicicleta.
- **Outro corpo:** multiplique o que é do peito por `braço dele / 0,557` (ombro ao punho) e quadril e pés por `perna / 0,796`. **Na Magrela não escale nada:** quem não alcança deita mais o tronco. Ela, de braço 0,493, precisou de mais 8 a 12 graus.

## Movimentos
| | |
|---|---|
| Magrela | `pedalar`, `pedalar_forte`, `roda_livre`, `pe_no_chao` (com ela tombada 6° para a esquerda). Guidão virou: a manopla gira com o `garfo` e leva a mão |
| Uma mão, em laço | maçã, garrafa, tijolo, saco. Com 4 kg o tronco já pende para o outro lado |
| Duas mãos, em laço | monitor, caixote, botijão. Quanto mais peso, mais o corpo recua e mais curta a respiração |
| Arremesso | `ombro` (maçã, garrafa), `lado` (tijolo, saco), `peito` (monitor), `baixo` (botijão) |
| Troca | `trocar_de_mao_garrafa`, 0,35 s, direita para esquerda; por 0,03 s as duas seguram |
| Arma longa | `arma_baixa`, `arma_sobe`, `arma_mira`, `arma_tiro` (recuo) |

- **Arremesso:** solte o objeto em `solta_em`, com `velocidade` (a conta do `PEGAR.md`) e na `direcao` da mira. A mão chega lá a essa velocidade de verdade. O armar, com botão segurado, é a parte antes do braço vir: pare nela e balance de leve. Use **física em passo fino ali**: a maçã anda 36 cm por quadro de 60.
- **Outro peso no mesmo jeito:** escolha o mais próximo e estique só o tempo antes de `solta_em`.
- Entre um movimento e outro, misture 0,12 a 0,20 s.

## O que não está bom ou não foi feito
- **O saco é duro** na curva e sai do corpo como um pêndulo rígido. Prenda pela alça e deixe a física pendurar.
- **Pulso no limite** ao empurrar o monitor (71°) e ao começar a troca (68°).
- **Arma:** é uma caixa genérica de 0,95 m; a coronha entra até 15 mm no capuz da figura. O indicador agora tem `dobra_dedo_fora` e `dobra_no_gatilho` na pega. Refaça as pegas quando houver a arma de verdade.
- Encosto que ainda entra: antebraço no caixote e botijão na coxa, 5 mm; dedo na garrafa durante a troca, 4 mm.
- **Ela:** com a arma baixa e subindo, faltam 3 cm para a mão esquerda chegar ao guarda-mão; aproxime a pega 3 cm. No resto ela alcança. Não conferi o contato de cada dedo dela.
- Pegar do chão, andar carregando, versão espelhada, pistola e trombada: `../maos2/`. **Sem:** recarregar.
- **Pedal da Magrela está colado na `pedivela`** e roda junto. Para a sola ficar no lugar, ele precisa ser objeto próprio, girando ao contrário (centro a 0,17 m do eixo, 0,125 m para o lado).

`fonte/`: as poses (`curvas.js`), o resolvedor da figura (`corpo.js`, `monta.js`) e a gravação (`json.js`).
