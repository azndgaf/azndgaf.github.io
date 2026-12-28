# Cidade: Rua Augusta, da Paulista à Rua Costa

**Situação: protótipo.** O levantamento (rua, relevo, lotes) é dado oficial. A fachada de cada prédio é **estimada** e nenhuma foi conferida na rua ainda (`conferido_na_rua: false`). Não entra na `main` antes de ser olhada de perto. Desde 28/12 a fachada é **autoral por decisão do Victor**: ver `FACHADAS.md`.

Ver: `ver.html` (voar com WASD, arrastar para olhar, E/Q sobe e desce, Shift corre, H esconde os painéis).

| Pasta | O que é | De quem |
|---|---|---|
| `dados/augusta.json` | levantamento: 83 lotes, relevo, seção da rua, mobiliário | Urbanista |
| `fontes/*.sld` | estilos que fazem o mapa do GeoSampa gravar altura, número e uso na cor do pixel; servem para qualquer bairro | Urbanista |
| `gerador/entrada/`, `lib.py`, `eixo.py`, `extrai.py`, `dados.py`, `lotes.py` | do mapa oficial até a lista de lotes | Urbanista |
| `gerador/fachada.py`, `malha.py`, `gerador.py`, `atlas.py`, `texturas.py`, `meshgrava.py` | dos lotes até a malha | **Construtor, daqui em diante** |
| `cidade.js`, `ver.html`, `texturas/`, `dados/celulas/` | carregador, página de voo, texturas, malha pronta | **Construtor, daqui em diante** |

## Dois arquivos de dados
- **`dados/augusta-levantamento.json`**: o oficial daqui para a frente, no formato combinado com o Construtor. Da Alameda Franca (Jardins) à Rua Dona Antônia de Queirós: 1,58 km, 190 lotes. **O que só se vê na rua está `null`**, nada inventado. Sai de `gerador/levantamento.py`, sem malha.
- `dados/augusta.json`: o que o protótipo usou, da Paulista à Rua Costa, com fachada e loja estimadas. Fica até o Construtor trocar.
- **`dados/quadra2.json`, `quadra3.json`, `quadra4.json`**: Augusta da Luís Coelho à Fernando de Albuquerque, no mesmo formato de `campo/obra/dados/quadra1.json` (`obra-1`). Planta em `dados/planta-quadras-2-3-4.png` (verde = residencial, laranja = comercial, azul = escritório, roxo = hotel, cinza = estacionamento ou terreno; `10a 8ap` = 10 andares, 8 apartamentos por andar). Sai de `gerador/quadras.py`.
  - Campos a mais por lote: `testada_m`, `terreno_m2`, `construida_m2`, `uso` e `uso_codigo` (código do cadastro do IPTU; por escrito ele só diz residencial ou não residencial, então hotel, escritório e loja são leitura nossa do código), `uso_jogo`, `andares`, `apartamentos` (`por_andar`, `area_media_m2`, `andares_de_moradia`), `laje_m2`, `fonte` (o que é medido e o que é estimado).
  - **Apartamentos por andar é conta, não dado:** 80% da laje útil, uns 58 m² e 6 m de parede com janela por unidade, de 2 a 8 (sobrado: 1 ou 2). Nenhum dado aberto lido diz o número real.
  - `tipo`, `cor`, `material`, `decada` e `terreo` são proposta nossa, não retrato do prédio.
- **`dados/rua-frontino-guimaraes.json`** e `planta-frontino-guimaraes.png`: primeira rua de casas, Vila Mariana. 296 m, 52 lotes, 45 residenciais. Formato `obra-1` com eixos próprios (`origem` leva para o mapa). Sai de `gerador/rua_casas.py`.
  - Por lote: `testada_m`, `fundo`, `terreno_m2`, `construida_m2`, `andares`, `contorno`, `casa` (`recuo_m`, `comprimento_m`, `contornos` do que está construído), `modelo` (térrea ou sobrado, geminado ou não), `vagas`, `quintal_m`, `entravel`. `modelo`, `vagas` e `andares` são deduzidos das medidas.
  - **Aqui mora gente.** Número de porta real fica fora; `numero_jogo` é inventado e não existe na rua. A casa do jogo é criação nossa no tamanho do lote, nunca retrato da fachada ou da planta de alguém.
