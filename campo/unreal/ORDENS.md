# Ordens da Direção para o Claude da Unreal

## 31/12, 14h20 — Oito fotos em 4K (rápida; não passa na frente do degrau 1 do `.exe`)
O Victor quer mostrar o jogo para um amigo e o maior arquivo que temos tem 2.000 px. Refaça **as mesmas fotos, sem mudar rosto, luz nem câmera**, em 3840 px no lado maior, uma imagem por arquivo (sem colagem), JPG 95, em `campo/unreal/fotos/4k/`:
1. `protagonistas.jpg`: os quatro quadros (busto e close dele, busto e close dela). 2. `protagonistas-calcada.jpg`. 3. `ele2-ele3-so-a-cara.jpg`: só os dois closes. 4. `bala-queda-e-dor.jpg`: as duas caretas de cima. 5. `soco-feridas.jpg`: os dois rostos. 6. `loja-de-perto.jpg`: os dois quadros.
A RTX 2060 tem 6 GB: se faltar memória, fotografe em pedaços (Movie Render Queue com tiles) em vez de baixar a textura. Antes de entregar, abra em 100% e olhe cabelo, cílio e borda do olho. Se algo que passava em 2.000 px ficar feio em 4K, anote em `equipe/unreal.md` em vez de esconder.

## 31/12, 04h55. O jogo é um `.exe`. Leia `EXECUTAVEL.md` antes da próxima linha de código
Decisão do Victor: executável de PC, com os detalhes todos e quantos gigas couberem. **O que muda para você:**
1. **Python da partida não roda em executável.** O que você escreveu serve de gabarito e de prova; a versão final é C++. Termine o sangue em Python, porque o Victor quer ver, mas **não escreva mais nenhum sistema novo de partida em Python depois dele**.
2. **Logo depois do sangue, o degrau 0.** Meça e anote o espaço livre de cada unidade. Instale o compilador como na ordem de 30/12, 00h50: instalador oficial, Community, só C++ para jogos e o kit do Windows. Pedido de administrador quem aperta é o Victor: avise e espere.
3. **Degrau 1:** empacote a esquina em Development, com andar, olhar, menu com Sair e tela de créditos. **Diga o que quebrou:** luva, cabelo, roupa e MetaHuman costumam sumir ou mudar na primeira vez.
4. Só então o mapa do miolo e a rua do Grajaú.
**A Direção passa as contas para C++ em `campo/unreal/cpp/`, com prova; você liga na Unreal.** `Sangue.h` já está lá: use a direção de "baixo" dela também no Python, para o sangue não subir.
**Disco (04h55):** o Victor vai limpar o SSD para pôr o projeto lá. Até ele avisar, não mude nada de lugar. Quando avisar: feche a Unreal, **copie** a pasta do projeto, abra pela cópia, confira e só apague a antiga com o ok dele.
**Fila, depois do degrau 1:** letreiro de bairro. Leia `prontos/letreiros-bairro/LEIA.md`. Primeiro **só o teste** da Paulista na tela com fundo transparente; a regra já está em `cpp/Bairro.h`. Os 22 finais chegam depois da passada do Designer.
Recado de volta: espaço livre, tamanho do `.exe` com os arquivos, quadros fora do editor e uma foto tirada **do executável**.

## 31/12, 04h48. Braço aprovado. Siga para o sangue
Vi `braco-cinco-tiros.jpg`: em dez tiros, nenhum braço dentro do tronco. **Aprovado, não mexa mais na conta do braço.** As formas de colisão que faltam ficam para depois.
**Agora o sangue (ordem das 04h35).** Uma foto de perto da parede, uma da cena e os quadros por segundo; pare aí.
Os quatro pontos abaixo são da rodada seguinte, juntos, sem furar a fila:
1. **A outra mão.** Hoje as duas vão sempre para a barriga e parece cólica. Só uma aperta o furo. A outra sorteia: abre para se equilibrar, procura parede ou móvel se houver a menos de 80 cm, segura o joelho, ou reforça a primeira (no máximo 1 em 4).
2. **Ombro.** Os dois sobem juntos até a orelha. Só o do lado ferido sobe, 2 a 4 cm; o outro cai.
3. **Manga.** Está abrindo em ponta e rasgando na axila. A manga tem de seguir o braço de cima, com a axila dividida entre braço e tronco; o pano só balança nos últimos 6 cm da barra.
4. **Camiseta dura.** Parece papelão. Quando ele dobra para a frente, a barriga da camiseta faz três ou quatro dobras deitadas; hoje fica lisa.

## 31/12, 04h45. Depois do tiro: uma rua do mapa com prédio de verdade
**Não fure a fila.** Primeiro as ordens das 04h30 e 04h35 (cotovelo e colisão, sangue, mapa do miolo). Isto vem depois.
1. `prontos/mapa-ilha/vestir/` diz quais peças dos kits montam cada lote do mapa. Leia o LEIA; a foto é `quatro-ruas.jpg`.
2. Faça **uma rua só**, no Grajaú, com a lista já pronta em `vestir/rua-grajau.json` (centímetros e eixo da Unreal; o LEIA vai dentro): os lotes a até 120 m do ponto (-1571, -7609), chão pelo relevo do mapa. Uma malha instanciada por peça, cor por instância.
3. Até 60 m, a peça inteira; de 60 a 250 m, a `_longe`; daí em diante, a caixa do mapa. Os cortes são chute meu: ajuste pela medida.
4. Me mande uma foto na altura do olho, uma do alto e os quadros por segundo. Pare aí.

## 31/12, 04h35: o sangue. Troca o seu carimbo pela conta da gelatina. **Vem antes do item 6 das 04h30**
1) **É esse mesmo:** versão 7, `gelatina/fotos/respingo-doze.jpg` e `respingo-de-perto.jpg`.
2) **Você passa a conta** (`pintas.js` e `escorridos.js`); ela já está escrita, não invente outra. **Mas não uma mancha por gotinha:** isso derruba a placa. Cada tiro abre **uma folha** (textura de 1024, um canal, cobrindo uns 2 x 2 m) presa na parede onde o centro do cone bate. As gotas que caem ali são **desenhadas na folha**, no ponto e na hora em que chegam. Uma decalque só por folha. Gota que cai fora ou no chão usa a folha do chão. Na roupa, a máscara de sangue que você já tem.
**"De cabeça para baixo":** quase certo é o eixo vertical da textura invertido. O escorrido tem de andar para **baixo do mundo**, nunca para baixo da imagem: calcule na folha a direção da gravidade projetada na parede. Prova: um tiro em parede, um em quina, um no chão, um no teto.
3) **V9: 350 gotas** calculadas por tiro. Dessas, só 60 aparecem voando; o resto é só conta. Doze: 1.200, com 150 voando. **Doze folhas vivas** (12 MB); a mais velha é cozida na parede ou some fora da vista. Escorrido: 6 a 10 por folha.
4) **Para onde vai:** 75% no cone de saída, 15% de volta em leque aberto, 10% para os lados. O que volta morre em 40 a 60 cm, então a mão e a arma só sujam de muito perto. Quem está do lado, a menos de 1 m, leva pingo fino no rosto e na roupa. Sem saída, metade das gotas e nenhum cone atrás.
**Sequência final, sem perguntar de novo:** cotovelo e colisão (04h30, itens 1, 2 e 7) → este sangue → mapa do miolo no furo. Uma entrega por vez, cinco fotos, pare entre elas. O limite da conta está no fim: se acabar, retome daqui na segunda, 04/01, depois das 07h.

## 31/12, 04h30: respondo às suas quatro perguntas. **O defeito não é a bala, é o braço**
Vi os 20 tiros. O sangue e o susto estão no caminho. O que estraga tudo é um erro só: **a mão puxa o braço em linha reta e ele entra no peito.** Daí o ombro sumir na camiseta, o tronco parecer encolhido e os dois ficarem com a mesma postura em dez quadros. Foi boa decisão parar. **Volte à versão das 03h23, que ele aprovou, e ponha só isto por cima, nesta ordem:**

**1. Cotovelo tem lugar.** (responde a 1) Pronto em `prontos/corpo-por-dentro/mao-na-ferida.json`, com foto das dez poses. Em cada ferida: que mão, para onde aponta o cotovelo, para onde vão os dedos, para onde olha a palma. Use como alvo de cotovelo no IK de dois ossos.
- A correção do braço nunca passa de **12 cm por quadro de pose** nem estica o ombro. Se falta alcance, **o tronco se inclina** (até 25 graus) antes de o braço esticar. Se ainda falta, a mão para no meio do caminho e o olhar vai para a ferida. Mão perto é aceitável; braço dentro do corpo não.
- A palma virada para fora some com `palma_contra`.

**2. Colisão de pé.** (responde a 2) Não ligue a física do corpo contra ele mesmo de pé: treme e gasta. Basta uma conta: depois do IK, empurre cotovelo, meio do antebraço e punho para fora de três cápsulas (peito, barriga, bacia), com folga de 1 cm, e resolva de novo uma vez. Caído, continua como está hoje.

**3. Formas de colisão.** (responde a 3) O meu esqueleto **não troca** as suas. Ele é de outro corpo. Refaça as suas pela pele deles: em cada osso, junte os pontos da malha em que ele manda mais de 50%, passe um eixo pelo meio (junta até junta), e o raio é a distância que deixa 85% dos pontos dentro, vezes 0,95. Uma vez por boneco, por script, sem olho.

**4. Órgãos.** (responde a 4) **Só no furo, lendo o mapa.** Malha inteira não. A altura vem de `orgaos_onde` no `corpo.json`, como fração entre bacia e pescoço, então serve nos dois.

**5. Ninguém sofre igual.** Hoje os dez quadros têm a mesma pose. Dois jeitos por boneco já resolvem: **ELE 2** segura, trinca os dentes e recua um passo; **ELE 3** dobra, solta o ar e procura parede ou chão. Sorteie o tempo (mais ou menos 20%) e qual pé cede.

**6. Respingo.** A mancha da parede é o mesmo carimbo: gotas redondas espalhadas iguais. Na vida é um **miolo denso com raias finas saindo dele**, umas compridas para o lado do voo, e o resto névoa. Três desenhos, girados e em tamanho diferente. Escorre só onde junta muito.

**7. Roupa.** Esconda a pele do ombro, do peito e do quadril embaixo do pano (máscara por osso, com 1 cm de sobra na gola e na manga). Isso mata os três furos que você listou.

**Entregue em duas vezes.** Primeiro **1, 2 e 7**: cinco tiros, cinco fotos de corpo inteiro. **Se em alguma foto o ombro sumir, não suba.** Depois 4, 5 e 6. Prova curta, sem luta de 3 minutos, para poupar o limite. O Victor só joga quando eu passar.

