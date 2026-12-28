# Personagem: "é humano ou é boneco?"

Pedido do Victor (28/12, 12h18): "ainda tá muito feio, quero LINDO, olhar e pensar se é humano ou boneco, mesmo nível dos carros ou melhor". Vale para os dois protagonistas, o criador e a gente da rua. **Tudo o que existe hoje está reprovado como final** (`prova/duas-pessoas.jpg`). O corpo medido no ANSUR II fica: é a régua.

## Por que os carros ficaram bons e as pessoas não
O carro nasceu de uma malha de um milhão de triângulos, com emenda e dobra de verdade, comparada peça por peça com foto, e só depois foi reduzida. A pessoa nasceu de uma malha genérica e macia, com pele, cabelo e roupa calculados por cima. **Muda a ordem: primeiro a escultura detalhada, depois o assado, depois a redução.**

## Receita, igual à dos carros
1. **Escultura fora do jogo** (Blender, `bpy`, 2 a 5 milhões de triângulos por pessoa): osso e tendão no pescoço, clavícula, trapézio, escápula, cotovelo, joelho, mão com nó e unha, orelha, pálpebra com espessura, sulco do nariz, linha do lábio. Assimetria: rosto de gente nunca é espelhado.
   Base: a de hoje, refinada. Se chegar a **Human Base Meshes do Blender Studio (CC0)**, troca-se por ela; o pedido está com o Victor.
2. **Assado** para 4096 no rosto e 2048 no corpo: relevo, cavidade, espessura (para a luz atravessar), oclusão, cor em três camadas (fundo, sangue, superfície).
3. **Cabelo:** de 20 a 40 mil fios no Blender, agrupados em 300 a 600 cartões por penteado, com textura assada **dos próprios fios**. Três camadas, fio solto na borda, couro visível na risca.
4. **Roupa:** molde de costura, simulada no corpo e na pose, detalhada em 1 milhão de triângulos, assada. Espessura na barra, costura, dobra que nasce onde o corpo puxa.
5. **Redução** em níveis, com o assado segurando o detalhe.
6. **Pele no jogo** (com Materiais e Luz): luz que se espalha por dentro, com sombra avermelhada na borda; dois brilhos somados, oleoso na testa, no nariz e no lábio; pelo fino de contraluz; suor e chuva.
7. **Olho:** córnea separada, íris com fundo, líquido na borda, veia, sombra de pálpebra e cílio, e movimento pequeno constante.

## Orçamento
| Quem | Triângulos | Textura |
|---|---|---|
| protagonista perto | 120 a 180 mil, com cabelo | 4096 rosto, 2048 corpo e roupa |
| rua a menos de 8 m (6 a 8 por vez) | 60 a 80 mil | 2048 |
| rua a 8 a 25 m | 15 mil | 1024 |
| longe | 3 mil e menos | atlas |

A RTX 2060 segurou 165 quadros em resolução nativa com MSAA 4x. Há folga: gaste em gente.

## Aprovação
- **Quatro fotos, sempre as mesmas:** rosto a 50 cm, três quartos a 1,5 m, corpo inteiro a 4 m, costas. MASP às 16h, sombra do vão, chuva à noite. Com a luz do jogo, no navegador.
- **Ao lado de foto de gente de verdade** (banco livre, só para comparar, sem copiar rosto). Escreva as três maiores diferenças e conserte antes de mostrar.
- **Prova cega:** recorte de 300 px do olho, da boca, da mão, do cabelo e da gola. Se der para dizer que é boneco pelo recorte, reprova.
- **Parado não existe:** respira, pisca, muda o peso, o olho procura.
- Ordem: **ela, ele, depois cinco da rua, depois o criador** com as mesmas peças. Nenhuma pessoa nova antes de os dois passarem.

## Vale sempre
Rosto original, nenhum parecido com pessoa real. Só adultos no criador. Papel, crime e profissão nunca ligados a cor de pele ou a traço. Nada do GTA 6: nem rosto, nem roupa, nem pose.
