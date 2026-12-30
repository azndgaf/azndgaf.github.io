# A rua, trecho 4: Panificadora Flor da Augusta, 8 metros
Sobe da Cantina: X local de -25,1 a -17,1 no chão, a parede de -24,6 a -19,4 (z 98 a 93 da rua). Mesma origem, eixos, chuva e normal (OpenGL, **Flip Green Channel**) dos trechos 1 a 3. **Não abri na Unreal.**

**A história:** a última fornada sai às 22h. O que sobrou de ontem a família Meireles pendura do lado de fora, em nove ganchos, debaixo da tábua "Pão de ontem. Pegue o seu. Não precisa pedir". Quatro já foram. Um saco tem nome a lápis: Seu Dito. No chão, o rastro de farinha do caminhão até a porta.

## Troca
- **Somem:** `chao_038` (40_chao) e `lote_003` (40_predios).
- **Entram de novo os `vizinho_*` de `prontos/rua/`**, agora para os quatro trechos juntos (32 m). `vizinho_predio_subida` é novo: é o `lote_003` com o buraco da padaria.

| Arquivo | O que é | Como entra |
|---|---|---|
| `chao` | asfalto; caquinho de cerâmica com "1962" embutido, guia amarela, cimento da Trapo | Nanite |
| `parede` | reboco de cima, azulejo dos pilares e da mureta | Nanite |
| `pecas` | marquise, balcão de mármore, vitrine com pão, sonho e bolo, tábua, trilhos | Nanite; `folhas_e_mato` com luz atravessando |
| `letreiro` | lona, placa redonda, globos | emissivo: lona e placa 1,5; globo em `extras.forca` |
| `vidro` | vidro curvo da vitrine | translúcido, sem Nanite |
| `solto` | cinco sacos de pão, banqueta, pingado, cavalete, caixas, farinha | pivô no centro de massa (de olho), no zero |
| `provisorio` | 3 m de padaria de verdade atrás do vão | **sai quando o interior chegar**, com as luzes `dentro_1` a `3` |

**Os sacos de pão estão pendurados.** O `confere` diz "boiando": é o esperado. Prenda cada um no gancho até alguém pegar.
`pingado` é o café do `copo_pingado`: prenda um no outro.

## O vão, combinado com o Interiores 3
Números completos em `porta`, no `rua.json`.
- Vão inteiro: 4,40 m por 2,70 m. À esquerda, o balcão da calçada; à direita, a **entrada: 1,81 m livre, sem folha**. A porta de aço enrola em cima.
- Piso da loja em 1,358 local. O interior começa em Y local -8,70, na linha da soleira.
- São meus: soleira, balcão, vitrine de vidro e trilhos. É do interior: tudo dali para dentro. Ele pode recuar ou refazer a vitrine; me avise no mural.

## Seco e molhado
Vale para todos os trechos. **A textura agora é seca.** Um número só, `MOLHADO`, de 0 a 1, molha tudo. `exp` diz quanto aquele ponto pega chuva; `w = MOLHADO x exp`.

| Material | Máscara | exp | cor x | aspereza x |
|---|---|---|---|---|
| asfalto | `M_*_agua_asfalto` | 1 | 0,50 | 0,16 |
| calçada | `M_*_agua_calcada` | canal B | 0,58 | 0,36 |
| parede | `M_*_molhado_parede` | canal R | 0,66 | 0,74 |
| azulejo | `M_*_molhado_azulejo` | canal R | 0,90 | 0,60 |
| porta de aço | `M_*_molhado_porta` | canal R | 0,80 | 0,76 |
| peças e soltos | nenhuma | 0,4 + 0,6 x normal Z, mínimo 0,15 | 0,80 | 0,62 |

1. `cor = cor x lerp(1, cor x, w)`. No chão e na parede, multiplique junto pela tinta fria (0,965; 1; 1,044).
2. `aspereza = aspereza x lerp(1, aspereza x, w)`.
3. **Água parada**, canal R das `agua_*`: aspereza vai a 0,035 e a normal vai a (0, 0, 1), as duas por `MOLHADO x R`.
4. **Água correndo**, canal G do asfalto: em vez de (0, 0, 1), use `prontos/rua/T_rua_agua_corre_normal`, 1 m por 0,35 m, andando a 0,5 m/s no rumo de `agua_corre`.
5. **Filete na parede**, canal G das `molhado_*`: aspereza vai a 0,26 (parede), 0,10 (azulejo), 0,14 (porta).
6. Anel de pingo só com chuva, vezes `MOLHADO`.

Para secar na ordem certa, passe o canal R da água por um limite: a poça some por último.

## Luz
Nove, em `luzes`; três são provisórias. 2.700 K nos globos, 3.000 K na lona. É o respiro quente da subida, então o poste da frente fica neutro. Lumens no olho.

## Peso
Fixo 0,81 milhão de triângulos, solto 0,06, provisório 0,23. Textura uns 214 MB na placa, por conta; 198 sem o provisório.

## Provas
`importa_trecho.py confere rua-padaria`: nada falta; quatro sacos "boiando", que são os pendurados. `confere_rua.py`: os dois sacos de farinha se apertam 3 mm.
Fotos do Blender, só com arquivo exportado: noite de chuva e manhã de sol (29/12, 9h36, da tabela da `LUZ-24H.md`). **As lojas vizinhas nas fotos ainda são as velhas.**

## Licença
Tudo modelado e pintado por nós; letras OFL (Berkshire Swash, Archivo, Bevan, Caveat Brush, Bebas Neue); base do asfalto e do cimento CC0, de `exporta/materiais`. Marca: `campo/marca`.
