# Obra: a cidade em 3D

Recebe os dados do Urbanista e ergue a rua: prédio, calçada, ladeira, mobília, fiação, luz e colisão. Primeira quadra: Rua Augusta, da Paulista à Rua Luís Coelho.

**Ver voando:** abrir `ver.html` num servidor local (`python3 -m http.server` em `campo/obra`) ou por https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/obra/ver.html. N noite, C chuva, WASD voa.

## Ligar no jogo
```js
import { criaObra } from './obra/js/carga.js';
import { lit } from './shared.js';
const dados = await (await fetch('obra/dados/quadra1.json')).json();
const obra = await criaObra({ THREE, scene, base: 'obra/', dados, lit });   // lit é opcional; com ele a obra pega sol, sombra e LED do jogo
// a cada quadro
obra.atualiza(camera.position, dt);
obra.ambiente({ noite: 1 - U.day.value, molha: U.wet.value, chuva: U.rain.value, acesas: .4 });
// física e gente
obra.dentroDaObra(x, z)  // aqui vale o chão da obra, não o groundH
obra.altura(x, z)        // pista, sarjeta, guia, calçada, rampa e raiz, em metros; 2,6 µs
obra.colisores(x, z, 40) // caixas {x,z,hx,hz,ang,y0,y1} e cilindros {x,z,r,y0,y1}; ang = giro do eixo x para o z
```
**Tirar da main antes:** chão e lajes do `ground.js` entre x = 545 e 600, de z = 24 em diante; e em `osm_leste.js` os retângulos que começam em `[508.9, [511, [516.3, [531.7, [577.6, [584.1, [586.9, [594.3, [596.6, [603.4`. Os prédios 1693 e 1712 da main ficam: a obra faz só o embasamento deles, que a ladeira descobre.
**Três coisas do jogo que não valem aqui:** o reflexo plano do asfalto (a rua é inclinada, o molhado é do próprio material), a grade de postes a cada 32 m do `LAMP` e o `vitrineLight`. A obra traz a própria luz num mapa que anda com a câmera.

## Como funciona
| Arquivo | Papel |
|---|---|
| `js/predio.js` | `predio(malha, recorte, lote, nivel, altura)`: sobrado, anos40, anos60, galeria, comercial (anos 80), hotel, atual, vidro, estacionamento; e `fundo` |
| `js/rua.js` | uma função de altura só, usada por malha, prédio, mobília e física. Guia com canto arredondado sai do próprio cálculo |
| `js/mobilia.js` | poste, fiação, árvore, orelhão, ponto, banca, lixeira, semáforo, placa, hidrante, tapume, bueiro, boca de lobo |
| `js/material.js` | um material opaco e um de recorte para a cidade inteira; camadas em `sampler2DArray` |
| `js/carga.js`, `js/operario.js` | células de 128 m construídas num Worker; um índice só por célula, então cada célula custa de 2 a 4 chamadas |
| `ferramentas/` | assar texturas, letreiros e salas; `quadra1.py` (dados + acabamento); `testes.mjs`; `foto.mjs` (com `FURO=1` procura furo) |

Níveis de detalhe do prédio: até 42 m, 120 m, 330 m e além. Lote novo: siga `dados/quadra1.json`. A mesma quadra sai igual em qualquer máquina (sorteio pelo `id` do lote).

## O que ainda não está bom
- Taxa de quadros **não medida**: aqui não há placa de vídeo.
- Manequim e gente dentro das salas são simples; de lado e colado no vidro, a sala mostra que é imagem.
- O tijolo usa foto de placa de concreto recortada em fiada. Fotos pedidas ao dev em `ferramentas/fotos.json`.
- Altura dos dois prédios entre z = 84 e 124 (lado par) é nossa: o contorno vem do OpenStreetMap e não aparece no GeoSampa.
- Largura e ladeira da Luís Coelho: estimadas.

