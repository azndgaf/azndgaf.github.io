# Receita do detalhe de perto
A conta é a de `prova.py`, feita no Blender. **Não testada na Unreal, custo não medido.** `ss` = SmoothStep, `V(x)` = canal G de `M_variacao` com aquela escala.

## Relevo e distância
- Nas fotos a altura **empurra a malha**. Na Unreal, o equivalente é Nanite com deslocamento (magnitude da tabela do LEIA; centro em 0,90 na banda e 0,60 no flanco). Sem isso, use a normal inteira e Parallax só na lâmina, na banda e no abacaxi.
- Peso: `1 - ss(3 m; 8 m; distância)`. Depois disso, só a cor e a rugosidade média.

## Pneu
- UV da banda: `U x 16`, `V' = (V - 0,214) / 0,572`. Flanco: `U x 2`.
- **Gasto** `g = M.R * lerp(0,55; 1,15; V)`: cor para 0,090 com peso 0,90, rugosidade 0,50. Onde `g > 0,25`, corte a altura em 0,90: some o pelinho e fica liso.
- **Pedrinha** `ss(0,12; 0,35; M.G)`: cor de 0,05 a 0,16, rugosidade 0,70, sobe até a boca do sulco. Ligue em metade delas por `V > 0,52`.
- **Poeira** `M.B`: cor (0,105; 0,088; 0,066), peso 0,26. **Oclusão** na cor: `lerp(0,12; 1; AO)`, é ela que deixa o sulco preto.
- **Pó de freio** perto do aro: `1 - ss(0; 0,24; V)`, cor (0,040; 0,020; 0,011), peso 0,6. Já vem um pouco na textura.
- **Letra** (altura acima de 0,80): rugosidade -0,10 e menos poeira.
- **Molhado:** cor x 0,60; flanco 0,18; no sulco (altura abaixo de 0,25), rugosidade 0,04 e normal reta. Sem foto de prova.

## Porta de aço
- `cor = lâmina * Vertex Color`. As fotos usam (0,20; 0,46; 0,47). UV em metros / 0,36.
- **Lasca em camadas** `L = perto.R * ss(0,22; 0,55; grande.G)`: tinta velha creme em 0,16 a 0,24; zarcão (0,27; 0,06; 0,03) em 0,42 a 0,50; aço em 0,60 a 0,68.
- **Ferrugem** `F = perto.G * ss(0,30; 0,62; grande.G)`, entra em 0,10 a 0,45: `T_ferrugem` x 1,7, rugosidade 0,86, metal 0.
- **Escorrido:** `perto.B` com o mesmo peso, cor (0,20; 0,075; 0,025), 0,62.
- **Amassado:** `(grande.R - 0,5) * 0,055 m`, na malha.
- **Rodapé:** até 45 cm do chão, cor (0,17; 0,14; 0,105), peso até 0,42.
- **Chuva (aprovada, não mexer):** cor x 0,74, ferrugem x 0,50; rugosidade x 0,55; na gota 0,04. Normal da gota somada x 1,5, só onde `M_gotas.G > 0,25`. Fio de água: `grande.B` com UV (1,7; 0,23), rugosidade 0,04, sem gota em cima. Gota pendurada embaixo de cada lâmina: malha de 4 a 8 mm.

## Ferragem (um material: `T_metal_mao` + Vertex Color)
- **R** polido: rugosidade 0,20 a 0,30, cor cheia. Sem R: cor x 0,30 no aço, x 0,60 no latão e no cromado, rugosidade 0,50.
- **G** ferrugem, `ss(0,40; 0,66; G + ruído)`, **zerada onde R passa de 0,65**: onde a mão pega não enferruja.
- **B** tipo: 0 aço (0,92), 0,5 latão (1,18; 0,80; 0,31), 1 cromado (1,32), vezes `T_metal_mao`. Metal 0,96. UV do arquivo: 1 = 10 cm.
- **Lugar numa porta de verdade** (na foto estão juntos para caber): soleira a 0,7 cm do chão; dois puxadores a 1/4 e 3/4 da largura, 3,4 cm acima do chão; miolo no meio, a 6 cm; um ferrolho em cada ponta, a 6,2 cm, com a barra virada para o trilho. O do lado esquerdo é o mesmo com escala X = -1; o cadeado não se espelha, por causa da letra.
- **Movimento:** `ferrolho_barra` corre 4,5 cm em X. O arco do cadeado sai girando no próprio eixo vertical.

## Fruta
- `cor = casca * tom`, tom de 0,85 a 1,08 por instância (Per Instance Random). Desloque a UV também por instância.
- Em cada banca, **uma de cada:** batida (`uso.R`, peso 0,9: cor x (0,38; 0,27; 0,20), afunda 1 mm), verde (`ss(0,40; 0,62; V)`, peso 0,45 a 0,8) e murcha (`uso.G` como altura de 0,9 mm, tom x 0,85).
- **Cera:** rugosidade de 0,15 (tomate) a 0,37 (laranja, mamão), +0,10 de `uso.B`. **Luz por dentro:** Subsurface 0,12, raio 3 mm.
- **Gota:** `M_gotas` só onde `G > 0,55`, UV 10 cm, rugosidade 0,03, cor x 0,95 e não menos: mais escuro parece doença.
- **Banana:** ponta do cabo verde (V de 0,84 a 0,95), toquinho preto abaixo de V 0,05.

## Brita e trinca (pasta de cima, atualizadas)
- `T_brita_detalhe`: pedra cobre 56% (era 65%), o resto é piche; relevo igual, 4,5 mm.
- **Faixa do pneu:** `p = trilha * ss(0,50; 0,72; altura) * f`: cor x 1,12 + 0,03 e rugosidade -0,16, **só no topo da pedra**. A altura não muda.
- `T_trinca_piche`: agora é vala de 9 mm com beirada comida. Altura em `T_trinca_piche_altura`. Molhada: onde a altura cai de 0,62 para 0,38, rugosidade 0,03 e normal reta.
