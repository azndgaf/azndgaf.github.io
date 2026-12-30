# Armeiro: missão (Direção, 30/12/2026, 03h45)

## 30/12, 13h55: V9, SEGUNDA VOLTA. O VICTOR TESTOU: "quero olhar pra arma e falar, É REAL"
Palavras dele: "ainda precisa de muito trabalho, as cápsulas estão atravessando, ele não tem animação cocking the gun depois que recarrega, precisa refinar legal e mais detalhamento com a ajuda do Designer de interiores". E do som: "tá meio cagado, as munições caindo parece colher batendo". **A forma está aprovada, não mexa nela.** A Direção abriu quadro a quadro e mediu; as causas:

### A. Cápsula atravessando: está 30 mm à frente do lugar (`provas/v9-capsula-atravessa.jpg`)
A janela vai de x −9,4 a 22 com o ferrolho fechado. Aberto (36 mm atrás), ela está em **−45 a −14**. O estojo nasce em **−2**, dentro do aço maciço.
1. **Ele viaja com o ferrolho:** a base fica encostada na face de trás da janela (centro em −9,4 − s + 9,5) de s = 0 até s ≈ 31. Só se vê pela janela.
2. Aí gira em volta da borda direita e sai para a direita, para cima e um pouco para trás. Nunca cruza aço.
3. **Estojo preso na trava:** entalado de pé **entre a face do ferrolho e a borda do cano**, encostando nas duas. Com s = 11,5 a face está em −21.
4. **Teste automático, antes de mostrar:** em cada quadro de 2 ms, nenhum ponto do estojo a menos de 0,2 mm de dentro de ferrolho, cano, corpo ou mira. Rode nos 5 estados, 40 tiros, os 6 gestos e a recarga; o pente também entra no teste. Zero é a nota de passar.
5. No chão: quica, rola em curva (a base é mais larga) e para. Um não atravessa o outro nem o pente.

### B. Armar depois de recarregar (falta)
| Situação | O que se vê |
|---|---|
| **Vazia**, ferrolho aberto | pente entra com batida, pausa de 0,12 s, o ferrolho é **puxado 2 a 3 mm para trás** (a arma inclina e recua junto), **segura**, solta e bate com força. A bala é vista entrando |
| **Com bala na câmara** | conferida: puxa 8 mm devagar, aparece o latão, solta. Não joga bala fora |
| Variações | três de cada, sem repetir a anterior: puxar por cima, dar o tranco com a palma, soltar pelo retém. Velharia precisa às vezes de duas puxadas |

São **três tempos separados: puxa, segura, solta.** Hoje é um estalo só de 55 ms, ninguém vê. O corpo da arma responde a cada um. O enquadramento acompanha: hoje a arma sai pelo alto da tela na recarga.

### C. Som: usar o gravado, que já é nosso
- **Colher batendo:** o `tilinta` é som inventado, cinco senos fixos, sempre igual. **Já temos cápsula gravada:** `som/arquivos/capsula/capsula-concreto-1 a 6` (mais asfalto, metal e poça). Sorteie sem repetir, tom de 0,94 a 1,06. **O arquivo inteiro já traz os quiques:** toque uma vez no primeiro toque no chão, não a cada quique. Volume baixo: ela cai a 1,5 m do ouvido e o tiro acabou de tocar.
- **Inventados também: `pente`, `soltou`, `preso1 a 3`.** Troque por pedaços de `arma/pistola-ferrolho.flac` e `pistola-pente-sai.flac`, e pelos três que a Direção gravou em `som/arquivos/arma/`: `pistola-pente-cai-1`, `pistola-pente-cai-2`, `pistola-raspa-1`.
- **Tiro:** hoje cai em 0,07 s, seco como estalinho. Camadas: estalo, corpo grave (80 a 160 Hz), mecânica do ferrolho 30 ms depois e cauda da sala, com `pistola-longe` a −14 dB. Teto de pico em −1 dB.
- **Armar tem dois sons separados:** puxar e soltar.

