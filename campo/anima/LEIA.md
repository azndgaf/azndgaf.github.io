# Animação
`ver.html` mostra tudo: lista à esquerda, corpos embaixo, câmera livre, 1ª e 3ª pessoa. Abrir por servidor (`python3 -m http.server` na raiz do repositório). Os corpos vêm de `azndgaf.github.io/paulista/assets/pessoas/`; outro lugar: `?pessoas=/caminho/`. Ir direto: `?clipe=volante&corpo=4`.

## O que tem
| Arquivo | Conteúdo |
|---|---|
| `clipes/base-m.glb`, `base-f.glb` | 73 e 74 clipes: andar (34 e 35 jeitos), correr (4), parado (8 mais 2 de celular), partir e parar, virar, guia e escada |
| `clipes/roubo-m.glb`, `roubo-f.glb` | `ladrao_` e `vitima_` de `soco`, `volante`, `puxao`, `rendido`, `fuga`; mais `ladrao_entrar`, `ladrao_sair`, `ladrao_ao_volante` |
| `clipes/clipes.json` | ficha: duração, velocidade, apoio de cada pé, e nas cenas porta, eventos e pegas |
| `clipes/carga-m.glb`, `carga-f.glb` | porta-malas (abrir, fechar, guardar e pegar longa, jogar e pegar bolsa), longa nas costas e nas mãos, uma e duas bolsas |
| `clipes/loja-m.glb`, `loja-f.glb` | porta, prateleira, pagar, sacolas, comer, beber, sentar, cama, geladeira |
| `clipes/corpo-m.glb`, `corpo-f.glb` | levantar (9), sentar tonto, tropeço em quatro direções, parede ao lado e à frente |
| `anima.js` | o que o jogo chama |
| `aovolante.js`, `volante-dados.js` | quem dirige: mão no aro, troca de mão, marcha, pedais, corpo, olhar, batida, cinto e air bag |
| `portas.js` | onde se pega na porta de cada um dos catorze carros |
| `pegas.js`, `PEGAS.md`, `oficina/confere-pegas.mjs` | ponto de pega de qualquer objeto: formato, código e conferidor |
| `maos.js`, `maos.html` | mão que fecha por contato (cilindro, bola, cápsula, caixa) e a página com câmera de perto |
| `aovolante.html` | prova de quem dirige: doze carros, oito situações, seis jeitos |
| `junto.html` | cena 2: tomar o Tor Quintal, com Física, Sistemas e Som ligados |
| `corpo.js` | ponte com o corpo físico (`campo/fisica/corpo.js`) |
| `objetos3d.js` | objetos e móveis de prova, só para o visor |
| `oficina/` | como os clipes são feitos |

## Ligar no jogo
```js
import { abreBanco, Ator, novoRoubo, podeTomar } from './anima.js';
const banco = await abreBanco('.../clipes/');
const p = new Ator(rig, banco, { sexo: 'm', jeito: 'gingado', semente: i, chao: (x, z) => altura });
p.anda(dt, { x, y, z, vx, vz, olhar, mira });   // escolhe e mistura parado, passo, trote, corrida e pique
p.camada('andar_celular_orelha'); p.camada(null); // tronco separado das pernas
p.toca('virar_esq_90', { fim: (o) => {} });       // o.x, o.z, o.rumo: onde a pessoa terminou
p.nivel = 0;                                      // 0 perto; 1 sem dedos nem trava; 2 sem pé nem mão (longe)
```
**Tomar o carro.** Cada carro tem o seu encaixe, tirado do json dele. Leve o ladrão até `enc.parte` (x, z do carro), rumo −72° (eixos do carro: +Z frente, +X esquerda, origem no chão entre os eixos), e chame:
```js
import { encaixe } from './carros.js'; const enc = encaixe(json);
const r = novoRoubo(banco, { carro: { raiz, ocupantes, ...enc }, ladrao, vitima, cena, aviso });
r.passo(dt); porta.rotation.y = -r.porta;         // radianos
```
- `cena` vazia sorteia. Sem `vitima`, toca `entrar`. **Com `crianca: true` em `ocupantes`, devolve `null`: não começa.** `podeTomar(carro)` serve para esconder a dica da tecla F.
- `aviso({ tipo })`: `macaneta`, `porta_abre`, `soco`, `cabeca_volante`, `buzina`, `puxa`, `empurra`, `cai`, `ordem`, `grito`, `porta_bate`, `marcha`, `tomado`, `no_volante`, `vitima_livre`.
- `encaixe(json)` acerta a mão na maçaneta, na porta e no volante, recua o corpo até o banco e baixa a cabeça no vão. Testado em `tor-quintal`, `tor-caixote`, `tor-terceirao` e `druida`, em `tomar.html`. Carro novo: ponha `pivos.macaneta_f_e` e `vao_f: [forro, travessa da porta]` no json, ou meça com `oficina/bancada/carros3.mjs`. Sem isso ele estima.
- Boneco físico assume a vítima no evento `cai`: a cada quadro da cena `vivo.segue(dt)`; no `cai`, `r.soltaVitima(); vivo.derruba()`. Exemplo inteiro em `junto.html`.
- Fim de cena para quem saiu andando: `ator.assume(y)` devolve `{ x, z, rumo }` e o jogo segue com `anda()`.
- Câmera: `r.camera3(pos, alvo)` por fora; `ladrao.olho(pos, quat, dt)` nos olhos (esconda só a cabeça).

