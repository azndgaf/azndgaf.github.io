# Sibipiruna (30/12)
Três portes: `adulta` (10,5 m), `larga` (8,4 m, copa baixa) e `nova` (5,2 m). Feita galho por galho; folha desenhada folíolo por folíolo, na medida da Embrapa e da ESALQ. Metros, +Y cima, zero no pé do tronco, rua para +Z.

| Arquivo | Triângulos à vista | Usar |
|---|---|---|
| `sibipiruna-<porte>-l0.gltf` | adulta ~330 mil, larga ~260 mil, nova ~50 mil | até 18 m, com Nanite |
| `-l1` | adulta 24 a 31 mil | 18 a 60 m |
| `-l2` | 64 | longe: duas folhas cruzadas |
| `sibipiruna-calcada.gltf` | ~30 mil | só para a `adulta`: 3,0 x 2,6 m de passeio que a raiz levantou |

**Estação:** cada arquivo tem todas; mostre **um** nó de cada: `folhas_verao|primavera|inverno`, `tufos_primavera` (cacho) ou `tufos_inverno` (vagem), `chao_verao|primavera|outono|inverno`. Outono: `folhas_verao` com o tom puxado para o amarelo. O `-l2` usa `longe_<estação>`.

**Material da folha (`M_folha`):** recorte em 0,4, dois lados, modelo **Two Sided Foliage**, com `T_sib_folha_luz.jpg` na cor que atravessa. É ela que acende a copa contra o sol; o glTF não leva essa ligação, tem de ligar à mão. Relevo OpenGL: inverta o verde.

**Vento, já na malha** (UV 1 e UV 2, para não pintar a cor de vértice):
- UV1.x quanto o tronco verga · UV1.y fase do galho · UV2.x quanto a folha treme · UV2.y sombra de dentro da copa.
- Ponto de partida: tronco 4 a 10 cm no topo, ciclo de 3 a 5 s; galho 3 cm com a fase; folha 1 cm, 2 a 4 vezes por segundo. Temporal: cinco vezes isso.
- A importação pode virar o Y da UV (vira `1 - y`); confira na primeira.

**Tronco:** `M_caiada` tem estampa própria, uma volta no tronco do chão a 1,25 m: cal gasta de baixo para cima, borda torta no alto. Para tronco sem cal, use `M_casca` com a UV vezes (2 na adulta e 1 nas outras; 1,56). Gire e varie a escala entre 0,9 e 1,1 para não repetir.

**Pele refeita às 00h50** (pedido da Direção): cal branca com fresta fina; terra de três misturas com pedrisco, bituca e graveto em volume; folha que acende contra o sol.

**Conferido no Blender, pelos próprios `.gltf`:** primavera, verão e inverno, contra o sol, 20 cm da raiz, fila com os três níveis. **Não vi na Unreal**, não medi custo e **o vento não foi animado**.

**Fraco:** a borda reta da calçada precisa emendar com a da rua; de muito perto o `-l2` mostra as duas folhas; galho cruza galho em alguns pontos da copa; não medi quantos.

**Peso:** 74 MB de malha e 44 MB de textura. **Fonte:** `../fonte/`: `folhas.py`, `casca.py`, `pronto.py assa`, `pronto.py longe <porte>`, `pronto.py junta adulta larga nova`, `prova.py`. Tudo nosso, nada baixado.
Medidas: Embrapa, Espécies Arbóreas Brasileiras, vol. 3 (alice.cnptia.embrapa.br/alice/bitstream/doc/1136659/1); ESALQ/USP (esalq.usp.br/d-plant/node/2893).
