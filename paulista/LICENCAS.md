# Licenças do material de terceiros

Inventário pedido no recado CS (27/12/2026). Lista **todo** material que não foi feito por nós e que está no repositório do jogo (pasta `paulista/`) ou é carregado por ele. Só inventário: nada foi removido.

Quem conferiu foi o Claude, lendo os arquivos do repositório e os registros de origem já gravados (`CREDITOS.md`, `assets/manifest.json`, `assets/carros/carros.json`, `data/auditoria_modelos.json`). **Não sou advogado**: isto é um registro de fatos (de onde veio, que licença o autor marcou), não um parecer jurídico. Para vender o jogo ou brigar por direitos, vale uma consulta com um advogado.

A pasta `escritorio/` e o ramo `dados` são de outro projeto e não entram aqui.

## Resumo

| Obrigação | Quantos itens | Quais |
|---|---|---|
| **Compartilhar igual** (o que derivar continua aberto na mesma licença) | **0** de CC BY-SA, GPL ou parecidas | nenhum |
| **Banco de dados aberto, ODbL** (o banco derivado continua aberto; ver destaque abaixo) | **5** | `js/osm.js`, os pontos em `js/shared.js`, `data/comercios_paulista.json`, parte de `data/quadras.json`, e o ramo `campo` (`comercios-paulista.json`) |
| Só crédito (CC BY 4.0) | 16 modelos de veículo em 19 arquivos (10 tratados e em uso; 9 guardados em bruto, 3 deles a origem dos que estão em uso), mais os dados do Open-Meteo | tabelas abaixo |
| Só manter o aviso de autoria e o texto da licença (MIT, Apache 2.0, OFL) | 5 | avatares Rocketbox, three.js, Rapier, Jolt, fontes Barlow |
| Nenhuma (CC0) | 20 | 3 céus e 12 texturas do Poly Haven, 5 texturas do ambientCG |
| Termos de um serviço, não licença aberta | 2 | vozes do ElevenLabs; API do Open-Meteo |

## DESTAQUE 1: o que é compartilha-igual

**Nenhum item do repositório está em CC BY-SA, GPL ou licença parecida.** Desde o começo a regra do projeto foi aceitar só CC0, CC BY e MIT. Se algum dia entrar um, ele precisa aparecer aqui, marcado.

## DESTAQUE 2: o que vem do OpenStreetMap (ODbL)

A ODbL tem uma regra de compartilhar igual **para o banco de dados**: se publicarmos um banco derivado do OpenStreetMap, ele continua aberto na mesma licença e qualquer pessoa pode copiar. O que é produzido *a partir* do banco (a imagem do jogo, os prédios desenhados) é tratado pela licença como "obra produzida" e pede só o crédito. Onde fica a linha entre uma coisa e outra, num mapa de jogo, é exatamente o tipo de pergunta para um advogado.

Na prática, para o que o Victor quer manter só dele:

| Arquivo | O que tem do OpenStreetMap | Serve para "só nosso"? |
|---|---|---|
| `js/osm.js` | contornos dos prédios do trecho (plantas) | **não**: é dado do OpenStreetMap |
| `js/shared.js` (bancas, entradas de metrô, pontos de ônibus, ruas transversais) | posição dos pontos | **não** |
| `data/comercios_paulista.json` (470 pontos) | posição, tipo e nome real de cada ponto | **não**: é um banco derivado, tem de continuar aberto com crédito |
| `data/quadras.json` | as posições foram conferidas contra o OpenStreetMap; forma, altura, material e conteúdo dos lotes vêm do nosso levantamento | **em parte**: o levantamento é nosso, a posição apoiada no mapa aberto não |
| ramo `campo`: `comercios-paulista.json` | o mesmo banco de 470 pontos | **não** |

O banco da cidade inteira pedido no recado CK vai ser quase todo desse tipo (OpenStreetMap em ODbL, e GeoSampa e Overture com as licenças deles, a conferir uma por uma). **Esse banco não tem como ser só nosso.** O que pode ser nosso é a camada de acabamento feita por levantamento próprio, o código, a arte, as falas e as marcas fictícias.

## Dados

