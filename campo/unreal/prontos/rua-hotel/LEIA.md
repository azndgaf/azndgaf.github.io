# A rua, trecho 2: Hotel Palácio Novo, 8 metros
Continua o trecho 1 (`prontos/rua/`) na mesma régua: X local de -9,1 a -1,1, da parede ao meio do asfalto. Trinca, sarjeta, guia e água passam de um para o outro. Mesma origem, eixos, normal (OpenGL, **Flip Green Channel**), chuva e asfalto: **vale o `LEIA.md` de lá**. **Não abri na Unreal.**

**A história:** o porteiro cochilou no balcão, a silhueta dele aparece no vidro jateado. A cadeira ficou na porta com o rádio dele em cima. A mala chegou, o hóspede não. No neon, o T está queimado.

## Troca, os dois trechos de uma vez
1. **Some** `lote_004_aberto` (fachada da loja), com a frente velha do hotel e o vidro azul chapado, e `peca_024` (40_rua).
2. **Entram de novo os `vizinho_*` da pasta `prontos/rua/`:** mudaram, o buraco agora tem 16 m. `vizinho_predio` é o resto do prédio, no lugar de `lote_004_aberto`.
3. **Entram** os cinco arquivos daqui. Textura e malha do trecho 1 não mudaram.

A Cantina continua a velha até o trecho 3 sair; aí os `vizinho_*` mudam mais uma vez.

| Arquivo | O que é | Como entra |
|---|---|---|
| `chao` | asfalto; calçada de ladrilho com rampa de concreto e guia | Nanite |
| `parede` | faixa de reboco acima do pórtico | Nanite |
| `pecas` | pórtico e piso de granito, porta de alumínio, letreiros, papel, mato | Nanite; `folhas_e_mato` com luz atravessando |
| `letreiro` | acrílico, **vidro jateado**, globo e neon | emissivo, ver abaixo |
| `solto` | mala, guarda-chuva, cinzeiro | pivô no centro de massa (de olho), no zero |

`de_fora`: cadeira, rádio, garrafa térmica e orelhão, que já existem.

## O vidro
`T_hotel_vidro_brilho` é a recepção vista pelo jateado: luz de teto, abajur, TV azul, samambaia e o porteiro. Use no **emissivo**, força 1,5 para começar, com a cor por baixo. **É opaco de propósito, não ligue translúcido:** atrás não há cômodo. Se a força passar do ponto, o porteiro some.
Neon e globo: força em `extras.forca` do material, no `.gltf`. O E do neon falha a cada 3 a 7 s.

## Luz
Cinco, em `luzes`: letreiro, globo (300 lm, não suba: lava o vidro), vidro e os dois lados do neon. Lumens acertados no olho.

## Peso
Fixo 0,74 milhão de triângulos, solto 0,014; textura uns 116 MB na placa, por conta.

## Provas
Sete coisas conferidas contra chão, parede e umas contra as outras (`confere_rua.py`): só a bicicleta encosta no chão com 1,7 mm. O orelhão não entrou nessa conta.
A foto é do Blender, só com arquivo exportado. **A Cantina à esquerda é o trecho 3, ainda não publicado.**

## Licença
Tudo modelado e pintado por nós; letras OFL; base do asfalto e do cimento CC0, de `exporta/materiais`.
