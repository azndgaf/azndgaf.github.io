# Conjunto Palmeiral, casa 7: o sobrado dele (sala, escada e cozinha)
Metros, Y para cima. Origem no chão, canto esquerdo de quem entra; X para a direita, -Z para dentro. Normal em **OpenGL**. As fotos saíram do Blender **só com estes arquivos**. **Não abri na Unreal.**

**Pronto:** sala, escada, cozinha. **Em obra:** o andar de cima e o quintal.

## Duas versões, a mesma casa
Fixo, porta e parede não mudam. O campo `quando` de cada unidade em `soltos` e de cada luz em `luzes` diz `antes`, `depois` ou as duas. `acende` liga a TV só no antes.

| Arquivo | O que é | Como entra |
|---|---|---|
| `casca` | parede, teto, cerâmica e azulejo da sala e da cozinha | Nanite |
| `escada` | degraus, lateral, corrimão, guarda-corpo de cima | Nanite; colisão por degrau em `colisao` |
| `moveis` | sofá, rack, TV, pia, fogão, geladeira, bancada, prateleiras | Nanite, menos `vidro_*`. `M_pm_voal` pede Two Sided Foliage |
| `mexem` | portas da rua e do quintal, forno, geladeira, hélice | pivô na dobradiça; `portas` diz eixo e giro |
| `solto_coisas`, `solto_panos`, `solto_casinha` | o que se pega | pivô no centro de massa; o lugar está em `soltos` |
| `cima_casca`, `cima_moveis`, `cima_mexem`, `cima_solto` | andar de cima, **incompleto** | a casca se vê pela escada: carregue pelo menos `cima_casca`, `cima_moveis` e `cima_mexem` |

No andar de cima, o quarto da frente está mobiliado mas não revisado no lugar novo; banheiro e quarto dos fundos são só casca. **Deixe as três portas de cima trancadas.** A porta do quintal também: atrás dela não há nada.

- `dorme_ate_tocar`: pendurado, fincado, encostado ou no imã.
- O que está preso numa porta do forno ou da geladeira tem de ir junto com ela: `leva_junto`.
- **Luz:** lumens e kelvin acertados no olho, no Blender. `poste_da_rua`, `poste_no_quarto` e `quintal` são provisórias. A sombra dos furos da luminária precisa de sombra boa na luz `mesa`.

## Tecido (`campo/unreal/TECIDO.md`)
Bloco `tecidos`: 17 panos, um lado só, quadrado de 2 a 3 cm, caimento simulado. **O vermelho da cor de vértice é a máscara do que está preso, não é tinta: não multiplique pela cor do material.** Se um pano aparecer preto, é isso. Bainha em malha separada, que segue o pano.

## Esconderijos (`campo/cartas/CARTAS.md`)
Bloco `esconderijos`: sala, embaixo da base da casinha de palito; cozinha, debaixo da saia de crochê do botijão; quarto da frente, na caixa de papelão. Só um da casa recebe carta.

## Conferência (`campo/palmeiral/blender/confere.py`; em `casa.json`, `conferencia`)
Todos contra todos, nas duas versões. Travessia é cruzar mais de 3 mm (6 se for pano). Sem zero, `exporta.py` não grava.

| | Antes | Depois |
|---|---|---|
| Corpos e pares | 227 e 23.241 | 226 e 23.203 |
| Travessias; coisa sem apoio; pano sem folga | **0** | **0** |
| Altura livre no degrau mais baixo (pede 2,05 m) | 2,06 m | 2,06 m |
| Corpo de 1,80 m sobe e desce sem tocar | passa | passa |
| Da porta da rua ao pé da escada (pede 70 cm) | 73 cm | 73 cm |
| Da porta da rua à cozinha (pede 70 cm) | 87 cm | 86 cm |
| 60 cm na frente do fogão, da pia e da geladeira | passa | passa |

Fora da conta, de propósito: obra chumbada em obra, vidro no caixilho, lâmpada no bocal, prego na parede.

## Peso
Fixo 583 mil triângulos, com o andar de cima. Solto na tela: 248 mil no antes, 354 mil no depois. Textura, pela conta: **186 MB na placa embaixo, 212 MB com o de cima**.

## Licença
Tudo modelado e pintado por nós. Rótulos, time e marcas: `campo/marca`. Letras OFL. **Para a Marca:** nomes inventados, não pesquisados: `Clarão` (conta de luz), `Diário do Extremo Sul` (jornal), siglas `CTN` e `CQR` (placar).
