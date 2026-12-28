# Física do Cr1me Hed1ondo

Módulos ES puros, sem Three.js e sem DOM. Rodam no navegador e no Node. Custo zero, nenhuma dependência.
Eixos do jogo: **+X frente, +Y cima, +Z direita**. Metro, segundo, quilo. Origem do carro: chão, no meio dos eixos. Pessoa: `rumo` 0 olha para +Z.
Medidas e fontes: `RELATORIO.md`. O que é aproximação está no fim deste arquivo e no relatório.

| Arquivo | O que faz |
|---|---|
| `pronto.js`, `exemplo/` | carro pronto da Direção na física; página que roda sozinha |
| `carro.js` | carro completo: 4 rodas com massa, mola, batente, barra, pneu, motor, câmbio, diferencial, freio, ABS, controle de tração e estabilidade |
| `pneu.js`, `terreno.js` | aderência combinada, água, aquaplanagem; pisos, guia, poça, lombada, ladeira |
| `fichas.js`, `calibrado.json` | transforma um item do `carros.json` em ficha de física |
| `batida.js` | carro com carro, prédio, poste, mureta, objeto solto; amassado por faixa; capotagem |
| `carga.js` | peso levado, porta-malas, caçamba, bolsa que escorrega e cai |
| `soltos.js` | objeto solto: garrafa, cadeira, gôndola, vidraça, cacos |
| `dobradica.js` | porta de carro, de casa e de loja, vaivém, gaveta, tampa, capô |
| `junto.html` | cena 1: corpo vivo, com a Animação |
| `moto.js` | quatro motos com inclinação, contraesterço, empinada, queda e corredor |
| `corpo.js`, `ragdoll.js` | pessoa: equilíbrio, passo, tropeço, empurrão, queda, atropelo, levantar |
| `mundo.js` | passo fixo, níveis de detalhe, sono, interpolação |
| `ponte-jolt.js` | liga tudo isso no Jolt do jogo, com a mesma cara do `Carro` de `veiculo.js` |

## Ligar no jogo de hoje (caminho curto)
```js
import { MundoV } from './veiculo.js';
import { liga, Carro } from '<pasta>/ponte-jolt.js';          // no lugar do Carro do veiculo.js
import { Pessoa } from '<pasta>/corpo.js';

mundo = new MundoV(Jolt);
const fis = liga(mundo);                                       // ANTES de criar chão, laje, prédio e tronco
// ... mundo.estatico(...), mundo.laje(...), mundo.cilindro(...) como hoje

info.catalogo = carros.find((c) => c.id === 'tor-quintal');    // item do catálogo; ou:
info.F = FICHAS['hyundai-hb20'];                               // ficha antiga, para modelo que ainda não é nosso
info.ajuste = calibrado['tor-quintal'];                        // só com item do catálogo
const c = new Carro(mundo, info, info.rodas, x, y, z, yaw);
c.jogador = true;                                              // física a 240 Hz; os outros podem usar c.longe = true (120 Hz)
```
`entrada`, `comando`, `estado`, `poe`, `tranco`, `tira`, `v`, `deriva`, `absAtivo`, `carga`, `piso` e `vc.GetWheel(i)` continuam iguais.
**Sem `info.catalogo` ou `info.F` o construtor falha.** O que muda para você:
- **Amassado:** leia `c.golpes` (lista que só cresce, no formato de `c.golpes` do jogo, mais `dv` e `face`). Não use `mundo.contatos` para lataria: no Jolt o carro passou a ser uma caixa menor, sem a zona que amassa, e só encosta em peça solta, boneco e como última barreira.
- **Batidas:** `fis.eventos` (esvazie a cada quadro). `toque` no primeiro contato, `batida` no fim da compressão, `raspao`, `caiu` (poste que cedeu).
- **Tire** do seu código o teto de giro, o limite de subida e o `mMaxPitchRollAngle`: aqui o carro capota de verdade e a guia não lança.
- **Trânsito:** os carros `cinematico` não entram na `batida.js`. Continue convertendo antes do toque, como já faz em `converte`.
- **Pessoa e moto dentro do Jolt:** `fis.mundo.poePessoa(p)` e `fis.mundo.poeMoto(m)`; o passo já é chamado por `mundo.passo`.