**Nas cenas do carro o `Bip01` leva a posição nos três eixos: não zere X e Z.** Nos clipes que andam no lugar, X e Z guardam só o balanço do quadril.

**Cada um do seu jeito.** Com `jeito: null`, o `Ator` escolhe por `{ idade, ritmo, passo, sexo, semente }`: `ritmo` é `calmo`, `normal`, `pressa` ou `cansado`; `passo` aceita os cinco nomes do gerador de gente. Por cima vem o trejeito da `semente` (coluna, ombro, cabeça, tamanho do braço e da passada, pé para fora), em `ator.trej`. Velocidade que combina: `ficha.v * ator.ritmo * ator.trej.passada`. Ver em `rua.html`.

## Parado com vida
Ligado sozinho em todo `Ator` de perto (`nivel` 0), por cima de qualquer clipe. Ver em `parados.html`, com botão para comparar com e sem.
- Respira de 12 a 18 vezes por minuto e fica ofegante depois de correr; troca o peso de perna com o pé preso no chão; pisca; olha em volta.
- `anda(dt, { ..., olhar })`: rumo em radianos para onde olhar. O olho vai primeiro, a cabeça depois. Até uns 35 graus só a cabeça vira; além disso a pessoa **pisa e gira o corpo** (`virar_*`). Se não quiser o giro, não passe `olhar` longe do rumo.
- `anda(dt, { ..., mira })`: ponto no mundo para encarar (`Vector3`).
- `ator.fica('parado_longa_costas')`: fixa um parado; ele respira, vira e anda normalmente. `ator.fica(null)` solta.
- `ator.fica('parado_solto')`: peso numa perna, braço rente ao corpo, dedos meio dobrados. É o parado de quem conversa ou espera sem fazer nada; também entrou no sorteio.
- **Tamanho e roupa saem do próprio corpo.** Não passe `escala`: o `Ator` mede a perna e a sola, escalado inteiro ou já nascido no tamanho dele. Também mede a largura do quadril vestido, uma vez por malha, e afasta a mão só o que falta. Crie o `Ator` com o corpo em repouso, já com a roupa.
- `ator.vida.liga = false` desliga tudo. Em rosto com formas (Marina, Nelson) os olhos são do `vida.js` do Gente, que roda depois.

## Cena com objeto (porta-malas, loja, casa)
```js
const r = novaCena(banco, { ator, nome: 'malas_guardar_longa', raiz: carro, objetos: { arma }, desvio, aviso });
r.passo(dt); tampa.rotation.x = r.tampa; tampao.rotation.x = r.tampa * 52 / 78; porta.rotation.y = r.folha;
```
- `raiz` é o referencial: o carro no porta-malas; no resto, o ponto onde a pessoa começa, de frente para +Z.
- A trajetória é do objeto, e a mão corre atrás dele. Cada clipe leva a trilha `obj_arma`, `obj_bolsa` etc.
- Outro encaixe: `desvio(alvo)` devolve a diferença em metros entre o seu ponto e `ficha.encaixe[alvo]`.
- Porta-malas: a pessoa começa em `z -2,52` do carro, no meio, de frente para a tampa.
- Coisa presa ao corpo andando: `prende(ator, 'andar_longa_costas', { arma })` pendura no osso certo.

