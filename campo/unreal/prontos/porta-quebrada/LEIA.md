# A porta arrombada: popular, apartamento e blindada
Metros. Fotos: `popular.jpg`, `apartamento.jpg`, `blindada.jpg`, todas tiradas só com estes arquivos, em luz de corredor. **Visto no Blender, não na Unreal nem medido na RTX 2060.** Parede, piso e lâmpada das fotos são cenário e não vêm.

| Arquivo | Porta | Tranca | Fases (triângulos) |
|---|---|---|---|
| `porta-popular.glb` (29 MB) | madeira maciça de almofada, 80 x 210 x 3,5 cm, tinta verde velha | comum | `inteira` 10,8 mil, `marcada` 10,8, `lascada` 37,3, `aberta` 39,4 |
| `porta-apartamento.glb` (29 MB) | lisa, 4 cm: folheado, chapa, sarrafo e régua de borda | reforçada | `inteira` 6,9 mil, `marcada` 6,9, `lascada` 36,5, `aberta` 39,2 |
| `porta-blindada.glb` (9 MB) | aço grafite, 5,6 cm | multiponto | `inteira` 8,2 mil, `marcada` 32,5, `castigada` 32,5. **Não abre no chute** |

Cada GLB traz todas as fases no mesmo lugar, em nós separados: `popular_inteira`, `popular_marcada`... **Mostre uma só.** As peças têm o nome da fase na frente (`aberta_folha`).

## Quando trocar
- **Comum e reforçada:** 1º golpe, `marcada`. Metade dos golpes da tabela, `lascada`. Último, `aberta`.
- **Blindada:** 1º golpe, `marcada`; do 4º em diante, `castigada`, e fica assim. **A regra tem de mudar:** `PORTA-UNREAL.md` dá 8 a 12 golpes para a multiponto ceder. Pela ordem nova, porta blindada não cede; o golpe só faz barulho.
- Troque no quadro da pancada, com poeira e 0,1 s de tremor de câmera, para esconder a troca.

## Como montar
- **Origem** no pé da porta, do lado da dobradiça. Quem chuta está em -Y (Z do glTF positivo); a folha abre para dentro do cômodo.
- **`<fase>_giro`** é o eixo da dobradiça e leva tudo que é da folha. Em `aberta` ele já vem a 58 graus: para animar o tranco, parta de 0 e deixe bater e voltar.
- **Soltas** (`ripa_*`, `chapa_*`, `lasca_*`, `guarnicao_meio`): pivô no centro de massa. Vêm deitadas no chão. No `porta-*.json`: massa, `sai_de` (de onde saiu, com a porta fechada) e `no_chao` (pose final, que você pode ignorar e soltar no Chaos a partir de `sai_de`). Eixos do JSON: x largura, y para dentro, z cima.
- **Presas** (`presa_*`): lascas que continuam na porta ou no batente. Colisão convexa por peça; na folha, uma caixa.
- **Fechadura:** é a de Materiais (`prontos/fechadura/`), com as três partes numa malha só e 2,9 mil triângulos por fora, 1,4 mil por dentro. O pivô de `fechadura_fora` é o mesmo zero do arquivo dela (eixo do miolo, na face da porta): para o minigame em close, esconda `fechadura_fora` e ponha a dela no mesmo lugar e giro. A de dentro é a mesma espelhada, porque o arquivo dela só tem a de fora.

## Materiais
- `folha`: a porta inteira, 1024 x 2048. `fecho_<fase>`: o pedaço em volta da fechadura, 2048 x 4096, só na fase em uso. `fundo_`, `batente_`: o mesmo do lado de dentro e no batente. `miolo`, `borda`, `chapa`: madeira aberta, repete a cada 10 x 40 cm, no rumo da fibra.
- Mapas cor, normal (padrão glTF, verde para cima) e ORM.
- **A tinta estoura antes da madeira:** ela sai em lascas a partir da racha de verdade daquela porta, mostra a massa e depois o miolo claro.

## Conferido
- `ferramenta/confere.py` cruza a malha de todo par de peças, em todas as fases: **zero cruzamentos** nas três (folga de 0,15 mm). Nada abaixo do chão.
- As lascas soltas saíram do buraco que ficou. As 16 pequenas são avulsas.
- Volume e densidade dão a massa: 640 kg/m³ na popular e 560 na de apartamento são **estimativa**.

**Refazer:** `PORTA_TMP=/tmp/p/popular python3 faz.py popular` (e `apartamento`, `blindada`), 1 a 5 minutos cada. Outra cor de tinta: `popular()` em `peles.py`. Outra racha: mude os números de `corte()` em `racha.py`.