- **`dados/quadra5.json`, `quadra6.json`, `quadra7.json`**: da Fernando de Albuquerque à Dona Antônia de Queirós, mesmo formato, planta em `dados/planta-quadras-5-6-7.png`. Peixoto Gomide só existe do lado ímpar; Costa, só do par. As travessas usam o traçado de verdade, porque chegam tortas. **Só dado: a construção está parada** até o trecho-vitrine passar.
- **`dados/augusta-1-a-4.json`** e `-vias.json`: a Augusta da Obra com a quarta quadra, até a Fernando de Albuquerque (z 519). `gerador/augusta_4.py`, `gerador/vias_novas.mjs`.
- **`dados/paulista-pamplona.json`** e `-vias.json`: a Paulista de x -352 a -112, do museu à Rua Pamplona. `gerador/paulista_pamplona.py` e, **depois dele sempre**, `gerador/pamplona_predios.py`, que põe a `ficha` dos prédios altos sem textura nova.
- **`dados/parkour-lugares.json`** e `planta-parkour.png`: peça de subir, caminho por cima e risco (caco, lança, concertina, cerca) por quadra. `gerador/parkour.mjs`.
- `dados/quadra1-respostas.json`: o que faltava na primeira quadra.
- `dados/planta-*.png`: a mesma coisa desenhada, para conferir a olho. Laranja = comércio no cadastro, azul = outro uso, verde = residência, rosado = sem cadastro aberto, cinza = fundos. Ponto vermelho é poste, verde é árvore, amarelo é lixeira.

No levantamento, `frente` vai da esquerda para a direita de quem olha da rua e `piso_y` dá a altura da calçada nas duas pontas dessa frente. `lado_obra` traduz: ímpar = oeste, par = leste. As lixeiras vêm com erro de uns 10 m no mapa oficial: encoste na guia mais próxima.

## Rodar
```bash
pip install numpy scipy shapely pyproj opencv-python-headless pillow mapbox_earcut
cd campo/cidade/gerador
python3 extrai.py            # imagens do GeoSampa -> prédios e lotes
python3 gerador.py 720       # até s = 720 m (Rua Costa); 30 s
python3 confere.py           # emenda, buracos, degraus, pesos
```

## `augusta.json`
Metros, eixos do jogo: **x** rumo à Consolação, **y** para cima (0 = asfalto da Paulista), **z** rumo ao centro. Dentro da rua usa-se **s** (metros pelo eixo, 0 no eixo da Paulista) e **t** (metros para o lado, positivo = lado ímpar).

| Campo | Conteúdo |
|---|---|
| `quadro` | os eixos e a conta de UTM (EPSG 31983) para o jogo |
| `encaixe` | a emenda: em z = 24, pista em 0,00 e calçada em 0,15 |
| `eixo[]` | `{s, x, z, y}` de 8 em 8 m: traçado e ladeira |
| `cotas_reais[]` | altitude oficial: curvas de nível de 1 m e pontos cotados |
| `secao[]` | posição das guias e do alinhamento dos prédios, de 12 em 12 m |
| `pista`, `travessas[]`, `faixas_de_pedestre_s` | faixas, mão, esquinas e subida das travessas |
| `mobiliario` | poste, árvore, lixeira, ponto, semáforo, bueiro, placa: `[s, lado]` ou `[s, t]` |
| `ja_no_jogo[]` | prédios da esquina que a `main` já desenha: não erguer de novo |
| `fundos[]` | segunda fileira: contorno e altura |
| `lotes[]` | abaixo |

Cada lote: `id` (`p` par ou `i` ímpar + número), `lado`, `numero`, `s0`, `s1`, `quadra`, `frente_m`, `recuo_m`, `altura_m`, `andares`, `uso`, `uso_codigo` (IPTU; a tradução em palavras é interpretação minha), `fachada`, `conservacao`, `terreo[]` (`nome`, `ramo`, `porta`, `origem_ramo`), `contorno[]` em x, z, e `origem` com a fonte de cada campo.

**O que é medido:** eixo, guias, calçada, alinhamento, relevo, contorno e altura dos prédios, número e uso de 56 lotes, postes, árvores, lixeiras, pontos.
**O que é estimado:** andares (pela altura), material, cor, janelas, conservação, pixo, ramo de quase todas as lojas, número de 27 lotes sem cadastro aberto, bueiro, boca de lobo, fiação, foco de semáforo, porte das árvores. Faixas e mão vêm do OpenStreetMap só nos primeiros 170 m.
**Cuidado:** a base de prédios do GeoSampa traz datas de 2007 e 2014. Torre mais nova que isso não aparece; é a primeira coisa a conferir na rua.

