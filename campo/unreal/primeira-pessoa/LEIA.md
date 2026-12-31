# A V9 na mão, em primeira pessoa
Pedido do Victor, 30/12, 20h10: "quero perfeito, bem humano, como se eu mesmo estivesse segurando"; 20h34: "estuda mais a anatomia das mãos na arma, proporções".
**Junta três trabalhos:** o braço do Designer de interiores (`../prontos/pele-viva`), a V9 do Armeiro (`../../armas/gecko-g9`) e ossos, pegada, coice e câmera da Direção. Olhe `fotos/`. Prova de navegador; o lugar definitivo é a Unreal.

## Como a mão foi feita: ninguém posou dedo por dedo
O programa procura a pose em que a pele **encosta** na arma sem entrar, dentro do que a junta humana aguenta (`fonte/py/mao.py`). Obstáculo da direita: a arma **com o ferrolho recuado também**, por isso o polegar fica fora do caminho dele. Obstáculo da esquerda: a arma **e a mão direita já fechada**.
| Medida | Nossa mão | Gente |
|---|---|---|
| largura nos nós | 86 mm | cerca de 87 em homem adulto |
| dedo médio, do nó à ponta | 108 mm | cerca de 106 |
| indicador | 94 mm | cerca de 93 |
| V9 comprida e alta | 189 x 130 mm | tamanho real de pistola média |
**Regra que consertou tudo:** ao fechar num cabo, o dedo dobra mais na **junta do meio** do que na base e na ponta. A primeira versão dobrava só na base e parecia boneco.
**Pegada:** vão entre polegar e indicador colado no rabo do cabo, bem alto; três dedos na frente; a esquerda tapa o vão do lado, dedos por cima dos dedos, os dois polegares para a frente; indicador deitado no corpo da arma até a hora do tiro.
**Pente:** palma para cima, base no meio da mão, indicador subindo pela frente. **Ferrolho:** mão por cima, polegar para o peito, mindinho para o cano, **cotovelo abre**.

## O cotovelo
Sai do ombro e do punho. Ele gira em volta dessa linha até achar o lugar em que o antebraço não torce (limite de 50 graus sem esforço) e o punho não quebra (43 graus). Sem isso o braço vira pano torcido. A torção é repartida: 25% perto do cotovelo, 72% perto do punho.

## O coice, em três tempos (números do jogo)
1. **0 ms:** a força entra na palma, abaixo do cano: empurra o braço e o bico sobe. 2. **34 ms:** o ferrolho bate no fundo, segundo tranco menor. 3. **100 ms:** ele fecha e puxa o bico para baixo.
Medido: sobe **4 graus** aos 50 ms, recua **22 mm**, passa 1 grau para baixo e está parado aos 400 ms. Com uma mão, uma vez e meia. Tiro atrás de tiro soma.
**Quem absorve, do mais rápido ao mais lento:** punho (4,6 Hz), braço (2,7), tronco (1,5). A cabeça quase não mexe: câmera que pula é truque, aqui quem pula é a arma. A carne do antebraço treme por um instante e os dedos apertam.

## Para o PC levar à Unreal, depois do passo 3 da ordem das 19h42
1. Braço do MetaHuman com a pele viva. 2. `poses.json` tem cada osso das 7 poses em matriz e em graus: **use os graus e os pontos de contato** (os ossos do MetaHuman são outros), com IK dos dedos até encostar. 3. Cotovelo com a regra acima. 4. Coice com as molas, no osso da mão, nunca numa animação pronta: cada tiro sai diferente. 5. Mão esquerda presa em quem ela segura: arma, pente ou ferrolho.

## O que ainda não está bom
Palma e dedos entram até 3 a 5 mm em alguns pontos escondidos; vista de baixo não foi provada. O mostrar da mão esquerda na inspeção vira rápido. Botão de soltar o pente: o polegar direito não aperta. Manga quase não aparece. Uma mão com ferrolho travado usa a esquerda mesmo assim. **Quadros por segundo não medidos em máquina de verdade; som não ouvido por mim.**
