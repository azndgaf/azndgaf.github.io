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

## Tor Quintal e materiais de carro (v63)
Modelo, desenho, nome, fabricante, mostradores, placa, máscaras de desgaste, água e vidro: criação própria (equipe do jogo, `campo/carros`). As texturas de foto em `assets/carros/tex/` partem destas, todas CC0 1.0 (a tabela inclui as que ainda não entraram no jogo):

| Material | Página | Usado em |
|---|---|---|
| velour_velvet (Poly Haven) | https://polyhaven.com/a/velour_velvet | tecido/veludo |
| wool_boucle (Poly Haven) | https://polyhaven.com/a/wool_boucle | tecido/xadrez |
| poly_wool_herringbone (Poly Haven) | https://polyhaven.com/a/poly_wool_herringbone | baixado, sem uso ainda |
| Fabric061 (ambientCG) | https://ambientcg.com/a/Fabric061 | tecido/pontilhado |
| Fabric062 (ambientCG) | https://ambientcg.com/a/Fabric062 | baixado, sem uso ainda |
| Fabric070 (ambientCG) | https://ambientcg.com/a/Fabric070 | tecido/malha_preta |
| Leather037 (ambientCG) | https://ambientcg.com/a/Leather037 | tecido/couro_liso, tecido/couro_perfurado |
| Leather026 (ambientCG) | https://ambientcg.com/a/Leather026 | tecido/couro_liso |
| Plastic012A (ambientCG) | https://ambientcg.com/a/Plastic012A | plastico/parachoque_desbotado, plastico/parachoque_novo |
| Plastic012B (ambientCG) | https://ambientcg.com/a/Plastic012B | atlas do cofre |
| Plastic004 (ambientCG) | https://ambientcg.com/a/Plastic004 | plastico/painel_areia, plastico/painel_couro |
| Plastic011 (ambientCG) | https://ambientcg.com/a/Plastic011 | plastico/soft_touch |
| Plastic003 (ambientCG) | https://ambientcg.com/a/Plastic003 | plastico/preto_brilhante |
| Plastic018B (ambientCG) | https://ambientcg.com/a/Plastic018B | plastico/parachoque_desbotado |
| Carpet012 (ambientCG) | https://ambientcg.com/a/Carpet012 | tecido/carpete |
| Fabric086 (ambientCG) | https://ambientcg.com/a/Fabric086 | tecido/forro |
| Rubber004 (ambientCG) | https://ambientcg.com/a/Rubber004 | plastico/borracha, pneu/banda_comum_gasto, pneu/banda_comum_novo, pneu/banda_esportivo_gasto, pneu/banda_esportivo_novo, pneu/banda_misto_gasto, pneu/banda_misto_novo, pneu/lateral_175_70_r13_gasto, pneu/lateral_175_70_r13_novo, pneu/lateral_185_60_r15_gasto, pneu/lateral_185_60_r15_novo, pneu/lateral_205_55_r16_gasto, pneu/lateral_205_55_r16_novo, pneu/lateral_265_65_r17_gasto, pneu/lateral_265_65_r17_novo |
| Metal009 (ambientCG) | https://ambientcg.com/a/Metal009 | metal/disco_enferrujado, metal/disco_riscado, metal/liga_usinada |
| Metal049C (ambientCG) | https://ambientcg.com/a/Metal049C | metal/liga |
| Metal059C (ambientCG) | https://ambientcg.com/a/Metal059C | metal/fundido |
| Metal053B (ambientCG) | https://ambientcg.com/a/Metal053B | metal/roda_aco |
| Rust006 (ambientCG) | https://ambientcg.com/a/Rust006 | metal/disco_enferrujado, metal/disco_riscado, metal/ferrugem, metal/fundido |
| Metal056C (ambientCG) | https://ambientcg.com/a/Metal056C | atlas do cofre |
| Asphalt025C (ambientCG) | https://ambientcg.com/a/Asphalt025C | rua/asfalto |
| Asphalt031 (ambientCG) | https://ambientcg.com/a/Asphalt031 | pneu/banda_comum_gasto, pneu/banda_comum_novo, pneu/banda_esportivo_gasto, pneu/banda_esportivo_novo, pneu/banda_misto_gasto, pneu/banda_misto_novo, pneu/lateral_175_70_r13_gasto, pneu/lateral_175_70_r13_novo, pneu/lateral_185_60_r15_gasto, pneu/lateral_185_60_r15_novo, pneu/lateral_205_55_r16_gasto, pneu/lateral_205_55_r16_novo, pneu/lateral_265_65_r17_gasto, pneu/lateral_265_65_r17_novo, rua/asfalto |

