# O cruzamento da Augusta com a Paulista
**Parte 1 de 3: asfalto, faixas e tampas.** Vem depois: guia, calçada e canteiro; depois as peças em pé. **Não abri na Unreal nem medi na RTX.**
Metros, Y para cima, origem (570, 0, 20), a mesma da `obra`. Nasce da base da Cidade (`prontos/base/cruzamento/`): mesma borda, mesma cota, mesma posição de faixa. Área: x -46 a 56, z -47,2 a 4.

## Troca
A lista para a máquina está em `cruzamento.json`, no formato do `rua.json`.
- **Somem** da base: `chao.gltf` e `pintura.gltf`, inteiros.
- **Entram:** `chao`, `tampas`, e no lugar dos dois que saíram, `vizinho_chao` e `vizinho_pintura` (o que sobrou deles, com o buraco recortado). **Os `vizinho_*` mudam a cada parte que eu publicar.** As texturas deles continuam em `exporta/obra/`.

| Arquivo | O que é | Como entra |
|---|---|---|
| `chao.gltf` | asfalto em dois pedaços (oeste, leste), com trilha funda, onda de freada e sarjeta | Nanite, colisão complexa |
| `tampas.gltf` | nove tampas de ferro, em dois modelos | Nanite, já no lugar |
| `asfalto.hlsl` | o material, num nó Custom, com duas instâncias | ver abaixo |
| `M_cruz_oeste_*`, `M_cruz_leste_*` | tinta, dano, trato e água de cada pedaço | sem sRGB |
| `T_cruz_*_longe` | cor e rugosidade assadas | já ligadas no `chao.gltf`: **funciona sem o material**, só não aguenta perto |

## Por que não é uma textura pintada, como na Quitanda
São 3.200 m². A 2 mm por ponto, passaria de 300 MB. Aqui o mapa guarda a **distância** até a borda da tinta, da trinca e do remendo: 7 MB para tudo, e a borda sai nítida a 60 cm. A pedra vem de `exporta/materiais` (`T_asfalto_velho`, `T_brita_detalhe`, `M_variacao`, `M_poca`).

| Mapa | R | G | B |
|---|---|---|---|
| tinta (±8 cm, 0,5 = borda) | branca | amarela | vermelha |
| dano | trinca, 1 no eixo, até 6 cm | piche, 1 no eixo, até 10 cm | remendo, ±8 cm |
| trato | por onde o pneu passa | óleo | tom; no remendo, a idade |
| água | onde junta | sarjeta que corre | relevo grosso, 0,5 = zero, 60 mm de ponta a ponta |

## Seco e molhado
**A textura vem seca.** `Chuva` (0 a 1) molha tudo, `Poca` (0 a 1) enche o que é baixo. Depois da chuva, desça `Chuva` em uns 15 minutos de jogo e `Poca` em 60: a poça fica por último na sarjeta, na trilha e na trinca. A conta do molhado é a aprovada em `exporta/materiais/RECEITA.md`.

## Se o nó Custom der trabalho
Ligue nesta ordem, e pare onde o tempo acabar: brita perto, tinta, trinca, remendo, óleo. Cada bloco do `asfalto.hlsl` está numerado e funciona sem o seguinte.

## Licença
Tudo desenhado por nós, em código (`ferramenta/`). Base do asfalto CC0. Contorno da guia e cota vêm da base da Cidade: **GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0**; o crédito precisa aparecer no jogo. ÁGUAS DO ESPIGÃO e LINHA CRUZADA são nossas.
