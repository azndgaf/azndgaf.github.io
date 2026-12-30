# Farmácia Anchieta, a loja inteira: fachada, sobrado, calçada, salão e fundos
Metros, Y para cima. **Origem local: o meio da frente do salão, no piso**; X para a direita de quem olha da rua, Z para a rua. Normal em **OpenGL** (ligue Flip Green Channel). `_orm`: R oclusão, G rugosidade, B metal. Textura **seca**. Fotos feitas no Blender **só com estes arquivos**. **Não abri na Unreal.** História e planta: `PLANTA.md`.

## Onde entra
Rua do Conjunto, lado norte, no lugar de `loja_farmacia` da base (porta em -118,62 / 2,613 / -102,465, giro 4,45). **A calçada fica 9 cm abaixo do piso da loja**, com rampa na porta do meio: suba a loja 9 cm ou desça a calçada. Vêm junto 2,66 m de calçada, guia e um palmo de asfalto para a Cidade emendar.

| Arquivo | O que é | Como entra |
|---|---|---|
| `fachada` | sobrado, azulejo 15 x 15, escada do 118, sacada, laje com caixa-d'água, telhado; chapa de 1958, toldo e fiação de Interiores 3 | Nanite. Vertex Color vezes Base Color em todo `M_pf_*` |
| `calcada` | placa por placa, terra na junta, cacos, a mão da Lúcia, tampa, guia | Nanite. Idem |
| `fora_rua` | 3,2 m de asfalto com remendo, óleo e bueiro | Nanite. **Não monte se a rua de vocês já passa ali** |
| `fora_plantas`, `fora_panos`, `fora_vidros` | folha (duas faces), jaleco e toalha no varal (vermelho do vértice = quanto está preso; **não multiplique no jaleco**), vidro | sem Nanite |
| `foto_rua` | chão dos vizinhos na foto | **não monte** |
| `casca_piso`, `casca_azulejo`, `casca_parede` | por dentro, com os fundos | Nanite. **Vertex Color vezes Base Color** em `ladrilho`, `azulejo` e `rejunte`, dentro e fora |
| `moveis` | balcão, armário, geladeira, balança, gôndolas, estoque, cofre | Nanite. `aceso_*` brilha; `tranca_corrente` some ao destrancar |
| `mexem` | 2 portas de aço, 1 grade, portão da escada, portas de dentro, geladeira, armário, cofre, ventilador | pivô no zero; giro ou subida em `portas` |
| `salao` | ilha de degraus, cestões, longarina, expositor, cartazes, ventilador de teto, fita da fila, fio | Nanite. **Vertex Color vezes Base Color** em `M_fa_salao`. `pas_do_ventilador` gira no eixo vertical, em `portas` |
| `solto_*` | pivô no centro de massa | o lugar de cada um está em `soltos` |

**Vidro** (`M_fa_vidro*`, `gel`, `pet`, `fita_adesiva`): translúcido, sem Nanite. Use *Thin Translucent*.
**Portas da rua:** vêm **fechadas** no arquivo. De dia e à noitinha, esconda as três. No plantão, feche.
**Brilho do azulejo:** esmalte com rugosidade de 0,05 a 0,10. *Max Roughness To Trace* tem de passar disso, senão some o reflexo.
**Relevo fino da parede:** `T_fa_rolo_normal.jpg` entra como *Detail Normal* em `M_fa_parede` e `M_fa_fora`; números em `relevo_fino` do `loja.json`. O glTF não carrega isso sozinho.
**Luz:** `lumens` é ponto de partida meu. O tubo do teto foi baixado para a noite não parecer meio-dia.

