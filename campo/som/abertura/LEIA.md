# Efeitos da abertura, no filme novo da lata
Só gravação CC0; nenhum oscilador. Medido, não ouvido. Fontes de cada arquivo em `fontes.json`, autores em `../CREDITOS.md` e `../fonte/FREESOUND-OGG.txt`. Refaz com `oficina/lata_tempos.py` e `oficina/abertura.py`.

## Para trocar hoje (DEV)
1. `fx-abertura.flac` no lugar do atual (na main, converta para `fx-abertura.opus`). Mesma duração, 26,6 s. Até 16,8 s é o mesmo som de antes; daí em diante, a lata nova.
2. **Em `index.html`, a música ainda volta da câmera lenta em 21,2 s, que era o corte do filme velho.** No novo o tempo volta em 23,10. Troque `L2=21.20,L3=21.60` por `L2=22.85,L3=23.15`. A entrada em 25,40 se acerta sozinha, porque `PERDE` é calculado.
3. Opcional: `sirene.flac` no lugar da sirene de oscilador. Toque em `Z+12.0`, ganho 1, e apague o bloco "sirene de viatura" (`o`, `o2`). O bloco do motor da viatura (`m`) também é ruído gerado e pode sair.

## Os instantes, tirados da mesma conta do filme (`lata-tempos.json`)
| s | O que se ouve |
|---|---|
| 17,44 | lata no chão molhado: a gravação, ela mais grave e o peso; a coroa de água sobe e cai em gotas |
| 17,615 | quique |
| 18,20 · 19,72 · 21,28 | as três disparadas: a rolagem acelera junto com a lata e freia |
| 19,915 | segundo quique, dentro da segunda disparada |
| 23,10 | corte: chuva, rua e rolagem voltam inteiras, com a bolinha dentro |
| 24,43 | encosta na guia, balança três vezes, assenta |
| 25,15 a 25,40 | silêncio, para a música entrar |

A rolagem não é um laço: a gravação é lida na velocidade em que a lata gira em cada quadro.

## Planos da cidade (`campo/marca/abertura/ROTEIRO.md`)
Um arquivo por plano, com 0,6 s de cauda para cruzar com o seguinte; se a ordem mudar, nada se refaz. `p2-neblina`, `p3-asfalto` (spray em 0,55, 1,12, 1,55, 2,20 e 2,62 s; o carro passa por cima em 3,7), `p4-padaria` (a porta sobe em 0,35), `lata`, `p5-augusta` (troca de marcha em 1,95), `p6-volante` (mão no aro em 0,5 e 2,35), `p7-vultos` (salto em 2,62, mão no muro em 2,84), `p8-chuva`, mais `p8-bala-1` e `p8-bala-2` soltos: toque cada um no quadro em que a bala encosta.
**Os tempos dentro dos planos são proposta minha**, porque só existe foto parada. Quando houver vídeo, eu acerto.

## 28/12, noite: os três disparos da lata (rodada da V71)

O que estava errado na abertura ao vivo (medido na v70 publicada): o roteiro pedia a lata em `de: 21.42` de um arquivo que mudou depois, então aos 17,44 s tocava outro pedaço. Agora a lata tem arquivo próprio, `lata-viva.mp3` (17,0 a 25,4 s da abertura, sem chuva nem rua por baixo), e não depende mais de posição dentro do arquivo grande.

Depois do `ligar-abertura.mjs` da Marca, rode: `node campo/som/abertura/ligar-lata.mjs PASTA/paulista` (`--ver` só confere). Troca as duas entradas da lata no `som.js` da abertura e copia o arquivo. Se o texto de lá mudou, não escreve nada. Rodar duas vezes não estraga.

Cada disparo tem quatro partes: o ar que puxa, a batida da saída, a corrida e o baque da freada do tempo. Medido, sem ouvir: os três foram de -18,8, -17,0 e -19,3 dB para -15,6, -13,3 e -14,6 dB; a batida final na guia segue a mais forte (-12,3).