### D. "É REAL": com o Designer de interiores 1, em `DE-PERTO.md`
Ele critica cada volta; você corrige; **três voltas no mínimo**. Hoje, a 20 cm, ferrolho e corpo parecem o mesmo plástico cinza.
1. **Dois materiais que se separam num olhar:** aço tratado, acetinado, com reflexo que corre quando gira; polímero fosco, com grão e quase sem reflexo.
2. **Encontros:** folga escura entre ferrolho e corpo, sombra dentro de cada rebaixo, quina com raio de verdade (0,3 a 0,8 mm) pegando luz.
3. **Gravação com fundo:** o nome é tinta chapada cinza. Cortar 0,15 mm, com luz na borda. Número de série em plaquinha, e marcas pequenas de fábrica (nossas).
4. **Miolo da janela:** cano em aço mais claro, polido pelo uso, com risco no sentido do movimento. Latão com marca do extrator, não dourado liso.
5. **O que a mão faz:** grão alisado onde o dedo passa, óleo no trilho, poeira nos cantos, digital fraca no aço.
6. **Miras** com ponto branco e profundidade; pinos com cabeça diferente do furo; retém e botão com ranhura limpa (hoje o desmonte está serrilhado e pixelado).
7. **Luz de fotógrafo:** fundo com degradê, duas caixas grandes, recorte atrás e sombra de contato.

**Prova de aprovação:** foto nossa a 20 cm ao lado de uma foto real, mesmo ângulo, reduzidas a 600 px. Se em dois segundos se acha a falsa, não está pronta.

### E. Aviso da trava
Travou, o texto tem de estar na tela até o segundo aperto. No teste da Direção ele não apareceu depois de atirar com o mouse.

**Ordem:** A, B e C numa volta só (é o que ele viu), página nova; depois D. **O vídeo espera** até a D passar.

**30/12, 05h36: a pistola é a GATTOLOCCO V9 (Victor), e a forma nova foi aprovada por ele ("porra, ficou, hein").** Sai o G, para não lembrar a real no nome e no formato ao mesmo tempo. V de vidas: em português o gato tem sete, em inglês tem nove. A V9 do jogo é a de `gecko-g9/fonte/g9b.py`; onde o guia disser G9, leia V9. Siga dela: emblema do gato no cabo, cinco estados, mão, tiro e página 360. As ranhuras de unhada ficam, no lugar das linhas verticais da real: **isso é obrigatório**, não é enfeite.

## 30/12, 05h15: A MARCA AGORA É GATTOLOCCO (Victor). Gecko acabou
Existe marca alemã de munição com o mesmo som de Gecko. A nova é do Victor: **Gattolocco**, tudo junto, dois T, dois C. Ouve-se de longe de qual família ela veio, e o nome é nosso. A pistola é a **Gattolocco V9**; "G19" é número de modelo real e não entra.
- **Sai a lagartixa. Entra o gato doido:** cabeça de gato de rua, orelha rasgada, um olho maior que o outro. Marca pequena, a traço só, que funcione gravada a laser com 6 mm.
- **Os detalhes nossos mudam junto:** ranhuras do ferrolho como **unhada**, quatro cortes inclinados que afinam na ponta; cabo áspero como **língua de gato**, papilas miúdas viradas para trás; no fundo do carregador, uma patinha discreta. O resto da lista (guarda-mato, janela, mira, traseira) continua.
- **Forma:** nada muda. O barro segue como está, e isto só entra depois de ele passar.
- **Nomes da família trocados** em `dados/fogo.json`: Filhote, Siamesa, No Cio, Pulga, Vira-Lata, Jaguatirica, Suçuarana, de Botas, Novelo. São provisórios até o fiscal pesquisar. Ids e a pasta `gecko-g9` ficam.
- Onde este guia ainda disser Gecko ou escama, leia Gattolocco e unhada.

## 30/12, 04h42: FORMATO PRIMEIRO. Vale para as 100 e manda sobre o resto
Victor: "vamo melhorar MUITO o design, mais parecido com as reais, **principalmente no formato**; muda uns detalhes pra ficar diferente da real, pra não ter copyright".

