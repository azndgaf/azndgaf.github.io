# Conjunto Palmeiral, casa 7: a sala com cozinha (etapa 1)
Metros, Y para cima. Origem no chão, canto esquerdo de quem entra; X para a direita, -Z para dentro. 3,40 x 4,75 m. Normal em **OpenGL**. As fotos saíram do Blender **só com estes arquivos**. **Não abri na Unreal.**

## Duas versões, a mesma casa
Fixo, porta e parede não mudam. O campo `quando` de cada unidade em `soltos` e de cada luz em `luzes` diz `antes`, `depois` ou as duas. `acende` liga a TV só no antes.

| Arquivo | O que é | Como entra |
|---|---|---|
| `casca` | parede, teto, cerâmica e azulejo peça por peça | Nanite |
| `moveis` | pia, fogão, geladeira, sofá, rack, TV, prateleira, luminária | Nanite, menos `vidro_*`. `M_pm_voal` (cortina) pede Two Sided Foliage: a luz do poste atravessa |
| `mexem` | porta da rua e do quarto, forno, 2 portas da geladeira, hélice | pivô na dobradiça; `portas` diz eixo e giro; `leva_junto` diz o que está preso em cada uma |
| `solto_coisas`, `solto_panos`, `solto_casinha` | 69 malhas, 114 unidades, pivô no centro de massa, massa em kg | todas no zero; o lugar está em `soltos`, em metros e em cm da Unreal |
| `quarto_casca`, `quarto_moveis` | o quarto inteiro | iguais a `casca` e `moveis` |

- `dorme_ate_tocar`: pendurado, fincado ou no imã. `pano`: já vem assentado, sem simulação.
- O que passa em cima de uma porta do forno ou da geladeira tem de ser preso nela.
- **Luz:** lumens e kelvin acertados no olho, no Blender. `poste_da_rua`, `quintal` e `lua_do_quarto` são provisórias. A sombra dos furos do escorredor precisa de sombra boa na luz `mesa`.

## Tecido (`campo/unreal/TECIDO.md`)
Bloco `tecidos` do `casa.json`: 17 panos, um lado só, quadrado de 2 a 3 cm, caimento simulado. **O vermelho da cor de vértice é a máscara do que está preso, não é tinta: não multiplique pela cor do material.** Se um pano aparecer preto, é isso. Bainha em malha separada, que segue o pano. Bloco `esconderijos`: um lugar por cômodo.

## Etapa intermediária
Este pacote ainda é a planta **térrea**, com o quarto fechado (0 travessias em 16.473 e 14.657 pares). O sobrado entra por cima. As fotos do sofá, de perto, da casinha e da porta no antes são da etapa 1, com a TV antiga.

## Conferência (`campo/palmeiral/blender/confere.py`; está em `casa.json`, `conferencia`)
Todos contra todos: móvel, porta, coisa solta e parede. Dois corpos que se cruzam têm de se separar com um empurrão de até 3 mm (6 mm se for pano ou almofada). `exporta.py` se recusa a gravar se não estiver zerado.

| | Antes | Depois |
|---|---|---|
| Corpos e pares testados | 139 e 9.195 | 122 e 6.983 |
| Travessias | **0** | **0** |
| Coisa sem apoio | **0** | **0** |
| 60 cm na frente do fogão, da pia e da geladeira | passa | passa |
| Forno 85 graus, geladeira 90, porta da rua 88, porta do quarto 95 | passa | passa |
| Cadeira: da mesa às costas de quem senta (pede 55 cm) | 107 cm | 99 e 61 cm |
| Passagem da porta da rua ao quarto (pede 70 cm) | 77 cm | 77 cm |

**Fora da conta, de propósito:** obra chumbada em obra (batente, janela, fio, rodapé, torneira e prateleira na parede), vidro no caixilho, lâmpada no bocal, hélice na grade, mangueira do botijão no fogão. Tapete, chinelo e fio no chão não contam como obstáculo. Não há armário de porta: embaixo da pia é cortininha. O teste roda na cena do Blender, antes de gravar.

## Peso
Fixo 321 mil triângulos. Solto: 312 mil guardados, 206 mil na tela no antes e 288 mil no depois. Textura, pela conta, **uns 175 MB na placa**: é quase todo o teto de 200 MB da casinha. Na etapa 2 o resto reaproveita estes conjuntos, ou eu desço os de 4K.

## Licença
Tudo modelado e pintado por nós. Rótulos, time e marcas: `campo/marca`. Letras OFL. **Para a Marca:** a conta de luz usa um nome que inventei, `Clarão`, e o jornal, `Diário do Extremo Sul`; não pesquisei se existem.