**Objetos.** Origem e eixos (+Z frente, +Y cima): `arma` na empunhadura, cano para +Z; `bolsa` no meio do fundo, comprida em Z, alça a 0,345 m; `sacola` na alça, que corre em X; `lata`, `copo` e `produto` no meio do fundo; `celular` e `cartao` no centro, tela para cima.

## Corpo vivo (com a Física)
```js
import { CorpoVivo, Ponte } from './corpo.js'; import { Pessoa } from '../fisica/corpo.js';
const pessoa = new Pessoa({ sexo: 'm', massa: 76, ...new Ponte(ator).medidas });   // juntas tiradas do próprio avatar
const vivo = new CorpoVivo(ator, pessoa, { aviso });
mundo.passo();  vivo.passo(dt, { x, y, z, vx, vz, olhar }, terreno);               // no lugar de ator.anda()
if (vivo.voltou){ ({ x, z } = vivo.voltou); vivo.voltou = null; }                  // o corpo terminou em outro lugar
```
- Quem manda, `vivo.modo`: `anima` de pé, `fisica` no desequilíbrio e na queda, `levanta` no clipe.
- A cada quadro, `vivo.ponte.pecas` (centro e giro), `.juntas` (giro em relação à peça-mãe, o alvo dos músculos) e `.v` (`[vx, vy, vz, wx, wy, wz]`) saem do `Ator`. Tabela única peça e osso: `TABELA`.
- Levantar: `ponte.escolhe(pecas)` compara a pose caída com o primeiro quadro de cada clipe; machucado puxa para `levanta_ferido`.
- Pé firme já vem ligado no `CorpoVivo` (classe `PeFirme`, da Física), e `pessoa.pesDe` também.
- Voltar a andar: `vivo.retoma(({ x, z, rumo, v }) => ...)` toca `partir` ou `partir_esq`, com o pé que ficou para trás.
- Parede: `apoia_parede_lado` ou `_frente`, depois `apoiado_parede_*` em laço, depois `sai_parede_*`. `ficha.parede` traz ponto e normal.

## Medido em 28/12
- Antes e depois de cada clipe: `MEDIDAS.md`. Andando a 1,3 m/s pelo `Ator`: pé de apoio escorrega em média 0,1 a 0,4 cm, pior 4,5; acelerando de 0 a 5,5 m/s, pior 14,5 cm no instante de trocar de marcha.
- Escada: sola entra até 2 cm no degrau. Guia: até 2,8 cm.
- Pega da mão na roupa, homem contra mulher e mulher contra homem: pior 10 cm, por poucos quadros.
- 0,05 ms por pessoa perto, neste processador, sem contar o desenho.

## Refazer
```bash
# FONTES/conv/glb/*.glb: FBX da Rocketbox por fbx2gltf (npm), com -b --anim-framerate bake30
# FONTES/cmu/: clone de una-dinosauria/cmu-mocap
export FONTES=... PESSOAS=.../paulista/assets/pessoas/
node oficina/base.mjs -v && node oficina/roubo.mjs && node oficina/malas.mjs && node oficina/corpo.mjs && node oficina/loja.mjs && node oficina/confere.mjs
```

## Reações na rua
Estão na parte `corpo` do banco. Ver em `reacoes.html`.
```js
ator.reage('ombrada_esq');                                        // ou ombrada_dir: o lado do corpo que levou
ator.reage('protege_esq', { ate: () => carroParou });             // protege_frente, _esq, _dir: segura os braços até ate() ser verdadeiro
```
- Toca no tronco, nos braços e na cabeça, **por cima** do que as pernas fazem: a pessoa segue andando. Parada, quem protege o rosto usa o corpo inteiro: encolhe e recua um pé (o lugar novo vem em `fimAcao`, como nos giros).
- Sacola, celular e arma na mão voltam sozinhos depois. `ator.reagindo` diz o nome da reação, ou `null`.
- Com o `CorpoVivo` não é preciso chamar: ele ouve o `esbarrao` e o `desviou` da Física. Se o esbarrão desequilibra, a Física assume, e a pessoa olha para trás depois de se segurar.
- `toca('ombrada_esq')` toca o clipe de corpo inteiro, com o passo que abre para o lado, para cena combinada.