| Arquivo ou pasta | Autor | Origem | Licença exata | Modificado por nós | Obrigação |
|---|---|---|---|---|---|
| `js/osm.js` | colaboradores do OpenStreetMap | openstreetmap.org | ODbL 1.0 | sim: recortado para o trecho e convertido para metros | **banco aberto (ODbL)** + crédito na tela |
| pontos em `js/shared.js` | colaboradores do OpenStreetMap | openstreetmap.org | ODbL 1.0 | sim: convertidos para metros; alguns deslocados | **banco aberto (ODbL)** + crédito |
| `data/comercios_paulista.json` | colaboradores do OpenStreetMap; montado pelo Claude no Chrome | openstreetmap.org | ODbL 1.0 | sim: posição em metros e categoria do jogo | **banco aberto (ODbL)** + crédito |
| `data/quadras.json` | levantamento nosso, com posições conferidas no OpenStreetMap | recados BR, BT e CJ | nosso + ODbL nas posições | sim | **em parte banco aberto** |
| tempo ao vivo (não fica no repositório) | Open-Meteo.com | api.open-meteo.com | dados em CC BY 4.0; a API gratuita é **só para uso não comercial** | não | crédito; **se o jogo virar comercial, a API gratuita deixa de valer** (plano pago ou outra fonte) |
| `data/cores_frota.json` | números da Senatran citados pela imprensa | ver o campo `fonte` do arquivo | números de órgão público; sem licença declarada | sim: viraram porcentagens | citar a fonte |

Feitos por nós ou pelo Claude no Chrome por observação, sem material de terceiros dentro: `data/levantamento_paulista.json`, `levantamentos/`, `data/vestuario.json`, `data/pessoas_hora.json`, `data/eventos_rua.json`, `data/comportamento.json`, `data/marcas_carros.json`, `data/falas.json`, `data/interacao.json`, `data/carros_avaliados.json`, `data/candidatos_sketchfab.json` (só uma lista de endereços).

**A conferir:** as coordenadas `centro_lat` e `centro_lng` de `data/levantamento_paulista.json`. Se foram lidas do mapa aberto, tudo certo; se foram lidas do Google Maps, os termos do Google restringem tirar dados de lá, e o melhor é trocá-las pelas do OpenStreetMap. Peço ao Claude no Chrome que diga de onde saíram.

## Código e fontes de terceiros (carregados de fora, não copiados no repositório)

| Item | Autor | Origem | Licença exata | Modificado | Obrigação |
|---|---|---|---|---|---|
| three.js 0.160.0 e complementos (`three/addons`) | autores do three.js | jsDelivr | MIT | não | manter o aviso de autoria e a licença (já vêm no arquivo) |
| Rapier 0.14.0 (`@dimforge/rapier3d-compat`), só no `fisica.html` | Dimforge | jsDelivr | Apache 2.0 | não | manter o aviso e a licença |
| Jolt Physics (`jolt-physics` 1.1.2), no `fisica.html` e, desde a v40, no jogo (carro do jogador) | Jorrit Rouwe e colaboradores | jsDelivr | MIT | não | manter o aviso de autoria e a licença |
| Fontes Barlow e Barlow Condensed | Jeremy Tribby | Google Fonts, cópia em `assets/fontes` | SIL Open Font License 1.1 | não | manter o crédito e o texto da licença; não vender a fonte sozinha |
| Fonte Big Shoulders Display | Patric King | Google Fonts, cópia em `assets/fontes` | SIL Open Font License 1.1 | não | a mesma da Barlow |
| Pixo Reto SP (eixo dos traços, na abertura) | Bruno Corrente | usada por `campo/menu/abertura` | SIL Open Font License 1.1 | sim, redesenhada | manter o crédito |
| Artes e tema da abertura (Gemini) | Victor Asen, Asen Studios | `assets/abertura` | **conferir**: termos de uso do Google para conteúdo gerado | não | conferir antes de vender |

## Pessoas

| Arquivo ou pasta | Autor | Origem | Licença exata | Modificado | Obrigação |
|---|---|---|---|---|---|
| `assets/pessoas/` (79 avatares `.glb`, texturas, 12 animações, `fichas/`, `retratos/`; e as versões leves `.lev` e `_lev.webp`, feitas a partir deles) | Microsoft (biblioteca criada pela Rocketbox Studios) | github.com/microsoft/Microsoft-Rocketbox | MIT, Copyright (c) 2020 Microsoft | sim: convertidos para GLB, texturas reduzidas, animações só com rotação; os retratos de `retratos/` foram desenhados por nós a partir dos modelos | manter o aviso de autoria e o texto da licença (está em `assets/pessoas/LICENCA-Rocketbox-MIT.md`) |

## Veículos em uso (`assets/carros/`)

Todos em **CC BY 4.0**: pede crédito ao autor e dizer o que foi mudado. Não é compartilha-igual. Em todos nós removemos emblemas, nomes e placas, trocamos as texturas por cor por vértice e reduzimos a malha.

