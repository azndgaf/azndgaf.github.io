# O céu e a luz do dia inteiro
Tudo feito por nós, em código. **Nada foi aberto na Unreal nem medido na RTX.** As fotos são do Blender, com estes mesmos arquivos, na rua e na câmera do `luz24.py`.

| O que | Onde |
|---|---|
| Seis céus, 4096 x 1024, duas texturas cada | `texturas/` |
| O material, nó por nó, e pronto em HLSL | `MATERIAL.md` |
| Um dia por arquivo, 1440 linhas (uma por minuto) | `dia/verao-limpo.csv`, `verao-temporal.csv`, `inverno-garoa.csv` |
| Os 13 postes: quando cada um acende | `dia/postes.csv` |
| Molhar e secar | `MOLHADO.md` |
| Fachos: poste LED, sódio velho, tubo, globo, farol alto e baixo | `ies/` |
| Provas | `fotos/` |

## Montar, nesta ordem
1. Texturas em BC7 com sRGB desligado, casca e `M_Ceu` com um céu só (`algodao`), parado às 11h12. Compare com `fotos/seis-ceus.jpg`.
2. `dia/*.csv` como *Data Table*. O Blueprint lê a linha do minuto, mistura com a próxima e grava em `MPC_Ceu`, `MPC_Clima`, sol, céu, névoa e exposição.
3. Sol com a coluna **`sol_fora_lux`**, não `sol_lux`. É o erro mais fácil de cometer: está explicado no fim do `MATERIAL.md`.
4. Postes, um por um. Depois o molhado. Os IES por último.

## As colunas que não se explicam sozinhas
- `ceu_a`, `ceu_b`, `mistura`: os dois céus do momento e quanto do segundo. Fora da troca é um só. `giro_a` e `giro_b` já trazem o vento.
- `ev100`: exposição alvo. Trave mínimo e máximo em `ev100` - 0,6 e + 0,6 e deixe a passagem em 1,5 s.
- `segundos_por_minuto`: **o relógio.** Um minuto do jogo dura 2 s; no amanhecer e na hora azul, 6 s. O dia inteiro dá 53 minutos de verdade. Mude o 2 e o resto acompanha.
- `sky_light`: *Intensity Scale* do *Sky Light*. Hoje é 1 o dia todo. **De dia o `ceu_lux` é até 1,6 vez o do `horas.json`** (24.000 às 9h36, contra 15.000): com menos, a sombra desta rua sai dura.
- Curva, exposição e razão de sol e sombra das três teclas do jogo: `../teclas/LEIA.md`.
- `postes`: fração acesa, só para conferir. Quem manda é `postes.csv`: acende quando `ceu_lux` cai abaixo de `acende_lux`, espera `atraso_min` do jogo e sobe em 1,5 s. Apaga em `apaga_lux`, mais alto, para nuvem não fazer piscar. O sódio velho sobe a 20% em 1,5 s e leva 90 s para esquentar, do rosa ao laranja.

## Conferido
- Os dez pontos do `horas.json` saem da tabela: lux do sol com até 3% de diferença, o resto igual. **Três exceções:** o céu de dia, mais forte (acima); nublado e temporal guardam um resto de sol (uns 2.100 e 120 lux), para o número não cair a zero de um minuto para o outro; e a hora azul de 0,35 de molhado vale no dia de temporal; no dia limpo ela é seca.
- Exposição: no dia limpo muda no máximo 0,07 por minuto; na chegada do temporal, 0,55 por minuto, em rampa.
- Emenda das texturas: na volta dos 360 graus a diferença é da mesma ordem da de dois pontos vizinhos.
- IES: lidos de volta, a soma da luz bate com os lumens do cabeçalho em menos de 1%.

- Fotos na régua (`regua.py`): a noite passa em preto, meio, claro e pico. **Fora do alvo:** cor e quente, por causa da parede laranja da Quitanda, que toma metade do quadro; preto da garoa alto; pico do dia em 228 (alvo 248), menos na manhã de junho, que chega a 253; meio do temporal escuro (48, alvo 62).
- De tarde, das 12h às 17h, a rua fica toda na sombra dos prédios: baixei a exposição alvo em até 0,95 ali, senão a fachada some.

## As fotos
`dez-luzes-ceu-novo.jpg`, `tira-do-dia.jpg` (24 quadros do dia de temporal, tirados da tabela), `seis-ceus.jpg`, `gira-com-o-sol.jpg`, `rua-secando.jpg`, `ies-fachos.jpg`.

## O que falta ou pode incomodar
- **Os IES e o acender um por um não estão nas fotos da rua:** elas usam os focos simples da cena. Os fachos foram conferidos só na conta e na figura.
- O retângulo espelhado das primeiras fotos secas era o trecho da Cantina, que o `luz24.py` não conhece (falta `M_cantina_*` na lista). O `prova24.py` já corrige.
- **Farol baixo:** a Unreal guarda o IES com pouca definição (uns 0,7 grau), então o corte pode amaciar. Se amaciar demais, use a mesma figura como *Light Function*.
- **IES não traz cor nem força:** ponha os lumens e o Kelvin do cabeçalho na luz, e *Use IES Intensity* desligado.
- Nuvem parada muito perto do zênite tem um pouco de grão. Na rua ninguém vê.

## Refazer
`gcc -O3 -march=native -ffast-math -fopenmp fonte/nuvem.c -o nuvem -lm`, `./nuvem TIPO 4096 1024 saida.raw 380` (de 4 a 13 minutos cada), `fonte/empacota.py`, `fonte/tabela_dia.py`, `fonte/gera_ies.py`, `fonte/folha.py`, `fonte/prova24.py`.

**Licença:** nosso, do zero, sem foto e sem arquivo de fabricante. A conta do ar segue o artigo público de Sébastien Hillaire (2020), o mesmo da Unreal; escrevemos a nossa versão.
