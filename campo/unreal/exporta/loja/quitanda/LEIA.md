# Quitanda do Nélson (`o2:2`), a primeira loja de entrar

Metros, Y para cima, origem (570, 0, 20), a mesma de `obra`. **Normal em OpenGL** (na Unreal, ligue Flip Green Channel se o relevo vier invertido). Cor = **Vertex Color vezes Base Color**, como na `obra`. Foi montada no Blender só com estes arquivos: `foto-de-dentro.jpg`, `foto-da-rua.jpg`, `foto-da-prateleira.jpg`. **Não foi aberta na Unreal.**

| Arquivo | Objetos |
|---|---|
| `fachada.gltf` | `lote_004_aberto` (o prédio com o vão aberto), `porta_rua`, seis `vidro_*`, `placa_quitanda`, `porta_de_aco` |
| `comodo.gltf` | `salao`, `estoque`, `batente_fundos`, `janela_fundos`, `vidro_fundos`: tudo que não sai do lugar |
| `moveis_que_mexem.gltf` | `porta_fundos`, quatro `porta_geladeira_N`, `sacola` |
| `mercadoria.gltf` | 85 malhas `P_*`, todas no zero. **O lugar de cada uma está no `loja.json`** |
| `loja.json` | posições, portas, vidros, luzes, colisão, atendente, caixa, preços, horário |

## Montar
1. **Esconda `lote_004` de `obra/40_predios`.** O `lote_004_aberto` entra no lugar, no mesmo ponto.
2. Importe `fachada`, `comodo` e `moveis_que_mexem` com a posição de cada nó.
3. **Mercadoria:** para cada produto em `produtos`, ponha a `malha` em cada item de `unidades` (837 ao todo). Use instância. Quem pegar um produto tira aquela instância.
4. Em todo item do JSON, o bloco `unreal` já vem em centímetros e Z para cima (X, Z, Y). Confira uma peça, por exemplo `P_arroz_5kg`, antes de rodar as 837.

## Portas e vidros
- O pivô já é o zero do objeto. `portas`: gire em yaw até `yaw_aberta`. As portas da geladeira abrem para o corredor. A loja não tem gaveta.
- **`vidro_porta` tem o mesmo pivô de `porta_rua`:** prenda um no outro.
- **Vidros:** caixas fechadas de 8 mm, soltas do caixilho, com pó e dedo na textura. Quebrando `vidro_1` a `vidro_4`, sobra a mureta de 0,51 m para pular. Quebrando `vidro_porta`, passa-se pela porta fechada.
- **`porta_de_aco`:** das 22h às 7h fica abaixada. Pivô em cima: escala vertical de 0 a 1 para fechar; aberta, esconda.

## Luz e colisão
- `luzes`: seis RectLight. **Os lumens são chute meu, a partir da força do jogo:** ajuste pela foto. O tubo aceso é o material `M_q_luz_*`.
- `colisao`: 16 caixas (piso, teto, paredes, balcão, bancas, estante, geladeiras, estoque). Ligue-as e desligue a automática do `comodo`. A frente fica por conta das paredes de `lote_004_aberto`, dos vidros e das portas.
- `atendente` e `caixa` trazem posição e direção do olhar. O Nélson é da equipe Gente; aqui não vem corpo.

## Peso
299.568 triângulos com toda a mercadoria no lugar, 185.736 guardados. Nanite no `salao` e nas `P_*`; não ligue em vidro.

## Licença
Texturas `T_q_*`, `T_parede`: Poly Haven e ambientCG, CC0. Piso, azulejo, rótulos, placa e modelos: nossos. `lote_004_aberto` e as texturas dele: veja `obra/CREDITOS.md` e `obra/dados/LICENCA.md` (GeoSampa, CC BY-SA 4.0).
