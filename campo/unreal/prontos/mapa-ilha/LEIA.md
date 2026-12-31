# A ilha inteira, pronta para a Unreal (Direção, 31/12, 03h15)
Victor: **"a gente deve mandar fazer tudo pela Unreal, pra hospedar local."** O navegador fica de rascunho; o mapa passa a morar no projeto. Tudo em **centímetros, X leste, Y sul, Z para cima**, origem no centro da Paulista, mar em Z 0. **Nada disto foi aberto na Unreal.**

| Arquivo | O que tem |
|---|---|
| `altura-8m.png` | 1948 x 2805 pontos, 16 bits, um a cada 8 m. `Z = z_min + valor / 65535 x (z_max - z_min)`, números em `mapa.json` |
| `ruas.json.gz` | 25.493 trechos: `c` classe, `t` 0 chão, 1 ponte, 2 túnel, 3 ponte de rio, `m` mão (1 no sentido dos pontos, -1 contra, 0 dupla), `l` largura do asfalto em metros, `b` bairro, `p` pontos |
| `faixas.json.gz` | `linhas`: `k` 0 branca 2x4 m, 1 branca 3x6, 2 borda, 3 amarela dupla, 4 amarela 2x4, 5 amarela contínua. `desenhos`: [tipo, x, y, giro, largura, comprimento], 10 faixa de pedestre, 11 retenção, 12 reto, 13 reto e direita, 14 reto e esquerda, 15 direita, 16 esquerda, 17 PARE |
| `viadutos`, `tuneis`, `trilhos`, `parques` `.json.gz` | chapa com altura, tubo com cobertura, linha e estação, contorno e lago |
| `arvores.bin.gz` | 90.919 vezes: x, y, z (int32), espécie e giro (uint8). Ordem das espécies em `mapa.json`. Malha: `../arvores`; jerivá em `../base/mata-1` |

## Ordem de montar (um passo por vez, cada um abre e anda)
1. **Só o chão**, em Landscape com World Partition, cinza. O PNG não tem o tamanho que o Landscape pede: reamostre no Python para o tamanho válido mais perto e ajuste a escala. Ande de carro da Paulista ao Grajaú. Meça.
2. **Ruas** por malha gerada em pedaços de 256 m (asfalto, guia de 15 cm, calçada), colada no chão. **Não** use 25 mil splines vivas.
3. Pontes, túneis e **faixas** como malha fina no mesmo pedaço.
4. **Árvores** por instância, com os três pesos. Meça antes de ligar todas.
5. Trilho. Depois, o prédio, bairro por bairro.

**Trava:** 60 quadros e 5 GB, sem perder beleza. Passou, pare e conte.
**Créditos obrigatórios no jogo:** © colaboradores do OpenStreetMap (ODbL); GeoSampa, Prefeitura de São Paulo (CC BY-SA 4.0); Copernicus, via Open-Meteo; SPTrans (GTFS). Estes arquivos seguem ODbL e CC BY-SA.
Gerador: `cidade/mundo/ruas-reais/ilha-3d/exporta_unreal.py`.

## Prédios (31/12, 04h50): a cidade inteira
`predios.json.gz`: 148.530 lotes, os 18 bairros e a Baixada, já na rua, sem invadir calçada, parque nem o vizinho. Cada um: `x, y, z, desce, giro, largura, fundo, altura, familia, semente`. **Família é o nome da tabela do Designer** (`interiores/bairros/que-predio-vai-onde.json`), então a troca da caixa pela peça do kit é direta: largura em múltiplos de 0,90, andar de 2,80 (vidro 3,90, centro 3,20, brise 3,00). `desce` é o quanto o pé tem de descer na ladeira.
**Na Unreal:** caixa simples por instância (HISM) longe; kit só a menos de uns 150 m. Mistura e altura são estimativa, não medida. Bairro novo: `predios.py bairro1,bairro2`.