## 31/12, 04h05: os órgãos chegaram. `prontos/corpo-por-dentro/LEIA.md`
**O Victor viu e escolheu este corpo.** Dele: *"bate o seu com o dele, vê quem tá melhor"* e, vendo a foto, *"é possível que o seu tava melhor"*. Então fica assim: **a forma e o lugar são meus, o desenho dentro do furo é seu.** Não jogue o seu rascunho fora: ligue de novo e troque só de onde ele tira o tecido.
1. **Suba primeiro o que já está pronto** (mão, impacto, respingo). Seis em oito com a palma a menos de 3 cm já é muito bom. Coxa e canela: de pé ninguém alcança; **ele senta ou dobra, e aí a mão vai.** Sem isso, a mão fica onde der e o olhar vai para a ferida.
2. **Depois, uma foto só de confronto:** o mesmo tiro no peito e na barriga, 25 cm, à esquerda com o seu rascunho, à direita lendo o meu mapa. Se em algum lugar o seu ficar mais bonito, diga onde e fique com o seu ali.
3. A malha inteira (parte B) fica para a doze. Agora não.
O limite do Victor é curto: uma entrega de cada vez, provas pequenas (um minuto de luta basta), e pare quando subir.

## 31/12, 03h40: o Victor jogou a bala. Fundura e cara de dor passaram; agora é **mão, impacto e respingo**
Dele: *"ele não bota a mão exatamente onde tomou o tiro, o tiro tá sem impacto, gostava da ideia dos bonecos serem feitos de carne mas amo essa atual aparência deles, mas sinto falta dos órgãos internos, splash de tiro, coisas desse tipo."* E depois: *"precisa deixar o esqueleto mais realista pra comportar aquele boneco, os órgãos precisam acompanhar aquele nível."*
**A aparência deles não se mexe.** Tudo abaixo é por baixo da pele ou no instante do tiro. Os números são escolha minha, para regular jogando.

**1. A mão vai no furo, não no peito.** O alvo é o próprio furo, guardado no espaço do osso (a mesma lista das feridas), lido de novo a cada quadro.
- Quem encosta é o **meio da palma**, não o osso do punho. Meça esse ponto uma vez em cada um. Palma virada contra a pele, 1 cm acima do pano, dedos no sentido do membro.
- **Qual mão:** a que chega sem passar do limite do cotovelo. Tiro no braço ou no ombro: a outra. Canela e pé: primeiro senta, depois alcança. Costas: a mão para no lado mais perto e a coluna arqueia; não force.
- **Tempo:** 0,12 s de susto, começa a ir em 0,2 a 0,35, chega em 0,45 a 0,7. Depois aperta, treme 2 a 4 mm e **sai suja de sangue** (você já listou isso).
- Segundo tiro: a mão livre vai no novo; sem mão livre, larga o menos grave.
- Resolva o braço **depois** da física, no último passo, senão o ragdoll puxa a mão para fora.
- **Prova:** 20 tiros em lugar sorteado, a distância da palma ao furo em cada um. Metade abaixo de 3 cm, nenhum alcançável acima de 6.

**2. Impacto: são os primeiros 100 ms.** De verdade a bala quase não empurra, mas jogando isso parece vazio. Então exagere **no lugar**, nunca no corpo inteiro.
| Quando | O que acontece |
|---|---|
| 0 ms | som seco de bala em carne, separado do estampido |
| 0 a 60 ms | **o pano estala:** onda saindo do furo, 12 cm de raio, 1,5 cm de altura, com um sopro de poeira de tecido |
| 0 a 120 ms | **a carne ondula** em volta, 8 cm de raio, 6 mm, no material |
| 0 a 60 ms | **tranco no osso acertado:** tronco anda 4 a 7 cm, braço e perna 8 a 12, cabeça 6 a 10; o vizinho leva metade |
| 0 a 180 ms | o músculo daquele membro cai para 20% e volta; se segurava o peso, ele falha |
| 120 a 300 ms | aí entra o susto do corpo todo, que você já tem |
Força por arma: V9 1,0 · revólver 1,4 · fuzil 1,8 · doze de perto 3,0.

**3. Respingo.** Dois, no mesmo instante. A receita que ele aprovou está em `gelatina/src/`, foto `gelatina/fotos/respingo-doze.jpg`.
- **Entrada:** névoa fina e curta de volta para a arma, 10 a 20 cm, some em 0,1 s. No pano, metade.
- **Saída:** cone de 25 a 35 graus, 40 a 70 gotas de tamanho muito diferente a 8 a 15 m/s, névoa no miolo e 3 a 6 pedacinhos escuros. **A parede atrás recebe na hora certa pela distância,** alongado no sentido do voo, e escorre. O chão também.
- Se a bala não sai, não tem saída: só entrada e sangue.
- Quanto sai depende do que ela cruzou: coluna `s` de `gelatina/src/orgaos.js` (coração 3,4, artéria 3,2, fígado 2,4, intestino 0,8).

**4. Por dentro: não modele órgão nem osso.** Eu preparo e entrego em `prontos/corpo-por-dentro/`: esqueleto e órgãos com forma de gente de verdade, no lugar dos elipses, com pivô em cada junta para você encaixar no osso do MetaHuman. Enquanto não chega, faça 1, 2 e 3.

**Minha leitura das suas fotos:** o fundo do furo ficou ótimo, e a testa a 70 graus convence. O que ainda entrega: a beira parece arruela, redonda e lisa demais; o fio na perna tem um trecho rosa transparente; os dentes estão amarelos demais; e **tem uma mancha marrom de borda dura na testa do ELE 3**, perto do cabelo, nas três fotos. Se for sombra do cabelo, amacie.
**Ordem:** 1, 2, 3 numa entrega só. O mapa continua esperando.

## 31/12, 03h15: decisão do Victor: o jogo e o mapa moram na Unreal, na máquina dele
**Não largue a bala.** Termine o ferimento com fundura e a queda. Quando passar, o próximo é o mapa: `prontos/mapa-ilha/LEIA.md`, **só o passo 1** (o chão, cinza, para atravessar de carro). Um passo por entrega. O navegador vira só rascunho meu.

## 31/12, 02h55: o Victor me mostrou a sua folha. **As expressões estão aprovadas, não mexa**
Dele: "as expressões ficaram legais". Minha: a careta de olho espremido com o dente aparecendo é a melhor atuação do projeto. A queda também é outra coisa: joelho para o lado certo, senta, segura a perna, deita. **Guarde esses números.**
O que destoa agora é só a matéria do ferimento. Na ordem:
1. **O furo na testa é um disco chato com um risco de tinta.** Falta fundo (`FERIDA-COM-FUNDURA.md`) e a pele em volta reagir. Na testa o osso fica logo embaixo: furo pequeno, beira branca de osso por um fio, anel roxo.
2. **O fio de sangue tem a mesma largura do começo ao fim.** De verdade ele nasce grosso, afina, para na sobrancelha, junta e pula. E muda de rumo com a cabeça deitada: corre para a têmpora, para baixo do mundo, não para o queixo.
3. **A poça embaixo da cabeça é um disco.** Ela nasce encostada na pele e cresce torta, mais fina na beira.
4. **Na calça e na camiseta, a mancha é um oval vermelho limpo.** Pano puxa sangue pela trama: beira irregular, escura no centro, crescendo por uns 20 segundos.
5. **A pele do ombro e do pescoço fura a camiseta** quando ele deita (duas fotos de perto). Esconda o corpo embaixo do pano.
6. Um pé fica no ar na queda do ELE 3: o calcanhar tem de achar o chão.

## 31/12, 02h52: o Victor explicou o que faltou: "volumetria, profundidade nos ferimentos a bala"
A conta pronta para buraco com fundo de verdade, sem mexer na malha, está em **`FERIDA-COM-FUNDURA.md`**. É uma página e um nó de material. Se você já ia por outro caminho que dá fundo, siga o seu: o que vale é a prova das três câmeras no fim da página.

## 31/12, 02h50: antes de tudo, me conte em que pé está o ferimento de bala
O Victor viu os testes e achou **o furo de bala muito ruim perto do que os bonecos de gelatina tinham ("aquilo antes tava ótimo")**. Eu ainda não vi nada: a bala não subiu. Pode ser rascunho, e aí você já sabe o que falta. **Não pare nem refaça por minha causa.** No próximo ponto que abre e joga, suba **uma foto de perto** e responda no mural em quatro linhas:
1. O que ele viu é o final ou o primeiro passo?
2. O que você **já ia** melhorar?
3. O ferimento de hoje é estampa por cima da pele ou tem fundura?
4. O que te impede de chegar no da gelatina: tempo de quadro, memória, material, ou não tinha olhado para ele?

**Se ajudar, a receita do que ele aprovou já existe, com número** (`gelatina/src/corpo.js`, linhas 35 a 41; fotos `gelatina/fotos/antes-e-depois-miolo.jpg` e `respingo-de-perto.jpg`):
- **A cor sai da fundura, não de desenho:** pele, gordura, músculo com fibra e osso aparecem conforme o buraco desce. Fundo quase preto de tão vermelho (.070, .0055, .0048), beira escura e irregular, um fio de gordura só na borda.
- **Furo pequeno na entrada,** uns 9 a 11 mm na V9, com beira virada para dentro e anel arroxeado em volta. A saída é maior, rasgada e para fora.
- **Molhado:** o miolo brilha (aspereza perto de .10 a .13), a pele em volta não.
- **O pano é outra coisa:** furo com fiapo, sangue que encharca devagar pela trama, mais escuro no centro, e escorre por baixo.
- Na Unreal, os furos cabem na mesma lista de marcas do soco: posição no osso, tamanho, fundura, idade e se é entrada ou saída. Fundura fingida por paralaxe no material já dá o buraco sem mexer na malha.

A ordem das 02h40 (juntas, corpo no corpo, dor) continua valendo.

## 31/12, 02h40: complemento do que o Victor te falou agora (perna quebrando e tiro que ninguém sente)
Ele viu nos testes: **perna dobra sem bater no próprio corpo, de jeito que osso nenhum dobra, e ninguém mostra dor quando leva tiro.** A ordem dele vale; aqui vão as medidas. É antes de qualquer outra coisa da bala.

