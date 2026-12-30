# O cruzamento da Augusta com a Paulista
**Completo: chão, guia, calçada, canteiro e peças em pé.** Prova feita no Blender, seco e molhado, com os prédios da base. **Não abri na Unreal nem medi na RTX.**
Metros, Y para cima, origem (570, 0, 20), a mesma da `obra`. Nasce da base da Cidade (`prontos/base/cruzamento/`): mesma borda, mesma cota, mesma posição de faixa. Área: x -46 a 56, z -47,2 a 4.

## Troca
A lista para a máquina está em `cruzamento.json`, no formato do `rua.json`.
- **Somem** da base: `chao.gltf` e `pintura.gltf`, inteiros.
- **Somem** de `rua.gltf` da base: semáforos, postes da avenida, bancas, lixeiras e totens (lista em `cruzamento.json`). Árvore, relógio, placa, caixa elétrica e tapume ficam.
- **Entram:** `chao`, `tampas`, `calcada`, as peças de `de_fora`, e no lugar dos dois que saíram, `vizinho_chao` e `vizinho_pintura` (o que sobrou deles, com o buraco recortado). **Os `vizinho_*` mudam a cada parte que eu publicar.** As texturas deles continuam em `exporta/obra/`. **Para a Cidade:** folha, papel e mato do `chao` da base têm os triângulos de costas para a normal e saem pretos; no meu `vizinho_chao` virei.

| Arquivo | O que é | Como entra |
|---|---|---|
| `chao.gltf` | asfalto em dois pedaços (oeste, leste), com trilha funda, onda de freada e sarjeta | Nanite, colisão complexa |
| `tampas.gltf` | nove tampas de ferro, em dois modelos | Nanite, já no lugar |
| `calcada.gltf` | tudo que não é asfalto, 13 malhas (tabela abaixo) | Nanite, colisão complexa só em `calcada_*`, `ciclovia_*`, `guia` |
| `calcada.hlsl` | concreto e ciclovia, num nó Custom | quatro instâncias: oeste e leste, `Ciclo` 0 e 1 |
| `M_cruz_*_piso_a`, `b`, `c`, `d` | junta, remendo e tom; água, mancha e trinca; tinta e dilatação; onde se pisa | sem sRGB |
| `asfalto.hlsl` | o material, num nó Custom, com duas instâncias | ver abaixo |
| `M_cruz_oeste_*`, `M_cruz_leste_*` | tinta, dano, trato e água de cada pedaço | sem sRGB |
| `T_cruz_*_longe` | cor e rugosidade assadas | já ligadas no `chao.gltf`: **funciona sem o material**, só não aguenta perto |

## O que tem na calçada
| Malha | O que é |
|---|---|
| `calcada_*` | concreto em panos de 2,40 m, faixa de serviço junto à guia, dilatação com mástique a cada 9,60 m, doze remendos, gordura no pé da banca e da carrocinha |
| `ciclovia_*` | vermelho desbotado, comido onde a roda passa |
| `guia` | granito em pedras de 1 m, quina gasta, raspão de pneu, resto de amarelo; desce nas oito rampas |
| `tatil` | direcional nas quatro calçadas e alerta nas oito rampas; faltam algumas peças, de propósito |
| `boca_de_lobo`, `boca_fundo` | oito, nos lugares da base |
| `tampinhas` | 28 tampas: ÁGUAS DO ESPIGÃO, LINHA CRUZADA, LUZ DA SERRA, REGISTRO 1974 |
| `gola_pedra`, `gola_terra` | moldura e terra das cinco árvores |
| `miudeza` | chiclete pisado, bituca, tampinha de garrafa |
| `remendo_patas` | **a história do trecho** |

**A história:** a LINHA CRUZADA abriu a calçada da esquina sul, fechou de noite e foi embora. Antes de secar passaram um cachorro e uma bicicleta, e alguém riscou LIA + NEO com um prego. Está em x -12, z -1,35.

## Peças em pé
Posição e giro de cada uma em `cruzamento.json`, chave `de_fora`, já com os valores da Unreal. São 52 unidades de 9 malhas: use instância.

| Peça | Unidades | De onde vem |
|---|---|---|
| `pecas/coluna_carro` | 8 | nossa: 6,2 m, braço de 4,6 m, pé com nervura, cartaz rasgado em camadas |
| `pecas/foco_carro` | 16 | o `semaforo.glb` da Rua, separado: um na coluna e um no braço |
| `pecas/coluna_pedestre`, `pecas/foco_pedestre` | 8 e 8 | idem, com a botoeira |
| `pecas/poste_avenida` | 2 | nossa: 10,4 m, dois braços; a parte que brilha é `led` |
| `pecas/totem` | 2 | nosso: TRILHO, Linha Espigão, Augusta. `T_cruz_totem_luz` é a emissão |
| `pecas/grelha` | 1 | nossa: respiro de 4 x 1,2 m com poço de 1,6 m e lixo no fundo. A calçada já tem o buraco |
| `banca.glb`, `lixeira.glb` | 2 e 5 | `exporta/rua`, sem mudança |

- **Semáforo apagado de fábrica.** Acenda por material: `lente_verde`, `lente_amarela`, `lente_vermelha`, `ped_siga`, `ped_pare`. O campo `grupo` diz quem abre junto: `paulista` com `pede_augusta`, `augusta` com `pede_paulista`.
- **Cor da Rua:** os `.glb` de `exporta/rua` vêm **sem cor nem rugosidade** (só nome e metal) e com a sujeira em `COLOR_1`, que a Unreal não importa. Chegam brancos. A cor certa, tirada do script deles, está em `pecas/cores_da_rua.json`; nos focos e na coluna de pedestre já corrigi no arquivo.
- **O que mudei da base:** o braço do semáforo apontava para os prédios, agora vai para a rua; a banca abria para os carros, agora abre para a calçada; quatro postes de pedestre estavam em cima do piso tátil e andaram até 1,3 m; o totem usava o nome de uma linha de metrô que existe.
- **Não fiz:** a escada da estação, que a base também não tem.

## Por que não é uma textura pintada, como na Quitanda
São 3.200 m². A 2 mm por ponto, passaria de 300 MB. Aqui o mapa guarda a **distância** até a borda da tinta, da trinca e do remendo: 7 MB para o asfalto todo, e a borda sai nítida a 60 cm. A pedra vem de `exporta/materiais` (`T_asfalto_velho`, `T_brita_detalhe`, `M_variacao`, `M_poca`).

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
Tudo desenhado por nós, em código (`ferramenta/`). Base do asfalto CC0. Contorno da guia e cota vêm da base da Cidade: **GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0**; o crédito precisa aparecer no jogo. ÁGUAS DO ESPIGÃO, LINHA CRUZADA, LUZ DA SERRA e TRILHO são nossas, assim como os cartazes; os telefones são 0555 e não existem. Os focos e a botoeira são da Rua.