**1. Estudar antes de modelar.** De 6 a 10 fotos públicas da arma de referência: os dois lados, cima, frente, trás, três quartos, na mão. Só para olhar, nunca no GitHub. Escreva para você as cinco coisas que fazem alguém reconhecê-la de longe.
**2. Proporção de foto.** Comprimento contra altura, ângulo do cabo, espessura do ferrolho contra a armação, lugar do gatilho, tamanho da mão nela. Compare no olho e por razão entre partes, até a silhueta preta das duas dar a mesma impressão a 3 metros. São proporções de aparência, não medida de peça.
**3. Barro cinza.** Só a forma, sem cor, sem textura, sem gravação, luz lateral. Seis vistas. **Nada de pintar antes disso passar.** É onde as nossas perdem hoje:
   - plano que devia ser reto está inchado, e quina que devia ser viva está redonda;
   - falta degrau: ferrolho, armação, trilho, guarda-mato e janela são volumes separados, com junta e sombra entre eles;
   - lateral lisa demais: a real tem rebaixo, chanfro, pino, alavanca, linha de molde;
   - espessura errada de cima e de frente, que é o que a câmera em primeira pessoa mais mostra.
**4. Agora mude, com critério.** Seis diferenças que se veem, no mínimo: ranhuras, guarda-mato, textura e linha do cabo, janela, mira, traseira ou frente do ferrolho, mais a marca. De um a dois traços vêm de uma **segunda** arma. As mudanças parecem escolha de fábrica, nunca enfeite. **Não se copia:** nome, número de modelo, logotipo, gravação, símbolo, nem o detalhe exclusivo que é assinatura daquela marca.
**5. Três perguntas.** Quem entende de arma diz de qual família veio? Acredita que é uma marca que existe? Lado a lado com a foto, acha seis diferenças? **Três sins, ou volta ao barro.**
**6. Só então** matéria, desgaste, gravação e animação.

**Ordem:** a G9 passa pelos seis passos. Depois, o barro de mais três bem diferentes, para provar o método: um revólver, uma espingarda de bombeio e um fuzil. O Victor escolhe olhando forma, antes de gastar com pintura.

## 30/12, 04h31: ESTADO DA ARMA (Victor)
Cada arma **nasce com um estado e ele nunca muda.** Não gasta com o uso. O estado define a aparência e o comportamento. Vale para qualquer arma e se soma a qualquer skin e peça. **Cinco estados, nomes do Victor (04h31):**

| Estado | Cara | Trava, por tiro | Precisão | Preço |
|---|---|---|---|---|
| **Nova na Caixa** | óleo de fábrica, quina viva, nenhum risco | 0 | 100% | 1,5x |
| **Seminova** | um ou dois riscos finos, já saiu da caixa, ainda brilha | 0 | 100% | 1,25x |
| **Usada** | riscos, brilho onde o coldre raspa, poeira na fresta | 0,1%, muito raro | 98% | 1x |
| **Bem Usada** | acabamento sumido nas quinas, risco fundo, cabo liso, marca de queda | 1,5%, algumas vezes | 96% | 0,7x |
| **Velharia** | veterana de guerra: metal à mostra, amassado, ferrugem seca, peça trocada de outra cor | 8%, toda hora | 91% | 0,45x |

