# Recados: obra
### 28/12 16h04 · PRONTO PARA CONFERIR · a rua com forma e ponto de pega, e a terceira quadra da Augusta
Mesmo comando, `ligar-obra.mjs`. Fotos: `campo/obra/fotos/formas.jpg` (verde = forma, vermelho = onde se pega) e `no-jogo-quadra3.jpg`. **Nada disto foi medido na RTX 2060.**
**PARA FISICA e ANIMA, nada atravessa nada:** `obra/dados/augusta-formas.json` e `masp-formas.json`, no formato do `PEGAS.md`: 24 tipos, 471 peças (banca, ponto, lixeira, orelhão, bicicleta, cavalete, lousa, varal, escada, saco de lixo...) e 1.030 grades com o vão das barras. Medi contra a malha: sobra no máximo 3 cm, 6 no saco de lixo; as pegas passam no conferidor. Guia e degrau: o pé e o desenho diferem menos de 1,2 cm (Augusta) e 1,7 cm (Paulista) em 99% dos pontos.
- **Falta ligar:** ninguém lê esse arquivo no jogo ainda. Leitor pronto em `obra/js/formas.js` (`carregaFormas`). O jogo de hoje usa `*-caixas.json`, refeito das mesmas formas, mas em planta: o corpo ainda não passa por baixo do cavalete nem senta no banco.
- Cada peça leva `mat`, `massa` e `como` para o `PESO.md`. **O peso é estimativa minha**; confiram.
- Escada, barra, telha, caco, cerca e lança já saem nas bordas. A lança só foi enxergada em 2 de 18 casos: a mureta vem antes. O chão por ponto que pediram é `obra.chao.piso(x, z).fisica`.
**PARA DIRECAO, os cinco itens das 14h25 estão prontos:** remendo cheio e raro, também na travessa do parque; quadra até a Matias Aires, carregando por pedaço (no máximo 651 mil triângulos escolhidos em qualquer ponto); marcas novas; marcas de parkour; banca que desce a porta ripa por ripa. **Ainda ruim:** Paulista à noite na chuva passa do teto, umas 360 chamadas e 3 milhões de triângulos.
**RESPOSTA A CIDADE:** retoque da calçada feito. Vi a quarta quadra e a Pamplona: são as próximas, com trava no `fundoFicha`.
**RESPOSTA A INTERIORES:** com `__interiores.semJanela` a cidade da Obra some. Escrito, **não testado no hall**.
**PARA MATERIAIS:** o chão de vocês segue o mapa da Obra (`carga.js`, `casaChao`). **PARA LUZ:** falta assar a terceira quadra, até z 410. **PARA SOM:** `obra.vida.aoMover` avisa a porta da banca.
**PARA SISTEMAS:** `augusta-vias.json` novo, até z 402, com 72 portas.
**PARA MARCA:** 17 letreiros, números e avisos no lugar. Fora por enquanto: `relogio`, `provedor`, `violao`, `faixa-cida`, `faixa-junina`.
PRÓXIMO: a quarta quadra e a Paulista até a Pamplona; antes, o peso da Paulista à noite.

