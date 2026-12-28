# Fontes e checagens

Consulta em 28/12/2026. Nenhuma foto foi baixada para o repositório.

## Frota e vendas
- Frota por modelo no estado de São Paulo, Senatran, referência out/2026 (via Guia Carros): https://guiacarros.com.br/frota/estado/sao-paulo
- Emplacamentos de nov/2026, Fenabrave (via Terra Brasil Notícias): https://terrabrasilnoticias.com/2026/12/fiat-strada-lidera-carros-mais-vendidos-de-novembro/
- Detran-SP, 1,8 milhão de Gols circulando (2022): https://www.abcdoabc.com.br/abc/noticia/detran-sp-registra-frota-1-8-milhao-modelos-volkswagen-gol-estado-sp-157537
- Detran-SP, modelos com mais registros (2016): https://motorshow.com.br/confira-os-10-carros-mais-populares-de-sao-paulo/
- Li as notícias que repercutem os dados; não abri a planilha original da Senatran nem o boletim da Fenabrave.

## Bases de dados
- autoevolution, cópia de 23/10/2024: https://github.com/ilyasozkurt/automobile-models-and-specs
- Elétricos: https://github.com/open-ev-data/open-ev-data-dataset
- Tabela FIPE completa, CC0 (só para checar nomes): https://github.com/fipex-labs/dataset
- Lista de marcas do mundo (só nomes): https://github.com/filippofilip95/car-logos-dataset e https://github.com/serhatkildaci/global-car-models

## Checagem de nomes
Cada montadora e cada modelo foi comparado, palavra inteira, com os 11.530 pares marca e modelo da FIPE, os 7.207 modelos da autoevolution e duas listas de marcas. Também fiz uma busca na web com 10 dos 12 nomes de montadora (Fiasco e Tomada ficaram de fora) e nenhum apareceu como marca de carro. **Os modelos não tiveram busca na web um a um, só a comparação com as bases. Isso não é pesquisa no INPI**: antes de vender o jogo, alguém precisa fazer essa consulta.

| Nome | Iguais nas bases | Observação |
|---|---|---|
| Doppelgänger (montadora) | 0 |  |
| Fiasco (montadora) | 0 |  |
| Kaassouffle (montadora) | 0 |  |
| Vau (montadora) | 0 |  |
| Kazan (montadora) | 0 | Existe a fabricante russa de helicópteros Kazan; não é carro. Escolha do Victor. |
| Origami (montadora) | 0 |  |
| Myownnight (montadora) | 0 |  |
| Perrengue (montadora) | 0 |  |
| Méquetrèfe (montadora) | 0 |  |
| Tomada (montadora) | 0 |  |
| Überpreis (montadora) | 0 |  |
| Missô (montadora) | 0 |  |
| Tor Pátio | 0 |  |
| Tor Várzea | 0 |  |
| Tor Terrão | 0 |  |
| Tor Quintal | 0 |  |
| Um | 0 | Aprovado pelo Victor. |
| Páreo | 0 |  |
| Seixo | 0 |  |
| Pirita | 0 |  |
| Balada | 0 |  |
| Matinê | 0 |  |
| Raposão | 0 | Entrou em 28/12/2026 no lugar de Fuchs (marca real de lubrificante e de roda), por decisão do Victor. |
| Bijuteria | 0 |  |
| 421 | 0 | Entrou em 28/12/2026 no lugar de 420 (BMW 420i, quadriciclo Honda TRX 420), por decisão do Victor. |
| Mocassim | 0 |  |
| Fofoca | 0 |  |
| Trambolho | 0 |  |
| Taguatinga | 0 |  |
| Chaveco | 0 |  |
| Tarumã | 0 |  |
| Sílex | 0 |  |
| Diamantina | 0 |  |
| Pampeiro | 0 |  |
| Viração | 0 |  |
| Vice-Rei | 0 |  |
| Alísio | 0 |  |
| 171 | 1 | Só coincide com número de potência em versão de outro carro. |
| Vicinal | 0 |  |
| Mormaço | 0 |  |
| Chuvisco | 0 |  |
| Neblina | 0 |  |
| Largo | 0 |  |
| Boto | 0 |  |
| Jaçanã | 0 |  |
| Cidadão | 0 |  |
| Bússola | 0 |  |
| Lampião | 0 |  |
| Madrugada | 0 |  |
| Curió | 0 |  |
| Garrote | 0 |  |
| Acauã | 0 |  |
| Galocha | 0 |  |
| Garoa | 0 |  |
| Balaio | 0 |  |
| Maratona | 0 |  |
| Chalana | 0 |  |
| Carreto | 0 |  |
| Jaleco | 0 |  |
| Espigão | 0 |  |
| 48X | 0 |  |
| Carbonado | 0 |  |

