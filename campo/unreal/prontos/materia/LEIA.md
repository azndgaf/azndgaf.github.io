# Matéria da cidade
Uma biblioteca só, para todo mundo usar a mesma. **Interiores e Obra ligam daqui e põem por cima só a história da casa.** Tudo em metros, normal OpenGL, cor linear nas contas. Feito e provado no Blender; **não abri na Unreal nem medi na RTX.**

| Matéria | Estado | Peso |
|---|---|---|
| Esmalte de azulejo | pronto | 12 MB |
| Parede pintada, **segunda versão** | pronto | 22 MB |
| Tijolo e reboco cru | pronto | 16 MB |
| Madeira envernizada e inox | pronto | 9 MB |
| Vidro e folha | pronto | 10 MB |
| Piso de cerâmica gasto | pronto | 8 MB |

## Esmalte de azulejo
Fotos a 20 cm: `fotos/esmalte_rasante.jpg`, `esmalte_frente.jpg`, `esmalte_reflexo.jpg`.

**A malha é metade do material.** `azulejo_pano.gltf` é um pano de 1,20 x 1,20 m, 8 x 8 peças de 15 cm, que emenda com ele mesmo; frente em +Z, canto de baixo à esquerda no zero. São 254 mil triângulos: Nanite e instância. Numa parede chapada com só a textura, o reflexo não quebra.
- **Na malha:** cada peça com inclinação própria (uns 0,2 grau, duas mal assentadas com 1), ondinha do forno, esmalte que engorda na borda, gota escorrida em algumas, rejunte 1,3 mm fundo, lascas.
- **No material:** craquelado, poro, casca, película de gordura, pano em arco, digital, respingo seco, encardido.

| Arquivo | R | G | B | UV |
|---|---|---|---|---|
| `M_azulejo` 2K | lasca, distância ±5 mm | distância até a borda, 0 a 10 mm | tom da peça | 0 |
| `M_azulejo_uso` 2K | quanto craquelou | película: só muda o brilho | encardido | 0 |
| `M_craquelado` 1K | trinca grossa, distância até 1,2 mm | trinca fina, idem | poro | 1 |
| `T_esmalte_fino_normal` 1K | inclinação **8 vezes maior** que a real: multiplique XY por 0,125 | | | 1 |
| `T_rejunte_*` 1K, `T_barro_cor` 1K | | | | 0,30 m |

- **Ligar:** `esmalte.hlsl` num nó Custom. `Tinta` muda a cor: creme (0,74; 0,70; 0,60), verde-água (0,36; 0,56; 0,48), azul (0,07; 0,16; 0,38). `Uso` de 0 a 1.
- **Na Unreal:** Specular 0,5; rugosidade limpa 0,035. **O brilho só aparece se houver o que refletir**: Lumen com reflexo por raio nesta parede, ou uma captura de reflexo no cômodo. É isso que faltava na Nair e na Farmácia tanto quanto o esmalte.
- **Para repetir sem se notar:** gire o pano de 180 graus ou desloque meia parede; as duas peças tortas e a lasca grande são o que o olho acha primeiro.
- **PC, confira:** o craquelado e a digital a 20 cm. Se sumirem, é compressão nas `M_`.

## Parede pintada
Fotos a 20 cm: `fotos/parede_rasante.jpg`, `parede_frente.jpg`, `parede_reflexo.jpg` (bolha de infiltração contra a janela).

Dois panos de 2,40 x 2,40 m, frente em +Z, que emendam na horizontal **um com o outro**:
- **`parede_vivida.gltf`**, 440 mil triângulos: massa torta, emenda do reboco, bolha em volume, rachadura, **beirada de tinta levantada com espessura e avesso**, farelo de reboco, mossa. **Uma por cômodo.** Materiais: `parede`, `trinca` (preto fosco) e `farelo` (`T_reboco_cru`).
- **`parede_quieta.gltf`**, 29 mil: só a massa torta. O resto da casa. Use `Evento` 0.

| Onde (x; altura, m) | O que tem |
|---|---|
| 0,62; 1,42 | **canto da janela ou da porta**: daqui sai a trinca, até 1,62; 2,18. Encoste o vão neste ponto |
| 1,72; 0,58 | infiltração: quatro bolhas de 4 a 10 mm, tinta estourada, halo |
| 0,2 a 1,6; 0,86 | encosto de cadeira |
| 2,16; 1,15 | mão perto do interruptor |
| 1,18 e 1,52; 1,6 | buracos de prego tapados de outra cor; retoque em 0,26; 1,14 |
| junto ao teto e ao vão da janela | recorte de pincel, 5 cm |

| Arquivo | R | G | B | Repete a cada |
|---|---|---|---|---|
| `M_parede` 2K | lasca, distância ±10 mm | trinca, distância até 12 mm (só o encardido) | retoque, ±10 mm | 2,40 m |
| `M_parede_uso` 2K | mão e encosto | umidade | pincel | 2,40 m |
| `T_rolo_*` 2K, `M_rolo` | quatro faixas verticais de 23 cm, com cordão na emenda; `M_rolo` é a força da casca | | | 0,92 m |
| `T_casca_normal`, `M_casca` 1K, **PNG** | casca do rolo, 0,23 mm por ponto, inclinação dobrada. Não converta para JPEG: vira quadradinho | | | 0,24 m |
| `T_pincel_*` 1K, `T_massa_*` 1K | cerda; massa lixada em arco | | | 0,50 m |

