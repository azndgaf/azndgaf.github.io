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

Nesta versão, toda a geometria, as texturas e o som são gerados por código do próprio
projeto. Não há modelos nem imagens de terceiros no repositório, além do que constar em
`assets/manifest.json` (preenchido pelo workflow de download, com origem e licença de cada
arquivo).

## Marcas dos letreiros

As 56 marcas dos letreiros e cartazes (nomes, símbolos e cores) são inventadas para este
projeto e não representam empresas reais. A lista está em `js/city.js` (constante `BRANDS`).
Se alguma coincidir com uma marca existente, é coincidência e a marca será trocada.

Nomes reais mantidos, por serem lugares e serviços públicos: MASP, Parque Trianon, FIESP,
Metrô Trianon-MASP, Avenida Paulista, base comunitária de segurança, informações turísticas.

## Modelo de entrada para os próximos itens

| Arquivo | Origem (endereço) | Autor | Licença | Conferido em | Alterações |
|---|---|---|---|---|---|