### Carro pronto da Direção (`campo/carros/prontos/<id>.json`)
**Ver rodando:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/fisica/exemplo/index.html (roda sozinho; W A S D assume, 1 a 9 troca a cena). O que copiar está em `exemplo/ligar.js`.
```js
import { infoDoPronto, rodasGLB, confere } from '<pasta>/pronto.js';
const info = infoDoPronto(itemDoCatalogo, jsonDoPronto, calibrado);     // já traz len, larg, alt, tipo, rodas, catalogo, ajuste e pronto
const c = new Carro(mundo, info, info.rodas, x, y, z, yaw);             // no dirigir.js de hoje: modelos[id] = info e nada mais muda
const e = c.estado(); for (const r of rodasGLB(info.pronto, e)) poe(r.nome, r.p, r.esterco, r.giro);   // eixos do GLB: gira r.esterco em Y e r.giro em X, nessa ordem
```
O GLB (+Z frente) entra num grupo girado 90 graus em Y (`rotation.y = Math.PI / 2`). `info.pronto.pivos`, `.olho` e `.malas` já vêm nos eixos do jogo. Medida do modelo vence a do catálogo; `confere(cat, json)` lista onde os dois discordam.

### Peso, porta-malas e caçamba (`carga.js`)
```js
import { Soltos } from './soltos.js'; import { Bagagem, cacambaDe } from './carga.js';
const soltos = new Soltos(fis.ter);                                       // um só para o mundo inteiro
const mala = new Bagagem(c.fis, info.pronto.malas, soltos, { muda: (l) => c.poeCarga(l) });   // sem a ponte: new Bagagem(carro, malas, soltos). Picape: cacambaDe(itemDoCatalogo, c.f)
mala.poeFixa([{ massa: 75, x: .05, y: .72, z: .35 }]);                    // gente no banco, som, cilindro de gás
const b = mala.guarda('bolsa', x, yDoPe, z, { giro, massa }); mala.tira(b); mala.tampa(true);
mundo.passo(DT); mala.passo(DT); soltos.passo(DT);                        // nesta ordem, a 1/120 s
for (const e of mala.poses()) desenha(e.tipo, e.p, e.q);                  // mala.eventos: 'cargaCaiu' { que, dono, massa, x, y, z, v }
```
`c.poeCarga([{ massa, x, y, z }])` serve sozinho para passageiros. Porta-malas fechado não custa nada: a bolsa só vira corpo solto com o vão aberto e quando a aceleração passa do atrito.

### Objetos soltos (`soltos.js`)
```js
const s = soltos.poe('garrafa', x, yDoChao, z, giro, { dorme: true });    // tipos em COISAS; próprio: { id, forma: caixas([[x,y,z,hx,hy,hz]]) ou giro([[y,raio]]), massa, mat, quebra }
soltos.fixo({ x, y, z, hx, hy, hz, vidro: VIDROS.temperado });            // vitrine: carro, gente ou objeto com energia bastante estoura
const a = soltos.ator(formaCarro(info.pronto), { massa, carro: c.fis }); fis.depois.push((dt) => { const e = c.estado(); soltos.leva(a, e.x, e.y, e.z, ...e.q); soltos.passo(dt); });
```
Quem empurra: `formaCarro`, `formaPessoa` (`{ mat: 'gente', massa: 75, forca: 450 }`) ou a folha de uma porta. Na ponte, chame tudo dentro de `fis.depois`: assim o empurrão de volta chega ao carro. `eventos` (esvazie): `bateu` { que, v, massa, mat }, `quebrou` { que, cacos, liquido }, `vidraca`. `Cacos` faz os estilhaços. Parado dorme: 2.310 objetos custam 0,07 ms por quadro.

### Portas (`dobradica.js`)
```js
const D = dobradicasDoCarro(info.pronto);                                 // porta_f_e, porta_f_d, porta_t_e, porta_t_d, tampa, capo
D.tampa.leva(1.36, dt, { v: 2, forca: 110 });                             // a mão; solte aos 24 graus que o amortecedor termina
const s = sente(c.fis, guarda); D.porta_f_e.passo(dt, s.g, s.vento);      // o carro andando mexe na porta
const p = portaCasa({ x, z, larg, aerea: true, tranca: true }); p.impulso(jx, jy, jz, x, y, z);   // chute: segura ou arromba
```
`a` é o ângulo em rad (metros na gaveta). Eventos: `trinco`, `trancada`, `bateu` { v, fechou }, `batente` { v }, `segurou`, `arrombou`, `arrancou`. No GLB: portas da esquerda giram `-a` em Y, as da direita `a`; `tampa` `a` em X; `capo` `-a` em X.

## Sem Jolt
```js
import { Mundo } from './mundo.js'; import { Terreno } from './terreno.js'; import { ficha } from './fichas.js'; import { Carro } from './carro.js';
const M = new Mundo({ terreno: new Terreno({ molhado: 0 }) });
M.ter.laje(x0, x1, z0, z1, .15); M.ter.zona(x0, x1, z0, z1, 'paralelepipedo'); M.ter.poca(x, z, raio, mm);
M.batidas.poe({ x, z, hx, hz, yaw, y0, y1 });                                  // prédio, banca, mureta
M.batidas.poe({ tipo: 'poste', x, z, r: .1, y1: 8, resiste: 90000, energia: 40000 });
M.batidas.poe({ x, z, hx: .25, hz: .25, y1: 1, massa: 12 });                   // lixeira: voa
const c = M.poeCarro(new Carro(ficha(item, calibrado[item.id]), x, y, z, yaw)); c.jogador = true;
M.foco = c; const a = M.quadro(segundosDoQuadro); const pose = M.pose(c, a);   // { x, y, z, q } já interpolada
```

