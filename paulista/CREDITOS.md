# Créditos e licenças

O inventário completo, com a obrigação que cada licença traz, está em [`LICENCAS.md`](LICENCAS.md). O aviso de autoria do conteúdo original está em [`AVISO.md`](AVISO.md).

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
| Fontes Barlow e Barlow Condensed | Jeremy Tribby | SIL Open Font License 1.1 | cópias em `assets/fontes`, com o texto da licença |
| Fonte Big Shoulders Display | Patric King, The Big Shoulders Project | SIL Open Font License 1.1 | cópia em `assets/fontes`, com o texto da licença |
| Fonte Pixo Reto SP (só o eixo dos traços das letras pixadas da abertura; o arquivo da fonte não está no repositório) | Bruno Corrente | SIL Open Font License 1.1 | redesenhada como traço de spray em `assets/abertura` |

## Abertura e tela de entrada
Criação, roteiro e direção: **Victor Asen**. Produção: **Asen Studios**.

| O quê | De quem | Licença ou condição |
|---|---|---|
| Filme da latinha e título (`assets/abertura/filme.mp4`, `titulo.mp4`) | Asen Studios, renderizados em Blender para este projeto | conteúdo nosso; corredor e corrida a partir da Microsoft Rocketbox (MIT); chão do título com [Concrete Floor 02](https://polyhaven.com/a/concrete_floor_02) e [Asphalt 02](https://polyhaven.com/a/asphalt_02), de Rob Tuytel, Poly Haven (CC0) |
| Artes do carregamento (`assets/abertura/arte-*.webp`) | geradas com o Gemini para este projeto e retocadas; marcas inventadas | conferir os termos do Google antes de vender o jogo |
| Tema "Midnight Rain on the Avenida" (`assets/abertura/tema.mp3`) | Victor Asen, feito no Gemini | conferir os termos do Google antes de vender o jogo |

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
| `assets/pessoas/` (79 avatares, 12 animações e os retratos em `fichas/`) | [Microsoft Rocketbox Avatar Library](https://github.com/microsoft/Microsoft-Rocketbox): 39 da pasta Adults e 40 da pasta Professions (negócios, obra, saúde, esporte, segurança, festa, cozinha, entrega, jardinagem, oficina); lista em `assets/pessoas/pessoas.json`; animações f/m_walk_neutral_01, f_walk_fast_01, m_walk_cool_01, f/m_idle_neutral_01 e, no corpo do jogador, f/m_run_slow_01, f/m_run_neutral_01, f/m_run_fast_01 | Microsoft (biblioteca criada pela Rocketbox Studios) | MIT, Copyright (c) 2020 Microsoft; texto em `assets/pessoas/LICENCA-Rocketbox-MIT.md` | 27/12/2026 (LICENSE.md do repositório) | FBX convertido para GLB (FBX2glTF); texturas TGA de 2048 px convertidas para JPG e PNG (rosto e corpo em 1024, cabelo e cílios em 512; sem mapa de relevo); das animações ficaram só as rotações; retratos oficiais reduzidos para 300 px |

## Marcas dos letreiros
| `assets/carros/fiat-uno.glb` | [fiat uno - Turbo ie 1995](https://sketchfab.com/3d-models/f5e38b26c0af4ef2ab2f4c4b2e5aad5c), pela biblioteca [pedrosoandre/carros](https://github.com/pedrosoandre/carros) | [subishi](https://sketchfab.com/subishi) | CC BY 4.0 | 27/12/2026 (campo `credit` de `cars.json` da biblioteca) | emblemas, nomes e placas removidos; peças juntadas em quatro grupos (pintura, vidro, luz, resto) com a cor por vértice no lugar das texturas; escala pelo comprimento (3.69 m); versão reduzida para longe |
| `assets/carros/honda-civic.glb` | [1991 Honda Civic EG6](https://sketchfab.com/3d-models/f81da34570b145deb463fa091604d251), pela biblioteca [pedrosoandre/carros](https://github.com/pedrosoandre/carros) | [rifdanzz](https://sketchfab.com/rifdanzz) | CC BY 4.0 | 27/12/2026 (campo `credit` de `cars.json` da biblioteca) | emblemas, nomes e placas removidos; peças juntadas em quatro grupos (pintura, vidro, luz, resto) com a cor por vértice no lugar das texturas; escala pelo comprimento (4.07 m); versão reduzida para longe |
| `assets/carros/hyundai-hb20.glb` | [Hyundai HB20](https://sketchfab.com/3d-models/30ae986eac7b4e7d8d4980d41c189735), pela biblioteca [pedrosoandre/carros](https://github.com/pedrosoandre/carros) | [Nieve5677](https://sketchfab.com/niev) | CC BY 4.0 | 27/12/2026 (campo `credit` de `cars.json` da biblioteca) | emblemas, nomes e placas removidos; peças juntadas em quatro grupos (pintura, vidro, luz, resto) com a cor por vértice no lugar das texturas; escala pelo comprimento (3.9 m); versão reduzida para longe |
| `assets/carros/vw-voyage.glb` | [Voyage GL 1.8](https://sketchfab.com/3d-models/d5527fb1aff24ba0bc785370ffb14fba), pela biblioteca [pedrosoandre/carros](https://github.com/pedrosoandre/carros) | [lael.eugenio](https://sketchfab.com/lael.eugenio) | CC BY 4.0 | 27/12/2026 (campo `credit` de `cars.json` da biblioteca) | emblemas, nomes e placas removidos; peças juntadas em quatro grupos (pintura, vidro, luz, resto) com a cor por vértice no lugar das texturas; escala pelo comprimento (4.21 m); versão reduzida para longe |
| `assets/carros/renault-logan.glb` | [Renault Logan](https://sketchfab.com/3d-models/f5ae16799df040d88ad155fb3fc7aacb), pela biblioteca [pedrosoandre/carros](https://github.com/pedrosoandre/carros) | [tiunov.se](https://sketchfab.com/tiunov.se) | CC BY 4.0 | 27/12/2026 (campo `credit` de `cars.json` da biblioteca) | emblemas, nomes e placas removidos; peças juntadas em quatro grupos (pintura, vidro, luz, resto) com a cor por vértice no lugar das texturas; escala pelo comprimento (4.25 m); versão reduzida para longe |
| `assets/carros/onibus-ecoss.glb` | [Busscar Ecoss MB OF-1721 - FULL](https://sketchfab.com/3d-models/busscar-ecoss-mb-of-1721-full-db6df9e45e17418c9f191f81af27bbcf) (Sketchfab) | [QCY](https://sketchfab.com/PaTHE) | CC BY 4.0 | 27/12/2026 (campo `license` da API do Sketchfab) | pintura, letreiro e número de frota trocados por pintura lisa na cor da área; texturas trocadas por cor por vértice; peças juntadas em quatro grupos; escala pelo comprimento (11.47 m); versão reduzida para longe |
| `assets/carros/micro-micruss.glb` | [Busscar Micruss](https://sketchfab.com/3d-models/busscar-micruss-60c006be9a834849895438f15d4927c0) (Sketchfab) | [Red Fox / nokillnando](https://sketchfab.com/nokillnando) | CC BY 4.0 | 27/12/2026 (campo `license` da API do Sketchfab) | pintura, letreiro e número de frota trocados por pintura lisa na cor da área; texturas trocadas por cor por vértice; peças juntadas em quatro grupos; escala pelo comprimento (8.2 m); versão reduzida para longe |
| `assets/carros/moto-bros.glb` | [Honda NXR Bros 2003](https://sketchfab.com/3d-models/honda-nxr-bros-2003-2e88ff65e98e4d0c802242bdeccaf28d) (Sketchfab) | [andersonfo](https://sketchfab.com/andersonfo) | CC BY 4.0 | 27/12/2026 (campo `license` da API do Sketchfab) | pintura, letreiro e número de frota trocados por pintura lisa na cor da área; texturas trocadas por cor por vértice; peças juntadas em quatro grupos; escala pelo comprimento (2.04 m); versão reduzida para longe |

Ônibus e moto: a moto (Honda NXR Bros 2003) foi modelada pelo autor com texturas feitas a partir de fotos de terceiros; o arquivo do jogo não leva nenhuma dessas texturas, só a cor média por vértice.

Carros: a licença é a que o autor marcou no Sketchfab. Ficaram de fora os modelos com sinal de terem saído de outro jogo (nomes de peças de mod de GTA e de BeamNG), mesmo marcados como CC BY; a origem dos que entraram não tem como ser provada daqui, só não mostra esses sinais. Os carros lembram modelos reais, sem emblema, nome ou placa.

As 56 marcas dos letreiros e cartazes (nomes, símbolos e cores) são inventadas para este
projeto e não representam empresas reais. A lista está em `js/city.js` (constante `BRANDS`).
Se alguma coincidir com uma marca existente, é coincidência e a marca será trocada.

Nomes reais mantidos, por serem lugares e serviços públicos: MASP, Parque Trianon, FIESP,
Metrô Trianon-MASP, Avenida Paulista, base comunitária de segurança, informações turísticas.

## Modelo de entrada para os próximos itens

| Arquivo | Origem (endereço) | Autor | Licença | Conferido em | Alterações |
|---|---|---|---|---|---|

## Motor de física (só no laboratório `fisica.html`)

- **Rapier** (`@dimforge/rapier3d-compat` 0.14.0), da Dimforge, licença Apache 2.0, carregado do jsDelivr. https://rapier.rs Fica só na cena antiga (`fisica.html?cena=antiga`).
- **Jolt Physics** (`jolt-physics` 1.1.2, a versão para navegador do Jolt de Jorrit Rouwe), licença MIT, carregado do jsDelivr. https://github.com/jrouwe/JoltPhysics.js . É o motor do esqueleto físico de 15 peças (laboratório) e, desde a v40, do carro que o jogador dirige na avenida (motor, câmbio, suspensão e pneus).
- **Frações de massa do corpo**: Winter, *Biomechanics and Motor Control of Human Movement* (dados de Dempster), como publicadas na documentação do Visual3D (wiki.has-motion.com/Segment_Mass).

## Veículos acrescentados na v34

- **Toyota Corolla Cross**, de Nieve5677 (https://sketchfab.com/niev), CC BY 4.0. Origem: https://sketchfab.com/3d-models/cc503d26ea694dce85e7d0f1491b0e30. Mudanças: emblemas e distintivo apagados, cores refeitas por vértice, malha reduzida, rodas preparadas para girar.
- **Hyundai Creta**, de Milan_reVel1 (https://sketchfab.com/Milan_reVel1), CC BY 4.0. Origem: https://sketchfab.com/3d-models/3204c8ebbc40450687a692c4c9c1de98. Mudanças: emblemas, placas e ícones do painel apagados, cores refeitas por vértice, malha reduzida, rodas preparadas para girar.

## Vozes

Desde a v51, a tecla E usa as gravações das pastas `assets/voz/jogador`, `jogadora` e `respostas`, também escritas por nós e geradas no mesmo serviço, nas vozes listadas em `data/vozes.json`.

As falas do jogo (respostas da tecla E, esbarrão e as conversas gravadas) foram **escritas por nós**: nenhuma conversa real foi gravada ou reaproveitada, e nenhuma pessoa, clube ou marca real é citada. O áudio foi gerado com o serviço **ElevenLabs** (modelo `eleven_v4`), na assinatura do Victor, com vozes da biblioteca do serviço escolhidas por ele de ouvido. A lista das vozes aprovadas, com sexo, idade e sotaque, está em `data/vozes.json`; qual voz gravou cada arquivo está em `assets/voz/manifest.json`. O texto de cada fala está em `data/falas.json` e `data/interacao.json`.

**Sons de batida (v60), todos CC0 (domínio público), do Freesound.org**, em `assets/sons/batida/`: 237375 (squareal), 592388 (magnuswaker), 151624 (qubodup), 73198 (snardin42), 321482 (dslrguide) e 669718 (vestibule-door). Página de cada um: `https://freesound.org/s/<número>/`. CC0 não exige crédito; fica aqui por agradecimento.

**Abertura, efeitos gravados (v61), todos CC0:** Free Firearm Sound Library, BigSoundBank e Freesound; a lista de cada arquivo está em `campo/som/fonte/FREESOUND.txt`, na branch `campo`. O jogo usa cópias em opus. Texturas do título: Concrete Floor 02 e Asphalt 02 (Poly Haven, CC0).

**Falas por jeito (v62):** textos escritos para o projeto (branch `campo`, `campo/dialogo`), gravados no ElevenLabs (modelo `eleven_v4`), na assinatura do Victor, com as mesmas vozes aprovadas. Nenhuma pessoa, clube ou marca real é citada. Arquivos em `assets/voz/jeito/`.
