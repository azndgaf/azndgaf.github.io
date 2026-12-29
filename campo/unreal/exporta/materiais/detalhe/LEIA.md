# Detalhe de perto: pneu, porta de aço e casca de fruta
Tudo 1K, repete e serve a muitas peças. Importação igual à da pasta de cima: `_cor` com sRGB; o resto sem. Normal **OpenGL** (ligue Flip Green). `_orm`: R oclusão, G rugosidade, B metal. `_altura`: cinza. Máscaras `M_`: sem sRGB, compressão Masks.

| Arquivo | Cobre | Relevo, do preto ao branco |
|---|---|---|
| `T_pneu_banda` | 1/16 da volta x a faixa da banda (12,4 x 12,9 cm) | 8,6 mm (topo da borracha em 0,90) |
| `T_pneu_lateral_185_60_r15`, `_175_70_r13` (2048 x 512) | meia volta x flanco | 4,0 mm (flanco em 0,60) |
| `T_porta_lamina` | 36 x 36 cm, 4 lâminas de 9 cm | 21 mm |
| `T_ferrugem` | 30 cm | 2,5 mm |
| `T_metal_mao` (cor neutra: aço, latão, cromado) | 10 cm | 0,15 mm |
| `T_casca_*`: laranja 7, limão 5, banana 10, maçã 8, mamão 14, tomate 8, abacaxi 10 cm | quadrado | 0,6 a 1,9 mm; abacaxi 8,9 |
| `T_casca_melancia` | 1/4 da volta x de polo a polo | 2,0 mm |
| `T_gotas_normal` + `M_gotas` | 10 cm | serve a porta, fruta, lataria e vidro |

| Máscara | R | G | B |
|---|---|---|---|
| `M_pneu_uso` (igual à banda) | gasto | pedrinha presa | poeira |
| `M_porta_perto` (72 cm) | lasca | ferrugem | escorrido |
| `M_porta_grande` (2,4 m) | amassado, 0,5 = reto | onde a ferrugem aparece | fio de água e encardido |
| `M_mao` | polido | sujeira | mancha |
| `M_gotas` | gota | tamanho sorteado | gota miúda |
| `M_fruta_uso` (12 cm) | batida | murcho (é altura) | cera embaçada |

`ferragem.gltf`: puxador de chapa, ferrolho (base e barra separadas), cadeado (corpo e arco), miolo no espelho oval, soleira de 1 m. Posições e desgaste em `RECEITA.md`.

## O que falta na malha (visto aqui e na Unreal)
- **`pneu_lado`:** é o lado de **fora** nas quatro rodas, e o V vem invertido (0 no ombro). Use `1 - V`. Nas rodas **esquerdas** use também `1 - U`, senão a letra sai espelhada. Cada eixo invertido inverte também o R ou o G da normal.
- **`banda`:** usa V de 0,214 a 0,786. Os sulcos do L0 já são modelados: ali, só a normal. Altura de verdade pede banda lisa.
- **Banana** (112 triângulos por fruta): ponta cortada reta e emenda torta. Falta afinar em 3 cm até o cabo, os cabos se juntarem numa coroa só, cinco quinas suaves e o toquinho preto na flor. Umas 24 voltas x 15 lados.
- **Abacaxi:** a casca tem 8,9 mm; em malha lisa a silhueta continua lisa. Precisa de deslocamento (Nanite) ou de olhos modelados: 16 na volta, 8 na altura, mais a coroa de folhas.
- **Tomate** (90 triângulos): silhueta quadrada a 40 cm; pede uns 400, cinco gomos rasos, cova no cabo e sépala.
- **Não existem em `mercadoria.gltf`:** laranja, limão, maçã, mamão, melancia, abacaxi. As das fotos são malha só de prova, feitas em `prova.py`.
- **UV da fruta:** vem em 1,7 por metro. Multiplique por `0,59 / tamanho do ladrilho em metros` (laranja: 8,4).

## Origem
Desenho e malha: nossos, em código. Ferrugem: ambientCG, CC0 (`campo/letreiros/fonte` e `carros/texturas/CREDITOS.md`). Grão da borracha: ambientCG Rubber004, CC0. Letra: Inter, OFL. MARIMBONDO e ASEN são marcas nossas. Refazer: `python3 gera.py ../../../../letreiros/fonte ../../../../carros/texturas . laranja`.
