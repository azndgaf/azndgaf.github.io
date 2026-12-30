# Residencial Palm Lame, a fileira da casa dele, trecho 1: casas 15, 16 e 17
11,1 m de frente, da parede até a rua de dentro, à direita do sobrado 14 (lotes 78, 79 e 80 de `palmeiral/planta/conjunto.json`, contando do zero). Metros, Y para cima, **mesma origem de `prontos/palmeiral-frente`**: a 15 começa em x 3,625. Normal em **OpenGL** (ligue Flip Green Channel). `_orm`: R oclusão, G rugosidade, B metal. Fotos do Blender, só com arquivo exportado. **Não abri na Unreal.**

| Casa | Quem mora | O que conta |
|---|---|---|
| **15** | pedreiro, faz a casa de todo mundo menos a dele | três amostras de tinta que a mulher não escolheu; "não é aqui a obra" no madeirite; carrinho, saco e areia no lugar do jardim; corrente no lugar do portão |
| **16** | Nair, manicure (lote com **edícula**: o fundo ainda não foi feito) | azulejo até a laje, caquinho no chão, placa "bate palma que eu ouço", toalhinha do salão com mancha de esmalte, cadeira de fio, porta aberta |
| **17** | motoboy | moto de capa, capacete em cima da caixa de entrega, portão com amasso de bola, rede e churrasqueira de tambor na varanda |

## Como entra
- **Somem da `palmeiral-frente`:** `vizinho_direita`, `vizinhanca`, `chao`. O `chao_14`, que vem aqui em `chao.gltf`, entra no lugar: é o mesmo chão, seco e cortado no limite do lote.
- **Base Color vezes Vertex Color** em todos os `M_pf_*`, **menos** `M_pf_felpa_*`, `M_pf_rede` e, na `palmeiral-frente`, `M_pf_camiseta`, `M_pf_calca` e `M_pf_meia`: neles o vermelho do vértice é o quanto está preso (`TECIDO.md`). Multiplicar deixa a toalha preta.
- **Tudo vem seco.** Molhado pelo material, como manda a `LUZ-24H.md`. A parede do 14 ainda é a molhada da entrega anterior.
- **Azulejo (`M_pf_azul`):** esmalte com rugosidade de 0,04 a 0,2 e inclinação própria por peça; é o que quebra o reflexo. Precisa de reflexo de verdade (Lumen) para aparecer: **PC, confira se chega ao jogo**. Rejunte (`M_pf_rejunte`) é malha, 1,6 mm atrás.
- **Folha (`M_pf_folhaj`):** duas faces de malha, 0,6 mm entre elas. Ligue *Two Sided Foliage*, para a luz passar.
- `encaixe.json`: luzes, tecidos (6 toalhas e a rede) e três esconderijos.
- `panos.gltf` e `vidros.gltf` sem Nanite; o resto pode.

**Falta:** colisão simples; as costas das casas e a edícula da 16; o lado direito da 17, que fica aberto até o trecho seguinte. Quarto atrás do vidro é só cortina e fundo.

Tudo modelado e pintado por nós; letras OFL; base do concreto CC0, de `exporta/materiais`. Refazer: `campo/obra/palmeiral/fileira/` (`kit.py` são as peças trocáveis).
