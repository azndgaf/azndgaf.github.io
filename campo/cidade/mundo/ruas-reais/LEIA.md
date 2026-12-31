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
`ilha-3d/`: `relevo4.py` (alturas), `lugares.py`, `app.js` (página). Sem prédio, para sentir tamanho e ladeira.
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

## Versão 4 (31/12, 02h27): as ruas revisadas
Pedido do Victor às 02h11: "tem rua entrando em rio, tem que conectar melhor as ruas, ver os becos sem saída só onde realmente é, quero as ruas perfeitas prontas pra receber as ambientações."
- **Conta final:** nenhuma rua dentro de rio, represa ou mar. Tudo ligado numa rede só: 25.482 trechos, 1.787 km.
- **Becos sem saída:** capital de 1.508 para 472, e 469 deles existem de verdade. Baixada de 449 para 137, 132 de verdade. Os 8 que sobraram ganharam retorno.
- **Avenidas:** 749 trechos que faltavam foram completados, 359 pedaços soltos viraram rua comum. Marginal contínua dos dois lados dos rios, avenida de contorno na borda da ilha.
- **Dois andares:** 14 pontes de rio, 234 viadutos, 107 passagens por baixo, 5 túneis (2,6 km). 26 túneis curtos viraram rua por enquanto: o relevo tem 8 m de malha e o tubo furava o chão.
- **O carro fica dentro do túnel e do viaduto:** parede e mureta seguram.
- **Ordem para gerar:** `mapa.py`, `terra.py`, `rede.py`, `rede2.py`, `rede3.py`, `relevo4.py`, `publica.sh`. Conferir em 2D com `olha.py`.
- **Falta:** mão das ruas, trevos conferidos um a um, trem e metrô, praças e parques, os túneis curtos, prédio.

## Versão 5 (31/12, 03h00): árvore, parque, metrô, mão e ponte medida
- **Árvores:** 90,9 mil. 73,6 mil nas calçadas, com densidade por bairro (**estimada por nós**, trocar pelo inventário do GeoSampa) e uma espécie preferida por rua; 17,3 mil nos parques. A mata da serra nasce em volta de quem olha. Malhas de `unreal/prontos/arvores` e o jerivá da `mata-1`, em três pesos: inteira até 34 m, leve até 125 m, foto por ângulo daí em diante.
- **Peso medido** no navegador do Victor: 152 quadros por segundo com nitidez cheia, voando sobre a serra. Dirigindo, falta medir com nitidez cheia.
- **Parques:** 12, com o contorno oficial (Gestão Urbana SP, repositório `nucleo-digital/sp-mapas`). O lago do Ibirapuera segue o córrego de verdade, mas **a forma é aproximada**.
- **Metrô e trem:** linhas 1, 2, 3, 4 e 5 e a 9 na beira do Pinheiros, 50 estações, pelo GTFS da SPTrans. Trecho elevado tem via, plataforma e trem andando; o subterrâneo só tem a entrada na calçada. A linha 9 está elevada no jogo (na vida real é no chão) para não bater nas pontes.
- **Mão:** 402 km de mão única. Em 261 km é a de verdade (OpenStreetMap, recorte central). Pista dupla e marginal seguem a regra da direita. O resto está de mão dupla até termos o dado. Dá para chegar em todo lugar respeitando a mão.
- **Régua dos trevos (`regua.py`):** 63 defeitos viraram 15: 4 cabeceiras com degrau, 5 passagens baixas, 3 viadutos encostados em outro, 3 ladeiras fortes. Endereços em `regua.json`.
- **Túneis curtos:** testado virar passagem por baixo, ficou ponte solta no ar, recusado. Continuam rua comum até o chão ter malha mais fina que 8 m; na Unreal isso se resolve.
- **Ordem:** `mapa, terra, rede, rede2, rede3, rede5, relevo4, rede4, regua, mao, parques, trilhos, verde, arvores_malha`, `publica.sh`.
- **Falta:** o mapa aberto da cidade toda baixado da fonte (mão, praças, prédios), estações por baixo, os 15 defeitos.
