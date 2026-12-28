# Luz do jogo
| Arquivo | Faz |
|---|---|
| `luz.js` | porta de entrada: o jogo só fala com ele |
| `ceu.js`, `astro.js` | ar, sol, lua, estrelas, nuvens e a sombra delas |
| `sombra.js` | sombra do sol em 4 mapas parados e 1 do que anda |
| `rebatida.js` | sondas de luz indireta; oclusão, contato e reflexo de tela |
| `noite.js` | postes, vitrines, faróis e giroflex em grade |
| `pedir.js` | **o que os outros pedem:** letreiro, janela, lâmpada, tempo |
| `cor.js` | exposição, curva, realce, grão, raios de sol |
| `mapa.js`, `base.js` | mapa de alturas da cidade; qualidades e relógio da placa |
| `ligar.mjs` | liga tudo no jogo | 
| `teste/estabilidade.mjs` | reprova a versão se a luz bugar |
| `janela.html` | prova da luz que entra pela janela |
| `ver.html` | o jogo com controle de hora, clima e qualidade |

## Ligar (dev)
```bash
node campo/luz/ligar.mjs paulista --ver     # só confere se os trechos existem
node campo/luz/ligar.mjs paulista           # copia para paulista/js/luz/ e faz 48 trocas em 7 arquivos
node campo/luz/teste/estabilidade.mjs --dir=. --npm=pasta/node_modules --q=med --rapido   # cerca de 10 min em 2 núcleos sem placa; --q=ultra leva mais
```
Se a versão mudou um trecho, o script diz qual e **não grava nada**. Rode uma vez só por cópia. `shadow.js` deixa de ser usado.

**Contrato:** materiais novos recebem luz usando o `LAMP` do `shared.js` (nomes antigos valem) e estas funções: `sunShadow(ponto, normal)`, `ambiente(ponto, normal)` e `lampLight(ponto, normal)`. Custa 4 leitores de textura; o limite do WebGL2 é 16 por material.
- Malha que anda: `userData.part = 'carros'` ou `'pedestres'`, ou `userData.vivo = true`. Shader próprio no vértice precisa de `userData.matSombra`.
- Luz que anda: ponha em `luz.vivas` a cada quadro (`farol(...)`, `giroflex(x, y, z, t)`).
- Mudou a cidade (bloco novo): `luz.assa()`.
- Teleporte ou troca seca de hora: `luz.agora()`.
- Área coberta hoje: x de -360 a 960, z de -160 a 80 (`area` no construtor). Fora dela há sol, céu e sombra, mas sem poste nem sonda.

## O que é aproximação
**Traçado de raio pela placa de vídeo não existe no navegador** (nem WebGL2 nem WebGPU dão acesso). O que há aqui:
- **Sondas:** raios de verdade, mas traçados na CPU, aos poucos, contra um mapa de alturas de 1 m. Não conhecem cor de parede nem objeto pequeno; o segundo rebatimento em diante é estimado.
- **Oclusão, contato e reflexo de tela:** só enxergam o que está na imagem. Nada vem do quadro anterior, por isso não há fantasma.
- **Asfalto molhado:** continua sendo o espelho plano do dev, que é melhor que reflexo de tela.
- **Nuvens:** volume de verdade, desenhado no domo do céu, um pedaço por quadro. Não dá para voar por dentro.
- **Parede da luz de poste:** decidida na altura do peito (3 m), em 64 direções. Marquise deixa passar.
- **Lua:** aparece no lugar e na fase certos, mas não ilumina a rua: o clarão da cidade é muito mais forte.

## Pedir luz
**Unidade única:** 1 = 10 lux no chão. O poste de LED da avenida dá 2,6. Intensidade = candela ÷ 10.
**Limite:** 960 luzes paradas na cidade e 24 que andam (alta). Em cada casa de 8 m, 16 paradas e 12 que andam; passou disso, as mais fracas dali não entram e o console avisa.

**Letreiro (Materiais, Marca, Obra)**
```js
import { daMarca, letreiro, lux } from './luz/luz.js';
const l = daMarca(loja, { x, z, nx, nz, piso });      // lê a peça do campo/marca/letreiros/letreiros.json; nx,nz apontam para a rua
luz.fixa('cantina-tia-zuleika', l);                    // luz.fixa(id, []) apaga
lux(l, x, y, z);                                       // confere no papel quantos lux chegam ali
```
`letreiro({x,y,z,nx,nz,larg,alt,cor,forca,tecnica,tubo,idade,dupla})` é a versão à mão. cd/m²: acrílico 280, lona 170, letra-caixa 70, painel de LED 160; neon de vidro 28 cd por metro de tubo, neon de LED 38. **São estimados.** `GANHO = 1,8` é escolha de direção. A cantina dá 6,8, 9,4 e 5,4 lux a 0,6, 1,5 e 3 m da parede.
A placa em si brilha pelo material dela; isto é só o que ela derrama. Pisca: chame `fixa` só ao ligar e desligar, não a cada quadro.