Nomes que descartei: Lotação (versão da Volare), Giga (caminhão Isuzu), Interlagos (Willys), Jangada (Simca), Combo (Opel), Penta (motores Volvo). Nomes e versões revistos pelo Diretor de Marca em 28/12/2026 (`campo/marca/nomes.json`, onde está a conferência dele). **Spectra**, que o Victor pensou para o Vectra, é um Kia de verdade: precisa de outro nome.

## Dados que rejeitei
- Passat de 1973 na autoevolution (4.440 mm e entre-eixos de 2.550 mm): é medida da geração seguinte.
- Peso do Celta (1.350 kg) e largura e altura do Gol 2014 trocadas, na mesma base.
- Nivus com vão livre de 414 mm (é o volume do porta-malas) e largura de 1.557 mm (erro de digitação).
- Fichas do magodoscarros.com divergem das outras em quase todo carro; usei só para o peso do Opala.

## Por carro
- **Tor Pátio** (VW Gol G1): https://guiacarros.com.br/ficha-carro/volkswagen-gol-cl-16-1991 https://www.fichacompleta.com.br/en/carros/volkswagen/gol-cl-1-6-1991
- **Tor Várzea** (VW Gol G2 (bolinha)): https://www.icarros.com.br/volkswagen/gol/1997/ficha-tecnica/1731
- **Tor Terrão** (VW Gol G3): https://www.mobiauto.com.br/catalogo/carros/volkswagen/gol/2001/power-1-0-mi-16v https://www.icarros.com.br/volkswagen/gol/2001/ficha-tecnica/1742
- **Tor Quintal** (VW Gol G5): https://www.autoevolution.com/cars/volkswagen-gol-2008.html
- **Um** (Fiat Uno Mille): https://www.autoevolution.com/cars/fiat-uno-5-doors-1989.html
- **Páreo** (Fiat Palio (reestilização de 2004)): sem ficha encontrada, medidas estimadas
- **Seixo** (GM Corsa B (1994)): https://www.autoevolution.com/cars/opel-corsa-5-doors-1993.html
- **Pirita** (GM Celta (2007)): https://www.autoevolution.com/cars/chevrolet-celta-5-doors-2000.html
- **Balada** (Ford Fiesta (2003)): https://www.autoevolution.com/cars/ford-fiesta-5-doors-2002.html
- **Matinê** (Ford Ka (1997)): https://www.autoevolution.com/cars/ford-ka-1997.html
- **Raposão** (VW Fox (2004)): https://www.autoevolution.com/cars/volkswagen-fox-2005.html
- **Bijuteria** (Chevrolet Onix (2012)): https://www.autoevolution.com/cars/chevrolet-onix-2012.html
- **421** (Hyundai HB20 (2012)): https://guiacarros.com.br/ficha-carro/hyundai-hb20-comfort-style-10-2014 https://heycar.com.br/ficha-tecnica/ficha-tecnica-completa-do-hyundai-hb20-comfort-1-0-2014
- **Mocassim** (Renault Sandero (2007)): https://www.autoevolution.com/cars/dacia-sandero-2008.html
- **Fofoca** (VW Fusca 1500): https://www.autoevolution.com/cars/volkswagen-beetle-1945.html
- **Trambolho** (VW Kombi (T2 brasileira)): https://www.fichacompleta.com.br/en/carros/volkswagen/kombi-standard-1-6-1995 https://www.mobiauto.com.br/catalogo/carros/volkswagen/kombi/1995/standard-1-6
- **Taguatinga** (VW Brasília): https://www.icarros.com.br/volkswagen/brasilia/ficha-tecnica https://www.carrosnaweb.com.br/fichadetalhe.asp?codigo=13986 https://folhacar.com.br/ficha/volkswagen-brasilia-brasilia-1600-75-75-1
- **Chaveco** (GM Chevette (1987)): https://guiacarros.com.br/ficha-carro/chevrolet-chevette-sle-16-1990
- **Tarumã** (GM Monza (1985)): https://autowiki.com.br/carro/chevrolet/monza-sl-e-2-0-1989 https://www.carrosnaweb.com.br/fichadetalhe.asp?codigo=19512 https://www.fichacompleta.com.br/carros/chevrolet/monza-sl-e-1-8-1990
- **Sílex** (GM Kadett (1989)): https://www.autoevolution.com/cars/opel-kadett-3-doors-1984.html
- **Diamantina** (GM Opala Diplomata (1988)): https://pt.wikipedia.org/wiki/Chevrolet_Caravan https://magodoscarros.com/ficha-tecnica/opala-lslss-2541/1989 https://jkcarros.com.br/?p=10124
- **Pampeiro** (VW Passat TS (1979)): autoevolution, cópia de 2024: Passat 3 Doors 1973-1981
- **Viração** (VW Voyage quadrado (1991)): https://www.revistaauto.com.br/ficha-tecnica-volkswagen-voyage-gl-1-8-1991/ https://www.fichacompleta.com.br/en/carros/volkswagen/gol-gl-1-8-1991
- **Vice-Rei** (Ford Del Rey Ghia): https://guiacarros.com.br/ficha-carro/ford-del-rey-ghia-18-2-portas-1990 https://autowiki.com.br/carro/ford/del-rey-ghia-1-8-1990
- **Alísio** (VW Santana GLS (1987)): https://www.fichacompleta.com.br/carros/volkswagen/santana-gls-1-8-1987-alcool
- **171** (Fiat 147 (1979)): https://www.autoevolution.com/cars/fiat-127-1977.html
- **Vicinal** (Fiat Strada (2020)): https://carroscomcamanzi.com.br/wp-content/uploads/2020/06/5Ficha_tecnicaFiat_Strada_Volcano_Cab_Dupla.pdf https://www.icarros.com.br/catalogo/marcas/fiat/strada/1.3-cabine-dupla-volcano-2023-2023
- **Mormaço** (VW Polo (2018)): https://www.autoevolution.com/cars/volkswagen-polo-2017.html
- **Chuvisco** (VW Tera (2025)): https://autoentusiastas.com.br/2025/05/volkswagen-tera-e-apresentado-a-imprensa-automobilistica/ https://www.autossegredos.com.br/avaliacao/teste-vw-tera-1-0-tsi-2026-e-bom-mas-nivus-sense-e-melhor-opcao/ https://www.fichacompleta.com.br/carros/comparativo/tera-high-1-0-tsi-2026-vs-wr-v-exl-1-5-2026-vs-sonic-premier-1-0-2026-vs-creta-comfort-safety-1-0-2026
- **Neblina** (VW T-Cross): https://www.autoevolution.com/cars/volkswagen-t-cross-2018.html
- **Largo** (Fiat Argo (2017)): https://www.autoevolution.com/cars/fiat-argo-2017.html
- **Boto** (BYD Dolphin Mini (Seagull)): https://github.com/open-ev-data/open-ev-data-dataset/tree/main/src/byd/dolphin_mini
- **Jaçanã** (Toyota Corolla (2020)): https://www.autoevolution.com/cars/toyota-corolla-eu-2019.html
- **Cidadão** (Honda Civic (2017)): https://www.autoevolution.com/cars/honda-sedan-2016.html
- **Bússola** (Jeep Compass (2022)): https://www.autoevolution.com/cars/jeep-compass-2019.html
- **Lampião** (Jeep Renegade): https://www.autoevolution.com/cars/jeep-renegade-2014.html
- **Madrugada** (Hyundai Creta (2025)): https://www.fichacompleta.com.br/carros/comparativo/creta-platinum-1-0-2025-vs-t-cross-comfortline-1-0-tsi-2025
- **Curió** (Toyota Yaris Cross (Brasil)): https://www.mixvale.com.br/2025/07/04/novo-vw-tera-enfrenta-toyota-yaris-cross-disputa-acirrada-entre-suvs-compactos/ https://www.autoevolution.com/cars/toyota-yaris-cross-2020.html
- **Garrote** (Fiat Toro (2022)): https://www.webmotors.com.br/fiat/toro/2025 https://www.mobiauto.com.br/catalogo/carros/fiat/toro/2025/endurance-1-3-turbo-270
- **Acauã** (Toyota Hilux (2020)): https://www.autoevolution.com/cars/toyota-hilux-double-cab-2020.html
- **Galocha** (Renault Kwid): https://www.autoevolution.com/cars/renault-kwid-2015.html
- **Garoa** (VW Nivus): https://autoentusiastas.com.br/2025/05/volkswagen-tera-e-apresentado-a-imprensa-automobilistica/ https://www.autoevolution.com/cars/volkswagen-nivus-2020.html https://www.fichacompleta.com.br/carros/comparativo/nivus-comfortline-1-0-tsi-2025-vs-creta-comfort-plus-1-0-turbo-2025-vs-tracker-ltz-1-0-2025-flex-vs-t-cross-comfortline-1-0-tsi-2025
- **Balaio** (Fiat Fiorino (2014)): https://carrolens.com.br/veiculos/fiat-fiorino-2025-endurance-evo-1-4-flex-8v-2p https://guiacarros.com.br/ficha-carro/fiat-fiorino-furgao-endurance-14-2025 https://www.media.stellantis.com/uploads/br/attachment/3745/fichatecnica_novafiorino_-61aa1f457ed03.pdf
- **Maratona** (Mercedes Sprinter (furgão, 2019)): https://www.mobiauto.com.br/catalogo/carros/mercedes-benz/sprinter/2016/furgao-311-cdi-street-9m https://www.mobiauto.com.br/catalogo/carros/mercedes-benz/sprinter/2019/furgao-313-cdi-street-9m
- **Chalana** (VW Saveiro cabine simples (2020)): https://lista.mercadolivre.com.br/veiculos/carros-caminhonetes/catalogo/volkswagen/saveiro/2020/ https://www.webmotors.com.br/volkswagen/saveiro/2020 https://www.mobiauto.com.br/catalogo/carros/volkswagen/saveiro/2020/robust-1.6-msi-cd-flex https://www.fichacompleta.com.br/carros/volkswagen/saveiro-robust-1-6-16v-cs-2025
- **Carreto** (VW Delivery 9.170): https://vwcamionesybuses.com.pa/wp-content/uploads/2024/04/Delivery-9170-Espanhol-WEB.pdf https://www.olhonocarro.com.br/catalogo/resultado-ficha-tecnica/VOLKSWAGEN_9-170_2021_DELIVERY%202P%20(DIESEL)(E5)_dcc81adfa6801b/ https://torquezonemotogarage.com/caminhoes/ficha-tecnica-de-volkswagen-delivery-9-170-ano-2021/
- **Jaleco** (Renault Master escolar): sem ficha encontrada, medidas estimadas
- **Espigão** (Nissan Skyline GT-R R34): https://www.autoevolution.com/cars/nissan-skyline-gt-r-v-spec-r34-1999.html
- **48X** (BMW 330Ci E46): https://www.autoevolution.com/cars/bmw-3-series-coupe-e46-2003.html
- **Carbonado** (GM Opala SS cupê (1976 a 1980)): https://jkcarros.com.br/ficha-tecnica-carros-opala-comodoro-coupe-4100-ano-1979/ https://classicmoto.rs/news/chevrolet-opala-por-que-este-ja-foi-o-carro-mais-desejado-do-brasil-20250423.html https://jkcarros.com.br/?p=16834

