# A mão na mixa
Seis momentos, dele e dela: `maos-mixa-ele.json` e `maos-mixa-ela.json`. **Feito e provado fora da Unreal**, no nosso boneco, com a fechadura do `alvo-mixa.py`. Animação nossa, sem captura. É encenação: o gesto não ensina a abrir fechadura, e assim fica.
Fotos: `prova-ele.jpg`, `prova-ela.jpg` (cenário e luz do alvo, mão lida do JSON) e `prova-tempo.jpg` (corpo inteiro no tempo).

## Eixos
- Metros. **x entra na porta, y para a direita de quem olha, z para cima.** `mao_*` parte do **centro do rasgo**, na face da porta. `quadril_p` e `pe_*_p` partem do chão, embaixo do rasgo.
- Rasgo a **0,918 m** do chão; dobradiça 74 cm à esquerda; borda da porta 6 cm à direita (medida minha: confira com a porta de verdade).
- **Ângulo do cabo:** 0 embaixo, + direita, − esquerda. Do `mixa.js`: `angulo − 90`.
- `mao_dedos` e `mao_palma` são para onde os dedos e a palma apontam. `pe_*_r` = giro e ponta. O resto é como em `../maos/LEIA.md`.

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
- **Tremor de músculo:** `curva[t] × (0,03 + 0,42 × força²)` graus, em laço de 4 s. São uns 8 picos por segundo, nunca iguais, até 0,7 mm na mão. Ele move cabo e mão **juntos**. Não troque por seno.
- **Quebrar, abrir e desistir** têm 13 versões por ângulo, de 15 em 15 graus: um *Blend Space 1D* com o ângulo. `abrir` traz `porta` e `maca` em graus: a porta e a maçaneta obedecem à curva.
- **Trocou de momento:** as emendas casam em menos de 0,4 mm. Não precisa de transição.

## Ligar
1. Quadril, coluna, pés, joelhos. 2. IK da mão direita até `mao_p`, com a mão virada por `mao_dedos` e `mao_palma`; cotovelo por `cotovelo`. 3. Dedos: `dobra` em graus, na ordem de `dobra_ordem`. 4. **Em outra mão, acerte por contato:** `procurar.pontas` diz onde polegar, indicador e médio encostam no cabo, em cada ângulo. O polegar toca com a **polpa**, unha para fora.
- A mão esquerda descansa no joelho da frente: não está no JSON, ponha por IK.
- **Câmera sugerida** (`camera`): 21,5 cm para fora, 5 à esquerda, 7,5 acima do rasgo, campo vertical de 42°. A do alvo, à direita e mais fechada, corta a mão e bate nela nos ângulos positivos. Nesta o corpo nunca chega a menos de 10 cm. Ao abrir, comece a recuar em 0,45 s: o braço cruza o quadro.
- Quebrou: a ponta que cai é física, peça separada.

## Medido, na malha inteira da mão e do antebraço
- **Contato:** a polpa amassa no máximo 1,6 mm no cabo procurando, 2,1 forçando, 2,1 na maçaneta. Um dedo dele raspa 2,6 mm no cabo ao largar. Espelho e porta: nada acima de 1,5 mm.
- **Punho:** procurando, até 37° nele e 50° nela; na maçaneta, 68° e 76°, perto do limite.
- **Entre duas versões por ângulo**, a mão erra até 1,8 mm (ele) e 3,2 mm (ela), já em movimento.
- **Não medi** dedo contra dedo na malha, só nas cápsulas. O tremor não aparece em foto: olhe rodando.

`fonte/`: `cena.js` (fechadura), `pinca.js` (pega por contato), `mixa.js` (momentos), `json.js` (grava e relê: `le()` é o exemplo de ligação), `fotos.py`.
