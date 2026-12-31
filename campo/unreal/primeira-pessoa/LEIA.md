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
**As leis da mão (volta 2, 30/12).** O Victor testou: "os dedos tudo torto". Eu dobrava cada dedo no eixo da mão **aberta em leque**, e cada um por conta própria. Prove sempre com a mão fechando no ar, sem arma (`fonte/py/punho.py`).
1. **Fechados, os dedos apontam para o mesmo ponto do pulso** (eatonhand.com, Orthobullets). Eixo por dedo em `CONV`.
2. **Dedo fechado quase não abre para o lado.** Só o indicador, com a base reta, vai para o gatilho.
3. **A ponta acompanha o meio:** perto de 0,7 grau para cada grau (J. Orthop. Surg. Res. 2008, 3:27).
4. **Ninguém dobra sozinho:** o vizinho vai junto.
5. **Alcance:** base 85, meio 110, ponta 65 graus.

**O coice é uma briga entre a arma e a mão (volta 3, `fonte/src/coice.js`).** Uma conta só, com peso, alavanca e músculo; muda a arma, muda tudo.
- **O pulo é decidido pelo aperto que já estava lá.** O músculo esticado responde em 25 a 50 ms e de novo em 50 a 100 ms (PLoS One 2016, e0163854): a arma já está no alto. O reflexo só traz de volta. Por isso o aperto sobe **antes** do tiro: descanso, dedo no gatilho, mira.
- **V9, três toques:** empurrão, ferrolho batendo atrás (é aqui que o cano sobe) e ferrolho fechando (o cano mergulha). Ferrolho no fundo em 18 ms, fechado em 62.
- **Primeiro a arma anda na mão, depois a mão anda:** 1 grau e 1,3 mm de carne amassando. Sem isso parece colada.
- **Mão mole, pulo maior.** Medido, duas mãos firmes: 4,9 graus; moles: 6,6; uma mão: 10,7.
- **Cada arma tem um efeito** (pronto para usar em `ARMAS`, falta ver com o modelo de cada uma): `.38` um tapa só, sem mergulho, rola na palma; `doze` empurra o ombro e o tronco 4,6 cm; `fuzil` curto no ombro, com a tremida do ferrolho pesado. Números do jogo.
**Tendões e músculos (`fonte/py/tendao.py`).** Relevo de verdade na pele, em quatro grupos: tendão do indicador, dos outros dedos, do punho e músculo. O do indicador salta com o dedo esticado e **some quando ele aperta o gatilho**. Os do punho saltam com o aperto e com o tranco. Músculo duro treme menos. Na Unreal: quatro formas (morph) mais mapa de relevo, movidas pelos mesmos quatro números.
**O pulso e o braço (volta 5, 22h50).** O Victor reprovou três vezes: "bizarro", "borracha, parece deslocado", "os braços tão torto". O que valeu:
1. **Antebraço e dorso da mão são uma linha só** (volta 6, 22h55, medido em mão de verdade em posição de tiro). O antebraço sobe perto de 30 graus, o dorso segue reto e **quem desce é o dedo, no nó**. O desvio para o dedinho mirando fica em 7 graus, não em 25. O pulso é o ponto mais fino: 0,75 da largura da mão.
2. **Cotovelo baixo e aberto a 45 graus, braço quase esticado.** Ombro 25 cm abaixo do olho, 18 cm para o lado; arma a 55 cm do olho mirando e 47 no quadril. Na tela os dois braços sobem da borda de baixo e fecham em "A" na arma. A mão esquerda aponta um pouco para cima, na linha do braço dela.
3. **Antebraço é osso: não dobra.** A dobra inteira acontece em 3,6 cm, em duas juntas: uma no vinco do pulso e outra 1,5 cm adiante, com um osso (`carpo1`) no meio girando perto da metade. Não espalhe a dobra pelo antebraço: vira mangueira.
4. **Pulso chato:** 6,0 por 4,1 cm, com o caroço da ulna no dorso, lado do dedinho.
5. **Tendão some antes da dobra** (a cinta segura) e não passa de 0,9 mm. Veia em relevo atravessando a dobra também vira cabo: alise.
Limites do punho: 40 para o dorso, 38 para a palma, 28 para o dedinho, 14 para o polegar.
**Dobra de pele é sombra,** nunca fio claro.
**Mira na tela:** mostra para onde o cano aponta de verdade, abre com movimento e coice, some ao mirar.
**Pegada:** vão entre polegar e indicador colado no rabo do cabo, bem alto; três dedos na frente; a esquerda tapa o vão do lado, dedos por cima dos dedos, os dois polegares para a frente; indicador deitado no corpo da arma até a hora do tiro.
**Pente:** palma para cima, base no meio da mão, indicador subindo pela frente. **Ferrolho:** mão por cima, polegar para o peito, mindinho para o cano, **cotovelo abre**.

## Como as duas mãos se encontram (volta 7, 23h35)
O Victor: "precisa melhorar o jeito que as mãos se encontram". Estudo com fotos de instrutor, dois guias de pegada e uma pessoa posando. O que todos repetem:
1. **Sem vão.** O calcanhar da mão de apoio tapa o pedaço do cabo que a mão forte deixou livre, e as palmas se encostam. Medido na nossa: era 7 mm de ar, ficou em 2 ou 3.
2. **Palma em pé.** O dorso da mão de apoio olha para o lado, quase nada para baixo. Se a palma vira para cima, vira pires de xícara, e o antebraço quebra o pulso para segurar.
3. **Dedos por cima dos dedos.** Os quatro da esquerda cobrem os nós dos três da direita, juntos, com o indicador encostado por baixo do guarda-mato.
4. **Dois polegares para a frente, do mesmo lado.** O de apoio vai mais baixo e mais adiante; o forte descansa atrás dele. Nunca cruzados, nunca atrás do ferrolho.
5. **O antebraço chega uns 20 a 30 graus por baixo,** e a dobra é pequena: a mão continua a linha do braço.
Foto: `fotos/encontro-das-maos.jpg`. Pose: `esquerda_apoio` no `poses.json`. **Ainda dá para ver** uma janelinha do cabo entre os dois polegares, de lado.
**Pente:** a arma deita 14 graus para o lado e a mão gira em volta do pente, senão o antebraço torce 100 graus. Agora torce 63.
**Dobra de pele do pulso:** relevo forte vira arranhão na luz. A folha de relevo é amaciada só onde passa de 0,18.
**Engatilhar:** arma guardada vem sem bala na agulha. O primeiro clique puxa o ferrolho; **E** puxa quando quiser. Se já tinha bala, ela pula fora e some da conta.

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