## Como o gerador funciona
- `lotes.py` escolhe um **estilo** por altura, frente e uso: `sobrado, comercial, anos40, anos60, anos80, moderno, escritorio, hotel, estacionamento`. As regras de cada um estão em `fachada.ESTILOS`.
- `fachada.corpo` abre janela com jamba de 16 a 26 cm, caixilho, peitoril, veneziana, grade, sacada e ar-condicionado. `fachada.terreo` faz porta de aço, vitrine, bar com mesa na calçada, portaria e garagem, com a soleira acompanhando a ladeira. `parede` faz empena e lateral.
- Toda peça escolhe em que níveis aparece (`ls=(0,1)`). A malha cai sozinha na célula de 128 m.
- **Um material só** (`cidade.js`): cada vértice leva o número da camada (0 a 11 textura escaneada; 20 janela e 21 vitrine com cômodo falso atrás do vidro; 22 letreiro; 23 porta de enrolar; 24 tinta de solo; 25 luz; 28 pixo). Por isso cada célula custa uma chamada de desenho, mais uma de sombra.
- Arquivo de célula: gzip; 4 bytes com o tamanho do cabeçalho, cabeçalho JSON, vértices de 20 bytes, índices de 32 bits (`meshgrava.py`).

## Pesos medidos
| Nível | Vale até | Triângulos (rua toda) | Arquivos |
|---|---|---|---|
| L0 | 55 m | 570 mil | 12,4 MB |
| L1 | 150 m | 307 mil | 6,1 MB |
| L2 | 380 m | 71 mil | 1,5 MB |
| L3 | além | 29 mil | 0,5 MB |

Nas fotos de teste: de 167 a 303 mil triângulos e de 9 a 22 chamadas por quadro, já com sombra. **Taxa de quadros não medida:** aqui não há placa de vídeo.

## Remendos
`remendos/cruzamento.patch` é para o `rua.js` da Obra. `relevo` (nas ruas com cruzamento torto) é uma B-spline cúbica em malha de 2 m, em milímetros, feita por `gerador/relevo.py`: liga as alturas medidas, não é medida nova.

## Calçada e gente (28/12)
- `dados/calcada-inventario.json`: o que tem na calçada por 10 m, com faixa em relação à guia, tamanho, motivo e fonte. Cada linha diz `base`: `medido` (contado em foto livre ou por órgão público), `regra` (lei ou manual) ou `estimado`. Sai de `gerador/calcada.py`.
- `dados/miudeza-masp.json` e `dados/miudeza-quadra1.json`: as mesmas coisas já com `x`, `z` e `giro`, nos eixos de `campo/obra/dados/masp.json` e `quadra1.json`. `coisas` é geometria, `tatil` é faixa contínua, `textura` é carimbo `[x, z, diâmetro em mm]`. Sai de `gerador/miudeza.mjs`, que para com erro se algo cair fora da calçada. Desenho em `dados/planta-miudeza.png`. O lugar de cada tampa é sorteio com regra, não levantamento.
- `dados/viaturas.json`: pintura de PM, GCM, CET e táxi (comum, especial, preto) sobre o Jaçanã, em metros, no mesmo eixo dos gabaritos do carro, com teto, luzes, antena e o que é medido, de manual ou estimado. Desenhos em `viaturas-policia.png`, `viaturas-cet-taxi.png`, `viaturas-taxi-especial.png`. Sai de `gerador/viaturas.py`.
- `dados/masp-paradas.json`: 64 lugares onde gente para no trecho 1480 a 1640, com 445 vagas (ponto, para onde olha, clipe) e quantos por hora em cada dia. `paradas.js` devolve no formato de `concentracoes()` da `rotina.js`. Sai de `gerador/masp_paradas.py`; planta em `dados/planta-masp-paradas.png`.
- `dados/roupa-por-clima.json`: o que se veste, em %, por temperatura, dia e hora, com a temperatura de cada mês. `roupa.js` lê. Sai de `gerador/roupa.py`. É estimativa; a base está no arquivo.
- `dados/gente-por-hora.json`: quem passa, hora a hora, em dia útil, sábado e domingo, só por ocupação e idade. Dois totais são contagem da CET; o resto é estimativa, e o arquivo diz qual é qual. Sai de `gerador/gente.py`.
- `dados/masp-por-hora.json`: o que muda no trecho do MASP por dia da semana e hora. `linha[dia][hora]` já vem resolvido: carro, ônibus, museu, fila, parque, número de camelôs e artistas, ciclista por hora e portas abertas por ramo. Sai de `gerador/masp_hora.py`.
- Licença: `dados/LICENCA.md` e `gerador/entrada/LICENCA.md`.

