# A mão na mixa
Seis momentos, dele e dela: `maos-mixa-ele.json` e `maos-mixa-ela.json`. **Feito e provado fora da Unreal**, no nosso boneco, com as peças de `../fechadura/` (as três fechaduras e a `mixa.glb`). Animação nossa, sem captura. É encenação: o gesto não ensina a abrir fechadura, e assim fica.
Fotos: `prova-ele.jpg`, `prova-ela.jpg` (peças de verdade, mão lida do JSON) e `prova-tempo.jpg` (corpo inteiro no tempo).

## Eixos
- Metros. **x entra na porta, y para a direita de quem olha, z para cima.** `mao_*` parte do **eixo do miolo na face da porta**, o mesmo zero das peças. `quadril_p` e `pe_*_p` partem do chão, embaixo dele.
- Miolo a **0,918 m** do chão. Dobradiça 74 cm à esquerda, porta de 80 cm: medida minha, confira.
- **Ângulo do cabo:** 0 embaixo, + direita, − esquerda. Do `mixa.js`: `angulo − 90`.
- `mao_dedos` e `mao_palma` dizem para onde os dedos e a palma apontam. `pe_*_r` = giro e ponta. O resto é como em `../maos/LEIA.md`.

## Os momentos
| Momento | Como toca |
|---|---|
| **chegar** 1,15 s | De pé para um joelho no chão. A mixa encosta em `encosta`. Acaba no ângulo 0 |
| **procurar** | Não tem tempo: `procurar.canais` é uma tabela de 5 em 5 graus. Misture as duas linhas vizinhas |
| **forçar** | A mesma tabela, no ângulo `cabo`, mais `soma_com_forca_1` × força |
| **quebrar** 1,25 s | Parte de força 1. Acaba com a mão recuada, segurando o resto da mixa |
| **abrir** 2,65 s | Parte de força 1. Larga a mixa em `larga_a_mixa`, pega a maçaneta, empurra e entra |
| **desistir** 1,35 s | Tira a mixa e fica de pé, com ela na mão |

- **Forçar:** força de 0 a 1 = tempo forçando ÷ tempo até quebrar. `cabo = ângulo − 14 × força + tremor`. A **ponta** da mixa fica no ângulo; só o cabo anda, e o arame entorta entre os dois.
- **Tremor de músculo:** `curva[t] × (0,03 + 0,42 × força²)` graus, laço de 4 s: uns 8 picos por segundo, nunca iguais, até 0,7 mm na mão. Move cabo e mão **juntos**. Não troque por seno.
- **Quebrar, abrir e desistir** têm 13 versões, de 15 em 15 graus: um *Blend Space 1D* com o ângulo. Em `abrir`, até `larga_a_mixa` a mão vem da **tabela**, no `cabo`. A porta e a maçaneta obedecem às curvas `porta` e `maca`, em graus.
- **Cada fechadura** (tabela `fechadura`): some `soma_no_x_da_mao` ao x de `mao_p`, menos em `abrir`, que tem um clipe por fechadura (`abrir`, `abrir_reforcada`, `abrir_multiponto`).
- **Trocou de momento:** as emendas casam em menos de 0,4 mm. Não precisa de transição.

## Ligar
1. Quadril, coluna, pés, joelhos. 2. IK da mão direita até `mao_p`, virada por `mao_dedos` e `mao_palma`; cotovelo por `cotovelo`. 3. Dedos: `dobra` em graus, na ordem de `dobra_ordem`. 4. **Em outra mão, acerte por contato:** `procurar.pontas` diz onde polegar, indicador e médio encostam no cabo, em cada ângulo. O polegar toca com a **polpa**, unha para fora.
- A mão esquerda descansa no joelho da frente: não está no JSON, ponha por IK.
- **Câmera sugerida** (`camera`): 23,5 cm para fora, 5,5 à esquerda, 8 acima do miolo, campo vertical de 42°. A do alvo, à direita e mais fechada, corta a mão. Nesta o corpo nunca chega a menos de 12 cm. Ao abrir, comece a recuar em 0,45 s: o braço cruza o quadro.
- Quebrou: a ponta que cai é física, peça separada.

## Medido, na malha inteira da mão e do antebraço, nas três fechaduras
- **Contato:** a polpa amassa no máximo 1,5 mm no cabo procurando, 2,0 forçando e 2,8 na maçaneta. Largando, um dedo dele raspa 1,9 mm no cabo. Espelho e porta: nada acima de 1,5 mm.
- **Punho:** procurando, até 39° nele e 43° nela; na maçaneta, 67° e 71°, perto do limite.
- **Entre duas versões por ângulo**, a mão erra até 2,5 mm (ele) e 4,5 mm (ela, no susto), já solta e em movimento.
- **Não medi** dedo contra dedo na malha, só nas cápsulas. O tremor não aparece em foto: olhe rodando.

`fonte/`: `cena.js` (peças), `pinca.js` (pega por contato), `mixa.js` (momentos), `json.js` (grava e relê: `le()` é o exemplo de ligação), `fotos.py`.
