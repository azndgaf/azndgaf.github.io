# Arquitetura

Página estática, sem servidor e sem etapa de build: `index.html` carrega `js/main.js`
como módulo e o three.js 0.160.0 pelo jsDelivr (WebGL 2).

## Como rodar e publicar

- **Rodar no computador**: abrir um servidor de arquivos na pasta `paulista/` (por exemplo `python3 -m http.server`) e abrir `http://localhost:8000/`. Abrir o `index.html` direto do disco não funciona, porque módulos precisam de servidor.
- **Publicar**: qualquer commit na branch `main` que mexa em `paulista/` é publicado pelo GitHub Pages em https://azndgaf.github.io/paulista/ em cerca de um minuto.
- **Modo de teste por endereço**: `?modo=vivo` (ou `noite`, `sol`, `nublado`, `garoa`, `temporal`, `tarde`, `seca`, `neblina`).

## Sistema de coordenadas

- Unidade: 1 = 1 metro. Eixo **y** para cima.
- Eixo **x** ao longo da avenida, crescendo de Paraíso para Consolação (rumo de 312 graus a partir do norte). **x = 0 é o centro do MASP** (número 1578).
- A numeração da avenida é métrica: `x = número do imóvel - 1578`, com erro de poucos metros.
- Eixo **z** atravessa a avenida: **z > 0 é o lado do MASP** (números pares, Bela Vista); **z < 0 é o lado do Trianon e da FIESP** (ímpares, Jardins).
- Os dados brutos do OpenStreetMap chegam com o x invertido (x do dado = -x da cena); a conversão é feita uma vez, em `fromOSM()`.
- Faixas do eixo z (constante `L` em `js/shared.js`): canteiro central até 2 m, pista até 13,8 m, calçada até 24 m (linha dos prédios).

## Módulos

| Arquivo | Papel |
|---|---|
| `js/shared.js` | Constantes do trecho (medidas, ruas transversais, cruzamentos, parque, MASP), pontos reais (`POIS`, `BANCAS`, `METRO`, `BUS`), uniforms globais `U` (tempo, neblina, sol, chuva, vento), trechos de GLSL compartilhados (ruído, luz de poste, LED, neblina) e utilitários de geometria |
| `js/osm.js` | Plantas dos prédios do OpenStreetMap, como texto |
| `js/city.js` | Atlas de marcas fictícias, shader de fachada (janelas com interior mapping, térreos de loja, letreiros), prédios a partir das plantas, MASP, FIESP, Trianon, mobiliário, árvores |
| `js/ground.js` | Chão: reflexo plano do asfalto, poças, faixas, calçadas e canteiro elevados |
| `js/atmos.js` | Céu, halos de luz, cones dos postes, chuva em camadas, respingos, vapor |
| `js/life.js` | Semáforos, veículos, pedestres, helicóptero |
| `js/env.js` | Hora e tempo: posição do sol, modos fixos, modo Ao vivo (Open-Meteo), transição suave e envio para os shaders |
| `js/main.js` | Renderizador, pós-processamento, qualidade e resolução dinâmica, jogador (a pé e drone), som, laço principal, textos da tela |

Fluxo de um quadro: `env.update` (ambiente) → relâmpago → jogador → `life.update` →
`atmos.update` → `composer.render` (cena, limite de brilho, bloom, efeitos de lente, saída).

## Formato dos dados

- **Planta de prédio** (`osm.js`): registros separados por `;`, cada um `nome|andares|altura|x,z x,z ...` (vértices do contorno, em metros).
- **Ponto de comércio** (`POIS`): `[x, lado, categoria, meia largura, marca opcional]`. Categorias: 0 banco, 1 bar ou restaurante, 2 farmácia, 3 roupa, 4 loja geral, 5 café ou doce, 6 lanchonete, 7 serviços, 8 portaria. Lado: 1 = MASP, -1 = Trianon.
- **Mobiliário** (`BANCAS`, `METRO`, `BUS`): `[x, lado]`.
- **Marca** (`BRANDS` em `city.js`): `[nome, cor de fundo, cor da marca, símbolo]`. Os 32 primeiros índices são 4 por categoria; do 32 em diante a categoria é `(índice - 32) mod 8`.
- **Estado do tempo** (`env.js`): altura e azimute do sol, nuvens, chuva, chão molhado, vento, neblina, trovoada. Tudo o que a cena mostra é derivado desse estado.
- **Assets baixados** (`assets/manifest.json`): um registro por arquivo, com origem, autor e licença.

## Preparação para crescer (pedido 7)

O que já ajuda:
- Todo o trecho é descrito por dados (`shared.js` e `osm.js`); o código que constrói não tem coordenada de prédio escrita à mão, fora os hero assets (MASP, FIESP, Trianon, Pietro Maria Bardi).
- As marcas são um registro único, escolhido por posição ao longo da calçada, e servem para qualquer rua.
- Luz dos postes, neblina e tempo são globais, calculados no shader; não dependem do tamanho do mapa.

O que falta, e o que não fazer para não atrapalhar:
- **Chunks**: hoje a cidade é montada de uma vez em poucas malhas grandes. Para outros bairros, cada chunk (por exemplo 200 x 200 m) precisa montar e descartar as próprias malhas por distância. Regra desde já: nada novo deve depender de `x` entre -340 e 340.
- **Gerador de trecho**: script que recebe um retângulo de latitude e longitude, consulta o OpenStreetMap e escreve os arquivos de dados de um chunk no formato acima.
- **Chão**: o shader do chão tem o parque e a praça do MASP escritos dentro dele; isso precisa virar dado (máscaras por chunk).
- **Postes**: a luz assume postes a cada 32 m numa avenida reta ao longo de x; ruas em outras direções vão precisar de uma lista de luzes por chunk.
- **Hero assets por região**: Paulista (MASP, FIESP, Trianon, Pietro Maria Bardi, entradas do metrô, bancas, pontos de ônibus). As próximas regiões entram nesta lista.