## carro.js
- `comando(w, s, lado, mao, dt)`: teclado, com mão humana no volante e contraesterço assistido. `ajuda` de 0 a 1 (padrão 1).
- `pedais(gas, freio, volante, mao)` + `sentido` (1 ou -1): controle direto, para trânsito e volante de verdade. Volante de -1 (esquerda) a 1.
- `manual = true` e `pedeMarcha(n)`: câmbio na mão.
- `dano`: `{ torque, freio[4], aderencia[4], puxa }`, os mesmos números de `mecanica.efeito`. `rodas[i].furo` (0 a 1), `.torto` (rad), `.travada`.
- `estado()`: igual ao do jogo, mais `carga`, `piso`, `agua` e `flutua` (0 a 1, aquaplanando) por roda. `absAtivo`, `tcAtivo`, `espAtivo`.
- `eventos`: `pancadaRoda` (aro bateu), `guiaLado`, `latariaNoChao`, `giroAlto`, `motoBateu`. Esvazie você.
- Pisos em `terreno.js`: asfalto, concreto, faixa, paralelepipedo, calcada, terra, areia, grama, metal.
- `adota(carro, terreno, { x, z, yaw, v, ax, giro })` em `mundo.js`: carro que vem do trânsito nasce com a mola já assentada, sem pulo.

## batida.js
- `carro.casca.am.f / t / e / d`: quanto cada faixa da frente, traseira, esquerda e direita está amassada, em metros. `casca.golpes`: lista para o desenho. `consertar(casca)`.
- Evento `batida`: `{ a, b, o, x, y, z, nx, nz, v, dvA, dvB, energia, fundoA, fundoB, faceA, faceB, dura, raspa }`. `dvA` em m/s é o número que machuca ocupante e quebra mecânica. Traz também `y0` e `y1`, a faixa de altura do encontro.
- **Contato vivo:** `fis.contatos` (na ponte) ou `M.batidas.contatos`: `[{ a, b, o, x, y, y0, y1, z, nx, nz, v, vt, forca, fundoA, fundoB, faceA, faceB, larg, raspa, fase, fechou, t }]`, um por par encostado agora. `vt` é o deslize em m/s, `raspa` os metros deslizados, `forca` em newtons. Nomes fixos.
- **Capotado:** cada quina que bate no asfalto entra em `c.golpes` com `dy` e `face` `teto`, `e`, `d`, `f` ou `t`. Fundura estimada pela resistência do teto.

## moto.js
- `new Moto('pup100' | 'street160' | 'burgues125' | 'shinobi400')`. `comando(w, s, lado, mao, dt)` (Espaço freia só atrás) ou `comandos(gas, freioFrente, freioTras, inclina)`.
- `estado()`: posição, `yaw`, `inclina` (positivo = direita), `arfagem`, `esterco`, `garfo`, `balanca`, giro das rodas, `pe` (pé no chão), `raspando`, `caida` e `q` quando caída.
- `ajuda = 1` dosa freio, corta empinada e segura a moto parada. `ajuda = 0`: física crua, cai fácil.
- `corredor(carros)`: `{ esq, dir, cabe, centro }` para o trânsito. `levanta(terreno)` põe em pé.
- Evento `queda` com `causa` e `piloto`: `M.poePessoa(Pessoa.doPiloto(evento, { sexo }))`.

`comando()` abaixo de uns 20 km/h aponta o guidão para o lado pedido, sem contraesterço; acima, a física de sempre. `m.devagar` diz em qual está.

## corpo.js
```js
const p = M.poePessoa(new Pessoa({ sexo: 'f', altura: 1.62, massa: 60, idoso: false, forca: 1, crianca: false, esq: esqueleto.mulher }, x, y, z, rumo));
if (p.modo === 'de_pe') p.segue(x, y, z, rumo, vx, vz);        // a animação do jogo manda; chame a cada quadro
else pinta(p.pose(M.ter));                                     // 16 peças { nome, p, q }: mesmos nomes do boneco.js
```
- `q` é a rotação desde a pose de descanso do avatar. No seu `viraBoneco`, use `q0` = giro só do rumo.
- `modo`: `de_pe`, `equilibra`, `cai`, `chao`, `levanta`. Ao voltar para `de_pe` sai o evento `recuperou` ou `levantou` com posição e rumo.
- `bate(peca, jx, jy, jz)` em N·s (tapa 5 a 10, soco 15 a 40, chute 40 a 80), `empurra(jx, jz)`, `tropeca()`, `esbarra(a, b)`, `cai(causa, { pecas })` para nascer exatamente na pose da animação, `levantaJa()`.
- `pesDe`: função sua que devolve `[[x, z, folga], [x, z, folga]]` do pé esquerdo e do direito (tornozelo com a sola no chão; folga da sola até o chão). Com ela o desequilíbrio começa com os pés do desenho. Exemplo pronto: `exemplo/junto.js` (`peDe`, `PeFirme`), a cena que roda em `junto.html`.
- `lesao`: cabeça, tronco, braço e perna, de 0 a 1. `grave` fica no chão até `levantaJa()`.
- Carro chegando: reage em 0,35 a 0,67 s e emite `desviou`.
- **Criança (`crianca: true`): toda pancada devolve `false`. Não cai, não se machuca, não vira boneco. O carro freia sozinho por ela (inclusive o do jogador) e ela sai pelo lado.** Testado de 10 a 120 km/h.

