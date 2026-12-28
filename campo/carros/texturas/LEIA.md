# Texturas e materiais dos carros
62 conjuntos em WebP, 39 MB com as versões de longe (fora `fonte/`, que o jogo não carrega). Tecido, couro, plástico, carpete, forro, borracha, metal, ferrugem e asfalto vêm de **foto escaneada CC0**; pneu, mostrador, placa e máscaras são desenhados em código. O tamanho real está em `indice.json`; `escala: estimada` quer dizer que o site não informa a medida e ela foi acertada pelo grão.
**Ver:** servidor local em `campo/carros` (ex.: `python3 -m http.server`), abrir `texturas/catalogo.html` (veste o `prova/hatch-l0.glb`) e `texturas/pintura.html`.
**Refazer:** `sh gera/tudo.sh` (uns 3 minutos). `gera/confere.py` confere emenda, versões 512, normais e peso.

## Usar
```js
import { abre, criaMateriais, vesteCarro } from './texturas/materiais.js';
import { limpaQuadro } from './texturas/paineis.js';           // também liga mostrador, tela, placa e lentes
const base = 'campo/carros/texturas/'; await abre(base);
const M = criaMateriais(base, { pintura: 'prata', epoca: '2014', pneu: '185_60_r15', banda: 'comum', gasto: false, roda: 'liga', placa: 'mercosul', placaN: 7, farolAmarelo: 0, noite: false });
vesteCarro(gltf.scene, M); limpaQuadro(gltf.scene, false);     // true só na época 2000, cujos aros são os do modelo
M.pintura.userData.pintura.sujeira.value = .6;                 // também poeira, barro, risco, pingo, pano, queimado, lascado, ferrugem
M.mostrador.userData.vivo.poe({ kmh: 62, rpm: 2400, comb: .5, temp: .5, avisos: ['seta_e', 'motor'], noite: true });
```
`epoca`: `70`, `80_popular`, `80_esportivo`, `2000`, `2014`, `2026`. `longe: true` usa a pasta `512/`. Carro distante: `criaPintura({ leve: true, ... })` tira o código de sujeira.

## Chuva, vidro e luzes
```js
import { agua } from './texturas/agua.js'; import { acende } from './texturas/materiais.js';
agua.uChuva.value = 0.8; agua.uTempo.value += dt;              // vale para a lataria e os vidros de todos os carros
acende(gltf.scene, { farol: 1, lanterna: 1, freio: 0, seta_e: pisca, seta_d: 0, re: 0 });   // farol 2 = alto. 3o argumento: ganho, se a exposição do jogo for outra
```
- **Gota:** cresce, engorda e some; filete desce aos trancos, deixa rastro, lava a poeira. A gota some quando o pixel passa de 5 mm (uns 5 m de distância); dali em diante fica só a lâmina de água.
- **Vidro** (`vidro.js`): `esp` em metros, absorção por espessura, segunda reflexão deslocada, beira verde pela distância até a borda, gota que inverte a rua. A mistura é pré-multiplicada (`CustomBlending`): se trocar por `NormalBlending`, o reflexo some.
- **`medeBorda(malha)`** grava o atributo `borda` (metros até a beira da peça). `vesteCarro` já chama. É o que põe sujeira na fresta e ferrugem na quina. Roda uma vez no carregamento; em L2 para baixo dispense.
- **Limite de 16 atributos:** `borda` é um atributo a mais. No carro do trânsito, que já usa todos, chame `vesteCarro(raiz, M, { borda: false })`: perde a sujeira na fresta, a ferrugem na quina e a beira verde do vidro, e o resto continua.
- **Pancada:** se a malha tiver `dTinta` (0 a 1), a pintura mostra a lasca por ponto: tinta, primer, aço.
- **Lâmpadas** são achadas pelas malhas `bulbo` e `ambar`; não precisa marcar nada no modelo.
- **Trocar uma foto:** edite `fonte/LISTA` e dê push; o Actions baixa. Depois `python3 gera/fotos.py && python3 gera/atlas.py`.

## Convenções
- Arquivos: `<nome>_cor` (sRGB), `<nome>_normal` (OpenGL, +Y para cima), `<nome>_orm` (R oclusão, G rugosidade, B metal). Mesmo nome em `512/`. Faixas de pneu e disco têm 1024 de comprimento em `512/`. Ali a rugosidade já compensa o relevo perdido, para não cintilar.
- Escala: UV em metros dividido por `metros` do `indice.json`. `triplanar()` faz isso sozinho e funciona em malha sem UV.
- Plástico, tecido, couro, carpete, forro, borracha e metal fundido entram por **projeção triplanar em metros**, porque o UV do hatch tem escalas diferentes em cada peça.