## Trecho do MASP (28/12)
- `dados/masp-mobiliario.json`: poste, mastro, semáforo, placa, totem, banca, ponto, lixeira, câmera, portão e o que sai da lista da Obra. Cada peça diz a `base`: cadastro, mapa aberto, foto, regra ou estimado. Sai de `gerador/masp_mobiliario.py`.
- `dados/masp-arvores.json`: 208 árvores e arbustos com espécie, altura, copa, tronco e inclinação, e a cor da folha medida em foto livre. Sai de `gerador/masp_arvores.py`.
- `dados/masp-predios.json` e `masp-predios.png`: ficha de 80 prédios, janela por janela. Sai de `gerador/masp_predios.py`; `gerador/masp_fachadas.py` desenha os que mais aparecem em `dados/planta-masp-predios.jpg`.
- `dados/planta-masp-mobiliario.jpg`: os dois desenhados. Sai de `gerador/masp_planta.py`.
- `gerador/trecho.py`: passa do mapa oficial para os eixos do `masp.json`. Museu e prédios de trás batem com o mapa oficial; as travessas e os lotes da frente do `masp.json` estão 3 m para o lado (x menor), e o acerto `DX` acompanha eles.
- `FISCAL.md`: o que denuncia que é jogo, contra foto real, com nota por câmera; `FISCAL-rodada5.md` é a anterior. Notas por critério e por rodada em `dados/fiscal-notas.json`.
- `dados/noite-paulista.json`: claridade e cor da noite, tudo dividido pelo asfalto, com o alvo e o que temos hoje.
- `dados/rua-casas-fase2.json`: 18 casas da próxima fase, com muro, portão, recuo, jardim e árvore; desenho em `planta-rua-casas-fase2.png`. Usa a rua, a rotatória e o relevo do `rua-frontino-guimaraes.json`. Sai de `gerador/rua_casas_fase2.py`.
- `dados/chao-paulista.json` e `dados/chao-augusta.json` (`chao-1`): mapa de chão. `pecas` diz tipo, tom, idade, umidade, sujeira e uso de cada trecho e lote; `emendas`, `remendos`, `tampas` e `estragos` vêm com posição. As imagens `chao-*-a.png` e `chao-*-b.png` são o mesmo mapa ponto a ponto, 25 cm. Desenho em `planta-chao.jpg`. `chao.js` responde `em(x, z)` com tipo, som e atrito. Sai de `gerador/chao.py`, que troca o sorteio até nenhuma rua ter 20 m iguais nem padrão repetido em 50 m.
- `dados/chao-paulista-obra.json` e `chao-augusta-obra.json`: o mesmo mapa com os nomes do `js/chao.js` da Obra (`calcada` em d, `pista` em e). Sai de `gerador/chao_obra.mjs`. Opcional: `git apply campo/cidade/remendos/chao-obra.patch` faz o `chao.js` aceitar um campo `chao` nos dados, e `node campo/cidade/remendos/poe-chao.mjs` grava esse campo. Comparação em `remendos/chao-obra-e-cidade.jpg`.
- `dados/augusta-1-2-3.json` e `augusta-1-2-3-vias.json`: a Augusta de hoje da Obra mais a terceira quadra, até a Matias Aires, com chão único. Fotos em `dados/prova-quadra3.jpg`. Saem de `gerador/augusta_3.py` e `augusta_3.mjs`.
- `dados/vida-por-hora.json` e `vida.js`: quem abre e fecha, camelô, lixo, varrição, entrega, janela acesa e feira, por quadra, dia e hora. Sai de `gerador/vida.mjs`.
- `dados/casas-entrar.json`: por onde se entra em 17 das 18 casas: portão, caminho, degraus, porta, janelas e a caixa reta que cabe dentro, com origem e rumo prontos para o `criaInterior`. Três trazem planta nossa em quadradinhos de 15 cm (`d25` sobrado, `d22` e `d31` térreas). Desenho em `planta-casas-entrar.png`. Sai de `gerador/casas_entrar.py`, que confere se todo cômodo tem acesso.
- `dados/augusta-1-2.json`: a Augusta da Paulista até depois da Antônio Carlos num arquivo só (`obra-1`), com o chão em uma superfície única. `dados/augusta-1-2-vias.json`: faixas, calçadas e portas, no formato de `campo/obra/dados/augusta-vias.json`. Saem de `gerador/augusta_1_2.py` e `augusta_1_2.mjs`, nessa ordem.
