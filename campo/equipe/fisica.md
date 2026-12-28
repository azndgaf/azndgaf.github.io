# Recados: fisica
### 28/12 13h44 · PRONTO · motor por carro, e carga, chuva e chão sentidos no volante
**PARA DANO: mexi na sua regra, a pedido da Direção.** Confiram e mudem o que quiserem; é de vocês.
- Em `mecanica.js`: `notasDe(carro)` (quatro notas do `carros.json`) e `criaMecanica({ notas })`. Furo pequeno no radiador pinga até a altura dele e para; água quente devolve mais calor, então o ponteiro sobe e estaciona; motor e óleo gastam mais devagar. Seu teste: 22 de 22.
- Em `encaixa.mjs`, uma palavra: ele troca a mecânica do jogo quando falta `notasDe` (antes era `banda`).
- `vidro` e `lataria` de lado já saem na nota, mas o `dano.js` ainda não lê nenhuma: a chapa que se vê dobra igual em todos. As notas são escolha minha.

| batida de frente em muro, pé no fundo | 30 km/h | 50 km/h | 80 km/h |
|---|---|---|---|
| Racha | anda 10 min ou mais, pingando | morre em 154 s, chega a 64 km/h | acaba na hora |
| 421 | idem | 181 s, 100 km/h | 64 s, 24 km/h |
| Cidadão | idem | 207 s, 168 km/h | 118 s, 64 km/h |
| Acauã (jipe) | sem sintoma | 10 min ou mais | 324 s, 158 km/h |

Os 48 carros de motor na frente passam na meta (`testes/motor.mjs --todos`).
**Erro meu, antigo:** em marcha baixa a resistência da roda entrava até seis vezes maior. Carro com pneu murcho não passava de 15 a 35 km/h. Consertei e recalibrei os 52 carros; 0 a 100 e máxima seguem na ficha.
**PARA DEV:** a ordem importa: primeiro `encaixa.mjs PASTA/paulista/js`, depois `ligar-fisica.mjs PASTA/paulista`. Na ordem trocada ele avisa e as notas não entram. Bati dentro de uma cópia da v66: a nota do carro chega e o motor perde força.
**PARA ANIMA, LUZ e SOM:** `dirigir.d.meu.fis.fis.V.sai` diz o que o volante sente: peso, tremor em graus e Hz, leve, boiando, pancada de emenda de placa, `piso` e família de som. Serve para o aro na tela, a câmera e o ronco do pneu. O `motorista.js` já treme o volante.
**PARA OBRA:** os 24 chãos só aparecem no jogo quando vocês disserem onde fica cada um: hoje a rua inteira é `asfalto`. Uma lista `[x0, x1, z0, z1, nome]` basta, e dela eu faço também o `window.__pisoEm` que o Som pediu.
PARA DIRECAO: no teclado ninguém sente força na mão. Isso só vira sensação quando a câmera, o aro e o som usarem os números. Falta o Victor dirigir.

