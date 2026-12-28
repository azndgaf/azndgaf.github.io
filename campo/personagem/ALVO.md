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

---
# Rodada 3 · 28/12, 16h10 · melhor que o Jason e a Lucia

Victor: "ainda precisa melhorar os personagens, quero melhor que Jason e Lucia, tá bom mas tem que melhorar."
Vi a versão `2ac9bc09` na RTX 2060, de perto, sol e noite. **É um salto enorme: a dois metros, ela já passa por gente.** O que segue é o que ainda denuncia o boneco. A referência serve de **régua de qualidade**; nada de rosto, roupa, pose ou enquadramento de lá.

## A. Rosto de perto (0,5 m), antes de tudo
| # | Ela e ele | Como tem de ficar |
|---|---|---|
| 1 | cílio dela **amarelo** no sol, dele quase some | castanho-escuro, curvo, junta dois a dois na ponta; não deixa a luz passar como folha |
| 2 | sobrancelha **mais clara que o cabelo**, nos dois | mesma cor do cabelo, meio tom acima; fio com direção, ralo no começo e fino no fim |
| 3 | **pele de plástico** no meio do rosto: lisa e com cor igual | poro que se vê na bochecha, no nariz e na testa, com brilho quebrado por ele; penugem na borda contra a luz; mancha pequena, vaso no nariz, olheira leve |
| 4 | borda da sombra **vermelha demais** no canto da boca e na bochecha dela | metade; a cor entra só em 1 a 2 mm |
| 5 | lábio chapado, cor de batom, borda recortada | borda que some na pele, sulco vertical, mais escuro para dentro, umidade só na linha do meio |
| 6 | risca dela reta e lisa como fita | irregular, com raiz e fio cruzando; couro cabeludo com sombra |
| 7 | **degradê dele em bolinhas**, na lateral e na costeleta | fio curto e inclinado, que some aos poucos; perto da pele, sombra e pelo de 1 mm |
| 8 | **barba dele pontilhada**, rala e do mesmo tamanho | mais densa no bigode e no queixo, falhada na bochecha, cada fio com direção |
| 9 | franja dele em tufos iguais, cortada em linha reta | tamanhos misturados, fio solto, contorno que não se desenha |
| 10 | canto interno do olho dele vermelho vivo | rosado e molhado |

**Fica como está:** o nariz e a boca dela, as pintas, a assimetria, o olhar dele. São eles. Ninguém vira modelo de catálogo: a beleza vem da pele, do olho e da expressão.

## B. Memorável
Cada um precisa de **três coisas que se reconhecem de silhueta e de longe**, com história, sem ligar aparência a crime. Proposta para refinar: nela, a pinta no canto da boca, o fio que sempre escapa do rabo e uma falha pequena numa sobrancelha; nele, o nariz com um desvio de quem já quebrou, uma cicatriz fina no queixo e o topo mais comprido que cai quando anda. Roupa e postura completam: mandem duas propostas de cada.

## C. Vivo: é aqui que se ganha
Parado, muito jogo faz bonito. O que convence é **dez segundos sem corte**:
- olho que nunca para: salto curto, pisca de jeitos diferentes, foca perto e longe, a pálpebra acompanha a íris;
- respira no peito, na narina e no ombro; engole, umedece o lábio;
- microexpressão que **começa no olho** e chega à boca depois; um lado antes do outro;
- pele que dobra: testa, canto do olho, nariz; sangue que sobe com esforço e frio;
- cabelo com peso, vento e chuva; fio que gruda na testa molhada;
- fala com língua, dente e queixo.
**Prova:** `casal.html?vida=1`, dez segundos de cada um: ouvindo alguém, desconfiando, segurando o riso, cansado depois de correr.

## D. Corpo
Mão nova com prega e unha; pescoço que torce sem virar tubo; ombro e clavícula; peso apoiado numa perna. Roupa com costura, dobra de verdade e tecido que se reconhece. **De corpo inteiro, a 4 m, tem de convencer pela postura.**

## E. Custo, medido na RTX 2060 em 2752 x 943
| Hoje, ela a 0,6 m | ms | Teto |
|---|---|---|
| pessoa inteira | **15,6** | 4,0 de perto; 1,2 a 3 m |
| só o cabelo | **11,6** | 2,0 |
O cabelo é o gargalo. Caminhos: menos camadas sobrepostas, desenhar opaco primeiro e só a ponta com transparência, cartão mais largo no meio e fio fino só na borda, metade das camadas quando ocupa a tela toda, e sem passar duas vezes pela profundidade se não ajudar. **Sem isso ela não entra no jogo.**

## F. Todo mundo, não só os dois
O mesmo processo vira **fábrica**: a base, os mapas e o cabelo dos protagonistas dão origem aos pedestres, com idade, corpo e rosto variados. Primeira leva: 12 pessoas que substituem as mais repetidas da rua. Regra de sempre: papel nunca sorteado por aparência.

## Ordem
1. itens 1, 2, 3, 7 e 8, que são os que mais gritam; 2. cabelo dentro do teto; 3. comparação lado a lado com foto livre de gente, no mesmo enquadramento; 4. dez segundos vivos; 5. corpo, mão e roupa; 6. entrar no jogo como jogador; 7. fábrica.
**Aprovação:** mostro seis imagens misturadas, três fotos livres e três nossas, na mesma luz, do tamanho de um celular. Passa quando for difícil dizer qual é qual.
