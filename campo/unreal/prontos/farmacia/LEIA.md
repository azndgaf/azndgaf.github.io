# Farmácia Anchieta, o salão inteiro
Metros, Y para cima. **Origem local: o meio da frente, no piso**; X para a direita de quem olha da rua, Z para a rua. Normal em **OpenGL** (ligue Flip Green Channel). `_orm`: R oclusão, G rugosidade, B metal. Textura **seca**. As fotos foram feitas no Blender **só com estes arquivos**. **Não abri na Unreal.** História e planta: `PLANTA.md`.

## Onde entra
Rua do Conjunto, lado norte, x = -118 no `conjunto.json`, giro 4,45°. O arquivo traz piso, paredes, laje, pilares e grades; **não traz** letreiro, calçada nem o andar de cima. A Cidade decide o recuo.

| Arquivo | O que é | Como entra |
|---|---|---|
| `casca_piso`, `casca_azulejo`, `casca_parede` | ladrilho e azulejo peça por peça, vermelhão, parede, laje, pilares | Nanite. Ladrilho e azulejo: **Vertex Color vezes Base Color** |
| `moveis` | balcão, armário, geladeira, balança, gôndolas, luminárias | Nanite. `aceso_*` é o que brilha; `tranca_corrente` some ao destrancar |
| `mexem` | 3 grades, 2 portas do fundo, porta da geladeira, 2 do armário, meia-porta, ventilador | pivô no zero; giro ou subida em `portas` |
| `solto_caixas`, `solto_frascos`, `solto_coisas` | 84 malhas, pivô no centro de massa | o lugar de cada uma está em `soltos` |

**Vidro** (`M_fa_vidro*`, `gel`, `pet`, `fita_adesiva`): translúcido, sem Nanite. Use *Thin Translucent*.
**Grades:** vêm **fechadas** no arquivo. De dia, esconda. `grade_2` tem a janelinha do plantão.
**Portas do fundo:** deixe trancadas; atrás delas só há uma parede escura provisória.
**Soltos:** 5.162 unidades, instância parada; acorda só quem o jogador tocar. `centro_da_caixa_m` ajuda na colisão.
**Luz:** dois globos quentes são a estrela; o terceiro quebrou e virou lâmpada fria. `lumens` é ponto de partida meu.

## Peso
Fixo 505 mil triângulos; solto 216 mil guardados, 2,4 milhões na tela. Textura: 11 conjuntos, 8 com cor em 4K e o resto em 2K. Pasta: uns 65 MB. Nada medido em placa.

## Provas
`interiores/blender/farmacia/confere.py`: caixa contra caixa, **nenhuma entra mais de 1,5 mm**. Contra móvel, piso e balcão, até 3,4 mm (pé da cadeira, teclado, frasco de álcool). Peça de forma irregular foi medida só pela caixa em volta. Fotos: `foto-*.jpg`.

## Licença
Tudo modelado e pintado por nós. Rótulos de `campo/marca` e nomes novos, inventados aqui, que a Marca ainda precisa conferir. Letras OFL de `campo/marca/letras`.