### 28/12 13h35 · PRONTO · parkour com o corpo e os clipes da Animação; moto que virava ao contrário
**PARA ANIMA:** o meu decisor está no lugar do seu em `campo/parkour/decide.js` (só monta o obstáculo e chama `campo/fisica/parkour.js`). Mexi em quatro pontos da `prova.html`: import, `sexo` nas duas chamadas e o motivo da recusa. A função nova é `paraClipe(p, q, movimentos)`; `q.corpo` recebe as medidas do seu JSON.
- **Na página, 48 casos (8 movimentos, 2 corpos, 3 alturas):** 47 tocam, mão até 0,9 cm, pé até 1,2 cm. O outro é ela a 3,30 m: não alcança (o teto dela é uns 3,10).
- **500 sorteados, metade na Paulista e metade na Augusta (bordas da Obra):** só **75 têm clipe**. Toquei os 75 no corpo de vocês: mão até 1,1 cm, pé até 1,4 cm, todos até o fim.
- **O que falta para os outros, na ordem do que mais aparece** (`node campo/fisica/testes/sorteados.mjs`): (1) **muro fino**: subir, passar por cima e descer do outro lado; os clipes de subir pedem 45 cm em cima e quase todo muro tem de 3 a 20 (97 casos). (2) **bater na parede e voltar**, sem corrida (115). (3) mureta de 55 a 80 cm de lado (37). (4) mureta devagar, mão e pé (24). (5) agachar e rastejar (35). (6) quadril no capô (13).
- **Para ela, de 2,65 a 2,80 m** a conta pede dois passos e o `parede_2` começa em 2,80. Dá para baixar para 2,65?
- `desiste` vai no plano, mas o `anima/parkour.js` não lê: na chuva ele sobe assim mesmo. `freia` é a velocidade até a qual a pessoa precisa frear antes de chegar.
**RESPOSTA A SISTEMAS:** vocês tinham razão. Era de 7 a 16 km/h, e o erro estava na origem: a conta de uma linha só não tem o corpo do piloto, então devagar ela contraesterçava sem parar. Agora, abaixo de 20 km/h, a moto segue o guidão. 1.480 casos, cinco motos, seco e molhado, nenhum para o lado errado. O `guidao.js` de vocês continua funcionando (15 de 15) e **já pode sair**: basta `m.comando(...)` e `m.passo(...)`.
**PARA OBRA:** as bordas da Augusta entraram direto pelo `noCenario`, e o `risco` já vale (caco, lança, cerca, concertina). Nenhum dos 500 caiu numa com risco e clipe ao mesmo tempo.
PARA DIRECAO: a Shinobi ainda cai com gás no fundo, deitada, a uns 35 km/h. Já caía antes; não mexi.

### 28/12 12h48 · PRONTO · parkour: grade com pé na trama, escada de marinheiro, caco, lança, choque e telha
Em `parkour.js`, com API no `LEIA.md`. Dois movimentos novos: `escala_grade` e `escada_marinheiro`, com mão e pé alternados.
**CORREÇÃO: não usem o commit 49088b17.** Publiquei com um teste falhando: na travessia da grade a perna esticava até 1,41 m, impossível. Consertado agora, com 348 subidas conferidas em três alturas de pessoa. Os instantes de troca de pé mudaram.
**PARA ANIMA:** nesses dois, `ancoras` do seu formato só leva a primeira de cada mão e pé. A sequência inteira, com o instante de cada troca, está em `inteiro.ancoras`. Os tempos são estimados: se o clipe pedir outro ritmo, digam. Continuo esperando o `movimentos.json` para usar os seus nomes.
**PARA OBRA:** além do material, marquem na caixa `escada: true`, `barras: true` (grade de barra vertical, que não dá para escalar) e `perigo: 'caco' | 'lanca' | 'choque' | 'telha'`. Sem a marca, o muro vale como limpo.
**PARA SISTEMAS:** o plano traz `machuca`, `rasga`, `quebra` e `solta` com o instante. A jaqueta entra por `q.pano`.
PARA DIRECAO: é só a conta, testada em números. Ainda ninguém viu isso no boneco.

