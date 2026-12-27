# Créditos e licenças

Só entra aqui o que está de fato em uso na versão publicada. Candidatos ainda não usados
estão em ROTEIRO.md, seção 4. Cada item novo é conferido arquivo por arquivo antes de entrar.

## Dados

| Item | Autor | Licença | Como é usado |
|---|---|---|---|
| Plantas dos prédios e pontos de comércio, bancas, metrô e ônibus | © colaboradores do OpenStreetMap | ODbL 1.0 (openstreetmap.org/copyright) | `js/osm.js` (plantas) e `js/shared.js` (pontos); crédito fixo no canto da tela |
| Tempo atual em São Paulo | Open-Meteo.com | dados em CC BY 4.0; API gratuita para uso não comercial, sem chave | lido pelo navegador no modo Ao vivo; fonte e hora da leitura aparecem na tela |

## Código de terceiros

| Item | Autor | Licença | Como é usado |
|---|---|---|---|
| three.js 0.160.0 | autores do three.js | MIT | carregado do jsDelivr (não está copiado no repositório) |
| Fontes Barlow e Barlow Condensed | Jeremy Tribby | SIL Open Font License 1.1 | carregadas do Google Fonts |

## Arte

Geometria e som são gerados por código do próprio projeto. As texturas fotográficas e os
céus de terceiros no repositório são os da tabela abaixo.

## Texturas e céus (Poly Haven e ambientCG)

Baixados pelo workflow `paulista-assets` a partir de `assets/lista.json`. Os dois acervos
publicam em CC0, que não exige crédito; os autores estão listados por cortesia. Cada arquivo
foi aberto e conferido antes de entrar. O registro completo, com o endereço de cada arquivo,
está em `assets/manifest.json`. Em uso na cena: asfalto, concreto, paralelepípedo, folhagem
(chão) e os três céus (reflexos); os demais entram com as fachadas.

| Pasta | Asset | Autores | Licença | Conferido em | Alterações |
|---|---|---|---|---|---|
| `assets/hdri/noite_urbana/` | [Rooftop Night](https://polyhaven.com/a/rooftop_night) | Greg Zaal | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/hdri/dia_nublado/` | [Kloofendal Overcast (Pure Sky)](https://polyhaven.com/a/kloofendal_overcast_puresky) | Greg Zaal | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/hdri/dia_sol/` | [Kloofendal 48d Partly Cloudy (Pure Sky)](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) | Greg Zaal, Jarod Guest | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/asfalto/` | [Asphalt 02](https://polyhaven.com/a/asphalt_02) | Rob Tuytel | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/calcada/` | [Concrete Pavement](https://polyhaven.com/a/concrete_pavement) | Charlotte Baglioni | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/concreto/` | [Concrete Wall 008](https://polyhaven.com/a/concrete_wall_008) | Charlotte Baglioni, Dario Barresi | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/paralelepipedo/` | [Cobblestone Floor 08](https://polyhaven.com/a/cobblestone_floor_08) | Rob Tuytel | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/casca/` | [Bark Brown 02](https://polyhaven.com/a/bark_brown_02) | Rob Tuytel | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/concreto_piso/` | [Concrete Floor 02](https://polyhaven.com/a/concrete_floor_02) | Rob Tuytel | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/reboco/` | [Painted Plaster Wall](https://polyhaven.com/a/painted_plaster_wall) | Amal Kumar | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/granito/` | [Granite Tile](https://polyhaven.com/a/granite_tile) | Charlotte Baglioni | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/pastilha/` | [Square Tiles 02](https://polyhaven.com/a/square_tiles_02) | Charlotte Baglioni | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/porta_aco/` | [Corrugated Iron](https://polyhaven.com/a/corrugated_iron) | Dimitrios Savva, Jenelle van Heerden | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/metal/` | [Metal Plate](https://polyhaven.com/a/metal_plate) | Rob Tuytel | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/tex/folhagem/` | [Leafy Grass](https://polyhaven.com/a/leafy_grass) | Charlotte Baglioni | CC0 1.0 (Poly Haven) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/acg/fachada_a/` | [Facade 001](https://ambientcg.com/view?id=Facade001) | ambientCG (Lennart Demes) | CC0 1.0 (ambientCG) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/acg/fachada_b/` | [Facade 009](https://ambientcg.com/view?id=Facade009) | ambientCG (Lennart Demes) | CC0 1.0 (ambientCG) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/acg/vidro_fachada/` | [Facade 005](https://ambientcg.com/view?id=Facade005) | ambientCG (Lennart Demes) | CC0 1.0 (ambientCG) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/acg/pastilha/` | [Tiles 074](https://ambientcg.com/view?id=Tiles074) | ambientCG (Lennart Demes) | CC0 1.0 (ambientCG) | 27/12/2026 | resolução de 1k, sem outras alterações |
| `assets/acg/porta_enrolar/` | [Corrugated Steel 005](https://ambientcg.com/view?id=CorrugatedSteel005) | ambientCG (Lennart Demes) | CC0 1.0 (ambientCG) | 27/12/2026 | resolução de 1k, sem outras alterações |

## Pessoas

| Pasta | Origem | Autor | Licença | Conferido em | Alterações |
|---|---|---|---|---|---|
| `assets/pessoas/` (8 avatares e 6 animações) | [Microsoft Rocketbox Avatar Library](https://github.com/microsoft/Microsoft-Rocketbox): Female_Adult_01, 04, 09, 15; Male_Adult_03, 04, 08, 12; animações f/m_walk_neutral_01, f_walk_fast_01, m_walk_cool_01, f/m_idle_neutral_01 | Microsoft (biblioteca criada pela Rocketbox Studios) | MIT, Copyright (c) 2020 Microsoft; texto em `assets/pessoas/LICENCA-Rocketbox-MIT.md` | 27/12/2026 (LICENSE.md do repositório) | FBX convertido para GLB (FBX2glTF); texturas TGA de 2048 px convertidas para JPG e PNG (rosto 2048, corpo e normais 1024); das animações ficaram só as rotações |

## Marcas dos letreiros

As 56 marcas dos letreiros e cartazes (nomes, símbolos e cores) são inventadas para este
projeto e não representam empresas reais. A lista está em `js/city.js` (constante `BRANDS`).
Se alguma coincidir com uma marca existente, é coincidência e a marca será trocada.

Nomes reais mantidos, por serem lugares e serviços públicos: MASP, Parque Trianon, FIESP,
Metrô Trianon-MASP, Avenida Paulista, base comunitária de segurança, informações turísticas.

## Modelo de entrada para os próximos itens

| Arquivo | Origem (endereço) | Autor | Licença | Conferido em | Alterações |
|---|---|---|---|---|---|
