# Saco de lixo mole, para a RTX 2060
Quatro sacos com osso, mola e pele: `mercado` (sacola branca), `saco30`, `saco100` e `rasgado` (já aberto, com lixo dentro). Mais seis coisas que caem: `coisa_*.glb`. Números em `saco.json`, medidas em `TABELA.md`, filme em `saco-simulado.mp4`.
**Honesto:** a física foi testada numa simulação nossa, com os mesmos pesos e molas, **não na Unreal**. As fotos e o filme são do Blender, com a malha e as texturas daqui. O pano solto da ponta não foi simulado, e no filme a caixinha atravessa o saco grande: lá as coisas caídas não batem nos sacos.

| | Massa | Triângulos | Tamanho (cm) |
|---|---|---|---|
| `mercado` | 1,2 kg | 9.768 | 24 x 21 x 27 |
| `saco30` | 3,0 kg | 14.928 | 35 x 33 x 39 |
| `saco100` | 7,0 kg | 20.800 | 46 x 49 x 61 |
| `rasgado` | 2,2 kg | 14.712 | 36 x 39 x 33 |

## Passo a passo
1. **Importe** os quatro `.glb` como *Skeletal Mesh*, com *Morph Targets*. Normal em OpenGL: inverta o verde. LOD automático: 100%, 35% a 6 m, 10% a 15 m.
2. **Physics Asset:** apague o automático e crie **uma esfera por osso**, com centro, raio e massa de `pesos`. São 8 (6 na sacola). Entre esferas do mesmo saco, colisão desligada.
3. **Molas:** uma *constraint* do `miolo` para cada osso. Angular travado; linear livre até 8 cm; *Linear Position Drive* em X, Y e Z, com `mola_N_m`, `amortece_N_s_m` e alvo em `alvo_da_mola_cm`. **O alvo já desconta o peso**: não use a posição do osso, senão o saco murcha.
4. **Corpo:** *Angular Damping* 3, *Linear Damping* 0,15. Material Físico com atrito 0,7 e quique 0.
5. **Material** (dois lados, *Masked*). `T_*_mask`: R sujeira, G rasgo, B furo.
   - Cor: preto 0,010; na sujeira, (0,055; 0,048; 0,040). A sacola usa `T_mercado_cor`. Rugosidade 0,30, e 0,72 na sujeira.
   - Normal: `T_*_normal` mais `T_saco_ruga_normal` repetida 3 x 2 (4 x 3 no de 100), com força `0,30 + 1,1 × amassa`. É isso que faz a ruga mudar.
   - Opacidade: B maior que 0,5 e, com `rasgou` ligado, G menor que 0,30. Na sacola, *Two Sided Foliage* com 35% de luz atravessando.
6. **Encosta no chão (obrigatório).** As esferas são menores que a pele: deitado, o bojo entraria de 3 a 9 cm no chão. No *World Position Offset*: `sobe = max(0, 0,12 cm − (dot(posição, N) + D)) × N`. `N` e `D` são o plano do chão embaixo, de um *line trace*, em *Custom Primitive Data*. É o que achata o saco na ladeira.
7. **Nascer e dormir:** solte de 10 cm. A cada 0,25 s, **só dorme** com velocidade abaixo de 2 cm/s **e** duas esferas a menos de 5 mm do chão ou de outro saco. Se um vizinho sair, acorde todos a menos de 1 m.
8. **Carro:** o traço da roda **ignora** o saco, para não pendurar o carro. Uma esfera de *overlap* em cada roda, do raio dela: encostou, `amassa` vai a 1 em 0,08 s, no morph `espremido` e no material. Multiplique o alvo das molas por `1 + 0,45 × amassa` em X e Y e `1 − 0,72 × amassa` em Z.
   - Passou de 0,55 debaixo da **roda**: `rasgou` liga, saem as seis coisas de lado, a 1 a 2 m/s, e ele fica em 0,62 para sempre. O para-choque só empurra e dobra, não rasga.
9. **Pano** (Chaos Cloth) só a menos de **4 m**, e só na orelha: pinte *Max Distance* com o R da cor de vértice, vezes 3 cm. Longe, a orelha segue o osso `no`. **Deixe por último**; sem ele o saco já é mole.
10. **`rasgado`:** as coisas de dentro e de fora têm lugar em `coisas_em_volta`. As de dentro ficam presas no `miolo`.

## Custo na 2060 (estimado, ninguém mediu)
| | Processador | Placa |
|---|---|---|
| Dormindo, 20 na rua | perto de zero | 0,1 a 0,2 ms |
| Cada saco acordado | 0,03 a 0,06 ms | igual |
| Cada orelha com pano | 0,05 a 0,1 ms | quase nada |

Textura: uns 9 MB na placa. Teto sugerido: 6 acordados e 2 com pano ao mesmo tempo. **Meça antes de espalhar.**

**Confira primeiro:** solto de 10 cm, o de 30 litros abaixa uns 15 mm na batida e volta. Se murchar ou ficar duro, a mola está em outro modo (força ou aceleração): divida ou multiplique pela massa da esfera.

## O resto do que é solto na calçada, com a ladeira
A calçada cai 5,9% ao longo da rua e 5,0% para a guia. Medi pelos arquivos, **não pelo mapa do PC**; lista em `soltos-na-ladeira.json`.
- **Trecho da Quitanda e do hotel: 27 de 28 certos.** Só o **terceiro caixote da pilha** (`Q_caixote_002`) nasce 11 mm no ar. Os três sacos da lista tocam o chão, então a flutuação que o Victor viu nasce na montagem: olhe a colisão e se eles dormiram cedo.
- **Bicicletas da calçada velha, as 10:** com o lugar e o giro da lista, a roda de trás pisa na calçada e a da frente passa da guia, **17 a 19 cm no ar**. Recue 60 cm ou deite ao longo da rua, e incline com o chão.
- **Cavaletes, 7 de 8:** nascem de pé reto; um pé fica 11 a 34 mm no ar e o oposto entra no chão.
- **Sacos velhos:** são duros e **soldados na malha do chão** (`40_chao` e `41_chao`, material `M_reboco`). Quatro (6, 10, 11 e 15) ficam a 26 cm, em cima de outros: tirou os de baixo, eles boiam. Apague todos e ponha estes.
- **Regra para todos:** três traços no chão, alinhe ao plano, solte com física e só então durma.

**Refazer:** `ferramenta/`, nesta ordem: `pano`, `foto`, `exporta`, `prova`, `quadros`, `junta`; `flutua` e `ladeira` para o chão. Tudo nosso, sem marca.
