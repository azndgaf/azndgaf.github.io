# Interiores: da porta para dentro

Um número (semente) vira uma casa inteira: primeiro quem mora, depois os móveis, a cor da parede, o gasto do taco e as lâmpadas. A mesma semente dá sempre a mesma casa.

**Andar dentro:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/interiores/ver.html ou `python3 -m http.server` nesta pasta. Clique para olhar, W A S D anda, E abre e fecha, L troca a luz do cômodo, N dia e noite. `?semente=6&hora=20.5&nublado=1&rumo=285`.

## No jogo: `ligar-interiores.mjs`
```
node campo/interiores/ligar-interiores.mjs PASTA/paulista        (por último na receita; --ver só confere; --padrao já vem ligado)
```
Abrir com `?masp=novo&augusta=nova&interior=novo`. Seis trocas de texto em `main.js`; se faltar um trecho, diz qual e não grava nada.

| Lugar | Onde | O que dá para fazer |
|---|---|---|
| Portaria do 1745 | `?x=161&z=-20`, calçada de frente para o parque | entrar, chamar o elevador, subir ao 8º, abrir a porta do 81 e andar no apartamento; o 82, em frente, também abre |
| Flor da Augusta | Augusta, vão `o1:2`, das 5h30 às 22h | pegar da prateleira, pedir no balcão, pagar |
| Trapo | Augusta, vão `o1:3`, das 10h às 20h | pegar, provar no espelho (1 a 9), pagar, sair vestido |

| Quitanda do Nélson | Augusta, `o2:2`, das 7h às 22h | 31 produtos: pegar e pagar no caixa |
| Bar do Tio Nércio | Augusta, `i1593:0` | pegar, pedir no balcão, pagar |
| Drogaria Sossego | Augusta, `p1562:5` | pegar, pedir remédio no balcão, pagar |
| Casas d22, d25 (com andar de cima) e d31 | rua de casas | abrir porta e gaveta, ligar tevê, subir a escada |

Teclas: **F** age no que está na mira (E também), **G** solta o que está na mão, **Q** devolve o último. Fora da mira, F e E continuam sendo do jogo.
Carrega a 42 m (portaria, 45) e solta a 62 (portaria, 70). O andar de cima só existe enquanto alguém está no prédio.
`jogo/comodo.js` põe e tira um cômodo; `comercio.js` é a mão e o caixa; `lojas.js` e `predio.js` são os lugares; `jogo.js` junta tudo e guarda `window.__interiores`.

## Carrega depois que o jogo abre
Na abertura só entra `jogo/vao.js`. O resto vem com a tela de carga fora e 90 quadros calmos seguidos, ou 30 s. Textura abre num operário (`js/texturas.js`) e sobe em fatias; gente e cômodo passam por `compileAsync` antes de aparecer.

## Contato: nada atravessa nada
- **A forma que bate é a que se vê.** O operário transforma a malha fixa de cada cômodo num volume de células de 3 cm (`js/volume.js`, 0,4 a 1,4 MB). Mesa tem vão embaixo, cadeira tem perna. Quem encosta para até 3 cm antes da superfície.
- **Corpo** (`js/encosta.js`): anda em passos de 4 cm, encosta e escorrega. Porta, gaveta aberta e gente também seguram.
- **Porta e gaveta** abrem até onde encostam (`parte.max`) e esperam quando há alguém no caminho.
- **Câmera** em terceira pessoa: bola de 15 cm. **Sacola na mão** recolhe perto de móvel.
- **Pegas**: `js/pegas.js`, no formato de `campo/anima/PEGAS.md`; a lista inteira está em `pegas/objetos.json`.
```js
__interiores.solido(x, y, z, r)   // mundo, metros: null, ou { falta, n }: quanto a bola está dentro e para onde sai
__interiores.pega()               // o que está na mira: { id, forma, matriz, parte, pegas: [{ tipo, p, palma, dedos, r, mao, preso, curso }] }, no mundo
__interiores.semJanela            // true: nada da rua pode aparecer
```
**Produto que cai** (`jogo/mao.js`, `js/cai.js`, `js/duras.js`): a unidade sai da malha da prateleira, vai para a mão e, solta, vira corpo rígido da Física no quadro da loja. Caixa do móvel segura no milímetro; o que não é caixa sai do volume de 3 cm.

Conferir: `node ferramentas/contato.mjs` (alcance, portas e 12 mil passos por cômodo; `--mapa` desenha) e `node ferramentas/pegas.mjs`. Móvel novo: rode os dois.

## Ligar no jogo
```js
import { criaInterior, tempoSP } from './interiores/js/interior.js';
const casa = await criaInterior({ THREE, base: 'interiores/', semente: 6, pai: scene, rumo: Math.PI });  // rumo: para onde olha a frente (0 norte, pi/2 leste)
casa.grupo.position.set(x, piso, z); casa.grupo.rotation.y = giro;      // origem no canto da frente, z para dentro
casa.ambiente(tempoSP(hora, nublado));                                 // ou { zenite, horizonte, chao, dir, sol: { cor, forca }, claro } da Luz
casa.atualiza(dt, camera);                                             // todo quadro
casa.espelho(renderer, scene, camera);                                 // antes de desenhar; só trabalha a menos de 3,2 m do espelho
const [x2, z2] = casa.empurra(x, z, .22);                              // colisão de gente, na medida da casa
casa.mexe(parte, abre); casa.luz(i, liga); casa.sala(x, z); casa.toque // porta, gaveta, lâmpada, em que cômodo estou, torneira e TV
casa.solta();                                                          // devolve a memória
```
O sol direto é a `DirectionalLight` do jogo, com a sombra dele. `casa.sombraMudou` avisa quando uma porta andou.
`casa.gente` é a ficha do morador (idades, tempo na casa, renda, hábitos), para o gerador de pessoas combinar com a sala. Não tem pele, origem nem religião, de propósito.