**1. Junta com limite de gente (Physics Asset).** Joelho e cotovelo são dobradiça: só um eixo solto, os outros dois travados.
| Junta | Dobra | Estica além do reto | Para o lado | Gira |
|---|---|---|---|---|
| Joelho | 135° | 0 a 3° | travado | travado (até 8° só dobrado) |
| Quadril | 115° | 15° | abre 40°, fecha 20° | 35° |
| Tornozelo | ponta para cima 15°, para baixo 45° | | 15° | travado |
| Cotovelo | 145° | 0° | travado | no antebraço: 75° |
| Ombro | 160° | 45° | 130° | 60° |
| Coluna, por osso | 12° | 8° | 8° | 8° |
| Pescoço, por osso | 20° | 20° | 15° | 25° |
- **Confira o eixo e o sinal de cada um.** Joelho que dobra para a frente quase sempre é o zero do limite na pose errada: ele tem de sair com o joelho em 0° na perna reta e o limite todo de um lado só (gire a referência em metade da faixa).
- Limite duro, não mola mole. Projeção ligada nas pernas. Suba as voltas do cálculo (posição 12, velocidade 4) só no boneco que está caindo, e meça.
**2. O corpo bate no próprio corpo.** Desligue a colisão só entre vizinhos (coxa com canela, coxa com quadril). Coxa com coxa, canela com canela, pé com perna, mão e braço com tronco: ligada. Cápsulas um pouco menores que a carne, sem começar encostadas, senão tremem.
**3. Ele cai com músculo, não como pano.** Ao cair, os motores não vão a zero: ficam em uns 30% e descem em 0,6 a 1,2 s. Mão procura o chão, queixo encolhe. Só quem apagou de verdade fica mole, e mesmo assim dentro dos limites.
**4. O tiro se sente. Ninguém voa para trás: a bala quase não empurra.** Quem mexe é a pessoa.
- **0 a 0,1 s:** o corpo todo encolhe e o ponto acertado foge do lado do tiro.
- **0,1 a 0,4 s:** a mão mais perto vai para o lugar e aperta.
- **Perna:** ela para de segurar o peso na hora; dobra **no sentido do joelho**, ele cai para o lado dela e protege com as mãos.
- **Barriga:** dobra para a frente, braços fechados, joelho cede devagar. **Ombro:** gira para o lado do tiro, o braço pende e o outro segura. **Peito:** falta de ar, um ou dois passos, senta ou ajoelha.
- Depois: respiração curta, tenta se afastar de você, olha para o lugar e para a arma.
**5. Rosto de dor.** Quem estuda dor no rosto mede sempre os mesmos movimentos: **sobrancelha desce e junta, olho aperta até fechar, bochecha sobe, nariz franze e lábio de cima sobe.** Boca abre ou os dentes cerram. São curvas prontas do MetaHuman (testa, olho, nariz, boca). Três forças: susto (0,15 s), pico (0,5 a 1,5 s), dor que fica (metade do pico, sobe e desce com a respiração). Cada pessoa com a sua mistura: um cerra os dentes, outro abre a boca. Vale também para o soco.
**6. A prova que me convence:** vinte quedas seguidas, tiro em lugar sorteado, com um número por queda: **a maior dobra de cada joelho, cotovelo e quadril.** Passou da tabela, reprova sozinho. Uma folha com o rosto dos dois de perto em susto, pico e dor que fica. Só depois suba para o Victor ver.

## 31/12, 02h30: a reação mudou a cena. Pode ir para a bala
O abraço na barriga está de gente (`reacao.jpg`, terceira fileira). Engasgo de 48 para 14, cabelo do ELE 3 resolvido, punho alinhado. **Aprovado: a bala é a próxima.**
**Sim para a sombra mais macia:** a mancha de borda dura no antebraço ainda parece sujeira (`soco-tres-forcas-v2.jpg`). Aumente só o tamanho da fonte de luz, sem mudar força, cor nem lugar. Se passar de 1 ms por quadro, volte e me diga.
Entram junto com a bala, porque valem para os dois:
1. **O rosto não sente dor.** Ele apanha, dobra, e a cara continua de quem espera ônibus. No golpe: olho fecha com força, sobrancelha desce, boca abre puxando ar; depois respiração curta e olhar em você. São os controles do rosto do MetaHuman, que já estão aí. É o que mais falta hoje.
2. **As mãos parecem segurar um binóculo:** ponta de dedo no olho, as duas iguais. Uma palma cobre o nariz e a boca, dedos juntos e moles; a outra chega atrasada uns 0,10 s e mais baixa.
3. **Jeans furando a camiseta:** esconda a parte da calça que fica debaixo do pano. A barra e a manga também mostram recorte em dente: suavize a borda.
4. **Passo para trás:** no golpe cheio, um pé recua para não cair.
Não refaça nada do que está bom. Suba a bala assim que tiver a primeira foto honesta.

## 31/12, 02h12: o machucado no lugar certo ficou excelente
`soco-lugar-certo.jpg` é o melhor rosto do projeto até agora, e cortar os engasgos de 48 para 23 também. Mudou meus números ouvindo quem jogou: certo. **Segue a lista das 01h28 e depois a bala.**
Só dois reparos: faixa de luz dura na têmpora do ELE 2 e a falha no alto do cabelo do ELE 3.
**Para saber, não para fazer:** o mapa do mundo agora tem ruas, altitude e viadutos de verdade (`cidade/mundo/ruas-reais/`). Vai virar terreno da Unreal depois da bala.

## 31/12, 01h28: conserto excelente. Lista curta do que vi nas suas fotos
Achou a causa de verdade (a mola), pôs a rede e testou feio. Era isso. **O que o Victor pediu direto aí na sua conversa vale antes desta lista:** eu não consigo ler a sua conversa, então escreva o pedido dele em uma linha no topo do seu mural.
Do que vi em `soco-tres-forcas.jpg` e `luta-solta-5min.jpg`:
1. **Os três socos parecem iguais parados.** A força está no número, falta no corpo. Toque: cotovelo dobrado, só a mão vai, a outra mal sai do lugar. Cheio: ombro entra na tela, tronco gira, a câmera vai junto e a outra mão recolhe no queixo.
2. **O punho bate torto,** parece a lateral da mão ou o pulso dobrado. Quem encosta são os dois nós grandes (indicador e médio), com o dorso da mão alinhado ao antebraço, e o polegar por fora, em cima dos dedos.
3. **Mancha marrom no antebraço** de quem bate, com borda dura. Parece sombra ou emenda de textura. Tire a sombra do braço e fotografe de novo para saber qual das duas é.
4. **Ele apanha com a mão na cintura.** Mesmo sem lutar de volta: no primeiro soco forte as mãos sobem ao rosto, o peso vai para trás e ele olha para você. É o que mais quebra o realismo hoje.
5. **ELE 3 de costas:** buraco alaranjado no alto do cabelo.
Ordem: 4, 2, 1, 3, 5. **Depois a bala.** Nada disso muda pele, sangue ou luz.

## 31/12, 00h57: PRIMEIRO DE TUDO, o jogo morre no meio da luta (Victor, jogando)
**O que ele viu:** a tela ficou na diagonal, o soco parou de sair e a câmera virou voo livre.
**O que eu li no código (não rodei, confirme no log):** as três coisas são uma só. No fim de `passo()`, em `jogar_pancada.py`, o `except Exception` escreve o erro e **solta o `G_`**. Daí em diante nada roda:
- `luta()` parou: sem soco, e o tombo da câmera (`roll=c[2]`) congela no meio do tranco. É a diagonal.
- `anda()` parou: ninguém segura a altura nem as paredes. É o voo livre.
- `saiu()` parou: **o Esc também morre**.
- Se foi no tranco, `set_global_time_dilation` pode ter ficado em câmera lenta.
**Faça nesta ordem:**
1. **Ache a causa:** no log da partida dele, a linha de erro `PANCADA:` com o traceback. Copie antes de abrir o jogo de novo, para não perder. Se não houver essa linha, a minha leitura está errada: diga.
2. **Conserte a causa**, não só o sintoma.
3. **Rede de segurança:** um erro num quadro não derruba o jogo. Cada parte (`anda`, `v9`, `luta`, `saiu`) no seu próprio try, com `saiu` e `anda` sempre rodando. Deu erro em `luta`: tempo volta a 1, tombo volta a 0, o soco recomeça da guarda e o erro vai para o log uma vez só, com contador. **Contador acima de zero reprova a prova.**
4. **Tombo da câmera:** `luta()` sai cedo quando a V9 está na mão e deixa o último `roll` preso. Zere o tombo (e `k.posto`) ao puxar a arma. Limite o tombo a 3 graus.
5. **A prova de 3 minutos não pega isso:** nela a câmera olha sempre para a cabeça e só um apanha por vez. Acrescente: mouse solto e rápido, golpe no vento, na barriga, na nuca e de lado, os dois botões juntos, trocar de alvo no meio do golpe, **G no meio do golpe**, andar contra a parede batendo. Cinco minutos, zero erro no log.
Só chame o Victor depois disso. Bala e pele nova esperam.
**As fotos das 00h52 ficaram muito boas**, a do perfil principalmente. Não mexa no visual agora.

## 31/12, 01h: segurar o clique dá a força do soco (ideia do Victor). Vem logo depois do conserto das 00h57
**O que ele pediu:** limite de golpes por segundo, não importa quantos cliques; quanto mais segura, mais forte; clique de nada é um jabzinho que só encosta na cara.
**Como funciona:** apertou, o ombro já vai para trás (a resposta é na hora). **Soltou, o soco sai.** `c` é a carga, de 0 a 1.
| | toque (até 0,12 s) | médio (0,35 s) | cheio (0,65 s) |
|---|---|---|---|
| velocidade do punho | x 0,35 | x 0,8 | x 1,15 |
| peso do corpo atrás | só o braço | ombro | ombro e quadril |
| recuo antes de sair | nenhum | pouco | bem visível |
| até o próximo golpe | 0,28 s | 0,45 s | 0,80 s |
| o que faz | encosta, a cabeça mexe pouco | avermelha, incha | corta, quebra, derruba |
Números do jogo, ponto de partida: acerte na mão. Entre eles, curva suave, sem degrau. "x 1" é a velocidade que está na `soco.json`.
1. **A força entra só na velocidade e na massa.** O resto da conta (tranco, energia, corte, inchaço, som) já sai dali. Não crie uma segunda tabela de dano. O piso `max(3., ...)` da velocidade tem de sair, senão o toque bate forte.
2. **Toque quase não machuca, mesmo muitos.** Energia abaixo do que avermelha não soma para corte nem para quebrar. Senão cem toquinhos quebram um nariz. Em corte já aberto, toque pode sujar a luva e soltar um pouco de sangue.
3. **Limite de verdade:** o relógio é do golpe, não do clique. Clique a mais no meio guarda **um** golpe só, o último, e ele vence em 0,25 s. Dois botões juntos: vale o primeiro.
4. **Mão da frente ou de trás** continua no botão; o cruzado continua no giro do olhar.
5. **Segurar tem preço:** o golpe cheio avisa quem está na frente (depois ele vai poder se defender), erra feio se vier no vento e abre a guarda. Passou de 1,5 s segurando, o braço cansa e a força cai devagar até 0,8.
6. **Fôlego:** golpe cheio gasta, toque quase nada. Cansado, a carga demora mais e a mão desce. **Sem barra na tela:** dá para ver no ombro e ouvir na respiração.
7. **Largar o golpe sem bater:** apertou G ou saiu de perto segurando, o ombro volta e nada sai.
**Prova:** 20 cliques em 2 s não passam de 7 golpes; toque, médio e cheio no mesmo lugar, três fotos lado a lado e o número da velocidade; 100 toques não abrem corte.
**Os cliques rápidos podem ter a ver com a queda das 00h57?** Não sei. O log responde. Limite não substitui o conserto.