| Arquivo | Modelo original | Autor | Obrigação |
|---|---|---|---|
| `fiat-uno.glb` | fiat uno - Turbo ie 1995 | subishi | crédito |
| `honda-civic.glb` | 1991 Honda Civic EG6 | rifdanzz | crédito |
| `hyundai-hb20.glb` | Hyundai HB20 | Nieve5677 | crédito |
| `vw-voyage.glb` | Voyage GL 1.8 | lael.eugenio | crédito |
| `renault-logan.glb` | Renault Logan | tiunov.se | crédito |
| `toyota-corolla-cross.glb` | Toyota Corolla Cross | Nieve5677 | crédito |
| `hyundai-creta.glb` | Hyundai Creta | Milan_reVel1 | crédito |
| `onibus-ecoss.glb` | Busscar Ecoss MB OF-1721 - FULL | QCY | crédito |
| `micro-micruss.glb` | Busscar Micruss | Red Fox / nokillnando | crédito |
| `moto-bros.glb` | Honda NXR Bros 2003 | andersonfo | crédito |

**Nossos, da v63 em diante:**

| O quê | De onde | Licença | Obrigação |
|---|---|---|---|
| Tor Quintal (`tor-quintal`, v63) e `assets/carros/tex/` | criação própria; fotos de material da ambientCG e Poly Haven | própria e CC0 | nada a cumprir; lista em `CREDITOS.md` |
| Motor gravado (`assets/sons/motor/`, v63) | BigSoundBank e Freesound | CC0 | nada a cumprir; lista em `CREDITOS.md` |
| MASP novo (`obra/`, v65): código, geometria, letreiros e texturas | nossos; fotos de material da Poly Haven | próprio e CC0 | nada a cumprir |
| `obra/dados/masp.json` e a malha básica tirada dele | © colaboradores do OpenStreetMap, modificado | **ODbL 1.0** | crédito visível (está na tela) e a mesma licença para o banco de dados derivado; texto em `obra/dados/LICENCA.md` |
| Luz (`js/luz/`, v65) | nossa; curva AgX (Troy Sobotka, Benjamin Wrensch) | própria e MIT | manter o crédito |
| `letreiros/` (v65) | nosso; fotos de material CC0 | próprio e CC0 | nada a cumprir |

Os endereços de origem estão em `CREDITOS.md` e em `assets/carros/carros.json`. As fotos de `assets/carros/fotos/` foram tiradas por nós dentro do jogo.

Dois avisos que a licença do modelo não resolve:

1. A licença é a que o autor marcou no Sketchfab. Não temos como provar a origem de cada malha; ficaram de fora as que mostravam sinal de ter saído de outro jogo.
2. A licença cobre o trabalho de quem modelou, não a marca do fabricante do carro. Por isso os carros rodam sem emblema, sem nome e sem placa.

## Veículos guardados em bruto (`assets/veiculos/bruto/`), ainda não usados no trânsito

**Atenção:** estes nove arquivos são os modelos como vieram do Sketchfab, **com a pintura, o nome e os emblemas originais**, e estão publicados junto com o site. Sete deles não aparecem em `CREDITOS.md`, que só lista o que está em uso; o crédito deles passa a ser esta tabela. Todos em **CC BY 4.0**.

| Arquivo | Modelo original | Autor | Usado no jogo? |
|---|---|---|---|
| `busscar-ecoss-mb-of-1721.glb` | Busscar Ecoss MB OF-1721 - FULL | QCY | sim, depois de tratado |
| `busscar-micruss-micro.glb` | Busscar Micruss | Red Fox / nokillnando | sim, depois de tratado |
| `honda-nxr-bros-2003.glb` | Honda NXR Bros 2003 | andersonfo | sim, depois de tratado |
| `caio-apache-vip-iv.glb` | Caio Apache Vip IV | lael.eugenio | não |
| `caio-millennium-volvo-b10m.glb` | CAIO MILLENNIUM VOLVO B10M | Dayzaplandia | não |
| `caio-millennium-2.glb` | Caio Millennium 2 | Andarilho_SP | não |
| `caio-foz-super-ii.glb` | Caio Foz Super II | Andarilho_SP | não |
| `comil-svelto-2000.glb` | Comil Svelto 2000 - OF1418 | guilhermescosta | não |
| `cee-urbano-c7-volvo-b340m.glb` | Cee Urbano C7 Volvo B340M - Padrão Mobi Rio | CR3D Modelagens | não (origem da malha ainda em dúvida) |

Sugestão, para o Victor decidir (não fiz nada): tirar a pasta `bruto/` do site publicado e guardá-la fora dele. Ela pesa 13 MB, não é usada pelo jogo e é o único lugar do repositório com pintura e emblema de empresa real.

## Texturas e céus

Todos em **CC0 1.0** (domínio público): **nenhuma obrigação**. Podem ser remodelados e tratados como nossos. Os autores aparecem em `CREDITOS.md` por cortesia.