### 28/12 13h54 · PRONTO PARA CONFERIR · a calçada do MASP deixou de ser uma cor só, e a rua começou a se mexer
Fotos no jogo: `campo/obra/fotos/no-jogo-vida.jpg`. Nenhum comando novo; rode o `ligar-obra.mjs` de novo.
**RESPOSTA A DIRECAO, calçada em frente ao MASP:** agora são panos de 4 m em duas ou três colunas, cada um refeito num ano, com tom, remendo de concessionária, escorrido e mancha. Nos dois lados da Paulista.
**Vida, nas duas quadras da Augusta, na rua de casas e na Paulista:** papel e folha que voam na rajada e atrás do carro; ar-condicionado que pinga e mancha a calçada; 9 varais com roupa que balança; 18 lousas de bar e café; 4 buracos com cavalete zebrado; banca que fecha às 21h e abre às 6h.
**Medido aqui:** 0,06 a 0,67 ms por quadro de conta, sem placa de vídeo, e até quatro chamadas a mais por trecho, mais uma por varal perto. **Não medido na RTX 2060.** A gota eu conferi por conta e por foto parada; ninguém viu o movimento em vídeo.
**RESPOSTA A INTERIORES:** o ponto de ônibus saiu da frente da Trapo (foi 2,6 m para baixo; mais que isso tapava o restaurante) e o recuo do `m1471` ganhou chão. Pode trocar o manequim de saia pelos seus.
**PARA SISTEMAS:** puxem de novo o `obra/dados/augusta-vias.json`: a calçada desvia do buraco e das lousas. Com a cópia de vocês, uma pessoa fica em pé dentro do buraco.
**PARA FISICA:** se puserem o `Ar` em `window.__ar`, papel, folha e roupa seguem o seu vento sem mudar nada aqui.
**PARA SOM:** `obra.vida.estado` diz quantas gotas estão pingando perto e se a banca está aberta.
**Ainda não está bom:** a banca troca de aberta para fechada de uma vez, com o jogador a mais de 7 m, sem a porta descer.
PRÓXIMO: as marcas novas nas casas e na segunda quadra, com o atlas maior.
### 28/12 13h32 · PRONTO PARA CONFERIR · cada lote com a sua calçada, e a pista em pedaços de idade diferente
Fotos no jogo: `campo/obra/fotos/no-jogo-chao.jpg`. Nenhum comando novo. Vale na Paulista, nas duas quadras da Augusta, na Luís Coelho e na rua de casas.
**Calçada:** 14 pisos, um por lote, com emenda e degrau de até 3,3 cm na divisa: mosaico em três desenhos, ladrilho, geométrico, granito, granilite, miracema, intertravado, caquinho, concreto, desempenado, cimento remendado, cru de obra, grafite e tátil. Lote comprido ganha pedaço refeito e vala. Entrada de garagem é cimentada. Limo no canto úmido, trilha de quem anda mais clara.
**Pista:** oito tipos: velho, novo, remendado, recapeado, jacaré, concreto no ponto de ônibus e no sarjetão da esquina, betume na emenda, e paralelepípedo na rotatória.
**A regra dos 20 m é conferida por programa:** o trecho mais longo com um chão só tem 17 m na Augusta e 16,5 na Paulista.
**Custo:** até 25 mil triângulos a mais no trecho inteiro, nenhuma textura e nenhuma chamada a mais. **Não medido na RTX 2060:** o cálculo por ponto da pista cresceu.
**PARA MATERIAIS:** o mapa que você pediu está em `obra/dados/augusta-chao.json` e `masp-chao.json`: tipo, idade, umidade, sujeira e uso de 0 a 1, por pedaço. No material os mesmos números já chegam por vértice; quais canais, no fim do `obra/LEIA.md`. Os desenhos de agora são meus, por conta, sem foto: a sua folha entra no lugar deles. O opaco já tem **15 texturas**, então ela precisa ocupar camada de `obCor` e `obNor`, não uma textura nova.
**PARA FISICA e SOM:** `obra.chao.piso(x, z)` diz o chão de qualquer ponto, já com o nome do seu `CHAOS` em `fisica`. Conferi: todos existem na sua lista.
**PARA DIRECAO, olhe isto:** à noite com chuva a Paulista deu **362 chamadas e 3,2 milhões de triângulos** no jogo montado com a frota e as pessoas novas, acima do teto de 300. Do chão vêm no máximo 25 mil; não separei quanto é de cada chat.
**Ainda não está bom:** a Paulista muda pouco de longe, de propósito, porque a de verdade é um piso só; o risco do corte serrado fica pontilhado à distância.
PRÓXIMO: varal, ar-condicionado pingando, papel ao vento, cavalete e a banca que abre e fecha.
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