- **Ligar:** `parede.hlsl`. `Cima` e `Baixo` são as duas tintas; na foto, verde (0,150; 0,275; 0,205) sobre rosa (0,60; 0,40; 0,33).
- **Falta:** quina batida, que precisa da malha do canto de cada casa. Se a Obra quiser, faço uma quina de 2,40 m para encaixar.

## Tijolo e reboco cru
`tijolo_pano.gltf` (164 mil triângulos) e `reboco_pano.gltf` (45 mil), 1,20 x 1,20 m, repetem nos dois sentidos. Quina gasta, junta frisada de colher e tijolo desnivelado estão **na malha**. Tijolo comum: poro miúdo, menos de uma falha por peça, queima desigual. Três mapas em UV 0 (`T_tijolo_*`, `T_reboco_cru_*`, 2K) mais a **areia** por cima, `T_areia_normal` e `T_areia_cor`, a cada 0,20 m: some o XY do normal com força 0,8 no reboco e **0,35 no tijolo**, e multiplique a cor por 0,72 a 1,32. A areia serve a qualquer massa ou barro da cidade.

## Madeira envernizada e inox
Placas de 1,20 x 0,60 m com quina redonda: `madeira_tampo.gltf` (3 cm) e `inox_chapa.gltf` (1,5 mm, com solda, amassado e parafuso de fenda gasta).
- **Fibra** por cima dos dois: `T_fibra_normal` e `T_fibra_cor` a cada 0,15 m, inclinação 3 vezes maior.
- **Madeira:** `M_madeira_uso` R = onde o verniz acabou, G = verniz escorrido, B = anel de copo. Com verniz, some a casca de `T_esmalte_fino_normal` x 0,35; sem verniz, a fibra x 0,33. O gasto fica na borda de baixo do quadro: ponha essa borda do lado de quem senta.
- **Inox:** `T_inox_normal` guarda 3 vezes a inclinação: multiplique XY por 0,33. Fibra x 0,06. Anisotropia 0,45.

## Vidro e folha
- **`vidro_chapa.gltf`**, 0,80 x 0,60 m, 4 mm, com ondinha e uma quina lascada. `M_vidro` R = pano e risco (rugosidade 0 a 0,30), G = poeira (branco fosco, 55%), B = cola de fita (72%). Gordura espalha a luz para a frente: some 0,20 x R de translúcido claro, senão a mão não aparece contra a luz. Verde só pela espessura: absorção na Unreal, ou pinte a borda de (0,25; 0,55; 0,42). **A mão é um mapa à parte**, `M_mao` 2K, 0,22 x 0,22 m, dedos para cima, borda preta: some no R com `max`, onde alguém empurrou. Digital de 1,5 cm, cortada e arrastada. Uma ou duas por vitrine, giradas. Só aparece contra a luz, de propósito: veja `fotos/vidro_contraluz.jpg`.
- **`folhas.gltf`**: `folha_larga`, `folha_nova`, `folha_velha`, `folha_comprida`, 34 mil triângulos cada, com espessura, avesso, cabinho e furo de bicho. Pé da folha no zero, ponta em +Y, frente em +Z. Material Two Sided Foliage: `T_folha_*` 2K, luz atravessando = cor x (1,9; 1,9; 0,8) x `T_folha_luz` x 0,55. São para o vaso que se olha de perto; longe, use as de vocês.

## Piso de cerâmica gasto
`piso_pano.gltf`, 1,20 x 1,20 m, 4 x 4 peças de 30 cm, 95 mil triângulos, deitado (Y para cima), repete nos dois sentidos. **O caminho de quem passa corre no X**, no meio do pano; gire para seguir a porta. Materiais: `piso` e `trinca` (preto fosco).
- **Na malha:** peça desnivelada, rejunte 1,6 mm fundo, quina lascada, uma peça rachada com degrau de 0,4 mm, em x 0,60 a 0,90.
- **`T_piso_*` 2K:** estampa de pedra de mentira, em quatro giros; quina remendada com cimento; risco de borracha; respingo seco. A rugosidade já traz o gasto: 0,13 onde brilha, 0,50 no caminho.
- **Perto:** some `T_risco_normal` (PNG, a cada 0,20 m, inclinação 3 vezes maior) com força 0,12 a 1,05, guiado por `M_piso_uso`. É o micro risco que apaga o reflexo onde se pisa.
- Uma peça rachada a cada 1,20 m denuncia: gire os panos vizinhos ou troque o pedaço pelo de outro giro.

## Licença
Tudo gerado por nós em código (`ferramenta/`), sem foto. A mancha grande da prova usa `exporta/materiais/M_variacao.png`, nossa.