## Testes
`node testes/carro.mjs`, `batida.mjs`, `moto.mjs`, `corpo.mjs`, `desempenho.mjs`. Saem com 1 se algo falha. `ponte.mjs` precisa de `JOLT=` e `VEICULO=` (veja o topo do arquivo). `calibra.mjs` refaz o `calibrado.json`: rode quando o catálogo mudar. `relatorio.mjs` gera os números do relatório.

## O que ainda não faz
- Boneco não bate em boneco (pilha de gente se atravessa). O boneco ainda não bate nos objetos de `soltos.js`: quem empurra é o cilindro da pessoa em pé.
- Lataria amassa em planta, por faixas; não há caminhão montando em cima do capô.
- Ninguém dirigiu ainda. O exemplo abriu e andou no Chromium sem placa de vídeo; quadros por segundo no PC do Victor não foram medidos. A ponte foi testada com o Jolt 1.1.2 e o `veiculo.js` da v62.

## Cabelo e roupa: `pano.js` e `pano-three.js`

```js
import { PanoPessoa } from './campo/fisica/pano-three.js'; import { Vento } from './campo/fisica/pano.js';
vestePessoa(raiz, base, nome); const pano = new PanoPessoa(raiz, { semente });   // depois de vestir, antes do primeiro quadro
const vento = new Vento({ media: 3, dir: 1.2 });                                 // um só para a rua toda; m/s e radianos
const w = vento.passo(dt); ator.anda(...); vida.passo(dt, { mira }); pano.passo(dt, { vento: w, chuva: 0.9 });   // sempre por último
vento.passa({ v: 14, dir, dist: .8, porte: 1.6 });                               // ônibus passando rente
```
- Serve para qualquer pessoa do Gente, sem preparo à mão: mechas, folga da barra, mangas e coxa são medidas da própria malha (50 a 70 ms por pessoa, uma vez; faça no carregamento).
- 10 fatias de cabelo com 3 nós, 10 pontos na barra, 1 por manga, 1 no topete. O sombreador espalha pelos vértices e gira a largura da mecha junto. A sombra acompanha.
- Colisão com cabeça, pescoço, ombros, peito, braços e coxas. O cabelo não passa por cima do rosto: é decisão de imagem, na vida real passa.
- `preso: true` para capuz, boné ou coque: só a roupa se mexe. `vivo.molhado` vai de 0 a 1 sozinho (molha em 45 s de chuva forte, seca em 15 min); use em `chuva.value` do Gente.
- Desliga a dobradiça da nuca e o balanço da camisa de `vida.js`, que passam a ser daqui. Longe da câmera (mais de 8 pessoas), não crie `PanoPessoa`: o balanço de `vida.js` continua valendo.
- Saia comprida e casaco aberto ainda não: ninguém do elenco usa. Precisam de mais de um anel na barra.

## Boneco caído contra objetos: `encosta.js`

```js
mundo.soltos = soltos;   // só isto. mundo.passo() cuida do corpo; continue chamando soltos.passo(dt) depois
```
- O corpo bate em balcão, parede, prateleira, cadeira, mercadoria e em outro corpo caído. Objeto leve cede, pesado segura, e os dois lados sentem.
- Quem cambaleia em pé também enxerga o móvel: devagar apoia a mão e para (`pessoa.apoia`), depressa cai contra ele (`caiu`, causa "bateu num móvel").
- Vidraça usa a mesma conta de `soltos.js`: comum e temperado estouram com o corpo, laminado segura.
- Pessoa em pé que anda pela animação não é tratada aqui: use `soltos.ator(formaPessoa(...))` e tire o ator quando ela virar boneco.
- Antes de levantar, confere se há lugar (`temLugar`). Objeto de até 62 kg, empurra por até 2,6 s; fixo, pesado ou carro, sai de baixo rastejando pelo lado livre mais perto. Eventos `preso` (`em`: 'fixo', 'carro' ou o tipo) e `livre`. Sem saída, fica no chão e tenta de novo.
- `corpo.js` agora importa `encosta.js`: quem copia um precisa copiar o outro.
- Encostado e calmo, o conjunto dorme: corpo e objetos param de custar em cerca de 10 s. Quando a pessoa levanta, o que estava apoiado nela acorda e cai.
- Garrafa e lata rolando param mais cedo do que antes (resistência ao rolar .035, ESTIMADO para calçada).