Licenças: https://docs.ambientcg.com/license/ e https://polyhaven.com/license

Letras do painel e da placa (só a imagem é distribuída):

Inter (Rasmus Andersson, OFL 1.1) na lateral do pneu; Barlow Condensed (Jeremy Tribby, OFL 1.1) nos mostradores, telas e cabeçalho das placas. Letras das placas: desenho próprio.

## Motor gravado (v63), `assets/sons/motor/`
Todas CC0; o crédito fica por respeito a quem gravou. Cortadas e niveladas pelo diretor de som.

| Arquivo do jogo | Gravação de origem | Autor | Acervo |
|---|---|---|---|
| `motor/motor-diesel-alivio-1000.mp3` | [Big diesel engine (Kia Carnival 2.9)](https://bigsoundbank.com/detail-0967.html) (967) | Joseph Sardin | BigSoundBank |
| `motor/motor-diesel-alivio-1900.mp3` | [Truck engine, big accelerations (Iveco Daily 3.0)](https://bigsoundbank.com/detail-1147.html) (1147) | Joseph Sardin | BigSoundBank |
| `motor/motor-diesel-alivio-2500.mp3` | [Truck engine, big accelerations (Iveco Daily 3.0)](https://bigsoundbank.com/detail-1147.html) (1147) | Joseph Sardin | BigSoundBank |
| `motor/motor-diesel-alivio-3100.mp3` | [Truck engine, big accelerations (Iveco Daily 3.0)](https://bigsoundbank.com/detail-1147.html) (1147) | Joseph Sardin | BigSoundBank |
| `motor/motor-diesel-pe-1000.mp3` | [Big diesel engine (Kia Carnival 2.9)](https://bigsoundbank.com/detail-0967.html) (967) | Joseph Sardin | BigSoundBank |
| `motor/motor-diesel-pe-1900.mp3` | [Truck engine, big accelerations (Iveco Daily 3.0)](https://bigsoundbank.com/detail-1147.html) (1147) | Joseph Sardin | BigSoundBank |
| `motor/motor-diesel-pe-2500.mp3` | [Truck engine, big accelerations (Iveco Daily 3.0)](https://bigsoundbank.com/detail-1147.html) (1147) | Joseph Sardin | BigSoundBank |
| `motor/motor-diesel-pe-3100.mp3` | [Truck engine, big accelerations (Iveco Daily 3.0)](https://bigsoundbank.com/detail-1147.html) (1147) | Joseph Sardin | BigSoundBank |
| `motor/motor-gasto-alivio-1080.mp3` | [Damaged muffler (accelerations, parked car)](https://bigsoundbank.com/detail-0675.html) (675) | Joseph Sardin | BigSoundBank |
| `motor/motor-gasto-alivio-1500.mp3` | [Damaged muffler (accelerations, parked car)](https://bigsoundbank.com/detail-0675.html) (675) | Joseph Sardin | BigSoundBank |
| `motor/motor-gasto-alivio-2900.mp3` | [auto3.wav](https://freesound.org/s/141267/) (141267) | escortmarius | Freesound |
| `motor/motor-gasto-pe-1080.mp3` | [Damaged muffler (accelerations, parked car)](https://bigsoundbank.com/detail-0675.html) (675) | Joseph Sardin | BigSoundBank |
| `motor/motor-gasto-pe-1500.mp3` | [Damaged muffler (accelerations, parked car)](https://bigsoundbank.com/detail-0675.html) (675) | Joseph Sardin | BigSoundBank |
| `motor/motor-gasto-pe-1900.mp3` | [Damaged muffler (accelerations, parked car)](https://bigsoundbank.com/detail-0675.html) (675) | Joseph Sardin | BigSoundBank |
| `motor/motor-gasto-pe-2700.mp3` | [auto3.wav](https://freesound.org/s/141267/) (141267) | escortmarius | Freesound |
| `motor/motor-gasto-pe-3500.mp3` | [auto3.wav](https://freesound.org/s/141267/) (141267) | escortmarius | Freesound |
| `motor/motor-gasto-pe-4400.mp3` | [auto3.wav](https://freesound.org/s/141267/) (141267) | escortmarius | Freesound |
| `motor/motor-popular-alivio-820.mp3` | [Car: Arrival, Stop, Departure (Citroën Saxo 1.1)](https://bigsoundbank.com/detail-0187.html) (187) | Joseph Sardin | BigSoundBank |
| `motor/motor-popular-alivio-2400.mp3` | [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `motor/motor-popular-alivio-3200.mp3` | [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `motor/motor-popular-alivio-4200.mp3` | [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `motor/motor-popular-pe-820.mp3` | [Car: Arrival, Stop, Departure (Citroën Saxo 1.1)](https://bigsoundbank.com/detail-0187.html) (187) | Joseph Sardin | BigSoundBank |
| `motor/motor-popular-pe-1700.mp3` | [Car: Arrival, Stop, Departure (Citroën Saxo 1.1)](https://bigsoundbank.com/detail-0187.html) (187); [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `motor/motor-popular-pe-2500.mp3` | [Car: Arrival, Stop, Departure (Citroën Saxo 1.1)](https://bigsoundbank.com/detail-0187.html) (187); [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `motor/motor-popular-pe-3300.mp3` | [Car: Arrival, Stop, Departure (Citroën Saxo 1.1)](https://bigsoundbank.com/detail-0187.html) (187); [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `motor/motor-popular-pe-4300.mp3` | [Car: Arrival, Stop, Departure (Citroën Saxo 1.1)](https://bigsoundbank.com/detail-0187.html) (187); [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `motor/motor-seis-alivio-940.mp3` | [car_idle_loop.wav](https://freesound.org/s/369053/) (369053) | AndrewAlexander | Freesound |
| `motor/motor-seis-alivio-2400.mp3` | [Acceleration Aston Martin](https://bigsoundbank.com/detail-0600.html) (600) | Joseph Sardin | BigSoundBank |
| `motor/motor-seis-alivio-3900.mp3` | [Acceleration Aston Martin](https://bigsoundbank.com/detail-0600.html) (600) | Joseph Sardin | BigSoundBank |
| `motor/motor-seis-pe-940.mp3` | [car_idle_loop.wav](https://freesound.org/s/369053/) (369053) | AndrewAlexander | Freesound |
| `motor/motor-seis-pe-2400.mp3` | [Acceleration Aston Martin](https://bigsoundbank.com/detail-0600.html) (600) | Joseph Sardin | BigSoundBank |
| `motor/motor-seis-pe-3100.mp3` | [Acceleration Aston Martin](https://bigsoundbank.com/detail-0600.html) (600) | Joseph Sardin | BigSoundBank |
| `motor/motor-seis-pe-3900.mp3` | [Acceleration Aston Martin](https://bigsoundbank.com/detail-0600.html) (600) | Joseph Sardin | BigSoundBank |
| `motor/motor-seis-pe-4600.mp3` | [Acceleration Aston Martin](https://bigsoundbank.com/detail-0600.html) (600) | Joseph Sardin | BigSoundBank |
| `motor/motor-turbo-alivio-1200.mp3` | [Small gasoline engine (Peugeot 107 1.0)](https://bigsoundbank.com/detail-0966.html) (966) | Joseph Sardin | BigSoundBank |
| `motor/motor-turbo-pe-1200.mp3` | [Small gasoline engine (Peugeot 107 1.0)](https://bigsoundbank.com/detail-0966.html) (966) | Joseph Sardin | BigSoundBank |
| `motor/motor-turbo-pe-2650.mp3` | [Car on a Road (Peugeot 107)](https://bigsoundbank.com/detail-1286.html) (1286) | Joseph Sardin | BigSoundBank |
| `motor/motor-turbo-pe-4000.mp3` | [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `motor/motor-turbo-pe-5200.mp3` | [Motor car #1](https://bigsoundbank.com/detail-0290.html) (290); [Car Engine #2](https://bigsoundbank.com/detail-0291.html) (291) | Joseph Sardin | BigSoundBank |
| `batida/metal-arrasta.mp3` | [Door squeaks and rubs #1](https://bigsoundbank.com/detail-1159.html) (1159); [Hubcap1.wav](https://freesound.org/s/73198/) (73198) | Joseph Sardin; snardin42 | BigSoundBank, Freesound |
| `batida/vapor-radiador.mp3` | [Hiss of steam train #1](https://bigsoundbank.com/detail-0227.html) (227); [Hiss of steam train #2](https://bigsoundbank.com/detail-0228.html) (228) | Joseph Sardin | BigSoundBank |
| `carro/partida-diesel.flac` | [Big diesel engine (Kia Carnival 2.9)](https://bigsoundbank.com/detail-0967.html) (967) | Joseph Sardin | BigSoundBank |
| `carro/partida-dificil.mp3` | [Car: Difficult Start (Peugeot 106)](https://bigsoundbank.com/detail-0872.html) (872) | Joseph Sardin | BigSoundBank |
| `carro/partida-gasto.flac` | [Car, Starting and Departure (Citroën Saxo 1.1)](https://bigsoundbank.com/detail-0189.html) (189) | Joseph Sardin | BigSoundBank |
| `carro/partida-popular.flac` | [Small gasoline engine (Peugeot 107 1.0)](https://bigsoundbank.com/detail-0966.html) (966) | Joseph Sardin | BigSoundBank |

## MASP novo (v65), pasta `obra/`
| O quê | De quem | Licença |
|---|---|---|
| `dados/quadra1.json` (lote, altura, ladeira, largura, árvore, poste) | GeoSampa, Prefeitura de São Paulo, pelo levantamento em `campo/cidade` | **CC BY-SA 4.0**, liberado pelo Victor em 28/12. Texto em `dados/LICENCA.md` |
| Dois contornos em `quadra1.json`; `dados/augusta-exemplo.json` | © colaboradores do OpenStreetMap | ODbL 1.0 |
| `tex/c*.webp`, `tex/n*.webp` | Poly Haven: Painted Plaster Wall (Amal Kumar), Concrete Wall 008 (Charlotte Baglioni, Dario Barresi), Granite Tile, Concrete Pavement e Leafy Grass (Charlotte Baglioni), Metal Plate, Asphalt 02, Concrete Floor 02, Cobblestone Floor 08 e Bark Brown 02 (Rob Tuytel), Corrugated Iron (Dimitrios Savva, Jenelle van Heerden); ambientCG: Facade 005, Tiles 074, Corrugated Steel 005 (Lennart Demes) | CC0 1.0. Cor média igualada e recomprimida |
| `tex/c14` a `c17`, `n14` a `n17` | Poly Haven: [concrete_wall_007](https://polyhaven.com/a/concrete_wall_007), [concrete_wall_006](https://polyhaven.com/a/concrete_wall_006), [dirty_concrete](https://polyhaven.com/a/dirty_concrete), [gravel_concrete_03](https://polyhaven.com/a/gravel_concrete_03), pela seleção de `campo/letreiros` | CC0 1.0 |
| `tex/n18.webp` (ruído) e a receita de concreto de forma e vidro em `js/material.js` | Diretor de Materiais, `campo/letreiros/masp/materiais.js` | nosso |
| `tex/sala_*`, `tex/prof_*`, `letreiros`, `pixo`, `placas`, `folhas_*`, todo o código e a geometria | nosso | |
| Letras dos letreiros (só o desenho, a fonte não está aqui) | Lobster, Alfa Slab One, Shrikhand, Monoton, Bungee, Bebas Neue, Abril Fatface, Righteous, Anton, Limelight | SIL OFL 1.1 |
| three.js r160 (carregado do jsDelivr) | autores do three.js | MIT |

Marcas e grupos de pixo são inventados. Nada do Google foi consultado.

Licença dos dados e da malha derivada: `dados/LICENCA.md` e `malha/LICENCA.md`.

- `dados/masp.json`: contornos e alturas © colaboradores do OpenStreetMap, ODbL (openstreetmap.org/copyright).

## Luz (v65), pasta `js/luz/`
- Código, nuvens, céu, ruído, lua e ícones: feitos aqui, por código. Nenhuma foto, textura ou modelo novo entrou.
- **Curva de cinema AgX:** desenho de Troy Sobotka; aproximação polinomial de Benjamin Wrensch (MIT); matrizes como no three.js (MIT).
- **Coeficientes do ar** (Rayleigh, Mie, ozônio): valores publicados por Sébastien Hillaire, "A Scalable and Production Ready Sky and Atmosphere Rendering Technique" (2020). Usei os números, não o código.
- **Sol e lua:** fórmulas de baixa precisão do Astronomical Almanac. **Estrelas:** posições de catálogo (dado de domínio público), 40 mais brilhantes.
- three.js r160 (MIT). O jogo mostrado em `ver.html` usa os materiais e modelos dele, creditados em `paulista/CREDITOS.md`.

## Asfalto, trinca, grão e folhas (v65), pasta `letreiros/`
### Fotos escaneadas, todas CC0 1.0
| Arquivo | Origem | Endereço |
|---|---|---|
| `fonte/reboco_*` | ambientcg | https://ambientcg.com/a/PaintedPlaster017 |
| `fonte/reboco_velho_*` | ambientcg | https://ambientcg.com/a/PaintedPlaster015 |
| `fonte/madeira_*` | ambientcg | https://ambientcg.com/a/Wood027 |
| `fonte/madeira_pintada_*` | polyhaven | https://polyhaven.com/a/wood_peeling_paint_weathered |
| `fonte/tijolo_*` | polyhaven | https://polyhaven.com/a/red_brick |
| `fonte/xadrez_piso_*` | ambientcg | https://ambientcg.com/a/Tiles012 |
| `fonte/calcada_*` | ambientcg | https://ambientcg.com/a/PavingStones112 |
| `fonte/cimento_*` | ambientcg | https://ambientcg.com/a/Concrete036 |
| `fonte/granilite_*` | ambientcg | https://ambientcg.com/a/Terrazzo005 |
| `fonte/azulejo_*` | ambientcg | https://ambientcg.com/a/Tiles133A |
| `fonte/papel_*` | ambientcg | https://ambientcg.com/a/Paper003 |
| `fonte/forma_a_*` | polyhaven | https://polyhaven.com/a/concrete_wall_007 |
| `fonte/forma_b_*` | polyhaven | https://polyhaven.com/a/concrete_wall_006 |
| `fonte/sujo_c_*` | polyhaven | https://polyhaven.com/a/dirty_concrete |
| `fonte/grao_c_*` | polyhaven | https://polyhaven.com/a/gravel_concrete_03 |
| `fonte/asfalto_h_*` | ambientcg | https://ambientcg.com/a/Asphalt031 |
| `fonte/trinca_c_*` | polyhaven | https://polyhaven.com/a/cracked_concrete_02 |

A escala em metros de cada foto está em `js/mat.js` e foi estimada pelo desenho (tamanho do tijolo, da laje), não medida.

### Letras, todas OFL (licença ao lado, em `letras/`)
Lobster, Abril Fatface, Pacifico, Caveat Brush, Bebas Neue; Red Hat Display vem de `campo/marca/letras/`.

O tubo "Vinhos" usa a letra de traço único **Hershey Script Simplex**, criada pelo Dr. A. V. Hershey no U.S. National Bureau of Standards; formato de James Hurt, Cognition, Inc.

### Desenho
Placa, luminoso, dourado da porta, toldo e lousa: Marca (`campo/marca/letreiros/cantina-tia-zuleika.svg`). Cardápio, cartões, rótulos e quadros: nossos, em `ferramentas/cantina.py`. Nenhuma marca real, nenhuma foto da internet no arquivo.

### Tramas de roupa (`tecido/`)
Fio, ponto, relevo e aspereza: desenhados em código (`ferramentas/trama.py`). De foto CC0 saem só o tom de longe (`tom.webp`: Poly Haven `denim_fabric_03`, `jogging_melange`, `cotton_jersey`) e o grão do couro (ambientCG `Leather037`). Licença CC0 1.0 nos dois sites.

### Folha de árvore (`folha/`)
Lâmina e nervura da foto `Leaf001` (ambientCG, CC0 1.0), frente e verso; contorno, ramo e disposição desenhados em código (`ferramentas/folha.py`).

## Entrou na v66

| O quê | De quem | Licença |
|---|---|---|
| Animações do corpo (`js/anima/`): andar, correr, virar, conversar | Microsoft Rocketbox, (c) 2020 Microsoft | MIT; texto em `js/anima/LICENCA-Rocketbox-MIT.md` |
| Jeitos de andar, levantar do chão e estados (`js/anima/`) | CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu), criada com verba da NSF EIA-0196217 | uso livre, inclusive em produto vendido; as capturas em si não podem ser revendidas. Lista arquivo por arquivo em `js/anima/CREDITOS.md` |
| Interior da padaria e das lojas (`interiores/`) | equipe do jogo; texturas de Poly Haven e ambientCG | nosso; texturas CC0. Lista em `interiores/CREDITOS.md` |
| Os catorze carros próprios (`assets/carros/*.pac`) | equipe do jogo | nosso; texturas de base CC0 |
| Lotes, ruas, ladeira e calçadas da Augusta e da rua de casas (`obra/dados/augusta*.json`, `casas-vias.json`, `js/rua/augusta-vias.json`) | GeoSampa, Prefeitura de São Paulo, modificados | CC BY-SA 4.0: compartilha-igual, marcado; uso liberado pelo Victor. Arquivo por arquivo em `obra/dados/LICENCA.md` |
| Falas da rua, da padaria e da missão (`assets/voz/campo/`) | textos nossos, vozes sintéticas da ElevenLabs, plano pago | condições do plano da ElevenLabs |

## Entrou na v67

| O quê | De quem | Licença |
|---|---|---|
| Interface, mapa, ícones e a letra Meio-Fio (`js/interface/`) | equipe do jogo | nosso |
| Letra Libre Franklin (`js/interface/fontes`) | Impallari Type e The Libre Franklin Project Authors | SIL OFL 1.1, texto na pasta |
| Fumaça e fogo (`js/fumo/`, `js/luz/fumaca-*`) | equipe do jogo, simulação própria | nosso |
| Películas de viatura, táxi e entrega (`assets/carros/peliculas/`) | equipe do jogo; desenhos inventados | nosso |
| Mapa da interface (ruas e contornos) | © colaboradores do OpenStreetMap, modificados | ODbL 1.0 |

## Entrou na v69

| O quê | De quem | Licença |
|---|---|---|
| Base do corpo e da cabeça das pessoas novas (`personagem/`) | Human Base Meshes, Blender Studio e comunidade do Blender | CC0; crédito a pedido do Victor |
| Cabeça e expressões (`personagem/`) | ICT-FaceKit, (c) 2020 USC Institute for Creative Technologies | MIT; texto em `personagem/LICENCA-ICT-MIT.txt` |
| Malha base e alvos do corpo (`personagem/`) | MakeHuman | CC0 |
| Interiores da padaria, da Trapo e do prédio 1745 (`interiores/`) | equipe do jogo; texturas de Poly Haven e ambientCG | nosso; texturas CC0. Lista em `interiores/CREDITOS.md` |
| Som novo (`som/`), por enquanto só com `?som=novo` | gravações do BigSoundBank e do Freesound, uma por uma em `som/CREDITOS.md` | CC0 |
| Efeitos da abertura (`assets/abertura/fx-abertura.opus`) | gravações CC0 do Freesound e do BigSoundBank, montadas pela equipe | CC0 |
| Chão variado da Augusta (`letreiros/chao/`) | equipe do jogo; texturas de Poly Haven e ambientCG | nosso; texturas CC0 |
| Desenho da cédula do jogo (`marca/dinheiro/`): busto da Garoa, foto alterada | [Mary Harrsch](https://commons.wikimedia.org/wiki/File:Marble_head_of_a_Roman_woman_Imperial_period_1st_century_CE_copy_of_a_Hellenistic_statue_of_the_3rd_or_2nd_century_BCE_(548381099).jpg) | CC BY 2.0 |
| Desenho da cédula do jogo (`marca/dinheiro/`): piranha, foto alterada | [Allie_Caulfield](https://commons.wikimedia.org/wiki/File:Pygocentrus_nattereri_4.jpg) | CC BY 2.0 |
| Desenho da cédula do jogo (`marca/dinheiro/`): pombo, foto alterada | [sloalan](https://www.flickr.com/photos/8101022@N05/51640987857) | CC0 |
| Desenho da cédula do jogo (`marca/dinheiro/`): caramelo, foto alterada | [rawpixel](https://www.rawpixel.com/image/6039068) | CC0 |
| Desenho da cédula do jogo (`marca/dinheiro/`): beta, foto alterada | [rawpixel](https://www.rawpixel.com/image/5913097) | CC0 |
| Desenho da cédula do jogo (`marca/dinheiro/`): gorila, foto alterada | [rawpixel](https://www.rawpixel.com/image/6050740) | CC0 |
| Desenho da cédula do jogo (`marca/dinheiro/`): gato, foto alterada | [rawpixel](https://www.rawpixel.com/image/3297051) | CC0 |
| Desenho da cédula do jogo (`marca/dinheiro/`): galinha, foto alterada | [rawpixel](https://www.rawpixel.com/image/6067411) | CC0 |
