# Matéria da cidade
Uma biblioteca só, para todo mundo usar a mesma. **Interiores e Obra ligam daqui e põem por cima só a história da casa.** Tudo em metros, normal OpenGL, cor linear nas contas. Feito e provado no Blender; **não abri na Unreal nem medi na RTX.**

| Matéria | Estado | Peso |
|---|---|---|
| Esmalte de azulejo | pronto | 12 MB |
| Parede pintada | fazendo | |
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

## Licença
Tudo gerado por nós em código (`ferramenta/`), sem foto. A mancha grande da prova usa `exporta/materiais/M_variacao.png`, nossa.