### Reclamar
`ator.reage('reclama_esq')` ou `reclama_dir`: andando, olha para quem bateu e abre o braço ("ô!"). `reclama_bracos` e `reclama_deixa` são de corpo inteiro, para quem está parado de frente.
- No `CorpoVivo` sai sozinho depois do encontrão, conforme o pavio: opção `bravo` de 0 a 1 (sem ela, vem da semente; acima de 0,5 a pessoa reclama). O aviso é `{ tipo: 'reclama', lado }`, para a voz.

### Levantar já andando
```js
vivo.passo(dt, { x, y, z, vx, vz, olhar, vai: true }, terreno);   // vai: esta pessoa quer seguir andando
if (vivo.voltou){ x = vivo.voltou.x; z = vivo.voltou.z; if (!vivo.voltou.andando) vivo.retoma((o) => { vivo.saiu = o; }); v = 0; vivo.voltou = null; }
if (vivo.saiu){ ({ x, z, v } = vivo.saiu); vivo.saiu = null; }     // daqui em diante o jogo anda com ela
```
- O último segundo do clipe de levantar é trocado pelo primeiro passo. Sem `vai`, ela levanta e para, como antes.
- **Não fixe `ator.fase` ao sair andando:** `casaFase()` acha sozinha o ponto do andar que combina com os pés.
- Exemplo inteiro em `reacoes.html`, cena "Levanta andando".

## No jogo, num comando só
```bash
node campo/anima/ligar-anima.mjs PASTA/paulista [--ver]      # abre com ?anima=nova; com a rua do Sistemas, ?anima=nova&rua=nova
```
- 20 trocas por texto, em `people.js` e `gente.js`. Mexe em arquivos diferentes do `ligar-rua.mjs`; com o `ligar-obra.mjs` da Luz, a ordem não importa. Trecho que mudou: diz qual e não grava nada.
- Os módulos vão para `js/anima/` (2 MB, medidos em disco). `jogo/assa.mjs` prepara os clipes; `jogo/jogo.js` liga; `jogo/coisas.js` é o que as pessoas carregam.
- **Longe** (até 300 m): 14 movimentos assados em textura no lugar de 3. **Perto** (até 12 m, 16 pessoas): o `Ator`.
- Lê do Sistemas: `p.gente.pose` (`roda`, `celular`, `encostado`, `sentado`), `estado`, `cel`, `guarda`, `gesto`, `idoso`, `aparencia.pessoa.mochila`. Sem `?rua=nova`, cada parado sai da semente.
- **Só senta em assento de verdade:** procura em `boxes` uma caixa entre 0,3 e 0,7 m de altura, 46 cm atrás. Sem ela senta no chão, e na chuva fica em pé. **Só encosta com parede de 18 a 45 cm atrás.**
- `life.people.anima.medidas` traz pessoas de perto, coisas desenhadas, triângulos e tempo.

## O que as pessoas carregam
Mochila (com alça), bolsa atravessada, sacola, copo, crachá, fone, guarda-chuva e celular. Medidas no corpo de cada avatar. Uma chamada de desenho por tipo.
- **Mão certa:** guarda-chuva e alça na esquerda; sacola, copo e celular na direita. Quem está com sacola ou copo não mexe no celular. Quem senta larga a sacola no chão.
- Quem leva o quê (`sorteia`, em `jogo/coisas.js`) sai de semente, hora, dia, idade, sexo e uniforme do avatar. **As proporções são chute meu.**

## Gestos da rua
`ator.reage('susto')`, `olha_o_ceu`, `estende_a_mao`, `cobre_a_cabeca` (com `{ ate }` segura), `abre_guarda_chuva`, `fecha_guarda_chuva`. Braço ocupado, por cima do andar: `ator.camada('braco_guarda_chuva', { masc: 'bracoE' })`, `braco_copo` (`bracoD`), `braco_alca` (`bracoE`).

## Rastejar de bruços
```js
ator.toca('rasteja', { laco: true, raiz: false, entra: .4 });   // cabeça para +Z, 0,55 m/s
ator.anda(dt, { x, y, z, vx, vz, olhar });                       // o clipe avança pelos metros andados e a pessoa vai com x, z
ator.acao = null; ator.quebra(.35);                              // parou: siga com o levantar
```

