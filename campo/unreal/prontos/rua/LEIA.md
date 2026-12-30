# A rua, trecho 1: a frente da Quitanda, 8 metros
**Versão de 29/12 à noite, com os cinco acertos da Direção: reimporte tudo.** O trecho 2 (hotel) e o 3 (cantina) ficam em `prontos/rua-hotel/` e `prontos/rua-cantina/`, na mesma régua: textura, trinca, sarjeta e água continuam de um para o outro.
Da parede até o meio do asfalto. Metros, Y para cima, origem (570, 0, 20), a mesma da `obra`. Normal em **OpenGL** (ligue Flip Green Channel). `_orm`: R oclusão, G rugosidade, B metal. As fotos `foto-*.jpg` são do Blender, **só com estes arquivos**, a loja, a `obra` e a pasta `chuva`. **Não abri na Unreal.**

## Troca (lista completa em `troca`, no `rua.json`)
- **Somem:** `chao_039` (40_chao), `faixas` (40_pintura), `recortes_000`, `peca_026` e `peca_028` (40_rua), `porta_de_aco` e `placa_quitanda` (fachada).
- **Entram no lugar:** os `vizinho_*` desta pasta: são as peças velhas com o buraco recortado. **O buraco cresce a cada trecho publicado: os que estão aqui agora são para os quatro trechos juntos (32 m), da Quitanda à padaria.** `vizinho_predio` entra no lugar de `lote_004_aberto`; `vizinho_predio_subida`, no de `lote_003`. Ponha os quatro de uma vez, senão abre buraco na frente da padaria. As texturas deles continuam em `exporta/obra/`.

| Arquivo | O que é | Como entra |
|---|---|---|
| `chao` | asfalto com tampa de ferro, sarjeta; calçada e guia numa malha só | Nanite |
| `parede` | três panos do térreo, 3 cm à frente da parede velha, que fica | Nanite |
| `porta` | porta de aço, gomo por gomo: direita baixada, esquerda recolhida | Nanite |
| `pecas` | degrau, boca de lobo, toco e raiz; cano, luz, água, fios; toldo; papel; folha e mato | Nanite. `toldo` e `folhas_e_mato` com luz atravessando, uns 30% |
| `letreiro` | acrílico com o tubo de cima do meio morto e mosca no fundo | emissivo |
| `vidro` | redoma do relógio de luz | translúcido, sem Nanite |
| `solto` | vassoura, banquinho, cavalete, balde, caixa molhada, coco, copo, gato | pivô no centro de massa (de olho), no zero |

**Soltos:** lugar, massa e material de cada um em `soltos`. `de_fora` diz onde pousam peças que já existem: três sacos de lixo, três caixotes, fruta caída e a Magrela presa na placa. O bloco `unreal` vem em cm, igual ao da loja. O **gato** é enfeite parado (cor de vértice, material `M_rua_pelo`): troque quando houver bicho com osso.

## Material
- **Asfalto, calçada, parede e porta de aço agora vêm secos.** A conta do molhado, com as máscaras, está em `prontos/rua-padaria/LEIA.md`, parte "Seco e molhado". Vale igual para `rua-hotel` e `rua-cantina`. **Peças e soltos deste trecho e do hotel** ainda têm um pouco de molhado na cor: use neles metade do efeito.
- **Asfalto:** a normal já vem com a força certa: use **1**, não 2,6. *Composite Texture* desligado e *LOD Bias* -1. Um texel tem 2 mm, pouco para ver de perto: **some a normal da `T_brita_detalhe`**, a cada 0,60 m, força 1,6, com peso 1,5 até 1,2 m da câmera e zero em 3,5 m, fora da água. Sem ela o grão vira minhoca (testei).
- **`M_rua_agua_asfalto`:** R água parada ou correndo, G só a que corre na sarjeta, B fundura. **Arraste a normal** onde há G, a 0,5 m/s, no rumo de `agua_corre`.
- **`M_rua_agua_calcada`:** R água, G a faixa onde o toldo pinga, B molhado. Debaixo do toldo é quase seco, com pegada até a porta.
- **Anel de pingo:** `prontos/chuva/T_pingo_normal_4x4` nas duas máscaras, 0,55 na água e 0,06 no resto. É assim nas fotos.
- **Pingo do toldo:** linha e espaço em `pingos`. A chuva e o respingo das fotos são da prova; aqui, Niagara.

## Luz
Uma só minha, o **letreiro** (`luzes`), retangular, 1.550 lm, cor (1; 0,92; 0,72): ponto de partida, acertado no olho. As fotos usam ainda as da loja, os postes e vitrines da `obra` e três carros ao longe. **Poste em branco neutro, quase frio (0,94; 1; 1,01):** é o que segura o chão perto de 1,3 de R/B. Quente, só a loja.

## Fechar a loja
A cortina da esquerda é a mesma malha da direita, deslocada pelo valor em `fechar_a_esquerda`. Aí esconda `porta_esquerda_recolhida`. A do meio não tem cortina.

## Peso
Fixo 1,12 milhão de triângulos; solto 0,32 milhão, quase tudo gato. Textura: uns 185 MB na placa, pela conta.

## Provas
- **Atravessar** (`campo/interiores/blender/rua/confere_rua.py`): as 21 coisas soltas contra chão, parede e umas contra as outras. Nada entra no chão. Folha de alface e saco de lixo se encostam até 6 mm, por serem moles.
- **Chão**, na tabela do `NOITE.md`: veja o recado no mural.
- `foto-de-perto`: cinco lugares tirados na sorte pelo programa, a 60 cm.

## Licença
Tudo modelado e pintado por nós. Base do asfalto e do cimento: `exporta/materiais` (CC0). Pixo: `T_pixo_tinta`. Letras: Bowlby One, Lobster, Caveat Brush, Reenie Beanie, Anton e Inter (OFL). Telefones 0555 não existem.