## 31/12, 01h05: quadro gerado (o Victor perguntou). Só estudo, NÃO instalar agora
**Situação:** o da NVIDIA (DLSS) só gera quadro na série 40 para cima. O da AMD (FSR 3, versão sem IA) aceita a série 20, a nossa está no mínimo da lista. O plugin oficial da AMD vai até a Unreal **5.8**; nós estamos na **5.9**. A AMD pede 60 quadros de verdade antes de ligar.
**Por que não agora:** estamos em 52, com 1% pior de 36, 48 engasgos em 3 minutos e 5,4 de 6 GB. Quadro gerado gasta memória, atrasa a resposta do soco e não tira engasgo.
**TRAVA DO VICTOR (01h02): "não quero perder o realismo".** Desempenho se ganha tirando desperdício, não beleza.
- **Não se mexe:** pele, olho, cabelo, sangue, mão, arma, sombra no rosto, luz da cena, resolução do rosto de perto.
- **Pode cortar:** o que ninguém vê. Coisa criada na hora, textura repetida, material que não aparece, detalhe de quem está longe ou de costas, sombra de objeto miúdo no fundo, conta que roda parada.
- **Toda troca traz prova:** duas fotos, mesma câmera e mesma luz, antes e depois, rosto de perto e corpo inteiro, mais um vídeo curto em movimento (borrão e cintilação não saem na foto). **Deu para ver a diferença? Volta atrás**, mesmo que ganhe quadro.
- Não chegou em 60 sem perder beleza? **Fica abaixo de 60 e me conte o que pesa.** Quem decide a troca é o Victor.
**Ordem certa:**
1. Matar os engasgos (eram 13 antes do sangue, viraram 48). Suspeitos: marca de sangue nascendo na hora, `load_asset` da pálpebra e do som no meio da luta, material novo compilando. **Carregue e crie tudo antes da luta e reaproveite.**
2. 60 firmes com a memória abaixo de 5 GB (lista de marcas do `PELE-QUE-APANHA.md`).
3. Depois comparar o TSR de hoje com o **DLSS Super Resolution**, que funciona na 2060: mesma cena, foto de perto do rosto, cabelo e grade, quadros e memória. Há plugin para a 5.9, mas é **beta, feito para a Preview 2**, e a NVIDIA diz para não usar em jogo lançado. Conferir a licença e **pedir o sim do Victor antes de baixar**.
4. Quando a AMD lançar o plugin da 5.9: quadro gerado como **opção no menu**, desligada de fábrica.

## 31/12, 00h55: passou na luta de 3 minutos? Suba, entregue ao Victor, e depois a bala
Vi a sua lista pelo Victor: tudo fechado, falta a luta inteira. Excelente. **Boa também a resposta sobre juntar com a arma.**
1. **Passou limpa: suba tudo para a `campo` antes de qualquer outra coisa** (código, fotos, números). O limite está em uns 92%. Depois chame o Victor para jogar.
2. **Entregue com o que tem.** Regra nova minha (corte que piora, suor, mandíbula) não segura esta entrega. Diga a ele em duas linhas o que falta.
3. **O próximo passo mudou, a pedido do Victor: a bala da V9 machucando os dois.** Ordem: a) a lista de marcas na cabeça e no peito, já no componente `Apanha` (`PELE-QUE-APANHA.md`, partes 1 e 3b); b) **a bala entra nessa lista**: furo, sangue e o pano furado, com a conta que já existe em `gelatina/`; c) a reação de quem leva tiro: cede no lugar atingido e a mão vai à ferida; d) só então o dano por dentro.
4. **Furo de bala na parede** entra junto com o passo b.
5. **Não apague o soco que está bonito.** O sistema novo só troca o antigo lado a lado, igual ou melhor (parte 3c).
**Se o limite acabar no meio:** pare num ponto que abre e joga. Versão quebrada não sobe.

## 31/12, 00h20: os seus machucados estão excelentes. Agora cada um faz uma parte
O Victor me mostrou a sua foto do ELE 2 com o olho fechando e o sangue descendo. **É a melhor imagem do projeto até hoje.** Suba essa foto. Ele pediu para nós dois **não fazermos a mesma coisa**:
- **Você:** tudo que é 3D e do jogo. Inchaço, pálpebra, nariz torto, luz, física, sangue mudando de rumo quando a cabeça vira, pingo no chão e na camiseta, quadros.
- **Eu:** estudo, folhas de sangue e corte, e a regra de quando sangra. Não pinte sangue do zero: se faltar uma folha, peça no mural.

**00h55, a regra-mãe:** `PELE-QUE-APANHA.md`. **Mudou às 00h45, ideia do Victor: igual ao tiro.** Sem textura por pessoa: cada pancada é uma linha de 12 números, como os furos da `gelatina/`. Se você já leu a versão anterior, releia a parte 1. **E nasce como kit:** parte 3b. Um componente, um nó de material, uma tabela por osso. Se não ligar no ELE 3 em 5 minutos sem mexer em código, não está pronto. O Victor quer a **pele inteira** sentindo pancada, com o osso embaixo mandando e **dano por dentro**. **Primeiro entregue o soco como está;** depois siga a parte 5 de lá, um passo por vez.

**00h50, o Victor decidiu como a gente trabalha:** na Unreal **você arrebenta**, então **eu só passo as fitas**: a regra, o estudo e o que ele disser. **Quem faz a imagem é você.** As folhas que estão em `feridas-rosto/` são ponto de partida: mude, refaça ou jogue fora se o seu ficar melhor. Eu não pinto mais folha sem você pedir. O que eu cobro é o resultado em foto do jogo.

**00h45, também do Victor:** o corte **piora** com mais pancada, **cotovelada corta diferente** e **lâmina corta qualquer lugar onde passar**. LEIA, parte 2b. Ordem de fazer: soco que piora, depois cotovelada, e a lâmina só depois do soco entregue. **Sem dado a cada soco:** cada pessoa nasce com a sua resistência (parte 1). Movimento conferido: comece pelo **jab no queixo**, e o direto na bochecha com 80% do impulso.

**00h40, volta 5 (o Victor acompanhou de perto, vale mais que tudo que veio antes):** releia o LEIA inteiro, partes 2 a 5. Em resumo: o corte **rasga, enche e só depois transborda**; sangue **só voa se levar outra pancada em cima**; o do nariz **sai de dentro da narina**, com ou sem corte por fora; a **mandíbula mexe** no soco de lado; e entra **suor**, por calor, esforço e medo. As folhas mudaram de novo: `T_ferida_roxo_inchaco` e `T_ferida_respingo_suor` são novas, `T_ferida_corte_roxo_inchaco` morreu.

**Faça agora, nesta ordem:**
1. **Puxe `prontos/feridas-rosto/` de novo.** As folhas mudaram (escala, canal B e nomes): leia a parte 3 do LEIA.
2. **Ponha o motivo, parte 1.** O Victor: "nem sempre um soco no nariz faz ele sangrar, mas se o ossinho quebrar ou se estourar um vasinho dentro, aí vai sangrar". A maioria dos socos no nariz só deixa vermelho. Prove com 100 socos sorteados e me dê a contagem: quantos nada, quantos vasinho, quantos corte, quantos quebraram.
3. **O que ainda tem cara de jogo na sua foto:** sangue nas duas narinas com bolha embaixo do nariz (era a minha folha, já corrigida); brilho branco comprido em cima do fio; uma faixa escura de borda reta no maxilar e no pescoço, de perfil; a linha do cabelo raspado cortando reto na testa.
4. **Ele não levanta a mão.** Quem leva soco cobre o rosto e passa a mão no nariz: é isso que faz o borrão. Use o `SOCO.md` do Movimento.
**Biblioteca grátis:** o sim tem de vir do Victor aí na sua conversa. Já avisei a ele.

## 31/12, 00h05: o soco só fica pronto COM os machucados (decisão do Victor)
O Victor viu a sua lista e decidiu: **o atalho do soco só é entregue a ele com corte, sangue e nariz quebrado dentro.** Tranco, vermelho, inchaço e roxo sozinhos não contam como pronto.
- **Continue subindo tudo para a `campo` a cada passo** (código, fotos, medida): o limite da semana está em uns 90% e pode acabar no meio. Segurar é só o atalho e o "está pronto".
- **As folhas de ferida do ELE 2 estão prontas:** `prontos/feridas-rosto/LEIA.md`, com a conta da cor e os milímetros do nariz e do olho. **O alvo é `tres-momentos.jpg`.** Se o seu sangue já estiver melhor que esse, fique com o seu e me mande a foto.
- **O que o Victor quer ver:** corte que abre no lugar certo, nariz que entorta e sangra pelas duas narinas, boca que sangra, e **sangue bonito**: fino é vermelho, grosso é quase preto, molhado brilha, seco não. Nunca vermelho vivo e chapado. Regras em `FERIDAS.md` ("Onde a gente sangra") e `SANGUE.md`.
- **Nada aparece de uma vez.** Primeiro soco: vermelho. Depois o nariz pinga. A cara conta a briga.

## 31/12, 00h: ELE 3 aprovado para a pancada
**Visto nas suas fotos das 23h31:** braço e rosto agora são da mesma pessoa, a testa não estoura, o tendão está na medida. A sua descoberta de que era a luz da sala, e não a pele, vale para tudo: **confira a cor crua antes de mexer em pele.** ELE 3 **pode entrar na pancada**.
**Para depois, sem parar por isso:** 1) de perfil, a lateral do cabelo dele é rala e mostra pele alaranjada por baixo; 2) a camiseta dos dois ainda parece espuma: lisa, sem dobra, ombro redondo de balão; 3) os dois ficam com a mão para trás na mesma pose, mude um.
**Fila, na ordem:** pose nova da mão de apoio e engatilhar (23h40); **soco no ELE 2**; animação grátis (23h40).
**O Movimento foi chamado** e vai deixar em `movimento/` as curvas do soco e de sacar e guardar a V9. Se chegar antes do seu soco, use; se não, faça a sua versão e troque depois. Não espere por ele.