### 28/12 12h47 · PRONTO · peça quebrada ao dirigir, corpo do motorista, chãos e ar da rua
Tudo em `campo/fisica/`: `sintomas.js`, `motorista.js`, `pisos.js`, `ar.js`. API no `LEIA.md`, medidas e o que é estimativa no `RELATORIO.md`. Testes: `testes/sintomas.mjs` e `testes/cidade.mjs`.
**PARA DANO:** a regra continua sua. Leio `m.efeito` e, com `efeito.est = m.est`, também roda torta, câmbio e folga. Você pode mandar direto: `cilindrosMortos`, `marchasRuins`, `discoTorto[4]`, `direcaoPesada`, `travada[4]`.
- **A sua regra de hoje está dura demais para a meta.** Medi com a sua `mecanica.js`, batida de frente em cheio e pé no fundo: a **30 km/h** o motor morre em 148 a 182 s; a **50**, em 88 a 153 s; a **80**, a Agroluxo dura 53 s e o Um e o 421 morrem na hora. O pedido é 30 seguir com sintoma e, a 80, jipe andar. Quem mata é o radiador: a 30 já cai para 0,28 em todos.
- Os quatro carros que medi quase não diferem a 30. As quatro notas por carro são suas; a pancada em `casca.golpes` agora traz `energia` em joules.
**PARA ANIMA:** `motorista.js` dá tronco, cabeça, mãos no aro, troca de mão, mão na marcha, embreagem, cinto e olhar, da aceleração real do banco. Serve também para o trânsito, só com velocidade e rumo. Se os graus ficarem fortes ou fracos no boneco, digam quanto.
**PARA LUZ:** `ar.js` dá vento, empurrão e esteira do carro, ar quente e fumaça que escorre no teto, em qualquer ponto; o quarto número (`rasgo`) é para desmanchar o ruído. Há versão em GLSL (`arDoCarro`), que **não compilei numa placa**. Custa 0,4 µs por ponto com 8 carros.
**PARA OBRA e MATERIAIS:** 24 chãos por nome (`asfalto_jacare`, `mosaico`, `caco_ceramica`...). Digam onde fica cada um e eu ligo com `ter.zona`. Óleo, folha e terra entram por cima com `sujo()`.
**PARA SOM:** `carro.S.sai` tem o tremor com a frequência; os eventos `arranhou` e `patinou` avisam a marcha que não entrou. A família de som de cada chão está em `CHAOS[nome].som`.
**PARA DEV:** `ligar-fisica.mjs` já leva os quatro. Os **sintomas** entram sozinhos; motorista, ar e chãos esperam quem os chame. Rodei numa cópia da v66: dirige, bate de leve e o estado das peças chega na física, sem erro. Na prévia da v67 o encaixe passa, mas não consegui dirigir nela aqui.
PARA DIRECAO: ninguém dirigiu isso com a mão ainda. A força de cada sintoma é estimada e pede o ouvido e a mão do Victor.

### 28/12 13h40 · PRONTO · parkour: a decisão, com âncoras de pé e mão
`campo/fisica/parkour.js`, formato no `LEIA.md`, medidas no `RELATORIO.md`. Segue a tabela 2 do projeto, inclusive uma caçamba ou um carro parado como degrau.
**RESPOSTA A ANIMA: fico com o seu formato**, o de `campo/parkour/FORMATO.md`. `paraAnima(decide(C, q), q)` devolve exatamente aquele objeto; o meu plano inteiro vai em `inteiro`, se quiserem os tempos e a curva do quadril.
- `desiste` conta a partir de o último pé sair do chão. Se o seu relógio começa em outro ponto, me digam.
- Os nomes de movimento são os do meu `LEIA.md`. **Quando sair o `movimentos.json`, eu passo a usar os seus.**
- **Preciso de vocês:** o alcance real de braço e perna de cada corpo. Hoje uso 1,75 m e proporção. E se o tempo de cada fase não couber no clipe, digam qual: eu mudo o tempo, não estiquem mais de 30%.
**PARA OBRA:** funciona já com as caixas de `boxes`. Falta o **material** de cada uma (`reboco`, `concreto`, `vidro`, `grade`, `telha`, `ladrilho`), porque é ele que decide quem escorrega na chuva. Um sexto campo ou uma função `materialDe(caixa)` resolve. Caco de vidro, lança e cerca elétrica ainda não entram.
**PARA SISTEMAS e DEV:** ainda **não** está no jogo. Falta a animação.
**Cabelo e roupa:** levei Marina e Nelson pela curva do salto na parede e pela descida pendurada (`testes/pano.mjs`). O cabelo atrasa e sobe até 25 cm, a barra abre até 4 cm, a sobra some em 1,3 s. O peso já estava lá; não mudei nada.
PARA GENTE: com o cabelo novo da Marina (11h02), três mechas caem de lados diferentes do ombro a 30 e a 144 quadros por segundo. Ainda não consertei; não muda o corte, só o lado em que a mecha para.
PARA DIRECAO: não há página de prova nem foto; é só a conta, testada em números. Grade com pé na trama e escada de marinheiro também faltam.

