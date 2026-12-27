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

Nesta versão, toda a geometria, as texturas em uso e o som são gerados por código do
próprio projeto. Os únicos arquivos de terceiros no repositório são os da tabela abaixo.

## Texturas e céus do Poly Haven (no repositório; entram na cena na etapa de luz e materiais)

Baixados pelo workflow `paulista-assets` a partir de `assets/lista.json`. O Poly Haven publica
todo o acervo em CC0, que não exige crédito; os autores estão listados por cortesia. O
registro completo, com o endereço de cada arquivo, está em `assets/manifest.json`.

| Pasta | Asset | Autores | Licença | Conferido em | Alterações |
|---|---|---|---|---|---|
| `assets/hdri/noite_urbana/` | [Rooftop Night](https://polyhaven.com/a/rooftop_night) | Greg Zaal | CC0 1.0 | 27/12/2026 (página de licença do Poly Haven e visualização de cada arquivo) | resolução de 1k, sem outras alterações |
| `assets/hdri/dia_nublado/` | [Kloofendal Overcast (Pure Sky)](https://polyhaven.com/a/kloofendal_overcast_puresky) | Greg Zaal | CC0 1.0 | 27/12/2026 (página de licença do Poly Haven e visualização de cada arquivo) | resolução de 1k, sem outras alterações |
| `assets/hdri/dia_sol/` | [Kloofendal 48d Partly Cloudy (Pure Sky)](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) | Greg Zaal, Jarod Guest | CC0 1.0 | 27/12/2026 (página de licença do Poly Haven e visualização de cada arquivo) | resolução de 1k, sem outras alterações |
| `assets/tex/asfalto/` | [Asphalt 02](https://polyhaven.com/a/asphalt_02) | Rob Tuytel | CC0 1.0 | 27/12/2026 (página de licença do Poly Haven e visualização de cada arquivo) | resolução de 1k, sem outras alterações |
| `assets/tex/calcada/` | [Concrete Pavement](https://polyhaven.com/a/concrete_pavement) | Charlotte Baglioni | CC0 1.0 | 27/12/2026 (página de licença do Poly Haven e visualização de cada arquivo) | resolução de 1k, sem outras alterações |
| `assets/tex/concreto/` | [Concrete Wall 008](https://polyhaven.com/a/concrete_wall_008) | Charlotte Baglioni, Dario Barresi | CC0 1.0 | 27/12/2026 (página de licença do Poly Haven e visualização de cada arquivo) | resolução de 1k, sem outras alterações |
| `assets/tex/paralelepipedo/` | [Cobblestone Floor 08](https://polyhaven.com/a/cobblestone_floor_08) | Rob Tuytel | CC0 1.0 | 27/12/2026 (página de licença do Poly Haven e visualização de cada arquivo) | resolução de 1k, sem outras alterações |
| `assets/tex/casca/` | [Bark Brown 02](https://polyhaven.com/a/bark_brown_02) | Rob Tuytel | CC0 1.0 | 27/12/2026 (página de licença do Poly Haven e visualização de cada arquivo) | resolução de 1k, sem outras alterações |

## Marcas dos letreiros

As 56 marcas dos letreiros e cartazes (nomes, símbolos e cores) são inventadas para este
projeto e não representam empresas reais. A lista está em `js/city.js` (constante `BRANDS`).
Se alguma coincidir com uma marca existente, é coincidência e a marca será trocada.

Nomes reais mantidos, por serem lugares e serviços públicos: MASP, Parque Trianon, FIESP,
Metrô Trianon-MASP, Avenida Paulista, base comunitária de segurança, informações turísticas.

## Modelo de entrada para os próximos itens

| Arquivo | Origem (endereço) | Autor | Licença | Conferido em | Alterações |
|---|---|---|---|---|---|