## Material por nome
| Nome | O que usa | Observação |
|---|---|---|
| `pintura` | `pintura.js`, `pintura/`, `mascara/` | 5 tipos, 14 cores prontas em `CORES` |
| `vidro` | `vidro.js` | 4 mm, `fume` 0 a 1 |
| `lente` | `lente/farol` + `lente/ranhura` (anos 70 e 80) | `farolAmarelo` 0 a 1 |
| `lanterna` | `vidro.js` + `lente/gomo`, vermelha | `acende()` |
| `lente_re` | `vidro.js` + `lente/gomo`, incolor | acende âmbar com a seta |
| `refletivo` (novo) | `lente/prisma` | olho de gato no para-choque, se modelar |
| `cromado`, `refletor`, `espelho`, `farol_fundo` | só números | |
| `rua/asfalto` | foto | usado no chão das páginas de teste; serve para o jogo |
| `aro` | `metal/liga` ou `metal/roda_aco` | `metal/liga_usinada`: face inteira de 46 cm, centro no meio, não repete; `_aniso` é o mapa de anisotropia |
| `calota` | `metal/liga` escurecida | |
| `disco` | `metal/disco_riscado`, `metal/disco_enferrujado` | u = volta, v = raio de dentro para fora |
| `tambor`, `pinca` | `metal/fundido` | |
| `pneu`, `pneu_lado` | `pneu/lateral_<medida>_<novo ou gasto>` | u = volta no sentido horário vista por fora, v = do talão ao ombro |
| `banda` | `pneu/banda_<comum, misto, esportivo>_<novo ou gasto>` | u = volta, v = largura INTEIRA |
| `borracha` | `plastico/borracha` | |
| `plastico` | `plastico/parachoque_novo` ou `_desbotado` | |
| `preto_liso` | `plastico/preto_brilhante` | |
| `placa` | `criaPlaca(base, semente, { cinza })` | UV em metros, centro no meio |
| `painel` | `painel_couro`, `painel_areia` ou `soft_touch` | conforme a época |
| `tecido`, `tecido2` | lateral e miolo do banco | veludo, xadrez, pontilhado, malha preta, couro liso, couro perfurado |
| `forro`, `carpete`, `couro` | `tecido/forro`, `tecido/carpete`, `tecido/couro_liso` | |
| `mostrador` | classe `Mostrador` | 24,8 x 7,75 cm; posições em `painel/mostradores.json` |
| `tela` | `tela/radio_2000`, `multimidia_2014`, `multimidia_2026` | dia e noite; malha com mais de 13 cm recebe a multimídia |

| `motor_bloco`, `motor_tampa`, `radiador`, `escape`, `aco`, `pintura_fosca`, `reservatorio`, `bateria_polo`, `cinza` | `cofre/*`, `metal/*` ou só números | cofre do motor |

Os demais nomes do ateliê (`aro_escuro`, `miolo`, `ambar`, `bulbo`, `cinto`, `serigrafia`, `marca`, `ponteiro`, `lente_grossa`, `preto`, `painel_claro`) também saem de `criaMateriais`.

## Pneu
Os 4 sulcos do `comum` e do `esportivo` caem no lugar dos sulcos modelados em `hatch.py`. Com banda lisa o normal faz o serviço todo. O `esportivo` é direcional: a seta aponta para o sentido horário visto por fora, então no lado direito do carro use u crescente como está e no esquerdo gire a banda (u = 1 - u). Limite: na lateral do lado esquerdo a seta aponta ao contrário do giro, porque a arte é uma só.
Medidas reais usadas: volta 1,82 m (comum), 1,98 m (esportivo), 2,33 m (misto).

## Máscaras (lineares, triplanares, em metros)
| Arquivo | R | G | B | Lado |
|---|---|---|---|---|
| `mascaras_a` | sujeira de rua | poeira | barro de caixa de roda | 1,0 m |
| `mascaras_b` | risco | pingo de chuva seco | marca de pano | 0,5 m |
| `mascaras_c` | ferrugem (campo) | verniz queimado (campo) | lascado de pedrinha | 0,8 m |

"Campo" é um valor contínuo: compare com `1 - quantidade` e a borda sai recortada. A ferrugem nasce embaixo do carro; com o atributo de vértice `borda` (0 a 1) e `borda: true`, nasce na quina da chapa.

## Placas: nenhuma pode existir
O formato é impossível de propósito. Mercosul sai **LLLNLLN** (o real é LLLNLNN) e a cinza sai **LLN-NNNN** (a real é LLL-NNNN). O emblema do bloco é uma versão genérica, as letras são desenho próprio e o quadradinho não é um código legível. As 8 prontas de cada tipo estão em `placa/placas.json`.

## Atlas para o jogo
`atlas/interior`, `atlas/borracha_metal`, `atlas/cofre`, 2048, com `atlas/atlas.json` (`caixa` em pixels a partir do canto de cima, `metros`, `faixa`, `pinta`). Repetir dentro da caixa, sem linha na emenda:
```glsl
vec2 m = uvMetros / metros, f = fract(m); vec4 c = caixa / 2048.;   // c.y conta do topo
vec2 uv = vec2(c.x + f.x*c.z, 1. - c.y - c.w + f.y*c.w);
vec4 cor = textureGrad(atlas, uv, dFdx(m)*c.zw, dFdy(m)*c.zw);      // a sangria aguenta até o mip 4 (3 nas faixas)
```
Números das 14 tintas em linear: `tintas.json`.