## Loja: pontos, porta e janela
`obra.lojas()` e `obra.loja(id)` devolvem a ficha das lojas já carregadas; `dados/quadra1-lojas.json` é a mesma coisa em arquivo (refazer: `node ferramentas/lojas.mjs quadra1`, que também avisa se alguma placa não cabe). Id: `lote:térreo`, como `o2:0`; lado de esquina leva um `e` (`i1559e:1`).
Quadro da loja: `grupo.position = origem`, `grupo.rotation.y = giro`; origem no meio da frente, no piso; x à direita de quem olha da rua, y para cima, z para fora.
- `letreiros[]`: `ponto` (`letreiro_1..n`), `peca` (id no `letreiros.json` do Marca), centro `x y z`, `larg`, `alt`, `fundo_max`, `apoio` (parede, vidro, teto, chao, outro). `provisorio: true` pede conferência.
- `parede`, `vao`, `vitrines[]`, `porta`, `planta` (espaço livre para o cômodo), `sala_falsa` (o que o vidro mostra), `calcada` (altura da rua em relação ao piso), `semente`.
- `obra.fabricado(id, true)`: some com a placa de textura e o toldo. `obra.interior(id, true)`: tira a sala falsa, põe vidro transparente e abre a colisão. `obra.porta(id, 0..1)`: só com o interior ligado.

## Trecho do MASP (`dados/masp.json`, `js/marco.js`)
`ferramentas/masp.py CAMINHO/paulista` gera os dados (contornos do OpenStreetMap, ODbL). O que é único na cidade fica em `js/marco.js` e entra por `marcos: [{ tipo, x, z, r, h }]`: `masp`, `vao`, `esqueleto`, `trianon`, `canteiro`. Campos novos: `plano: true` (rua sem caimento, na altura do `groundH`), `corte` (até onde o chão vai), rua com `fecha: true` (começa no primeiro ponto), lote com `solto: true` (fachada nas quatro faces), lote `tipo: 'praca'` (só reserva o chão).
Material novo: camada 16, concreto de forma. Prédio de fundo: janela com recuo calculado no material.

Piso da calçada: `piso` no lote ou `piso_calcada` na rua, com um nome de `PISOS` em `js/rua.js`. `grafite` é o da Paulista (concreto liso, junta a cada 4 m). No material, `p1 * 10` = 5 é o grafite e 6 a faixa tátil.
Coisas da calçada: o campo `miudeza` dos dados traz tampa, poço, corte serrado e papel com posição, tirados de `campo/cidade/dados/miudeza-*.json`; onde ele existe, o sorteio de tampa fica desligado.

## Encaixe na Paulista do jogo
`ferramentas/ligar-masp.mjs PASTA/paulista`, depois do `ligar.mjs` da Luz: liga o trecho em `?masp=novo`. `js/encaixe.js` tem `limpa()` (tira malha, cópia, colisão e halo antigos da área) e `recorta()` (tira dos dados o que ficaria em cima do que o jogo mantém). Mudou `masp.json`? Rode `node ferramentas/caixas.mjs masp`, que refaz a colisão em arquivo.

`ferramentas/no-jogo.mjs` fotografa o jogo com o trecho ligado e conta as texturas de cada material: o Direct3D para em 16.
Prédio de trás com `ficha` (de `campo/cidade/dados/masp-predios.json`): `fundoFicha` em `js/predio.js` faz um retângulo por coluna, e o material lê a janela em `dados/masp-janelas.png`.

## Sombra
A obra não projeta sombra com a malha que aparece na tela: cada célula tem uma malha só de sombra (`userData.sombra`, nível mais simples, sem miudeza). `material` e `castShadow` das malhas principais não devem ser ligados por fora.

## Luz assada: segundo UV
`dados.uv2 = { perto, longe }` (texels por metro) cria o atributo `uv1`; `js/uv2.js` faz a conta, igual no jogo e no exportador. Um mapa por malha, sem mipmap, no máximo 1600 x 1600 (`uv2.teto`): célula cheia demais baixa a densidade sozinha. Exemplo pronto em `malha/masp/`. `ferramentas/glb.mjs` exporta para o Blender, `ferramentas/para-prova.mjs` exporta no formato de `campo/luz/prova`, `ferramentas/teste-uv2.mjs` confere.

