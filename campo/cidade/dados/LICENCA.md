# Licença desta pasta

**Creative Commons Atribuição-CompartilhaIgual 4.0 Internacional (CC BY-SA 4.0)**
https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br

Crédito a mostrar: **"Dados de lotes, prédios e ruas: GeoSampa, Prefeitura de São Paulo (CC BY-SA 4.0), modificados"**.
Fonte: https://geosampa.prefeitura.sp.gov.br, consulta em 28/12/2026. Quem reusar estes arquivos precisa dar o mesmo crédito e manter a mesma licença.
Liberado pelo Victor em 28/12/2026.

## O que vale para cada arquivo
| Arquivo | Vem de | Licença |
|---|---|---|
| `augusta*.json`, `quadra*.json`, `rua-frontino-guimaraes.json`, `rua-casas-fase2.json`, `planta-*.png` (menos a da miudeza), `celulas/`, `miudeza-quadra1.json` | GeoSampa, modificado por nós: contorno simplificado, altura e andares calculados, eixos do jogo | CC BY-SA 4.0 |
| mão e número de faixas da Augusta nos primeiros 170 m, dentro de `augusta*.json` e `quadra*.json` | © colaboradores do OpenStreetMap, https://www.openstreetmap.org/copyright | ODbL 1.0 |
| `miudeza-masp.json`, `masp-por-hora.json`, `planta-miudeza.png` | posições nossas sobre as ruas do `masp.json`, que vêm do OpenStreetMap | ODbL 1.0 no que vier do mapa; o resto é nosso |
| `masp-mobiliario.json`, `masp-arvores.json`, `planta-masp-mobiliario.jpg` | **conjunto de fontes, sem misturar:** o campo `base` de cada peça diz a origem. `cadastro` é GeoSampa; `mapa aberto` e `da Obra` são © colaboradores do OpenStreetMap; `foto`, `regra`, `estimado` e a mata são nossos | CC BY-SA 4.0 nas peças do GeoSampa, ODbL 1.0 nas do OpenStreetMap |
| `masp-predios.json`, `masp-predios.png`, `planta-masp-predios.jpg` | `altura_oficial`, `volumes_oficiais` e a torre do 1499: GeoSampa. Contorno e `altura_obra`: © colaboradores do OpenStreetMap. Fachada, janela, luz e topo: criação nossa | CC BY-SA 4.0 no que é do GeoSampa, ODbL 1.0 no que é do OpenStreetMap |
| `viaturas.json`, `viaturas-*.png` | medida nossa sobre fotos livres e manual da Prefeitura; desenho sobre o carro da Asen Studios | nosso; nenhum brasão, selo ou logotipo oficial |
| `masp-paradas.json`, `planta-masp-paradas.png` | paradas nossas sobre o mobiliário do GeoSampa e do OpenStreetMap | CC BY-SA 4.0 no que vem do GeoSampa, ODbL 1.0 no que vem do mapa |
| `roupa-por-clima.json` | estimativa nossa; normal climatológica do IAG/USP publicada pela Prefeitura | nosso; só números citados |
| `calcada-inventario.json`, `noite-paulista.json`, `gente-por-hora.json` | contagem, lei e estimativa nossa; fontes dentro do arquivo | nosso, sem dado do GeoSampa |

## O que mudamos
Projeção para os eixos do jogo, divisão de prédio colado pela divisa do lote, altura e andares estimados onde o mapa é antigo, apartamentos por andar calculados. `tipo`, `cor`, `material`, `decada` e `terreo` são criação nossa, não dado da Prefeitura.

Fora desta licença, e da Asen Studios: textura, letreiro, marca, móvel, interior, carro, gente, som e código.