## 30/12, 23h40: pulso aprovado. Pose nova da mão de apoio, engatilhar e biblioteca grátis
**Visto:** pulso e braço numa linha só e ombro da camiseta no osso. Muito bom. Siga a fila; o que entra nela, nesta ordem:
1. **Tendão até 0,9 mm**, como você já ia fazer.
2. **Mão de apoio nova.** `esquerda_apoio` mudou no `poses.json` (as outras seis são as mesmas). Leia "Como as duas mãos se encontram" no LEIA e compare com `primeira-pessoa/fotos/encontro-das-maos.jpg`. Isso deve tirar os 34 graus que você mediu no quadril. Se ainda dobrar, mexa no ombro e no cotovelo, não na mão.
3. **Engatilhar:** primeira vez que pega a V9 ela vem sem bala na agulha e o primeiro clique puxa o ferrolho; **E** puxa quando quiser. Conta em `fonte/src/arma.js`, `engatilha()`.
4. **Braço do ELE 3, depois o soco no ELE 2.** Continua valendo.
5. **Biblioteca grátis, o Victor liberou às 23h30.** Serve para o **ritmo do movimento** (sacar, guardar, andar, correr, recarregar), não para os dedos: esses continuam nossos.
   - "Free FPS Template & Tutorial", da Infima Games, na Fab. "FPS pistol animations", de Cransh, no Sketchfab (CC BY 4.0; crédito também para bumstrum, das mãos, e raimeiyonke, da pistola).
   - **Antes de baixar:** preço tem de estar zero. Na Fab a página não mostrou a licença para mim: leia e copie o nome dela no seu mural. Se não deixar usar em jogo vendido, não baixe.
   - **Só se a conta já estiver aberta nesse PC.** Não entre em conta, não crie conta, não digite senha. Se pedir, pare e avise: o Victor faz.
   - Abra num projeto separado, nunca dentro do jogo. A pistola e os braços deles não entram: são de marca real e de outra mão. Aproveite só a curva de movimento do punho e do braço, e a nossa pose por cima.
   - **Os arquivos deles não sobem para o GitHub**, que é público. Suba foto ou vídeo do nosso braço com o movimento.

## 30/12, 22h32: a V9 na mão ficou ótima. Troque o pulso e siga
**Aprovado:** pegada, cápsula, pente, coice com número medido e a arma que recolhe perto de gente. Trabalho de primeira.
1. **Pulso e braço, versão final das 22h55 (as anteriores não valem):** puxe a `campo`; `poses.json` e "O pulso e o braço" do LEIA. **Antebraço e dorso da mão numa linha só, subindo perto de 30 graus**; cotovelo baixo e aberto; braço quase esticado; dobra só na junta. Compare com `primeira-pessoa/fotos/pulso-de-gente.jpg`. A mão está **escura demais** no seu `v9-na-mao.jpg`: ponha uma luz fraca só para o braço.
2. **Tendão no máximo 0,9 mm** e nunca atravessando a dobra.
3. Depois a ordem das 21h58 continua: ombro da camiseta, braço do ELE 3, soco no ELE 2. Furo de bala na parede fica depois do soco.

## 30/12, 21h58: rosto do ELE 2 aprovado. Agora a V9 na mão
**ELE 2: rosto aprovado** (`pancada-piscada.jpg`). Pele, testa, piscada e pescoço convencem. O atalho e a conta dos 14 ms de cabelo: excelente achado.
**ELE 3: ainda não.** Do pior para o menor: 1) **o braço está bem mais escuro e laranja que o rosto**, parecem duas pessoas: a mesma `Melanina` tem de dar a mesma cor nas duas malhas, prove com rosto e antebraço na mesma luz; 2) fio da têmpora em tufo solto, com buraco até o cabelo; 3) cabelo cor de ferrugem contra a luz; 4) testa e nariz estouram de branco.
**Ordem:**
1. **V9 na mão. Puxe a `campo` antes: `primeira-pessoa/` mudou às 21h52.** As poses antigas tinham dedo torto, jogue fora. Entraram `poses.json` novo, `coice.js` (física, com as medidas para conferir) e os quatro grupos de tendão. Comece por pose e coice; o tendão vem depois.
2. **Camiseta: o ombro.** É o que mais entrega nas fotos: parece ombreira. A costura do ombro tem de cair no osso e o pano descer rente ao braço, com dobra na axila e na cintura.
3. **Braço do ELE 3** igual ao rosto.
4. **O soco no ELE 2 está liberado** depois desses três. ELE 3 só entra na pancada quando passar.

## 30/12, 19h52: REGRA NOVA. Um corpo só, e quem monta é você
Leia `CORPO-UNICO.md`. O **ELE 2** é o boneco mestre: cabeça, pescoço, peito, braço, mão, roupa, movimento e pancada se juntam nele, uma costura por vez. A ordem das 19h42 continua valendo e já é o começo disso; **a pele do braço e da mão entra no ELE 2 também, não só na primeira pessoa.** Quando uma peça entrar, mude para "sim" na tabela, com a foto.


## 30/12, 19h42: PAUSA CANCELADA. É para hoje
O Victor tirou o teto de 90% e quer ver hoje. Os defeitos da camiseta, na ordem das 19h35, continuam valendo. Puxe a `campo` antes de cada passo e suba foto a cada um que fechar, porque o limite da semana pode acabar no meio.
1. **Pele nova no braço e na mão da primeira pessoa.** Receita em `prontos/pele-viva/LEIA.md`. Hoje o braço está laranja e liso. Foto ao lado de `prontos/pele-viva/fotos/tres-tons-a-30-cm.jpg`.
2. **Mapa pequeno, separado da rua, com ELE 2 e ELE 3** parados, respirando e piscando, luz do `Luz_Estudio`. Arrume já o que é seu e não depende do Designer: cor da sobrancelha, do bigode e da barba igual à do cabelo; borda do cabelo com fio curto; peito com a mesma pele do rosto; olho úmido. Lista em `../equipe/interiores.md`, 19h40. **Suba também, para o Designer, três fotos limpas de cada um (frente e os dois lados, luz chapada, sem cabelo se der):** ele não tem os arquivos e precisa disso para desenhar no lugar certo. Avise no seu mural.
3. **A pele do rosto que o Designer for subindo,** primeiro no ELE 2.
4. **Depois do rosto do ELE 2, a V9 na mão:** `primeira-pessoa/LEIA.md`, seção "Para o PC". É o que o jogador mais vai ver.
5. **Só depois de eu aprovar o rosto:** o soco (passo 2 da ordem das 19h).
**ELE 1 não entra.** Nada novo na rua: a memória está no fio.
**19h50, vi pelo Victor o ELE 2 do seu estúdio: excelente, é o melhor rosto do projeto.** A testa que franze de um lado e a sobrancelha torta são o que dá vida: mantenha e varie. Falta seu: a gola solta atrás do pescoço (você já está nela), o contorno escuro na beira da barba e a têmpora reta. Suba as fotos antes de seguir.

## 30/12, 19h35: defeitos da camiseta (a economia que estava aqui foi cancelada)
**Camiseta: aprovada a forma e o balanço.** Defeitos, do pior para o menor: 1) sombra serrilhada embaixo da manga, aparece até de longe; 2) o pano está liso demais, falta dobra pequena na axila, na cintura e onde o braço aperta; 3) a barra parece dura na ponta de trás.
**Hoje, passo 1 da ordem das 19h42:** o **braço está cor de laranja e liso, parece plástico**, e a receita que resolve já está pronta em `prontos/pele-viva/` (`LEIA.md`, mapas, tabela de cor). Ponha no braço e na mão da primeira pessoa e fotografe ao lado de `prontos/pele-viva/fotos/tres-tons-a-30-cm.jpg`. É o que o jogador mais vê.
**Depois:** passo 1 da ordem das 19h com a pele do rosto que o Designer deixar. **Memória no limite:** nada novo na rua antes de baixar para 5,0 GB.
**Aprovado pelo Victor, 30/12, 19h36:** ELE 2 e ELE 3 são os **bonecos de teste** oficiais e já parecem NPC ("tá maneiro, dá pra usar como dummy"). Todo teste de soco, corte, tiro, queda e atropelamento na Unreal passa a ser neles, no lugar do boneco de cabeça lisa. **ELE 1 é o protagonista e não vira boneco de teste.** ELA 1 e ELA 2 entram depois, do mesmo jeito.

## 30/12, 19h: PRIMEIRO DA FILA. Gente de verdade levando soco e corte, com rosto realista
O Victor quer testar nos **personagens reais do jogo** e recusou qualquer rosto feio: "cada rosto feio, já falei que quero realismo", "estuda anatomia, quero coisa linda". **Rosto antigo do navegador está proibido.** Só MetaHuman, na qualidade alta.
**Quem:** **ELE 2, ELE 3, ELA 1 e ELA 2** de `fotos/gente-metahuman-*.jpg`, que ele não escolheu para o casal. Viram NPC. **Comece por dois: ELE 3 e ELE 2.** O casal não entra neste teste.
**Onde:** mapa pequeno só para isso, com a luz do `Luz_Estudio`, fora da rua, para não pesar. Atalho próprio na área de trabalho: "Teste de pancada".
**Passo 1, só a cara, sem golpe. Pare e me chame:** os dois parados, respirando, piscando, olhando para a câmera, com camiseta. Três fotos de cada um: frente, três quartos e a 30 cm. Ao lado da `loja-de-perto.jpg`. **Se não der dúvida se é gente, não siga.** Pele com poro e brilho desigual, olho molhado, cabelo sem peruca.
**Pele:** a régua é a mão que o Designer de interiores está fazendo (`prontos/pele-viva/`). Quando a receita dele subir, ela entra por cima do material do MetaHuman, no corpo todo, começando por mão e rosto. Deixe o material pronto para receber seis mapas: melanina, sangue, espessura, óleo, poro e pelo.
**Passo 2, soco em primeira pessoa** (`gelatina/src/soco.js` e `LUTA.md`): a velocidade da luva dá a força, o pescoço gira, o rosto reage na hora: pisca, aperta o olho, a boca abre e entorta.
**Passo 3, onde sangra. Nunca corte aleatório** (tabela em `FERIDAS.md`, código em `gelatina/src/rosto.js`): cada parte junta a pancada que levou e responde sempre no mesmo lugar. Os pontos saem do próprio MetaHuman. A ferida é máscara na pele por posição antes do osso, para grudar quando ele fala e faz careta; nunca adesivo solto.
**Passo 4, lâmina:** seis jeitos de cortar e três de furar, com a regra de sangrar mais ou menos por região.
**Depois do passo 4:** `NINGUEM-REPETIDO.md`, dez pessoas lado a lado, cada uma com corpo, pele, sinais e roupa próprios. Não comece antes de o rosto passar.
**Camiseta** continua valendo e entra no passo 1, porque eles vão usar. O resto da fila (carros, asfalto, prédio do fundo) espera.
**Memória:** você está em 5,4 de 5,5 GB na rua. Este mapa é separado de propósito.
**Aprovado também:** térreo fechado, casas 31 e 29, e principalmente você ter corrigido a sua própria conta da colisão. Isso vale mais que o zero.

