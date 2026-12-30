# Jaqueta de couro dele
**Quem usa:** couro de brechó, comprado de alguém que cansou dela. Preto que virou marrom onde a mão pega. Rasgou no antebraço direito e ele mesmo costurou, com linha de sapato. Forro de matelassê vinho.

**Fotos:** `prova.jpg` (ao lado do pano da Obra) e `prova-detalhes.jpg`. São do Blender, com a **malha de jogo**, sem manequim. **Não é captura da Unreal.**

## Arquivos
| Arquivo | O que é |
|---|---|
| `jaqueta_jogo.glb` | 19 mil triângulos: couro 10,8, forro 3,7, zíper e puxadores 4,1 |
| `jaqueta_alta.glb` | 68 mil, a malha da simulação; para Nanite ou cena de perto |
| `jaqueta_cor`, `_orm`, `_normal` | 4096. `_normal` é da malha de jogo; `_normal_alta`, da alta |
| `jaqueta_mascara` | vermelho = gasto, verde = poeira no vinco, azul = onde a chuva pega primeiro |
| `couro_poro_normal`, `_claro` | quadro de **6 cm** que repete, para a trama de perto |
| `forro_cor`, `forro_normal` | quadro de 12 cm que repete |

## Ligar na Unreal
- Metros, Y alto, origem **no chão, entre os pés**, braço meio aberto.
- As normais são OpenGL: **inverta o verde** na importação. `_orm`, `_mascara`, poro e normais entram sem sRGB.
- **UV0** é a peça inteira. **UV1** já vem dividido pelos 6 cm do poro: some `couro_poro_normal` com força 0,9 e clareie com `couro_poro_claro`. Sem ele o couro fica liso a 40 cm. O GLB não liga esse segundo quadro sozinho.
- **Molhado:** escureça a cor até 0,55 e baixe a aspereza para 0,18, entrando pelo azul da máscara.
- **Cor do vértice, vermelho:** quanto pode balançar. 0 preso; até 0,7 na beira da frente. Couro mexe pouco.
- Couro e forro de dois lados.

## Mudou o corpo?
Troque os números em `fonte/medidas_ele.json` (centímetros, nomes do criador do MetaHuman) e rode `bash fonte/refaz.sh`. Ele ajusta o corpo de base, corta o molde, costura, simula, pinta e exporta por cima. Menos de 2 minutos com textura de 1024; em 4096 demora mais. Testei a costura com as medidas de hoje do PC (182 cm, braço de 57,7): nenhum ponto dentro do corpo.

## Conferido
- Nenhum ponto da jaqueta dentro do corpo de medida, parado. Forro testado com raio contra as duas malhas: nada fura na cava. Sobram 49 de 3.661 triângulos que o teste acusa, quase todos na beira da frente, onde o raio passa ao lado do zíper; nas fotos não aparece furo.
- O GLB reabre no Blender com as cinco texturas.

## Ainda não
- **Sem osso e sem prova em movimento.** O corpo é o de medida da Gente, na tabela de `CORPO.md`, não o MetaHuman.
- Nada passou pela Unreal: custo, poro e molhado são por conta.

Corpo de base: Human Base Meshes, Blender Studio, CC0. Molde, tecido, textura e metal: feitos aqui. Sem marca nenhuma na peça.