## Balcão e mão do jogador
Ver em `padaria.html`: a loja dos Interiores, a atendente e as mãos em primeira pessoa. Parte `balcao` do banco.
```js
const b = new Balconista({ banco, ator, lugar, materia: casa.materiais.gente, saco });  // lugar: Object3D no `loja.atendente`, +Z para o freguês
b.evento('pega_pao');                       // os nomes são os de campo/sistemas/balcao.js; o que chegar no meio espera a vez
b.quadro(dt, { mira });                     // no lugar de ator.anda()
b.maquina; b.guardaMaquina();               // { p, q } da maquininha estendida; chame guarda quando aprovar
b.oferta; b.entregue();                     // { p, q, obj } do saco estendido; ela segura até alguém pegar

const eu = new PrimeiraPessoa(corpo, banco, { sexo: 'm' });
eu.quadro(dt, { olho, yaw, chao, vx, vz }); camera.position.copy(olho).add(eu.puxa);   // puxa: o quanto o corpo se inclina para alcançar
eu.pega({ obj, de: { p, q }, larg, alt, prof, fim });          // +Z do objeto para longe de quem pega, origem no meio do fundo
eu.cartao({ obj, maquina: () => b.maquina, aprovou, fim });   eu.recebe({ obj, de, pegou, fim });   eu.naMao; eu.solta();
```
- O braço vai ao ponto exato, em qualquer altura: abaixo do alcance, a câmera desce junto. `eu.olhar` diz para onde virar os olhos.
- `unidade(produto, n)`, em `padaria.html`, copia da prateleira só o pacote que saiu, com a marca.
- Medidas que os clipes esperam (`LOJA`, em `oficina/balcao.mjs`): tampo a 1,27 m, a 38 cm do meio do corpo dela; cestão atrás a 1,05; balança 1,08 m à esquerda.

## Tomar o carro, policial e corpo do jogador (dentro do jogo)
`ligar-anima.mjs` liga tudo e pode rodar de novo em jogo já ligado: só completa o que falta. Rode depois do `ligar-ciclo.mjs`. Na v66 quem decide se liga é `js/placa.js`.

- `?anima=nova&teste=tomar`: carro parado na travessa. F começa; 1 soco, 2 cabeça no volante, 3 puxão, 4 rendido, 5 foge, 6 carro vazio, 7 abordagem; V troca a câmera; F com o carro parado, sai pela porta.
- `jogo/tomar.js` (`window.__tomar`): `comeca(carro, { cena, reacao, vit, regra, fim })`. `segura` fica verdadeiro até você sentar, e o ciclo do Sistemas espera por isso. `algema` fica verdadeiro durante a prisão, e a tela de detido espera. `aviso = (e, carro) => {}` entrega os eventos (macaneta, porta_abre, soco, buzina, porta_bate) para som e voz.
- Reações que dão errado: `arranca` (a mão chega à maçaneta e o carro vai), `tranca_a_porta` (puxa duas vezes e desiste), `luta` (abre, apanha e recua). São montadas com clipes que já existiam; não há golpe próprio da vítima.
- `jogo/jogador.js`: mesma interface de `js/corpo.js`, com o `Ator`. `corpo.ator`, `corpo.reage(nome)`, `corpo.fixa` (um parado fixo), `corpo.encara` (rumo).
- Policial: quem está em `aPe()` desce pelo lado certo, manda parar ou descer do carro, corre, e em `cobre` levanta a pistola. Você parado a menos de 7 m põe as mãos na nuca sozinho; se andar, baixa. Preso: é virado, algemado e só então a tela escurece.
- Clipes em `clipes/policia-*.glb` (`oficina/policia.mjs`): `desce_viatura_esq/dir`, `ordem_parado`, `ordem_sai_do_carro`, `mira_arma`, `arma_baixa`, `poe_maos_na_cabeca`, `maos_na_cabeca`, `algema_preso` + `algema_policial` (em par, o policial 58 cm atrás; a mão segue o punho pelos `contatos`), `algemado`.

## Falta
Porta-malas de sedã, furgão e caçamba (só o hatch foi feito: era o único com medida). Blocos 3 a 7, e do 8 a caminhada assada para a multidão de longe (hoje só há o nível 2, com esqueleto).

