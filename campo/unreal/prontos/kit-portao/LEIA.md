# Kit de portões e grades (casa de lote 5 x 10)
Seis desenhos, medida por número, uma folha de ferro só. Metros, Y para cima. Origem: canto esquerdo do vão, no chão; X direita de quem está na rua, Z para a rua. Normal em **OpenGL**. **Só visto no Blender.**

**De onde veio:** olhei ruas da Vila Natal e do Parque Santa Cecília no Street View, só olhar. O que se repete lá: portão rente à calçada, debaixo da laje; faixa vazada em cima; número, carta e campainha no pilar ao lado. Nenhuma casa, número ou placa foi copiada, e nenhuma foto foi guardada.

| Peça | O que é | Abre | Triângulos |
|---|---|---|---|
| `basculante` | lambril em pé, duas fiadas de furo | sobe | 4,1 mil |
| `duas_folhas` | zinco em ponta de diamante, barra em cima, corrente | gira | 2,5 mil |
| `correr` | chapa azul de tinta sobre tinta, janelinha do cachorro | corre no trilho | 1,8 mil |
| `social` | lambril de zinco cru, porta de gente ao lado | gira | 3,1 mil |
| `grade_lanca` | vergalhão, lança, S e anel soldados na barra | gira | 7,5 mil |
| `aluminio` | ripa branca, faixa inclinada, motor | corre | 2,7 mil |

## Montar
1. O vão na parede é **L + 0,15** de largura e **H + 0,07** de altura. O batente encosta no pilar: aí é a emenda.
2. `portoes.json`: para cada um, o nó que mexe, o eixo (**em Blender, Z cima**), graus ou metros e o som. O pivô já está no nó.
3. Colisão: `UCX_*` no próprio arquivo, uma caixa por folha. `grade: true`: bala e olhar passam. A caixa da folha anda com ela.
4. Outra medida: `python3 obra/palmeiral/kit-portao/portoes.py`, mudando `MED`. As barras e os gomos se refazem, nada estica. Entre 2,40 e 5 m; os limites de cada um estão no `portoes.json`.

## Material (um mestre, seis instâncias)
Texturas de 1,20 m que emendam: `mascara` (**linear**; R = ordem em que a tinta cai, G = escorrido, B = variação), `ferrugem`, `normal`.
Cor do vértice (**linear**): R = apanha, G = limo, B = água que escorre.
```
perda  = idade * (0,02 + 3,6 * vR²)
nu     = perda > mascara.R            -> ferrugem, rugosidade 0,86, metal 0
fundo  = perda + camada * (0,35 + 1,4 * vR) > mascara.R   -> cor velha
resto  = cor * (0,62 + 0,70 * mascara.B)
escorrido = mascara.G * (1,3 * vB + 0,10) * (0,22 + 4,5 * idade)  -> 4f2a18
limo   = vG * limo * (0,45 + 0,9 * mascara.G)                     -> 3d3b2a
         (no muro: vG * limo * 1,5 * mascara.B, que é mancha e não listra)
```
Números de cada portão em `portoes.json`. `idade` 0 é novo; 0,035 é cuidado; 0,10 é usado; 0,20 é largado. O gabarito completo, nó por nó, é a função `material()` em `portoes.py`. O glTF sai só com a cor lisa.
## De perto: o que se vê a 20 cm (Interiores)
Vem **depois** das contas acima, sem mexer na malha. Fotos: `foto-ferragem-antes-depois.jpg` e `foto-doze-no-sol.jpg`. Gabarito, nó por nó: `perto.py`, ao lado de `portoes.py`.
Três texturas de **30 cm** que emendam (UV do kit x 4), todas **lineares**: `T_kit_perto` (R risco, G dedo e graxa, B flor do zinco), `T_kit_esmalte_normal` (cerda, casca de laranja, gota) e `T_kit_flor_normal`. Normais em OpenGL: na Unreal, inverter o verde.

`acab` já vem em cada receita do `cores.json`:

| acab | rugosidade | verniz | rug. do verniz | normal da cerda | desbota | metal |
|---|---|---|---|---|---|---|
| esmalte (novo) | 0,30 | 1,0 | 0,055 | 1,0 | 0 | 0 |
| acetinado (cuidado) | 0,40 | 0,45 | 0,24 | 0,8 | 0,05 | 0 |
| fosco (usado, largado) | 0,74 | 0 | | 0,55 | 0,55 | 0 |
| eletrostatica (alumínio pintado) | 0,42 | 0,30 | 0,30 | 0,45 | 0 | 0 |
| aluminio (natural) | 0,38 + 0,08 R + 0,06 G | 0 | | | 0 | 0,88 |
| zinco | 0,52 - 0,27 B + 0,10 G | 0 | | flor 0,9 | 0 | 0,92 |
| cromado | 0,13 + 0,22 R + 0,16 G | 0 | | | 0 | 1 |

Verniz é o Clear Coat. Se pesar, só os de `idade` 0 precisam dele.
```
novo (idade < 0,02): cor = mistura(cor, cor da lata, 0,72)          sem nuvem
desbota  = desbota * (0,35 + 0,45 * altura de 0,3 a 2,2 m + 0,35 G) -> saturação x 0,80, valor x 1,16
ferrolho = vértice (0,90 0,10 0,50) +-0,03 -> aço 5c5b5a riscado, rugosidade 0,27 + 0,20 R, metal 1; a tinta fica só onde G - 0,25 R > 0,70
dobradiça = vértice (0,55 0,50 0,90) -> graxa 040302 a 3 cm da junta, mais escorrido de 20 cm na chapa
mão      = até 11 cm do trinco e do puxador (pontos em TRINCO) -> cor x (0,34 0,27 0,20), até 62%; no fosco lustra (-0,34)
poeira   = normal para cima > 0,45 -> 95876f, até (0,10 + 0,55 * limo)
```
## Cores: `cores.json`
**24 receitas prontas** (`foto-cores-24.jpg`): desenho, cor, cor de baixo, estado e muro. É só trocar número na instância; a malha é a mesma.
- **Esmalte no ferro:** branco, gelo, areia, marfim, cinza, cinza médio, grafite, preto, marrom, tabaco, verde colonial, verde folha, azul del rey, azul claro, colorado, laranja. Os nomes são os das latas brasileiras; o tom foi acertado no olho.
- **Embaixo da tinta:** zarcão (ferro), fundo cinza ou o próprio zinco. É isso que aparece quando descasca.
- **Sem tinta:** zinco cru. **Alumínio:** branco, preto, bronze, champanhe. Não enferruja: `idade` 0 ou quase.
- **Estado:** `novo`, `cuidado`, `usado`, `largado`. Numa rua, sugiro 2 novos, 4 cuidados, 3 usados e 1 largado em cada dez.
- **Dois portões iguais lado a lado:** o glTF traz uma folha de mancha só. Na Unreal, some um deslocamento de UV por instância (`uv + sorteio`), ou gere outro com `monta(nome, semente)`.

## Muro e miúdos
- `pilar` (0,55 x 2,60), `muro_1m50` com pingadeira, `verga` (3,15 x 0,60, em cima do vão). Medida livre: `muro(nome,x0,x1,z0,z1)` em `miudos.py`; `bocas` diz de onde a água escorre.
- **Mesmo material mestre**, trocando `ferrugem` por `T_kit_muro_reboco` (a tinta cai e aparece o reboco) e a normal pela dele. `baiano` e `concreto` são parede sem tinta: use a textura direto, só com o limo e o escorrido por cima.
- `miudos`: caixa de carta, relógio de luz com cano, campainha, luminária tartaruga (vidro `aceso`), lixeira de vergalhão e número. `numero('47',...)` faz qualquer algarismo, cada um torto para um lado. Todos juntos no arquivo: separe por nó. Letra OFL (Archivo Black).

Tudo nosso, sem foto nem textura de fora.