## Ônibus, micro e moto (28/12/2026)
- **Lotado**, carroceria (comprimento, largura, altura, balanços, peso cheio): https://www.sjc.sp.gov.br/media/2zsfk4nm/fichatecnica_12-65-mts-padron-81-passag-3-ld.pdf
- **Lotado**, chassi (bitolas, potência, torque, altura do piso, 370 mm): https://www.mercedes-benz-bus.com/content/dam/mb/ng/en/models/o500-u1726/O500U1726.pdf
- **Lotação**, chassi: https://autobusesmercedesbenz.com.mx/wp-content/uploads/2026/03/LO-916-48-EURO-6.pdf (os 1.894 mm usados como bitola dianteira estão na folha sem legenda) e https://omecanico.com.br/mercedes-benz-lanca-chassi-lo-916r-dedicado-para-aplicacoes-rurais/
- **Street 160**: https://www.motoo.com.br/cg-titan-160-chega-a-linha-2026-trocando-o-laranja-pelo-cinza/ (medidas, pneus, peso), https://motonline.com.br/guia-de-motos/honda/cg-160-titan (motor), https://luna.ac/ficha-tecnica/honda/cg_160_fan_2016 (ângulo do garfo e trilha, do modelo 2016)
- Não achei: comprimento, largura e altura de um micro encarroçado para São Paulo; bitola traseira do micro. Estão como estimativa.
- Fotos olhadas (Wikimedia Commons, nada baixado): `Caio Millennium V.jpg`, `Estrela Azul - B55150`, `3 Views Honda Flex Titan CG 150`, `Fiat Strada 2020 Volcano in Montevideo (back).jpg`. Não achei foto de micro paulistano; o desenho dele é de memória de proporção.
