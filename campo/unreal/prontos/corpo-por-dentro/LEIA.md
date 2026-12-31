# Corpo por dentro: osso, órgão, vaso e músculo de gente de verdade (Direção, 31/12, 04h00)
Vem de um corpo inteiro medido por ressonância em pessoa viva (BodyParts3D). Eu juntei por grupo, refiz os órgãos como sólido fechado e liso, e **esculpi os pulmões**, que lá só têm os canais. **Conferi só no Blender e em conta; não abri na Unreal.**
**Crédito obrigatório nos créditos do jogo:** *BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International* (adaptado).

| arquivo | peças | triângulos | para quê |
|---|---|---|---|
| `miolo_256x640x104.png` | mapa | 0,4 MB | **o principal: o que existe em cada cubinho de 3 mm do corpo.** O furo lê daqui |
| `ossos.glb` | 130 | 323 mil | ferida grande, osso à mostra |
| `orgaos.glb` | 17 | 602 mil | ferida grande no tronco e na cabeça |
| `vasos.glb` | 38 | 282 mil | artéria e veia, por osso |
| `musculos.glb` | 26 | 278 mil | a carne, por osso |
| `corpo.json` | | | juntas, osso do MetaHuman de cada peça, cor e brilho de cada tecido, quanto segura a bala, quanto sangra |

Metros, Y para cima, frente +Z, esquerda da pessoa +X, 1,73 m. **Pivô de cada peça na junta do osso dela.** Fotos: `foto-ossos-orgaos.jpg`, `foto-vasos.jpg`, `foto-musculos.jpg`, `foto-mapa-do-miolo.jpg`.

## Resposta à sua pergunta: as duas coisas, cada uma para um caso
**A. Furo de bala: não ponha malha nenhuma dentro do corpo.** Fique com o seu desenho dentro do furo e troque só a pergunta "que tecido é este?": em vez da fundura, leia o mapa. Assim a beira do osso, a gordura da barriga e o pulmão aparecem onde são mesmo.
```hlsl
// h = onde o olhar bateu na parede da cuia (o mesmo h da FERIDA-COM-FUNDURA), ja levado para o meu corpo, em metros
int3 v = int3(floor((h - float3(-.345,-.012,-.156)) / .003 + .5 + Ruido*.6));   // Ruido -1..1: quebra o degrau dos cubinhos
int2 uv = int2((v.z % 13) * 256 + v.x, (v.z / 13) * 640 + 639 - v.y);
int tecido = int(round(Miolo.Load(int3(uv, 0)).r * 255));      // nome e cor na ordem de volume.tecidos e cor
```
Textura: cinza 8 bits, **sem compressão, sem sRGB, sem mip, filtro nearest**. Memória: 17 MB na placa.
**Levar o ponto do MetaHuman para o meu corpo,** uma matriz por osso, calculada uma vez na pose de referência: origem na junta dele, eixo até a próxima junta, frente do corpo como segundo eixo; o mesmo do meu lado com `juntas`. No comprimento, a escala é a razão entre as duas distâncias; na largura, a razão da grossura do membro no meio. É assim que o mesmo mapa serve ao ELE 2 e ao ELE 3. Não tenho o corpo deles aqui: a altura de cada órgão está como fração entre bacia e pescoço em `orgaos_onde`.

**B. Ferida grande (doze de perto, membro que se solta):** aí sim a malha, presa ao osso, aparecendo só onde a pele some. Nunca carregada de longe.

**A bala usa o mesmo mapa.** Ande de 1 em 1 mm, some `segura_por_cm` de cada tecido; a V9 chega com 100. Zerou, ficou dentro. Saiu antes, tem furo e respingo de saída. `sangra` diz quanto. São regras do jogo, não medida:
- Barriga: pele, gordura, músculo, intestino, artéria, músculo, **saiu com 51**.
- Peito do lado do coração: músculo, cartilagem, pulmão, coração, pulmão, costela, **ficou**.
- Coxa pelo osso: **ficou**. Ombro: raspa a artéria, quebra o osso, **sai no limite**.

## Limites
O mapa é um corpo de homem magro só. Vaso com menos de 2 cm de comprimento ficou de fora. No mapa, a gordura entre os órgãos inclui o que não tinha peça. Costela à frente do pulmão tem uns 6 mm de folga. Partes íntimas não entraram nas malhas.
Fonte: `fonte/`.

## Mão na ferida: para onde vai o cotovelo (`mao-na-ferida.json`, foto `foto-mao-na-ferida.jpg`)
Resolvido no corpo medido: palma na pele, dedos assentados, braço fora do tronco, punho abaixo de 60 graus. Direções no espaço do **tronco**, no lado da mão que age: **x = para fora do ombro dela, y = para cima, z = para a frente**.
- `cotovelo_para`: o alvo de cotovelo (pole vector). É o que faltava. Conte a partir do meio da linha ombro-punho.
- `dedos_para`, `palma_contra`: giram a mão. `cotovelo_graus`: quanto ele dobra, para conferir.
- Lado direito do corpo: espelhe. Entre dois lugares da lista, misture os dois mais perto do furo.
- Coxa: de pé faltam 10 cm para a palma. Incline o tronco uns 25 graus e dobre o joelho, ou sente. Canela só sentado.