**Janela (Interiores, Obra)**
```js
import { uniformesJanela, GLSL_JANELA, ajustaJanelas, tempo } from './luz/pedir.js';
ajustaJanelas(u, janelas, janelas.map((j) => luz.pelaJanela(j)));   // no jogo; numa página solta, tempo(data, nuvem, eixo)
// no material do cômodo: luz += luzJanela(posicaoNoMundo, normal);
```
`janelas: [{x,y,z, nx,nz (para DENTRO), larg, alt, folhas:[2,1], caixilho, cortina}]`. Até **4 por cômodo**. Uma vez por segundo basta. Dá sol com caixilho e borda macia, e céu ou luz da rua como luz de área. **Não faz sombra de móvel:** some um mapa de sombra seu. Lâmpada: `lampadaDeComodo('led quente 9W')` dá `{cor, intensidade}` para `PointLight` com `decay 2`; no máximo 4 por cômodo.

**Som, Sistemas**
`luz.estado()` → `{solElev, dia, postes, chuva, nuvem, neblina, raio}` (0 a 1). `luz.postes()` → `[{x,y,z,tipo:'led'|'sodio'}]`, 140 hoje, para o zumbido do sódio. Viatura: `luz.vivas.push(giroflex(x,y,z,t))` a cada quadro; o vermelho está no máximo quando `sin(9t) = 1`.

## Luz assada e prova contra o Cycles
O jogo carrega sozinho `dados/vao.*` (0,8 MB): luz rebatida do vão do MASP às 15h, traçada fora do jogo. É uma grade por posição no mundo, então serve a qualquer malha e **não usa segundo UV**. Vale só perto do sol das 15h; longe dele apaga aos poucos e voltam as sondas.
Refazer (ferramentas de trabalho, com caminhos do contêiner escritos no topo): `prova/exporta.mjs` (tira a cena do jogo), `prova/alvo.py` (imagem-alvo), `prova/assa.py` (a grade), `prova/revela.py` (mede a diferença). Câmeras em `prova/cameras.json`; os trios antes, depois e alvo em `prova/par-*.jpg`.

## Fogo, fumaça e foco (28/12)
- `fumaca.js`: volume por raio até ~15 m, cartão com luz de seis lados no resto. `luz.fumaca.solta(tipo, {...})`, `.doCarro(c, info, v)`, `.guardados`.
- `ligar-fogo.mjs PASTA/paulista`: por último na receita; troca os cartões do Dano.
- `prova/fumaca/gas.c` (simulador nosso), `empacota.py` (volume), `folha.py` (cartões), `tudo.sh`.
- `foco.js`: `luz.foco = { d, f }`, só para cena filmada. Planos da abertura em `prova/planos.json`.
- `lataria.js`: sonda da rua, brilho dos postes no verniz e tinta queimada.
- `carimba.mjs`: copia os módulos para as páginas de prova e põe o mesmo número de versão em tudo. Rodar antes de cada envio.

## Abertura ao vivo (28/12, tarde)
`abertura/abertura.js` (planos, câmera, luz de cena), `volante.js` (motorista e espelho), `vultos.js` (muro e corredores), `planos.html` e `planos.js` (prova em cima do jogo que está no ar). `neblina.js`: camada rente ao chão, `luz.baixa.op`. `luz.clarao`: clarão da cidade. `luz.porta` e `luz.cabine`: luz cortada pela porta e pelo teto do carro. `luz.cena`: até seis luzes soltas, somadas às do fogo.
O espelho do carro é desenhado, não é reflexo de verdade. O vão aceso no espelho da rua é um cartão que só o espelho vê.

## Fogo no carro inteiro
`cofre0/1/2` no motor, `cabine` (teto, peitoril e colunas na simulação, vidros já estourados), `coluna` (4,5 x 9 m). Refazer: `prova/fumaca/gas.c` com `b` e `p`, depois `empacota.py`. `fumaca.teto(x, z)` diz a altura da laje; hoje só o vão do MASP. A camada na laje é ruído que cresce, não simulação. A sombra no chão é a de um cone, não a do volume. `brasa.js`: 56 fagulhas por fogo, sem conta no processador.