## A Augusta no jogo (`?augusta=nova`)
Vai junto no comando único (`campo/luz/ligar-obra.mjs PASTA/paulista`); quem escreve no jogo é o `ferramentas/ligar-augusta.mjs`. Convive com `?masp=novo`: as duas obras dividem as texturas.
- `js/augusta.js`: `prepara()` limpa o que o jogo tinha ali, põe a colisão (`dados/augusta-caixas.json`, refeita por `node ferramentas/caixas.mjs augusta`) e responde a altura da ladeira por `RELEVO.h` do `shared.js`, então gente, jogador, carro e câmera usam o mesmo `groundH` de sempre.
- `js/augusta-fisica.js`: a laje plana do motor sai da rua e entra a malha da ladeira.
- `js/espelho.js`: reflexo da rua molhada num plano inclinado. O espelho do jogo só vale na Paulista.
- `js/padaria.js`: Flor da Augusta (`o1:2`) com o interior dos Interiores. Em jogo: `__augusta.padaria` tem `casa` (o que `criaInterior` devolve), `local(x, z)` e `mundo(x, z, y)`. Abre às 5h30, fecha às 22h.
- `js/espera.js`: a tela de carga espera os trechos novos, com limite de 60 s.
- São duas quadras, da Paulista à Rua Antônio Carlos, num arquivo só: `dados/augusta.json`. Refazer, nesta ordem: `quadra1.py`, `quadra2.py`, `lojas.mjs augusta`, `testes.mjs dados/augusta.json`, `caixas.mjs augusta`, `vias.mjs` (tudo em `ferramentas/`) e `node ../luz/prova/luzes-obra.mjs augusta dados/augusta-luzes.json`. O `quadra1.json` segue valendo para quem só usa a primeira.
- A altura do carro do trânsito na ladeira é do `campo/carros/ligar-frota.mjs`, e só dele. O `carro()` do `augusta.js` apenas esconde quem sai da pista.
- Prova: `ferramentas/anda-augusta.mjs` anda, entra na loja e dirige.

## A rua de casas (Rua Jatobá-Mirim)
Liga na Luís Coelho, para leste da Augusta, e acaba na rotatória. Vai junto em `?augusta=nova`, sem comando novo.
- `ferramentas/casas.py` (depois do `quadra2.py`): leva o levantamento da Cidade para os eixos do jogo, junta os dois relevos numa superfície só e escreve tudo no `dados/augusta.json` (lotes `casa` e `murada`).
- `js/casa.js`: muro, portão, jardim, fachada, telha, edícula, raiz na calçada. `medidas(lote, alt)` é a régua única: quem desenha, quem pisa e quem bate usam a mesma.
- `js/casas.js`: em jogo, `__augusta.casas`. Carrega o cômodo a 17 m da porta, no máximo três casas vivas, solta a 34 m, abre a porta a 2 m e empurra na medida exata. A pé o muro é daqui; as caixas com sétimo número 1 em `augusta-caixas.json` são só para o carro.
- `js/casa-dentro.js` e `js/casa-operario.js`: o de dentro, **provisório**, com paredes e móveis dos Interiores. Para trocar, basta o `operario.js` deles conhecer `casa` e apagar o desvio em `nasce()`.
- `dados/augusta-luzes.json` é lido daqui (`obra/dados`), não de `js/luz`.
- Provas: `ferramentas/teste-casas.mjs [id]` (planta e caminho), `ferramentas/anda-casas.mjs APOIO PASTA [ids | carro]` (no jogo).
- `dados/casas-vias.json`: percurso do carro, calçadas e portões, para o Sistemas.

## Bordas para o parkour
`node ferramentas/bordas.mjs augusta|masp` escreve `dados/<trecho>-bordas.json`; `js/bordas.js` lê e procura, e tem o formato comentado no topo. Sai da geometria que se vê: o modelador anota cada caixa (`Malha.solido`) e cada perigo (`Malha.perigo`: lança, cerca, concertina, caco), e a ferramenta mede de 20 em 20 cm. Peça nova feita com `caixa()` já entra; feita com `painel()`, chame `m.solido(...)`.
`abreBordas(json).noCenario(C)` põe os volumes no `Cenario` de `campo/fisica/parkour.js`, com material e dono. `rota()` confere se há caminho por cima.

