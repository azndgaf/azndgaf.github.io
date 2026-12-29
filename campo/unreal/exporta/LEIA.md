# Esquina para a Unreal: o que tem e como importar

Tudo em metros, Y para cima, glTF sem compressão. A Unreal converte para centímetros e Z para cima ao importar. `obra/como-deve-ficar.jpg` é a prova feita no Blender. A ordem 1 já rodou na Unreal, com escala e posição certas.

## `obra/`: primeira quadra da Rua Augusta, a partir da esquina com a Paulista
| Arquivo | O que é |
|---|---|
| `40_predios.gltf` | prédios da esquina, um objeto por prédio, detalhe máximo. Loja sem interior de verdade vem com a porta de aço abaixada |
| `40_chao.gltf` | pista, guia e calçada |
| `40_rua.gltf` | poste, fio, lixeira, banca, árvore, placa |
| `40_fundos.gltf`, `31_fundos.gltf` | prédios de trás, só caixas |
| `40_pintura.gltf` | faixas brancas da pista, 6 mm acima do asfalto |
| `41_*.gltf` | o quarteirão seguinte |
| `luzes.json` | `postes`: 13 lâmpadas (x, y, z). `vitrines`: 56 luzes de loja (x, y, z, largura). Metros, na origem dos glTF |
| `dados/` | faixas, lojas e volumes de colisão, **nas coordenadas do jogo** |

- **Origem dos glTF:** (570, 0, 20) no jogo. Para usar algo de `dados/`, subtraia isso de x, y e z.
- **Importe o `.gltf`**; o `.bin` e as imagens têm de estar na mesma pasta. São 609 mil triângulos ao todo, 421 mil na esquina.
- **A cor da parede está na cor de vértice**, multiplicada pela textura. Se tudo entrar cinza, ligue Vertex Color vezes Base Color no material.
- **Malha:** Nanite nos prédios e no chão. Não ligue em `M_recorte_*` (folha e pixo) nem em `M_vidro_livre`.

**O que não veio, porque no jogo é desenhado por código:** faixa de pedestre, remendo e poça no asfalto; desenho do piso da calçada; profundidade do interior atrás do vidro: aqui a sala é uma foto na vidraça (`M_sala_NN_acesa` e `_apagada`). O trecho da Avenida Paulista na frente da esquina também não está aqui.

## `carros/`: cinco carros
`tor-quintal` (o de dirigir), `chaveco`, `cidadao`, `grisalho` e `48x`. `-l0` é o completo, com porta, capô, roda, volante e banco separados; `-l1` é o mais leve, para os parados. O `.json` de cada um traz pivô das peças, raio das rodas e medidas. A cor da lataria é o material `pintura`.

## Licença
Carros: modelados por nós. Rua: veja `obra/CREDITOS.md` e `obra/dados/LICENCA.md`; o que deriva da GeoSampa é CC BY-SA 4.0 e fica separado, com crédito.

## Ordem sugerida, na RTX 2060 de 6 GB
1. Importar `40_*` e pôr a rua de pé com sol das 16h. 2. Colisão complexa no chão, simples nos prédios. 3. Um carro parado. 4. Noite de chuva. 5. Dirigir. **Medir a cada passo** e comparar com `campo/unreal/TESTE.md`.
Lumen em qualidade média, texturas em 2K, sombra virtual no médio, DLSS em Qualidade.
