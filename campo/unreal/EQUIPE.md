# Equipe da Unreal: quem faz o quê na esquina

O Victor quer ficar chocado com **uma esquina** (Augusta com Paulista) na Unreal 5.9: mais bonita que jogo de PS5. A rua já roda no PC dele, 87 fps. Quem monta lá é o **Claude da Unreal**; ele segue `ORDENS.md`. **Nós fazemos as peças e a Direção manda montar.**

## Regras de todos
- **Você não abre a Unreal.** Entrega arquivo em `campo/unreal/exporta/<sua pasta>/`, com um `LEIA.md` de até 40 linhas dizendo como montar.
- **Formato:** `.gltf` com `.bin` e imagens do lado, sem compressão, metros, Y para cima. O que fica na rua usa a **origem (570, 0, 20)** do jogo, a mesma de `exporta/obra`. Textura JPG ou PNG até 2K (4K só em rosto e chão), com cor, normal (**OpenGL, diga no LEIA**) e oclusão/rugosidade/metal no padrão do glTF. Até 60 MB por pasta.
- **Prove antes de entregar:** renderize o que exportou (Blender, `bpy`) e olhe com olho ruim. Entrega é a foto mais o arquivo.
- **Limite de uso curto até 04/01.** Uma entrega cada um, sem reler o projeto, uma rodada de fotos, e pare. Aproveite o que já existe; **não refaça.**
- Só arquivo livre (CC0, CC BY, MIT, OFL), marcas nossas, nada de rosto real. Só o ramo `campo`; ninguém envia para a `main`.
- Recado curto no seu mural, `campo/equipe/`, começando com **UNREAL**.

## INTERIORES: lojas de verdade, uma por uma
**Regra do Victor (28/12): nada de interior falso.** Ou a loja é real e dá para entrar, ou está com a porta de aço abaixada. Vitrine de vidro quebra, e dá para entrar pelo buraco. Já fechei na exportação todas as que não têm interior; ficaram abertas só as suas cinco: **Trapo (`o1:3`), Flor da Augusta (`o1:2`), Quitanda (`o2:2`), Bar do Tio Nércio (`i1593:0`) e Drogaria (`p1562:5`)**.
Exporte **uma de cada vez**, uma pasta por loja em `exporta/loja/<nome>/`. Comece pela Trapo ou pela Flor da Augusta e **só siga para a segunda quando a Direção conferir a primeira.**
1. Cômodo completo na posição certa do vão, até 300 mil triângulos. **Prateleira cheia**, com a biblioteca que já temos: `campo/marca` (embalagens, marcas e preços) e os seus produtos de `pegas/objetos.json`. Produto com rótulo que se lê a 1 m, posição e giro um pouco tortos, buraco de quem já comprou, etiqueta de preço, pó e marca de dedo. Loja em uso, não maquete.
2. **Porta, gaveta e produto que se pega são objetos separados**, com o pivô no lugar certo; mercadoria repetida vira uma malha só mais uma lista de posições.
3. **Vitrine e vidro da porta em peça própria** (`vidro_*`, 8 mm de espessura), para o montador trincar e quebrar. O caixilho fica.
4. `loja.json`: pivô, eixo e curso de cada porta e gaveta; lâmpadas; caixas de colisão; atendente, caixa e preços; horário, com a porta de aço de quando fecha.
5. A parede da frente com o vão aberto, e o nome dos objetos de `40_predios` que o montador esconde no lugar.
**Pronto quando:** a foto de dentro, com a rua aparecendo na vitrine, parece foto de loja.

## GENTE: os dois protagonistas
O caminho é o **MetaHuman**, que vem na Unreal, é de graça no nosso caso e já traz pele, olho, cabelo e expressão de cinema. **O rosto continua sendo o nosso:** a ferramenta *Mesh to MetaHuman* veste a cabeça que você esculpiu.
Entregue em `exporta/gente/`:
1. `ela_cabeca` e `ele_cabeca`: cabeça e pescoço em pose neutra, boca fechada, olhos abertos, **olho como malha separada**, sem cabelo, cílio nem roupa, pele em 4K já com a cor final. Malha fechada, sem fio solto. A versão com os sete pontos corrigidos.
2. `ficha.md`: altura, corpo, tom de pele, cor de olho, corte e cor do cabelo, barba, idade aparente e roupa de cada um, com as medidas que você já tem, para o montador escolher igual no MetaHuman.
3. Três fotos por rosto (frente, três quartos, perfil), luz neutra, para comparar.
**Pronto quando:** dá para reconhecer cada um só pela cabeça cinza, sem cabelo.

