# Residencial Palm Lame, casa 14: o sobrado dele, inteiro
Metros, Y para cima. Origem no chão, canto esquerdo de quem entra; X para a direita, -Z para dentro. Normal em **OpenGL**. Textura seca. As fotos saíram do Blender **só com estes arquivos**. **Não abri na Unreal.**

Sala, cozinha, escada, quarto da frente, banheiro, quarto dos fundos e quintal. A janela da rua do quarto de cima vem da Obra: `prontos/palmeiral-frente/janela_cima.gltf`, no lugar que o `encaixe.json` de lá manda. Lá, desligue `provisorio`.

## Duas versões, a mesma casa
Fixo, porta e parede não mudam. O campo `quando` de cada unidade em `soltos` e de cada luz em `luzes` diz `antes`, `depois` ou as duas. `acende` liga a TV só no antes.

| Arquivo | O que é | Como entra |
|---|---|---|
| `casca` | parede, teto, cerâmica e azulejo da sala e da cozinha | Nanite |
| `escada` | degraus, lateral, corrimão, guarda-corpo de cima | Nanite; colisão por degrau em `colisao` |
| `moveis` | sofá, rack, TV, pia, fogão, geladeira, bancada, prateleiras | Nanite, menos `vidro_*`. `M_pm_voal` pede Two Sided Foliage |
| `mexem` | portas da rua e do quintal, forno, geladeira, hélice | pivô na dobradiça; `portas` diz eixo e giro |
| `solto_coisas`, `solto_panos`, `solto_casinha` | o que se pega | pivô no centro de massa; o lugar está em `soltos` |
| `cima_casca`, `cima_moveis`, `cima_mexem`, `cima_solto` | andar de cima | carrega quando ele chega perto da escada: do meio da sala já se vê o alto dela |
| `quintal_casca`, `quintal_moveis`, `quintal_solto` | quintal | carrega com a cozinha |

- **A promessa:** o piso de cimento do fundo tem 3,40 x 2,60 m, o tamanho da edícula. Esperas, garrafas e pilha de blocos são `esperas`, `garrafa_na_espera`, `bloco`, `lona_dos_blocos` e `bloco_de_peso`: saem quando ele construir.
- **Claraboia:** a luz `claraboia` é a da noite. De dia, apague e deixe o sol entrar.
- `dorme_ate_tocar`: pendurado, fincado, encostado ou no imã.
- O que está preso numa porta do forno ou da geladeira tem de ir junto com ela: `leva_junto`.
- **Luz:** lumens e kelvin acertados no olho, no Blender. `poste_da_rua`, `poste_no_quarto` e `quintal` são provisórias. A sombra dos furos da luminária precisa de sombra boa na luz `mesa`.

## Casca do rolo (`detalhe` no `casa.json`)
`M_pm_parede`, `M_pm_parede_fundo`, `M_pm_cima`, `M_pm_quarto_p1` e `M_pm_quarto_p2` têm uma **segunda UV**, já em repetições de 32 cm. Ligue nela `T_pm_rolo_normal.jpg` com *BlendAngleCorrectedNormals* por cima do normal assado, e some à rugosidade o canal G de `T_pm_rolo_mascara.jpg` menos 0,5. Pode sumir a partir de 4 m.

## Tecido (`campo/unreal/TECIDO.md`)
Bloco `tecidos`: 23 panos, um lado só, quadrado de 2 a 3 cm, caimento simulado. **O vermelho da cor de vértice é a máscara do que está preso, não é tinta: não multiplique pela cor do material.** Se um pano aparecer preto, é isso. Bainha em malha separada, que segue o pano.

## Esconderijos (`campo/cartas/CARTAS.md`)
Bloco `esconderijos`, um por cômodo: embaixo da casinha de palito; debaixo da saia de crochê do botijão; na caixa de papelão da arara; embaixo da caixa ABRIR DEPOIS; atrás do espelho do banheiro; no miolo do colchonete enrolado; no furo do bloco, atrás da lona. Só um da casa recebe carta.

## Conferência (`campo/palmeiral/blender/confere.py`; em `casa.json`, `conferencia`)
Todos contra todos, nas duas versões. Travessia é cruzar mais de 3 mm (6 se for pano). Sem zero, `exporta.py` não grava.

| | Antes | Depois |
|---|---|---|
| Corpos e pares | 358 e 60.154 | 395 e 74.126 |
| Travessias; coisa sem apoio; pano sem folga | **0** | **0** |
| Altura livre no degrau mais baixo (pede 2,05 m) | 2,06 m | 2,06 m |
| Corpo de 1,80 m sobe e desce sem tocar | passa | passa |
| Rua ao pé da escada; rua à cozinha (pede 70 cm) | 73 e 87 cm | 73 e 86 cm |
| Alto da escada aos quartos (pede 60 cm) | 65 cm | 65 cm |
| Porta do quintal ao tanque e ao fundo (pede 60 cm) | 70 cm | 70 cm |
| Corredor à pia do banheiro (**pede só 45 cm**: o banheiro tem 1,45 m) | 53 cm | 48 cm |

Fora da conta, de propósito: obra chumbada em obra, vidro no caixilho, lâmpada no bocal, prego na parede.

## Peso
Fixo 954 mil triângulos. Solto na tela: 412 mil no antes, 573 mil no depois. Textura, pela conta: **257 MB com tudo** (teto: 260). Oito texturas foram de 2K para 1K para abrir lugar às paredes do quarto.

## Licença
Tudo modelado e pintado por nós. Rótulos, time e marcas: `campo/marca`. Letras OFL. **Para a Marca:** nomes inventados, não pesquisados: `Clarão` (conta de luz), `Diário do Extremo Sul` (jornal), siglas `CTN` e `CQR` (placar).