## O salão (30/12, peça 1 da segunda mão)
Entraram 12,7 mil triângulos fixos e um atlas só (`T_fa_salao_*`, cor 2K, resto 1K). Soltos novos em `solto_salao`: cestinha, banqueta, filtro de barro, copos, escadinha, caixa aberta, muleta, bengala. O produto do cestão caiu por física e a posição está em `soltos`. Colisão nova no fim de `colisao`.
**Passagem:** a gôndola, a estante, o balcão, o armário e o azulejo não mudaram.
**Refazer:** `ferramenta/arte_salao.py PASTA` e `ferramenta/dentro.py ANTES SAIDA 1`; `ANTES` é esta pasta no commit `e8b6de6`. Leve de `SAIDA` só `salao`, `solto_salao`, `T_fa_salao_*` e `loja.json`: o resto de lá é a loja velha.
**Falta:** prateleira em bloco, parede, madeira e o peso. **Não abri na Unreal.**

## A parte de fora (Obra, 30/12)
Luzes de fora em `fora.json`. **191 mil triângulos, já com rua, escada e sacada; a fachada e a calçada velhas somavam 258 mil.** O teto da loja inteira é 350 mil: o de dentro ainda tem uns 610 mil e precisa descer.
**Textura:** cimento, asfalto, barro, reboco, ferro, madeira, óleo, folha são as mesmas da fileira do Palmeiral: carregue **uma vez** para a rua toda. Só daqui: `esmalte`, `mao`, `jaleco`, `cfas`, `cfac`. *Maximum Texture Size* sugerido: 2048 nas de rua, 1024 no resto.
**Encosta na loja:** a cota do piso, os três vãos e a verga não mudaram. O trilho de cima da grade entra 4 mm na verga, chumbado.
**Chuva:** `M_fa_calcada_chuva.png` era do UV da calçada velha e **não serve mais**. Até sair outra, molhe por altura (junta, sarjeta e placa afundada são malha).
**Falta:** colisão simples da calçada nova; só foi visto no Blender, nunca na Unreal. Fonte: `obra/palmeiral/farmacia/`.

## Peso
Fixo 867 mil triângulos, solto 290 mil guardados e 2,7 milhões na tela, 5.777 unidades. Dezoito conjuntos de textura; pasta de 104 MB. **Na placa, por conta, uns 500 MB se tudo carregar inteiro: é mais que a Quitanda (335).** Corte sem dó com *Maximum Texture Size* 2048 em `parede`, `chao`, `fora`, `rua`, `coisas`, `movel`: tira uns 100 MB. Nada medido em placa.

## Azulejo
É o esmalte **aprovado da biblioteca** (`prontos/materia/`), a mesma conta do `esmalte.hlsl`, assado em 16 peças porque o glTF não leva o nó. A inclinação de cada peça e o rejunte com fundo são malha. Quando o PC provar o `esmalte.hlsl`, dá para trocar o material e economizar as três texturas.

## Provas
`interiores/blender/farmacia/confere.py`: entre 5.777 unidades, uma caixa entra 2,7 mm em outra, dentro da geladeira; o resto fica abaixo de 1,5 mm. Pé de cadeira, teclado e álcool encostam até 3,4 mm no móvel. Planta, cavalete e peça torta foram medidos só pela caixa em volta, que dá alarme falso; olhei nas fotos.
**Não passam a 20 cm:** a madeira do balcão tem o gasto do joelho, mas falta fibra; a parede de dentro é lisa. As duas esperam a biblioteca de matéria.

## Licença
Tudo modelado e pintado por nós. Letreiro e rótulos de `campo/marca`; nomes novos ainda sem conferência da Marca. Letras OFL de `campo/marca/letras`.

## Chuva (30/12)
A textura continua **seca**. `M_fa_calcada_chuva.png` (sem sRGB, mesmo UV de `M_fa_calcada`) diz onde molha: **R** lâmina de água, onde a placa afundou e junto da guia; **G** quanto a pedra bebeu; **B** pingo do beiral. Com `Chuva` de 0 a 1:
- cor x (1 - 0,52 x maior entre R e G)
- rugosidade x (1 - 0,80 x G), e vai a 0,03 onde há R
- normal vira água (anel de pingo) onde há R

Primeiro enche o G, depois o R; ao secar, o R some por último. O brilho pede Lumen com reflexo por raio. Foto: `foto-na-chuva.jpg`; o asfalto dela é provisório. A entrada de granilite e a parede ainda não molham. Fonte: `chuva.py`.
