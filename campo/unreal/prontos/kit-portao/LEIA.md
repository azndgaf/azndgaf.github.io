# Kit de portões e grades (casa de lote 5 x 10)
Seis desenhos, medida por número, uma folha de ferro só. Metros, Y para cima. Origem: canto esquerdo do vão, no chão; X direita de quem está na rua, Z para a rua. Normal em **OpenGL**. **Só visto no Blender.**

**De onde veio:** olhei ruas da Vila Natal e do Parque Santa Cecília no Street View, só olhar. O que se repete lá: portão rente à calçada, debaixo da laje; faixa vazada em cima; número, carta e campainha no pilar ao lado. Nenhuma casa, número ou placa foi copiada, e nenhuma foto foi guardada.

| Peça | O que é | Abre | Triângulos |
|---|---|---|---|
| `basculante` | lambril em pé, duas fiadas de furo | sobe | 4,1 mil |
| `duas_folhas` | zinco em ponta de diamante, barra em cima, corrente | gira | 2,5 mil |
| `correr` | chapa azul de tinta sobre tinta, janelinha do cachorro | corre no trilho | 1,8 mil |
| `social` | lambril de zinco cru, porta de gente ao lado | gira | 3,1 mil |
| `grade_lanca` | vergalhão, lança, S e anel soldados na barra | gira | 6 mil |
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
perda  = idade * (0,10 + 3,4 * vR²)
nu     = perda > mascara.R            -> ferrugem, rugosidade 0,86, metal 0
fundo  = perda + camada > mascara.R   -> cor velha
resto  = cor * (0,62 + 0,70 * mascara.B)
escorrido = mascara.G * (1,3 * vB + 0,10) * (0,22 + 4,5 * idade)  -> 6b3a1f
limo   = vG * limo * (0,45 + 0,9 * mascara.G)                     -> 3d3b2a
```
Números de cada portão em `portoes.json`. `idade` 0 é novo; 0,10 é casa cuidada; 0,20 é abandono. O gabarito completo, nó por nó, é a função `material()` em `portoes.py`. O glTF sai só com a cor lisa.
## Muro e miúdos
- `pilar` (0,55 x 2,60), `muro_1m50` com pingadeira, `verga` (3,15 x 0,60, em cima do vão). Medida livre: `muro(nome,x0,x1,z0,z1)` em `miudos.py`; `bocas` diz de onde a água escorre.
- **Mesmo material mestre**, trocando `ferrugem` por `T_kit_muro_reboco` (a tinta cai e aparece o reboco) e a normal pela dele. `baiano` e `concreto` são parede sem tinta: use a textura direto, só com o limo e o escorrido por cima.
- `miudos`: caixa de carta, relógio de luz com cano, campainha, luminária tartaruga (vidro `aceso`), lixeira de vergalhão e número. `numero('47',...)` faz qualquer algarismo, cada um torto para um lado. Todos juntos no arquivo: separe por nó. Letra OFL (Archivo Black).

Tudo nosso, sem foto nem textura de fora.