## Esbarrão na calçada
- Até 2,2 m/s (andando), encostar é só ombrada: evento `esbarrao` com `leve: true`, ninguém desequilibra nem se machuca. De 2,2 a 3,4 m/s o golpe cresce; correndo, derruba.
- O jogo soma `pessoa.desvia` ([x, z] em m/s) à posição de quem anda: é o que faz um passar pelo outro em vez de atravessar. Zera sozinho.

## MASP novo: `masp.js`

```js
import { poeMasp, alturaMasp, caixasDoMasp } from './masp.js';
limpa({ THREE, scene, boxes, trees, halos, caixas: caixasDoMasp(caixas) });   // balizadores do vão, corpo suspenso e vigas do museu
poeMasp(mundo.fis.ter);                                                        // 18 rampas e 10 esquinas redondas, depois de monta()
// em groundH(x, z), só com ?masp=novo:  return alturaMasp(x, z, y)            // y = o que groundH já devolvia
```
`Terreno` ganhou `rebaixo()` (rampa na guia) e `canto()` (esquina redonda): servem para qualquer rua.

## Jeito de cada carro: `jeitos.json`
Mola, amortecedor, barra, volante, torque em baixa e atraso do acelerador por carro. Depois de mexer: `node testes/calibra.mjs id` e `node testes/jeitos.mjs`. O jogo só lê `calibrado.json`, que já leva o jeito junto (`info.ajuste`).

## Encaixar no jogo: `ligar-fisica.mjs`
```
node campo/fisica/ligar-fisica.mjs PASTA/paulista            grava
node campo/fisica/ligar-fisica.mjs PASTA/paulista --ver      só confere
node campo/fisica/ligar-fisica.mjs PASTA/paulista --sem-engasgo  sem os consertos de desempenho (ver ENGASGO.md)
```
- Copia os módulos como `js/f_*.js`, gera `assets/carros/fisica.json` e, só quando `?masp=novo` está ligado, põe rampas, esquinas e balizadores do MASP. Carro que o jogo já tem usa a medida do modelo que está no jogo.
- Trecho mudado, ou `f_*.js` consertado dentro do jogo: diz qual e não grava nada. Rodar de novo não muda nada.
- Antes ou depois de `luz/ligar-obra.mjs`, tanto faz. Rode por último, depois do `encaixa.mjs` do Dano: `ligar-masp.mjs` copia a pasta `obra/` de novo.
- Precisa da paulista inteira, com `assets/`.

## entrega.js: moto de entrega
Não depende do Jolt nem de `?fisica=nova`. Ver em `moto.html`.
```js
const T = terrenoDoJogo(shared, aug);                       // chão, guias, prédios e postes do jogo. aug = { x0, x1, z0, z1 } da ladeira, se houver
const E = new Entrega({ ...T, modelo: 'trilha160', bau: { massa: 9 }, piloto: { sexo: 'm', massa: 74 } });
E.poe(x, z, yaw);
E.passo(dt, { w, s, a, d, espaco }, veiculos, molhado);     // veiculos: [{ id, x, z, yaw, v, len, larg, alt }]
const e = E.estado();                                       // origem, q, inclina, v, marcha, corredor, piloto (16 peças), apoios
```
- **Corredor:** entre carros e sem A nem D, o piloto se mantém no meio. `e.corredor` = folga de cada lado em metros, ou `null`.
- **Queda:** evento `queda` (`causa`, `v`), depois `piloto_*` e `de_pe`. `e.piloto` vem em 16 peças para `Ponte.veste`; antes, faça `ponte.M = new Pessoa(E.quem).M`.
- **A pé:** `desce()`, `segue(x, z, rumo)`, `podeMontar(x, z)`, `monta()`. Se a moto está caída, ela é erguida em 1,5 s.
- **`carrega({ massa, x, y })`** ao pegar o pedido, `carrega(null)` ao entregar.
- **`bateu_no_carro`** traz `id` e o empurrão (`jx`, `jz`, em N·s) para o trânsito aplicar.
- `e.apoios`: `maoE`, `maoD`, `peE`, `peD` no mundo. `peE` é `null` com o pé no chão.
- Criança não pilota: o construtor recusa.

