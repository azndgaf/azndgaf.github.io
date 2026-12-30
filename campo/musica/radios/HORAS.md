# Rádio que não acaba (Direção, 30/12/2026)

### 30/12 02h55 · narrador refeito
`narra.py` lê frase por frase, com vírgula antes do nome da música, pausa antes da piada e tom mais aberto. As 112 falas da Zero a Cem saíram de novo. O corte no começo da fala, que comia sílaba, foi afrouxado. Conferido por transcrição, não de ouvido. As vozes são guia: a versão do jogo sai com voz de verdade.
> Victor: "precisa ser mais longa, precisa ter muitas horas de rádio"

**O jogo não toca um arquivo: ele programa a rádio ao vivo**, como uma emissora. Guarda peças soltas e monta na hora. Nunca sai igual duas vezes, e a rádio continua andando com o rádio desligado.

## As peças de cada rádio
| Peça | Mínimo para ir ao jogo | Zero a Cem hoje |
|---|---|---|
| Músicas | 40 (uns 85 min só de música) | 24 |
| Apresentador entrando na música | 1 por música, mais 20 soltas | 24 |
| Apresentador saindo | 1 por música | 24 |
| Vinhetas | 20 | 11 |
| Ida e volta do comercial | 8 e 8 | 5 e 5 |
| Notícias do tema | 20 | 7 |
| Telefone | 10 | 3 |
| Comerciais | 40, **divididos entre todas as rádios** | 10 |

**Conta:** 40 músicas dão perto de **1h50 no ar sem repetir nenhuma**, por rádio. Quinze rádios: umas **27 horas** diferentes antes da primeira repetição, e a ordem muda para sempre.

## As regras do programador (`nossas/beats/fonte/programador.py`; Sistemas leva para o jogo)
1. Nunca duas músicas coladas. Entre elas, sempre um acontecimento: vinheta, notícia, telefone, comercial ou motor. Nunca o mesmo duas vezes seguidas.
2. Tira do saco sem repetir até esvaziar; o último nunca é o primeiro do próximo saco.
3. Duas músicas seguidas têm pelo menos 8 bpm de diferença.
4. Fala de entrada termina logo antes da bateria. Fala de saída cai em cima da cauda. Só 6 em cada 10 músicas têm saída, para não virar fórmula.
5. Bloco de comercial tem dois ou três, com trilha própria.
6. **Falta para o jogo:** hora certa, clima da cidade, notícia do que o jogador acabou de fazer, e apresentador de madrugada diferente do da tarde.
