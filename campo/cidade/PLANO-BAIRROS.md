# Ordem dos próximos trechos

## Pedido do Victor, 31/12 18h02: mapear as ruas todas
"Talvez precise mapear depois as ruas tudo, entender onde é o que e ir botando no mapa."
- O que falta: `interiores/bairros/que-predio-vai-onde.md` é **estimativa por bairro**, nada foi contado em rua. Falta a lista **rua por rua**: o que tem em cada quadra (comércio, casa, prédio, praça, ponto de ônibus) e em que altura.
- Como: um bairro por vez, começando pelos que ele aprovar o logo (Augusta, Liberdade). Dado livre primeiro (GeoSampa, OSM, com crédito). Rua e lugar público com nome real, loja com marca nossa. Street View só para olhar.
- Sai em planilha que a Unreal lê: rua, trecho, lado, tipo, família de fachada, marca nossa.
- **Depois dos logos**, a não ser que ele mude a ordem.

Régua: a Augusta tem 690 m, 83 lotes de frente e 20,5 MB nos quatro níveis, ou seja, **12 lotes e 3 MB a cada 100 m** (o jogador baixa só as células por perto). Comprimentos da Augusta são medidos; os demais são estimados e serão trocados pela medida do GeoSampa quando o trecho começar.

| Ordem | Trecho | Comprimento | Lotes | Peso | Por quê |
|---|---|---|---|---|---|
| 1 | Augusta, da Costa à Dona Antônia de Queirós | 320 m (medido) | 45 | 10 MB | **dados prontos**; falta criar as fachadas |
| 2 | Augusta, da Dona Antônia à Marquês de Paranaguá | 330 m (medido no eixo) | 40 | 10 MB | fecha o lado do centro |
| 3 | Augusta, da Paulista à Alameda Franca | 540 m (medido) | 63 (medido) | 16 MB | **dados prontos**; falta criar as fachadas |
| 3b | Augusta, da Alameda Franca à Estados Unidos | 755 m (medido) | 90 | 23 MB | fecha a Augusta inteira |
| 4 | Travessas entre Augusta, Haddock Lobo e Frei Caneca | 2,5 km | 300 | 75 MB | dá a volta no quarteirão sem parede invisível |
| 5 | Consolação, da Paulista à Praça Roosevelt | 1,7 km | 150 | 50 MB | paralela à Augusta: primeiro anel completo |
| 6 | Brigadeiro, da Paulista ao centro | 2 km | 220 | 60 MB | outra ladeira forte, viadutos |
| 7 | Jardins, até a Estados Unidos | 9 km | 1.000 | 270 MB | quadra regular, muita árvore |
| 8 | Bela Vista e Bixiga | 10 km | 1.300 | 300 MB | sobrado e escadaria |
| 9 | República e Centro Velho | 12 km | 1.300 | 360 MB | prédios altos e colados, calçadão |

A partir da ordem 7 vale reaproveitar peças (janela, porta, ar-condicionado) entre prédios em vez de gravar cada uma, ou o peso cresce demais. **Regra de avanço:** um trecho só começa depois de o anterior ter sido olhado de perto no voo e aprovado.

## Feito em 28/12
- Augusta, quadras 2 a 4 (Luís Coelho à Fernando de Albuquerque): `dados/quadra2.json` a `quadra4.json`.
- Vila Mariana, Rua Professor Frontino Guimarães, primeira rua de casas: `dados/rua-frontino-guimaraes.json`. O mesmo script (`gerador/rua_casas.py`) serve para outra rua trocando o eixo, as folhas e a tabela.
- Augusta, quadras 5 a 7 (Fernando de Albuquerque à Dona Antônia de Queirós): `dados/quadra5.json` a `quadra7.json`. Com isso a Augusta está em dado da Paulista até lá.