## parkour.js: a decisão
```js
const C = Cenario.doJogo(shared, { materialDe: (caixa) => 'reboco' });     // uma vez
C.poeCarros([{ id, x, z, yaw, v, len, larg, alt }]);                       // só os de perto, antes de decidir
const p = decide(C, { x, y, z, rumo, v, altura: 1.75, folego: 1, sola: 'tenis', molhado: 0, mao: 'livre', pe: 'E', quer: 'sobe' });
```
`quer: 'desce'` é a tecla C. `mao`: `livre`, `uma`, `nenhuma`. `pe`: o pé que está no chão agora. `rumo` 0 olha +Z. Tudo em metros e segundos.
- **`p === null`**: nada à frente. **`p.mov === 'nada'`**: há obstáculo e não dá; `p.porque` diz por quê. `solta: true`: largue o que está na mão e decida de novo.
- **`p.mov`**: `sobe_pe`, `pisa_em_cima`, `passa_por_cima`, `mao_e_pe`, `passa_de_lado`, `senta_e_gira`, `escorrega_de_quadril`, `apoia_e_sobe`, `agarra_e_puxa`, `parede_1`, `parede_2`, `canto`, `tenta_e_volta`, `passa_agachado`, `rasteja`, `salta_vao`, `salta_e_agarra`, `pula_para_baixo`, `pendura_e_solta`, `escala_grade`, `escada_marinheiro`, `usa_apoio` (vá até `p.apoio` e decida de novo).
- **`p.ancoras`**: `{ parte, t0, t1, p, n, dono, local, mu, pede, escorrega }`. `parte`: `peE`, `peD` (sola), `maoE`, `maoD` (palma na quina), `quadril`, `joelhoE`, `joelhoD`. `n`: normal da superfície. `dono` e `local`: carro, em eixos do carro.
- **`p.passada`**: `{ n, ajuste, impulso, comp }`: quantos passos faltam, quanto cada um estica (0,75 a 1,3) e qual pé sai do chão.
- **`p.quadril`** e `quadrilEm(p, t)`: a curva da bacia. **`p.trava`**: até aí dá para desistir. **`p.saida`**: `x, y, z, v, rumo`. **`p.queda`**: tipo, lesão e se o pé escorrega na chegada.
- A cada quadro, com carro: `if (!atualiza(p, C, t))` desiste ou solta.
- **Marcas na caixa** (`extraDe: (caixa) => ({ ... })` no `doJogo`): `escada: true` (marinheiro, até 14 m), `barras: true` (grade de barra vertical, sem onde pisar), `perigo`: `caco`, `lanca`, `choque`, `telha`. Grade fina de `mat: 'grade'` até 4,5 m é escalada pela trama.
- **O perigo no plano:** `p.machuca = { t, tipo, parte, lesao }`, `p.rasga`, `p.quebra = [{ t, p }]` (telha), `p.solta` (choque), `p.cobre` quando `q.pano` é `'jaqueta'`. Sem fôlego no meio da subida: `p.ate` é até onde vai antes de descer.
- **Com os clipes da Animação:** `paraClipe(p, q, movimentos)` devolve o plano com o nome de `campo/parkour/movimentos.json`, ou `{ mov: 'nada', porque, era }` quando não há clipe que sirva. `q.corpo = movimentos.corpo.m` ou `.f` põe o alcance daquele corpo no lugar de `altura`.
- **Descer (`quer: 'desce'`):** até uns 1,9 m, ou andando até 2,4, cai agachado; correndo até 3,5, rola; parado e mais alto, pendura e solta.
- **Para a Animação:** `paraAnima(p, q)` devolve o objeto de `campo/parkour/FORMATO.md`. É esse o formato combinado; o plano inteiro vai junto em `inteiro`.

## Sintomas de peça quebrada: `sintomas.js`
A **regra é do Dano** (`mecanica.js`): ele diz quanto cada peça perdeu. Aqui é só o que se sente ao dirigir. O `carro.js` chama sozinho quando `carro.dano` é o `efeito` do Dano; o `ligar-fisica.mjs` põe `efeito.est = mecanica.est` no `poeDano`.

| Vem do Dano | O que o carro faz |
|---|---|
| `efeito.torque` | perde força |
| `est.motor` abaixo de 0,5 | um cilindro morto: soluço no ritmo do giro (abaixo de 0,2, dois). A média de força não muda, quem tira é o `torque` |
| `est.cambio` abaixo de 0,85 / 0,7 / 0,4 | troca lenta / uma marcha arranha e não entra / duas. `efeito.marchas` limita a mais alta |
| `efeito.puxa`, `est.toe` | puxa de lado, volante fora do centro |
| `est.cambagem`, `est.susp`, `est.roda` | aro torto: a carga da roda sobe e desce a cada volta, volante e carro tremem |
| `efeito.altura` | canto arriado (mola). `est.susp` também tira amortecedor |
| `est.folga` | o volante anda e a roda não |
| `efeito.freio[i]` | freia menos daquele lado e puxa; disco torto pulsa |
| `efeito.arrasto[i]` | pneu ou lata pegando, segura o carro |
| `efeito.apagado`, `eletrica` abaixo de 0,5 | direção pesada devagar; sem motor o pedal endurece depois de umas três pisadas |