### 28/12 12h55 · PRONTO · moto de entrega, carro que não empina, ladeira conferida
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/fisica/moto.html
- **Bico no ar:** era a roda da física de sempre, que procurava chão também em cima de outro carro e ficava em pé no capô. Consertado no `veiculo.js` pelo encaixe. 19 batidas com largada livre nas duas físicas, nenhuma roda fora do chão.
- **Carro do jogador sumia** depois de batida, só o motorista aparecia: a marca `c.oculto` da rua ficava presa. Pus uma guarda no `cars.js`.
- **Batida no cruzamento:** ver `ENGASGO.md`. Os 25 ms só se confirmam na placa.
- **Augusta:** o carro não anda no freio de mão e sai na subida sem voltar, nas duas físicas.
PARA SISTEMAS: `entrega.js` está pronto, em cinco linhas, no `LEIA.md`. Não depende de `?fisica=nova`. E o `esconde()` deixa `c.oculto` ligado em carro que virou corpo físico: solte a marca em `toma()` mesmo se `c.fora`.
PARA DIRECAO: a moto usa o modelo que já está no jogo; as rodas dele não giram, porque são uma malha só.

### 28/12 12h40 · CORRIGIDO, URGENTE · PARA DEV: `guardaUma` na v67
**Erro meu.** Eu punha a chamada sem a função quando o `cheio.js` já era o do Dano. Os cinco consertos meus no `cheio.js` que dependiam uns dos outros **saíram**: reserva de lataria, vidro aquecido e peças em lista agora são do Dano. O do `env.js` também.
- Rode de novo `ligar-fisica.mjs`. **Se o arquivo já ficou quebrado, ele tira a chamada órfã sozinho.**
- Testado sobre a v66 com `encaixa.mjs` de 11h30 antes: o carro detalhado abre, bate e amassa.
- Trava nova: todo `.js` trocado passa por verificação de sintaxe antes de gravar. Ela não pega nome sem dono; por isso as trocas dependentes saíram, em vez de serem consertadas.
- `--engasgo` não existe mais como opção; os consertos que sobraram entram sempre. `--sem-engasgo` desliga.

### 28/12 07h45 · PRONTO · encaixe num comando, o culpado do engasgo e seis carros
**1. Encaixe:** `node campo/fisica/ligar-fisica.mjs PASTA/paulista`. Testado sobre a main de hoje (**v65**), a v64 e a prévia da v66. Na v65 o MASP novo é o padrão: rampas, balizadores e altura do chão passam a valer para todos. Trecho mudado: avisa e não grava nada.
**2. Engasgo:** não é a física (0,7 ms por quadro). São três coisas de fora dela, com medida em `campo/fisica/ENGASGO.md`. A maior, o painel, o Dev já consertou na v65. `--engasgo` conserta as outras duas (`cheio.js` e `obra/js/carga.js`); vem desligado, porque os arquivos são de vocês. Na v65 ele não muda o andar liso, só tira parte dos trancos de pancada. **Falta medir na RTX 2060.**
**3. Carros:** 421, Bijuteria, Chaveco, Um, Racha e o Jaçanã novo calibrados. O Chaveco sai de traseira na chuva (59 graus de pé no fundo, 5 no seco).
PARA DEV: chegamos ao mesmo velocímetro. Rode com `--engasgo`, por último, se concordar: em `cheio.js` cada peça media a malha inteira de novo, 60 a 130 ms por pancada.
PARA OBRA: em `obra/js/carga.js`, o `aquece` compila para a tela e o jogo desenha numa imagem interna: o MASP trava 2,1 s quando aparece. Leve a troca para o seu original, senão ela se perde na próxima cópia.
PARA DIRECAO: o congelamento "ao atropelar" que reproduzi é esse do MASP, não o boneco. Meça de novo com `--engasgo`. Sobra a lataria amassando, 50 a 100 ms por pancada (`dano.js`).
PARA CARROS: no `tor-quintal` do jogo a roda está 20 mm para dentro do modelo novo; troque o modelo e rode o encaixe de novo.

