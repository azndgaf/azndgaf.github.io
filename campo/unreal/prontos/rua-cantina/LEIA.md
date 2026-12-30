# A rua, trecho 3: Cantina Tia Zuleika e o ponto de ônibus, 8 metros
Fecha o quarteirão, da Quitanda até a Cantina: X local de -17,1 a -9,1 no chão; a parede vai de -13,4 a -5,7 e encosta no pórtico do hotel. Mesma origem, eixos, normal (OpenGL, **Flip Green Channel**), chuva e asfalto dos outros: **vale o `LEIA.md` de `prontos/rua/`**. **Não abri na Unreal.**

**A história:** a Tia Zuleika morreu. A casa está fechada, com coroa, recado de luto e o avental pendurado na maçaneta com a colher de pau. A vizinhança deixou flor, vela, bilhete, garrafão e um copo de vinho servido. As velas do recuo da porta seguem acesas. Das de fora, a chuva apagou a de cera; as três no copo de vidro vermelho resistiram.

## Troca, com o hotel já no lugar
1. **Entram de novo os `vizinho_*` da pasta `prontos/rua/`:** mudaram, o buraco agora tem 32 m, até a padaria e a frente velha da Cantina saiu de `vizinho_predio` e de `vizinho_recortes`.
2. **Entram** os seis arquivos daqui. Trechos 1 e 2 não mudaram.
3. **Ficam** o abrigo do ponto (`peca_017`) e o resto da `obra`.

| Arquivo | O que é | Como entra |
|---|---|---|
| `chao` | asfalto; mosaico português com falha e remendo, piso tátil no ponto, guia | Nanite |
| `parede` | reboco, barra vinho, tijolo à mostra | Nanite |
| `pecas` | vitrine e porta de madeira, soleira de mármore, toldo recolhido, cortina, fiação, gás, papel, mato | Nanite; `toldo` e `folhas_e_mato` com luz atravessando |
| `letreiro` | chapa pintada, **sem luz própria**, e as três chamas | chama emissiva, força 14 |
| `vidro` | vidro da vitrine, com fundo de verdade atrás | translúcido, sem Nanite |
| `solto` | velas, buquês, vasos, garrafão, copos | pivô no centro de massa (de olho), no zero |

`de_fora`: dois engradados da Quitanda, empilhados.

## Velas
Cera à mostra, com cratera, pavio queimado, escorrido com gota e poça na base. Ligue *Subsurface* na cera: o alto brilha por dentro, e isso eu não consegui pôr na textura.
**A chama está em `letreiro`, separada da vela.** Se a vela puder cair, prenda nela a chama e a luz `vela_N` de mesmo número, e apague as duas ao tombar. `copo_vinho` é o vinho do `copo_cheio`: prenda um no outro.
**Copo vermelho** (`copo_vela_5` a `7`): vidro translúcido com brilho próprio fraco (0,35), e a vela mora dentro. `vela_5` fica em `copo_vela_5`: prenda também.

## Luz
Sete, em `luzes`: três velas de 13 lm, tremendo; três de 5 lm dentro dos copos, as primeiras a cortar se faltar luz; e a luminária esquerda do letreiro, 420 lm, 2.700 K. A da direita queimou. Lumens no olho. É o trecho escuro da rua, de propósito.

## Peso
Fixo 0,93 milhão de triângulos, solto 0,15; textura uns 191 MB na placa, por conta.

## Provas
21 coisas conferidas (`confere_rua.py`). No chão: vaso amarelo 1,8 mm, engradado 1,5 mm. O engradado de cima encaixa 5 mm no de baixo.
**O fundo do abrigo do ponto, peça antiga, entra na parede.** Já entrava na velha; não aparece nas fotos.
Fotos do Blender, só com arquivo exportado. A das velas foi tirada com menos exposição que as outras. A chama ficou mais fraca (de 40 para 14) depois das outras três fotos.

## Licença
Tudo modelado e pintado por nós; letras OFL; base do asfalto e do cimento CC0, de `exporta/materiais`.