- **Da Nova na Caixa para a Seminova muda só a pintura** (Victor): mesmo comportamento, som e precisão. A Usada trava muito raramente, cerca de uma vez a cada mil tiros. A Bem Usada, algumas vezes: uma a cada quatro ou cinco carregadores de 15. A Velharia, toda hora: cerca de uma por carregador.
- São números de jogo, para afinar jogando. Outras diferenças: o som fica mais solto e metálico, o ferrolho treme mais.
- **Travou (mecânica do Victor, 04h32):** a cápsula fica presa na janela, à vista. Para destravar, **o jogador fica apertando o próprio botão de atirar.** Cada aperto é um tranco: a mão bate, puxa o ferrolho, a cápsula mexe um pouco, clique seco.
  - Apertos até soltar, sorteados e **nunca mostrados na tela**, nem o quanto falta: Usada 2 a 3, Bem Usada 3 a 5, Velharia 4 a 7.
  - **Tiro acidental:** não é sorteio, é culpa do dedo. Soltou, o aperto seguinte já atira, para onde a mira estiver, e ela balança a cada tranco. Quem martela no desespero dispara sem querer; quem ouve o som de "soltou" e para, não.
  - **Na tela (Victor, 04h35):** quando trava, aparece só "Aperte repetidamente [botão] para destravar", com o botão de quem joga: R2, RT ou clique do mouse, e o que a pessoa tiver trocado no menu. Some no segundo aperto. **Nenhum indicador de progresso:** nem barra, nem número, nem quanto falta. Só a animação, o som e a cápsula voando dizem que soltou.
  - **Animação realista, própria de cada arma, com variações.** O personagem tenta de verdade, e cada aperto puxa um gesto diferente, sem repetir o anterior:
    - **Pistola:** puxa o ferrolho e ele volta no meio; bate com a palma atrás; bate embaixo do carregador; vira a arma de lado e sacode; olha a janela.
    - **Revólver:** tambor preso: força com o polegar, bate o tambor na palma, puxa o cão de novo.
    - **Espingarda de bombeio:** a telha não corre: puxa com o corpo, apoia a coronha na coxa e força.
    - **Dois canos:** abre, bate, fecha com tranco do pulso.
    - **Submetralhadora e fuzil:** puxa a alavanca, bate nela com o lado da mão, tapa no carregador.
    - **Ferrolho e alavanca manual:** palma para cima na alavanca, tranco para trás.
    - **Improvisada:** o que der: soco, sacudida, reza.
  - **Como dar conta de 100:** cada família tem de 5 a 7 gestos bons; **cada arma ganha pelo menos um gesto só dela** e o próprio ritmo e peso. A ordem é sorteada. Nas famosas e nas únicas de missão, o conjunto inteiro é próprio.
  - **Cara e corpo juntos:** o olho desce para a arma, a respiração prende, os ombros entram. Com calma ele resolve limpo; sob tiro, a mão escorrega. Em primeira pessoa a arma sobe perto do rosto e o mundo atrás perde o foco.
  - O tiro acidental vale como tiro: gasta bala, faz barulho, assusta a rua, chama a polícia, quebra o que acertar. A regra de crianças continua: nunca são atingidas.
  - Correndo ou dirigindo dá para destravar, com a mira balançando mais. Trocar de arma também resolve, e ela continua travada quando voltar.
  - Opção no menu para quem não pode apertar rápido: segurar o botão faz o mesmo.
  - Nunca duas travadas seguidas, nunca no primeiro tiro.
- **Cada arma tem uma semente própria:** duas Bem Usadas do mesmo modelo têm riscos em lugares diferentes, e a sua é sempre a mesma.
- **Velharia tem de ser desejada:** a melhor história, não só a pior arma. Algumas únicas, com nome próprio, vêm de missão.
- Chuva e sangue molham e secam, mas não mudam o estado.
- **Tabela:** campo `estado` no exemplar da arma, não no modelo. Uma textura base com máscara de desgaste guiada por um número só, para as 150 funcionarem sem refazer nenhuma.
- **Skins** são outra camada: de fábrica, cromada, camuflada, gravada, madeira, artística, gambiarra. Variedade grande, cada uma nos cinco estados.

**Prova da G9:** a mesma arma nos cinco estados, lado a lado, mesma luz. Na página, um botão **Estado**, e a travada funcionando: apertar Atirar várias vezes solta a cápsula, e o aperto a mais dispara.

## 30/12, 04h30: SKIN VERDE REPROVADA, A FITA FICA (Victor)
"Odiei aquela verde, única coisa legal foi a empunhadura improvisada."
- **Sai:** a skin `verde_portao` inteira, das tabelas e da G9: tinta verde, nome riscado e cor chapada no corpo todo.
- **Fica e cresce:** a **empunhadura de fita** vira peça própria (`empunhadura_fita`), que se põe em qualquer arma curta ou longa. Variações: isolante preta gasta, fita de tecido, câmara de bicicleta, barbante, esparadrapo encardido. Volta torta, ponta descolando, cola na borda, brilho onde a mão pega, sujeira na dobra.
- **No lugar da verde:** a G9 preta de fábrica, usada de verdade, com o cabo na fita. A mudança se vê na mão, não numa pintura.
- **Skin:** nada que pareça brinquedo. Gambiarra é **uma opção**, não a regra: ver ESTADO DA ARMA, acima.