O Dano pode mandar direto, e aí eu não deduzo: `efeito.cilindrosMortos`, `marchasRuins: [3]`, `discoTorto[4]`, `direcaoPesada` 0 a 1, `travada[4]`.
**Para Som, Animação e painel**, `carro.S.sai`: `tremeVolante` (graus) e `hzVolante`, `treme` (m/s²) e `hz`, `cilindros`, `folga`, `pesada`, `pedalDuro`, `freioPuxa`. Eventos em `carro.eventos`: `{ tipo: 'arranhou', marcha }` no manual, `'patinou'` no automático. `carro.S` é `null` em carro sem dano.
Cada pancada em `casca.golpes` leva agora `energia` em joules. A ficha tem `cilindros` e `direcaoAssistida`.

## Corpo de quem dirige: `motorista.js`
```js
const m = new Motorista({ jeito: 'duas', cinto: true, airbag: false, semente: 3 });   // jeito: duas, umdedo, janela, curvado
const s = m.doCarro(dt, carro);                    // carro da Física
const s = m.passo(dt, { vx, vy, vz, yaw });        // trânsito simples
```
Graus: `lado` (+ direita), `frente` (+ para a frente), `cabLado`, `cabFrente` (relativos ao tronco), `olha`; `cima` em metros. `volante` em graus; `maoE` e `maoD` = ângulo da mão no aro (`null` = fora do volante); `trocaMao` 1 a 0; `maoMarcha`, `embreagem`, `acelerador`, `freio`, `cinto` de 0 a 1; `airbag`, `largou`, `g`.

## O que a mão sente no volante: `volante.js`
`carro.js` cria e chama sozinho, em todo carro, batido ou não. Leia `carro.V.sai`: `torque` (N·m na mão), `peso` 0 a 1, `leve` 0 a 1 (perto de escorregar, boiando ou com a frente vazia), `boia`, `treme` (graus) e `hz`, `banco` (m/s² no assento), `junta` (1 a 0, pancadinha de emenda de placa), `frente` (carga na frente, 1 = vazio), `puxa` (um lado segura mais), `piso` e `som`. Em chão ruim a roda desvia de verdade frações de grau. No jogo: `dirigir.d.meu.fis.fis.V.sai`. O `motorista.js` já soma o tremor ao volante.

## Regra do motor e notas por carro (`campo/carros/visor/mecanica.js`, do Dano)
`notasDe(itemDoCatalogo)` devolve `{ lataria, frente, mecanica, vidro }`; vai em `criaMecanica({ notas })`. O `ligar-fisica.mjs` faz isso no `fazMec` do jogo, **desde que o `encaixa.mjs` do Dano tenha rodado antes**. Teste com a física: `node testes/motor.mjs --todos`.

## Chãos da cidade: `pisos.js`
24 nomes que valem em `ter.zona(x0, x1, z0, z1, nome)`, em `laje(..., { piso: nome })` e no `atrito(nome, molhado, sola)` do parkour. `CHAOS[nome].som` dá a família de som. Chão que muda a cada ponto: `ter.pisoDe = (x, z, era) => nome ou null`. `sujo('asfalto_velho', 'oleo', .7)` devolve o nome de um chão com camada: `oleo`, `folha`, `terra`, `areia`, `borracha`, `lixo`, `sabao`.

## Ar da rua: `ar.js`
```js
const ar = new Ar({ media: 2, dir: 0, tetoEm: (x, z) => alturaDoTetoOuNull });
ar.carro(id, x, z, yaw, v, { len, larg, alt, CdA }); ar.passo(dt);     // por quadro, cada carro perto
ar.em(x, y, z, out);                                                    // [vx, vy, vz, rasgo]
const f = ar.fogo(x, y, z, kW, diametro); f.kW = 3000; ar.apaga(f);
```
`rasgo` (m/s) é o quanto a fumaça se desmancha ali: use para mexer o ruído. Para o shader: `ar.paraShader(camX, camZ, float32de32)` e `GLSL` (`arDoCarro`), só com a esteira em linha reta. Também: `alturaChama`, `pluma`, `jatoTeto`, `empuxo`, `esfria`.

## Nada atravessa nada: a máquina de prova
`node testes/atravessa.mjs PASTA/paulista [minutos] [saida.json]` abre o jogo, toma conta do relógio e grava quanto cada par entrou. Precisa do Playwright (`PLAYWRIGHT=` diz onde) e das bibliotecas do jogo em disco (`LIBS=pasta:pasta`). Uma hora simulada leva uns 40 minutos. `EXIGE=1` faz sair com erro se houver par fora da meta. `atravessa-olho.js` mede, `atravessa-robo.js` anda, `atravessa-donos.mjs` diz de quem é.

