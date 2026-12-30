# Créditos da pasta campo/cidade

| O quê | Fonte | Licença | Observação |
|---|---|---|---|
| Lotes, prédios, calçadas, curvas de nível, pontos cotados, postes, árvores, lixeiras, pontos de ônibus, eixos de rua | **GeoSampa**, Prefeitura de São Paulo (WMS e WFS públicos), consulta em 28/12/2026 | **[CC BY-SA 4.0](https://prefeitura.sp.gov.br/web/licenciamento/w/licen%C3%A7a-para-uso-de-dados-do-geosampa)** | crédito e **mesma licença** no que derivar dos dados |
| Faixas e mão nos primeiros 170 m, uma perfumaria | © colaboradores do **OpenStreetMap** | ODbL 1.0 | já usado na `main` |
| `texturas/cor.webp` e `relevo.webp` | Poly Haven (Painted Plaster Wall, Concrete Wall 008, Square Tiles 02, Granite Tile, Corrugated Iron, Concrete Pavement, Asphalt 02, Concrete Floor 02, Bark Brown 02, Leafy Grass, Cobblestone Floor 08) e ambientCG (Corrugated Steel 005) | CC0 1.0 | as mesmas de `paulista/assets`; juntadas e com a cor média retirada |
| `texturas/letreiros.webp` | desenho nosso; nomes e grupos de pixo inventados. Letras: Anton, Archivo Black, Lora, Poppins (OFL) e DejaVu | nosso | |
| `terceiros/`: Three.js r160 e Sky.js | mrdoob e colaboradores | MIT | cópia sem alteração |

**GeoSampa liberado pelo Victor em 28/12/2026**, com crédito e mesma licença. Os dados e a malha derivada estão em `dados/` e `gerador/entrada/`, cada pasta com o seu `LICENCA.md`. O código não deriva dos dados.
Nada do Google foi consultado nesta etapa.

## Calçada e gente (28/12)
Fotos do Wikimedia Commons **só olhadas e medidas**; nenhuma imagem está no repositório nem no jogo. Autor, licença e endereço de cada uma estão em `dados/calcada-inventario.json`, campo `fontes`: Paulo Humberto, FrancisW (CC BY-SA 3.0), Vitor Leite (CC BY-SA 3.0), Jcornelius, ProtoplasmaKid, Liquidlovesz (CC BY-SA 4.0), Wilfredo Rodríguez (CC0).
Lei, manual e contagem: decretos municipais 59.671/2020 e 22.709/1986, Manual Técnico de Arborização Urbana, CET (Boletim Técnico 48), Prefeitura (projeto Jardim MASP, 2026), LabMob/UFRJ e ITDP (2019). Usamos números e regras, não texto.
Nada daqui vem do GeoSampa nem do Google. `miudeza-masp.json` se apoia nas ruas do `masp.json` (OpenStreetMap, ODbL); `miudeza-quadra1.json`, nas do `quadra1.json` (GeoSampa, CC BY-SA 4.0).

`masp-por-hora.json`: horários do MASP (bilheteria oficial), Ruas Abertas e portaria de artistas (Prefeitura), contagens da Ciclocidade (2015 e 2019) e do LabMob/ITDP (2019). Só números e regras; endereços dentro do arquivo.

## Trecho do MASP (28/12)
Dados: GeoSampa / Prefeitura de São Paulo (iluminação, papeleira, ponto, árvore viária), CC BY-SA 4.0. © colaboradores do OpenStreetMap (bancas, faixas de pedestre, portões, base e estátuas), ODbL 1.0. Regra de semáforo e rampa: CET, Boletim Técnico 48. Espécies e altura máxima da mata: Prefeitura (página e Plano Diretor do Parque Trianon, Manual Técnico de Arborização Urbana, notícia do plantio de 2008).
Fotos do Wikimedia Commons **só olhadas e medidas**, nenhuma guardada: Bus at Av. Paulista 02 (connectionconsulting, CC BY 2.0), Avenida Paulista 32 (Wilfredor, CC0), Ciclovia da Av. Paulista 01 (Marcelo Camargo/ABr, CC BY 3.0 br), Avenida Paulista 2016 01 e 02 (Mike Peel, CC BY-SA 4.0), Parque Trianon em Julho de 2025 (Boaventuravinicius, CC BY 4.0), Vista aérea 03 (ProtoplasmaKid, CC BY-SA 4.0), Entrada Parque Trianon (LuanCampSouza93, CC0).

## Fiscalização e noite (28/12)
Mais fotos do Wikimedia Commons, **só olhadas e medidas**, nenhuma guardada: MASP 2009 (Rodrigo Soldon, CC BY 2.0), Vão Livre do MASP 02 e 03 (andre savastano, CC BY-SA 2.0), MASP-Noite (Kaio Guedes, CC BY-SA 4.0), Avenida Paulista 33 (Wilfredo Rodríguez, CC BY-SA 4.0), Rua Augusta 2015 e 2017 e banca 2016 (Wilfredo Rodríguez, CC0), Augusta esq. Luís Coelho (FrancisW, CC BY-SA 3.0), Rua Augusta 2017 (Guilherme B Alves, CC BY-SA 4.0).
Iluminação da avenida: Prefeitura de São Paulo (2011 e 2024) e Metrópoles (2024). Céu: Volpe e Gregorio-Hetem, RevMexAA(SC) 60. Só números.

## Fiscalização, rodada 2 (28/12)
Fotos do Wikimedia Commons **só olhadas e medidas**: Esquina Avenida Paulista e Rua Augusta 2 e 3 (CC0), Panadería en Butantã, Bakery display e Ilhamar bakery (Wilfredo Rodríguez, CC0), Stk 001449 (Zé Carlos Barretta, CC BY 2.0), Living room Edifício Zaher (Wilfredo Rodríguez, CC0). Números: CET (Boletim Técnico 48) e Senatran via Portal do Trânsito (2026).

## Paradas e roupa (28/12)
`masp-paradas.json`: posições sobre GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0) e © colaboradores do OpenStreetMap (ODbL). Tamanho dos grupos: estimativa nossa.
`roupa-por-clima.json`: temperatura normal 1991-2020 da estação do IAG/USP, publicada pela Prefeitura (SMUL/Geoinfo). A contagem usou as mesmas fotos livres já listadas acima, só olhadas; nenhuma está aqui.

