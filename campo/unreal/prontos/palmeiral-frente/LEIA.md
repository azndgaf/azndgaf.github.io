# A frente do sobrado 14, da parede ao portão
A casa dele, 3,70 m de eixo a eixo e dois andares, com um pedaço de cada vizinho encostado. Medidas de `campo/palmeiral/SOBRADO.md`. Metros, Y para cima, pátio em +Z. Normal em **OpenGL**. `_orm`: R oclusão, G rugosidade, B metal. As fotos saíram do Blender **só com estes arquivos** e a sala do Interiores 2. **Não abri na Unreal e não medi na RTX 2060.**

| Arquivo | Triângulos | O que é | Como entra |
|---|---|---|---|
| `parede` | 253 mil | térreo, testa da laje, andar de cima, muros, mureta | Nanite |
| `vizinhos` | 130 mil | meio metro de cada lado e um pouco mais; termina em corte | Nanite, menos o vidro |
| `chao` | 381 mil | cimento da frente e começo do pátio, com poça | Nanite |
| `porta` | 5 mil | a folha da porta por fora | filha da `porta_rua`, abre junto |
| `janela_cima` | 2 mil | janela do quarto da frente | vidro translúcido, sem Nanite |
| `pecas` | 42 mil | telhado, calha, antena, fio, varal, caixa de correio, número, portão, hidrômetro | Nanite |
| `roupa`, `plantas` | 26 e 46 mil | varal dele; lata, jiboia da vizinha, mato, folha | dois lados, luz atravessando: 42% e 38% |
| `soltos` | 22 mil | banco, caneca, vassoura, capacho, chinelo, tijolo, mangueira | objeto separado; massa e pivô ainda por fazer |
| `luz` | 288 | o bulbo da porta | 810 lm, 3000 K, lugar em `encaixe.json` |
| `provisorio` | 6 mil | quarto de cima vazio e a tampa de onde era o quarto térreo | **sai** quando os cômodos novos chegarem |
| `vizinhanca` | 288 | chão liso em volta | cenário de foto |

Total 912 mil. **Base Color vezes Vertex Color** em todos.

- **Sala:** some a origem de `encaixe.json` a tudo de `prontos/palmeiral`. Porta, janela, grade e cortina são as de lá. Não ligue `poste_da_rua` nem `quarto_provisorio`.
- **Molhado já está na textura** de parede, chão e porta (`T_pf_f_*`): não aplique a tabela por cima. Telha, ferro, madeira e cimento de peça vêm secos; nas fotos, o que olha para cima fica com rugosidade 0,24 e cor em 55%, com peso 0,75.
- **Poça:** `M_pf_f_agua.png`, R água, G beira molhada, B umidade geral. A água já está plana na malha.
- **Sol da foto:** 19,5 graus de altura, 56 graus para a direita da frente. O céu é da foto.

**Conferido** (`campo/obra/palmeiral/frente/confere.py`): o que se cruza é encosto ou coisa chumbada. A folha de fora abre até 88 graus sem bater em nada; a porta do Interiores 2 roça só no próprio batente dela.

**Altura que eu escolhi, falta a sua palavra:** janela de cima de 3,80 a 4,90 m do chão da rua (peitoril a 0,90 do piso de cima).

Tudo modelado e pintado por nós, método de `campo/interiores/blender/rua/`; relevo e cor do cimento partem de `exporta/materiais`. Letras de `campo/marca/letras`. Refazer: `campo/obra/palmeiral/frente/` (`parede.py casa|cima|viz|viz2|muro`, `porta.py`, `chao.py`, `monta.py`, `exporta.py`, `foto.py`), depois de `../tex.py`.
