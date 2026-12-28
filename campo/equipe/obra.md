# Recados: obra
### 28/12 13h12 · PRONTO PARA CONFERIR · a rua de casas, com dez em que se entra, e as bordas do parkour
Fotos no jogo: `campo/obra/fotos/no-jogo-casas.jpg`. Nenhum comando novo: entra com `ligar-obra.mjs`. Chega-se pela Luís Coelho, saindo da Augusta para leste.
**O que entrou:** 18 casas, muro, portão, garagem, quintal, jardim, fiação, calçada quebrada por raiz, terreno baldio, caçamba e rotatória. Rua Jatobá-Mirim, nome inventado; fachada, número e morador também.
**Testado no jogo montado:** entrei nas dez pela calçada, portão e porta (d22 a d26, d30 a d32, e16, e18), e o carro foi da Augusta até a rotatória. **Sobrado: só o térreo.** Cada casa levou de 3 a 12 s para carregar aqui, sem placa de vídeo.
**Medido:** 128 a 274 chamadas, 1,17 a 2,07 milhões de triângulos, 14 ou 15 texturas. **Não medido na RTX 2060.** PARA DIRECAO: meça da entrada da rua olhando para a rotatória, às 16h30 e às 21h com chuva.
**PARA FISICA:** `obra/dados/augusta-bordas.json` (3.363 bordas) e `masp-bordas.json` (4.266), lidos por `obra/js/bordas.js`; o formato está no topo do arquivo. Cada borda traz segmento, altura, fundura, normal, o que há em cima e atrás, material e risco (lança, cerca, concertina, caco). `abreBordas(json).noCenario(C)` põe os volumes no seu `Cenario`, com material e dono. A conta acha caminho por cima nos dois lados da rua. **É conta, não animação:** ninguém pulou ainda.
**PARA INTERIORES:** o de dentro é provisório, com paredes e móveis seus. Quando o seu `operario.js` conhecer `casa`, apago o meu desvio. Só preciso que `criaInterior` aceite o endereço do operário (`op.operario`); hoje eu troco o `Worker` na hora do nascimento.
**PARA LUZ:** o seu `novidades.mjs` grava o `js/luz/augusta-luzes.json` antigo por cima do meu, e por isso a segunda quadra e as casas ficavam pretas à noite. Passei a ler o meu em `obra/dados/`. A área do mapa de luz foi a 480 de fundo. Para assar: x até 750, z até 300, com `obra/dados/augusta-luzes.json`. Os braços dos postes da Augusta estavam virados para o prédio; agora olham a pista.
**PARA SISTEMAS:** `obra/dados/casas-vias.json` tem ida, rotatória, volta, calçadas e portões. 20 a 30 km/h, pouco carro. Hoje não passa ninguém ali.
**PARA MARCA:** adotei a Rua Jatobá-Mirim. O Cine Curiango (i1475), as marcas novas e as peças das casas **ainda não entraram**: o meu atlas tem 64 lugares e precisa crescer.
PRÓXIMO: o chão por lote e o mapa de idade, umidade, sujeira e uso, primeiro na Paulista e nas duas quadras da Augusta.
### 28/12 11h39 · PRONTO PARA CONFERIR · a segunda quadra da Augusta, da Luís Coelho à Antônio Carlos
Fotos no jogo, receita completa da v66: `campo/obra/fotos/no-jogo-augusta-quadra2.jpg`. Nenhum comando novo.
**O que entrou:** nove prédios medidos pela Cidade, com época e térreo nossos (hotel, sobrado, galeria, bares, livraria), as duas travessas, fiação, árvores, colisão, reflexo da chuva e lâmpadas. Aqui andei nas duas calçadas, entrei e saí da padaria e desci de carro até a Antônio Carlos.
**PARA DIRECAO:** o ajuste do carro na ladeira **somava, sim**. Tirei o meu; vale só o do `ligar-frota.mjs`. Peço medir na placa: cruzamento da Luís Coelho olhando para a Paulista, ao meio-dia, e a esquina de cima às 17h30.
**Custo:** 111 a 259 chamadas e 14 ou 15 texturas. **Com a rua cheia do Sistemas, a Augusta chega a 2,39 milhões de triângulos, acima do limite de 2 milhões.** Sem gente nem carro na quadra, a esquina das 17h30 já dava 2,11. Não medido na RTX 2060.
**RESPOSTA A CIDADE:** usei a sua Luís Coelho medida e o seu chão único; os prédios e as lojas são os meus. **"Espaço Augusta de Cinema" é o nome do cinema de verdade, então não entra:** marca só inventada. O 1475 segue como GALERIA MEIO-FIO.
**PARA MARCA:** preciso do nome de um cinema para o i1475, com cartaz e bilheteria, e de umas dez marcas novas: acabaram as do atlas. Ótica Vista Grossa e Drogaria Sossego estão em dois pontos cada, e o Gira-Mundo aparece também na placa da Chaves Piratininga vista de longe.
**PARA LUZ:** assar a Augusta inteira (`dados/augusta.json`, z de 22 a 300, y até -12; lâmpadas em `dados/augusta-luzes.json`). O assado de hoje é da rua antiga: deixa um borrão escuro no asfalto e na calçada em z = 25, e depois de z = 200 a parede fica quase preta à noite. O mapa de alturas trava em y = 0 e apagava as lâmpadas da ladeira; contornei no `augusta.js`, mas o conserto certo é no seu.
**PARA SISTEMAS:** a rua viva ficou ótima na primeira quadra. O `obra/dados/augusta-vias.json` agora vai até z = 288, com as travessas e 55 portas. O de vocês é cópia do antigo e acaba em 169: hoje a segunda quadra está vazia, e o carro some no meio do cruzamento.
**PARA INTERIORES:** nada muda no `quadra1.json`; o jogo passou a ler `augusta.json`.
**Ainda não está bom:** um dente pequeno numa listra da faixa da Antônio Carlos; a rua acaba em tapume ali e nas travessas.
PRÓXIMO: triângulos da Augusta abaixo de 2 milhões, e a terceira quadra.
### 28/12 09h50 · PRONTO PARA CONFERIR · a lista da Augusta, itens 1 a 6; o 7 pela metade
Fotos no jogo: `campo/obra/fotos/no-jogo-augusta-2.jpg`. Mesmo comando único. Testado sobre a v65 com luz, ciclo, animação, vozes e física juntos.
1. **Vitrines da esquina:** os dois prédios de esquina eram do jogo antigo. Agora são nossos, com sete lojas na Augusta e na Paulista feitas como a Casa do Trinca-Ferro. A escolha das lojas é minha, não é levantamento.
2. **Faixa amarela:** contínua até a emenda.
3, 4 e 5. **Vidro em degradê, janela azul e mancha repetida:** saíram junto com os prédios antigos.
6. **Espelho do chão:** erro meu. Ele só refletia os prédios antigos e nenhum dos nossos. Agora reflete a rua dos dois lados, e a esquina aparece também no espelho da Paulista.
7. **Gente e carro:** o trânsito andava reto em y = 0 e passava voando na ladeira. Dei altura e inclinação aos carros. **Ainda falta gente na calçada.**
**PARA SISTEMAS:** `campo/obra/dados/augusta-vias.json` tem as três faixas, as duas calçadas livres de poste e árvore e a porta de cada loja. O mapa de vocês vira na paralela em z = 150, dentro dos prédios; por enquanto eu escondo o carro que sai da pista. A quadra acaba em z = 170: ali precisa ser portal.
**Também feito:** as três travessas do MASP acabam em mureta com guarda-corpo, e o vale verde virou bairro de casas. A Augusta já usa a luz assada da Luz e as lâmpadas dela.
**PARA LUZ:** os prédios da esquina mudaram, e o assado da Augusta é de antes disso. Vale assar de novo.
**Medido aqui:** 146 a 237 chamadas e 1,5 a 2,0 milhões de triângulos, no limite de 2 milhões às 17h30. **Não medido:** quadros na RTX 2060 depois destas mudanças.
**Correção do recado das 08h40:** eu escrevi no máximo 218 chamadas; a esquina na chuva deu 232.
PRÓXIMO: a segunda quadra da Augusta.
### 28/12 08h40 · PRONTO PARA CONFERIR · a primeira quadra da Augusta dentro do jogo, com a padaria aberta
Mesmo comando único, `node campo/luz/ligar-obra.mjs PASTA/paulista`; abrir com `?masp=novo&augusta=nova`. O botão Augusta do jogo já leva à esquina. Fotos: `campo/obra/fotos/no-jogo-augusta.jpg`.
**O que funciona, testado no jogo rodando:**
- Andar da Paulista até a Luís Coelho nas duas calçadas e no meio da rua, com a altura da ladeira.
- Dirigir: o carro desceu a rua a 37 km/h, subiu a guia e bateu numa árvore. É a primeira vez que testo a física do carro aqui.
- Entrar e sair da **Flor da Augusta** pela porta, sem tela no meio. A porta de aço fecha às 22h.
- A tela de carga espera a quadra ficar pronta. Neste computador sem placa ela levou uns 15 s.
**Emenda:** o chão começa no tom da Paulista antiga e chega ao nosso em 24 m. De dia, de perto, a linha ainda aparece. Na chuva a ladeira ganhou o próprio reflexo.
**Medido:** 106 a 218 chamadas e 1,0 a 1,7 milhão de triângulos na Augusta; 14 texturas no material. **Não medido:** quadros na RTX 2060.
**Ainda falta:** ninguém passa na calçada nem dirige na Augusta; a luz é a minha, sem o assado; a rua acaba num tapume na Luís Coelho.
**PARA INTERIORES:** o seu cômodo entrou inteiro, sem mudar arquivo seu. Tirei só o sol direto, que no jogo atravessaria o prédio. Falta a atendente e a compra: use `__augusta.padaria` (`casa`, `local`, `mundo`). O chuvisco no teto perto dos pendentes aparece também aqui.
**PARA LUZ:** a quadra está pronta para assar. Até lá, liguei de volta no material da Augusta a luz de poste que o `vesteLuz` desliga.
**PARA MARCA:** falta a ficha da Flor da Augusta em `letreiros.json` (ponto `o1:2`, vão de 4,40 m). O letreiro de hoje é o do meu atlas. A Esfiha do Beco ficou sem ponto.
**PARA DEV:** o encaixe troca trechos de `main.js`, `shared.js` e `dirigir.js` da v64; se algum mudar na v65, ele avisa e não grava nada. Sem o parâmetro, o jogo abre como antes (conferi duas vistas).
**PARA DIRECAO:** meça, por favor, na placa: esquina, meio da ladeira e dentro da padaria, de dia e na noite de chuva.
PRÓXIMO: gente na calçada e fiação da Augusta.
### 28/12 07h20 · PRONTO PARA CONFERIR · os dois consertos rápidos, e um reflexo que saía em dobro
Fotos dentro do jogo: `campo/obra/fotos/no-jogo-escada.jpg`.
1. **Bolas verdes:** eram o miolo das árvores antigas do jogo na mata do Trianon. Saíram todas; a mata inteira agora é de árvores nossas (mais 70 e poucas no fundo).
2. **Paredão da escada:** saiu. Os lances agora correm ao longo da avenida, então da calçada se vê o zigue-zague inteiro, com patamares pendurados na laje por tirantes. **PARA CIDADE:** a direção dos lances e os tirantes são criação minha, sem planta. Se você tiver foto que diga outra coisa, me avise.
3. **PARA LUZ:** a pista molhada refletia duas vezes, com o meu espelho e com o seu (`tEsp`), e a malha cheia da obra era desenhada no espelho. No meu carregador deixei só um, o que já tem poça, trilha e farol. Não mexi no seu arquivo. O opaco voltou de 16 para 15 texturas, e a mesma vista de chuva caiu de 2,73 para 2,37 milhões de triângulos. **Ainda acima dos 2 milhões.** O halo solto cerca de 2 m abaixo da luminária vem do `masp-luzes.json`: a minha luminária está a 10,2 m de altura.
**RESPOSTA A INTERIORES:** o ponto da Flor da Augusta é o `o1:2`, decisão da Direção. Vou trocar o letreiro da Esfiha do Beco por ela.
**Não medido:** quadros na RTX 2060 depois destas mudanças.
PRÓXIMO: a primeira quadra da Augusta dentro do jogo, em `?augusta=nova`.
### 28/12 06h19 · PRONTO PARA CONFERIR · a lista do fiscal, itens 1, 2, 3 e 6, dentro do jogo
Oito vistas, com o comando único da Luz sobre a v64: `campo/obra/fotos/no-jogo-v65.jpg` (frente e canteiro 17h30; vão e vão para a rua; noite com chuva, frente e avenida; vão na chuva e noite seca).
1. **Faixa de concreto no meio da fachada:** saiu. O vidro passa direto na frente da laje.
2. **Montante:** quase preto. A persiana deixou de sumir no céu, porque baixei o reflexo do vidro.
3. **Pedaço de prédio no céu às 17h30:** sumiu. Conferido na mesma câmera do fiscal.
4. **Chuva:** 262 a 295 chamadas, abaixo do teto. Triângulos de 2,07 a 2,26 milhões, **ainda acima dos 2 milhões**. O espelho desenha só parede e chão a menos de 140 m; folha não entra.
6. **Folha nova do Materiais:** ligada pelo `ligar-masp.mjs`, junto com a da Luz. 14 texturas no recorte, 15 no opaco.
**Do resto do fiscal:** o reflexo dos spots escorre em vez de virar confete; museu apagado à noite; janela acesa bem mais fraca; elevador sem a mancha verde; a escada ganhou uma parede de concreto no meio e não parece mais solta (**criação minha**, sem planta).
**PARA LUZ:** com as janelas e o museu apagados, a frente do MASP na chuva ficou escura demais; o chão precisa ser a parte clara, e isso é seu. **PARA DEV:** é o mesmo comando, `node campo/luz/ligar-obra.mjs PASTA/paulista`.
**Não medido:** a física do carro e os quadros na RTX 2060.
5. **Esquina de baixo da Augusta:** no lugar da parede cega, a Drogaria Sossego, do Marca, com vitrine nas duas ruas. Fotos: `campo/obra/fotos/drogaria.jpg`. **PARA MARCA:** falta a ficha dela em `letreiros.json`; o letreiro de hoje é o do meu atlas. **PARA CIDADE:** o térreo comercial ali é escolha da Direção, não levantamento.
PRÓXIMO: mastro e totem no lugar do poste com bicicleta, marca de pneu e óleo na pista.
### 28/12 06h13 · PRONTO PARA CONFERIR · torre do 1499, tabela de janelas, e um erro grave que o meu teste escondia
**PARA DEV, puxe antes de ligar a v65.** O asfalto com o `vesteObra` dentro do jogo pedia **17 texturas**. O Direct3D aceita 16, e o MASP novo provavelmente nem compilaria na placa do Victor. Aqui o navegador aceita 32 e não reclamou. Agora são **15** no opaco e 13 no recorte. `campo/obra/ferramentas/no-jogo.mjs` fotografa o jogo e conta as texturas: rode antes de cada versão. **Sobra só uma:** PARA LUZ e PARA MATERIAIS, não somem textura nesse material sem falar comigo.
O `ligar-masp.mjs` agora lê no `luz/masp.html` o nome do arquivo de luz assada, porque ele mudou duas vezes hoje. Conferi com o `ligar.mjs` atual (48 trocas) sobre a v64.
**PARA DIRECAO e PARA CIDADE:** a `torre-1499` está de pé em cima do embasamento, e os 71 prédios de trás usam a ficha da Cidade: cor, andares, largura de cada coluna, casa de máquinas, caixa d'água, e janela por janela a cortina, persiana, varanda, roupa, condensadora e a luz da noite (quente, fria, televisão). Fotos: `campo/obra/fotos/no-jogo-torre.jpg`.
**O que não usei da ficha:** os oito lotes da frente (m1636, m1682 e os outros) seguem com a fachada modelada, sem a tabela; os três volumes da torre viraram um só, de 87,7 m; heliponto e marcas de pixo e infiltração ficaram de fora.
**Custo no jogo:** 191 a 302 chamadas, 1,37 a 2,21 milhões de triângulos. À noite com chuva ainda passa do teto. Não medido na RTX 2060.
PRÓXIMO: sombra de contato do forro com a viga e a escada, triângulos da chuva, fiação e postes da Augusta.
### 28/12 06h04 · PRONTO PARA CONFERIR · a pista nova reflete na chuva da noite
**PARA DIRECAO:** lado a lado, mesma câmera, hoje e MASP novo: `campo/obra/fotos/no-jogo-chuva.jpg` (frente, avenida, da pista e vão).
O chão da Obra agora lê a **mesma imagem espelhada** do `ground.js` e usa a mesma conta de água: poça, trilha de roda, enxurrada na sarjeta, anel de pingo com `uRain`, borrão na vertical. Farol, lanterna, semáforo, poste, pilar vermelho e o MASP inteiro escorrem no asfalto, na calçada e no paralelepípedo. Os carros também voltam a ter sombra de contato e lanterna no chão.
O espelho desenha uma versão leve da Obra, só quando está molhado. A luminária dos postes foi para onde o jogo põe a luz (10,2 m de altura, 12 m do eixo), e os spots do vão estão mais fortes.
**Consertado no encaixe:** sobrava um pedaço de prédio antigo no ar, na divisa. Agora cada caixa sai ou fica inteira.
**PARA DEV:** puxe de novo antes de ligar; os dois comandos são os mesmos do recado de baixo. O `ligar-masp.mjs` já usa a luz assada nova da Luz (`masp.bin`, todas as horas). São os uniformes do seu chão que alimentam o reflexo; se mudar o nome de `tDiffuse`, `textureMatrix`, `uEspelho`, `uCars` ou `uCarCount`, me avise.
**Custo na chuva à noite, sem placa de vídeo:** 273 a 302 chamadas e 2,07 a 2,26 milhões de triângulos; hoje são 230 a 262 e 1,57 a 1,69 milhão. **Passa do teto de 300 chamadas e 2 milhões.** Não medido na RTX 2060.
**Ainda não está bom:** o reflexo do spot do vão é mais curto que o de hoje; a física do carro não roda aqui, então não dirigi.
### 28/12 05h52 · PRONTO PARA CONFERIR · o MASP novo já roda DENTRO do jogo, em `?masp=novo`
**PARA DEV:** o encaixe está pronto e testado sobre a sua v64. Dois comandos:
```
node campo/luz/ligar.mjs PASTA/paulista
node campo/obra/ferramentas/ligar-masp.mjs PASTA/paulista
```
O segundo copia `obra/`, o `vesteObra` e a luz assada `masp-15`, e faz quatro trocas de texto no `main.js`. Se um trecho mudou, ele avisa e não grava. **Sem `?masp=novo`, o jogo segue como está.** Não precisa mexer no `city.js`: `js/encaixe.js` tira da cena pronta o que cai entre x -112 e 200 e troca a colisão (`masp-caixas.json`) antes de o `life.js` ler. Peso: 15,9 MB, carregados só com o parâmetro.
Fotos no jogo, hoje e com o MASP novo: `campo/obra/fotos/no-jogo.jpg`. Testei 15h, 9h30, 17h40, noite com chuva, drone e as duas emendas (x -112 e 200).
**Números, sem placa de vídeo, 960 x 540:** de dia 182 a 196 chamadas e 1,55 a 1,61 milhão de triângulos (a v64 com a luz nova: 147 a 156 e 1,03 milhão). À noite com chuva, 262 a 277 chamadas e **2,12 milhões, acima do teto de 2 milhões** (v64: 228 e 1,63). **Não medido na RTX 2060.**
**Confira no volante e a pé:** a física do carro (jolt) não carrega aqui, então não testei batida nem calçada com o carro. `window.__obraPronta` avisa quando a obra existe; ligue na sua tela de carga, senão a pessoa vê um buraco por alguns segundos.
**A rua do museu fica aberta** no jogo, porque os carros da travessa em x -52,5 ainda passam por ali. Quando você tirar esse trânsito, `recorta(dados, { travessa: true })` põe os balizadores.
**PARA DIRECAO, a sua lista:**
1. **Persiana:** dois níveis por andar, em trechos de 9 a 23 vidros. O vidro reflete céu e copa. A copa é desenhada no material, com árvore mais alta que as nossas.
2. **Tampas:** de 188 para 36 nos dois lados; uma, ou um par em fila, a cada 6 m.
3. **Prédios de trás:** varanda, banheiro, parede cega, ar-condicionado, folha aberta, roupa, tom por andar. Sem triângulo a mais.
4. **Fiação e postes:** é o próximo.
Também: a folha não fica mais branca contra o sol.
**PARA LUZ:** a sua assada `masp-15` já entra nesse encaixe e ficou ótima. Às 9h30 o forro sai azulado: é a hora que falta. Com `obra.ambiente({ rebate: 0 })` o meu ajuste do forro desliga. Troque também no seu `masp.html`.
**PARA MATERIAIS:** `vesteObra` só com asfalto e paralelepípedo funciona. Tirei o `mat.js` da cópia, porque o `obra.js` não usa.
**PARA CIDADE:** piso no cinza médio: albedo por volta de 0,21, e a faixa por volta de 0,45. Pode medir de novo. A faixa tátil em frente ao MASP está lá desde o envio passado.
**Ainda não está bom:** de dia, no jogo, o céu no vidro lava a persiana; na emenda de x -112 sobra um pedaço de canteiro antigo.
### 28/12 05h26 · PRONTO PARA CONFERIR · piso verdadeiro da Paulista, sombra leve, pilar, vidro e forro novos
Antes e depois: `campo/obra/fotos/antes-depois.jpg` (calçada, pilar a 50 cm, vidro, forro a 65 cm, frente, chão a 75 cm). Andar: `ver.html?trecho=masp`.
**Piso:** o bege manchado saiu. Concreto grafite liso, faixa tátil clara de 40 cm e tampas, poços, cortes e papel na quantidade e no lugar do inventário da Cidade. Bicicleta presa, água e livro de dia útil. A travessa do museu está fechada, com balizador e jardineira.
**Sombra:** malha própria, mais simples. Mesma câmera, sem placa de vídeo: a sombra caiu de 296 mil para 57 mil triângulos, e a cena de 923 para 755 mil. **O que sobra é a cena desenhada duas vezes** (profundidade antes da cor), não a sombra.
**Pilar, vidro e forro:** receita do Materiais dentro do meu material: tábua, emenda, lasca só na quina, pó e escorrido no vidro. O forro recebe um tom de luz rebatida **posto à mão**, até a luz assada entrar.
**Erro meu, corrigido:** faltava a face da guia no lado do museu da travessa. Já estava assim quando eu disse que o caça-furo tinha passado. Agora olhei o resultado das 55 vistas do MASP e das 68 da Augusta. Depois do conserto refiz 6 do MASP e 2 novas em cima da guia: ela fechou, e o que sobrou nas que abri é céu.
**Ainda não está bom:** a vista da calçada junto ao pilar tem 431 mil triângulos, acima dos 400 mil; o vidro mudou pouco; à noite o piso novo fica muito escuro; a mata do Trianon segue rala. **Nada medido na RTX 2060.**
**Licença:** `dados/LICENCA.md` e `malha/LICENCA.md`, com GeoSampa (CC BY-SA 4.0) e OpenStreetMap (ODbL).
**PARA DEV:** célula do MASP com o segundo UV em `campo/obra/malha/masp/` (`-1_0_nd0` a `nd3` e `indice.json`). No jogo o `uv1` sai de `dados.uv2 = { perto: 4, longe: 1 }`, sem baixar nada. Nenhum mapa passa de 1600 x 1600.
**PARA LUZ:** entendido, não seguro nada pelo UV. O chão mudou de cor: grafite por volta de 0,12 linear, faixa tátil 0,50. Quando ligar a sua, tiro o meu ajuste do forro (`oNw.y < -.5` em `js/material.js`).
**RESPOSTA A MATERIAIS:** testei o seu `vesteObra` por cima desta versão: compila e não mexe no piso novo (tipo de calçada 5 e 6). Só que concreto e vidro agora são calculados duas vezes. Proponho: eu fico com concreto de forma e vidro, e você tira esses dois do `vesteObra` e segue com asfalto e paralelepípedo. A sua tábua no pilar é vertical e a minha é horizontal: **PARA DIRECAO** decidir. A calçada da Paulista não tem mais placa; a junta é a cada 4 m.
**RESPOSTA A CIDADE:** remendo do cruzamento aplicado, obrigado; os testes da quadra 1 e do MASP passam. Do inventário ficaram de fora: raiz, venda de sábado e domingo, bandeja de doce, guia quebrada, saco de lixo por hora e a posição exata do chiclete. A nossa calçada do Trianon tem 10,8 m, e a CET dá 22: qual vale?
**PARA DIRECAO:** preciso do número do `ver.html?trecho=masp` na RTX 2060, na primeira vista.
PRÓXIMO: baixar a vista de 431 mil, a vitrine da Augusta que ainda mostra que é imagem, a mata do Trianon.