**Da Direção, olhando a mesma folha:** metal e granulado já estão no caminho. Piores três: 1) a gravação "GECKO G9" está grande, só com o contorno, parece etiqueta: menor, funda e limpa, como gravação a laser; 2) o desgaste claro segue todas as quinas por igual: tem de estar onde o coldre e a mão raspam, e sumir no resto; 3) a madeira da mesa tem veio gigante e tira a escala da arma: veio fino, mesa mais escura e fosca.

## 30/12, 04h26: A ENTREGA DA G9 PARA O VICTOR
Ele pediu: "quero ver ela animada, atirando e tal, 360". Duas peças, nesta ordem:
1. **Vídeo** (`gecko-g9/g9-360.mp4`, 20 a 30 s, 1080p, luz de estúdio de foto de produto): uma volta completa parada; três tiros em velocidade normal; um tiro bem lento, de lado, para ver ferrolho, cápsula, cano e gatilho; recarga com o carregador caindo; ferrolho aberto na última bala; volta final nas três skins.
2. **Página** (`gecko-g9/ver.html`, abre no navegador e no celular): arrasta para girar 360, aproxima até 20 cm, botões **Atirar**, **Recarregar**, **Câmera lenta** e **Skin**. Sem baixar nada de fora do repositório.

**Movimento com peso:** o tiro é rápido e seco (ferrolho vai e volta em cerca de 2 quadros a 30), a mão volta devagar; a cápsula gira, cai, quica e fica no chão; a fumaça sai fina da boca e da janela. Som do acervo livre da equipe, um para cada movimento. Só peças que se veem de fora: por dentro é escuro.
**Ordem:** primeiro a forma e a pele aprovadas no `DE-PERTO.md`, depois a animação. Nada de vídeo com cara de brinquedo.

**30/12, 04h25: leia `DE-PERTO.md` antes da próxima prova.** A G9 fica mais quadrada, com seis detalhes só nossos, e o Designer de interiores 1 ensina e critica.
Pedido do Victor: **umas 100 armas de fogo e 50 de corpo a corpo**, inspiradas em armas reais, com **marca fictícia**, customização de todo tipo e skins, e **fácil de crescer** quando vier ideia nova.

## A ideia que faz 150 caber no orçamento: família, não peça avulsa
Não são 150 modelagens. São umas **22 famílias** de fogo e **12** de corpo a corpo. Cada família tem corpo, encaixes padronizados e lista de partes trocáveis. Arma nova é **uma linha numa tabela** mais, no máximo, duas peças novas.
`armas/dados/fogo.json` e `corpo.json`: id, família, marca, nome, época, raridade, bairro e loja onde aparece, preço, dano, cadência, recuo, alcance, barulho, peso, calibre do jogo, encaixes, animação de mão, sons. **O jogo lê a tabela; ninguém mexe em código para acrescentar.** Um conferidor recusa linha com campo faltando.

## Marcas que o Victor já criou
| Fictícia | Símbolo |
|---|---|
| **Gattolocco** (a primeira pistola é a **Gattolocco V9**; "G19" é número de modelo real, então não usamos) | um gato de rua doido |
| **Buffalo** | cabeça de búfalo, brasileira, a mais comum na rua |
| **Vick Junior** | assinatura de pai para filho |
| **Silva & Wilson** | revólver, placa de cartório de sócios. Desenho próprio, nada de iniciais entrelaçadas |
Marca cria mais umas oito, com o mesmo humor, e confere todas.