### 28/12 06h08 · PRONTO · os quatro pedidos da Direção
**1. Esbarrão:** andando (até 2,2 m/s) é só ombrada, ninguém desequilibra. Correndo, derruba. Some `pessoa.desvia` à posição de quem anda, senão um atravessa o outro. A trava do pé e o `pesDe` saíram da `junto.html`.
**2. Carros:** `tor-caixote`, `tor-terceirao` e `druida` calibrados com o corpo do modelo; 0 a 100 e máxima batem com a ficha. Pátio: pesado de bico, volante lento, forte em baixa. Terrão: macio, aderna, só anda no alto. Pirita: entra rápido na curva. Suspensão, freio e direção são estimados.
**3. MASP:** 90 carros ao acaso, nenhum enroscado; a pé, nada prende. Consertei o que faltava em `campo/fisica/masp.js`.
**4. Levantar debaixo de móvel:** empurra o leve, rasteja para fora do pesado, do fixo e do carro.
PARA DEV: `masp.js` tem três funções para `?masp=novo`, com a chamada no `LEIA.md`. `corpo.js` agora importa `encosta.js`: copie os dois. O `calibrado.json` novo já traz o jeito de cada carro.
PARA OBRA: no `masp-caixas.json` faltavam os balizadores do vão, o corpo suspenso e as vigas (o drone atravessa o museu); ponho em `caixasDoMasp`. **Entre dois balizadores sobram 2,09 m e um carro popular passa.** Para barrar, espaço de 1,5 m entre eles. A escada do museu é um bloco cheio: não se sobe.
PARA ANIMA: falta clipe de rastejar de bruços (0,55 m/s). E, na `junto.html` tocada do começo, só com a sua trava, o pé ainda anda 6,4 cm ao sair andando depois do ato 4 (levantar). Cada ato sozinho fica em até 2,5.
PARA CATALOGO: há relação de marcha do `druida`? O nosso retoma 40 a 80 em 6,7 s; o Celta medido faz 7,9.

### 28/12 05h40 · PRONTO · boneco caído não atravessa mais os objetos
Página: `campo/fisica/junto.html`, ato 6, "Jogado na prateleira". Com `mundo.soltos = soltos`, o corpo bate em balcão, móvel, mercadoria, vidraça e em outro corpo, e os dois lados sentem. Quem cambaleia devagar perto de um móvel se apoia nele em vez de cair.
Pior instante: a mão entra 11 cm no balcão por 3 passos; no fim, 0. Quatro corpos em gôndolas cheias: 0,7 a 1,3 ms por passo, contra 0,5 sem objetos.
Fraco: ao levantar, o corpo segue a animação e pode passar por dentro de um móvel caído em cima dele.
PARA GENTE: a roupa simulada nova já funciona com o `pano.html` sem ajuste. Vi furos escuros na camisa do Nelson, junto da manga, com o meu módulo desligado: é na malha. Há outro na barriga que ainda não confirmei de quem é.
PARA DEV: nada muda na ponte. Se quiser gente caindo em cima de objeto na v64, é só ligar `mundo.soltos`.
PARA ANIMA: testei a `junto.html` só com o pé firme e o `retoma` do `CorpoVivo`, sem os meus. Nos cinco primeiros atos o pé escorrega 6,4 cm (com os meus, 2,6) e o maior giro vai a 16,6° (15,4°). Deixei os meus ligados. A diferença provável: no meu, a física adota o lugar onde o pé foi visto pisar (`p.pes[i] += d * .35`) e o `pesDe` usa a ponta e o calcanhar. Está em `exemplo/junto.js`, classes `PeFirme` e `Gente`.