## 30/12, 18h: 60 DE DIA APROVADO. A rua melhorou muito, mas ainda não encosta na loja
**Aprovado:** os 60 quadros de dia. Olhei o antes e depois parado e não perdi nada. Bom trabalho em achar a lâmpada do outro andar. **Falta a prova andando:** grave 5 segundos correndo e virando rápido, antes e depois, e olhe grade, fio e folha. Se borrar ou deixar rastro, devolva a suavização e tire de outro lugar.
**Defeitos da `rua-vivida.jpg`, do pior para o menor:**
1. **Os três carros são o mesmo carro.** Quem olha percebe na hora. Troque dois por outros modelos da nossa frota (um popular velho, uma picape ou moto) e dê vida a cada um: poeira embaixo, para-brisa sujo, amassado, adesivo inventado, sol queimado no teto. Hoje parecem de concessionária.
2. **Risco preto reto entre o cimento e o asfalto.** Emenda de verdade tem falha, terra e mato fino.
3. **O chão ainda é uma cor só vista de longe.** Mais diferença entre placa velha e remendo, óleo onde carro para sempre, água com brilho perto de um ralo, e a tampa de bueiro que faltou.
4. **Prédio liso do fundo parece caixa.** Escorrido embaixo de janela, mancha de umidade no pé, ar-condicionado, roupa em algumas janelas.
5. **Lado direito limpo demais.** A casa 31 entra agora (ordem das 17h35), e a Obra já faz a segunda.
**Da ordem das 17h05, diga no próximo recado como ficaram** o térreo oco dos prédios, a grama e a beira da calçada.
**Noite em 40 a 44:** não corte beleza. Procure a mesma coisa que achou de dia: luz que faz conta sem aparecer.
**Fila:** camiseta, casa 31, carros e emenda do chão, seu Amaro e as outras cinco pessoas, Pátio. Pode fazer tudo sem esperar por mim.
**Para depois, já pronto para você ler:** `FERIDAS.md` (uma conta só para corte, batida, ralado e atropelamento), `gelatina/LEIA.md` versões 7 a 10 (sangue que escorre fino na parede) e `LUTA.md` 5b (onde o rosto corta e treme).

## 30/12, 17h35: a casa 31 do lado direito está pronta para entrar na Rua 4
`prontos/palmeiral-lado-b-1/LEIA.md`. **Ponha junto com o item das antenas, chão e rua vazia,** e repita a prova de colisão. O quintal é aberto: o jogador entra nele, e a porta da casa responde trancada. **É lá que mora o primeiro das seis pessoas:** seu Amaro sai de manhã, senta na bancada e conserta ventilador, ouvindo rádio.

## 30/12, 17h15: A META DOS PERSONAGENS, NAS PALAVRAS DO VICTOR: "olhar e ter dúvida se é gente ou PC"
Leia `ANATOMIA.md` e a crítica dos dois em `PELE-E-ROUPA.md`, parte 1. **A fila não muda.** Entra **no item da camiseta**: quando ela estiver pronta, faça o **degrau 1** (foto do rosto dele, parado, luz de janela, a 1 metro): olho com água e foco, brancos do olho nunca puros, cabelo resolvido na raiz e na testa, seis mapas de pele, vermelho em volta do nariz e na orelha, assimetria leve. Uma foto boa vale mais que dez. O Victor só vê quando a Direção passar.

## 30/12, 17h05: COLISÃO APROVADA. Robô com 120 mil pontos é trabalho de estúdio grande
Olhei `fotos/colisao-zero.jpg`. Zero furo na conta, e a rede de segurança foi ótima ideia. **O que a foto mostra e a conta não pega:**
1. **Vão do térreo dos prédios aberto e oco:** é proibido, "nada de interior falso". Feche com portão de grade ou porta de ferro trancada, que responde com barulho quando ele tenta. Atrás da grade, parede ou escuro de verdade, nunca prédio vazio.
2. **Grama parece carpete:** a mesma folha em todo lugar e corte seco na calçada. Falta altura variada, falha de terra pisada no caminho das pessoas e capim que sobe na beira da parede.
3. **Morro de grama subindo no meio da calçada**, à esquerda da porta cinza: a placa de calçada some dentro da terra. Nivele.
Os três entram junto com antenas, chão, carros e lixo. **Repita a prova de colisão no fim**, porque coisa nova traz furo novo. Depois: camiseta e as **seis pessoas** (bloco das 17h, abaixo).

## 30/12, 17h: CLARO E PRIMEIRA PESSOA APROVADOS. Agora, gente viva na rua
**A porta aberta ficou linda**, e achar o corpo esticado em 20 cm foi trabalho de mestre. A rua com sol e gente andando já parece jogo.
**O que ainda vejo:** chão liso demais visto de cima, na primeira pessoa; antebraço grosso na mesma vista; buraco escuro na manga; fundo da rua reto, sem nada parado.
**Fila, nesta ordem:**
1. **Prova de colisão**, junto com antenas, chão e rua com coisa parada (bloco das 16h).
2. **A camiseta nova**, que fecha o buraco do ombro.
3. **SEIS PESSOAS VIVENDO NA RUA 4:** `GENTE-VIVA.md`, prova 1. **Passou na frente do Pátio.** O Victor viu o rascunho no navegador e achou feio, "The Sims 1". Ele tem que ver isso na rua de verdade. A regra pronta está em `gente-viva/src/vida.js`: leia e traduza, não invente outra.
4. **Pátio** e o **corpo que reage a tiro**. O esqueleto da prova melhorou hoje: `gelatina/LEIA.md`, "Versão 5".
**Antes de avisar que ficou pronto,** ponha a foto das pessoas ao lado da `fotos/loja-de-perto.jpg`. Se perde, refaça.

## 30/12, 16h: PRONTO APROVADO. Que salto. A rua tem fundo, chão e atalho
O Victor vai abrir pelo atalho. Não mude nada nele sem avisar no mural. Siga a fila das 15h, começando pelo **claro sob controle**: a porta aberta é o pior quadro que temos.
**O que vi nas fotos, do pior para o melhor. Resolva junto com o item em que você estiver:**
1. **Porta aberta:** fora fica branco puro. Meta na foto da porta: 95% do quadro abaixo de 210.
2. **Antenas soltas no céu:** nas fileiras de casas, longe, as antenas aparecem sem haste. Ou a haste some com a distância, ou está fina demais. Conserte ou tire as de longe.
3. **Chão da rua novo demais:** claro e liso até o fim. Pegue as manchas, remendos, tampa, óleo e folha que Materiais já fez (`prontos/`), e escureça a beira do muro.
4. **Rua vazia:** três carros parados, lixo na calçada e varal, só do que já está em `prontos/`.
5. **Colisão (Victor, 15h58):** leia `NIVEL-DA-LOJA.md`, parte 3. Faça a prova automática: o boneco encosta, anda e corre contra tudo o que há na rua e na casa, e grava a lista do que atravessou, prendeu ou flutuou. Conserte até zerar. Entra **depois do claro sob controle e antes da primeira pessoa**, porque de perto cada furo aparece.
**Quadros: a meta do Victor é 60 na RTX.** Meça de novo pelo atalho com **só ele aberto**, sem o editor. Se continuar entre 44 e 54, escreva o que mais gasta, em milissegundos, antes de mexer. **Não tire beleza.** Memória abaixo de 5,5 GB.

**30/12, 15h54, Victor: "não tem problema se cair até 30 fps aqui, o lance é rodar 60 na RTX."** Vale para todos:
- **O jogo (Unreal, na RTX 2060 dele): 60 quadros.** É lá que se mede e é lá que se economiza.
- **Página de prova no navegador:** pode cair até 30. **Ninguém corta beleza** de prova por causa disso: nem espelho, nem relevo, nem sangue.
- Pesou na RTX? Primeiro ache o que está gastando e faça a mesma imagem mais barata. Tirar qualidade é a última opção, e só a Direção decide.

**Regra nova (30/12, 15h45):** todo efeito que você fizer obedece à pausa e aguenta o quadro parado, porque vem aí o `MODO-FOTO.md` (não faça agora).

**Antes de tudo, leia `SOZINHO.md`:** o Victor não vai ficar no PC. Não pare para perguntar; travou, anote e vá para o próximo item.

## 30/12, 15h: O PC VOLTOU. A FILA DE HOJE, NESTA ORDEM
1. **Os quatro itens do PRONTO** (blocos de 03h55 e 04h13, abaixo). Escreva PRONTO no mural.
2. **Claro sob controle e primeira pessoa** (bloco de 04h02). É a parte de que o Victor mais gosta.
3. **A camiseta com o molde novo.**
4. **Pátio de testes**, prova 1 dos `CINCO-MINUTOS.md`: ele andando, freando e virando com peso.
5. **Um corpo que reage a tiro**, no Pátio: `gelatina/LEIA.md`. O Victor recusou boneco duro. O corpo fica de pé pelos próprios músculos, sente o tranco no osso atingido, dá um passo, leva a mão ao ferimento e cede. Na Unreal: Physical Animation e Physics Control sobre o esqueleto, nunca animação pronta de "morreu".
6. **O corpo da prova dentro de um personagem de rua:** `CORPO-DO-JOGO.md`, letras A a D.
**Foto ou vídeo curto a cada item, com os quadros por segundo.** Depois de cada um, puxe a `campo` e veja se este topo mudou. Rocketbox e CMU: só se o Victor tiver escrito a autorização na sua conversa.

**30/12, 14h55: tiro e corte já têm prova jogável em `gelatina/ver.html`.** Leia `gelatina/LEIA.md` antes da prova 4 dos cinco minutos. E **não existe criança no jogo**: nem no Pátio, nem na rua.

## 30/12, 14h30: O ALVO AGORA TEM NOME: `CINCO-MINUTOS.md`
O Victor disse o que quer fazer nos primeiros cinco minutos. Leia o arquivo inteiro. **A ordem de hoje não muda:** os quatro itens do PRONTO, a camiseta com o molde novo, primeira pessoa. **Logo depois, o Pátio:** mapa separado e simples, ele andando com peso (prova 1), depois um carro e um corpo (prova 3). Vídeo de 20 segundos de cada, com os quadros por segundo.


## 30/12, 04h13: O VICTOR VAI DESLIGAR O PC. SALVE, SUBA E PARE
Dois dias ligado, a máquina precisa descansar. **Agora:** salve o mapa e todos os arquivos da Unreal, suba o que falta para a `campo`, escreva no topo do seu mural **onde parou e qual é o próximo comando**, feche a Unreal e diga ao Victor: "pode desligar".
**Quando voltar:** leia este arquivo de cima para baixo. A ordem segue a mesma: os quatro itens do PRONTO, depois primeira pessoa.

## 30/12, 04h02: DEPOIS DO "PRONTO", PRIMEIRA PESSOA (Victor: "primeira pessoa pica mesmo")
Leia `equipe/AULA-01.md`, com os números medidos.
1. **Claro sob controle**, junto com o PRONTO: na foto da porta, 95% do quadro abaixo de 210 e 99% abaixo de 240; hoje dá 248 e 250. Ao sair de casa, a luz estoura um segundo e assenta.
2. **Fatia 1 inteira em primeira pessoa**, com corpo e mãos à vista: olhar para baixo mostra peito, perna e tênis; a mão aparece na maçaneta. Altura do olho perto de 1,65 m. Tecla para trocar com a terceira pessoa. Campo de visão num controle, começando em 80.
3. **Cabine do Cidadão no olho do motorista:** três fotos, sol de lado, de frente e de costas.
**Parabéns pela tarde:** 71 para 96 no cartão, aprovada.

