# Começar a expandir a cidade

Pedido do Victor (27/12, 16:42): "começar a expandir a cidade". Hoje o jogo vai de x -345 a +345 (690 m). A Paulista inteira vai de x -1760 a +950.

## Ordem
1. **Esqueleto em blocos**: o trecho atual vira blocos de 230 m carregados e soltos conforme o jogador anda (dados, geometria, colisão e trânsito por bloco). Critério: atravessar a divisa de carro a 80 km/h sem travada acima de 50 ms e sem buraco no chão.
2. **+345 a +950, até a Consolação**: transversais em +400 (Padre João Manuel), +575 (Augusta), +700 (Haddock Lobo), +820 (Bela Cintra), +950 (Consolação). Levantamento de rua feito até +790.
3. **-345 a -1120, até a Brigadeiro**: transversais em -520 (Campinas) e -1120 (Brigadeiro). De -640 a -300 o levantamento é fraco.
4. **-1120 a -1760, até o Paraíso**: sem levantamento de rua ainda.
5. **Rua Augusta**, sentido centro, 1,5 km descendo 40 m (média de 2,7%, 1,5 grau) e sentido Jardins (5,6% nos primeiros 500 m). É a primeira rua com ladeira: exige chão com altura de verdade em pista, calçada, prédios, física e gente (`relevo-paulista.json`; relevo final do GeoSampa).

## Fontes
Contorno e andares: OpenStreetMap (ODbL, já creditado), baixado nos Actions para o trecho todo; o `osm.js` atual só tem 400 m para cada lado. Lojas: `comercios-paulista.json` (470 pontos). Fachadas: `paulista.json`, onde houver; onde não houver, prédio montado pelo contorno e altura reais, marcado `provisorio: true` até eu levantar a rua.

## Regra
Nenhum bloco entra com prédio liso sem textura: bloco provisório usa os mesmos materiais dos atuais.