## Arranjo: nenhum andar com dois iguais
A semente decide, além de quem mora: o lado do sofá e da TV (o jantar vira junto), a parede da cama e, em casa reformada, a **cozinha aberta para a sala**, com balcão de pedra. `op: { lado: 1 }` rebate o apartamento inteiro, como o do outro lado do corredor; letra, foto e tela continuam no sentido certo (`REB` e `vira` em `js/malha.js`).
`node ferramentas/arranjos.mjs 24` confere todos: móvel dentro de móvel, porta tapada e cômodo em que não se entra a pé.
A roupa no chão é do guarda-roupa da Gente, solta em queda no Blender (`ferramentas/larga.py`, depois `junta_largadas.py`) e gravada em `js/largadas.js`, 100 KB.

## Padaria: `loja.html`
Panificadora Flor da Augusta dentro da quadra da Obra (vão `o1:2`, emprestado). E pega da prateleira, abre o balcão e paga; Q devolve; N noite. `criaInterior({ tipo: 'padaria', op: { precos, loja } })` devolve `casa.produtos` (o que dá para pegar ou pedir) e `casa.casa.loja` (`porta`, `caixa`, `atendente`, `cameras`, em metros da casa). `casa.tira(produto, n)` esconde as `n` primeiras unidades.
Prova da compra inteira: `node ferramentas/compra.mjs PASTA_DE_APOIO [pasta das fotos]`.

## Trapo: `trapo.html`
Loja de roupa no `o1:3`: pega na arara, prova no espelho (1 a 9), paga no caixa do Sistemas e sai vestido. V mostra de fora.
- `js/trapo.js`: a loja. `CATALOGO` liga preço (`id` do `precos.json`), marca, malha e estampa.
- `js/provador.js`: `criaCorpo({ THREE, GLTFLoader, base, luz })`, depois `veste({ peca, slot, cor, arte })` e `tira(slot)`. Serve em qualquer lugar: só `luz` é do cômodo.
- `provador/caio/`: corpo e seis peças do guarda-roupa da Gente, já cortadas para ele, uns 200 KB por peça. Outra pessoa: `node ferramentas/provador.mjs APOIO nome` (um minuto). A malha da arara: `python3 ferramentas/pecas.py nome`.
- Prova: `node ferramentas/compra-roupa.mjs APOIO [pasta das fotos]`.

## Apartamento jovem: `ver.html?tipo=jovem`
Um dormitório novo, 34 m², em `js/jovem.js`: outra planta, outros móveis, mesma luz. `criaInterior({ tipo: 'jovem', semente })`. A semente muda idade, hábitos, cor da parede, piso e roupas; a planta e o lugar dos móveis ainda são fixos.

## Como funciona
| Arquivo | Papel |
|---|---|
| `js/morador.js` | quem mora: sai antes de tudo |
| `js/planta.js` | planta em quadradinhos de 15 cm, paredes, portas, janelas, cobogó |
| `js/decora.js` | o que vai em cada cômodo, e por quê |
| `js/moveis.js`, `js/moveis2.js` | móveis e coisas, todos modelados aqui |
| `js/malha.js` | caixa com quina quebrada, torno, tubo, almofada, pano |
| `js/ritmo.js` | fila da Luz, tempo de placa medido e degrau de resolução quando passa de 8,6 ms |
| `js/luz.js` | sombra de cada lâmpada assada em 5 cm, onde o sol chega, e luz indireta: a malha vira quadradinhos, saem 128 raios de cada ponto do ar, quatro rebatidas |
| `js/material.js` | um material para tudo: taco, azulejo, granilite, caquinho, ladrilho, tecido, madeira, metal |
| `js/operario.js` | monta a casa e calcula a luz fora da linha principal |
| `js/vizinhanca.js` | vista provisória da janela, só do `ver.html` |
| `ferramentas/` | `testes.mjs` (malha, circulação, móvel dentro de móvel, mesma semente), `foto.mjs`, `camadas.py`, `desenhos.py`, `madeira.c` |

**Luz:** sombra de lâmpada, sombra de contato e reflexo do piso saem de um campo de distância de 5 cm. Abrir porta ou acender lâmpada refaz a luz sozinho, sem parar o quadro.

## O que ainda não está bom
- Quadros por segundo **não medidos**: aqui não há placa de vídeo.
- As duas madeiras são desenhadas em código, não fotografadas. Pedido de foto no mural.
- Reflexo de lâmpada e móvel no piso é borrado: vem de quadradinhos de 15 cm. Espelho de verdade só o do banheiro.
- Torneira, fogão e chuveiro têm lugar marcado em `casa.toque`, mas ainda não têm água nem fogo.
- Sem som.
- Uma planta só. O que muda é o morador.

## Luz de lâmpada: assada, sem sombra ao vivo
O `operario.js` calcula, fora da linha principal, quanto de cada lâmpada se vê de cada ponto (5 cm, cinco raios por lâmpada). O material faz uma leitura para até oito lâmpadas e soma cor, brilho e relevo na hora. Acender e apagar é de graça; só abrir porta refaz a sombra, e ela sobe em fatias de 2 MB por quadro.
Não é um arquivo por casa porque a casa nasce de uma semente. O Cycles é o alvo que confere a conta: `ferramentas/alvo/` (`exporta.mjs`, `alvo.py` com `pip install bpy`, `compara.mjs`, `compara.py`); resultado em `fotos/luz-contra-cycles.jpg`, Cycles à esquerda.
Medir na placa: `ver.html?medir=1`; com `&cheio=1` a resolução não cede.
