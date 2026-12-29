# Quitanda do Nélson, a loja inteira
Metros, Y para cima, origem (570, 0, 20), a mesma da `obra`. Normal em **OpenGL** (ligue Flip Green Channel se o relevo inverter). `_orm`: R oclusão, G rugosidade, B metal. As fotos `foto-*.jpg` foram feitas no Blender **só com estes arquivos**, a `fachada` e a rua da Obra. **Não abri na Unreal.**

## Troca
**Saem** da montagem antiga: `comodo`, `moveis_que_mexem` e `mercadoria`. **Fica** `exporta/loja/quitanda/fachada.gltf` inteira (prédio, porta da rua, seis vidros, placa, porta de aço).

| Arquivo | O que é | Como entra |
|---|---|---|
| `casca_reboco`, `casca_chao`, `casca_azulejo`, `casca_estoque` | parede, teto, caco por caco, peça por peça | Nanite. No azulejo, **Vertex Color vezes Base Color** |
| `moveis` | bancas, balcão, estante, geladeira, sacos, canos, luminárias | Nanite. `aceso_*` é a parte que brilha |
| `mexem` | porta dos fundos, 2 portas da geladeira e seus vidros, ventilador | pivô no zero; `portas` do JSON diz o giro. O vidro gira junto com a porta |
| `solto_fruta_1`, `solto_fruta_2`, `solto_mercearia`, `solto_coisas` | 244 malhas, **pivô no centro de massa**, todas no zero | o lugar de cada unidade está em `soltos` |

Todo material é de dois lados. Os de vidro (`M_qt_vidro*`, `M_qt_garrafao`) são translúcidos, sem Nanite.

## As coisas soltas (`soltos` no `loja.json`)
- **3.002 unidades**, 1.810 de fruta e verdura em 36 tipos. Cada uma tem `pos`, `quat` e `esc`; o bloco `unreal` já vem em cm, como na montagem que deu certo. Confira uma antes de pôr todas.
- **Deixe como instância parada.** Vira corpo com física quando o jogador pega, bate ou tira a de baixo; aí acorda só as vizinhas a uns 30 cm. Três mil corpos acordados juntos não rodam.
- `massa_kg` e `material` vêm em cada malha. Colisão: casco convexo (caixote: uma caixa por lado).
- **Pendurados e fincados** (`alho`, `uva`, `cacho_banana`, `cesto`, `cartaz_*`) ficam sem física até alguém tocar.
- A folha é parte da fruta: vai junto na mão.
- O cacho de banana e o de uva são uma peça cada; as bananas não se soltam uma a uma.

## Luz (`luzes`)
Uma estrela quente na banca do canto, o resto fraco. `lumens` e `kelvin` são **ponto de partida meu**, acertados no olho no Blender: mexa na exposição antes de mexer em uma lâmpada só. O canto da porta dos fundos fica escuro de propósito. Um tubo de cada calha está queimado.

## Colisão, gente e preço
`colisao`: 50 caixas (parede, viga, balcão, estante por tábua, geladeira por dentro, bancas, sacos). `atendente` e `caixa` com posição; `precos` com a unidade de venda.

## Peso
Fixo 1,87 milhão de triângulos; solto 1,69 milhão guardados, 10,6 milhões na tela, **por isso Nanite também nas soltas**. Textura: oito conjuntos com cor em 4K e o resto em 2K ou menos; pela conta, uns 335 MB na placa com tudo carregado. Maior arquivo: 25 MB.

## Provas
- **Atravessar** (`campo/interiores/blender/confere.py`, por amostra de pontos): entre as peças soltas e contra os móveis, nada entra mais de 5 mm; 52 encostam mais de 1,5 mm. Tirei toda fruta sem nada embaixo. Verdura de folha, papel de seda e saco de pano ficaram fora da conta, por serem moles.
- **Perto:** `foto-de-perto.jpg`, cinco lugares tirados na sorte pelo programa, a 40 cm.

## Licença
Tudo modelado e pintado por nós. Rótulos: `campo/marca`. Letras dos cartazes: Caveat Brush, Gochi Hand e Reenie Beanie (OFL).