## Viaturas e táxi (28/12)
Fotos do Wikimedia Commons **só olhadas e medidas**, nenhuma guardada: ENTREGA DAS VIATURAS 100% ELÉTRICAS (53108833596) e Viaturas PMESP (Governo do Estado de São Paulo, CC BY 2.0), Viatura Polícia Militar Rodoviária (Lmportella, CC BY-SA 4.0), GCM - Viatura em frente ao SmartSampa (Paulo Pinto/Agência Brasil, CC BY 3.0). Só olhadas: fotos da Prefeitura de São Paulo na notícia de 20/01/2026.
Medidas do táxi: Manual de Identidade Visual da Modalidade Táxi (Portaria SMT 130/2011) e Comunicado SMT 1/2012, Prefeitura de São Paulo. Barra de luz: edital do pregão 31/2020, Ministério da Justiça.

`augusta-1-2.json`, `augusta-1-2-vias.json` e `casas-entrar.json`: terreno, volume, chão, árvore e poste do GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0). Lojas, portas, janelas, plantas e moradores são nossos.

`chao-*.json`, `chao-*.png`, `planta-chao.jpg` e `vida-por-hora.json`: posições sobre GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0) e © colaboradores do OpenStreetMap (ODbL). Piso de cada lote, horário e quantidade: criação e estimativa nossas; as regras com fonte estão em `fontes` do `vida-por-hora.json`.

**Ladrilho paulista:** o desenho com o mapa do estado tem autora, Mirthes Bernardes (concurso de 1966), e registro (Jornal da USP, https://jornal.usp.br/?p=961723). Não copiar: aqui o tipo se chama `ladrilho_paulista` e pede desenho geométrico nosso, preto e branco.

`augusta-1-2-3.json` e `augusta-1-2-3-vias.json`: frente, contorno, altura, ladeira, árvore e poste do GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0). Loja, cor e acabamento são nossos.

`augusta-1-a-4*.json`, `parkour-lugares.json` e `planta-parkour.png`: frente, contorno, altura, ladeira, árvore e poste do GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0). Loja, cor, acabamento, peça e caminho de parkour são nossos.

`paulista-pamplona*.json`: divisa, número, calçada, árvore, poste e ponto do GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0); contorno e altura dos prédios, © colaboradores do OpenStreetMap (ODbL 1.0). Fachada, janela, topo e loja são nossos. `gerador/entrada/edp.jpg`, `lotp.jpg` e `viap.jpg`: folhas do GeoSampa, CC BY-SA 4.0.

`base-paulista.json` e `unreal/prontos/base/`: guia, calçada, árvore, poste e cota do GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0); contorno e altura dos prédios, © colaboradores do OpenStreetMap (ODbL 1.0). Fachada, loja e cor são nossas.

## Residencial Palm Lame
Lugar inventado: relevo, casa, loja e textura (`prontos/base/conjunto-comum`) feitos por nós, sem mapa de terceiros. Letras das placas de `campo/marca/letras` (OFL).
