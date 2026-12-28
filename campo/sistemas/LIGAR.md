# Ligar a rua viva

Uma chamada, uma lista por quadro. Nada aqui conhece Three.

```js
import { ligaRua } from './campo/sistemas/ligar.js';
const rua = ligaRua({ catalogo, extras, hora: 18.3, dia: 3 });      // carros.json e extras.json de campo/carros/catalogo

// a cada quadro
rua.passo(dt, { hora, dia, chuva, cega, caminho });
for (const c of rua.carros)  desenhaCarro(c);
for (const p of rua.pessoas) desenhaPessoa(p);
for (const b of rua.bicis)   desenhaBici(b);
for (const e of rua.eventos) toca(e);
```

**Ver funcionando:** `campo/sistemas/tela/masp-vivo.html`. Ela abre `campo/luz/masp.html` sem mudar nada lá, põe caixas na cena e confere sete coisas na tela. O código dela é o exemplo completo.

## O que entra em `passo`
| Campo | O que é |
|---|---|
| `dt` | segundos desde o quadro anterior. Pode variar: por dentro anda em passos de até 0,05 s |
| `hora`, `dia` | 0 a 24 e 0 (domingo) a 6. Sem `hora`, o relógio daqui anda: 1 hora de jogo em 2 minutos |
| `chuva` | 0 a 1 |
| `cega(x0, z0, x1, z1)` | verdadeiro se há parede no meio. Sem ela, testemunha e polícia enxergam através dos prédios |
| `caminho(x0, z0, x1, z1)` | próximo ponto `[x, z]` para o policial a pé desviar de obstáculo. Opcional |

## O que cada passo devolve
Os objetos são reaproveitados: use `id` para casar com a sua malha e copie o que quiser guardar. Metros e radianos. `rumo` é o giro em Y de um modelo que olha para **+Z**.

| Lista | Campos |
|---|---|
| `carros` | `id, modelo, forma, cor, placa, x, z, rumo, v, len, larg, alt, freio, pisca` (-1 esquerda, 1 direita), `sirene, batido, servico, podeTomar` |
| `pessoas` | `id, x, z, rumo, v, altura, crianca, idoso, policial, estado, guarda` (guarda-chuva), `celular, calcada, aparencia` |
| `bicis` | `id, x, z, rumo, v, entrega` |
| `eventos` | o que houve neste passo, com `tipo`, `x`, `z`: `buzina, batida, discussao, onibus_no_ponto, denuncia, despacho, preso`... |
| `sinal` | `avenida` e `transversal`: `verde`, `amarelo` ou `vermelho` |
| `policia` | `nivel, visto, x, z, raio, esfria, texto`, para o minimapa |

`modelo` é o `id` do Catálogo, e `forma` serve de reserva: `hatch, seda, suv, onibus, moto, picape, furgao, cupe, caminhao`.
Altura do chão é sua: `calcada` diz se a pessoa está fora do asfalto.
`estado` da pessoa vira clipe: `anda, fica, sinal, abrigado, foge, deita, olha, ajuda, filma, liga, caido`...

## O jogador entra por `rua.jogador`
Escreva `x, z, vx, vz, v, ux, uz`, `noCarro`, `armado` e `ativo = true` antes de `passo`. O trânsito freia, as pessoas veem, a polícia procura. Quem quiser o ciclo inteiro pronto (tomar, fugir, vender, comprar) usa `ciclo.js`.

## Se pesar
A regra custa perto de 0,6 ms por quadro com 230 veículos e 450 pessoas; o resto é desenho. `parte: .6` tira carros na mesma proporção. `maxCarros` e `maxPessoas` são teto duro.

## Regras que não se desligam
Carro com criança vem com `podeTomar: false` e `transito.toma` recusa. A travessa em x -52,5 é fechada para carro. Domingo, das 9h às 16h, a avenida é das pessoas.