## Quem dirige
Abrir `aovolante.html`. No jogo entra sozinho com o `ligar-anima.mjs`: o seu corpo em qualquer carro da frota nova e, a menos de 12 m da câmera, até dois motoristas da rua.
```js
import { novoMotorista, novoCinto } from './aovolante.js'; import { cabineDe } from './volante-dados.js';
const m = novoMotorista(ator, { carro: cabineDe(linhaDaFrota), raiz, estilo: 'janela', semente: 7 });   // raiz: Object3D do carro, +Z frente, +X esquerda, zero no chão entre os eixos
m.passo(dt, { esterco, v, ax, ay, az, marcha, trocando, rpm, gas, freio });  // m/s², eixos do carro: frente, esquerda, cima
m.giro              // rad. O carro desenha o aro com ele (no jogo: c.giroV)
m.batida(dx, dz)    // quanto a velocidade mudou, m/s, eixos do carro
m.olho(pos, dt)     // câmera de dentro
```
Não há clipe: braço, perna e dedo são calculados a cada quadro sobre a respiração sentada, por isso serve a qualquer carro que diga onde estão o volante e o banco. Jeitos: `duas_maos`, `alta`, `janela`, `um_dedo`, `cambio`, `curvado`.

## Parkour
Abrir `../parkour/prova.html`. `clipes/parkour-m.glb` e `-f.glb` têm nove movimentos; `parkour.js` dobra cada um até o obstáculo de verdade (altura, borda, velocidade de chegada). Quem decide é a Física (`paraClipe(decide(C, q), q, movimentos)`), no formato de `../parkour/FORMATO.md`; `campo/fisica/testes/sorteados.mjs` sorteia 500 obstáculos das duas ruas; o que cada movimento pede está em `../parkour/movimentos.json` (gerado por `oficina/movimentos.mjs`).
```js
const p = novoParkour(banco, { ator, plano, aviso });      // banco aberto com a parte 'parkour'
if (!comecou) comecou = p.prepara(dt, { x, y, z, v });     // andando até lá: passe p.prep.k no `sent` do ator.anda, e o pé certo pisa no ponto
else p.passo(dt);                                          // até p.pronto; siga de p.saida = { x, y, z, rumo, v }
```

## Queda de moto (`queda.js`, `maonocorpo.js`, `corpo.js`; prova em `queda.html`)
```js
import { defende, jeitoDe } from './queda.js'; import { MaoNoCorpo } from './maonocorpo.js'; import { CorpoVivo, Ponte } from './corpo.js';
const p = Pessoa.doPiloto(evento, { sexo, ...new Ponte(ator).medidas }); defende(p, { jaViu: true });   // jaViu: viu a batida chegando
mundo.poePessoa(p); const vivo = new CorpoVivo(ator, p, { dor: { MaoNoCorpo, jeitoDe }, capacete }).jaCaindo();
vivo.passo(dt, no, ter);   // vivo.jeito = { jeito: 'leve' | 'ombro' | 'perna' | 'cabeca' | 'grave', lado }
```
- `defende` só escolhe a pose que o músculo procura; a conta é da Física. Serve para qualquer `Pessoa` que cai.
- Quem levanta de `perna` anda com `ator.poeJeito('mancando')`. Quando o giro parado do Ator acaba (`ator.fimAcao`), o jogo adota o x e o z que vêm nele.
- Medir: `node campo/anima/oficina/queda.mjs --todos` (400 quedas, com e sem defesa); `queda-treina.mjs` procura números melhores.

## Gente andando certo
`node campo/anima/oficina/anda-certo.mjs <pasta paulista>` reprova pé arrastado, perna cruzada, gente de costas, bacia que rebola e braço longe do corpo. Causas e medidas em `ANDAR-TORTO.md`.

## Corpo e moto não ocupam o mesmo lugar
`foradamoto.js`: `foraDaMoto(p, moto, { destino })` empurra cada parte do boneco para fora de motor, tanque, quadro, garfo e rodas; `longeDaMoto` diz a folga que sobra; `limpaPe(ator, moto, dt)` tira pé e canela do corpo com clipe. Quem usa é o `corpo.js`: basta dar a moto. Quem levanta confere antes onde o clipe termina e gira a saída para o lado livre.
