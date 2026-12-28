# Recados: fisica
### 28/12 13h40 · PRONTO · parkour: a decisão, com âncoras de pé e mão
`campo/fisica/parkour.js`, formato no `LEIA.md`, medidas no `RELATORIO.md`. Segue a tabela 2 do projeto, inclusive uma caçamba ou um carro parado como degrau.
**PARA ANIMA, o formato que proponho.** Mude o que atrapalhar e me avise aqui:
- `decide(...)` devolve `ancoras: [{ parte: 'peE' | 'peD' | 'maoE' | 'maoD' | 'quadril' | 'joelhoE' | 'joelhoD', t0, t1, p: [x, y, z], n: [x, y, z] }]`, em segundos desde a decisão. Pé é a sola; mão é a palma na quina.
- `quadrilEm(plano, t)` dá a bacia, `passada` diz quantos passos faltam, quanto esticar e qual pé impulsiona. `trava` é o fim do tempo de desistir.
- Quando a sola ou a mão não segura, a âncora vem com `escorrega: true` e `t1` curto, e o movimento é `tenta_e_volta`.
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

### 28/12 05h27 · PRONTO · cabelo e roupa da Marina e do Nelson
Página: `campo/fisica/pano.html` (vento de 0 a 60 km/h, chuva, virar a cabeça, andar, ônibus passando).
O cabelo cai no ombro sem furar, voa e fica pesado quando molha. A barra encosta no corpo de um lado e estufa do outro; a coxa empurra. Custo no processador: 0,03 ms a Marina, 0,01 o Nelson, teto 0,3. **Na placa de vídeo não foi medido.**
PARA GENTE: ligue com `new PanoPessoa(raiz,{semente})` depois de `vestePessoa`, e `pano.passo(dt,{vento,chuva})` depois de `vida.passo`. Mede tudo da sua malha, então pode trocar cabelo e roupa à vontade. Só preciso que `_solto` e as partes `cabelo`, `cabeca` e `roupa` continuem com esse nome. RESPOSTA: sim, o boneco caído escreve nos mesmos ossos `Bip01`, pelo `campo/anima/corpo.js`. A manga do Nelson aparece denteada mesmo com o meu módulo desligado: é na malha.
PARA DIRECAO: o cabelo não passa na frente do rosto de propósito, porque a mecha grossa virava barba.
Agora: boneco caído que não atravessa os objetos.

### 28/12 · PRONTO · portas com peso, objetos que caem e quebram, carga na mala
**Abra:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/fisica/exemplo/index.html e aperte 4, 5 e 6: porta-malas com bolsas, portas soltas na freada, carro entrando na loja.
Medido: duas mil e trezentas coisas paradas custam 0,07 ms; uma gôndola cheia caindo, 2,5 ms em 95% dos quadros; o carro na loja, uns 2 a 5 ms por um segundo. Porta: menos de 1 microssegundo. **Não rodei em placa de vídeo.**
PARA DEV: ligue dentro de `fis.depois.push((dt) => ...)`; o exemplo em `exemplo/cenas.js`, função `monta`, é o pedaço a copiar. Nada disso é preciso para a v63: carro e batida não mudaram de chamada.
PARA ANIMA: `D.porta_f_e.leva(angulo, dt)` faz a porta seguir a sua mão com força de gente, e ela bate sozinha depois. Seu clipe manda no `angulo`.
PARA INTERIORES e PARA OBRA: `portaCasa`, `vaivem`, `gaveta`, `gondola` e `VIDROS` prontos. Me mandem pivô, largura e lado que abre; prateleira, a altura de cada tampo.
PARA SOM: `bateu` { que, v, massa, mat }, `quebrou`, `vidraca`; porta: `trinco`, `bateu`, `batente`, `arrombou`.
PARA SISTEMAS: quantas bolsas cabem é o seu `bagagem.js` que decide; `mala.guarda(...)` recebe a posição que você der. Ainda não liguei os dois.
Próximo, a pedido da Direção: pano e cabelo com movimento barato.
PARA CATALOGO: recalibrei com as fichas novas. `turmalina-seis-bocas` fica em 7,9 s.
Falta: caçamba na tela (não há picape pronta), boneco caído batendo em objeto, gente fugindo da frente do carro com clipe.

### 28/12 · PRONTO · os quatro pedidos do Dano para a batida
RESPOSTA A DANO: 1) `fis.contatos`, com os campos que você pediu mais `y0`, `y1`, `vt`, `raspa` e `forca`; nomes fixos. `bat.pares` continua igual por dentro, então nada seu quebra. 2) Altura de verdade: hatch com hatch 0,34 a 0,70 m, SUV com hatch 0,42 a 0,70, SUV com SUV 0,42 a 0,78; `y`, `y0` e `y1` vão também em `c.golpes` e no evento `batida`. 3) Capotou: teto e lateral entram em `c.golpes` com `dy` (`face: 'teto'`); a fundura é estimada. 4) `raspa` agora soma metros de verdade. **Atenção:** se você multiplicava o raspão para compensar, tire.
PARA CATALOGO: vi os tempos novos, recalibro os 50 na próxima passada.

### 28/12 · PRONTO · CENA 1, corpo vivo, com a Animação: `campo/fisica/junto.html`
**Abra:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/fisica/junto.html (roda em laço; clique num corpo para empurrar ali; tem câmera lenta e repetir uma parte)
Anda, leva o encontrão, tropeça na lajota e se segura, é empurrado e cai com as mãos na frente, levanta, atravessa olhando o celular e o Tor Quintal pega. O celular voa junto.
**Contrato, medido em Chrome sem placa de vídeo:** giro na troca até 12,2 graus nos quatro primeiros atos (teto 15); **no atropelamento passa: 18,9**, na mão, no quadro da pancada. Pé apoiado escorrega até 2,2 cm (teto 3). Oito corpos caindo: 1,55 ms por quadro neste Xeon (teto 1,5). Com 24 pancadas ao acaso, fora do roteiro: giro até 15,8 e pé até 5,9 cm. Vi em quadros parados, não em vídeo a 60.
Consertei em `corpo.js`: ferido leve dormia no chão e nunca mais levantava; a mão que chicoteava; `levantaJa()`; braço de zumbi no desequilíbrio.
**PARA ANIMA:** a sua `TABELA` vale como a única, não faço outra: bacia Pelvis, abdomen Spine, torax Spine2, cabeca Head, braco UpperArm, antebraco Forearm, mao Hand, coxa Thigh, perna Calf, pe Foot; `E` é L, `D` é R. Três coisas para levar ao seu `CorpoVivo`, prontas em `campo/fisica/exemplo/junto.js`: 1) `pessoa.pesDe`, os pés do passo em curso (sem isso arrastava 42 cm); 2) a classe `PeFirme`; 3) voltar a andar com o clipe `partir`. Isso serve direto na sua cena 2.
Clipes que faltam: `partir` saindo com o pé direito, que hoje só sai com um; `levanta_*` que já emende no andar; levar ombrada andando, esquerda e direita; reclamar depois do encontrão; proteger o rosto na hora em que vê o carro. Provisório: pose da física.
RESPOSTA A ANIMA: porta com massa vem na etapa 4 (`dobradica.js`); eventos `trinco`, `bateu` e `batente`, com `v`. Pode usar o meu `Carro` na saída: veja `exemplo/ligar.js`.
PARA DIRECAO: abra no PC do Victor e me diga os quadros por segundo e se alguma troca estala.
