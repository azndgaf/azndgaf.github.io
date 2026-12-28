# O engasgo ao acelerar (28/12)

**12h40:** `--engasgo` virou padrão e ficou menor. Reserva de lataria, vidro aquecido, peças em lista e céu refletido agora são do Dano. Sobram aqui: tamanho da malha medido uma vez, miolo da porta em fatias (`d_chapa.js`), pancadas de longe em fatias (`cars.js`) e o aquecimento do MASP.

**A batida de 121 ms:** o vidro quebrado era compilado no instante do choque, dois materiais de uma vez. É a causa mais provável na placa, porque aqui não há placa para provar. Medido aqui, com a v66 montada antes do Worker do Dano: atualizar os carros no pior quadro caiu de 84 para 30 ms, e a lataria de 83 para 24, numa máquina 3 a 4 vezes mais lenta que o PC da Direção. **Os 25 ms pedidos só se confirmam na RTX 2060.**

**Situação na v65:** o Dev achou o mesmo culpado 1 e já consertou. O `--engasgo` ficou só com os culpados 2 e 3, que continuam na v65. As tabelas de antes e depois abaixo são da v64 e da v66 montada sobre ela, com os três consertos juntos.

Na v65, com `masp=novo`, andando sem bater: 12,7 ms de média sem o `--engasgo` e 13,1 com ele, isto é, **nenhum ganho no andar liso**. Nas rodadas com batida, o pior quadro foi 249 ms sem (6 pancadas) e 204 com (4 pancadas): ganho pequeno, com uma rodada de cada. O material do MASP ainda nascia de novo na imagem (1,9 s) e com o conserto deixa de nascer, mas o véu de carga da v65 pode já esconder essa travada: no teste do atropelamento o pior quadro ficou igual (2,4 s, logo depois de entrar).

Medido aqui no processador, sem placa de vídeo e com o desenho desligado: é o tempo de JavaScript por quadro, não quadros por segundo da RTX 2060. Mesma reta, 20 s de pé no fundo, câmera de fora.

| Culpado | Onde | O que faz | Custo |
|---|---|---|---|
| **1. Painel do carro** | `main.js` (`painelT`), `paineis.js` (`Mostrador.poe`) | refaz e envia duas imagens de 1600 x 500 (6,4 MB) umas 14 vezes por segundo quando o ponteiro mexe, **mesmo com a câmera fora do carro** | quadros de 25 a 39 ms, o tempo todo |
| **2. Peças do carro detalhado** | `cheio.js` (`aliasa`) | cada peça mede de novo a malha inteira, 73 mil vértices: umas 60 vezes a 2 ms, quando um carro ganha a versão completa e a cada pancada | 60 a 130 ms por vez |
| **3. MASP novo compilado na hora** | `obra/js/carga.js` (`aquece`) | aquece para a tela, mas o jogo desenha numa imagem interna; o material nasce de novo no primeiro quadro em que o museu aparece | 2,1 a 2,5 s, uma vez |
| 4. Lataria amassando | `dano.js`, `cars.js` | conta de vértices da pancada | 50 a 100 ms por pancada, **não consertado** |

A física nova custa perto de 0,7 ms por quadro: não é ela.

## Antes e depois (`--engasgo`)
| | média andando | 95% dos quadros | pior |
|---|---|---|---|
| v64, física nova, 4 rodadas antes | 14,0 a 15,5 ms | 27 a 29 ms | 192 a 291 ms |
| v64, com o conserto, 2 rodadas | 8,5 e 9,2 ms | 12 e 13 ms | 132 e 153 ms (batida) |
| v66 montada, `masp=novo`, antes, 1 rodada | 20,0 ms | 35,9 ms | 118 ms |
| v66 montada, com o conserto, 1 rodada | 13,1 ms | 22,7 ms | 57 ms |

## O congelamento de 3,2 s "ao atropelar"
Reproduzi 2,5 s em `?teste=atropelo&masp=novo&rua=nova`. É o culpado 3: o MASP entra na imagem cerca de 0,6 s antes da batida. Sem `masp=novo` não há travada, com atropelamento e tudo. Com o conserto, o segundo pior quadro caiu de 2.459 para 449 ms. O pior, 2,6 s, é o primeiro quadro depois de clicar para entrar, e continua. Não garanto que seja o mesmo instante que a Direção viu na placa: falta medir lá.

## Descartado
O bloco de 230 m da cidade (`atualizaBlocos`): tem de 10 a 36 mil vértices, e calcular o tamanho antes não mudou nada.
