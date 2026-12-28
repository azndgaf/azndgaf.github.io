# Contrato dos carros (para quem modela em `campo/carros/`)

Escrito em 28/12/2026, a partir do código da v60 (`js/cars.js`, `js/pecas.js`, `js/veiculo.js`). "Hoje" é o que o carregador já lê. "Vou ligar" é o que ainda não existe e entra junto com o primeiro carro novo.

## Eixos, escala e origem (hoje)
- 1 unidade = 1 metro, em tamanho real, sem escala nos nós (transformações aplicadas).
- **+X é a frente**, **+Y é para cima**, **+Z é o lado direito** de quem dirige. Volante no lado -Z.
- Y = 0 é o chão, com o pneu encostado. X = 0 é o meio do comprimento e Z = 0 o meio da largura.
- Um arquivo por carro: `<id>.glb`, com `id` em minúsculas e hífen.

## Nós, que são os LODs (hoje)
| Nó | Usado a | Triângulos, no máximo | O que precisa ter |
|---|---|---|---|
| `perto` | até 45 m | 40 mil | peças soltas, interior, cofre do motor, roda em relevo |
| `medio` | 45 a 120 m | 15 mil | mesma silhueta, interior simples |
| `longe` | 120 a 350 m | 4 mil | vidro opaco, sem interior |
| `minimo` | mais de 350 m | 900 | só a silhueta |

Os quatro ficam dentro de um nó raiz `carro`. Entre um e outro há 10 m de troca pontilhada, então a silhueta precisa bater.

## Materiais, pelo nome (hoje)
| Nome | O que é | Observação |
|---|---|---|
| `pintura` | lataria que recebe a cor do carro | a cor do vértice multiplica a cor sorteada: branco na chapa, escuro só nos vãos |
| `luz` | faróis, lanternas, setas | cor do vértice: vermelho na lanterna, branco no farol, âmbar na seta. O jogo acende o terço de dentro da lanterna na ré |
| `vidro` | todos os vidros | malha fina, uma face só, normal para fora |
| `resto` | borracha, plástico, roda, interior, motor | cor pelo vértice |

Atributos de cada malha: `POSITION`, `NORMAL`, `COLOR_0` (linear) e `_RODA`, com índice. **Hoje não há UV nem textura**: tudo é cor de vértice.

`_RODA` (vec4) diz a que roda o vértice pertence: centro x, centro y, raio, centro z. Zero em tudo o que não gira. Pinça de freio não gira, então fica com zero. A roda gira no eixo Z e a da frente esterça em torno do próprio centro.

## Peças soltas
**Hoje** o jogo descobre as peças sozinho, pela posição e pelo tamanho. **Vou ligar** a leitura direta pelo nome, que é o certo para os carros novos. Cada peça é um nó filho de `perto` e de `medio`, com estes nomes:

`carroceria`, `capo`, `tampa`, `porta_fe`, `porta_fd`, `porta_te`, `porta_td`, `parachoque_f`, `parachoque_t`, `paralama_e`, `paralama_d`, `retrovisor_e`, `retrovisor_d`, `farol_e`, `farol_d`, `lanterna_e`, `lanterna_d`, `vidro_f`, `vidro_t`, `vidro_fe`, `vidro_fd`, `vidro_te`, `vidro_td`, `roda_fe`, `roda_fd`, `roda_te`, `roda_td`, `escapamento`, `placa_f`, `placa_t`, `volante`, `painel`, `motor`, `radiador`, `bateria`

(`f` frente, `t` trás; `e` esquerda, -Z; `d` direita, +Z.)

- A **origem do nó é a dobradiça**: capô na borda de trás; tampa na borda de cima; porta na borda da frente, na altura do meio; roda no centro do eixo; volante no centro, com o eixo local +X saindo pela coluna. As demais, no centro da peça.
- Peça que abre precisa de **face interna** (forro da porta, avesso do capô), e a carroceria precisa do batente atrás dela.
- Vidro da porta é peça própria e acompanha a porta.
- Peça que não existir no carro simplesmente não vem.

## Malha para amassar (hoje)
O dano empurra os vértices, então a chapa precisa de triângulo onde pode amassar: **arestas de 4 a 8 cm** em capô, portas, para-lamas, teto e tampa, no `perto`. Triângulo comprido vira serrilhado. Vértice da mesma quina fica na mesma posição, senão abre fresta.

## Textura (vou ligar)
UV em `TEXCOORD_0` e um atlas por carro: cor, normal, e um mapa com oclusão (R), rugosidade (G) e metal (B). 2K para o carro, 4K só na lataria do carro dirigido. A pintura fica fora do atlas: ela recebe cor, flocos e verniz do jogo.

## Ficha, em `carros.json` (hoje)
```json
{ "id": "marca-modelo", "tipo": 0, "len": 3.94, "larg": 1.72, "alt": 1.47,
  "tris": [40000, 15000, 4000, 900],
  "rodas": [[1.25, 0.30, -0.73, 0.30], [1.25, 0.30, 0.73, 0.30], [-1.25, 0.30, -0.73, 0.30], [-1.25, 0.30, 0.73, 0.30]] }
```
- `tipo`: 0 hatch, 1 sedã, 2 SUV, 3 ônibus, 4 moto.
- `larg` é sem retrovisor.
- `rodas`: centro x, centro y, centro z e raio, na ordem frente esquerda, frente direita, trás esquerda, trás direita.
- Para a física, mande também: massa (kg), potência (cv) e rotação dela, torque (kgfm) e rotação dele, tração (`dianteira`, `traseira`, `integral`), número de marchas, medida do pneu, ABS (sim ou não) e consumo de ar (Cx), se tiver.
- Para as câmeras: olho do motorista (x, y, z).
