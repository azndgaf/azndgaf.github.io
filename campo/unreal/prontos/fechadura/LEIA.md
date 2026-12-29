# Fechaduras, mixas e pedaços de porta
Segue `campo/sistemas/porta/VISUAL-MIXA.md`. Só o que se vê por fora: o rasgo é um furo raso e escuro, sem nada dentro. Nenhuma marca gravada. **Provado no Blender; não testado na Unreal nem medido na placa.**

| Arquivo | O que é | Triângulos |
|---|---|---|
| `fechadura-comum.glb` | latão gasto, ponta redonda, dois parafusos de fenda, borrão da tinta da porta na beirada | 14.956 |
| `fechadura-reforcada.glb` | aço escovado, chapa de 8,5 mm, copo cônico em volta do miolo, quatro allen | 14.922 |
| `fechadura-multiponto.glb` | pintura a pó preta fosca, miolo de níquel, sem parafuso à vista | 11.852 |
| `mixa.glb` | `mixa_inteira`, `mixa_partida_cabo`, `mixa_partida_toco` | 6.208, 5.776, 528 |
| `porta-comum.glb` | madeira com quatro demãos (verde, creme, azul, ocre), moldura de verdade | 10.934 |
| `porta-reforcada.glb` | madeira maciça envernizada, dois frisos, 45 mm | 1.738 |
| `porta-multiponto.glb` | blindada, laca fendi, filete de aço, quina de aço e borracha, 70 mm | 842 |

Cada GLB tem um material e três texturas de 2K dentro: cor, normal (**OpenGL**; a importação de glTF da Unreal já converte) e ORM.

## Montagem
- **Zero de tudo = eixo do miolo na face da porta.** Ponha fechadura e pedaço de porta no mesmo ponto e encaixam. Medidas reais. Frente = +Z no glTF.
- Malhas separadas em cada fechadura: `espelho` (com cilindro e parafusos), `miolo`, `macaneta`.
- **Miolo:** gira em torno do eixo que sai da porta, no próprio zero. De 0 a 90°.
- **Maçaneta:** mesmo eixo, zero no centro do cubo (70 mm acima na comum, 85 mm nas outras). Desce uns 35°.
- **Mixa:** zero na boca do rasgo. Encaixe à frente da porta em **6,9 mm** (comum), **13,9 mm** (reforçada) e **10,7 mm** (multiponto), 0,8 mm abaixo do centro. Gira no mesmo eixo do miolo.
- **Quebrou:** esconda a inteira e mostre as duas partes no mesmo lugar. O toco tem zero no meio dele, pronto para cair com física. O cabo já vem um pouco torto perto da quebra.
- **Entortar até 14°:** faça no material (World Position Offset) ou em pose; a malha tem anéis de 1 a 2 mm de comprimento para dobrar liso.
- Sem LOD: a mais de 3 m, use o que a Unreal gera. Nanite não é necessário.
- O pedaço de porta tem 26,5 x 36,5 cm. Embaixo da fechadura a madeira é mais escura e sem uso, de propósito: dá para ver se alguém tirar a peça.

## Gasto diferente por porta
A textura traz um gasto só por modelo. Para sortear, multiplique por instância: rugosidade 0,85 a 1,2; cor 0,85 a 1,08; e gire o miolo parado até 3°.

## Fotos (`fotos/`)
`NOME-quente` e `NOME-rua`: a 20 cm, montadas com os próprios GLB. `multiponto-rua` mostra a mixa já partida no lugar. `tres-inteiras`: a 62 cm. `mixas`: as três peças de perfil.

## Refazer
`python3 veste.py comum` (ou `reforcada`, `multiponto`, `mixa`; com `porta` depois do nome, faz a porta). `python3 prova.py comum quente foto.jpg mixa_inteira 9`. `python3 confere.py` checa nomes, eixo e textura. Malha em `pecas.py` e `malha.py`.

## Origem
Malha e textura feitas por nós, em código, sem foto. O céu das fotos é Rooftop Night (Greg Zaal, Poly Haven, CC0) e não vai nos GLB. `alvo-mixa.*` é da Direção.
