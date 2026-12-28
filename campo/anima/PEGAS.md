# Ponto de pega: o que todo objeto traz

Regra de `campo/fisica/CONTATO.md`: **sem ponto de pega e sem forma, o objeto não entra no jogo.** Preencha no arquivo do próprio objeto (`.json` ao lado do `.glb`, ou `userData` no nó).

## O formato
```json
{
  "id": "garrafa_600",
  "forma": { "giro": [[0, 0.033], [0.15, 0.033], [0.20, 0.014], [0.24, 0.014]] },
  "pegas": [
    { "nome": "corpo", "tipo": "cilindro_grosso", "p": [0, 0.09, 0], "palma": [-1, 0, 0], "dedos": [0, 0, 1], "r": 0.033, "mao": "qualquer" }
  ]
}
```
Metros, **no referencial do próprio objeto** (o mesmo zero da malha), +Y para cima.

| Campo | O que é |
|---|---|
| `p` | o **meio** do que se segura, por dentro: o centro do tubo, da garrafa, do cartão. Não é a superfície |
| `palma` | para onde a palma **olha**: da mão para o objeto |
| `dedos` | para onde os dedos apontam **antes** de fechar. Faz uns 90° com `palma` |
| `r` | de `p` até a superfície, do lado da palma. É o raio, ou meia espessura |
| `tipo` | um dos seis abaixo |
| `mao` | `"E"`, `"D"` ou `"qualquer"` |
| `preso` | `true` se fica preso no mundo (volante, maçaneta, corrimão): **o objeto manda na mão**. Sem isso, a mão manda no objeto |
| `curso` | só se a peça se mexe antes de abrir: `{ "eixo": [x,y,z], "ate": 0.025 }` em metros, ou `{ "gira": [x,y,z], "em": [x,y,z], "ate": 0.7 }` em radianos |

De uma a quatro pegas. A primeira é a preferida.

## Os seis tipos
| `tipo` | Para quê | Fora disso, avise |
|---|---|---|
| `cilindro_grosso` | volante, garrafa, copo, cano, cabo de guarda-chuva | r de 12 a 45 mm |
| `cilindro_fino` | freio de mão, corrimão fino, alça rígida | r de 6 a 14 mm |
| `gancho` | maçaneta de puxar, alça de sacola e de mala. Atrás tem de caber um dedo: **18 mm livres** | r até 12 mm |
| `pinca` | chave, moeda, cartão, cigarro, nota | r até 6 mm |
| `pinca_larga` | celular, copo pela boca, maço, livro | r de 4 a 40 mm |
| `palma` | empurrar porta, apoiar em muro e balcão | r = 0,001 se for chapa |

## A forma
Uma só, para bater e para pegar. Junte quantas quiser:

| Chave | Conteúdo |
|---|---|
| `caixas` | `[x, y, z, hx, hy, hz]`, meio lado. **Igual à da Física**, `soltos.js` |
| `giro` | `[y, raio]`, de baixo para cima, em volta do Y. **Igual à da Física** |
| `capsulas` | `[ax, ay, az, bx, by, bz, r]`: alça, corrimão, barra |
| `toros` | `[x, y, z, nx, ny, nz, R, r]`: aro, argola |

Alça não é caixa cheia: o vão tem de existir, senão o dedo não entra.

## Exemplos
```json
{ "id": "corrimao", "forma": { "capsulas": [[0,0.9,0, 0,0.9,2.4, 0.021]] },
  "pegas": [{ "tipo": "cilindro_grosso", "p": [0,0.9,1.2], "palma": [0,-1,0], "dedos": [1,0,0], "r": 0.021, "mao": "qualquer", "preso": true }] }

{ "id": "sacola", "forma": { "caixas": [[0,0.16,0, 0.13,0.16,0.07]], "capsulas": [[-0.05,0.40,0, 0.05,0.40,0, 0.005]] },
  "pegas": [{ "tipo": "gancho", "p": [0,0.40,0], "palma": [0,1,0], "dedos": [0,0,1], "r": 0.005, "mao": "qualquer" }] }

{ "id": "cartao", "forma": { "caixas": [[0,0,0, 0.0428,0.027,0.0006]] },
  "pegas": [{ "tipo": "pinca", "p": [0.034,0,0], "palma": [0,0,-1], "dedos": [-1,0,0], "r": 0.0006, "mao": "D" }] }
```

## Conferir antes de entregar
```
node campo/anima/oficina/confere-pegas.mjs PASTA_OU_ARQUIVO.json
```
Ele acusa: campo que falta, `palma` e `dedos` tortos entre si, e `r` que não chega à superfície (tolerância de 6 mm). **Quem não passa não entra.**

## No jogo
`pegas.js`: `distForma`, `pegaObjeto` (dedos fechados na sua forma, uma vez por objeto e por corpo), `noMundo` para objeto preso, `naMao` para objeto solto e `novoRastro().solta()`, que devolve a velocidade e o giro com que ele sai da mão, para `soltos.poe`.
