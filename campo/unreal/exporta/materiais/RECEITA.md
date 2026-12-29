# Receita do material
É a mesma conta de `prova.py`, que fez as fotos no Blender. Não foi testada dentro da Unreal. `P` = Absolute World Position **em metros** (divida por 100). `V(m).c` = `M_variacao` lida em `P.xy / m`, canal c. `ss` = SmoothStep.

## 1. Chão sem repetição: duas leituras da mesma textura
| | asfalto_velho | calcada_geo | cimento_gasto |
|---|---|---|---|
| leitura A | P / 4,0 | P / 3,2 | P / 3,6 |
| leitura B | P girado 37°, / 4,0, + (0,37; 0,61) | P girado 180°, / 3,2, + (0,4375; 0,3125) | P girado 180°, / 3,6, + (0,333; 0,667) |
| quem escolhe | `t = ss(0,45; 0,55; V(9,3).G)` | peça inteira: `P' = (floor(P/0,2)+0,5)*0,2`, `t = V(9,3).G > 0,5` | igual, com 1,2 no lugar de 0,2 |

`final = lerp(A, B, t)` em cor, normal, ORM e altura. A normal de B precisa voltar o giro: gire o XY dela em -37° (ou -180°) antes de misturar.

**Mancha de tom**, só na cor: `cor *= lerp(0,70; 1,30; V(17).G) * lerp(0,80; 1,20; V(43).R)`. O canal G dá manchas de 2 a 6 m; o R, de 10 a 40 m.
**Mancha de brilho:** `rug += 0,22 * (V(13).G - 0,5)`.
**Trilha de pneu:** duas faixas por pista, a 0,75 m do meio dela, meia-largura 0,12 a 0,45 m: `cor *= 0,86`, `rug -= 0,10`.

## 2. As pedrinhas: `T_brita_detalhe`, 1 m
- Peso pela distância da câmera (Pixel Depth): `f = 1 - ss(5 m; 9 m; d)`. Inteira até 5 m, some em 9 m.
- Duas leituras: A = P; B = P girado 53° + (0,37; 0,61). Escolha `ss(0,46; 0,54; V(3,1).G)`.
- `cor = lerp(asfalto, brita, f)`, e o mesmo na normal, na rugosidade e na altura. É **troca, não soma**: somar põe pedra em cima de pedra. A média das duas é igual (albedo 0,071), então não aparece degrau.
- As manchas de tom e a trilha entram **depois** da brita.
- Relevo de verdade é opcional: Parallax Occlusion só com `f > 0`, altura 0,0046 m, 8 a 16 passos. As fotos não usam.

## 3. Molhado (`chuva` de 0 a 1; as fotos usam 1)
| | cor x | rugosidade x | água (`nível`) |
|---|---|---|---|
| asfalto | 0,55 | 0,34 (dá 0,23 a 0,30) | 0,30 |
| calcada_geo | 0,62 | 0,45 (dá 0,31) | 0,20 |
| cimento_gasto | 0,58 | 0,42 (dá 0,32) | 0,20 |
| parede, abaixo de 0,2 m | 0,62 | 0,50 | não junta |
| parede, acima de 1,1 m | 0,88 | 0,80 | não junta |

> **MUDOU em 29/12, 5h55. A linha do asfalto acima dava plástico.** Provado com estas mesmas texturas (`campo/unreal/prova-chao.py`, foto `campo/unreal/fotos/chao-molhado-prova.jpg`):
>
> | asfalto na chuva | antes | **agora** |
> |---|---|---|
> | cor x | 0,55 | **0,50** |
> | rugosidade x | 0,34 (0,25) | **0,15 (dá 0,10 a 0,13)** |
> | força da normal (asfalto + `T_brita_detalhe` a cada 0,60 m, somadas) | 1 | **2,6** |
> | água (`nível`) | 0,30 | **0,12** |
> | borda da água, no `ss` | nível a nível + 0,07 | **de `1 - nível - 0,10` a `1 - nível + 0,22`** |
> | dentro da água | espelho parado | **anel de pingo na normal**, 9 por metro, raio 5 cm |
>
> **O porquê:** cada pedra tem um filme fino de água e é um espelhinho torto. Superfície lisa por pedra, pedras viradas para todo lado: é isso que quebra a luz em mil pontos. Rugosidade alta com normal fraca dá o mesmo brilho médio e cara de lona.

**Poça.** `d` = distância até a guia em metros, `h` = altura já misturada:
`p = 0,5 + 0,72 * (M_poca(P/12) + M_poca(P girado 37° / 17,3) - 1)`
`fundo = p + 0,30 * (1 - ss(0; 0,9; d)) + 0,12 * (0,5 - h)`
`a = ss(1 - nível; 1 - nível + 0,07; fundo)`
- A água junta em três lugares: nas manchas de `M_poca`, a menos de 0,9 m da guia e entre as pedras (é o `h` que faz a beirada roer a brita).
- Onde `a = 1`: rugosidade 0,03, normal reta (peso 0,97), cor x 0,80 além do molhado.
- As **duas** leituras são obrigatórias: com uma só, a mesma poça volta a cada 12 m e se vê de cima.
- Garoa: nível 0,10. Chuva firme: 0,30. Depois do temporal: 0,45.
- Especular fica em 0,5. Nunca use metal na água.

## 4. Parede
`cor = textura * Vertex Color * lerp(0,86; 1,14; V(11).G)`, com UV em metros.
- **Encardido de rodapé** (`M_rodape`, 4 x 1 m, a partir do chão): `cor *= lerp(1; (0,30; 0,26; 0,21); m * 0,60)`, `rug += 0,15 * m`. Em pastilha e granito, 0,35 no lugar de 0,60.
- **Escorrido** (`M_escorrido`, 2 x 3 m, topo no peitoril): `cor *= lerp(1; (0,34; 0,31; 0,27); m * 0,55 * ss(0,35; 0,65; V(7).G))`. Em pastilha e granito, 0,30.
- Janela mais estreita que 2 m: recorte a máscara, não esprema.

## 5. Decalques
- **Remendos:** um a cada 8 a 12 m, giro de até 5° ou 90°. Molhado: cor x 0,60, rugosidade x 0,45. Onde `a = 1`, a poça passa por cima do decalque: aplique a água depois dele.
- **Trinca:** atravessada na pista ou ao longo da emenda, uma a cada 12 m.
- **Óleo** (`M_oleo` como alfa, peso 0,75): cor (0,012; 0,010; 0,008), rugosidade 0,32 seco e 0,12 molhado. No meio da vaga ou da faixa, onde o motor para.
- Não repita o mesmo decalque com o mesmo giro a menos de 15 m.