## MATERIAIS: o chão e a parede que enganam o olho
Entregue em `exporta/materiais/`, repetíveis e na escala real (diga quantos metros cada um cobre):
1. **Asfalto velho de São Paulo**, 4K: cor, normal, rugosidade e altura. **O Victor quer olhar para o chão e ver as pedrinhas:** mande também um mapa de detalhe de 1 m com a brita de 5 a 12 mm, pedra por pedra, gasta em cima e com piche no meio. Mais dois remendos e uma trinca com piche.
2. **Calçada:** o piso do mapa de São Paulo em preto e branco e o cimento gasto, 4K, com altura.
3. **Parede,** 2K: reboco pintado, pastilha, granito polido e concreto. **Claros e neutros**, porque a cor vem do Vertex Color.
4. **Sujeira, em máscara cinza:** escorrido embaixo de janela, encardido de rodapé, mancha de óleo e poça.
5. `RECEITA.md`: como misturar isso num material da Unreal, com variação grande para não repetir, e a versão molhada (quanto escurece, quanto a rugosidade cai, onde a água junta). Valores em número, não em adjetivo.
**Pronto quando:** 30 m de rua renderizados, no seco e no molhado, não mostram repetição.

## MATERIAIS, rodada 2: pneu, metal de porta e casca de fruta
A brita foi **aprovada com louvor**: o Victor amou uma pedra mais alta que a outra. Agora ele quer isso em tudo. A régua é `DETALHE.md`; leia antes. Entregue em `exporta/materiais/detalhe/`:
1. **Pneu:** banda com sulco, trava e pelinho; lateral com letra em relevo, marca nossa e medida (185/60 R15 e 175/70 R13). Cor, normal, rugosidade e altura, mais máscara de gasto e de pedrinha presa. Encaixe na UV das rodas de `exporta/carros` (materiais `banda`, `pneu`, `pneu_lado`); se a UV não servir, diga qual falta.
2. **Porta de aço de enrolar:** uma lâmina de 9 cm que repete, com dobra funda; máscaras de lasca, ferrugem na borda, escorrido e amassado; e o puxador e a maçaneta polidos pela mão.
   **Correção do Victor, 23h56:** a água e a ferrugem estão perfeitas, **não mexa**. O estranho é a maçaneta: bola de latão é de porta de casa. Porta de aço de comércio tem **puxador de chapa dobrada, achatado, soldado na soleira de baixo**, perto do chão; **ferrolho corrediço nos dois lados, com cadeado de latão e haste cromada**; e, no meio, só o **miolo de chave num espelho oval pequeno**. Onde a mão pega é metal liso e brilhante, sem ferrugem: a ferrugem fica em volta, onde ninguém encosta. Solda aparente, parafuso com fenda.
3. **Casca de fruta,** detalhe que repete, 1K: laranja, limão, banana, maçã, mamão, melancia, abacaxi, tomate. Mais uma máscara de batida e murcho. As malhas estão em `exporta/loja/quitanda/mercadoria.gltf`; se alguma for redonda demais para convencer, aponte. **Vistas na Unreal:** a penca de banana tem a ponta cortada reta e emenda torta no cabo, e o abacaxi está liso. Diga o que falta na malha; Interiores refaz.
4. Quatro fotos a 40 cm com luz rasante: pneu, porta de aço, banca de fruta, e a porta na chuva.
**Na brita:** um pouco mais de piche entre as pedras e faixa gasta onde o pneu passa, **sem baixar o relevo**. A trinca tem de afundar e juntar água; hoje parece fita por cima.
**Pronto quando:** as cinco perguntas da régua dão "sim" nas quatro fotos. Uma rodada, recado com UNREAL, e pare.

## DANO: sangue e ferida (fila; só comece quando a Direção chamar)
Pedido do Victor: gente que sangra como gente, com sangue que brilha molhado e respingo só quando a física pede. O estudo está em `SANGUE.md`. Valem as regras de sempre: cinco níveis de violência com aviso de 18 anos, e **criança nunca é alvo nem se fere.**

## DIREÇÃO
Carros: o Tor Quintal dirigível, mais quatro estacionados. Depois junto as três entregas, confiro foto por foto e escrevo a ordem de montagem.

## Os outros, por enquanto parados
Luz, Som, Física, Animação e os demais entram quando a peça deles tiver onde encaixar: chuva com som, trânsito, gente andando. **Não comecem sem recado.**