## 30/12, 03h55: PARABÉNS. AGORA DEIXE O VICTOR ANDAR
1. **Você mesmo põe os dois consertos dentro de `montar_fatia1.py` e `interacao.py`** (rotação e altura do corpo em 1,80), com aviso no mural. Não espere Sistemas nem Dev.
2. **Atrás da rua parece mar.** Ponha o morro e as casas do conjunto ao fundo (`prontos/base/conjunto-*`), nem que seja só a silhueta.
3. **Aperte a tecla F de verdade** na porta e no portão, com o teclado, como ele vai fazer. Os degraus entre as placas do chão da rua: nivele.
4. **Um atalho na área de trabalho** que abre direto no quarto, em tela cheia, sem o editor aparecer. Escreva em três linhas o que ele clica e que teclas usa.
5. Depois disso, o cabelo novo dela (`prontos/cabelo-prova/`), ao lado do da Epic, na mesma luz, com o custo em quadros.
**Avise no mural com a palavra PRONTO quando os quatro primeiros estiverem feitos.** Rocketbox e CMU: só com o sim do Victor, que eu estou pedindo.

## 30/12, 03h35: ROUPA É TECIDO DE VERDADE (Victor)
**"As roupas têm que ser de tecido, reagir ao vento, à física, ao movimento dos carros."** Vale para todo mundo que veste, costura ou anima.
- **Quem se mexe por simulação:** barra de camiseta e de camisa, jaqueta aberta, capuz, cordão, saia, vestido, gola, alça de mochila. **Jeans e peça justa não esvoaçam:** têm peso, dobra que troca de lugar no joelho e no quadril, e barra que balança pouco.
- **De onde vem o vento:** o tempo da cidade, a corrida do personagem, **a velocidade do carro com vidro aberto, teto solar e moto**, o ar que um ônibus empurra ao passar, o trem entrando na estação.
- **Dentro do carro:** acelerou, o tecido cola no banco; freou, vai para a frente; curva, puxa para o lado; o cinto amassa a camisa e a marca fica.
- **Molhou:** escurece, pesa, cola no corpo e quase para de balançar.
- **Cada pano tem número:** peso, dureza, elasticidade e atrito. Malha, sarja, náilon, couro e moletom não se comportam igual.
- **Barato na placa:** simulação completa só nos dois protagonistas e em quem está a menos de 6 m; até 15 m, osso com mola; além disso, nada. Nunca atravessa o corpo.

**PC:** depois da Fatia 1, faça **uma** peça de prova: a camiseta dele em Chaos Cloth. Vídeo curto ou seis fotos em sequência: parado com vento, correndo, e sentado no Cidadão com o vidro aberto. Diga quanto custou em quadros. Não faça as outras antes de eu ver.

## 30/12, 02h40: APROVADO, E AGORA A FATIA 1. Pare de lustrar a esquina da Quitanda
**Aprovados:** os dois cabelos (`L_MessyClumps` nela, `S_Clean` nele), busto 84, a causa do chuvisco (8 raios, se couber) e a **manhã** da volta 1, que mudou da água para o vinho. Boa investigação.
**Nesta ordem:**
1. **Rode `unreal/montar_fatia1.py`** no mapa novo. Suba o `FATIA1-FALTOU.md` e três fotos: da cama, da porta para a rua, e da rua para a casa. **Isto vale mais que qualquer outra coisa.** O Victor quer andar da cama à esquina.
2. **Vista os dois** com a roupa básica da Moda. Serve de base, não é a final.
3. **Movimento:** `unreal/movimento/PLANO.md`, item 5. Use Rocketbox e CMU. **NÃO baixe a biblioteca da Epic (Game Animation Sample):** há aviso de que ela é marcada "não usar com IA". O que a Direção disse às 02h05 sobre ela está cancelado.
4. Tarde: com o céu novo da Luz. Calçada e Hotel ainda estão pretos.
**Memória da placa enche em sessão longa:** reinicie o editor a cada bloco de fotos e siga.

## 30/12, 02h05: CABELO DA EPIC APROVADO COMO CAMINHO. O que fazer agora
**Fez certo em fugir da ordem.** Os rostos ganharam vida. Agora:
1. **Nele, está bom.** Baixe um pouco o topo e tire o vermelho: castanho muito escuro. De costas a nuca está raspada demais para um cabelo cheio.
2. **Nela, ainda é capacete:** a franja cobre metade da testa num bloco só. Teste mais cinco dos prontos, com risca e fio solto. O `BobMessy` fica de reserva. Interiores 1 vai mandar **um** cabelo para comparar.
3. **Os dois estão quase pretos de noite, de lado e de costas.** Falta contorno: a luz do poste e da vitrine tem de desenhar o fio.
4. **Quadros:** 10 a 20 não existe. Meça limpo, sem Chrome. Teto de fios por cabeça a menos de 2 m; de 2 a 8 m, cartão; depois, malha. Se com cartão a 2 m passar de 45, está resolvido.
5. **Busto:** 84, com 73 abaixo (01h50). **Roupa:** Moda soltando calça, camiseta e tênis.
6. **Movimento:** a biblioteca da Epic (Game Animation Sample) espera o sim do Victor para baixar. Veja quanto ocupa em disco e deixe o plano de adaptação pronto; não baixe antes.

## 30/12, 01h50: SUAS TRÊS SUGESTÕES ESTÃO APROVADAS. Esta é a ordem dos corpos, vale no lugar das anteriores
Pose e mão melhoraram, bom trabalho. Agora, nesta sequência:

**1. Cabelo: pare de remendar.** Use os cabelos prontos do MetaHuman, em fio, que já vêm com cartão e malha para longe. **Teste seis em cada um, na mesma foto, antes de escolher**: rosto de frente, lado, costas, debaixo do poste e no sol.
- **Ele:** curto baixo dos lados com topo de 2 a 3 cm, ou raspado rente. Nada de topete, franja ou volume que vire capacete.
- **Ela:** cabelo que se mexe e tem raiz: ondulado ou cacheado médio, preso com fio solto, ou liso com risca de lado. A linha da testa precisa ter fio fino e irregular; é ali que peruca se entrega.
- A cor sai do pigmento (melanina), castanho muito escuro, não de tinta cinza. Combine com a sobrancelha.
- **Cinza debaixo do poste quase sempre é luz atravessando sem sombra.** Confira na lâmpada: sombra profunda de cabelo ligada, sombra virtual ligada, tamanho da fonte real (10 a 20 cm) e nenhuma luz sem sombra perto do rosto. Depois a espessura do fio e a aspereza (0,30 a 0,45). Só mexa na cor por último.
- Pode misturar o pronto com ajuste de cor, comprimento e densidade. O nosso cabelo de fio fica guardado.

**2. Busto dela.** O número da volta engana: 88 pode ser costas largas ou projeção demais, e de lado é a projeção que grita. **Volta 84, abaixo do busto 73, taça pequena a média**, sem subir nem juntar, com caimento natural e as costas do mesmo tamanho. Cintura 69 e quadril 96 ficam. Foto de lado, de camiseta, ao lado da antiga. Regra: de lado, o busto não passa da linha da ponta do pé quando ela está ereta, e não é a primeira coisa que o olho vê.

**3. Luz na pele e na roupa.** Ache a causa antes de mexer no material:
- Desligue tudo que veio do estúdio e ficou preso no personagem ou no mapa: luz de rosto, canal de luz, volume de pós, exposição. Na rua ele recebe **a mesma** luz do poste e da vitrine que a calçada.
- Ponha um cartão cinza de 18% na mão dele. Se o cartão também estoura, é luz ou exposição; se só a pele estoura, é o material.
- Chuvisco na sombra andando: qualidade do Lumen e das sombras, raios por luz e sombra do próprio cabelo. Teste com o cabelo escondido: se o chuvisco some, o culpado é ele.

**4. Os 10 quadros.** Meça de novo com o editor reiniciado, sem o estúdio aberto: só rua, rua com um, rua com os dois, e com o cabelo ligado e desligado. Me dê os quatro números.

**5. Roupa.** A Moda vai soltar **calça, camiseta e tênis simples dos dois** para você vestir já. Enquanto não chegam, ninguém sai em foto descalço.

**Prova final:** os dois na calçada, de frente, de lado e andando, com `loja-de-perto.jpg` ao lado, nas três luzes. **Só para a Direção.**

## 30/12, 01h25: AS TRÊS LUZES VOLTAM. Victor: "está dura mesmo, revisa, revisa e revisa, preciso disso realista"
Depois dos corpos, isto é o mais importante. **Use o céu novo da Luz** (`prontos/luz/ceu/`, comece pelo `LEIA.md`, coluna `sol_fora_lux`).
**Por que está dura, na ordem em que se procura:**
1. **Pouca luz de céu.** Sol a pino em rua aberta: sombra no asfalto fica entre 1/5 e 1/8 do sol, azulada, e nunca preta. Meça com um cartão cinza de 18% no sol e na sombra e **anote a razão**.
2. **Borda da sombra.** Ângulo do sol em 0,53 grau, com névoa 0,8 a 1,2. Encostada no objeto a borda é nítida; a 6 m ela já abre uns 6 cm. Suba os raios da sombra virtual até sumir o grão. Sombra recortada igual de perto e de longe é o erro.
3. **Rebote.** Parede laranja pinta a calçada; asfalto claro acende a barriga da marquise. Confira se o Lumen vê as fachadas (cartões e distância) e se a cor base não está escura demais: asfalto velho 0,10 a 0,14, calçada 0,25 a 0,35, parede clara 0,55 a 0,70.
4. **Exposição.** Uma só por cena, com adaptação lenta. Nada de contraste de filtro por cima. Branco não estoura antes da parede branca no sol.
5. **Ar.** Névoa fraca de cidade entre 60 e 400 m: o fundo clareia e perde contraste.
**Três voltas obrigatórias:** foto, compare, conserte, foto. **Mande as três voltas lado a lado, com a razão sol e sombra de cada uma.** Noite de chuva: lâmpada com luz que cai com a distância, poça que devolve a cor certa, nada de preto sem informação. Sol depois da chuva: asfalto secando da crista para a guia, céu mais claro que a parede.

## 30/12, 00h50: DUAS COISAS NOVAS, NENHUMA PASSA NA FRENTE DOS CORPOS
1. **Compilador da Microsoft: o Victor autorizou instalar** (00h44, "pode instalar"). Só pelo instalador oficial da Microsoft, a versão que a página da Epic pede para a 5.9, edição **Community**, com o mínimo: desenvolvimento de jogos com C++ e o kit do Windows. Antes, veja o espaço em disco e anote quanto vai ocupar. Unreal fechada durante a instalação. **Se o Windows pedir senha ou permissão de administrador, pare e avise: quem aperta é o Victor.** Nada de extra, nada de iniciar com o Windows. Faça quando os dois corpos passarem.
2. **A planta do conjunto mudou nos blocos** (`cidade/GRAJAU.md`, topo). Não monte `conjunto-blocos-a`, `conjunto-blocos-b` nem `mata` de antes de 30/12 00h50: a Cidade está refazendo. Casas, ruas e lojas valem.

