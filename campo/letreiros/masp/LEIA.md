# Materiais da frente do MASP
Na malha da Obra, com botão de antes e depois: `obra.html`. Sozinhos, a 50 cm, 5 m e 50 m: `ver.html`. Fotos em `fotos/` (`na-obra-antes-depois.webp`: antes à esquerda).

## Ligar na cidade
```js
import { vesteObra } from './letreiros/masp/obra.js';
const v = await vesteObra(THREE, obra);   // uma vez, antes de obra.aquece()
v.gasto(.8);                              // 0 novo, 1 como está
```
Entra no material único da Obra, logo depois da função `obra()`. **Não cria chamada de desenho nem triângulo.** Luz, sombra, chuva, mapa de luz e troca de nível continuam os de lá. Soma 3 texturas (2 pilhas de 1024 e 1 ruído). Se a chamada `obra(oV, oD, oNw);` mudar de texto, avisa no console e não faz nada.

| Superfície na malha | Material |
|---|---|
| parede, camada 10 | paralelepípedo |
| pista | asfalto; as faixas pintadas são as da Obra |
| calçada, desenhos 1 e 2 (ladrilho e zigue-zague) | bloco de concreto cinza-escuro de 20 x 10 cm, como pede `campo/cidade/FISCAL.md` |

`vesteObra(THREE, obra, { calcada: 'mosaico' })` põe mosaico português de pedra partida no lugar; `calcada: null` não mexe na calçada. O desenho em amarração é escolha minha: a foto da Cidade eu não vi. A guia de granito gasta continua sendo a da Obra.

Concreto, vidro e calçada **saíram do `vesteObra`** em 28/12: são calculados no material da Obra, que levou a sujeira e o escorrido daqui. Em `materiais.js` (uso avulso) eles continuam.

`glsl.js` guarda o desenho dos materiais; `materiais.js` (uso avulso, com Three.js) e `obra.js` leem dele.

## As três camadas
| | Base | Desgaste e a causa | Só de perto |
|---|---|---|---|
| Vermelho | tábua de forma com nível próprio, rebarba, emenda de concretagem | topo desbotado pelo sol, escorrido que nasce no topo e na junta, retoque de rolo, lasca na quina, mão e respingo no pé | casca da película, poro |
| Aparente | a mesma forma, tom por concretagem, furo de tirante tapado | fungo preto onde a água corre, sal branco na junta, ferrugem de espaçador | veio da madeira, bolha de ar |
| Vidro | reflexo nítido, 8,5% a 10% de frente | pó no pé e no canto, escorrido da peça de cima | onda do forno, segunda face |
| Paralelepípedo | cada pedra com tamanho, giro e cor próprios | topo polido onde se pisa, junta suja, chiclete | quartzo, mica, pedrisco |
| Calçada | placa com tom próprio, latão de 4 mm | chiclete, gordura, encardido no caminho, placa trocada | risco da vassoura, bolha |
| Asfalto | pedra aparecendo onde o ligante gastou | trilha do pneu, óleo no meio da faixa, remendo com betume, selante, trinca | grão, brilho da pedra |

Nada repete: tábua, placa e pedra sorteiam a própria amostra pelo número, e a foto passa por malha triangular com três amostras.

## Para assar a luz
`ASSAR` em `materiais.js`: refletância média linear e rugosidade.

| | Cor linear | Rugosidade |
|---|---|---|
| vermelho | 0,37 0,040 0,031 | 0,40 (era 0,58; corrigido pela foto da Cidade) |
| aparente | 0,27 0,255 0,225 | 0,80 |
| vidro | reflexo 0,10; passa 0,53 0,55 0,53 | 0,03 |
| paralelepípedo | 0,23 0,222 0,208 | 0,70 |
| calçada | 0,185 0,179 0,165 | 0,79 |
| asfalto | 0,066 0,065 0,063 | 0,82 |

São valores escolhidos por mim ao escrever os materiais, não medidos no resultado.

## De onde vem
- Pintura de 1989 e 1990, impermeabilizante, por cima do concreto: publicação do CAU/SP sobre a estrutura do MASP e reportagens dos 50 anos.
- Belvedere em paralelepípedo: citado numa análise acadêmica do projeto. Não achei fonte oficial.
- Calçada da Paulista em concreto moldado no local com junta de latão: Prefeitura, 23/7/2007.
- Vermelho: tábua horizontal de 22,5 cm, relevo saltado, tinta com brilho e quase sem escorrido, como a Cidade conferiu em foto.
- **Passo da emenda e tamanho da placa são estimativa.** Não vi foto de referência ao lado: a comparação foi de cabeça.
- Fotos escaneadas CC0: `../CREDITOS.md`.
