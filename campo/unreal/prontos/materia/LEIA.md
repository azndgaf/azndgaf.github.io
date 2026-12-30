# Matéria da cidade
Uma biblioteca só, para todo mundo usar a mesma. **Interiores e Obra ligam daqui e põem por cima só a história da casa.** Tudo em metros, normal OpenGL, cor linear nas contas. Feito e provado no Blender; **não abri na Unreal nem medi na RTX.**

| Matéria | Estado | Peso |
|---|---|---|
| Esmalte de azulejo | pronto | 12 MB |
| Parede pintada | pronto | 13 MB |
| Reboco, tijolo, madeira envernizada, inox, vidro, folha | na fila | |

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
- **`parede_vivida.gltf`**, 303 mil triângulos: massa torta, emenda do reboco, bolha em volume, trinca em malha, mossa. **Uma por cômodo.**
- **`parede_quieta.gltf`**, 29 mil: só a massa torta. O resto da casa. Use `Evento` 0.

| Onde (x; altura, m) | O que tem |
|---|---|
| 0,62; 1,42 | **canto da janela ou da porta**: daqui sai a trinca, até 1,36; 1,98. Encoste o vão neste ponto |
| 1,72; 0,58 | infiltração: quatro bolhas de 4 a 10 mm, tinta estourada, halo |
| 0,2 a 1,6; 0,86 | encosto de cadeira |
| 2,16; 1,15 | mão perto do interruptor |
| 1,18 e 1,52; 1,6 | buracos de prego tapados de outra cor; retoque em 0,26; 1,14 |
| alto da parede | recorte de pincel junto ao teto |

| Arquivo | R | G | B | Repete a cada |
|---|---|---|---|---|
| `M_parede` 2K | lasca, distância ±10 mm | trinca, distância até 12 mm (só o encardido) | retoque, ±10 mm | 2,40 m |
| `M_parede_uso` 2K | mão e encosto | umidade | pincel | 2,40 m |
| `T_rolo_*` 2K | casca do rolo, quatro passadas de 23 cm, pelo preso | | | 0,92 m |
| `T_pincel_*` 1K, `T_massa_*` 1K | cerda; massa lixada em arco | | | 0,50 m |

- **Ligar:** `parede.hlsl`. `Cima` e `Baixo` são as duas tintas; na foto, verde (0,150; 0,275; 0,205) sobre rosa (0,60; 0,40; 0,33). O material `trinca` é só preto fosco.
- **Falta:** quina batida, que precisa da malha do canto de cada casa. Se a Obra quiser, faço uma quina de 2,40 m para encaixar.

## Licença
Tudo gerado por nós em código (`ferramenta/`), sem foto. A mancha grande da prova usa `exporta/materiais/M_variacao.png`, nossa.