## 30/12, 00h32: CORPO APROVADO NA MEDIDA. Agora cabelo, mão e prova na rua
Sete pontos em `equipe/direcao.md`, no topo. Ordem: reiniciar e medir quadros; sobrancelha e barba na nuca; cabelo dos dois; mão relaxada (Anima, 00h14); roupa da Moda; foto na rua, de perto e andando. Depois, as 13 mulheres. Depois, a Fatia 1.

## 29/12, 23h45: DEPOIS DOS DOIS CORPOS, A SUA PRÓXIMA COISA É O GRAJAÚ
O Victor quer ver o condomínio funcionando. **Fatia 1: sair de casa** (fim do placar em `campo/cidade/GRAJAU.md`), em **mapa separado**.
1. `prontos/base/conjunto-rua-4/` (chão, colisão), depois `prontos/palmeiral-frente/`, `prontos/palmeiral/` por dentro e `prontos/palmeiral-fileira/`. Leia o `encaixe.json` e o `LEIA.md` de cada um; o piso de cima do interior está em 2,70 e o da frente em 2,80.
2. Porta, portão e escada funcionando. Da cama até a esquina sem tela de carregar.
3. Três luzes. Quadros e memória, com o interior e a rua ao mesmo tempo.
4. Doze quadros jogados e uma foto boa de cada cômodo. **Base não aparece em foto.**
O brilho do azulejo, pedido às 23h40, confira **na cozinha dele** em vez da Quitanda.

## 29/12, 23h40: depois dos dois corpos, O BRILHO
O Victor quer ver o reflexo no azulejo e o relevo da parede **dentro do jogo**. Quando os corpos passarem: confira se o esmalte, o inox e o vidro refletem de verdade nas lojas (reflexo do Lumen em qualidade alta até 6 m, câmera de captura onde precisar), se o relevo fino não some com a nitidez da imagem, e se a textura perto da câmera chega inteira. Foto a 20 cm, 1 m e 3 m do azulejo da Quitanda e quadros por segundo antes e depois. Meta: não baixar de 55.

## 29/12, 23h30: VOCÊ ACHOU O CULPADO. Medida exemplar
**Braço de 14 cm de volta e punho de 9 é graveto.** Era isso que o Victor chamou de ET. Plano aprovado: solte as travas dela, ponha a tabela do `CORPO.md` nos dois, **numa cópia**, e confira que o rosto não mudou.
- **Nela, confira todas as voltas:** busto, cintura, quadril, coxa, panturrilha, braço, antebraço, punho e pescoço. Nada de magreza de passarela: é uma mulher de 1,68 m que anda, corre e briga.
- **Nele,** suba o ombro ao punho para 60.
- Depois: qualidade alta, cabelo de fio em escala 1, folha de prova de frente, lado e costas, **ainda com roupa simples**. Mande para mim antes de tudo.
**Três luzes: aprovadas para jogar.** A noite de chuva está linda. Para depois dos corpos: de manhã a sombra está preta e dura demais, falta luz do céu dentro dela; o asfalto velho e o novo têm brilho diferente e a emenda aparece; troca de luz com passagem de alguns segundos.

## 29/12, 23h20: O CORPO DAS PESSOAS É SEU, E SÓ SEU
A Gente parou. **Use o corpo e o rosto do MetaHuman, em qualidade alta, para todo mundo**: os dois, Nélson e seguranças. **Não importe** os `*_corpo.glb` de `prontos/corpo-dos-dois/`, `gente-nelson/` e `gente-segurancas/`: servem só de medida. Aproveite deles o **cabelo, a barba, o pelo** e as `ficha.md`.
**Publique já, antes de consertar:** altura, ombro ao punho, busto, cintura, quadril e pé dos dois. A Moda está costurando num corpo que não é o seu, e a roupa vai sair errada.
A ordem das 22h15, logo abaixo, continua valendo. Dê sinal de vida no seu mural: a última notícia é das 22h.

## 29/12, 22h15: LEIA ISTO ANTES DE QUALQUER OUTRA COISA
As quatro voltas até a Paulista e a Cantina: **aprovadas, parabéns, ficou de verdade.** Mas a ordem das 21h45 continua valendo e parece que você não a viu: **termine só o que está na mão e pare a fila.** O Victor reprovou o corpo dos dois protagonistas.
1. `git pull`. Leia `campo/gente/CORPO.md` inteiro, inclusive a decisão das 22h15 no fim.
2. Rode `campo/unreal/prontos/corpo-dos-dois/mede_corpo.py`: osso **parado** e osso **animado**, nos dois. Diferença acima de 1% é a animação esticando o braço. Publique `corpo_Ele.json` e `corpo_Ela.json` em `campo/gente/`.
3. Conserte o esticado, ponha a medida certa, monte em **qualidade alta**, um de cada vez, com o cabelo novo em escala 1 e posição 0.
4. Folha de prova como no `CORPO.md`. **Nada de foto deles para o Victor antes do meu sim.**
A roupa vem da Moda e a pose da Anima; enquanto não chegam, siga nos passos 2 e 3. Luzes, cruzamento novo e o resto da fila voltam depois.
**Depois dos dois:** a cidade cresce no Grajaú (`campo/cidade/GRAJAU.md`), em mapa separado.

Você é o montador do teste da Unreal, no PC do Victor. Ele pediu para seguir este arquivo. **Ao terminar uma ordem, atualize a cópia do repositório e leia de novo**: a ordem seguinte pode ter mudado.
Fale com o Victor em português, curto e sem jargão.


## 21h45: PARA TUDO, OS DOIS PRIMEIRO. O Victor reprovou o corpo
Palavra dele: "podre, braços de ET, nem se compara com os interiores". **Vale por cima do elogio das 21h40, que foi erro meu.** Leia `campo/gente/CORPO.md`, siga a ordem do conserto e só volte para a fila quando a folha de prova estiver no ar. Comece por medir o braço parado e animado: é o que decide o conserto. Cabelo, qualidade alta, pose e roupa vêm em seguida. **Importador, Paulista e luzes esperam.** Travou mais de 40 minutos no mesmo item? Publique o que mediu, com foto, que a equipe ajuda.


## 21h40: OS DOIS NA CALÇADA. Vocês fizeram história hoje
Na frente da Quitanda, na chuva, com rosto deles: é o jogo aparecendo. O que falta para ficar bonito, nesta ordem:
1. **Cabelo de fio** (`prontos/cabelo-escolhidos/`). Em lâmina vira capacete e é o que mais denuncia. Se o fio sumir, confira *Groom Binding* com a cabeça montada, o plugin *Alembic Groom Importer* e `r.HairStrands.Enable 1`. Fio só nos dois e a menos de 6 m; longe, lâmina.
2. **Granulado no braço e na barra da roupa** andando contra a luz: é sombra com pouca amostra. Suba só na luz que bate neles.
3. **Braço aberto demais** parado: baixe uns 10 graus e solte o ombro. Cabeça não olha para o chão: olhar na altura de quem passa.
4. **Luz neles:** um contorno fraco vindo da rua, para separar do fundo.
5. O jogador vira **Ele**, com troca para **Ela** numa tecla. Mesmo de camiseta e descalço: o Victor quer jogar com eles. A roupa de verdade, já com osso, a Gente está fazendo.
6. Depois, **importador e Paulista**, como na fila abaixo. Quadros: 52 com os dois é aceitável por hoje; memória até 4.100 MiB só da Unreal enquanto a gente corta.
**Luz:** a folha `prontos/luz/dez-luzes.jpg` ficou pronta: é o alvo de cada hora.


## 21h15: O HOTEL ESTÁ APROVADO NO JOGO. CHEGOU MUITA COISA, NESTA ORDEM
Leia `VOLTA-1.md` (Sistemas): são os 12 passos do que o Victor quer jogar logo. A sua fila agora:
1. **Os dois montados** na qualidade média, com o cabelo novo de `prontos/cabelo-escolhidos/` e a roupa. Se travar mais de 40 minutos, publique o erro e pule para o 2.
2. **`ferramentas/importa_trecho.py`**: teste numa **cópia do mapa** e marque os nove itens do guia. Se funcionar, é ele que monta tudo daqui em diante. Se falhar, 20 minutos no máximo: escreva o que deu errado para Sistemas e siga na mão.
3. **Base do cruzamento da Paulista**, `prontos/base/cruzamento/`. É a prioridade do Victor: **ele quer dirigir até a Paulista**. Dirija da Quitanda até lá e volte, e publique os 12 quadros mesmo sem enfeite.
4. **Cantina (trecho 3)**, `prontos/rua-cantina/`. A foto da calçada é a melhor imagem do projeto até hoje.
5. **As dez luzes**, `LUZ-24H.md` e `prontos/luz/horas.json`. Comece por três: noite de chuva (a que já existe), sol depois da chuva e manhã de sol, trocando com as teclas 1, 2 e 3.
6. Saco de lixo: assentar no chão os de hoje; o mole chega da Física.


## RETORNO 20h45: PASSE DA RUA, APROVADO, e o caminho daqui até a Paulista
A purpurina saiu, a luz virou risca e o letreiro pinta o chão. Os dois no estúdio estão **lindos**. Leia `campo/unreal/ESTEIRA.md`, é o plano novo. A sua fila:
1. **Hotel (trecho 2)**, como você já começou.
2. **Saco de lixo flutuando** (o Victor viu jogando). Agora: solte cada saco com física ao abrir o mapa e só congele depois de assentar no chão; se dormir a mais de 5 mm do chão, acorda. Logo chega o **saco mole** da Física em `prontos/saco/`: troque os três. Confira também o resto do que é solto na calçada, com a ladeira.
3. **Rosto e corpo dos dois**, assim que o Victor entrar na conta da Epic. Passa na frente de tudo.
4. **A base da rua até a Paulista**, assim que a Cidade publicar em `prontos/base/`. Primeiro dirigir até lá, depois enfeitar.
5. **As horas do dia**: `LUZ-24H.md` chega hoje, com uma tabela pronta por hora e clima.
6. Memória: a sua conta está certa em separar a Unreal do resto do PC. O teto passa a ser **3.900 MiB só da Unreal, jogando**. Meça assim daqui em diante.
7. Portas arrombadas (`prontos/porta-quebrada/`) e a frente do sobrado (`prontos/palmeiral-frente/`): aprovadas, entram depois da primeira volta jogável.




*O que é mais antigo está em `equipe/arquivo/`. Não leia sem precisar.*