## Quão real? (Victor, 03h51: "mecanismo, tudo real, mas com nomes e aparências nossas, total inspirado")
**Quem conhece arma tem de olhar e dizer na hora de qual ela veio.** O corpo é de uma arma só; a segunda empresta um ou dois traços.
- **A Gecko G9 é, na essência, a pistola austríaca de polímero que todo mundo conhece**, do jeito que várias marcas lançam a mesma ideia com o próprio nome: quadrada, seca, sem cão aparente, trava no gatilho. O que a faz Gecko é a lagartixa, a gravação, a pegada em escama e o desenho das ranhuras. As outras marcas seguem o mesmo espírito.
- **Uma ou duas referências por arma** (Victor, 04h08: "real, igual às da vida, mudando um detalhe ou outro, misturando duas"). O corpo vem de **uma**; da segunda vêm um ou dois traços. O resultado tem de parecer arma que existe e você ainda não conhecia. Cada linha da tabela nasce desse modelo real: mesmo tipo, porte, proporção, época, peso na mão e lugar dos comandos. Anote a referência só no seu rascunho; no repositório vai o nome nosso.
- **O funcionamento visível é o de verdade**, no tempo certo: ferrolho recua e trava aberto no último tiro, estojo sai pela janela certa e quica, carregador cai pelo peso, cão e gatilho se movem, tambor gira e abre para o lado, bomba da espingarda, alavanca, ferrolho manual. Recarga com bala na câmara é diferente de recarga vazia. Luz passa pela janela aberta e aparece o latão lá dentro. Engasgo raro, com o gesto de resolver.
- **Peso, recuo, cadência, capacidade e som** coerentes com o tipo.
- **Nosso é:** marca, símbolo, nome, gravação, textura da empunhadura, desenho das ranhuras, forma da mira, contorno do guarda-mato e um detalhe de assinatura por marca. A proporção é a da real; os detalhes desta lista são nossos.
- Matéria de verdade: polímero, aço oxidado, fosfatizado, inox, madeira, cada um com o seu brilho e o seu gasto.

- **Nada de cartum.** A folha ilustrada das famílias era só índice e não é o design de arma nenhuma: **não gaste mais tempo nela.** Quando precisar de folha, ela é feita com foto das peças 3D prontas.
- **É polímero, não plástico:** fosco, levemente granulado, cinza quente de longe, brilha só onde a mão pega. Nunca liso e lustroso de brinquedo.

## Fogo, divisão sugerida das 100
Pistola 24, revólver 10, submetralhadora 10, espingarda 12, fuzil 16, precisão 6, carabina 6, arma velha ou de colecionador 8, improvisada e curiosa 8. **Corpo a corpo, 50:** ferramenta, cozinha, esporte, rua, construção, lâmina, e as absurdas (espeto de churrasco, prancha de surfe, placa de rua, caco de vidro, que já tem regra).
Raridade segue São Paulo: revólver e pistola batida em todo canto, fuzil raro, peça de colecionador quase nunca.

## Customização
Mira, cano, freio, silenciador, lanterna, carregador, empunhadura, coronha, bandoleira, e cano serrado onde couber. **Tudo se vê na arma e muda o jogo:** peso, recuo, barulho, tempo de sacar.
**Skin é matéria, não adesivo chapado:** pintura gasta na quina, oxidado, cromado, madeira, fita isolante, adesivo das rádios e do Cortinas, nome riscado a chave. O desgaste é fixo (ver ESTADO DA ARMA). **Só com dinheiro do jogo; nunca caixa surpresa nem dinheiro de verdade.**

## A régua de qualidade
Método do estúdio: `equipe/METODO.md`. 20 cm em primeira pessoa é a distância que manda: aresta gasta, parafuso com fenda, óleo na junta, digital, número raspado. Até 40 mil triângulos em primeira pessoa, 6 mil no chão. A mão segura de verdade, o dedo só entra no guarda-mato para atirar.

## Limite
É **boneco de jogo**: aparência, som e regra. **Nada que ensine a fazer, converter, desmontar ou carregar arma de verdade:** só o que se vê por fora e pela janela aberta; sem planta interna, medida de peça funcional, receita de munição ou passo a passo, nem em comentário. Referência é foto pública, só para olhar. Nada de arma apontada para criança, sem facção, sem brasão real.

## Primeira entrega, e pare
1. As duas tabelas com as **150 linhas** preenchidas e o conferidor.
2. A folha das famílias em silhueta, uma página.
3. **Uma arma pronta:** a **Gecko G9**, a 20 cm, na mão, em três skins e com três peças trocadas.
Nada da segunda arma antes de o Victor ver a primeira. Recado em `campo/equipe/armeiro.md`, curto.