## Materiais (`materiais.json` e `materiais.js`)
```js
const M = criaMateriais(tabela);
M.peso('aco_chapa', { area: 1.2, esp: .7 });            // kg; esp em mm
M.par('asfalto', 'aco_chapa', { molhado: .5 });         // { mu, e, faisca, som }
M.pancada('aco_chapa', 'concreto', 40, { area: 6 });    // 40 J: { a: { estado, grau, modo, J }, b: {...}, mu, e, faisca, som }
M.peca('porta_frente', { carro: 1050, semVidro: true }); // kg
```
Estados: `nada`, `marca`, `deforma`, `quebra`. Fonte de cada número em `fontes`; `est` é estimado.

## Peças soltas do carro (`pecas.js`, em cima do `soltos.js`)
```js
const P = new Pecas(soltos, M);
const p = P.arranca('porta_frente', { x, y, z, q, v, w }, medidasDe('porta_frente', a, b, { vidro: true, amasso, carro: massa }));
soltos.passo(dt); P.passo(dt);   // P.eventos: bateu, vidro, raspa, pisada, parou, sumiu
// desenho: posição p.s.x, y, z e giro p.s.qx..qw, no centro de massa; p.cg diz onde ele fica na malha
terreno += P.calco(x, z, chao);  // altura do calço debaixo da roda
P.pisa(x, z, N, Fx, Fz, dt);     // o peso da roda vai para a peça
```
Poste redondo: `soltos.fixoForma(giro([[0, .1], [3, .1]]), x, y, z, { mat: 'concreto' })`. Teste: `testes/pecas.mjs`.

## Carro contra moto
Com `Moto` e `Carro` no mesmo `Mundo`, a pancada forte solta os dois: `m.caida` fica verdadeiro, `m.corpo` é a moto como corpo rígido (sem o peso do piloto) e sai o evento `queda`. Quem recebe cria o piloto: `mundo.poePessoa(Pessoa.doPiloto(evento, quem))`. O corpo já bate na moto (`m.solido()`), no carro e no chão. Evento novo: `moto_bateu` `{ v, x, y, z, nx, ny, nz, E, alvo }` (normal: do alvo para a moto). Teste: `testes/carro-moto.mjs`.

## A batida por dentro do carro (`choque.js`, com `cabines.json`)
```js
const o = new Ocupante({ cabine: cabines['421'], cinto: true, airbag: false, dirige: true });
o.bate(daFisica(dvx, dvy, dvz));        // mudança de velocidade do carro na pancada (m/s, eixos da Física)
const s = o.passo(dt);                  // todo quadro; custa zero quando não há batida
// s.bacia, s.tronco, s.pescoco, s.cabeca, s.pos, s.maos ('aro', 'escorrega', 'solta'), s.tonto, s.apagou, s.volta, s.largado
for (const e of o.eventos.splice(0)) … // toque, pancada (ponto, normal, força), vidro (teia ou estoura), airbag, maos, fim
```
Eixos da Animação: +X esquerda, +Y cima, +Z frente. Criança: `bate()` devolve `false` e nada se mexe. Teste: `testes/choque.mjs`.

## Jogador varrido (`varre.js`)
```js
const V = new Varre({ caixas: boxes, troncos: trees });
V.anda(P, vel, dt, { carros: V.perto(veiculos, P, infoDe, rumoDe), extra: (P) => augusta.empurra(P) });   // { tocou, preso }
```
Encaixe: `node ligar-varre.mjs PASTA/paulista`. Se uma caixa for trocada por outra sem mudar a quantidade, chame `V.refaz()`. Teste: `testes/varre.mjs`.

## Porta: vizinho, peso e mão (`vizinhos.js`, `porta-carro.js`)
```js
const p = new PortaDoCarro(dobradicasDoCarro(info.pronto).porta_f_e, { vidros: 0, trancada: false });
const { ate, quem } = livre(p.d, { x, y, z, ux, uz }, { canos, rets });
p.maos = maoQueLeva(p, angulo);                     // ou [{ em: 'borda', F: 40, para: 'fecha' }]
const s = p.passo(dt, { g, vento: [frente, direita], limite: ate });   // s.macaneta, s.ang, s.estado
```
Eventos: `maçaneta`, `trinco`, `trancada`, `encostou`, `batente`, `meio_trinco`, `bateu`. Testes: `testes/vizinhos.mjs`, `testes/porta-carro.mjs`.

## Puxar alguém do carro (`puxar.js`)
`new Puxao({ quem, alvo: { massa, sexo, cinto, resiste } })`, `p.puxa(0..1)`, `p.passo(dt)`, `p.soltaCinto()`. Saída e eventos no cabeçalho do arquivo. Teste: `testes/puxar.mjs`.
