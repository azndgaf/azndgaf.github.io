# O mapa novo: ruas de verdade, em peças (Victor, 31/12, 01h09)
"esse mapa tá muito tosco, precisamos fazer as ruas mais reais, numa escala, considerando os bairros que eu tinha escolhido, com a facilidade de ir adicionando outros."
**O mapa de quadradinhos (`../mundo.py`) está aposentado** assim que o Victor aprovar este.

## Como funciona
- **Rua, curva e quarteirão em tamanho real, 1 para 1.** Nada é encolhido dentro do bairro.
- **O que encolhe é a distância entre os bairros,** a partir da Paulista: até 2,1 km é real; depois, quase metade; depois de 6 km, um quarto. Paulista, Augusta e a borda dos vizinhos ficam contínuas.
- **Costura:** onde dois bairros se encontram nasce uma avenida, e as ruas dos dois lados terminam nela. Entre Santana e o centro a costura é o rio de cima; entre Morumbi, Paraisópolis, Capão e o resto, o outro rio, com as marginais.
- **Bairro novo é uma linha em `BAIRROS`, no `mapa.py`:** nome, longitude, latitude e quanto de terra ele puxa. Os vizinhos abrem espaço sozinhos.
- **Tamanho:** 83 km² de cidade, mais serras, represa e Baixada. O mapa antigo tinha 60 ao todo.

## Falta
1. **Diadema e Baixada:** são outras cidades e não estão nestes dados. Diadema entra no vão entre Ibirapuera e a represa.
2. **Fonte antes de publicar.** As ruas vieram de um arquivo de pesquisa da USP que não diz a licença nem a origem do traçado. Serviu para provar a ideia. **Os dados e as imagens não entram neste repositório** até serem trocados por OpenStreetMap (ODbL) ou GeoSampa (CC BY-SA), baixados direto. O script é o mesmo.
3. Mão, faixas, viadutos em dois andares, ladeira de verdade, estrada da serra, trem e metrô.
4. As praças verdes são quarteirões grandes sem rua por dentro: conferir uma a uma.

## A ilha em 3D, cinza e vazia (31/12, 01h50)
`ilha-3d/`: `relevo.py` (alturas), `lugares.py`, `app.js` (página). Sem prédio, para sentir tamanho e ladeira.
- **Altura:** uns 70 pontos de altitude conhecida da cidade, de memória, mais a **inclinação de cada rua** que veio nos dados. As esquinas são resolvidas juntas; diferença de uns 1,2 ponto na inclinação. Trocar pelo terreno oficial do GeoSampa.
- **Nível do mar a 711 m:** a Paulista fica a uns 100 m do mar do jogo, os rios quase no zero, a represa a 26.
- **Tirar ruas repetidas foi testado e não compensa** (`poda.py`): corta 345 de 1.350 km, deixa rua sem saída e apaga as curvas do Sumaré. **O Victor gostou do tamanho.** Melhor ter três níveis de capricho por rua do que menos rua.
- **Falta:** viaduto em dois andares, ponte de verdade (hoje é aterro), ruas da Baixada e de Diadema.

## Versão 3 (31/12, 02h10): tudo medido
- **Altitude:** GeoSampa, camada `ponto_cotado` (437 mil pontos medidos no chão), grade de 110 m por bairro. CC BY-SA 4.0. Bate com a inclinação de cada rua: o ajuste médio foi de 1,2 m. Paulista 819 m, beira do Pinheiros 718.
- **Diadema:** ruas do OpenStreetMap; altitude do Copernicus de 90 m, pelo Open-Meteo, com erro de alguns metros por causa dos prédios.
- **Baixada:** ruas de Santos, OpenStreetMap, com a orla no desenho de verdade. Plana, com morro a oeste.
- **Viadutos:** 142 do OpenStreetMap, em dois andares, 22 km. Altura calculada por nós (5,7 m livres embaixo). A rua de baixo afunda quando precisa. 15 pontes sobre os rios são nossas.
- **Origem das ruas da capital:** conferi com o OpenStreetMap oficial do centro. Um terço dos pontos é idêntico na casa dos centímetros, então vieram dele. **ODbL, com crédito.** Baixar de novo direto da fonte antes de vender: `overpass.private.coffee` aceita uso comercial.
- **Falta:** túneis (hoje a rua passa por cima), alças e trevos conferidos um a um, mão das ruas, trem e metrô, parques, prédio.
Créditos: © colaboradores do OpenStreetMap; GeoSampa, Prefeitura de São Paulo; Copernicus, via Open-Meteo.