| Pasta | Itens | Origem |
|---|---|---|
| `assets/hdri/` | 3 céus | Poly Haven |
| `assets/tex/` | 12 texturas (asfalto, calçada, concreto, paralelepípedo, casca, piso de concreto, reboco, granito, pastilha, porta de aço, metal, folhagem) | Poly Haven |
| `assets/acg/` | 5 texturas (duas fachadas, vidro de fachada, pastilha, porta de enrolar) | ambientCG |
| `assets/lista.json`, `assets/manifest.json` | o registro de cada arquivo baixado, com o endereço | feito pelo nosso programa |

São 20 itens, os mesmos 20 registrados em `assets/manifest.json`.

## Vozes (`assets/voz/`)

| Arquivo ou pasta | Autor | Origem | Licença | Modificado | Obrigação |
|---|---|---|---|---|---|
| `assets/voz/*.opus` (202 gravações) e `assets/voz/amostras/` (36 amostras em MP3) | texto: nosso; áudio: gerado pelo serviço ElevenLabs, com vozes da biblioteca do serviço | elevenlabs.io, assinatura do Victor | **termos do serviço**, não licença aberta | convertidas para Opus | ver abaixo |

O que a central de ajuda do ElevenLabs diz (conferido em 27/12/2026, página "What happens to my content after my subscription ends?"): o que foi gerado **durante** uma assinatura paga mantém a licença comercial para sempre, mesmo depois que a assinatura acaba; o que for gerado **fora** de uma assinatura sempre pede atribuição. Como a assinatura do Victor vale até 04/01/2027, tudo o que for para o jogo precisa ser gravado antes dessa data.

**A conferir nos termos do serviço:** se as vozes da biblioteca compartilhada (feitas por outros usuários) têm alguma regra própria de uso ou de retirada.

## Programas usados para preparar o material (não estão no repositório)

FBX2glTF (conversão dos avatares), ffmpeg (áudio), Pillow (imagens), Playwright (testes). Só as saídas ficam no repositório; nenhuma dessas licenças alcança o que produzimos com eles.

## Regra daqui para a frente (recado CS, item 3)

1. Para qualquer coisa que formos remodelar e tratar como nossa: só **domínio público (CC0)** ou licença que peça **apenas crédito** (CC BY, MIT, Apache 2.0, e OFL no caso de fonte usada sem alterar).
2. **Compartilha-igual** (CC BY-SA, GPL, ODbL e parecidas) só entra se não houver alternativa, e fica marcado neste arquivo, na seção de destaque.
3. Nada de licença **não comercial** e nada **sem licença clara**.
4. Todo item novo entra aqui e em `CREDITOS.md` no mesmo envio em que entra no repositório.

**Sons de batida (v60), todos CC0 (domínio público), do Freesound.org**, em `assets/sons/batida/`: 237375 (squareal), 592388 (magnuswaker), 151624 (qubodup), 73198 (snardin42), 321482 (dslrguide) e 669718 (vestibule-door). Página de cada um: `https://freesound.org/s/<número>/`. CC0 não exige crédito; fica aqui por agradecimento.

**Abertura, efeitos gravados (v61), todos CC0:** Free Firearm Sound Library, BigSoundBank e Freesound; a lista de cada arquivo está em `campo/som/fonte/FREESOUND.txt`, na branch `campo`. O jogo usa cópias em opus. Texturas do título: Concrete Floor 02 e Asphalt 02 (Poly Haven, CC0).

**Falas por jeito (v62):** textos escritos para o projeto (branch `campo`, `campo/dialogo`), gravados no ElevenLabs (modelo `eleven_v4`), na assinatura do Victor, com as mesmas vozes aprovadas. Nenhuma pessoa, clube ou marca real é citada. Arquivos em `assets/voz/jeito/`.

## Acréscimos da v66

| O quê | Licença | O que ela pede |
|---|---|---|
| `js/anima/` (Rocketbox) | MIT | manter o aviso e o texto da licença, que estão na pasta |
| `js/anima/` (CMU mocap) | uso livre com condição | não revender as capturas em si; citar a origem |
| `interiores/` e texturas dos carros | CC0 | nada; crédito dado por cortesia |
| `obra/dados/augusta*.json`, `casas-vias.json` e `js/rua/augusta-vias.json` (GeoSampa) | CC BY-SA | crédito, e o dado derivado sai na mesma licença |

## Acréscimos da v69

| O quê | Licença | O que ela pede |
|---|---|---|
| `personagem/` (ICT-FaceKit) | MIT | manter o texto da licença, que está na pasta |
| `marca/dinheiro/`: duas fotos alteradas | CC BY 2.0 | crédito ao autor e aviso de que foi alterada: está em `CREDITOS.md` |
| `som/`, `letreiros/chao/`, `interiores/`, Human Base Meshes, MakeHuman | CC0 | nada; crédito por respeito |