## Que chão vai em cada lugar
`js/chao.js` decide, por sorteio com semente e pela época do prédio: 14 calçadas e 8 pistas, cada pano com idade, umidade, sujeira e uso. A malha, o degrau da divisa (até 4,5 cm), o material, o som e a física leem dali.
- Em jogo: `obra.chao.piso(x, z)` devolve `{ onde, tipo, fisica, idade, umidade, sujeira, uso, oleo, lote }`; `fisica` é o nome em `campo/fisica/pisos.js`.
- Em arquivo: `node ferramentas/chao.mjs augusta|masp` escreve `dados/<trecho>-chao.json` e **reprova trecho de mais de 20 m com um chão só**.
- No material: pista usa a camada `30 + tipo`, com `tinta.a` = idade e `tinta.b` = umidade; calçada usa `40 + tipo`, com `tinta.a` = sujeira, `mater.z` = 0,3 + 0,7 × uso (abaixo de 0,3 o `vesteObra` troca o piso), `mater.w` = idade, `aux.z` = tom e `aux.w` = largura da calçada em dm + 0,9 × umidade. `ochao()` roda depois do `vesteObra`, então o asfalto do Materiais segue por baixo.

## O que se mexe na rua
`js/vida.js`, em jogo `obra.vida` (`.estado` mostra o que está vivo): 12 papéis e 16 folhas que o vento e o carro levam, gota do ar-condicionado com a mancha embaixo, roupa no varal, banca aberta das 6h às 21h (`obra.vida.hora(h)`, chamada pelo jogo). Vento de `window.__ar.em(x, y, z, saida)` se existir; senão, uma rajada daqui; `obra.vida.vento(x, z)` ajusta.
`ferramentas/vida.mjs` (**roda depois de `casas.py`** e pode repetir) põe lousa, buraco com cavalete e varal nos dados. `ferramentas/lousa.py` escreve as lousas em `tex/miudos_*`; rode de novo se `assar.mjs` refizer essas imagens. Ordem inteira: `quadra1.py`, `quadra2.py`, `casas.py`, `vida.mjs`, `lojas.mjs augusta`, `caixas.mjs augusta|masp`, `vias.mjs`, luzes, `chao.mjs`, `bordas.mjs`.

## Forma de colisão e ponto de pega
`js/formas.js` tem uma forma por tipo de peça da rua, no formato de `campo/anima/PEGAS.md`: a mesma para bater e para pegar, vazada onde se passa. Traz também `mat`, `massa` (kg, **estimada**, não pesada) e `como` (`chao`, `parafuso`, `solto`, `balanca`) para `campo/fisica/PESO.md`.
- `node ferramentas/formas.mjs augusta|masp` mede a forma contra a malha (reprova sobra de mais de 3 cm, saco de lixo 6,5 cm), confere as pegas e escreve `dados/<trecho>-formas.json`. **Mudou o desenho de uma peça, rode.**
- Em jogo: `const F = await carregaFormas('augusta'); F.perto(x, z, 2)`; `F.noMundo(o, p)` leva o ponto ao mundo; `F.grades` = `[x, z, ângulo, meia largura, y0, y1, passo das barras]`.
- `dados/<trecho>-caixas.json` sai das mesmas formas (`planta()`), só com caixa de pé: serve ao andar e ao carro de hoje, mas não sabe passar por baixo.
- `node ferramentas/degrau.mjs augusta|masp` compara a altura que o pé recebe com o chão que se vê. `&formas=ver` no `no-jogo.mjs` desenha as formas por cima da foto.

## Terceira quadra
A rua vai até a Matias Aires (z 403). Ordem inteira: `quadra1.py`, `quadra2.py`, `casas.py`, `quadra3.py`, `vida.mjs`, `lojas.mjs augusta`, `testes.mjs`, `caixas.mjs`, `formas.mjs`, `bordas.mjs`, `vias.mjs` e as luzes (`campo/luz/prova/luzes-obra.mjs augusta`). Marcas novas: camada 3 do atlas (`tex/marcas_*`, feitas por `ferramentas/marcas.py`). A célula só carrega perto: `raio` em `criaObra` aceita função.
